"""Espanhol Chave · Módulo 4 · aulas 1 a 5 (roteiro de 28/11/2026)."""
from base import corr, fill, match, mc, multi, order, vf
from gerar import tabela

AULAS_A = [
    # ---------------------------------------------------------------- AULA 1
    {
        "n": 1,
        "titulo": "Voy a: falar de planos",
        "lead": "Ir a + infinitivo, a forma de futuro mais usada no dia a dia. E o «a» que o português esquece.",
        "historia": [
            mc("«Vou viajar» em espanhol:", ["Voy a viajar.", "Voy viajar.", "Voy a ir viajar."], 0, "Entre o verbo ir e o infinitivo, sempre o «a»."),
            fill("¿Qué ___ a hacer tú el sábado?", ["vas"], "Tú vas."),
            fill("Valeria y yo ___ a visitar Monte Albán.", ["vamos"], "Nosotros vamos."),
            fill("Ellas ___ a probar el mole negro.", ["van"], "Ellas van."),
            mc("«Pasado mañana» é:", ["depois de amanhã", "ontem de manhã", "amanhã de manhã"], 0, "Pasado mañana: o dia depois de amanhã."),
            corr("Corrija: «Mañana voy trabajar en casa».", ["Mañana voy a trabajar en casa"], "Voy a trabajar."),
            mc("Ouça a Valeria. O que elas vão fazer em Oaxaca?", ["visitar Monte Albán e provar o mole negro", "trabalhar num projeto", "visitar a família da Valeria"], 0,
               "«Vamos a visitar Monte Albán, vamos a probar el mole negro.»", audio="Vamos a visitar Monte Albán, vamos a probar el mole negro y, si quieres, vamos a ir a Hierve el Agua.", voz="cl"),
        ],
        "trabalho": [
            mc("«Vamos lançar o produto em março»:", ["Vamos a lanzar el producto en marzo.", "Vamos lanzar el producto en marzo.", "Vamos a lanzar el producto en Marzo."], 0, "Com «a», e o mês com minúscula."),
            fill("«Vou enviar a proposta amanhã»: Voy ___ enviar la propuesta mañana.", ["a"]),
            mc("Na reunião de planejamento, o cliente pergunta: «¿Qué van a presentar el jueves?». Você responde:", ["Vamos a presentar los resultados del trimestre.", "Vamos presentar los resultados del trimestre.", "Presentaremos a los resultados del trimestre."], 0),
            order("Monte a frase do seu plano de trimestre:", "Este trimestre vamos a contratar a dos analistas.", "Quando o objeto é pessoa, «a» de novo: contratar a dos analistas."),
            match("Ligue os marcadores de futuro ao português:", [["esta noche", "hoje à noite"], ["pasado mañana", "depois de amanhã"], ["el mes que viene", "o mês que vem"], ["el próximo año", "o ano que vem"]], "Os marcadores que acompanham o «voy a»."),
        ],
        "missao": ("O seu próximo fim de semana", "Grave um áudio de 40 segundos sobre os seus planos para o próximo fim de semana: aonde vai, com quem, o que vai fazer. Pelo menos cinco frases com «voy a» ou «vamos a»."),
        "prof": ("O próximo trimestre", "Grave como você apresentaria os planos do próximo trimestre para uma equipe da Colômbia: «Este trimestre vamos a lanzar…, vamos a contratar…, voy a coordinar…»."),
        "entrega": "audio",
        "ficha": tabela(["Pessoa", "Ir", "+ a + infinitivo"], [["yo", "voy", "voy a viajar"], ["tú", "vas", "¿vas a venir?"], ["usted, él, ella", "va", "va a llover"], ["nosotros", "vamos", "vamos a visitar"], ["ustedes, ellos", "van", "van a presentar"]])
        + '<div class="card"><p class="k">Marcadores de futuro</p><p style="margin:0"><span class="es">hoy · esta tarde · esta noche · mañana · pasado mañana · este fin de semana · la próxima semana · el mes que viene · el próximo año</span></p></div>'
        + '<p class="nota">O futuro simples («viajaré») chega no Módulo 7. Para os planos do dia a dia, «voy a» resolve quase tudo.</p>',
        "banco": ["voy a…", "¿qué vas a hacer?", "esta noche", "mañana", "pasado mañana", "este fin de semana", "la próxima semana", "el mes que viene", "el próximo año", "pedir el día libre", "todavía no sé", "allá"],
        "erros": [("voy viajar", "voy a viajar"), ("voy a ir viajar", "voy a viajar"), ("mañana pasada (para depois de amanhã)", "pasado mañana")],
    },
    # ---------------------------------------------------------------- AULA 2
    {
        "n": 2,
        "titulo": "Estoy trabajando: o que acontece agora",
        "lead": "Estar + gerúndio para a ação em andamento, os gerúndios que mudam e o «vou estar enviando» que não existe em espanhol.",
        "historia": [
            fill("Valeria está ___ un artículo. (escribir)", ["escribiendo"], "-er e -ir fazem -iendo: escribiendo, nunca «escribendo»."),
            fill("Martín está ___ en el sofá. (leer)", ["leyendo"], "Entre vogais, o i vira y: leyendo."),
            fill("¿Qué estás ___? (hacer)", ["haciendo"]),
            fill("Don Alberto está ___. (dormir)", ["durmiendo"], "Dormir muda a raiz: durmiendo."),
            fill("Nosotros ___ comiendo en la cafetería.", ["estamos"]),
            corr("Corrija: «Estoy comendo».", ["Estoy comiendo"], "Comer → comiendo."),
            mc("Ouça o Diego. O que ele e os outros estão fazendo?", ["esperando a Camila na cafeteria", "almoçando em casa", "numa reunião"], 0,
               "«Estamos esperándote en la cafetería.»", audio="¿Camila? ¿Dónde estás? Estamos esperándote en la cafetería.", voz="mx2"),
        ],
        "trabalho": [
            mc("«Estamos revisando o contrato esta semana»:", ["Estamos revisando el contrato esta semana.", "Estamos revisiendo el contrato esta semana.", "Vamos estar revisando el contrato esta semana."], 0),
            mc("Você quer dizer ao cliente que manda o relatório hoje. A frase mais natural em espanhol:", ["Le envío el informe hoy.", "Voy a estar enviándole el informe hoy.", "Vou estar enviando el informe hoy."], 0,
               "O gerundismo «vou estar enviando» soa muito estranho em espanhol. Presente ou «voy a enviar»."),
            fill("¿Qué ___ haciendo tu equipo esta semana?", ["está"]),
            corr("Corrija o gerundismo: «Vamos a estar llamando al proveedor mañana».", ["Vamos a llamar al proveedor mañana", "Mañana llamamos al proveedor"], "Para o futuro: «vamos a llamar»."),
            mc("O pronome com o gerúndio. Qual frase está certa?", ["Te estamos esperando. / Estamos esperándote.", "Estamos te esperando.", "Estamos esperandote (sem acento)."], 0, "Antes de «estar» ou colado no gerúndio, com acento."),
        ],
        "missao": ("Três momentos de hoje", "Escolha três momentos de hoje. Em cada um, pare e escreva uma frase: o que você está fazendo e o que uma pessoa perto de você está fazendo."),
        "prof": ("Status sem gerundismo", "Escreva a atualização de status de um projeto para um cliente hispânico: o que a sua equipe está fazendo esta semana, sem nenhum «vou estar»."),
        "entrega": "texto",
        "ficha": tabela(["Verbo", "Gerúndio", "Exemplo"], [["-ar", "-ando", "estoy trabajando"], ["-er, -ir", "-iendo", "está escribiendo · estamos comiendo"], ["leer · oír · ir", "leyendo · oyendo · yendo", "o i vira y entre vogais"], ["dormir · pedir · decir", "durmiendo · pidiendo · diciendo", "a raiz muda, como na «bota»"]])
        + '<div class="card"><p class="k">Gerundismo: o que dizer no lugar</p><p style="margin:0"><s>Vou estar enviando o relatório</s> → <span class="es">Le envío el informe · Se lo voy a enviar hoy</span>. Estar + gerúndio é só para o que está acontecendo agora ou nesta fase.</p></div>',
        "banco": ["estoy trabajando", "escribiendo", "leyendo", "durmiendo", "pidiendo", "diciendo", "haciendo", "¿qué estás haciendo?", "te estamos esperando", "¿en serio?", "es broma", "la cafetería", "guardar"],
        "erros": [("escribendo", "escribiendo"), ("comendo", "comiendo"), ("vou estar enviando", "le envío · voy a enviar")],
    },
    # ---------------------------------------------------------------- AULA 3
    {
        "n": 3,
        "titulo": "Tengo que, hay que: obrigações",
        "lead": "Tener que para a obrigação de alguém, hay que para a regra de todos. E «no tener que» não é proibição.",
        "historia": [
            fill("Regra do coworking: ___ que reservar la sala con un día de anticipación.", ["hay", "Hay"], "Regra geral, para todos: hay que."),
            fill("Hoy yo ___ que terminar la propuesta.", ["tengo"]),
            fill("El cliente ___ que traer una identificación.", ["tiene"], "Uma pessoa específica: tiene que."),
            mc("«Não é preciso pagar» (para ninguém):", ["No hay que pagar.", "No tiene que pagar.", "No se tiene pagar."], 0),
            mc("A Lucía diz à Camila: «No tienes que venir mañana». Isso significa:", ["que não é necessário, ela pode ir se quiser", "que é proibido ir", "que ela tem que vir amanhã"], 0, "«No tener que» = não precisa. Para proibir: «no se puede», «está prohibido»."),
            corr("Corrija (é uma regra para todos): «Tiene que llegar temprano».", ["Hay que llegar temprano"], "Sem sujeito, regra geral: hay que."),
            mc("Ouça a Lucía. O que é preciso fazer com um dia de antecedência?", ["reservar a sala", "registrar o visitante", "pagar a sala"], 0,
               "«Hay que reservar la sala con un día de anticipación.»", audio="Hay que reservar la sala con un día de anticipación. Y usted tiene que registrar al visitante en la recepción.", voz="co"),
        ],
        "trabalho": [
            mc("«É preciso reservar a sala» (regra da empresa):", ["Hay que reservar la sala.", "Tiene que reservar la sala.", "Es preciso de reservar la sala."], 0),
            fill("«Preciso falar com o diretor»: ___ que hablar con el director.", ["Tengo", "tengo"]),
            mc("«Não é preciso imprimir o contrato»:", ["No hay que imprimir el contrato.", "No hay imprimir el contrato.", "No tienes imprimir el contrato."], 0),
            match("Tengo que ou hay que?", [["En el metro ___ validar la tarjeta.", "hay que"], ["Hoy yo ___ terminar un informe.", "tengo que"], ["Mi jefe ___ firmar el contrato.", "tiene que"]], "Alguém específico: tener que. Todos: hay que."),
            vf("Na regra «hay que entregar el informe los viernes», alguém específico está sendo cobrado.", False, "«Hay que» não diz quem: vale para todos."),
        ],
        "missao": ("A sua lista de amanhã", "Escreva a sua lista de tarefas de amanhã em espanhol, com «tengo que». Depois, escreva três regras da sua casa ou do seu prédio com «hay que»."),
        "prof": ("As regras do projeto", "Escreva as regras de um projeto para uma equipe nova: o que todos precisam fazer (hay que) e o que cada área precisa entregar (tiene que, tienen que)."),
        "entrega": "texto",
        "ficha": tabela(["Quero dizer", "Use", "Exemplo"], [["alguém específico precisa", "tener que + infinitivo", "Tengo que llamar al cliente."], ["é preciso, para todos", "hay que + infinitivo", "Hay que llegar temprano."], ["não é preciso (alguém)", "no tener que", "No tienes que venir mañana."], ["não é preciso (geral)", "no hay que", "No hay que pagar."]])
        + '<p class="nota">«No tener que» não é proibição: é «não precisa». Para proibir: «no se puede», «está prohibido». «Deber» chega no Módulo 8, junto com os conselhos.</p>',
        "banco": ["tener que", "hay que", "no hay que", "no se puede", "con anticipación", "registrar", "el visitante", "la identificación", "la propuesta", "firmar", "validar la tarjeta"],
        "erros": [("tiene que (para regra geral)", "hay que"), ("yo hay que", "yo tengo que"), ("no tienes que (lido como proibição)", "no se puede")],
    },
    # ---------------------------------------------------------------- AULA 4
    {
        "n": 4,
        "titulo": "¿Quedamos?: combinar encontros",
        "lead": "Quedar para combinar, para dizer onde fica e como fica a roupa; quedarse para ficar. E «combinar», o falso amigo.",
        "historia": [
            mc("«Vamos combinar no domingo?»", ["¿Quedamos el domingo?", "¿Combinamos el domingo?", "¿Quedamos domingo?"], 0, "Combinar encontro é «quedar». E o dia leva artigo."),
            mc("«O bar fica em frente ao parque»:", ["El bar queda enfrente del parque.", "El bar fica enfrente del parque.", "El bar se queda enfrente del parque."], 0, "Localização: quedar (ou estar)."),
            fill("«Fico em casa»: Me ___ en casa.", ["quedo"], "Permanecer: quedarse."),
            mc("O Diego propõe às cinco; você prefere às seis:", ["Mejor a las seis.", "Peor a las seis.", "Más a las seis."], 0),
            mc("Para confirmar o combinado:", ["Quedamos así.", "Combinado así.", "Fica assim."], 0),
            mc("«Combinar», em espanhol, quer dizer:", ["juntar ou harmonizar coisas (cores, ingredientes)", "marcar um encontro", "fazer um acordo de preço"], 0, "Para marcar encontro: quedar."),
            mc("Ouça. A que horas eles combinaram?", ["às seis", "às cinco", "às sete"], 0, "«Va, quedamos a las seis. Nos vemos allá.»", audio="Va, quedamos a las seis. Nos vemos allá.", voz="mx2"),
        ],
        "trabalho": [
            corr("Corrija: «Combinamos a las tres con el cliente».", ["Quedamos a las tres con el cliente"], "Marcar horário: quedar."),
            mc("«Fica bom para o senhor na terça?»", ["¿Le viene bien el martes?", "¿Le queda bueno el martes?", "¿Le fica bien el martes?"], 0, "«¿Te viene bien?» / «¿Le viene bien?»: fica bom para você?"),
            fill("«Onde fica o escritório de vocês?»: ¿Dónde ___ su oficina?", ["queda", "está"]),
            order("Monte a resposta ao cliente chileno:", "Mejor el jueves a las diez, ¿le parece?", "Ajustar e devolver a pergunta, com usted."),
            match("Ligue cada uso de «quedar» ao sentido:", [["Quedamos a las seis.", "combinar encontro"], ["La oficina queda en Polanco.", "localização"], ["La chaqueta me queda grande.", "como fica a roupa"], ["Me quedo en el hotel.", "permanecer"]], "Os quatro sentidos da aula."),
        ],
        "missao": ("Um café no sábado", "Escreva para um amigo (de verdade ou imaginário) combinando um café no sábado: proponha dia, hora e lugar, ajuste uma vez e confirme. Esta é a Missão de destaque do módulo: ela volta no Checkpoint."),
        "prof": ("A call com o Chile", "Escreva a troca de mensagens para combinar uma videochamada com um cliente do Chile: proponha, receba um ajuste e confirme, sempre com usted."),
        "entrega": "texto",
        "ficha": tabela(["Sentido", "Exemplo", "Português"], [["combinar encontro", "¿Quedamos el domingo? · Quedamos a las seis.", "vamos combinar? · combinamos às seis"], ["localização", "El bar queda enfrente del parque.", "o bar fica em frente ao parque"], ["como fica a roupa", "Me queda grande.", "ficou grande"], ["quedarse: permanecer", "Me quedo en casa.", "fico em casa"]])
        + '<div class="card"><p class="k">Propor, ajustar, confirmar</p><p style="margin:0"><span class="es">¿Te parece…? · ¿Qué tal el sábado? · ¿Te viene bien a las seis?</span> → <span class="es">Mejor a las seis. · ¿Y si quedamos en el centro?</span> → <span class="es">Quedamos así. · Nos vemos allá.</span> No México, «¿va?» e «¡va!» são o «combinado?».</p></div>',
        "banco": ["¿quedamos?", "quedar a las…", "quedar en…", "queda enfrente", "quedarse", "¿te parece…?", "¿te viene bien…?", "mejor…", "quedamos así", "nos vemos allá", "¿va? · ¡va! (México)", "el partido", "combinar (juntar)"],
        "erros": [("combinamos a las seis", "quedamos a las seis"), ("¿dónde fica?", "¿dónde queda?"), ("me fico en casa", "me quedo en casa")],
    },
    # ---------------------------------------------------------------- AULA 5
    {
        "n": 5,
        "titulo": "Convidar, aceitar e recusar com educação",
        "lead": "A recusa em três partes, o «te invito» que significa «eu pago» e o «qué pena con usted» dos colombianos.",
        "historia": [
            mc("«Você gostaria de vir?»", ["¿Te gustaría venir?", "¿Te gustarías venir?", "¿Gustarías venir?"], 0),
            mc("O Diego diz: «Te invito un café». Isso significa:", ["que ele paga o café", "que vão dividir a conta", "que você paga"], 0, "Na maior parte dos países hispânicos, «te invito» = eu pago."),
            mc("Qual recusa soa mais natural e educada?", ["¡Qué amable! Me encantaría, pero no puedo. ¿Lo dejamos para otro día?", "No puedo.", "No, gracias, no quiero."], 0, "Agradecer, dar o motivo e abrir uma porta."),
            fill("«Convidar» em espanhol: ___", ["invitar"]),
            fill("Muchas gracias por la ___.", ["invitación"]),
            order("Monte a recusa da Camila:", "Me encantaría, pero el sábado no puedo: voy a estar en Oaxaca.", "Valorizar o convite e dar o motivo, curto."),
            mc("Ouça o Martín. Para o que ele convida a Camila?", ["um asado na casa dele no sábado", "um café na sexta", "um jogo de futebol no domingo"], 0,
               "«El sábado hago un asado en mi casa.»", audio="Camila, el sábado hago un asado en mi casa. ¿Te gustaría venir?", voz="ar_m"),
        ],
        "trabalho": [
            mc("Um cliente convida você para um almoço. Para aceitar com elegância:", ["Sería un placer.", "Sería un placero.", "Es un placer de ir."], 0),
            fill("«Infelizmente não posso, tenho outra reunião»: ___ no puedo, tengo otra reunión.", ["Lamentablemente", "lamentablemente"]),
            mc("Na Colômbia, a Lucía diz: «Qué pena con usted, llegué tarde». O que ela está fazendo?", ["pedindo desculpas, com educação", "dizendo que sente pena de você", "reclamando de você"], 0, "Na Colômbia, «qué pena con usted» é um pedido de desculpas educado."),
            match("Ordene a recusa elegante:", [["Parte 1", "¡Qué amable, muchas gracias!"], ["Parte 2", "El jueves tengo una reunión con dirección."], ["Parte 3", "¿Le parece si lo dejamos para la próxima semana?"]], "Agradecer, motivo, outra data."),
            vf("Num almoço de negócios no México, se você disser «yo invito», está oferecendo pagar a conta.", True, "Quem diz «te invito» ou «yo invito» paga."),
        ],
        "missao": ("Dois convites, duas respostas", "Escreva dois convites e duas respostas: uma aceitando e outra recusando em três partes. Poste a recusa na comunidade; os colegas respondem como se fossem quem convidou."),
        "prof": ("O almoço que não dá", "Um cliente argentino convida você para um almoço no mesmo horário de uma reunião interna. Escreva a recusa em três partes, com usted, propondo outra data."),
        "entrega": "texto",
        "ficha": tabela(["Para", "Frases"], [["convidar", "¿Quieres venir a…? · ¿Te gustaría…? · Te invito a…"], ["aceitar", "¡Claro! · ¡Me encantaría! · ¡Con mucho gusto! · ¡Acepto!"], ["recusar", "¡Qué amable! Me encantaría, pero no puedo: tengo… · ¿Lo dejamos para otro día?"], ["agradecer", "Gracias por la invitación."]])
        + '<div class="card"><p class="k">A recusa em três partes</p><p style="margin:0">1. Agradeça ou valorize o convite. 2. Diga o motivo, curto. 3. Abra uma porta: «¿lo dejamos para otro día?». Um «no puedo» seco, sozinho, soa frio em espanhol.</p></div>'
        + '<p class="nota">«Te invito» = eu pago. «Sería un placer» e «lamentablemente» entram como frases prontas; o condicional é estudado no Módulo 8.</p>',
        "banco": ["¿te gustaría…?", "te invito a…", "¡me encantaría!", "¡con mucho gusto!", "¡qué amable!", "no puedo", "lo dejamos para otro día", "gracias por la invitación", "¡qué pena!", "qué pena con usted (Colômbia)", "sería un placer", "lamentablemente", "el asado", "el cumpleaños"],
        "erros": [("convidar", "invitar"), ("no va a dar", "no puedo, lo siento"), ("no puedo (seco, sozinho)", "¡qué amable! Me encantaría, pero no puedo…")],
    },
]
