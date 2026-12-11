"""Inglês Chave · Módulo 1 · First contacts (roteiro de 11/12/2026, versão 1 para validação do professor).
As respostas certas, as cenas, as falas e as Missões vêm do roteiro; as alternativas erradas das questões
de escolha foram escritas para a plataforma e passam pela validação do professor."""
import motor_ingles as M
from motor_ingles import falar, livre, montar_aula
from gerar import pagina_exercicios, pagina_livre, tabela
from base import checklist, corr, fill, match, mc, missao, multi, order, semaforo, video

R = "Inglês Chave · Módulo 1"
SUB = "A primeira semana do Bruno com a equipe da Northline."


def ouvir(p, fala, voz, o, e=""):
    return mc(p, o, 0, e + f' <small>Áudio: «{fala}»</small>', audio=fala, voz=voz)


def ouvir_fill(p, fala, voz, a, e=""):
    return fill(p, a, e + f' <small>Áudio: «{fala}»</small>', audio=fala, voz=voz)


AULAS = [
    # ---------------------------------------------------------------- AULA 1
    {
        "n": 1, "entrega": "texto",
        "titulo": "O inglês que você já sabe, e por que ele trava",
        "lead": "Dezenas de palavras de trabalho que você já reconhece, e a pronúncia de -tion.",
        "objetivo": "Reconhecer dezenas de palavras de trabalho pelo padrão -ção → -tion e pronunciar a terminação corretamente.",
        "atalho": ("Ponte", "-ção vira -tion: information, presentation, solution, position. A sílaba forte é sempre a que vem antes de -tion."),
        "armadilha": "Ler -tion como «ção». E confiar em toda palavra parecida: «actually» não é «atualmente», é «na verdade» (ponte falsa).",
        "cena_nar": "Sexta-feira, Curitiba. O Bruno abre o primeiro e-mail da gestora nova, em Toronto.",
        "cena": [("Sarah (e-mail)", "Hi team, welcome to Northline! Our first meeting is on Monday at 10 a.m., Toronto time. We will talk about the integration of the two companies, our communication plan and the new organization of the teams. Please send me your information before Friday: your name, position and location. See you on Monday! Sarah")],
        "explicacao": [
            "Se você já estudou inglês, você sabe mais do que imagina. O inglês e o português dividem milhares de palavras de origem latina.",
            "O atalho: o que termina em «ção» no português costuma terminar em <b>-tion</b> no inglês. Integração, integration. Comunicação, communication. Só que a pronúncia muda: -tion soa «shân», nunca «ção». E a sílaba forte é sempre a que vem logo antes: infor<b>MA</b>tion, communi<b>CA</b>tion, po<b>SI</b>tion.",
            "Nem toda palavra parecida é ponte: «actually» quer dizer «na verdade». E o inglês trava porque ler e falar são habilidades diferentes. É isso que a formação treina.",
        ],
        "historia": [
            mc("No e-mail, «position» quer dizer:", ["cargo", "posição na fila", "opinião"], 0, "Position, no trabalho, é o cargo."),
            mc("Quando é a primeira reunião?", ["Segunda, às 10h no horário de Toronto", "Sexta, às 10h no horário de Curitiba", "Segunda, às 10h no horário de Curitiba"], 0, "«On Monday at 10 a.m., Toronto time.»"),
            fill("«Please send me your ___ before Friday.»", "information", "Information: sem plural, como você vai ver no exercício 7."),
            match("Ligue as palavras:", [["integration", "integração"], ["communication", "comunicação"], ["organization", "organização"]], "A ponte -ção → -tion."),
            ouvir("Qual é a sílaba forte?", "communication", "sarah", ["com-mu-ni-CA-tion", "COM-mu-ni-ca-tion", "com-mu-ni-ca-TION"], "A sílaba forte vem logo antes de -tion."),
            ouvir_fill("Ouça e complete: «We will talk about the ___ of the two companies.»", "We will talk about the integration of the two companies.", "sarah", "integration"),
            corr("Corrija: «Please send me your informations.»", ["Please send me your information"], "Information não tem plural em inglês."),
        ],
        "trabalho": [
            livre("Escreva em inglês três palavras do seu trabalho terminadas em -ção.", "negociação → negotiation; apresentação → presentation; produção → production."),
            livre("Qual destas palavras aparece no seu dia a dia? presentation · solution · operation · production", "Resposta pessoal. Anote a palavra escolhida no seu Banco Chave."),
            livre("Complete: «My position is ___.» (Se ainda não souber o cargo em inglês, deixe em português: ele volta na Aula 5.)", "My position is project coordinator."),
            mc("Qual é uma ponte falsa?", ["actually", "information", "presentation"], 0, "Actually quer dizer «na verdade». Atualmente é <b>currently</b>."),
            falar("Leia em voz alta as suas três palavras com a sílaba forte antes de -tion.", "negoti<b>A</b>tion, presen<b>TA</b>tion, pro<b>DUC</b>tion."),
        ],
        "missao": ("Caçada de pontes", "Abra um site ou e-mail em inglês da sua área e liste 10 palavras que você entendeu por ponte."),
        "prof": ("O site da sua área", "Use o site da sua empresa, de um cliente ou de um concorrente em inglês."),
        "banco": [("integration", "integração (de empresas, de sistemas)", "the integration of the two companies"), ("position", "cargo", "your name, position and location"), ("location", "localização, cidade onde a pessoa trabalha", "Location: Curitiba, Brazil"), ("See you on Monday!", "Até segunda!", "See you on Monday!")],
    },
    # ---------------------------------------------------------------- AULA 2
    {
        "n": 2, "entrega": "audio",
        "titulo": "I am, you are: o verbo to be sem decoreba",
        "lead": "Dizer quem você é, onde está e como está, e perguntar só invertendo.",
        "objetivo": "Usar to be para dizer quem é, onde está e como está, em frases afirmativas, negativas e perguntas.",
        "atalho": ("Motor", "O motor zero: com to be, inverter já faz a pergunta. You are here. → Are you here?"),
        "armadilha": "«I have 35 years» no lugar de «I'm 35». Em inglês, a idade se «é».",
        "cena_nar": "Segunda-feira, 10h em Toronto, 12h em Curitiba. A primeira call começa.",
        "cena": [("Sarah", "Good morning, everyone! Is everyone here?"), ("Dan", "I'm here. Hi from Chicago!"), ("Chloe", "I'm here too. It's late in Sydney, but I'm awake!"), ("Sarah", "Great. Bruno, are you there?"), ("Bruno", "Yes, I'm here. Sorry, my camera is off."), ("Sarah", "No problem. Chloe is our youngest designer. She's 29."), ("Bruno", "I have 35."), ("Sarah", "Oh, you're 35? Dan is 38, so you're not the oldest!"), ("Dan", "Thanks, Sarah.")],
        "explicacao": [
            "Em português, a gente tem «ser» e «estar». Em inglês, um verbo só faz os dois papéis: <b>to be</b>. I am, you are, he is, she is, it is, we are, they are. Na fala, quase sempre contraído: I'm, you're, she's, it's, we're.",
            "O motor zero: com to be, você não precisa de nenhuma palavra extra para perguntar, é só inverter. You are there. <b>Are you</b> there? Para negar, basta not: I'm not, it isn't, they aren't.",
            "E o erro do Bruno é o mais comum do brasileiro: «I have 35». Em inglês, idade não se tem, se é: <b>I'm 35</b>. Repare que a Sarah não corrigiu: só repetiu do jeito certo.",
        ],
        "historia": [
            mc("«Sarah ___ in Toronto.»", ["is", "are", "am"], 0, "He, she, it: is."),
            mc("«___ you there, Bruno?»", ["Are", "Is", "Do"], 0, "Com to be, inverter faz a pergunta: Are you…?"),
            fill("«My camera ___ off.»", "is", "My camera = it: is."),
            order("Monte a pergunta da Sarah:", "Is everyone here?", "To be na frente faz a pergunta."),
            ouvir("A Chloe disse:", "I'm here too.", "chloe", ["I'm (forma contraída)", "I am (forma inteira)", "I have"], "Na fala, quase sempre: I'm."),
            ouvir_fill("Ouça e complete: «It's late in Sydney, but I'm ___!»", "It's late in Sydney, but I'm awake!", "chloe", "awake", "Awake: acordado."),
            corr("Corrija: «I have 35 years.»", ["I'm 35", "I am 35", "I'm 35 years old", "I am 35 years old"], "Idade se diz com to be. «Years old» é opcional."),
        ],
        "trabalho": [
            fill("Transforme em pergunta: «You are in the office today.»", ["Are you in the office today?"], "Inverta: Are you…?"),
            mc("Na call, para avisar que a sua câmera está desligada:", ["My camera is off.", "My camera is closed.", "I have the camera off."], 0, "Câmera e microfone: on e off."),
            livre("Complete: «I'm in ___ today. I'm ___ (busy, tired, ready…).»", "I'm in São Paulo today. I'm ready."),
            livre("Complete: «My team is ___ (small, big, new…).»", "My team is small."),
            falar("Diga três frases com I'm sobre você agora: onde está, como está e o que é.", "I'm at home. I'm a bit tired. I'm an engineer."),
        ],
        "missao": ("Are you there?", "Grave 30 segundos como se a call começasse agora e a Sarah perguntasse «Are you there?»."),
        "prof": ("A mensagem no chat da reunião", "Escreva a mensagem que você mandaria no chat da reunião: «Hi everyone, I'm… I'm in… today. My camera is off, sorry!»"),
        "banco": [("Is everyone here?", "Está todo mundo aí?", "Good morning, everyone! Is everyone here?"), ("My camera is off.", "Minha câmera está desligada.", "Sorry, my camera is off."), ("awake", "acordado", "It's late, but I'm awake!"), ("I'm 35.", "Tenho 35 anos.", "Oh, you're 35?")],
    },
    # ---------------------------------------------------------------- AULA 3
    {
        "n": 3, "entrega": "audio_texto",
        "titulo": "Hi, nice to meet you: cumprimentar e apresentar alguém",
        "lead": "Cumprimentar, apresentar um colega e se despedir no tom certo para o trabalho.",
        "objetivo": "Cumprimentar, apresentar um colega e se despedir no tom certo para o trabalho.",
        "atalho": ("Frase-moldura", "«This is…, she's our…» apresenta qualquer pessoa em uma frase."),
        "armadilha": "«Nice to meet you also» (o certo é «too»). «Mrs. Sarah»: título vai com sobrenome; no trabalho em inglês, o primeiro nome é o padrão. «Good night» para começar uma reunião à noite.",
        "cena": [("Sarah", "Bruno, this is Andrea. She's our operations manager in Mexico."), ("Andrea", "Hi Bruno, nice to meet you."), ("Bruno", "Nice to meet you too."), ("Andrea", "Welcome to the team!"), ("Bruno", "Thank you, Mrs. Andrea. Good to be here."), ("Andrea", "Please, just Andrea!"), ("Sarah", "And this is Dan. He's our product lead."), ("Dan", "Hey, Bruno! Great to meet you."), ("Sarah", "OK, everyone, that's all for today. Talk soon!"), ("Bruno", "Thanks, you too. Have a great day!")],
        "explicacao": [
            "Apresentar alguém em inglês cabe em uma frase: <b>This is Andrea, she's our operations manager.</b> Nome, depois quem a pessoa é. Para responder: Nice to meet you. Para devolver: Nice to meet you <b>too</b>, ou só You too.",
            "Na saudação: Hi e Hello servem para quase tudo; Hey é para colegas próximos; Good morning e Good evening abrem uma reunião. Good night é só para ir embora ou dormir.",
            "No trabalho em inglês, sobretudo na América do Norte, as pessoas se chamam pelo primeiro nome, inclusive o chefe. «Mrs. Andrea» não existe: Mrs. vai com o sobrenome, e só em situações formais. Se alguém disser «Call me Sarah», é Sarah e pronto.",
        ],
        "historia": [
            mc("Andrea: «Nice to meet you.» Bruno:", ["Nice to meet you too.", "Nice to meet you also.", "Me too, nice."], 0, "Para devolver: too, no fim da frase."),
            mc("Quem é a Andrea?", ["Gerente de operações no México", "Designer em Sydney", "Gestora em Toronto"], 0, "«She's our operations manager in Mexico.»"),
            fill("«___ is Dan. He's our product lead.»", "This", "This is… apresenta alguém."),
            match("Ligue:", [["Talk soon", "A gente se fala"], ["Have a great day", "Tenha um ótimo dia"], ["See you on Monday", "Até segunda"]]),
            ouvir("A Sarah quis dizer:", "OK, everyone, that's all for today. Talk soon!", "sarah", ["A gente se fala em breve", "Falem mais devagar", "A reunião vai começar"], "Talk soon: despedida curta e simpática."),
            ouvir_fill("Ouça e complete: «Thanks, ___ too. Have a great day!»", "Thanks, you too. Have a great day!", "bruno", "you"),
            corr("Corrija: «Thank you, Mrs. Andrea.»", ["Thank you, Andrea", "Thanks, Andrea"], "No trabalho, primeiro nome, sem título."),
        ],
        "trabalho": [
            livre("Apresente um colega seu em uma frase.", "This is Paula, she's our finance manager."),
            mc("Primeira mensagem para alguém novo no time:", ["Hi Andrea, nice to meet you!", "Good night, Mrs. Andrea.", "Hello, Mrs. Ruiz Andrea."], 0),
            mc("O seu novo chefe diz: «Call me Sarah.» Você responde:", ["OK, Sarah.", "OK, Mrs. Sarah.", "OK, boss Sarah."], 0, "Pediu primeiro nome? É primeiro nome."),
            livre("Complete: «Hi, I'm ___. Nice to meet you!»", "Hi, I'm Carla. Nice to meet you!"),
            falar("Apresente duas pessoas do seu trabalho, uma frase para cada.", "This is Rafael, he's our sales director. This is Lia, she's on my team."),
        ],
        "missao": ("Apresente duas pessoas", "Grave apresentando duas pessoas do seu trabalho, como a Sarah apresentou a Andrea e o Dan."),
        "prof": ("O colega novo no Slack", "Escreva a mensagem de Slack ou Teams apresentando um colega novo ao seu time."),
        "banco": [("This is…, she's our…", "Esta é…, ela é nossa…", "This is Andrea, she's our operations manager."), ("Nice to meet you too.", "Prazer, igualmente.", "Nice to meet you too! Welcome to the team."), ("Good to be here.", "Que bom estar aqui.", "Thank you. Good to be here."), ("Talk soon!", "A gente se fala!", "OK, everyone, talk soon!")],
    },
    # ---------------------------------------------------------------- AULA 4
    {
        "n": 4, "entrega": "audio_texto",
        "titulo": "Where are you from?: países, nacionalidades e cidades",
        "lead": "Dizer de onde você é e onde está baseado, e perguntar o mesmo ao outro.",
        "objetivo": "Dizer de onde é e onde está baseado, e perguntar o mesmo ao outro.",
        "atalho": ("Ponte", "Nacionalidade costuma terminar em -an ou -ian: Brazilian, Mexican, Canadian, Australian, Indian."),
        "armadilha": "«I'm Brazil» (país no lugar da nacionalidade). Nacionalidade com minúscula. Nomes de cidades pronunciados à inglesa: Curitiba é sempre em português.",
        "cena": [("Andrea", "So, Bruno, where are you from?"), ("Bruno", "I'm Brazil. From Curitiba."), ("Andrea", "Oh, you're Brazilian! I love Brazil. I'm Mexican, from Monterrey."), ("Dan", "I'm from Chicago, but my family is Irish."), ("Chloe", "I'm Australian. I'm based in Sydney."), ("Sarah", "And I'm Canadian, from Toronto. We're a very international team!"), ("Bruno", "Five countries in one call!")],
        "explicacao": [
            "Para dizer de onde você é, há dois caminhos: <b>I'm from Brazil</b>, com o país, ou <b>I'm Brazilian</b>, com a nacionalidade. O erro do Bruno é misturar os dois: «I'm Brazil». A Andrea reformulou sem corrigir: you're Brazilian.",
            "Muitas nacionalidades terminam em -an ou -ian: Brazilian, Mexican, Canadian, Australian, Indian, Italian. Outras em -ish (British, Irish) ou -ese (Chinese, Japanese). E, diferente do português, nacionalidade e idioma vão com letra maiúscula.",
            "No trabalho, aparece muito <b>I'm based in…</b>: é onde você trabalha hoje. E os nomes de cidades ficam no idioma original: Curitiba se fala em português, mesmo no meio de uma frase em inglês.",
        ],
        "historia": [
            mc("De onde é a Andrea?", ["Monterrey, México", "Chicago, Estados Unidos", "Toronto, Canadá"], 0),
            fill("Chloe: «I'm ___.» (Austrália)", "Australian", "Austrália → Australian, com maiúscula."),
            mc("«Dan is from Chicago, but his family is ___.»", ["Irish", "Ireland", "Irelandish"], 0, "Ireland → Irish."),
            order("Monte a pergunta:", "Where are you from?"),
            ouvir("Onde a Chloe trabalha?", "I'm Australian. I'm based in Sydney.", "chloe", ["Em Sydney", "Em Toronto", "Em Chicago"], "Based in: onde a pessoa trabalha hoje."),
            ouvir_fill("Ouça e complete: «We're a very ___ team!»", "We're a very international team!", "sarah", "international"),
            corr("Corrija: «I'm Brazil, from Curitiba.»", ["I'm Brazilian, from Curitiba", "I'm from Brazil, from Curitiba", "I'm from Curitiba, Brazil"], "País ou nacionalidade: I'm from Brazil ou I'm Brazilian."),
        ],
        "trabalho": [
            livre("Diga a sua origem das duas formas.", "I'm from Brazil. I'm Brazilian."),
            livre("Escreva a nacionalidade de três pessoas com quem você trabalha ou quer trabalhar.", "American, Argentinian, German."),
            mc("No trabalho, «Where are you based?» quer saber:", ["Onde você trabalha hoje", "Onde você nasceu", "Qual é a sua base de clientes"], 0),
            livre("Complete: «I'm from ___, but I'm based in ___.»", "I'm from Recife, but I'm based in São Paulo."),
            falar("Responda «Where are you from?» e devolva a pergunta.", "I'm from Belo Horizonte. And you? Where are you based?"),
        ],
        "missao": ("De onde eu sou", "Grave 20 segundos: de onde você é, onde está baseado e uma pergunta de volta."),
        "prof": ("A linha do seu perfil", "Escreva a linha de localização do seu perfil profissional em inglês: «Based in…, Brazil»."),
        "banco": [("Where are you from?", "De onde você é?", "So, Bruno, where are you from?"), ("I'm based in…", "Trabalho em… / Estou baseado em…", "I'm based in Sydney."), ("Brazilian", "brasileiro(a)", "Oh, you're Brazilian!"), ("international team", "equipe internacional", "We're a very international team!")],
    },
    # ---------------------------------------------------------------- AULA 5
    {
        "n": 5, "entrega": "audio_texto", "destaque": True,
        "titulo": "What do you do?: cargo, área e empresa",
        "lead": "Dizer o seu cargo, a empresa e a principal responsabilidade em três frases.",
        "objetivo": "Dizer o próprio cargo, a empresa e a principal responsabilidade em três frases.",
        "atalho": ("Frase-moldura", "«I work as a… at…, and I'm responsible for…»"),
        "armadilha": "«I am engineer» sem o artigo: profissão leva a ou an.",
        "cena": [("Sarah", "So, Bruno, what do you do at AgroRota?"), ("Bruno", "I'm project coordinator. I… work with the routes."), ("Sarah", "Oh, you're a project coordinator. Great. And what are you responsible for?"), ("Bruno", "I'm responsible for the routes in Paraná and Santa Catarina."), ("Dan", "Nice. I work as a product lead, here in Chicago. I'm in charge of the mobile app."), ("Chloe", "And I'm a product designer. I work with Dan, from Sydney.")],
        "explicacao": [
            "<b>What do you do?</b> não pergunta o que você está fazendo agora: pergunta qual é o seu trabalho. É, junto com o nome, a pergunta mais frequente de qualquer primeiro contato profissional.",
            "Profissão leva artigo: I'm <b>a</b> project coordinator. I'm <b>an</b> engineer. Usamos an antes de som de vogal: an analyst, an HR manager, porque o H ali soa «eitch».",
            "A moldura resolve a resposta inteira: <b>I work as a… at…, and I'm responsible for…</b> At para a empresa, in para a área, as para o cargo. Se não souber o cargo em inglês, descreva: I work in logistics. I'm responsible for the routes.",
        ],
        "historia": [
            mc("O que o Bruno faz?", ["É coordenador de projetos", "É gerente de produto", "É designer"], 0),
            mc("«Bruno is ___ project coordinator.»", ["a", "an", "—"], 0, "Profissão leva artigo; project começa com som de consoante: a."),
            fill("«I'm responsible ___ the routes.»", "for", "Responsible for."),
            match("Ligue:", [["work at", "empresa"], ["work in", "área"], ["work as", "cargo"]]),
            ouvir("Pelo que o Dan responde?", "I'm in charge of the mobile app.", "dan", ["Pelo aplicativo", "Pelas rotas", "Pela equipe de Chicago"], "In charge of: estar à frente de."),
            ouvir_fill("Ouça e complete: «I'm a product ___.»", "And I'm a product designer. I work with Dan, from Sydney.", "chloe", "designer"),
            corr("Corrija: «I'm project coordinator.»", ["I'm a project coordinator", "I am a project coordinator"], "Profissão leva a ou an."),
        ],
        "trabalho": [
            livre("Complete: «I work as ___ at ___.»", "I work as a sales manager at Grupo Vale."),
            livre("Complete: «I'm responsible for ___.»", "I'm responsible for the key accounts."),
            mc("«She's ___ HR manager.»", ["an", "a", "—"], 0, "O H soa «eitch», som de vogal: an HR manager."),
            livre("Não sabe o cargo em inglês? Descreva a área e a responsabilidade.", "I work in logistics. I'm responsible for the deliveries in the South."),
            falar("Diga três frases: cargo, empresa e responsabilidade.", "I'm a legal analyst. I work at [empresa]. I'm responsible for the contracts."),
        ],
        "missao": ("Tell me about yourself em 30 segundos", "Missão de destaque do módulo. Grave «Tell me about yourself» em 30 segundos: nome, de onde é, cargo, empresa, responsabilidade e uma informação pessoal curta. Ela volta no Checkpoint e no Desafio da Base."),
        "prof": ("O «About» do seu perfil", "Escreva a versão em três linhas para o «About» do seu perfil profissional em inglês."),
        "banco": [("What do you do?", "O que você faz? (qual é o seu trabalho)", "So, Bruno, what do you do at AgroRota?"), ("I work as a…", "Trabalho como…", "I work as a product lead."), ("I'm responsible for…", "Sou responsável por…", "I'm responsible for the routes."), ("I'm in charge of…", "Cuido de… / Estou à frente de…", "I'm in charge of the mobile app.")],
    },
    # ---------------------------------------------------------------- AULA 6
    {
        "n": 6, "entrega": "texto",
        "titulo": "What, where, who, how: perguntas para continuar a conversa",
        "lead": "Perguntas curtas com what, where, who, when e how para manter a conversa.",
        "objetivo": "Fazer perguntas com what, where, who, when e how para manter uma conversa curta.",
        "atalho": ("Coringa", "How + uma palavra = uma pergunta nova: how long, how old, how far. E «How's…?» puxa qualquer conversa."),
        "armadilha": "«Where you are now?»: a ordem da pergunta copiada do português.",
        "cena_nar": "A call acabou, mas o Dan continua na sala para conversar com o Bruno.",
        "cena": [("Dan", "So, Bruno, how's the weather in Curitiba?"), ("Bruno", "It's cold today. And how's Chicago?"), ("Dan", "Freezing! Who is on your team?"), ("Bruno", "Four analysts and me. What time is it there?"), ("Dan", "It's nine a.m. How long is the meeting on Monday?"), ("Bruno", "One hour, I think. Where you are now?"), ("Dan", "Where am I? At home, in my kitchen! Coffee time.")],
        "explicacao": [
            "Perguntar é a forma mais barata de manter uma conversa: o outro fala, você ouve. As palavras de pergunta são poucas: what, o quê; where, onde; who, quem; when, quando; how, como; why, por quê.",
            "Com to be, a ordem é sempre a mesma: palavra de pergunta, depois to be, depois a pessoa. <b>Where are you?</b> Who is on your team? «Where you are?» é a ordem do português. O Dan só repetiu: Where am I?",
            "O atalho é o how. Sozinho, pergunta «como»: How's the weather? How's your week? Com uma palavra a mais, vira outra pergunta: how long, quanto tempo; how old, que idade; how far, que distância.",
        ],
        "historia": [
            match("Ligue:", [["what", "o quê"], ["where", "onde"], ["who", "quem"], ["when", "quando"]]),
            mc("«___ is on your team?»", ["Who", "Where", "When"], 0, "Pessoa: who."),
            fill("«How ___ is the meeting?»", "long", "How long: quanto tempo."),
            order("Monte a pergunta:", "Where are you now?"),
            ouvir("O que o Dan quer saber?", "What time is it there?", "dan", ["Que horas são em Curitiba", "Quanto tempo dura a reunião", "Onde o Bruno está"], "What time is it there? Que horas são aí?"),
            ouvir_fill("Ouça e complete: «How's the ___ in Curitiba?»", "So, Bruno, how's the weather in Curitiba?", "dan", "weather"),
            corr("Corrija: «Where you are now?»", ["Where are you now?"], "Palavra de pergunta + to be + pessoa."),
        ],
        "trabalho": [
            fill("Faça a pergunta para esta resposta: «The meeting is at 10.»", ["When is the meeting?", "What time is the meeting?"], "When ou What time."),
            mc("Para puxar conversa antes de uma reunião:", ["How's your week?", "How old are you?", "Why are you here?"], 0, "How's… abre conversa sem invadir."),
            livre("Escreva três perguntas para um colega estrangeiro novo, com how, where e who.", "How's your first week? Where are you based? Who is your manager?"),
            livre("Complete: «How long is your ___?» (lunch break, commute, weekly meeting)", "How long is your weekly meeting? It's 30 minutes."),
            falar("Faça três perguntas que você faria numa primeira call.", "Where are you based? What's your role? How's the weather there?"),
        ],
        "missao": ("Cinco perguntas", "Escreva cinco perguntas para o próximo contato estrangeiro que você tiver, ou para o grupo da comunidade, e use uma delas."),
        "prof": ("As três perguntas de abertura", "Monte a sua lista de três perguntas para abrir reuniões e deixe salva no celular."),
        "banco": [("How's the weather?", "Como está o tempo?", "How's the weather in Curitiba?"), ("Who is on your team?", "Quem está no seu time?", "Who is on your team?"), ("What time is it there?", "Que horas são aí?", "What time is it there?"), ("freezing", "congelando, muito frio", "Freezing! It's minus ten.")],
    },
    # ---------------------------------------------------------------- AULA 7
    {
        "n": 7, "entrega": "audio",
        "titulo": "A, B, C: soletrar nome e e-mail",
        "lead": "Soletrar o seu nome e o da empresa sem trocar as letras que o brasileiro troca.",
        "objetivo": "Soletrar o próprio nome e o nome da empresa sem confundir as letras que o brasileiro troca.",
        "atalho": ("Salva-vidas", "Soletrar com palavras: A as in Alpha, E as in Echo. Ninguém confunde."),
        "armadilha": "E e I trocados: o E inglês soa «i» e o I soa «ai». Também G («dji») e J («djei»).",
        "cena": [("Sarah", "Bruno, I'm sending the invite for Monday. Can you spell your last name?"), ("Bruno", "Sure. It's Almeida: A, L, M, I, D, A."), ("Sarah", "A, L, M, I… D, A? Almida?"), ("Bruno", "No, sorry. A, L, M… E… I, D, A. E as in Echo."), ("Sarah", "Oh, E as in Echo! Got it. A-L-M-E-I-D-A. Thanks!")],
        "explicacao": [
            "O alfabeto inglês tem as mesmas letras do nosso, com nomes diferentes. Três trocam de lugar com o português: o <b>E</b> inglês soa «i», o <b>I</b> soa «ai», e o <b>A</b> soa «ei».",
            "Por grupos de som: A, H, J e K soam com «ei». B, C, D, E, G, P, T e V soam com «i». F, L, M, N, S e X soam com «é». I e Y soam com «ai». Q, U e W soam com «iu». O R soa «ar» e o O soa «ou».",
            "O atalho é o salva-vidas dos pilotos e das centrais de atendimento: soletrar com palavras. <b>A as in Alpha, B as in Bravo, E as in Echo.</b> E, para pedir que o outro soletre: Can you spell that?",
        ],
        "historia": [
            ouvir("Que letra o Bruno disse?", "E.", "bruno", ["E", "I", "A"], "O E inglês soa «i»."),
            mc("Qual letra soa «ei»?", ["A", "E", "I"], 0, "A, H, J e K soam com «ei»."),
            mc("A letra I soa como:", ["ai", "i", "ei"], 0, "I e Y soam com «ai»."),
            match("Ligue cada letra ao som:", [["G", "dji"], ["J", "djei"]], "O G é do grupo do «i»; o J, do grupo do «ei»."),
            ouvir_fill("Ouça a Sarah soletrar o sobrenome e escreva.", "A, L, M, E, I, D, A.", "sarah", "Almeida"),
            fill("«E as in ___.»", "Echo", "O alfabeto dos pilotos: Alpha, Bravo, Charlie, Delta, Echo…"),
            corr("O Bruno soletra «Almeida» assim: «A, L, M, I, D, A». Escreva como deveria ser.", ["A, L, M, E, I, D, A", "A L M E I D A", "ALMEIDA"], "Faltou o E: A, L, M, E, I, D, A."),
        ],
        "trabalho": [
            mc("Para pedir que alguém soletre:", ["Can you spell that?", "Can you write me?", "Letter by letter, please!"], 0),
            livre("Soletre o seu sobrenome com palavras.", "S as in Sierra, O as in Oscar, U as in Uniform, Z as in Zulu, A as in Alpha."),
            livre("Complete: «My last name is ___.» (escreva como vai soletrar)", "My last name is Souza. S-O-U-Z-A."),
            livre("Soletre o nome da sua empresa.", "Confira cada letra com os grupos de som da ficha."),
            falar("Soletre em voz alta o seu nome e sobrenome.", "Compare com os grupos de som da ficha: E soa «i», I soa «ai», A soa «ei»."),
        ],
        "missao": ("Soletre", "Grave soletrando o seu nome completo e o nome da sua empresa."),
        "prof": ("O sobrenome no celular", "Salve no celular o seu sobrenome soletrado com palavras, para usar em ligações e reservas."),
        "banco": [("Can you spell that?", "Pode soletrar?", "Can you spell your last name?"), ("last name / first name", "sobrenome / nome", "Can you spell your last name?"), ("Got it.", "Entendi.", "Oh, E as in Echo! Got it."), ("invite", "convite (de reunião)", "I'm sending the invite for Monday.")],
    },
    # ---------------------------------------------------------------- AULA 8
    {
        "n": 8, "entrega": "audio",
        "titulo": "Numbers: telefone, @, dot e números até 100",
        "lead": "Ditar e entender e-mails, telefones e anos, e conferir repetindo.",
        "objetivo": "Ditar e entender e-mails, telefones e anos, e conferir repetindo.",
        "atalho": ("Escuta", "No telefone, zero vira «oh». @ é «at», ponto é «dot», hífen é «dash» e _ é «underscore»."),
        "armadilha": "«Arroba» e «ponto» traduzidos ao pé da letra. «Forty» escrito «fourty».",
        "cena": [("Sarah", "And your email and phone number, please?"), ("Bruno", "My email is bruno dot almeida at agrorota dot com dot b-r."), ("Sarah", "Perfect. And your phone?"), ("Bruno", "Plus five five, four one, nine nine eight oh seven, six five four three."), ("Sarah", "So that's plus five five, four one, nine nine eight oh seven, six five four three?"), ("Bruno", "Yes, that's right."), ("Sarah", "Great. And when did AgroRota start?"), ("Bruno", "In two thousand nineteen. Twenty nineteen.")],
        "explicacao": [
            "E-mail em inglês tem vocabulário próprio: @ é <b>at</b>, o ponto é <b>dot</b>, o hífen é <b>dash</b> e o traço baixo é <b>underscore</b>. Ponto com ponto br se diz dot com dot b-r.",
            "Telefone se dita dígito por dígito, em grupos, com uma pausa entre eles. O zero, no meio de um número de telefone, costuma virar <b>«oh»</b>, como a letra. Anos se dizem em pares: twenty nineteen, twenty twenty-six. Two thousand nineteen também está certo.",
            "O atalho de escuta é esperar esses sons: oh, at, dot. E o salva-vidas é conferir repetindo: <b>So that's…?</b> Em inglês de trabalho, repetir um número para confirmar não é desconfiança: é profissionalismo.",
        ],
        "historia": [
            ouvir("O e-mail do Bruno é:", "My email is bruno dot almeida at agrorota dot com dot b-r.", "bruno", ["bruno.almeida@agrorota.com.br", "brunoalmeida@agrorota.com.br", "bruno.almeida@agro-rota.com.br"], "Dot é ponto, at é @."),
            ouvir("No telefone, o «oh» é:", "nine nine eight oh seven", "bruno", ["zero", "a letra O", "um número que ele esqueceu"], "No telefone, zero costuma virar «oh»."),
            fill("Complete com as palavras faladas: «bruno ___ almeida ___ agrorota ___ com»", ["dot at dot", "dot, at, dot"], "dot · at · dot."),
            match("Ligue cada símbolo ao nome:", [["@", "at"], [".", "dot"], ["-", "dash"], ["_", "underscore"]]),
            mc("40 se escreve:", ["forty", "fourty", "fourteen"], 0, "Four tem U; forty não tem. E fourteen é 14."),
            mc("Para conferir um número, a Sarah disse:", ["So that's…?", "Repeat the number.", "Is correct?"], 0),
            corr("Corrija: «My email is bruno point almeida arroba agrorota dot com.»", ["My email is bruno dot almeida at agrorota dot com"], "Ponto é dot; @ é at."),
        ],
        "trabalho": [
            livre("Escreva o seu e-mail de trabalho por extenso, como vai falar.", "carla underscore lima at empresa dot com dot b-r."),
            livre("Escreva o seu telefone por extenso, em grupos.", "plus five five, one one, nine…"),
            mc("Para conferir um número que você ouviu:", ["So that's four one, nine nine…?", "What? Again!", "Number, please."], 0, "So that's…? e repita o que ouviu."),
            livre("Escreva por extenso o ano em que você começou na sua empresa.", "twenty twenty-one."),
            falar("Diga em voz alta o seu e-mail e o seu telefone.", "Confira at, dot e oh."),
        ],
        "missao": ("Meus contatos em inglês", "Grave o seu e-mail, o seu telefone e o ano em que entrou na sua empresa."),
        "prof": ("A mensagem de voz", "Grave uma mensagem de voz como se deixasse o seu contato para um cliente estrangeiro."),
        "banco": [("at · dot · dash · underscore", "@ · . · - · _", "bruno dot almeida at agrorota dot com"), ("oh", "zero, nos números de telefone", "nine nine eight oh seven"), ("So that's…?", "Então é…? (para conferir)", "So that's plus five five, four one?"), ("That's right.", "Isso mesmo.", "Yes, that's right.")],
    },
    # ---------------------------------------------------------------- AULA 9
    {
        "n": 9, "entrega": "feito",
        "titulo": "How are you?: respostas além de «fine»",
        "lead": "Responder e devolver cumprimentos no tom do trabalho, sem soar decorado nem desabafar.",
        "objetivo": "Responder e devolver cumprimentos no tom do trabalho, sem soar decorado nem desabafar.",
        "atalho": ("Frase-moldura", "«Good, thanks. And you?»: cumprimento, não pergunta de verdade."),
        "armadilha": "Responder «How are you?» como pergunta real, com problemas. E o «I'm fine, thank you, and you?» de livro, que soa ensaiado.",
        "cena_nar": "Terça de manhã. Segundo stand-up da semana.",
        "cena": [("Sarah", "Morning, Bruno! How are you?"), ("Bruno", "I'm tired. The project is a mess, and my daughter is sick, and…"), ("Sarah", "Oh, busy week? Same here. Pretty good, but busy!"), ("Dan", "Hey, guys, how's it going?"), ("Sarah", "Not bad! You?"), ("Dan", "Can't complain."), ("Chloe", "Hi, everyone! How are you going?"), ("Bruno", "Good, thanks. A bit busy. And you?")],
        "explicacao": [
            "<b>How are you?</b> no trabalho é cumprimento, não pergunta de verdade. A resposta esperada é curta e devolve a pergunta. Contar o problema do projeto não é errado, mas, no corredor ou no começo da call, pega o outro de surpresa.",
            "O termômetro de respostas: great, pretty good, good, not bad, can't complain, busy but good. Escolha uma e devolva: And you? You? O «I'm fine, thank you, and you?» está certo, mas soa ensaiado.",
            "Variações: How's it going? How are things? No Reino Unido, Alright? Na Austrália, How are you going?, que não pergunta para onde você vai. Uma resposta serve para todas: <b>Good, thanks. And you?</b>",
        ],
        "historia": [
            mc("Dan: «How's it going?» A melhor resposta:", ["Pretty good, thanks. You?", "It's going to the office.", "I'm fine, thank you, and you, Mr. Dan?"], 0),
            match("Ligue:", [["great", "ótimo"], ["not bad", "nada mal"], ["busy, but good", "corrido, mas bem"]]),
            ouvir("O Dan está:", "Can't complain.", "dan", ["Bem", "Reclamando", "Doente"], "Can't complain: não posso reclamar, está tudo bem."),
            ouvir_fill("Ouça e complete: «Pretty good, but ___!»", "Oh, busy week? Same here. Pretty good, but busy!", "sarah", "busy"),
            fill("«Not bad! ___?»", ["You", "And you"], "Devolva a pergunta."),
            mc("A Chloe, australiana, diz: «How are you going?» Ela pergunta:", ["Como você está", "Para onde você vai", "Como você vai para o trabalho"], 0, "Na Austrália, How are you going? = How are you?"),
            corr("O chefe pergunta «How are you?» no corredor. Reescreva a resposta do Bruno no tom certo: «I'm tired, the project is a mess…»", ["Good, thanks. A bit busy. And you?", "Good, thanks. And you?", "Busy, but good. And you?", "Pretty good, thanks. And you?"], "Resposta curta e devolver a pergunta."),
        ],
        "trabalho": [
            mc("O seu chefe pergunta «How are you?» no corredor:", ["Good, thanks. And you?", "I'm stressed, my project is late…", "Why?"], 0),
            livre("Escreva três respostas suas para dias diferentes: bom, cansado e corrido.", "Great, thanks! · Not bad, a bit tired. · Busy, but good."),
            fill("Em inglês: «Estou bem, mas corrido.»", ["Good, but busy", "I'm good, but busy", "Busy, but good"]),
            livre("Complete: «How's ___ going?»", "How's the project going? How's your week going?"),
            falar("Responda em voz alta a três cumprimentos: How are you? · How's it going? · How are things?", "Good, thanks. And you? · Pretty good. You? · Not bad, a bit busy. And you?"),
        ],
        "missao": ("How's your week going?", "Use «How's your week going?» de verdade com alguém: um colega, um contato estrangeiro ou o grupo da comunidade."),
        "prof": ("A abertura da próxima reunião", "Abra a próxima reunião ou o próximo e-mail em inglês com um cumprimento e uma pergunta."),
        "banco": [("How's it going?", "Como vai?", "Hey, guys, how's it going?"), ("Pretty good.", "Bem.", "Pretty good, but busy!"), ("Can't complain.", "Não posso reclamar.", "Can't complain."), ("How are you going?", "Como você está? (Austrália)", "Hi, everyone! How are you going?")],
    },
    # ---------------------------------------------------------------- AULA 10
    {
        "n": 10, "entrega": "audio_texto",
        "titulo": "Sorry, could you repeat that?: frases para não travar",
        "lead": "Quatro salva-vidas para pedir repetição, significado, soletração e tempo, sem se desculpar pelo seu inglês.",
        "objetivo": "Usar quatro salva-vidas para pedir repetição, significado, soletração e tempo, sem pedir desculpas pelo próprio inglês.",
        "atalho": ("Salva-vidas", "«Sorry, could you say that again?» e «What do you mean by…?»"),
        "armadilha": "«Repeat, please!» ou «What?», que soam bruscos. E se desculpar o tempo todo pelo inglês.",
        "cena": [("Dan", "OK, so basically we sync the data every hour and push the updates to the dashboard. Cool?"), ("Bruno", "Repeat, please."), ("Dan", "Sure, sorry, I'm fast! We sync the data every hour."), ("Bruno", "Sorry, what do you mean by «sync»?"), ("Dan", "Synchronize. We update the data in the two systems."), ("Bruno", "Got it. And how do you spell «dashboard»?"), ("Dan", "D-A-S-H-B-O-A-R-D."), ("Bruno", "Thanks. Sorry, my English is not perfect."), ("Sarah", "Your English is great, Bruno. We're all learning here."), ("Bruno", "Thanks, Sarah. Sorry, could you say that again, a bit slower?")],
        "explicacao": [
            "Não entender faz parte de qualquer conversa em outra língua, inclusive entre nativos. O que separa quem trava de quem segue é ter as frases certas para pedir ajuda. Em equipes globais, conferir o que foi dito é visto como cuidado, não como fraqueza.",
            "Os quatro salva-vidas. Repetir: <b>Sorry, could you say that again?</b> ou Sorry, I didn't catch that. Mais devagar: a bit slower. Significado: <b>What do you mean by…?</b> Escrever: How do you spell that? Ganhar tempo: Just a second, let me think.",
            "Dois cuidados: «Repeat, please!» e «What?» são diretos demais e podem soar como ordem. E não se desculpe a cada frase pelo seu inglês: todo mundo ali está aprendendo alguma coisa.",
        ],
        "historia": [
            mc("O Dan fala rápido. A forma mais natural de pedir:", ["Sorry, could you say that again, a bit slower?", "Repeat, please!", "What?"], 0),
            fill("«What do you ___ by sync?»", "mean", "What do you mean by…?"),
            mc("«How do you ___ dashboard?»", ["spell", "write", "letter"], 0, "Soletrar: spell."),
            ouvir("«Sync» quer dizer:", "Synchronize. We update the data in the two systems.", "dan", ["sincronizar", "apagar", "enviar"]),
            ouvir_fill("Ouça e complete: «Your English is great, Bruno. We're all ___ here.»", "Your English is great, Bruno. We're all learning here.", "sarah", "learning"),
            match("Ligue a situação ao salva-vidas:", [["Não ouviu", "Sorry, I didn't catch that."], ["Não conhece a palavra", "What do you mean by…?"], ["Precisa escrever", "How do you spell that?"]]),
            corr("Reescreva de forma educada: «Repeat, please!»", ["Sorry, could you repeat that?", "Sorry, could you say that again?", "Could you repeat that, please?", "Sorry, I didn't catch that"], "Sorry + could you… soa como pedido, não como ordem."),
        ],
        "trabalho": [
            mc("Numa call, você não entendeu a data:", ["Sorry, could you repeat the date?", "Date? Again!", "I don't understand nothing."], 0),
            fill("Em inglês: «Não entendi.» (forma educada, com «catch»)", ["Sorry, I didn't catch that", "I didn't catch that"]),
            fill("«Just a ___, let me check.»", "second", "Just a second: só um segundo."),
            livre("Escreva o salva-vidas que você mais vai usar no seu trabalho.", "Sorry, could you say that again, a bit slower?"),
            falar("Diga em voz alta os quatro salva-vidas.", "Sorry, could you say that again? · What do you mean by…? · How do you spell that? · Just a second."),
        ],
        "missao": ("Os quatro salva-vidas", "Escreva os quatro salva-vidas num papel ou no fundo de tela do celular e use um deles numa conversa ou num vídeo em inglês. Conte aqui como foi, por texto ou áudio."),
        "prof": ("Ao lado do monitor", "Deixe os quatro salva-vidas ao lado do monitor antes da sua próxima reunião em inglês."),
        "banco": [("Sorry, could you say that again?", "Desculpa, pode repetir?", "Sorry, could you say that again, a bit slower?"), ("What do you mean by…?", "O que você quer dizer com…?", "What do you mean by sync?"), ("Sorry, I didn't catch that.", "Desculpa, não peguei.", "Sorry, I didn't catch that."), ("Just a second.", "Só um segundo.", "Just a second, let me think.")],
    },
]


def pronuncia():
    secoes = [{"titulo": "Ouça e escolha", "sub": "A palavra termina na consoante, sem soltar vogal depois.", "itens": [
        mc("Ouça. Qual frase está sem a vogal extra?", ["a primeira", "a segunda"], 0, "I work at AgroRota: o work termina no K.", audio="I work at AgroRota. ... I worky at AgroRota.", voz="sarah", embaralhar=False),
        mc("Ouça. Qual está sem o «i» no fim?", ["a segunda", "a primeira"], 0, "Slack termina no K, sem «i».", audio="Slacky. ... Slack.", voz="sarah", embaralhar=False),
        mc("Ouça. Qual está sem o «i»?", ["a primeira", "a segunda"], 0, "LinkedIn termina no N.", audio="LinkedIn. ... Linkedini.", voz="sarah", embaralhar=False),
        mc("Por que o brasileiro acrescenta um «i»?", ["O português quase não termina palavras em k, p, b, g, t e d, e a boca completa com uma vogal", "Porque o inglês tem um «i» escondido no fim", "Porque é mais educado"], 0, "Uma sílaba a mais muda o ritmo e, às vezes, a palavra."),
        mc("Quantas sílabas tem «check»?", ["uma", "duas", "três"], 0, "Check: uma sílaba. «Tchéqui» tem duas."),
        mc("Ouça. A palavra é:", ["stop", "stopping"], 0, "Stop termina no P, com a boca fechada.", audio="stop", voz="sarah", embaralhar=False),
        multi("Marque as palavras que terminam em consoante (sem vogal no fim):", ["work", "desk", "laptop", "Google"], [0, 1, 2], "Google termina com o som do L (a letra E é muda), também sem «i»: «Gúgou», nunca «Gúgli»."),
        mc("Ouça. Qual frase você ouviu?", ["Can you check the link?", "Can you checky the linky?"], 0, "Check e link terminam no K.", audio="Can you check the link?", voz="sarah", embaralhar=False),
    ]}]
    url, total = pagina_exercicios("m1/pronuncia-exercicios.html", "Módulo 1 · Pronúncia em Foco", "Consoante final sem o «i»",
        "Oito exercícios de escuta. Depois, faça a produção do vídeo: work · check · Slack · stop · job · desk · chat · laptop · Facebook · Google, e as frases «I work at AgroRota.», «My last name is Almeida.», «Can you check the link?».", secoes, R)
    return {"titulo": "Pronúncia em Foco · Consoante final sem o «i»", "itens": [
        video("Vídeo · Consoante final sem o «i» brasileiro"),
        {"tipo": "html", "titulo": f"Exercícios de escuta ({total})", "url": url, "exercicios": total},
        missao("Missão · Regrave a sua apresentação", "Regrave a apresentação de 30 segundos da Aula 5 conferindo cada final de palavra: work, check, desk, job, sem o «i». O monitor comenta em áudio.", None, "audio"),
    ]}


def ouvido():
    lenta = "I am here. You are on mute. What is your name? It is late. We are a team. That is right."
    natural = "I'm here. You're on mute. What's your name? It's late. We're a team. That's right."
    escutas = "".join(f'<span class="banco"><button type="button" data-src="{M.audio(t, v)}">{r} <i>▶</i></button></span> ' for r, t, v in [
        ("1 · Lenta", lenta, "sarah"), ("2 · Natural", natural, "dan"), ("3 · Outra voz", natural, "chloe")])
    secoes = [{"titulo": "Contar e completar", "sub": "Ouça cada áudio quantas vezes quiser.", "itens": [
        mc("Quantas palavras há em «What's your name?»", ["4", "3", "2"], 0, "What's = what is: what · is · your · name.", audio="What's your name?", voz="dan", embaralhar=False),
        mc("Quantas palavras há em «It's late»?", ["3", "2", "1"], 0, "It's = it is: it · is · late.", audio="It's late.", voz="dan", embaralhar=False),
        mc("Quantas palavras há em «We're a team»?", ["4", "3", "2"], 0, "We're = we are: we · are · a · team.", audio="We're a team.", voz="dan", embaralhar=False),
        mc("Quantas palavras há em «That's right»?", ["3", "2", "4"], 0, "That's = that is.", audio="That's right.", voz="dan", embaralhar=False),
        fill("Ouça e complete: «___ on mute.»", ["You're", "You are"], "You're = you are.", audio="You're on mute.", voz="sarah"),
        fill("Ouça e complete: «___ late.»", ["It's", "It is"], audio="It's late.", voz="chloe"),
        fill("Ouça e complete: «___ right.»", ["That's", "That is"], audio="That's right.", voz="sarah"),
    ]}, {"titulo": "Escolher o que ouviu", "sub": "Sons parecidos, palavras diferentes.", "itens": [
        mc("Ouça. Você ouviu:", ["We're", "Where"], 0, "We're a team.", audio="We're a team.", voz="dan", embaralhar=False),
        mc("Ouça. Você ouviu:", ["Your", "You're"], 0, "Your camera is off: your, de você.", audio="Your camera is off.", voz="dan", embaralhar=False),
        fill("Ouça a Chloe e escreva a frase.", ["It's late in Sydney, but I'm awake!", "It's late in Sydney but I'm awake"], "Duas contrações: It's e I'm.", audio="It's late in Sydney, but I'm awake!", voz="chloe"),
    ]}]
    url, total = pagina_exercicios("m1/ouvido-treinado.html", "Módulo 1 · Ouvido Treinado", "Contrações: o to be que vem colado",
        "Antes dos exercícios, ouça as três escutas das frases da call: " + escutas
        + "<br><small>Na fala, to be quase sempre vem colado: I'm, you're, it's, what's. Espere o som curto, não a palavra inteira.</small>", secoes, R)
    return {"titulo": "Ouvido Treinado · Contrações", "itens": [
        video("Vídeo · Contrações: o to be que vem colado"),
        {"tipo": "html", "titulo": f"Exercícios de escuta ({total})", "url": url, "exercicios": total},
        missao("Missão · Contrações de verdade", "Ouça 1 minuto de apresentações reais em vídeo (painel, evento, entrevista) e anote três contrações que ouviu. Marque como feito.", None, "feito"),
    ]}


def aprender():
    url = pagina_livre("m1/aprender-a-aprender.html", "Módulo 1 · Aprender a Aprender", "Rotina mínima e recomeçar sem vergonha",
        "Quem já desistiu do inglês antes raramente teve falta de capacidade. Teve falta de rotina.",
        '<div class="grid2"><div class="card"><p class="k">Sessão mínima</p><h3>10 minutos contam</h3><p style="margin:0">Nos dias difíceis, 10 minutos contam. Melhor 10 minutos todo dia do que 2 horas uma vez por mês.</p></div>'
        + '<div class="card"><p class="k">Errar é dado</p><h3>Anote o erro</h3><p style="margin:0">Cada erro anotado vira item da sua red list pessoal, a lista dos erros que você não quer mais cometer.</p></div></div>'
        + '<div class="card dark"><p class="k">Plano «quando… então…»</p><h3>Diga quando e onde</h3><p style="margin:0">«Quando eu sentar para o café, então eu faço uma aula.» Planos que dizem quando e onde aumentam muito a chance de a ação acontecer (Gollwitzer, 1999).</p></div>'
        + '<div class="missao"><p class="k">Missão · marque como feito</p><h3>Três planos para a sua semana</h3><p style="margin:0">Escreva três planos «quando…, então…» para a sua semana e coloque no Plano da plataforma.</p></div>'
        + '<p class="nota">Gollwitzer, P. M. (1999). Implementation intentions: strong effects of simple plans. American Psychologist, 54(7), 493–503.</p>', R)
    return {"titulo": "Aprender a Aprender · Rotina mínima", "itens": [
        video("Vídeo · Rotina mínima e recomeçar sem vergonha"),
        {"tipo": "html", "titulo": "Rotina mínima, na prática", "url": url},
        missao("Missão · Três planos «quando… então…»", "Escreva três planos «quando…, então…» para a sua semana e coloque no Plano da plataforma. Marque como feito.", None, "feito"),
    ]}


def imersao():
    url = pagina_livre("m1/imersao.html", "Módulo 1 · Imersão Cultural", "O inglês no mundo",
        "Quem fala inglês como segunda língua é muito mais numeroso do que os nativos (Crystal, 2003). O seu colega de reunião pode vir de qualquer lugar.",
        tabela(["Círculo", "Onde", "Exemplos"], [
            ["Interno", "O inglês é língua materna", "Estados Unidos, Reino Unido, Canadá, Austrália, Irlanda, Nova Zelândia"],
            ["Externo", "O inglês é língua oficial ou de uso público", "Índia, Nigéria, Singapura, África do Sul, Filipinas"],
            ["Em expansão", "O inglês é a língua de contato", "Brasil, México, Alemanha, China, Japão e o resto do mundo"],
        ])
        + '<div class="card"><p class="k">Os sotaques da Northline no mapa</p><p style="margin:0">Sarah (Canadá) e Dan (Estados Unidos), no círculo interno. Priya (Índia) e Emeka (Nigéria), no externo. Andrea (México), Hannah (Alemanha) e o Bruno (Brasil), no círculo em expansão, onde está a maior parte das pessoas que usam inglês no trabalho.</p></div>'
        + '<div class="card dark"><p class="k">O que isso muda para você</p><p style="margin:0">O objetivo não é soar nativo: é ser entendido na primeira vez e entender quem fala diferente de você. Por isso o Inglês Chave tem vozes de vários países desde o primeiro módulo.</p></div>'
        + '<h2>Para a sua FIA</h2><div class="card"><ul class="lista"><li><b>Podcast:</b> «6 Minute English», da BBC Learning English.</li><li><b>Vídeo:</b> uma palestra TED de um palestrante não nativo.</li><li><b>Leitura:</b> o perfil, em inglês, de uma empresa global que você admira.</li></ul></div>'
        + '<p class="nota">Kachru, B. (1985). Standards, codification and sociolinguistic realism. Em Quirk e Widdowson (orgs.), English in the World. Cambridge University Press. Crystal, D. (2003). English as a Global Language. 2ª ed. Cambridge University Press. A oferta de vídeos e podcasts muda; se um item sair do ar, procure um equivalente da mesma fonte.</p>', R)
    return {"titulo": "Imersão Cultural · O inglês no mundo", "itens": [{"tipo": "html", "titulo": "O inglês no mundo: os três círculos", "url": url}]}


def revisao():
    secoes = [{"titulo": "Caça aos erros", "sub": "A mensagem que o Bruno quase mandou para a Sarah: «Hi Mrs. Sarah! I have 35 years and I'm Brazil, from Curitiba. I'm project coordinator at AgroRota and I am responsible of the routes. My email is bruno point almeida arroba agrorota dot com dot b-r. Where you are now? Nice to meet you also!» Corrija cada trecho.", "itens": [
        corr("«Hi Mrs. Sarah!»", ["Hi Sarah!", "Hi Sarah"], "No trabalho, primeiro nome, sem título."),
        corr("«I have 35 years»", ["I'm 35", "I am 35", "I'm 35 years old", "I am 35 years old"]),
        corr("«I'm Brazil»", ["I'm Brazilian", "I am Brazilian", "I'm from Brazil"]),
        corr("«I'm project coordinator»", ["I'm a project coordinator", "I am a project coordinator"]),
        corr("«responsible of the routes»", ["responsible for the routes"]),
        corr("«bruno point almeida arroba agrorota»", ["bruno dot almeida at agrorota"]),
        corr("«Where you are now?»", ["Where are you now?"]),
        corr("«Nice to meet you also!»", ["Nice to meet you too!", "Nice to meet you too"]),
    ]}, {"titulo": "Quiz relâmpago", "sub": "Uma pergunta por aula, com os atalhos do módulo.", "itens": [
        mc("Aula 1 · «presentation» tem a sílaba forte em:", ["presen-TA-tion", "PRE-sentation", "presenta-TION"], 0),
        mc("Aula 2 · Para perguntar com to be:", ["inverta: Are you…?", "use do: Do you are…?", "não muda nada"], 0),
        mc("Aula 3 · Para apresentar a Paula:", ["This is Paula, she's our finance manager.", "She is Paula, this is our finance manager.", "Here Paula, finance manager."], 0),
        mc("Aula 4 · «I'm based in São Paulo» quer dizer:", ["trabalho em São Paulo", "nasci em São Paulo", "moro perto de São Paulo"], 0),
        mc("Aula 5 · «I work ___ a project coordinator ___ AgroRota.»", ["as · at", "like · in", "how · on"], 0),
        mc("Aula 6 · «How ___ is the meeting?» (duração)", ["long", "much", "old"], 0),
        mc("Aula 7 · A letra E, em inglês, soa:", ["i", "é", "ai"], 0),
        mc("Aula 8 · No telefone, «oh» é:", ["zero", "a letra O", "uma pausa"], 0),
        mc("Aula 9 · «How are you?» no corredor:", ["Good, thanks. And you?", "I'm stressed, my project is late.", "Why?"], 0),
        mc("Aula 10 · O salva-vidas para pedir o significado:", ["What do you mean by…?", "What?", "Repeat, please!"], 0),
    ]}]
    url, total = pagina_exercicios("m1/revisao-quiz.html", "Módulo 1 · Revisão Inteligente", "Caça aos erros e quiz do Módulo 1",
        "Oito correções e dez perguntas rápidas. Depois, marque o semáforo na página seguinte.", secoes, R)
    sem = pagina_livre("m1/revisao-semaforo.html", "Módulo 1 · Revisão Inteligente", "O semáforo do Módulo 1",
        "Verde: consigo sem pensar. Amarelo: consigo com esforço. Vermelho: ainda não. Cada amarelo ou vermelho mostra qual aula rever.",
        semaforo([("Reconhecer palavras de trabalho pela ponte -tion", "Aula 1"), ("Dizer quem sou e como estou com to be", "Aula 2"), ("Apresentar um colega", "Aula 3"), ("Dizer de onde sou e onde estou baseado", "Aula 4"), ("Dizer cargo, empresa e responsabilidade", "Aula 5"), ("Fazer perguntas para continuar a conversa", "Aula 6"), ("Soletrar nome e sobrenome", "Aula 7"), ("Ditar e-mail e telefone e conferir", "Aula 8"), ("Responder a How are you? no tom certo", "Aula 9"), ("Pedir para repetir sem travar", "Aula 10")])
        + '<p class="nota">Nada aqui é salvo: é um retrato honesto para você decidir o que rever antes do Checkpoint.</p>', R)
    return {"titulo": "Revisão Inteligente", "itens": [
        video("Vídeo · O Bruno se apresenta à Fernanda"),
        {"tipo": "html", "titulo": f"Caça aos erros e quiz ({total})", "url": url, "exercicios": total},
        {"tipo": "html", "titulo": "Semáforo: o que rever", "url": sem},
    ]}


def checkpoint():
    url = pagina_livre("m1/checkpoint.html", "Módulo 1 · Checkpoint", "Minha apresentação em seis frases",
        "A tarefa que fecha o módulo e libera o Módulo 2. Grave e envie no item seguinte, «Entregar o Checkpoint». Escolha uma das três versões.",
        tabela(["Versão", "O que você grava"], [
            ["Guiada", "Seis frases com a moldura: «Hi, I'm… / I'm from… / I'm based in… / I work as a… at… / I'm responsible for… / And you? Where are you from?»"],
            ["Padrão", "As mesmas seis informações, sem moldura, em até 45 segundos"],
            ["Ampliada", "As seis frases mais a apresentação de um colega («This is…, she's our…»)"],
        ])
        + '<div class="card"><p class="k">Antes de enviar</p>' + checklist(["Usei to be (I'm) e a/an no cargo", "Disse a origem com a nacionalidade ou o país", "Fiz uma pergunta ao outro na ordem certa", "Terminei as palavras sem o «i» (work, desk, check)", "Comparei com a minha gravação de partida"]) + "</div>"
        + '<div class="card dark"><p class="k">Autoavaliação</p><p style="margin:0">«Eu consigo me apresentar e apresentar o meu trabalho em seis frases, e fazer uma pergunta ao outro.» Escolha uma: <b>consigo com ajuda · sozinho · e já usei no trabalho · ainda não</b>. Escreva a sua escolha junto com a entrega. O monitor ouve por amostragem e sempre que você marca «ainda não».</p></div>', R)
    m = missao("Entregar o Checkpoint do Módulo 1",
        "Grave a sua apresentação em seis frases, na versão que escolheu (guiada, padrão ou ampliada): quem você é, de onde é, onde está baseado, o que faz e pelo que é responsável, e uma pergunta ao outro.\n\nNo texto, escreva a sua autoavaliação: consigo com ajuda · sozinho · e já usei no trabalho · ainda não.", None, "audio_texto")
    m["conclui_modulo"] = True
    return {"titulo": "Checkpoint · Minha apresentação", "itens": [{"tipo": "html", "titulo": "Checkpoint: minha apresentação em seis frases", "url": url}, m]}


def gerar():
    fases = [{"titulo": "Boas-vindas", "itens": [video("Vídeo 0 · Boas-vindas ao Módulo 1")]}]
    for a in AULAS:
        fases.append(montar_aula(1, a, R, SUB))
        if a["n"] == 2:
            fases.append(ouvido())
        if a["n"] == 3:
            fases.append(aprender())
        if a["n"] == 5:
            fases.append(pronuncia())
    fases += [imersao(), revisao(), checkpoint()]
    return {
        "titulo": "Módulo 1 · First contacts",
        "descricao": "A primeira semana do Bruno com a equipe da Northline: apresentar-se e apresentar o trabalho, cumprimentar, soletrar, ditar contatos e pedir para repetir sem travar. Termina com a apresentação em seis frases.",
        "capa": "/capas-prontas/smalltalk.jpg",
        "fases": fases,
    }
