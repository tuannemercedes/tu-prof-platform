"""Capítulo I · Expresar: abertura, semanas 1 a 10 e Primera Voz."""
from construir import G, exercicios, kit
from base import missao, video
from cap1_a import S1, S2, S3, S4, S5
from cap1_b import S6, S7, S8, S9, S10

R = "O Portal · Capítulo I"
SEMANAS = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10]


def abertura():
    linhas = [[f"Semana {s['n']}", f'<span class="es">{s["es"]}</span>', s["pt"]] for s in SEMANAS]
    corpo = (
        '<div class="card dark"><p class="k">Despertar</p><p style="margin:0">Você entende quase tudo numa reunião, mas fala pouco, ou não fala. '
        "Nas próximas dez semanas, isso muda: ao fim do capítulo, você participa de uma reunião em espanhol sem voltar ao português.</p></div>"
        + "<h2>As dez situações<small>Repare que elas seguem a ordem de uma reunião de verdade.</small></h2>"
        + G.tabela(["Quando", "Situação", "O que você treina"], linhas)
        + '<div class="grid2">'
        + '<div class="missao"><p class="k">Primera Voz · semanas 11 e 12</p><p style="margin:0">O capítulo termina com o primeiro rito do Portal: uma apresentação de cinco minutos sobre um tema livre, '
        "que você conhece bem e gosta de contar. Você apresenta para a turma e recebe o comentário ao vivo. O tema é escolhido até a semana 8.</p></div>"
        + '<div class="card"><p class="k">Um conselho para o capítulo</p><p class="es" style="margin:0 0 6px">Cada vez que tengas una reunión, intenta decir una frase en español. Solo una.</p>'
        + '<p style="margin:0">Nesta fase, a narração dos vídeos é em espanhol, com pausas em português para explicar, e as cenas têm tradução.</p></div>'
        + "</div>"
    )
    return G.pagina_livre("cap1/abertura.html", "Capítulo I · Expresar", "Sair do silêncio", "Dez situações de trabalho e o primeiro rito do Portal.", corpo, R)


def primera_voz():
    corpo = (
        '<div class="card dark"><p class="k">O que é</p><p style="margin:0">Uma apresentação de cinco minutos, só sua, do começo ao fim, para a turma. '
        "O tema é livre: um hobby, uma viagem, um livro, uma paixão, algo do seu trabalho que você ama explicar. A regra é uma só: um assunto que você conhece bem e gosta de contar.</p></div>"
        + "<h2>Como montar</h2>"
        + '<div class="card"><ul class="lista">'
        + "<li>De quatro a cinco slides, com pouco texto: imagens, uma palavra-chave, um número. O slide ajuda; quem apresenta é você.</li>"
        + "<li>Escreva o roteiro em espanhol, leia em voz alta, cronometre e corte até caber em cinco minutos.</li>"
        + "<li>Não decore palavra por palavra: decore a ordem das ideias.</li>"
        + "<li>Use tudo o que treinou no capítulo: apresentar-se, contar no passado, falar de rotina, explicar um processo com números.</li></ul></div>"
        + "<h2>Uma estrutura que funciona<small>Toque para ouvir cada frase de ligação.</small></h2>"
        + '<div class="card">'
        + "".join(
            f'<div class="expr"><button type="button" class="ouvir" data-ouvir="{G.audio(e)}" aria-label="Ouvir">▶</button><div><span class="es">{e}</span><span class="pt">{x}</span></div></div>'
            for e, x in [
                ("Hoy les voy a hablar de…", "Abertura: o tema, numa frase."),
                ("Elegí este tema porque…", "Por que ele importa para você."),
                ("Lo primero que quiero mostrarles es…", "A primeira ideia."),
                ("Algo que poca gente sabe es que…", "Uma curiosidade, um dado, uma história."),
                ("Para terminar, …", "A conclusão: o que você quer que a turma leve."),
                ("Muchas gracias. ¿Alguna pregunta?", "O fechamento."),
            ]
        )
        + "</div>"
        + '<div class="grid2">'
        + '<div class="card"><p class="k">No dia</p><p style="margin:0">Você apresenta sem interrupção. No fim, dois colegas dizem algo de que gostaram e o facilitador comenta ao vivo: '
        "o que funcionou e, às vezes, um ou dois pontos pequenos. A análise completa, nas cinco dimensões, chega por escrito só para você, na mesma semana.</p></div>"
        + '<div class="card"><p class="k">Antes de apresentar</p>'
        + '<div class="check">'
        + "".join(f'<label><input type="checkbox"> {t}</label>' for t in [
            "Ensaiei em voz alta e cabe em 5 minutos",
            "Os slides têm pouco texto",
            "Sei a ordem das ideias sem ler",
            "Testei o compartilhamento de tela",
            "Revisei ser e estar, os números e os verbos no passado",
        ])
        + "</div></div></div>"
        + '<p class="nota">A apresentação é gravada e vai para o seu Diário de Bordo. Depois do rito, você vai ouvi-la ao lado da gravação do ponto zero, do Átrio.</p>'
    )
    return G.pagina_livre("cap1/primera-voz.html", "Rito · semanas 11 e 12", "Como preparar a sua Primera Voz", "A primeira vez que você vai ouvir a sua voz em espanhol por cinco minutos seguidos.", corpo, R)


def semana(s):
    url_ex, total = exercicios(s)
    titulo_m, texto_m, entrega = s["missao"]
    itens = [
        video(f"Preparação · {s['es']}"),
        {"tipo": "html", "titulo": "Kit da situação", "url": kit(s)},
        {"tipo": "html", "titulo": f"Exercícios ({total})", "url": url_ex, "exercicios": total},
        missao(f"Missão da Semana · {titulo_m}", texto_m, entrega=entrega),
    ]
    if s["n"] == 8:
        itens.append(missao(
            "Primera Voz · O meu tema",
            "Escreva o tema da sua Primera Voz e, em duas ou três frases, por que você o escolheu. O facilitador confirma o tema ou ajuda a ajustar o foco.",
            entrega="texto",
        ))
    return {"titulo": f"Semana {s['n']} · {s['es']}", "itens": itens}


def gerar():
    fases = [{"titulo": "Abertura do capítulo", "itens": [
        video("Vídeo · Capítulo I, Expresar"),
        {"tipo": "html", "titulo": "O Capítulo I: as dez situações", "url": abertura()},
    ]}]
    fases += [semana(s) for s in SEMANAS]
    fases.append({"titulo": "Primera Voz · semanas 11 e 12", "itens": [
        video("Vídeo · Como preparar a sua Primera Voz"),
        {"tipo": "html", "titulo": "Primera Voz: estrutura e checklist", "url": primera_voz()},
        dict(missao(
            "Diário de Bordo · Da primeira linha à Primera Voz",
            "Depois da sua Primera Voz, ouça a gravação ao lado do seu ponto zero, do Átrio. Escreva (ou grave) o que mudou: no ritmo, na confiança, no que você conseguiu dizer sem voltar ao português.\n\nQuando você guardar este registro, o Capítulo I se fecha, e você recebe o selo do capítulo.",
            entrega="registro",
        ), conclui_modulo=True),
    ]})
    return {
        "titulo": "Capítulo I · Expresar",
        "descricao": "Sair do silêncio: apresentar-se, falar do trabalho e da empresa, acompanhar a reunião, pedir esclarecimentos, dar status, combinar próximos passos e fazer a sua intervenção. Termina na Primera Voz.",
        "capa": "/capas-prontas/apresentar.jpg",
        "fases": fases,
    }
