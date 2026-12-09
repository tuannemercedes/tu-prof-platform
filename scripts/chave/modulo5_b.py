"""Espanhol Chave · Módulo 5 · aulas 7 a 10 (roteiro de 28/11/2026)."""
from base import corr, fill, match, mc, multi, order, vf
from gerar import tabela

AULAS_B = [
    # ---------------------------------------------------------------- AULA 7
    {
        "n": 7,
        "titulo": "Narrar uma viagem: do voo à volta",
        "lead": "As quatro partes de uma viagem, os verbos que confundem o brasileiro (quedarse, conocer, tardar) e o falso amigo «largo».",
        "historia": [
            fill("El vuelo salió con dos horas de ___.", ["retraso"]),
            mc("Nos ___ en un hotel pequeño en el centro.", ["quedamos", "ficamos", "quedemos"], 0, "Quedarse = ficar hospedado."),
            fill("___ la ciudad a pie. (recorrer, nosotros)", ["Recorrimos", "recorrimos"]),
            mc("«Conhecemos muita gente»:", ["Conocimos a mucha gente.", "Conocimos mucha gente.", "Conocemos a mucha gente."], 0, "Conocer + pessoa pede o «a»."),
            mc("«Demoramos seis horas de ônibus»:", ["Tardamos seis horas en autobús.", "Demoramos seis horas en autobús.", "Tardemos seis horas en autobús."], 0, "Tardar = demorar."),
            mc("«Como foi?», para Don Alberto:", ["¿Cómo le fue?", "¿Cómo te fue?", "¿Cómo fue usted?"], 0, "Com usted: le. Resposta: me fue muy bien."),
            mc("Ouça a Camila. Como elas voltaram de Oaxaca?", ["de ônibus, à noite", "de avião, de manhã", "de carro, com o Diego"], 0,
               "«En autobús, de noche. Tardamos seis horas, pero aprovechamos para dormir.»", audio="En autobús, de noche. Tardamos seis horas, pero aprovechamos para dormir.", voz="mx"),
        ],
        "trabalho": [
            fill("«Fiquei dois dias em São Paulo» → Me ___ dos días en São Paulo.", ["quedé"]),
            corr("Corrija: «Conocí el nuevo director».", ["Conocí al nuevo director"], "Conocer a + el = al."),
            mc("«A reunião demorou duas horas»:", ["La reunión tardó dos horas.", "La reunión demoró dos horas en todo país.", "La reunión fue larga de dos horas."], 0, "Também vale «duró dos horas»."),
            mc("«Un viaje largo» é:", ["uma viagem longa", "uma viagem larga", "uma viagem cara"], 0, "Largo = comprido. Largo (de largura) é «ancho»."),
            order("Monte o começo do relato da viagem de trabalho:", "El vuelo salió con retraso y llegamos a Lima el jueves.", "A ida: salir, llegar, el retraso."),
        ],
        "missao": ("Uma viagem em quatro partes", "Grave um áudio de um minuto contando uma viagem que você fez, com as quatro partes: ida, hospedagem, passeio e volta. Use pelo menos quedarse, conocer e tardar."),
        "prof": ("A última viagem de trabalho", "Conte a sua última viagem de trabalho para um colega da Argentina: o voo, onde ficou, quem conheceu, o que aproveitou para fazer e como foi a volta."),
        "entrega": "audio",
        "ficha": tabela(["Parte", "Verbos e palavras", "Exemplo"], [["ida", "el vuelo · salir · llegar · el retraso · el aeropuerto", "El vuelo salió con retraso."], ["hospedagem", "quedarse · el hotel · el hostal · reservar", "Nos quedamos en el centro."], ["passeio", "recorrer · conocer · visitar · a pie · aprovechar", "Recorrimos la ciudad a pie."], ["volta", "volver · el autobús · tardar · el viaje de vuelta", "Tardamos seis horas."]])
        + '<div class="grid2"><div class="card"><p class="k">Os três que confundem</p><p style="margin:0"><span class="es">quedarse</span> = ficar (hospedado) · <span class="es">conocer a alguien</span> = conhecer alguém · <span class="es">tardar</span> = demorar</p></div>'
        + '<div class="card"><p class="k">Largo × ancho</p><p style="margin:0"><span class="es">un viaje largo</span> = uma viagem longa · <span class="es">una calle ancha</span> = uma rua larga</p></div></div>'
        + '<p class="nota">«¿Cómo te fue?» → «Me fue muy bien». «La pasamos bien» (América) = «lo pasamos bien» (Espanha).</p>',
        "banco": ["el vuelo", "el retraso", "quedarse", "recorrer", "conocer a alguien", "a pie", "aprovechar", "tardar", "la vuelta", "¿cómo te fue?", "me fue muy bien", "la pasamos bien", "¡qué barbaridad!", "largo = comprido", "ancho = largo"],
        "erros": [("ficamos en un hotel", "nos quedamos en un hotel"), ("conocí la Lucía", "conocí a Lucía"), ("demoramos seis horas", "tardamos seis horas")],
    },
    # ---------------------------------------------------------------- AULA 8
    {
        "n": 8,
        "titulo": "Hace, desde, durante: marcar o tempo",
        "lead": "Há quanto tempo, desde quando, por quanto tempo e até quando. E o verbo no presente quando a situação continua.",
        "historia": [
            fill("¿___ cuándo está con nosotros?", ["Desde", "desde"]),
            fill("Llegué a México ___ diez meses.", ["hace"], "Hace + tempo = há (quanto tempo atrás)."),
            fill("Trabajé ___ tres años en una agencia.", ["durante"]),
            mc("«El plan va hasta el 30 de noviembre»: «hasta» indica:", ["o limite", "o começo", "a duração"], 0),
            mc("«Moro aqui há dez meses»:", ["Vivo aquí desde hace diez meses.", "Viví aquí desde hace diez meses.", "Vivo aquí hay diez meses."], 0, "Continua? Presente."),
            mc("«Há quanto tempo você está no México?», o mais natural:", ["¿Cuánto tiempo llevas en México?", "¿Cuánto tiempo hay en México?", "¿Desde cuánto estás en México?"], 0, "Resposta: llevo diez meses."),
            mc("Ouça a Lucía. Até quando vai o plano novo?", ["30 de novembro do ano que vem", "1º de dezembro", "janeiro do ano que vem"], 0,
               "«Desde el primero de diciembre hasta el 30 de noviembre del próximo año.»", audio="Muy bien. El plan nuevo va desde el primero de diciembre hasta el 30 de noviembre del próximo año.", voz="co"),
        ],
        "trabalho": [
            fill("«Trabalho nesta empresa há cinco anos» → Trabajo en esta empresa desde ___ cinco años.", ["hace"]),
            mc("«Fui gerente por três anos»:", ["Fui gerente durante tres años.", "Fui gerente desde hace tres años.", "Soy gerente hace tres años."], 0),
            corr("Corrija: «Envié el contrato hay una semana».", ["Envié el contrato hace una semana"], "O «há» do português é «hace»."),
            corr("Corrija: «Trabajé aquí desde hace tres años» (e ainda trabalha).", ["Trabajo aquí desde hace tres años"], "Se continua, presente."),
            match("Ligue cada estrutura ao uso:", [["hace + tempo", "quanto tempo atrás"], ["desde + data", "ponto de partida"], ["durante + tempo", "duração fechada"], ["hasta + data", "limite"]]),
        ],
        "missao": ("A minha linha do tempo", "Escreva a sua linha do tempo em seis frases: quando nasceu, desde quando mora onde mora, há quanto tempo trabalha onde trabalha, um lugar onde viveu ou estudou durante um tempo e há quanto tempo estuda espanhol."),
        "prof": ("A minha trajetória", "Escreva o resumo da sua trajetória para um perfil em espanhol ou para responder «Cuénteme de su experiencia»: «Trabajo en… desde hace…; antes, trabajé durante… en…»."),
        "entrega": "texto",
        "ficha": tabela(["Estrutura", "Uso", "Exemplo", "Português"], [["hace + tempo", "quanto tempo atrás", "Llegué hace diez meses.", "cheguei há dez meses"], ["desde + data", "ponto de partida", "Estoy aquí desde enero.", "desde janeiro"], ["desde hace + tempo", "começou e continua", "Trabajo aquí desde hace tres años.", "trabalho aqui há três anos"], ["durante + tempo", "duração fechada", "Viví en Lima durante dos años.", "morei em Lima por dois anos"], ["hasta + data", "limite", "Trabajé hasta las ocho.", "até as oito"]])
        + '<div class="grid2"><div class="card dark"><p class="k">Continua ou terminou?</p><p style="margin:0">Continua: presente (<span class="es">trabajo aquí desde hace tres años</span>). Terminou: passado (<span class="es">trabajé allí tres años</span>).</p></div>'
        + '<div class="card"><p class="k">As três perguntas</p><p style="margin:0"><span class="es">¿Desde cuándo…? · ¿Cuánto tiempo hace que…? · ¿Cuánto tiempo llevas…?</span></p></div></div>',
        "banco": ["hace diez meses", "desde enero", "desde hace tres años", "durante dos años", "hasta el viernes", "¿desde cuándo…?", "¿cuánto tiempo hace que…?", "¿cuánto tiempo llevas…?", "llevo diez meses", "renovar", "firmar"],
        "erros": [("trabajé aquí desde hace tres años (e continua)", "trabajo aquí desde hace tres años"), ("hay diez meses", "hace diez meses"), ("por dos años", "durante dos años")],
    },
    # ---------------------------------------------------------------- AULA 9
    {
        "n": 9,
        "titulo": "Primero, luego, al final: sequenciar uma história",
        "lead": "Conectores para abrir, continuar, surpreender e fechar. E o «aí» que não existe em espanhol.",
        "historia": [
            mc("___, todo bien: llegamos temprano y nadamos. (início)", ["Al principio", "Al final", "Por fin"], 0),
            fill("Y de ___, ¡no encontré mi celular! (surpresa)", ["repente"]),
            mc("___, Camila llamó a mi número cinco veces. (ao mesmo tempo)", ["Mientras tanto", "Al día siguiente", "Primero"], 0),
            mc("«Aí voltamos correndo»:", ["Entonces volvimos corriendo.", "Ahí volvimos corriendo.", "Aí volvimos corriendo."], 0, "«Ahí» é um lugar (ali), não conector."),
            fill("«No dia seguinte» → Al día ___.", ["siguiente"]),
            mc("«Finalmente chegou!» (com alívio, depois de esperar):", ["¡Por fin llegó!", "¡Al final llegó!", "¡De repente llegó!"], 0, "Por fin = finalmente!; al final = no fim da história."),
            mc("Ouça a Valeria. Quem encontrou o celular?", ["um senhor, perto da piscina natural", "a Camila", "a própria Valeria, no restaurante"], 0,
               "«Al final, un señor lo encontró junto a la piscina natural y nos lo devolvió.»", audio="Al final, un señor lo encontró junto a la piscina natural y nos lo devolvió. Al día siguiente, le llevamos un chocolate de regalo.", voz="cl"),
        ],
        "trabalho": [
            order("Monte a frase:", "Primero revisamos los datos y después hablamos con el cliente."),
            fill("«De repente o sistema caiu» → De repente, se ___ el sistema.", ["cayó"]),
            fill("«No fim, entregamos no prazo» → Al ___, entregamos a tiempo.", ["final"]),
            corr("Corrija o relato do incidente: «Aí el servidor se cayó y aí llamamos al proveedor».", ["Entonces el servidor se cayó y luego llamamos al proveedor", "De repente el servidor se cayó y entonces llamamos al proveedor"], "Varie os conectores e tire o «aí»."),
            match("Ligue cada função ao conector:", [["abrir", "al principio"], ["surpresa", "de pronto"], ["ao mesmo tempo", "mientras tanto"], ["fechar", "finalmente"]]),
        ],
        "missao": ("Um imprevisto", "Grave um áudio de até dois minutos contando um imprevisto que você viveu: um voo perdido, uma chave esquecida, um susto. Use pelo menos seis conectores e nenhum «aí»."),
        "prof": ("O relato de incidente", "Conte um problema que aconteceu num projeto e como a equipe resolveu: «Al principio…, de repente…, entonces…, al final…». É o formato de relato de incidente que gestores pedem em reuniões."),
        "entrega": "audio",
        "ficha": tabela(["Função", "Conectores"], [["abrir", "al principio · primero · ese día · una vez"], ["continuar", "luego · después · entonces · más tarde"], ["surpresa", "de repente · de pronto"], ["ao mesmo tempo", "mientras tanto · al mismo tiempo"], ["no dia seguinte", "al día siguiente · a la mañana siguiente"], ["fechar", "al final · por fin · finalmente"]])
        + '<div class="grid2"><div class="card dark"><p class="k">Aí × entonces</p><p style="margin:0">«Ahí» é um lugar: ali. Para continuar a história: <span class="es">entonces · luego · y después</span>.</p></div>'
        + '<div class="card"><p class="k">Al final × por fin</p><p style="margin:0"><span class="es">Al final, lo encontramos</span> (no fim) · <span class="es">¡Por fin llegó!</span> (finalmente, com alívio)</p></div></div>'
        + '<p class="nota">Para começar a contar: «¿Les cuento lo que pasó?» · «Te cuento algo».</p>',
        "banco": ["al principio", "luego", "entonces", "de repente", "mientras tanto", "al día siguiente", "al final", "por fin", "¿les cuento lo que pasó?", "te cuento algo", "por todas partes", "el celular (América)", "se cayó el sistema"],
        "erros": [("ahí (como conector)", "entonces · luego"), ("por fin (no fim da história)", "al final")],
    },
    # ---------------------------------------------------------------- AULA 10
    {
        "n": 10,
        "titulo": "¿En serio?, ¡qué bien!: reagir a uma história",
        "lead": "Reações de surpresa, alegria, pena e preocupação, a fórmula «reação + pergunta» e o «Nossa!» que não existe.",
        "historia": [
            mc("Reação de surpresa da Camila à notícia do Diego:", ["¿En serio?", "¡Qué lástima!", "¡Por fin!"], 0),
            mc("«¡No me digas!» significa:", ["não acredito!", "não me conte", "não diga nada"], 0),
            mc("«Que legal!» no México, informal:", ["¡Qué padre!", "¡Qué legal!", "¡Qué bacán!"], 0, "«Legal», em espanhol, é relativo à lei."),
            mc("«Nossa!» em espanhol:", ["¡Vaya!", "¡Nuestra!", "¡Nosa!"], 0),
            mc("«¡Híjole!» é:", ["expressão mexicana de surpresa ou preocupação", "um palavrão", "um elogio"], 0, "Para reconhecer; no trabalho, prefira «¿En serio?»."),
            mc("A melhor resposta para manter a conversa viva:", ["¡Qué suerte! ¿Y cuándo empiezan?", "¡Qué suerte!", "Ok."], 0, "Reação sozinha encerra; reação + pergunta continua."),
            mc("Ouça o Diego. Qual é o problema da notícia?", ["o prazo é muito curto: começam na segunda", "o cliente é de Monterrey", "o projeto é de só seis meses"], 0,
               "«Sí, pero el plazo es muy corto. Tenemos que empezar el lunes.»", audio="Sí, pero el plazo es muy corto. Tenemos que empezar el lunes.", voz="mx2"),
        ],
        "trabalho": [
            mc("Colega: «Cerramos el contrato con Chile». Você responde:", ["¡Qué buena noticia! ¿Cuándo empiezan?", "¡Qué lástima! ¿Por qué?", "¡No manches! ¿Neta?"], 0),
            mc("Colega: «El proveedor se retrasó otra vez». Você responde:", ["¡Vaya! ¿Y qué dijeron?", "¡Qué padre!", "¡Me alegro mucho!"], 0),
            mc("Colega: «Me voy de la empresa». Você responde:", ["¿En serio? ¿Y adónde vas?", "¡Qué suerte!", "¡Por fin!"], 0),
            mc("Com um cliente, qual reação evitar?", ["¡No manches!", "¿En serio?", "¡Qué buena noticia!"], 0, "«¡No manches!» é bem informal, entre amigos."),
            match("Ligue a reação à emoção:", [["¡Qué lástima!", "pena"], ["¡No puede ser!", "surpresa"], ["¡Me alegro mucho!", "alegria"], ["¡Ay, no!", "preocupação"]]),
        ],
        "missao": ("Reagir aos colegas", "Na comunidade, ouça os áudios de imprevistos que os colegas gravaram na Aula 9. Responda a três deles com uma reação e uma pergunta diferente em cada um."),
        "prof": ("Escuta ativa na reunião", "Escreva como você reagiria a três notícias de um colega estrangeiro (um cliente novo, um atraso, uma promoção) com uma reação adequada ao trabalho e uma pergunta de acompanhamento."),
        "entrega": "feito",
        "ficha": tabela(["Reação", "Expressões"], [["surpresa", "¿En serio? · ¡No me digas! · ¿De verdad? · ¡No puede ser!"], ["alegria", "¡Qué bien! · ¡Qué buena noticia! · ¡Qué suerte! · ¡Me alegro mucho!"], ["pena", "¡Qué pena! · ¡Qué lástima! · ¡Qué mala suerte! · Lo siento mucho."], ["preocupação", "¡Uf! · ¡Ay, no! · ¡Vaya!"], ["continuar", "¿Y qué pasó? · ¿Y entonces? · ¿Y después? · ¿Y qué te dijeron?"]])
        + '<div class="grid2"><div class="card"><p class="k">«Que legal!» por país</p><p style="margin:0"><span class="es">¡Qué padre!</span> (México) · <span class="es">¡Qué chévere!</span> (Colômbia) · <span class="es">¡Qué bacán!</span> (Chile e Peru) · <span class="es">¡Qué bien!</span> (em todo lugar)</p></div>'
        + '<div class="card dark"><p class="k">A fórmula</p><p style="margin:0">Reação + pergunta: <span class="es">¡Qué suerte! ¿Y cuándo empiezan?</span></p></div></div>',
        "banco": ["¿en serio?", "¡no me digas!", "¡no puede ser!", "¡qué buena noticia!", "¡qué suerte!", "¡me alegro mucho!", "¡qué lástima!", "¡vaya!", "¿y qué pasó?", "¡qué padre! (México)", "¡híjole! (México)", "ni idea", "el plazo", "invito yo", "me ascendieron"],
        "erros": [("¡Nossa!", "¡Vaya! · ¡Guau!"), ("¡Qué legal!", "¡Qué bien! · ¡Qué padre!"), ("¡No manches! com cliente", "¿En serio?")],
    },
]
