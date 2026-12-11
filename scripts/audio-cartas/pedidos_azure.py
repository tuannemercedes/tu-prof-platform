"""Monta os pedidos de áudio das Cartas para a Azure (mesmo fluxo dos áudios das aulas).
Uso: python3 scripts/audio-cartas/pedidos_azure.py frases.json
frases.json = lista de [idioma, frase correta] (exporte do banco:
  select json_agg(json_build_array(idioma, correta)) from (select distinct idioma, correta from cartas where audio_path is null) x;)
Grava scripts/audio/cartas.json; o workflow "Gerar áudios" gera os mp3 em public/audio/cartas
e o manifesto lib/cartas-audio.json é atualizado aqui (o nome do arquivo é o mesmo de antes).
"""
import hashlib, json, os, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
VOZES = {"espanhol": "es-MX-DaliaNeural", "ingles": "en-US-AvaNeural"}

frases = json.load(open(sys.argv[1]))
pedidos, hashes = [], []
for idioma, texto in frases:
    if idioma not in VOZES:
        continue
    h = hashlib.sha1(f"{idioma}|{texto}".encode()).hexdigest()[:16]
    falar = texto.replace("A/B", "A B").replace("…", ".")
    pedidos.append({"arquivo": f"public/audio/cartas/{h}.mp3", "voz": VOZES[idioma], "texto": falar, "velocidade": "-8%"})
    hashes.append(h)
json.dump(pedidos, open(os.path.join(RAIZ, "scripts/audio/cartas.json"), "w"), ensure_ascii=False, indent=0)
manifesto = os.path.join(RAIZ, "lib/cartas-audio.json")
antes = set(json.load(open(manifesto))) if os.path.exists(manifesto) else set()
json.dump(sorted(antes | set(hashes)), open(manifesto, "w"))
print("pedidos:", len(pedidos))
