"""Gera os áudios das aulas com as vozes neurais da Microsoft Azure.

Roda no GitHub Actions (workflow "Gerar áudios"), que tem a chave em segredo.
Lê uma lista de pedidos em JSON: [{"arquivo": "public/audio/...mp3", "voz": "es-MX-DaliaNeural",
"texto": "...", "velocidade": "-5%"}] e gera só os arquivos que ainda não existem.

Uso: python3 scripts/audio/azure_tts.py scripts/audio/pedidos.json
"""
import hashlib, json, os, sys, time, urllib.request, urllib.error
from xml.sax.saxutils import escape

CHAVE = os.environ.get("AZURE_SPEECH_KEY", "").strip()
REGIAO = os.environ.get("AZURE_SPEECH_REGION", "").strip() or "brazilsouth"
URL = f"https://{REGIAO}.tts.speech.microsoft.com/cognitiveservices/v1"


def ssml(voz, texto, velocidade, tom=None):
    lingua = "-".join(voz.split("-")[:2])
    pitch = f' pitch="{tom}"' if tom else ""
    return (
        f'<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="{lingua}">'
        f'<voice name="{voz}"><prosody rate="{velocidade}"{pitch}>{escape(texto)}</prosody></voice></speak>'
    ).encode("utf-8")


def sintetizar(voz, texto, velocidade="-4%", tom=None):
    req = urllib.request.Request(URL, data=ssml(voz, texto, velocidade, tom), method="POST", headers={
        "Ocp-Apim-Subscription-Key": CHAVE,
        "Content-Type": "application/ssml+xml",
        "X-Microsoft-OutputFormat": "audio-24khz-48kbitrate-mono-mp3",
        "User-Agent": "tu-prof-platform",
    })
    for tentativa in range(5):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503) and tentativa < 4:
                time.sleep(2 + tentativa * 3)
                continue
            raise RuntimeError(f"erro {e.code} na voz {voz}: {e.read()[:300]!r}")


MANIFESTO = "scripts/audio/feitos-azure.json"  # arquivo -> assinatura do que já foi gerado pela Azure


def assinatura(p):
    campos = [p.get("voz"), p.get("texto"), p.get("velocidade"), p.get("juntar")]
    if p.get("tom"):  # só entra quando existe, para não mudar a assinatura dos áudios antigos
        campos.append(p["tom"])
    base = json.dumps(campos, ensure_ascii=False)
    return hashlib.sha1(base.encode()).hexdigest()[:16]


def pausa():
    """Silêncio curto entre as falas de uma cena, no mesmo formato dos áudios."""
    caminho = "/tmp/pausa-azure.mp3"
    if not os.path.exists(caminho):
        corpo = ('<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="es-MX">'
                 '<voice name="es-MX-DaliaNeural"><break time="700ms"/></voice></speak>').encode()
        req = urllib.request.Request(URL, data=corpo, method="POST", headers={
            "Ocp-Apim-Subscription-Key": CHAVE, "Content-Type": "application/ssml+xml",
            "X-Microsoft-OutputFormat": "audio-24khz-48kbitrate-mono-mp3", "User-Agent": "tu-prof-platform"})
        with urllib.request.urlopen(req, timeout=60) as r, open(caminho, "wb") as f:
            f.write(r.read())
    return open(caminho, "rb").read()


def main():
    if not CHAVE:
        print("Sem a chave AZURE_SPEECH_KEY nos segredos do GitHub: nada foi gerado.")
        return
    pedidos = json.load(open(sys.argv[1]))
    feitos_antes = json.load(open(MANIFESTO)) if os.path.exists(MANIFESTO) else {}
    feitos_agora = dict(feitos_antes)
    feitos, falhas = 0, []
    # Primeiro as falas; as cenas (juntar) por último, quando as falas já são da Azure.
    pedidos.sort(key=lambda p: "juntar" in p)
    for p in pedidos:
        destino = p["arquivo"]
        sig = assinatura(p) if "juntar" not in p else hashlib.sha1("|".join(feitos_agora.get(a, "?") for a in p["juntar"]).encode()).hexdigest()[:16]
        if feitos_antes.get(destino) == sig and os.path.exists(destino):
            continue
        if "juntar" in p:
            if not all(feitos_agora.get(a) for a in p["juntar"]):
                continue
            silencio = pausa()
            with open(destino, "wb") as f:
                for i, a in enumerate(p["juntar"]):
                    if i:
                        f.write(silencio)
                    f.write(open(a, "rb").read())
            feitos_agora[destino] = sig
            feitos += 1
            continue
        os.makedirs(os.path.dirname(destino), exist_ok=True)
        try:
            audio = sintetizar(p["voz"], p["texto"], p.get("velocidade", "-4%"), p.get("tom"))
        except RuntimeError as e:
            falhas.append(f"{destino}: {e}")
            continue
        with open(destino, "wb") as f:
            f.write(audio)
        feitos_agora[destino] = sig
        feitos += 1
        if feitos % 50 == 0:
            json.dump(feitos_agora, open(MANIFESTO, "w"), indent=0)
        time.sleep(0.15)
    json.dump(feitos_agora, open(MANIFESTO, "w"), indent=0)
    print(f"áudios gerados: {feitos} de {len(pedidos)} pedidos")
    for f in falhas:
        print("FALHOU", f)
    if falhas and not feitos:
        sys.exit(1)


if __name__ == "__main__":
    main()
