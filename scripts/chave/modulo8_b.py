"""Espanhol Chave · Módulo 8 · aulas 4 a 9 (roteiro de 07/12/2026)."""
from base import corr, fill, match, mc, multi, order, vf
from gerar import tabela

AULAS_B = [
    # ---------------------------------------------------------------- AULA 4
    {
        "n": 4,
        "titulo": "Quiero que, es importante que: desejos e necessidades",
        "lead": "Mesma pessoa: infinitivo (quiero ir). Pessoas diferentes: que + subjuntivo (quiero que vayas).",
        "historia": [
            fill("Quiero que ___ (tener, tú) en cuenta tres cosas.", ["tengas"]),
            mc("Es importante que la oficina ___ cerca del metro.", ["esté", "está", "este"], 0),
            fill("Necesito que ___ (haber) espacio para diez personas.", ["haya"]),
            fill("Prefiero que el contrato ___ (ser) de un año.", ["sea"]),
            mc("Renata: «Quiero ___ bien».", ["hacerlo", "que lo haga", "que lo hago"], 0, "Quem quer e quem faz é a mesma pessoa: infinitivo."),
            mc("«Me dice que venga» é:", ["um pedido", "uma informação"], 0, "«Me dice que viene» seria informação.", embaralhar=False),
            mc("Ouça o Javier. Por quanto tempo ele prefere o contrato?", ["um ano", "três anos", "seis meses"], 0,
               "«Prefiero que el contrato sea de un año, no de tres.»", audio="Necesito que haya espacio para diez personas y una sala de reuniones. Y prefiero que el contrato sea de un año, no de tres.", voz="es2"),
        ],
        "trabalho": [
            fill("«Peço que confirme o recebimento» → Le pido que ___ la recepción.", ["confirme"]),
            fill("«É fundamental que o cliente aprove antes» → Es fundamental que el cliente ___ antes.", ["apruebe"]),
            fill("«Preferimos que a reunião seja na terça» → Preferimos que la reunión ___ el martes.", ["sea"]),
            mc("«É importante chegar cedo» (para todos):", ["Es importante llegar temprano.", "Es importante que llegue temprano.", "Es importante que llegar temprano."], 0, "Geral: infinitivo."),
            corr("Corrija: «Quiero que vas a la reunión».", ["Quiero que vayas a la reunión"]),
        ],
        "missao": ("O apartamento que eu quero", "Imagine que você vai alugar um apartamento numa cidade hispana. Escreva para a imobiliária oito frases com o que você quer, prefere e precisa que o apartamento tenha e que o proprietário faça."),
        "prof": ("O briefing para um fornecedor", "Escreva o briefing de um projeto para um fornecedor hispano, com seis frases: «Queremos que…, es importante que…, necesitamos que…, les pido que…»."),
        "entrega": "texto",
        "ficha": tabela(["Função", "Verbos e expressões", "Exemplo"], [["desejo, preferência", "querer · preferir · desear", "Prefiero que el contrato sea de un año."], ["pedido", "pedir · rogar · decir (= pedir)", "Te pido que lo intentes."], ["necessidade", "necesitar · es necesario · hace falta", "Necesito que haya espacio."], ["importância", "es importante · es fundamental · es mejor", "Es importante que esté cerca."]])
        + '<div class="grid2"><div class="card dark"><p class="k">A regra</p><p style="margin:0">Mesma pessoa: <span class="es">quiero ir</span>. Pessoas diferentes: <span class="es">quiero que vayas</span>. Geral: <span class="es">es importante llegar</span>. Específico: <span class="es">es importante que llegues</span>.</p></div>'
        + '<div class="card"><p class="k">Decir: informação ou pedido</p><p style="margin:0"><span class="es">Me dice que viene</span> (informação) · <span class="es">Me dice que venga</span> (pedido)</p></div></div>',
        "banco": ["quiero que", "prefiero que", "te pido que", "le pido que", "necesito que", "es importante que", "es fundamental que", "hace falta que", "tener en cuenta", "negociar", "trátame de tú"],
        "erros": [("quiero que vas", "quiero que vayas"), ("quiero que yo vaya", "quiero ir"), ("es importante que está", "es importante que esté")],
    },
    # ---------------------------------------------------------------- AULA 5
    {
        "n": 5,
        "titulo": "Ojalá, espero que: esperanças e votos",
        "lead": "Ojalá é o nosso «tomara». Esperar que para e-mails. E os votos com «que» sozinho: ¡que te vaya bien!",
        "historia": [
            mc("Ojalá el dueño ___ el precio.", ["baje", "baja", "bajará"], 0, "Depois de ojalá, sempre subjuntivo."),
            fill("Espero que no ___ (llover).", ["llueva"]),
            fill("¡Que ___ (tener, tú) buen viaje, Martín!", ["tengas"]),
            fill("¡Que les ___ (ir) bien con las visitas!", ["vaya"]),
            mc("«Tomara!»:", ["¡Ojalá!", "¡Tomara!", "¡Espero!"], 0),
            mc("«Espero te ver logo»:", ["Espero verte pronto.", "Espero que te vea pronto.", "Espero te ver luego."], 0, "Mesmo sujeito: infinitivo."),
            mc("Ouça o Martín. O que ele deseja a elas?", ["que tudo corra bem nas visitas", "boa viagem", "felizes festas"], 0,
               "«¡Que les vaya bien con las visitas! Ojalá encuentren algo bueno.»", audio="Gracias. Y a ustedes, ¡que les vaya bien con las visitas! Ojalá encuentren algo bueno.", voz="ar_m"),
        ],
        "trabalho": [
            mc("«Espero que esteja bem» (e-mail, usted):", ["Espero que esté bien.", "Espero que está bien.", "Espero que estés bien, señor."], 0),
            fill("«Tomara que o cliente aprove» → Ojalá el cliente ___.", ["apruebe"]),
            mc("«Boa sorte na apresentação!»:", ["¡Que te vaya bien en la presentación!", "¡Buena suerte en la presentación que!", "¡Que te va bien!"], 0),
            match("Ligue a situação ao voto:", [["um colega doente", "¡Que te mejores!"], ["uma viagem", "¡Que tengas buen viaje!"], ["o almoço", "¡Que aproveche!"], ["a sexta-feira", "¡Que tengas buen fin de semana!"]]),
            mc("Alguém diz «¡Que tengas buen fin de semana!». Você responde:", ["Gracias, igualmente.", "Gracias, también.", "Ojalá que sí tú."], 0),
        ],
        "missao": ("Os meus «ojalás»", "Escreva a sua lista de «ojalás» para o próximo ano: oito frases com ojalá ou espero que, sobre você, a sua família, o seu trabalho e o seu espanhol."),
        "prof": ("A mensagem de fim de ano", "Escreva a mensagem de fim de ano para um cliente hispano: agradecimento pelo ano, dois votos com «que» ou «espero que» e um desejo para o próximo projeto juntos."),
        "entrega": "texto",
        "ficha": tabela(["Situação", "Voto", "Em português"], [["viagem", "¡Que tengas buen viaje!", "boa viagem!"], ["tarefa, entrevista", "¡Que te vaya bien! · ¡Que tengas suerte!", "boa sorte!"], ["descanso", "¡Que descanses! · ¡Que duermas bien!", "descanse!"], ["doença", "¡Que te mejores!", "melhoras!"], ["comida, festa", "¡Que aproveche! · ¡Que lo pases bien!", "bom apetite! · divirta-se!"], ["fim de semana", "¡Que tengas buen fin de semana!", "bom fim de semana!"]])
        + '<div class="card dark"><p class="k">O trio</p><p style="margin:0"><span class="es">Ojalá (que) baje el precio · Espero que estés bien · ¡Que te vaya bien!</span> Resposta: <span class="es">gracias, igualmente</span>.</p></div>',
        "banco": ["ojalá", "espero que", "¡que te vaya bien!", "¡que tengas buen viaje!", "¡que descanses!", "¡que te mejores!", "¡que aproveche!", "¡que lo pases bien!", "igualmente", "felices fiestas", "bajar el precio"],
        "erros": [("ojalá baja", "ojalá baje"), ("espero que estás bien", "espero que estés bien"), ("¡que tienes buen viaje!", "¡que tengas buen viaje!")],
    },
    # ---------------------------------------------------------------- AULA 6
    {
        "n": 6,
        "titulo": "No creo que: dúvida e negação",
        "lead": "Afirmo: indicativo (creo que es). Nego ou duvido: subjuntivo (no creo que sea). A armadilha principal do módulo.",
        "historia": [
            mc("Ahora no creo que ___ la mejor opción.", ["sea", "es", "será"], 0, "Negou a opinião: subjuntivo."),
            fill("Dudo que Javier ___ (querer) pagar tanto el primer año.", ["quiera"]),
            mc("Yo creo que la Roma ___ suficiente.", ["es", "sea"], 0, "Afirmou: indicativo.", embaralhar=False),
            mc("Es verdad que ___ más pequeña.", ["es", "sea"], 0, "«Es verdad que» afirma: indicativo.", embaralhar=False),
            fill("¿Es posible que el dueño ___ (bajar) el precio?", ["baje"]),
            fill("No estoy seguro de que diez personas ___ (caber) ahí.", ["quepan"]),
            mc("Ouça o Diego. Por que ele mudou de ideia sobre Polanco?", ["o preço é o dobro e duvida que o Javier queira pagar", "a sala é pequena", "fica longe do metrô"], 0,
               "«Dudo que Javier quiera pagar tanto el primer año.»", audio="Mmm… Ahora no creo que sea la mejor opción. Dudo que Javier quiera pagar tanto el primer año.", voz="mx2"),
        ],
        "trabalho": [
            fill("«Não acho que o prazo seja realista» → No creo que el plazo ___ realista.", ["sea"]),
            fill("«Duvido que o cliente aceite» → Dudo que el cliente ___.", ["acepte"]),
            fill("«É provável que a reunião mude de data» → Es probable que la reunión ___ de fecha.", ["cambie"]),
            corr("Corrija: «No creo que el informe está listo».", ["No creo que el informe esté listo"]),
            corr("Corrija o excesso de zelo: «Creo que el proyecto sea un éxito».", ["Creo que el proyecto es un éxito"], "Afirmou: indicativo."),
        ],
        "missao": ("Verdades sobre aprender idiomas", "Escolha cinco «verdades» que as pessoas repetem sobre aprender idiomas («adulto não aprende», «precisa morar fora») e responda a cada uma com a sua posição: «creo que…» ou «no creo que…», com um motivo."),
        "prof": ("Certezas e dúvidas da meta", "Analise uma meta da sua área para o próximo trimestre: três frases de certeza («estoy seguro de que…») e três de dúvida («dudo que…», «no creo que…», «es posible que…»)."),
        "entrega": "texto",
        "ficha": tabela(["Afirmo · indicativo", "Nego ou duvido · subjuntivo"], [["Creo que es caro.", "No creo que sea caro."], ["Pienso que viene.", "No pienso que venga."], ["Es verdad que es pequeña.", "No es verdad que sea pequeña."], ["Estoy seguro de que caben.", "No estoy seguro de que quepan."], ["Es evidente que funciona.", "Dudo que funcione."]])
        + '<div class="grid2"><div class="card dark"><p class="k">O alerta</p><p style="margin:0"><s>no creo que es</s> → <span class="es">no creo que sea</span>. E o contrário também: <s>creo que sea</s> → <span class="es">creo que es</span>.</p></div>'
        + '<div class="card"><p class="k">Possibilidade</p><p style="margin:0">Sempre subjuntivo: <span class="es">es posible que, es probable que, puede que</span>. Com <span class="es">quizás, tal vez</span>, os dois modos: com subjuntivo, a dúvida é maior.</p></div></div>',
        "banco": ["no creo que + subj.", "dudo que", "no estoy seguro de que", "es posible que", "es probable que", "puede que", "quizás · tal vez", "es verdad que + ind.", "estoy seguro de que + ind.", "caber · quepa", "el doble"],
        "erros": [("no creo que es", "no creo que sea"), ("es posible que viene", "es posible que venga"), ("creo que sea (afirmando)", "creo que es")],
    },
    # ---------------------------------------------------------------- AULA 7
    {
        "n": 7,
        "titulo": "Me alegra que, me preocupa que: emoções",
        "lead": "Emoção + que + subjuntivo para reagir ao que o outro faz. E o modelo de feedback: alegra, preocupa, proponho.",
        "historia": [
            mc("Me alegra que te ___ cerca.", ["quedes", "quedas", "quedarás"], 0),
            fill("Me da pena que se ___ (ir) del edificio.", ["vaya"]),
            fill("Me encanta que el barrio ___ (crecer).", ["crezca"]),
            fill("Me preocupa que el alquiler ___ (subir) el próximo año.", ["suba"]),
            mc("«Me alegra ___» (eu ver você)", ["verte", "que te vea", "que te veo"], 0, "Sobre o que eu mesmo faço: infinitivo."),
            mc("«Siento que te vayas» significa:", ["lamento que você vá", "percebo que você vai", "sinto você ir"], 0),
            mc("Ouça a Renata. O que a preocupa?", ["que o aluguel suba no ano que vem", "que o escritório seja pequeno", "que o Diego fique chateado"], 0,
               "«A mí me preocupa que el alquiler suba el próximo año.»", audio="Gracias, don Alberto. A mí me preocupa que el alquiler suba el próximo año.", voz="mx_f2"),
        ],
        "trabalho": [
            mc("«Fico feliz que tenham gostado»:", ["Me alegra que les haya gustado.", "Me alegra que les ha gustado.", "Me alegra que les gustó."], 0, "«Haya gustado»: perfeito do subjuntivo, para reconhecer (Módulo 9)."),
            fill("«Preocupa-me que o cliente não responda» → Me preocupa que el cliente no ___.", ["responda"]),
            fill("«É uma pena que o projeto termine» → Es una lástima que el proyecto ___.", ["termine"]),
            match("Ligue a emoção à estrutura:", [["alegria", "me alegra que"], ["pena", "es una lástima que"], ["incômodo", "me molesta que"], ["surpresa", "me sorprende que"]]),
            order("Monte o feedback:", "Me alegra que el equipo haya avanzado, pero me preocupa que el plazo sea tan corto.", "Primeiro o que alegra, depois o que preocupa."),
        ],
        "missao": ("Três notícias da semana", "Grave um áudio de um minuto reagindo a três notícias reais da sua semana, do trabalho, da família ou do país, com três emoções diferentes."),
        "prof": ("O feedback em três frases", "Escreva um feedback curto para um colega ou fornecedor hispano sobre uma entrega recente: o que alegra, o que preocupa e o que você propõe."),
        "entrega": "audio",
        "ficha": tabela(["Emoção", "Estruturas", "Exemplo"], [["alegria", "me alegra que · me encanta que · me gusta que", "Me alegra que te quedes cerca."], ["pena", "me da pena que · siento que · es una lástima que", "Es una lástima que te vayas."], ["preocupação", "me preocupa que · tengo miedo de que", "Me preocupa que el alquiler suba."], ["incômodo", "me molesta que · no soporto que", "Me molesta que lleguen tarde."], ["surpresa", "me sorprende que · es raro que", "Me sorprende que no haya respondido."]])
        + '<div class="grid2"><div class="card"><p class="k">Sobre mim × sobre o outro</p><p style="margin:0"><span class="es">Me alegra verte · Me alegra que vengas</span></p></div>'
        + '<div class="card dark"><p class="k">Feedback em três frases</p><p style="margin:0"><span class="es">Me alegra que…; me preocupa que…; propongo que…</span></p></div></div>',
        "banco": ["me alegra que", "me encanta que", "me da pena que", "es una lástima que", "siento que (lamento)", "me preocupa que", "tengo miedo de que", "me molesta que", "me sorprende que", "propongo que", "crecer · crezca"],
        "erros": [("me alegra que te quedas", "me alegra que te quedes"), ("me preocupa que sube", "me preocupa que suba"), ("me alegra que yo vea", "me alegra ver")],
    },
    # ---------------------------------------------------------------- AULA 8
    {
        "n": 8,
        "titulo": "Yo que tú: conselhos com condicional",
        "lead": "O condicional (o nosso futuro do pretérito), as mesmas raízes do futuro e cinco formas de aconselhar.",
        "historia": [
            mc("¿Qué ___ en mi lugar?", ["harías", "hacerías", "harás"], 0, "Hacer → har-: haría, harías."),
            fill("Yo que tú, ___ (aceptar).", ["aceptaría"]),
            fill("___ (deber, tú) hablar con Javier.", ["Deberías", "deberías"]),
            mc("Te recomiendo que ___ piso cerca del trabajo.", ["busques", "buscas", "buscarías"], 0, "Recomendar que + subjuntivo."),
            fill("___ (poder, tú) comprar un buen abrigo allá.", ["Podrías", "podrías"]),
            fill("Me ___ (gustar) pensarlo el fin de semana.", ["gustaría"]),
            mc("Ouça a Camila. Qual é o primeiro conselho dela à Sofía?", ["aceitar a proposta", "recusar", "pedir mais tempo ao chefe"], 0,
               "«Yo que tú, aceptaría. Un año pasa rápido y aprenderías muchísimo.»", audio="Yo que tú, aceptaría. Un año pasa rápido y aprenderías muchísimo.", voz="mx"),
        ],
        "trabalho": [
            fill("«Eu, no seu lugar, falaria com o diretor» → Yo en tu lugar, ___ con el director.", ["hablaría"]),
            fill("«Você deveria documentar o processo» → ___ documentar el proceso.", ["Deberías", "deberías"]),
            fill("«Sugiro que vocês revisem os números» → Les sugiero que ___ los números.", ["revisen"]),
            match("Ligue o infinitivo ao condicional (yo):", [["tener", "tendría"], ["poder", "podría"], ["decir", "diría"], ["salir", "saldría"]]),
            mc("Qual forma leva acento?", ["aceptaríamos", "aceptariamos"], 0, "O condicional leva acento em todas as pessoas.", embaralhar=False),
        ],
        "missao": ("Três conselhos (destaque)", "Missão de destaque do módulo, com prazo de 48 horas. Grave um áudio de até dois minutos dando três conselhos a um amigo que vai morar em outro país: um prático, um sobre trabalho e um sobre como se adaptar. Use três formas diferentes de aconselhar."),
        "prof": ("Os primeiros 90 dias", "Um colega hispano vai assumir uma função nova na sua empresa. Grave três conselhos para os primeiros 90 dias dele: com quem conversar, o que evitar e o que fazer primeiro."),
        "entrega": "audio",
        "ficha": tabela(["Pessoa", "aceptar", "hacer (har-)", "poder (podr-)"], [["yo", "aceptaría", "haría", "podría"], ["tú", "aceptarías", "harías", "podrías"], ["usted, él, ella", "aceptaría", "haría", "podría"], ["nosotros", "aceptaríamos", "haríamos", "podríamos"], ["ustedes, ellos", "aceptarían", "harían", "podrían"]])
        + tabela(["Forma de aconselhar", "Exemplo"], [["yo que tú · yo en tu lugar + condicional", "Yo que tú, aceptaría."], ["deberías · podrías · tendrías que + infinitivo", "Deberías hablar con Javier."], ["te recomiendo · te aconsejo · te sugiero que + subjuntivo", "Te recomiendo que busques piso cerca."], ["¿por qué no…? + presente", "¿Por qué no te apuntas a un club?"], ["lo mejor es que + subjuntivo", "Lo mejor es que lo pienses con calma."]])
        + '<p class="nota">Irregulares: tendría, pondría, saldría, vendría, podría, sabría, querría, haría, diría, habría. Na Espanha, «piso» = apartamento.</p>',
        "banco": ["yo que tú", "yo en tu lugar", "deberías", "podrías", "tendrías que", "te recomiendo que", "te aconsejo que", "¿por qué no…?", "lo mejor es que", "me gustaría", "el piso (Espanha)", "apuntarse a", "el ascenso"],
        "erros": [("hacería · podería · tenería", "haría · podría · tendría"), ("te recomiendo que buscas", "te recomiendo que busques")],
    },
    # ---------------------------------------------------------------- AULA 9
    {
        "n": 9,
        "titulo": "Aunque, sin embargo, pero, sino: contrastar ideias",
        "lead": "O «mas» do português vira pero (acrescenta) ou sino (corrige depois de negação). E aunque, sin embargo, en cambio, a pesar de.",
        "historia": [
            fill("Ha sido un año difícil, ___ muy bueno.", ["pero"]),
            mc("No abrimos en Polanco ___ en la Roma.", ["sino", "pero", "sin embargo"], 0, "Negação + correção: sino."),
            fill("___ la oficina es pequeña, el equipo va a estar cómodo.", ["Aunque", "aunque"]),
            fill("No solo necesitamos gente buena, ___ también gente que hable inglés.", ["sino"]),
            mc("___ del retraso, los resultados fueron excelentes.", ["A pesar", "Aunque", "Sin embargo"], 0),
            fill("No es que sea fácil, ___ que estamos aprendiendo rápido.", ["sino"]),
            mc("Ouça o Javier. O que o preocupa?", ["o ritmo de contratações", "o tamanho do escritório", "o orçamento de marketing"], 0,
               "«Sin embargo, me preocupa el ritmo de contrataciones.»", audio="Sí. Sin embargo, me preocupa el ritmo de contrataciones. No solo necesitamos gente buena, sino también gente que hable inglés.", voz="es2"),
        ],
        "trabalho": [
            fill("«O problema não é o preço, e sim o prazo» → El problema no es el precio ___ el plazo.", ["sino"]),
            mc("«Vendemos menos; no entanto, a margem subiu»:", ["Vendimos menos; sin embargo, el margen subió.", "Vendimos menos; sino el margen subió.", "Vendimos menos; aunque el margen subió."], 0),
            mc("«Apesar de a equipe ser pequena, entregamos tudo»:", ["Aunque el equipo es pequeño, entregamos todo.", "A pesar que el equipo es pequeño, entregamos todo.", "Pero el equipo es pequeño, entregamos todo."], 0),
            match("Pero ou sino?", [["No quiero café, ___ té.", "sino"], ["Es caro, ___ vale la pena.", "pero"], ["No llegó tarde, ___ temprano.", "sino"], ["Trabaja mucho, ___ no se cansa.", "pero"]]),
            corr("Corrija: «No en Polanco pero en la Roma».", ["No en Polanco sino en la Roma"]),
        ],
        "missao": ("O balanço do meu ano", "Faça o balanço do seu ano em oito frases, usando pelo menos seis conectores da aula: o que foi difícil, o que foi bom, o que você esperava e o que aconteceu de verdade."),
        "prof": ("O balanço do ano no relatório", "Escreva o parágrafo «Balance del año» de um relatório para a sua liderança: resultados, um ponto de atenção com «sin embargo», uma correção com «no… sino…» e uma conquista com «a pesar de»."),
        "entrega": "texto",
        "ficha": tabela(["Conector", "Uso", "Exemplo"], [["pero", "contraste, acrescenta", "Es caro, pero vale la pena."], ["sino", "corrige depois de negação", "No en Polanco sino en la Roma."], ["sino que + verbo", "corrige com verbo conjugado", "No es que sea fácil, sino que aprendemos rápido."], ["no solo… sino también", "soma", "No solo buena, sino también bilingüe."], ["aunque + indicativo", "concessão, fato real", "Aunque la oficina es pequeña, es cómoda."], ["sin embargo · no obstante", "contraste entre frases, mais formal", "Sin embargo, me preocupa el ritmo."], ["en cambio", "oposição entre dois lados", "En cambio, el presupuesto quedó mejor."], ["a pesar de + subst. ou inf.", "apesar de", "A pesar del retraso, los resultados fueron buenos."]])
        + '<div class="card dark"><p class="k">O teste da negação</p><p style="margin:0">Tem «no» antes e você troca uma coisa pela outra? <span class="es">Sino</span>. Senão, <span class="es">pero</span>.</p></div>',
        "banco": ["pero", "sino", "sino que", "no solo… sino también", "aunque", "sin embargo", "no obstante", "en cambio", "a pesar de", "acertar", "mejor de lo esperado", "el balance"],
        "erros": [("no en Polanco pero en la Roma", "no en Polanco sino en la Roma"), ("a pesar que", "a pesar de que")],
    },
]
