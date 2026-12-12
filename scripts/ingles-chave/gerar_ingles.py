"""Gera as páginas do Inglês Chave e a lista de áudios. Uso: python3 scripts/ingles-chave/gerar_ingles.py"""
import json, os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import motor_ingles as M  # noqa: E402
import comece_ingles  # noqa: E402
import modulo1_ingles  # noqa: E402
import modulo2_ingles  # noqa: E402
import modulo3_ingles  # noqa: E402
import modulo4_ingles  # noqa: E402
import modulo5_ingles  # noqa: E402
import modulo6_ingles  # noqa: E402
import modulo7_ingles  # noqa: E402

estrutura = [comece_ingles.gerar(), modulo1_ingles.gerar(), modulo2_ingles.gerar(), modulo3_ingles.gerar(), modulo4_ingles.gerar(), modulo5_ingles.gerar(), modulo6_ingles.gerar(), modulo7_ingles.gerar()]
json.dump(estrutura, open(os.path.join(AQUI, "estrutura.json"), "w"), ensure_ascii=False, indent=1)
n_ex = sum(it.get("exercicios", 0) for m in estrutura for f in m["fases"] for it in f["itens"])
n_it = sum(len(f["itens"]) for m in estrutura for f in m["fases"])
print("módulos:", len(estrutura), "· itens:", n_it, "· questões:", n_ex)
M.pedidos_azure()
