"""Inglês Chave · Módulo 4 · Plans, now and messages (roteiro de 11/12/2026, versão 1 para validação do professor).
Fecha a Base: Checkpoint, Desafio da Base «This is me, this is my work» e vídeo de fechamento.
As respostas certas, as cenas, as falas e as Missões vêm do roteiro; as alternativas erradas das questões
de escolha, o quiz, o semáforo e os modelos do Checkpoint foram escritos para a plataforma
e passam pela validação do professor."""
import motor_ingles as M
from motor_ingles import falar, livre, montar_aula
from gerar import pagina_exercicios, pagina_livre, tabela
from base import checklist, corr, fill, match, mc, missao, order, semaforo, video

R = "Inglês Chave · Módulo 4"
SUB = "Abril, de volta a Curitiba: a agenda do Bruno em três fusos."


def ouvir(p, fala, voz, o, e=""):
    return mc(p, o, 0, e + f' <small>Áudio: «{fala}»</small>', audio=fala, voz=voz)


def ouvir_fill(p, fala, voz, a, e=""):
    return fill(p, a, e + f' <small>Áudio: «{fala}»</small>', audio=fala, voz=voz)


AULAS = [
    # ---------------------------------------------------------------- AULA 1
    {
        "n": 1, "entrega": "audio",
        "titulo": "I'm working on it: o que acontece agora",
        "lead": "Dizer o que você está fazendo agora e nesta semana.",
        "objetivo": "Dizer o que está fazendo agora e nesta semana com o present continuous.",
        "atalho": ("Frase-moldura", "«I'm working on it» responde qualquer cobrança de status, com calma e sem prometer prazo."),
        "armadilha": "«I'm work on it»: o to be está certo, mas falta o -ing no verbo.",
        "cena_nar": "Abril, de volta a Curitiba. Primeiro stand-up depois da viagem.",
        "cena": [("Sarah", "Welcome back, Bruno! What are you working on this week?"), ("Bruno", "I'm work on the new routes for Mato Grosso."), ("Sarah", "Oh, you're working on Mato Grosso. Nice. And the dashboard for Chloe?"), ("Bruno", "I'm working on it. Caio is checking the data right now."), ("Dan", "And I'm testing the app with two drivers today. They're loving it, by the way."), ("Sarah", "Great. We're making real progress!")],
        "explicacao": [
            "Para falar do que está acontecendo agora, ou nesta semana, o inglês usa <b>to be + verbo com -ing</b>: I'm working, Caio is checking, we're making progress. É o present continuous. Ele precisa das duas partes: sem o to be, falta o tempo; sem o -ing, falta a ação.",
            "Compare com o Módulo 2. Para rotina, present simple: I check the data every Friday. Para o que está em andamento, present continuous: Caio is checking the data right now. Now, right now, this week e today costumam acompanhar.",
            "O atalho é uma frase que todo profissional usa: <b>I'm working on it.</b> Ela responde que a coisa está andando, sem prometer prazo. Para dar um prazo, junte com a Aula 4: I'm working on it. I'll send it by Friday.",
        ],
        "historia": [
            mc("«What are you ___ on this week?»", ["working", "work", "works"], 0),
            mc("Quem está conferindo os dados?", ["Caio", "Dan", "Sarah"], 0),
            fill("«I'm ___ the app with two drivers today.» (test)", "testing"),
            match("Ligue:", [["I check every Friday", "rotina"], ["I'm checking now", "em andamento"]]),
            ouvir("O que os motoristas acham do app?", "They're loving it, by the way.", "dan", ["Estão adorando", "Ainda não testaram", "Acham difícil"]),
            ouvir_fill("Ouça e complete: «We're making real ___!»", "Great. We're making real progress!", "sarah", "progress"),
            corr("Corrija: «I'm work on the new routes.»", ["I'm working on the new routes", "I am working on the new routes"]),
        ],
        "trabalho": [
            mc("Seu chefe pergunta pelo relatório que ainda não está pronto:", ["I'm working on it.", "I work on it.", "I'm work on it."], 0),
            livre("Complete: «This week, I'm working on ___.»", "This week, I'm working on the Q2 budget."),
            fill("Em inglês: «Estou revisando o contrato agora.»", ["I'm reviewing the contract right now", "I'm reviewing the contract now", "I am reviewing the contract right now"]),
            mc("Rotina ou agora? «I ___ my email every morning.»", ["check", "'m checking", "checking"], 0, "Every morning é rotina: present simple."),
            falar("A sua parte do stand-up: duas coisas em andamento nesta semana.", "This week, I'm preparing the sales report, and I'm talking to two new suppliers."),
        ],
        "missao": ("O seu stand-up", "Grave a sua parte de um stand-up: o que você está fazendo nesta semana, em três frases com -ing."),
        "prof": ("What are you working on?", "Responda por escrito a «What are you working on?» para um colega de outra área."),
        "banco": [("I'm working on it.", "Estou cuidando disso.", "The dashboard? I'm working on it."), ("right now", "agora mesmo", "Caio is checking the data right now."), ("by the way", "aliás, a propósito", "They're loving it, by the way."), ("make progress", "avançar, progredir", "We're making real progress!")],
    },
    # ---------------------------------------------------------------- AULA 2
    {
        "n": 2, "entrega": "audio",
        "titulo": "This week I'm meeting…: planos marcados",
        "lead": "Falar da agenda dos próximos dias.",
        "objetivo": "Falar da agenda dos próximos dias com o present continuous para compromissos marcados.",
        "atalho": ("Regra de bolso", "Present continuous mais data = compromisso marcado: I'm meeting Chloe on Tuesday."),
        "armadilha": "«Tomorrow I go to São Paulo»: para um plano já marcado, o inglês prefere «I'm going to São Paulo tomorrow».",
        "cena_nar": "A Sarah quer marcar uma call com o Bruno e a Andrea.",
        "cena": [("Sarah", "Bruno, what's your week like? I want to book a call with you and Andrea."), ("Bruno", "Tomorrow I go to São Paulo. I visit a client in the afternoon."), ("Sarah", "Oh, you're going to São Paulo tomorrow? Are you flying?"), ("Bruno", "Yes, I'm flying at 7. I'm meeting the client at 2, and I'm coming back on Wednesday morning."), ("Sarah", "OK. Andrea is presenting on Wednesday afternoon. How about Thursday?"), ("Bruno", "Thursday is perfect. I'm not traveling on Thursday.")],
        "explicacao": [
            "Em português, a gente usa o presente para planos marcados: amanhã eu vou para São Paulo. O inglês também pode, mas o natural, para compromisso com data e hora, é o present continuous: <b>I'm going to São Paulo tomorrow. I'm meeting the client at 2.</b>",
            "É a mesma forma da Aula 1, com um papel novo. A diferença está na data: I'm meeting Chloe é «estou me reunindo agora»; I'm meeting Chloe on Tuesday é «tenho reunião marcada na terça».",
            "Esse uso aparece o tempo todo em agenda de trabalho. <b>What's your week like?</b> Como está a sua semana? I'm flying to Lima on Monday. I'm presenting on Friday. E, para dizer que um dia está livre: I'm not traveling on Thursday.",
        ],
        "historia": [
            mc("«I'm ___ the client at 2.»", ["meeting", "meet", "meets"], 0),
            mc("Quando o Bruno volta?", ["Quarta de manhã", "Quinta à tarde", "Terça à noite"], 0),
            fill("«Andrea is ___ on Wednesday afternoon.» (present)", "presenting"),
            order("Monte a frase:", "I'm going to São Paulo tomorrow."),
            ouvir("A Sarah pergunta:", "Bruno, what's your week like?", "sarah", ["Como está a sua semana", "Você gostou da semana", "Qual é o dia da semana"]),
            ouvir_fill("Ouça e complete: «I'm not ___ on Thursday.»", "Thursday is perfect. I'm not traveling on Thursday.", "bruno", "traveling"),
            corr("Corrija: «Tomorrow I go to São Paulo. I visit a client.»", ["I'm going to São Paulo tomorrow. I'm visiting a client", "Tomorrow I'm going to São Paulo. I'm visiting a client", "I'm going to São Paulo tomorrow. I'm visiting a client."]),
        ],
        "trabalho": [
            livre("Escreva três compromissos marcados da sua semana.", "I'm meeting my director on Monday. I'm presenting the results on Wednesday. I'm visiting a supplier on Friday."),
            mc("Para dizer que você está livre na sexta:", ["I'm not doing anything on Friday. I'm free.", "I don't do nothing Friday.", "On Friday I'm free of doing."], 0),
            fill("Em inglês (já marcado): «Vou viajar para o Chile na segunda.»", ["I'm flying to Chile on Monday", "I'm traveling to Chile on Monday", "I'm going to Chile on Monday"]),
            mc("Agora ou marcado? «I'm meeting Chloe on Tuesday.»", ["Marcado", "Agora"], 0, "Com data, é compromisso marcado.", embaralhar=False),
            falar("Responda «What's your week like?» com três compromissos.", "It's busy! I'm visiting a client on Tuesday, I'm presenting the budget on Wednesday, and I'm flying to Recife on Friday."),
        ],
        "missao": ("What's your week like?", "Grave a resposta a «What's your week like?» com a sua agenda real dos próximos dias."),
        "prof": ("Propor um horário", "Escreva a mensagem para um colega estrangeiro propondo um horário, a partir da sua agenda da semana."),
        "banco": [("What's your week like?", "Como está a sua semana?", "Bruno, what's your week like?"), ("book a call", "marcar uma call", "I want to book a call with you."), ("fly", "viajar de avião", "I'm flying at 7."), ("I'm free.", "Estou livre.", "I'm not traveling on Thursday. I'm free.")],
    },
    # ---------------------------------------------------------------- AULA 3
    {
        "n": 3, "entrega": "audio",
        "titulo": "I'm going to: intenções",
        "lead": "Falar de intenções e reconhecer o gonna da fala.",
        "objetivo": "Falar de intenções e planos ainda não marcados com going to, e reconhecer o gonna da fala.",
        "atalho": ("Escuta", "Going to vira «gonna» na fala: I'm gonna send it tonight."),
        "armadilha": "«I pretend to visit»: pretend é fingir. Para «pretender», use plan to, intend to ou going to.",
        "cena_nar": "A Sarah pergunta pelos planos do próximo trimestre.",
        "cena": [("Sarah", "What are your plans for the next quarter, Bruno?"), ("Bruno", "I pretend to visit the farms in Mato Grosso in May."), ("Sarah", "Oh, you're going to visit the farms? That's a great idea."), ("Bruno", "Yes. And I'm going to train the drivers on the new app."), ("Dan", "Nice. I'm gonna send you the training videos tonight."), ("Sarah", "And I'm going to visit Curitiba in May. I want to meet the team in person."), ("Bruno", "Really? That's great news!")],
        "explicacao": [
            "Para intenções, o que você decidiu fazer mas ainda não está na agenda, o inglês usa <b>going to</b>: I'm going to visit the farms. I'm going to train the drivers. A estrutura é to be, going to e o verbo na forma básica.",
            "A armadilha da aula é um falso amigo perigoso: <b>pretend</b> quer dizer fingir. «I pretend to visit the farms» soa como «finjo que visito as fazendas». Para pretender, use going to, plan to ou intend to. A Sarah só repetiu: you're going to visit.",
            "O atalho é de escuta. Na fala, going to vira <b>gonna</b>: I'm gonna send you the videos. Você não precisa falar gonna, mas precisa reconhecer, porque é assim que o Dan, e quase todo americano, fala no dia a dia. Por escrito, em trabalho, use going to.",
        ],
        "historia": [
            mc("«I'm ___ visit the farms in May.»", ["going to", "pretend to", "go to"], 0),
            mc("Quem vai visitar Curitiba em maio?", ["Sarah", "Dan", "Chloe"], 0),
            fill("«I'm going to ___ the drivers on the new app.»", "train"),
            match("Ligue:", [["pretend", "fingir"], ["intend to", "pretender"], ["plan to", "planejar"]]),
            ouvir("«Gonna» é:", "Nice. I'm gonna send you the training videos tonight.", "dan", ["going to", "want to", "got to"]),
            ouvir_fill("Ouça e complete: «I want to meet the team in ___.»", "And I'm going to visit Curitiba in May. I want to meet the team in person.", "sarah", "person"),
            corr("Corrija: «I pretend to visit the farms in May.»", ["I'm going to visit the farms in May", "I plan to visit the farms in May", "I intend to visit the farms in May"]),
        ],
        "trabalho": [
            livre("Complete: «Next month, I'm going to ___.»", "Next month, I'm going to launch the new price list."),
            fill("Em inglês: «Pretendo fazer um MBA.»", ["I plan to do an MBA", "I'm going to do an MBA", "I intend to do an MBA"]),
            mc("Para contar um plano do trimestre ao seu gestor:", ["I'm going to review all the supplier contracts.", "I pretend to review all the supplier contracts.", "I go to review all the supplier contracts."], 0),
            mc("«I'm gonna call you later», por escrito num e-mail de trabalho, fica melhor como:", ["I'm going to call you later.", "I'm gonna call you later.", "I gonna call you later."], 0, "Gonna é da fala; no e-mail, a forma longa."),
            falar("Três planos para o próximo trimestre.", "I'm going to hire two analysts. I plan to visit our clients in the South. I'm also going to update the sales process."),
        ],
        "missao": ("Os seus planos", "Grave os seus três planos de trabalho para os próximos meses, com going to e plan to."),
        "prof": ("Next steps", "Escreva a seção «Next steps» de um relatório seu em inglês, com três intenções."),
        "banco": [("I'm going to…", "Vou… (intenção)", "I'm going to visit the farms."), ("gonna", "going to, na fala", "I'm gonna send you the videos."), ("plan to / intend to", "pretender, planejar", "I plan to visit the farms."), ("in person", "pessoalmente", "I want to meet the team in person.")],
    },
    # ---------------------------------------------------------------- AULA 4
    {
        "n": 4, "entrega": "audio_texto",
        "titulo": "I'll send it: o segundo motor",
        "lead": "Oferecer ajuda, decidir na hora e prometer com will.",
        "objetivo": "Usar will para oferecer ajuda, decidir na hora e prometer, nas formas afirmativa, negativa e pergunta.",
        "atalho": ("Motor", "Will oferece e decide na hora: I'll send it now. A negativa é won't."),
        "armadilha": "«I will to send»: depois de will, o verbo vem direto, sem to.",
        "cena_nar": "Terça à noite em Curitiba, quarta de manhã em Sydney. A Chloe precisa dos dados para o dashboard.",
        "cena": [("Chloe", "Morning, Bruno! Sorry, I still don't have the data for the dashboard."), ("Bruno", "Oh, sorry! I will to send it today."), ("Chloe", "Great, you'll send it today? That's perfect."), ("Bruno", "Yes, I'll send it in ten minutes. And I'll call Caio, he has the new numbers."), ("Chloe", "Thanks! Will you be online tomorrow, my morning?"), ("Bruno", "I won't be online, sorry. It's late here. But I'll answer on Slack.")],
        "explicacao": [
            "Chegou o segundo motor: <b>will</b>. No trabalho, ele serve para três coisas. Oferecer: I'll call Caio. Decidir na hora: OK, I'll send it now. E prometer: I'll answer on Slack. Na fala, quase sempre contraído: I'll, you'll, she'll.",
            "Como todo motor, will carrega o tempo, e o verbo vem na forma básica, sem nada no meio. O erro do Bruno, «I will to send», é o mais comum entre brasileiros. Will send, will call, will answer. A Chloe repetiu do jeito certo: you'll send it today?",
            "Para perguntar, inverte: <b>Will you be online tomorrow?</b> Para negar, <b>won't</b>, que é will not. E a diferença com going to: going to é intenção que você já tinha; will é decisão ou oferta de agora. I'm going to visit the farms. The data? I'll send it now.",
        ],
        "historia": [
            mc("«I'll ___ it in ten minutes.»", ["send", "to send", "sending"], 0),
            mc("Por que o Bruno não estará online?", ["Porque é tarde em Curitiba", "Porque vai viajar", "Porque está sem internet"], 0),
            fill("«___ you be online tomorrow?»", "Will"),
            match("Ligue:", [["I'll", "oferta ou promessa"], ["won't", "negativa"], ["Will you…?", "pergunta"]]),
            ouvir("Por que ligar para o Caio?", "And I'll call Caio, he has the new numbers.", "bruno", ["Ele tem os números novos", "Ele fez o dashboard", "Ele está em Sydney"]),
            ouvir_fill("Ouça e complete: «I ___ be online, sorry.»", "I won't be online, sorry. It's late here.", "bruno", ["won't", "wont"]),
            corr("Corrija: «I will to send it today.»", ["I'll send it today", "I will send it today"]),
        ],
        "trabalho": [
            mc("Um cliente pede um documento numa call:", ["Sure, I'll send it right after the call.", "Sure, I will to send it after the call.", "Sure, I send it after the call."], 0),
            fill("Em inglês (promessa): «Eu te ligo amanhã.»", ["I'll call you tomorrow", "I will call you tomorrow"]),
            mc("Intenção antiga ou decisão agora? «The phone is ringing. I'll get it.»", ["Decisão agora", "Intenção antiga"], 0, embaralhar=False),
            livre("Escreva três ofertas de ajuda que você faria a um colega novo.", "I'll show you the system. I'll send you the templates. I'll introduce you to the team."),
            falar("Responda a três pedidos com will: um relatório, uma reunião e uma ligação.", "Sure, I'll send it today. I'll book the room. I'll call them now."),
        ],
        "missao": ("Respostas com will", "Escreva três mensagens curtas respondendo a pedidos de colegas com will, e grave."),
        "prof": ("As suas mensagens", "Revise a sua última troca de mensagens de trabalho e reescreva as respostas em inglês com will."),
        "banco": [("I'll send it.", "Eu mando.", "I'll send it in ten minutes."), ("won't", "não vai (will not)", "I won't be online, sorry."), ("Will you be…?", "Você vai estar…?", "Will you be online tomorrow?"), ("I'll answer on Slack.", "Respondo pelo Slack.", "But I'll answer on Slack.")],
    },
    # ---------------------------------------------------------------- AULA 5
    {
        "n": 5, "entrega": "audio_texto",
        "titulo": "Let's, how about…?: convidar, aceitar e recusar",
        "lead": "Convidar, aceitar e recusar com educação, propondo outra opção.",
        "objetivo": "Convidar, aceitar e recusar com educação, propondo outra opção.",
        "atalho": ("Frase-moldura", "«How about + -ing?» sugere qualquer coisa; «I'd love to, but…» recusa sem fechar a porta."),
        "armadilha": "«I attend clients on Thursday»: attend é participar de. Atender cliente é see, meet ou help clients.",
        "cena_nar": "O Dan convida o Bruno para a demonstração do app.",
        "cena": [("Dan", "Hey, Bruno, can you attend the product demo on Thursday? Let's show the new app to the team."), ("Bruno", "Sorry, I can't. I attend clients on Thursday."), ("Dan", "Oh, you're seeing clients? No problem. How about Friday?"), ("Bruno", "I'd love to, but Friday is the report day. How about Monday morning?"), ("Dan", "Monday works. Let's do 10 your time."), ("Bruno", "Perfect. Thanks for the invite!")],
        "explicacao": [
            "Para convidar ou sugerir, três fórmulas resolvem quase tudo. <b>Let's…</b>: Let's show the app to the team. <b>How about…?</b> com -ing: How about meeting on Friday? E <b>Can you…?</b> ou <b>Would you like to…?</b>, para convites mais formais.",
            "Recusar em inglês pede cuidado: um «no» seco soa duro. A fórmula tem três partes: mostrar interesse, <b>I'd love to</b>; dar o motivo, but Friday is the report day; e propor outra coisa, How about Monday? Assim, a porta fica aberta. Para aceitar: Sounds good, That works, Perfect.",
            "E o falso amigo da aula: <b>attend</b> é participar: attend a meeting, attend a demo. Atender cliente é see clients, meet clients ou help customers. Atender o telefone é answer the phone. O Dan entendeu e reformulou: you're seeing clients?",
        ],
        "historia": [
            mc("«How about ___ on Friday?»", ["meeting", "meet", "to meet"], 0),
            mc("Qual dia ficou marcado?", ["Segunda de manhã", "Quinta", "Sexta"], 0),
            fill("«I'd love to, ___ Friday is the report day.»", "but"),
            match("Ligue:", [["attend a meeting", "participar de reunião"], ["see clients", "atender clientes"], ["answer the phone", "atender o telefone"]]),
            ouvir("O Dan:", "Monday works. Let's do 10 your time.", "dan", ["Aceita", "Recusa", "Pede outro dia"]),
            ouvir_fill("Ouça e complete: «Thanks for the ___!»", "Perfect. Thanks for the invite!", "bruno", ["invite", "invitation"]),
            corr("Corrija: «I attend clients on Thursday.»", ["I see clients on Thursday", "I meet clients on Thursday", "I'm seeing clients on Thursday", "I'm meeting clients on Thursday"]),
        ],
        "trabalho": [
            mc("Você não pode ir a um evento, mas quer manter a relação:", ["I'd love to, but I have a client visit. Maybe next time?", "No, I can't.", "I don't want, sorry."], 0),
            fill("Em inglês: «Que tal almoçar na quinta?»", ["How about having lunch on Thursday?", "How about having lunch on Thursday"]),
            mc("«Can you attend the webinar?» quer dizer:", ["Você pode participar do webinar?", "Você pode atender o webinar?", "Você pode organizar o webinar?"], 0),
            livre("Recuse um convite real da sua semana com as três partes.", "Thanks for the invite! I'd love to, but I'm traveling. How about next week?"),
            falar("Convide um colega para uma reunião, receba uma recusa imaginária e proponha outro dia.", "Let's meet on Tuesday to review the proposal. … Oh, you can't? How about Wednesday morning?"),
        ],
        "missao": ("Convite, sim e não", "Escreva e grave um convite, uma aceitação e uma recusa com contraproposta."),
        "prof": ("Um convite real", "Responda em inglês a um convite de reunião real (ou simulado) recusando com contraproposta."),
        "banco": [("How about…?", "Que tal…?", "How about Monday morning?"), ("I'd love to, but…", "Eu adoraria, mas…", "I'd love to, but Friday is the report day."), ("attend", "participar de", "Can you attend the product demo?"), ("That works.", "Funciona, fechado.", "Monday works.")],
    },
    # ---------------------------------------------------------------- AULA 6
    {
        "n": 6, "entrega": "texto", "destaque": True,
        "titulo": "Can we schedule a call?: agendar, remarcar e fusos",
        "lead": "Marcar e remarcar reuniões com pessoas de outros fusos.",
        "objetivo": "Marcar e remarcar reuniões com pessoas de outros fusos, sem deixar dúvida sobre o horário.",
        "atalho": ("Frase-moldura", "«Does… your time work for you?»: o horário com o fuso de quem lê."),
        "armadilha": "«8 in the night»: no inglês, é «8 p.m.» ou «8 at night». E nunca deixe o fuso implícito: diga de quem é o horário.",
        "cena_nar": "Curitiba e Sydney: 13 horas de diferença. O Bruno precisa mostrar uma tela para a Chloe.",
        "cena": [("Bruno", "Chloe, can we schedule a call this week? Can we meet Tuesday at 8 in the night?"), ("Chloe", "8 p.m. your time? That's 9 a.m. Wednesday here. Perfect for me."), ("Bruno", "Great. I'll send the invite."), ("Chloe", "Actually, can we push it to 8:30? I have a dentist at 9."), ("Bruno", "No problem. So, Tuesday 8:30 p.m. Curitiba time, Wednesday 9:30 a.m. Sydney time. Does that work for you?"), ("Chloe", "Works for me. See you then!")],
        "explicacao": [
            "Em equipes globais, metade dos desencontros vem do horário. A regra profissional é simples: <b>nunca deixe o fuso implícito</b>. Diga sempre de quem é o horário: 8 p.m. your time, 9:30 a.m. Sydney time, 10 a.m. Toronto time. E, na confirmação, coloque os dois.",
            "Para o horário em si: <b>a.m.</b> vai da meia-noite ao meio-dia, <b>p.m.</b> do meio-dia à meia-noite. «8 in the night» não existe; é 8 p.m. ou 8 at night. Muitos países de língua inglesa usam o relógio de 12 horas, então 20h vira 8 p.m.",
            "O atalho é a moldura: <b>Does Tuesday at 8 p.m. your time work for you?</b> E as palavras de remarcar: push it to, empurrar para mais tarde; move it to, mudar para; reschedule, remarcar. Can we push it to 8:30? Can we reschedule for next week?",
        ],
        "historia": [
            mc("20h se diz:", ["8 p.m.", "8 a.m.", "8 in the night"], 0),
            mc("Quando é a call, no horário de Sydney?", ["Quarta, 9h30", "Terça, 20h30", "Quarta, 9h"], 0),
            fill("«Can we ___ it to 8:30?» (empurrar)", "push"),
            match("Ligue:", [["a.m.", "manhã"], ["p.m.", "tarde e noite"], ["your time", "no seu horário"]]),
            ouvir("Por que ela quer mudar?", "Actually, can we push it to 8:30? I have a dentist at 9.", "chloe", ["Tem dentista às 9", "Tem outra reunião às 9", "Vai viajar às 9"]),
            ouvir_fill("Ouça e complete: «Works for me. See you ___!»", "Works for me. See you then!", "chloe", "then"),
            corr("Corrija: «Can we meet Tuesday at 8 in the night?»", ["Can we meet Tuesday at 8 p.m.?", "Can we meet on Tuesday at 8 p.m.?", "Can we meet Tuesday at 8 pm?", "Can we meet Tuesday at 8 at night?"]),
        ],
        "trabalho": [
            mc("Para propor horário a um cliente em Nova York:", ["Does 10 a.m. New York time work for you?", "Can we meet at 10?", "Is 10 in the morning good?"], 0, "Sem o fuso, fica a dúvida: 10 de quem?"),
            fill("Em inglês: «Podemos remarcar para a semana que vem?»", ["Can we reschedule for next week?", "Can we reschedule for next week", "Can we reschedule to next week?"]),
            livre("Converta: uma reunião às 15h no seu horário, para Londres e Nova York.", "3 p.m. Brasília time, 6 p.m. London time, 1 p.m. New York time.", "Confira o horário de verão de cada lugar na data: a diferença muda durante o ano."),
            mc("Para confirmar sem dúvida:", ["So, Tuesday 3 p.m. your time, 5 p.m. mine. Does that work?", "OK, Tuesday at 3.", "Tuesday, afternoon, OK?"], 0),
            falar("Marque uma call com alguém de outro fuso: proposta, ajuste e confirmação.", "Can we schedule a call on Thursday? Does 10 a.m. your time work for you? … Sure, let's push it to 11. So, Thursday 11 a.m. your time, 1 p.m. mine."),
        ],
        "missao": ("Reunião em dois fusos", "★ Missão de destaque: escreva a mensagem marcando uma reunião com alguém de outro país, com dia, horário nos dois fusos e assunto."),
        "prof": ("Na vida real", "Use a moldura na próxima reunião internacional real que você marcar."),
        "banco": [("schedule a call", "marcar uma call", "Can we schedule a call this week?"), ("your time", "no seu horário", "8 p.m. your time?"), ("push it to / reschedule", "empurrar para / remarcar", "Can we push it to 8:30?"), ("Does that work for you?", "Funciona para você?", "Does that work for you?")],
    },
    # ---------------------------------------------------------------- AULA 7
    {
        "n": 7, "entrega": "audio_texto",
        "titulo": "Click here, don't forget: instruções com imperativo",
        "lead": "Dar instruções curtas e claras, afirmativas e negativas.",
        "objetivo": "Dar instruções curtas e claras, afirmativas e negativas, em mensagens e calls.",
        "atalho": ("Regra de bolso", "Verbo puro manda; don't + verbo proíbe: Click here. Don't change the routes."),
        "armadilha": "«No change the routes!»: a negativa do imperativo é don't, nunca no.",
        "cena_nar": "O Bruno manda à Chloe o acesso ao sistema de testes da AgroRota.",
        "cena": [("Bruno", "OK, Chloe. Open the link, log in with the user «chloe-test», and click on «Routes»."), ("Bruno", "No change the routes, please! They're real."), ("Chloe", "Got it, don't change the routes! Just look."), ("Bruno", "Exactly. And don't forget to close the session at the end."), ("Chloe", "Will do. Anything else?"), ("Bruno", "Just send me a screenshot if you see an error.")],
        "explicacao": [
            "Instruções em inglês são diretas: o verbo puro, sem pessoa e sem to. <b>Open the link. Log in. Click on «Routes». Send me a screenshot.</b> É o imperativo, e no trabalho ele aparece em tutoriais, mensagens rápidas e passo a passo.",
            "Para proibir, <b>don't + verbo</b>: Don't change the routes. Don't forget to close the session. O erro do Bruno, «no change», vem do português «não mude». Em inglês, no não nega verbo. A Chloe repetiu: don't change the routes.",
            "E o tom? Em instruções técnicas, o imperativo é neutro e esperado. Já num pedido pessoal, a um colega ou cliente, volte ao <b>could you</b> do Módulo 3: Could you send me the file? E please, no fim, suaviza qualquer instrução: Send me a screenshot, please.",
        ],
        "historia": [
            mc("«___ the link and log in.»", ["Open", "Opening", "To open"], 0),
            mc("Por que a Chloe não pode mudar as rotas?", ["Porque são rotas reais", "Porque o sistema está fora do ar", "Porque ela não tem acesso"], 0),
            fill("«___ forget to close the session.»", ["Don't", "Do not"]),
            order("Monte a instrução:", "Click on Routes."),
            ouvir("A Chloe quis dizer:", "Will do. Anything else?", "chloe", ["Pode deixar, vou fazer", "Talvez eu faça", "Já fiz"]),
            ouvir_fill("Ouça e complete: «Just send me a ___ if you see an error.»", "Just send me a screenshot if you see an error.", "bruno", ["screenshot", "screen shot"]),
            corr("Corrija: «No change the routes, please!»", ["Don't change the routes, please!", "Don't change the routes, please", "Do not change the routes, please!"]),
        ],
        "trabalho": [
            fill("Em inglês: «Não compartilhe a senha.»", ["Don't share the password", "Do not share the password"]),
            livre("Escreva três instruções para um colega novo usar uma ferramenta do seu trabalho.", "Open the CRM. Click on «New deal». Don't delete old deals."),
            mc("Para pedir algo a um cliente, sem soar como ordem:", ["Could you send me the signed contract, please?", "Send me the signed contract.", "You send me the contract."], 0),
            mc("«Don't forget ___ the session.»", ["to close", "close", "closing"], 0),
            falar("Explique em quatro passos como acessar algo no seu trabalho, com um «don't».", "First, open the portal. Then, log in with your email. Click on «Reports». Don't download the old version."),
        ],
        "missao": ("O passo a passo", "Escreva um passo a passo de cinco linhas para algo do seu trabalho, com pelo menos um «don't», e grave."),
        "prof": ("Instruções de acesso", "Escreva as instruções de acesso a uma ferramenta para um parceiro estrangeiro."),
        "banco": [("log in", "entrar (no sistema)", "Log in with the user chloe-test."), ("Don't forget to…", "Não esqueça de…", "Don't forget to close the session."), ("Will do.", "Pode deixar.", "Will do. Anything else?"), ("screenshot", "print de tela", "Send me a screenshot.")],
    },
    # ---------------------------------------------------------------- AULA 8
    {
        "n": 8, "entrega": "texto",
        "titulo": "It's freezing: o tempo como conversa",
        "lead": "Usar o tempo para abrir uma conversa.",
        "objetivo": "Usar o tempo para abrir uma conversa e entender temperaturas em Celsius e Fahrenheit.",
        "atalho": ("Coringa", "It's + adjetivo descreve qualquer clima: it's cold, it's sunny, it's freezing."),
        "armadilha": "«Is raining a lot»: o português omite o sujeito; o inglês precisa de it.",
        "cena_nar": "Começo da call de sexta, enquanto todos entram.",
        "cena": [("Chloe", "Hi, everyone! How's the weather in Curitiba, Bruno?"), ("Bruno", "Is raining a lot. And cold!"), ("Chloe", "Oh, it's raining? Here it's sunny, 24 degrees. Autumn in Sydney is lovely."), ("Sarah", "It's still freezing in Toronto. 5 degrees this morning."), ("Dan", "5 Celsius? That's 41 Fahrenheit. Chicago is the same."), ("Sarah", "OK, now that we're all here, let's start.")],
        "explicacao": [
            "Falar do tempo é a forma mais segura de começar uma conversa de trabalho com quem está longe. Em equipes globais, ainda tem um bônus: cada um está numa estação. Em abril, é outono em Sydney e em Curitiba, e primavera fria em Toronto.",
            "A regra gramatical é uma só: o inglês precisa de um sujeito, e para o tempo esse sujeito é <b>it</b>. It's raining. It's cold. It's sunny. O Bruno disse «is raining», como no português, e a Chloe repetiu com o it. É o atalho da aula: it's mais um adjetivo resolve qualquer clima.",
            "Nos Estados Unidos, a temperatura é em <b>Fahrenheit</b>; no Canadá, na Austrália e no Reino Unido, em <b>Celsius</b>. Uma conta de bolso: zero Celsius são 32 Fahrenheit, e cada 5 graus Celsius são 9 Fahrenheit. Ninguém espera que você calcule, mas é bom saber que 41 graus em Chicago não é calor.",
        ],
        "historia": [
            mc("«___ raining a lot.»", ["It's", "Is", "Has"], 0),
            mc("Como está o tempo em Sydney?", ["Sol, 24 graus", "Chuva e frio", "5 graus"], 0),
            fill("«It's still ___ in Toronto.» (muito frio)", "freezing"),
            match("Ligue:", [["sunny", "ensolarado"], ["cloudy", "nublado"], ["freezing", "congelando"]]),
            ouvir("41 °F é:", "5 Celsius? That's 41 Fahrenheit.", "dan", ["Frio (cerca de 5 °C)", "Calor (cerca de 41 °C)", "Ameno (cerca de 20 °C)"]),
            ouvir_fill("Ouça e complete: «Autumn in Sydney is ___.»", "Here it's sunny, 24 degrees. Autumn in Sydney is lovely.", "chloe", "lovely"),
            corr("Corrija: «Is raining a lot.»", ["It's raining a lot", "It is raining a lot"]),
        ],
        "trabalho": [
            livre("Complete: «Today, in my city, it's ___ and ___.»", "Today, in Salvador, it's sunny and hot."),
            mc("Para abrir uma call com um cliente em Londres:", ["How's the weather in London today?", "Is raining in London?", "What weather London?"], 0),
            fill("Em inglês: «Está calor e úmido aqui.»", ["It's hot and humid here", "It is hot and humid here"]),
            mc("Um americano diz «It's 90 degrees». Está:", ["Muito quente", "Muito frio", "Ameno"], 0, "90 °F são cerca de 32 °C."),
            falar("Abra uma call falando do tempo na sua cidade e perguntando pelo do outro.", "It's cloudy here, around 20 degrees. How's the weather there?"),
        ],
        "missao": ("A abertura da conversa", "Abra a próxima conversa em inglês, real ou na comunidade, falando do tempo, e anote como o outro respondeu."),
        "prof": ("Quatro estações", "Prepare duas frases de abertura de call para cada estação do ano na sua cidade."),
        "banco": [("It's freezing.", "Está congelando.", "It's still freezing in Toronto."), ("sunny · cloudy · humid", "ensolarado · nublado · úmido", "Here it's sunny, 24 degrees."), ("Celsius / Fahrenheit", "graus Celsius / Fahrenheit", "5 Celsius? That's 41 Fahrenheit."), ("now that we're all here", "agora que todos chegaram", "Now that we're all here, let's start.")],
    },
    # ---------------------------------------------------------------- AULA 9
    {
        "n": 9, "entrega": "texto",
        "titulo": "Hi team: e-mail e Slack simples",
        "lead": "Escrever mensagens curtas de trabalho no tom certo.",
        "objetivo": "Escrever mensagens curtas de trabalho no tom certo para Slack e para e-mail simples.",
        "atalho": ("Frase-moldura", "«Quick question:» abre uma mensagem curta; «Thanks in advance!» fecha um pedido."),
        "armadilha": "«Dear Sir» e formalidade de carta numa mensagem de Slack. No chat de trabalho em inglês, o tom é curto e direto.",
        "cena_nar": "O Bruno escreve no Slack para a Chloe pela primeira vez.",
        "cena": [("Bruno (Slack)", "Dear Chloe, I hope this message finds you well. I would like to ask you, if possible, about the colors of the dashboard. With best regards, Bruno Almeida."), ("Chloe (Slack)", "Hi Bruno! Sure, no worries. Quick question: do you prefer the green or the blue version? Cheers, C."), ("Bruno (Slack)", "Hi Chloe! The blue one, please. Can you send me the final version by Friday? Thanks in advance!"), ("Chloe (Slack)", "Will do! 👍")],
        "explicacao": [
            "Mensagem de trabalho em inglês tem registros diferentes. No Slack ou no Teams, com colegas, o tom é curto: Hi Chloe, a pergunta, thanks. Nada de Dear, de «I hope this message finds you well» ou de assinatura completa. A primeira mensagem do Bruno parece uma carta oficial num chat, e isso soa distante, quase engraçado.",
            "A Chloe não corrigiu: respondeu no tom do chat, e o Bruno copiou o modelo. <b>Hi, quick question, can you…?, thanks in advance.</b> Para fechar: Thanks!, Cheers (mais britânico e australiano), Talk soon. Emojis simples, como o polegar, são comuns em equipes globais, mas observe a cultura da empresa antes de usar.",
            "No e-mail simples para um colega, a estrutura cresce um pouco: Hi Sarah, uma linha de contexto, o pedido, o prazo e Thanks, Bruno. O e-mail formal, para cliente ou diretoria, tem aula própria no Módulo 11.",
        ],
        "historia": [
            mc("Para abrir uma mensagem de Slack para uma colega:", ["Hi Chloe!", "Dear Mrs. Chloe,", "To whom it may concern,"], 0),
            mc("Qual versão o Bruno escolheu?", ["A azul", "A verde", "Nenhuma das duas"], 0),
            fill("«___ question: do you prefer the green or the blue version?»", "Quick"),
            match("Ligue:", [["Thanks in advance", "Desde já, obrigado"], ["Cheers", "Valeu"], ["No worries", "Sem problemas"]]),
            ouvir("Ela quis dizer:", "Hi Bruno! Sure, no worries.", "chloe", ["Claro, sem problemas", "Não se preocupe com as cores", "Ainda não sei"]),
            ouvir_fill("Ouça e complete (até): «Can you send me the final version ___ Friday?»", "Can you send me the final version by Friday?", "bruno", "by"),
            corr("Reescreva para o Slack: «Dear Chloe, I hope this message finds you well. I would like to ask you, if possible, about the colors.»", ["Hi Chloe! Quick question about the colors", "Hi Chloe! Quick question: what about the colors?", "Hi Chloe! Quick question about the colors of the dashboard", "Hi Chloe, quick question about the colors"], "No chat, o tom é curto: Hi, a pergunta, thanks."),
        ],
        "trabalho": [
            fill("Reescreva para o Slack: «Prezado Carlos, gostaria de saber se seria possível me enviar a planilha.»", ["Hi Carlos! Could you send me the spreadsheet? Thanks!", "Hi Carlos! Can you send me the spreadsheet? Thanks!", "Hi Carlos! Could you send me the spreadsheet?", "Hi Carlos, could you send me the spreadsheet? Thanks!"]),
            mc("Para fechar um pedido a um colega no chat:", ["Thanks in advance!", "With best regards, sincerely,", "I remain at your disposal."], 0),
            livre("Escreva uma mensagem de Slack pedindo algo real a um colega, com prazo.", "Hi Ana! Quick question: can you send me the Q1 numbers by Thursday? Thanks!"),
            mc("«By Friday» quer dizer:", ["Até sexta", "Na sexta", "Depois de sexta"], 0),
            falar("Leia em voz alta a sua mensagem e uma resposta imaginária no mesmo tom.", "Hi Ana! Quick question: can you send me the Q1 numbers by Thursday? Thanks! … Will do!"),
        ],
        "missao": ("Três mensagens", "Escreva três mensagens de Slack ou Teams em inglês: um pedido, uma resposta e um agradecimento."),
        "prof": ("Mensagens reais", "Reescreva em inglês, no tom de chat, três mensagens reais que você mandou esta semana."),
        "banco": [("Quick question:", "Pergunta rápida:", "Quick question: do you prefer the green or the blue?"), ("Thanks in advance!", "Desde já, obrigado!", "Can you send it by Friday? Thanks in advance!"), ("No worries.", "Sem problemas.", "Sure, no worries."), ("by Friday", "até sexta", "Can you send me the final version by Friday?")],
    },
    # ---------------------------------------------------------------- AULA 10
    {
        "n": 10, "entrega": "audio",
        "titulo": "Juntando tudo: uma conversa da Base inteira",
        "lead": "Sustentar uma conversa de trabalho de cerca de dois minutos.",
        "objetivo": "Sustentar uma conversa de trabalho de cerca de dois minutos usando o que aprendeu na Base.",
        "atalho": ("Salva-vidas", "«Let me check and get back to you» compra tempo sem travar e sem prometer o que você não sabe."),
        "armadilha": "Travar e ficar em silêncio quando não sabe a resposta. Em inglês de trabalho, dizer que vai verificar é profissional.",
        "cena_nar": "A Sarah liga para organizar a visita a Curitiba, em maio.",
        "cena": [("Sarah", "Hi Bruno! How's it going?"), ("Bruno", "Pretty good, thanks. Busy week. And you?"), ("Sarah", "Good! So, I'm flying to Curitiba on May 12th. Is there a good hotel near the office?"), ("Bruno", "Yes, there's one two blocks away. I'll send you the link."), ("Sarah", "Great. And what's the plan for the visit?"), ("Bruno", "On Tuesday, you're meeting the team. On Wednesday, we're visiting a client. And on Thursday, I'm going to show you the drivers' app."), ("Sarah", "Perfect. How much is a taxi from the airport?"), ("Bruno", "Hmm, let me check and get back to you. I think around 80 reais."), ("Sarah", "No problem. Does 3 p.m. your time work for a call next week?"), ("Bruno", "3 p.m. my time works. I'll send the invite!")],
        "explicacao": [
            "Esta aula é diferente: não tem estrutura nova. Ela junta a Base inteira numa conversa só, como acontece no trabalho de verdade. Repare: How's it going e a resposta curta; there's para o hotel; I'll send para a oferta; o present continuous para a agenda marcada; going to para a intenção; o preço; e o fuso com my time.",
            "O atalho é o salva-vidas mais profissional da Base: <b>Let me check and get back to you.</b> Quando você não sabe uma informação, não precisa travar, inventar ou ficar em silêncio. Você diz que vai verificar e volta depois. Em inglês de trabalho, isso transmite cuidado.",
            "Antes de seguir, ouça a cena de novo sem legenda. Se você entende quase tudo, a Base cumpriu o papel. O que ainda escapar, anote: é o material da sua revisão antes do Desafio.",
        ],
        "historia": [
            mc("Quando a Sarah chega a Curitiba?", ["12 de maio", "2 de maio", "12 de abril"], 0),
            mc("«___ a good hotel near the office?»", ["Is there", "Have", "There is"], 0),
            fill("«On Tuesday, you're ___ the team.»", "meeting"),
            order("Monte a frase:", "Let me check and get back to you."),
            ouvir("Onde fica o hotel?", "Yes, there's one two blocks away. I'll send you the link.", "bruno", ["A dois quarteirões do escritório", "Perto do aeroporto", "No centro, longe do escritório"]),
            ouvir_fill("Ouça e complete: «I'm going to ___ you the drivers' app.»", "And on Thursday, I'm going to show you the drivers' app.", "bruno", "show"),
            corr("Corrija: «I will to send you the link.»", ["I'll send you the link", "I will send you the link"]),
        ],
        "trabalho": [
            mc("Um cliente pergunta um número que você não sabe:", ["Let me check and get back to you today.", "I don't know.", "(ficar em silêncio)"], 0),
            livre("Escreva o plano de uma visita de alguém de fora à sua empresa, dia a dia.", "On Monday, you're meeting the team. On Tuesday, we're visiting our main client. On Wednesday, I'm going to show you the factory."),
            fill("Em inglês: «Vou verificar e te retorno.»", ["Let me check and get back to you", "Let me check and get back to you."]),
            mc("Para responder «How's it going?» numa call:", ["Pretty good, thanks. And you?", "It's going to the office.", "I'm going, thanks."], 0),
            falar("Simule a ligação da Sarah do ponto de vista do anfitrião: cumprimento, hotel, agenda, uma dúvida e o horário da próxima call.", "Hi! How's it going? … There's a hotel near the office. On Tuesday, you're meeting the team… Let me check and get back to you. Does 3 p.m. your time work?"),
        ],
        "missao": ("A visita", "Grave uma conversa de 2 minutos planejando a visita de um colega estrangeiro à sua empresa, com tudo o que você aprendeu na Base."),
        "prof": ("A agenda da visita", "Escreva o e-mail com a agenda de visita de um parceiro estrangeiro: hotel, dias, horários e próximos passos."),
        "banco": [("Let me check and get back to you.", "Vou verificar e te retorno.", "Hmm, let me check and get back to you."), ("two blocks away", "a dois quarteirões", "There's one two blocks away."), ("What's the plan?", "Qual é o plano?", "And what's the plan for the visit?"), ("I'll send the invite.", "Vou mandar o convite.", "3 p.m. my time works. I'll send the invite!")],
    },
]


def pronuncia():
    secoes = [{"titulo": "Ouça e escolha", "sub": "A mesma vogal, dois tamanhos.", "itens": [
        mc("Ouça. Qual palavra você ouviu?", ["leave", "live"], 0, "Leave: a vogal longa, esticada. Live: curta e relaxada.", audio="Can I leave at 6?", voz="chloe", embaralhar=False),
        mc("Ouça. Qual palavra você ouviu?", ["live", "leave"], 0, audio="I live in Curitiba.", voz="sarah", embaralhar=False),
        mc("Ouça. Qual palavra você ouviu?", ["ship", "sheep"], 0, "Ship, curta. Sheep, longa.", audio="It's a big ship.", voz="dan", embaralhar=False),
        mc("Ouça. Qual palavra você ouviu?", ["seat", "sit"], 0, audio="Please, take a seat.", voz="sarah", embaralhar=False),
        mc("Ouça. Qual palavra você ouviu?", ["full", "fool"], 0, "Full, curta. Fool, longa.", audio="The meeting is full.", voz="chloe", embaralhar=False),
        mc("Na vogal longa, a boca fica:", ["mais tensa, e o som mais esticado", "mais relaxada, e o som mais rápido", "igual à curta"], 0),
        mc("Por que o brasileiro confunde live e leave?", ["O português não diferencia vogais pela duração", "Porque as duas se escrevem igual", "Porque o inglês não tem vogais longas"], 0),
        mc("O colega ouve «I live at 6». Ele entende:", ["Eu moro às 6", "Eu saio às 6", "Eu chego às 6"], 0, "Por isso o tamanho da vogal pesa para ser entendido."),
    ]}]
    url, total = pagina_exercicios("m4/pronuncia-exercicios.html", "Módulo 4 · Pronúncia em Foco", "Vogais curtas e longas: live × leave",
        "Oito exercícios de escuta. Depois, faça a produção do vídeo com as frases do módulo: «Can I leave early?» «I live in Curitiba.» «Please, take a seat.» «Let's sit here.» «The meeting is full.»", secoes, R)
    return {"titulo": "Pronúncia em Foco · Vogais curtas e longas", "itens": [
        video("Vídeo · Vogais curtas e longas: live × leave"),
        {"tipo": "html", "titulo": f"Exercícios de escuta ({total})", "url": url, "exercicios": total},
        missao("Missão · Seis frases de agenda", "Grave seis frases de agenda usando leave, live, sit, seat, full e fool. O monitor comenta em áudio.", None, "audio"),
    ]}


def ouvido():
    lenta = "I'm going to send it tonight. Do you want to join the demo? I have got to go. We are going to visit Curitiba."
    natural = "I'm gonna send it tonight. D'you wanna join the demo? I gotta go. We're gonna visit Curitiba."
    escutas = "".join(f'<span class="banco"><button type="button" data-src="{M.audio(t, v)}">{r} <i>▶</i></button></span> ' for r, t, v in [
        ("1 · Lenta", lenta, "narradora"), ("2 · Natural", natural, "dan"), ("3 · Outra voz", natural, "sarah")])
    secoes = [{"titulo": "A forma longa", "sub": "Ouça a redução e escreva a forma longa.", "itens": [
        fill("Ouça: «I'm gonna send it.» Gonna é:", ["going to"], audio="I'm gonna send it tonight.", voz="dan"),
        fill("Ouça: «D'you wanna join?» Wanna é:", ["want to"], audio="D'you wanna join the demo?", voz="dan"),
        fill("Ouça: «I gotta go.» Gotta é:", ["got to", "have got to", "have to"], audio="I gotta go.", voz="chloe"),
        fill("Ouça: «We're gonna visit Curitiba.» Gonna é:", ["going to"], audio="We're gonna visit Curitiba.", voz="chloe"),
    ]}, {"titulo": "Ditado de lacuna", "sub": "Escreva a redução que você ouviu.", "itens": [
        fill("«I'm ___ send it.»", ["gonna", "going to"], audio="I'm gonna send it.", voz="dan"),
        fill("«D'you ___ join?»", ["wanna", "want to"], audio="D'you wanna join?", voz="chloe"),
        fill("«I ___ go.»", ["gotta", "got to"], audio="I gotta go.", voz="dan"),
    ]}, {"titulo": "O sentido", "sub": "O que a frase quer dizer.", "itens": [
        mc("«I gotta go» quer dizer:", ["Preciso ir", "Eu peguei para ir", "Quero ir"], 0, audio="Sorry, I gotta go.", voz="dan"),
        mc("«Wanna grab a coffee?» quer dizer:", ["Quer tomar um café?", "Vai pegar um café?", "Você pegou o café?"], 0, audio="Wanna grab a coffee?", voz="chloe"),
    ]}, {"titulo": "Transcrição", "sub": "Escreva a frase do Dan.", "itens": [
        fill("Ouça o Dan e escreva a frase.", ["I'm gonna send you the training videos tonight", "I'm going to send you the training videos tonight", "I'm gonna send you the training videos tonight."], audio="I'm gonna send you the training videos tonight.", voz="dan"),
    ]}]
    url, total = pagina_exercicios("m4/ouvido-treinado.html", "Módulo 4 · Ouvido Treinado", "Gonna, wanna, gotta",
        "Antes dos exercícios, ouça as três escutas das frases do módulo: " + escutas
        + "<br><small>Reconheça as reduções; na escrita de trabalho, use a forma longa. Gonna e wanna são da fala, não do e-mail.</small>", secoes, R)
    return {"titulo": "Ouvido Treinado · Gonna, wanna, gotta", "itens": [
        video("Vídeo · Gonna, wanna, gotta"),
        {"tipo": "html", "titulo": f"Exercícios de escuta ({total})", "url": url, "exercicios": total},
        missao("Missão · Cinco reduções", "Anote cinco reduções (gonna, wanna, gotta) num episódio de série ou podcast em inglês. Marque como feito.", None, "feito"),
    ]}


def aprender():
    url = pagina_livre("m4/aprender-a-aprender.html", "Módulo 4 · Aprender a Aprender", "Ouvir em três passadas",
        "A queixa número um do brasileiro é «eu leio, mas não entendo quando falam». Escuta se treina, não só se testa.",
        '<div class="grid2"><div class="card"><p class="k">1ª passada · sem legenda</p><p style="margin:0">O que você entendeu da situação? Quem fala, sobre o quê?</p></div>'
        + '<div class="card"><p class="k">2ª passada · legenda em inglês</p><p style="margin:0">Onde o som enganou você? Marque as palavras que «sumiram».</p></div></div>'
        + '<div class="card"><p class="k">3ª passada · sem legenda de novo</p><p style="margin:0">Agora você ouve o que antes não ouvia.</p></div>'
        + '<div class="card dark"><p class="k">Por que funciona</p><p style="margin:0">Ouvir é segmentar a fala em palavras, e isso se treina com processos (Field, 2008).</p></div>'
        + '<div class="missao"><p class="k">Missão · marque como feito</p><h3>Um vídeo em três passadas</h3><p style="margin:0">Aplique as três passadas a um vídeo de 2 a 3 minutos e anote cinco palavras que você não tinha ouvido na primeira.</p></div>'
        + '<p class="nota">Field, J. (2008). Listening in the Language Classroom. Cambridge University Press.</p>', R)
    return {"titulo": "Aprender a Aprender · Ouvir em três passadas", "itens": [
        video("Vídeo · Ouvir em três passadas"),
        {"tipo": "html", "titulo": "Ouvir em três passadas, na prática", "url": url},
        missao("Missão · Um vídeo em três passadas", "Aplique as três passadas a um vídeo de 2 a 3 minutos e anote cinco palavras que você não tinha ouvido na primeira. Marque como feito.", None, "feito"),
    ]}


def imersao():
    url = pagina_livre("m4/imersao.html", "Módulo 4 · Imersão Cultural", "Canadá",
        "O país da Sarah e da sede da Northline.",
        '<div class="grid2"><div class="card"><p class="k">No trabalho</p><ul class="lista"><li>Oficialmente bilíngue (inglês e francês), com Toronto entre as cidades mais multiculturais do mundo.</li><li>Cortesia marcada: muitos «sorry», «please» e «thank you»; o desacordo costuma vir suavizado.</li><li>A ortografia mistura o britânico e o americano: colour, centre, mas também organize.</li></ul></div>'
        + '<div class="card"><p class="k">Três expressões</p><ul class="lista"><li><b>washroom</b>: banheiro</li><li><b>double-double</b>: café com duas medidas de açúcar e duas de creme</li><li><b>eh?</b>: no fim da frase, para pedir concordância</li></ul></div></div>'
        + '<h2>Para a sua FIA</h2><div class="card"><ul class="lista"><li><b>Rádio e podcast:</b> «Under the Influence», da rádio pública CBC, sobre marketing e publicidade.</li></ul></div>'
        + '<p class="nota">Generalizações culturais são pontos de partida. A oferta de programas muda; se um item sair do ar, procure um equivalente da mesma fonte.</p>', R)
    return {"titulo": "Imersão Cultural · Canadá", "itens": [{"tipo": "html", "titulo": "Canadá: o país da Sarah", "url": url}]}


def revisao():
    secoes = [{"titulo": "Caça aos erros", "sub": "As mensagens do Bruno para a equipe na semana: «Dear Mrs. Chloe, I'm work on the dashboard. I will to send the data today. Tomorrow I go to São Paulo. I pretend to visit Mato Grosso in May. Sorry, I can't, I attend clients on Thursday. Can we meet at 8 in the night? No forget the password. Is raining a lot here!» Corrija cada trecho.", "itens": [
        corr("«Dear Mrs. Chloe,» (no Slack)", ["Hi Chloe!", "Hi Chloe", "Hi Chloe,"]),
        corr("«I'm work on the dashboard.»", ["I'm working on the dashboard"]),
        corr("«I will to send the data today.»", ["I'll send the data today", "I will send the data today"]),
        corr("«Tomorrow I go to São Paulo.»", ["I'm going to São Paulo tomorrow", "Tomorrow I'm going to São Paulo"]),
        corr("«I pretend to visit Mato Grosso in May.»", ["I'm going to visit Mato Grosso in May", "I plan to visit Mato Grosso in May", "I intend to visit Mato Grosso in May"]),
        corr("«I attend clients on Thursday.»", ["I see clients on Thursday", "I meet clients on Thursday", "I'm seeing clients on Thursday", "I'm meeting clients on Thursday"]),
        corr("«Can we meet at 8 in the night?»", ["Can we meet at 8 p.m.?", "Can we meet at 8 pm?", "Can we meet at 8 at night?"]),
        corr("«No forget the password.»", ["Don't forget the password"]),
        corr("«Is raining a lot here!»", ["It's raining a lot here!", "It's raining a lot here"]),
    ]}, {"titulo": "Quiz relâmpago", "sub": "Uma pergunta por aula, com os atalhos do módulo.", "itens": [
        mc("Aula 1 · O chefe cobra o relatório que não está pronto:", ["I'm working on it.", "I work on it.", "I'm work on it."], 0),
        mc("Aula 2 · «I'm meeting Chloe on Tuesday» é:", ["um compromisso marcado", "uma reunião acontecendo agora", "uma rotina"], 0),
        mc("Aula 3 · Para «pretendo visitar»:", ["I plan to visit", "I pretend to visit", "I pretend visit"], 0),
        mc("Aula 4 · Decisão na hora:", ["OK, I'll send it now.", "OK, I'm going to send it now.", "OK, I will to send it now."], 0),
        mc("Aula 5 · Recusar sem fechar a porta:", ["I'd love to, but… How about Monday?", "No.", "I can't, sorry, bye."], 0),
        mc("Aula 6 · A confirmação mais clara:", ["Tuesday 8 p.m. Curitiba time, Wednesday 9 a.m. Sydney time.", "Tuesday at 8.", "Tuesday in the night."], 0),
        mc("Aula 7 · A negativa do imperativo:", ["Don't change it.", "No change it.", "Not change it."], 0),
        mc("Aula 8 · O tempo pede:", ["It's raining.", "Is raining.", "Has rain."], 0),
        mc("Aula 9 · No Slack, com uma colega:", ["Hi Chloe! Quick question: …", "Dear Mrs. Chloe, I hope this message finds you well.", "To whom it may concern,"], 0),
        mc("Aula 10 · Você não sabe a resposta:", ["Let me check and get back to you.", "I don't know.", "(ficar em silêncio)"], 0),
    ]}]
    url, total = pagina_exercicios("m4/revisao-quiz.html", "Módulo 4 · Revisão Inteligente", "Caça aos erros e quiz do Módulo 4",
        "Nove correções e dez perguntas rápidas. Depois, marque o semáforo do módulo e da Base inteira na página seguinte.", secoes, R)
    sem = pagina_livre("m4/revisao-semaforo.html", "Módulo 4 · Revisão Inteligente", "O semáforo do Módulo 4 e da Base",
        "Verde: consigo sem pensar. Amarelo: consigo com esforço. Vermelho: ainda não. Cada amarelo ou vermelho mostra qual aula rever, em qualquer módulo da Base.",
        "<h2>Módulo 4</h2>"
        + semaforo([("Dizer o que estou fazendo agora", "Módulo 4 · Aula 1"), ("Falar dos compromissos marcados da semana", "Módulo 4 · Aula 2"), ("Contar intenções com going to", "Módulo 4 · Aula 3"), ("Oferecer e prometer com will", "Módulo 4 · Aula 4"), ("Convidar e recusar com contraproposta", "Módulo 4 · Aula 5"), ("Marcar uma reunião com os dois fusos", "Módulo 4 · Aula 6"), ("Dar instruções com o imperativo", "Módulo 4 · Aula 7"), ("Falar do tempo para abrir uma call", "Módulo 4 · Aula 8"), ("Escrever no tom do Slack", "Módulo 4 · Aula 9"), ("Pedir tempo com «Let me check»", "Módulo 4 · Aula 10")])
        + "<h2>A Base inteira</h2>"
        + semaforo([("Apresentar-me e dizer o que faço", "Módulo 1 · Aula 5"), ("Soletrar e ditar e-mail e telefone", "Módulo 1 · Aulas 7 e 8"), ("Falar da minha rotina com o -s e o do/does", "Módulo 2"), ("Dizer horários e frequência", "Módulo 2"), ("Perguntar o que existe e onde fica", "Módulo 3 · Aulas 1 e 2"), ("Pedir num café, numa loja ou num hotel", "Módulo 3 · Aulas 7 e 8"), ("Reclamar de um problema e pedir solução", "Módulo 3 · Aula 10"), ("Diferenciar can e can't", "Módulo 3 · Aula 9")])
        + '<p class="nota">Nada aqui é salvo: é um retrato honesto para você decidir o que rever antes do Checkpoint e do Desafio da Base.</p>', R)
    return {"titulo": "Revisão Inteligente", "itens": [
        video("Vídeo · A Andrea marca a visita dela a Curitiba"),
        {"tipo": "html", "titulo": f"Caça aos erros e quiz ({total})", "url": url, "exercicios": total},
        {"tipo": "html", "titulo": "Semáforo: o módulo e a Base", "url": sem},
    ]}


MODELO_MSG = ("Hi Chloe! This week I'm working on the new routes, and I'm meeting two clients on Thursday. "
              "Can we schedule a call to review the dashboard? Does Wednesday at 9 a.m. your time work for you? "
              "That's Tuesday at 8 p.m. here in Curitiba. I'll send you the data before the call. Thanks!")
MODELO_AUDIO = ("This week is busy. I'm visiting a client on Tuesday, and on Thursday I'm presenting the new routes to the team. "
                "Next month, I'm going to train the drivers on the new app. And if you need the data for the report, no problem: I'll send it today.")


def checkpoint():
    url = pagina_livre("m4/checkpoint.html", "Módulo 4 · Checkpoint", "Mensagem e áudio",
        "Duas entregas curtas que fecham o módulo e abrem o Desafio da Base.",
        tabela(["Parte", "O que você entrega"], [
            ["Mensagem · 60 palavras", "Para um colega de outro país: o que você está fazendo nesta semana e uma proposta de reunião com os dois fusos"],
            ["Áudio · 1 minuto", "Os seus planos para a semana e para o mês: compromissos marcados, uma intenção e uma oferta de ajuda"],
        ])
        + f'<div class="grid2"><div class="card"><p class="k">Modelo da mensagem</p><p style="font-weight:400;font-size:15px;margin:0">{MODELO_MSG}</p></div>'
        + f'<div class="card"><p class="k">Modelo do áudio</p><p style="font-weight:400;font-size:15px">{MODELO_AUDIO}</p>'
        + f'<button type="button" class="ouvir" data-ouvir="{M.audio(MODELO_AUDIO)}">▶ Ouvir o modelo</button></div></div>'
        + '<div class="grid2"><div class="card"><p class="k">Versões</p><ul class="lista"><li><b>Guiada:</b> com a moldura dos modelos acima</li><li><b>Padrão:</b> sem moldura</li><li><b>Ampliada:</b> a mensagem inclui uma remarcação, e o áudio, uma recusa com contraproposta</li></ul></div>'
        + '<div class="card dark"><p class="k">Autoavaliação</p><p style="margin:0">«Eu consigo escrever uma mensagem curta de trabalho e contar meus planos da semana em 1 minuto.» Escolha uma: <b>consigo com ajuda · sozinho · e já usei no trabalho · ainda não</b>, e escreva junto com a entrega. O monitor ouve por amostragem e sempre que você marca «ainda não».</p></div></div>'
        + '<div class="card"><p class="k">Antes de enviar</p>' + checklist(["Usei o -ing no que está acontecendo agora", "Escrevi os compromissos marcados com o present continuous", "Coloquei o horário nos dois fusos, com a.m. ou p.m.", "Ofereci algo com will, sem to depois", "Escrevi no tom do chat: Hi, o pedido, thanks"]) + "</div>", R)
    m = missao("Entregar o Checkpoint do Módulo 4",
        "Duas partes. Escreva aqui a mensagem de cerca de 60 palavras para um colega de outro país (o que você está fazendo nesta semana e uma proposta de reunião com os dois fusos) e grave o áudio de um minuto com os seus planos para a semana e para o mês.\n\nNo fim do texto, escreva a sua autoavaliação: consigo com ajuda · sozinho · e já usei no trabalho · ainda não.", None, "audio_texto")
    m["conclui_modulo"] = True
    return {"titulo": "Checkpoint · Mensagem e áudio", "itens": [{"tipo": "html", "titulo": "Checkpoint: mensagem e áudio", "url": url}, m]}


def desafio():
    url = pagina_livre("m4/desafio-da-base.html", "Desafio da Base", "«This is me, this is my work»",
        "A produção que fecha a Base: uma parte oral, uma escrita e o espelho da gravação de partida. É a sua primeira devolutiva em áudio do professor.",
        '<div class="card"><p class="k">Na história</p><p style="margin:0">A Northline lança um site interno com um perfil em vídeo de cada pessoa da equipe. O Bruno grava o dele e, no mesmo dia, manda a agenda da visita da Sarah. Você faz o mesmo, sobre a sua própria vida.</p></div>'
        + '<div class="grid2">'
        + '<div class="card"><p class="k">Parte 1 · oral · 3 a 4 minutos</p><p style="margin:0">Um vídeo ou áudio de perfil, sem ler: quem você é, de onde é, o seu cargo e as suas responsabilidades, a equipe, como é a sua semana, do que gosta fora do trabalho e um plano para os próximos meses.</p></div>'
        + '<div class="card"><p class="k">Parte 2 · escrita · 60 a 80 palavras</p><p style="margin:0">Uma mensagem para um colega de outro país: proponha uma reunião com dia, horário nos dois fusos e assunto, e ofereça algo antes da reunião.</p></div>'
        + '</div>'
        + '<div class="card dark"><p class="k">Parte 3 · espelho · 1 minuto</p><h3>«Tell me about yourself»</h3><p style="margin:0">A mesma pergunta do primeiro dia, gravada de novo. Depois, ouça a sua gravação de partida, do Comece aqui, e a de agora, lado a lado. Essa diferença foi você que construiu.</p></div>'
        + "<h2>O que se espera ao fim da Base<small>Referência 2 nas cinco dimensões: funciona com apoio ou roteiro.</small></h2>"
        + tabela(["Dimensão", "Referência 2"], [
            ["Confiança", "Sustenta 3 minutos com pausas, preparando antes; volta a falar depois de um erro"],
            ["Estrutura", "Segue uma ordem simples (quem sou, o que faço, minha semana, meus planos) e fecha com uma frase"],
            ["Clareza", "É entendido na primeira vez na maior parte do tempo; consoantes finais e o -s sob controle"],
            ["Impacto", "Tom adequado: pede com could, oferece com will, escreve a mensagem no registro do chat"],
            ["Técnica", "To be, present simple com -s, do/does, present continuous e will corretos na maior parte; erros da red list ainda aparecem, sem mudar o sentido"],
        ])
        + '<div class="grid2"><div class="card"><p class="k">A devolutiva</p><p style="margin:0">Em português, um áudio de 3 a 5 minutos do professor, em até 3 dias úteis: o que ficou bom, com um trecho da sua gravação; dois ou três ajustes, com o caminho para treinar cada um; o espelho, lado a lado; e o próximo passo, no Club e no Módulo 5.</p></div>'
        + '<div class="card"><p class="k">O Desafio não reprova</p><p style="margin:0">Quem fica abaixo de 2 numa dimensão recebe o caminho para chegar lá. A entrega abre o Módulo 5; a devolutiva libera as salas de inglês do Club Tu Prof e, se o seu objetivo é profissional, o convite para a conversa de diagnóstico do Portal.</p></div></div>'
        + '<p class="nota">Quem começou na Ampliação também faz este Desafio, para liberar o Club.</p>', R)
    return {"titulo": "Desafio da Base", "itens": [
        {"tipo": "html", "titulo": "Desafio da Base: as três partes", "url": url},
        dict(missao("Desafio da Base · Parte 1 · Oral", "Grave o seu perfil de 3 a 4 minutos, sem ler: quem você é, de onde é, o seu cargo e as suas responsabilidades, a equipe, como é a sua semana, do que gosta fora do trabalho e um plano para os próximos meses.\n\nSe preferir gravar em vídeo, cole aqui o link (Google Drive, YouTube não listado ou similar) e grave também o áudio.", entrega="audio_texto"), conclui_modulo=True),
        dict(missao("Desafio da Base · Parte 2 · Escrita", "Escreva uma mensagem de 60 a 80 palavras para um colega de outro país: proponha uma reunião com dia, horário nos dois fusos e assunto, e ofereça algo antes da reunião.", entrega="texto"), conclui_modulo=True),
        dict(missao("Desafio da Base · Parte 3 · Espelho", "Grave de novo, em até um minuto, a resposta a «Tell me about yourself». Depois, ouça a sua gravação de partida, do Comece aqui, e a de agora, lado a lado.", entrega="audio"), conclui_modulo=True),
    ]}


def gerar():
    fases = [{"titulo": "Boas-vindas", "itens": [video("Vídeo 0 · Boas-vindas ao Módulo 4")]}]
    for a in AULAS:
        fases.append(montar_aula(4, a, R, SUB))
        if a["n"] == 3:
            fases.append(ouvido())
        if a["n"] == 5:
            fases.append(pronuncia())
        if a["n"] == 8:
            fases.append(aprender())
    fases += [imersao(), revisao(), checkpoint(), desafio(),
              {"titulo": "Fechamento da Base", "itens": [video("Vídeo · Fechamento da Base: o Club, o Portal e a Ampliação")]}]
    return {
        "titulo": "Módulo 4 · Plans, now and messages",
        "descricao": "Abril, de volta a Curitiba, com a agenda em três fusos: o que está acontecendo, planos, o motor will, convites, reuniões entre fusos e as primeiras mensagens de Slack e e-mail. Fecha a Base com o Desafio da Base.",
        "capa": "/capas-prontas/correos.jpg",
        "fases": fases,
    }
