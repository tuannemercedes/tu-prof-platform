"""Capítulo IV · Actuar: abertura, semanas 40 a 47, Travesía Final (48 a 50) e Cierre del Portal (51).

Capítulo inteiro em espanhol, sem tradução das cenas: o registro sobe para o de quem lidera."""
from construir import G, exercicios, kit
from base import missao, video
from cap3 import expr_card
from cap4_a import S40, S41, S42, S43
from cap4_b import S44, S45, S46, S47

R = "O Portal · Capítulo IV"
SEMANAS = [S40, S41, S42, S43, S44, S45, S46, S47]


def abertura():
    linhas = [[f"Semana {s['n']}", f'<span class="es">{s["es"]}</span>', s["obj"]] for s in SEMANAS]
    corpo = (
        '<div class="card dark"><p class="k">De posicionarse a actuar</p><p style="margin:0">Liderar una reunión, conducir un equipo en otro país, '
        "atender a un cliente insatisfecho, pasar una entrevista, abrir puertas en un evento, dar una mala noticia y sostener una conversación difícil. "
        "Son las situaciones que definen a un líder en cualquier idioma. Hasta aquí, observaste a personas que las resuelven bien en español. "
        "Al final de este capítulo, tú vas a ser una de ellas.</p></div>"
        + "<h2>Las ocho situaciones<small>De la reunión que lideras a la conversación que nadie quiere tener.</small></h2>"
        + G.tabela(["Cuándo", "Situación", "Lo que vas a lograr"], linhas)
        + '<div class="grid2">'
        + '<div class="card"><p class="k">El registro sube</p><p style="margin:0">En este capítulo trabajas los matices del español de quien lidera: '
        "el <b>vosotros</b> para hablar con un equipo en España, el <b>condicional</b> que da flexibilidad sin debilidad, "
        "el <b>subjuntivo</b> para pedir con firmeza («necesito que…») y para hablar de lo que buscas («un desafío en el que pueda…»).</p></div>"
        + '<div class="card"><p class="k">La regla de idioma</p><p class="es" style="margin:0 0 6px">Todo en español, también las notas de los errores.</p>'
        + '<p style="margin:0">Las escenas ya no tienen traducción. Las misiones con conversación guiada te ponen frente a un cliente molesto, una entrevistadora exigente y un colega a la defensiva, que reaccionan de verdad.</p></div>'
        + "</div>"
        + '<div class="missao"><p class="k">Travesía Final · semanas 48 a 50</p><p style="margin:0">El Portal termina con tu Travesía: '
        "una conversación real de tu carrera, en español, ante la turma y un invitado nativo cuando es posible. "
        "El video de preparación se libera en la semana 45, y en la semana 51 cerramos el año juntos.</p></div>"
        + '<p class="nota">Un consejo para todo el capítulo: empieza a pensar desde ya en tu Travesía. '
        "¿Qué conversación de tu carrera, si la tuvieras en español con total seguridad, cambiaría tu próximo año? Esa es tu Travesía.</p>"
    )
    return G.pagina_livre("cap4/abertura.html", "Capítulo IV · Actuar", "Actuar como líder", "Ocho situaciones de liderazgo y la Travesía Final del Portal.", corpo, R)


def travesia():
    corpo = (
        '<div class="card dark"><p class="k">Qué es</p><p style="margin:0">La Travesía es el último rito del Portal: una situación profesional real, en español, '
        "que vives ante la turma, con alguien haciendo el papel del otro lado. No es una presentación: es una conversación, con preguntas que no conoces de antemano. "
        "Para elegirla, hazte una sola pregunta: <b>¿qué conversación en español, si saliera muy bien, cambiaría mi próximo año?</b></p></div>"
        + "<h2>Ejemplos<small>Lo que otros profesionales eligen.</small></h2>"
        + G.tabela(["Situación", "El otro lado"], [
            ["La entrevista para el puesto regional", "Una directora de recursos humanos de una multinacional"],
            ["La negociación de un contrato con un cliente de Bogotá", "El director de compras del cliente"],
            ["La primera reunión con tu nuevo equipo en Madrid", "Un coordinador que no estaba de acuerdo con el cambio"],
            ["La propuesta al comité de la casa matriz", "El director financiero de la región"],
            ["La conversación de feedback con un colaborador en Lima", "El colaborador, a la defensiva"],
        ])
        + "<h2>Prepara tres cosas</h2>"
        + '<div class="grid2">'
        + '<div class="card"><p class="k">1 · El otro lado</p><p style="margin:0 0 8px">Quien hace el papel necesita un briefing. Escribe la ficha:</p>'
        + '<ul class="lista"><li>Quién es: empresa y cargo</li><li>Qué quiere de esta conversación</li><li>Qué le preocupa</li>'
        + "<li>Cómo es: directo, desconfiado, simpático, apurado…</li><li>Una pregunta difícil que va a hacer</li></ul></div>"
        + '<div class="card"><p class="k">2 · Tu objetivo</p><p style="margin:0">Una frase: <span class="es">«Al final de mi Travesía, quiero que…»</span>. '
        "Un objetivo de conversación, no de idioma: que acepten tu propuesta, que el cliente renueve, que el colaborador se comprometa.</p></div>"
        + "</div>"
        + '<div class="card"><p class="k">3 · Estructura y frases clave</p><p style="margin:0">Cómo vas a abrir, los dos o tres momentos de la conversación y cómo vas a cerrar. '
        "Elige de los capítulos anteriores las expresiones que vas a necesitar; no las memorices como texto, ensáyalas como bloques.</p></div>"
        + "<h2>El calendario</h2>"
        + G.tabela(["Cuándo", "Qué pasa"], [
            ["Semana 45", "Se libera el video de preparación. Eliges tu situación y tu objetivo."],
            ["Semanas 46 y 47", "Escribes el briefing del otro lado y el borrador de tu guion."],
            ["Semana 48", "Entregas el guion. La facilitadora lo aprueba individualmente, con un comentario."],
            ["Semana 49 · Ensayo", "Ensayo en grupos: cada persona recibe dos puntos fuertes y un ajuste. Después, repites la apertura y el cierre."],
            ["Semana 50 · Travesía", "Sesión de dos horas y media. Para cada persona: un minuto de contexto, de ocho a diez minutos de situación, la pregunta de un invitado nativo (cuando lo hay) y tres minutos de comentario en vivo."],
            ["Semana 51 · Cierre", "El último encuentro del Portal: tu evolución en el año, el certificado y lo que viene."],
        ])
        + "<h2>Lo que te llevas del Portal<small>Toca para escuchar y repite en voz alta.</small></h2>"
        + expr_card([
            ("Me gustaría que habláramos de…", "Abrir una conversación con firmeza y respeto."),
            ("Lo entiendo, y asumimos la responsabilidad.", "Escuchar y hacerse cargo."),
            ("Les propongo el siguiente plan.", "Convertir un problema en gestión."),
            ("Estaría abierta a conversarlo.", "Flexibilidad sin debilidad."),
            ("Acordemos cómo seguimos.", "Cerrar con compromisos de los dos lados."),
            ("Quisiera resumir lo que decidimos.", "Cerrar con decisiones, responsables y fechas."),
        ])
        + '<div class="grid2">'
        + '<div class="card"><p class="k">El comentario en vivo</p><p style="margin:0">Primero, quien hizo el papel del otro lado dice qué lo convenció. '
        "Después, la facilitadora destaca lo que funcionó y, si tiene sentido, un punto pequeño. El análisis completo llega por escrito en tu informe final.</p></div>"
        + '<div class="card"><p class="k">Antes de la Travesía</p><div class="check">'
        + "".join(f'<label><input type="checkbox"> {t}</label>' for t in [
            "Elegí una conversación real de mi carrera",
            "Escribí mi objetivo en una frase",
            "Entregué el briefing del otro lado",
            "Mi guion fue aprobado",
            "Ensayé la apertura y el cierre en voz alta",
            "Preparé la respuesta a la pregunta más difícil",
        ])
        + "</div></div></div>"
        + '<p class="nota">La Travesía se graba y va a tu Diario de Bordo, junto a tu Átrio, tu Primera Voz, tu Marco II y tu Marco III.</p>'
    )
    return G.pagina_livre("cap4/travesia.html", "Rito · semanas 48 a 50", "La Travesía Final", "Una conversación real de tu carrera, en español, ante la turma.", corpo, R)


def cierre():
    corpo = (
        '<div class="card dark"><p class="k">Semana 51</p><p style="margin:0">El último encuentro del Portal no es una clase: es el momento de mirar el camino. '
        "Vas a escuchar tu primera grabación, la del Átrio, junto a tu Travesía. La diferencia entre las dos es el año que acabas de vivir.</p></div>"
        + "<h2>El camino<small>Cinco momentos grabados.</small></h2>"
        + G.tabela(["Momento", "Qué hiciste"], [
            ["Átrio", "Te presentaste por primera vez en español, ante la turma."],
            ["Primera Voz", "Tu primera presentación, con tema libre."],
            ["Marco II", "Conversaste, construiste relaciones y lo mostraste."],
            ["Marco III", "Defendiste una propuesta real ante un comité."],
            ["Travesía", "Viviste una conversación real de tu carrera, en español."],
        ])
        + "<h2>En el encuentro</h2>"
        + '<div class="grid2">'
        + '<div class="card"><p class="k">Escuchar</p><p style="margin:0">El Átrio y la Travesía, uno después del otro. '
        "Cada persona comparte la frase que más usó durante el año, la que ya es suya.</p></div>"
        + '<div class="card"><p class="k">Recibir</p><p style="margin:0">Tu certificado del Portal y tu informe final: las cinco dimensiones en la escala Tu Prof '
        "y la comparación de los cinco momentos grabados, con un foco para el próximo año.</p></div>"
        + "</div>"
        + '<div class="card"><p class="k">Lo que viene</p><p style="margin:0">El español no se termina con el Portal. Para seguir en movimiento: '
        "el <b>Club Tu Prof</b>, con encuentros de conversación sobre temas de actualidad y del mundo profesional, y la <b>mentoría individual</b>, "
        "para preparar una situación concreta de tu carrera con acompañamiento uno a uno.</p></div>"
        + '<div class="missao"><p class="k">Carta para ti dentro de un año</p><p style="margin:0">Antes de cerrar, escribe una carta en español para la persona que vas a ser dentro de un año: '
        "qué quieres haber conseguido, qué conversaciones quieres haber tenido, qué no quieres olvidar de este año. Te la enviamos en doce meses.</p></div>"
    )
    return G.pagina_livre("cap4/cierre.html", "Cierre · semana 51", "El cierre del Portal", "Del Átrio a la Travesía: el año que acabas de vivir.", corpo, R)


def semana(s):
    url_ex, total = exercicios(s)
    titulo_m, texto_m, entrega, *resto = s["missao"]
    itens = [
        video(f"Preparación · {s['es']}"),
        {"tipo": "html", "titulo": "Kit de la situación", "url": kit(s)},
        {"tipo": "html", "titulo": f"Ejercicios ({total})", "url": url_ex, "exercicios": total},
        missao(f"Misión de la semana · {titulo_m}", texto_m, entrega=entrega, conversa=resto[0] if resto else None),
    ]
    if s["n"] == 45:
        itens.append(video("Video · Cómo preparar tu Travesía"))
        itens.append({"tipo": "html", "titulo": "La Travesía Final: cómo funciona", "url": travesia()})
        itens.append(missao(
            "Travesía · Mi situación y mi objetivo",
            "¿Qué conversación en español, si saliera muy bien, cambiaría tu próximo año? Describe la situación en pocas líneas: con quién, en qué empresa, en qué momento. "
            "Después, escribe tu objetivo en una frase: «Al final de mi Travesía, quiero que…».",
            entrega="texto",
        ))
    if s["n"] == 46:
        itens.append(missao(
            "Travesía · El briefing del otro lado",
            "Escribe la ficha para quien va a hacer el papel del otro lado: quién es (empresa y cargo), qué quiere de esta conversación, qué le preocupa, "
            "cómo es (directo, desconfiado, simpático, apurado…) y una pregunta difícil que te va a hacer.",
            entrega="texto",
        ))
    return {"titulo": f"Semana {s['n']} · {s['es']}", "itens": itens}


def gerar():
    fases = [{"titulo": "Apertura del capítulo", "itens": [
        video("Video · Capítulo IV, Actuar"),
        {"tipo": "html", "titulo": "El Capítulo IV: las ocho situaciones", "url": abertura()},
    ]}]
    fases += [semana(s) for s in SEMANAS]
    fases.append({"titulo": "Travesía Final · semanas 48 a 50", "itens": [
        missao(
            "Travesía · Mi guion",
            "Entrega aquí tu guion: la apertura, los dos o tres momentos de la conversación con las frases clave de cada uno, la respuesta a la pregunta más difícil y el cierre. "
            "La facilitadora lo aprueba con un comentario antes del ensayo.",
            entrega="texto",
        ),
        missao(
            "Ensayo · Apertura y cierre",
            "Después del ensayo en grupo, graba otra vez la apertura y el cierre de tu Travesía con el ajuste que recibiste.",
            entrega="audio",
        ),
    ]})
    fases.append({"titulo": "Cierre del Portal · semana 51", "itens": [
        {"tipo": "html", "titulo": "El cierre del Portal", "url": cierre()},
        dict(missao(
            "Diario de Bordo · Del Átrio a la Travesía",
            "Escucha tu Átrio y tu Travesía, una después de la otra. Escribe (o graba) qué cambió en este año: en tu seguridad, en tu vocabulario, en cómo conduces una conversación, en tu presencia. "
            "Y comparte la frase que más usaste, la que ya es tuya.\n\nCuando guardes este registro, el Capítulo IV se cierra y recibes el sello del capítulo.",
            entrega="registro",
        ), conclui_modulo=True),
        missao(
            "Carta para mí dentro de un año",
            "Escribe una carta en español para la persona que vas a ser dentro de un año: qué quieres haber conseguido, qué conversaciones quieres haber tenido y qué no quieres olvidar de este año. "
            "Te la enviamos en doce meses.",
            entrega="texto",
        ),
    ]})
    return {
        "titulo": "Capítulo IV · Actuar",
        "descricao": "Actuar como líder: liderar reuniones, conducir equipos internacionales, atender clientes insatisfechos, entrevistas, networking, malas noticias y conversaciones difíciles. Termina en la Travesía Final y el cierre del Portal.",
        "capa": "/capas-prontas/pronta-globo.jpg",
        "fases": fases,
    }
