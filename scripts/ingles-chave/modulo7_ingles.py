"""Inglês Chave · Módulo 7 · Explaining how it works (roteiro de 11/12/2026, versão 1 para validação do professor).
Narradora com cerca de metade em inglês; a Priya (Neerja, Índia) entra. As respostas certas, as cenas, as falas e as Missões
vêm do roteiro; as alternativas erradas, o quiz e o semáforo foram escritos para a plataforma e passam pela validação.
O «clicar na tela simulada» do Ouvido Treinado virou múltipla escolha com o desenho da tela, como o próprio roteiro prevê."""
import motor_ingles as M
from motor_ingles import falar, livre, montar_aula
from gerar import pagina_exercicios, pagina_livre, tabela
from base import checklist, corr, fill, match, mc, missao, order, semaforo, video

R = "Inglês Chave · Módulo 7"
SUB = "Julho: a Priya chega em Toronto e o Bruno explica o sistema da AgroRota."


def ouvir(p, fala, voz, o, e=""):
    return mc(p, o, 0, e + f' <small>Áudio: «{fala}»</small>', audio=fala, voz=voz)


def ouvir_fill(p, fala, voz, a, e=""):
    return fill(p, a, e + f' <small>Áudio: «{fala}»</small>', audio=fala, voz=voz)


AULAS = [
    {
        "n": 1, "entrega": "audio",
        "titulo": "It is updated: a voz passiva",
        "lead": "Descrever o que acontece num sistema ou processo.",
        "objetivo": "Descrever o que acontece num sistema ou processo com a voz passiva no presente e no passado.",
        "atalho": ("Regra de bolso", "Be + particípio: o foco é o que acontece, não quem faz. The data is updated every hour."),
        "armadilha": "«The data update every hour»: o português diz «os dados se atualizam»; em inglês, quem sofre a ação pede be + particípio: the data is updated.",
        "cena_nar": "Julho. A Priya Nair, engenheira de dados recém-contratada em Toronto, precisa entender o sistema da AgroRota. Primeira chamada com o Bruno, com a tela compartilhada.",
        "cena": [("Priya", "Hi, Bruno. So, where does the data come from?"), ("Bruno", "From the trucks. Every truck has a GPS, and the location is sent to our server every five minutes."), ("Priya", "And the routes? Are they calculated manually?"), ("Bruno", "No, they're calculated automatically. The data update every hour… sorry, the data is updated every hour."), ("Priya", "Got it. And who checks the results?"), ("Bruno", "The routes are checked by Marina's team every morning. This dashboard was built last year, before the acquisition.")],
        "explicacao": [
            "Priya wants to understand the system. Bruno explains it with the passive voice: the location is sent, the routes are calculated, the data is updated, the dashboard was built. The focus is on what happens, not on who does it.",
            "A voz passiva é be mais particípio. No presente, is ou are: the data is updated, the routes are calculated. No passado, was ou were: the dashboard was built last year. Quem faz a ação só aparece se for importante, com by: the routes are checked by Marina's team. Em explicações de sistemas e processos, ela aparece o tempo todo.",
            "A armadilha vem do «se» do português: os dados se atualizam, as rotas se calculam. Em inglês, the data updates soa como se os dados fizessem algo sozinhos. For processes, use the passive: the data is updated, the report is sent, the file is saved.",
        ],
        "historia": [
            mc("«The routes ___ calculated automatically.»", ["are", "is", "were being"], 0),
            mc("De quanto em quanto tempo a localização é enviada?", ["A cada cinco minutos", "A cada hora", "Uma vez por dia"], 0),
            fill("«This dashboard was ___ last year.» (build)", "built"),
            order("Monte a frase:", "The routes are checked by Marina's team every morning."),
            ouvir("O que a Priya quer saber?", "And the routes? Are they calculated manually?", "priya", ["Se as rotas são calculadas à mão", "Quem fez as rotas", "Quantas rotas existem"]),
            ouvir_fill("Ouça e complete: «The location is ___ to our server every five minutes.»", "Every truck has a GPS, and the location is sent to our server every five minutes.", "bruno", "sent"),
            corr("Corrija: «The reports send every Friday and the files save in the cloud.»", ["The reports are sent every Friday, and the files are saved in the cloud", "The reports are sent every Friday and the files are saved in the cloud"]),
        ],
        "trabalho": [
            livre("Dois processos do seu trabalho na voz passiva: «___ is/are ___ every ___.»", "Invoices are approved every Monday. The payroll is processed on the 25th."),
            fill("Em inglês: «O contrato foi assinado ontem e os dados são revisados toda semana.»", ["The contract was signed yesterday, and the data is reviewed every week", "The contract was signed yesterday and the data is reviewed every week", "The contract was signed yesterday, and the data are reviewed every week"]),
            mc("«Our office ___ opened in 2015.»", ["was", "is", "were"], 0),
            mc("Para explicar a um colega novo como um relatório chega até ele:", ["«The report is generated on Monday and sent to the managers.»", "«The report generates on Monday and sends to the managers.»", "«Somebody generates the report and somebody sends.»"], 0),
            falar("Explique em 30 segundos um processo do seu trabalho com quatro verbos na passiva.", "Orders are received by email. They're checked by our team, approved by the manager and sent to the warehouse."),
        ],
        "missao": ("Um processo na passiva", "Grave 30 segundos explicando um processo do seu trabalho na voz passiva: o que é recebido, verificado, aprovado e enviado."),
        "prof": ("Um fluxo da sua área", "Escreva em inglês a descrição de um fluxo da sua área em cinco linhas, para um colega estrangeiro."),
        "banco": [("Where does… come from?", "De onde vem…?", "So, where does the data come from?"), ("be updated", "ser atualizado", "The data is updated every hour."), ("share the screen", "compartilhar a tela", "Bruno shares his screen with Priya."), ("be built", "ser construído, desenvolvido", "This dashboard was built last year.")],
    },
    {
        "n": 2, "entrega": "audio",
        "titulo": "Step by step: explicar um processo",
        "lead": "Explicar um processo em passos.",
        "objetivo": "Explicar um processo em passos, com once, after + -ing e conectores de sequência.",
        "atalho": ("Frase-moldura", "«Once you…, …» e «After + -ing…»: Once you log in, open the dashboard. After checking the map, approve the route."),
        "armadilha": "«Let me explain you the steps»: explain não aceita a pessoa logo depois. Explain the steps to you, ou explain how it works.",
        "cena_nar": "A Priya pede ao Bruno o processo do dia a dia.",
        "cena": [("Priya", "Can you walk me through the daily process?"), ("Bruno", "Sure. Let me explain you… let me explain the steps to you. There are four."), ("Bruno", "First, you log in to the dashboard. Once you're in, you check the alerts from the night."), ("Priya", "OK. And then?"), ("Bruno", "After checking the alerts, you approve the routes for the day. Before approving, make sure the weather data is loaded."), ("Bruno", "Finally, you send the routes to the drivers' app. The whole thing takes about twenty minutes."), ("Priya", "That's clear. Thanks.")],
        "explicacao": [
            "Priya asks: can you walk me through the process? Bruno explains it in four steps: first, once you're in, after checking, finally. Listen to after and before: they come with -ing.",
            "Para explicar um processo, você já tem first, then e finally. Esta aula acrescenta duas ferramentas. Once é «assim que»: once you're in, check the alerts. After e before, seguidos de verbo, pedem -ing: after checking, before approving. Junte isso ao imperativo do Módulo 4 (log in, check, send) e você tem a linguagem de qualquer manual ou tutorial.",
            "A armadilha é um calco: «deixa eu te explicar». Em inglês, explain não aceita a pessoa logo depois. Diga let me explain the steps to you, ou let me explain how it works. Same with describe: describe the process to me.",
        ],
        "historia": [
            mc("«___ you're in, check the alerts.»", ["Once", "After", "Before"], 0),
            mc("Quanto tempo leva o processo inteiro?", ["Cerca de vinte minutos", "Cerca de duas horas", "Cerca de cinco minutos"], 0),
            fill("«After ___ the alerts, approve the routes.» (check)", "checking"),
            mc("Qual é a ordem dos passos do Bruno?", ["log in · check the alerts · approve the routes · send the routes", "check the alerts · log in · send the routes · approve the routes", "approve the routes · log in · check the alerts · send the routes"], 0),
            ouvir("O que a Priya pede?", "Can you walk me through the daily process?", "priya", ["Que o Bruno explique o processo passo a passo", "Que o Bruno caminhe com ela pelo escritório", "Que o Bruno mande um relatório"]),
            ouvir_fill("Ouça e complete: «Before approving, make ___ the weather data is loaded.»", "After checking the alerts, you approve the routes for the day. Before approving, make sure the weather data is loaded.", "bruno", "sure"),
            corr("Corrija: «Can you explain me the process? After to check the email, I call the client.»", ["Can you explain the process to me? After checking the email, I call the client", "Can you explain the process to me? After checking the email I call the client"]),
        ],
        "trabalho": [
            livre("Um processo seu em três passos: «First, ___. Once ___, ___. After ___ing, ___.»", "First, I open the system. Once the orders load, I check them. After checking, I send the list."),
            fill("Em inglês: «Depois de aprovar o orçamento, mande para o cliente.»", ["After approving the budget, send it to the client", "After approving the budget, send it to the customer"]),
            mc("«Before ___ the file, save a copy.» (close)", ["closing", "close", "to close"], 0),
            mc("Um colega novo pede ajuda com uma tarefa. Como começar?", ["«Sure. Let me walk you through it. There are… steps.»", "«Sure. Let me explain you.»", "«It's easy, you will see.»"], 0),
            falar("Explique um processo do seu trabalho em quatro passos, com once, after + -ing e finally.", "First… Once… After …ing… Finally…"),
        ],
        "missao": ("O passo a passo", "Grave em 1 minuto o passo a passo de uma tarefa diária do seu trabalho, com quatro passos e os conectores da aula."),
        "prof": ("Para um colega novo", "Escreva o mesmo passo a passo como uma mensagem para um colega novo de outro país."),
        "banco": [("walk someone through", "explicar passo a passo", "Can you walk me through the daily process?"), ("once you're in", "assim que você entrar", "Once you're in, check the alerts."), ("after checking", "depois de verificar", "After checking the alerts, approve the routes."), ("the whole thing", "o processo todo", "The whole thing takes about twenty minutes.")],
    },
    {
        "n": 3, "entrega": "audio",
        "titulo": "If you click, it opens: regras e sistemas",
        "lead": "Descrever como um sistema reage.",
        "objetivo": "Descrever como um sistema reage, com if + presente nas duas partes.",
        "atalho": ("Regra de bolso", "If + presente, presente: para regras e sistemas que sempre funcionam igual. If the truck stops, the app sends an alert."),
        "armadilha": "«If you click here, opens the map»: o português omite o sujeito; o inglês precisa dele: it opens the map.",
        "cena_nar": "A Priya quer saber como o sistema reage.",
        "cena": [("Priya", "What happens if a truck stops for a long time?"), ("Bruno", "If a truck stops for more than thirty minutes, the app sends an alert to Marina's team."), ("Priya", "And if they don't answer?"), ("Bruno", "If nobody answers in ten minutes, the system calls the driver automatically."), ("Bruno", "And this is useful: if you click on the truck, opens the map… sorry, it opens the map with the whole route."), ("Priya", "Nice. What if the GPS is off?"), ("Bruno", "Then the truck turns gray on the screen. Gray means no signal.")],
        "explicacao": [
            "Priya asks what happens if… Bruno answers with rules: if a truck stops, the app sends an alert. If nobody answers, the system calls the driver. These sentences describe how the system always works.",
            "Para regras, sistemas e fatos que sempre funcionam igual, use if com o present simple nas duas partes: if you click on the truck, it opens the map. If the GPS is off, the truck turns gray. Também dá para usar when com o mesmo sentido: when a truck stops, the app sends an alert. Para perguntar: what happens if…? ou what if…?",
            "A armadilha é um velho conhecido da Base: o sujeito que o português deixa de fora. «Se clicar, abre o mapa» tem sujeito escondido. In English, every verb needs a subject: it opens, it sends, it turns gray.",
        ],
        "historia": [
            mc("«If a truck stops, the app ___ an alert.»", ["sends", "send", "will sending"], 0),
            mc("O que significa um caminhão cinza na tela?", ["Sem sinal de GPS", "Caminhão parado", "Rota aprovada"], 0),
            fill("«If you click on the truck, ___ opens the map.»", "it"),
            match("Ligue cada situação ao que acontece:", [["If the GPS is off", "the truck turns gray"], ["If nobody answers", "the system calls the driver"], ["If a truck stops", "the app sends an alert"]]),
            ouvir("O que a Priya pergunta?", "Nice. What if the GPS is off?", "priya", ["O que acontece se o GPS estiver desligado", "Como ligar o GPS", "Quem desligou o GPS"]),
            ouvir_fill("Ouça e complete: «If nobody answers in ten minutes, the system ___ the driver automatically.»", "If nobody answers in ten minutes, the system calls the driver automatically.", "bruno", "calls"),
            corr("Corrija: «If you press this button, sends the report. If is late, appears in red.»", ["If you press this button, it sends the report. If it's late, it appears in red", "If you press this button, it sends the report. If it is late, it appears in red"]),
        ],
        "trabalho": [
            livre("Duas regras de um sistema ou processo do seu trabalho: «If ___, ___.»", "If an invoice is over 10,000, it goes to the director. If you don't approve it, it expires."),
            fill("Em inglês: «Se o cliente não pagar em 30 dias, o sistema bloqueia o pedido.»", ["If the client doesn't pay in 30 days, the system blocks the order", "If the client doesn't pay within 30 days, the system blocks the order", "If the customer doesn't pay in 30 days, the system blocks the order"]),
            mc("«___ happens if I delete this file?»", ["What", "How", "Which"], 0),
            mc("Um colega pergunta o que acontece se ele perder o prazo:", ["Uma regra com if: «If you miss the deadline, the request goes back to…»", "«If you miss the deadline, goes back.»", "«Don't miss it.»"], 0),
            falar("Explique três regras de uma ferramenta que você usa, com if e when.", "If you…, it… When…, the system…"),
        ],
        "missao": ("Três regras de um sistema", "Grave 30 segundos explicando três regras de um sistema, aplicativo ou processo que você conhece bem."),
        "prof": ("What happens if…?", "Escreva uma seção «What happens if…?» de três perguntas e respostas para o manual de um processo da sua área."),
        "banco": [("What happens if…?", "O que acontece se…?", "What happens if a truck stops?"), ("What if…?", "E se…?", "What if the GPS is off?"), ("send an alert", "mandar um alerta", "The app sends an alert to Marina's team."), ("turn gray", "ficar cinza", "The truck turns gray on the screen.")],
    },
    {
        "n": 4, "entrega": "audio",
        "titulo": "Have to, must, don't have to: obrigações",
        "lead": "Diferenciar obrigatório, opcional e proibido.",
        "objetivo": "Diferenciar o que é obrigatório, o que é opcional e o que é proibido.",
        "atalho": ("Regra de bolso", "Don't have to = não precisa. Mustn't = não pode. A diferença muda o sentido da instrução."),
        "armadilha": "Usar «don't have to» para proibir. You don't have to delete it quer dizer «você não precisa apagar»; para proibir, mustn't ou can't.",
        "cena_nar": "A Priya pergunta o que ela tem que fazer no sistema.",
        "cena": [("Priya", "Do I have to approve the routes every day?"), ("Bruno", "No, you don't have to. Marina's team does that. You have to check the data quality."), ("Priya", "OK. And the old routes? Can I clean them up? There are thousands."), ("Bruno", "You don't have to delete them."), ("Priya", "Great, so I can delete them if I want?"), ("Bruno", "No, no! Sorry, I mean you mustn't delete them. We need them for the reports. It's a rule."), ("Priya", "Ah! Good thing I asked.")],
        "explicacao": [
            "This misunderstanding is very common. Bruno said you don't have to delete them, and Priya understood: it's optional. But Bruno meant: it's not allowed. The right word was mustn't.",
            "Três formas, três sentidos. Have to e must são «precisa»: you have to check the data quality. Don't have to é «não precisa», é opcional: you don't have to approve the routes. Mustn't é «não pode», é proibido: you mustn't delete them. No dia a dia, americanos usam mais have to do que must, e para proibir é comum também can't: you can't delete them.",
            "A armadilha nasce do português «você não tem que apagar», que muita gente usa como proibição. Em inglês, isso vira opcional e pode causar um erro grave. When it's a rule, say mustn't or can't. When it's optional, say don't have to.",
        ],
        "historia": [
            mc("Proibido apagar:", ["You mustn't delete them.", "You don't have to delete them.", "You haven't to delete them."], 0),
            mc("O que a Priya tem que fazer todo dia?", ["Verificar a qualidade dos dados", "Aprovar as rotas", "Apagar as rotas antigas"], 0),
            fill("«You don't ___ to approve the routes.»", "have"),
            match("Ligue:", [["have to", "precisa"], ["don't have to", "não precisa"], ["mustn't", "não pode"]]),
            ouvir("O que a Priya entendeu?", "Great, so I can delete them if I want?", "priya", ["Que apagar era opcional", "Que apagar era proibido", "Que apagar era obrigatório"]),
            ouvir_fill("Ouça e complete: «We need them for the reports. It's a ___.»", "No, no! Sorry, I mean you mustn't delete them. We need them for the reports. It's a rule.", "bruno", "rule"),
            corr("Para proibir, corrija: «You don't have to share the password with anyone.»", ["You mustn't share the password with anyone", "You can't share the password with anyone", "You must not share the password with anyone"]),
        ],
        "trabalho": [
            livre("Uma coisa que você tem que fazer, uma que não precisa e uma proibida no seu trabalho.", "I have to send a report on Fridays. I don't have to wear a suit. I mustn't share client data."),
            fill("Em inglês: «Você não precisa vir na sexta, mas não pode faltar à reunião de segunda.»", ["You don't have to come on Friday, but you mustn't miss the Monday meeting", "You don't have to come on Friday, but you can't miss the Monday meeting", "You don't have to come on Friday but you mustn't miss the Monday meeting"]),
            mc("«Do I ___ to sign this?»", ["have", "must", "need be"], 0),
            mc("Você explica uma regra de segurança a um colega estrangeiro:", ["«You mustn't…» ou «You can't…»", "«You don't have to…»", "«It's better not…, maybe.»"], 0),
            falar("Explique para um colega novo três obrigações e duas proibições do seu trabalho.", "You have to… You have to… You don't have to… You mustn't… You can't…"),
        ],
        "missao": ("Obrigatório, opcional, proibido", "Grave 30 segundos explicando a um colega novo o que é obrigatório, opcional e proibido no seu trabalho."),
        "prof": ("Conferir os «don't have to»", "Revise um e-mail ou manual seu em inglês e confira cada «don't have to»: é opcional ou é proibido?"),
        "banco": [("have to", "precisar, ter que", "You have to check the data quality."), ("don't have to", "não precisar", "You don't have to approve the routes."), ("mustn't", "não poder (proibido)", "You mustn't delete them."), ("Good thing I asked.", "Ainda bem que eu perguntei.", "Ah! Good thing I asked.")],
    },
    {
        "n": 5, "entrega": "audio",
        "titulo": "Allowed, not allowed: regras da empresa",
        "lead": "Explicar regras e políticas da empresa.",
        "objetivo": "Explicar regras e políticas da empresa com be allowed to, can't e make sure.",
        "atalho": ("Frase-moldura", "«Make sure you…» transforma uma regra em cuidado: Make sure you save before closing."),
        "armadilha": "«Drivers can't to use the app while driving»: depois de can, can't, must e should, o verbo vem sem to.",
        "cena_nar": "A Priya pergunta sobre as regras dos dados dos motoristas.",
        "cena": [("Priya", "Are there any rules about the drivers' data?"), ("Bruno", "Yes, a few. We're not allowed to share personal data outside the company. Names, phone numbers, nothing."), ("Priya", "Makes sense. Data protection."), ("Bruno", "Exactly. And drivers can't to use… sorry, drivers can't use the app while driving. The app locks when the truck moves."), ("Priya", "Smart. Anything else?"), ("Bruno", "Make sure you use the company VPN. And you're allowed to work from home, but only on a secure network.")],
        "explicacao": [
            "Bruno explains the company rules: we're not allowed to share personal data, drivers can't use the app while driving, make sure you use the VPN. These are the words of rules and policies.",
            "Be allowed to é «ter permissão»: you're allowed to work from home. A negativa, not allowed to, é a forma mais comum de explicar uma política sem soar autoritário: we're not allowed to share personal data. Make sure you… é a moldura para lembrar um cuidado: make sure you use the VPN, make sure you save before closing.",
            "A armadilha é o to depois de can. Can, can't, must, should e will são motores e ficam direto com o verbo: can use, must check, should call. Repare que allowed é diferente: be allowed to precisa do to. Can use, but allowed to use.",
        ],
        "historia": [
            mc("«Drivers can't ___ the app while driving.»", ["use", "to use", "using"], 0),
            mc("O que acontece com o app quando o caminhão se move?", ["Ele bloqueia", "Ele manda um alerta", "Ele fica cinza"], 0),
            fill("«We're not ___ to share personal data.»", "allowed"),
            match("Ligue:", [["allowed to", "permitido"], ["can't", "proibido"], ["make sure you", "garanta que"]]),
            ouvir("O que a Priya achou da regra?", "Makes sense. Data protection.", "priya", ["Que faz sentido", "Que é exagerada", "Que é nova"]),
            ouvir_fill("Ouça e complete: «Make sure you use the company ___.»", "Make sure you use the company VPN.", "bruno", "VPN"),
            corr("Corrija: «You can to work from home, but you must to use the VPN.»", ["You can work from home, but you must use the VPN", "You can work from home but you must use the VPN"]),
        ],
        "trabalho": [
            livre("Duas regras da sua empresa: «We're (not) allowed to ___.» · «Make sure you ___.»", "We're not allowed to install software. Make sure you lock your screen."),
            fill("Em inglês: «Não é permitido usar o celular pessoal para dados de clientes.»", ["We're not allowed to use personal phones for client data", "We aren't allowed to use personal phones for client data", "You're not allowed to use personal phones for client data", "We're not allowed to use our personal phones for client data"]),
            mc("«Are visitors ___ to park here?»", ["allowed", "can", "permit"], 0),
            mc("Para lembrar um colega de um cuidado sem soar mandão:", ["«Make sure you…»", "«You must to…»", "«It's prohibited to forget…»"], 0),
            falar("Explique três regras da sua empresa para um colega estrangeiro recém-chegado.", "We're allowed to… We're not allowed to… Make sure you…"),
        ],
        "missao": ("As regras da casa", "Grave 40 segundos explicando três regras ou políticas da sua empresa a alguém que acabou de chegar."),
        "prof": ("Guia para colegas novos", "Escreva as cinco regras mais importantes da sua área em inglês, como um guia para colegas novos."),
        "banco": [("be allowed to", "ter permissão para", "You're allowed to work from home."), ("personal data", "dados pessoais", "We're not allowed to share personal data."), ("Make sure you…", "Garanta que você…", "Make sure you use the company VPN."), ("secure network", "rede segura", "Only on a secure network.")],
    },
    {
        "n": 6, "entrega": "audio",
        "titulo": "Set up, log in, follow up: phrasal verbs do trabalho",
        "lead": "Os phrasal verbs de sistemas e rotinas.",
        "objetivo": "Usar os phrasal verbs mais comuns de sistemas e rotinas de trabalho.",
        "atalho": ("Palavra-coringa", "Up = completar: set up, back up, follow up, sign up, clean up."),
        "armadilha": "«Close the system / open the light»: em inglês, sistemas se encerram com log out ou shut down, e luzes se acendem com turn on.",
        "cena_nar": "A Priya precisa do próprio acesso.",
        "cena": [("Priya", "OK, I think I need my own access now."), ("Bruno", "Sure. First, sign up with your Northline email. Then IT sets up your account. It takes a day."), ("Priya", "And then I just log in?"), ("Bruno", "Yes. And at the end of the day, close the system… I mean, log out. It's a security rule."), ("Priya", "Got it. What about backups?"), ("Bruno", "The server backs up everything at midnight. And if something goes wrong, I'll follow up with IT."), ("Priya", "Perfect. Thanks for setting this up.")],
        "explicacao": [
            "This scene is full of phrasal verbs: sign up, set up, log in, log out, back up, follow up. They're short, very common, and almost every work tool uses them.",
            "Phrasal verb é verbo mais uma partícula (up, in, out, off) que, junto, ganha sentido próprio. Muitos não se adivinham, mas os de trabalho são poucos e repetidos. O atalho ajuda com uma família inteira: up muitas vezes dá ideia de completar, deixar pronto. Set up é configurar, back up é fazer cópia de segurança, follow up é dar sequência, sign up é se cadastrar, clean up é limpar tudo.",
            "A armadilha vem do «fechar o sistema» e do «abrir a luz». Em inglês, você sai do sistema com log out, desliga o computador com shut down, acende a luz com turn on e apaga com turn off. Remember: a phrasal verb has two parts. Learn them together, like one word.",
        ],
        "historia": [
            mc("Sair do sistema:", ["log out", "close the system", "log off the door"], 0),
            mc("Quando o servidor faz a cópia de segurança?", ["À meia-noite", "Ao meio-dia", "Toda sexta"], 0),
            fill("«IT ___ up your account. It takes a day.»", "sets"),
            match("Ligue:", [["sign up", "cadastrar-se"], ["set up", "configurar"], ["back up", "fazer backup"], ["follow up", "dar sequência"]]),
            ouvir("O que o Bruno vai fazer?", "The server backs up everything at midnight. And if something goes wrong, I'll follow up with IT.", "bruno", ["Acompanhar o caso com a TI", "Desligar o servidor", "Fazer o backup à mão"]),
            ouvir_fill("Ouça e complete: «Thanks for ___ this up.»", "Perfect. Thanks for setting this up.", "priya", "setting"),
            corr("Corrija: «Before you go, close the computer and open the alarm.»", ["Before you go, shut down the computer and turn on the alarm", "Before you go, turn off the computer and turn on the alarm", "Before you go, shut the computer down and turn the alarm on"]),
        ],
        "trabalho": [
            livre("Três phrasal verbs que você usa no trabalho, cada um numa frase.", "I log in at 8. I follow up with clients on Fridays. I back up my files every week."),
            fill("Em inglês: «Vou configurar a reunião e depois dou retorno para o cliente.»", ["I'll set up the meeting and then follow up with the client", "I'll set up the meeting and then I'll follow up with the client", "I'm going to set up the meeting and then follow up with the client"]),
            mc("Acender a luz da sala:", ["turn on the light", "open the light", "light up the light"], 0),
            mc("Você explica a um colega como começar a usar uma ferramenta:", ["«First, sign up… then log in… make sure you set up…»", "«First, open the system… then close it…»", "«First, enter… then exit…»"], 0),
            falar("Explique o começo e o fim do seu dia de trabalho com cinco phrasal verbs.", "I log in, check my email and follow up… At the end of the day, I back up… and log out."),
        ],
        "missao": ("O seu dia em phrasal verbs", "Grave 30 segundos sobre o início e o fim do seu dia de trabalho com pelo menos cinco phrasal verbs."),
        "prof": ("Primeiro dia numa ferramenta", "Escreva a lista «primeiro dia» de uma ferramenta da sua empresa com os phrasal verbs certos (sign up, log in, set up, log out)."),
        "banco": [("set up", "configurar", "IT sets up your account."), ("log in / log out", "entrar / sair do sistema", "At the end of the day, log out."), ("back up", "fazer backup", "The server backs up everything at midnight."), ("follow up (with)", "dar sequência, acompanhar", "I'll follow up with IT.")],
    },
    {
        "n": 7, "entrega": "audio",
        "titulo": "Because, so, due to: causa e consequência",
        "lead": "Explicar por que algo acontece e o que isso causa.",
        "objetivo": "Explicar por que algo acontece e o que isso causa, com because, so, due to e that's why.",
        "atalho": ("Frase-moldura", "«That's why…» liga a causa à consequência: The data was late. That's why the route changed."),
        "armadilha": "«Because it rained, so we changed the route»: em inglês, uma frase leva um conector só. Because it rained, we changed the route. Ou: It rained, so we changed the route.",
        "cena_nar": "A Priya vê rotas que mudaram à tarde.",
        "cena": [("Priya", "I see some routes changed in the afternoon. Why?"), ("Bruno", "Because it rained a lot in Mato Grosso yesterday, so… sorry. It rained a lot in Mato Grosso yesterday, so two roads were closed."), ("Priya", "And the system changed the routes automatically?"), ("Bruno", "Yes. Due to the road closures, eighteen trucks got new routes. That's why you see those changes."), ("Priya", "Interesting. So the weather data is really important."), ("Bruno", "Exactly. Because of that, we check it twice a day.")],
        "explicacao": [
            "Priya asks why. Bruno explains the cause and the consequence: it rained, so two roads were closed. Due to the road closures, the trucks got new routes. That's why you see those changes.",
            "Because e so são a dupla básica. Because apresenta a causa: because it rained. So apresenta a consequência: so two roads were closed. Due to e because of vêm antes de um substantivo, não de uma frase: due to the road closures, because of the rain. E that's why, a moldura da aula, liga duas frases com naturalidade.",
            "A armadilha vem do português falado: «como choveu, então mudamos a rota». Em inglês, cada frase leva um conector só: because it rained, we changed the route, ou it rained, so we changed the route. Choose one, not both.",
        ],
        "historia": [
            mc("«___ the road closures, eighteen trucks got new routes.»", ["Due to", "Because", "So"], 0),
            mc("Por que as estradas foram fechadas?", ["Por causa da chuva", "Por causa de uma greve", "Por causa de obras"], 0),
            fill("«That's ___ you see those changes.»", "why"),
            match("Ligue cada conector à função:", [["because", "causa (frase)"], ["so", "consequência"], ["due to", "causa (substantivo)"], ["that's why", "liga causa e efeito"]]),
            ouvir("Com que frequência eles verificam o tempo?", "Exactly. Because of that, we check it twice a day.", "bruno", ["Duas vezes por dia", "Uma vez por semana", "A cada hora"]),
            ouvir_fill("Ouça e complete: «It rained a lot in Mato Grosso yesterday, ___ two roads were closed.»", "It rained a lot in Mato Grosso yesterday, so two roads were closed.", "bruno", "so"),
            corr("Corrija: «Because the client was late, so we started without him.»", ["Because the client was late, we started without him", "The client was late, so we started without him"]),
        ],
        "trabalho": [
            livre("Uma mudança no seu trabalho e a causa: «___. That's why ___.»", "We hired two new people. That's why the response time is better."),
            fill("Em inglês: «Por causa do feriado, a entrega atrasou, então avisamos o cliente.»", ["Due to the holiday, the delivery was late, so we told the client", "Because of the holiday, the delivery was late, so we told the client", "Due to the holiday, the delivery was delayed, so we told the client", "Because of the holiday, the delivery was delayed, so we told the client"]),
            mc("«The meeting was cancelled ___ the strike.»", ["because of", "because", "so"], 0),
            mc("O seu gestor pergunta por que um número caiu:", ["Causa e consequência: «Because…, … That's why…»", "«Because…, so…» na mesma frase", "Só o número novo, sem explicação"], 0),
            falar("Explique um problema recente: a causa, a consequência e o que vocês fizeram.", "Because of…, … So we… That's why…"),
        ],
        "missao": ("Causa e consequência", "Grave 40 segundos explicando a causa e a consequência de uma mudança recente no seu trabalho."),
        "prof": ("Uma justificativa", "Escreva um parágrafo de justificativa para um atraso ou mudança de plano, com um conector por frase."),
        "banco": [("due to", "devido a", "Due to the road closures, the trucks got new routes."), ("That's why…", "É por isso que…", "That's why you see those changes."), ("road closure", "bloqueio de estrada", "Due to the road closures…"), ("twice a day", "duas vezes por dia", "We check it twice a day.")],
    },
    {
        "n": 8, "entrega": "audio",
        "titulo": "To ou -ing: verbos que pedem um ou outro",
        "lead": "Os verbos mais comuns seguidos de to ou -ing.",
        "objetivo": "Usar os verbos mais comuns seguidos de to ou de -ing sem hesitar.",
        "atalho": ("Regra de bolso", "Intenção e futuro pedem to (want, plan, decide, need). Experiência e atividade pedem -ing (enjoy, avoid, finish, suggest)."),
        "armadilha": "«I suggest you to start with the map»: suggest não aceita to. I suggest starting with the map, ou I suggest you start with the map.",
        "cena_nar": "A Priya não sabe por onde começar.",
        "cena": [("Priya", "This is a lot. Where should I start?"), ("Bruno", "I suggest you to start… I suggest starting with the map. It's the easiest part."), ("Priya", "OK. I want to understand the alerts too."), ("Bruno", "Sure. I plan to train you on the alerts next week. Marina will finish testing the new version on Friday."), ("Priya", "Great. I really enjoy learning a new system."), ("Bruno", "Ha! Most people avoid asking questions. You don't. That helps.")],
        "explicacao": [
            "Listen to the verbs: I want to understand, I plan to train you. But: I suggest starting, she'll finish testing, I enjoy learning, people avoid asking. Some verbs take to, others take -ing.",
            "Não existe uma regra perfeita, mas existe uma pista útil. Verbos de intenção, de olhar para a frente, costumam pedir to: want to, plan to, decide to, need to, hope to. Verbos de experiência ou de atividade já em curso costumam pedir -ing: enjoy, avoid, finish, keep, mind, suggest. Aprenda os mais frequentes como pares prontos, no Banco Chave.",
            "A armadilha é o calco de «sugiro que você faça». Suggest não aceita to: I suggest starting with the map, ou I suggest you start with the map. The same with recommend: I recommend checking the data first.",
        ],
        "historia": [
            mc("«I suggest ___ with the map.»", ["starting", "to start", "you to start"], 0),
            mc("Quando o Bruno vai treinar a Priya nos alertas?", ["Na semana que vem", "Na sexta", "Hoje"], 0),
            fill("«I plan ___ train you on the alerts.»", "to"),
            match("Ligue cada verbo à forma que ele pede:", [["want", "to"], ["enjoy", "-ing"]]),
            ouvir("O que a maioria das pessoas evita?", "Ha! Most people avoid asking questions. You don't. That helps.", "bruno", ["Fazer perguntas", "Aprender sistemas novos", "Trabalhar com mapas"]),
            ouvir_fill("Ouça e complete: «Marina will finish ___ the new version on Friday.»", "I plan to train you on the alerts next week. Marina will finish testing the new version on Friday.", "bruno", "testing"),
            corr("Corrija: «I suggest you to call him. I enjoy to work here.»", ["I suggest calling him. I enjoy working here", "I suggest you call him. I enjoy working here"]),
        ],
        "trabalho": [
            livre("«This year I plan to ___. I really enjoy ___ing. I try to avoid ___ing.»", "This year I plan to learn Python. I really enjoy presenting. I try to avoid working late."),
            fill("Em inglês: «Decidimos mudar o fornecedor e sugiro começar em setembro.»", ["We decided to change the supplier, and I suggest starting in September", "We decided to change the supplier and I suggest starting in September", "We decided to change suppliers, and I suggest starting in September"]),
            mc("«Do you mind ___ the door?» (close)", ["closing", "to close", "close"], 0),
            mc("Para recomendar um primeiro passo a um colega:", ["«I suggest starting with…»", "«I suggest you to start with…»", "«I suggest to start with…»"], 0),
            falar("Fale dos seus planos e hábitos de trabalho com três verbos + to e três verbos + -ing.", "I want to… I plan to… I need to… I enjoy… I avoid… I'll finish…"),
        ],
        "missao": ("Planos e hábitos", "Grave 30 segundos sobre os seus planos de trabalho para este semestre, com três verbos + to e três verbos + -ing."),
        "prof": ("Uma recomendação", "Escreva uma recomendação curta para um colega novo com «I suggest…» e «I recommend…», sem to."),
        "banco": [("I suggest + -ing", "Sugiro…", "I suggest starting with the map."), ("plan to", "planejar, pretender", "I plan to train you next week."), ("finish + -ing", "terminar de", "Marina will finish testing on Friday."), ("avoid + -ing", "evitar", "Most people avoid asking questions.")],
    },
    {
        "n": 9, "entrega": "audio",
        "titulo": "Como funcionam apps, sistemas e serviços",
        "lead": "Explicar um app e resolver um problema técnico simples.",
        "objetivo": "Explicar como funciona um app ou serviço e resolver um problema técnico simples.",
        "atalho": ("Palavra-coringa", "Get no sistema: get access, get started, get an error, get a notification."),
        "armadilha": "«The app gave an error»: calco de «deu erro». Em inglês: I got an error, ou the app crashed.",
        "cena_nar": "A Priya testa o app dos motoristas no próprio celular.",
        "cena": [("Priya", "Bruno, quick question. I can't get access to the drivers' app."), ("Bruno", "Did you get the invitation email? You need it to get started."), ("Priya", "Yes, but when I open the link, I get an error."), ("Bruno", "The app gave an error? Sorry, I mean, you got an error message? What does it say?"), ("Priya", "«Invalid code.»"), ("Bruno", "Ah. The code expires after twenty-four hours. I'll send you a new one. You'll get a notification in a minute.")],
        "explicacao": [
            "Priya can't get access. Bruno asks: did you get the invitation? Did you get an error message? You'll get a notification. In tech situations, get is everywhere.",
            "O get é o coringa dos sistemas. Get access é conseguir acesso. Get started é começar a usar. Get an error é receber uma mensagem de erro. Get a notification é receber uma notificação. Com ele e com os phrasal verbs da Aula 6, você resolve quase qualquer conversa com o suporte ou com um colega que não consegue entrar num sistema.",
            "A armadilha é o «deu erro». Em inglês, o app não dá o erro, você recebe: I got an error. Se o app fechou sozinho, it crashed. Se travou, it froze. If you know the words, you can describe almost any technical problem.",
        ],
        "historia": [
            mc("«I can't ___ access to the app.»", ["get", "give", "make"], 0),
            mc("Por que apareceu o erro?", ["O código expirou", "A senha estava errada", "O app estava fora do ar"], 0),
            fill("«You'll ___ a notification in a minute.»", "get"),
            match("Ligue:", [["get access", "conseguir acesso"], ["get started", "começar a usar"], ["get an error", "receber um erro"], ["crash", "fechar sozinho"]]),
            ouvir("Quanto tempo o código vale?", "Ah. The code expires after twenty-four hours. I'll send you a new one.", "bruno", ["Vinte e quatro horas", "Quatro horas", "Uma semana"]),
            ouvir_fill("Ouça e complete: «You need it to get ___.»", "Did you get the invitation email? You need it to get started.", "bruno", "started"),
            corr("Corrija: «The system gave an error and then it closed alone.»", ["I got an error, and then the system crashed", "I got an error and then the system crashed", "The system showed an error, and then it crashed", "I got an error, and then it crashed"]),
        ],
        "trabalho": [
            livre("Um problema técnico que você teve: «I got ___ when I ___. In the end, ___.»", "I got an error when I tried to upload the file. In the end, IT reset my password."),
            fill("Em inglês: «Não consigo acessar o sistema. Deu erro de senha.»", ["I can't get access to the system. I got a password error", "I can't access the system. I got a password error", "I can't get access to the system. I got a password error message"]),
            mc("O app fechou sozinho: «The app ___.»", ["crashed", "gave an error", "closed alone"], 0),
            mc("Você liga para o suporte. Como descrever o problema?", ["O que fez, o que recebeu e a mensagem: «When I…, I got an error that says…»", "«The system gave an error.»", "«It's not working, please fix.»"], 0),
            falar("Explique em 40 segundos como funciona um app que você usa no trabalho e um problema comum.", "To get started, you… If you…, it… Sometimes you get an error when…"),
        ],
        "missao": ("Um app do seu trabalho", "Grave 40 segundos explicando como funciona um app ou sistema do seu trabalho e como resolver um problema comum dele."),
        "prof": ("Mensagem para o suporte", "Escreva uma mensagem para o suporte técnico em inglês descrevendo um problema: o que você fez, o que aconteceu e a mensagem de erro."),
        "banco": [("get access (to)", "conseguir acesso (a)", "I can't get access to the drivers' app."), ("get started", "começar a usar", "You need it to get started."), ("get an error", "receber uma mensagem de erro", "I got an error."), ("crash", "travar e fechar", "The app crashed.")],
    },
    {
        "n": 10, "entrega": "audio", "destaque": True,
        "titulo": "Ensinar algo em 2 minutos",
        "lead": "Um tutorial curto, em cinco partes.",
        "objetivo": "Gravar um tutorial de 2 minutos ensinando uma tarefa do trabalho ou algo que sabe fazer bem.",
        "atalho": ("Frase-moldura", "«The way it works is…» explica o princípio; «The trick is to…» entrega o segredo."),
        "armadilha": "«Pay attention in the filters»: prestar atenção em é pay attention to.",
        "cena_nar": "Fim do mês. A Sarah pede ao Bruno um tutorial em vídeo para os próximos contratados. Ele grava e mostra o resultado para a Priya.",
        "cena": [("Bruno", "Hi, I'm Bruno, from the Curitiba team. In two minutes, I'll show you how to approve the daily routes."), ("Bruno", "The way it works is simple. The routes are calculated at night, and every morning, someone has to approve them."), ("Bruno", "First, log in and open the dashboard. Once it loads, check the alerts. Pay attention in… pay attention to the red ones."), ("Bruno", "The trick is to check the weather filter first. If it's raining somewhere, the system changes the route, so you don't have to fix it by hand."), ("Bruno", "Finally, click «Approve all». That's it. If you get an error, message me on Slack."), ("Priya", "Bruno, this is perfect. I'm sending it to the whole team.")],
        "explicacao": [
            "This is a real tutorial: an introduction, the principle, the steps, the trick and a short ending. Bruno uses almost everything from this module. Listen again: the way it works is… first… once it loads… the trick is to… if you get an error…",
            "Um bom tutorial curto tem cinco partes. Abertura: quem você é e o que a pessoa vai aprender, em uma frase. Princípio: the way it works is… Passos: no imperativo, com first, once e finally. Segredo: the trick is to…, a dica que só quem faz sabe. Fecho: o que fazer se der errado. É também a Missão de destaque do módulo.",
            "A armadilha é a preposição: prestar atenção em vira pay attention to. And remember: your tutorial doesn't have to be about work. A recipe, a sport or a hobby is fine. What matters is the structure.",
        ],
        "historia": [
            mc("Qual moldura explica o princípio?", ["The way it works is…", "The trick is to…", "That's it."], 0),
            mc("Qual é o segredo do Bruno?", ["Verificar o filtro de clima primeiro", "Aprovar tudo sem olhar", "Ligar para a Marina"], 0),
            fill("«Pay attention ___ the red ones.»", "to"),
            mc("Qual é a ordem das partes do tutorial?", ["the introduction · the principle · the steps · the trick · the ending", "the steps · the introduction · the trick · the principle · the ending", "the principle · the trick · the introduction · the ending · the steps"], 0),
            ouvir("O que fazer se der erro?", "Finally, click «Approve all». That's it. If you get an error, message me on Slack.", "bruno", ["Mandar mensagem para o Bruno no Slack", "Reiniciar o computador", "Ligar para a TI"]),
            ouvir_fill("Ouça e complete: «Every morning, someone ___ to approve them.»", "The way it works is simple. The routes are calculated at night, and every morning, someone has to approve them.", "bruno", "has"),
            corr("Corrija: «Pay attention in the details. The trick is check the date.»", ["Pay attention to the details. The trick is to check the date"]),
        ],
        "trabalho": [
            livre("«The way it works is ___. The trick is to ___.» (uma tarefa que você sabe fazer)", "The way it works is simple: you compare the two reports. The trick is to start with the totals."),
            fill("Em inglês: «O segredo é preparar tudo na véspera.»", ["The trick is to prepare everything the day before", "The trick is to prepare everything the night before"]),
            mc("«In two minutes, I'll show you how ___ the report.»", ["to send", "send", "sending"], 0),
            mc("Você vai ensinar uma tarefa a um colega estrangeiro. Como abrir?", ["«In two minutes, I'll show you how to…»", "«Let me explain you…»", "«Pay attention in what I say.»"], 0),
            falar("★ Grave um tutorial de 2 minutos ensinando uma tarefa do seu trabalho ou algo que você sabe fazer bem.", "Abertura, «The way it works is…», três ou quatro passos, «The trick is to…», fecho."),
        ],
        "missao": ("O seu tutorial de 2 minutos", "★ Missão de destaque: grave um tutorial de 2 minutos ensinando uma tarefa do seu trabalho, uma receita ou um hobby, com as cinco partes. O monitor comenta em áudio."),
        "prof": ("O guia escrito", "Transforme o tutorial num guia escrito de uma página para colegas novos, com os mesmos passos."),
        "banco": [("The way it works is…", "Funciona assim…", "The way it works is simple."), ("The trick is to…", "O segredo é…", "The trick is to check the weather filter first."), ("pay attention to", "prestar atenção em", "Pay attention to the red ones."), ("That's it.", "É isso. Pronto.", "Click «Approve all». That's it.")],
    },
]


def pronuncia():
    def forte(palavra, certa, outras, voz="dan"):
        return mc(f"Ouça «{palavra}». Onde está a sílaba forte?", [certa] + outras, 0, audio=palavra, voz=voz)
    secoes = [{"titulo": "Marcar a sílaba forte", "sub": "O acento errado derruba a compreensão, principalmente entre não nativos.", "itens": [
        forte("develop", "de-VE-lop", ["DE-ve-lop", "de-ve-LOP"]),
        forte("analysis", "a-NA-ly-sis", ["A-na-ly-sis", "a-na-LY-sis"], "sarah"),
        forte("comfortable", "COM-for-ta-ble", ["com-FOR-ta-ble", "com-for-TA-ble"]),
        forte("available", "a-VAI-la-ble", ["A-vai-la-ble", "a-vai-LA-ble"], "sarah"),
        forte("policy", "PO-li-cy", ["po-LI-cy", "po-li-CY"], "priya"),
        mc("«Can you record the training?» Aqui, record é verbo. Onde está o acento?", ["re-CORD", "RE-cord"], 0, "Verbo: re-CORD. Substantivo (o registro): RE-cord.", audio="Can you record the training?", voz="sarah"),
        mc("«I'll present the analysis on Friday.» Present, aqui, é:", ["verbo, com acento em -SENT", "substantivo, com acento em PRE-"], 0, "Apresentar: pre-SENT. Presente: PRE-sent.", audio="I'll present the analysis on Friday.", voz="dan"),
        mc("Por que a Priya pediu para o Bruno repetir «develop»?", ["Ele pôs o acento na sílaba errada: DE-ve-lop", "Ele falou baixo demais", "Ele usou a palavra errada"], 0),
    ]}]
    url, total = pagina_exercicios("m7/pronuncia-exercicios.html", "Módulo 7 · Pronúncia em Foco", "O acento da palavra",
        "Oito exercícios de escuta. Depois, faça a produção do vídeo com as frases do sistema: «We developed this dashboard last year.» «I'll present the analysis on Friday.» «Can you record the training?»", secoes, R)
    return {"titulo": "Pronúncia em Foco · O acento da palavra", "itens": [
        video("Vídeo · O acento da palavra"),
        {"tipo": "html", "titulo": f"Exercícios de escuta ({total})", "url": url, "exercicios": total},
        missao("Missão · O seu tutorial, com as sílabas fortes", "Grave o tutorial da Aula 10 e, no texto, marque as sílabas fortes das palavras de três sílabas ou mais. O monitor comenta em áudio.", None, "audio_texto"),
    ]}


TELA = ('<div class="card" style="font-family:inherit"><p class="k">A tela do dashboard (simulada)</p>'
        '<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:8px;font-size:14px">'
        + "".join(f'<div style="border:1px solid #c9b98f;border-radius:8px;padding:10px;text-align:center"><b>{n}</b><br><small>{d}</small></div>' for n, d in [
            ("A · Log in", "entrar"), ("B · Map", "mapa das rotas"), ("C · Alerts", "ligar/desligar alertas"),
            ("D · Back up", "cópia de segurança"), ("E · Reports", "relatórios"), ("F · Log out", "sair")])
        + '</div></div>')


def ouvido():
    lenta = "Log in. Set it up. Turn it off. Back it up. Check it out. Pick it up."
    natural = "Log in, set it up, turn it off, back it up, check it out, pick it up."
    frases = "Once you log in, set it up. If it's slow, turn it off and back it up. Check it out on the map."
    escutas = "".join(f'<span class="banco"><button type="button" data-src="{M.audio(t, v)}">{r} <i>▶</i></button></span> ' for r, t, v in [
        ("1 · Lenta", lenta, "narradora"), ("2 · Natural", natural, "priya"), ("3 · Outra voz", frases, "sarah")])
    secoes = [{"titulo": "Seguir a instrução", "sub": "Ouça e escolha o lugar da tela em que você clicaria.", "itens": [
        mc("Onde você clica?", ["A · Log in", "F · Log out", "D · Back up"], 0, audio="OK, first, log in.", voz="priya"),
        mc("Onde você clica?", ["B · Map", "E · Reports", "C · Alerts"], 0, audio="Now open the map.", voz="dan"),
        mc("Onde você clica?", ["C · Alerts", "B · Map", "A · Log in"], 0, audio="Turn on the alerts.", voz="priya"),
        mc("Onde você clica?", ["D · Back up", "F · Log out", "E · Reports"], 0, audio="Before you leave, back it up.", voz="dan"),
    ]}, {"titulo": "Ditado", "sub": "Escreva o phrasal verb que você ouviu.", "itens": [
        fill("Escreva o que ouviu.", ["set it up", "Set it up", "Set it up."], audio="Set it up.", voz="priya"),
        fill("Escreva o que ouviu.", ["turn it off", "Turn it off", "Turn it off."], audio="Turn it off.", voz="dan"),
        fill("Escreva o que ouviu.", ["check it out", "Check it out", "Check it out."], audio="Check it out.", voz="priya"),
    ]}, {"titulo": "Ordem dos passos", "sub": "Ouça a instrução da Priya.", "itens": [
        mc("Qual é a ordem?", ["log in · set up the filters · turn on the alerts", "turn on the alerts · log in · set up the filters", "set up the filters · turn on the alerts · log in"], 0,
           audio="First, log in. Then set up the filters, and after that, turn on the alerts.", voz="priya"),
        mc("Qual passo vem por último?", ["turn on the alerts", "log in", "set up the filters"], 0,
           audio="First, log in. Then set up the filters, and after that, turn on the alerts.", voz="priya"),
    ]}, {"titulo": "Transcrição", "sub": "Escreva a frase do Dan.", "itens": [
        fill("Ouça e escreva.", ["Once you log in, turn it on", "Once you log in, turn it on.", "Once you log in turn it on"], audio="Once you log in, turn it on.", voz="dan"),
    ]}]
    url, total = pagina_exercicios("m7/ouvido-treinado.html", "Módulo 7 · Ouvido Treinado", "Fala conectada em instruções",
        "Antes dos exercícios, ouça as três escutas: " + escutas
        + "<br><small>Em phrasal verbs, a consoante final se liga à vogal seguinte: «turn it off» soa como «tur-ni-doff». Se não reconhecer, procure o verbo curto no começo.</small>"
        + TELA, secoes, R)
    return {"titulo": "Ouvido Treinado · Fala conectada em instruções", "itens": [
        video("Vídeo · Fala conectada em instruções"),
        {"tipo": "html", "titulo": f"Exercícios de escuta ({total})", "url": url, "exercicios": total},
        missao("Missão · Um tutorial sem legenda", "Siga um tutorial em vídeo em inglês, do começo ao fim, sem legenda, e faça a tarefa mostrada. Marque como feito.", None, "feito"),
    ]}


def aprender():
    url = pagina_livre("m7/aprender-a-aprender.html", "Módulo 7 · Aprender a Aprender", "Shadowing e autogravação",
        "Shadowing é repetir um áudio quase ao mesmo tempo, como uma sombra, imitando ritmo e entonação.",
        '<div class="card dark"><p class="k">Por que funciona</p><p style="margin:0">Estudos com aprendizes de inglês indicam ganhos na escuta (Hamada, 2016) e, com o celular, na pronúncia, quando o aluno grava e se ouve (Foote e McDonough, 2017).</p></div>'
        + '<div class="grid2"><div class="card"><p class="k">Escolha um áudio curto</p><p style="margin:0">30 a 60 segundos, que você entende quase todo, como uma cena das aulas.</p></div>'
        + '<div class="card"><p class="k">Três rodadas</p><p style="margin:0">Ouvir lendo a transcrição; repetir com a transcrição; repetir sem ela.</p></div></div>'
        + '<div class="grid2"><div class="card"><p class="k">Grave a última rodada</p><p style="margin:0">Compare com o original: ritmo, sílabas fortes, finais de palavra.</p></div>'
        + '<div class="card"><p class="k">Pouco e sempre</p><p style="margin:0">5 minutos por dia rendem mais do que uma hora no fim de semana.</p></div></div>'
        + '<div class="missao"><p class="k">Missão · marque como feito</p><h3>Cinco dias de sombra</h3><p style="margin:0">Faça shadowing de uma cena deste módulo em cinco dias da semana e grave a última rodada.</p></div>'
        + '<p class="nota">Hamada, Y. (2016). Shadowing: who benefits and how? Language Teaching Research, 20(1). · Foote, J. A.; McDonough, K. (2017). Using shadowing with mobile technology to improve L2 pronunciation. Journal of Second Language Pronunciation, 3(1).</p>', R)
    return {"titulo": "Aprender a Aprender · Shadowing e autogravação", "itens": [
        video("Vídeo · Shadowing e autogravação"),
        {"tipo": "html", "titulo": "Shadowing, na prática", "url": url},
        missao("Missão · Cinco dias de sombra", "Faça shadowing de uma cena deste módulo em cinco dias da semana e grave a última rodada. Marque como feito.", None, "feito"),
    ]}


def imersao():
    url = pagina_livre("m7/imersao.html", "Módulo 7 · Imersão Cultural", "Índia",
        "O país da Priya.",
        '<div class="grid2"><div class="card"><p class="k">O inglês na Índia</p><ul class="lista"><li>O inglês é uma das línguas oficiais da administração federal, ao lado do híndi.</li>'
        '<li>É a língua comum de grande parte das empresas, das universidades e dos serviços de tecnologia, com centros como Bangalore e Hyderabad.</li>'
        '<li>É provável que você trabalhe com colegas indianos em equipes globais.</li>'
        '<li>No trabalho: respeito à hierarquia, cortesia e um «sim» que às vezes quer dizer «vou tentar». Confirme prazos com clareza.</li></ul></div>'
        + '<div class="card"><p class="k">Quatro expressões</p><ul class="lista"><li><b>prepone</b>: antecipar uma reunião</li><li><b>revert</b>: responder (please revert)</li>'
        '<li><b>do the needful</b>: fazer o necessário, mais formal</li><li><b>today itself</b>: hoje mesmo</li></ul></div></div>'
        + '<h2>Para a sua FIA</h2><div class="card"><ul class="lista"><li><b>Podcast:</b> «The Seen and the Unseen», de Amit Varma, com conversas longas sobre economia, política e sociedade na Índia.</li></ul></div>'
        + '<p class="nota">Generalizações culturais são pontos de partida. A oferta de programas muda; se um item sair do ar, procure um equivalente da mesma fonte. Referência: Meyer, E. (2014). The Culture Map.</p>', R)
    return {"titulo": "Imersão Cultural · Índia", "itens": [{"tipo": "html", "titulo": "Índia", "url": url}]}


def revisao():
    secoes = [{"titulo": "Caça aos erros", "sub": "O rascunho do guia de boas-vindas do Bruno: «Let me explain you how the system works. The data update every hour. If you click on a truck, opens the map. You don't have to share driver data with anyone. Drivers can't to use the app while driving. At the end of the day, close the system. Because it rains a lot in summer, so routes change often. I suggest you to start with the map.» Corrija cada trecho.", "itens": [
        corr("«Let me explain you how the system works.»", ["Let me explain how the system works", "Let me explain to you how the system works"]),
        corr("«The data update every hour.»", ["The data is updated every hour", "The data are updated every hour"]),
        corr("«If you click on a truck, opens the map.»", ["If you click on a truck, it opens the map", "If you click on a truck it opens the map"]),
        corr("«You don't have to share driver data with anyone.» (é proibido)", ["You mustn't share driver data with anyone", "You can't share driver data with anyone", "You must not share driver data with anyone"]),
        corr("«Drivers can't to use the app while driving.»", ["Drivers can't use the app while driving"]),
        corr("«At the end of the day, close the system.»", ["At the end of the day, log out", "At the end of the day, log out of the system"]),
        corr("«Because it rains a lot in summer, so routes change often.»", ["Because it rains a lot in summer, routes change often", "It rains a lot in summer, so routes change often"]),
        corr("«I suggest you to start with the map.»", ["I suggest starting with the map", "I suggest you start with the map"]),
    ]}, {"titulo": "Quiz relâmpago", "sub": "Uma pergunta por aula.", "itens": [
        mc("Aula 1 · «O relatório é enviado toda sexta»:", ["The report is sent every Friday.", "The report sends every Friday.", "The report is send every Friday."], 0),
        mc("Aula 2 · «Depois de conferir, aprove»:", ["After checking, approve.", "After to check, approve.", "After check, approve."], 0),
        mc("Aula 3 · «Se clicar, abre o mapa»:", ["If you click, it opens the map.", "If you click, opens the map.", "If you will click, it opens the map."], 0),
        mc("Aula 4 · Opcional, não precisa:", ["You don't have to.", "You mustn't.", "You can't."], 0),
        mc("Aula 5 · «Você pode trabalhar de casa»:", ["You're allowed to work from home.", "You can to work from home.", "You're allowed work from home."], 0),
        mc("Aula 6 · Sair do sistema:", ["log out", "close the system", "turn off the system"], 0),
        mc("Aula 7 · Antes de substantivo:", ["due to the rain", "because the rain", "so the rain"], 0),
        mc("Aula 8 · «Sugiro começar pelo mapa»:", ["I suggest starting with the map.", "I suggest to start with the map.", "I suggest you to start with the map."], 0),
        mc("Aula 9 · «Deu erro»:", ["I got an error.", "It gave an error.", "It made an error."], 0),
        mc("Aula 10 · «Preste atenção nos alertas vermelhos»:", ["Pay attention to the red alerts.", "Pay attention in the red alerts.", "Pay attention on the red alerts."], 0),
    ]}]
    url, total = pagina_exercicios("m7/revisao-quiz.html", "Módulo 7 · Revisão Inteligente", "Caça aos erros e quiz do Módulo 7",
        "Oito correções e dez perguntas rápidas. Depois, marque o semáforo do módulo na página seguinte.", secoes, R)
    sem = pagina_livre("m7/revisao-semaforo.html", "Módulo 7 · Revisão Inteligente", "O semáforo do Módulo 7",
        "Verde: consigo sem pensar. Amarelo: consigo com esforço. Vermelho: ainda não. Cada amarelo ou vermelho mostra qual aula rever.",
        semaforo([("Descrever um processo na voz passiva", "Aula 1"), ("Explicar um processo em passos", "Aula 2"), ("Explicar regras de um sistema com if", "Aula 3"),
                  ("Diferenciar obrigatório, opcional e proibido", "Aula 4"), ("Explicar regras da empresa", "Aula 5"), ("Usar os phrasal verbs de sistemas", "Aula 6"),
                  ("Explicar causa e consequência", "Aula 7"), ("Usar verbos com to ou -ing", "Aula 8"), ("Explicar um app e um problema técnico", "Aula 9"), ("Ensinar algo em 2 minutos", "Aula 10")])
        + '<p class="nota">Nada aqui é salvo: é um retrato honesto para você decidir o que rever antes do Checkpoint.</p>', R)
    return {"titulo": "Revisão Inteligente", "itens": [
        video("Vídeo · A Priya explica o painel dela ao Bruno"),
        {"tipo": "html", "titulo": f"Caça aos erros e quiz ({total})", "url": url, "exercicios": total},
        {"tipo": "html", "titulo": "Semáforo do módulo", "url": sem},
    ]}


def checkpoint():
    modelo = ("Welcome to the expense app. The way it works is simple: receipts are uploaded and approved online. First, log in with your company email. "
              "Once you're in, click «New expense» and take a photo of the receipt. After checking the amount, send it to your manager. "
              "If the expense is over 500 reais, it goes to the director. You don't have to print anything, but you mustn't submit the same receipt twice. "
              "If you get an error, message the finance team.")
    url = pagina_livre("m7/checkpoint.html", "Módulo 7 · Checkpoint", "Instruções para um colega novo",
        "Um texto que fecha o módulo e mostra que você explica processos com clareza.",
        tabela(["Parte", "O que você entrega"], [
            ["Texto · 120 palavras", "Instruções para um colega novo usar pela primeira vez uma ferramenta, um sistema ou um processo do seu trabalho: o princípio, os passos, uma regra e o que fazer se der errado"],
            ["Conferência · 2 minutos", "Releia e marque: uma passiva, um passo com once ou after + -ing, uma regra com if, um don't have to ou mustn't com o sentido certo"],
        ])
        + f'<div class="card"><p class="k">Um modelo possível</p><p style="font-weight:400;font-size:15px">{modelo}</p><button type="button" class="ouvir" data-ouvir="{M.audio(modelo)}">▶ Ouvir o modelo</button></div>'
        + '<div class="grid2"><div class="card"><p class="k">Versões</p><ul class="lista"><li><b>Guiada:</b> com a moldura «The way it works is… First… Once… If you… You mustn\'t… If you get an error…»</li>'
        '<li><b>Padrão:</b> sem moldura</li><li><b>Ampliada:</b> 160 palavras, com uma seção «What happens if…?» de duas perguntas</li></ul></div>'
        + '<div class="card dark"><p class="k">Autoavaliação</p><p style="margin:0">«Eu consigo explicar por escrito como funciona um processo ou uma ferramenta do meu trabalho, com passos e regras claros.» Escolha uma: '
        '<b>consigo com ajuda · sozinho · e já usei no trabalho · ainda não</b>, e escreva junto com a entrega.</p></div></div>'
        + '<div class="card"><p class="k">Na conferência, marque</p>' + checklist(["Usei uma frase na voz passiva", "Usei once ou after + -ing num passo",
                                                                                  "Escrevi uma regra com if", "Usei don't have to ou mustn't com o sentido certo", "Disse o que fazer se der errado"]) + "</div>", R)
    m = missao("Entregar o Checkpoint do Módulo 7",
        "Escreva aqui as suas instruções de 120 palavras para um colega novo: o princípio, os passos, uma regra e o que fazer se der errado. "
        "Depois, escreva o que você marcou na conferência (passiva, once ou after + -ing, regra com if, don't have to ou mustn't).\n\nNo fim, a sua autoavaliação: consigo com ajuda · sozinho · e já usei no trabalho · ainda não.", None, "texto")
    m["conclui_modulo"] = True
    return {"titulo": "Checkpoint · Instruções para um colega novo", "itens": [{"tipo": "html", "titulo": "Checkpoint: instruções para um colega novo", "url": url}, m]}


def gerar():
    fases = [{"titulo": "Boas-vindas", "itens": [video("Vídeo 0 · Boas-vindas ao Módulo 7")]}]
    for a in AULAS:
        fases.append(montar_aula(7, a, R, SUB))
        if a["n"] == 3:
            fases.append(aprender())
        if a["n"] == 6:
            fases.append(ouvido())
        if a["n"] == 10:
            fases.append(pronuncia())
    fases += [imersao(), revisao(), checkpoint()]
    return {
        "titulo": "Módulo 7 · Explaining how it works",
        "descricao": "Julho, e a Priya chega em Toronto: a voz passiva, o passo a passo, regras de sistemas, obrigações e proibições, phrasal verbs, causa e consequência e o tutorial de 2 minutos.",
        "capa": "/capas-prontas/status.jpg",
        "fases": fases,
    }
