"""Inglês Chave · Módulo 5 · What happened (roteiro de 11/12/2026, versão 1 para validação do professor).
Abre a Ampliação: vídeo 0A de abertura da etapa, narradora nas explicações (cerca de 1/3 em inglês) e o Bruno
que se corrige sozinho. As respostas certas, as cenas, as falas e as Missões vêm do roteiro; as alternativas
erradas das questões de escolha, o quiz e o semáforo foram escritos para a plataforma e passam pela validação."""
import motor_ingles as M
from motor_ingles import falar, livre, montar_aula
from gerar import pagina_exercicios, pagina_livre, tabela
from base import checklist, corr, fill, match, mc, missao, order, semaforo, video

R = "Inglês Chave · Módulo 5"
SUB = "Maio, depois da visita da Sarah a Curitiba: o Bruno conta como foi."


def ouvir(p, fala, voz, o, e=""):
    return mc(p, o, 0, e + f' <small>Áudio: «{fala}»</small>', audio=fala, voz=voz)


def ouvir_fill(p, fala, voz, a, e=""):
    return fill(p, a, e + f' <small>Áudio: «{fala}»</small>', audio=fala, voz=voz)


AULAS = [
    # ---------------------------------------------------------------- AULA 1
    {
        "n": 1, "entrega": "audio",
        "titulo": "I worked: o past simple",
        "lead": "Contar o que você fez na semana passada com verbos regulares.",
        "objetivo": "Contar o que fez na semana passada com verbos regulares no past simple.",
        "atalho": ("Regra de bolso", "O -ed vale para todas as pessoas: I worked, she worked, they worked. Nada muda na terceira pessoa."),
        "armadilha": "«Last week we work all day»: com marcador de passado, o verbo precisa ir para o passado: we worked.",
        "cena_nar": "Segunda-feira, 17 de maio. A Sarah voltou para Toronto no sábado. O Dan liga de Chicago.",
        "cena": [("Dan", "Hey, Bruno! So, how was the week with Sarah?"), ("Bruno", "It was great! She arrived on Wednesday, and on Thursday we work all day. Sorry, we worked all day."), ("Dan", "I watched the recording of your presentation. You looked very calm."), ("Bruno", "Thanks! We planned everything. I prepared the slides, Marina checked the routes, and Caio tested the system twice."), ("Dan", "And Sarah? Did she like the office?"), ("Bruno", "She loved it. She talked to everybody and stayed until seven.")],
        "explicacao": [
            "Let's listen to Bruno again. He's talking about last week: we worked, I prepared, Marina checked, Caio tested, she stayed. All these verbs end in -ed. This is the past simple.",
            "Para contar o que aconteceu e terminou, o inglês usa o past simple. Nos verbos regulares, basta acrescentar -ed: work vira worked, plan vira planned, stay vira stayed. E a regra de bolso da aula é um alívio depois do Módulo 2: no passado não existe -s da terceira pessoa. I worked, she worked, the team worked.",
            "Repare também no que o Bruno fez: disse «we work», percebeu e se corrigiu, «sorry, we worked». Na Ampliação, você vai ver isso nas cenas, porque se corrigir sozinho é uma habilidade de quem fala bem. Na escrita: verbo terminado em -e só ganha -d (arrive, arrived), e alguns verbos curtos dobram a consoante (plan, planned; stop, stopped).",
        ],
        "historia": [
            mc("«On Thursday, we ___ all day.»", ["worked", "work", "works"], 0),
            mc("Quem testou o sistema?", ["Caio", "Marina", "Bruno"], 0),
            fill("«I ___ the slides.» (prepare)", "prepared"),
            match("Ligue cada verbo ao passado:", [["plan", "planned"], ["stop", "stopped"], ["arrive", "arrived"], ["check", "checked"]]),
            ouvir("O que o Dan achou do Bruno?", "You looked very calm.", "dan", ["Pareceu muito calmo", "Pareceu nervoso", "Pareceu cansado"]),
            ouvir_fill("Ouça e complete: «She talked to everybody and ___ until seven.»", "She loved it. She talked to everybody and stayed until seven.", "bruno", "stayed"),
            corr("Corrija: «Last week Sarah visit our office.»", ["Last week Sarah visited our office", "Last week, Sarah visited our office"]),
        ],
        "trabalho": [
            livre("Complete: «Last week, I ___ and I ___.» (dois verbos regulares do seu trabalho)", "Last week, I finished the budget and I called two suppliers."),
            fill("Em inglês: «Ontem eu liguei para o cliente e mandei a proposta por e-mail.» (call, email)", ["Yesterday I called the client and emailed the proposal", "Yesterday, I called the client and emailed the proposal", "I called the client yesterday and emailed the proposal"]),
            mc("«My manager ___ the report on Friday.»", ["approved", "approve", "approves"], 0),
            mc("Você disse «I work late yesterday» numa call. O que fazer?", ["Corrigir na hora, sem drama: «Sorry, I worked late yesterday.»", "Parar e pedir desculpas pelo inglês.", "Seguir em frente e torcer para ninguém notar."], 0),
            falar("Três coisas que você fez na semana passada, com verbos regulares.", "Last week, I visited a client, I updated our report and I organized a workshop."),
        ],
        "missao": ("A sua semana passada", "Grave 30 segundos sobre a sua semana passada com pelo menos cinco verbos regulares no passado. Se errar, corrija-se na própria gravação."),
        "prof": ("Status da equipe", "Escreva três linhas de status para um colega de outro país: o que a sua equipe fez na semana passada."),
        "banco": [("How was the week?", "Como foi a semana?", "So, how was the week with Sarah?"), ("watch the recording", "ver a gravação", "I watched the recording of your presentation."), ("look calm", "parecer calmo", "You looked very calm."), ("stay until", "ficar até", "She stayed until seven.")],
    },
    # ---------------------------------------------------------------- AULA 2
    {
        "n": 2, "entrega": "audio_texto",
        "titulo": "Went, had, made: os irregulares que mais aparecem",
        "lead": "Os vinte verbos irregulares que cobrem quase toda conversa.",
        "objetivo": "Usar os vinte verbos irregulares mais frequentes para contar um dia de trabalho ou de passeio.",
        "atalho": ("Regra de bolso", "Vinte irregulares cobrem quase toda conversa: went, had, got, made, said, took, came, saw, gave, told, thought, knew, left, met, bought, brought, ate, felt, found, sent."),
        "armadilha": "«We eated, we goed, she taked»: aplicar o -ed a verbo irregular. A forma certa se aprende como palavra nova: ate, went, took.",
        "cena_nar": "O Dan quer saber como foi a quarta-feira, o primeiro dia da Sarah.",
        "cena": [("Dan", "So what did you do on Wednesday?"), ("Bruno", "I went to the airport at nine to meet her. Then we had lunch in Santa Felicidade."), ("Dan", "Santa Felicidade?"), ("Bruno", "It's the Italian neighborhood. We eated… no, we ate a lot. Sarah said it was the best polenta of her life."), ("Dan", "Ha! I knew she'd love the food."), ("Bruno", "In the afternoon, she met the team, and Fernanda gave her a tour of the office. She took a lot of pictures."), ("Dan", "Did she bring the Toronto mugs?"), ("Bruno", "Yes! She brought one for each person.")],
        "explicacao": [
            "Bruno is telling Dan about Sarah's first day. Listen to the verbs: went, had, met, gave, took, brought. They don't end in -ed. They are irregular verbs.",
            "Os verbos irregulares são poucos, mas são justamente os mais usados. Com cerca de vinte, você conta quase qualquer história de trabalho ou de fim de semana. Não tente decorar a tabela inteira de uma vez: aprenda esses vinte com uma frase sua para cada um, como no Banco Chave. I went to the airport. We had lunch. She took pictures.",
            "O erro do Bruno é o mais natural do mundo: aplicar a regra do -ed a um verbo irregular. Eated, goed, taked. Até crianças nativas fazem isso enquanto aprendem. Uma dica para memorizar: agrupe pelo som. Bought, brought e thought rimam. Met, left, felt e sent terminam todos em t.",
        ],
        "historia": [
            mc("«I ___ to the airport at nine.»", ["went", "goed", "go"], 0),
            mc("Quem fez o tour do escritório com a Sarah?", ["Fernanda", "Marina", "Dan"], 0),
            fill("«She ___ one for each person.» (bring)", "brought"),
            match("Ligue cada verbo ao passado:", [["take", "took"], ["meet", "met"], ["give", "gave"], ["eat", "ate"]]),
            ouvir("O que a Sarah achou da polenta?", "Sarah said it was the best polenta of her life.", "bruno", ["A melhor da vida dela", "Pesada demais", "Parecida com a de Toronto"]),
            ouvir_fill("Ouça e complete: «In the afternoon, she ___ the team.»", "In the afternoon, she met the team.", "bruno", "met"),
            corr("Corrija: «We goed to Santa Felicidade and eated pasta.»", ["We went to Santa Felicidade and ate pasta"]),
        ],
        "trabalho": [
            livre("Complete: «Yesterday, I ___ to work at ___ and I ___ lunch with ___.»", "Yesterday, I got to work at 8:30 and I had lunch with my team."),
            fill("Em inglês: «Eu conheci o novo diretor e ele me deu um feedback ótimo.»", ["I met the new director, and he gave me great feedback", "I met the new director and he gave me great feedback", "I met the new director, and he gave me some great feedback"]),
            mc("«I ___ the contract to the client this morning.» (send)", ["sent", "sended", "send"], 0),
            mc("Para contar que você levou um cliente para almoçar:", ["I took the client out for lunch.", "I carried the client to lunch.", "I bringed the client to lunch."], 0),
            falar("Conte um dia de trabalho marcante usando cinco verbos da lista.", "I got there early, I met the client, we had a long meeting, I made some notes and I left at six."),
        ],
        "missao": ("Os seus vinte irregulares", "Escreva a sua lista dos vinte irregulares, cada um com uma frase verdadeira da sua vida. Grave cinco delas."),
        "prof": ("A última visita", "Conte em 40 segundos a última visita de um cliente ou fornecedor à sua empresa: quando chegou, o que fizeram, o que ele achou."),
        "banco": [("meet someone at the airport", "buscar alguém no aeroporto", "I went to the airport to meet her."), ("give someone a tour", "mostrar o lugar a alguém", "Fernanda gave her a tour of the office."), ("take pictures", "tirar fotos", "She took a lot of pictures."), ("the best… of my life", "o melhor… da minha vida", "It was the best polenta of her life.")],
    },
    # ---------------------------------------------------------------- AULA 3
    {
        "n": 3, "entrega": "texto",
        "titulo": "Did you…?: o terceiro motor",
        "lead": "Perguntar e negar no passado com did e didn't.",
        "objetivo": "Fazer perguntas e negativas no passado com did e didn't e responder com respostas curtas.",
        "atalho": ("Motor", "Did carrega o passado. Com ele, o verbo volta à forma básica: Did you see? I didn't see."),
        "armadilha": "«Did you saw? I didn't went»: marcar o passado duas vezes. Se tem did, o verbo fica no básico.",
        "cena_nar": "Agora é o Bruno quem pergunta pela semana do Dan.",
        "cena": [("Bruno", "And you, Dan? Did you saw… sorry, did you see Sarah's email? She sent the notes on Friday."), ("Dan", "No, I didn't. I didn't check my email this weekend."), ("Bruno", "Good for you! Did you go to the conference in Denver?"), ("Dan", "Yes, I did. It was OK. I didn't learn much, but I met some great people."), ("Bruno", "Did you present?"), ("Dan", "No, I didn't. Maybe next year."), ("Bruno", "OK. Did you get the link to the demo recording?"), ("Dan", "Yep, got it. Thanks.")],
        "explicacao": [
            "This is the third engine: did. In the past, did makes questions and negatives. Did you see? I didn't check. Did you present? No, I didn't.",
            "Você conheceu o motor do no Módulo 2: Do you work on Fridays? O did é o mesmo motor, no passado, e funciona igual para todas as pessoas: did you, did she, did they. A regra é uma só: o passado fica no did, e o verbo volta à forma básica. Did you see, e nunca did you saw. I didn't go, e nunca I didn't went.",
            "Repare nas respostas do Dan: Yes, I did. No, I didn't. É assim que se responde no dia a dia, sem repetir a frase inteira. E o «got it» no fim é a forma casual de dizer «recebi» ou «entendi», com o passado de get.",
        ],
        "historia": [
            mc("«Did you ___ Sarah's email?»", ["see", "saw", "seen"], 0),
            mc("O Dan apresentou na conferência?", ["Não", "Sim", "Ele não foi à conferência"], 0),
            fill("«I ___ check my email this weekend.»", ["didn't", "did not"]),
            order("Monte a pergunta:", "Did you go to the conference?"),
            ouvir("Como foi a conferência para o Dan?", "I didn't learn much, but I met some great people.", "dan", ["Aprendeu pouco, mas conheceu gente boa", "Aprendeu muito, mas não conheceu ninguém", "Não gostou de nada"]),
            ouvir_fill("Ouça e complete: «Yep, ___ it. Thanks.»", "Yep, got it. Thanks.", "dan", "got"),
            corr("Corrija: «Did she liked the office? I didn't saw her email.»", ["Did she like the office? I didn't see her email", "Did she like the office? I did not see her email"]),
        ],
        "trabalho": [
            mc("Para confirmar se o cliente recebeu a proposta:", ["Did you get the proposal?", "Did you got the proposal?", "You received the proposal?"], 0),
            fill("Em inglês: «Você falou com o fornecedor?» «Não, não falei.»", ["Did you talk to the supplier? No, I didn't", "Did you speak to the supplier? No, I didn't", "Did you talk to the supplier? No, I didn't."]),
            livre("Uma coisa que você não fez ontem e por quê: «I didn't ___ because ___.»", "I didn't go to the gym because I worked late."),
            mc("Resposta curta para «Did you send the invoice?» (sim)", ["Yes, I did.", "Yes, I sent.", "Yes, I send it."], 0),
            falar("Faça quatro perguntas com did para um colega sobre o fim de semana dele.", "Did you travel? Did you see the game? Did you get some rest? Did you go out?"),
        ],
        "missao": ("Duas perguntas com did", "Na próxima conversa de segunda-feira, em inglês ou por escrito, faça duas perguntas com did a um colega e anote as respostas."),
        "prof": ("Follow-up", "Escreva uma mensagem de follow-up com duas perguntas no passado: Did you get…? Did you have a chance to…?"),
        "banco": [("Did you get…?", "Você recebeu…?", "Did you get the link?"), ("Got it.", "Recebi. Entendi.", "Yep, got it. Thanks."), ("Good for you!", "Que bom! Fez bem!", "You didn't check email? Good for you!"), ("Did you have a chance to…?", "Você conseguiu…?", "Did you have a chance to read the notes?")],
    },
    # ---------------------------------------------------------------- AULA 4
    {
        "n": 4, "entrega": "audio",
        "titulo": "Worked, played, wanted: os três sons do -ed",
        "lead": "Pronunciar o -ed sem criar sílaba onde não tem.",
        "objetivo": "Pronunciar o -ed do passado de três jeitos e só acrescentar sílaba depois de t e d.",
        "atalho": ("Escuta", "Só -ted e -ded ganham sílaba: wanted, needed. Nos outros, o -ed é só um som: worked /t/, played /d/."),
        "armadilha": "«Work-ed», «check-ed»: ler o -ed como sílaba. O passado fica pesado e, às vezes, irreconhecível.",
        "cena_nar": "Na mesma call, o Bruno conta como foi a preparação da demonstração.",
        "cena": [("Bruno", "On Wednesday night, we work-ed… we worked until ten."), ("Dan", "Ten? Wow. What did you do?"), ("Bruno", "Caio checked the server twice. Marina updated the maps. We wanted everything perfect."), ("Dan", "And you started the demo at two, right?"), ("Bruno", "Yes. Fernanda opened, I presented the new routes, and Sarah loved the map.")],
        "explicacao": [
            "Listen: worked, checked, loved, played. One syllable. Now: wanted, started, updated, needed. Two or more. Only verbs ending in a t or d sound get an extra syllable.",
            "O português lê todas as letras, então o brasileiro tende a dizer work-ed, check-ed. Em inglês, o -ed tem três sons. Depois de sons surdos, como k, p, s, sh e ch, ele soa /t/: worked, stopped, fixed. Depois dos outros sons, soa /d/: played, loved, called. E só depois de t e d vira uma sílaba nova, /ɪd/: wanted, needed, started.",
            "Não precisa pensar em surdo e sonoro no meio da conversa. Guarde a parte que mais pesa: na dúvida, não crie sílaba. Worked soa quase como «uórkt». A Pronúncia em Foco deste módulo trata do assunto com o professor mostrando a boca; aqui, o foco é ouvir e classificar.",
        ],
        "historia": [
            mc("Qual tem uma sílaba a mais?", ["started", "worked", "loved"], 0),
            mc("Até que horas a equipe trabalhou na quarta?", ["Dez da noite", "Duas da tarde", "Meia-noite"], 0),
            fill("«Marina ___ the maps.» (update)", "updated"),
            match("Ligue cada som a um verbo:", [["/t/", "checked"], ["/d/", "loved"], ["/ɪd/", "wanted"]]),
            ouvir("Quantas sílabas em «worked»?", "We worked until ten.", "bruno", ["Uma", "Duas", "Três"]),
            ouvir_fill("Ouça e complete: «We ___ everything perfect.»", "We wanted everything perfect.", "bruno", "wanted"),
            mc("O Bruno diz «We work-ed until ten», com duas sílabas. Como fica?", ["worked, com uma sílaba", "work-ed, está certo", "work-id, com som de i"], 0),
        ],
        "trabalho": [
            mc("Qual destes ganha sílaba?", ["needed", "called", "fixed"], 0),
            livre("Três verbos regulares que você usa no trabalho, no passado, com o som do -ed.", "presented /ɪd/ · emailed /d/ · booked /t/"),
            fill("Em inglês: «Ontem eu revisei o relatório e liguei para o fornecedor.» (review, call)", ["Yesterday I reviewed the report and called the supplier", "Yesterday, I reviewed the report and called the supplier"]),
            mc("Você não tem certeza se o -ed vira sílaba. O que fazer?", ["Pronunciar sem sílaba extra, a não ser depois de t ou d.", "Pronunciar sempre a sílaba, por segurança.", "Evitar o passado e usar o presente."], 0),
            falar("Leia em voz alta: I worked, I booked, I called, I emailed, I started, I updated.", "Uma sílaba nos quatro primeiros; duas em started; três em updated."),
        ],
        "missao": ("Seis verbos, seis sons", "Grave 30 segundos sobre um projeto que você terminou, com seis verbos regulares. Ouça e confira o som de cada -ed."),
        "prof": ("O resumo do projeto", "Grave o resumo do seu último projeto para um colega estrangeiro: o que vocês planejaram, testaram e entregaram."),
        "banco": [("work until", "trabalhar até", "We worked until ten."), ("check twice", "conferir duas vezes", "Caio checked the server twice."), ("update the maps", "atualizar os mapas", "Marina updated the maps."), ("want everything perfect", "querer tudo perfeito", "We wanted everything perfect.")],
    },
    # ---------------------------------------------------------------- AULA 5
    {
        "n": 5, "entrega": "audio",
        "titulo": "Ago, last, yesterday: marcar o tempo",
        "lead": "Situar os fatos no tempo.",
        "objetivo": "Situar fatos no tempo com ago, last, yesterday e in + mês ou ano.",
        "atalho": ("Regra de bolso", "Ago vem depois do tempo: two days ago. Last vem antes e sem the: last week, last Monday."),
        "armadilha": "«In the last week» para dizer semana passada. O natural é last week. E «há dois dias» é two days ago.",
        "cena_nar": "O Dan pergunta quando a Sarah foi embora.",
        "cena": [("Dan", "So Sarah left on Saturday?"), ("Bruno", "Yes, two days ago. Fernanda took her to the airport."), ("Dan", "I talked to her yesterday. She sounded really happy."), ("Bruno", "Good! In the last week… sorry, last week we had five meetings with her in three days."), ("Dan", "Five? That's intense. When was the last time someone from Toronto visited Curitiba?"), ("Bruno", "Never! Sarah was the first. The acquisition was in January, only four months ago.")],
        "explicacao": [
            "When did it happen? Listen to Bruno and Dan: two days ago, yesterday, last week, in January. These words put the story on the timeline.",
            "Quatro marcadores resolvem quase tudo. Yesterday é ontem. Ago corresponde ao «há» ou «atrás» do português e vem depois do tempo: two days ago, a month ago. Last vem antes e não leva the: last week, last month, last Monday. E para mês e ano, in: in January, in 2019.",
            "A armadilha vem da tradução: «na última semana» vira «in the last week». Essa forma existe, mas quer dizer «nos últimos sete dias», com o present perfect do Módulo 6. Para algo da semana passada, é só last week. E «há dois dias» nunca é «there are two days»: é two days ago.",
        ],
        "historia": [
            mc("«Sarah left two days ___.»", ["ago", "before", "last"], 0),
            mc("Quando o Dan falou com a Sarah?", ["Ontem", "Há dois dias", "Na semana passada"], 0),
            fill("«___ week, we had five meetings with her.»", "Last"),
            order("Monte a frase:", "The acquisition was four months ago."),
            ouvir("Como a Sarah parecia?", "She sounded really happy.", "dan", ["Muito feliz", "Cansada", "Preocupada"]),
            ouvir_fill("Ouça e complete: «The acquisition was ___ January.»", "The acquisition was in January, only four months ago.", "bruno", "in"),
            corr("Corrija: «In the last month, I visited a client. There are three days I sent the report.»", ["Last month, I visited a client. I sent the report three days ago", "Last month I visited a client. I sent the report three days ago"]),
        ],
        "trabalho": [
            livre("Complete: «I started at my company ___ ago.» · «I took my last vacation ___.»", "I started at my company three years ago. I took my last vacation in March."),
            fill("Em inglês: «Mandei o contrato há uma semana e o cliente respondeu ontem.»", ["I sent the contract a week ago, and the client replied yesterday", "I sent the contract a week ago and the client replied yesterday", "I sent the contract one week ago, and the client replied yesterday"]),
            mc("«I met the CEO ___ Tuesday.» (a terça passada)", ["last", "in the last", "ago"], 0),
            mc("Para dizer que a reunião com o cliente foi há duas semanas:", ["The meeting with the client was two weeks ago.", "The meeting with the client was there are two weeks.", "The meeting with the client was in the last two weeks."], 0),
            falar("A linha do tempo do seu último mês: quatro fatos com ago, last, yesterday e in.", "Three weeks ago, I started a new project. Last Monday, I met the team. Yesterday, I sent the plan. In June, we launch."),
        ],
        "missao": ("O seu último mês", "Grave a linha do tempo do seu último mês de trabalho: quatro fatos, cada um com um marcador diferente."),
        "prof": ("Cronologia do projeto", "Escreva para um colega estrangeiro a cronologia de um projeto em quatro linhas, com datas e marcadores."),
        "banco": [("two days ago", "há dois dias", "Sarah left two days ago."), ("sound happy", "parecer feliz (pela voz)", "She sounded really happy."), ("That's intense.", "Que puxado.", "Five meetings in three days? That's intense."), ("the last time", "a última vez", "When was the last time someone visited?")],
    },
    # ---------------------------------------------------------------- AULA 6
    {
        "n": 6, "entrega": "audio",
        "titulo": "Was, were: como estava",
        "lead": "Descrever o tempo, o lugar e as pessoas no passado.",
        "objetivo": "Descrever como estavam o tempo, o lugar, as pessoas e o clima de um evento com was e were.",
        "atalho": ("Regra de bolso", "Was para I, he, she e it; were para you, we e they. Pergunta? Inverta: Was it cold? Were you nervous?"),
        "armadilha": "«I born in Curitiba»: nascer, em inglês, se diz com was. I was born in Curitiba.",
        "cena_nar": "O Dan quer saber como estava Curitiba.",
        "cena": [("Dan", "How was the weather? I heard Curitiba is cold."), ("Bruno", "It was cold in the morning, about eight degrees, but the afternoons were sunny."), ("Dan", "And were the restaurants good?"), ("Bruno", "They were full, but the food was amazing."), ("Bruno", "Sarah asked a lot about the city. I born here… sorry, I was born here, so I was the tour guide."), ("Dan", "The perfect guide! Were you nervous at the demo?"), ("Bruno", "Yes, I was. We were all a bit nervous.")],
        "explicacao": [
            "Bruno is describing the visit: it was cold, the afternoons were sunny, the restaurants were full, we were nervous. Was and were are the past of am, is and are.",
            "Am e is viram was; are vira were. Então: I was, he was, it was; you were, we were, they were. Para perguntar, o was e o were trocam de lugar com a pessoa, como no presente: Was it cold? Were you nervous? E a negativa é wasn't e weren't.",
            "A armadilha é um clássico: I born. Em inglês, nascer se diz com was: I was born in Curitiba. Where were you born? Repare também no papel do was numa conversa: ele descreve o cenário. O que aconteceu fica com os outros verbos (we went, she met); como estava fica com was e were (it was cold, they were full).",
        ],
        "historia": [
            mc("«The afternoons ___ sunny.»", ["were", "was", "are"], 0),
            mc("Quantos graus fazia de manhã?", ["Cerca de oito", "Cerca de dezoito", "Cerca de dois"], 0),
            fill("«Yes, I was. We ___ all a bit nervous.»", "were"),
            order("Monte a pergunta:", "Were you nervous at the demo?"),
            ouvir("Como estavam os restaurantes?", "They were full, but the food was amazing.", "bruno", ["Lotados", "Vazios", "Fechados"]),
            ouvir_fill("Ouça e complete: «How ___ the weather?»", "How was the weather? I heard Curitiba is cold.", "dan", "was"),
            corr("Corrija: «Sarah born in Toronto? The meetings was long.»", ["Was Sarah born in Toronto? The meetings were long"]),
        ],
        "trabalho": [
            livre("Complete: «I was born in ___. My first job was ___.»", "I was born in Recife. My first job was at a bank."),
            fill("Em inglês: «A reunião foi produtiva, mas os clientes estavam cansados.»", ["The meeting was productive, but the clients were tired", "The meeting was productive but the clients were tired"]),
            mc("«___ the hotel OK?» (pergunta a um colega que viajou)", ["Was", "Were", "Did"], 0),
            mc("Para perguntar como foi a viagem de um colega:", ["How was your trip?", "How were your trip?", "How did your trip?"], 0),
            falar("Descreva o último evento de trabalho de que você participou: lugar, pessoas, clima e resultado.", "It was in São Paulo. The venue was huge, the speakers were great and I was a bit tired at the end."),
        ],
        "missao": ("Um evento recente", "Grave 40 segundos sobre um evento de trabalho recente: como estava o lugar, como estavam as pessoas e como você estava."),
        "prof": ("How was the conference?", "Responda por escrito «How was the conference?» para um diretor que não foi: três frases com was e were."),
        "banco": [("How was…?", "Como foi…?", "How was the weather?"), ("I was born in…", "Nasci em…", "I was born here, in Curitiba."), ("be full", "estar lotado", "The restaurants were full."), ("a bit nervous", "um pouco nervoso", "We were all a bit nervous.")],
    },
    # ---------------------------------------------------------------- AULA 7
    {
        "n": 7, "entrega": "audio",
        "titulo": "My weekend: contar o fim de semana",
        "lead": "A conversa de segunda-feira, com o get no passado.",
        "objetivo": "Contar o próprio fim de semana numa conversa de segunda-feira, usando get no passado.",
        "atalho": ("Palavra-coringa", "Get no passado resolve muita coisa: got home, got up late, got some rest, got there."),
        "armadilha": "«We lost the bus»: perder um horário é miss. Lose é perder um objeto: I lost my keys.",
        "cena_nar": "Chega de trabalho: o Dan pergunta pelo fim de semana.",
        "cena": [("Dan", "Enough work. How was your weekend? Did you get some rest?"), ("Bruno", "A little. On Saturday, Júlia's car was at the mechanic, so we took the bus to Barigui Park with Alice."), ("Dan", "Nice. Did she like it?"), ("Bruno", "She loved it. She fed the ducks. But on the way back, we lost the bus. I mean, we missed the bus, and we waited forty minutes."), ("Dan", "Oh, no!"), ("Bruno", "We got home at eight, very tired. On Sunday, I got up late, and we had lunch with my parents."), ("Dan", "Sounds like a good weekend. I got a new bike, so I rode by the lake.")],
        "explicacao": [
            "It's Monday, and Dan asks the classic question: How was your weekend? Bruno tells a short story: the bus, the park, the ducks, the lunch with his parents.",
            "A conversa de segunda-feira é um pequeno ritual em muitas empresas internacionais. Ninguém espera um relatório: duas ou três frases e uma pergunta de volta, como você treinou no Módulo 2. E o get é o grande coringa dessa conversa: got home é chegar em casa, got up é levantar, got some rest é descansar, got a new bike é comprar ou ganhar uma bicicleta.",
            "A armadilha muda o sentido: lost the bus. Lose é perder algo que some, como as chaves ou o celular. Perder o ônibus, o voo, a reunião ou o prazo é miss: I missed the bus. I missed the deadline. E miss também é sentir falta: I miss Toronto. O contexto resolve.",
        ],
        "historia": [
            mc("«On the way back, we ___ the bus.»", ["missed", "lost", "lose"], 0),
            mc("Por que eles foram de ônibus?", ["O carro da Júlia estava no mecânico", "Queriam conhecer o ônibus", "O parque é longe de carro"], 0),
            fill("«We ___ home at eight, very tired.»", "got"),
            match("Ligue:", [["got home", "chegou em casa"], ["got up", "levantou"], ["got some rest", "descansou"], ["got a bike", "comprou uma bicicleta"]]),
            ouvir("O que a Alice fez?", "She fed the ducks.", "bruno", ["Deu comida aos patos", "Andou de bicicleta", "Perdeu o ônibus"]),
            ouvir_fill("Ouça e complete: «I got a new bike, so I ___ by the lake.»", "Sounds like a good weekend. I got a new bike, so I rode by the lake.", "dan", "rode"),
            corr("Corrija: «I lost my flight, so I lost the meeting.»", ["I missed my flight, so I missed the meeting", "I missed my flight so I missed the meeting"]),
        ],
        "trabalho": [
            livre("Complete: «On Saturday, I ___. On Sunday, I got up ___ and ___.»", "On Saturday, I went to the beach. On Sunday, I got up late and watched a movie."),
            fill("Em inglês: «Cheguei tarde em casa e não descansei nada.»", ["I got home late, and I didn't get any rest", "I got home late and I didn't get any rest", "I got home late, and I didn't get any rest at all"]),
            mc("«I ___ my phone at the airport.» (ele sumiu)", ["lost", "missed", "lose"], 0),
            mc("Um colega pergunta «How was your weekend?» numa call de trabalho:", ["Duas frases e uma pergunta de volta: «Quiet. I got some rest. How about you?»", "Um relato completo de todo o fim de semana.", "«Fine.» e silêncio."], 0),
            falar("Responda «How was your weekend?» com três frases e uma pergunta de volta.", "Pretty good. I went to a concert on Saturday and got up late on Sunday. How was yours?"),
        ],
        "missao": ("How was your weekend?", "Na segunda-feira, grave a resposta a «How was your weekend?» com o seu fim de semana real, em até 30 segundos."),
        "prof": ("Na abertura da reunião", "Use a sua resposta na conversa informal do início de uma reunião real, em inglês, e anote a pergunta que o colega fez de volta."),
        "banco": [("How was your weekend?", "Como foi o fim de semana?", "Enough work. How was your weekend?"), ("miss the bus", "perder o ônibus", "We missed the bus and waited forty minutes."), ("get home", "chegar em casa", "We got home at eight."), ("get some rest", "descansar", "Did you get some rest?")],
    },
    # ---------------------------------------------------------------- AULA 8
    {
        "n": 8, "entrega": "audio", "destaque": True,
        "titulo": "Narrar uma viagem",
        "lead": "Uma história de 2 minutos, com começo, ponto alto e fecho.",
        "objetivo": "Contar uma viagem ou um projeto marcante em 2 minutos, com começo, ponto alto e fecho.",
        "atalho": ("Frase-moldura", "«The best part was…» dá o centro de qualquer história; «The only problem was…» acrescenta o contraste."),
        "armadilha": "«She wanted to know the Botanical Garden»: conhecer um lugar é see ou visit. Know é conhecer uma pessoa ou saber algo.",
        "cena_nar": "Na call global de segunda à tarde, a Chloe pede para a Sarah contar como foi a viagem.",
        "cena": [("Chloe", "So, Sarah, how was Brazil?"), ("Sarah", "Amazing. It was my first time in South America. The flight was long: ten hours to São Paulo and another short flight to Curitiba."), ("Sarah", "The best part was meeting the team in person. And on Friday, Bruno took me to the Botanical Garden."), ("Bruno", "Sarah wanted to know the Botanical Garden… I mean, she wanted to see it. She saw the pictures on Instagram."), ("Sarah", "True. It was even better in person. The only problem was the cold! I didn't bring a coat."), ("Chloe", "I'm so jealous. Next time, take me with you!")],
        "explicacao": [
            "Sarah tells a short travel story. Listen to the structure: how it was, the trip, the best part, the only problem. That's all you need for a good story.",
            "Contar uma viagem ou um projeto é a Missão de destaque do módulo, e a Sarah dá o modelo. Primeiro, uma frase geral: Amazing. It was my first time in South America. Depois, dois ou três fatos em ordem. No centro, a frase-moldura: The best part was… Para dar vida, um contraste: The only problem was… E termina com uma frase curta, que deixa espaço para o outro reagir.",
            "A armadilha do Bruno é muito brasileira: conhecer um lugar. Know é conhecer uma pessoa ou saber algo: I know Sarah. I know the answer. Para lugares, use see, visit ou go to: I want to see Toronto. Ela queria conhecer o Jardim Botânico vira she wanted to see the Botanical Garden.",
        ],
        "historia": [
            mc("«The best ___ was meeting the team in person.»", ["part", "thing of", "moment of"], 0),
            mc("Qual foi o único problema da viagem da Sarah?", ["O frio", "O voo atrasado", "A comida"], 0),
            fill("«It was my first ___ in South America.»", "time"),
            mc("Qual é a ordem da história da Sarah?", ["Como foi · a viagem · o melhor · o único problema", "O único problema · o melhor · a viagem · como foi", "O melhor · como foi · o único problema · a viagem"], 0),
            ouvir("O que ela achou do Jardim Botânico?", "True. It was even better in person.", "sarah", ["Melhor do que nas fotos", "Pior do que nas fotos", "Igual às fotos"]),
            ouvir_fill("Ouça e complete: «I'm so ___. Next time, take me with you!»", "I'm so jealous. Next time, take me with you!", "chloe", "jealous"),
            corr("Corrija: «Last year I knew Lisbon. I want to know Toronto.»", ["Last year I visited Lisbon. I want to see Toronto", "Last year I visited Lisbon. I want to visit Toronto", "Last year, I visited Lisbon. I want to see Toronto"]),
        ],
        "trabalho": [
            livre("Complete: «The best part of my last trip was ___. The only problem was ___.»", "The best part of my last trip was the food. The only problem was the rain."),
            fill("Em inglês: «Eu conheci Buenos Aires em 2022 e conheci o nosso diretor lá.»", ["I visited Buenos Aires in 2022, and I met our director there", "I visited Buenos Aires in 2022 and I met our director there", "I visited Buenos Aires in 2022, and met our director there"]),
            mc("«I ___ Sarah very well.» (conhecer uma pessoa)", ["know", "visit", "see"], 0),
            mc("Um colega estrangeiro pergunta «How was your trip?». A melhor abertura:", ["Uma frase geral e o ponto alto: «Great! The best part was…»", "Começar pelo horário do voo de ida.", "«Normal.»"], 0),
            falar("★ Conte em 2 minutos uma viagem ou um projeto que marcou você.", "Frase geral, dois ou três fatos em ordem, «The best part was…», «The only problem was…» e um fecho curto."),
        ],
        "missao": ("Uma viagem ou um projeto", "★ Missão de destaque: grave um áudio de 2 minutos sobre uma viagem ou um projeto que marcou você, com a estrutura da Sarah. O monitor comenta em áudio."),
        "prof": ("Na abertura com o cliente", "Conte o mesmo projeto em 1 minuto, como faria no início de uma reunião com um cliente estrangeiro."),
        "banco": [("my first time in…", "minha primeira vez em…", "It was my first time in South America."), ("The best part was…", "O melhor foi…", "The best part was meeting the team."), ("in person", "pessoalmente", "It was even better in person."), ("I'm so jealous.", "Que inveja (boa).", "I'm so jealous. Next time, take me with you!")],
    },
    # ---------------------------------------------------------------- AULA 9
    {
        "n": 9, "entrega": "audio",
        "titulo": "First, then, in the end: sequenciar uma história",
        "lead": "Contar um problema em ordem, até a solução.",
        "objetivo": "Contar um problema de trabalho em ordem, com conectores de sequência, até a solução.",
        "atalho": ("Frase-moldura", "«First… then… after that… in the end…» organiza qualquer relato de problema."),
        "armadilha": "«In the final, it worked»: para «no fim das contas», use in the end. At the end é o fim de algo: at the end of the meeting.",
        "cena_nar": "O Dan soube pela Sarah que o servidor caiu no meio da demonstração.",
        "cena": [("Dan", "So, Sarah told me the server crashed during the demo. What happened?"), ("Bruno", "First, everything was fine. I showed the dashboard and the new routes."), ("Bruno", "Then, after ten minutes, the screen froze. Caio checked, and the server was down."), ("Dan", "Oh, no. In front of Sarah!"), ("Bruno", "Yes! After that, we switched to the backup server. It took about five minutes."), ("Bruno", "In the final… in the end, the demo worked, and Sarah said: «These things happen. You handled it really well.»"), ("Dan", "That's what matters. Good job.")],
        "explicacao": [
            "Bruno tells a problem story in four steps: first, then, after that, in the end. These little words help the listener follow you.",
            "Num relato de problema, quem ouve quer duas coisas: entender a ordem dos fatos e saber como terminou. Os conectores fazem as duas. First abre. Then e after that avançam. In the end dá o desfecho. Use poucos, e sempre os mesmos: em conversa, ninguém precisa de firstly, secondly, subsequently.",
            "A armadilha é a tradução de «no final». In the end é «no fim das contas», o desfecho: in the end, the demo worked. At the end é o fim de algo concreto: at the end of the meeting, at the end of May. E repare na fala da Sarah: You handled it really well. Handle, aqui, é lidar bem com a situação.",
        ],
        "historia": [
            mc("«___, everything was fine.» (abre a história)", ["First", "In the end", "After that"], 0),
            mc("O que a equipe fez quando o servidor caiu?", ["Mudou para o servidor reserva", "Cancelou a demonstração", "Remarcou para o dia seguinte"], 0),
            fill("«After ___, we switched to the backup server.»", "that"),
            mc("Qual é a ordem dos fatos?", ["Tudo bem · o servidor caiu · servidor reserva · a demo funcionou", "O servidor caiu · tudo bem · a demo funcionou · servidor reserva", "Servidor reserva · o servidor caiu · tudo bem · a demo funcionou"], 0),
            ouvir("O que a Sarah achou?", "These things happen. You handled it really well.", "sarah", ["Que eles lidaram bem com o problema", "Que a demonstração foi um desastre", "Que o servidor era ruim"]),
            ouvir_fill("Ouça e complete: «Then, after ten minutes, the screen ___.»", "Then, after ten minutes, the screen froze.", "bruno", "froze"),
            corr("Corrija: «In the final, we fixed the problem at the end of the day.»", ["In the end, we fixed the problem at the end of the day", "In the end we fixed the problem at the end of the day"]),
        ],
        "trabalho": [
            mc("«We signed the contract ___ the end of May.»", ["at", "in", "on"], 0),
            livre("Um problema recente no trabalho: «First, ___. Then, ___. In the end, ___.»", "First, the supplier was late. Then, I called the manager. In the end, we got the material on Friday."),
            fill("Em inglês: «No fim das contas, o cliente aceitou a nova data.»", ["In the end, the client accepted the new date", "In the end the client accepted the new date"]),
            mc("O seu diretor pergunta o que houve num atraso. Como começar?", ["Pela ordem e já indicando o desfecho: «First… In the end, we delivered on Monday.»", "Pelos detalhes técnicos, sem dizer como terminou.", "Pedindo desculpas várias vezes."], 0),
            falar("Conte em 1 minuto um problema que você resolveu, com os quatro conectores.", "First, the system stopped. Then, we called IT. After that, we worked offline. In the end, we lost only one hour."),
        ],
        "missao": ("Um problema resolvido", "Grave em 1 minuto um problema real do seu trabalho e como ele foi resolvido, com first, then, after that e in the end."),
        "prof": ("O e-mail do problema", "Escreva o mesmo relato como e-mail curto para um gestor estrangeiro: quatro frases, do problema à solução."),
        "banco": [("crash", "cair, travar (sistema)", "The server crashed during the demo."), ("switch to", "mudar para", "We switched to the backup server."), ("in the end", "no fim das contas", "In the end, the demo worked."), ("handle it well", "lidar bem com a situação", "You handled it really well.")],
    },
    # ---------------------------------------------------------------- AULA 10
    {
        "n": 10, "entrega": "texto",
        "titulo": "Really? No way!: reagir à história do outro",
        "lead": "Manter a conversa viva quando é o outro que conta.",
        "objetivo": "Reagir à história de um colega e fazer perguntas de continuação, mantendo a conversa viva.",
        "atalho": ("Salva-vidas", "«Really? No way! What happened next?» mantêm a conversa com pouco esforço."),
        "armadilha": "«Why you didn't call me?»: na pergunta com did, o did vem antes da pessoa. Why didn't you call me?",
        "cena_nar": "Agora quem conta é o Dan: a volta de Denver.",
        "cena": [("Bruno", "And your trip back from Denver? How was it?"), ("Dan", "Terrible. My flight was delayed five hours."), ("Bruno", "Really? Five hours?"), ("Dan", "Yes. And when I got to Chicago, my bag wasn't there."), ("Bruno", "No way! What happened next?"), ("Dan", "I waited an hour at the desk. They found it the next day."), ("Bruno", "Why you didn't… why didn't you ask them to send it home?"), ("Dan", "I did! They delivered it on Saturday. So, in the end, it was OK."), ("Bruno", "That makes sense. What a week!")],
        "explicacao": [
            "Now Bruno is the listener. He doesn't tell a story. He reacts: Really? No way! What happened next? That's how you keep a conversation going.",
            "Ouvir bem também é falar. Numa conversa em inglês, quem ouve dá sinais curtos o tempo todo: Really? para surpresa, No way! para algo inacreditável, Oh no! para algo ruim, That's great! para algo bom, That makes sense para mostrar que entendeu. E as perguntas de continuação fazem a história andar: What happened next? And then? Did you get it back?",
            "A armadilha está nas perguntas com why. Em português, a gente pergunta na mesma ordem da afirmação: «por que você não ligou?». Em inglês, o motor vem antes da pessoa: Why didn't you call? Why did she leave? É um dos itens da red list que mais denunciam o brasileiro, e o Bruno já se corrige no meio da frase.",
        ],
        "historia": [
            mc("Reação a «My bag wasn't there»:", ["No way!", "Good for you!", "Got it."], 0),
            mc("Quando a mala foi entregue?", ["No sábado", "No mesmo dia", "Na segunda"], 0),
            fill("«What happened ___?»", "next"),
            match("Ligue cada reação ao sentido:", [["Really?", "surpresa"], ["Oh no!", "algo ruim"], ["That makes sense.", "entendi"], ["No way!", "inacreditável"]]),
            ouvir("O que aconteceu?", "Terrible. My flight was delayed five hours.", "dan", ["O voo atrasou cinco horas", "O voo foi cancelado", "Ele perdeu o voo"]),
            ouvir_fill("Ouça e complete: «That makes sense. What a ___!»", "That makes sense. What a week!", "bruno", "week"),
            corr("Corrija: «Why you didn't send the report? Why she left early?»", ["Why didn't you send the report? Why did she leave early"]),
        ],
        "trabalho": [
            mc("Um colega conta que fechou um contrato grande:", ["That's great! How did you do it?", "Oh no! What happened next?", "Why you did it?"], 0),
            fill("Em inglês: «Por que vocês não remarcaram a reunião?»", ["Why didn't you reschedule the meeting", "Why didn't you reschedule the meeting?"]),
            livre("Duas perguntas de continuação para a história de um colega.", "What happened next? Did you talk to the client?"),
            mc("Reação a «I was late, but the client was late too.»", ["That's lucky!", "Oh no!", "No way, I'm so jealous."], 0),
            falar("Imagine a história do Dan e diga as suas reações e duas perguntas de continuação.", "Really? · No way! What happened next? · Why didn't you…? · That makes sense."),
        ],
        "missao": ("Três reações e uma pergunta", "Na próxima conversa com alguém que fala inglês, use três reações e uma pergunta de continuação. Anote quais usou."),
        "prof": ("Repare em português", "Num café ou almoço com colegas, em português mesmo, repare em quantas reações curtas você usa. Depois, grave as equivalentes em inglês."),
        "banco": [("No way!", "Não acredito!", "No way! What happened next?"), ("What happened next?", "E aí, o que aconteceu?", "Really? What happened next?"), ("That makes sense.", "Faz sentido.", "That makes sense. What a week!"), ("be delayed", "atrasar (voo)", "My flight was delayed five hours.")],
    },
]


def pronuncia():
    def som(v, c, voz="bruno"):
        return mc(f"Ouça: qual é o som do -ed em «{v}»?", ["/t/", "/d/", "/ɪd/"], c, audio=f"I {v}.", voz=voz, embaralhar=False)
    secoes = [{"titulo": "Classifique o -ed", "sub": "Verbos das cenas do módulo.", "itens": [
        som("worked", 0), som("stopped", 0), som("called", 1, "dan"), som("loved", 1, "sarah"),
        som("wanted", 2), som("updated", 2, "chloe"), som("fixed", 0, "dan"), som("started", 2, "sarah"),
    ]}]
    url, total = pagina_exercicios("m5/pronuncia-exercicios.html", "Módulo 5 · Pronúncia em Foco", "O -ed: t, d e id",
        "Oito exercícios de escuta. Depois, faça a produção do vídeo com as frases do fim de semana: «I worked late on Friday.» «We walked in the park.» «I called my parents.» «We waited forty minutes.» «It started to rain.»", secoes, R)
    return {"titulo": "Pronúncia em Foco · O -ed: t, d e id", "itens": [
        video("Vídeo · O -ed: t, d e id"),
        {"tipo": "html", "titulo": f"Exercícios de escuta ({total})", "url": url, "exercicios": total},
        missao("Missão · A sua semana, com cada -ed", "Grave um relato de 1 minuto da sua semana e, no texto, marque o som de cada -ed (/t/, /d/ ou /ɪd/). O monitor comenta em áudio.", None, "audio_texto"),
    ]}


def ouvido():
    lenta = "Did you get it? What did you do on the weekend? Did you have a good time? I got it on Saturday. Tell him about it."
    natural = "Didja get it? Whaddid ya do on the weekend? Didja have a good time? I got it on Saturday. Tell 'im about it."
    escutas = "".join(f'<span class="banco"><button type="button" data-src="{M.audio(t, v)}">{r} <i>▶</i></button></span> ' for r, t, v in [
        ("1 · Lenta", lenta, "narradora"), ("2 · Natural", natural, "dan"), ("3 · Outra voz", natural, "chloe")])
    secoes = [{"titulo": "A forma longa", "sub": "Escreva a forma longa do trecho ouvido.", "itens": [
        fill("Ouça: «Didja get it?» Didja é:", ["did you"], audio="Didja get it?", voz="dan"),
        fill("Ouça: «Whaddid ya do?» Whaddid ya é:", ["what did you"], audio="Whaddid ya do on the weekend?", voz="dan"),
        fill("Ouça: «I got it.» As duas palavras que se ligam:", ["got it"], audio="I got it on Saturday.", voz="dan"),
        fill("Ouça: «Tell 'im about it.» O fim da frase:", ["about it"], audio="Tell 'im about it.", voz="chloe"),
    ]}, {"titulo": "A ligação", "sub": "Onde a consoante final se junta à vogal seguinte?", "itens": [
        mc("«got it» soa como:", ["go-dit", "got-i", "gótch-it"], 0, audio="I got it.", voz="dan"),
        mc("«look at it» soa como:", ["loo-ka-dit", "look-at-it, separado", "lu-cát"], 0, audio="Look at it.", voz="dan"),
        mc("«sent it» soa como:", ["sen-tit", "sent-i-it", "sen-dji"], 0, audio="I sent it.", voz="chloe"),
    ]}, {"titulo": "O sentido", "sub": "O que a frase quer dizer.", "itens": [
        mc("«Didja see that?» quer dizer:", ["Você viu aquilo?", "Você vai ver aquilo?", "Você quer ver aquilo?"], 0, audio="Didja see that?", voz="dan"),
        mc("«Whaddid she say?» quer dizer:", ["O que ela disse?", "Por que ela disse?", "Ela disse o quê para quem?"], 0, audio="Whaddid she say?", voz="dan"),
    ]}, {"titulo": "Transcrição", "sub": "Escreva a pergunta do Dan.", "itens": [
        fill("Ouça e escreva a pergunta.", ["Did you get some rest?", "Did you get some rest"], audio="Didja get some rest?", voz="dan"),
    ]}]
    url, total = pagina_exercicios("m5/ouvido-treinado.html", "Módulo 5 · Ouvido Treinado", "Didja e as palavras que se ligam",
        "Antes dos exercícios, ouça as três escutas da mesma história de segunda-feira: " + escutas
        + "<br><small>Did you vira «didja»; a consoante final se junta à vogal seguinte (got it, «go-dit»). Quando a frase parecer uma palavra só, procure o did.</small>", secoes, R)
    return {"titulo": "Ouvido Treinado · Didja e as palavras que se ligam", "itens": [
        video("Vídeo · Didja e as palavras que se ligam"),
        {"tipo": "html", "titulo": f"Exercícios de escuta ({total})", "url": url, "exercicios": total},
        missao("Missão · Um relato real", "Ouça um relato de fim de semana ou de viagem num podcast ou vídeo em inglês e resuma em três frases. Marque como feito.", None, "feito"),
    ]}


def aprender():
    url = pagina_livre("m5/aprender-a-aprender.html", "Módulo 5 · Aprender a Aprender", "O platô do intermediário e a falta de tempo",
        "Na Ampliação, muita gente sente que parou de evoluir: entende quase tudo, se vira, e repete sempre as mesmas frases. É o platô, conhecido na pesquisa sobre ensino de línguas.",
        '<div class="grid2"><div class="card"><p class="k">Use de propósito</p><p style="margin:0">Repare no que você evita: sempre «good», nunca «amazing»; sempre o presente, nunca o passado. Escolha um item por semana e use de propósito.</p></div>'
        + '<div class="card"><p class="k">Fale um pouco acima do conforto</p><p style="margin:0">Tarefas que puxam a sua fala fazem você notar o que falta (Swain, 1985).</p></div></div>'
        + '<div class="grid2"><div class="card"><p class="k">Grave e ouça</p><p style="margin:0">Como o Bruno, perceba o próprio erro e corrija. A autocorreção se treina.</p></div>'
        + '<div class="card dark"><p class="k">Falta de tempo</p><p style="margin:0">15 minutos fixos, presos a um hábito que você já tem, rendem mais do que duas horas no domingo (os planos «quando… então…» do Módulo 1).</p></div></div>'
        + '<div class="missao"><p class="k">Missão · marque como feito</p><h3>Uma estrutura que você evita</h3><p style="margin:0">Escolha uma estrutura que você evita, use três vezes na semana e grave 1 minuto, ouvindo e anotando duas correções.</p></div>'
        + '<p class="nota">Richards, J. C. (2008). Moving Beyond the Plateau. Cambridge University Press. · Swain, M. (1985). Communicative competence: some roles of comprehensible input and comprehensible output in its development.</p>', R)
    return {"titulo": "Aprender a Aprender · O platô do intermediário", "itens": [
        video("Vídeo · O platô do intermediário e a falta de tempo"),
        {"tipo": "html", "titulo": "Sair do platô, na prática", "url": url},
        missao("Missão · Uma estrutura que você evita", "Escolha uma estrutura que você evita, use três vezes na semana e grave 1 minuto, ouvindo e anotando duas correções. Marque como feito.", None, "feito"),
    ]}


def imersao():
    url = pagina_livre("m5/imersao.html", "Módulo 5 · Imersão Cultural", "Irlanda",
        "Inglês e irlandês (gaélico) são as línguas oficiais.",
        '<div class="grid2"><div class="card"><p class="k">No trabalho</p><ul class="lista"><li>Depois do Brexit, a Irlanda é o principal país de língua inglesa da União Europeia, sede europeia de várias empresas globais de tecnologia.</li>'
        '<li>É destino de muitos brasileiros que estudam e trabalham fora, e o inglês irlandês é comum em equipes europeias.</li><li>Na conversa, histórias e bom humor contam muito; a crítica direta costuma vir suavizada.</li></ul></div>'
        + '<div class="card"><p class="k">Quatro expressões</p><ul class="lista"><li><b>grand</b>: ótimo, tudo certo</li><li><b>What\'s the craic?</b>: e aí, quais as novidades?</li>'
        '<li><b>giving out</b>: reclamar, dar bronca</li><li><b>I\'m after sending it</b>: acabei de mandar</li></ul></div></div>'
        + '<h2>Para a sua FIA</h2><div class="card"><ul class="lista"><li><b>Rádio e podcast:</b> «The Business», da rádio pública irlandesa RTÉ.</li></ul></div>'
        + '<p class="nota">Generalizações culturais são pontos de partida. A oferta de programas muda; se um item sair do ar, procure um equivalente da mesma fonte. Hickey, R. (2007). Irish English. Cambridge University Press.</p>', R)
    return {"titulo": "Imersão Cultural · Irlanda", "itens": [{"tipo": "html", "titulo": "Irlanda", "url": url}]}


def revisao():
    secoes = [{"titulo": "Caça aos erros", "sub": "O resumo da visita que o Bruno escreveu para a Fernanda: «Sarah arrive on Wednesday and we goed to Santa Felicidade. In the last week we had five meetings. Did she liked the office? Yes, a lot. She wanted to know the Botanical Garden. On Thursday the server crashed, but in the final the demo worked. On Saturday I lost the bus with Alice. Why you didn't come to the lunch?» Corrija cada trecho.", "itens": [
        corr("«Sarah arrive on Wednesday»", ["Sarah arrived on Wednesday"]),
        corr("«we goed to Santa Felicidade»", ["we went to Santa Felicidade"]),
        corr("«In the last week we had five meetings.»", ["Last week we had five meetings", "Last week, we had five meetings"]),
        corr("«Did she liked the office?»", ["Did she like the office?", "Did she like the office"]),
        corr("«She wanted to know the Botanical Garden.»", ["She wanted to see the Botanical Garden", "She wanted to visit the Botanical Garden"]),
        corr("«in the final the demo worked»", ["in the end the demo worked", "in the end, the demo worked"]),
        corr("«On Saturday I lost the bus with Alice.»", ["On Saturday I missed the bus with Alice", "On Saturday, I missed the bus with Alice"]),
        corr("«Why you didn't come to the lunch?»", ["Why didn't you come to the lunch?", "Why didn't you come to lunch?", "Why didn't you come to the lunch"]),
    ]}, {"titulo": "Quiz relâmpago", "sub": "Uma pergunta por aula, com os atalhos do módulo.", "itens": [
        mc("Aula 1 · «Yesterday she ___ late.»", ["worked", "works", "work"], 0),
        mc("Aula 2 · O passado de «bring» é:", ["brought", "bringed", "brang"], 0),
        mc("Aula 3 · A pergunta certa:", ["Did you see the email?", "Did you saw the email?", "You saw the email?"], 0),
        mc("Aula 4 · Qual ganha sílaba?", ["needed", "worked", "played"], 0),
        mc("Aula 5 · «Há três dias»:", ["three days ago", "there are three days", "in the last three days"], 0),
        mc("Aula 6 · «Eu nasci em Recife»:", ["I was born in Recife.", "I born in Recife.", "I borned in Recife."], 0),
        mc("Aula 7 · Perder o voo:", ["miss the flight", "lose the flight", "lost the flight"], 0),
        mc("Aula 8 · Conhecer um lugar:", ["see or visit", "know", "meet"], 0),
        mc("Aula 9 · «No fim das contas, deu certo»:", ["In the end, it worked.", "In the final, it worked.", "At the end, it worked."], 0),
        mc("Aula 10 · A pergunta certa:", ["Why didn't you call me?", "Why you didn't call me?", "Why you not called me?"], 0),
    ]}]
    url, total = pagina_exercicios("m5/revisao-quiz.html", "Módulo 5 · Revisão Inteligente", "Caça aos erros e quiz do Módulo 5",
        "Oito correções e dez perguntas rápidas. Depois, marque o semáforo do módulo na página seguinte.", secoes, R)
    sem = pagina_livre("m5/revisao-semaforo.html", "Módulo 5 · Revisão Inteligente", "O semáforo do Módulo 5",
        "Verde: consigo sem pensar. Amarelo: consigo com esforço. Vermelho: ainda não. Cada amarelo ou vermelho mostra qual aula rever.",
        semaforo([("Contar o que fiz na semana com verbos regulares", "Aula 1"), ("Usar os vinte irregulares mais frequentes", "Aula 2"), ("Perguntar e negar no passado com did", "Aula 3"),
                  ("Pronunciar o -ed sem sílaba extra", "Aula 4"), ("Situar fatos com ago, last, yesterday e in", "Aula 5"), ("Descrever como estava com was e were", "Aula 6"),
                  ("Contar o meu fim de semana", "Aula 7"), ("Narrar uma viagem com ponto alto", "Aula 8"), ("Contar um problema em ordem", "Aula 9"), ("Reagir à história do outro", "Aula 10")])
        + '<p class="nota">Nada aqui é salvo: é um retrato honesto para você decidir o que rever antes do Checkpoint.</p>', R)
    return {"titulo": "Revisão Inteligente", "itens": [
        video("Vídeo · A Andrea pergunta como foi a visita da Sarah"),
        {"tipo": "html", "titulo": f"Caça aos erros e quiz ({total})", "url": url, "exercicios": total},
        {"tipo": "html", "titulo": "Semáforo do módulo", "url": sem},
    ]}


def checkpoint():
    url = pagina_livre("m5/checkpoint.html", "Módulo 5 · Checkpoint", "Relato escrito da sua semana",
        "Um texto curto que fecha o módulo e volta no Módulo 9.",
        tabela(["Parte", "O que você entrega"], [
            ["Relato · 100 palavras", "A sua última semana de trabalho para um colega de outro país: o que você fez, como foi, um problema e como terminou"],
            ["Conferência · 2 minutos", "Releia o próprio texto e marque cada verbo no passado: regular, irregular, did, was ou were"],
        ])
        + '<div class="grid2"><div class="card"><p class="k">Versões</p><ul class="lista"><li><b>Guiada:</b> com a moldura «Last week… First… The best part was… In the end…»</li>'
        '<li><b>Padrão:</b> sem moldura</li><li><b>Ampliada:</b> 140 palavras e uma pergunta com did para o colega no fim</li></ul></div>'
        + '<div class="card dark"><p class="k">Autoavaliação</p><p style="margin:0">«Eu consigo contar por escrito o que aconteceu na minha semana, em ordem e com os verbos no passado.» Escolha uma: '
        '<b>consigo com ajuda · sozinho · e já usei no trabalho · ainda não</b>, e escreva junto com a entrega. O monitor lê por amostragem e sempre que você marca «ainda não».</p></div></div>'
        + '<div class="card"><p class="k">Antes de enviar</p>' + checklist(["Usei o passado em tudo o que já terminou", "Os irregulares estão na forma certa (went, had, took…)",
                                                                            "Nas perguntas e negativas com did, o verbo ficou na forma básica", "A história tem ordem: first, then, in the end",
                                                                            "Marquei os verbos no passado na conferência"]) + "</div>"
        + '<p class="nota">Guarde este texto: no Módulo 9, você vai reescrevê-lo com a sua red list pessoal.</p>', R)
    m = missao("Entregar o Checkpoint do Módulo 5",
        "Escreva aqui o seu relato de cerca de 100 palavras: a sua última semana de trabalho para um colega de outro país, com o que você fez, como foi, um problema e como terminou. "
        "Depois, releia e marque cada verbo no passado.\n\nNo fim do texto, escreva a sua autoavaliação: consigo com ajuda · sozinho · e já usei no trabalho · ainda não.", None, "texto")
    m["conclui_modulo"] = True
    return {"titulo": "Checkpoint · Relato escrito", "itens": [{"tipo": "html", "titulo": "Checkpoint: relato escrito", "url": url}, m]}


def gerar():
    fases = [{"titulo": "Abertura da Ampliação", "itens": [video("Vídeo 0A · Abertura da Ampliação"), video("Vídeo 0B · Boas-vindas ao Módulo 5")]}]
    for a in AULAS:
        fases.append(montar_aula(5, a, R, SUB))
        if a["n"] == 3:
            fases.append(ouvido())
        if a["n"] == 4:
            fases.append(pronuncia())
        if a["n"] == 7:
            fases.append(aprender())
    fases += [imersao(), revisao(), checkpoint()]
    return {
        "titulo": "Módulo 5 · What happened",
        "descricao": "Abre a Ampliação. Maio, depois da visita da Sarah a Curitiba: o past simple, os vinte irregulares, o motor did, os sons do -ed, ago e last, was e were, o fim de semana, uma viagem, um problema em ordem e como reagir à história do outro.",
        "capa": "/capas-prontas/pronta-mapa.jpg",
        "fases": fases,
    }
