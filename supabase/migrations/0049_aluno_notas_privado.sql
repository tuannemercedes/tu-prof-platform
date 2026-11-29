-- Informações do aluno em dois níveis:
--   aluno_notas (por idioma): o que ajuda quem dá aula — área de trabalho, interesses,
--     temas sugeridos, o que evitar em aula, observações. Vê quem é admin, o professor
--     responsável pelo aluno ou o professor de um programa daquele idioma em que ele está.
--   aluno_privado: dados confidenciais (empresa, cargo, contato, endereço). Só a fundadora (admin).

create table public.aluno_notas (
  aluno_id uuid not null references public.profiles (id) on delete cascade,
  idioma text not null default 'espanhol',
  area text,
  interesses text,
  temas text,
  evitar text,
  observacoes text,
  updated_at timestamptz not null default now(),
  primary key (aluno_id, idioma)
);

create or replace function public.pode_ver_notas(p_aluno uuid, p_idioma text)
returns boolean language sql stable security definer set search_path = public as $$
  select public.is_admin()
    or exists (select 1 from public.profiles where id = p_aluno and professor_id = auth.uid())
    or exists (
      select 1 from public.turma_membros tm join public.turmas t on t.id = tm.turma_id
      where tm.aluno_id = p_aluno and t.professor_id = auth.uid() and t.idioma = p_idioma
    );
$$;

alter table public.aluno_notas enable row level security;
create policy "aluno_notas: equipe do aluno" on public.aluno_notas
  for all using (public.pode_ver_notas(aluno_id, idioma)) with check (public.pode_ver_notas(aluno_id, idioma));

create table public.aluno_privado (
  aluno_id uuid primary key references public.profiles (id) on delete cascade,
  empresa text,
  cargo text,
  telefone text,
  email_contato text,
  endereco text,
  observacoes text,
  updated_at timestamptz not null default now()
);
alter table public.aluno_privado enable row level security;
create policy "aluno_privado: só admin" on public.aluno_privado
  for all using (public.is_admin()) with check (public.is_admin());
