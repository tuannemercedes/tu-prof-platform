"""Gera os áudios das aulas com as vozes neurais da Microsoft Azure.

Roda no GitHub Actions (workflow "Gerar áudios"), que tem a chave em segredo.
Lê uma lista de pedidos em JSON: [{"arquivo": "public/audio/...mp3", "voz": "es-MX-DaliaNeural",
"texto": "...", "velocidade": "-5%"}] e gera só os arquivos que ainda não existem.

Uso: python3 scripts/audio/azure_tts.py scripts/audio/pedidos.json
"""
import json, os, sys, time, urllib.request, urllib.error
from xml.sax.saxutils import escape

CHAVE = os.environ.get("AZURE_SPEECH_KEY", "").strip()
REGIAO = os.environ.get("AZURE_SPEECH_REGION", "brazilsouth").strip()
URL = f"https://{REGIAO}.tts.speech.microsoft.com/cognitiveservices/v1"


def ssml(voz, texto, velocidade):
    lingua = "-".join(voz.split("-")[:2])
    return (
        f'<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="{lingua}">'
        f'<voice name="{voz}"><prosody rate="{velocidade}">{escape(texto)}</prosody></voice></speak>'
    ).encode("utf-8")


def sintetizar(voz, texto, velocidade="-4%"):
    req = urllib.request.Request(URL, data=ssml(voz, texto, velocidade), method="POST", headers={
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


def main():
    if not CHAVE:
        print("Sem a chave AZURE_SPEECH_KEY nos segredos do GitHub: nada foi gerado.")
        return
    pedidos = json.load(open(sys.argv[1]))
    feitos, falhas = 0, []
    for p in pedidos:
        destino = p["arquivo"]
        if os.path.exists(destino) and not p.get("refazer"):
            continue
        os.makedirs(os.path.dirname(destino), exist_ok=True)
        try:
            audio = sintetizar(p["voz"], p["texto"], p.get("velocidade", "-4%"))
        except RuntimeError as e:
            falhas.append(f"{destino}: {e}")
            continue
        with open(destino, "wb") as f:
            f.write(audio)
        feitos += 1
        time.sleep(0.15)
    print(f"áudios gerados: {feitos} de {len(pedidos)} pedidos")
    for f in falhas:
        print("FALHOU", f)
    if falhas and not feitos:
        sys.exit(1)


if __name__ == "__main__":
    main()
