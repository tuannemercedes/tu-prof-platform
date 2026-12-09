"""SQL para inserir um módulo do Espanhol Chave a partir do estrutura.json (gerado por gerar.py).
Uso: python3 scripts/chave/sql_modulo.py 5 > supabase/exemplos/espanhol-chave-modulo5.sql"""
import json, os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
PROGRAMA = "aea9d45a-fc5e-480c-9e40-c19119af054d"  # Espanhol Chave

n = int(sys.argv[1])
estrutura = json.load(open(os.path.join(AQUI, "estrutura.json")))
mod = next(m for m in estrutura if m["titulo"].startswith(f"Módulo {n} ·"))


def recursos(it, fase=0):
    """Comportamentos especiais da plataforma (materiais.recursos), pelos títulos do roteiro."""
    t, e, r = it["titulo"], it.get("enunciado") or "", []
    if it["tipo"] == "missao" and ("destaque" in t.lower() or "Missão de destaque" in e or "Misión destacada" in e):
        r.append("destaque")
    if "Parte 3 · Espelho" in t or "Parte 3 · Espejo" in t:
        r += ["espelho", "quien_eres"]  # mostra as gravações anteriores de «¿Quién eres?» lado a lado
    if t in ("Desafio da Ampliação · Parte 1 · Oral", "Desafio Final · Parte 1 · Oral"):
        r.append("devolutiva")  # o comentário desta parte é a devolutiva: abre o que vem depois
    if t == "Desafio Final · Parte 1 · Oral":
        r.append("certificado")  # a devolutiva emite o certificado de conclusão
    if it["tipo"] == "video" and (t.startswith("Vídeo · Fechamento da Ampliação") or t.startswith("Vídeo · Encerramento do Espanhol Chave")):
        r.append("apos_devolutiva")
    if t == "Entregar o Checkpoint do Módulo 5":
        r.append("checkpoint_m5")  # o texto volta na Missão de destaque do Módulo 9
    if it["tipo"] == "missao" and "Mi texto del Módulo 5" in t:
        r.append("reescrever_m5")
    if t == "Entregar o Checkpoint do Módulo 12":
        r.append("plano_estudo")  # fica no perfil do aluno, para a equipe
    if n == 9 and fase <= 1:
        r.append("abre_na_entrega")  # abertura do Aprofundamento e Aula 1 abrem com a entrega do Desafio da Ampliação
    if it["tipo"] == "video" and n >= 9:
        r.append("legenda")  # vídeos do Aprofundamento: em espanhol, com legenda em português
    return r


m = {"t": mod["titulo"], "d": mod["descricao"], "c": mod["capa"], "f": [
    {"t": f["titulo"], "i": [[it["tipo"], it["titulo"], it.get("url"), it.get("enunciado"), it.get("entrega"), bool(it.get("conclui_modulo")), it.get("conversa"), recursos(it, fi)] for it in f["itens"]]}
    for fi, f in enumerate(mod["fases"])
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
      insert into materiais(materia_id, fase_id, tipo, titulo, url, conteudo_html, entrega, conclui_modulo, ordem, idioma, visivel_todos, conversa, recursos)
      values (mid, fid, it->>0, it->>1, it->>2, it->>3, it->>4, (it->>5)::boolean, oi, 'espanhol', false,
              case when jsonb_typeof(it->6) = 'object' then it->6 else null end,
              coalesce(array(select jsonb_array_elements_text(it->7)), '{{}}')) returning id into matid;
      insert into material_turmas(material_id, turma_id) values (matid, prog);
    end loop;
  end loop;
end $$;""")
