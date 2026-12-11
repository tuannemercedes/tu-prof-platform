"""Inglês Chave · Módulo 2 · My routine, my work (roteiro de 11/12/2026, versão 1 para validação do professor).
As respostas certas, as cenas, as falas e as Missões vêm do roteiro; as alternativas erradas das questões
de escolha, o quiz e o semáforo foram escritos para a plataforma e passam pela validação do professor."""
import motor_ingles as M
from motor_ingles import falar, livre, montar_aula
from gerar import pagina_exercicios, pagina_livre, tabela
from base import checklist, corr, fill, match, mc, missao, multi, order, semaforo, video

R = "Inglês Chave · Módulo 2"
SUB = "A rotina nova do Bruno com a equipe da Northline."


def ouvir(p, fala, voz, o, e=""):
    return mc(p, o, 0, e + f' <small>Áudio: «{fala}»</small>', audio=fala, voz=voz)


def ouvir_fill(p, fala, voz, a, e=""):
    return fill(p, a, e + f' <small>Áudio: «{fala}»</small>', audio=fala, voz=voz)


AULAS = [
    # ---------------------------------------------------------------- AULA 1
    {
        "n": 1, "entrega": "audio_texto",
        "titulo": "I work, I live: o present simple",
        "lead": "Contar o que você faz toda semana no trabalho, com verbos no presente.",
        "objetivo": "Descrever o que faz no trabalho toda semana com verbos no presente.",
        "atalho": ("Ponte", "-izar vira -ize: organize, prioritize, finalize, analyze. Muitos verbos de trabalho já estão na sua cabeça."),
        "armadilha": "«I am work at…»: misturar to be com o verbo principal. Ou é «I'm a coordinator», ou é «I work at AgroRota».",
        "cena_nar": "Segunda-feira, 10h em Curitiba, 8h em Toronto. Primeiro stand-up da equipe.",
        "cena": [("Sarah", "OK, quick round. What do you do every week? Dan, you first."), ("Dan", "I plan the new features and I organize the sprint with the developers."), ("Chloe", "I design the screens and I test them with users."), ("Sarah", "Great. Bruno?"), ("Bruno", "I am work with the routes. I organize the deliveries in the South."), ("Sarah", "So you work with the routes and you organize the deliveries. Perfect."), ("Bruno", "Yes. And I analyze the delays every Friday.")],
        "explicacao": [
            "Para falar do que você faz sempre, toda semana, no trabalho, o inglês usa o <b>present simple</b>. A forma é a mais simples possível: I work, you work, we work, they work. O verbo não muda e não precisa de nada antes.",
            "O erro do Bruno é o mais comum entre brasileiros que já estudaram: «I am work». O «am» sobra. Ou você usa to be com uma palavra, I'm a coordinator, ou usa o verbo de ação sozinho, I work at AgroRota. Os dois juntos, não.",
            "O atalho é a ponte dos verbos: o que termina em «-izar» costuma terminar em <b>-ize</b>. Organizar, organize. Priorizar, prioritize. Analisar, analyze. Finalizar, finalize. Cuidado com a sílaba forte: <b>OR</b>ganize, pri<b>OR</b>itize, <b>AN</b>alyze.",
        ],
        "historia": [
            mc("«I ___ the new features.» (Dan)", ["plan", "am plan", "plans"], 0, "I + verbo, sem nada antes e sem -s."),
            mc("O que a Chloe faz?", ["Desenha as telas e testa com usuários", "Organiza o sprint", "Analisa os atrasos"], 0),
            fill("«I ___ the deliveries in the South.» (organizar)", "organize"),
            match("Ligue:", [["organize", "organizar"], ["prioritize", "priorizar"], ["analyze", "analisar"]], "A ponte -izar → -ize."),
            ouvir("Com quem o Dan organiza o sprint?", "I organize the sprint with the developers.", "dan", ["Com os desenvolvedores", "Com os usuários", "Com a Sarah"]),
            ouvir_fill("Ouça e complete: «And I ___ the delays every Friday.»", "And I analyze the delays every Friday.", "bruno", "analyze"),
            corr("Corrija: «I am work with the routes.»", ["I work with the routes"], "Sem o am: I work."),
        ],
        "trabalho": [
            livre("Escreva três verbos do seu trabalho terminados em -izar, em inglês.", "organizar → organize; finalizar → finalize; priorizar → prioritize."),
            livre("Complete: «Every week, I ___.» (duas tarefas)", "Every week, I prepare the sales report and I visit two clients."),
            mc("No stand-up, para dizer o que você faz toda semana:", ["I check the contracts every week.", "I am check the contracts every week.", "I checking the contracts every week."], 0),
            mc("Qual frase está certa?", ["I work in marketing.", "I am work in marketing.", "I'm working in marketing every week."], 0),
            falar("Diga três frases sobre o que você faz toda semana.", "I plan the budget. I organize the team meetings. I analyze the results."),
        ],
        "missao": ("What do you do every week?", "Grave 30 segundos respondendo à pergunta da Sarah: «What do you do every week?»."),
        "prof": ("A sua parte do stand-up", "Escreva a sua parte de um stand-up: três tarefas da sua semana em três frases."),
        "banco": [("What do you do every week?", "O que você faz toda semana?", "OK, quick round. What do you do every week?"), ("organize", "organizar", "I organize the sprint."), ("analyze", "analisar", "I analyze the delays every Friday."), ("delay", "atraso", "the delays in the South")],
    },
    # ---------------------------------------------------------------- AULA 2
    {
        "n": 2, "entrega": "audio_texto",
        "titulo": "She works: o -s da terceira pessoa",
        "lead": "Falar do trabalho de outras pessoas com o -s, falado e escrito.",
        "objetivo": "Falar do trabalho de outras pessoas com o -s da terceira pessoa, falado e escrito.",
        "atalho": ("Escuta", "O -s tem três sons: works /s/, plans /z/, manages /ɪz/. E é ele que mostra que você está falando de outra pessoa."),
        "armadilha": "«He work in sales»: esquecer o -s. Em português, «ele trabalha» e «eu trabalho» já são diferentes; em inglês, só o -s faz essa diferença.",
        "cena": [("Sarah", "Bruno, tell me about your team. Who does what?"), ("Bruno", "OK. Marina plans the routes. Rafael checks the trucks every morning."), ("Bruno", "And Caio manage the data."), ("Sarah", "So Caio manages the data. Great. And who talks to the drivers?"), ("Bruno", "Rafael. He talks to the drivers and he fixes the problems."), ("Sarah", "Sounds like a strong team.")],
        "explicacao": [
            "Quando você fala de outra pessoa, he, she ou it, o verbo no presente ganha um <b>-s</b>: she plans, he checks, it works. É a única mudança do present simple, e é a que o brasileiro mais esquece.",
            "Esse -s tem três sons. Depois de sons surdos (works, checks), soa /s/. Depois de sons sonoros (plans, calls), soa /z/. Depois de s, x, ch ou sh, ganha uma sílaba: manages, fixes, finishes. Na escrita, verbos em -sh, -ch, -x e -o recebem -es: fixes, goes, does.",
            "Numa call, o -s é muitas vezes a única pista de que você está falando de outra pessoa ou de um processo. «The system update» e «The system updates» dizem coisas diferentes. A Sarah não apontou o erro: só repetiu, Caio manages.",
        ],
        "historia": [
            mc("«Marina ___ the routes.»", ["plans", "plan", "is plan"], 0, "She → -s."),
            mc("Quem fala com os motoristas?", ["Rafael", "Caio", "Marina"], 0),
            fill("«Rafael ___ the trucks every morning.» (check)", "checks"),
            match("Ligue cada verbo ao som do -s:", [["works", "/s/"], ["plans", "/z/"], ["manages", "/ɪz/"]]),
            ouvir("Quantas sílabas tem «fixes»?", "He fixes the problems.", "bruno", ["Duas", "Uma", "Três"], "Depois do som de x, o -es vira uma sílaba: fix-es."),
            ouvir_fill("Ouça e complete: «So Caio ___ the data.»", "So Caio manages the data. Great.", "sarah", "manages"),
            corr("Corrija: «And Caio manage the data.»", ["And Caio manages the data", "Caio manages the data"]),
        ],
        "trabalho": [
            fill("«I prepare the reports.» → fale da sua chefe: «She ___ the reports.»", "prepares"),
            livre("Escreva o que duas pessoas do seu time fazem.", "Lucas manages the budget. Bia talks to the clients."),
            mc("Para explicar quem cuida de quê na sua área:", ["Ana handles the contracts.", "Ana handle the contracts.", "Ana is handle the contracts."], 0),
            mc("«The system ___ every hour.»", ["updates", "update", "is update"], 0, "The system = it → -s."),
            falar("Apresente o seu time em quatro frases, uma por pessoa.", "Paula manages the team. João checks the numbers…"),
        ],
        "missao": ("Quem faz o quê", "Grave a apresentação do seu time: quem faz o quê, uma frase por pessoa."),
        "prof": ("Who does what", "Escreva a seção «Who does what» de um documento de onboarding da sua área."),
        "banco": [("Who does what?", "Quem faz o quê?", "Tell me about your team. Who does what?"), ("check", "conferir, verificar", "Rafael checks the trucks."), ("manage", "gerenciar, cuidar de", "Caio manages the data."), ("fix", "resolver, consertar", "He fixes the problems.")],
    },
    # ---------------------------------------------------------------- AULA 3
    {
        "n": 3, "entrega": "texto",
        "titulo": "Do you…?: o primeiro motor",
        "lead": "Perguntas e negativas no presente com do e does, sem mexer no verbo principal.",
        "objetivo": "Fazer perguntas e negativas no presente com do e does, sem mexer no verbo principal.",
        "atalho": ("Motor", "Do e does fazem qualquer pergunta e negativa no presente. O does já carrega o -s; o verbo fica limpo."),
        "armadilha": "«Does she works?»: o -s aparece duas vezes. Com does, o verbo volta à forma básica.",
        "cena": [("Sarah", "Bruno, do you work on Saturdays?"), ("Bruno", "No, I don't. But my team works on Saturday mornings, in the harvest season."), ("Sarah", "Oh, interesting. Does Rafael work on weekends too?"), ("Bruno", "Yes, he does. And Dan, does Chloe works in our morning?"), ("Dan", "Does Chloe work in our morning? Yes! She works at night, Sydney time."), ("Sarah", "She doesn't sleep much in our calls!")],
        "explicacao": [
            "O primeiro motor da formação: <b>do</b>. Para perguntar no presente, do antes da pessoa: Do you work on Saturdays? Para negar, don't: I don't work on Saturdays. O verbo principal não muda.",
            "Com he, she e it, o motor vira <b>does</b>. E o atalho: o does já carrega o -s, por isso o verbo fica limpo. Does she work? She doesn't work. Nunca «does she works». O Dan repetiu do jeito certo, sem corrigir.",
            "Respostas curtas: Yes, I do. No, I don't. Yes, he does. Responder só «yes» ou «no» é aceito, mas a resposta com o motor soa mais natural e mais firme.",
        ],
        "historia": [
            mc("«___ you work on Saturdays?»", ["Do", "Does", "Are"], 0),
            mc("«___ Rafael work on weekends?»", ["Does", "Do", "Is"], 0, "Rafael = he → does."),
            fill("«No, I ___.»", ["don't", "do not"]),
            order("Monte a pergunta:", "Does Chloe work in our morning?"),
            ouvir("Quando o time do Bruno trabalha?", "But my team works on Saturday mornings, in the harvest season.", "bruno", ["Sábado de manhã, na safra", "Todo sábado o dia inteiro", "Nunca no fim de semana"]),
            ouvir_fill("Ouça e complete: «She ___ sleep much in our calls!»", "She doesn't sleep much in our calls!", "sarah", ["doesn't", "does not"]),
            corr("Corrija: «Does Chloe works in our morning?»", ["Does Chloe work in our morning?"], "Com does, o verbo fica sem -s."),
        ],
        "trabalho": [
            fill("Faça a pergunta: «You travel for work.»", ["Do you travel for work?"]),
            fill("Negue: «My manager works on Fridays.»", ["My manager doesn't work on Fridays", "My manager does not work on Fridays"]),
            mc("Para perguntar a um colega novo se ele trabalha de casa:", ["Do you work from home?", "Does you work from home?", "You work from home?"], 0, "A última é possível na fala, mas a pergunta com o motor é a forma segura."),
            livre("Complete: «I don't ___, but I ___.»", "I don't work on weekends, but I check my email on Sundays."),
            falar("Faça três perguntas com do ou does para conhecer um colega novo.", "Do you work from home? Does your team travel? Do you like your job?"),
        ],
        "missao": ("Cinco perguntas com do", "Escreva cinco perguntas com do ou does para fazer a um colega estrangeiro, e responda a duas delas sobre você."),
        "prof": ("Perguntas para a próxima reunião", "Prepare três perguntas com do/does para a próxima reunião com alguém de outra área ou empresa."),
        "banco": [("Do you work on Saturdays?", "Você trabalha aos sábados?", "Bruno, do you work on Saturdays?"), ("Yes, he does. / No, I don't.", "Sim, ele trabalha. / Não, eu não.", "Does Rafael work on weekends? Yes, he does."), ("harvest season", "época da safra", "in the harvest season"), ("weekend", "fim de semana", "Does Rafael work on weekends too?")],
    },
    # ---------------------------------------------------------------- AULA 4
    {
        "n": 4, "entrega": "audio_texto", "destaque": True,
        "titulo": "My day: horários com at, in e on",
        "lead": "Contar a rotina com horários, dias e períodos.",
        "objetivo": "Contar a rotina com horários, dias e períodos usando at, in e on.",
        "atalho": ("Regra de bolso", "At para hora, on para dia, in para o resto (mês, ano, manhã, tarde)."),
        "armadilha": "«In Monday», «in 3 p.m.»: o português usa «em» para tudo; o inglês divide em três.",
        "cena": [("Sarah", "Let's fix our routine. Our team meeting is on Mondays at 8, Toronto time."), ("Bruno", "So in Monday at 10 in Curitiba."), ("Sarah", "Yes, on Monday at 10 your time. And the report is due on Fridays, in the afternoon."), ("Chloe", "In the afternoon for you, early Saturday morning for me!"), ("Bruno", "No problem. I start at 8 in the morning, so I send it at 3."), ("Sarah", "Perfect. And in March, we all meet in Toronto.")],
        "explicacao": [
            "O português tem uma preposição para o tempo: em. O inglês divide em três. <b>At</b> para o ponto exato: at 10, at noon, at night. <b>On</b> para o dia: on Monday, on Fridays, on March 3rd. <b>In</b> para períodos maiores: in the morning, in March, in 2027.",
            "A regra de bolso resolve quase tudo o que você vai dizer sobre agenda: at para hora, on para dia, in para o resto. A exceção mais comum é at night.",
            "Dois detalhes da cena: <b>your time</b> e <b>Toronto time</b> resolvem o fuso sem cálculo (on Monday at 10 your time). E <b>due</b> quer dizer «com prazo para»: the report is due on Fridays.",
        ],
        "historia": [
            mc("«Our team meeting is ___ Mondays.»", ["on", "in", "at"], 0, "Dia: on."),
            mc("«___ 8, Toronto time.»", ["at", "on", "in"], 0, "Hora: at."),
            fill("«The report is due on Fridays, ___ the afternoon.»", "in", "Período do dia: in."),
            match("Ligue:", [["at", "hora"], ["on", "dia"], ["in", "mês, ano, período"]]),
            ouvir("Para a Chloe, o relatório chega:", "In the afternoon for you, early Saturday morning for me!", "chloe", ["Sábado de manhã cedo", "Sexta à tarde", "Sábado à noite"]),
            ouvir_fill("Ouça e complete: «And ___ March, we all meet in Toronto.»", "Perfect. And in March, we all meet in Toronto.", "sarah", "in"),
            corr("Corrija: «So in Monday at 10 in Curitiba.»", ["So on Monday at 10 in Curitiba"], "Dia: on Monday."),
        ],
        "trabalho": [
            livre("Complete: «I start work ___ ___.» (hora)", "I start work at 8:30."),
            livre("Complete: «I have my team meeting ___ ___.» (dia)", "I have my team meeting on Tuesdays."),
            mc("Para marcar com alguém de outro fuso:", ["Can we meet on Monday at 10 your time?", "Can we meet in Monday in 10 your hour?", "Can we meet at Monday on 10?"], 0),
            fill("Em inglês: «O relatório vence às quintas, de manhã.»", ["The report is due on Thursdays, in the morning", "The report is due on Thursday, in the morning", "The report is due on Thursday mornings"]),
            falar("Descreva a sua segunda-feira com três horários.", "On Mondays, I start at 8. I have a meeting at 10. I go to the gym in the evening."),
        ],
        "missao": ("My Monday", "Missão de destaque do módulo. Grave 1 minuto contando como é a sua segunda-feira de trabalho, com horários."),
        "prof": ("A rotina para um gestor novo", "Escreva a sua rotina semanal de reuniões e entregas para enviar a um gestor novo."),
        "banco": [("your time / Toronto time", "no seu horário / no horário de Toronto", "on Monday at 10 your time"), ("due", "com prazo para, vence", "The report is due on Fridays."), ("in the afternoon", "à tarde", "on Fridays, in the afternoon"), ("early morning", "bem cedo, de manhãzinha", "early Saturday morning for me!")],
    },
    # ---------------------------------------------------------------- AULA 5
    {
        "n": 5, "entrega": "audio",
        "titulo": "Always, usually, never: frequência no lugar certo",
        "lead": "Dizer com que frequência você faz as coisas, com a palavra no lugar certo.",
        "objetivo": "Dizer com que frequência faz as coisas, com a palavra de frequência no lugar certo.",
        "atalho": ("Regra de bolso", "Always, usually, sometimes e never vão antes do verbo e depois do to be: I always go. I'm always online."),
        "armadilha": "«I go always to the office»: a ordem do português («vou sempre»).",
        "cena": [("Chloe", "Bruno, do you work from home?"), ("Bruno", "I go always to the office on Tuesdays and Thursdays. I usually work from home on Mondays."), ("Chloe", "Oh, you always go on Tuesdays. I never go to an office! I always work from home."), ("Bruno", "Never? Not even sometimes?"), ("Chloe", "Well, I sometimes work from a café. And I'm always online at midnight for your stand-up!")],
        "explicacao": [
            "A escada da frequência: <b>always</b>, sempre; <b>usually</b>, normalmente; <b>often</b>, com frequência; <b>sometimes</b>, às vezes; <b>rarely</b>, raramente; <b>never</b>, nunca.",
            "A dificuldade não é o significado, é o lugar. Em português, «vou sempre». Em inglês, a palavra vem antes do verbo: I always go. I never work on Sundays. A Chloe repetiu na ordem certa: you always go.",
            "A exceção é o to be: com ele, a frequência vem depois. I'm always online. She's never late. Regra de bolso: antes do verbo, depois do to be. Sometimes também pode abrir a frase: Sometimes I work from a café.",
        ],
        "historia": [
            mc("«I ___ to the office on Tuesdays.»", ["always go", "go always", "always am go"], 0),
            mc("Onde a Chloe trabalha?", ["Sempre de casa; às vezes num café", "Sempre no escritório", "Às terças no escritório"], 0),
            fill("«I'm ___ online at midnight.» (sempre)", "always", "Com to be, a frequência vem depois: I'm always."),
            order("Monte a frase:", "I never go to an office."),
            ouvir("Às segundas, o Bruno:", "I usually work from home on Mondays.", "bruno", ["normalmente trabalha de casa", "sempre vai ao escritório", "nunca trabalha"]),
            ouvir_fill("Ouça e complete: «Well, I ___ work from a café.»", "Well, I sometimes work from a café.", "chloe", "sometimes"),
            corr("Corrija: «I go always to the office on Tuesdays.»", ["I always go to the office on Tuesdays"]),
        ],
        "trabalho": [
            livre("Complete: «I usually ___ on Mondays.»", "I usually work from home on Mondays."),
            livre("Complete: «I'm never ___.»", "I'm never late for client meetings."),
            mc("Para dizer que você responde e-mails todo dia de manhã:", ["I always answer emails in the morning.", "I answer always emails in the morning.", "Always I answer emails in the morning."], 0),
            fill("Em inglês: «Eu raramente viajo a trabalho.»", ["I rarely travel for work", "I seldom travel for work"]),
            falar("Diga cinco frases sobre a sua semana, uma com cada palavra: always, usually, often, sometimes, never.", "I always check my email at 8. I usually have lunch at noon. I often call clients. I sometimes work late. I never work on Sundays."),
        ],
        "missao": ("A escada da semana", "Escreva a sua «escada da semana»: cinco hábitos de trabalho, de always a never, e grave em voz alta."),
        "prof": ("How do you usually work?", "Responda por escrito a «How do you usually work?» para um colega novo de outro país."),
        "banco": [("always · usually · sometimes · never", "sempre · normalmente · às vezes · nunca", "I always work from home."), ("work from home", "trabalhar de casa", "Do you work from home?"), ("I'm always online", "estou sempre online", "I'm always online at midnight."), ("not even", "nem mesmo", "Never? Not even sometimes?")],
    },
    # ---------------------------------------------------------------- AULA 6
    {
        "n": 6, "entrega": "audio_texto",
        "titulo": "My job: responsabilidades e tarefas",
        "lead": "Descrever as suas responsabilidades e para quem você se reporta.",
        "objetivo": "Descrever as próprias responsabilidades e para quem se reporta, como numa conversa com um gestor novo.",
        "atalho": ("Frase-moldura", "«I'm in charge of…», «I handle…» e «I report to…»: três frases que descrevem qualquer cargo."),
        "armadilha": "«In charge for»: com charge, a preposição é of. E «responsible of» volta como erro: é responsible for.",
        "cena_nar": "Primeira conversa individual entre o Bruno e a Sarah, a nova gestora.",
        "cena": [("Sarah", "So, Bruno, tell me about your job. What does a normal day look like?"), ("Bruno", "I'm in charge for the routes in the South. I check the deliveries every morning."), ("Sarah", "You're in charge of the South, great. What else?"), ("Bruno", "I handle problems with drivers, and I prepare a report every Friday."), ("Sarah", "And who do you report to?"), ("Bruno", "I report to Fernanda, our CEO. And now to you too!")],
        "explicacao": [
            "Numa conversa com um gestor novo, num processo seletivo ou numa apresentação para clientes, a pergunta é a mesma: o que exatamente você faz? Três frases-moldura resolvem a resposta.",
            "<b>I'm in charge of…</b>: estou à frente de. <b>I handle…</b>: cuido de, lido com. <b>I report to…</b>: me reporto a. Atenção à preposição: in charge <b>of</b>, responsible <b>for</b>. O Bruno disse «in charge for», e a Sarah devolveu «in charge of».",
            "No trabalho em inglês, a descrição das tarefas costuma ser concreta. Em vez de «I work with logistics», diga o que você faz: I check the deliveries every morning. I prepare a report every Friday.",
        ],
        "historia": [
            mc("«I'm in charge ___ the routes.»", ["of", "for", "in"], 0),
            mc("A quem o Bruno se reporta?", ["À Fernanda e, agora, à Sarah", "Só ao Dan", "À Chloe"], 0),
            fill("«I ___ problems with drivers.» (cuidar de)", "handle"),
            match("Ligue:", [["in charge of", "à frente de"], ["handle", "cuidar de"], ["report to", "reportar-se a"]]),
            ouvir("A Sarah quer saber:", "So, Bruno, tell me about your job. What does a normal day look like?", "sarah", ["Como é um dia normal", "Como é a aparência dele", "Se ele gosta do trabalho"]),
            ouvir_fill("Ouça e complete: «I prepare a ___ every Friday.»", "I handle problems with drivers, and I prepare a report every Friday.", "bruno", "report"),
            corr("Corrija: «I'm in charge for the routes.»", ["I'm in charge of the routes", "I am in charge of the routes"]),
        ],
        "trabalho": [
            livre("Complete: «I'm in charge of ___.»", "I'm in charge of the key accounts in the Northeast."),
            livre("Complete: «I report to ___.»", "I report to the CFO."),
            mc("Para descrever o seu trabalho de forma concreta:", ["I review the contracts and I negotiate with suppliers.", "I work with things of contracts.", "I am in the contracts area doing things."], 0),
            livre("«Eu trabalho com finanças.» → torne concreto.", "I prepare the monthly budget and I check the payments."),
            falar("Responda: «What does a normal day look like?» em quatro frases.", "I check my email at 8. I'm in charge of… I handle… I report to…"),
        ],
        "missao": ("Tell me about your job", "Grave 1 minuto respondendo «Tell me about your job» como numa conversa com um gestor novo."),
        "prof": ("A descrição do cargo", "Escreva a descrição do seu cargo em quatro linhas, como no perfil profissional ou num currículo em inglês."),
        "banco": [("What does a normal day look like?", "Como é um dia normal?", "Tell me about your job. What does a normal day look like?"), ("I handle…", "Cuido de… / Lido com…", "I handle problems with drivers."), ("I report to…", "Me reporto a…", "I report to Fernanda, our CEO."), ("What else?", "O que mais?", "You're in charge of the South, great. What else?")],
    },
    # ---------------------------------------------------------------- AULA 7
    {
        "n": 7, "entrega": "audio",
        "titulo": "I like, I love, I don't mind + -ing",
        "lead": "Falar do que você gosta e não gosta de fazer, com o verbo em -ing.",
        "objetivo": "Falar do que gosta e não gosta de fazer, com o verbo em -ing depois de like, love, enjoy e don't mind.",
        "atalho": ("Regra de bolso", "Like, love, enjoy, don't mind e hate pedem o verbo com -ing: I enjoy cooking."),
        "armadilha": "«I like very much running»: very much não fica entre o verbo e o objeto. Diga «I really like running».",
        "cena_nar": "Fim da call de sexta. Ninguém tem pressa.",
        "cena": [("Dan", "So, what do you guys do in your free time? Bruno?"), ("Bruno", "I like very much running. I run in the park on Sundays."), ("Dan", "Oh, you really like running? Me too! I love running by the lake."), ("Chloe", "I don't mind running, but I love surfing."), ("Sarah", "I enjoy cooking. And I hate waiting for meetings to start!"), ("Dan", "Ha! Sorry, Sarah.")],
        "explicacao": [
            "Conversa sobre tempo livre parece fora do trabalho, mas é ela que cria vínculo numa equipe global. A regra de bolso: depois de <b>like, love, enjoy, don't mind</b> e <b>hate</b>, o verbo vem com -ing. I enjoy cooking. I hate waiting.",
            "O erro do Bruno é a ordem: «I like very much running». Nada fica entre o verbo e o que você gosta. Diga <b>I really like running</b>, ou I like running very much, no fim.",
            "<b>Don't mind</b> quer dizer «não me importo»: I don't mind working late on Fridays. E «What do you do in your free time?» é a pergunta para abrir esse tipo de conversa.",
        ],
        "historia": [
            mc("«I enjoy ___.»", ["cooking", "cook", "to cooking"], 0, "Enjoy + -ing."),
            mc("Do que a Chloe gosta muito?", ["Surfar", "Correr", "Cozinhar"], 0),
            fill("«I hate ___ for meetings to start!» (wait)", "waiting"),
            match("Ligue:", [["love", "adorar"], ["don't mind", "não se importar"], ["hate", "detestar"]]),
            ouvir("Onde o Dan corre?", "Oh, you really like running? Me too! I love running by the lake.", "dan", ["Perto do lago", "No parque", "Na academia"]),
            ouvir_fill("Ouça e complete: «I don't ___ running, but I love surfing.»", "I don't mind running, but I love surfing.", "chloe", "mind"),
            corr("Corrija: «I like very much running.»", ["I really like running", "I like running very much", "I like running a lot"]),
        ],
        "trabalho": [
            livre("Complete: «In my free time, I enjoy ___.»", "In my free time, I enjoy reading and cycling."),
            livre("Complete: «I don't mind ___, but I hate ___.»", "I don't mind traveling, but I hate waiting at airports."),
            mc("No fim de uma call, para puxar conversa:", ["What do you do in your free time?", "What is your free time?", "Do you have free time to do?"], 0),
            fill("Em inglês: «Eu adoro viajar a trabalho.»", ["I love traveling for work", "I love travelling for work"]),
            falar("Diga três coisas que você ama, uma que não se importa de fazer e uma que detesta.", "I love cooking. I don't mind driving. I hate long meetings."),
        ],
        "missao": ("Free time", "Grave 30 segundos respondendo «What do you do in your free time?» e devolva a pergunta."),
        "prof": ("Interesses no perfil", "Escreva a linha de interesses do seu perfil profissional em inglês, com -ing."),
        "banco": [("What do you do in your free time?", "O que você faz no tempo livre?", "So, what do you guys do in your free time?"), ("I enjoy…", "Gosto de… (com prazer)", "I enjoy cooking."), ("I don't mind…", "Não me importo de…", "I don't mind running."), ("I really like…", "Gosto muito de…", "You really like running?")],
    },
    # ---------------------------------------------------------------- AULA 8
    {
        "n": 8, "entrega": "texto",
        "titulo": "Have: ter, almoçar, fazer reunião",
        "lead": "Descrever o seu dia com have: refeições, reuniões, ligações e pausas.",
        "objetivo": "Usar have para descrever o dia: refeições, reuniões, ligações e pausas.",
        "atalho": ("Coringa", "Have serve para comer, reunir, ligar e parar: have lunch, have a meeting, have a call, have a break."),
        "armadilha": "«I make a meeting»: em inglês, reunião se tem. Make é criar algo; reunião, café e ligação são have.",
        "cena": [("Sarah", "Bruno, when are you free on Wednesday?"), ("Bruno", "I have breakfast at 7, and I have a call with the drivers at 8."), ("Bruno", "At 11, I make a meeting with the logistics team."), ("Sarah", "Oh, you have a meeting with them at 11? Then let's talk after lunch."), ("Bruno", "Sure. I have lunch at 12:30, so 2 o'clock is good."), ("Sarah", "Great. And have a break before, it's a long day!")],
        "explicacao": [
            "Have quer dizer ter, mas no dia a dia faz muito mais: <b>have breakfast</b>, <b>have lunch</b>, <b>have a meeting</b>, <b>have a call</b>, <b>have a break</b>. É uma palavra-coringa: com ela, você descreve o seu dia inteiro.",
            "O erro do Bruno é traduzir o «fazer»: «fazer reunião» vira «make a meeting». Em inglês, reunião se tem: I have a meeting at 11. Make fica para criar algo: make a decision, make a plan.",
            "Com he, she e it, have vira <b>has</b>: Sarah has a meeting at 10. Para perguntar, entra o motor: Do you have a meeting today? Does she have time?",
        ],
        "historia": [
            mc("«I ___ lunch at 12:30.»", ["have", "make", "do"], 0),
            mc("A que horas o Bruno fala com os motoristas?", ["8h", "7h", "11h"], 0),
            fill("«At 11, I ___ a meeting with the logistics team.»", "have"),
            match("Ligue:", [["have breakfast", "tomar café da manhã"], ["have a call", "ter uma ligação"], ["have a break", "fazer uma pausa"]]),
            ouvir("Quando eles vão conversar?", "Oh, you have a meeting with them at 11? Then let's talk after lunch.", "sarah", ["Depois do almoço", "Às 11h", "Antes do café"]),
            ouvir_fill("Ouça e complete: «And have a ___ before, it's a long day!»", "Great. And have a break before, it's a long day!", "sarah", "break"),
            corr("Corrija: «At 11, I make a meeting with the logistics team.»", ["At 11, I have a meeting with the logistics team"]),
        ],
        "trabalho": [
            livre("Complete: «On Wednesdays, I have ___ at ___.»", "On Wednesdays, I have a meeting with my director at 9."),
            mc("«My manager ___ a call at 3.»", ["has", "have", "is have"], 0, "He, she → has."),
            mc("Para dizer que você está ocupado agora:", ["Sorry, I have a meeting now.", "Sorry, I make a meeting now.", "Sorry, I do a meeting now."], 0),
            fill("Em inglês: «Eu almoço com clientes às quintas.»", ["I have lunch with clients on Thursdays", "I have lunch with clients on Thursday"]),
            falar("Conte a sua quarta-feira com have, do café ao fim do dia.", "I have breakfast at 7. I have a meeting at 9. I have lunch at 12. I have a call at 3."),
        ],
        "missao": ("A agenda de amanhã", "Escreva a sua agenda de amanhã em inglês, com have, e leia em voz alta."),
        "prof": ("When are you free?", "Responda em inglês à pergunta «When are you free this week?» com três horários."),
        "banco": [("have a meeting / a call", "ter reunião / ligação", "I have a call with the drivers at 8."), ("have lunch", "almoçar", "I have lunch at 12:30."), ("have a break", "fazer uma pausa", "Have a break before, it's a long day!"), ("When are you free?", "Quando você está livre?", "When are you free on Wednesday?")],
    },
    # ---------------------------------------------------------------- AULA 9
    {
        "n": 9, "entrega": "audio_texto",
        "titulo": "My manager's team: possessivos e 's",
        "lead": "Falar de relações de trabalho e família com my, your, his, her, our, their e o 's.",
        "objetivo": "Falar de relações de trabalho e família com my, your, his, her, our, their e o 's.",
        "atalho": ("Regra de bolso", "'s quer dizer «de» e inverte a ordem: Sarah's team = o time da Sarah."),
        "armadilha": "«His» e «her» trocados: em inglês, o possessivo concorda com o dono, não com a coisa. Andrea and her team, nunca «his team».",
        "cena_nar": "O Bruno desenha o novo organograma para a Fernanda, em inglês, numa call com a Sarah.",
        "cena": [("Bruno", "OK. This is Sarah's team in Toronto. Dan is in charge of the app, and his team is in Chicago."), ("Bruno", "Andrea and his team are in Monterrey."), ("Sarah", "Andrea and her team, yes. Six people."), ("Sarah", "And your team, Bruno? Who is in it?"), ("Bruno", "My team is four analysts. Our office is in Curitiba. Their families are there too."), ("Sarah", "And your family? Do you have kids?"), ("Bruno", "Yes, one daughter. My wife's name is Júlia, and our daughter is Alice. She's six.")],
        "explicacao": [
            "Para dizer de quem é alguma coisa, o inglês tem um atalho: o apóstrofo com s. <b>Sarah's team</b>, o time da Sarah. My wife's name, o nome da minha esposa. Primeiro o dono, depois a coisa.",
            "Os possessivos: my, your, his, her, its, our, their. A armadilha: em inglês, <b>his</b> e <b>her</b> concordam com o dono. Andrea and her team, porque a Andrea é mulher. Dan and his team, porque o Dan é homem. Trocar os dois muda o sentido.",
            "Isso importa muito em reuniões, quando você fala de pessoas que não estão presentes. «Her manager» e «his manager» são pessoas diferentes.",
        ],
        "historia": [
            mc("«This is ___ team in Toronto.»", ["Sarah's", "Sarah", "the Sarah"], 0),
            mc("«Dan is in charge of the app, and ___ team is in Chicago.»", ["his", "her", "their"], 0, "O dono é o Dan: his."),
            fill("«Andrea and ___ team are in Monterrey.»", "her", "A dona é a Andrea: her."),
            match("Ligue:", [["my", "meu"], ["our", "nosso"], ["their", "deles"]]),
            ouvir("Quem é a Júlia?", "My wife's name is Júlia, and our daughter is Alice.", "bruno", ["A esposa do Bruno", "A filha do Bruno", "A gestora do Bruno"]),
            ouvir_fill("Ouça e complete: «Our ___ is in Curitiba.»", "My team is four analysts. Our office is in Curitiba.", "bruno", "office"),
            corr("Corrija: «Andrea and his team are in Monterrey.»", ["Andrea and her team are in Monterrey"]),
        ],
        "trabalho": [
            fill("Em inglês: «O cliente da minha chefe.»", ["My manager's client", "My boss's client", "My boss' client"]),
            livre("Complete: «My manager's name is ___. Her/His team is ___.»", "My manager's name is Paula. Her team is in São Paulo."),
            mc("Para falar de uma colega e do time dela:", ["Carla and her team handle the contracts.", "Carla and his team handle the contracts.", "Carla and the team of her handle the contracts."], 0),
            livre("Complete: «Our office is in ___. Our clients are ___.»", "Our office is in Porto Alegre. Our clients are in Latin America."),
            falar("Descreva o organograma da sua área em quatro frases.", "This is my director's team. Ana and her team handle sales. Pedro and his team…"),
        ],
        "missao": ("O organograma", "Grave o organograma da sua área em 1 minuto, com nomes, cargos e possessivos."),
        "prof": ("O organograma para um parceiro", "Escreva o organograma em inglês para apresentar a um parceiro ou cliente estrangeiro."),
        "banco": [("Sarah's team", "o time da Sarah", "This is Sarah's team in Toronto."), ("his / her", "dele / dela", "Andrea and her team"), ("our · their", "nosso · deles", "Our office is in Curitiba."), ("Do you have kids?", "Você tem filhos?", "And your family? Do you have kids?")],
    },
    # ---------------------------------------------------------------- AULA 10
    {
        "n": 10, "entrega": "audio",
        "titulo": "And you? Devolver a pergunta e manter a conversa",
        "lead": "Responder com detalhe e devolver a pergunta para a conversa andar.",
        "objetivo": "Sustentar uma conversa curta sobre rotina, trabalho e gostos, respondendo com detalhe e devolvendo a pergunta.",
        "atalho": ("Salva-vidas", "«What about you?» devolve a vez e dá tempo para pensar."),
        "armadilha": "«I travel very»: very não fica sozinho no fim. Diga «I travel a lot». E responder só «yes» ou «no», deixando a conversa morrer.",
        "cena_nar": "Primeira conversa individual do Bruno com a Andrea, sem pauta.",
        "cena": [("Andrea", "Bruno, do you travel a lot for work?"), ("Bruno", "Yes. I travel very."), ("Andrea", "Oh, you travel a lot! Where do you go?"), ("Bruno", "I usually go to farms in Paraná and Mato Grosso. What about you?"), ("Andrea", "I travel a lot too, mostly to Texas. Do you like it?"), ("Bruno", "Yes, I do. I really like visiting the farms. But I don't like airports! And you?"), ("Andrea", "Same here! I hate waiting at airports.")],
        "explicacao": [
            "Conversar não é responder perguntas: é trocar. A regra de ouro tem três partes: <b>responda, acrescente um detalhe e devolva</b>. Do you travel a lot? Yes, I do. I usually go to farms in Paraná. What about you?",
            "O atalho é <b>What about you?</b>, ou só And you? Ele devolve a vez e, de quebra, dá alguns segundos para você pensar na próxima frase.",
            "O erro do Bruno é a mistura de very com muito. Very só vem antes de outra palavra: very busy, very good. Para «muito» no fim da frase, use <b>a lot</b>: I travel a lot. I like it a lot.",
        ],
        "historia": [
            mc("«I travel ___.» (muito)", ["a lot", "very", "very much a lot"], 0),
            mc("Para onde a Andrea viaja?", ["Principalmente para o Texas", "Para Mato Grosso", "Para Toronto"], 0),
            fill("«I usually go to farms in Paraná. What ___ you?»", "about"),
            match("Ligue:", [["Yes, I do", "Sim"], ["No, I don't", "Não"], ["Same here", "Eu também"]]),
            ouvir("Do que o Bruno não gosta?", "Yes, I do. I really like visiting the farms. But I don't like airports! And you?", "bruno", ["De aeroportos", "De fazendas", "De viajar"]),
            ouvir_fill("Ouça e complete: «Same here! I ___ waiting at airports.»", "Same here! I hate waiting at airports.", "andrea", "hate"),
            corr("Corrija: «Yes. I travel very.»", ["Yes. I travel a lot", "Yes, I travel a lot", "Yes, I do. I travel a lot"]),
        ],
        "trabalho": [
            mc("Um colega pergunta: «Do you like your job?» A resposta que mantém a conversa:", ["Yes, I do. I really like working with clients. What about you?", "Yes.", "Yes, very."], 0),
            fill("Em inglês: «Eu trabalho muito.»", ["I work a lot"]),
            livre("Responda com detalhe e devolva: «Do you work from home?»", "Sometimes. I work from home on Fridays. And you?"),
            livre("Escreva três perguntas para fazer a alguém que você acabou de conhecer no trabalho.", "Where are you based? What do you do? Do you travel a lot?"),
            falar("Responda a três perguntas em três partes: resposta, detalhe, pergunta de volta.", "Yes, I do. I travel to Chile twice a year. What about you?"),
        ],
        "missao": ("Uma conversa com você mesmo", "Grave uma conversa de 1 minuto com você mesmo: faça uma pergunta, responda em três partes e devolva."),
        "prof": ("A regra das três partes", "Use a regra das três partes numa conversa real em inglês nesta semana, por mensagem ou em vídeo."),
        "banco": [("What about you?", "E você?", "I usually go to farms. What about you?"), ("a lot", "muito (no fim da frase)", "I travel a lot."), ("Same here!", "Eu também!", "Same here! I hate waiting at airports."), ("mostly", "principalmente", "mostly to Texas")],
    },
]


def pronuncia():
    secoes = [{"titulo": "Ouça e escolha", "sub": "Três finais, três sons: /s/, /z/ e /ɪz/.", "itens": [
        mc("Ouça. Qual frase tem o -s?", ["a segunda", "a primeira"], 0, "The system updates: o -s mostra que é o sistema que atualiza.", audio="The system update. ... The system updates.", voz="sarah", embaralhar=False),
        mc("Ouça. Qual palavra é plural?", ["a segunda", "a primeira"], 0, "Clients: plural, com o -s.", audio="client. ... clients.", voz="sarah", embaralhar=False),
        mc("Ouça. Qual frase está certa?", ["a segunda", "a primeira"], 0, "He manages: com o -s da terceira pessoa.", audio="He manage the team. ... He manages the team.", voz="sarah", embaralhar=False),
        mc("O -s de «works» soa:", ["/s/", "/z/", "/ɪz/"], 0, "Depois de som surdo (k), soa /s/."),
        mc("O -s de «plans» soa:", ["/z/", "/s/", "/ɪz/"], 0, "Depois de som sonoro (n), soa /z/."),
        mc("Ouça. Quantas sílabas tem «manages»?", ["três", "duas", "uma"], 0, "Man-a-ges: o -es depois do som de g vira sílaba.", audio="manages", voz="sarah", embaralhar=False),
        multi("Marque os verbos em que o -s vira uma sílaba a mais:", ["fixes", "finishes", "manages", "checks"], [0, 1, 2], "Depois de s, x, ch, sh e do som de g suave, o -s vira /ɪz/. Checks tem só /s/."),
        mc("Ouça. Qual frase você ouviu?", ["Rafael fixes the problems.", "Rafael fixy the problems."], 0, "Fixes, sem «i» no fim.", audio="Rafael fixes the problems.", voz="sarah", embaralhar=False),
    ]}]
    url, total = pagina_exercicios("m2/pronuncia-exercicios.html", "Módulo 2 · Pronúncia em Foco", "O -s final e seus três sons",
        "Oito exercícios de escuta. Depois, faça a produção do vídeo: works · checks · plans · calls · manages · fixes · finishes, e as frases «Marina plans the routes.», «Caio manages the data.», «Rafael fixes the problems.».", secoes, R)
    return {"titulo": "Pronúncia em Foco · O -s final", "itens": [
        video("Vídeo · O -s final e seus três sons"),
        {"tipo": "html", "titulo": f"Exercícios de escuta ({total})", "url": url, "exercicios": total},
        missao("Missão · Regrave a apresentação do seu time", "Regrave a apresentação do seu time, da Missão da Aula 2, conferindo cada -s. O monitor comenta em áudio.", None, "audio"),
    ]}


def ouvido():
    lenta = "Do you work on Saturdays? What do you do? Does he travel? Where do you live?"
    escutas = "".join(f'<span class="banco"><button type="button" data-src="{M.audio(lenta, v)}">{r} <i>▶</i></button></span> ' for r, v in [
        ("1 · Lenta", "sarah"), ("2 · Natural", "dan"), ("3 · Outra voz", "andrea")])
    secoes = [{"titulo": "Achar o motor", "sub": "Ouça e escolha o motor que você ouviu.", "itens": [
        mc("Ouça. O motor é:", ["do", "does"], 0, "Do you…?", audio="Do you work from home?", voz="dan", embaralhar=False),
        mc("Ouça. O motor é:", ["does", "do"], 0, "Does she…? O som é «dâz».", audio="Does she travel a lot?", voz="dan", embaralhar=False),
        mc("Ouça. O motor é:", ["do", "does"], 0, "Where do you live?", audio="Where do you live?", voz="dan", embaralhar=False),
    ]}, {"titulo": "Ditado de lacuna", "sub": "Escreva o motor que falta.", "itens": [
        fill("«___ you work on Saturdays?»", "Do", audio="Do you work on Saturdays?", voz="dan"),
        fill("«What ___ you do?»", "do", audio="What do you do?", voz="dan"),
        fill("«___ he travel?»", "Does", audio="Does he travel?", voz="dan"),
    ]}, {"titulo": "Contar, entender e transcrever", "sub": "O som curto antes de «you» é o motor.", "itens": [
        mc("Quantas palavras há em «What do you do?», dito rápido?", ["4", "3", "2"], 0, "What · do · you · do: na fala rápida, soa quase «whaddaya do».", audio="What do you do?", voz="dan", embaralhar=False),
        mc("Quantas palavras há em «Do you live here?»", ["4", "3", "2"], 0, "Do · you · live · here: o «do you» vira «d'you».", audio="Do you live here?", voz="dan", embaralhar=False),
        mc("«D'you have a sec?» quer dizer:", ["Você tem um minutinho?", "Você tem um segundo emprego?", "Você tem segredo?"], 0, "Sec = second: um minutinho.", audio="Do you have a sec?", voz="dan"),
        fill("Ouça o Dan e escreva a pergunta.", ["What do you guys do in your free time?", "What do you guys do in your free time"], audio="So, what do you guys do in your free time?", voz="dan"),
    ]}]
    url, total = pagina_exercicios("m2/ouvido-treinado.html", "Módulo 2 · Ouvido Treinado", "As formas fracas do motor do",
        "Antes dos exercícios, ouça as três escutas das perguntas do stand-up: " + escutas
        + "<br><small>Na fala, «do you» vira «d'you» e «what do you» vira «whaddaya». Se você ouvir um som curto antes de «you», é o motor.</small>", secoes, R)
    return {"titulo": "Ouvido Treinado · As formas fracas do do", "itens": [
        video("Vídeo · As formas fracas do motor do"),
        {"tipo": "html", "titulo": f"Exercícios de escuta ({total})", "url": url, "exercicios": total},
        missao("Missão · Perguntas de verdade", "Ouça 2 minutos de um podcast de entrevistas e anote três perguntas com do ou does. Marque como feito.", None, "feito"),
    ]}


def aprender():
    url = pagina_livre("m2/aprender-a-aprender.html", "Módulo 2 · Aprender a Aprender", "Revisar sem começar do zero",
        "O falso iniciante costuma recomeçar do capítulo 1 a cada tentativa. Há um caminho mais eficiente.",
        '<div class="grid2"><div class="card"><p class="k">Testar em vez de reler</p><h3>Tente lembrar antes de olhar</h3><p style="margin:0">Tentar lembrar antes de olhar fixa mais do que reler a ficha (Roediger e Karpicke, 2006).</p></div>'
        + '<div class="card"><p class="k">Espaçar</p><h3>1 dia, 3 dias, 1 semana</h3><p style="margin:0">Revisar no dia seguinte, depois de três dias e depois de uma semana rende mais do que revisar tudo de uma vez (Cepeda e colegas, 2006).</p></div></div>'
        + '<div class="card dark"><p class="k">Na plataforma</p><p style="margin:0">O Banco Chave funciona como cartões: frente em português, verso em inglês. Tente dizer a expressão antes de tocar no áudio.</p></div>'
        + '<div class="missao"><p class="k">Missão · marque como feito</p><h3>Revise o Módulo 1 do jeito certo</h3><p style="margin:0">Revise as entradas do Banco Chave do Módulo 1 tentando lembrar antes de olhar, e marque as que errou.</p></div>'
        + '<p class="nota">Roediger, H. L. e Karpicke, J. D. (2006). Test-enhanced learning. Psychological Science, 17(3). Cepeda, N. J. e colegas (2006). Distributed practice in verbal recall tasks. Psychological Bulletin, 132(3).</p>', R)
    return {"titulo": "Aprender a Aprender · Revisar sem recomeçar", "itens": [
        video("Vídeo · Revisar sem começar do zero"),
        {"tipo": "html", "titulo": "Revisar sem começar do zero, na prática", "url": url},
        missao("Missão · Revise o Módulo 1", "Revise as entradas do Banco Chave do Módulo 1 tentando lembrar antes de olhar, e marque as que errou. Marque como feito.", None, "feito"),
    ]}


def imersao():
    url = pagina_livre("m2/imersao.html", "Módulo 2 · Imersão Cultural", "Estados Unidos",
        "Como se trabalha numa equipe americana, como a do Dan, em Chicago.",
        '<div class="grid2"><div class="card"><p class="k">No dia a dia</p><ul class="lista"><li>Primeiro nome com todo mundo, inclusive a diretoria.</li><li>Reuniões que começam na hora e terminam com próximos passos.</li><li>Small talk curto antes da pauta.</li></ul></div>'
        + '<div class="card"><p class="k">Entusiasmo nas palavras</p><p style="margin:0">«Great», «awesome» e «amazing» aparecem muito, e nem sempre querem dizer aprovação total. A pesquisadora Erin Meyer descreve o hábito americano de embrulhar uma crítica entre elogios.</p></div></div>'
        + tabela(["Expressão", "Quer dizer", "Exemplo"], [["Let's touch base", "vamos conversar rapidamente", "Let's touch base on Friday."], ["What's the next step?", "qual é o próximo passo?", "Great meeting. What's the next step?"], ["Sounds good", "combinado, parece bom", "Thursday at 10? Sounds good."]])
        + '<h2>Para a sua FIA</h2><div class="card"><ul class="lista"><li><b>Podcast:</b> «How I Built This», da NPR, com histórias de fundadores.</li><li><b>Série:</b> um episódio de uma série de escritório americana, para ouvir a rotina de trabalho.</li></ul></div>'
        + '<p class="nota">Generalizações culturais são pontos de partida, não regras: cada pessoa e cada empresa são diferentes. Meyer, E. (2014). The Culture Map. PublicAffairs. A oferta de vídeos e podcasts muda.</p>', R)
    return {"titulo": "Imersão Cultural · Estados Unidos", "itens": [{"tipo": "html", "titulo": "Estados Unidos: o trabalho numa equipe americana", "url": url}]}


def revisao():
    secoes = [{"titulo": "Caça aos erros", "sub": "O resumo da semana que o Bruno quase mandou para a Sarah: «Hi Sarah, my weekly update. I am work on the new routes. Caio manage the data and Andrea and his team help us. I go always to the office on Tuesdays. I make a meeting with the drivers in Monday at 8. Does Rafael checks the trucks on Saturdays? Yes. I like very much this project!» Corrija cada trecho.", "itens": [
        corr("«I am work on the new routes.»", ["I work on the new routes", "I'm working on the new routes", "I am working on the new routes"], "«I'm working» (agora) aparece aqui só como reconhecimento; ele é ensinado no Módulo 4."),
        corr("«Caio manage the data»", ["Caio manages the data"]),
        corr("«Andrea and his team help us»", ["Andrea and her team help us"]),
        corr("«I go always to the office»", ["I always go to the office"]),
        corr("«I make a meeting with the drivers»", ["I have a meeting with the drivers"]),
        corr("«in Monday at 8»", ["on Monday at 8"]),
        corr("«Does Rafael checks the trucks?»", ["Does Rafael check the trucks?"]),
        corr("«I like very much this project!»", ["I really like this project!", "I like this project very much!", "I really like this project", "I like this project a lot!"]),
    ]}, {"titulo": "Quiz relâmpago", "sub": "Uma pergunta por aula, com os atalhos do módulo.", "itens": [
        mc("Aula 1 · «priorizar» em inglês:", ["prioritize", "priorizate", "priority"], 0),
        mc("Aula 2 · «The system ___ every hour.»", ["updates", "update", "is update"], 0),
        mc("Aula 3 · «___ she work from home?»", ["Does", "Do", "Is"], 0),
        mc("Aula 4 · «The meeting is ___ Tuesday ___ 9.»", ["on · at", "in · on", "at · in"], 0),
        mc("Aula 5 · Qual está certa?", ["I'm always online.", "I always am online.", "I'm online always every day."], 0),
        mc("Aula 6 · «I'm in charge ___ the budget.»", ["of", "for", "in"], 0),
        mc("Aula 7 · «I don't mind ___ late.»", ["working", "work", "to working"], 0),
        mc("Aula 8 · «I ___ a meeting at 11.»", ["have", "make", "do"], 0),
        mc("Aula 9 · «Dan and ___ team are in Chicago.»", ["his", "her", "its"], 0),
        mc("Aula 10 · Para devolver a pergunta:", ["What about you?", "And what?", "You also?"], 0),
    ]}]
    url, total = pagina_exercicios("m2/revisao-quiz.html", "Módulo 2 · Revisão Inteligente", "Caça aos erros e quiz do Módulo 2",
        "Oito correções e dez perguntas rápidas. Depois, marque o semáforo na página seguinte.", secoes, R)
    sem = pagina_livre("m2/revisao-semaforo.html", "Módulo 2 · Revisão Inteligente", "O semáforo do Módulo 2",
        "Verde: consigo sem pensar. Amarelo: consigo com esforço. Vermelho: ainda não. Cada amarelo ou vermelho mostra qual aula rever.",
        semaforo([("Dizer o que faço toda semana no presente", "Aula 1"), ("Falar do trabalho de outras pessoas com o -s", "Aula 2"), ("Perguntar e negar com do e does", "Aula 3"), ("Dizer horários e dias com at, on e in", "Aula 4"), ("Dizer com que frequência faço as coisas", "Aula 5"), ("Descrever as minhas responsabilidades", "Aula 6"), ("Dizer do que gosto e não gosto de fazer", "Aula 7"), ("Descrever o meu dia com have", "Aula 8"), ("Falar do meu time e da minha família com possessivos", "Aula 9"), ("Responder com detalhe e devolver a pergunta", "Aula 10")])
        + '<p class="nota">Nada aqui é salvo: é um retrato honesto para você decidir o que rever antes do Checkpoint.</p>', R)
    return {"titulo": "Revisão Inteligente", "itens": [
        video("Vídeo · O Bruno explica a rotina do time para a Chloe"),
        {"tipo": "html", "titulo": f"Caça aos erros e quiz ({total})", "url": url, "exercicios": total},
        {"tipo": "html", "titulo": "Semáforo: o que rever", "url": sem},
    ]}


PERGUNTAS = [
    ("What do you do every week?", "Every week, I…"),
    ("Who is on your team, and what do they do?", "My team is… … manages… … handles…"),
    ("What does a normal Monday look like?", "On Mondays, I start at… I have a meeting at…"),
    ("Do you work from home?", "Yes, I do. / Sometimes. I work from home on…"),
    ("How often do you travel for work?", "I usually / sometimes / never travel…"),
    ("Who do you report to?", "I report to…"),
    ("What do you do in your free time?", "I enjoy… I really like…"),
    ("Do you have any questions for me?", "Yes! What about you? Do you…?"),
]


def checkpoint():
    linhas = [[str(i + 1), q, m] for i, (q, m) in enumerate(PERGUNTAS)]
    url = pagina_livre("m2/checkpoint.html", "Módulo 2 · Checkpoint", "Conversa simulada com a Sarah",
        "A tarefa que fecha o módulo e libera o Módulo 3. A Sarah faz oito perguntas em áudio, uma de cada vez, no item seguinte, «Entregar o Checkpoint». Responda cada uma em até 20 segundos.",
        tabela(["N.º", "Pergunta da Sarah", "Moldura (versão guiada)"], linhas)
        + '<div class="grid2"><div class="card"><p class="k">Versões</p><ul class="lista"><li><b>Guiada:</b> com a moldura de cada resposta (tabela acima)</li><li><b>Padrão:</b> sem moldura</li><li><b>Ampliada:</b> cada resposta em três partes: resposta, detalhe e pergunta de volta</li></ul></div>'
        + '<div class="card dark"><p class="k">Autoavaliação</p><p style="margin:0">«Eu consigo falar da minha rotina e da minha função respondendo oito perguntas sem ler.» Escolha uma: <b>consigo com ajuda · sozinho · e já usei no trabalho · ainda não</b>, e escreva junto com a entrega. O monitor ouve por amostragem e sempre que você marca «ainda não». A pergunta 8 treina você a fazer perguntas também.</p></div></div>'
        + '<div class="card"><p class="k">Antes de enviar</p>' + checklist(["Usei o -s com he, she e it", "Perguntei e neguei com do e does, sem -s no verbo", "Usei at, on e in nos horários", "Coloquei always, usually e never antes do verbo", "Usei have para reuniões e refeições"]) + "</div>", R)
    m = missao("Entregar o Checkpoint do Módulo 2",
        "Faça a conversa com a Sarah: ela pergunta, você responde cada pergunta em até 20 segundos, sem ler. Escolha a versão guiada, padrão ou ampliada.\n\nNo texto, escreva a sua autoavaliação: consigo com ajuda · sozinho · e já usei no trabalho · ainda não.", None, "audio_texto",
        conversa={"situacoes": [{"titulo": "Conversa individual com a Sarah", "falas": [{"texto": q, "audio": M.audio(q, "sarah")} for q, _ in PERGUNTAS]}]})
    m["conclui_modulo"] = True
    return {"titulo": "Checkpoint · Conversa simulada", "itens": [{"tipo": "html", "titulo": "Checkpoint: conversa simulada com a Sarah", "url": url}, m]}


def gerar():
    fases = [{"titulo": "Boas-vindas", "itens": [video("Vídeo 0 · Boas-vindas ao Módulo 2")]}]
    for a in AULAS:
        fases.append(montar_aula(2, a, R, SUB))
        if a["n"] == 2:
            fases.append(pronuncia())
        if a["n"] == 3:
            fases.append(ouvido())
        if a["n"] == 6:
            fases.append(aprender())
    fases += [imersao(), revisao(), checkpoint()]
    return {
        "titulo": "Módulo 2 · My routine, my work",
        "descricao": "A rotina nova do Bruno: o stand-up, a conversa individual com a Sarah, o organograma e a conversa com a Andrea. Present simple, o motor do, horários, frequência, gostos e possessivos. Termina com a conversa simulada com a Sarah.",
        "capa": "/capas-prontas/status.jpg",
        "fases": fases,
    }
