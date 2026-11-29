-- Equipe: permissões de cada professor (idiomas que ensina, se corrige missões).
alter table public.profiles add column permissoes jsonb not null default '{}'::jsonb;

-- Notas pedagógicas: também para o professor cadastrado naquele idioma.
create or replace function public.pode_ver_notas(p_aluno uuid, p_idioma text)
returns boolean language sql stable security definer set search_path = public as $$
  select public.is_admin()
    or exists (select 1 from public.profiles where id = p_aluno and professor_id = auth.uid())
    or exists (
      select 1 from public.turma_membros tm join public.turmas t on t.id = tm.turma_id
      where tm.aluno_id = p_aluno and t.professor_id = auth.uid() and t.idioma = p_idioma
    )
    or exists (
      select 1 from public.profiles eu
      where eu.id = auth.uid() and eu.role = 'professor' and coalesce(eu.permissoes -> 'idiomas', '[]'::jsonb) ? p_idioma
    );
$$;
