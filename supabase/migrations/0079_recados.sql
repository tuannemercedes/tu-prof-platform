-- Recados: conversa por escrito entre o aluno e a equipe (professor responsável; a fundadora também lê).
-- A conversa fica na Tu Prof, não no WhatsApp pessoal do professor.
create table if not exists public.recados (
  id uuid primary key default gen_random_uuid(),
  aluno_id uuid not null references public.profiles(id) on delete cascade,
  autor_id uuid not null default auth.uid() references public.profiles(id) on delete cascade,
  autor_nome text,
  texto text not null check (char_length(texto) between 1 and 2000),
  criado_em timestamptz not null default now(),
  lido_em timestamptz
);
create index if not exists recados_aluno on public.recados(aluno_id, criado_em desc);

-- Nome de quem escreveu, guardado na mensagem (o aluno não lê o perfil da equipe).
create or replace function public.recado_preenche()
returns trigger language plpgsql security definer set search_path = public as $$
begin
  new.autor_id := auth.uid();
  new.criado_em := now();
  new.lido_em := null;
  select split_part(coalesce(nullif(trim(nome), ''), email), ' ', 1) into new.autor_nome from public.profiles where id = new.autor_id;
  return new;
end $$;
revoke all on function public.recado_preenche() from public, anon, authenticated;
create trigger recado_preenche before insert on public.recados for each row execute function public.recado_preenche();

alter table public.recados enable row level security;
create policy "recados: aluno e equipe leem" on public.recados for select to authenticated
  using (aluno_id = auth.uid() or public.pode_gerir_aluno(aluno_id));
create policy "recados: aluno e equipe escrevem" on public.recados for insert to authenticated
  with check (autor_id = auth.uid() and (aluno_id = auth.uid() or public.pode_gerir_aluno(aluno_id)));
revoke all on public.recados from anon;

-- Marca como lidas as mensagens do outro lado da conversa.
create or replace function public.marcar_recados_lidos(p_aluno uuid)
returns void language plpgsql security definer set search_path = public as $$
begin
  if auth.uid() = p_aluno then
    update public.recados set lido_em = now() where aluno_id = p_aluno and autor_id <> p_aluno and lido_em is null;
  elsif public.pode_gerir_aluno(p_aluno) then
    update public.recados set lido_em = now() where aluno_id = p_aluno and autor_id = p_aluno and lido_em is null;
  end if;
end $$;
revoke all on function public.marcar_recados_lidos(uuid) from public, anon;
grant execute on function public.marcar_recados_lidos(uuid) to authenticated;

-- E-mail: do aluno para o professor responsável (ou a fundadora, se não houver); da equipe para o aluno.
-- Várias mensagens seguidas viram um e-mail só (janela de 30 min, envio 3 min depois).
create or replace function public.aviso_recado()
returns trigger language plpgsql security definer set search_path = public as $$
declare janela bigint := floor(extract(epoch from now()) / 1800);
begin
  if new.autor_id = new.aluno_id then
    insert into public.avisos_fila (tipo, destinatario, dados, chave, enviar_apos)
    select 'recado_aluno', d, jsonb_build_object('aluno_id', new.aluno_id), 'recado:' || new.aluno_id || ':' || d || ':' || janela, now() + interval '3 minutes'
      from (
        select professor_id d from public.profiles where id = new.aluno_id and professor_id is not null
        union
        select p.id from public.profiles p where p.role = 'admin'
          and not exists (select 1 from public.profiles a where a.id = new.aluno_id and a.professor_id is not null)
      ) x
    on conflict (chave) do nothing;
  else
    insert into public.avisos_fila (tipo, destinatario, dados, chave, enviar_apos)
    values ('recado_equipe', new.aluno_id, jsonb_build_object('aluno_id', new.aluno_id), 'recado:' || new.aluno_id || ':' || new.aluno_id || ':' || janela, now() + interval '3 minutes')
    on conflict (chave) do nothing;
  end if;
  return new;
end $$;
revoke all on function public.aviso_recado() from public, anon, authenticated;
create trigger aviso_recado after insert on public.recados for each row execute function public.aviso_recado();
