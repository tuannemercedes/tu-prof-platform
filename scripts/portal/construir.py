"""Gera as páginas do Portal (kit da situação, exercícios, ritos) em public/portal/
e os áudios das cenas, reaproveitando o motor das páginas do Espanhol Chave.
Também escreve scripts/portal/estrutura.json, usado para criar os módulos no banco.

Uso: python3 scripts/portal/construir.py [--sem-audio]
"""
import html, json, os, subprocess, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, os.path.join(RAIZ, "scripts", "chave"))
sys.path.insert(0, AQUI)

import gerar as G  # motor do Chave: exercícios, páginas livres, áudios

G.VOZES["es3"] = ("es_ES-sharvard-medium", 0)
G.VOZES.setdefault("mx_m2", ("es_ES-davefx-medium", None))
G.VOZES.setdefault("pe_m", ("es_MX-ald-medium", None))
G.TOPO = G.TOPO.replace("<span>Espanhol Chave</span>", "<span>O Portal</span>")
# (mesma versão de css/js do Chave)


def salvar(rel, conteudo):
    if idioma_da_pasta(rel) == "es":
        # Interface em espanhol: o motor de exercícios lê data-ui; os textos fixos da página são trocados aqui.
        conteudo = conteudo.replace('<html lang="es">', '<html lang="es" data-ui="es">', 1)
        for pt, es in [("<p class=\"k\">Resultado</p>", "<p class=\"k\">Resultado</p>"),
                       (">Refazer os que errei<", ">Rehacer las que fallé<"), (">Refazer tudo<", ">Rehacer todo<")]:
            conteudo = conteudo.replace(pt, es)
    destino = os.path.join(G.PUB, "portal", rel)
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    with open(destino, "w") as f:
        f.write(conteudo)
    return f"/portal/{rel}"


def idioma_da_pasta(rel):
    return "es" if rel.split("/")[0] in ("cap3", "cap4") else "pt"


G.salvar = salvar
esc = G.esc
audio = G.audio

# Vozes dos personagens do universo dos casos.
VOZ = {
    "Ana": "mx", "Paulo": "es2", "Jorge": "mx2", "Sofía": "mx_f2", "Francisca": "cl", "Rosa": "pe",
    "Martín": "ar_m", "Camila": "ar", "Camilo": "co_m", "Lucía": "es", "Marcela": "co", "Ignacio": "co_m",
    "Mesero": "mx_m2", "Ricardo": "es3", "Diego": "pe_m", "Javier": "es2", "Carmen": "us_f", "Andrés": "us_m", "Sergio": "pe_m", "Ana · versión 1": "mx", "Ana · versión 2": "mx",
}
EMPRESA = {
    "Ana": "Vértice", "Paulo": "Vértice", "Jorge": "Grupo Altamira", "Sofía": "Grupo Altamira",
    "Francisca": "Logística Andes", "Rosa": "Distribuidora Pacífico", "Martín": "Banco Rioplata",
    "Camila": "Banco Rioplata", "Camilo": "Cafés del Sur", "Lucía": "Ibérica Consultores",
    "Marcela": "Transportes Paredes", "Ignacio": "Transportes Paredes",
    "Mesero": "restaurante", "Ricardo": "Vértice", "Diego": "Vértice Lima", "Javier": "Ibérica Consultores", "Carmen": "multinacional", "Andrés": "banco", "Sergio": "Vértice Lima",
    "Ana · versión 1": "Vértice", "Ana · versión 2": "Vértice",
}

# Do Capítulo III em diante, a página inteira fala espanhol (o português fica só nas notas de erros).
TEXTOS = {
    "pt": {"cena": "A cena-modelo", "cena_sub": "Ouça a cena inteira e depois fala por fala. Toque de novo para pausar.", "ouvir": "▶ Ouvir a cena inteira",
           "trad": "Ver a tradução", "expr": "As seis expressões-chave", "expr_sub": "Toque para ouvir e repita em voz alta.", "erros": "Os erros do brasileiro",
           "obj": "Objetivo da semana", "repare": "Repare", "encontro": "Para o encontro", "revisao": "Revisão e extra", "chave": "No Espanhol Chave:",
           "extra": "Extra:", "lead_ex": "Antes do encontro: a cena, as expressões e os erros da semana. Leva uns 15 minutos.", "ex": "Exercícios",
           "kit": "O Portal · Kit da situação"},
    "es": {"cena": "La escena modelo", "cena_sub": "Escucha la escena completa y después frase por frase. Toca otra vez para pausar.", "ouvir": "▶ Escuchar la escena completa",
           "trad": "Ver la traducción al portugués", "expr": "Las seis expresiones clave", "expr_sub": "Toca para escuchar y repite en voz alta.", "erros": "Los errores del brasileño",
           "obj": "Objetivo de la semana", "repare": "Fíjate", "encontro": "Para el encuentro", "revisao": "Repaso y extra", "chave": "En el Espanhol Chave:",
           "extra": "Extra:", "lead_ex": "Antes del encuentro: la escena, las expresiones y los errores de la semana. Unos 20 minutos.", "ex": "Ejercicios",
           "kit": "O Portal · Kit de la situación"},
}


def idioma(n):
    return "es" if n >= 27 else "pt"
CENAS = {}  # caminho do áudio da cena inteira -> lista de áudios das falas


def cena_html(rel_base, contexto, falas, traducao, L=TEXTOS["pt"]):
    """falas: [(personagem, texto)]. traducao: [texto em PT], na mesma ordem."""
    srcs = [audio(t, VOZ[p]) for p, t in falas]
    inteira = f"/audio/chave/cena-portal-{rel_base.replace('/', '-')}.mp3"
    CENAS[inteira] = srcs
    linhas = "".join(
        f'<div class="fala"><button type="button" class="ouvir" data-ouvir="{s}" aria-label="Ouvir">▶</button>'
        f'<div><span class="quem">{esc(p)} <i>{EMPRESA[p]}</i></span><span class="es">{esc(t)}</span></div></div>'
        for (p, t), s in zip(falas, srcs)
    )
    trad = "".join(f"<li><b>{esc(p)}:</b> {esc(pt)}</li>" for (p, _), pt in zip(falas, traducao or []))
    detalhes = f'<details><summary>{L["trad"]}</summary><ul class="lista">{trad}</ul></details>' if traducao else ""
    return (
        f'<h2>{L["cena"]}<small>{L["cena_sub"]}</small></h2>'
        f'<div class="card cena"><p class="ctx">{contexto}</p>'
        f'<button type="button" class="bt ouro" data-ouvir="{inteira}">{L["ouvir"]}</button>'
        f'<div class="falas">{linhas}</div>'
        f'{detalhes}</div>'
    )


def expressoes_html(itens, L=TEXTOS["pt"]):
    """itens: [(expressão, explicação em PT)]."""
    li = "".join(
        f'<div class="expr"><button type="button" class="ouvir" data-ouvir="{audio(e)}" aria-label="Ouvir">▶</button>'
        f'<div><span class="es">{esc(e)}</span><span class="pt">{x}</span></div></div>'
        for e, x in itens
    )
    return f'<h2>{L["expr"]}<small>{L["expr_sub"]}</small></h2><div class="card">{li}</div>'


def erros_html(itens, L=TEXTOS["pt"]):
    """itens: [(errado, certo, por quê)]."""
    li = "".join(f"<li><s>{esc(a)}</s> → <b>{esc(b)}</b><br><span class=\"pt\">{x}</span></li>" for a, b, x in itens)
    return f'<h2>{L["erros"]}</h2><div class="card"><ul class="lista erros">{li}</ul></div>'


def capitulo(n):
    """Pasta e rótulo do capítulo de uma semana."""
    if n <= 12:
        return "cap1", "Capítulo I · Expresar"
    if n <= 26:
        return "cap2", "Capítulo II · Conectar"
    if n <= 39:
        return "cap3", "Capítulo III · Posicionar"
    return "cap4", "Capítulo IV · Actuar"


def kit(sem):
    """Página do kit da situação de uma semana."""
    n = sem["n"]
    pasta, rotulo = capitulo(n)
    L = TEXTOS[idioma(n)]
    if sem.get("cena"):
        cena = cena_html(f"s{n:02d}", sem["contexto"], sem["cena"], sem.get("traducao"), L)
    else:  # semanas sem cena falada (e-mails, chats): o material aparece na tela
        cena = sem["cena_html"].replace("</h2>", f'</h2><div class="card cena"><p class="ctx" style="margin:0">{sem["contexto"]}</p></div>', 1)
    corpo = (
        f'<div class="card dark"><p class="k">{L["obj"]}</p><p style="margin:0">{sem["obj"]}</p></div>'
        + cena
        + (f'<div class="card"><p class="k">{L["repare"]}</p>{"".join(f"<p>{x}</p>" for x in sem["repare"])}</div>' if sem.get("repare") else "")
        + expressoes_html(sem["expr"], L)
        + erros_html(sem["erros"], L)
        + '<div class="grid2">'
        + f'<div class="missao"><p class="k">{L["encontro"]}</p><p style="margin:0">{sem["encontro"]}</p></div>'
        + f'<div class="card"><p class="k">{L["revisao"]}</p><p><b>{L["chave"]}</b> {sem["chave"]}</p><p style="margin:0"><b>{L["extra"]}</b> {sem["extra"]}</p></div>'
        + "</div>"
    )
    return G.pagina_livre(
        f"{pasta}/s{n:02d}-kit.html",
        f"Semana {n} · {rotulo}",
        f'{sem["es"]}',
        sem["pt"],
        corpo,
        L["kit"],
    )


def exercicios(sem):
    n = sem["n"]
    L = TEXTOS[idioma(n)]
    url, total = G.pagina_exercicios(
        f"{capitulo(n)[0]}/s{n:02d}-exercicios.html",
        f"Semana {n} · {L['ex']}",
        sem["es"],
        L["lead_ex"],
        sem["ex"],
        "O Portal · Exercícios",
    )
    return url, total


def gerar_cenas():
    """Junta as falas de cada cena num áudio só, com uma pausa curta entre elas."""
    feitos = 0
    for caminho, srcs in CENAS.items():
        destino = os.path.join(G.PUB, caminho.lstrip("/"))
        if os.path.exists(destino):
            continue
        lista = "/tmp/cena-lista.txt"
        silencio = "/tmp/cena-pausa.mp3"
        if not os.path.exists(silencio):
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "lavfi", "-i", "anullsrc=r=22050:cl=mono", "-t", "0.6",
                            "-codec:a", "libmp3lame", "-b:a", "48k", silencio], check=True)
        with open(lista, "w") as f:
            for i, s in enumerate(srcs):
                if i:
                    f.write(f"file '{silencio}'\n")
                f.write(f"file '{os.path.join(G.PUB, s.lstrip('/'))}'\n")
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", lista,
                        "-ac", "1", "-ar", "22050", "-codec:a", "libmp3lame", "-b:a", "48k", destino], check=True)
        feitos += 1
    print("cenas novas:", feitos, "· total:", len(CENAS))


if __name__ == "__main__":
    import atrio, cap1, cap2, cap3, cap4

    estrutura = [atrio.gerar(), cap1.gerar(), cap2.gerar(), cap3.gerar(), cap4.gerar()]
    json.dump(estrutura, open(os.path.join(AQUI, "estrutura.json"), "w"), ensure_ascii=False, indent=1)
    n_ex = sum(it.get("exercicios", 0) for m in estrutura for f in m["fases"] for it in f["itens"])
    n_it = sum(len(f["itens"]) for m in estrutura for f in m["fases"])
    print("módulos:", len(estrutura), "· itens:", n_it, "· exercícios:", n_ex)
    if "--sem-audio" not in sys.argv:
        import construir as C  # o mesmo módulo que as páginas usaram para registrar as cenas

        G.gerar_audios()
        C.gerar_cenas()
    if "--azure" in sys.argv:
        import construir as C

        G.pedidos_azure(C.CENAS)
