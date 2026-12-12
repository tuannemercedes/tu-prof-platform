"""Gera as páginas do Inglês Chave em public/ingles-chave/ e a lista de áudios para a Azure
(scripts/audio/ingles-chave.json). Usa o mesmo motor das páginas do Espanhol Chave
(public/chave/assets), com o topo, as pastas e as vozes do inglês.

Uso: python3 scripts/ingles-chave/gerar_ingles.py
Depois: python3 scripts/ingles-chave/sql_modulo.py 0 > supabase/exemplos/ingles-chave-comece.sql
"""
import hashlib, json, os, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, os.path.join(RAIZ, "scripts", "chave"))
import gerar as G  # noqa: E402  (motor do Espanhol Chave)

PUB = os.path.join(RAIZ, "public")
PEDIDOS = {}  # caminho -> (voz, texto)

# Vozes dos personagens (fio narrativo de 10/12/2026). Escolhidas pela Tuanne em 11/12: Jenny e Brian (EUA), Sonia (Reino Unido),
# Clara (Canadá), Natasha (Austrália), Neerja (Índia), Abeo (Nigéria). Ryan (Oliver) e Emma (Andrea) seguem provisórias;
# ao trocar uma voz aqui, o gerador da Azure refaz os áudios.
VOZES = {
    "narradora": "en-US-JennyNeural",  # narradora da Tu Prof, americana neutra (escolhida em 11/12)
    "sarah": "en-CA-ClaraNeural",      # canadense, gestora
    "dan": "en-US-BrianNeural",        # americano de Chicago, rápido
    "priya": "en-IN-NeerjaNeural",     # indiana, dados
    "oliver": "en-GB-RyanNeural",      # britânico, VP de Estratégia
    "emeka": "en-NG-AbeoNeural",       # nigeriano, Customer Success
    "chloe": "en-AU-NatashaNeural",    # australiana, design
    "andrea": "en-US-EmmaNeural",      # mexicana, não nativa (a Azure não tem inglês com sotaque mexicano)
    "servico": "en-CA-LiamNeural",      # personagens de serviço sem nome em Toronto (recepção, balcão, loja, rua)
    "bruno": "pt-BR-MacerioMultilingualNeural",  # brasileiro falando inglês (provisória: voz multilíngue brasileira)
    "caio": "pt-BR-MacerioMultilingualNeural",   # brasileiro, dados (mesma voz do Bruno em outro tom; provisória)
}
TOM = {"caio": "-9%"}  # só para diferenciar vozes repetidas; quem não está aqui não muda
VELOCIDADE = {"dan": "0%"}  # o Dan fala rápido; os outros, um pouco mais devagar

G.TOPO = G.TOPO.replace('lang="es"', 'lang="en"').replace("Espanhol Chave", "Inglês Chave").replace("chave.css?v=7", "chave.css?v=8")
G.FIM = G.FIM.replace("chave.js?v=7", "chave.js?v=8")


def salvar(rel, conteudo):
    destino = os.path.join(PUB, "ingles-chave", rel)
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    with open(destino, "w") as f:
        f.write(conteudo)
    return f"/ingles-chave/{rel}"


def para_falar(texto):
    t = texto.replace("«", "").replace("»", "").replace("___", "")
    t = re.sub(r"\s*\([^)]*\)", "", t)
    t = re.sub(r"(\d)\s*%", r"\1 percent", t)
    t = re.sub(r"\s{2,}", " ", t).strip()
    if t and t[-1] not in ".?!":
        t += "."
    return t


def audio(texto, voz="narradora"):
    h = hashlib.sha1(f"en|{voz}|{texto}".encode()).hexdigest()[:16]
    caminho = f"/audio/ingles-chave/{h}.mp3"
    PEDIDOS[caminho] = (voz, texto)
    return caminho


G.salvar = salvar
G.audio = audio


def pedidos_azure(saida=os.path.join(RAIZ, "scripts", "audio", "ingles-chave.json")):
    lista = [
        dict({"arquivo": "public" + c, "voz": VOZES[v], "texto": para_falar(t), "velocidade": VELOCIDADE.get(v, "-4%")}, **({"tom": TOM[v]} if v in TOM else {}))
        for c, (v, t) in sorted(PEDIDOS.items())
    ]
    json.dump(lista, open(saida, "w"), ensure_ascii=False, indent=0)
    print("pedidos para a Azure:", len(lista))




# ---------------------------------------------------------------- aulas do Inglês Chave
import html as _html  # noqa: E402

from base import missao, video  # noqa: E402


def livre(p, m, e="", ph=None):
    """«No seu trabalho»: resposta aberta, comparada com o modelo (sem nota)."""
    it = {"t": "livre", "p": p, "m": m, "e": e, "tag": "resposta aberta"}
    if ph:
        it["ph"] = ph
    return it


def falar(p, m, e=""):
    """Exercício «Gravar» do roteiro: o aluno fala em voz alta e compara com o modelo. A gravação de verdade é a Missão."""
    return {"t": "livre", "p": p, "m": m, "e": e, "falar": True, "tag": "fale em voz alta"}


def cena_html(falas, narracao=None):
    """falas: [(quem, fala)]. Diálogo da cena, como texto (o vídeo dramatiza)."""
    linhas = "".join(f'<p><b>{_html.escape(q)}:</b> <span style="font-weight:400">{_html.escape(f)}</span></p>' for q, f in falas)
    nar = f'<p class="nota" style="margin:0 0 8px">{_html.escape(narracao)}</p>' if narracao else ""
    return f'<div class="card">{nar}{linhas}</div>'


def banco_tabela(entradas, voz="narradora"):
    """entradas: [(expressão, português, exemplo)]. Toque no exemplo para ouvir."""
    trs = "".join(
        f'<tr><td><b>{_html.escape(x)}</b></td><td>{_html.escape(pt)}</td>'
        f'<td><span class="banco"><button type="button" data-src="{audio(ex, voz)}">{_html.escape(ex)} <i>▶</i></button></span></td></tr>'
        for x, pt, ex in entradas
    )
    return f'<div class="card"><table><tr><th>Expressão</th><th>Em português</th><th>Exemplo (toque para ouvir)</th></tr>{trs}</table></div>'


def montar_aula(mod, a, rodape, sub_historia):
    """a: n, titulo, lead, objetivo, atalho (tipo, texto), armadilha, cena, cena_nar, explicacao [parágrafos],
    historia, trabalho, missao (título, texto), prof (título, texto), banco [(x, pt, ex)], entrega, destaque."""
    pasta, n = f"m{mod}", a["n"]
    secoes = [
        {"titulo": "Na história", "sub": sub_historia, "itens": a["historia"]},
        {"titulo": "No seu trabalho", "sub": "As mesmas estruturas na sua vida profissional. Escreva ou fale, compare com o modelo e ajuste.", "itens": a["trabalho"]},
    ]
    url_ex, total = G.pagina_exercicios(f"{pasta}/a{n:02d}-exercicios.html", f"Módulo {mod} · Aula {n} · Exercícios", a["titulo"], a["lead"], secoes, rodape)
    tipo, atalho = a["atalho"]
    expl = "".join(f"<p>{x}</p>" for x in a["explicacao"])
    destaque = " · destaque do módulo" if a.get("destaque") else ""
    partes = [
        f'<div class="card"><p class="k">Objetivo da aula</p><p style="margin:0">{a["objetivo"]}</p></div>',
        f'<div class="card dark"><p class="k">Atalho Chave · {tipo}</p><h3 style="margin:0">{atalho}</h3></div>',
        "<h2>A cena</h2>", cena_html(a["cena"], a.get("cena_nar")),
        f'<h2>A explicação</h2><div class="card">{expl}</div>',
        f'<div class="card"><p class="k">Armadilha do brasileiro</p><p style="margin:0">{a["armadilha"]}</p></div>',
        "<h2>Banco Chave<small>As expressões da aula. Toque no exemplo para ouvir e repita em voz alta.</small></h2>", banco_tabela(a["banco"]),
        f'<div class="missao"><p class="k">Missão Chave · 24 horas{destaque}</p><h3>{a["missao"][0]}</h3><p>{a["missao"][1]}</p></div>',
        f'<div class="card dark"><p class="k">Versão profissional</p><h3>{a["prof"][0]}</h3><p style="margin:0">{a["prof"][1]}</p></div>',
    ]
    url_ficha = G.pagina_livre(f"{pasta}/a{n:02d}-ficha.html", f"Módulo {mod} · Aula {n} · Ficha e Missão", a["titulo"], "", "".join(partes), rodape)
    m = missao(f"Missão Chave · {a['missao'][0]}", a["missao"][1], a["prof"], a.get("entrega", "audio_texto"))
    if a.get("destaque"):
        m["destaque"] = True
    return {
        "titulo": f"Aula {n} · {a['titulo']}",
        "itens": [
            video(f"Vídeo · {a['titulo']}"),
            {"tipo": "html", "titulo": f"Exercícios ({total})", "url": url_ex, "exercicios": total},
            {"tipo": "html", "titulo": "Ficha, Banco Chave e Missão", "url": url_ficha},
            m,
        ],
    }
