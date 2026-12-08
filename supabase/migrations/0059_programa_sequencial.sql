-- Programas com módulos em sequência: cada módulo abre quando o anterior é concluído.
alter table public.turmas add column if not exists sequencial boolean not null default false;
update public.turmas set sequencial = true where nome = 'Espanhol Chave';

-- Módulos liberados à mão pela equipe, fora da sequência.
create table if not exists public.modulo_liberacoes (
  aluno_id uuid not null references public.profiles(id) on delete cascade,
  materia_id uuid not null references public.materias(id) on delete cascade,
  created_at timestamptz not null default now(),
  primary key (aluno_id, materia_id)
);
alter table public.modulo_liberacoes enable row level security;
create policy "modulo_liberacoes: admin manage" on public.modulo_liberacoes for all using (is_admin()) with check (is_admin());
create policy "modulo_liberacoes: staff select" on public.modulo_liberacoes for select using (is_staff());
create policy "modulo_liberacoes: aluno select own" on public.modulo_liberacoes for select using (aluno_id = auth.uid());
