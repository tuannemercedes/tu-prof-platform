"""Converte uma ficha feita no Design (pasta com canvas.json e *.dc.html, páginas A4)
numa página HTML única para a plataforma: as páginas em sequência, ajustadas
à largura da tela (no celular, a página A4 encolhe inteira, sem cortar).

Uso: python3 scripts/fichas/de_design.py <pasta> <saida.html>
"""
import base64, io, json, os, re, sys

from PIL import Image

pasta, saida = sys.argv[1], sys.argv[2]
canvas = json.load(open(os.path.join(pasta, "canvas.json")))
ordem = canvas.get("order") or list(canvas["boards"])

cabeca, paginas = [], []
for nome in ordem:
    s = open(os.path.join(pasta, nome)).read()
    h = re.search(r"<helmet>(.*?)</helmet>", s, re.S)
    if h and h.group(1).strip() not in cabeca:
        cabeca.append(h.group(1).strip())
    corpo = re.search(r"</helmet>(.*?)(<script type=\"text/x-dc\"|</x-dc>)", s, re.S)
    if not corpo:
        raise SystemExit(f"página sem conteúdo: {nome}")
    b = canvas["boards"][nome]
    paginas.append(f'<div class="pg" data-w="{b["w"]}" data-h="{b["h"]}"><div class="in">{corpo.group(1).strip()}</div></div>')

html = (
    "<!doctype html><html lang=\"es\"><head><meta charset=\"utf-8\"><meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">"
    f"<title>{canvas.get('title', 'Ficha')}</title>"
    + "\n".join(cabeca)
    + "<style>html,body{margin:0;background:#EDE7DC}.fichas{padding:12px 0}"
    ".pg{margin:0 auto 14px;overflow:hidden;box-shadow:0 2px 14px rgba(21,33,59,.12);border-radius:6px}"
    ".pg .in{transform-origin:top left}"
    "*{-webkit-print-color-adjust:exact;print-color-adjust:exact}"
    "@media print{@page{size:A4;margin:0}html,body{background:#fff}.fichas{padding:0}"
    ".pg{width:794px!important;height:1123px!important;margin:0!important;box-shadow:none;border-radius:0;break-after:page}"
    ".pg .in{transform:none!important}}</style></head><body><div class=\"fichas\">"
    + "".join(paginas)
    + "</div><script>function ajustar(){var W=Math.min(document.documentElement.clientWidth-16,860);"
    "document.querySelectorAll('.pg').forEach(function(p){var w=+p.dataset.w,h=+p.dataset.h,k=Math.min(1,W/w);"
    "p.style.width=w*k+'px';p.style.height=h*k+'px';var i=p.firstChild;i.style.width=w+'px';i.style.transform='scale('+k+')';});}"
    "ajustar();addEventListener('resize',ajustar);</script></body></html>"
)
# O logo vai DENTRO do arquivo (uma vez só, no CSS), para aparecer em qualquer lugar:
# na plataforma, no PDF e no arquivo aberto direto do computador.
PUB = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "public")


def logo_b64(nome):
    im = Image.open(os.path.join(PUB, nome))
    im.thumbnail((360, 120))
    b = io.BytesIO()
    im.save(b, "PNG", optimize=True)
    return "data:image/png;base64," + base64.b64encode(b.getvalue()).decode(), im.size


(claro, (wc, hc)), (escuro, (we, he)) = logo_b64("logo-tuprof-claro.png"), logo_b64("logo-tuprof.png")
css_logo = (
    f".tp-logo{{display:block;background:no-repeat left center/contain;aspect-ratio:{wc}/{hc}}}"
    f".tp-logo.claro{{background-image:url({claro})}}.tp-logo.escuro{{background-image:url({escuro})}}"
)
html = html.replace("</style></head>", css_logo + "</style></head>", 1)
# Imagens guardadas só no Design (/_blob/…) eram o logo, sobre fundo escuro.
html = re.sub(
    r'<img src="/_blob/[0-9a-f]+" alt="[^"]*" style="width: (\d+)px[^"]*">',
    r'<span class="tp-logo escuro" role="img" aria-label="Tu Prof" style="width: \1px"></span>',
    html,
)
# Logo escrito em texto ("TU PROF") vira o logo original (fundo claro).
html = re.sub(
    r'<div style="[^"]*">TU <span[^>]*>PROF</span></div>',
    '<span class="tp-logo claro" role="img" aria-label="Tu Prof" style="height: 24px"></span>',
    html,
)
open(saida, "w").write(html)
print(saida, len(paginas), "páginas", len(html), "bytes")
