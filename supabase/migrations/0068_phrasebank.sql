-- Phrasebank pessoal do Portal · Inglês: as frases das escadas que o aluno marca como suas.
-- A frase em si vem de lib/phrasebank-portal-ingles.json; aqui fica só a chave.
create table if not exists public.phrasebank_favoritos (
  aluno_id uuid not null references auth.users(id) on delete cascade,
  chave text not null check (char_length(chave) between 4 and 40),
  created_at timestamptz not null default now(),
  primary key (aluno_id, chave)
);
alter table public.phrasebank_favoritos enable row level security;
create policy "phrasebank: aluno manage own" on public.phrasebank_favoritos for all using (aluno_id = auth.uid()) with check (aluno_id = auth.uid());
create policy "phrasebank: staff select" on public.phrasebank_favoritos for select using (is_staff());
