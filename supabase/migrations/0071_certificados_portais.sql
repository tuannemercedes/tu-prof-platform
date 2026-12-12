-- Certificados dos Portais.
-- 1) turmas.carga_horaria_certificado: carga horária total do programa, que já vem preenchida na emissão
--    (O Portal · Inglês 160 h; O Portal · Espanhol 120 h).
-- 2) certificados.escopo: o que a participação cobre (ex.: «Capítulos I · Express e II · Connect», no semestral).
alter table public.turmas add column if not exists carga_horaria_certificado integer check (carga_horaria_certificado is null or carga_horaria_certificado > 0);
alter table public.certificados add column if not exists escopo text;
update public.turmas set carga_horaria_certificado = 160 where nome = 'O Portal · Inglês';
update public.turmas set carga_horaria_certificado = 120 where nome = 'O Portal · Espanhol';

drop function if exists public.certificado_por_codigo(text);
create function public.certificado_por_codigo(p_codigo text)
returns table (codigo text, tipo text, titulo text, empresa text, carga_horaria integer, inicio date, fim date, nome_impresso text, emitido_em date, travessia text, escopo text)
language sql
stable
security definer
set search_path = public
as $$
  select codigo, tipo, titulo, empresa, carga_horaria, inicio, fim, nome_impresso, emitido_em, travessia, escopo
  from public.certificados where codigo = upper(trim(p_codigo));
$$;
grant execute on function public.certificado_por_codigo(text) to anon, authenticated;
