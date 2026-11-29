"""Fichas dos encontros do Clube do Prof (public/clube/<idioma>/) e o SQL dos temas.

Uso: python3 scripts/clube/construir.py [--sem-audio]
"""
import json, os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, os.path.join(RAIZ, "scripts", "chave"))
sys.path.insert(0, AQUI)

import gerar as G  # motor das páginas do Chave
from temas_espanhol import TEMAS

G.TOPO = G.TOPO.replace("<span>Espanhol Chave</span>", "<span>Clube do Prof</span>")
esc = G.esc


def salvar(rel, conteudo):
    destino = os.path.join(G.PUB, "clube", rel)
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    with open(destino, "w") as f:
        f.write(conteudo)
    return f"/clube/{rel}"


G.salvar = salvar


def linha_audio(es, pt, voz="mx"):
    return (
        f'<div class="expr"><button type="button" class="ouvir" data-ouvir="{G.audio(es, voz)}" aria-label="Ouvir">▶</button>'
        f'<div><span class="es">{esc(es)}</span><span class="pt">{pt}</span></div></div>'
    )


def ficha(n, t):
    perguntas = lambda lista: "".join(f'<li class="es">{esc(p)}</li>' for p in lista)
    erros = "".join(f"<li><s>{esc(a)}</s> → <b>{esc(b)}</b><br><span class=\"pt\">{x}</span></li>" for a, b, x in t["erros"])
    corpo = (
        f'<div class="card dark"><p class="k">Para abrir a conversa</p><p class="es" style="margin:0;font-size:19px;color:#fff">{esc(t["abre"])}</p></div>'
        + '<h2>Vocabulário<small>Toque para ouvir e repita em voz alta.</small></h2>'
        + '<div class="card">' + "".join(linha_audio(es, pt) for es, pt in t["vocab"]) + "</div>"
        + '<h2>Expressões para a conversa</h2>'
        + '<div class="card">' + "".join(linha_audio(es, pt) for es, pt in t["expr"]) + "</div>"
        + '<h2>As perguntas do encontro<small>Escolha as suas. Não precisa responder todas.</small></h2>'
        + '<div class="grid2">'
        + f'<div class="card"><p class="k">Para começar</p><ul class="lista">{perguntas(t["facil"])}</ul></div>'
        + f'<div class="card"><p class="k">Para ir mais fundo</p><ul class="lista">{perguntas(t["fundo"])}</ul></div>'
        + "</div>"
        + f'<h2>Os erros do brasileiro</h2><div class="card"><ul class="lista erros">{erros}</ul></div>'
        + f'<div class="missao"><p class="k">Antes do encontro · 10 minutos</p><p style="margin:0">{t["prepara"]}</p></div>'
        + '<p class="nota">No encontro, ninguém corrige você no meio da frase: o facilitador anota e, no fim, comenta as frases mais comuns, sem nomes.</p>'
    )
    data = G.esc(t["data"][8:10] + "/" + t["data"][5:7])
    return G.pagina_livre(
        f"espanhol/{n:02d}-{t['slug']}.html",
        f"Clube do Prof · Encontro {n} · {data}",
        t["es"],
        t["pt"],
        corpo,
        "Clube do Prof · Ficha do encontro",
    )


def main():
    linhas = []
    for n, t in enumerate(TEMAS, 1):
        url = ficha(n, t)
        linhas.append({"data": t["data"], "tema": t["es"], "descricao": t["pt"], "ficha_url": url})
    json.dump(linhas, open(os.path.join(AQUI, "temas_espanhol.json"), "w"), ensure_ascii=False, indent=1)
    print("fichas:", len(linhas))
    if "--sem-audio" not in sys.argv:
        G.gerar_audios()


if __name__ == "__main__":
    main()
