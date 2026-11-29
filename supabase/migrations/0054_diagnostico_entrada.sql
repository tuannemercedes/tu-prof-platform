-- Diagnóstico de entrada dos colaboradores (Corporate): nível, objetivo, onde usa o idioma,
-- o maior desafio e as competências do ponto de partida. As competências viram o primeiro
-- checkpoint da pessoa, e o relatório do RH compara esse início com o momento atual.
create table public.diagnosticos (
  aluno_id uuid primary key references public.profiles (id) on delete cascade,
  empresa_id uuid references public.empresas (id) on delete cascade,
  data date not null default current_date,
  nivel text,
  objetivo text,
  uso text,
  desafio text,
  checkpoint_id uuid references public.checkpoints (id) on delete set null,
  updated_at timestamptz not null default now()
);
alter table public.diagnosticos enable row level security;
create policy "diagnosticos: equipe" on public.diagnosticos
  for all using (public.is_admin() or public.pode_gerir_aluno(aluno_id))
  with check (public.is_admin() or public.pode_gerir_aluno(aluno_id));
