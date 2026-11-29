-- O aluno vê a vigência do próprio plano (sem valores), em "Meu perfil".
create or replace function public.meu_plano()
returns table (produto text, inicio date, meses int, encerrado_em date)
language sql stable security definer set search_path = public as $$
  select p.produto, p.inicio::date, p.meses, p.encerrado_em::date
  from public.planos_alunos p
  where p.aluno_id = auth.uid()
  order by p.inicio desc
  limit 1;
$$;
revoke all on function public.meu_plano() from public;
grant execute on function public.meu_plano() to authenticated;
