"""Gera o roteiro de cada encontro (o que faremos em sala) a partir de temas_espanhol.py.
Uso: python3 roteiro.py > /tmp/roteiro.sql"""
from temas_espanhol import TEMAS

def roteiro(t):
    vocab = ", ".join(p for p, _ in t["vocab"][:6])
    linhas = [
        f"1. Abertura (5 min): cada pessoa responde «{t['abre']}»",
        f"2. Aquecimento (10 min): vocabulário da ficha ({vocab}…) e as expressões-chave, com exemplos dos participantes.",
        f"3. Conversa em duplas (15 min): perguntas para começar — {' · '.join(t['facil'][:2])}",
        f"4. Roda aberta (20 min): perguntas para ir mais fundo — {' · '.join(t['fundo'][:2])}",
        "5. Erros do brasileiro (5 min): " + "; ".join(f"«{e}» → «{c.split(' · ')[0]}»" for e, c, _ in t["erros"]),
        "6. Fechamento (5 min): cada um diz uma palavra ou expressão nova que vai usar na semana.",
        f"Para levar pronto: {t['prepara']}",
    ]
    return "\n".join(linhas)

q = lambda s: "'" + s.replace("'", "''") + "'"
for t in TEMAS:
    print(f"update public.clube_temas set roteiro = {q(roteiro(t))} where data = '{t['data']}' and idioma = 'espanhol' and roteiro is null;")
