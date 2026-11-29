"""Espanhol Chave · Módulo 4 · Planos, agora e mensagens (roteiro de 28/11/2026).
Fecha a Base: Desafio da Base, Fechamento e o Teste de Ponto de Partida (que vai para o Comece aqui)."""
from base import checklist, fill, mc, missao, montar_aula, multi, semaforo, video
from gerar import audio, pagina_exercicios, pagina_livre, tabela
from modulo4_a import AULAS_A
from modulo4_b import AULAS_B

R = "Espanhol Chave · Módulo 4"
AULAS = AULAS_A + AULAS_B


def pronuncia():
    secoes = [{"titulo": "O S, o Z e o C", "sub": "Use o botão Ouvir em cada exercício.", "itens": [
        mc("Ouça. Como soa o S de «casa» em espanhol?", ["como o S de «sapo»", "como o Z de «zebra»"], 0, "Entre vogais, o S do espanhol continua S.", audio="casa", embaralhar=False),
        mc("Ouça. Qual você ouviu?", ["Brasil, com S", "Brazil, com Z"], 0, audio="Soy de Brasil.", embaralhar=False),
        mc("Ouça. Qual você ouviu?", ["empresa (com S)", "empreza (com Z)"], 0, audio="empresa", embaralhar=False),
        mc("Na América Latina, o Z de «zapato» soa como:", ["S", "o Z do português", "o «th» do inglês"], 0, "Seseo: Z e C (antes de E e I) soam como S."),
        mc("Na maior parte da Espanha, o C de «gracias» soa:", ["com a língua entre os dentes, como o «th» do inglês", "como o S", "como o K"], 0, "Você não precisa imitar; precisa reconhecer."),
        multi("Marque as palavras em que o S fica entre vogais (e, em espanhol, continua S):", ["casa", "mesa", "presidente", "Santiago"], [0, 1, 2], "Santiago começa com S: esse nunca vira Z em português."),
        mc("Um teste para saber se você disse S ou Z:", ["a mão na garganta: se vibrar, é Z", "olhar no espelho", "falar mais rápido"], 0),
        mc("Ouça. Quantas vezes o S soa como Z na frase?", ["nenhuma", "duas", "quatro"], 0, audio="La presidenta de la empresa visita Brasil el lunes.", embaralhar=False),
        mc("Ouça. A palavra que você ouviu é:", ["cerveza", "cerbeza"], 0, "Na América Latina: ser-ve-sa.", audio="cerveza", embaralhar=False),
        mc("Ouça a frase. O que o Diego corrige na fala da Camila?", ["o som de Z em «Brasil»", "a palavra «casa»", "o sotaque mexicano"], 0,
           "«De Brasil, con ese. ¡Como casa!»", audio="De Brasil, con ese. ¡Como casa!", voz="mx2"),
    ]}]
    url, total = pagina_exercicios("m4/pronuncia-exercicios.html", "Módulo 4 · Pronúncia em Foco", "O S, o Z e o C", "Brasil se diz com S. Dez exercícios de escuta, e o desafio no fim.", secoes, R)
    return {"titulo": "Pronúncia em Foco · O S, o Z e o C", "itens": [video("Vídeo · O S, o Z e o C"), {"tipo": "html", "titulo": f"Exercícios de escuta ({total})", "url": url, "exercicios": total}]}


def aprender():
    url = pagina_livre("m4/aprender-a-aprender.html", "Módulo 4 · Aprender a Aprender", "Ouvir com e sem legenda", "O método das três passadas: trechos curtos, cada passada com um objetivo.",
        '<div class="card"><p style="margin:0">Assistir a uma série inteira com legenda em português é ótimo para descansar, mas ensina pouco espanhol. Para o ouvido aprender, use trechos curtos e passe por eles mais de uma vez.</p></div>'
        + tabela(["Passada", "Como", "Objetivo"], [["1ª · sem legenda", "Ouvir 2 a 3 minutos sem parar", "Pegar a ideia geral: quem, onde, o quê"], ["2ª · legenda em espanhol", "Ouvir de novo lendo, pausando quando quiser", "Ligar o som à palavra escrita; anotar 3 expressões"], ["3ª · sem legenda", "Ouvir pela última vez", "Perceber o quanto mais você entende agora"]])
        + '<div class="grid2"><div class="card"><p class="k">As três expressões</p><p style="margin:0">As expressões anotadas na segunda passada vão direto para o seu baralho de revisão, do Módulo 3, e para as Cartas da plataforma.</p></div>'
        + '<div class="card"><p class="k">O que escolher</p><p style="margin:0">Uma cena de série, um trecho de entrevista, um vídeo de cinco minutos sobre a sua área. A aba Acervo tem sugestões por módulo.</p></div></div>'
        + '<div class="missao"><p class="k">Missão Chave · esta semana</p><h3>As três passadas</h3><p style="margin:0">Faça as três passadas com um trecho de três minutos da série sugerida na Imersão deste módulo. Conte na comunidade quanto você entendeu na primeira e na terceira passada.</p></div>', R)
    return {"titulo": "Aprender a Aprender · Ouvir com e sem legenda", "itens": [video("Vídeo · As três passadas"), {"tipo": "html", "titulo": "Ouvir com e sem legenda", "url": url}]}


def imersao():
    trecho = "Hola, soy Lucía y soy de Medellín. Le dicen la ciudad de la eterna primavera, porque no hace ni mucho frío ni mucho calor en todo el año. Allá nos tratamos de usted hasta entre amigos. ¿Le provoca un tinto?"
    secoes = [{"titulo": "Colômbia: o país da Lucía", "sub": "Ouça a Lucía no alto da página antes de responder.", "itens": [
        mc("Por que Medellín é chamada de «la ciudad de la eterna primavera»?", ["pelo clima ameno o ano todo", "pelas flores da cidade", "porque é sempre primavera no calendário"], 0),
        mc("Na Colômbia, «un tinto» é:", ["um café preto", "um vinho tinto", "um suco de uva"], 0, "Peça «un tinto» e vem um café."),
        mc("«¡Qué chévere!»", ["Que legal!", "Que caro!", "Que estranho!"], 0),
        mc("«Parce» ou «parcero», muito ouvido em Medellín:", ["amigo, parceiro", "parque", "pai"], 0),
        mc("«Bacano»:", ["muito bom, bacana", "barato", "bagunçado"], 0),
        mc("«Qué pena con usted» é:", ["um pedido de desculpas educado", "uma expressão de pena", "uma reclamação"], 0, "Visto na Aula 5."),
        mc("Em várias regiões da Colômbia, até entre amigos e família se usa:", ["usted", "vos", "vosotros"], 0, "Por isso a Lucía trata todo mundo por usted."),
        mc("Na Colômbia, o clima muda mais com:", ["a altitude", "as estações do ano", "o fuso horário"], 0, "Bogotá, nas montanhas, é fria; Cartagena, no Caribe, é quente o ano todo."),
    ]}]
    url, total = pagina_exercicios("m4/imersao.html", "Módulo 4 · Imersão Cultural", "Colômbia: o país da Lucía",
        f'Medellín, Bogotá nas montanhas, Cartagena no Caribe e o café como identidade nacional. <button type="button" class="ouvir" data-ouvir="{audio(trecho, "co")}">▶ Ouvir a Lucía</button><br><small>Voz sintética, usada só para reconhecer o sotaque. Para o contato leve da semana: a série <i>Cien años de soledad</i> (gravada na Colômbia; confira a disponibilidade no streaming) e as músicas de Carlos Vives e Juanes. Tarefa leve: anote como os personagens se tratam, tú ou usted, em duas cenas.</small>', secoes, R)
    return {"titulo": "Imersão Cultural · Colômbia", "itens": [{"tipo": "html", "titulo": f"Colômbia e o espanhol de Medellín ({total})", "url": url, "exercicios": total}]}


def revisao():
    grupo = [
        ("Lucía", "Buenos días, equipo. Recuerden: hay que reservar la sala con un día de anticipación."),
        ("Diego", "¿Quedamos el domingo para el partido? A las seis en el bar de la esquina."),
        ("Martín", "Yo no puedo, tengo un asado 😅 ¡Pero los invito al próximo!"),
        ("Valeria", "Camila y yo nos vamos a Oaxaca. ¡Va a hacer sol!"),
        ("Camila", "Estoy haciendo la maleta… Primero la ropa, luego el pan de queso para el viaje 😂"),
        ("Sofía", "Hola a todos, soy Sofía, la nueva. ¡Gracias por la bienvenida!"),
    ]
    secoes = [{"titulo": "O grupo do Casa Común", "sub": "Leia as mensagens no alto da página e encontre cada estrutura.", "itens": [
        mc("Qual mensagem traz uma obrigação geral?", ["a da Lucía", "a do Diego", "a da Valeria"], 0, "«Hay que reservar la sala.»"),
        mc("Qual mensagem recusa com uma alternativa?", ["a do Martín", "a da Sofía", "a da Camila"], 0, "«Yo no puedo… ¡Pero los invito al próximo!»"),
        mc("Qual frase mostra uma ação em andamento?", ["Estoy haciendo la maleta.", "Va a hacer sol.", "¿Quedamos el domingo?"], 0),
        fill("«Vou viajar» → Voy ___ viajar.", ["a"]),
        fill("Valeria está ___ un artículo. (escribir)", ["escribiendo"]),
        fill("Regra geral: ___ que llegar temprano.", ["Hay", "hay"]),
        mc("«Combinamos às seis»:", ["Quedamos a las seis.", "Combinamos a las seis.", "Quedamos las seis."], 0),
        fill("(tú, poner) ___ la leche en la olla.", ["Pon", "pon"]),
        mc("«Faz frio»:", ["Hace frío.", "Está frío.", "Tiene frío."], 0),
        mc("Saudação de e-mail:", ["Hola, Lucía:", "Hola, Lucía,", "Olá, Lucía:"], 0),
        mc("«O relatório está pronto»:", ["El informe está listo.", "El informe está pronto.", "El informe está luego."], 0),
        mc("Para responder ao Diego e dar as boas-vindas à Sofía, qual mensagem está certa?", ["¡Va! Ahí nos vemos el domingo. ¡Bienvenida, Sofía!", "¡Va! Combinamos el domingo. ¡Bienvenido, Sofía!", "¡Va! Nos vemos domingo. ¡Bien llegada, Sofía!"], 0),
    ]}]
    chat = "".join(f'<p style="margin:0 0 6px"><b>{p}:</b> {t}</p>' for p, t in grupo)
    url, total = pagina_exercicios("m4/revisao-quiz.html", "Módulo 4 · Revisão Inteligente", "O grupo do Casa Común", f'A semana inteira em mensagens. Leia o grupo e responda às doze questões.<div class="card" style="margin-top:10px">{chat}</div>', secoes, R)
    sem = pagina_livre("m4/revisao-semaforo.html", "Módulo 4 · Revisão Inteligente", "O semáforo do Módulo 4", "Verde: consigo sem pensar. Amarelo: consigo com esforço. Vermelho: ainda não. Cada amarelo ou vermelho mostra qual aula rever.",
        semaforo([("Falar de planos com voy a", "Aula 1"), ("Dizer o que estou fazendo", "Aula 2"), ("Usar tengo que e hay que", "Aula 3"), ("Combinar com quedar", "Aula 4"), ("Recusar em três partes", "Aula 5"), ("Dar instruções com tú e usted", "Aula 6"), ("Falar do tempo", "Aula 7"), ("Escrever um e-mail simples", "Aula 8"), ("Ordenar etapas", "Aula 9"), ("Receber alguém novo", "Aula 10")])
        + '<div class="missao"><p class="k">Escreva para o grupo</p><p style="margin:0">Responda ao Diego aceitando ou recusando o jogo, e dê as boas-vindas à Sofía. Pode postar na comunidade.</p></div>'
        + '<p class="nota">Nada aqui é salvo: é um retrato honesto para você decidir o que rever antes do Checkpoint e do Desafio da Base.</p>', R)
    return {"titulo": "Revisão Inteligente", "itens": [video("Vídeo · O grupo do Casa Común"), {"tipo": "html", "titulo": f"Quiz do módulo ({total})", "url": url, "exercicios": total}, {"tipo": "html", "titulo": "Semáforo: o que rever", "url": sem}]}


def checkpoint():
    url = pagina_livre("m4/checkpoint.html", "Módulo 4 · Checkpoint", "Minha semana, falada e escrita", "Duas entregas curtas que fecham o módulo e abrem o Desafio da Base: uma mensagem de cerca de 60 palavras combinando um encontro e um áudio de um minuto sobre os planos da semana.",
        '<div class="grid2"><div class="card"><p class="k">Parte 1 · escrita</p><h3>Combinar um encontro</h3><p>Escreva para um colega propondo um café ou um almoço: dia, hora, lugar, um motivo e um pedido de confirmação. Cerca de 60 palavras.</p>'
        + '<p class="es" style="font-weight:400;font-size:15px">Hola, Diego: ¿Qué tal? El lunes Sofía empieza su primera semana completa y me gustaría presentarle a todos. ¿Quedamos a las nueve en la cocina? Primero tomamos un café y luego le enseño la oficina. Si no puedes a las nueve, ¿te parece mejor a las diez? Confírmame, por favor. Un abrazo, Camila</p></div>'
        + f'<div class="card"><p class="k">Parte 2 · oral</p><h3>Os planos da semana</h3><p>Grave um minuto sobre a sua próxima semana: o que vai fazer, o que tem que fazer, o que está fazendo agora para se preparar e como vai estar o tempo.</p>'
        + f'<button type="button" class="ouvir" data-ouvir="{audio("La próxima semana va a ser intensa. El lunes tengo que presentar un informe y por eso hoy estoy terminando las diapositivas. El miércoles voy a almorzar con un cliente. El jueves hay que cerrar el mes. Y el viernes, si hace buen tiempo, voy a correr en el parque.")}">▶ Ouvir o modelo</button></div></div>'
        + '<div class="card"><p class="k">Antes de enviar</p>' + checklist(["Usei «voy a» com o «a»", "Usei «tengo que» para mim e «hay que» para regras gerais", "Usei «quedamos» e não «combinamos»", "Escrevi a saudação com dois-pontos e os dias com minúscula", "Falei «presidente», «empresa» e «casa» com S, sem Z", "Comparei com o áudio «Mi lunes» do Módulo 2"]) + "</div>", R)
    return {"titulo": "Checkpoint · Minha semana, falada e escrita", "itens": [
        {"tipo": "html", "titulo": "Checkpoint: minha semana, falada e escrita", "url": url},
        dict(missao("Entregar o Checkpoint do Módulo 4", "Duas partes. Escreva aqui a mensagem de cerca de 60 palavras combinando um encontro (Parte 1) e grave o áudio de um minuto sobre os planos da sua próxima semana (Parte 2).", ("Na sua agenda real", "Use a sua semana de trabalho de verdade: a reunião que você tem que preparar, o cliente que vai encontrar, o relatório que está terminando."), "audio_texto"), conclui_modulo=True),
    ]}


def desafio():
    url = pagina_livre("m4/desafio-da-base.html", "Desafio da Base", "«Me presento y hablo de mi vida»", "A produção que fecha a Base, com devolutiva da nossa equipe em áudio. Concluiu, você ganha o Club Hispano.",
        '<div class="grid2">'
        + '<div class="card"><p class="k">Parte 1 · oral · 3 a 4 minutos</p><p style="margin:0">Um áudio contínuo, sem ler. Fale de quem você é, de onde vem e onde vive; do seu trabalho e da sua rotina; do que gosta e do que faz no tempo livre; e dos seus planos para as próximas semanas. Os seis movimentos da Aula 10 ajudam a organizar.</p></div>'
        + '<div class="card"><p class="k">Parte 2 · escrita · 80 a 100 palavras</p><p style="margin:0">Uma mensagem ou um e-mail combinando um encontro com alguém que você acabou de conhecer: apresentação breve, convite, proposta de dia, hora e lugar e pedido de confirmação.</p></div>'
        + '</div>'
        + '<div class="card dark"><p class="k">Parte 3 · espelho</p><h3>A pergunta de partida</h3><p style="margin:0">Grave de novo, em um minuto, «¿Quién eres?». Depois, ouça a sua gravação de partida, do Comece aqui, e a de agora, uma depois da outra. Essa diferença foi você que construiu.</p></div>'
        + "<h2>Como a equipe vai olhar a sua produção</h2>"
        + tabela(["Critério", "Já consegue", "Quase lá", "Ainda não"], [
            ["Compreensão", "A mensagem chega inteira", "Um ou dois trechos confusos", "Várias partes não se entendem"],
            ["Segurança", "Fala os 3 minutos com pausas naturais", "Trava, mas retoma", "Precisa ler ou para muitas vezes"],
            ["Adequação", "Escolhe tú ou usted e o registro certo", "Mistura em alguns momentos", "Registro inadequado na maior parte"],
            ["Língua", "Usa as estruturas da Base com poucos erros", "Erros típicos do brasileiro, sem atrapalhar", "Portunhol frequente"],
        ])
        + '<div class="grid2"><div class="card"><p class="k">A devolutiva</p><p style="margin:0">Um áudio de 3 a 5 minutos da nossa equipe, em até 3 dias úteis: o que você já faz bem, a comparação com a gravação de partida e dois ou três ajustes, com a aula ou a ficha certa para treinar cada um.</p></div>'
        + '<div class="card"><p class="k">O Desafio não reprova</p><p style="margin:0">Se aparecerem muitos «ainda não», a devolutiva indica as aulas para rever antes da Ampliação, sem bloquear o seu avanço. Com a devolutiva, o Club Hispano é liberado e, se o seu objetivo é profissional, chega o convite para a conversa de diagnóstico do Portal.</p></div></div>', R)
    return {"titulo": "Desafio da Base", "itens": [
        {"tipo": "html", "titulo": "Desafio da Base: as três partes", "url": url},
        missao("Desafio da Base · Parte 1 · Oral", "Grave um áudio contínuo de 3 a 4 minutos, sem ler: quem você é, de onde vem e onde vive; o seu trabalho e a sua rotina; do que gosta e o que faz no tempo livre; os seus planos para as próximas semanas.", entrega="audio"),
        missao("Desafio da Base · Parte 2 · Escrita", "Escreva uma mensagem ou um e-mail de 80 a 100 palavras combinando um encontro com alguém que você acabou de conhecer: apresentação breve, convite, proposta de dia, hora e lugar e pedido de confirmação.", entrega="texto"),
        missao("Desafio da Base · Parte 3 · Espelho", "Grave de novo, em até um minuto, a resposta a «¿Quién eres?». Depois, ouça a sua gravação de partida, do Comece aqui, e a de agora, uma depois da outra.", entrega="audio"),
    ]}


def teste_ponto_partida():
    """O teste opcional do Comece aqui: 36 questões em três blocos (roteiro do Módulo 4)."""
    b1 = [
        ("Hoy ___ muy cansada.", ["estoy", "soy", "tengo"]),
        ("¿___ un banco por aquí?", ["Hay", "Está", "Tiene"]),
        ("A mí me ___ los tacos.", ["gustan", "gusta", "gusto"]),
        ("Nosotros ___ en Recife.", ["vivimos", "vivemos", "vivamos"]),
        ("Todos los días ___ a las siete.", ["me levanto", "levanto", "me levanta"]),
        ("¿Cuántos años ___?", ["tienes", "eres", "estás"]),
        ("Mañana ___ viajar a Lima.", ["voy a", "voy", "estoy"]),
        ("Para pedir a um senhor de 70 anos que repita:", ["¿Puede repetir?", "¿Puedes repetir usted?", "¿Repites?"]),
        ("700:", ["setecientos", "sietecientos", "setecentos"]),
        ("La chaqueta: ¿___ tiene en negro?", ["La", "Lo", "Le"]),
        ("___ viaje a Oaxaca es en diciembre.", ["El", "La"]),
        ("No restaurante, a forma mais educada:", ["Quería la cuenta, por favor.", "Quiero la cuenta.", "Dame la cuenta."]),
    ]
    b2 = [
        ("Ayer ___ a la oficina temprano.", ["fui", "iba", "iré"]),
        ("Cuando era niña, ___ en Recife.", ["vivía", "viví", "viviré"]),
        ("Estaba en casa cuando ___ el teléfono.", ["sonó", "sonaba", "suena"]),
        ("¿Alguna vez ___ a Chile?", ["has ido", "ibas", "irías"]),
        ("— ¿Me das el informe? — Sí, ___ doy ahora.", ["te lo", "se lo", "lo te"]),
        ("— ¿Le enviaste el correo al cliente? — Sí, ya ___ envié.", ["se lo", "le lo", "lo le"]),
        ("Por favor, no ___ tarde mañana.", ["llegues", "llegas", "llega"]),
        ("Según el pronóstico, mañana ___ en la capital.", ["lloverá", "va llover", "llueverá"]),
        ("Es importante que ___ a tiempo.", ["llegues", "llegas", "llegar"]),
        ("No creo que ___ fácil.", ["sea", "es", "será"]),
        ("Yo que tú, ___ con el gerente.", ["hablaría", "hablaré", "hable"]),
        ("Salimos ___ la tarde ___ llegar temprano a Lima.", ["por · para", "para · por", "por · por"]),
    ]
    b3 = [
        ("Cuando ___ a casa, te llamo.", ["llegue", "llego", "llegaré"]),
        ("Busco a alguien que ___ alemán.", ["hable", "habla", "hablará"]),
        ("Te lo explico para que lo ___.", ["entiendas", "entiendes", "entender"]),
        ("Si ___ tiempo, iría contigo.", ["tuviera", "tengo", "tendría"]),
        ("Si hubiera sabido la verdad, ___ antes.", ["habría venido", "vendré", "venía"]),
        ("Mi jefa me pidió que ___ el informe.", ["enviara", "enviaba", "enviaré"]),
        ("La cena ya ___ lista. Pueden pasar a la mesa.", ["está", "es"]),
        ("Espero que te ___ bien en la entrevista de ayer.", ["haya ido", "has ido", "vas"]),
        ("Siempre pienso ___ mi familia.", ["en", "a", "de"]),
        ("Veo ___ María todos los días.", ["a", "en", "(nada)"]),
        ("Saudação de um e-mail formal a uma cliente:", ["Estimada señora López:", "Querida señora López,", "Hola, señora López,"]),
        ("___ diez años en esta empresa.", ["Llevo", "Hago", "Tengo"]),
    ]
    def bloco(titulo, sub, qs):
        return {"titulo": titulo, "sub": sub, "itens": [mc(p, o, 0) for p, o in qs]}
    secoes = [
        bloco("Bloco 1 · Base", "Pare aqui se acertar menos de 7 das 12 (menos de 60%).", b1),
        bloco("Bloco 2 · Ampliação", "Pare aqui se acertar menos de 7 das 12.", b2),
        bloco("Bloco 3 · Aprofundamento", "O último bloco.", b3),
    ]
    url, total = pagina_exercicios("comece/teste-ponto-de-partida.html", "Comece aqui · Opcional", "Teste de Ponto de Partida",
        "Para quem já estudou espanhol. Três blocos de 12 questões, um por etapa. Conte os acertos de cada bloco: com 10 ou mais (80%), os módulos daquela etapa ficam como revisão opcional; com menos de 7 (60%), pare ali, porque é ali que você começa. Depois, grave a resposta final no item seguinte: o monitor ouve e confirma o seu ponto de início em até 1 dia útil.",
        secoes, "Espanhol Chave · Comece aqui")
    return {"titulo": "Teste de Ponto de Partida (opcional)", "itens": [
        {"tipo": "html", "titulo": f"Teste de Ponto de Partida ({total})", "url": url, "exercicios": total},
        missao("Teste de Ponto de Partida · Gravação final", "Grave um minuto respondendo: «Cuéntame quién eres, a qué te dedicas y qué hiciste el fin de semana pasado». Escreva também quantas questões você acertou em cada bloco. O monitor ouve e confirma o seu ponto de início em até 1 dia útil.", entrega="audio_texto"),
    ]}


def gerar():
    fases = [{"titulo": "Boas-vindas", "itens": [video("Vídeo 0 · Um mês no México")]}]
    for a in AULAS:
        fases.append(montar_aula(4, a, R))
        if a["n"] == 4:
            fases.append(pronuncia())
        if a["n"] == 7:
            fases.append(aprender())
    fases += [imersao(), revisao(), checkpoint(), desafio(), {"titulo": "Fechamento da Base", "itens": [video("Vídeo · Fechamento da Base: o Club, o Portal e a Ampliação")]}]
    return {
        "titulo": "Módulo 4 · Planos, agora e mensagens",
        "descricao": "A semana antes de Oaxaca: planos, o que está acontecendo, obrigações, combinar e recusar, instruções, o tempo e as primeiras mensagens e e-mails. Fecha a Base com o Desafio da Base.",
        "capa": "/capas-prontas/correos.jpg",
        "fases": fases,
        "teste": teste_ponto_partida(),
    }
