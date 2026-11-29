"""Fichas de aula da mentoria no design oficial da Tu Prof (artifact "Design-base das fichas de aula",
versão "Oficial"): capa azul com logo e cartão do aluno, checkpoints numerados em dourado, perguntas
com respostas-modelo em pílulas, quadros de dica, tabelas de vocabulário, desafio final em azul,
logros da aula e apuntes da profe. Quadro cultural em terracota.

O arquivo sai completo (logo e fontes por link), para subir na aba "Fichas de aula" do aluno.
Na tela, as seções seguem em sequência; no PDF, cada bloco evita quebrar no meio.

Uso: python3 scripts/fichas/mentoria.py <dados.py> <pasta_de_saida>
O arquivo de dados define FICHAS = [ {...}, ... ]. Os dados dos alunos ficam FORA do repositório
(ele é público): guarde-os junto com o material do aluno.
"""
import base64, html, io, os, runpy, sys

from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
PUB = os.path.join(os.path.dirname(os.path.dirname(AQUI)), "public")
E = html.escape

AZUL, AZUL2, OURO, OURO_CLARO, OURO_TXT, CREME = "#0E1B33", "#23395F", "#C9A24B", "#E2C277", "#8A6A1E", "#FAF7F1"
TERRA, TERRA_ESC = "#B8573A", "#8E3F27"


def logo_b64():
    im = Image.open(os.path.join(PUB, "logo-tuprof.png"))
    im.thumbnail((400, 120))
    b = io.BytesIO()
    im.save(b, "PNG", optimize=True)
    return "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()


CSS = f"""
*{{box-sizing:border-box}}
html,body{{margin:0;background:#EDE7DC}}
body{{font-family:'Arimo',Arial,sans-serif;color:#16130F;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.folha{{max-width:794px;margin:0 auto;background:{CREME};box-shadow:0 2px 18px rgba(14,27,51,.12)}}
.logo{{display:flex;flex-direction:column;gap:7px;width:170px}}
.logo i{{display:block;aspect-ratio:4.2/1;background:no-repeat left center/contain;background-image:var(--logo)}}
.logo div{{display:flex;align-items:center;gap:9px}}
.logo div b{{flex:1;height:1px;background:rgba(201,162,75,.7)}}
.logo div span{{font-weight:500;font-size:10px;letter-spacing:5.5px;padding-left:5.5px;color:{OURO}}}
.hero{{position:relative;min-height:400px;padding:36px 48px 84px;display:flex;flex-direction:column;justify-content:space-between;gap:40px;color:#fff;
  background:radial-gradient(ellipse 60% 70% at 78% 30%,rgba(201,162,75,.28),transparent 60%),radial-gradient(ellipse 50% 60% at 20% 10%,rgba(120,150,200,.25),transparent 65%),linear-gradient(165deg,{AZUL2} 0%,{AZUL} 75%)}}
.hero .topo{{display:flex;justify-content:space-between;align-items:flex-start;gap:16px}}
.pilula{{display:flex;align-items:center;gap:12px;background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.22);border-radius:999px;padding:8px 16px;font-size:12px;font-weight:600;letter-spacing:1px;white-space:nowrap}}
.pilula i{{width:1px;height:14px;background:rgba(255,255,255,.35)}}
.pilula em{{font-style:normal;color:{OURO}}}
.kicker{{font-size:11px;font-weight:700;letter-spacing:3px;color:{OURO};margin:0 0 12px}}
.hero h1{{margin:0;font-weight:700;font-size:44px;line-height:1.05;letter-spacing:-1px;text-wrap:balance}}
.hero h1 span{{font-family:'Instrument Serif',serif;font-weight:400;font-style:italic;font-size:1.17em;letter-spacing:0;color:{OURO_CLARO}}}
.cartao{{margin:-48px 40px 0;position:relative;background:#fff;border-radius:20px;box-shadow:0 18px 40px -18px rgba(14,27,51,.35);padding:20px 26px;display:grid;grid-template-columns:1.3fr .8fr 1.6fr;gap:26px;align-items:end}}
.rot{{font-size:10px;font-weight:700;letter-spacing:2px;color:{OURO_TXT}}}
.linha{{border-bottom:1px solid #D9CBB3;padding-bottom:4px;font-size:14px;margin-top:8px}}
.prog{{display:grid;gap:5px;margin-top:8px}}
.prog b{{height:8px;border-radius:4px;background:#E9E1D2}}
.prog b.on{{background:{OURO}}}
.prog span{{font-size:9.5px;font-weight:600;color:#6B5A4C;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.corpo{{padding:30px 48px 40px;display:flex;flex-direction:column;gap:30px}}
.missao{{display:grid;grid-template-columns:130px 1fr;gap:20px;padding-top:18px;border-top:1px solid {OURO}}}
.missao p{{margin:0;font-size:21px;line-height:1.4;color:{AZUL}}}
.focos{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}}
.focos div{{background:#fff;border:1px solid #EFE6D6;border-radius:14px;padding:12px 16px}}
.focos p{{margin:6px 0 0;font-size:14px;line-height:1.45;color:{AZUL}}}
.sec-cab{{display:flex;align-items:baseline;gap:14px;padding-bottom:10px;border-bottom:1px solid #E2D6C2;break-after:avoid}}
.sec-cab .n{{font-weight:700;font-size:34px;line-height:1;letter-spacing:-1px;color:{OURO}}}
.sec-cab h2{{margin:0;font-weight:700;font-size:23px;letter-spacing:-.3px;color:{AZUL}}}
.sec-cab .cp{{margin-left:auto;font-size:10px;font-weight:700;letter-spacing:2px;color:{AZUL};background:#EFE7D8;border-radius:999px;padding:5px 11px;white-space:nowrap}}
.intro{{margin:10px 0 0;font-size:14px;line-height:1.5;color:#5B4E42;font-style:italic}}
.grupo{{margin:16px 0 0;font-size:10.5px;font-weight:700;letter-spacing:2.5px;color:{OURO_TXT};text-transform:uppercase}}
.q{{display:flex;gap:16px;padding:14px 0;border-bottom:1px solid #EDE4D4;break-inside:avoid}}
.q .o{{width:20px;height:20px;flex:none;border:1.5px solid {AZUL};border-radius:50%;margin-top:2px}}
.q p{{margin:0;font-size:16px;line-height:1.45;font-weight:600;color:{AZUL}}}
.q p small{{font-weight:700;font-size:11px;letter-spacing:1.5px;color:{OURO_TXT};display:block;margin-bottom:2px;text-transform:uppercase}}
.chips{{display:flex;flex-wrap:wrap;gap:6px;margin-top:9px}}
.chips span{{border:1px solid {OURO};border-radius:999px;padding:4px 12px;font-size:12.5px;color:#4A3326;background:#fff}}
.dica{{margin-top:18px;border-radius:16px;padding:18px 22px;background:{AZUL};color:#F4F1EA;break-inside:avoid}}
.dica .rot{{color:{OURO_CLARO};letter-spacing:2.5px}}
.dica h3{{margin:6px 0 8px;font-size:17px;color:#fff}}
.dica p{{margin:0;font-size:13.5px;line-height:1.6;color:#D9DEEA}}
.dica.cultura{{background:{TERRA}}}
.dica.cultura .rot{{color:#F6D9C9}}
.dica.cultura p{{color:#FBEDE5}}
table{{width:100%;border-collapse:collapse;margin-top:12px;font-size:13.5px}}
th{{text-align:left;font-size:10px;font-weight:700;letter-spacing:2px;color:{OURO_TXT};padding:8px 10px;border-bottom:1px solid #E2D6C2;text-transform:uppercase}}
td{{padding:10px;border-bottom:1px solid #EDE4D4;vertical-align:top;line-height:1.45}}
td:first-child{{font-weight:700;color:{AZUL}}}
td:last-child{{font-style:italic;color:#4A3326}}
tr{{break-inside:avoid}}
.pron{{list-style:none;margin:12px 0 0;padding:0;display:flex;flex-direction:column;gap:8px}}
.pron li{{display:flex;gap:10px;font-size:14px;line-height:1.5;color:{AZUL}}}
.pron li:before{{content:"";flex:none;width:8px;height:8px;border-radius:50%;background:{OURO};margin-top:6px}}
.opcoes{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin-top:14px}}
.opcoes div{{border:1px solid {OURO};border-radius:14px;padding:12px 14px;background:#fff}}
.opcoes p{{margin:4px 0 0;font-size:14px;font-weight:600;color:{AZUL}}}
.desafio{{background:{AZUL};border-radius:18px;padding:24px 26px;color:#fff;display:grid;grid-template-columns:auto 1fr;gap:6px 20px;break-inside:avoid}}
.desafio .n{{grid-row:span 3;font-weight:700;font-size:40px;line-height:1;color:{OURO}}}
.desafio h2{{margin:0;font-size:20px}}
.desafio p{{margin:0;font-size:13.5px;line-height:1.5;color:#C8D0E0}}
.desafio ul{{list-style:none;margin:10px 0 0;padding:0;display:flex;flex-direction:column;gap:10px}}
.desafio li{{display:flex;gap:12px;align-items:flex-start;font-size:14px;line-height:1.5}}
.desafio li:before{{content:"";flex:none;width:18px;height:18px;border:1.5px solid {OURO};border-radius:50%;margin-top:1px}}
.fim{{display:grid;grid-template-columns:1fr 1.2fr;gap:20px;break-inside:avoid}}
.logros{{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:10px}}
.logros div{{display:flex;align-items:center;gap:10px;border:1px solid #E2D6C2;border-radius:999px;padding:8px 12px;background:#fff;font-size:13px;font-weight:600;color:{AZUL}}}
.logros div:before{{content:"";width:18px;height:18px;border:1.5px solid {OURO};border-radius:50%;flex:none}}
.apuntes{{margin-top:10px;background:#fff;border:1px solid #E2D6C2;border-radius:14px;padding:6px 14px}}
.apuntes div{{padding:10px 0 20px;border-bottom:1px solid #EDE4D4;font-size:13px;font-weight:600;color:{AZUL}}}
.apuntes div:last-child{{border-bottom:0}}
.rodape{{display:flex;justify-content:space-between;padding:18px 48px 28px;font-size:11px;color:#6B5A4C}}
.rodape b{{color:{AZUL};letter-spacing:1px}}
@media (max-width:640px){{
  .hero{{padding:28px 22px 76px;min-height:340px}} .hero h1{{font-size:32px}}
  .cartao{{margin:-44px 14px 0;grid-template-columns:1fr 1fr;padding:16px 18px}} .cartao>div:last-child{{grid-column:span 2}}
  .corpo{{padding:24px 20px 32px}} .missao{{grid-template-columns:1fr;gap:8px}} .missao p{{font-size:18px}}
  .focos,.opcoes,.fim{{grid-template-columns:1fr}} .rodape{{padding:16px 20px 24px}}
}}
@media print{{
  @page{{size:A4;margin:12mm 0}}
  @page:first{{margin-top:0}}
  html,body{{background:#fff}} .folha{{box-shadow:none;max-width:none}}
}}
"""


def pills(lista):
    return '<div class="chips">' + "".join(f"<span>{E(c)}</span>" for c in lista) + "</div>" if lista else ""


def perguntas(lista):
    out = ""
    for q in lista:
        texto, chips = q[0], q[1] if len(q) > 1 else []
        sub = ""
        if "::" in texto:  # "Lunes por la mañana::¿Qué tal el finde?"
            sub, texto = texto.split("::", 1)
            sub = f"<small>{E(sub)}</small>"
        out += f'<div class="q"><div class="o"></div><div><p>{sub}{E(texto)}</p>{pills(chips)}</div></div>'
    return out


def dica(d):
    if not d:
        return ""
    cls = "dica cultura" if d.get("cultura") else "dica"
    rot = d.get("rot", "Rincón cultural" if d.get("cultura") else "Para recordar")
    return f'<div class="{cls}"><div class="rot">{E(rot.upper())}</div><h3>{E(d["titulo"])}</h3><p>{d["texto"]}</p></div>'


def tabela(cols, linhas):
    cab = "".join(f"<th>{E(c)}</th>" for c in cols)
    corpo = "".join("<tr>" + "".join(f"<td>{E(x)}</td>" for x in l) + "</tr>" for l in linhas)
    return f"<table><thead><tr>{cab}</tr></thead><tbody>{corpo}</tbody></table>"


def secao(i, total, s):
    cab = (
        f'<div class="sec-cab"><div class="n">{i:02d}</div><h2>{E(s["titulo"])}</h2>'
        f'<div class="cp">CHECKPOINT {i} DE {total}</div></div>'
    )
    corpo = f'<p class="intro">{E(s["intro"])}</p>' if s.get("intro") else ""
    for parte in s.get("partes", []):
        if "grupo" in parte:
            corpo += f'<p class="grupo">{E(parte["grupo"])}</p>'
        if "perguntas" in parte:
            corpo += perguntas(parte["perguntas"])
        if "tabela" in parte:
            corpo += tabela(*parte["tabela"])
        if "lista" in parte:
            corpo += '<ul class="pron">' + "".join(f"<li>{x}</li>" for x in parte["lista"]) + "</ul>"
        if "opcoes" in parte:
            corpo += '<div class="opcoes">' + "".join(
                f'<div><span class="rot">{E(a.upper())}</span><p>{E(b)}</p></div>' for a, b in parte["opcoes"]
            ) + "</div>"
        if "dica" in parte:
            corpo += dica(parte["dica"])
    return f"<section>{cab}{corpo}</section>"


def ficha(f, logo):
    total = len(f["secoes"])
    etapas = [s["curto"] for s in f["secoes"]]
    prog = (
        f'<div class="prog" style="grid-template-columns:repeat({total},minmax(0,1fr))">'
        + "".join(f'<b class="{"on" if k == 0 else ""}"></b>' for k in range(total))
        + "".join(f"<span>{E(e)}</span>" for e in etapas)
        + "</div>"
    )
    t1, t2 = f["titulo"]
    focos = "".join(f'<div><span class="rot">{E(a.upper())}</span><p>{E(b)}</p></div>' for a, b in f.get("focos", []))
    desafio = f["desafio"]
    corpo = (
        f'<div class="missao"><div><div class="rot" style="letter-spacing:2.5px">MISIÓN DE HOY</div></div><p>{E(f["mision"])}</p></div>'
        + (f'<div class="focos">{focos}</div>' if focos else "")
        + "".join(secao(i + 1, total, s) for i, s in enumerate(f["secoes"]))
        + f'<div class="desafio"><div class="n">{total + 1:02d}</div><h2>{E(desafio["titulo"])}</h2><p>{E(desafio["intro"])}</p>'
        + "<ul>" + "".join(f"<li>{E(m)}</li>" for m in desafio["missoes"]) + "</ul></div>"
        + '<div class="fim"><div><div class="rot">LOGROS DE LA CLASE</div><div class="logros">'
        + "".join(f"<div>{E(l)}</div>" for l in f.get("logros", ["Fluidez", "Vocabulario", "Gramática", "Seguridad"]))
        + '</div></div><div><div class="rot">APUNTES DE LA PROFE</div><div class="apuntes">'
        + "".join(f"<div>{E(a)}</div>" for a in ["Gramática", "Vocabulario", "Pronunciación"])
        + "</div></div></div>"
    )
    return f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(f['aluno'])} · Ficha {f['num']} · {E(t1 + ' ' + t2)}</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Arimo:ital,wght@0,400;0,500;0,600;0,700;1,400&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet">
<style>:root{{--logo:url({logo})}}{CSS}</style></head><body><div class="folha">
<header class="hero"><div class="topo"><div class="logo"><i role="img" aria-label="Tu Prof"></i><div><b></b><span>{E(f.get('idioma', 'ESPAÑOL'))}</span><b></b></div></div>
<div class="pilula"><span>FICHA {f['num']:02d}</span><i></i><em>NIVEL {E(f['nivel'])}</em></div></div>
<div><p class="kicker">{E(f['kicker'].upper())}</p><h1>{E(t1)} <span>{E(t2)}</span></h1></div></header>
<div class="cartao"><div><div class="rot">ALUMNO/A</div><div class="linha">{E(f['aluno'])}</div></div>
<div><div class="rot">FECHA</div><div class="linha">{E(f.get('fecha', '__ / __ / __'))}</div></div>
<div><div class="rot" style="display:flex;justify-content:space-between"><span>TU PROGRESO</span><span style="color:{AZUL}">1 / {total}</span></div>{prog}</div></div>
<main class="corpo">{corpo}</main>
<footer class="rodape"><span><b>TU PROF</b> · Comunicación profesional en español</span><span>Mentoria individual</span></footer>
</div></body></html>"""


def main():
    dados = runpy.run_path(sys.argv[1])["FICHAS"]
    saida = sys.argv[2]
    os.makedirs(saida, exist_ok=True)
    logo = logo_b64()
    for f in dados:
        nome = os.path.join(saida, f"{f['aluno']} - Ficha {f['num']}.html")
        open(nome, "w").write(ficha(f, logo))
        print(nome)


if __name__ == "__main__":
    main()
