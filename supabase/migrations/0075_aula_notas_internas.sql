-- Nota interna da aula: o que o professor registra depois da aula e o aluno não vê.
-- Fica numa tabela à parte porque o aluno lê a tabela aulas.
create table if not exists public.aula_notas_internas (
  aula_id uuid primary key references public.aulas(id) on delete cascade,
  aluno_id uuid not null references public.profiles(id) on delete cascade,
  nota text not null,
  autor_id uuid references public.profiles(id) on delete set null,
  updated_at timestamptz not null default now()
);

create index if not exists aula_notas_internas_aluno on public.aula_notas_internas(aluno_id);

alter table public.aula_notas_internas enable row level security;

-- Fundadora e professor responsável pelo aluno (o próximo professor herda o histórico).
create policy "aula_notas_internas: equipe do aluno" on public.aula_notas_internas
  for all to authenticated
  using (pode_gerir_aluno(aluno_id))
  with check (pode_gerir_aluno(aluno_id));

revoke all on public.aula_notas_internas from anon;
