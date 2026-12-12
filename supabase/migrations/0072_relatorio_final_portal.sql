-- Relatório final do O Portal · Inglês (Documento 4, seção 04): oito partes + English summary.
-- A equipe escreve as partes 1 a 7 e o English summary (dados); a parte 8, mensagem_tuanne, só a admin.
-- O aluno vê depois de publicado.
create table if not exists public.relatorios_finais (
  id uuid primary key default gen_random_uuid(),
  aluno_id uuid not null references auth.users (id) on delete cascade,
  turma_id uuid not null references public.turmas (id) on delete cascade,
  dados jsonb not null default '{}'::jsonb,
  mensagem_tuanne text,
  publicado_em timestamptz,
  updated_by uuid references auth.users (id) on delete set null,
  updated_at timestamptz not null default now(),
  unique (aluno_id, turma_id)
);
alter table public.relatorios_finais enable row level security;
create policy "relatorios_finais: staff manage" on public.relatorios_finais for all using (is_staff()) with check (is_staff());
create policy "relatorios_finais: aluno le publicado" on public.relatorios_finais for select using (aluno_id = auth.uid() and publicado_em is not null);
