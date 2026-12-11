"""Espanhol Chave · Módulo 6 · Descrever como era (roteiro de 29/11/2026)."""
from base import checklist, corr, fill, match, mc, missao, montar_aula, multi, order, semaforo, video
from gerar import audio, pagina_exercicios, pagina_livre, tabela
from modulo6_a import AULAS_A
from modulo6_b import AULAS_B

R = "Espanhol Chave · Módulo 6"

AULAS_C = [
    # ---------------------------------------------------------------- AULA 9
    {
        "n": 9,
        "titulo": "Me gustaba, me molestaba: gostos no passado",
        "lead": "A família do gustar (molestar, costar, importar, interesar, preocupar, parecer) no passado, com me, te, le, nos, les.",
        "historia": [
            fill("___ encantaban los mercados. (a mí)", ["Me", "me"]),
            fill("Me ___ (molestar) el tráfico.", ["molestaba"]),
            mc("Me ___ entender a Diego: ¡hablaba rapidísimo! (dificuldade)", ["costaba", "molestaba", "parecía"], 0, "Costar = ter dificuldade."),
            fill("A sus padres ___ encantó la ciudad.", ["les"]),
            mc("A mi padre ___ preocupaba la comida picante.", ["le", "lo", "él"], 0, "Com o nome, o «le» continua: a mi padre le…"),
            mc("Al final le ___ los chilaquiles.", ["gustaron", "gustó", "gustaban"], 0, "O verbo concorda com o que agrada: los chilaquiles."),
            mc("Ouça a Camila. O que mais incomodava quando ela chegou ao México?", ["o trânsito", "a comida picante", "os mercados"], 0,
               "«Lo que me molestaba era el tráfico.»", audio="Me encantaban los mercados y me gustaba mucho la gente. Lo que me molestaba era el tráfico.", voz="mx"),
        ],
        "trabalho": [
            fill("«O cliente gostou da proposta» → Al cliente le ___ la propuesta.", ["gustó"]),
            fill("«Os prazos nos preocupavam» → Nos ___ los plazos.", ["preocupaban"]),
            mc("«O que vocês acharam da reunião?»:", ["¿Qué les pareció la reunión?", "¿Qué les parecieron la reunión?", "¿Qué ustedes pensaron la reunión?"], 0),
            mc("«Me gustaba» × «me gustó»:", ["gosto de uma época × avaliação de algo pontual", "são iguais", "presente × passado"], 0),
            corr("Corrija: «Yo gustaba de trabajar en equipo».", ["Me gustaba trabajar en equipo"], "A coisa de que gostamos é o sujeito."),
        ],
        "missao": ("Uma mudança na minha vida", "Grave um áudio de um minuto sobre uma mudança importante na sua vida, como uma cidade nova, um emprego novo ou um filho: o que agradava, o que incomodava, o que era difícil no começo e o que já não importa."),
        "prof": ("A retrospectiva do projeto", "Dê um feedback sobre um projeto encerrado: «Nos gustó…, nos preocupaba…, al cliente le pareció…, al equipo le costó…». É o formato das reuniões de retrospectiva."),
        "entrega": "audio",
        "ficha": tabela(["Pronome", "Verbo", "O que agrada ou incomoda"], [["(a mí) me", "gustaba · gustaban", "el café · los mercados"], ["(a ti) te", "molestaba · molestaban", "el tráfico · los ruidos"], ["(a usted, a él, a ella) le", "interesaba · interesaban", "la historia · los museos"], ["(a nosotros) nos", "preocupaba · preocupaban", "el plazo · los costos"], ["(a ustedes, a ellos) les", "encantó · encantaron", "la ciudad · los tacos"]])
        + '<div class="grid2"><div class="card"><p class="k">Gustaba × gustó</p><p style="margin:0"><span class="es">Me gustaba</span>: o gosto de uma época. <span class="es">Me gustó</span>: a avaliação de algo pontual. <span class="es">¿Qué te pareció?</span> = o que você achou?</p></div>'
        + '<div class="card dark"><p class="k">A + nome + le</p><p style="margin:0"><span class="es">A mi madre le interesaban los museos. A Javier le encantó.</span> O «le» não sai.</p></div></div>',
        "banco": ["me gustaba", "me encantaba", "me molestaba", "me costaba", "me importaba", "me interesaba", "me preocupaba", "¿qué te pareció?", "a … le", "ya no me importa", "los chilaquiles", "el plazo"],
        "erros": [("yo gustaba", "me gustaba"), ("me gustaba los mercados", "me gustaban los mercados"), ("a mi padre lo preocupaba", "a mi padre le preocupaba")],
    },
    # ---------------------------------------------------------------- AULA 10
    {
        "n": 10,
        "titulo": "Relatar um problema: o que estava acontecendo e o que aconteceu",
        "lead": "Os quatro movimentos do relato de incidente, os verbos de problema com «se» e o e-mail de desculpas com solução.",
        "historia": [
            fill("___ presentando la campaña al equipo de Javier. (yo)", ["Estaba", "estaba"]),
            fill("De repente, ___ cortó el wifi.", ["se"], "O «se» mostra que aconteceu, sem culpar ninguém."),
            mc("Los de Madrid ___ me oían.", ["apenas", "solo", "ya"], 0, "Apenas = quase não."),
            fill("___ (perder, nosotros) unos diez minutos.", ["Perdimos", "perdimos"]),
            fill("Esta mañana ___ cambiando el router. (ellos)", ["estaban"], "A causa, como cenário: imperfecto."),
            mc("No e-mail ao cliente, o pedido de desculpas vem:", ["no começo", "no fim", "não precisa"], 0),
            mc("Ouça a Camila. Como ela terminou a apresentação?", ["conectou-se com os dados do celular", "remarcou para o dia seguinte", "mandou só os slides"], 0,
               "«Me conecté con los datos del celular y terminé la presentación.»", audio="Me conecté con los datos del celular y terminé la presentación, pero perdimos unos diez minutos.", voz="mx"),
        ],
        "trabalho": [
            fill("«O arquivo se perdeu» → Se ___ el archivo.", ["perdió"]),
            mc("«Peço desculpas pelo atraso»:", ["Le pido disculpas por el retraso.", "Disculpe por el retraso.", "Le pido disculpas para el retraso."], 0, "Também: «Disculpe el retraso»."),
            fill("«Já está resolvido» → Ya está ___.", ["resuelto"]),
            match("Ligue o problema ao verbo com «se»:", [["a conexão", "se cortó"], ["o sistema", "se cayó"], ["a tela", "se congeló"], ["a impressora", "se rompió"]]),
            order("Monte a frase do relato:", "Estábamos en una llamada con un cliente cuando se cayó el sistema.", "Cenário + cuando + o problema."),
        ],
        "missao": ("Um problema real", "Pense num problema real que aconteceu com você: um voo, uma entrega, um aparelho. Grave o relato oral em quatro movimentos e depois escreva a versão em e-mail, com até 80 palavras."),
        "prof": ("O e-mail de incidente", "Escreva o e-mail de incidente que você mandaria a um cliente hispano depois de um atraso ou de uma falha: desculpas, o que aconteceu, o que já foi resolvido e o próximo passo."),
        "entrega": "audio_texto",
        "ficha": tabela(["Movimento", "Tempo", "Frases úteis"], [["1 · O que estava acontecendo", "imperfecto", "Estaba presentando… · Estábamos en una llamada…"], ["2 · O problema", "indefinido", "De repente, se cortó… · Se cayó el sistema. · No llegó…"], ["3 · A consequência", "imperfecto ou indefinido", "No me oían. · Perdimos diez minutos."], ["4 · A solução", "indefinido + futuro próximo", "Me conecté con… · Ya está resuelto. · Le voy a mandar…"]])
        + '<div class="card"><p class="k">Modelo de e-mail de incidente</p><p style="margin:0" class="es">Asunto: Presentación de hoy: grabación y diapositivas<br><br>Hola, Javier:<br>Te pido disculpas por los problemas de conexión de esta mañana. Mientras presentaba, se cortó el wifi del edificio y perdimos unos minutos. Ya está resuelto.<br>Te adjunto la grabación completa y las diapositivas. Si tu equipo tiene alguna pregunta, podemos hablar el miércoles.<br>Un abrazo,<br>Camila</p></div>'
        + '<p class="nota">No México também se ouve muito «se fue el internet».</p>',
        "banco": ["¿tiene un minuto?", "se cortó la conexión", "se cayó el sistema", "se congeló la pantalla", "se rompió", "se perdió", "apenas me oían", "los datos del celular", "ya está resuelto", "pedir disculpas", "te adjunto", "las diapositivas", "la grabación"],
        "erros": [("presenté cuando se cortó (cenário)", "estaba presentando cuando se cortó"), ("disculpe por el retraso", "disculpe el retraso · le pido disculpas por el retraso")],
    },
]
AULAS = AULAS_A + AULAS_B + AULAS_C


def pronuncia():
    secoes = [{"titulo": "Ligação e entonação", "sub": "Use o botão Ouvir em cada exercício.", "itens": [
        mc("Em «era una casa», as vogais «a» e «u» de «era una»:", ["se juntam numa sílaba só", "ficam separadas, com pausa", "a primeira some"], 0, "Vogal com vogal: era_una."),
        mc("«La amiga», com duas vogais iguais, soa quase:", ["lamiga", "la-a-miga", "la miga"], 0),
        mc("Em «la historia», o H:", ["não conta: as vogais se ligam", "separa as palavras", "soa como J"], 0, "O H é mudo."),
        mc("Ouça. Como soa «los ojos»?", ["lo-so-jos", "los-o-jos com pausa"], 0, "A consoante final se cola na vogal seguinte.", audio="Tiene los ojos azules.", voz="pe", embaralhar=False),
        mc("Ouça. Quantos blocos você ouviu?", ["um bloco só, sem pausas", "quatro palavras separadas"], 0, audio="Es alto y muy simpático.", voz="pe", embaralhar=False),
        mc("Numa lista, a voz:", ["sobe em cada item e desce no último", "desce em todos os itens", "fica sempre igual"], 0, "Se a voz desce em todos, parece que você terminou."),
        mc("Ouça. Em qual país a voz desce?", ["Perú", "México", "Colombia"], 0, "O último item, antes do fim.", audio="Teníamos clientes en México, Colombia, Chile y Perú.", voz="pe", embaralhar=False),
        multi("Marque os pares em que há ligação de consoante com vogal:", ["es alto", "un abrazo", "más o menos", "la casa"], [0, 1, 2]),
        mc("Por que, ouvindo um nativo, parece que as palavras desaparecem?", ["porque elas se ligam umas às outras", "porque eles falam baixo", "porque cortam o fim das palavras"], 0),
        mc("Ouça a frase do desafio. A Sofía fala:", ["em blocos, ligando as palavras", "palavra por palavra"], 0,
           audio="Era una ciudad antigua, tranquila y elegante, y en el centro había una iglesia enorme.", voz="pe", embaralhar=False),
    ]}]
    url, total = pagina_exercicios("m6/pronuncia-exercicios.html", "Módulo 6 · Pronúncia em Foco", "Ligação e entonação", "Falar em blocos, não palavra por palavra. Dez exercícios e o desafio: grave «Era una ciudad antigua, tranquila y elegante, y en el centro había una iglesia enorme» três vezes e compare com a Sofía.", secoes, R)
    return {"titulo": "Pronúncia em Foco · Ligação e entonação", "itens": [video("Vídeo · Ligação e entonação"), {"tipo": "html", "titulo": f"Exercícios de escuta ({total})", "url": url, "exercicios": total}]}


def aprender():
    url = pagina_livre("m6/aprender-a-aprender.html", "Módulo 6 · Aprender a Aprender", "Pensar em espanhol", "O treino que não precisa de ninguém: descrever, em silêncio ou baixinho, o que está à sua volta.",
        '<div class="card"><p style="margin:0">«Eu entendo, mas na hora de falar eu traduzo.» Isso acontece porque o cérebro só pratica o espanhol na aula. A boa notícia: dá para praticar em qualquer momento, sem ninguém e sem caderno.</p></div>'
        + tabela(["Exercício", "Quando", "Como"], [
            ["O minuto narrado", "No trajeto ou no café", "Narre o que vê por um minuto: «Hay mucha gente. Una mujer lleva un abrigo rojo. El café está lleno.»"],
            ["O diário de dez segundos", "À noite, antes de dormir", "Conte o seu dia em três frases, com os dois passados: «Hoy llovía cuando salí. La reunión fue larga. Me gustó la propuesta de Ana.»"],
            ["A lista das palavras que faltaram", "Sempre que travar", "Anote em português numa nota do celular. Uma vez por semana, procure as palavras e faça cartas com as mais úteis."],
        ])
        + '<div class="card"><p class="k">Exemplo de nota</p><p style="margin:0">crachá · prazo de entrega · fila do caixa · engarrafamento → <span class="es">gafete (México) · plazo de entrega · fila de la caja · atasco, embotellamiento</span></p></div>'
        + '<div class="missao"><p class="k">Missão Chave · esta semana</p><h3>Sete dias pensando em espanhol</h3><p style="margin:0">Durante sete dias, faça o minuto narrado de manhã e o diário de dez segundos à noite. No fim da semana, poste na comunidade as cinco palavras que mais faltaram e como elas se dizem em espanhol.</p></div>'
        + '<p class="nota">Traduzir no começo é normal. O objetivo é reduzir o tempo de tradução, não eliminá-lo de uma vez.</p>', R)
    return {"titulo": "Aprender a Aprender · Pensar em espanhol", "itens": [video("Vídeo · Pensar em espanhol"), {"tipo": "html", "titulo": "Pensar em espanhol", "url": url}]}


def imersao():
    trecho = ("Hola, soy Sofía y soy de Lima. Cuando era niña, Barranco era un barrio muy tranquilo, con casonas antiguas y poca gente por la noche. "
              "Ahora está lleno de bares, galerías y turistas. Lima es más grande que Cusco, pero Cusco es más antigua: era la capital de los incas. "
              "¿Y la comida? El ceviche es el plato más famoso del Perú. ¡Está riquísimo!")
    secoes = [{"titulo": "Peru: o país da Sofía", "sub": "Ouça a Sofía no alto da página antes de responder.", "itens": [
        mc("Como era Barranco quando a Sofía era criança?", ["muito tranquilo, com casarões antigos", "cheio de bares e turistas", "um bairro industrial"], 0),
        mc("E hoje?", ["está cheio de bares, galerias e turistas", "continua igual", "está vazio"], 0),
        mc("Segundo a Sofía, Cusco:", ["é mais antiga que Lima e foi a capital dos incas", "é maior que Lima", "é a capital do Peru hoje"], 0),
        mc("O prato mais famoso do Peru, segundo ela:", ["o ceviche", "o lomo saltado", "a causa limeña"], 0),
        mc("Na frase «Cuando era niña, Barranco era tranquilo», os verbos estão:", ["no imperfecto: descrição", "no indefinido: fatos", "no presente"], 0),
        mc("«La chamba», no Peru e no México:", ["o trabalho", "a festa", "a comida"], 0),
        mc("«Al toque»:", ["já, rapidinho", "com cuidado", "de leve"], 0),
        mc("«La garúa» de Lima é:", ["a garoa do inverno", "um prato típico", "um bairro"], 0),
    ]}]
    url, total = pagina_exercicios("m6/imersao.html", "Módulo 6 · Imersão Cultural", "Peru: o país da Sofía",
        f'Lima à beira do Pacífico, Barranco antes e agora, Cusco e a cozinha peruana. <button type="button" class="ouvir" data-ouvir="{audio(trecho, "pe")}">▶ Ouvir a Sofía</button><br><small>Voz sintética, usada só para reconhecer o sotaque limenho. Para reconhecer, não para usar: «pata» (amigo), «pe» no fim da frase e «jato» (casa). Para o contato leve da semana: o filme <i>La teta asustada</i>, de Claudia Llosa (a oferta no streaming muda e alguns títulos não estão no Brasil; se não encontrar, veja o trailer oficial e uma entrevista com quem dirigiu, no YouTube), as músicas de Chabuca Granda e Susana Baca e uma entrevista com o chef Gastón Acurio. Tarefa leve: descreva em três frases como era um prato da sua infância e compare com um prato peruano.</small>',
        secoes, R)
    return {"titulo": "Imersão Cultural · Peru", "itens": [{"tipo": "html", "titulo": f"Peru e o espanhol de Lima ({total})", "url": url, "exercicios": total}]}


def revisao():
    texto = ("«Hace diez años, este edificio (1. ser) una oficina vieja y no (2. haber) plantas. Don Alberto (3. vivir) en el tercer piso y (4. soler) tomar café en la panadería de la esquina. "
             "Un día de octubre, mientras (5. llover), Diego (6. ver) nuestro letrero y (7. entrar). Hoy somos treinta personas de ocho países. Lo que más nos (8. gustar) de esta casa es la gente.»")
    secoes = [
        {"titulo": "O boletim com lacunas", "sub": "Complete a edição especial da Valeria, no alto da página, com o verbo no tempo certo.", "itens": [
            fill("1. ser", ["era"]), fill("2. haber", ["había"]), fill("3. vivir", ["vivía"]), fill("4. soler", ["solía"]),
            fill("5. llover", ["llovía"]), fill("6. ver", ["vio"]), fill("7. entrar", ["entró"]), fill("8. gustar (hoje)", ["gusta"]),
        ]},
        {"titulo": "Quiz do módulo", "sub": "Oito questões, uma por tema.", "itens": [
            fill("Cuando ___ (tener) quince años, vivía en Recife.", ["tenía"]),
            mc("«Antes tinha um parque aqui»:", ["Antes había un parque aquí.", "Antes tenía un parque aquí."], 0, embaralhar=False),
            mc("___ en una reunión cuando llamó el cliente.", ["Estaba", "Estuve", "Estoy"], 0),
            mc("«Ruivo»:", ["pelirrojo", "rubio", "moreno"], 0),
            mc("«Apenas había gente» significa:", ["quase não havia gente", "só havia gente"], 0, embaralhar=False),
            mc("Tenemos ___ clientes como el año pasado.", ["tantos", "tan", "tanto"], 0),
            mc("«¡Está exquisito!» é:", ["um elogio", "uma crítica"], 0, embaralhar=False),
            mc("A mi jefa ___ preocupaban los plazos.", ["le", "la", "lo"], 0),
        ]},
    ]
    url, total = pagina_exercicios("m6/revisao-quiz.html", "Módulo 6 · Revisão Inteligente", "«Casa Común: antes y ahora»",
        f'A edição especial da Valeria chegou com lacunas.<div class="card" style="margin-top:10px"><p class="es" style="margin:0">{texto}</p></div>', secoes, R)
    sem = pagina_livre("m6/revisao-semaforo.html", "Módulo 6 · Revisão Inteligente", "O semáforo do Módulo 6", "Verde: consigo sem pensar. Amarelo: consigo com esforço. Vermelho: ainda não. Cada amarelo ou vermelho mostra qual aula rever.",
        semaforo([("Formar o imperfecto com os acentos", "Aula 1"), ("Usar había e solía", "Aula 2"), ("Combinar cenário e ação", "Aula 3"), ("Contar um caso de trabalho em quatro partes", "Aula 4"), ("Descrever uma pessoa com ser, tener, llevar e estar", "Aula 5"), ("Descrever um lugar antes e agora", "Aula 6"), ("Comparar com más, tan e tanto", "Aula 7"), ("Usar superlativos", "Aula 8"), ("Falar de gostos no passado com me, le, les", "Aula 9"), ("Relatar um problema e escrever o e-mail", "Aula 10")])
        + '<div class="missao"><p class="k">A galeria do boletim</p><p style="margin:0">Pense em três pares de fotos: a recepção do seu trabalho antes e hoje, a rua onde você mora anos atrás e hoje, você no primeiro dia de um emprego e hoje. Em cada par, diga duas frases em voz alta: como era e como está.</p></div>', R)
    return {"titulo": "Revisão Inteligente", "itens": [video("Vídeo · «Casa Común: antes y ahora»"), {"tipo": "html", "titulo": f"Boletim e quiz ({total})", "url": url, "exercicios": total}, {"tipo": "html", "titulo": "Semáforo: o que rever", "url": sem}]}


def checkpoint():
    modelo = ("Hace diez años vivía en Curitiba, estudiaba Administración y era bastante tímido. Los fines de semana solía jugar al fútbol con mis amigos. "
              "Estaba terminando la facultad cuando me ofrecieron mi primer trabajo. Ahora vivo en São Paulo. La ciudad es más grande y mi vida es mucho más rápida. "
              "Antes me molestaba hablar en público; hoy es lo que más me gusta de mi trabajo.")
    url = pagina_livre("m6/checkpoint.html", "Módulo 6 · Checkpoint", "Minha vida há dez anos e hoje", "Um áudio de dois minutos, como se você fosse o entrevistado da edição especial da Valeria: como era a sua vida há dez anos e como é hoje. A entrega abre o Módulo 7.",
        tabela(["Parte", "O que precisa ter", "Exemplo"], [
            ["1 · Há dez anos", "Onde morava, o que fazia e como era, no imperfecto", "Hace diez años vivía en Curitiba, estudiaba Administración y era bastante tímido."],
            ["2 · Um hábito", "O que costumava fazer, com solía ou antes", "Los fines de semana solía jugar al fútbol con mis amigos."],
            ["3 · Um momento", "Uma cena com «estaba… cuando…»", "Estaba terminando la facultad cuando me ofrecieron mi primer trabajo."],
            ["4 · Hoje", "Uma comparação com más, menos ou tan", "Ahora vivo en São Paulo. La ciudad es más grande y mi vida es mucho más rápida."],
            ["5 · Avaliação", "Um gosto ou incômodo e um superlativo", "Antes me molestaba hablar en público; hoy es lo que más me gusta de mi trabajo."],
        ])
        + f'<p><button type="button" class="ouvir" data-ouvir="{audio(modelo, "mx2")}">▶ Ouvir o modelo</button></p>'
        + '<div class="grid2"><div class="card"><p class="k">Três versões</p><p style="margin:0"><b>Guiada:</b> escreva o texto primeiro, com o Banco Chave aberto, e grave lendo. <b>Oral (recomendada):</b> grave a partir de tópicos, sem ler, em até dois minutos. <b>Ampliada:</b> acrescente a descrição de uma pessoa importante daquela época e um caso de trabalho em quatro partes.</p></div>'
        + '<div class="card"><p class="k">Antes de enviar</p>' + checklist(["Usei o imperfecto para descrever e o indefinido para os fatos", "Usei había para dizer o que existia", "Fiz pelo menos uma frase «estaba… cuando…»", "Comparei antes e agora com más, menos ou tan", "Usei me gustaba, me molestaba ou me costaba", "Liguei as palavras e não li palavra por palavra"]) + "</div></div>"
        + '<p class="nota">O monitor comenta. A correção completa fica para o Desafio da Ampliação, ao fim do Módulo 8. Lembrete: a Missão de destaque está na Aula 6 (a cidade onde você cresceu, como era).</p>', R)
    return {"titulo": "Checkpoint · Minha vida há dez anos e hoje", "itens": [
        {"tipo": "html", "titulo": "Checkpoint: minha vida há dez anos e hoje", "url": url},
        dict(missao("Entregar o Checkpoint do Módulo 6", "Grave um áudio de até dois minutos sobre como era a sua vida há dez anos e como é hoje, nas cinco partes: há dez anos, um hábito, um momento («estaba… cuando…»), hoje (com uma comparação) e uma avaliação.", ("A sua carreira, antes e agora", "Se preferir, conte como era a sua vida profissional há dez anos e como é hoje: o primeiro emprego, um hábito da época, o momento em que algo mudou e o que você prefere hoje."), "audio"), conclui_modulo=True),
    ]}


def gerar():
    fases = [{"titulo": "Boas-vindas", "itens": [video("Vídeo 0 · Os dez anos do Casa Común")]}]
    for a in AULAS:
        fases.append(montar_aula(6, a, R))
        if a["n"] == 5:
            fases.append(pronuncia())
        if a["n"] == 6:
            fases.append(aprender())
    fases += [imersao(), revisao(), checkpoint()]
    return {
        "titulo": "Módulo 6 · Descrever como era",
        "descricao": "O Casa Común faz dez anos e o Javier vem de Madri: o imperfecto, antes e agora, cenário e ação, um caso de trabalho, descrever pessoas e lugares, comparar, superlativos, gostos no passado e relatar um problema.",
        "capa": "/capas-prontas/status.jpg",
        "fases": fases,
    }
