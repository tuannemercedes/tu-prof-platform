-- Selos de conclusão: um por módulo concluído (no metal do programa)
-- e um selo de ouro quando o aluno conclui todos os módulos de um programa de formação.

alter table public.turmas add column selo_metal text not null default 'ouro'
  check (selo_metal in ('bronze', 'prata', 'ouro'));
alter table public.turmas add column selo_formacao boolean not null default false;
-- Módulos que não dão selo (ex.: "Comece aqui").
alter table public.materias add column sem_selo boolean not null default false;
-- O item que fecha o módulo (ex.: a entrega do Checkpoint). Sem ele, vale concluir tudo.
alter table public.materiais add column conclui_modulo boolean not null default false;

create table public.selos (
  id uuid primary key default gen_random_uuid(),
  aluno_id uuid not null references public.profiles (id) on delete cascade,
  turma_id uuid references public.turmas (id) on delete cascade,
  materia_id uuid references public.materias (id) on delete cascade,
  tipo text not null check (tipo in ('modulo', 'formacao')),
  metal text not null check (metal in ('bronze', 'prata', 'ouro')),
  numero int,
  created_at timestamptz not null default now(),
  visto_em timestamptz
);
create unique index selos_modulo_uq on public.selos (aluno_id, materia_id) where tipo = 'modulo';
create unique index selos_formacao_uq on public.selos (aluno_id, turma_id) where tipo = 'formacao';

alter table public.selos enable row level security;
create policy "selos: aluno ve os seus" on public.selos for select using (aluno_id = auth.uid());
create policy "selos: equipe" on public.selos for all
  using (public.pode_gerir_aluno(aluno_id)) with check (public.pode_gerir_aluno(aluno_id));

-- O aluno só marca como visto (fecha a comemoração).
create function public.marcar_selo_visto(p_selo uuid)
returns void language sql security definer set search_path = public as $$
  update public.selos set visto_em = now() where id = p_selo and aluno_id = auth.uid() and visto_em is null;
$$;

-- Confere o que o aluno já concluiu e concede os selos que faltam. Devolve quantos novos.
create function public.conceder_selos(p_aluno uuid)
returns int
language plpgsql
security definer
set search_path = public
as $$
declare
  novos int := 0;
  n int;
begin
  if auth.uid() is distinct from p_aluno and not public.pode_gerir_aluno(p_aluno) then
    raise exception 'sem permissão';
  end if;

  with turmas_aluno as (
    select tm.turma_id from turma_membros tm where tm.aluno_id = p_aluno
  ),
  modulos as (
    -- cada módulo dos programas do aluno, com o número dele no programa (sem contar os sem selo)
    select distinct on (pm.materia_id)
      pm.materia_id, t.id as turma_id, t.selo_metal,
      (select count(*) from programa_materias p2 join materias m2 on m2.id = p2.materia_id
        where p2.turma_id = pm.turma_id and not m2.sem_selo
          and (p2.ordem < pm.ordem or (p2.ordem = pm.ordem and p2.materia_id <= pm.materia_id))) as numero
    from programa_materias pm
    join turmas t on t.id = pm.turma_id
    join materias m on m.id = pm.materia_id
    where pm.turma_id in (select turma_id from turmas_aluno) and not m.sem_selo
    order by pm.materia_id, case t.selo_metal when 'ouro' then 0 when 'prata' then 1 else 2 end
  ),
  liberados as (
    select ma.id, ma.materia_id, ma.conclui_modulo,
      coalesce(pr.concluido, false) as concluido,
      exists (select 1 from missao_entregas e where e.material_id = ma.id and e.aluno_id = p_aluno) as entregue
    from materiais ma
    left join progresso pr on pr.material_id = ma.id and pr.aluno_id = p_aluno
    where ma.materia_id in (select materia_id from modulos)
      and (ma.visivel_todos
        or exists (select 1 from material_turmas mt where mt.material_id = ma.id and mt.turma_id in (select turma_id from turmas_aluno))
        or exists (select 1 from material_alunos mal where mal.material_id = ma.id and mal.aluno_id = p_aluno))
  ),
  concluidos as (
    select l.materia_id
    from liberados l
    group by l.materia_id
    having case
      when bool_or(l.conclui_modulo) then bool_or(l.conclui_modulo and (l.entregue or l.concluido))
      else bool_and(l.concluido)
    end
  ),
  ins as (
    insert into selos (aluno_id, turma_id, materia_id, tipo, metal, numero)
    select p_aluno, m.turma_id, m.materia_id, 'modulo', m.selo_metal, m.numero
    from modulos m join concluidos c on c.materia_id = m.materia_id
    on conflict do nothing
    returning 1
  )
  select count(*) into novos from ins;

  -- Formação completa: todos os módulos com selo de um programa de formação.
  insert into selos (aluno_id, turma_id, tipo, metal)
  select p_aluno, t.id, 'formacao', 'ouro'
  from turmas t
  where t.selo_formacao
    and t.id in (select turma_id from turma_membros where aluno_id = p_aluno)
    and exists (select 1 from programa_materias pm join materias m on m.id = pm.materia_id where pm.turma_id = t.id and not m.sem_selo)
    and not exists (
      select 1 from programa_materias pm join materias m on m.id = pm.materia_id
      where pm.turma_id = t.id and not m.sem_selo
        and not exists (select 1 from selos s where s.aluno_id = p_aluno and s.materia_id = pm.materia_id and s.tipo = 'modulo')
    )
  on conflict do nothing;
  get diagnostics n = row_count;
  return novos + n;
end;
$$;
revoke execute on function public.conceder_selos(uuid) from anon;
revoke execute on function public.marcar_selo_visto(uuid) from anon;

-- Espanhol Chave: selos de prata, selo de ouro da formação, Comece aqui sem selo,
-- e a entrega do Checkpoint fecha cada módulo.
update public.turmas set selo_metal = 'prata', selo_formacao = true where nome = 'Espanhol Chave';
update public.materias set sem_selo = true
  where titulo = 'Comece aqui' and id in (select materia_id from programa_materias pm join turmas t on t.id = pm.turma_id where t.nome = 'Espanhol Chave');
update public.materiais set conclui_modulo = true where tipo = 'missao' and titulo like 'Entregar o Checkpoint%';
