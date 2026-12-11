-- 1. A Ponte: alunos do Espanhol Chave que estão se preparando para o Portal.
create table if not exists public.ponte_alunos (
  aluno_id uuid primary key references public.profiles(id) on delete cascade,
  inicio date not null default ((now() at time zone 'America/Bahia')::date),
  meta_materia_id uuid references public.materias(id) on delete set null, -- módulo que precisa concluir para entrar no Portal
  observacoes text,
  created_at timestamptz not null default now()
);
alter table public.ponte_alunos enable row level security;
create policy "ponte_alunos: admin manage" on public.ponte_alunos for all using (is_admin()) with check (is_admin());
create policy "ponte_alunos: staff select" on public.ponte_alunos for select using (is_staff());

-- 2. Quando o plano do Portal termina, o aluno sai dos programas que vieram com ele (o Espanhol Chave),
--    a menos que receba esse programa por outro caminho (ex.: mentoria).
alter table public.portal_acessos add column if not exists chave_encerrado_em timestamptz;

create or replace function public.encerrar_incluidos_do_portal() returns integer
language plpgsql security definer set search_path = public as $$
declare
  hoje date := (now() at time zone 'America/Bahia')::date;
  n integer;
begin
  with alvo as (
    select pa.aluno_id from portal_acessos pa where pa.fim is not null and pa.fim < hoje and pa.chave_encerrado_em is null
  ), portal as (
    select id from turmas where nome = 'O Portal'
  ), apagados as (
    delete from turma_membros tm
    using turma_inclui ti, portal p, alvo
    where ti.turma_id = p.id and tm.turma_id = ti.inclui_id and tm.aluno_id = alvo.aluno_id
      and not exists (
        select 1 from turma_inclui t2 join turma_membros m2 on m2.turma_id = t2.turma_id
        where t2.inclui_id = ti.inclui_id and t2.turma_id <> p.id and m2.aluno_id = alvo.aluno_id
      )
    returning 1
  )
  select count(*) into n from apagados;
  update portal_acessos set chave_encerrado_em = now() where fim is not null and fim < hoje and chave_encerrado_em is null;
  return n;
end $$;
revoke all on function public.encerrar_incluidos_do_portal() from public, anon, authenticated;

-- 3. Pedidos de renovação feitos pelo aluno.
create table if not exists public.pedidos_renovacao (
  id uuid primary key default gen_random_uuid(),
  aluno_id uuid not null references public.profiles(id) on delete cascade,
  criado_em timestamptz not null default now(),
  resolvido_em timestamptz
);
alter table public.pedidos_renovacao enable row level security;
create policy "pedidos_renovacao: admin manage" on public.pedidos_renovacao for all using (is_admin()) with check (is_admin());
create policy "pedidos_renovacao: staff select" on public.pedidos_renovacao for select using (is_staff());
create policy "pedidos_renovacao: aluno select own" on public.pedidos_renovacao for select using (aluno_id = auth.uid());
create policy "pedidos_renovacao: aluno insert own" on public.pedidos_renovacao for insert with check (aluno_id = auth.uid());

-- 4. Fim do plano do próprio aluno (o aluno não lê o financeiro; esta função devolve só a data).
--    O último fim entre os planos ativos do financeiro e o acesso ao Portal (até onde o aluno tem acesso); null se não houver.
create or replace function public.meu_fim_de_plano() returns date
language sql stable security definer set search_path = public as $$
  select max(f) from (
    select (p.inicio + make_interval(months => p.meses) - interval '1 day')::date as f
    from planos_alunos p
    where p.aluno_id = auth.uid() and p.meses is not null and p.encerrado_em is null
    union all
    select pa.fim from portal_acessos pa where pa.aluno_id = auth.uid() and pa.fim is not null
  ) x;
$$;
grant execute on function public.meu_fim_de_plano() to authenticated;
