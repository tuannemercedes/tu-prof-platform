"""Inglês Chave · Módulo 6 · Experiences and results (roteiro de 11/12/2026, versão 1 para validação do professor).
Narradora com cerca de 40% em inglês. As respostas certas, as cenas, as falas e as Missões vêm do roteiro;
as alternativas erradas das questões de escolha, o quiz e o semáforo foram escritos para a plataforma
e passam pela validação do professor."""
import motor_ingles as M
from motor_ingles import falar, livre, montar_aula
from gerar import pagina_exercicios, pagina_livre, tabela
from base import checklist, corr, fill, match, mc, missao, order, semaforo, video

R = "Inglês Chave · Módulo 6"
SUB = "Junho: a Northline abre a vaga de gerente de projetos para a América Latina."


def ouvir(p, fala, voz, o, e=""):
    return mc(p, o, 0, e + f' <small>Áudio: «{fala}»</small>', audio=fala, voz=voz)


def ouvir_fill(p, fala, voz, a, e=""):
    return fill(p, a, e + f' <small>Áudio: «{fala}»</small>', audio=fala, voz=voz)


AULAS = [
    {
        "n": 1, "entrega": "audio",
        "titulo": "I've worked: o present perfect sem medo",
        "lead": "Falar da sua trajetória até hoje.",
        "objetivo": "Falar da própria trajetória até hoje com o present perfect: o que já fez e o que continua.",
        "atalho": ("Regra de bolso", "Have + particípio = o passado que ainda importa agora: I've led five projects. I've worked here since 2019."),
        "armadilha": "«I work here since 2019»: o português usa o presente para o que começou no passado e continua; o inglês pede I've worked.",
        "cena_nar": "Junho. A Northline abre a vaga de gerente de projetos para a América Latina. A Sarah liga para o Bruno.",
        "cena": [("Sarah", "Bruno, have you seen the job posting? Project Manager, Latin America."), ("Bruno", "Yes, I've read it twice! But I'm not sure I'm ready."), ("Sarah", "Why not? Think about it. How long have you been at AgroRota?"), ("Bruno", "I work here since 2019. Sorry, I've worked here since 2019."), ("Sarah", "Exactly. And you've led the route project, you've trained the drivers, you've worked with Toronto every day."), ("Bruno", "That's true. I've learned a lot this year."), ("Sarah", "So apply. The deadline is June 30.")],
        "explicacao": [
            "Sarah wants Bruno to apply for the job. Listen to how she talks about his experience: you've led, you've trained, you've worked. She doesn't say when. She says what he has done up to now. This is the present perfect.",
            "O present perfect tem duas partes: have (ou has) e o particípio do verbo. Nos regulares, o particípio é igual ao passado: worked, trained. Nos irregulares, às vezes muda: read, led, seen, been. Ele liga o passado ao presente, por isso aparece tanto em currículo, entrevista e conversa sobre carreira: I've worked in logistics for ten years.",
            "A armadilha é a mais famosa do brasileiro: «trabalho aqui desde 2019» está no presente em português. Em inglês, o que começou no passado e continua até agora pede present perfect: I've worked here since 2019. Remember: since, ongoing, present perfect.",
        ],
        "historia": [
            mc("«Have you ___ the job posting?»", ["seen", "saw", "see"], 0),
            mc("Desde quando o Bruno trabalha na AgroRota?", ["2019", "2024", "Janeiro deste ano"], 0),
            fill("«You've ___ the route project.» (lead)", "led"),
            match("Ligue cada verbo ao particípio:", [["read", "read"], ["lead", "led"], ["see", "seen"], ["learn", "learned"]]),
            ouvir("O que o Bruno fez com o anúncio?", "Yes, I've read it twice!", "bruno", ["Leu duas vezes", "Ainda não leu", "Mandou para a Sarah"]),
            ouvir_fill("Ouça e complete: «I've ___ a lot this year.»", "That's true. I've learned a lot this year.", "bruno", ["learned", "learnt"]),
            corr("Corrija: «I work here since 2019 and I live in Curitiba since 2015.»", ["I've worked here since 2019, and I've lived in Curitiba since 2015", "I've worked here since 2019 and I've lived in Curitiba since 2015", "I have worked here since 2019, and I have lived in Curitiba since 2015"]),
        ],
        "trabalho": [
            livre("Complete: «I've worked at ___ since ___.» · «I've ___ (uma conquista).»", "I've worked at Banco Sul since 2018. I've managed three big projects."),
            fill("Em inglês: «Trabalho com vendas desde 2015.»", ["I've worked in sales since 2015", "I have worked in sales since 2015"]),
            mc("«She ___ three teams so far.» (manage)", ["has managed", "managed", "manages"], 0),
            mc("Num formulário em inglês, para resumir a sua experiência:", ["I've worked in… for… years, and I've…", "I work in… since… years.", "I am working in… since…"], 0),
            falar("Três frases sobre a sua trajetória até hoje, com o present perfect.", "I've worked in finance for twelve years. I've led two teams. I've learned to work with people from five countries."),
        ],
        "missao": ("A sua trajetória", "Grave 30 segundos sobre a sua trajetória até hoje: desde quando você trabalha onde trabalha e três coisas que você já fez."),
        "prof": ("O seu perfil", "Reescreva o primeiro parágrafo do seu perfil profissional em inglês com o present perfect."),
        "banco": [("job posting", "anúncio de vaga", "Have you seen the job posting?"), ("apply (for)", "candidatar-se (a)", "So apply. The deadline is June 30."), ("I've worked here since…", "Trabalho aqui desde…", "I've worked here since 2019."), ("lead (led, led)", "liderar", "You've led the route project.")],
    },
    {
        "n": 2, "entrega": "audio",
        "titulo": "Have you ever…?: experiências",
        "lead": "Perguntar e contar experiências de vida e de trabalho.",
        "objetivo": "Perguntar e contar experiências de vida e de trabalho com ever, never e been.",
        "atalho": ("Frase-moldura", "«Have you ever…?» pergunta experiência sem data. Been to = foi e voltou; gone to = foi e ainda está lá."),
        "armadilha": "«I have gone to Mexico twice»: para experiência de viagem, been. Gone quer dizer que a pessoa ainda está lá.",
        "cena_nar": "O Bruno pede ajuda ao Dan para se preparar. O Dan faz as perguntas de uma entrevista.",
        "cena": [("Dan", "OK, interview mode. Have you ever managed a team in another country?"), ("Bruno", "No, I've never managed a team abroad. But I've worked with teams in three countries."), ("Dan", "Good answer. Have you ever been to Mexico? The job covers Mexico and Colombia."), ("Bruno", "Yes, I have gone to Mexico twice. I mean, I've been to Mexico twice, for a trade fair."), ("Dan", "Nice. Have you ever had a project that failed?"), ("Bruno", "Hmm. Yes, I have. Can I think about that one?"), ("Dan", "Sure. But they'll ask, so have an answer ready.")],
        "explicacao": [
            "Dan is preparing Bruno for the interview. Every question starts the same way: Have you ever…? It means «at any time in your life». No date, just the experience.",
            "Have you ever…? é a pergunta de experiência. A resposta curta é Yes, I have ou No, I haven't. A completa usa never para o não: I've never managed a team abroad. E repare na estratégia do Bruno, boa para qualquer entrevista: depois do não, ele acrescenta o que já fez: but I've worked with teams in three countries.",
            "A armadilha é sobre viagens. Been to quer dizer que a pessoa foi e voltou: I've been to Mexico twice. Gone to quer dizer que ela foi e ainda está lá: Sarah has gone to Mexico. She's there now. If you're back home, use been.",
        ],
        "historia": [
            mc("«Have you ___ been to Mexico?»", ["ever", "never", "already"], 0),
            mc("Quantas vezes o Bruno foi ao México?", ["Duas", "Nenhuma", "Três"], 0),
            fill("«I've ___ managed a team abroad.»", "never"),
            match("Ligue:", [["She's been to Lima.", "Foi e voltou"], ["She's gone to Lima.", "Está lá agora"]]),
            ouvir("O que o Dan aconselha?", "Sure. But they'll ask, so have an answer ready.", "dan", ["Ter uma resposta pronta", "Não falar de fracassos", "Mudar de assunto"]),
            ouvir_fill("Ouça e complete: «But I've worked with teams in three ___.»", "No, I've never managed a team abroad. But I've worked with teams in three countries.", "bruno", "countries"),
            corr("Corrija: «I have gone to Chile three times. I never have worked abroad.»", ["I've been to Chile three times. I've never worked abroad", "I have been to Chile three times. I have never worked abroad"]),
        ],
        "trabalho": [
            livre("Complete: «I've never ___, but I've ___.»", "I've never lived abroad, but I've worked with clients in four countries."),
            fill("Em inglês: «Você já apresentou para um diretor?»", ["Have you ever presented to a director?", "Have you ever presented to a director"]),
            mc("O seu chefe está em Lisboa agora. «He's ___ to Lisbon.»", ["gone", "been", "went"], 0),
            mc("Na entrevista, a resposta é não. A melhor saída:", ["«No, I haven't. But I've…» e uma experiência próxima", "«No.» e esperar a próxima pergunta", "Dizer que sim para não perder a vaga"], 0),
            falar("Responda a três perguntas «Have you ever…?» de entrevista sobre a sua vida profissional.", "Yes, I have. I've led two projects… · No, I haven't, but I've…"),
        ],
        "missao": ("Três perguntas de entrevista", "Grave as suas respostas a três perguntas: Have you ever worked abroad? Have you ever led a project? Have you ever had to fix a big problem?"),
        "prof": ("Conhecer um colega", "Escreva três perguntas «Have you ever…?» para conhecer um colega novo de outro país e use pelo menos uma numa conversa real."),
        "banco": [("Have you ever…?", "Você já…?", "Have you ever managed a team abroad?"), ("I've been to…", "Já fui a… (e voltei)", "I've been to Mexico twice."), ("abroad", "no exterior", "I've never worked abroad."), ("trade fair", "feira de negócios", "I went for a trade fair.")],
    },
    {
        "n": 3, "entrega": "texto",
        "titulo": "Already, yet, just: o que já aconteceu",
        "lead": "Dar o status de tarefas.",
        "objetivo": "Dar o status de tarefas com already, yet e just.",
        "atalho": ("Regra de bolso", "Yet vai no fim (negativa e pergunta). Already e just vão antes do particípio: I've just sent it."),
        "armadilha": "«I didn't send yet»: com yet, o inglês prefere o present perfect: I haven't sent it yet.",
        "cena_nar": "A Sarah confere como anda a candidatura.",
        "cena": [("Sarah", "Bruno, quick check. Have you sent your application yet?"), ("Bruno", "No, I didn't send yet. Sorry, I haven't sent it yet."), ("Sarah", "That's OK. There's still time. Have you updated your CV?"), ("Bruno", "Yes, I've already updated it. And I've just finished the cover letter."), ("Sarah", "Great. Has Fernanda written the recommendation?"), ("Bruno", "Not yet. She's traveling. She'll send it on Monday."), ("Sarah", "Perfect. You're almost there.")],
        "explicacao": [
            "Sarah checks Bruno's progress: have you sent it yet? I've already updated it. I've just finished. Three small words, three different meanings.",
            "Already é «já», quando algo aconteceu, às vezes antes do esperado: I've already updated my CV. Just é «acabei de»: I've just finished the cover letter. Yet é «ainda» na negativa e «já» na pergunta, e vai no fim da frase: I haven't sent it yet. Have you sent it yet?",
            "A armadilha vem da tradução de «ainda não mandei»: I didn't send yet. Com yet, o inglês usa o present perfect: I haven't sent it yet. E a resposta curta mais útil do trabalho é Not yet, com a previsão depois: Not yet. She'll send it on Monday. Status updates in English use these three words all the time.",
        ],
        "historia": [
            mc("«Have you sent your application ___?»", ["yet", "already", "just"], 0),
            mc("O que o Bruno acabou de terminar?", ["A carta de apresentação", "O currículo", "A recomendação"], 0),
            fill("«I've ___ updated it.» (já)", "already"),
            order("Monte a frase:", "I've just finished the cover letter."),
            ouvir("O que a Sarah quer dizer?", "Perfect. You're almost there.", "sarah", ["Ele está quase terminando", "Ele está atrasado", "Ele precisa começar de novo"]),
            ouvir_fill("Ouça e complete: «Not ___. She's traveling.»", "Not yet. She's traveling. She'll send it on Monday.", "bruno", "yet"),
            corr("Corrija: «I didn't finish the report yet. I finished just the slides.»", ["I haven't finished the report yet. I've just finished the slides", "I have not finished the report yet. I have just finished the slides"]),
        ],
        "trabalho": [
            mc("O seu gestor pergunta pelo orçamento, que ainda não está pronto:", ["Not yet. I'll send it by Friday.", "I didn't finish yet.", "Yes, already."], 0),
            fill("Em inglês: «Já falei com o cliente, mas ainda não mandei a proposta.»", ["I've already talked to the client, but I haven't sent the proposal yet", "I've already spoken to the client, but I haven't sent the proposal yet", "I've already talked to the client but I haven't sent the proposal yet"]),
            livre("Três tarefas da sua semana: uma com already, uma com just e uma com yet.", "I've already booked the room. I've just called the supplier. I haven't finished the budget yet."),
            mc("«Has the client replied ___?»", ["yet", "already", "just"], 0),
            falar("Dê o status de três tarefas reais para um colega estrangeiro.", "I've already sent the invoice, I've just finished the slides, and I haven't called the supplier yet."),
        ],
        "missao": ("A sua lista de tarefas", "Escreva a sua lista de tarefas da semana em inglês, com o status de cada uma usando already, just e yet."),
        "prof": ("Mensagem de status", "Mande uma mensagem curta de status para um colega de outro país, com uma tarefa pronta, uma recém-terminada e uma pendente."),
        "banco": [("Not yet.", "Ainda não.", "Not yet. She's traveling."), ("I've just…", "Acabei de…", "I've just finished the cover letter."), ("cover letter", "carta de apresentação", "I've just finished the cover letter."), ("You're almost there.", "Você está quase lá.", "Perfect. You're almost there.")],
    },
    {
        "n": 4, "entrega": "audio",
        "titulo": "Present perfect ou past simple: quando o «quando» importa",
        "lead": "Escolher a forma certa pelo teste da data.",
        "objetivo": "Escolher entre present perfect e past simple pelo teste da data.",
        "atalho": ("Regra de bolso", "Tem data ou momento terminado (yesterday, in 2022, last year)? Past simple. Não tem? Present perfect."),
        "armadilha": "«I have finished the integration last year»: com data no passado, o inglês pede past simple: I finished it last year.",
        "cena_nar": "O Dan segue com a simulação de entrevista.",
        "cena": [("Dan", "Next question. Tell me about your biggest project."), ("Bruno", "I've worked on many projects. The biggest was the Vale Verde project, for a farmers' cooperative here in Paraná."), ("Dan", "When was that?"), ("Bruno", "I have finished it last year. No, I finished it last year, in October."), ("Dan", "And what did you learn?"), ("Bruno", "I learned to work with forty farms at the same time. And since then, I've led two more big projects."), ("Dan", "See? That's a great answer.")],
        "explicacao": [
            "Listen to the difference: I finished it last year, in October. Past simple, because there's a date. I've led two more projects. Present perfect, because it's from then until now.",
            "Em português, «terminei» serve para os dois casos. Em inglês, a escolha depende do quando. Se você diz quando, ou o momento já terminou (yesterday, last year, in 2022, when I was at the bank), é past simple. Se não diz quando e o que importa é a experiência ou o resultado até agora, é present perfect.",
            "Numa entrevista, as duas formas trabalham juntas, como o Bruno fez. Abre com present perfect para o panorama: I've worked on many projects. Desce para o past simple nos detalhes: I finished it in October. E volta ao present perfect para ligar com hoje: Since then, I've led two more. Overview, details, today.",
        ],
        "historia": [
            mc("«I ___ it last year, in October.»", ["finished", "have finished", "finish"], 0),
            mc("Qual foi o maior projeto do Bruno?", ["O projeto Vale Verde", "O projeto Greenfield", "O app dos motoristas"], 0),
            fill("«Since then, I've ___ two more big projects.»", "led"),
            match("Ligue cada marcador ao tempo verbal:", [["in 2022", "past simple"], ["since then", "present perfect"]]),
            ouvir("O que o Dan pergunta?", "When was that?", "dan", ["Quando foi", "Onde foi", "Quanto custou"]),
            ouvir_fill("Ouça e complete: «I ___ to work with forty farms at the same time.»", "I learned to work with forty farms at the same time.", "bruno", ["learned", "learnt"]),
            corr("Corrija: «I have started at the company in 2019. I have met the CEO yesterday.»", ["I started at the company in 2019. I met the CEO yesterday"]),
        ],
        "trabalho": [
            mc("«I ___ three countries this year.» (visit)", ["have visited", "visited", "visit"], 0, "This year ainda não terminou: present perfect."),
            fill("Em inglês: «Trabalhei num banco por cinco anos e entrei aqui em 2021.» (não trabalha mais no banco)", ["I worked at a bank for five years and joined this company in 2021", "I worked at a bank for five years and joined here in 2021", "I worked in a bank for five years and joined this company in 2021", "I worked at a bank for five years, and I joined this company in 2021"]),
            livre("Panorama e detalhe: «I've ___. In ___, I ___.»", "I've worked with many clients. In 2023, I opened our first account in Chile."),
            mc("Para abrir a resposta «Tell me about your experience»:", ["Um panorama no present perfect: «I've worked in… for… years.»", "A data em que você começou a trabalhar.", "O nome da sua primeira empresa."], 0),
            falar("Responda «Tell me about your biggest project»: panorama, detalhes com data e o que mudou desde então.", "I've worked on many projects. The biggest was… We finished it in… Since then, I've…"),
        ],
        "missao": ("O seu maior projeto", "Grave a resposta a «Tell me about your biggest project» com panorama, detalhes e hoje, em até 1 minuto."),
        "prof": ("Uma linha do currículo", "Reescreva uma linha de experiência do seu currículo em inglês, separando o que tem data do que continua."),
        "banco": [("Tell me about…", "Fale sobre…", "Tell me about your biggest project."), ("since then", "desde então", "Since then, I've led two more projects."), ("When was that?", "Quando foi isso?", "When was that?"), ("farmers' cooperative", "cooperativa agrícola", "The Vale Verde project, for a farmers' cooperative.")],
    },
    {
        "n": 5, "entrega": "audio",
        "titulo": "For e since: há quanto tempo",
        "lead": "Perguntar e dizer há quanto tempo.",
        "objetivo": "Perguntar e dizer há quanto tempo faz algo, com for, since e How long.",
        "atalho": ("Regra de bolso", "Since + ponto de partida (since 2019, since June). For + duração (for six years, for a month)."),
        "armadilha": "«Since three years»: three years é duração, então for. Since vai com o ponto de partida: since 2021.",
        "cena_nar": "O formulário da vaga pede uma entrevista curta com o RH, por vídeo. A Andrea, que já passou por esse processo, ajuda o Bruno a treinar.",
        "cena": [("Andrea", "They always ask this: how long have you been a coordinator?"), ("Bruno", "I've been a coordinator since three years. Sorry, for three years. Since 2024."), ("Andrea", "Perfect. And how long have you known Sarah?"), ("Bruno", "Since January, when the acquisition happened. So, for about six months."), ("Andrea", "Good. Me, I've worked with Sarah for eight years. Since I joined Northline.")],
        "explicacao": [
            "How long have you been a coordinator? For three years. Since 2024. Two answers, the same information. For counts the time. Since marks the starting point.",
            "How long have you…? é a pergunta de duração, sempre com present perfect. A resposta usa for ou since. A regra de bolso: se você pode pôr um ponto no calendário (2024, January, Monday, I joined), é since. Se você mede o tempo (three years, six months, a long time), é for.",
            "A armadilha nasce do «há três anos» do português: since three years não existe. Repare também em be e know: I've been a coordinator for three years. I've known Sarah since January. Verbs like be and know almost always come in the present perfect with how long.",
        ],
        "historia": [
            mc("«I've been a coordinator ___ three years.»", ["for", "since", "during"], 0),
            mc("Há quanto tempo a Andrea trabalha com a Sarah?", ["Oito anos", "Seis meses", "Três anos"], 0),
            fill("«I've known Sarah ___ January.»", "since"),
            match("Ligue:", [["2024", "since"], ["six months", "for"]]),
            ouvir("O que a Andrea quer dizer?", "They always ask this: how long have you been a coordinator?", "andrea", ["Que essa pergunta sempre aparece", "Que a pergunta é difícil", "Que ninguém pergunta isso"]),
            ouvir_fill("Ouça e complete: «Since I ___ Northline.»", "Me, I've worked with Sarah for eight years. Since I joined Northline.", "andrea", "joined"),
            corr("Corrija: «I'm married since ten years and I know my boss for 2020.»", ["I've been married for ten years, and I've known my boss since 2020", "I've been married for ten years and I've known my boss since 2020"]),
        ],
        "trabalho": [
            livre("Complete: «I've been a/an ___ for ___.» · «I've lived in ___ since ___.»", "I've been an engineer for nine years. I've lived in Belo Horizonte since 2012."),
            fill("Em inglês: «Há quanto tempo você trabalha lá?»", ["How long have you worked there?", "How long have you been working there?", "How long have you worked there"]),
            mc("«We've used this system ___ last March.»", ["since", "for", "from"], 0),
            mc("Numa entrevista, para mostrar tempo de casa:", ["I've been with the company for… years, since…", "I am in the company since… years.", "I work in the company for… years."], 0),
            falar("Responda: How long have you worked in your area? How long have you known your manager? How long have you studied English?", "For eight years, since 2017. · Since 2022. · For about a year."),
        ],
        "missao": ("How long…?", "Grave as respostas a três perguntas «How long…?» sobre a sua vida profissional, usando for e since."),
        "prof": ("A abertura do perfil", "Escreva a linha de abertura do seu perfil profissional em inglês com o tempo de experiência: «I've been… for… years»."),
        "banco": [("How long have you…?", "Há quanto tempo você…?", "How long have you been a coordinator?"), ("for three years", "há três anos (duração)", "I've been a coordinator for three years."), ("since January", "desde janeiro", "I've known Sarah since January."), ("join a company", "entrar numa empresa", "Since I joined Northline.")],
    },
    {
        "n": 6, "entrega": "audio",
        "titulo": "I used to: antes e agora",
        "lead": "Comparar como era antes e como é hoje.",
        "objetivo": "Comparar como era antes e como é hoje com used to e o present simple.",
        "atalho": ("Ponte", "Used to = costumava, para hábitos e situações do passado que mudaram: We used to plan routes on paper."),
        "armadilha": "«It was our costume to call every driver»: costume é fantasia. Para hábito do passado, used to.",
        "cena_nar": "Para a carta de apresentação, a Sarah pede ao Bruno que conte como era a AgroRota antes da compra.",
        "cena": [("Sarah", "So, what was AgroRota like before the acquisition?"), ("Bruno", "Very different. It was our costume to call every driver. Sorry, we used to call every driver, every morning, to check the routes."), ("Sarah", "Every driver? How many did you have?"), ("Bruno", "About two hundred. We used to plan everything in spreadsheets. It used to take three hours a day."), ("Sarah", "And now?"), ("Bruno", "Now the app sends the routes automatically, and we only call when there's a problem.")],
        "explicacao": [
            "Bruno compares before and after: we used to call every driver; now the app sends the routes. Used to talks about the past that changed.",
            "Used to é a ponte direta com o «costumava» do português: we used to plan everything in spreadsheets. Funciona para hábitos (we used to call every driver) e para situações (it used to take three hours a day). A forma é a mesma para todas as pessoas. Na negativa e na pergunta, o did aparece e o d some: I didn't use to travel. Did you use to work on weekends?",
            "A armadilha é um falso amigo: costume, em inglês, é fantasia. Para hábito, use used to, ou habit e routine. One more trap for later: be used to quer dizer «estar acostumado»: I'm used to early meetings. Different meaning, different structure.",
        ],
        "historia": [
            mc("«We ___ call every driver every morning.»", ["used to", "use to", "were used to"], 0),
            mc("Quantos motoristas a AgroRota tinha?", ["Cerca de duzentos", "Cerca de vinte", "Cerca de dois mil"], 0),
            fill("«It ___ to take three hours a day.»", "used"),
            match("Ligue:", [["We used to plan on paper.", "antes"], ["Now the app plans.", "agora"]]),
            ouvir("Quando eles ligam agora?", "Now the app sends the routes automatically, and we only call when there's a problem.", "bruno", ["Só quando há problema", "Todas as manhãs", "Uma vez por semana"]),
            ouvir_fill("Ouça e complete: «What was AgroRota ___ before the acquisition?»", "So, what was AgroRota like before the acquisition?", "sarah", "like"),
            corr("Corrija: «It was my costume to work on Saturdays. I use to travel a lot.»", ["I used to work on Saturdays. I used to travel a lot"]),
        ],
        "trabalho": [
            livre("Complete: «I used to ___. Now I ___.»", "I used to work in the office every day. Now I work from home twice a week."),
            fill("Em inglês: «A gente fazia os relatórios à mão. Agora o sistema faz.»", ["We used to do the reports by hand. Now the system does them", "We used to do the reports by hand. Now the system does it", "We used to make the reports by hand. Now the system does them"]),
            mc("Pergunta: «Did you ___ work on weekends?»", ["use to", "used to", "using to"], 0),
            mc("Para mostrar numa entrevista uma melhoria que você implantou:", ["We used to…, and now… (antes e depois)", "It was our costume to…", "Before we did… and now we are doing…"], 0),
            falar("Compare a sua empresa ou área há cinco anos e hoje, em quatro frases.", "We used to… It used to take… Now we… Now it takes…"),
        ],
        "missao": ("Antes e agora", "Grave 40 segundos comparando como era o seu trabalho há alguns anos e como é hoje, com used to e now."),
        "prof": ("Um processo que você melhorou", "Escreva um antes e depois de um processo que você melhorou, em três linhas, para usar numa entrevista."),
        "banco": [("used to", "costumava", "We used to plan everything in spreadsheets."), ("What was it like?", "Como era?", "What was AgroRota like before the acquisition?"), ("spreadsheet", "planilha", "We used to plan everything in spreadsheets."), ("automatically", "automaticamente", "The app sends the routes automatically.")],
    },
    {
        "n": 7, "entrega": "audio",
        "titulo": "Describing people: aparência e personalidade",
        "lead": "Descrever colegas e a si mesmo.",
        "objetivo": "Descrever colegas e a si mesmo com adjetivos de personalidade de trabalho.",
        "atalho": ("Ponte", "-ivo vira -ive: creative, proactive, communicative, competitive. Dezenas de adjetivos de trabalho de uma vez."),
        "armadilha": "«Marina is very sympathetic»: sympathetic é compreensivo, solidário. Para simpática, friendly ou nice.",
        "cena_nar": "A carta de apresentação pede que o Bruno fale da equipe dele. Ele lê o rascunho para a Sarah.",
        "cena": [("Sarah", "Tell me about your team."), ("Bruno", "Marina is very sympathetic… I mean, she's very friendly. Everybody likes her. And she's very creative with routes."), ("Sarah", "What about Caio?"), ("Bruno", "Caio is quiet, but very proactive. He finds problems before they happen. Rafael is outgoing and patient with the drivers."), ("Sarah", "And you? How would they describe you?"), ("Bruno", "Hmm. Organized, calm… and a bit perfectionist."), ("Sarah", "Ha! I'd say reliable.")],
        "explicacao": [
            "Bruno describes his team: friendly, creative, quiet, proactive, outgoing, patient. Many of these words look like Portuguese. That's our bridge for today.",
            "A ponte da aula é a terminação -ivo, que vira -ive: criativo, creative; proativo, proactive; comunicativo, communicative; competitivo, competitive. Junte alguns que não se parecem com nada, mas aparecem muito: friendly (simpático), outgoing (extrovertido), reliable (confiável), quiet (calado), hard-working (esforçado).",
            "A armadilha é um falso amigo clássico: sympathetic. Em inglês, é quem demonstra compreensão quando alguém está mal. Simpático é friendly ou nice. To describe yourself in an interview, choose three adjectives and give one example for each.",
        ],
        "historia": [
            mc("Simpática, em inglês:", ["friendly", "sympathetic", "pleasant to"], 0),
            mc("Quem é calado, mas proativo?", ["Caio", "Rafael", "Marina"], 0),
            fill("«Rafael is outgoing and ___ with the drivers.»", "patient"),
            match("Ligue:", [["criativo", "creative"], ["comunicativo", "communicative"], ["competitivo", "competitive"], ["produtivo", "productive"]]),
            ouvir("Como a Sarah descreve o Bruno?", "Ha! I'd say reliable.", "sarah", ["Confiável", "Perfeccionista", "Calado"]),
            ouvir_fill("Ouça e complete: «He finds problems before they ___.»", "Caio is quiet, but very proactive. He finds problems before they happen.", "bruno", "happen"),
            corr("Corrija: «My boss is very sympathetic. Everybody likes her because she's funny and nice.»", ["My boss is very friendly. Everybody likes her because she's funny and nice", "My boss is very nice. Everybody likes her because she's funny and nice"]),
        ],
        "trabalho": [
            livre("Três adjetivos que descrevem você no trabalho, cada um com um exemplo.", "I'm organized: I plan my week every Monday. I'm reliable: my team knows I deliver on time. I'm curious: I always ask why."),
            fill("Em inglês: «A minha gerente é muito comunicativa e paciente.»", ["My manager is very communicative and patient", "My manager is very communicative and patient."]),
            mc("Para um colega que sempre entrega no prazo:", ["reliable", "sympathetic", "outgoing"], 0),
            mc("Numa entrevista: «How would your colleagues describe you?»", ["Três adjetivos, cada um com um exemplo curto", "Uma lista de dez adjetivos", "«They like me.»"], 0),
            falar("Descreva duas pessoas da sua equipe e você mesmo, com exemplos.", "Ana is very proactive. She always… Pedro is reliable… I'm…"),
        ],
        "missao": ("Como os colegas descrevem você", "Grave a resposta a «How would your colleagues describe you?» com três adjetivos e um exemplo para cada."),
        "prof": ("Uma recomendação", "Escreva um parágrafo de recomendação de um colega em inglês, com três adjetivos e exemplos."),
        "banco": [("friendly", "simpático", "She's very friendly. Everybody likes her."), ("outgoing", "extrovertido", "Rafael is outgoing and patient."), ("reliable", "confiável", "I'd say reliable."), ("proactive", "proativo", "Caio is quiet, but very proactive.")],
    },
    {
        "n": 8, "entrega": "audio",
        "titulo": "Faster, more efficient: comparar",
        "lead": "Comparar antes e depois, opções e resultados.",
        "objetivo": "Comparar antes e depois, duas opções ou dois resultados com comparativos.",
        "atalho": ("Regra de bolso", "Palavra curta ganha -er (faster, cheaper); palavra longa ganha more (more efficient). Than liga as duas partes."),
        "armadilha": "«More fast», «more big»: adjetivo curto não leva more: faster, bigger.",
        "cena_nar": "A carta precisa de números. O Caio ajuda o Bruno a comparar antes e depois do sistema novo.",
        "cena": [("Caio", "So, the new system is better in every way."), ("Bruno", "Yes. The routes are more fast. I mean, faster. Deliveries are twenty percent faster than last year."), ("Caio", "And cheaper. Fuel costs are twelve percent lower."), ("Bruno", "The drivers are happier, too. The app is easier than the old spreadsheets."), ("Caio", "And the reports are more accurate. Toronto loves that."), ("Bruno", "Great. So: faster, cheaper, more accurate. That's my paragraph.")],
        "explicacao": [
            "Bruno needs numbers for his letter: twenty percent faster, twelve percent lower, more accurate. Comparatives make results clear.",
            "Adjetivo de uma sílaba ganha -er: fast, faster; cheap, cheaper; low, lower. Os de duas sílabas terminados em -y trocam o y por -ier: happy, happier; easy, easier. Os longos usam more: more accurate, more efficient, more reliable. E dois irregulares que aparecem em todo lugar: good, better; bad, worse. Than conecta: faster than last year.",
            "A armadilha é usar more com tudo, como o «mais» do português: more fast, more big, more cheap. Para adjetivo curto, o -er já faz o papel do more. And numbers make comparisons stronger: twenty percent faster, half the time, twice as fast.",
        ],
        "historia": [
            mc("«Deliveries are twenty percent ___ than last year.»", ["faster", "more fast", "fastest"], 0),
            mc("Quanto caiu o custo de combustível?", ["Doze por cento", "Vinte por cento", "Dois por cento"], 0),
            fill("«The app is ___ than the old spreadsheets.» (easy)", "easier"),
            match("Ligue cada adjetivo ao comparativo:", [["cheap", "cheaper"], ["accurate", "more accurate"], ["good", "better"], ["happy", "happier"]]),
            ouvir("Do que Toronto gosta?", "And the reports are more accurate. Toronto loves that.", "caio", ["Dos relatórios mais precisos", "Das rotas mais curtas", "Do app novo"]),
            ouvir_fill("Ouça e complete: «Fuel costs are twelve percent ___.»", "And cheaper. Fuel costs are twelve percent lower.", "caio", "lower"),
            corr("Corrija: «The new office is more big and more cheap than the old one.»", ["The new office is bigger and cheaper than the old one"]),
        ],
        "trabalho": [
            livre("Compare o seu trabalho hoje e há três anos: «Today my job is ___er and more ___ than…»", "Today my job is busier and more strategic than three years ago."),
            fill("Em inglês: «O processo novo é mais rápido e mais eficiente.»", ["The new process is faster and more efficient", "The new process is quicker and more efficient"]),
            mc("«This year's results are ___ than last year's.» (bom)", ["better", "gooder", "more good"], 0),
            mc("Para mostrar um resultado numa entrevista:", ["Comparativo com número: «Twenty percent faster than before.»", "«It was more fast.»", "«It improved a lot, very much.»"], 0),
            falar("Compare duas ferramentas, fornecedores ou processos do seu trabalho, com números.", "Supplier A is cheaper, but supplier B is faster and more reliable."),
        ],
        "missao": ("Antes e depois com números", "Grave 30 segundos comparando um antes e depois do seu trabalho, com pelo menos dois números."),
        "prof": ("Três linhas de resultado", "Escreva três linhas de resultado para o seu currículo em inglês, cada uma com um comparativo e um número."),
        "banco": [("faster than", "mais rápido que", "Deliveries are twenty percent faster than last year."), ("fuel costs", "custos de combustível", "Fuel costs are twelve percent lower."), ("accurate", "preciso, exato", "The reports are more accurate."), ("better in every way", "melhor em todos os aspectos", "The new system is better in every way.")],
    },
    {
        "n": 9, "entrega": "audio",
        "titulo": "The best, the most: superlativos",
        "lead": "Destacar o melhor de uma experiência.",
        "objetivo": "Destacar o melhor, o maior ou o mais importante de uma experiência com superlativos.",
        "atalho": ("Frase-moldura", "«One of the best… I've ever…» destaca uma experiência: one of the best teams I've ever worked with."),
        "armadilha": "«It was the better project of my career»: o melhor, de todos, é the best. Better é só a comparação entre dois.",
        "cena_nar": "A Chloe lê a carta do Bruno e comenta numa chamada rápida.",
        "cena": [("Chloe", "Bruno, I love the letter. Which project are you most proud of?"), ("Bruno", "The Vale Verde project. It was the better project… the best project of my career."), ("Chloe", "Why?"), ("Bruno", "It was the hardest, too. The biggest client, the shortest deadline. But it's one of the best teams I've ever worked with."), ("Chloe", "Then say that! That's the strongest sentence in the letter."), ("Bruno", "Thanks, Chloe. You're the best.")],
        "explicacao": [
            "Bruno talks about his best project: the hardest, the biggest client, the shortest deadline. Superlatives show what stands out.",
            "O superlativo segue a lógica do comparativo. Palavra curta ganha the e -est: the biggest, the shortest, the hardest. Palavra longa ganha the most: the most important, the most difficult. E os irregulares: good, better, the best; bad, worse, the worst.",
            "A armadilha vem do português, em que «o melhor» e «melhor» usam a mesma palavra. Better compara dois; the best é o melhor de todos: the best project of my career. And the sentence frame of the lesson is great for interviews: one of the best teams I've ever worked with.",
        ],
        "historia": [
            mc("«It was the ___ project of my career.»", ["best", "better", "most good"], 0),
            mc("De que projeto o Bruno mais se orgulha?", ["O projeto Vale Verde", "O app dos motoristas", "A visita da Sarah"], 0),
            fill("«The biggest client, the ___ deadline.» (short)", "shortest"),
            match("Ligue cada adjetivo ao superlativo:", [["big", "the biggest"], ["important", "the most important"], ["good", "the best"], ["bad", "the worst"]]),
            ouvir("O que a Chloe achou?", "Then say that! That's the strongest sentence in the letter.", "chloe", ["É a frase mais forte da carta", "A carta está longa demais", "A frase precisa mudar"]),
            ouvir_fill("Ouça e complete: «It's one of the best teams I've ___ worked with.»", "But it's one of the best teams I've ever worked with.", "bruno", "ever"),
            corr("Corrija: «This is the more important client and the better team.»", ["This is the most important client and the best team"]),
        ],
        "trabalho": [
            livre("Complete: «One of the best ___ I've ever ___ was ___.»", "One of the best courses I've ever taken was a negotiation workshop in 2022."),
            fill("Em inglês: «Foi o projeto mais difícil e o mais interessante da minha carreira.»", ["It was the most difficult and the most interesting project of my career", "It was the hardest and the most interesting project of my career", "It was the most difficult and most interesting project of my career"]),
            mc("«She's the ___ manager I've ever had.» (bom)", ["best", "better", "most good"], 0),
            mc("Pergunta de entrevista: «What are you most proud of?»", ["«The project I'm most proud of is… It was the… and one of the best…»", "«I'm proud of everything.»", "«The better project was…»"], 0),
            falar("Responda «Which project are you most proud of?» com dois superlativos e a frase-moldura.", "The project I'm most proud of is… It was the hardest… and one of the best… I've ever…"),
        ],
        "missao": ("Do que você mais se orgulha", "Grave a resposta a «What are you most proud of in your career?» em até 45 segundos."),
        "prof": ("A frase mais forte", "Escreva a frase mais forte do seu perfil profissional com a moldura «one of the… I've ever…»."),
        "banco": [("be proud of", "ter orgulho de", "Which project are you most proud of?"), ("the best… of my career", "o melhor… da minha carreira", "It was the best project of my career."), ("one of the best… I've ever…", "um dos melhores… que já…", "One of the best teams I've ever worked with."), ("deadline", "prazo", "The shortest deadline.")],
    },
    {
        "n": 10, "entrega": "audio", "destaque": True,
        "titulo": "Um caso de trabalho em quatro partes",
        "lead": "Contexto, problema, ação e resultado, em 2 minutos.",
        "objetivo": "Contar um caso de trabalho em quatro partes, contexto, problema, ação e resultado, em 2 minutos.",
        "atalho": ("Frase-moldura", "«The situation was… The problem was… So I… As a result…» organiza qualquer caso de entrevista."),
        "armadilha": "«The clients won money»: win é ganhar uma disputa. Dinheiro se faz, se economiza ou se ganha com o trabalho: make, save, earn.",
        "cena_nar": "Véspera do envio. O Dan faz a última simulação: a pergunta mais difícil.",
        "cena": [("Dan", "Tell me about a problem you solved."), ("Bruno", "OK. The situation was this: last year, the trucks of our biggest client, Vale Verde, were arriving late at the silos."), ("Bruno", "The problem was the routes. We planned them once a week, and the roads changed every day."), ("Bruno", "So I proposed daily routes with real-time traffic data. I tested it with ten drivers first."), ("Bruno", "As a result, deliveries got twenty percent faster, and the client won… the client saved a lot of money. And they renewed the contract."), ("Dan", "Context, problem, action, result. Two minutes. Perfect. Send it!")],
        "explicacao": [
            "This is the classic interview answer. Bruno uses four parts: the situation, the problem, what he did, and the result. Listen again: the situation was… the problem was… so I… as a result…",
            "Recrutadores no mundo inteiro pedem casos assim, e muitos chamam essa estrutura de STAR (situation, task, action, result). A sua versão tem quatro partes simples. Situação: onde e quando, no past simple. Problema: o que estava errado. Ação: o que você fez, sempre com I, mesmo num trabalho de equipe. Resultado: o que mudou, de preferência com um número e, se der, com o que continua até hoje.",
            "A armadilha é o verbo ganhar. Win é ganhar uma competição, um prêmio, um contrato: we won the contract. Dinheiro se faz (make money), se ganha como salário (earn) ou se economiza (save money). This is your highlight mission: record your own four-part case in two minutes.",
        ],
        "historia": [
            mc("Qual é a primeira parte do caso?", ["The situation", "The result", "The action"], 0),
            mc("O que causava os atrasos na Vale Verde?", ["Rotas planejadas uma vez por semana", "Motoristas novos", "Caminhões velhos"], 0),
            fill("«As a ___, deliveries got twenty percent faster.»", "result"),
            mc("Qual é a ordem do caso?", ["The situation was… · The problem was… · So I proposed… · As a result…", "The problem was… · As a result… · The situation was… · So I proposed…", "So I proposed… · The situation was… · As a result… · The problem was…"], 0),
            ouvir("Como o Bruno começou?", "So I proposed daily routes with real-time traffic data. I tested it with ten drivers first.", "bruno", ["Testou com dez motoristas", "Mudou todas as rotas de uma vez", "Pediu ajuda a Toronto"]),
            ouvir_fill("Ouça e complete: «And they ___ the contract.»", "And they renewed the contract.", "bruno", "renewed"),
            corr("Corrija: «We won a lot of money with the new process and we won time.»", ["We saved a lot of money with the new process, and we saved time", "We saved a lot of money with the new process and we saved time"]),
        ],
        "trabalho": [
            mc("«We ___ the contract with the biggest client.» (ganhar uma disputa)", ["won", "saved", "earned"], 0),
            fill("Em inglês: «Como resultado, a empresa economizou 15% e o cliente renovou.»", ["As a result, the company saved fifteen percent, and the client renewed", "As a result, the company saved 15%, and the client renewed", "As a result, the company saved 15% and the client renewed", "As a result, the company saved fifteen percent and the client renewed"]),
            livre("As quatro partes de um caso seu, uma frase cada.", "The situation was… The problem was… So I… As a result…"),
            mc("Num caso de equipe, como falar da sua ação?", ["Com I: «I proposed…, I organized…», reconhecendo a equipe no resultado", "Só com we, para não parecer arrogante", "Sem dizer quem fez"], 0),
            falar("★ Grave o seu caso de trabalho em quatro partes, em 2 minutos.", "Situação no past simple, problema, «So I…», resultado com número e o que continua hoje."),
        ],
        "missao": ("O seu caso em quatro partes", "★ Missão de destaque: grave em 2 minutos um caso real do seu trabalho em quatro partes, como numa entrevista. O monitor comenta em áudio."),
        "prof": ("O caso por escrito", "Escreva o mesmo caso em 120 palavras, para usar num processo seletivo ou numa avaliação de desempenho."),
        "banco": [("The situation was…", "O contexto era…", "The situation was this: the trucks were arriving late."), ("So I…", "Então eu…", "So I proposed daily routes."), ("As a result…", "Como resultado…", "As a result, deliveries got faster."), ("save money", "economizar dinheiro", "The client saved a lot of money.")],
    },
]


def pronuncia():
    def forte(palavra, certa, outras, voz="sarah"):
        return mc(f"Ouça «{palavra}». Onde está a sílaba forte?", [certa] + outras, 0, "As outras sílabas ficam fracas, quase sempre com o schwa /ə/.", audio=palavra, voz=voz)
    secoes = [{"titulo": "Fortes e fracas", "sub": "Marque a sílaba forte. As fracas relaxam no schwa.", "itens": [
        forte("problem", "PROB-lem", ["pro-BLEM"]),
        forte("Canada", "CA-na-da", ["ca-NA-da", "ca-na-DA"], "dan"),
        forte("presentation", "pre-sen-TA-tion", ["PRE-sen-ta-tion", "pre-SEN-ta-tion"]),
        forte("result", "re-SULT", ["RE-sult"], "dan"),
        forte("contract", "CON-tract", ["con-TRACT"]),
        forte("percent", "per-CENT", ["PER-cent"], "chloe"),
        mc("O schwa /ə/ é:", ["a vogal relaxada das sílabas fracas", "uma vogal longa e forte", "um som que só existe no inglês britânico"], 0),
        mc("Em «about», qual sílaba tem o schwa?", ["a- (a primeira)", "-bout (a segunda)"], 0, "A-BOUT: a primeira sílaba é fraca e relaxa no /ə/.", audio="about", voz="sarah"),
    ]}]
    url, total = pagina_exercicios("m6/pronuncia-exercicios.html", "Módulo 6 · Pronúncia em Foco", "Schwa: o som mais comum do inglês",
        "Oito exercícios de escuta. Depois, faça a produção do vídeo: «As a result, deliveries got twenty percent faster.», primeiro com todas as sílabas iguais e depois com as fracas relaxadas.", secoes, R)
    return {"titulo": "Pronúncia em Foco · O schwa", "itens": [
        video("Vídeo · Schwa: o som mais comum do inglês"),
        {"tipo": "html", "titulo": f"Exercícios de escuta ({total})", "url": url, "exercicios": total},
        missao("Missão · O seu caso, com as sílabas fortes", "Grave o seu caso de trabalho da Aula 10 e, no texto, marque as sílabas fortes. O monitor comenta em áudio.", None, "audio_texto"),
    ]}


def ouvido():
    lenta = "I have worked here since 2019. She has been to Mexico. They have done it. We have already sent it."
    natural = "I've worked here since 2019. She's been to Mexico. They've done it. We've already sent it."
    escutas = "".join(f'<span class="banco"><button type="button" data-src="{M.audio(t, v)}">{r} <i>▶</i></button></span> ' for r, t, v in [
        ("1 · Lenta", lenta, "narradora"), ("2 · Natural", natural, "sarah"), ("3 · Outra voz", natural, "dan")])
    secoes = [{"titulo": "Qual você ouviu?", "sub": "O v quase some, mas está lá.", "itens": [
        mc("Você ouviu:", ["I've worked", "I worked"], 0, audio="I've worked here since 2019.", voz="dan"),
        mc("Você ouviu:", ["We sent", "We've sent"], 0, audio="We sent it on Monday.", voz="andrea"),
        mc("Você ouviu:", ["They've done it", "They done it"], 0, audio="They've done it.", voz="dan"),
        mc("Você ouviu:", ["I lived", "I've lived"], 0, audio="I lived in Toronto in 2015.", voz="sarah"),
    ]}, {"titulo": "She's = she is ou she has?", "sub": "Se vem particípio depois, é has.", "itens": [
        mc("«She's been to Mexico.»", ["has", "is"], 0, audio="She's been to Mexico.", voz="andrea"),
        mc("«She's busy.»", ["is", "has"], 0, audio="She's busy.", voz="andrea"),
        mc("«She's done it.»", ["has", "is"], 0, audio="She's done it.", voz="sarah"),
    ]}, {"titulo": "Complete", "sub": "Escreva a forma contraída.", "itens": [
        fill("«___ known her for years.»", ["I've", "I have"], audio="I've known her for years.", voz="dan"),
        fill("«___ just left.»", ["She's", "She has"], audio="She's just left.", voz="sarah"),
    ]}, {"titulo": "Transcrição", "sub": "Escreva a frase da Andrea.", "itens": [
        fill("Ouça e escreva.", ["I've worked with Sarah for eight years", "I've worked with Sarah for eight years.", "I have worked with Sarah for eight years"], audio="I've worked with Sarah for eight years.", voz="andrea"),
    ]}]
    url, total = pagina_exercicios("m6/ouvido-treinado.html", "Módulo 6 · Ouvido Treinado", "O have que some",
        "Antes dos exercícios, ouça as três escutas da conversa sobre a vaga: " + escutas
        + "<br><small>Depois de I, you, we e they, um v quase mudo antes do verbo indica have. Depois de she ou he, se vier particípio, o 's é has.</small>", secoes, R)
    return {"titulo": "Ouvido Treinado · O have que some", "itens": [
        video("Vídeo · O have que some"),
        {"tipo": "html", "titulo": f"Exercícios de escuta ({total})", "url": url, "exercicios": total},
        missao("Missão · Uma entrevista simulada", "Assista a uma entrevista de emprego simulada em inglês e anote as experiências que o candidato cita. Marque como feito.", None, "feito"),
    ]}


def aprender():
    url = pagina_livre("m6/aprender-a-aprender.html", "Módulo 6 · Aprender a Aprender", "Ler para aprender",
        "Na Ampliação, a leitura passa a ser uma das formas mais eficientes de ganhar vocabulário, desde que seja a leitura certa.",
        '<div class="card dark"><p class="k">Por que fácil</p><p style="margin:0">A leitura fluente, sem dicionário, exige conhecer quase todas as palavras do texto, perto de 98% (Hu e Nation, 2000).</p></div>'
        + '<div class="grid2"><div class="card"><p class="k">Leia fácil e muito</p><p style="margin:0">Textos em que você entende quase tudo, por prazer, em quantidade (Day e Bamford, 1998).</p></div>'
        + '<div class="card"><p class="k">Livros graduados</p><p style="margin:0">Séries como Oxford Bookworms e Penguin Readers, escritas por nível.</p></div></div>'
        + '<div class="grid2"><div class="card"><p class="k">A sua área</p><p style="margin:0">Notícias e newsletters da sua área, sobre um assunto que você já conhece em português.</p></div>'
        + '<div class="card"><p class="k">Anote pouco</p><p style="margin:0">Três palavras por leitura vão para o seu Banco Chave pessoal.</p></div></div>'
        + '<div class="missao"><p class="k">Missão · marque como feito</p><h3>Dez minutos por dia</h3><p style="margin:0">Leia 10 minutos por dia, durante uma semana, algo em que você entende quase tudo.</p></div>'
        + '<p class="nota">Hu, M.; Nation, I. S. P. (2000). Unknown vocabulary density and reading comprehension. · Day, R. R.; Bamford, J. (1998). Extensive Reading in the Second Language Classroom. · Nation, I. S. P. (2013). Learning Vocabulary in Another Language.</p>', R)
    return {"titulo": "Aprender a Aprender · Ler para aprender", "itens": [
        video("Vídeo · Ler para aprender"),
        {"tipo": "html", "titulo": "Ler para aprender, na prática", "url": url},
        missao("Missão · Dez minutos por dia", "Leia 10 minutos por dia, durante uma semana, algo em que você entende quase tudo. Marque como feito.", None, "feito"),
    ]}


def imersao():
    url = pagina_livre("m6/imersao.html", "Módulo 6 · Imersão Cultural", "Austrália e Nova Zelândia",
        "O país da Chloe e o vizinho do outro lado do mar da Tasmânia.",
        '<div class="grid2"><div class="card"><p class="k">No trabalho</p><ul class="lista"><li>Na Austrália, o ambiente tende a ser informal e pouco hierárquico: chefes pelo primeiro nome, humor e autoironia.</li>'
        '<li>Há desconfiança de quem se promove demais: a expressão «tall poppy syndrome» descreve isso.</li>'
        '<li>A Nova Zelândia tem o inglês e o maori como línguas oficiais, e o cumprimento maori «kia ora» é comum também em inglês.</li></ul></div>'
        + '<div class="card"><p class="k">Quatro expressões</p><ul class="lista"><li><b>no worries</b>: de nada, tudo bem</li><li><b>arvo</b>: tarde (this arvo)</li>'
        '<li><b>How are you going?</b>: como vai?</li><li><b>heaps</b>: muito (heaps of work)</li></ul></div></div>'
        + '<h2>Para a sua FIA</h2><div class="card"><ul class="lista"><li><b>Podcast:</b> «Conversations», da rádio pública australiana ABC, com histórias de vida e de carreira.</li></ul></div>'
        + '<p class="nota">Generalizações culturais são pontos de partida. A oferta de programas muda; se um item sair do ar, procure um equivalente da mesma fonte.</p>', R)
    return {"titulo": "Imersão Cultural · Austrália e Nova Zelândia", "itens": [{"tipo": "html", "titulo": "Austrália e Nova Zelândia", "url": url}]}


def revisao():
    secoes = [{"titulo": "Caça aos erros", "sub": "O primeiro rascunho da carta do Bruno: «I work at AgroRota since 2019, and I'm coordinator since three years. I have finished the Vale Verde project last year. It was our costume to call every driver; now the routes are more fast. My team is very sympathetic. It was the better project of my career, and the client won a lot of money. I have gone to Mexico twice.» Corrija cada trecho.", "itens": [
        corr("«I work at AgroRota since 2019»", ["I've worked at AgroRota since 2019", "I have worked at AgroRota since 2019"]),
        corr("«I'm coordinator since three years»", ["I've been a coordinator for three years", "I have been a coordinator for three years", "I've been coordinator for three years"]),
        corr("«I have finished the Vale Verde project last year»", ["I finished the Vale Verde project last year"]),
        corr("«It was our costume to call every driver»", ["We used to call every driver"]),
        corr("«now the routes are more fast»", ["now the routes are faster"]),
        corr("«My team is very sympathetic»", ["My team is very friendly", "My team is very nice"]),
        corr("«It was the better project of my career»", ["It was the best project of my career"]),
        corr("«the client won a lot of money»", ["the client saved a lot of money"]),
        corr("«I have gone to Mexico twice»", ["I've been to Mexico twice", "I have been to Mexico twice"]),
    ]}, {"titulo": "Quiz relâmpago", "sub": "Uma pergunta por aula.", "itens": [
        mc("Aula 1 · «Trabalho aqui desde 2020»:", ["I've worked here since 2020.", "I work here since 2020.", "I'm working here since 2020."], 0),
        mc("Aula 2 · Você foi a Lima e já voltou:", ["I've been to Lima.", "I've gone to Lima.", "I went to Lima since."], 0),
        mc("Aula 3 · «Ainda não mandei»:", ["I haven't sent it yet.", "I didn't send yet.", "I yet didn't send it."], 0),
        mc("Aula 4 · Com «last year»:", ["I finished it last year.", "I have finished it last year.", "I've finish it last year."], 0),
        mc("Aula 5 · «Há seis anos» (duração):", ["for six years", "since six years", "ago six years"], 0),
        mc("Aula 6 · «A gente costumava viajar muito»:", ["We used to travel a lot.", "It was our costume to travel a lot.", "We use to traveled a lot."], 0),
        mc("Aula 7 · Simpático:", ["friendly", "sympathetic", "symphatic"], 0),
        mc("Aula 8 · Mais barato:", ["cheaper", "more cheap", "more cheaper"], 0),
        mc("Aula 9 · O melhor de todos:", ["the best", "the better", "the most good"], 0),
        mc("Aula 10 · Economizar dinheiro:", ["save money", "win money", "gain money"], 0),
    ]}]
    url, total = pagina_exercicios("m6/revisao-quiz.html", "Módulo 6 · Revisão Inteligente", "Caça aos erros e quiz do Módulo 6",
        "Nove correções e dez perguntas rápidas. Depois, marque o semáforo do módulo na página seguinte.", secoes, R)
    sem = pagina_livre("m6/revisao-semaforo.html", "Módulo 6 · Revisão Inteligente", "O semáforo do Módulo 6",
        "Verde: consigo sem pensar. Amarelo: consigo com esforço. Vermelho: ainda não. Cada amarelo ou vermelho mostra qual aula rever.",
        semaforo([("Falar da minha trajetória com o present perfect", "Aula 1"), ("Perguntar e contar experiências com ever e never", "Aula 2"), ("Dar o status com already, yet e just", "Aula 3"),
                  ("Escolher entre present perfect e past simple", "Aula 4"), ("Dizer há quanto tempo com for e since", "Aula 5"), ("Comparar antes e agora com used to", "Aula 6"),
                  ("Descrever pessoas da equipe e a mim mesmo", "Aula 7"), ("Comparar resultados com números", "Aula 8"), ("Destacar o melhor de uma experiência", "Aula 9"), ("Contar um caso em quatro partes", "Aula 10")])
        + '<p class="nota">Nada aqui é salvo: é um retrato honesto para você decidir o que rever antes do Checkpoint.</p>', R)
    return {"titulo": "Revisão Inteligente", "itens": [
        video("Vídeo · O Rafael pergunta como foi preparar a candidatura"),
        {"tipo": "html", "titulo": f"Caça aos erros e quiz ({total})", "url": url, "exercicios": total},
        {"tipo": "html", "titulo": "Semáforo do módulo", "url": sem},
    ]}


def checkpoint():
    modelo = ("I've worked in logistics for nine years, and I've been a coordinator since 2022. I've led three big projects and I've worked with teams in four countries. "
              "We used to plan everything in spreadsheets. Now we use an app, and deliveries are twenty percent faster. One of the best projects I've ever worked on was our new route system.")
    url = pagina_livre("m6/checkpoint.html", "Módulo 6 · Checkpoint", "A sua carreira em 2 minutos",
        "Um áudio que fecha o módulo e volta no Desafio da Ampliação.",
        tabela(["Parte", "O que você entrega"], [
            ["Áudio · 2 minutos", "«Minha carreira até aqui e onde estou hoje»: há quanto tempo, o que já fez, como era antes e como é hoje, um resultado com número"],
            ["Conferência · 2 minutos", "Ouça a gravação e marque na lista: present perfect, for ou since, used to, um comparativo"],
        ])
        + f'<div class="card"><p class="k">Um começo possível</p><p style="font-weight:400;font-size:15px">{modelo}</p><button type="button" class="ouvir" data-ouvir="{M.audio(modelo)}">▶ Ouvir o modelo</button></div>'
        + '<div class="grid2"><div class="card"><p class="k">Versões</p><ul class="lista"><li><b>Guiada:</b> com a moldura «I\'ve worked… for… · I used to… · Now… · One of the best…»</li>'
        '<li><b>Padrão:</b> sem moldura</li><li><b>Ampliada:</b> 3 minutos, com um caso de trabalho em quatro partes no meio</li></ul></div>'
        + '<div class="card dark"><p class="k">Autoavaliação</p><p style="margin:0">«Eu consigo falar da minha trajetória, das minhas experiências e dos meus resultados em 2 minutos.» Escolha uma: '
        '<b>consigo com ajuda · sozinho · e já usei no trabalho · ainda não</b>, e escreva junto com a entrega.</p></div></div>'
        + '<div class="card"><p class="k">Na conferência, marque</p>' + checklist(["Usei o present perfect para o que continua até hoje", "Usei for ou since", "Comparei antes e agora com used to",
                                                                                  "Usei um comparativo com número", "Falei de um resultado"]) + "</div>"
        + '<p class="nota">Guarde esta gravação e a Missão de destaque da Aula 10: elas voltam no Desafio da Ampliação, no Módulo 8.</p>', R)
    m = missao("Entregar o Checkpoint do Módulo 6",
        "Grave aqui o seu áudio de 2 minutos: «Minha carreira até aqui e onde estou hoje», com há quanto tempo, o que você já fez, como era antes e como é hoje e um resultado com número. "
        "No texto, escreva o que você marcou na conferência (present perfect, for ou since, used to, comparativo).\n\nNo fim, a sua autoavaliação: consigo com ajuda · sozinho · e já usei no trabalho · ainda não.", None, "audio_texto")
    m["conclui_modulo"] = True
    return {"titulo": "Checkpoint · A sua carreira em 2 minutos", "itens": [{"tipo": "html", "titulo": "Checkpoint: a sua carreira em 2 minutos", "url": url}, m]}


def gerar():
    fases = [{"titulo": "Boas-vindas", "itens": [video("Vídeo 0 · Boas-vindas ao Módulo 6")]}]
    for a in AULAS:
        fases.append(montar_aula(6, a, R, SUB))
        if a["n"] == 2:
            fases.append(ouvido())
        if a["n"] == 5:
            fases.append(aprender())
        if a["n"] == 10:
            fases.append(pronuncia())
    fases += [imersao(), revisao(), checkpoint()]
    return {
        "titulo": "Módulo 6 · Experiences and results",
        "descricao": "Junho, e a Northline abre uma vaga para a América Latina: o present perfect sem medo, experiências, already e yet, for e since, antes e agora, pessoas, comparações e o caso de trabalho em quatro partes, contado em 2 minutos.",
        "capa": "/capas-prontas/presenting.jpg",
        "fases": fases,
    }
