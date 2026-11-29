"""Capítulo II · Conectar: abertura, semanas 14 a 23 e Marco II (semanas 24 e 25)."""
from construir import G, exercicios, kit
from base import missao, video
from cap2_a import S14, S15, S16, S17, S18
from cap2_b import S19, S20, S21, S22, S23

R = "O Portal · Capítulo II"
SEMANAS = [S14, S15, S16, S17, S18, S19, S20, S21, S22, S23]


def abertura():
    linhas = [[f"Semana {s['n']}", f'<span class="es">{s["es"]}</span>', s["pt"]] for s in SEMANAS]
    corpo = (
        '<div class="card dark"><p class="k">Do falar ao conversar</p><p style="margin:0">No Capítulo I, você saiu do silêncio: apresentou-se, deu status, fez a sua intervenção. '
        "Agora o outro lado também fala: concorda, discorda, reclama, pergunta, convida para almoçar. "
        "Neste capítulo, você aprende a conversar: opinar, discordar sem atrito, conduzir uma call, atender um cliente, escrever e contar uma história que aproxima.</p></div>"
        + "<h2>As dez situações<small>Da reunião ao almoço: a relação de trabalho inteira.</small></h2>"
        + G.tabela(["Quando", "Situação", "O que você treina"], linhas)
        + '<div class="grid2">'
        + '<div class="missao"><p class="k">Marco II · semanas 24 e 25</p><p style="margin:0">O capítulo termina com o segundo rito do Portal: '
        "seis minutos de uma conversa real do seu trabalho, com um colega da turma no outro papel. Na semana 24, vocês ensaiam; na 25, conversam ao vivo, com gravação.</p></div>"
        + '<div class="card"><p class="k">A regra de idioma do capítulo</p><p class="es" style="margin:0 0 6px">Escucha antes de responder. Conectar es también escuchar.</p>'
        + '<p style="margin:0">A narração dos vídeos agora é toda em espanhol; o português aparece só nas notas rápidas do bloco de erros. As cenas continuam com tradução, para quando você precisar.</p></div>'
        + "</div>"
    )
    return G.pagina_livre("cap2/abertura.html", "Capítulo II · Conectar", "Do falar ao conversar", "Dez situações de relação no trabalho e o segundo rito do Portal.", corpo, R)


def marco2():
    corpo = (
        '<div class="card dark"><p class="k">O que é</p><p style="margin:0">Seis minutos de uma conversa real do seu trabalho, em espanhol, do começo ao fim. '
        "Você escolhe a situação: atender um cliente, alinhar algo com um colega de outro país, um almoço, uma divergência. "
        "Um colega da turma faz o outro papel e pode reagir de forma inesperada, como na vida real.</p></div>"
        + "<h2>Como funciona</h2>"
        + G.tabela(["Quando", "O que acontece"], [
            ["Semana 23", "Formar as duplas e escolher a conversa."],
            ["Semana 24 · Ensaio", "Cada um escreve o briefing do outro papel. Em duplas, cada conversa é ensaiada duas vezes, e o briefing é ajustado entre os ensaios."],
            ["Semana 25 · Marco II", "Cada dupla faz duas conversas de 6 minutos, com os papéis invertidos. A turma assiste e a conversa é gravada."],
            ["Na mesma semana", "Você recebe por escrito a análise completa nas cinco dimensões, com um foco para o Capítulo III."],
        ])
        + "<h2>O briefing<small>Você escreve para o colega que vai fazer o outro papel.</small></h2>"
        + '<div class="grid2">'
        + '<div class="card"><p class="k">Briefing · 5 linhas</p><ul class="lista">'
        + "<li><span class=\"es\">Quién eres</span>: nome e cargo.</li>"
        + "<li><span class=\"es\">Qué empresa</span>: onde trabalha e de que país é.</li>"
        + "<li><span class=\"es\">Qué quieres en esta conversación</span>.</li>"
        + "<li><span class=\"es\">Qué te preocupa</span>.</li>"
        + "<li><span class=\"es\">Cómo eres</span>: direto, formal, desconfiado…</li></ul></div>"
        + '<div class="card"><p class="k">O meu objetivo · 1 frase</p><p class="es">Al final de la conversación, quiero…</p>'
        + '<p style="margin:0">A regra é ter um objetivo claro, não um roteiro decorado. Se o colega reagir diferente do esperado, você volta ao objetivo.</p></div>'
        + "</div>"
        + "<h2>O que você leva do capítulo<small>Toque para ouvir e repita em voz alta.</small></h2>"
        + '<div class="card">'
        + "".join(
            f'<div class="expr"><button type="button" class="ouvir" data-ouvir="{G.audio(e)}" aria-label="Ouvir">▶</button><div><span class="es">{e}</span><span class="pt">{x}</span></div></div>'
            for e, x in [
                ("Desde mi punto de vista, …", "Opinar, com uma razão."),
                ("Entiendo tu punto, pero…", "Discordar sem atrito."),
                ("Si entendí bien, lo que necesitas es…", "Confirmar o que o outro disse."),
                ("Lo que vamos a hacer es lo siguiente:", "Propor uma solução."),
                ("Te cuento algo que me pasó…", "Contar um caso para aproximar."),
                ("Perfecto, quedamos así.", "Fechar com o acordo claro."),
            ]
        )
        + "</div>"
        + '<div class="grid2">'
        + '<div class="card"><p class="k">No dia</p><p style="margin:0">A turma escuta sem interromper. A cada três conversas, um feedback geral, sem nomes: o que funcionou e duas ou três frases para a turma corrigir. '
        "Aqui não há retorno individual ao vivo: a análise de cada um vai por escrito, com foco em escuta, registro e tom, o coração do Capítulo II.</p></div>"
        + '<div class="card"><p class="k">Antes da conversa</p>'
        + '<div class="check">'
        + "".join(f'<label><input type="checkbox"> {t}</label>' for t in [
            "Escolhi uma conversa real do meu trabalho",
            "Entreguei o briefing ao meu colega",
            "Sei o meu objetivo numa frase",
            "Decidi o registro: tú ou usted",
            "Revisei as expressões do capítulo",
        ])
        + "</div></div></div>"
        + '<p class="nota">A conversa é gravada e vai para o seu Diário de Bordo. Depois do rito, você vai ouvi-la ao lado da sua Primera Voz.</p>'
    )
    return G.pagina_livre("cap2/marco-ii.html", "Rito · semanas 24 e 25", "Marco II: uma conversa real", "Seis minutos de uma conversa do seu trabalho, com alguém que reage, pergunta e discorda.", corpo, R)


def semana(s):
    url_ex, total = exercicios(s)
    titulo_m, texto_m, entrega = s["missao"]
    itens = [
        video(f"Preparação · {s['es']}"),
        {"tipo": "html", "titulo": "Kit da situação", "url": kit(s)},
        {"tipo": "html", "titulo": f"Exercícios ({total})", "url": url_ex, "exercicios": total},
        missao(f"Missão da Semana · {titulo_m}", texto_m, entrega=entrega),
    ]
    if s["n"] == 23:
        itens.append(missao(
            "Marco II · A minha conversa",
            "Escreva qual conversa do seu trabalho você vai usar no Marco II, quem é a sua dupla e, numa frase, o seu objetivo: «Al final de la conversación, quiero…».",
            entrega="texto",
        ))
    return {"titulo": f"Semana {s['n']} · {s['es']}", "itens": itens}


def gerar():
    fases = [{"titulo": "Abertura do capítulo", "itens": [
        video("Vídeo · Capítulo II, Conectar"),
        {"tipo": "html", "titulo": "O Capítulo II: as dez situações", "url": abertura()},
    ]}]
    fases += [semana(s) for s in SEMANAS]
    fases.append({"titulo": "Marco II · semanas 24 e 25", "itens": [
        {"tipo": "html", "titulo": "Marco II: como funciona e o briefing", "url": marco2()},
        missao(
            "Marco II · O briefing",
            "Escreva o briefing do outro papel da sua conversa, em espanhol, em cinco linhas: quién eres, qué empresa, qué quieres, qué te preocupa, cómo eres. "
            "Na última linha, o seu objetivo: «Al final de la conversación, quiero…». Entregue até o ensaio da semana 24.",
            entrega="texto",
        ),
        dict(missao(
            "Diário de Bordo · Da Primera Voz ao Marco II",
            "Depois do Marco II, ouça a gravação da sua conversa ao lado da sua Primera Voz. Escreva (ou grave) o que mudou: na escuta, no registro, no tom, no que você conseguiu responder sem preparar.\n\nQuando você guardar este registro, o Capítulo II se fecha, e você recebe o selo do capítulo.",
            entrega="registro",
        ), conclui_modulo=True),
    ]})
    return {
        "titulo": "Capítulo II · Conectar",
        "descricao": "Do falar ao conversar: opinar, concordar e discordar, conduzir videochamadas, ligar, atender e acalmar um cliente, escrever e-mails e mensagens, almoçar com um cliente e contar um caso. Termina no Marco II.",
        "capa": "/capas-prontas/smalltalk.jpg",
        "fases": fases,
    }
