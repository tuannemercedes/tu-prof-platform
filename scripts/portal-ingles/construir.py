"""Gera as páginas do «O Portal · Inglês» em public/portal-ingles/ e a lista de áudios para a Azure
(scripts/audio/portal-ingles.json), a partir de scripts/portal-ingles/semanas.json (extraído dos roteiros
do Documento 3 com extrair.py). Usa o motor das páginas do Chave (public/chave/assets).

Decisões da Tuanne para a plataforma (11/12/2026):
- área do kit em abas na página (o aluno escolhe uma vez e a página lembra; pode trocar);
- Listening Lab: a cena em três versões, cada uma lida por uma voz (a 1 mais devagar), 5 perguntas de múltipla
  escolha (a resposta do roteiro é a certa; as erradas estão em alternativas.py) e a transcrição depois;
- leituras: tradução livre no Capítulo I; do Capítulo II em diante, abre depois das tarefas.

Uso: python3 scripts/portal-ingles/construir.py
Depois: python3 scripts/portal-ingles/sql_capitulo.py 0 > supabase/exemplos/portal-ingles-atrium.sql (1 = Express, 2 = Connect)
"""
import hashlib, html, json, os, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, os.path.join(RAIZ, "scripts", "chave"))
sys.path.insert(0, AQUI)
import gerar as G  # noqa: E402
from base import mc, missao, video  # noqa: E402
from alternativas import ERRADAS  # noqa: E402

PUB = os.path.join(RAIZ, "public")
esc = html.escape
DADOS = json.load(open(os.path.join(AQUI, "semanas.json")))
SEM = {s["id"]: s for s in DADOS["semanas"]}

# ---------------------------------------------------------------- vozes (provisórias; a Tuanne pode trocar)
# Regra do Documento 2: onde não há voz com o sotaque certo (holandês, alemão, japonês, mexicano falando inglês),
# voz neutra, sem imitar sotaque. Os brasileiros usam as vozes multilíngues brasileiras da Azure.
VOZES = {
    "narradora": ("en-US-JennyNeural", "-4%", None),
    "lívia": ("pt-BR-ThalitaMultilingualNeural", "-2%", None),
    "paula": ("pt-BR-ThalitaMultilingualNeural", "-6%", "-7%"),
    "rodrigo": ("pt-BR-MacerioMultilingualNeural", "-2%", None),
    "henrique": ("pt-BR-MacerioMultilingualNeural", "-6%", "-8%"),
    "pieter": ("en-US-DavisNeural", "-2%", None),
    "megan": ("en-US-AvaNeural", "+4%", None),
    "james": ("en-GB-ThomasNeural", "-4%", None),
    "arjun": ("en-IN-PrabhatNeural", "-2%", None),
    "funmi": ("en-NG-EzinneNeural", "0%", None),
    "kemi": ("en-NG-EzinneNeural", "-4%", "-8%"),
    "haruka": ("en-US-MichelleNeural", "-6%", None),
    "lukas": ("en-US-ChristopherNeural", "-4%", None),
    "valentina": ("en-US-NancyNeural", "-2%", None),
    "olivia": ("en-GB-LibbyNeural", "-2%", None),
    "dana": ("en-US-AriaNeural", "+3%", None),
    "vikram": ("en-IN-AaravNeural", "-2%", None),
    "anika": ("en-US-JaneNeural", "-4%", None),
    "beatriz": ("pt-BR-ThalitaMultilingualNeural", "-2%", "+6%"),
    "mateus": ("pt-BR-MacerioMultilingualNeural", "0%", "+6%"),
}
RITMO = {"moderada": "-14%", "natural": "0%", "rápida": "+6%"}
PEDIDOS = {}  # caminho -> pedido da Azure


def para_falar(t):
    t = t.replace("«", "").replace("»", "").replace("…", "...")
    t = re.sub(r"[\U0001F300-\U0001FAFF\u2600-\u27BF\u2B50\u2B55\u23E9-\u23FF\uFE0F]", "", t)
    t = t.replace("@", "").replace("#", "")
    t = re.sub(r"\s{2,}", " ", t).strip()
    if t and t[-1] not in ".?!":
        t += "."
    return t


def chave_voz(quem):
    return re.sub(r"\s*\(.*$", "", quem).strip().lower()


def audio(texto, voz="narradora", velocidade=None):
    nome, vel, tom = VOZES[voz]
    vel = velocidade or vel
    h = hashlib.sha1(f"pi|{voz}|{vel}|{texto}".encode()).hexdigest()[:16]
    caminho = f"/audio/portal-ingles/{h}.mp3"
    p = {"arquivo": "public" + caminho, "voz": nome, "texto": para_falar(texto), "velocidade": vel}
    if tom:
        p["tom"] = tom
    PEDIDOS[caminho] = p
    return caminho


def juntar(caminho, partes):
    PEDIDOS[caminho] = {"arquivo": "public" + caminho, "juntar": ["public" + s for s in partes]}
    return caminho


def salvar(rel, conteudo):
    destino = os.path.join(PUB, "portal-ingles", rel)
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    with open(destino, "w") as f:
        f.write(conteudo)
    return f"/portal-ingles/{rel}"


G.salvar = salvar
G.audio = lambda texto, voz="narradora": audio(texto, voz)
G.TOPO = (G.TOPO.replace('lang="es"', 'lang="en"').replace("<span>Espanhol Chave</span>", "<span>O Portal · Inglês</span>")
          .replace("chave.css?v=7", "chave.css?v=9"))
G.FIM = G.FIM.replace("chave.js?v=7", "chave.js?v=9")

ESTILO = """<style>
.abas{display:flex;flex-wrap:wrap;gap:6px;margin:6px 0 12px}
.abas button{font:inherit;font-size:14px;border:1px solid #d6cab2;background:#fff;border-radius:999px;padding:7px 13px;cursor:pointer}
.abas button.on{background:var(--noite);border-color:var(--noite);color:#fff}
.degrau{display:grid;grid-template-columns:120px minmax(0,1fr) minmax(0,.6fr);gap:4px 12px;padding:9px 0;border-bottom:1px solid var(--linha);font-size:15.5px;align-items:start}
.degrau .n{font-size:12px;font-weight:700;letter-spacing:.04em;color:var(--ourot);padding-top:3px}
.degrau .c{font-size:13.5px;color:var(--suave);padding-top:2px}
.degrau.ruim{background:#fbf1ee;border-radius:8px;padding:9px 8px}.degrau.ruim s{color:var(--no)}
.degrau .ouvir{margin:0 6px 0 0;padding:3px 8px;font-size:12px}
@media (max-width:640px){.degrau{grid-template-columns:minmax(0,1fr)}.degrau .n,.degrau .c{padding-top:0}}
.fala .es{font-weight:400}
.termos{display:flex;flex-wrap:wrap;gap:6px}
.termos button{font:inherit;font-size:14px;border:1px solid #d6cab2;background:#fff;border-radius:9px;padding:5px 10px;cursor:pointer}
.msg{white-space:pre-wrap;background:#fff;border:1px solid var(--linha);border-radius:12px;padding:12px 14px;font-size:15px}
.leitura .msg{font-size:15.5px;line-height:1.6}
.trad[hidden]{display:none}
.vozes{display:flex;flex-wrap:wrap;gap:8px;margin:8px 0}
</style>"""

SCRIPT_ABAS = """<script>(function(){var k="tp-portal-ingles-area",a=null;try{a=localStorage.getItem(k)}catch(e){}
var bs=[].slice.call(document.querySelectorAll("[data-aba]"));if(!bs.length)return;
function on(x){bs.forEach(function(b){b.classList.toggle("on",b.dataset.aba===x)});
[].forEach.call(document.querySelectorAll("[data-area]"),function(s){s.hidden=s.dataset.area!==x});try{localStorage.setItem(k,x)}catch(e){}}
bs.forEach(function(b){b.addEventListener("click",function(){on(b.dataset.aba)})});
on(a&&bs.some(function(b){return b.dataset.aba===a})?a:bs[0].dataset.aba);
[].forEach.call(document.querySelectorAll("[data-libera]"),function(b){b.addEventListener("click",function(){
var t=document.getElementById(b.dataset.libera);if(t){t.hidden=false;b.hidden=true}})});})();</script>"""

AREAS = [("tec", "Tecnologia, Produto e UX", "Tecnologia"), ("mkt", "Marketing, Publicidade e Agência", "Marketing"),
         ("log", "Logística e Supply Chain", "Logística"), ("fin", "Finanças", "Finanças")]


def abas():
    return '<div class="abas">' + "".join(f'<button type="button" data-aba="{k}">{esc(n)}</button>' for k, n, _ in AREAS) + "</div>"


def escrita(quem):
    return quem.startswith("(") or any(x in quem for x in ("Slack", "e-mail", "versão"))


def cap(id_):
    n = int(re.match(r"\d+", id_).group())
    if id_ in ("0a", "0b"):
        return "atrium", "The Atrium", 0
    if n <= 12:
        return "express", "Capítulo I · Express", n
    if n <= 26:
        return "connect", "Capítulo II · Connect", n
    if n <= 39:
        return "position", "Capítulo III · Position", n
    return "act", "Capítulo IV · Act", n


# ---------------------------------------------------------------- partes da semana
def cena_html(s, pasta):
    falas, srcs = [], []
    linhas = []
    for quem, fala in s["cena"]:
        if not quem and "corte" in fala:
            linhas.append(f'<p class="k" style="margin:14px 0 4px">{esc(fala.replace("corte · ", "").capitalize())}</p>')
            continue
        v = chave_voz(quem) if quem and not quem.startswith("(") else None
        if escrita(quem) or not v or v not in VOZES:
            linhas.append(f'<div class="fala"><span></span><div><span class="quem">{esc(quem.strip("()"))}</span><div class="msg">{esc(fala)}</div></div></div>')
            continue
        src = audio(fala, v)
        srcs.append(src)
        linhas.append(f'<div class="fala"><button type="button" class="ouvir" data-ouvir="{src}" aria-label="Ouvir">▶</button>'
                      f'<div><span class="quem">{esc(quem)}</span><span class="es">{esc(fala)}</span></div></div>')
    inteira = juntar(f"/audio/portal-ingles/cena-{pasta}-s{s['id']}.mp3", srcs) if len(srcs) > 1 else (srcs[0] if srcs else None)
    botao = f'<button type="button" class="bt ouro" data-ouvir="{inteira}">▶ Ouvir a cena inteira</button>' if inteira else ""
    return ('<h2>A cena<small>Vozes de IA. Ouça a cena inteira e depois fala por fala. Toque de novo para pausar.</small></h2>'
            f'<div class="card cena">{botao}<div class="falas">{"".join(linhas)}</div></div>')


def escadas_html(s):
    blocos = []
    for e in s["escadas"]:
        linhas = []
        for d in e["degraus"]:
            if d["ruim"]:
                linhas.append(f'<div class="degrau ruim"><span class="n">{esc(d["nivel"])}</span><span class="x"><s>{esc(d["ex"])}</s></span><span class="c">{esc(d["ctx"])}</span></div>')
            else:
                linhas.append(f'<div class="degrau"><span class="n">{esc(d["nivel"])}</span><span class="x"><button type="button" class="ouvir" data-ouvir="{audio(d["ex"])}" aria-label="Ouvir">▶</button>'
                              f'{esc(d["ex"])}</span><span class="c">{esc(d["ctx"])}</span></div>')
        blocos.append(f'<p class="k" style="margin:16px 0 4px">{esc(e["funcao"])}</p>{"".join(linhas)}')
    return ('<h2>As escadas da semana<small>Três jeitos de dizer, do mais seguro ao mais elegante, e o que o brasileiro costuma dizer. Toque para ouvir.</small></h2>'
            f'<div class="card">{"".join(blocos)}</div>')


def kits_html(s):
    secs = []
    for (k, nome, _), linha in zip(AREAS, s["kits"]):
        termos = [t.strip() for t in re.split(r",\s*", linha[2]) if t.strip()]
        chips = "".join(f'<button type="button" data-ouvir="{audio(re.sub(r"\s*→.*$", "", t))}">{esc(t)} ▶</button>' for t in termos)
        secs.append(f'<div data-area="{k}"><p style="margin:0 0 10px"><b>A cena na sua área:</b> {esc(linha[1])}</p>'
                    f'<p class="k" style="margin:0 0 6px">Termos-chave</p><div class="termos">{chips}</div></div>')
    return ('<h2>Na sua área<small>Escolha a sua área uma vez: a página lembra. Pode trocar quando quiser.</small></h2>'
            f'<div class="card">{abas()}{"".join(secs)}</div>')


def kit(s, pasta, rotulo):
    corpo = (
        ESTILO
        + f'<div class="card dark"><p class="k">Habilidade da semana · {esc(s["habilidade"])}</p><p style="margin:0">{esc(s["intro"])}</p></div>'
        + cena_html(s, pasta)
        + escadas_html(s)
        + f'<div class="grid2"><div class="card"><p class="k">Armadilha do brasileiro</p><p style="margin:0">{esc(s["armadilha"])}</p></div>'
        + f'<div class="card"><p class="k">Clareza · 5 minutos</p><p style="margin:0">{esc(s["clareza"])}</p><p class="nota" style="margin:8px 0 0">Repita em voz alta, devagar e depois no seu ritmo.</p></div></div>'
        + kits_html(s)
        + f'<div class="card"><p class="k">No Encontro</p><p style="margin:0">{esc(s["encontro"])}</p></div>'
        + f'<div class="missao"><p class="k">Missão da semana</p><p style="margin:0">{esc(s["missao"])}</p></div>'
        + SCRIPT_ABAS
    )
    return G.pagina_livre(f"{pasta}/s{s['id']}-kit.html", f"Semana {s['id']} · {rotulo}", s["en"], s["pt"], corpo, "O Portal · Inglês · Kit da semana")


def vozes_do_lab(s):
    """«Voz 1: Pieter (voz neutra, moderada) · Voz 2: Funmi (nigeriana) · …» -> [(voz, ritmo, só a versão 2?)]"""
    out = []
    for i, parte in enumerate(s["listening"]["vozes"].split("·")):
        m = re.search(r"Voz \d:\s*([^\s(]+)([^()]*)(?:\(([^)]*)\))?", parte)
        nome, resto, attr = m.group(1), m.group(2) or "", (m.group(3) or "")
        ritmo = "moderada" if "moderada" in attr else "rápida" if "rápida" in attr else ("moderada" if i == 0 and "natural" not in attr else "natural")
        out.append((chave_voz(nome), ritmo, "versão 2" in resto + attr))
    return out


def listening(s, pasta, rotulo, chave):
    falas = [(q, f) for q, f in s["cena"] if q or "corte" not in f]
    versoes, botoes = [], []
    for i, (voz, ritmo, so_v2) in enumerate(vozes_do_lab(s), 1):
        # Cena com «corte · versão 2»: o Listening Lab usa só a versão boa, a que as perguntas comentam.
        idx = next((j for j, (q, f) in enumerate(s["cena"]) if not q and "corte" in f), None)
        texto = [(q, f) for q, f in s["cena"][idx + 1:]] if idx is not None else falas
        partes = [audio(f, voz, RITMO[ritmo]) for _, f in texto]
        src = juntar(f"/audio/portal-ingles/ll-{pasta}-s{s['id']}-v{i}.mp3", partes)
        nome = voz.capitalize() if voz != "lívia" else "Lívia"
        botoes.append(f'<button type="button" class="bt{" ouro" if i == 1 else " claro"}" data-ouvir="{src}">▶ Voz {i} · {esc(nome)} · {ritmo}</button>')
    perguntas = []
    for (q, certa), erradas in zip(s["listening"]["qa"], ERRADAS[s["id"]]):
        perguntas.append(mc(q, [certa] + erradas, 0, certa))
    transcr = "".join(f'<p style="margin:4px 0"><b>{esc(q.strip("()"))}:</b> {esc(f)}</p>' if q else f'<p class="k" style="margin:10px 0 2px">{esc(f)}</p>' for q, f in s["cena"])
    lead = ("A cena da semana em três vozes. Ouça a voz 1, mais devagar, e responda; depois confira com as vozes 2 e 3, no ritmo natural. "
            f'A transcrição abre quando você terminar as cinco perguntas.<span class="vozes">{"".join(botoes)}</span>'
            '<small style="display:block">Vozes de IA. Onde não há voz com o sotaque certo, a voz é neutra.</small>')
    secoes = [{"titulo": "As cinco perguntas", "sub": "O essencial, o detalhe, o tom, a expressão e o que fazer.", "itens": perguntas}]
    rel = f"{pasta}/s{s['id']}-listening.html"
    total = len(perguntas)
    corpo = (
        G.TOPO.format(titulo=esc(s["en"]), kicker=esc(f"Semana {s['id']} · Listening Lab"), lead=f'<p class="lead">{lead}</p>')
        + '<div id="exercicios"></div>'
        + '<div class="fim card" id="fim"><p class="k">Resultado</p><div class="grande">0/0</div><p></p>'
        + '<button class="bt claro" type="button" data-refazer-erros>Refazer os que errei</button> '
        + '<button class="bt" type="button" data-refazer>Refazer tudo</button></div>'
        + f'<div class="card" id="depois" hidden><p class="k">Transcrição</p>{transcr}</div>'
        + '<div class="placar" id="placar"><span></span><div class="barra"><i></i></div></div>'
        + G.FIM.format(rodape=esc("O Portal · Inglês · Listening Lab"), dados=json.dumps({"secoes": secoes, "mensagens": [
            "Perfeito. Agora leia a transcrição e ouça de novo as vozes 2 e 3.",
            "Muito bom. Confira na transcrição as que errou e ouça de novo a voz que mais te custou.",
            "Ouça de novo com a transcrição aberta e refaça as que errou. O ouvido se treina assim."]}, ensure_ascii=False).replace("</", "<\\/"))
    )
    return salvar(rel, corpo), total


def leituras(s, pasta, rotulo, n_cap):
    secs = []
    por_area = {l["area"]: l for l in s["leituras"]}
    for k, _, curto in AREAS:
        l = por_area.get(curto)
        if not l:
            continue
        tid = f"trad-{k}"
        notas = "".join(f"<li>{esc(x)}</li>" for x in l["notas"])
        trad = (f'<div class="trad" id="{tid}"{" hidden" if n_cap >= 2 else ""}><details{" open" if n_cap >= 2 else ""}><summary>Ver tradução</summary>'
                f'<div class="msg" style="background:var(--creme)">{esc(l["traducao"])}</div>'
                + (f'<p class="k" style="margin:10px 0 2px">Notas de tradução</p><ul class="lista">{notas}</ul>' if notas else "")
                + "</details></div>")
        tarefas = "".join(f"<li>{esc(t)}</li>" for t in l["tarefas"])
        botao = (f'<button type="button" class="bt claro" data-libera="{tid}">Fiz as tarefas · ver a tradução</button>' if n_cap >= 2 else "")
        secs.append(f'<div data-area="{k}" class="leitura"><p class="k" style="margin:0 0 6px">{esc(l["genero"])}</p>'
                    f'<div class="msg">{esc(l["texto"])}</div>'
                    f'<p class="k" style="margin:14px 0 4px">Tarefas</p><ol class="lista">{tarefas}</ol>{botao}{trad}</div>')
    regra = ("A tradução fica no botão: use para conferir, não como atalho." if n_cap < 2
             else "A partir do Capítulo II, a tradução abre depois das tarefas: ela serve de conferência, não de atalho.")
    corpo = (ESTILO + f'<div class="card">{abas()}{"".join(secs)}</div>'
             + f'<p class="nota">Texto autoral da Tu Prof, no gênero real da área. {regra} Tarefa 4, sempre: resuma para o seu chefe em 3 linhas. Se quiser, traga um texto do seu trabalho para o Encontro.</p>'
             + SCRIPT_ABAS)
    return G.pagina_livre(f"{pasta}/s{s['id']}-leitura.html", f"Semana {s['id']} · Leitura da semana", s["en"], "Um texto por área, no gênero real do trabalho.", corpo, "O Portal · Inglês · Leitura")


ENTREGA = {"0b": "registro", "2": "audio", "3": "registro", "4": "registro", "5": "texto", "6": "registro", "8": "audio",
           "9": "texto", "10": "registro", "14": "registro", "15": "texto", "17": "texto", "18": "registro", "19": "texto",
           "20": "texto", "21": "texto", "22": "texto", "23": "registro",
           "27": "texto", "28": "audio", "30": "registro", "31": "texto", "34": "texto", "35": "registro", "36": "texto",
           "40": "registro", "41": "texto", "44": "audio", "45": "texto", "46": "texto", "47": "registro"}


def m(titulo, texto, entrega="audio_texto", recursos=()):
    it = missao(titulo, texto, entrega=entrega)
    it["recursos"] = ["logbook", *recursos]
    return it


def semana(id_):
    s = SEM[id_]
    pasta, rotulo, n = cap(id_)
    n_cap = {"atrium": 0, "express": 1, "connect": 2, "position": 3, "act": 4}[pasta]
    url_ll, total = listening(s, pasta, rotulo, id_)
    itens = [
        video(f"Preparação · {s['en']}"),
        {"tipo": "html", "titulo": "Kit da semana: cena, escadas e a sua área", "url": kit(s, pasta, rotulo)},
        {"tipo": "html", "titulo": f"Listening Lab ({total})", "url": url_ll, "exercicios": total},
        {"tipo": "html", "titulo": "Leitura da semana", "url": leituras(s, pasta, rotulo, n_cap)},
    ]
    if id_ == "0a":
        pergunta = "Tell me about your work and a challenge you're facing."
        itens += [
            m("Logbook · O espelho em português",
              f"Grave 2 minutos respondendo, em português e sem roteiro: «{pergunta}» (fale do seu trabalho e de um desafio que você está enfrentando).\n\n"
              "Esta gravação mostra quem você já é. É o nosso ponto de chegada: a meta do ano é você ser em inglês quem já é em português.", "registro", ["quien_eres"]),
            m("Logbook · O espelho em inglês",
              f"Agora grave a mesma resposta em inglês: «{pergunta}» Sem se preocupar com erros. É o seu ponto de partida, e você vai ouvi-la de novo nos ritos do ano.",
              "registro", ["quien_eres"]),
        ]
    else:
        itens.append(m(f"Missão da semana · {s['en']}", s["missao"], ENTREGA.get(id_, "audio_texto")))
    if id_ == "34":
        itens.append(m("Milestone III · O meu tema",
                       "Escolha a proposta do seu trabalho que você vai defender no Milestone III e escreva, em duas ou três frases, a recomendação e o pedido. "
                       "Na semana 35, o roteiro em tópicos é a sua devolutiva de escrita; na 36, um ensaio gravado de 7 minutos é a devolutiva de fala.", "texto"))
    if id_ == "8":
        itens.append(m("First Voice · O meu tema",
                       "Escreva o tema da sua First Voice e, em duas ou três frases, por que você o escolheu. "
                       "Sugestões: um projeto de que você se orgulha, o que a sua área faz e por que importa, uma lição de carreira, uma tendência do seu mercado, um problema que você resolveu.", "texto"))
    return {"titulo": f"Semana {id_} · {s['en']}", "itens": itens}


# ---------------------------------------------------------------- páginas fixas
def como_funciona():
    corpo = (
        '<div class="card dark"><p class="k">O Portal não é um curso de inglês</p><p style="margin:0">É um programa de comunicação profissional. '
        "Você já é um excelente profissional em português; a meta do ano é você ser em inglês quem já é em português.</p></div>"
        "<h2>The Atrium e os quatro capítulos<small>Cada capítulo termina num rito, gravado, em que você mostra o quanto avançou.</small></h2>"
        + G.tabela(["Capítulo", "O que você conquista", "Rito"], [
            ["The Atrium · semanas 0a e 0b", "Perceber quanto inglês de trabalho você já tem e descobrir o que te trava numa call.", "O espelho em português e em inglês"],
            ["I · Express", "Sair do silêncio: apresentar-se, falar do trabalho, small talk, acompanhar a call, stand-up, próximos passos.", "First Voice"],
            ["II · Connect", "Construir relações: opinar, discordar com elegância, calls, escrita assíncrona, clientes, follow-up, networking.", "Milestone II"],
            ["III · Position", "Ser ouvido: apresentar resultados e projetos, recomendar, responder objeções, negociar, dar e receber feedback.", "Milestone III"],
            ["IV · Act", "Conduzir: liderar reuniões, alinhar times de outros países, entrevistas, conversas difíceis.", "The Crossing"],
        ])
        + "<h2>A sua semana<small>Cerca de 4 a 5 horas, sempre no mesmo ritmo.</small></h2>"
        + G.tabela(["Peça", "O que é", "Tempo"], [
            ["Preparação gravada", "O professor apresenta a situação, o modelo, as escadas e a armadilha do brasileiro.", "15 min"],
            ["Kit da semana", "A cena com vozes de IA, as escadas com áudio, a Clareza e a sua área.", "15 min"],
            ["Listening Lab", "A cena em três sotaques, cinco perguntas e a transcrição depois.", "10 min"],
            ["Leitura da semana", "Um texto da sua área, no gênero real do trabalho, com tarefas e tradução.", "15 min"],
            ["Encontro de Carreira", "Ao vivo, só em inglês: simulação com a turma e feedback.", "90 min"],
            ["Club Tu Prof", "Salas de inglês: cotidiano, cultura, atualidade, sem avaliação.", "60 min"],
            ["Missão da semana", "A situação aplicada ao seu trabalho de verdade.", "30 min"],
            ["Devolutiva", "Individual: uma semana em fala, outra em escrita.", "até 2 dias úteis"],
            ["Logbook", "O seu registro: missões, gravações e as frases que você quer guardar.", "5 min"],
        ])
        + '<div class="grid2">'
        + '<div class="card"><p class="k">A sua área</p><p style="margin:0">Cada semana tem a mesma situação em quatro áreas: Tecnologia, Produto e UX; Marketing, Publicidade e Agência; '
        "Logística e Supply Chain; e Finanças. Escolha a sua no kit da semana 0a; a página lembra, e você pode trocar quando quiser.</p></div>"
        + '<div class="card"><p class="k">Vozes de IA</p><p style="margin:0">As cenas e o Listening Lab usam vozes de inteligência artificial, sempre identificadas. '
        "Onde não há voz com o sotaque certo, usamos uma voz neutra, sem imitar sotaque. Pessoas gravam a relação: o professor, as preparações e as devolutivas; a Tuanne, o Atrium e o Encerramento.</p></div>"
        + "</div>"
        + '<p class="nota">Aqui todo mundo erra. Nos treinos, ninguém é exposto: a correção geral vai para a turma, sem nomes, e o retorno individual chega só para você.</p>'
    )
    return G.pagina_livre("atrium/como-funciona.html", "The Atrium", "Como funciona o Portal", "Doze meses, quatro capítulos e uma situação de trabalho por semana.", ESTILO + corpo, "O Portal · Inglês")


def abertura(n_cap):
    if n_cap == 1:
        ids = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"]
        topo = ('<div class="card dark"><p class="k">Express · sair do silêncio</p><p style="margin:0">Você entende boa parte da call, mas fala pouco, ou não fala. '
                "Nas próximas dez semanas, você passa a se apresentar, falar do que faz e participar da conversa sem esperar a frase perfeita.</p></div>")
        rito = ('<div class="missao"><p class="k">First Voice · semanas 11 e 12</p><p style="margin:0">O capítulo termina com o primeiro rito do ano: uma apresentação '
                "de 5 minutos, tema livre, ao vivo e gravada. O tema é escolhido até a semana 8.</p></div>")
        titulo, lead = "Sair do silêncio", "Dez situações de trabalho e o primeiro rito do ano."
    elif n_cap == 3:
        ids = [str(x) for x in range(27, 37)]
        topo = ('<div class="card dark"><p class="k">Position · ser ouvido</p><p style="margin:0">O capítulo das apresentações, dos resultados, das recomendações, '
                "das negociações e do feedback. Você passa a comunicar o que pensa com estrutura e argumentos, e os condicionais e modais viram ferramenta de propor, ceder e convencer.</p></div>"
                '<div class="card"><p class="k">O que muda no Capítulo III</p><ul class="lista">'
                "<li>Nas semanas 30 e 31, dois cartões culturais na mesma sala: quem apoia e quem questiona.</li>"
                "<li>Semana 31: hot seat. Cada um responde a perguntas difíceis do grupo sobre o próprio trabalho.</li>"
                "<li>O roteiro de apresentação (27), as perguntas difíceis (31), o resumo de acordo (33) e o one-pager (36) vão para a devolutiva de escrita.</li>"
                "<li>A tradução das leituras continua abrindo depois das tarefas.</li></ul></div>")
        rito = ('<div class="missao"><p class="k">Milestone III · semanas 37 e 38</p><p style="margin:0">Uma proposta do seu trabalho, de 7 a 10 minutos, com recomendação e pedido, '
                "seguida de 5 minutos de perguntas da turma. O tema é escolhido na semana 34.</p></div>")
        titulo, lead = "Ser ouvido", "Dez situações de trabalho e o Milestone III."
    elif n_cap == 4:
        ids = [str(x) for x in range(40, 48)]
        topo = ('<div class="card dark"><p class="k">Act · agir</p><p style="margin:0">O capítulo de quem conduz: reuniões, times em outros países, negociações com vários lados, '
                "entrevistas, marca pessoal e conversas difíceis. Termina com o Crossing, a sua situação real, e com o Encerramento.</p></div>"
                '<div class="card"><p class="k">O que muda no Capítulo IV</p><ul class="lista">'
                "<li>De participante a condutor: em quase todo Encontro, um aluno conduz e os colegas jogam os cartões.</li>"
                "<li>Semanas 43 a 45: carreira de verdade, com as suas histórias STAR, a sua faixa salarial, as suas perguntas e o seu «About» do LinkedIn em inglês.</li>"
                "<li>O follow-up ou o «About» (45), o roteiro de má notícia (46) e o roteiro do Crossing (48) vão para a devolutiva de escrita.</li></ul></div>")
        rito = ('<div class="missao"><p class="k">The Crossing · semanas 48 a 50</p><p style="margin:0">A sua situação real, conduzida em inglês diante da turma: '
                "8 a 10 minutos, ao vivo e gravados, com colegas nos papéis. Preparação na 48, ensaio na 49, o rito na 50 e o Encerramento na 51.</p></div>")
        titulo, lead = "Agir", "Oito situações de quem conduz, o Crossing e o Encerramento."
    else:
        ids = [str(x) for x in range(14, 24)]
        topo = ('<div class="card dark"><p class="k">Connect · construir relações</p><p style="margin:0">O foco sai da própria fala e vai para o outro: opinar, discordar, '
                "conduzir calls, escrever para fusos diferentes, descobrir a necessidade do cliente, lidar com reclamações, cobrar e criar relações.</p></div>"
                '<div class="card"><p class="k">O que muda no Capítulo II</p><ul class="lista">'
                "<li>Preparação, Encontro e armadilhas em inglês; o português aparece só nas traduções das leituras.</li>"
                "<li>A tradução das leituras abre depois das tarefas, para servir de conferência, não de atalho.</li>"
                "<li>Todo Encontro usa ao menos um cartão de perfil cultural: a mesma situação com interlocutores diferentes.</li>"
                "<li>Três semanas com peso maior na escrita (17, 20 e 21).</li></ul></div>")
        rito = ('<div class="missao"><p class="k">Milestone II · semanas 24 e 25</p><p style="margin:0">Uma conversa real com quem é diferente de você: de 6 a 8 minutos, '
                "ao vivo e gravada, com um colega no outro papel e um cartão de perfil cultural sorteado na hora.</p></div>")
        titulo, lead = "Construir relações", "Dez situações de trabalho e o Milestone II."
    linhas = [[f"Semana {i}", f'<span class="es">{esc(SEM[i]["en"])}</span>', esc(SEM[i]["pt"])] for i in ids]
    corpo = topo + f"<h2>As {'oito' if n_cap == 4 else 'dez'} situações</h2>" + G.tabela(["Quando", "Situação", "O que você treina"], linhas) + rito
    pasta, rot = {1: ("express", "Capítulo I · Express"), 2: ("connect", "Capítulo II · Connect"), 3: ("position", "Capítulo III · Position"), 4: ("act", "Capítulo IV · Act")}[n_cap]
    return G.pagina_livre(f"{pasta}/abertura.html", rot, titulo, lead, corpo, "O Portal · Inglês")


def first_voice():
    frases = [("Today I'd like to talk about…", "Abertura: o tema, numa frase."), ("I chose this topic because…", "Por que ele importa para você."),
              ("Let me give you some context.", "Onde, quando, quem estava envolvido."), ("What happened was…", "O desenvolvimento, com um número ou exemplo."),
              ("What this taught me is…", "O que isso mostra."), ("Thank you. Happy to take any questions.", "O fechamento.")]
    corpo = (
        '<div class="card dark"><p class="k">O que é</p><p style="margin:0">Tema livre, 5 minutos, ao vivo e gravada. Metade da turma apresenta na semana 11, a outra metade na 12. '
        "O critério principal: você soou, em inglês, como o profissional que é em português?</p></div>"
        + "<h2>Uma estrutura que funciona</h2>"
        + G.tabela(["Parte", "Tempo", "O que entra"], [["Abertura", "30 s", "Quem sou e sobre o que vou falar"], ["Contexto", "1 min", "Onde, quando, quem estava envolvido"],
                                                       ["Desenvolvimento", "2 min 30", "O que aconteceu, com um número ou exemplo"], ["Fechamento", "1 min", "O que isso mostra; uma frase final memorável"]])
        + '<h2>Frases de ligação<small>Toque para ouvir.</small></h2><div class="card">'
        + "".join(f'<div class="expr"><button type="button" class="ouvir" data-ouvir="{audio(e)}" aria-label="Ouvir">▶</button><div><span class="es">{esc(e)}</span><span class="pt">{x}</span></div></div>' for e, x in frases)
        + "</div>"
        + '<div class="grid2"><div class="card"><p class="k">A preparação</p><ul class="lista"><li>Semana 8: o tema, no Logbook.</li>'
        "<li>Semana 9: o roteiro em tópicos, como devolutiva de escrita.</li><li>Semana 10: um ensaio gravado de 5 minutos, como devolutiva de fala.</li></ul></div>"
        + '<div class="card"><p class="k">No dia</p><p style="margin:0">Retorno ao vivo em 3 minutos: o que funcionou, no máximo um ponto pequeno e, se der tempo, uma pergunta da turma. '
        "A análise nas cinco dimensões vai só para você, na ficha individual, com a comparação com o espelho do Atrium.</p></div></div>"
        + '<p class="nota">Semana 13 (recesso): checkpoint individual de 20 minutos com a First Voice, o espelho em português e o plano do Capítulo II.</p>'
    )
    return G.pagina_livre("express/first-voice.html", "Rito · semanas 11 e 12", "First Voice", "A sua primeira apresentação comentada, em inglês.", corpo, "O Portal · Inglês")


def milestone():
    corpo = (
        '<div class="card dark"><p class="k">Uma conversa real com quem é diferente de você</p><p style="margin:0">Na semana 25, cada um simula, ao vivo e gravado, uma conversa de 6 a 8 minutos '
        "com um cliente ou colega de outro país. Um colega faz o outro papel, com um cartão de perfil cultural sorteado na hora.</p></div>"
        + "<h2>Escolha a sua situação</h2>"
        + '<div class="card"><ul class="lista"><li>Responder a uma reclamação de cliente (a queixa da sua área ou uma real).</li>'
        "<li>Discordar da proposta de um colega de outro país e propor uma alternativa.</li><li>A primeira conversa de descoberta com um cliente ou parceiro.</li>"
        "<li>Retomar o contato com alguém conhecido num evento e marcar uma conversa.</li></ul></div>"
        + '<div class="grid2"><div class="card"><p class="k">Semana 24 · Ensaio</p><p style="margin:0">Em duplas, com cartão sorteado, 8 minutos cada, com retorno da dupla. '
        "A versão final do seu roteiro vai para a devolutiva de escrita.</p></div>"
        + '<div class="card"><p class="k">O critério</p><p style="margin:0">Ler o interlocutor: você ajustou o tom ao cartão sorteado e manteve a relação, sendo em inglês o profissional que é em português? '
        "Avaliação nas cinco dimensões, na ficha individual.</p></div></div>"
        + '<p class="nota">Semana 26 (recesso): checkpoint individual e, para quem está no plano semestral, a conversa sobre seguir.</p>'
    )
    return G.pagina_livre("connect/milestone-ii.html", "Rito · semanas 24 e 25", "Milestone II", "Uma conversa real com quem é diferente de você.", corpo, "O Portal · Inglês")


def milestone_iii():
    corpo = (
        '<div class="card dark"><p class="k">Uma proposta do seu trabalho, defendida diante da turma</p><p style="margin:0">Metade da turma apresenta em cada semana: '
        "uma proposta real, de 7 a 10 minutos, com recomendação e pedido, e depois 5 minutos de perguntas da turma, que usa os cartões The Direct One e The Understater.</p></div>"
        + "<h2>A estrutura esperada<small>Tudo o que você treinou no capítulo.</small></h2>"
        + G.tabela(["Parte", "De onde vem"], [["Abertura com a conclusão e a estrutura", "Semana 27"], ["Dados com comparação e causa", "Semana 28"],
                                              ["Recomendação, benefício e pedido de decisão", "Semana 30"], ["Respostas às perguntas com compostura", "Semana 31"]])
        + '<div class="grid2"><div class="card"><p class="k">A preparação</p><ul class="lista"><li>Semana 34: o tema, no Logbook.</li>'
        "<li>Semana 35: o roteiro em tópicos, como devolutiva de escrita.</li><li>Semana 36: um ensaio gravado de 7 minutos, como devolutiva de fala.</li></ul></div>"
        + '<div class="card"><p class="k">O critério</p><p style="margin:0">Defender uma ideia em público: você convenceu, ou deixou a turma pronta para decidir, sendo em inglês o profissional que é em português? '
        "Retorno ao vivo em 3 minutos e ficha individual nas cinco dimensões, comparando com a First Voice e com o espelho em português.</p></div></div>"
        + '<p class="nota">Semana 39 (recesso): checkpoint individual e o começo da escolha da situação real do Crossing.</p>'
    )
    return G.pagina_livre("position/milestone-iii.html", "Rito · semanas 37 e 38", "Milestone III", "Uma proposta do seu trabalho, defendida diante da turma.", corpo, "O Portal · Inglês")


def crossing():
    corpo = (
        '<div class="card dark"><p class="k">O rito final não é prova de gramática</p><p style="margin:0">É você atravessando, diante da turma, a situação de trabalho que um ano atrás '
        "você evitaria em inglês: 8 a 10 minutos, ao vivo e gravados, com colegas nos papéis.</p></div>"
        + "<h2>Escolha a sua situação real</h2>"
        + '<div class="card"><ul class="lista"><li>Apresentar uma proposta ou um resultado a um cliente ou à liderança.</li><li>Uma entrevista para uma vaga real, interna ou externa.</li>'
        "<li>Conduzir a reunião que você vai liderar de verdade.</li><li>Uma negociação com fornecedor, cliente ou parceiro.</li><li>Uma conversa difícil: má notícia, feedback, conflito.</li></ul></div>"
        + G.tabela(["Semana", "O que acontece"], [
            ["48 · Preparação", "O roteiro: objetivo, interlocutores, estrutura, as três escadas que você mais vai usar e as duas perguntas difíceis que espera. O professor aprova (devolutiva de escrita)."],
            ["49 · Ensaio", "5 minutos da sua situação com a turma, colegas nos papéis e um cartão cultural escolhido por você. A versão final gravada até a véspera é a devolutiva de fala."],
            ["50 · The Crossing", "Encontro de 2 h 30. Cada um conduz a sua situação; retorno ao vivo em 3 minutos e a análise completa nas cinco dimensões depois, na ficha."],
        ])
        + '<div class="card"><p class="k">O critério</p><p style="margin:0">Você foi, em inglês, o profissional que é em português? Confiança, estrutura, clareza, impacto e técnica, '
        "comparando com o espelho em português, a First Voice e os Milestones II e III. É essa sequência que vai para o relatório final.</p></div>"
    )
    return G.pagina_livre("act/the-crossing.html", "Rito · semanas 48 a 50", "The Crossing", "A sua situação real, conduzida em inglês.", corpo, "O Portal · Inglês")


def encerramento():
    corpo = (
        '<div class="card dark"><p class="k">Semana 51 · Encerramento</p><p style="margin:0">Um ano que começou no Atrium, com a mesma resposta gravada em português e em inglês. '
        "Hoje você ouve essas duas gravações de novo, e depois o seu Crossing.</p></div>"
        + G.tabela(["Momento", "O que acontece"], [
            ["Vídeo da Tuanne", "A fundadora fecha o ano, em português."],
            ["O caminho", "Cada um ouve o espelho em português, a gravação de partida em inglês e o Crossing, e diz uma frase sobre o que mudou."],
            ["Relatório final e certificado", "A sua evolução nas cinco dimensões, do Atrium ao Crossing."],
            ["O próximo passo", "Club Tu Prof, mentoria individual ou uma nova trilha, conversado com o seu professor."],
        ])
        + '<p class="nota">O Portal nunca foi sobre falar inglês perfeito. Foi sobre você ser, em inglês, quem você já é em português.</p>'
    )
    return G.pagina_livre("act/encerramento.html", "Semana 51", "Encerramento", "Ouvir o caminho e escolher o próximo passo.", corpo, "O Portal · Inglês")


# ---------------------------------------------------------------- capítulos
def atrium():
    return {
        "titulo": "The Atrium · Boas-vindas ao Portal",
        "descricao": "A entrada do Portal: perceber quanto inglês de trabalho você já tem, descobrir o que te trava numa call, escolher a sua área e gravar o seu espelho, em português e em inglês.",
        "capa": "/capas-prontas/smalltalk.jpg",
        "fases": [
            {"titulo": "Boas-vindas", "itens": [video("Vídeo · Boas-vindas ao Portal, com a Tuanne"),
                                                {"tipo": "html", "titulo": "Como funciona o Portal", "url": como_funciona()}]},
            semana("0a"), semana("0b"),
        ],
    }


def express():
    fases = [{"titulo": "Abertura do capítulo", "itens": [video("Vídeo · Capítulo I, Express"), {"tipo": "html", "titulo": "O Capítulo I: as dez situações", "url": abertura(1)}]}]
    fases += [semana(str(i)) for i in range(1, 11)]
    fases.append({"titulo": "First Voice · semanas 11 e 12", "itens": [
        video("Vídeo · Como preparar a sua First Voice"),
        {"tipo": "html", "titulo": "First Voice: estrutura e preparação", "url": first_voice()},
        dict(m("Logbook · Da partida à First Voice",
               "Depois da sua First Voice, ouça a gravação ao lado do seu espelho do Atrium, em português e em inglês. Escreva (ou grave) o que mudou: no ritmo, na confiança, "
               "no que você conseguiu dizer sem voltar ao português.\n\nQuando você guardar este registro, o Capítulo I se fecha.", "registro", ["espelho"]), conclui_modulo=True),
    ]})
    return {"titulo": "Capítulo I · Express",
            "descricao": "Sair do silêncio: apresentar-se, falar do trabalho e da empresa, small talk, acompanhar a call, pedir esclarecimentos, dar status, combinar próximos passos e fazer a sua intervenção. Termina na First Voice.",
            "capa": "/capas-prontas/apresentar.jpg", "fases": fases}


def connect():
    fases = [{"titulo": "Abertura do capítulo", "itens": [video("Vídeo · Capítulo II, Connect"), {"tipo": "html", "titulo": "O Capítulo II: as dez situações", "url": abertura(2)}]}]
    fases += [semana(str(i)) for i in range(14, 24)]
    fases.append({"titulo": "Milestone II · semanas 24 e 25", "itens": [
        video("Vídeo · Como preparar o seu Milestone II"),
        {"tipo": "html", "titulo": "Milestone II: situações e critério", "url": milestone()},
        m("Milestone II · O meu roteiro", "Escolha a sua situação e o interlocutor e escreva o roteiro em tópicos: abertura, as perguntas ou argumentos e o fechamento. "
          "A versão final, depois do ensaio da semana 24, é a sua devolutiva de escrita.", "texto"),
        dict(m("Logbook · Da First Voice ao Milestone II",
               "Depois do Milestone II, ouça a gravação ao lado da First Voice e do espelho em português. Escreva (ou grave): você leu o interlocutor e ajustou o tom? "
               "O que ainda falta para soar em inglês como você soa em português?\n\nQuando você guardar este registro, o Capítulo II se fecha.", "registro", ["espelho"]), conclui_modulo=True),
    ]})
    return {"titulo": "Capítulo II · Connect",
            "descricao": "Do falar ao conversar: opinar, concordar e discordar, conduzir videochamadas, escrever para três fusos, entender o cliente, lidar com reclamações, e-mails, follow-ups, networking e contar um caso. Termina no Milestone II.",
            "capa": "/capas-prontas/smalltalk.jpg", "fases": fases}


def position():
    fases = [{"titulo": "Abertura do capítulo", "itens": [video("Vídeo · Capítulo III, Position"), {"tipo": "html", "titulo": "O Capítulo III: as dez situações", "url": abertura(3)}]}]
    fases += [semana(str(i)) for i in range(27, 37)]
    fases.append({"titulo": "Milestone III · semanas 37 e 38", "itens": [
        video("Vídeo · Como preparar o seu Milestone III"),
        {"tipo": "html", "titulo": "Milestone III: estrutura e critério", "url": milestone_iii()},
        dict(m("Logbook · Do Milestone II ao Milestone III",
               "Depois do Milestone III, ouça a gravação ao lado da First Voice, do Milestone II e do espelho em português. Escreva (ou grave): você convenceu? "
               "Que resposta às perguntas da turma saiu mais forte?\n\nQuando você guardar este registro, o Capítulo III se fecha.", "registro", ["espelho"]), conclui_modulo=True),
    ]})
    return {"titulo": "Capítulo III · Position",
            "descricao": "Ser ouvido: estruturar apresentações, comunicar resultados e dados, apresentar um roadmap, recomendar e defender propostas, responder objeções, negociar escopo, prazos e preço, dar e receber feedback e escrever para convencer. Termina no Milestone III.",
            "capa": "/capas-prontas/negociar.jpg", "fases": fases}


def act():
    fases = [{"titulo": "Abertura do capítulo", "itens": [video("Vídeo · Capítulo IV, Act"), {"tipo": "html", "titulo": "O Capítulo IV: as oito situações", "url": abertura(4)}]}]
    fases += [semana(str(i)) for i in range(40, 48)]
    fases.append({"titulo": "The Crossing · semanas 48 a 50", "itens": [
        video("Vídeo · Como preparar o seu Crossing"),
        {"tipo": "html", "titulo": "The Crossing: a sua situação real", "url": crossing()},
        m("The Crossing · O meu roteiro", "Escreva o roteiro da sua situação real: objetivo, interlocutores, estrutura, as três escadas que você mais vai usar e as duas perguntas difíceis que espera. "
          "O professor aprova o roteiro: é a sua devolutiva de escrita.", "texto"),
        m("The Crossing · Ensaio gravado", "Grave a versão final da sua situação, de 5 a 10 minutos, até a véspera do Crossing. É a sua devolutiva de fala.", "audio"),
    ]})
    fases.append({"titulo": "Encerramento · semana 51", "itens": [
        video("Vídeo · Encerramento, com a Tuanne"),
        {"tipo": "html", "titulo": "Encerramento: o caminho e o próximo passo", "url": encerramento()},
        dict(m("Logbook · Do Atrium ao Crossing",
               "Ouça o seu espelho em português, a gravação de partida em inglês e o seu Crossing, nessa ordem. Escreva (ou grave) uma frase sobre o que mudou e qual é o seu próximo passo.\n\n"
               "Quando você guardar este registro, o Portal se fecha.", "registro", ["espelho"]), conclui_modulo=True),
    ]})
    return {"titulo": "Capítulo IV · Act",
            "descricao": "Conduzir: liderar reuniões, alinhar times de outros países, negociar com vários lados, entrevistas, networking e LinkedIn, más notícias e conversas difíceis. Termina no The Crossing e no Encerramento.",
            "capa": "/capas-prontas/pronta-globo.jpg", "fases": fases}


if __name__ == "__main__":
    estrutura = [atrium(), express(), connect(), position(), act()]
    json.dump(estrutura, open(os.path.join(AQUI, "estrutura.json"), "w"), ensure_ascii=False, indent=1)
    n_it = sum(len(f["itens"]) for c in estrutura for f in c["fases"])
    n_ex = sum(it.get("exercicios", 0) for c in estrutura for f in c["fases"] for it in f["itens"])
    print("capítulos:", len(estrutura), "· itens:", n_it, "· perguntas:", n_ex)
    # Phrasebank Tu Prof (Acervo): todas as escadas do ano, com áudio, para o aluno filtrar e marcar as suas.
    frases = []
    for s_ in DADOS["semanas"]:
        if "escadas" not in s_:
            continue
        pasta, rotulo, _ = cap(s_["id"])
        for e in s_["escadas"]:
            for d in e["degraus"]:
                chave = hashlib.sha1(f"{s_['id']}|{e['funcao']}|{d['nivel']}|{d['ex']}".encode()).hexdigest()[:12]
                frases.append({"k": chave, "cap": rotulo.split(" · ")[-1], "sem": s_["id"], "sit": s_["en"], "f": e["funcao"],
                               "n": d["nivel"], "ex": d["ex"], "c": d["ctx"], "ruim": d["ruim"],
                               "a": None if d["ruim"] else audio(d["ex"])})
    json.dump(frases, open(os.path.join(RAIZ, "lib", "phrasebank-portal-ingles.json"), "w"), ensure_ascii=False, separators=(",", ":"))
    print("phrasebank:", len(frases), "frases")
    lista = sorted(PEDIDOS.values(), key=lambda p: ("juntar" in p, p["arquivo"]))
    json.dump(lista, open(os.path.join(RAIZ, "scripts", "audio", "portal-ingles.json"), "w"), ensure_ascii=False, indent=0)
    print("pedidos para a Azure:", len(lista), "· caracteres:", sum(len(p.get("texto", "")) for p in lista))
