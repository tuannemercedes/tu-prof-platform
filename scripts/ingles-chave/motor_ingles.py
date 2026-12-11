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
# na página «Vozes de inglês · Tu Prof»; ao trocar aqui, o gerador da Azure refaz os áudios.
VOZES = {
    "narradora": "en-US-JennyNeural",  # narradora da Tu Prof, americana neutra (escolhida em 11/12)
    "sarah": "en-CA-ClaraNeural",      # canadense, gestora
    "dan": "en-US-BrianNeural",        # americano de Chicago, rápido
    "priya": "en-IN-NeerjaNeural",     # indiana, dados
    "oliver": "en-GB-RyanNeural",      # britânico, VP de Estratégia
    "emeka": "en-NG-AbeoNeural",       # nigeriano, Customer Success
    "chloe": "en-AU-NatashaNeural",    # australiana, design
    "andrea": "en-US-EmmaNeural",      # mexicana, não nativa (a Azure não tem inglês com sotaque mexicano)
}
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
        {"arquivo": "public" + c, "voz": VOZES[v], "texto": para_falar(t), "velocidade": VELOCIDADE.get(v, "-4%")}
        for c, (v, t) in sorted(PEDIDOS.items())
    ]
    json.dump(lista, open(saida, "w"), ensure_ascii=False, indent=0)
    print("pedidos para a Azure:", len(lista))


