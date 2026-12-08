-- Insere um módulo do Espanhol Chave a partir do JSON gerado por scripts/chave/sql_modulo.py.
-- Uso (no SQL editor, como admin):
--   select net.http_get('https://raw.githubusercontent.com/tuannemercedes/tu-prof-platform/<branch>/supabase/exemplos/espanhol-chave-moduloN.json');
--   select public.inserir_modulo_chave(content::jsonb, 100 + N + 1, N + 1) from net._http_response where id = <id do pedido>;
create extension if not exists pg_net;
create or replace function public.inserir_modulo_chave(m jsonb, ordem_materia int, ordem_programa int) returns int
language plpgsql security definer set search_path = public as $$
declare
  prog uuid := 'aea9d45a-fc5e-480c-9e40-c19119af054d';
  f jsonb; it jsonb; mid uuid; fid uuid; matid uuid; ofa int := 0; oi int := 0;
begin
  if exists (select 1 from materias where titulo = m->>'t') then raise exception 'Módulo já existe'; end if;
  insert into materias(titulo, descricao, categoria, ordem, capa_path)
  values (m->>'t', m->>'d', 'trilha', ordem_materia, m->>'c') returning id into mid;
  insert into programa_materias(turma_id, materia_id, ordem) values (prog, mid, ordem_programa);
  for f in select * from jsonb_array_elements(m->'f') loop
    insert into fases(materia_id, titulo, ordem) values (mid, f->>'t', ofa) returning id into fid;
    ofa := ofa + 1;
    for it in select * from jsonb_array_elements(f->'i') loop
      oi := oi + 1;
      insert into materiais(materia_id, fase_id, tipo, titulo, url, conteudo_html, entrega, conclui_modulo, ordem, idioma, visivel_todos, conversa)
      values (mid, fid, it->>0, it->>1, it->>2, it->>3, it->>4, (it->>5)::boolean, oi, 'espanhol', false,
              case when jsonb_typeof(it->6) = 'object' then it->6 else null end) returning id into matid;
      insert into material_turmas(material_id, turma_id) values (matid, prog);
    end loop;
  end loop;
  return oi;
end $$;
revoke all on function public.inserir_modulo_chave(jsonb, int, int) from public, anon, authenticated;
