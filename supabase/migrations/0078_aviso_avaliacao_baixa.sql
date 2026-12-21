-- Nota 1 ou 2 na avaliação da aula: e-mail na hora para a administração.
create or replace function public.aviso_avaliacao_baixa()
returns trigger language plpgsql security definer set search_path = public as $$
begin
  if new.nota is not null and new.nota <= 2 then
    insert into public.avisos_fila (tipo, destinatario, dados, chave)
    select 'avaliacao_baixa', p.id, jsonb_build_object('avaliacao_id', new.id), 'avbaixa:' || new.id || ':' || p.id
      from public.profiles p where p.role = 'admin'
    on conflict (chave) do nothing;
  end if;
  return new;
end $$;
revoke all on function public.aviso_avaliacao_baixa() from public, anon, authenticated;

drop trigger if exists aviso_avaliacao_baixa on public.avaliacoes_aula;
create trigger aviso_avaliacao_baixa after insert on public.avaliacoes_aula
  for each row execute function public.aviso_avaliacao_baixa();
