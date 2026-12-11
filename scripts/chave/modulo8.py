"""Espanhol Chave · Módulo 8 · Opinar e aconselhar (roteiro de 07/12/2026).
Fecha a Ampliação: Desafio da Ampliação e vídeo de Fechamento."""
from base import checklist, corr, fill, match, mc, missao, montar_aula, multi, order, semaforo, video
from gerar import audio, pagina_exercicios, pagina_livre, tabela
from modulo8_a import AULAS_A
from modulo8_b import AULAS_B

R = "Espanhol Chave · Módulo 8"

AULA_10 = {
    "n": 10,
    "titulo": "Debater um tema do dia a dia: a assembleia",
    "lead": "A intervenção em cinco partes (posição, argumentos, dado, concessão, proposta) e as frases para gerir os turnos.",
    "historia": [
        fill("Yo, si me ___. (pedir a palavra)", ["permiten"]),
        mc("Estoy a ___ de que vengan los perros.", ["favor", "favor que", "a favor"], 0, "Estar a favor DE (que)."),
        fill("___ que te interrumpa, Diego, pero yo soy alérgica.", ["Perdona", "perdona"]),
        fill("___ terminar, por favor. (deixe-me)", ["Déjame", "déjame"]),
        fill("Propongo que ___ (ser) solo los viernes y en la terraza.", ["sea"]),
        fill("___ al tema: ¿alguien más?", ["Volviendo", "volviendo"]),
        mc("Ouça o Diego. Qual é a proposta dele?", ["só às sextas e só no terraço", "todos os dias, em todo o prédio", "proibir os cachorros"], 0,
           "«Por eso propongo que sea solo los viernes y en la terraza.»", audio="Déjame terminar, por favor. Es verdad que hay personas alérgicas; por eso propongo que sea solo los viernes y en la terraza.", voz="mx2"),
    ],
    "trabalho": [
        fill("«Posso acrescentar algo?» → ¿Puedo ___ algo?", ["añadir"]),
        mc("«É verdade que custa mais, mas economiza tempo»:", ["Es verdad que cuesta más, pero ahorra tiempo.", "Es verdad que cueste más, sino ahorra tiempo.", "Es verdad que cuesta más, sino ahorra tiempo."], 0),
        mc("«Em resumo, proponho que testemos por um mês»:", ["En resumen, propongo que lo probemos durante un mes.", "En resumen, propongo que lo probamos durante un mes.", "En resumo, propongo probar un mes."], 0),
        match("Ligue a situação à frase:", [["pedir a palavra", "Si me permiten…"], ["interromper com educação", "Perdona que te interrumpa…"], ["manter o turno", "Ya termino."], ["voltar ao tema", "Como decía…"]]),
        mc("«Mascota» é:", ["animal de estimação", "mascote de time", "máscara"], 0),
    ],
    "missao": ("A minha intervenção na assembleia", "Você é membro do Casa Común. Grave a sua intervenção na assembleia sobre os cachorros, a favor ou contra, em até um minuto e meio, com as cinco partes. Depois responda ao áudio de um colega que escolheu o lado oposto, com uma concessão."),
    "prof": ("A intervenção na reunião", "Grave a sua intervenção numa reunião sobre um tema real da sua empresa (trabalho híbrido, nova ferramenta, mudança de processo), com posição, dois argumentos, um dado, uma concessão e uma proposta."),
    "entrega": "audio",
    "ficha": tabela(["Parte", "Frases úteis"], [["1 · Posição", "Estoy a favor de / en contra de… · Mi posición es que…"], ["2 · Argumentos", "En primer lugar… · Además… · Por otro lado…"], ["3 · Exemplo ou dado", "Por ejemplo… · Según… · Hay estudios que…"], ["4 · Concessão", "Es verdad que… · Aunque… · Entiendo que…, pero…"], ["5 · Conclusão ou proposta", "Por eso, propongo que… · En resumen… · En conclusión…"]])
    + tabela(["Situação", "Frases"], [["pedir a palavra", "Si me permiten… · ¿Puedo decir algo? · Quería añadir algo."], ["interromper com educação", "Perdona que te interrumpa, pero… · Un momento, por favor."], ["manter o turno", "Déjame terminar, por favor. · Ya termino."], ["voltar ao tema", "Volviendo al tema… · Como decía…"], ["dar a palavra", "¿Tú qué opinas, Sofía? · Adelante."]])
    + '<p class="nota">A concessão é o que diferencia uma opinião de uma posição madura. «Piso», aqui, é o chão.</p>',
    "banco": ["estoy a favor de", "estoy en contra de", "en primer lugar", "además", "por otro lado", "según", "es verdad que", "propongo que", "en resumen", "si me permiten", "perdona que te interrumpa", "déjame terminar", "volviendo al tema", "la mascota"],
    "erros": [("estoy a favor que", "estoy a favor de que"), ("propongo que es", "propongo que sea")],
}
AULAS = AULAS_A + AULAS_B + [AULA_10]


def pronuncia():
    frase = "Entiendo tu punto, pero yo no lo veo así; no creo que sea el momento."
    secoes = [{"titulo": "Ênfase e tom", "sub": "Use o botão Ouvir em cada exercício.", "itens": [
        mc("Quando a voz desce no fim da frase, ela soa:", ["firme e fechada", "aberta, convidando a continuar"], 0, embaralhar=False),
        mc("Para discordar de quem tem mais poder que você, prefira:", ["a voz suspensa, aberta", "a voz que desce, firme"], 0, embaralhar=False),
        mc("Ouça. A voz da Lucía está:", ["aberta, suspensa", "firme, fechada"], 0, audio="No sé si estoy de acuerdo…", voz="co", embaralhar=False),
        mc("Ouça. A voz do Martín está:", ["firme, fechada", "aberta, suspensa"], 0, audio="No estoy de acuerdo.", voz="ar_m", embaralhar=False),
        mc("Para contrastar a sua posição, o espanhol põe a força:", ["no pronome: YO no lo veo así", "no verbo: yo no lo VEO así", "no fim: yo no lo veo ASÍ"], 0),
        mc("Numa concessão, a voz:", ["sobe na parte que você reconhece e desce no seu argumento", "desce nas duas partes", "sobe nas duas partes"], 0),
        mc("Ouça. Onde está o argumento principal?", ["depois do «pero»: ahorra tiempo", "antes do «pero»: es más caro"], 0, audio="Es verdad que es más caro, pero ahorra tiempo.", voz="co", embaralhar=False),
        mc("Perguntas de confirmação no fim («¿no?», «¿verdad?»):", ["sobem", "descem"], 0, embaralhar=False),
        mc("Ouça. A frase termina com:", ["uma pergunta de confirmação, que sobe", "uma afirmação firme"], 0, audio="Es mejor así, ¿no?", voz="co", embaralhar=False),
        mc("Ouça a frase do desafio na versão da Lucía. Ela soa:", ["aberta e respeitosa", "ríspida"], 0, audio=frase, voz="co", embaralhar=False),
    ]}]
    url, total = pagina_exercicios("m8/pronuncia-exercicios.html", "Módulo 8 · Pronúncia em Foco", "Ênfase e tom", f"Opinar sem soar ríspido. Dez exercícios e o desafio: grave «{frase}» duas vezes, uma firme e uma aberta, e peça a um colega da comunidade que diga qual é qual.", secoes, R)
    return {"titulo": "Pronúncia em Foco · Ênfase e tom", "itens": [video("Vídeo · Ênfase e tom"), {"tipo": "html", "titulo": f"Exercícios de escuta ({total})", "url": url, "exercicios": total}]}


def aprender():
    url = pagina_livre("m8/aprender-a-aprender.html", "Módulo 8 · Aprender a Aprender", "Errar na frente dos outros", "Muitos alunos falam bem sozinhos e travam em grupo. O motivo raramente é falta de espanhol: é medo de errar. É normal, e se treina.",
        tabela(["Estratégia", "Como"], [
            ["Frases de apoio", "Tenha cinco frases prontas para ganhar tempo sem silêncio: «a ver, ¿cómo te explico?», «¿cómo se dice…?», «o sea…», «déjame pensar un segundo», «lo que quiero decir es que…»."],
            ["Chegar com três frases", "Antes do Club ou de uma reunião, leia o tema e prepare uma opinião, um exemplo e uma pergunta."],
            ["Meta de participação", "Em vez de «não posso errar», use «vou falar três vezes». Depois, anote um erro e corrija no seu baralho de cartas."],
        ])
        + '<div class="card"><p class="k">A ficha do próximo encontro</p><p style="margin:0">Mis 5 frases de apoyo · Mis 3 frases para el tema de esta semana · Mi meta: hablar ___ veces</p></div>'
        + '<div class="missao"><p class="k">Missão Chave · esta semana</p><h3>A minha meta de participação</h3><p style="margin:0">Preencha a ficha para o próximo encontro do Club Tu Prof ou para uma reunião real da sua semana. Depois conte na comunidade quantas vezes falou e qual frase de apoio mais usou.</p></div>'
        + '<p class="nota">A meta vale também para o Desafio: no áudio, o objetivo é comunicar, não falar sem erros.</p>', R)
    return {"titulo": "Aprender a Aprender · Errar na frente dos outros", "itens": [video("Vídeo · Errar na frente dos outros"), {"tipo": "html", "titulo": "Errar na frente dos outros", "url": url}]}


def imersao():
    lento = ("Hola, les habla Yolanda, de Santo Domingo. En el Caribe hablamos rápido y, muchas veces, la ese del final casi no se oye: decimos «lo amigo» por «los amigos». "
             "Aquí al autobús le decimos guagua, y la música está en todas partes: el merengue y la bachata en la República Dominicana, la salsa y el son en Cuba, y en Puerto Rico, la salsa y el reguetón.")
    rapido = "Oye, ¿tú vas a coger la guagua o te llevo? Mira que lo muchachos ya están allá esperándonos."
    secoes = [{"titulo": "O Caribe hispano", "sub": "Ouça a versão lenta no alto da página e depois a versão real.", "itens": [
        mc("O traço comum do espanhol do Caribe:", ["o S final aspirado ou mudo", "o vosotros", "o «th» de Madri"], 0),
        mc("«La guagua» é:", ["o ônibus", "a água", "a criança"], 0),
        mc("O merengue e a bachata são da:", ["República Dominicana", "Argentina", "Espanha"], 0),
        mc("«Boricua» é:", ["porto-riquenho", "cubano", "dominicano"], 0),
        mc("«¿Qué bolá?», em Cuba:", ["E aí?", "Que bola!", "Que horas são?"], 0),
        mc("«Chévere»:", ["legal", "chato", "caro"], 0),
        mc("Ouça a versão real. A pessoa oferece:", ["uma carona", "um café", "um emprego"], 0, audio=rapido, voz="do_f", embaralhar=False),
        mc("Na versão real, «lo muchachos» é:", ["«los muchachos» com o S mudo", "um erro de gramática", "uma palavra diferente"], 0),
    ]}]
    url, total = pagina_exercicios("m8/imersao.html", "Módulo 8 · Imersão Cultural", "O Caribe hispano",
        f'Cuba, Porto Rico e República Dominicana: a música, o ritmo da fala e o S que desaparece. <button type="button" class="ouvir" data-ouvir="{audio(lento, "do_f")}">▶ Ouvir a versão lenta</button><br><small>Voz sintética, só para reconhecer o sotaque. Para reconhecer, não para usar: «asere» (amigo, Cuba) e «jevi» (legal, República Dominicana). Para o contato leve da semana: o filme <i>Fresa y chocolate</i> e o documentário <i>Buena Vista Social Club</i> (a oferta no streaming muda e alguns títulos não estão no Brasil; se não encontrar, veja o trailer oficial e uma entrevista com quem dirigiu, no YouTube) e as músicas de Celia Cruz, Juan Luis Guerra e Bad Bunny. Tarefa leve: ouça uma música com a letra na tela e marque onde o S final desaparece.</small>',
        secoes, R)
    return {"titulo": "Imersão Cultural · O Caribe hispano", "itens": [{"tipo": "html", "titulo": f"O espanhol do Caribe ({total})", "url": url, "exercicios": total}]}


def revisao():
    ata = ("Diego dijo: «Hallo que los perros reducen el estrés. Estoy a favor que vengan». Sofía respondió: «Entiendo, pero soy de acuerdo con Don Alberto: no creo que es buena idea». "
           "Don Alberto añadió: «Me preocupa que el piso se rompe». Lucía propuso que la prueba es de un mes, no los lunes pero los viernes. Al final, Diego dijo: «Ojalá funciona».")
    secoes = [
        {"titulo": "Caça aos erros", "sub": "A ata da assembleia, no alto da página, tem oito erros. Corrija cada um.", "itens": [
            corr("«Hallo que»", ["Creo que"], "Aula 1."),
            corr("«Estoy a favor que vengan»", ["Estoy a favor de que vengan"], "Aula 10."),
            corr("«soy de acuerdo»", ["estoy de acuerdo"], "Aula 2."),
            corr("«no creo que es buena idea»", ["no creo que sea buena idea"], "Aula 6."),
            corr("«Me preocupa que el piso se rompe»", ["Me preocupa que el piso se rompa"], "Aula 7."),
            corr("«Lucía propuso que la prueba es de un mes»", ["Lucía propuso que la prueba fuera de un mes", "Lucía propuso que la prueba fuese de un mes"], "No passado, o subjuntivo vai para o passado (Módulo 10). No presente: propone que sea."),
            corr("«no los lunes pero los viernes»", ["no los lunes sino los viernes"], "Aula 9."),
            corr("«Ojalá funciona»", ["Ojalá funcione"], "Aula 5."),
        ]},
        {"titulo": "Quiz do módulo", "sub": "Oito questões, uma por tema.", "itens": [
            mc("«Acho que é tarde»:", ["Creo que es tarde.", "Hallo que es tarde.", "Creo que sea tarde."], 0),
            mc("«Concordo com você»:", ["Estoy de acuerdo contigo.", "Soy de acuerdo contigo."], 0, embaralhar=False),
            fill("Subjuntivo de «ir» (tú):", ["vayas"]),
            fill("Necesito que me ___ (llamar, tú) hoy.", ["llames"]),
            fill("No creo que el cliente ___ (tener) razón.", ["tenga"]),
            mc("«Melhoras!»:", ["¡Que te mejores!", "¡Que mejoras!", "¡Mejoras!"], 0),
            fill("Condicional de «decir» (yo):", ["diría"]),
            mc("No es caro ___ barato.", ["sino", "pero"], 0, embaralhar=False),
        ]},
    ]
    url, total = pagina_exercicios("m8/revisao-quiz.html", "Módulo 8 · Revisão Inteligente", "A ata da assembleia",
        f'A Valeria redigiu a ata, mas um estagiário digitou as falas e deixou oito erros.<div class="card" style="margin-top:10px"><p class="es" style="margin:0">{ata}</p></div>', secoes, R)
    sem = pagina_livre("m8/revisao-semaforo.html", "Módulo 8 · Revisão Inteligente", "O semáforo do Módulo 8", "Verde: consigo sem pensar. Amarelo: consigo com esforço. Vermelho: ainda não. Cada amarelo ou vermelho mostra qual aula rever antes do Desafio.",
        semaforo([("Dar e pedir opinião", "Aula 1"), ("Concordar e discordar no tom certo", "Aula 2"), ("Formar o subjuntivo", "Aula 3"), ("Usar quiero que e es importante que", "Aula 4"), ("Usar ojalá e os votos com que", "Aula 5"), ("Usar no creo que + subjuntivo", "Aula 6"), ("Reagir com me alegra que", "Aula 7"), ("Aconselhar com o condicional", "Aula 8"), ("Escolher entre pero e sino", "Aula 9"), ("Participar de um debate", "Aula 10")]), R)
    return {"titulo": "Revisão Inteligente", "itens": [video("Vídeo · A ata da assembleia"), {"tipo": "html", "titulo": f"Caça aos erros e quiz ({total})", "url": url, "exercicios": total}, {"tipo": "html", "titulo": "Semáforo: o que rever", "url": sem}]}


def checkpoint():
    url = pagina_livre("m8/checkpoint.html", "Módulo 8 · Checkpoint", "Um texto de opinião", "Um texto de cerca de 120 palavras sobre um tema do cotidiano, com um argumento a favor, um contra e a sua posição. A entrega abre o Desafio da Ampliação.",
        tabela(["Parte", "O que precisa ter", "Exemplo"], [
            ["1 · O tema", "Uma frase que apresenta a questão", "Muchas empresas discuten si la semana laboral debería tener cuatro días."],
            ["2 · A favor", "Um argumento com dado ou exemplo", "Por un lado, es posible que los empleados estén más motivados; en Islandia hubo pruebas con buenos resultados."],
            ["3 · Contra", "Um argumento com «sin embargo» ou «en cambio»", "Sin embargo, no creo que funcione igual en todos los sectores, por ejemplo en la salud."],
            ["4 · Posição", "A sua opinião, com uma concessão", "Aunque entiendo las dudas, a mi modo de ver vale la pena probarlo."],
            ["5 · Recomendação", "Um conselho com condicional ou que + subjuntivo", "Recomiendo que cada empresa haga una prueba de tres meses."],
        ])
        + '<div class="grid2"><div class="card"><p class="k">Três versões</p><p style="margin:0"><b>Guiada:</b> siga o modelo da tabela com um dos temas da Aula 10. <b>Escrita (recomendada):</b> texto livre de cerca de 120 palavras, nas cinco partes. <b>Ampliada:</b> o texto e a versão em áudio, como uma intervenção num debate.</p></div>'
        + '<div class="card"><p class="k">Antes de enviar</p>' + checklist(["Usei pelo menos duas estruturas de opinião diferentes", "Usei «no creo que» ou «dudo que» com subjuntivo", "Usei pelo menos um «es posible que» ou «es importante que»", "Contrastei com «sin embargo», «aunque» ou «en cambio»", "Usei «pero» e «sino» corretamente, se apareceram", "Terminei com uma recomendação"]) + "</div></div>"
        + '<p class="nota">O monitor comenta em até 2 dias úteis; a correção completa vem no Desafio. Lembrete: a Missão de destaque está na Aula 8 (três conselhos).</p>', R)
    return {"titulo": "Checkpoint · Um texto de opinião", "itens": [
        {"tipo": "html", "titulo": "Checkpoint: um texto de opinião", "url": url},
        missao("Entregar o Checkpoint do Módulo 8", "Escreva aqui o seu texto de opinião, de cerca de 120 palavras, nas cinco partes: o tema, um argumento a favor, um contra, a sua posição com uma concessão e uma recomendação. Se quiser, grave também a versão em áudio.", ("Um tema do seu trabalho", "Se preferir, escreva sobre uma questão real da sua área: trabalho híbrido, uma ferramenta nova, uma mudança de processo."), "audio_texto"),
    ]}


def desafio():
    url = pagina_livre("m8/desafio-da-ampliacao.html", "Desafio da Ampliação", "«Conto, explico e opino»", "A produção que fecha a Ampliação, com devolutiva da nossa equipe em áudio. Não reprova: mostra onde você está e o que levar para o Aprofundamento.",
        '<div class="grid2">'
        + '<div class="card"><p class="k">Parte 1 · oral · até 5 minutos</p><p style="margin:0">Um áudio sem ler, em três blocos. <b>Conto:</b> uma experiência vivida, com cenário e fatos (Módulos 5 e 6). <b>Explico:</b> um processo do trabalho ou do dia a dia, passo a passo (Módulo 7). <b>Opino:</b> a sua posição sobre um tema, com argumento, concessão e recomendação (Módulo 8).</p></div>'
        + '<div class="card"><p class="k">Parte 2 · escrita · cerca de 150 palavras</p><p style="margin:0">Um e-mail a um colega ou gestor hispano recomendando uma entre duas opções reais do seu trabalho: o contexto, o que aconteceu, as duas opções comparadas, uma concessão e a recomendação final.</p></div>'
        + '</div>'
        + '<div class="card dark"><p class="k">Parte 3 · espelho</p><h3>A pergunta de partida</h3><p style="margin:0">Grave de novo «¿Quién eres?», agora em até dois minutos, incluindo o que você fez no último ano. Depois ouça, uma depois da outra, as três gravações: a do Comece aqui, a do Desafio da Base e a de agora.</p></div>'
        + "<h2>Como a equipe vai olhar a sua produção</h2>"
        + tabela(["Critério", "Já consegue", "Quase lá", "Ainda não"], [
            ["Compreensão", "As três partes chegam inteiras ao ouvinte", "Um trecho confuso em uma das partes", "Uma das partes não se entende"],
            ["Organização", "Usa conectores de sequência, processo e contraste", "Conectores repetidos ou poucos, mas a ordem é clara", "Ideias soltas, com «aí» ou sem ligação"],
            ["Precisão", "Escolhe bem os dois passados e usa o subjuntivo nos casos do Módulo 8", "Erros nos passados ou no subjuntivo, sem mudar o sentido", "Erros que mudam o sentido ou portunhol frequente"],
            ["Adequação", "O e-mail tem registro profissional e a opinião soa respeitosa", "Registro oscila em alguns trechos", "Tom inadequado para o destinatário"],
        ])
        + '<div class="grid2"><div class="card"><p class="k">A devolutiva</p><p style="margin:0">Um áudio de 4 a 6 minutos, agora em espanhol, com um resumo escrito em português: o que você já faz bem, a comparação das três gravações e até três ajustes, com a aula, a ficha ou as cartas para treinar cada um.</p></div>'
        + '<div class="card"><p class="k">O Desafio não reprova</p><p style="margin:0">Ao entregar o Desafio, já abrem a abertura do Aprofundamento e a primeira aula do Módulo 9. A devolutiva chega em até 3 dias úteis e, com ela, abrem o vídeo de Fechamento da Ampliação e o restante do Módulo 9. Se o seu objetivo é profissional, pode chegar também o convite para o diagnóstico do Portal.</p></div></div>', R)
    return {"titulo": "Desafio da Ampliação", "itens": [
        {"tipo": "html", "titulo": "Desafio da Ampliação: as três partes", "url": url},
        dict(missao("Desafio da Ampliação · Parte 1 · Oral", "Grave um áudio de até 5 minutos, sem ler, em três blocos: conte uma experiência vivida (cenário e fatos), explique um processo passo a passo e dê a sua opinião sobre um tema, com argumento, concessão e recomendação.", entrega="audio"), conclui_modulo=True),
        missao("Desafio da Ampliação · Parte 2 · Escrita", "Escreva um e-mail de cerca de 150 palavras a um colega ou gestor hispano recomendando uma entre duas opções reais do seu trabalho: contexto, o que aconteceu, as duas opções comparadas, uma concessão e a recomendação final.", entrega="texto"),
        missao("Desafio da Ampliação · Parte 3 · Espelho", "Grave de novo, em até dois minutos, a resposta a «¿Quién eres?», incluindo o que você fez no último ano. Depois ouça as três gravações, uma depois da outra: a do Comece aqui, a do Desafio da Base e a de agora.", entrega="audio"),
    ]}


def gerar():
    fases = [{"titulo": "Boas-vindas", "itens": [video("Vídeo 0 · «¿Y tú qué opinas?»")]}]
    for a in AULAS:
        fases.append(montar_aula(8, a, R))
        if a["n"] == 2:
            fases.append(pronuncia())
        if a["n"] == 10:
            fases.append(aprender())
    fases += [imersao(), revisao(), checkpoint(), desafio(), {"titulo": "Fechamento da Ampliação", "itens": [video("Vídeo · Fechamento da Ampliação: tudo em espanhol a partir de agora")]}]
    return {
        "titulo": "Módulo 8 · Opinar e aconselhar",
        "descricao": "Fecha a Ampliação. Três decisões no Casa Común: dar opinião, concordar e discordar, o subjuntivo sem medo, desejos, votos, dúvida, emoções, conselhos com condicional, pero e sino e o debate. Termina com o Desafio da Ampliação.",
        "capa": "/capas-prontas/negociar.jpg",
        "fases": fases,
    }
