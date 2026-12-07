"""Monta scripts/audio/pedidos.json com TODOS os áudios (Espanhol Chave e Portal), para o
gerador da Azure no GitHub Actions. Rode depois de mudar textos ou criar páginas novas:

    python3 scripts/audio/montar_pedidos.py
"""
import os, runpy, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(RAIZ)
sys.path.insert(0, "scripts/chave")
sys.path.insert(0, "scripts/portal")
sys.argv = ["montar_pedidos", "--sem-audio"]
import gerar as G  # noqa: E402

runpy.run_path("scripts/chave/gerar.py", run_name="__main__")
runpy.run_path("scripts/portal/construir.py", run_name="__main__")
import construir as C  # noqa: E402

saida = "scripts/audio/pedidos.json"
if os.path.exists(saida):
    os.remove(saida)  # recomeça do zero: só o que as páginas usam hoje
G.pedidos_azure(C.CENAS, saida)
