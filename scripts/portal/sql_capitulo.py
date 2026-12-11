"""Gera o SQL que cria um capítulo do Portal no banco, a partir de scripts/portal/estrutura.json.

Uso: python3 scripts/portal/sql_capitulo.py 3 > supabase/exemplos/portal-capitulo3.sql
(o número é a posição do capítulo: 0 = Átrio, 1 = Cap. I, 2 = Cap. II, 3 = Cap. III...)"""
import json, os, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
n = int(sys.argv[1])
cap = json.load(open(os.path.join(AQUI, "estrutura.json")))[n]
def semana(titulo):
    """Semana em que a fase abre ("Semana 14 · …", "Marco II · semanas 24 e 25"); a abertura abre com a primeira."""
    r = re.search(r"[Ss]emanas?\s+(\d+)", titulo)
    return int(r.group(1)) if r else None


semanas = [semana(f["titulo"]) for f in cap["fases"]]
primeira = min([x for x in semanas if x is not None], default=0)
m = {"t": cap["titulo"], "d": cap["descricao"], "c": cap.get("capa"), "s": False, "f": [
    {"t": f["titulo"], "s": semana(f["titulo"]) if semana(f["titulo"]) is not None else primeira, "i": [[it["tipo"], it["titulo"], it.get("url"), it.get("enunciado"), it.get("entrega"),
                               bool(it.get("conclui_modulo")), it.get("conversa")] for it in f["itens"]]}
    for f in cap["fases"]]}
lit = json.dumps(m, ensure_ascii=False).replace("'", "''")
print(f"""-- O Portal: {cap['titulo']} (gerado de scripts/portal/estrutura.json)
do $$
declare
  m jsonb := '{lit}';
  prog uuid; f jsonb; it jsonb; mid uuid; fid uuid; matid uuid; ofa int := 0; oi int := 0;
begin
  select id into prog from turmas where nome = 'O Portal · Espanhol';
  if prog is null then raise exception 'Programa O Portal não encontrado'; end if;
  if exists (select 1 from materias where titulo = m->>'t') then raise exception 'Capítulo já existe'; end if;
  insert into materias(titulo, descricao, categoria, ordem, capa_path, sem_selo)
  values (m->>'t', m->>'d', 'trilha', {201 + n}, m->>'c', (m->>'s')::boolean) returning id into mid;
  insert into programa_materias(turma_id, materia_id, ordem) values (prog, mid, {n + 1});
  for f in select * from jsonb_array_elements(m->'f') loop
    insert into fases(materia_id, titulo, ordem, semana) values (mid, f->>'t', ofa, (f->>'s')::int) returning id into fid;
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
