-- Espanhol Chave: comportamentos especiais por material, Lista roja do aluno e certificado automático.

-- 1. Recursos de cada material (definidos por scripts/chave/sql_modulo.py):
--    destaque · espelho · quien_eres · devolutiva · certificado · apos_devolutiva ·
--    checkpoint_m5 · reescrever_m5 · plano_estudo · legenda
alter table public.materiais add column if not exists recursos text[] not null default '{}';

create or replace function public.inserir_modulo_chave(m jsonb, ordem_materia int, ordem_programa int) returns int
language plpgsql security definer set search_path = public as $$
declare
  prog uuid := 'aea9d45a-fc5e-480c-9e40-c19119af054d';
  f jsonb; it jsonb; mid uuid; fid uuid; matid uuid; ofa int := 0; oi int := 0;
begin
  if exists (select 1 from materias where titulo = m->>'t') then raise exception 'Módulo já existe'; end if;
  insert into materias(titulo, descricao, categoria, ordem, capa_path)
  values (m->>'t', m->>'d', 'trilha', ordem_materia, m->>'c') returning id into mid;
  insert into programa_materias(turma_id, materia_id, ordem) values (prog, mid, ordem_programa);
  for f in select * from jsonb_array_elements(m->'f') loop
    insert into fases(materia_id, titulo, ordem) values (mid, f->>'t', ofa) returning id into fid;
    ofa := ofa + 1;
    for it in select * from jsonb_array_elements(f->'i') loop
      oi := oi + 1;
      insert into materiais(materia_id, fase_id, tipo, titulo, url, conteudo_html, entrega, conclui_modulo, ordem, idioma, visivel_todos, conversa, recursos)
      values (mid, fid, it->>0, it->>1, it->>2, it->>3, it->>4, (it->>5)::boolean, oi, 'espanhol', false,
              case when jsonb_typeof(it->6) = 'object' then it->6 else null end,
              case when jsonb_typeof(it->7) = 'array' then array(select jsonb_array_elements_text(it->7)) else '{}' end)
      returning id into matid;
      insert into material_turmas(material_id, turma_id) values (matid, prog);
    end loop;
  end loop;
  return oi;
end $$;
revoke all on function public.inserir_modulo_chave(jsonb, int, int) from public, anon, authenticated;

-- Atualiza no lugar um módulo já inserido (mesma estrutura), sem apagar nada:
-- títulos, enunciados, tipo de entrega, fechamento do módulo e recursos.
create or replace function public.sincronizar_modulo_chave(m jsonb) returns int
language plpgsql security definer set search_path = public as $$
declare
  mid uuid; f jsonb; it jsonb; oi int := 0; n int;
begin
  select id into mid from materias where titulo = m->>'t';
  if mid is null then raise exception 'Módulo não encontrado: %', m->>'t'; end if;
  select count(*) into n from materiais where materia_id = mid;
  if n <> (select sum(jsonb_array_length(x->'i')) from jsonb_array_elements(m->'f') x) then
    raise exception 'A estrutura mudou (% itens no banco): use uma migração específica', n;
  end if;
  update materias set descricao = m->>'d' where id = mid;
  for f in select * from jsonb_array_elements(m->'f') loop
    for it in select * from jsonb_array_elements(f->'i') loop
      oi := oi + 1;
      update materiais set titulo = it->>1, url = it->>2, conteudo_html = it->>3, entrega = it->>4,
             conclui_modulo = (it->>5)::boolean,
             conversa = case when jsonb_typeof(it->6) = 'object' then it->6 else null end,
             recursos = case when jsonb_typeof(it->7) = 'array' then array(select jsonb_array_elements_text(it->7)) else '{}' end
       where materia_id = mid and ordem = oi and tipo = it->>0;
      if not found then raise exception 'Item % não confere (%).', oi, it->>1; end if;
    end loop;
  end loop;
  return oi;
end $$;
revoke all on function public.sincronizar_modulo_chave(jsonb) from public, anon, authenticated;

-- 2. Lista roja: os erros recorrentes que o próprio aluno acrescenta à ficha do Módulo 9.
create table if not exists public.lista_roja (
  id uuid primary key default gen_random_uuid(),
  aluno_id uuid not null references auth.users(id) on delete cascade,
  erro text not null check (char_length(erro) between 1 and 200),
  correcao text not null check (char_length(correcao) between 1 and 200),
  created_at timestamptz not null default now()
);
create index if not exists lista_roja_aluno on public.lista_roja(aluno_id);
alter table public.lista_roja enable row level security;
create policy "lista_roja: aluno manage own" on public.lista_roja for all using (aluno_id = auth.uid()) with check (aluno_id = auth.uid());
create policy "lista_roja: staff select" on public.lista_roja for select using (is_staff());

-- 3. Certificado de conclusão do Espanhol Chave: emitido quando a equipe registra a devolutiva
--    do Desafio Final (material com o recurso «certificado»), mesmo com «ainda não».
--    A carga horária vem de configuracoes.chave_carga_horaria (editável no admin).
create or replace function public.emitir_certificado_chave() returns trigger
language plpgsql security definer set search_path = public as $$
declare
  ch int; nome text; ini date;
begin
  if new.comentario_em is null or old.comentario_em is not null then return new; end if;
  if not exists (select 1 from materiais where id = new.material_id and 'certificado' = any(recursos)) then return new; end if;
  if exists (select 1 from certificados where aluno_id = new.aluno_id and titulo = 'Espanhol Chave') then return new; end if;
  select nullif(regexp_replace(coalesce(valor, ''), '\D', '', 'g'), '')::int into ch from configuracoes where chave = 'chave_carga_horaria';
  select coalesce(nullif(trim(p.nome), ''), p.email) into nome from profiles p where p.id = new.aluno_id;
  select min(e.created_at)::date into ini
    from missao_entregas e join material_turmas mt on mt.material_id = e.material_id
   where e.aluno_id = new.aluno_id and mt.turma_id = 'aea9d45a-fc5e-480c-9e40-c19119af054d';
  insert into certificados(aluno_id, turma_id, tipo, titulo, nome_impresso, carga_horaria, inicio, fim, created_by)
  values (new.aluno_id, 'aea9d45a-fc5e-480c-9e40-c19119af054d', 'conclusao', 'Espanhol Chave', nome, ch, ini, current_date, new.comentario_por);
  return new;
end $$;
drop trigger if exists missao_entregas_certificado_chave on public.missao_entregas;
create trigger missao_entregas_certificado_chave after update of comentario_em on public.missao_entregas
  for each row execute function public.emitir_certificado_chave();
