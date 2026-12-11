"""Inglês Chave · Módulo 3 · Getting things done (roteiro de 11/12/2026, versão 1 para validação do professor).
As respostas certas, as cenas, as falas e as Missões vêm do roteiro; as alternativas erradas das questões
de escolha, o quiz, o semáforo e as falas dos atendentes no Checkpoint foram escritos para a plataforma
e passam pela validação do professor."""
import motor_ingles as M
from motor_ingles import falar, livre, montar_aula
from gerar import pagina_exercicios, pagina_livre, tabela
from base import checklist, corr, fill, match, mc, missao, multi, order, semaforo, video

R = "Inglês Chave · Módulo 3"
SUB = "A primeira viagem do Bruno a Toronto, em março."
S = "servico"  # recepcionista, barista, vendedora, pedestre e atendente: voz canadense genérica


def ouvir(p, fala, voz, o, e=""):
    return mc(p, o, 0, e + f' <small>Áudio: «{fala}»</small>', audio=fala, voz=voz)


def ouvir_fill(p, fala, voz, a, e=""):
    return fill(p, a, e + f' <small>Áudio: «{fala}»</small>', audio=fala, voz=voz)


AULAS = [
    # ---------------------------------------------------------------- AULA 1
    {
        "n": 1, "entrega": "audio_texto",
        "titulo": "There is, there are: o que existe e o que tem",
        "lead": "Perguntar e dizer o que existe num lugar.",
        "objetivo": "Perguntar e dizer o que existe num lugar com there is e there are.",
        "atalho": ("Frase-moldura", "«Is there a… near here?» encontra qualquer coisa: farmácia, café, estação."),
        "armadilha": "«Have a gym in the hotel?»: o «tem» do português vira have. Para existir num lugar, o inglês usa there is.",
        "cena_nar": "Domingo, março, 2 graus em Toronto. O Bruno chega ao hotel, perto da Union Station.",
        "cena": [("Receptionist", "Good evening! Welcome. Checking in?"), ("Bruno", "Yes, Bruno Almeida. Have a gym in the hotel?"), ("Receptionist", "Is there a gym? Yes, there's a gym on the second floor, and there are two restaurants downstairs."), ("Bruno", "Great. Is there a pharmacy near here?"), ("Receptionist", "Yes, there's one across the street. And there's a coffee shop in the lobby."), ("Bruno", "Perfect, thank you.")],
        "explicacao": [
            "Em português, «tem» serve para tudo. Em inglês, são duas ideias. <b>Have</b> é possuir: I have a car. Para dizer que algo existe num lugar, <b>there is</b>: there's a coffee shop in the lobby.",
            "There is para uma coisa, there are para várias: there's a gym, there are two restaurants. Na fala, there is vira there's. Para perguntar, o motor zero do to be: is there…? are there…?",
            "O atalho é a moldura <b>Is there a… near here?</b> Com ela, você encontra qualquer coisa numa cidade nova. E a resposta vem quase sempre com there's: Yes, there's one across the street.",
        ],
        "historia": [
            mc("«___ a gym on the second floor.»", ["There's", "There are", "Have"], 0),
            mc("«___ two restaurants downstairs.»", ["There are", "There's", "Have"], 0, "Mais de uma coisa: there are."),
            fill("«___ there a pharmacy near here?»", "Is"),
            order("Monte a pergunta:", "Is there a coffee shop in the lobby?"),
            ouvir("Onde fica a farmácia?", "Yes, there's one across the street.", S, ["Do outro lado da rua", "No saguão", "No segundo andar"]),
            ouvir_fill("Ouça e complete: «And there's a coffee shop in the ___.»", "And there's a coffee shop in the lobby.", S, "lobby"),
            corr("Corrija: «Have a gym in the hotel?»", ["Is there a gym in the hotel?"]),
        ],
        "trabalho": [
            livre("Complete: «In my office, there's ___ and there are ___.»", "In my office, there's a big kitchen and there are three meeting rooms."),
            mc("Numa cidade nova, para achar um caixa eletrônico:", ["Is there an ATM near here?", "Have an ATM near here?", "There is ATM here?"], 0),
            fill("Em inglês: «Tem duas reuniões amanhã.»", ["There are two meetings tomorrow"]),
            mc("«Is there a parking lot here?» Resposta curta:", ["Yes, there is.", "Yes, it has.", "Yes, there are."], 0),
            falar("Descreva o seu prédio de trabalho em quatro frases com there is e there are.", "There's a reception on the first floor. There are two elevators. There's a café next to the entrance. There are meeting rooms on every floor."),
        ],
        "missao": ("Is there…?", "Escreva cinco perguntas com «Is there…?» que você faria ao chegar num hotel ou num escritório novo, e grave."),
        "prof": ("O escritório para um visitante", "Descreva o seu escritório em inglês para um visitante estrangeiro: o que existe e onde."),
        "banco": [("Is there a… near here?", "Tem um… aqui perto?", "Is there a pharmacy near here?"), ("across the street", "do outro lado da rua", "There's one across the street."), ("downstairs", "no andar de baixo", "two restaurants downstairs"), ("checking in?", "vai fazer check-in?", "Good evening! Welcome. Checking in?")],
    },
    # ---------------------------------------------------------------- AULA 2
    {
        "n": 2, "entrega": "audio_texto",
        "titulo": "In, on, at, next to: localizar lugares e coisas",
        "lead": "Dizer onde fica uma sala, uma mesa ou um prédio.",
        "objetivo": "Dizer onde fica uma sala, uma mesa ou um prédio com as preposições de lugar.",
        "atalho": ("Regra de bolso", "In dentro, on superfície e andar, at ponto exato: in the building, on the 12th floor, at reception."),
        "armadilha": "«In the 12th floor»: andar é on. É o mesmo «em» do português dividido de novo, como no tempo.",
        "cena_nar": "Segunda de manhã, sede da Northline, King Street West.",
        "cena": [("Sarah", "Bruno! Welcome to Toronto! Let me show you around."), ("Sarah", "Our office is on the 12th floor. My desk is next to the window, and your desk is between Dan's and the printer."), ("Bruno", "And the meeting room? Is it in the 12th floor too?"), ("Sarah", "It's on the 14th floor. We meet there at ten. And the kitchen is at the end of the hall."), ("Bruno", "Next to the elevators?"), ("Sarah", "Exactly. Coffee is in the cabinet above the sink.")],
        "explicacao": [
            "As preposições de lugar seguem a lógica das de tempo. <b>In</b> é dentro: in the building, in the cabinet. <b>On</b> é sobre uma superfície, e também o andar: on the desk, on the 12th floor. <b>At</b> é um ponto: at reception, at the end of the hall.",
            "O erro do Bruno é o mais comum: «in the 12th floor». Em inglês, andar é on. A Sarah só repetiu: it's on the 14th floor.",
            "As preposições de posição mudam pouco do português: next to, ao lado; between, entre; across from, em frente; above e below, acima e abaixo; at the end of, no fim de.",
        ],
        "historia": [
            mc("«Our office is ___ the 12th floor.»", ["on", "in", "at"], 0),
            mc("Onde fica a mesa do Bruno?", ["Entre a do Dan e a impressora", "Ao lado da janela", "No 14º andar"], 0),
            fill("«The kitchen is ___ the end of the hall.»", "at"),
            match("Ligue:", [["next to", "ao lado de"], ["between", "entre"], ["above", "acima de"]]),
            ouvir("Onde está o café?", "Exactly. Coffee is in the cabinet above the sink.", "sarah", ["No armário acima da pia", "Na cozinha do 14º andar", "Ao lado da impressora"]),
            ouvir_fill("Ouça e complete: «My desk is ___ to the window.»", "My desk is next to the window.", "sarah", "next"),
            corr("Corrija: «Is it in the 12th floor too?»", ["Is it on the 12th floor too?"]),
        ],
        "trabalho": [
            livre("Complete: «My office is on the ___ floor. My desk is next to ___.»", "My office is on the 5th floor. My desk is next to the window."),
            mc("Para dizer a um visitante onde vocês se encontram:", ["Let's meet at reception.", "Let's meet on reception.", "Let's meet in the reception floor."], 0),
            fill("Em inglês: «A sala de reunião fica no 3º andar, ao lado do elevador.»", ["The meeting room is on the 3rd floor, next to the elevator", "The meeting room is on the third floor, next to the elevator"]),
            mc("«She's ___ a meeting.» (está em reunião)", ["in", "on", "at"], 0),
            falar("Explique a um colega novo onde ficam três lugares do seu escritório.", "The kitchen is at the end of the hall. The meeting room is on the 3rd floor. My desk is next to the window."),
        ],
        "missao": ("O tour", "Grave um tour de 1 minuto pelo seu escritório ou pela sua casa, dizendo onde fica cada coisa."),
        "prof": ("Instruções de chegada", "Escreva as instruções de chegada para um visitante estrangeiro: prédio, andar e onde encontrar você."),
        "banco": [("Let me show you around.", "Deixa eu te mostrar o lugar.", "Welcome to Toronto! Let me show you around."), ("on the 12th floor", "no 12º andar", "Our office is on the 12th floor."), ("at the end of the hall", "no fim do corredor", "The kitchen is at the end of the hall."), ("between", "entre", "between Dan's desk and the printer")],
    },
    # ---------------------------------------------------------------- AULA 3
    {
        "n": 3, "entrega": "audio_texto",
        "titulo": "How do I get to…?: pedir e dar direções",
        "lead": "Pedir um caminho, entender a resposta pelas palavras-chave e confirmar.",
        "objetivo": "Pedir um caminho, entender a resposta pelas palavras-chave e confirmar.",
        "atalho": ("Escuta", "Para entender um caminho, ouça só as palavras-chave: straight, left, right, block, corner."),
        "armadilha": "«How I get to…?»: a pergunta sem o motor. Com verbo de ação, a pergunta pede do: How do I get to…?",
        "cena_nar": "Terça, fim de tarde. O Bruno sai da Northline para jantar com o Dan e não quer pegar táxi.",
        "cena": [("Bruno", "Excuse me, how I get to the St. Lawrence Market?"), ("Passer-by", "How do you get to the market? It's easy. Go straight down this street for three blocks, then turn left on Front Street."), ("Passer-by", "It's on your right. About ten minutes on foot."), ("Bruno", "So, straight three blocks, then left on Front Street?"), ("Passer-by", "That's it! Or you can take the PATH, the underground walkway. It's warmer!"), ("Bruno", "Thanks a lot!")],
        "explicacao": [
            "Pedir um caminho exige o motor: <b>How do I get to the market?</b> O Bruno esqueceu o do, como quase todo brasileiro, porque em português a pergunta é «como eu chego». O pedestre repetiu do jeito certo.",
            "A resposta costuma vir rápida e não precisa ser entendida palavra por palavra. O atalho é ouvir só as palavras-chave: go straight, turn left, turn right, blocks, corner, on your left, on foot.",
            "E o salva-vidas do Módulo 1 volta: confirme repetindo. So, straight three blocks, then left on Front Street?",
        ],
        "historia": [
            mc("«How ___ I get to the market?»", ["do", "am", "—"], 0),
            mc("Quantos quarteirões em frente?", ["Três", "Dois", "Dez"], 0),
            fill("«Then turn ___ on Front Street.»", "left"),
            match("Ligue:", [["go straight", "siga em frente"], ["turn right", "vire à direita"], ["on foot", "a pé"]]),
            ouvir("O mercado fica:", "It's on your right. About ten minutes on foot.", S, ["À direita", "À esquerda", "Em frente"]),
            ouvir_fill("Ouça e complete: «Or you can take the PATH, the underground ___.»", "That's it! Or you can take the PATH, the underground walkway. It's warmer!", S, "walkway"),
            corr("Corrija: «Excuse me, how I get to the market?»", ["Excuse me, how do I get to the market?"]),
        ],
        "trabalho": [
            fill("Peça o caminho para o aeroporto: «Excuse me, ___»", ["how do I get to the airport?", "how do I get to the airport"]),
            mc("Para confirmar um caminho que você ouviu:", ["So, straight two blocks, then right?", "Repeat the way!", "What?"], 0),
            livre("Explique como chegar do metrô (ou ponto de ônibus) ao seu trabalho em três passos.", "Go straight for two blocks. Turn right on Rua XV. It's on your left."),
            mc("«About ten minutes on foot» quer dizer:", ["Cerca de dez minutos a pé", "Dez minutos de carro", "Dez quarteirões"], 0),
            falar("Dê as direções do seu trabalho até o restaurante mais próximo.", "Go out of the building, turn left, go straight for one block. It's on your right."),
        ],
        "missao": ("As direções", "Grave as direções da sua casa até a padaria ou o café mais próximo, como se explicasse a um turista."),
        "prof": ("Da estação até a empresa", "Escreva as direções da estação ou do aeroporto até a sua empresa, para mandar a um visitante."),
        "banco": [("How do I get to…?", "Como eu chego a…?", "Excuse me, how do I get to the market?"), ("go straight / turn left", "siga em frente / vire à esquerda", "Go straight for three blocks, then turn left."), ("block", "quarteirão", "three blocks"), ("on foot", "a pé", "About ten minutes on foot.")],
    },
    # ---------------------------------------------------------------- AULA 4
    {
        "n": 4, "entrega": "audio",
        "titulo": "This, that, these, those: apontar sem errar",
        "lead": "Apontar coisas perto e longe, no singular e no plural.",
        "objetivo": "Apontar coisas perto e longe, no singular e no plural.",
        "atalho": ("Regra de bolso", "Th-i perto, th-a longe; no plural, -ese e -ose: this/these, that/those."),
        "armadilha": "«This muffins»: this com plural. Para mais de uma coisa perto, these.",
        "cena_nar": "Quarta, 8h. Café ao lado da Northline. O Dan pede para o Bruno escolher os doces da reunião.",
        "cena": [("Barista", "Morning! What can I get you?"), ("Bruno", "Hi! Can I have this muffins, please? The blueberry ones."), ("Barista", "These muffins? Sure, how many?"), ("Bruno", "Six. And what are those, on the top shelf?"), ("Barista", "Those are cinnamon rolls. This one here is maple, it's very Canadian!"), ("Bruno", "OK, two of those, and this one too.")],
        "explicacao": [
            "Para apontar, quatro palavras com um padrão. <b>This</b> e <b>these</b> para o que está perto; <b>that</b> e <b>those</b> para o que está longe. This e that no singular; these e those no plural.",
            "Atalho de memória: th-i perto, th-a longe. O erro do Bruno, «this muffins», mistura singular com plural. Atenção à pronúncia: this tem um «i» curto, these tem um «i» longo.",
            "Um truque útil: <b>this one, that one</b>. Quando você não sabe o nome da coisa, aponte e diga this one, please. Funciona em qualquer balcão, loja ou cardápio.",
        ],
        "historia": [
            mc("«Can I have ___ muffins?» (perto, plural)", ["these", "this", "those"], 0),
            mc("«What are ___ on the top shelf?» (longe, plural)", ["those", "these", "that"], 0),
            fill("«___ one here is maple.» (perto, singular)", "This"),
            match("Ligue:", [["this", "este"], ["these", "estes"], ["that", "aquele"], ["those", "aqueles"]]),
            ouvir("O que o Bruno pede?", "OK, two of those, and this one too.", "bruno", ["Dois da prateleira de cima e um que está perto", "Dois que estão perto", "Só um da prateleira de cima"]),
            ouvir_fill("Ouça e complete: «Those are cinnamon ___.»", "Those are cinnamon rolls. This one here is maple, it's very Canadian!", S, "rolls"),
            corr("Corrija: «Can I have this muffins, please?»", ["Can I have these muffins, please?"]),
        ],
        "trabalho": [
            mc("Numa loja, sem saber o nome do produto:", ["Can I see that one, please?", "Can I see that thing there?", "Give me that."], 0),
            fill("Em inglês: «Estes relatórios são do mês passado.»", ["These reports are from last month"]),
            livre("Aponte três coisas na sua mesa agora: duas perto e uma longe.", "This is my laptop. These are my notes. That is my printer."),
            mc("«Is ___ your bag over there?» (longe, singular)", ["that", "this", "those"], 0),
            falar("Pratique this × these: diga as duas palavras três vezes, com a vogal curta e a longa.", "this /ɪ/ (curta) · these /iː/ (longa)."),
        ],
        "missao": ("This one, please", "Num café ou numa loja, peça algo apontando com this one ou that one, em inglês ou em voz baixa para você mesmo, e grave a frase depois."),
        "prof": ("Três slides", "Grave a explicação de três slides de uma apresentação sua usando this, these e that."),
        "banco": [("this one / that one", "este / aquele", "This one here is maple."), ("What can I get you?", "O que vai ser? (no balcão)", "Morning! What can I get you?"), ("top shelf", "prateleira de cima", "those on the top shelf"), ("these · those", "estes · aqueles", "These muffins? Those are cinnamon rolls.")],
    },
    # ---------------------------------------------------------------- AULA 5
    {
        "n": 5, "entrega": "audio",
        "titulo": "How much is it?: preços e números grandes",
        "lead": "Perguntar e entender preços, números grandes e o imposto somado no caixa.",
        "objetivo": "Perguntar e entender preços, números grandes e o imposto somado no caixa.",
        "atalho": ("Escuta", "Preço se fala em pares: two forty-nine ninety-nine = 249,99."),
        "armadilha": "«Two hundreds dollars»: hundred e thousand não vão para o plural depois de número.",
        "cena_nar": "Quinta, depois do trabalho. O casaco do Bruno não aguenta o vento de Toronto. Ele entra numa loja.",
        "cena": [("Bruno", "Hi, how much is this coat?"), ("Clerk", "That one is two forty-nine ninety-nine."), ("Bruno", "Two hundreds and fifty dollars?"), ("Clerk", "Two hundred and fifty, yes. Plus tax, so about two eighty-two."), ("Bruno", "Plus tax? Oh, the price doesn't include tax."), ("Clerk", "Not in Canada! Do you want to try it on? The fitting rooms are at the back.")],
        "explicacao": [
            "Preços em inglês se falam em pares: <b>two forty-nine ninety-nine</b> é 249,99. Twelve fifty é 12,50. O atalho de escuta é esperar os pares.",
            "Números grandes: one hundred, one thousand, one million. Depois de um número, não vão para o plural: two hundred dollars, five thousand people. O inglês usa ponto para centavos e vírgula para milhar: 1,500.50 é mil e quinhentos e cinquenta centavos.",
            "No Canadá e nos Estados Unidos, o preço da etiqueta geralmente não inclui o imposto, que é somado no caixa. Em Ontário, ele fica em torno de 13%. Por isso, <b>plus tax</b>.",
        ],
        "historia": [
            mc("«Two forty-nine ninety-nine» é:", ["249,99", "2.499,99", "24,99"], 0),
            mc("«Two ___ and fifty dollars.»", ["hundred", "hundreds", "hundreds of"], 0),
            fill("«The price doesn't include ___.»", "tax"),
            match("Ligue:", [["1,500", "mil e quinhentos"], ["1.5", "um e meio"], ["1,000,000", "um milhão"]], "No inglês, a vírgula separa o milhar e o ponto, a fração."),
            ouvir("Quanto fica com imposto?", "Two hundred and fifty, yes. Plus tax, so about two eighty-two.", S, ["Cerca de 282", "Cerca de 250", "Cerca de 228"]),
            ouvir_fill("Ouça e complete: «Do you want to try it ___?»", "Not in Canada! Do you want to try it on?", S, "on"),
            corr("Corrija: «Two hundreds and fifty dollars?»", ["Two hundred and fifty dollars?", "Two hundred fifty dollars?"]),
        ],
        "trabalho": [
            livre("Diga em inglês: R$ 1.250,00 (em reais).", "One thousand two hundred and fifty reais (ou twelve hundred and fifty reais)."),
            mc("Para perguntar o total com imposto:", ["What's the total with tax?", "How much is with the tax included total?", "Tax how much?"], 0),
            livre("Escreva por extenso o valor de algo que você comprou recentemente.", "My new phone was two thousand nine hundred reais."),
            mc("No relatório, «2.5 million» é:", ["Dois milhões e meio", "Vinte e cinco milhões", "Dois mil e quinhentos"], 0),
            falar("Leia três números do seu trabalho: um preço, um total e uma meta.", "The price is forty-five ninety. The total is three thousand two hundred. Our target is two million."),
        ],
        "missao": ("Três preços reais", "Pegue três preços reais (um recibo, um site, um cardápio) e grave cada um em inglês."),
        "prof": ("Três números do trabalho", "Leia em voz alta três números de um relatório ou planilha do seu trabalho, em inglês."),
        "banco": [("How much is it?", "Quanto custa?", "Hi, how much is this coat?"), ("plus tax", "mais imposto", "Plus tax, so about two eighty-two."), ("try it on", "experimentar (roupa)", "Do you want to try it on?"), ("fitting room", "provador", "The fitting rooms are at the back.")],
    },
    # ---------------------------------------------------------------- AULA 6
    {
        "n": 6, "entrega": "texto",
        "titulo": "Some, any, much, many: contáveis e incontáveis",
        "lead": "Pedir e oferecer informação, conselho e quantidades.",
        "objetivo": "Pedir e oferecer informação, conselho e quantidades com some, any, much e many.",
        "atalho": ("Regra de bolso", "How many conta, how much não conta. E information, advice, feedback e equipment não têm plural."),
        "armadilha": "«Some informations», «some advices»: no inglês, essas palavras não vão para o plural.",
        "cena_nar": "Quinta de manhã. O Bruno prepara a reunião de sexta com a Sarah.",
        "cena": [("Bruno", "Sarah, can you give me some informations about tomorrow's meeting?"), ("Sarah", "Sure, here's some information. There are five people, and we have two hours."), ("Bruno", "Are there any slides?"), ("Sarah", "Not many. And some advice: bring your questions. We don't have much time on Friday."), ("Bruno", "How many questions?"), ("Sarah", "As many as you want! Any feedback on the trip so far?"), ("Bruno", "Only good feedback. And I have a new coat!")],
        "explicacao": [
            "Algumas palavras não se contam e não têm plural. As mais traiçoeiras são as do trabalho: <b>information, advice, feedback, equipment, news, software</b>. É some information, some advice. O Bruno pediu «informations», e a Sarah devolveu «some information».",
            "A regra de bolso da quantidade: <b>many</b> para o que se conta (how many people, not many slides); <b>much</b> para o que não se conta (how much time). Para pedir um item só: <b>a piece of</b> advice, a piece of information.",
            "Some e any dividem o trabalho: some nas afirmações e ofertas, any nas perguntas e negativas. Are there any slides? Any feedback? We don't have any problems.",
        ],
        "historia": [
            mc("«Here's some ___.»", ["information", "informations", "an information"], 0),
            mc("«Are there ___ slides?»", ["any", "some", "much"], 0, "Pergunta: any."),
            fill("«We don't have ___ time on Friday.»", "much", "Time não se conta: much."),
            match("Ligue:", [["many", "contáveis"], ["much", "incontáveis"], ["a piece of", "um item de"]]),
            ouvir("Quanto tempo de reunião?", "Sure, here's some information. There are five people, and we have two hours.", "sarah", ["Duas horas", "Cinco horas", "Uma hora"]),
            ouvir_fill("Ouça e complete: «Any ___ on the trip so far?»", "As many as you want! Any feedback on the trip so far?", "sarah", "feedback"),
            corr("Corrija: «Can you give me some informations?»", ["Can you give me some information?"]),
        ],
        "trabalho": [
            mc("«Can I give you a piece of ___?»", ["advice", "advices", "an advice"], 0),
            fill("Em inglês: «Você tem algum feedback sobre o relatório?»", ["Do you have any feedback on the report?", "Do you have any feedback about the report?"]),
            mc("Para pedir mais detalhes a um cliente:", ["Could you send me some more information?", "Could you send me more informations?", "Send me informations."], 0),
            livre("Responda: «How many people are on your team? How much time do you have for lunch?»", "There are eight people on my team. I have one hour for lunch."),
            falar("Peça informação, um conselho e um feedback, cada um numa frase.", "Can I have some information about the event? Can you give me some advice? Any feedback on my presentation?"),
        ],
        "missao": ("Pedir informações", "Escreva uma mensagem pedindo informações sobre um evento, um curso ou um serviço, usando information, advice e any."),
        "prof": ("O e-mail ao fornecedor", "Escreva o e-mail que você mandaria a um fornecedor estrangeiro pedindo mais informações sobre um produto."),
        "banco": [("some information", "informações", "Here's some information."), ("a piece of advice", "um conselho", "Some advice: bring your questions."), ("Any feedback?", "Algum feedback?", "Any feedback on the trip so far?"), ("as many as you want", "quantos você quiser", "As many as you want!")],
    },
    # ---------------------------------------------------------------- AULA 7
    {
        "n": 7, "entrega": "audio_texto", "destaque": True,
        "titulo": "Can I get…?: no café e no restaurante",
        "lead": "Pedir em café e restaurante com as fórmulas que soam naturais e entender o atendente.",
        "objetivo": "Pedir em café e restaurante com as fórmulas que soam naturais e entender as perguntas do atendente.",
        "atalho": ("Frase-moldura", "«Can I get a…?» funciona em qualquer balcão. E prepare-se para as perguntas: for here or to go? anything else?"),
        "armadilha": "«I want a coffee»: está certo, mas soa seco em inglês. No balcão, peça com «Can I get…?» ou «I'd like…».",
        "cena_nar": "Sexta, 12h30. O Dan leva o Bruno para almoçar perto da Northline.",
        "cena": [("Server", "Hi, guys! What can I get you?"), ("Dan", "Can I get the chicken sandwich and a sparkling water, please?"), ("Bruno", "I want the soup of the day and a coffee."), ("Server", "Sure! The soup is tomato today. For here or to go?"), ("Dan", "For here. Oh, and Bruno, can I get is the magic phrase. «I want» sounds a little strong here."), ("Bruno", "OK! Can I get a coffee, then? Black, please."), ("Server", "You got it. Anything else?"), ("Bruno", "No, that's it, thanks!")],
        "explicacao": [
            "No café e no restaurante, «I want» não está errado, mas soa direto demais. A fórmula que todo mundo usa no balcão é <b>Can I get…?</b> ou Can I have…?, sempre com please. Num restaurante mais formal, I'd like… também funciona.",
            "A outra metade é entender o atendente: What can I get you? For here or to go? Anything else? E para terminar: <b>That's it, thanks.</b>",
            "No Canadá e nos Estados Unidos, a gorjeta não vem incluída na conta do restaurante. É comum deixar entre 15% e 20%. Em balcão de café, é opcional.",
        ],
        "historia": [
            mc("Para pedir no balcão, a forma mais natural:", ["Can I get a coffee, please?", "I want a coffee.", "Give me a coffee."], 0),
            mc("O que o Dan pediu?", ["Sanduíche de frango e água com gás", "Sopa do dia e café", "Muffins e café"], 0),
            fill("«For here or ___ go?»", "to"),
            match("Ligue:", [["Anything else?", "Mais alguma coisa?"], ["That's it", "É só isso"], ["You got it", "Pode deixar"]]),
            ouvir("Qual é a sopa do dia?", "Sure! The soup is tomato today. For here or to go?", S, ["Tomate", "Frango", "Cebola"]),
            ouvir_fill("Ouça e complete: «No, that's ___, thanks!»", "No, that's it, thanks!", "bruno", "it"),
            corr("Reescreva de forma natural: «I want the soup of the day and a coffee.»", ["Can I get the soup of the day and a coffee, please?", "Can I have the soup of the day and a coffee, please?", "I'd like the soup of the day and a coffee, please"]),
        ],
        "trabalho": [
            mc("Num almoço com um cliente estrangeiro, para pedir:", ["I'd like the salmon, please.", "I want salmon.", "Salmon for me, give."], 0),
            fill("Em inglês, no balcão: «Eu quero um café com leite pequeno.»", ["Can I get a small latte, please?", "Can I have a small latte, please?", "Can I get a small latte?"]),
            livre("Escreva o seu pedido de sempre num café, em inglês.", "Can I get a medium cappuccino and a croissant, please?"),
            mc("No fim da refeição, para pedir a conta:", ["Can we get the check, please?", "Can we get the count, please?", "The account, please."], 0, "Nos Estados Unidos e no Canadá, the check; no Reino Unido, the bill."),
            falar("Faça um pedido completo: o prato, a bebida, a resposta a «for here or to go?» e «that's it».", "Can I get the soup of the day and a sparkling water, please? For here, please. That's it, thanks!"),
        ],
        "missao": ("O cardápio real", "Missão de destaque do módulo. Abra o cardápio real de um café de Nova York ou de Toronto na internet e grave o seu pedido completo."),
        "prof": ("O almoço de negócios", "Grave como você pediria num almoço de negócios: entrada, prato e bebida, com «I'd like»."),
        "banco": [("Can I get…?", "Pode me ver…? (para pedir)", "Can I get the chicken sandwich, please?"), ("For here or to go?", "Para comer aqui ou levar?", "Sure! For here or to go?"), ("Anything else?", "Mais alguma coisa?", "You got it. Anything else?"), ("the check", "a conta", "Can we get the check, please?")],
    },
    # ---------------------------------------------------------------- AULA 8
    {
        "n": 8, "entrega": "audio_texto",
        "titulo": "Could you…?, I'd like: pedir com educação",
        "lead": "Pedidos a desconhecidos e a colegas no tom certo.",
        "objetivo": "Fazer pedidos a desconhecidos e a colegas com could you e I'd like, no tom certo.",
        "atalho": ("Frase-moldura", "«Could you…?» serve para qualquer pedido. É o atalho da gentileza antes do would."),
        "armadilha": "«Please, send me a taxi»: please no começo, com vírgula, soa como ordem. Diga «Could you send me a taxi, please?».",
        "cena_nar": "Sexta à noite. O Bruno liga para a recepção do hotel.",
        "cena": [("Receptionist", "Front desk, how can I help you?"), ("Bruno", "Hi, this is Bruno Almeida, room 1207. Please, send me a taxi at 6 tomorrow."), ("Receptionist", "Of course. So you'd like a taxi at 6 a.m., to the airport?"), ("Bruno", "Yes, please. And could you give me a wake-up call at 5?"), ("Receptionist", "Certainly. Would you like a breakfast box? The restaurant opens at 6:30."), ("Bruno", "That would be great. Thank you so much!")],
        "explicacao": [
            "Em inglês, a gentileza de um pedido está no verbo, não só no please. <b>Could you…?</b> é o jeito mais seguro de pedir qualquer coisa a qualquer pessoa. É o atalho desta aula, e prepara o motor would, que chega no Módulo 8.",
            "«Please, send me…» em português é educado; em inglês, please no começo seguido de vírgula soa como ordem. A recepcionista suavizou sem corrigir: so you'd like a taxi?",
            "Para dizer o que você quer sem soar exigente, <b>I'd like</b>: I'd like a taxi at 6. E para aceitar uma oferta, <b>that would be great</b>.",
        ],
        "historia": [
            mc("A forma mais educada de pedir:", ["Could you send me a taxi, please?", "Please, send me a taxi.", "Send me a taxi."], 0),
            mc("A que horas o Bruno quer ser acordado?", ["5h", "6h", "6h30"], 0),
            fill("«So you'd ___ a taxi at 6 a.m.?»", "like"),
            match("Ligue:", [["Could you…?", "Você poderia…?"], ["I'd like…", "Eu gostaria de…"], ["That would be great", "Seria ótimo"]]),
            ouvir("Por que ela oferece a caixa de café?", "Certainly. Would you like a breakfast box? The restaurant opens at 6:30.", S, ["Porque o restaurante abre só às 6h30", "Porque o café está incluído", "Porque o Bruno pediu"]),
            ouvir_fill("Ouça e complete: «Could you give me a wake-up ___ at 5?»", "Yes, please. And could you give me a wake-up call at 5?", "bruno", "call"),
            corr("Reescreva com educação: «Please, send me a taxi at 6 tomorrow.»", ["Could you send me a taxi at 6 tomorrow, please?", "Could you send me a taxi at 6 tomorrow?", "I'd like a taxi at 6 tomorrow, please"]),
        ],
        "trabalho": [
            fill("Para um colega: «Me mande o relatório hoje.»", ["Could you send me the report today?", "Could you send me the report today, please?"]),
            mc("Para pedir ao cliente que confirme a reunião:", ["Could you confirm the meeting time, please?", "Please, confirm the meeting time.", "Confirm the time."], 0),
            livre("Escreva dois pedidos que você faz toda semana no trabalho, com could you.", "Could you update the dashboard? Could you check the contract?"),
            mc("Para aceitar uma oferta com gentileza:", ["That would be great, thanks.", "OK, give me.", "Yes, I want."], 0),
            falar("Ligue para um hotel imaginário: peça um táxi, um despertador e o horário do café.", "Hi, this is… Could you call a taxi for me at 7? I'd like a wake-up call at 6. What time does breakfast start?"),
        ],
        "missao": ("Could you…?", "Escreva três mensagens de pedido para colegas, trocando «please, do…» por «could you…?», e grave."),
        "prof": ("E-mails revisados", "Revise três e-mails que você mandou em inglês (ou mandaria) e reescreva os pedidos com could you."),
        "banco": [("Could you…?", "Você poderia…?", "Could you give me a wake-up call at 5?"), ("I'd like…", "Eu gostaria de…", "I'd like a taxi at 6, please."), ("wake-up call", "ligação para despertar", "a wake-up call at 5"), ("That would be great.", "Seria ótimo.", "That would be great. Thank you so much!")],
    },
    # ---------------------------------------------------------------- AULA 9
    {
        "n": 9, "entrega": "audio",
        "titulo": "Can e can't: o que você consegue e o que é permitido",
        "lead": "Falar do que você consegue e do que é permitido, e diferenciar can de can't.",
        "objetivo": "Falar do que consegue e do que é permitido, e diferenciar can de can't ao ouvir e ao falar.",
        "atalho": ("Escuta", "Can soa fraco e curto («kn»); can't soa longo e forte («ként» ou «kãnt»). A diferença está na vogal, não no t."),
        "armadilha": "Dizer «can't» com a vogal fraca de «can»: quem ouve entende o contrário. É um dos erros que mudam o sentido.",
        "cena_nar": "Sábado, aeroporto. O Bruno tenta se conectar para mandar o relatório antes do voo, numa call com o Dan. Na primeira fala, ele diz «can't» com a vogal fraca, como se fosse «can».",
        "cena": [("Bruno", "Dan, I can't access the Wi-Fi."), ("Dan", "Oh, you can? Great, so send the report."), ("Bruno", "No, no. I CAN'T. It doesn't work."), ("Dan", "Ah, you can't! Sorry. Can you see the network «Airport-Free»?"), ("Bruno", "Yes, I can. But I can't open the page."), ("Dan", "OK, you can use your phone as a hotspot. And you can send it on Monday, no stress."), ("Bruno", "Thanks, Dan. I can do that.")],
        "explicacao": [
            "<b>Can</b> é poder e conseguir: I can swim; you can use the gym. A negativa é <b>can't</b>. O problema está no som.",
            "Na fala, can quase some: «I kn go». Can't fica com a vogal longa e forte: «I kánt go». O t final quase não se ouve. Quem fala can't com a vogal fraca é entendido ao contrário: um dos poucos erros de pronúncia que mudam o sentido inteiro.",
            "Atalho de escuta: palavra curta e fraca antes do verbo, é can; palavra longa e marcada, é can't. Na dúvida, o salva-vidas: <b>Sorry, can or can't?</b>",
        ],
        "historia": [
            mc("Por que o Dan entendeu errado?", ["O «can't» soou como «can»", "O Dan não ouviu nada", "O Bruno falou em português"], 0),
            mc("O que o Dan sugere?", ["Usar o celular como hotspot", "Pegar outro voo", "Ligar para a recepção"], 0),
            fill("«Yes, I can. But I ___ open the page.»", ["can't", "cannot"]),
            ouvir("Ele pode ou não pode?", "I can go at three.", "dan", ["Pode", "Não pode"], "Can fraco e curto: pode."),
            ouvir("Ele pode ou não pode?", "I can't go at three.", "dan", ["Não pode", "Pode"], "Can't longo e forte: não pode."),
            ouvir_fill("Ouça e complete: «And you ___ send it on Monday, no stress.»", "And you can send it on Monday, no stress.", "dan", "can"),
            corr("O Bruno diz «I can access the Wi-Fi» querendo dizer que não consegue. Escreva o certo.", ["I can't access the Wi-Fi", "I cannot access the Wi-Fi"], "E fale com a vogal longa e forte."),
        ],
        "trabalho": [
            livre("Complete: «At work, I can ___, but I can't ___.»", "At work, I can approve small payments, but I can't sign contracts."),
            mc("Numa call, você não entendeu se o colega pode participar:", ["Sorry, can or can't?", "What?", "Repeat!"], 0),
            fill("Em inglês: «Você pode usar a sala 3.»", ["You can use room 3", "You can use meeting room 3"]),
            mc("Para pedir permissão:", ["Can I share my screen?", "I can share my screen?", "Do I can share my screen?"], 0),
            falar("Diga três frases com can e três com can't, marcando bem a diferença.", "can fraco («kn»), can't longo («ként»)."),
        ],
        "missao": ("Can e can't", "Grave três coisas que você consegue fazer em inglês hoje e três que ainda não consegue, com a diferença de som bem marcada."),
        "prof": ("A sua disponibilidade", "Grave a sua disponibilidade da semana com can e can't: «I can meet on Tuesday, but I can't on Friday»."),
        "banco": [("I can't access…", "Não consigo acessar…", "I can't access the Wi-Fi."), ("Can or can't?", "Pode ou não pode? (para confirmar)", "Sorry, can or can't?"), ("hotspot", "roteador do celular", "use your phone as a hotspot"), ("no stress", "sem pressa, tranquilo", "You can send it on Monday, no stress.")],
    },
    # ---------------------------------------------------------------- AULA 10
    {
        "n": 10, "entrega": "audio_texto",
        "titulo": "There's a problem with…: trocar, reclamar e pedir reembolso",
        "lead": "Resolver um problema de compra ou serviço em duas frases.",
        "objetivo": "Resolver um problema de compra ou serviço: descrever o problema, pedir troca ou reembolso e confirmar a solução.",
        "atalho": ("Frase-moldura", "«There's a problem with… Could I…?»: descreve o problema e pede a solução em duas frases."),
        "armadilha": "«I'd like to make a devolution»: devolution é falso amigo. Devolver uma compra é return; o dinheiro de volta é refund.",
        "cena_nar": "Sábado de manhã, antes do aeroporto. O zíper do casaco novo quebrou. O Bruno volta à loja.",
        "cena": [("Bruno", "Hi. There's a problem with this coat. The zipper is broken."), ("Clerk", "Oh, I'm so sorry about that. Do you have the receipt?"), ("Bruno", "Yes, here. I'd like to make a devolution."), ("Clerk", "No problem, you can return it. Would you like an exchange or a refund?"), ("Bruno", "Could I exchange it for the same coat? I really like it."), ("Clerk", "Sure, let me check. Here you go, same size. I'll just scan the receipt."), ("Bruno", "Perfect. Thanks for your help!")],
        "explicacao": [
            "Resolver um problema tem sempre a mesma estrutura. Primeiro, o problema: <b>There's a problem with this coat.</b> The zipper is broken. Depois, o pedido: <b>Could I exchange it?</b> Could I get a refund?",
            "Devolution não é devolução. Devolver uma compra é <b>return</b>; o dinheiro de volta é <b>refund</b>; a troca é <b>exchange</b>; o comprovante é <b>receipt</b>, com o p mudo.",
            "Reclamar com calma e cordialidade costuma resolver mais rápido. E o mesmo modelo serve no trabalho: There's a problem with the invoice. Could you check it, please?",
        ],
        "historia": [
            mc("Qual é o problema do casaco?", ["O zíper quebrou", "O tamanho está errado", "A cor desbotou"], 0),
            mc("O que o Bruno escolheu?", ["Trocar pelo mesmo casaco", "Pedir o dinheiro de volta", "Comprar outro modelo"], 0),
            fill("«Do you have the ___?» (comprovante)", "receipt"),
            match("Ligue:", [["return", "devolver"], ["refund", "reembolso"], ["exchange", "troca"]]),
            ouvir("A vendedora oferece:", "No problem, you can return it. Would you like an exchange or a refund?", S, ["Troca ou reembolso", "Só reembolso", "Um desconto"]),
            ouvir_fill("Ouça e complete: «Oh, I'm so ___ about that.»", "Oh, I'm so sorry about that. Do you have the receipt?", S, "sorry"),
            corr("Corrija: «I'd like to make a devolution.»", ["I'd like to return it", "I would like to return it", "I'd like to return this coat"]),
        ],
        "trabalho": [
            fill("Em inglês: «Tem um problema com a fatura. Você poderia verificar?»", ["There's a problem with the invoice. Could you check it, please?", "There's a problem with the invoice. Could you check it?", "There is a problem with the invoice. Could you check it, please?"]),
            mc("Com um fornecedor que mandou o pedido errado:", ["There's a problem with the order. Could you send the right items, please?", "Your order is wrong, send again.", "I want a devolution of the order."], 0),
            livre("Escreva um problema real que você já teve com uma compra ou serviço e o pedido de solução.", "There's a problem with my internet. Could you send a technician?"),
            mc("Para agradecer a quem resolveu:", ["Thanks for your help!", "Thanks for your helping!", "Thank you for help me!"], 0),
            falar("Simule uma ligação: descreva o problema, peça a solução e agradeça.", "Hi, there's a problem with my order. Could I get a refund? Thanks for your help!"),
        ],
        "missao": ("A reclamação", "Grave uma reclamação curta sobre um produto ou serviço, real ou inventado, com problema, pedido e agradecimento."),
        "prof": ("O e-mail ao fornecedor", "Escreva o e-mail a um fornecedor estrangeiro sobre um erro numa fatura ou entrega."),
        "banco": [("There's a problem with…", "Tem um problema com…", "There's a problem with this coat."), ("receipt", "comprovante, nota (o p é mudo)", "Do you have the receipt?"), ("return / refund / exchange", "devolver / reembolso / troca", "You can return it. An exchange or a refund?"), ("Thanks for your help!", "Obrigado pela ajuda!", "Perfect. Thanks for your help!")],
    },
]


def pronuncia():
    secoes = [{"titulo": "Ouça e escolha", "sub": "Os pares em que o TH muda a palavra.", "itens": [
        mc("Ouça. Qual palavra você ouviu?", ["think", "sink"], 0, "Think: a língua entre os dentes, só com ar.", audio="think", voz="sarah", embaralhar=False),
        mc("Ouça. Qual palavra você ouviu?", ["tree", "three"], 0, "Tree, com T. Three tem a língua entre os dentes.", audio="tree", voz="sarah", embaralhar=False),
        mc("Ouça. Qual palavra você ouviu?", ["thanks", "tanks"], 0, audio="thanks", voz="dan", embaralhar=False),
        mc("Ouça. Qual palavra você ouviu?", ["day", "they"], 0, "Day, com D. They tem o th sonoro.", audio="day", voz="dan", embaralhar=False),
        mc("O th de «this» e «there» é:", ["sonoro: a garganta vibra", "surdo: só ar", "igual ao d do português"], 0),
        mc("O th de «think» e «three» é:", ["surdo: só ar", "sonoro: a garganta vibra", "igual ao f do português"], 0),
        mc("Se você ainda não consegue o th, o melhor é:", ["trocar sempre pelo mesmo som, com consistência", "evitar palavras com th", "falar mais rápido"], 0, "Entre não nativos, trocar o th raramente impede a compreensão. O cuidado é com os pares que mudam a palavra."),
        mc("Ouça. Qual número você ouviu?", ["thirteen", "thirty"], 0, "ThirTEEN, com acento no fim. THIRty, no começo.", audio="thirteen", voz="sarah", embaralhar=False),
    ]}]
    url, total = pagina_exercicios("m3/pronuncia-exercicios.html", "Módulo 3 · Pronúncia em Foco", "TH: o som famoso, no tamanho certo",
        "Oito exercícios de escuta. Depois, faça a produção do vídeo: thanks · three · thirteen · thirty · this · these · those · there's, e as frases «There's a gym on the third floor.», «These muffins, please.», «Thanks for your help!».", secoes, R)
    return {"titulo": "Pronúncia em Foco · TH", "itens": [
        video("Vídeo · TH: o som famoso, no tamanho certo"),
        {"tipo": "html", "titulo": f"Exercícios de escuta ({total})", "url": url, "exercicios": total},
        missao("Missão · Obrigado e o número do quarto", "Grave o agradecimento à recepcionista e o número do quarto (1207: twelve oh seven), e use three, thirteen e thirty em outras frases. O monitor comenta em áudio.", None, "audio"),
    ]}


def ouvido():
    lenta = "I can go at three. I can't go at three. There is a café in the lobby. There are two restaurants."
    natural = "I can go at three. I can't go at three. There's a café in the lobby. There are two restaurants."
    escutas = "".join(f'<span class="banco"><button type="button" data-src="{M.audio(t, v)}">{r} <i>▶</i></button></span> ' for r, t, v in [
        ("1 · Lenta", lenta, "sarah"), ("2 · Natural", natural, "dan"), ("3 · Outra voz", natural, "chloe")])
    frases = [("I can meet you at the hotel.", 0), ("I can't find the station.", 1), ("You can use the gym.", 0), ("We can't board yet.", 1), ("She can call a taxi for you.", 0), ("I can't open the page.", 1)]
    itens = [mc("Ouça. Pode ou não pode?", ["can (pode)", "can't (não pode)"], c, "Can fraco e curto; can't longo e forte.", audio=f, voz=v, embaralhar=False)
             for (f, c), v in zip(frases, ["sarah", "dan", S, "chloe", "sarah", "dan"])]
    secoes = [{"titulo": "Can ou can't?", "sub": "Seis frases curtas da viagem.", "itens": itens}, {"titulo": "There's e there are", "sub": "Escreva o que falta.", "itens": [
        fill("«___ a café in the lobby.»", ["There's", "There is"], audio="There's a café in the lobby.", voz=S),
        fill("«___ two restaurants.»", ["There are", "There're"], audio="There are two restaurants.", voz=S),
    ]}, {"titulo": "No aeroporto", "sub": "Um anúncio e uma frase do Dan.", "itens": [
        mc("Ouça o anúncio. O que aconteceu?", ["O embarque começou", "O voo atrasou", "O portão mudou"], 0, "«Can board now»: já podem embarcar.", audio="Passengers on flight AC 090 to São Paulo can board now.", voz=S),
        fill("Ouça o Dan e escreva a frase.", ["You can send it on Monday, no stress", "You can send it on Monday, no stress."], audio="You can send it on Monday, no stress.", voz="dan"),
    ]}]
    url, total = pagina_exercicios("m3/ouvido-treinado.html", "Módulo 3 · Ouvido Treinado", "Can × can't e there's",
        "Antes dos exercícios, ouça as três escutas das frases da viagem: " + escutas
        + "<br><small>Can quase some; can't fica longo. Se ouvir uma vogal marcada antes do verbo, é can't.</small>", secoes, R)
    return {"titulo": "Ouvido Treinado · Can × can't", "itens": [
        video("Vídeo · Can × can't e there's"),
        {"tipo": "html", "titulo": f"Exercícios de escuta ({total})", "url": url, "exercicios": total},
        missao("Missão · Um anúncio de verdade", "Ouça um anúncio de aeroporto ou de metrô em inglês (há vídeos reais na internet) e anote três informações. Marque como feito.", None, "feito"),
    ]}


def aprender():
    url = pagina_livre("m3/aprender-a-aprender.html", "Módulo 3 · Aprender a Aprender", "Banco Chave e cartões de memória",
        "Lista de vocabulário se esquece. Cartão que obriga a lembrar, não.",
        '<div class="grid2"><div class="card"><p class="k">Frente e verso</p><h3>Sempre a frase</h3><p style="margin:0">Português na frente, frase em inglês no verso. Sempre a frase, nunca a palavra sozinha (Nation, 2013).</p></div>'
        + '<div class="card"><p class="k">Três caixas</p><h3>O sistema de Leitner</h3><p style="margin:0">Acertou, o cartão vai para a caixa seguinte e volta mais tarde; errou, volta para a primeira. É a revisão espaçada na prática.</p></div></div>'
        + '<div class="card dark"><p class="k">Na plataforma</p><p style="margin:0">O Banco Chave funciona assim. Cinco minutos por dia bastam.</p></div>'
        + '<div class="missao"><p class="k">Missão · marque como feito</p><h3>Dez cartões de viagem</h3><p style="margin:0">Crie dez cartões com as frases do Módulo 3 que você mais vai usar numa viagem.</p></div>'
        + '<p class="nota">Nation, I. S. P. (2013). Learning Vocabulary in Another Language. 2ª ed. Cambridge University Press. O sistema de caixas é atribuído a Sebastian Leitner (1972).</p>', R)
    return {"titulo": "Aprender a Aprender · Cartões de memória", "itens": [
        video("Vídeo · Banco Chave e cartões de memória"),
        {"tipo": "html", "titulo": "Cartões de memória, na prática", "url": url},
        missao("Missão · Dez cartões de viagem", "Crie dez cartões com as frases do Módulo 3 que você mais vai usar numa viagem. Marque como feito.", None, "feito"),
    ]}


def imersao():
    url = pagina_livre("m3/imersao.html", "Módulo 3 · Imersão Cultural", "Reino Unido",
        "O inglês britânico no trabalho, para reconhecer. A referência de produção continua sendo o inglês americano.",
        '<div class="grid2"><div class="card"><p class="k">No trabalho</p><ul class="lista"><li>Pedidos muito suavizados: «Could you possibly…?», «Would you mind…?».</li><li>Fila respeitada e desculpas frequentes: «sorry» até quando não é culpa de ninguém.</li><li>O understatement, que você encontra a fundo no Módulo 12.</li></ul></div>'
        + '<div class="card"><p class="k">Três expressões</p><ul class="lista"><li><b>Cheers</b>: obrigado (informal)</li><li><b>Shall we…?</b>: vamos…?</li><li><b>I\'m afraid…</b>: infelizmente…</li></ul></div></div>'
        + tabela(["Britânico", "Americano", "Português"], [["lift", "elevator", "elevador"], ["flat", "apartment", "apartamento"], ["queue", "line", "fila"], ["bill", "check", "a conta"]])
        + '<h2>Para a sua FIA</h2><div class="card"><ul class="lista"><li><b>Rádio:</b> «The Bottom Line», da BBC Radio 4, com conversas sobre negócios.</li><li><b>Podcast:</b> «6 Minute English», da BBC Learning English.</li></ul></div>'
        + '<p class="nota">A oferta de programas muda; se um item sair do ar, procure um equivalente da mesma fonte.</p>', R)
    return {"titulo": "Imersão Cultural · Reino Unido", "itens": [{"tipo": "html", "titulo": "Reino Unido: o inglês britânico no trabalho", "url": url}]}


def revisao():
    secoes = [{"titulo": "Caça aos erros", "sub": "As anotações que o Bruno escreveu no avião: «Toronto notes. Have a pharmacy across the street. The office is in the 12th floor. How I get to the market? Three blocks and left. This muffins were great. My coat was two hundreds dollars, plus tax. Sarah gave me some informations. Please, send me a taxi! I want to make a devolution of the coat.» Corrija cada trecho.", "itens": [
        corr("«Have a pharmacy across the street.»", ["There's a pharmacy across the street", "There is a pharmacy across the street"]),
        corr("«The office is in the 12th floor.»", ["The office is on the 12th floor"]),
        corr("«How I get to the market?»", ["How do I get to the market?"]),
        corr("«This muffins were great.»", ["These muffins were great"]),
        corr("«two hundreds dollars»", ["two hundred dollars"]),
        corr("«some informations»", ["some information"]),
        corr("«Please, send me a taxi!»", ["Could you send me a taxi, please?", "Could you send me a taxi?", "Could you call me a taxi, please?"]),
        corr("«I want to make a devolution of the coat.»", ["I'd like to return the coat", "I would like to return the coat", "I want to return the coat"]),
    ]}, {"titulo": "Quiz relâmpago", "sub": "Uma pergunta por aula, com os atalhos do módulo.", "itens": [
        mc("Aula 1 · Para achar um café numa cidade nova:", ["Is there a café near here?", "Have a café near here?", "There café near?"], 0),
        mc("Aula 2 · «The meeting room is ___ the 14th floor.»", ["on", "in", "at"], 0),
        mc("Aula 3 · Para entender um caminho, ouça:", ["as palavras-chave: straight, left, right, block", "cada palavra", "só o nome da rua"], 0),
        mc("Aula 4 · «___ cookies over there look good.» (longe, plural)", ["Those", "These", "That"], 0),
        mc("Aula 5 · «Plus tax» quer dizer:", ["o imposto é somado no caixa", "o imposto já está incluído", "não tem imposto"], 0),
        mc("Aula 6 · «How ___ time do we have?»", ["much", "many", "any"], 0),
        mc("Aula 7 · No balcão, a forma mais natural:", ["Can I get a latte, please?", "I want a latte.", "Give me a latte."], 0),
        mc("Aula 8 · O pedido mais educado:", ["Could you check the invoice, please?", "Please, check the invoice.", "Check the invoice."], 0),
        mc("Aula 9 · «Can't» se reconhece pela:", ["vogal longa e forte", "letra t bem marcada", "palavra not"], 0),
        mc("Aula 10 · O dinheiro de volta é:", ["refund", "devolution", "return money"], 0),
    ]}]
    url, total = pagina_exercicios("m3/revisao-quiz.html", "Módulo 3 · Revisão Inteligente", "Caça aos erros e quiz do Módulo 3",
        "Oito correções e dez perguntas rápidas. Depois, marque o semáforo na página seguinte.", secoes, R)
    sem = pagina_livre("m3/revisao-semaforo.html", "Módulo 3 · Revisão Inteligente", "O semáforo do Módulo 3",
        "Verde: consigo sem pensar. Amarelo: consigo com esforço. Vermelho: ainda não. Cada amarelo ou vermelho mostra qual aula rever.",
        semaforo([("Perguntar o que existe com Is there…?", "Aula 1"), ("Dizer onde fica um lugar com in, on e at", "Aula 2"), ("Pedir e entender um caminho", "Aula 3"), ("Apontar com this, these, that e those", "Aula 4"), ("Entender preços e o imposto", "Aula 5"), ("Pedir informação e conselho sem plural", "Aula 6"), ("Pedir num café ou restaurante", "Aula 7"), ("Fazer pedidos com could you", "Aula 8"), ("Diferenciar can e can't", "Aula 9"), ("Resolver um problema de compra ou serviço", "Aula 10")])
        + '<p class="nota">Nada aqui é salvo: é um retrato honesto para você decidir o que rever antes do Checkpoint.</p>', R)
    return {"titulo": "Revisão Inteligente", "itens": [
        video("Vídeo · O Bruno conta a semana para a Júlia"),
        {"tipo": "html", "titulo": f"Caça aos erros e quiz ({total})", "url": url, "exercicios": total},
        {"tipo": "html", "titulo": "Semáforo: o que rever", "url": sem},
    ]}


# As falas dos atendentes no Checkpoint (o roteiro descreve as situações; as falas foram escritas na montagem).
SITUACOES = [
    ("1 · No café", ["Hi there! What can I get you?", "Sure. For here or to go?", "Anything else?"]),
    ("2 · O caminho", ["Good morning! How can I help you?", "Sure. Go out of the hotel, turn right and walk two blocks. It's on your left, next to the bank."]),
    ("3 · A cobrança errada", ["Here's your bill. Is everything OK?", "Oh, I'm sorry about that. Let me check.", "You're right. I'll remove it now. Thanks for letting us know!"]),
]


def checkpoint():
    url = pagina_livre("m3/checkpoint.html", "Módulo 3 · Checkpoint", "Três situações em áudio",
        "A tarefa que fecha o módulo e libera o Módulo 4. No item seguinte, «Entregar o Checkpoint», o atendente fala e você responde, situação por situação.",
        tabela(["Situação", "O que acontece", "Você precisa"], [
            ["1. Café", "A barista pergunta «What can I get you?» e depois «For here or to go?»", "Pedir uma bebida e um item, responder e fechar com «that's it»"],
            ["2. Caminho", "Você está no hotel e precisa chegar a uma reunião a dois quarteirões", "Perguntar com «How do I get to…?» e confirmar repetindo"],
            ["3. Cobrança errada", "A conta do hotel tem um café da manhã que você não tomou", "Descrever o problema e pedir a correção com «There's a problem with… Could you…?»"],
        ])
        + '<div class="grid2"><div class="card"><p class="k">Versões</p><ul class="lista"><li><b>Guiada:</b> com a moldura de cada fala (tabela acima)</li><li><b>Padrão:</b> sem moldura, ouvindo o atendente</li><li><b>Ampliada:</b> na situação 3, imagine que o atendente diz «We can\'t remove it now» e negocie uma solução</li></ul></div>'
        + '<div class="card dark"><p class="k">Autoavaliação</p><p style="margin:0">«Eu consigo resolver três situações do dia a dia: pedir, perguntar o caminho e reclamar de uma cobrança.» Escolha uma: <b>consigo com ajuda · sozinho · e já usei no trabalho · ainda não</b>, e escreva junto com a entrega.</p></div></div>'
        + '<div class="card"><p class="k">Antes de enviar</p>' + checklist(["Pedi com «Can I get…?» ou «I'd like…»", "Perguntei o caminho com o motor do", "Confirmei o caminho repetindo", "Descrevi o problema e pedi com «Could you…?»", "Agradeci no fim"]) + "</div>", R)
    m = missao("Entregar o Checkpoint do Módulo 3",
        "Faça as três situações: o atendente fala e você responde, sem ler. Escolha a versão guiada, padrão ou ampliada.\n\nNo texto, escreva a sua autoavaliação: consigo com ajuda · sozinho · e já usei no trabalho · ainda não.", None, "audio_texto",
        conversa={"situacoes": [{"titulo": t, "falas": [{"texto": f, "audio": M.audio(f, S)} for f in falas]} for t, falas in SITUACOES]})
    m["conclui_modulo"] = True
    return {"titulo": "Checkpoint · Três situações", "itens": [{"tipo": "html", "titulo": "Checkpoint: três situações em áudio", "url": url}, m]}


def gerar():
    fases = [{"titulo": "Boas-vindas", "itens": [video("Vídeo 0 · Boas-vindas ao Módulo 3")]}]
    for a in AULAS:
        fases.append(montar_aula(3, a, R, SUB))
        if a["n"] == 4:
            fases.append(pronuncia())
        if a["n"] == 6:
            fases.append(aprender())
        if a["n"] == 9:
            fases.append(ouvido())
    fases += [imersao(), revisao(), checkpoint()]
    return {
        "titulo": "Módulo 3 · Getting things done",
        "descricao": "A primeira viagem do Bruno a Toronto, em março: hotel, escritório, café, loja, restaurante e aeroporto. There is, lugares, direções, preços, pedidos com could you e can × can't. Termina com três situações em áudio.",
        "capa": "/capas-prontas/pronta-ondas.jpg",
        "fases": fases,
    }
