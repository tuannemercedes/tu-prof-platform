-- Frequência nos Encontros dos Portais: uma linha por aluno, Encontro (semana do calendário) e programa.
-- Conta só o que foi registrado: a frequência é presenças ÷ Encontros registrados para a turma.
-- A frequência mínima para o certificado de conclusão fica em configuracoes (chave portal_frequencia_minima, padrão 75).
create table if not exists public.portal_presencas (
  turma_id uuid not null references public.turmas (id) on delete cascade,
  coorte_id uuid not null references public.portal_coortes (id) on delete cascade,
  semana smallint not null check (semana between 0 and 53),
  aluno_id uuid not null references auth.users (id) on delete cascade,
  presente boolean not null,
  registrado_por uuid references auth.users (id) on delete set null,
  updated_at timestamptz not null default now(),
  primary key (turma_id, coorte_id, semana, aluno_id)
);
alter table public.portal_presencas enable row level security;
create policy "portal_presencas: staff manage" on public.portal_presencas for all using (is_staff()) with check (is_staff());
create policy "portal_presencas: aluno select own" on public.portal_presencas for select using (aluno_id = auth.uid());

insert into public.configuracoes (chave, valor) values ('portal_frequencia_minima', '75')
on conflict (chave) do nothing;
