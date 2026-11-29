-- Portal do RH (login só de leitura da empresa) e pesquisa de satisfação dos colaboradores.

-- Papel "rh": pessoa do RH de uma empresa cliente. Vê só o portal da própria empresa,
-- montado no servidor; não tem acesso direto às tabelas da escola.
alter table public.profiles drop constraint profiles_role_check;
alter table public.profiles add constraint profiles_role_check check (role in ('admin', 'professor', 'aluno', 'rh'));
alter table public.profiles add column empresa_id uuid references public.empresas (id) on delete set null;

-- O RH não muda a própria empresa.
create or replace function public.prevent_role_self_escalation()
returns trigger language plpgsql security definer set search_path = public as $$
begin
  if not public.is_admin() then
    if new.role is distinct from old.role then new.role := old.role; end if;
    if new.professor_id is distinct from old.professor_id then new.professor_id := old.professor_id; end if;
    if new.permissoes is distinct from old.permissoes then new.permissoes := old.permissoes; end if;
    if new.empresa_id is distinct from old.empresa_id then new.empresa_id := old.empresa_id; end if;
  end if;
  return new;
end;
$$;

-- Pesquisa de satisfação: uma rodada por empresa (ex.: a cada trimestre).
create table public.pesquisas (
  id uuid primary key default gen_random_uuid(),
  empresa_id uuid not null references public.empresas (id) on delete cascade,
  titulo text not null default 'Como estão as aulas?',
  aberta_em date not null default current_date,
  fecha_em date not null default (current_date + 14),
  created_at timestamptz not null default now()
);
create table public.pesquisa_respostas (
  pesquisa_id uuid not null references public.pesquisas (id) on delete cascade,
  aluno_id uuid not null references public.profiles (id) on delete cascade,
  nota int not null check (nota between 0 and 10),
  ajudou text,
  melhorar text,
  criado_em timestamptz not null default now(),
  primary key (pesquisa_id, aluno_id)
);

-- O colaborador participa de algum grupo da empresa da pesquisa?
create or replace function public.participa_da_empresa(p_empresa uuid)
returns boolean language sql stable security definer set search_path = public as $$
  select exists (
    select 1 from public.turma_membros tm join public.turmas t on t.id = tm.turma_id
    where tm.aluno_id = auth.uid() and t.empresa_id = p_empresa
  );
$$;

alter table public.pesquisas enable row level security;
create policy "pesquisas: admin" on public.pesquisas for all using (public.is_admin()) with check (public.is_admin());
create policy "pesquisas: participante ve" on public.pesquisas for select using (public.participa_da_empresa(empresa_id));

alter table public.pesquisa_respostas enable row level security;
create policy "pesquisa_respostas: admin" on public.pesquisa_respostas for all using (public.is_admin()) with check (public.is_admin());
create policy "pesquisa_respostas: ve a propria" on public.pesquisa_respostas for select using (aluno_id = auth.uid());
create policy "pesquisa_respostas: responde enquanto aberta" on public.pesquisa_respostas for insert
  with check (
    aluno_id = auth.uid()
    and exists (
      select 1 from public.pesquisas p
      where p.id = pesquisa_id and current_date between p.aberta_em and p.fecha_em and public.participa_da_empresa(p.empresa_id)
    )
  );
