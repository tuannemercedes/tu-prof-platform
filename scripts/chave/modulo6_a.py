"""Espanhol Chave · Módulo 6 · aulas 1 a 5 (roteiro de 29/11/2026)."""
from base import corr, fill, match, mc, multi, order, vf
from gerar import tabela

AULAS_A = [
    # ---------------------------------------------------------------- AULA 1
    {
        "n": 1,
        "titulo": "Cuando era niña: o pretérito imperfecto",
        "lead": "O passado das descrições: o tempo mais regular do espanhol, os três irregulares e os acentos que o brasileiro esquece.",
        "historia": [
            fill("Camila ___ (vivir) en Belo Horizonte.", ["vivía"]),
            mc("Su padre ___ en un banco. (trabajar)", ["trabajaba", "trabajava", "trabajó"], 0, "O espanhol escreve com B: trabajaba."),
            fill("Camila ___ (ser) muy tímida.", ["era"]),
            fill("Nosotros ___ (ir) a la casa de los abuelos.", ["íbamos"], "Ir: iba, ibas, iba, íbamos, iban."),
            fill("Su abuela ___ (hacer) pão de queijo.", ["hacía"]),
            mc("«Quando eu tinha dez anos»:", ["Cuando tenía diez años", "Cuando tuve diez años", "Cuando tenia diez años"], 0, "Idade no passado: sempre imperfecto, com acento."),
            mc("Ouça a Camila. O que ela fazia nos fins de semana?", ["ia à casa dos avós", "desenhava na escola", "trabalhava no banco"], 0,
               "«Íbamos a la casa de mis abuelos.»", audio="Íbamos a la casa de mis abuelos. Mi abuela hacía pão de queijo y nosotros veíamos la tele con mi abuelo.", voz="mx"),
        ],
        "trabalho": [
            fill("«Antes eu trabalhava numa consultoria» → Antes ___ en una consultoría.", ["trabajaba"]),
            fill("«A empresa tinha 50 funcionários» → La empresa ___ 50 empleados.", ["tenía"]),
            mc("«Nós éramos uma equipe pequena»:", ["Éramos un equipo pequeño.", "Eramos un equipo pequeño.", "Fuimos un equipo pequeño."], 0, "Éramos, com acento."),
            corr("Corrija: «En mi primer trabajo, ganava poco pero aprendía mucho».", ["En mi primer trabajo, ganaba poco pero aprendía mucho"], "B, não V: ganaba."),
            match("Ligue o infinitivo à forma «yo» do imperfecto:", [["ser", "era"], ["ir", "iba"], ["ver", "veía"], ["tener", "tenía"]]),
        ],
        "missao": ("Como era a minha vida", "Escolha uma foto sua de infância, se quiser, e escreva seis frases sobre como era a sua vida nessa época: onde morava, com quem, como você era, o que gostava de fazer e o que fazia nos fins de semana."),
        "prof": ("O meu primeiro emprego", "Descreva o seu primeiro emprego como era: «En mi primer trabajo, trabajaba en…, tenía un jefe que…, mi equipo era…, ganaba poco pero aprendía mucho»."),
        "entrega": "texto",
        "ficha": tabela(["Pessoa", "-ar · trabajar", "-er · tener", "-ir · vivir"], [["yo", "trabajaba", "tenía", "vivía"], ["tú", "trabajabas", "tenías", "vivías"], ["usted, él, ella", "trabajaba", "tenía", "vivía"], ["nosotros", "trabajábamos", "teníamos", "vivíamos"], ["ustedes, ellos", "trabajaban", "tenían", "vivían"]])
        + tabela(["Pessoa", "ser", "ir", "ver"], [["yo", "era", "iba", "veía"], ["tú", "eras", "ibas", "veías"], ["usted, él, ella", "era", "iba", "veía"], ["nosotros", "éramos", "íbamos", "veíamos"], ["ustedes, ellos", "eran", "iban", "veían"]])
        + '<div class="grid2"><div class="card"><p class="k">Os acentos</p><p style="margin:0">B, não V: <span class="es">trabajaba</span>. Acento no -ía: <span class="es">tenía, vivía</span>. Acento no nosotros: <span class="es">trabajábamos, éramos, íbamos</span>.</p></div>'
        + '<div class="card dark"><p class="k">Idade no passado</p><p style="margin:0"><span class="es">Cuando tenía diez años</span>, nunca «cuando tuve diez años».</p></div></div>',
        "banco": ["era · eras · éramos", "iba · íbamos", "veía", "trabajaba", "tenía", "vivía", "cuando era niño, -a", "de pequeño, -a", "a los diez años", "en aquella época", "tímido, -a", "dibujar", "los abuelos"],
        "erros": [("trabajava", "trabajaba"), ("tenia · ibamos", "tenía · íbamos"), ("cuando tuve diez años", "cuando tenía diez años")],
    },
    # ---------------------------------------------------------------- AULA 2
    {
        "n": 2,
        "titulo": "Antes e agora: hábitos do passado",
        "lead": "Había para o que existia, soler para os costumes, ya no para o que mudou. E o «tinha» de existência do português.",
        "historia": [
            mc("Antes aquí ___ una panadería.", ["había", "tenía", "habían"], 0, "Existência: había. «Tenía» é posse."),
            mc("Enfrente ___ muchos árboles.", ["había", "habían", "hubieron"], 0, "Había serve para singular e plural."),
            fill("La gente ___ pasear por el parque los domingos. (soler)", ["solía"]),
            fill("Antes ___ a todas partes en tranvía. (ir, nosotros)", ["íbamos"]),
            mc("___ vivo aquí, pero vengo todos los días.", ["Ya no", "Todavía", "Ya"], 0, "Ya no = não mais."),
            mc("«¡Qué va!» significa:", ["que nada!, imagina!", "vamos embora", "o que vai acontecer?"], 0),
            mc("Ouça o Don Alberto. O que havia em frente à padaria?", ["um cinema", "um parque", "um supermercado"], 0,
               "«Antes aquí había una panadería, y enfrente había un cine.»", audio="Muy diferente, señorita. Antes aquí había una panadería, y enfrente había un cine.", voz="mx_m2"),
        ],
        "trabalho": [
            corr("Corrija: «Antes tenía tres reuniones por semana en la empresa» (existência).", ["Antes había tres reuniones por semana en la empresa"]),
            mc("«Costumávamos enviar o relatório na sexta»:", ["Solíamos enviar el informe los viernes.", "Solíamos enviábamos el informe los viernes.", "Costumbrábamos enviar el informe los viernes."], 0, "Soler + infinitivo."),
            fill("«Não usamos mais esse sistema» → ___ no usamos ese sistema.", ["Ya"]),
            order("Monte a comparação para a apresentação:", "Antes trabajábamos en la oficina, ahora trabajamos desde casa.", "Antes / ahora: imperfecto e presente."),
            mc("Para hábitos no passado, além de «solía», basta:", ["o imperfecto: los viernes enviábamos el informe", "o indefinido: los viernes enviamos", "o futuro"], 0),
        ],
        "missao": ("Um lugar que mudou", "Tire duas fotos, ou procure duas imagens, de um lugar da sua cidade que mudou muito. Escreva cinco frases de antes e cinco de agora, com había, solía e ya no."),
        "prof": ("A empresa antes e agora", "Compare a sua empresa ou o seu setor antes e agora: «Antes había reuniones presenciales todos los días; ahora solemos…; ya no usamos…». Esse antes e depois aparece muito em apresentações de mudança e de resultados."),
        "entrega": "texto",
        "ficha": tabela(["Antes", "Agora"], [["Antes trabajaba en la oficina.", "Ahora trabajo desde casa."], ["Solía ir en metro.", "Ya no voy en metro: voy en bici."], ["Había un cine.", "Hay un supermercado."], ["Nunca desayunaba.", "Ahora desayuno todos los días."]])
        + '<div class="grid2"><div class="card dark"><p class="k">«Tinha» de existência</p><p style="margin:0">«Antes tinha uma padaria aqui» → <span class="es">Antes aquí había una panadería</span>. «Tenía» é só posse: <span class="es">mi abuelo tenía un coche</span>.</p></div>'
        + '<div class="card"><p class="k">Soler + infinitivo</p><p style="margin:0">Presente: <span class="es">suelo, sueles, suele, solemos, suelen</span>. Passado: <span class="es">solía, solías, solía, solíamos, solían</span>.</p></div></div>',
        "banco": ["había", "soler + infinitivo", "suelo · solía", "antes · ahora", "ya no", "la panadería", "el cine", "el tranvía", "a pie", "a todas horas", "¡qué va!", "pasear", "el tráfico"],
        "erros": [("tenía una panadería (existência)", "había una panadería"), ("habían muchos coches", "había muchos coches"), ("solía iba", "solía ir")],
    },
    # ---------------------------------------------------------------- AULA 3
    {
        "n": 3,
        "titulo": "Cenário e ação: imperfecto ou indefinido",
        "lead": "Uma história é um filme: o imperfecto monta o cenário, o indefinido conta a ação. E a fórmula «estaba + gerúndio + cuando».",
        "historia": [
            mc("___ octubre y ___ muchísimo.", ["Era · llovía", "Fue · llovió", "Era · llovió"], 0, "Descrição do cenário: imperfecto."),
            fill("Ese día no ___ (haber) internet en mi edificio.", ["había"]),
            mc("___ caminando por esta calle cuando ___ el letrero.", ["Estaba · vi", "Estuve · veía", "Estaba · veía"], 0, "Cenário em andamento + ação que interrompe."),
            fill("Lucía ___ (estar) en la recepción.", ["estaba"]),
            mc("Ese mismo día ___ el contrato.", ["firmé", "firmaba", "firmo"], 0, "Fato único, concluído: indefinido."),
            mc("«Mientras» pede:", ["imperfecto", "indefinido", "futuro"], 0, "Mientras buscaba un café…"),
            mc("Ouça o Diego. Por que ele saiu de casa naquele dia?", ["não tinha internet no prédio", "queria conhecer o Casa Común", "tinha uma reunião"], 0,
               "«Ese día no había internet en mi edificio.»", audio="Fue hace seis años. Era octubre y llovía muchísimo. Yo trabajaba en casa, pero ese día no había internet en mi edificio.", voz="mx2"),
        ],
        "trabalho": [
            mc("«Eu estava numa reunião quando o cliente ligou»:", ["Estaba en una reunión cuando llamó el cliente.", "Estuve en una reunión cuando llamaba el cliente.", "Estaba en una reunión cuando llamaba el cliente."], 0),
            fill("«O sistema não funcionava, então chamamos o suporte» → El sistema no ___, así que llamamos al soporte.", ["funcionaba"]),
            mc("«Enquanto revisávamos o contrato, encontramos um erro»:", ["Mientras revisábamos el contrato, encontramos un error.", "Mientras revisamos el contrato, encontrábamos un error.", "Mientras revisábamos el contrato, encontrábamos un error."], 0),
            vf("«Fue un día increíble» avalia o dia inteiro, já terminado.", True, "«Era un día increíble» descreveria o cenário de algo que vai acontecer."),
            order("Monte a frase:", "Buscaba algo nuevo y un día vi el anuncio.", "Cenário (buscaba) + ação (vi)."),
        ],
        "missao": ("Como eu conheci…", "Grave um áudio de um minuto contando como você conheceu alguém importante na sua vida ou como chegou ao lugar onde trabalha hoje. Primeiro o cenário, depois os fatos, com pelo menos uma frase «estaba… cuando…»."),
        "prof": ("Como consegui o meu emprego", "Conte como você conseguiu o seu emprego atual: «Trabajaba en…, buscaba algo nuevo y un día vi el anuncio…»."),
        "entrega": "audio",
        "ficha": tabela(["Imperfecto · cenário", "Indefinido · ação"], [["descrição: Era octubre. Llovía.", "fato concluído: Vi el letrero."], ["ação em andamento: Estaba caminando.", "ação que interrompe: …cuando vi el letrero."], ["situação: No había internet.", "sequência de fatos: Entré, hablé y firmé."], ["hábito: Trabajaba en casa.", "acontecimento único: Ese día firmé."]])
        + '<div class="grid2"><div class="card dark"><p class="k">A fórmula do módulo</p><p style="margin:0"><span class="es">Estaba + gerúndio + cuando + indefinido</span>: Estaba caminando cuando vi el letrero.</p></div>'
        + '<div class="card"><p class="k">Mientras · de repente</p><p style="margin:0"><span class="es">mientras buscaba un café</span> (cenário) · <span class="es">de repente, vi el letrero</span> (ação)</p></div></div>',
        "banco": ["estaba + gerundio", "cuando + indefinido", "mientras + imperfecto", "ese día", "ese mismo día", "el letrero", "enseñar el espacio", "y aquí sigo", "despedirse", "así que"],
        "erros": [("estuve caminando cuando vi", "estaba caminando cuando vi"), ("mientras busqué", "mientras buscaba")],
    },
]
