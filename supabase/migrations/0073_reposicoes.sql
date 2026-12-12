-- Avisos de falta, reposições e relatório dos professores (especificação de 12/12/2026).
-- Vale para aulas individuais. Turmas e grupos continuam só com presença.
--
-- aulas.cancelamento passa a ter quatro valores:
--   repor          aviso no prazo (ou conversão da admin): gera crédito de reposição; o professor não recebe
--   sem_reposicao  aula perdida (aviso fora do prazo ou falta): sem crédito; o professor recebe
--   professor      o professor cancelou: gera crédito; o professor não recebe; não conta no limite do aluno
--   sem_credito    aviso no prazo além do limite do mês: sem crédito; o professor não recebe
-- creditos_reposicao: o crédito nasce de uma aula desmarcada e vira uma aula de reposição (aulas.reposicao_de).
-- horarios_reposicao: horários livres que o professor abre; o aluno escolhe um para usar o crédito.

alter table public.aulas add column if not exists duracao_min integer not null default 60 check (duracao_min between 15 and 240);
alter table public.aulas add column if not exists avisado_em timestamptz;
alter table public.aulas add column if not exists cancelado_por uuid references auth.users (id) on delete set null;
alter table public.aulas drop constraint if exists aulas_cancelamento_check;
alter table public.aulas add constraint aulas_cancelamento_check check (cancelamento in ('repor', 'sem_reposicao', 'professor', 'sem_credito'));

-- Tamanho do plano (encontros por mês) para o limite de reposições.
alter table public.planos_alunos add column if not exists encontros_mes integer check (encontros_mes is null or encontros_mes between 1 and 31);

-- Valor/hora dos professores: só a admin vê.
create table if not exists public.equipe_valores (
  professor_id uuid primary key references auth.users (id) on delete cascade,
  valor_hora numeric(10, 2) not null check (valor_hora >= 0),
  updated_at timestamptz not null default now()
);
alter table public.equipe_valores enable row level security;
create policy "equipe_valores: admin" on public.equipe_valores for all using (is_admin()) with check (is_admin());

create table if not exists public.creditos_reposicao (
  id uuid primary key default gen_random_uuid(),
  aluno_id uuid not null references auth.users (id) on delete cascade,
  professor_id uuid references auth.users (id) on delete set null,
  aula_origem_id uuid not null unique references public.aulas (id) on delete cascade,
  origem text not null check (origem in ('aluno', 'professor', 'admin')),
  criado_em timestamptz not null default now(),
  validade date not null,
  status text not null default 'disponivel' check (status in ('disponivel', 'usado', 'expirado', 'cancelado')),
  aula_reposicao_id uuid references public.aulas (id) on delete set null,
  motivo text
);
create index if not exists creditos_reposicao_aluno_idx on public.creditos_reposicao (aluno_id, status);
alter table public.creditos_reposicao enable row level security;
create policy "creditos: aluno le os seus" on public.creditos_reposicao for select using (aluno_id = auth.uid());
create policy "creditos: equipe le" on public.creditos_reposicao for select using (public.pode_gerir_aluno(aluno_id));
create policy "creditos: admin" on public.creditos_reposicao for all using (is_admin()) with check (is_admin());

create table if not exists public.horarios_reposicao (
  id uuid primary key default gen_random_uuid(),
  professor_id uuid not null references auth.users (id) on delete cascade,
  inicio timestamptz not null,
  duracao_min integer not null default 60 check (duracao_min between 15 and 240),
  status text not null default 'livre' check (status in ('livre', 'reservado')),
  aula_id uuid references public.aulas (id) on delete set null,
  created_at timestamptz not null default now()
);
create index if not exists horarios_reposicao_prof_idx on public.horarios_reposicao (professor_id, inicio);
alter table public.horarios_reposicao enable row level security;
create policy "horarios: professor gere os seus" on public.horarios_reposicao for all
  using (professor_id = auth.uid() or is_admin()) with check ((professor_id = auth.uid() and is_staff()) or is_admin());
create policy "horarios: aluno ve os livres do professor do credito" on public.horarios_reposicao for select
  using (status = 'livre' and inicio > now() and professor_id in (
    select c.professor_id from public.creditos_reposicao c where c.aluno_id = auth.uid() and c.status = 'disponivel'));

insert into public.configuracoes (chave, valor) values
  ('reposicao_prazo_horas', '12'),
  ('reposicao_validade_dias', '30'),
  ('reposicao_limites', '{"4": 1, "8": 2, "padrao": 1}')
on conflict (chave) do nothing;

-- ---------- regras ----------

create or replace function public.reposicao_config()
returns jsonb language sql stable security definer set search_path = public as $$
  select jsonb_build_object(
    'prazo_horas', coalesce((select valor::numeric from configuracoes where chave = 'reposicao_prazo_horas'), 12),
    'validade_dias', coalesce((select valor::int from configuracoes where chave = 'reposicao_validade_dias'), 30),
    'limites', coalesce((select valor::jsonb from configuracoes where chave = 'reposicao_limites'), '{"4": 1, "8": 2, "padrao": 1}'::jsonb));
$$;

-- Limite de reposições do aluno por mês, pelo plano ativo (encontros por mês).
create or replace function public.reposicao_limite(p_aluno uuid)
returns int language sql stable security definer set search_path = public as $$
  select coalesce(
    (public.reposicao_config()->'limites'->>(
      select p.encontros_mes::text from planos_alunos p
      where p.aluno_id = p_aluno and p.encerrado_em is null order by p.inicio desc limit 1))::int,
    (public.reposicao_config()->'limites'->>'padrao')::int, 1);
$$;

-- Fim do contrato: o do plano ativo (início + meses), se houver.
create or replace function public.fim_do_contrato(p_aluno uuid)
returns date language sql stable security definer set search_path = public as $$
  select coalesce(p.encerrado_em::date, (p.inicio + make_interval(months => p.meses))::date - 1)
  from planos_alunos p where p.aluno_id = p_aluno and p.inicio is not null and p.meses is not null
  order by (p.encerrado_em is null) desc, p.inicio desc limit 1;
$$;

-- Reposições usadas pelo aluno no mês da aula (avisos dele no prazo que geraram crédito).
create or replace function public.reposicoes_no_mes(p_aluno uuid, p_data timestamptz)
returns int language sql stable security definer set search_path = public as $$
  select count(*)::int from aulas a
  where a.aluno_id = p_aluno and a.cancelamento = 'repor' and a.cancelado_por = p_aluno
    and date_trunc('month', a.data at time zone 'America/Bahia') = date_trunc('month', p_data at time zone 'America/Bahia');
$$;

create or replace function public.criar_credito(p_aula uuid, p_origem text, p_motivo text)
returns uuid language plpgsql security definer set search_path = public as $$
declare a record; v_validade date; v_fim date; v_id uuid;
begin
  select au.*, coalesce(au.professor_id, pr.professor_id) as prof into a
  from aulas au left join profiles pr on pr.id = au.aluno_id where au.id = p_aula;
  v_validade := (now() at time zone 'America/Bahia')::date + (public.reposicao_config()->>'validade_dias')::int;
  v_fim := public.fim_do_contrato(a.aluno_id);
  if v_fim is not null and v_fim < v_validade then v_validade := greatest(v_fim, (now() at time zone 'America/Bahia')::date); end if;
  insert into creditos_reposicao (aluno_id, professor_id, aula_origem_id, origem, validade, motivo)
  values (a.aluno_id, a.prof, p_aula, p_origem, v_validade, p_motivo)
  on conflict (aula_origem_id) do update set status = 'disponivel', origem = excluded.origem, validade = excluded.validade, motivo = excluded.motivo
  returning id into v_id;
  return v_id;
end $$;

-- O que acontece se o aluno avisar agora (para a tela mostrar antes de confirmar).
create or replace function public.simular_falta(p_aula uuid)
returns jsonb language plpgsql stable security definer set search_path = public as $$
declare a record; v_prazo numeric; v_no_prazo boolean; v_lim int; v_usados int;
begin
  select * into a from aulas where id = p_aula and aluno_id = auth.uid() and turma_id is null and status = 'agendada' and data > now();
  if not found then raise exception 'Aula não encontrada.'; end if;
  v_prazo := (public.reposicao_config()->>'prazo_horas')::numeric;
  v_no_prazo := now() <= a.data - make_interval(secs => v_prazo * 3600);
  v_lim := public.reposicao_limite(a.aluno_id);
  v_usados := public.reposicoes_no_mes(a.aluno_id, a.data);
  return jsonb_build_object('no_prazo', v_no_prazo, 'prazo_horas', v_prazo, 'limite', v_lim, 'usados', v_usados,
    'gera_credito', v_no_prazo and v_usados < v_lim, 'validade_dias', (public.reposicao_config()->>'validade_dias')::int);
end $$;

-- O aluno avisa que não vai poder ir.
create or replace function public.avisar_falta(p_aula uuid, p_justificativa text)
returns jsonb language plpgsql security definer set search_path = public as $$
declare s jsonb; v_cancel text; v_res text; a record;
begin
  if coalesce(trim(p_justificativa), '') = '' then raise exception 'Conte o motivo da falta.'; end if;
  s := public.simular_falta(p_aula);
  select au.*, coalesce(au.professor_id, pr.professor_id) as prof into a from aulas au left join profiles pr on pr.id = au.aluno_id where au.id = p_aula;
  if not (s->>'no_prazo')::boolean then v_cancel := 'sem_reposicao'; v_res := 'perdida';
  elsif (s->>'gera_credito')::boolean then v_cancel := 'repor'; v_res := 'credito';
  else v_cancel := 'sem_credito'; v_res := 'limite'; end if;
  update aulas set status = 'cancelada', cancelamento = v_cancel, motivo = left(trim(p_justificativa), 1000),
    avisado_em = now(), cancelado_por = auth.uid() where id = p_aula;
  if v_res = 'credito' then perform public.criar_credito(p_aula, 'aluno', null); end if;
  -- Avisos: o professor (ou a admin, sem professor) e a confirmação para o aluno.
  insert into avisos_fila (tipo, destinatario, dados, chave)
  select 'falta_avisada', d, jsonb_build_object('aula_id', p_aula, 'resultado', v_res), 'falta:' || p_aula || ':' || d
  from (select a.prof as d where a.prof is not null
        union select id from profiles where role = 'admin' and a.prof is null
        union select a.aluno_id) x
  on conflict (chave) do nothing;
  return jsonb_build_object('resultado', v_res) || s;
end $$;

-- O professor (ou a admin) cancela uma aula individual: gera crédito para o aluno.
create or replace function public.cancelar_aula_professor(p_aula uuid, p_motivo text)
returns void language plpgsql security definer set search_path = public as $$
declare a record;
begin
  select * into a from aulas where id = p_aula and turma_id is null and status = 'agendada';
  if not found or not public.pode_gerir_aluno(a.aluno_id) then raise exception 'Aula não encontrada.'; end if;
  update aulas set status = 'cancelada', cancelamento = 'professor', motivo = nullif(left(trim(coalesce(p_motivo, '')), 1000), ''),
    avisado_em = now(), cancelado_por = auth.uid() where id = p_aula;
  perform public.criar_credito(p_aula, 'professor', p_motivo);
  insert into avisos_fila (tipo, destinatario, dados, chave)
  select 'cancelamento_professor', id, jsonb_build_object('aula_id', p_aula), 'cancprof:' || p_aula || ':' || id
  from profiles where role = 'admin' and id <> auth.uid()
  on conflict (chave) do nothing;
end $$;

-- Emergência ou exceção ao limite: só a admin converte em crédito.
create or replace function public.converter_em_reposicao(p_aula uuid, p_motivo text)
returns void language plpgsql security definer set search_path = public as $$
begin
  if not is_admin() then raise exception 'Só a admin pode converter.'; end if;
  if coalesce(trim(p_motivo), '') = '' then raise exception 'Registre o motivo.'; end if;
  update aulas set cancelamento = 'repor', motivo = left(trim(coalesce(motivo || ' · ', '') || 'Convertida pela admin: ' || trim(p_motivo)), 1000)
  where id = p_aula and status = 'cancelada' and turma_id is null and cancelamento in ('sem_reposicao', 'sem_credito');
  if not found then raise exception 'Aula não encontrada ou já com reposição.'; end if;
  perform public.criar_credito(p_aula, 'admin', p_motivo);
end $$;

-- O aluno usa um crédito num horário livre do professor.
create or replace function public.agendar_reposicao(p_credito uuid, p_horario uuid)
returns uuid language plpgsql security definer set search_path = public as $$
declare c record; h record; o record; v_aula uuid;
begin
  select * into c from creditos_reposicao where id = p_credito and aluno_id = auth.uid() and status = 'disponivel'
    and validade >= (now() at time zone 'America/Bahia')::date for update;
  if not found then raise exception 'Crédito indisponível ou vencido.'; end if;
  select * into h from horarios_reposicao where id = p_horario and status = 'livre' and inicio > now()
    and professor_id = c.professor_id for update;
  if not found then raise exception 'Esse horário não está mais livre.'; end if;
  if (h.inicio at time zone 'America/Bahia')::date > c.validade then raise exception 'Esse horário passa da validade do crédito.'; end if;
  select * into o from aulas where id = c.aula_origem_id;
  insert into aulas (aluno_id, professor_id, data, tema, idioma, status, reposicao_de, duracao_min)
  values (c.aluno_id, h.professor_id, h.inicio, 'Reposição · ' || coalesce(o.tema, 'aula'), o.idioma, 'agendada', c.aula_origem_id, h.duracao_min)
  returning id into v_aula;
  update horarios_reposicao set status = 'reservado', aula_id = v_aula where id = h.id;
  update creditos_reposicao set status = 'usado', aula_reposicao_id = v_aula where id = c.id;
  insert into avisos_fila (tipo, destinatario, dados, chave)
  select 'reposicao_agendada', d, jsonb_build_object('aula_id', v_aula), 'repag:' || v_aula || ':' || d
  from unnest(array[c.aluno_id, h.professor_id]) d
  on conflict (chave) do nothing;
  return v_aula;
end $$;

-- Rotina diária: créditos vencidos viram «expirado»; aviso 7 dias antes de vencer.
create or replace function public.rotina_creditos()
returns void language plpgsql security definer set search_path = public as $$
declare hoje date := (now() at time zone 'America/Bahia')::date;
begin
  update creditos_reposicao set status = 'expirado' where status = 'disponivel' and validade < hoje;
  insert into avisos_fila (tipo, destinatario, dados, chave)
  select 'credito_vencendo', aluno_id, jsonb_build_object('credito_id', id), 'credvence:' || id
  from creditos_reposicao where status = 'disponivel' and validade = hoje + 7
  on conflict (chave) do nothing;
end $$;

-- O e-mail «aula desmarcada» não sai quando foi o próprio aluno que avisou (ele recebe a confirmação).
create or replace function public.aviso_aula_mudou()
returns trigger
language plpgsql
security definer
set search_path = public
as $$
begin
  if old.status = 'agendada' and new.status = 'agendada'
     and new.data is distinct from old.data and new.data > now() then
    insert into public.avisos_fila (tipo, destinatario, dados, chave, enviar_apos)
    select 'aula_remarcada', d, jsonb_build_object('aula_id', new.id),
           'remarcada:' || new.id || ':' || d || ':' || extract(epoch from new.data)::bigint, now() + interval '2 minutes'
    from public.destinatarios(new.aluno_id, new.turma_id) d
    on conflict (chave) do nothing;
  end if;

  if old.status = 'agendada' and new.status = 'cancelada' and old.data > now()
     and (new.cancelado_por is null or new.cancelado_por is distinct from new.aluno_id) then
    insert into public.avisos_fila (tipo, destinatario, dados, chave, enviar_apos)
    select 'aula_desmarcada', d, jsonb_build_object('aula_id', new.id),
           'desmarcada:' || new.id || ':' || d, now() + interval '2 minutes'
    from public.destinatarios(new.aluno_id, new.turma_id) d
    on conflict (chave) do nothing;
  end if;
  return new;
end;
$$;

revoke execute on function public.criar_credito(uuid, text, text) from anon, authenticated;
revoke execute on function public.rotina_creditos() from anon, authenticated;
revoke execute on function public.reposicoes_no_mes(uuid, timestamptz) from anon;
revoke execute on function public.simular_falta(uuid) from anon;
revoke execute on function public.avisar_falta(uuid, text) from anon;
revoke execute on function public.cancelar_aula_professor(uuid, text) from anon;
revoke execute on function public.converter_em_reposicao(uuid, text) from anon;
revoke execute on function public.agendar_reposicao(uuid, uuid) from anon;

select cron.schedule('creditos-reposicao', '20 6 * * *', 'select public.rotina_creditos()');
