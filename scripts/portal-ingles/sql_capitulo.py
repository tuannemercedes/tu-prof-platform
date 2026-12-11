"""Gera o SQL que preenche um capítulo do «O Portal · Inglês» (que já existe vazio no banco) a partir de
scripts/portal-ingles/estrutura.json. Atualiza título, descrição e capa e cria as fases (com a semana do
calendário) e os materiais. Sai com erro se o capítulo já tiver conteúdo.

Uso: python3 scripts/portal-ingles/sql_capitulo.py 1 > supabase/exemplos/portal-ingles-express.sql
(0 = The Atrium, 1 = Express, 2 = Connect)"""
import json, os, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
n = int(sys.argv[1])
cap = json.load(open(os.path.join(AQUI, "estrutura.json")))[n]


def semana(titulo):
    r = re.search(r"[Ss]emanas?\s+(\d+)", titulo)
    return int(r.group(1)) if r else None


sems = [semana(f["titulo"]) for f in cap["fases"]]
primeira = min([x for x in sems if x is not None], default=0)
m = {"t": cap["titulo"], "d": cap["descricao"], "c": cap.get("capa"), "f": [
    {"t": f["titulo"], "s": semana(f["titulo"]) if semana(f["titulo"]) is not None else primeira,
     "i": [[it["tipo"], it["titulo"], it.get("url"), it.get("enunciado"), it.get("entrega"), bool(it.get("conclui_modulo")), it.get("recursos") or []]
           for it in f["itens"]]}
    for f in cap["fases"]]}
lit = json.dumps(m, ensure_ascii=False).replace("'", "''")
print(f"""-- O Portal · Inglês: {cap['titulo']} (gerado de scripts/portal-ingles/estrutura.json)
do $$
declare
  m jsonb := '{lit}';
  prog uuid; f jsonb; it jsonb; mid uuid; fid uuid; matid uuid; ofa int := 0; oi int := 0;
begin
  select id into prog from turmas where nome = 'O Portal · Inglês';
  if prog is null then raise exception 'Programa O Portal · Inglês não encontrado'; end if;
  select materia_id into mid from programa_materias where turma_id = prog and ordem = {n + 1};
  if mid is null then raise exception 'Capítulo não encontrado'; end if;
  -- A página provisória «em construção» do Átrio sai quando o Atrium de verdade entra.
  delete from materiais where materia_id = mid and url = '/portal-ingles/atrio/em-construcao.html';
  delete from fases where materia_id = mid and titulo = 'Em construção' and not exists (select 1 from materiais x where x.fase_id = fases.id);
  if exists (select 1 from materiais where materia_id = mid) then raise exception 'O capítulo já tem conteúdo'; end if;
  update materias set titulo = m->>'t', descricao = m->>'d', capa_path = m->>'c' where id = mid;
  for f in select * from jsonb_array_elements(m->'f') loop
    insert into fases(materia_id, titulo, ordem, semana) values (mid, f->>'t', ofa, (f->>'s')::int) returning id into fid;
    ofa := ofa + 1;
    for it in select * from jsonb_array_elements(f->'i') loop
      oi := oi + 1;
      insert into materiais(materia_id, fase_id, tipo, titulo, url, conteudo_html, entrega, conclui_modulo, ordem, idioma, visivel_todos, recursos)
      values (mid, fid, it->>0, it->>1, it->>2, it->>3, it->>4, (it->>5)::boolean, oi, 'ingles', false,
              coalesce(array(select jsonb_array_elements_text(it->6)), '{{}}')) returning id into matid;
      insert into material_turmas(material_id, turma_id) values (matid, prog);
    end loop;
  end loop;
end $$;""")
