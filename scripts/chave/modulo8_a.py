"""Espanhol Chave · Módulo 8 · aulas 1 a 3 (roteiro de 07/12/2026). Fecha a Ampliação."""
from base import corr, fill, match, mc, multi, order, vf
from gerar import tabela

AULAS_A = [
    # ---------------------------------------------------------------- AULA 1
    {
        "n": 1,
        "titulo": "Creo que: dar opinião",
        "lead": "Dar e pedir opinião na conversa e na reunião, sem traduzir o «achar». E a fórmula: opinião + porque + dado.",
        "historia": [
            fill("Diego, ¿qué ___? (opinar)", ["opinas"]),
            mc("Yo ___ que Polanco es la mejor opción.", ["creo", "hallo", "acho"], 0, "«Hallar» é encontrar e quase não se usa na fala."),
            fill("¿Y a ti, Camila, qué te ___?", ["parece"]),
            fill("A mi modo de ___, la Roma tiene más sentido.", ["ver"]),
            mc("Me ___ caros los precios.", ["parecen", "parece", "parezco"], 0, "Como o gustar: concorda com a coisa."),
            mc("«Acho que sim»:", ["Creo que sí.", "Hallo que sí.", "Acho que sí."], 0),
            mc("Ouça a Camila. Por que ela prefere a Roma?", ["fica perto do Casa Común e a equipe é jovem", "é mais barata que Polanco", "é a zona dos grandes clientes"], 0,
               "«Está cerca de aquí y el equipo es joven.»", audio="A mi modo de ver, la Roma tiene más sentido. Está cerca de aquí y el equipo es joven.", voz="mx"),
        ],
        "trabalho": [
            fill("«Na minha opinião, o prazo é curto» → En mi ___, el plazo es corto.", ["opinión"]),
            fill("«O que você acha da proposta?» → ¿Qué te ___ la propuesta?", ["parece"]),
            mc("«Não acho o relatório» (não encontro):", ["No encuentro el informe.", "No creo el informe.", "No hallo que el informe."], 0),
            mc("Numa reunião, a opinião mais convincente:", ["Creo que la Roma es mejor porque el alquiler es más bajo y el equipo puede venir en metro.", "Creo que la Roma es mejor.", "La Roma, ¿no?"], 0, "Opinião + porque + dado."),
            mc("«Faz sentido»:", ["Tiene sentido.", "Hace sentido.", "Es sentido."], 0, "«Hacer sentido» soa a tradução do inglês."),
        ],
        "missao": ("A minha opinião", "Escolha um tema atual da sua cidade ou do seu país e grave um áudio de um minuto com a sua opinião e dois motivos. Use três estruturas diferentes de opinião."),
        "prof": ("A opinião na reunião", "Dê a sua opinião, como numa reunião, sobre uma decisão real da sua área: uma ferramenta nova, uma mudança de processo, um fornecedor. Comece com «a mi modo de ver» ou «desde mi punto de vista»."),
        "entrega": "audio",
        "ficha": tabela(["Para", "Estruturas"], [["dar opinião, na conversa", "creo que · pienso que · me parece que · para mí"], ["dar opinião, em reunião", "en mi opinión · a mi modo de ver · desde mi punto de vista · considero que"], ["pedir opinião", "¿qué opinas de…? · ¿qué te parece…? · ¿tú qué crees? · ¿cuál es tu opinión?"], ["avaliar rapidamente", "me parece bien · me parece justo · me parece una buena idea"]])
        + '<div class="grid2"><div class="card dark"><p class="k">Achar = creer / encontrar</p><p style="margin:0">Opinião: <span class="es">creo que, me parece que</span>. Objeto: <span class="es">no encuentro las llaves</span>. Nunca «hallo que».</p></div>'
        + '<div class="card"><p class="k">A fórmula</p><p style="margin:0">Opinião + porque + dado: <span class="es">creo que la Roma es mejor porque el alquiler es más bajo</span>.</p></div></div>',
        "banco": ["creo que", "me parece que", "para mí", "en mi opinión", "a mi modo de ver", "desde mi punto de vista", "considero que", "¿qué opinas de…?", "¿qué te parece?", "¿tú qué crees?", "me parece justo", "tiene sentido"],
        "erros": [("hallo que", "creo que"), ("me parece bien los precios", "me parecen bien los precios"), ("hace sentido", "tiene sentido")],
    },
    # ---------------------------------------------------------------- AULA 2
    {
        "n": 2,
        "titulo": "Estoy de acuerdo, no del todo: concordar e discordar",
        "lead": "Quatro graus de concordância, a ordem que evita atrito (reconhecer, discordar, motivo) e o tom por país.",
        "historia": [
            mc("Yo ___ de acuerdo con Diego.", ["estoy", "soy", "tengo"], 0),
            fill("___ tu punto, Martín, pero yo no lo veo así.", ["Entiendo", "entiendo"]),
            fill("En eso ___ razón Camila.", ["tiene"]),
            fill("No estoy ___ todo de acuerdo con ella.", ["del"]),
            mc("«Ou seja»:", ["o sea", "o seja", "es decir que sí"], 0),
            mc("«Concordo com você»:", ["Estoy de acuerdo contigo.", "Estoy de acuerdo con tigo.", "Soy de acuerdo contigo."], 0),
            mc("Ouça o Martín. Segundo ele, a escolha depende de quê?", ["do orçamento", "do Diego", "do metrô"], 0,
               "«Que depende del presupuesto. ¿Cuánto quiere gastar Javier?»", audio="Que depende del presupuesto. ¿Cuánto quiere gastar Javier?", voz="ar_m"),
        ],
        "trabalho": [
            mc("«Concordo em parte com a proposta»:", ["Estoy de acuerdo en parte con la propuesta.", "Concuerdo parte la propuesta.", "Soy de acuerdo en parte."], 0),
            mc("«Entendo seu ponto, mas vejo de outra forma»:", ["Entiendo tu punto, pero lo veo de otra manera.", "Entiendo tu punto, pero veo de otra forma eso no.", "Comprendo tu punto, pero no."], 0),
            fill("«Eu também não concordo» → Yo ___ estoy de acuerdo.", ["tampoco"]),
            match("Ligue a frase ao grau:", [["tienes razón", "concordar"], ["no del todo", "concordar em parte"], ["yo no lo veo así", "discordar com suavidade"], ["para nada", "discordar com firmeza"]]),
            order("Monte a resposta ao diretor:", "Entiendo su punto, pero no estoy de acuerdo, porque el plazo es muy corto.", "Reconhecer, discordar, motivo."),
        ],
        "missao": ("Concordar e discordar dos colegas", "Na comunidade, ouça a Missão da Aula 1 de dois colegas e responda em áudio: concorde em parte com um e discorde com educação do outro, sempre com um motivo."),
        "prof": ("Discordar do diretor", "Escreva como você discordaria, com respeito, de um diretor que propõe cortar o orçamento do seu projeto pela metade: reconheça, discorde, dê dois motivos e proponha uma alternativa."),
        "entrega": "audio_texto",
        "ficha": tabela(["Grau", "Estruturas"], [["concordar", "estoy de acuerdo (contigo, con usted) · tienes razón · exacto · eso es · claro"], ["concordar em parte", "en parte sí · no del todo · depende · sí, pero… · en eso tienes razón, pero…"], ["discordar com suavidade", "entiendo tu punto, pero… · yo no lo veo así · no estoy muy seguro · yo lo veo de otra manera"], ["discordar com firmeza", "no estoy de acuerdo · no tiene sentido · para nada"]])
        + '<div class="grid2"><div class="card dark"><p class="k">A ordem que evita atrito</p><p style="margin:0">Reconheça, discorde, dê um motivo: <span class="es">Entiendo tu punto, pero yo no lo veo así, porque…</span></p></div>'
        + '<div class="card"><p class="k">O tom</p><p style="margin:0">Em geral, na América Latina um «no» seco soa mais duro do que no Brasil; com a Espanha, a conversa tende a ser mais direta.</p></div></div>',
        "banco": ["estoy de acuerdo", "contigo", "tienes razón", "en parte", "no del todo", "depende", "entiendo tu punto", "yo no lo veo así", "para nada", "o sea", "dar imagen", "el presupuesto"],
        "erros": [("soy de acuerdo", "estoy de acuerdo"), ("con tigo", "contigo"), ("yo también no", "yo tampoco")],
    },
    # ---------------------------------------------------------------- AULA 3
    {
        "n": 3,
        "titulo": "O subjuntivo sem medo: como se forma",
        "lead": "Você já usava o subjuntivo: é a forma do imperativo negativo. A regra a partir do «yo» e os seis verbos de memória.",
        "historia": [
            fill("Quiero que ___ (visitar, tú) las tres oficinas.", ["visites"]),
            mc("Es importante que ___ con Camila. (ir, tú)", ["vayas", "vas", "vaias"], 0),
            fill("Necesito que me ___ (mandar, tú) fotos y precios.", ["mandes"]),
            fill("Ojalá ___ (tener, nosotros) una decisión antes del viernes.", ["tengamos"]),
            fill("Subjuntivo de «ser» (él):", ["sea"]),
            mc("Subjuntivo de «llegar» (yo):", ["llegue", "llege", "llega"], 0, "O G vira GU para manter o som."),
            mc("Ouça a Renata ler o e-mail. O que o Javier quer receber?", ["fotos e preços", "um contrato assinado", "uma visita a Madri"], 0,
               "«Necesito que me mandes fotos y precios.»", audio="Quiero que visites las tres oficinas esta semana. Es importante que vayas con Camila y que hables con los dueños. Necesito que me mandes fotos y precios.", voz="mx_f2"),
        ],
        "trabalho": [
            fill("«Quero que você revise o contrato» → Quiero que ___ el contrato.", ["revises"]),
            fill("«É importante que a equipe saiba» → Es importante que el equipo ___.", ["sepa"]),
            fill("«Preciso que vocês estejam na reunião» → Necesito que ___ en la reunión.", ["estén"]),
            match("Ligue o infinitivo ao subjuntivo (yo):", [["hacer", "haga"], ["tener", "tenga"], ["decir", "diga"], ["poner", "ponga"]]),
            multi("Marque os seis verbos que não seguem a regra da forma «yo»:", ["ser → sea", "estar → esté", "ir → vaya", "haber → haya", "saber → sepa", "dar → dé", "hacer → haga"], [0, 1, 2, 3, 4, 5], "«Hacer → haga» segue a regra: hago → haga."),
        ],
        "missao": ("O meu quadro do subjuntivo", "Monte o seu quadro do subjuntivo: dez verbos que você mais usa no trabalho, com as cinco pessoas. Depois escreva cinco frases com «quiero que» sobre o que você quer que aconteça nesta semana."),
        "prof": ("Os subjuntivos de um e-mail", "Releia um e-mail que você recebeu de um gestor ou cliente em português e marque os subjuntivos («peço que envie», «é importante que confirme»). Traduza três dessas frases para o espanhol."),
        "entrega": "texto",
        "ficha": tabela(["Pessoa", "trabajar", "comer", "vivir", "hacer (hago)", "tener (tengo)"], [["yo", "trabaje", "coma", "viva", "haga", "tenga"], ["tú", "trabajes", "comas", "vivas", "hagas", "tengas"], ["usted, él, ella", "trabaje", "coma", "viva", "haga", "tenga"], ["nosotros", "trabajemos", "comamos", "vivamos", "hagamos", "tengamos"], ["ustedes, ellos", "trabajen", "coman", "vivan", "hagan", "tengan"]])
        + tabela(["ser", "estar", "ir", "haber", "saber", "dar"], [["sea", "esté", "vaya", "haya", "sepa", "dé"]])
        + '<div class="grid2"><div class="card dark"><p class="k">A ideia geral</p><p style="margin:0">O indicativo afirma fatos. O subjuntivo aparece com desejo, necessidade, dúvida ou emoção. Quase sempre depois de «que».</p></div>'
        + '<div class="card"><p class="k">A formação</p><p style="margin:0">Forma «yo» sem a -o, trocando a vogal: -ar ganha E; -er e -ir ganham A. <span class="es">pensar → piense · poder → pueda · buscar → busque · empezar → empiece</span></p></div></div>',
        "banco": ["trabaje", "coma", "viva", "haga", "tenga", "diga", "ponga", "sea", "esté", "vaya", "haya", "sepa", "dé", "pueda", "busque", "llegue"],
        "erros": [("hacas · tenen", "hagas · tengan"), ("esta (subjuntivo)", "esté"), ("llege", "llegue")],
    },
]
