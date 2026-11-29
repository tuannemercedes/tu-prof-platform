"""O Átrio: boas-vindas e semana 0 do Portal."""
from construir import G
from base import missao, video

R = "O Portal · Átrio"


def como_funciona():
    corpo = (
        '<div class="card dark"><p class="k">A promessa</p><p style="margin:0;font-size:19px;font-weight:700">'
        "«Treine hoje as conversas que podem ampliar a sua atuação amanhã.»</p></div>"
        "<h2>Os quatro capítulos do ano<small>Cada um termina num rito, em que você mostra o quanto avançou.</small></h2>"
        + G.tabela(
            ["Capítulo", "O que você conquista", "Rito"],
            [
                ["I · Expresar", "Sair do silêncio: apresentar-se, falar do trabalho, acompanhar a reunião, perguntar e intervir.", "Primera Voz"],
                ["II · Conectar", "Construir relações: opinar, discordar com educação, calls, clientes, e-mails e almoços.", "Marco II"],
                ["III · Posicionar", "Ser ouvido: apresentar resultados e projetos, defender propostas, negociar, dar feedback.", "Marco III"],
                ["IV · Actuar", "Conduzir: liderar reuniões, negociações complexas, entrevistas, networking e conversas difíceis.", "Travessia Final"],
            ],
        )
        + "<h2>A sua semana<small>Cerca de 3 a 4 horas, sempre no mesmo ritmo.</small></h2>"
        + G.tabela(
            ["Quando", "O quê", "Para quê"],
            [
                ["Antes", "Preparação gravada (12 min) e kit da situação", "Ver como um profissional nativo resolve a situação e pegar as palavras para isso."],
                ["Antes", "Exercícios da semana (15 min)", "Chegar ao encontro com as expressões e os erros da semana já treinados."],
                ["Ao vivo", "Encontro de Carreira (90 min)", "Adaptar a situação ao seu trabalho, simular com a turma e receber feedback."],
                ["Ao vivo", "Club Tu Prof (60 min)", "Usar o espanhol no cotidiano, na cultura e na atualidade, sem avaliação."],
                ["Depois", "Missão da Semana", "Levar a situação para o seu trabalho de verdade."],
                ["Depois", "Diário de Bordo (5 min)", "Registrar como foi a missão e as frases que você quer guardar."],
            ],
        )
        + '<div class="grid2">'
        + '<div class="card"><p class="k">A regra da casa</p><p>Aqui todo mundo erra. Nos treinos, ninguém é exposto: a correção vai para a turma, sem dizer quem errou.</p>'
        + "<p style=\"margin:0\">Uma vez por mês você recebe um retorno só seu, com os seus pontos fortes e o que treinar.</p></div>"
        + '<div class="card"><p class="k">O Diário de Bordo</p><p>É o seu registro do ano: missões, gravações, feedbacks e frases que você quer guardar.</p>'
        + "<p style=\"margin:0\">Antes de uma reunião importante, é ali que você volta.</p></div>"
        + "</div>"
        + '<p class="nota">«Aquí lo importante no es hablar perfecto. Es hablar.» Na Trilha, cada semana tem a preparação, o kit, os exercícios e a missão, nessa ordem.</p>'
    )
    return G.pagina_livre("atrio/como-funciona.html", "Antes do Átrio", "Como funciona o Portal", "Doze meses, quatro capítulos e uma situação de trabalho por semana.", corpo, R)


def o_atrio():
    corpo = (
        '<div class="card dark"><p class="k">O primeiro encontro</p><p style="margin:0">O átrio é a entrada de um edifício, o lugar onde as pessoas se encontram antes de entrar. '
        "No Átrio a turma se conhece, combina como vai trabalhar junta e cada um grava a sua primeira fala do Portal.</p></div>"
        + "<h2>O que acontece nos 90 minutos</h2>"
        + G.tabela(
            ["Momento", "O que fazemos"],
            [
                ["Boas-vindas", "Os quatro capítulos do ano e a regra da casa."],
                ["Rompe-gelo", "O jogo «Una palabra, un porqué»: cada um escolhe um cartão, diz a sua palavra e conta o motivo. Duas rodadas, uma do dia a dia e uma do trabalho."],
                ["Combinados", "Os acordos da turma."],
                ["Plataforma", "Um tour pela Trilha, pelo Plano e pela Evolução. Você escreve a primeira linha do seu Diário."],
                ["Ponto zero", "Cada um grava 2 minutos respondendo a uma pergunta. Só você vai ouvir essa gravação de novo, na última semana do Portal."],
            ],
        )
        + '<h2>Nuestros acuerdos<small>A turma acrescenta os seus no encontro.</small></h2><div class="card"><ul class="lista">'
        + "<li><span class=\"es\">Cámara encendida.</span></li>"
        + "<li><span class=\"es\">Intentar antes de traducir.</span></li>"
        + "<li><span class=\"es\">En las simulaciones, el feedback es para todos, sin nombres.</span></li>"
        + "<li><span class=\"es\">Lo que contamos de nuestro trabajo queda aquí.</span></li></ul></div>"
        + '<div class="missao"><p class="k">A pergunta do ponto zero</p><p class="es" style="font-size:19px;margin:0 0 8px">¿Me cuentas qué haces en tu trabajo y qué te gustaría lograr con el español?</p>'
        + '<button type="button" class="ouvir" data-ouvir="' + G.audio("¿Me cuentas qué haces en tu trabajo y qué te gustaría lograr con el español?", "mx") + '">▶ Ouvir a pergunta</button>'
        + "<p style=\"margin:8px 0 0\">É a mesma pergunta da sua conversa de diagnóstico. Responda como conseguir, sem preparar texto: o ponto zero vale justamente por ser espontâneo.</p></div>"
    )
    return G.pagina_livre("atrio/o-atrio.html", "Semana 0 · O Átrio", "O Átrio: o primeiro encontro", "Antes de começar a viagem, a turma se conhece.", corpo, R)


def gerar():
    return {
        "titulo": "O Átrio · Boas-vindas ao Portal",
        "descricao": "A entrada do Portal: como funcionam os doze meses, os combinados da turma, a primeira linha do Diário de Bordo e a gravação do seu ponto zero.",
        "capa": "/capas-prontas/smalltalk.jpg",
        "sem_selo": True,
        "fases": [
            {"titulo": "Boas-vindas", "itens": [
                video("Vídeo · Bienvenidos al Portal"),
                {"tipo": "html", "titulo": "Como funciona o Portal", "url": como_funciona()},
            ]},
            {"titulo": "Semana 0 · O Átrio", "itens": [
                {"tipo": "html", "titulo": "O Átrio: o primeiro encontro", "url": o_atrio()},
                missao(
                    "Diário de Bordo · A primeira linha",
                    "Escreva a primeira frase do seu Diário de Bordo: «Em doze meses, quero conseguir…». Pode ser em espanhol ou em português. Hoje vale tudo.\n\nPense numa situação concreta do seu trabalho: a reunião em que você quer falar, o cliente que você quer atender, a apresentação que você quer fazer.",
                    entrega="registro",
                ),
                missao(
                    "Diário de Bordo · Ponto zero",
                    "Grave 2 minutos respondendo, em espanhol: «¿Me cuentas qué haces en tu trabajo y qué te gustaría lograr con el español?»\n\nNo Átrio, você grava numa sala sozinho. Se não pôde estar no encontro, grave aqui. Ninguém mais vai ouvir esta gravação: ela é o seu ponto de partida, e você vai ouvi-la de novo na última semana do Portal.",
                    entrega="registro",
                ),
            ]},
        ],
    }
