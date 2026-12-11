"""Página provisória do Átrio do «O Portal · Inglês» (11/12/2026), para a estrutura aparecer na trilha
enquanto os roteiros em inglês são escritos. Sai quando o Átrio de verdade entrar.
Uso: python3 scripts/portal-ingles/em_construcao.py"""
import os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, os.path.join(RAIZ, "scripts", "chave"))
import gerar as G  # noqa: E402

G.TOPO = G.TOPO.replace('lang="es"', 'lang="en"').replace("<span>Espanhol Chave</span>", "<span>O Portal · Inglês</span>")


def salvar(rel, conteudo):
    destino = os.path.join(G.PUB, "portal-ingles", rel)
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    with open(destino, "w") as f:
        f.write(conteudo)
    return f"/portal-ingles/{rel}"


G.salvar = salvar
caps = [("I", "Express", "Sair do silêncio: apresentar-se, falar do trabalho, acompanhar a reunião, dar status e fazer a sua intervenção."),
        ("II", "Connect", "Do falar ao conversar: opinar, discordar, conduzir videochamadas, atender clientes, escrever e-mails e mensagens."),
        ("III", "Position", "Ser ouvido: apresentações, dados, propostas, objeções, negociação e feedback."),
        ("IV", "Act", "Atuar como líder: reuniões e equipes internacionais, conversas difíceis e a Travessia Final.")]
corpo = ('<div class="card dark"><p class="k">Em construção</p><h3>O Portal em inglês está sendo preparado</h3>'
         '<p style="margin:0">É o mesmo Portal do espanhol, agora em inglês: doze meses, quatro capítulos e uma situação de trabalho por semana, '
         'com Encontro de Carreira ao vivo. As aulas entram aqui conforme cada capítulo ficar pronto.</p></div>'
         '<h2>Os quatro capítulos</h2><div class="grid2">'
         + "".join(f'<div class="card"><p class="k">Capítulo {n}</p><h3>{t}</h3><p style="margin:0">{d}</p></div>' for n, t, d in caps)
         + '</div><p class="nota">Página provisória da estrutura. O Átrio de verdade substitui esta página.</p>')
print(G.pagina_livre("atrio/em-construcao.html", "O Portal · Inglês · O Átrio", "Em construção", "A estrutura do Portal em inglês, enquanto os roteiros são escritos.", corpo, "O Portal · Inglês"))
