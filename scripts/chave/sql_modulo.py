"""SQL para inserir um módulo do Espanhol Chave a partir do estrutura.json (gerado por gerar.py).
Uso: python3 scripts/chave/sql_modulo.py 5 > supabase/exemplos/espanhol-chave-modulo5.sql"""
import json, os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
PROGRAMA = "aea9d45a-fc5e-480c-9e40-c19119af054d"  # Espanhol Chave

n = int(sys.argv[1])
estrutura = json.load(open(os.path.join(AQUI, "estrutura.json")))
mod = next(m for m in estrutura if m["titulo"].startswith(f"Módulo {n} ·"))
m = {"t": mod["titulo"], "d": mod["descricao"], "c": mod["capa"], "f": [
    {"t": f["titulo"], "i": [[it["tipo"], it["titulo"], it.get("url"), it.get("enunciado"), it.get("entrega"), bool(it.get("conclui_modulo")), it.get("conversa")] for it in f["itens"]]}
    for f in mod["fases"]
]}
bruto = json.dumps(m, ensure_ascii=False, separators=(",", ":"))
# O mesmo conteúdo em JSON, para o banco buscar direto do GitHub (public.inserir_modulo_chave).
open(os.path.join(AQUI, "..", "..", "supabase", "exemplos", f"espanhol-chave-modulo{n}.json"), "w").write(bruto)
lit = bruto.replace("'", "''")
print(f"""-- Espanhol Chave · {mod['titulo']} (gerado por scripts/chave/sql_modulo.py)
do $$
declare
  m jsonb := '{lit}'::jsonb;
  prog uuid := '{PROGRAMA}';
  f jsonb; it jsonb; mid uuid; fid uuid; matid uuid; ofa int := 0; oi int := 0;
begin
  if exists (select 1 from materias where titulo = m->>'t') then raise exception 'Módulo já existe'; end if;
  insert into materias(titulo, descricao, categoria, ordem, capa_path)
  values (m->>'t', m->>'d', 'trilha', {100 + n + 1}, m->>'c') returning id into mid;
  insert into programa_materias(turma_id, materia_id, ordem) values (prog, mid, {n + 1});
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
end $$;""")
