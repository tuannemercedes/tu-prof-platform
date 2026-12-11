-- Calendário do Portal: cada fase abre numa semana da turma; plano semestral ou anual; acesso depois do fim.

-- Semana em que a fase abre (null = sem calendário, sempre aberta).
alter table public.fases add column if not exists semana integer;

-- Turmas (coortes) do Portal: duas por ano, cada uma com a própria data de início.
-- inicio = a segunda-feira em que a semana 1 abre.
create table if not exists public.portal_coortes (
  id uuid primary key default gen_random_uuid(),
  nome text not null,
  inicio date not null,
  created_at timestamptz not null default now()
);
alter table public.portal_coortes enable row level security;
create policy "portal_coortes: admin manage" on public.portal_coortes for all using (is_admin()) with check (is_admin());
create policy "portal_coortes: leitura" on public.portal_coortes for select using (auth.uid() is not null);

-- Acesso de cada aluno ao Portal.
-- liberar_ate: a equipe libera até essa semana antes do calendário.
-- fim: último dia do plano (null = plano em andamento).
create table if not exists public.portal_acessos (
  aluno_id uuid primary key references public.profiles(id) on delete cascade,
  coorte_id uuid references public.portal_coortes(id) on delete set null,
  plano text not null default 'anual' check (plano in ('semestral', 'anual')),
  liberar_ate integer,
  fim date,
  updated_at timestamptz not null default now()
);
alter table public.portal_acessos enable row level security;
create policy "portal_acessos: admin manage" on public.portal_acessos for all using (is_admin()) with check (is_admin());
create policy "portal_acessos: staff select" on public.portal_acessos for select using (is_staff());
create policy "portal_acessos: aluno select own" on public.portal_acessos for select using (aluno_id = auth.uid());

-- Semanas das fases do Portal, a partir dos títulos ("Semana 14 · …", "Marco II · semanas 24 e 25", "Travesía Final · semanas 48 a 50").
with portal as (
  select pm.materia_id from public.programa_materias pm join public.turmas t on t.id = pm.turma_id where t.nome = 'O Portal'
)
update public.fases f
set semana = (regexp_match(f.titulo, '[Ss]emanas?\s+(\d+)'))[1]::int
from portal p
where f.materia_id = p.materia_id and f.titulo ~ '[Ss]emanas?\s+\d+';

-- Abertura do capítulo (e boas-vindas do Átrio): abre com a primeira semana do capítulo.
with portal as (
  select pm.materia_id from public.programa_materias pm join public.turmas t on t.id = pm.turma_id where t.nome = 'O Portal'
)
update public.fases f
set semana = coalesce((select min(x.semana) from public.fases x where x.materia_id = f.materia_id and x.semana is not null), 0)
from portal p
where f.materia_id = p.materia_id and f.semana is null;
