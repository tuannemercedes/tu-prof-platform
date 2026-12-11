"""Extrai as semanas dos roteiros do Portal · Inglês (Documento 3, artefatos da conversa pedagógica)
para scripts/portal-ingles/semanas.json. Os HTML ficam fora do repositório.

Uso: python3 scripts/portal-ingles/extrair.py doc3a.html doc3b.html"""
import json, os, re, sys
from bs4 import BeautifulSoup

AQUI = os.path.dirname(os.path.abspath(__file__))


def txt(el):
    return re.sub(r"[ \t]+", " ", el.get_text("", strip=False)).strip() if el else ""


def depois(h4, nome):
    """Elementos entre um <h4> e o próximo <h4>."""
    out, el = [], h4.find_next_sibling()
    while el and el.name != "h4" and not (el.name == "div" and "foot" in (el.get("class") or [])):
        out.append(el)
        el = el.find_next_sibling()
    return out


def semana(sec):
    kick = txt(sec.select_one(".kicker span"))
    m = re.search(r"semana (\w+)", kick)
    h2 = sec.find("h2")
    em = h2.find("em")
    titulo_en = txt(em)
    titulo_pt = txt(h2).replace(titulo_en, "", 1).lstrip(": ").strip()
    tags = [txt(t) for t in sec.select(".wkhead .tag")]
    d = {"id": m.group(1), "kicker": kick, "en": titulo_en, "pt": titulo_pt,
         "habilidade": next((t.split("·", 1)[1].strip() for t in tags if t.startswith("Habilidade")), ""),
         "armadilha": next((t.split("·", 1)[1].strip() for t in tags if t.startswith("Armadilha")), ""),
         "intro": txt(sec.select_one("p.intro"))}
    for h4 in sec.find_all("h4"):
        nome = txt(h4)
        els = depois(h4, nome)
        if nome.startswith("Preparação"):
            d["prep"] = [[txt(x.find("b")), txt(x.find("span"))] for x in els[0].find_all("div", recursive=False)]
        elif nome.startswith("Cena"):
            cena = []
            for p in els[0].find_all("p"):
                b = p.find("b")
                quem = txt(b)
                fala = txt(p)[len(quem):].strip()
                cena.append([quem, fala])
            d["cena"] = cena
        elif nome.startswith("Escadas"):
            escadas, atual = [], None
            for x in els:
                if x.name == "p" and "lt" in x.get("class", []):
                    atual = {"funcao": txt(x), "degraus": []}
                    escadas.append(atual)
                elif x.name == "div" and "ladder" in x.get("class", []):
                    for r in x.select(".rung"):
                        atual["degraus"].append({"nivel": txt(r.select_one(".lv")), "ex": txt(r.select_one(".ex")),
                                                 "ctx": txt(r.select_one(".ctx")), "ruim": "bad" in r.get("class", [])})
            d["escadas"] = escadas
        elif nome.startswith("Clareza"):
            d["clareza"] = " ".join(txt(x) for x in els)
        elif nome.startswith("Listening"):
            vozes = txt(els[0])
            qa = []
            for li in els[1].find_all("li", recursive=False):
                i = li.find("i")
                r = txt(i).lstrip("→ ").strip()
                qa.append([txt(li)[: len(txt(li)) - len(txt(i))].strip(), r])
            d["listening"] = {"vozes": vozes, "qa": qa}
        elif nome.startswith("Kits"):
            linhas = []
            for tr in els[0].select("tbody tr"):
                tds = tr.find_all("td")
                linhas.append([txt(t) for t in tds])
            d["kits"] = linhas
        elif nome.startswith("Leituras"):
            leit = []
            for det in [x for x in els if x.name == "details"]:
                summ = det.find("summary")
                small = summ.find("small")
                area = txt(summ)[: len(txt(summ)) - len(txt(small))].strip()
                trd = det.find("details", class_="tr")
                notas = [txt(li) for li in det.select("ul.plain li")]
                tarefas = [txt(li) for li in det.select("ol.qa li")]
                fonte = txt(det.find("p", class_="note"))
                leit.append({"area": area, "genero": txt(small), "texto": det.find("div", class_="txt").get_text().strip(),
                             "traducao": trd.find("div", class_="txt").get_text().strip() if trd else "",
                             "notas": notas, "tarefas": tarefas, "fonte": fonte})
            d["leituras"] = leit
        elif nome.startswith("Encontro"):
            d["encontro"] = " ".join(txt(x) for x in els if x.name == "p")
            for x in els:
                f = x.find("span", class_="f") if x.name == "div" else None
                if f and "Missão" in txt(f):
                    d["missao"] = txt(x.find("p"))
        else:
            d.setdefault("outros", []).append([nome, " ".join(txt(x) for x in els)])
    if "missao" not in d:
        for f in sec.select("span.f"):
            if "Missão" in txt(f):
                d["missao"] = txt(f.find_parent("div").find("p"))
    return d


saida = {"semanas": [], "paginas": []}
for caminho in sys.argv[1:]:
    soup = BeautifulSoup(open(caminho).read(), "html.parser")
    for sec in soup.select("section.page"):
        k = txt(sec.select_one(".kicker span"))
        if re.search(r"semana \w+$", k) and sec.find("h4"):
            saida["semanas"].append(semana(sec))
        else:
            saida["paginas"].append({"id": sec.get("id"), "kicker": k, "titulo": txt(sec.find("h2")), "texto": txt(sec)[:20000]})
json.dump(saida, open(os.path.join(AQUI, "semanas.json"), "w"), ensure_ascii=False, indent=1)
for s in saida["semanas"]:
    print(s["id"], s["en"], "| cena", len(s.get("cena", [])), "| esc", len(s.get("escadas", [])), "| qa", len(s.get("listening", {}).get("qa", [])),
          "| kits", len(s.get("kits", [])), "| leit", len(s.get("leituras", [])), "| missão", bool(s.get("missao")), "| outros", [o[0] for o in s.get("outros", [])])
print("páginas:", [(p["id"], p["kicker"]) for p in saida["paginas"]])
