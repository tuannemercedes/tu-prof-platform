"""SQL de um módulo do Inglês Chave a partir do estrutura.json (gerado por gerar_ingles.py).
Preenche o módulo que a migração 0066 criou vazio (procura pelo título no programa Inglês Chave).
Uso: python3 scripts/ingles-chave/sql_modulo.py 1 > supabase/exemplos/ingles-chave-modulo1.sql
     (0 = Comece aqui)"""
import json, os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
PROGRAMA = "1ba47ac0-0e46-4775-aaa1-5ae465df9c71"  # Inglês Chave
n = int(sys.argv[1])
estrutura = json.load(open(os.path.join(AQUI, "estrutura.json")))
mod = estrutura[0] if n == 0 else next(m for m in estrutura if m["titulo"].startswith(f"Módulo {n} ·"))


def recursos(it):
    r = []
    if it["titulo"].startswith("Gravação de partida"):
        r.append("quien_eres")  # volta nos Espelhos dos Desafios
    if "Parte 3 · Espelho" in it["titulo"]:
        r += ["espelho", "quien_eres"]  # mostra a gravação de partida ao lado da de agora
    if it.get("destaque"):
        r.append("destaque")
    return r


m = {"t": mod["titulo"], "d": mod["descricao"], "c": mod["capa"], "f": [
    {"t": f["titulo"], "i": [[it["tipo"], it["titulo"], it.get("url"), it.get("enunciado"), it.get("entrega"), bool(it.get("conclui_modulo")), recursos(it), it.get("conversa")] for it in f["itens"]]}
    for f in mod["fases"]
]}
lit = json.dumps(m, ensure_ascii=False, separators=(",", ":")).replace("'", "''")
print(f"""-- Inglês Chave · {mod['titulo']} (gerado por scripts/ingles-chave/sql_modulo.py)
do $$
declare
  m jsonb := '{lit}'::jsonb;
  prog uuid := '{PROGRAMA}';
  f jsonb; it jsonb; mid uuid; fid uuid; matid uuid; ofa int := 0; oi int := 0;
begin
  select pm.materia_id into mid from programa_materias pm join materias x on x.id = pm.materia_id
   where pm.turma_id = prog and x.titulo = m->>'t';
  if mid is null then raise exception 'Módulo não encontrado no Inglês Chave'; end if;
  if exists (select 1 from materiais where materia_id = mid) then raise exception 'O módulo já tem conteúdo'; end if;
  update materias set descricao = m->>'d', capa_path = m->>'c' where id = mid;
  for f in select * from jsonb_array_elements(m->'f') loop
    insert into fases(materia_id, titulo, ordem) values (mid, f->>'t', ofa) returning id into fid;
    ofa := ofa + 1;
    for it in select * from jsonb_array_elements(f->'i') loop
      oi := oi + 1;
      insert into materiais(materia_id, fase_id, tipo, titulo, url, conteudo_html, entrega, conclui_modulo, ordem, idioma, visivel_todos, recursos, conversa)
      values (mid, fid, it->>0, it->>1, it->>2, it->>3, it->>4, (it->>5)::boolean, oi, 'ingles', false,
              coalesce(array(select jsonb_array_elements_text(it->6)), '{{}}'),
              case when jsonb_typeof(it->7) = 'object' then it->7 else null end) returning id into matid;
      insert into material_turmas(material_id, turma_id) values (matid, prog);
    end loop;
  end loop;
end $$;""")
