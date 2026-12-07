"""Capítulo III · Posicionar: abertura, semanas 27 a 36 e Marco III (semanas 37 e 38).

Do Capítulo III em diante, a página fala espanhol. O português fica nas notas rápidas
dos erros e na tradução opcional das cenas."""
from construir import G, exercicios, kit
from base import missao, video
from cap3_a import S27, S28, S29, S30, S31
from cap3_b import S32, S33, S34, S35, S36

R = "O Portal · Capítulo III"
SEMANAS = [S27, S28, S29, S30, S31, S32, S33, S34, S35, S36]


def expr_card(itens):
    return '<div class="card">' + "".join(
        f'<div class="expr"><button type="button" class="ouvir" data-ouvir="{G.audio(e)}" aria-label="Escuchar">▶</button><div><span class="es">{e}</span><span class="pt">{x}</span></div></div>'
        for e, x in itens
    ) + "</div>"


def abertura():
    linhas = [[f"Semana {s['n']}", f'<span class="es">{s["es"]}</span>', s["obj"]] for s in SEMANAS]
    corpo = (
        '<div class="card dark"><p class="k">De participar a posicionarse</p><p style="margin:0">En el Capítulo I saliste del silencio. En el II aprendiste a conversar y a construir relaciones. '
        "Ahora vas a defender lo que piensas: presentar con estructura, hablar de números con precisión, sostener una propuesta ante un comité, responder la pregunta difícil, negociar y dar un feedback que se escucha. "
        "Son las situaciones en las que una carrera se juega de verdad.</p></div>"
        + "<h2>Las diez situaciones<small>De la presentación a la propuesta escrita.</small></h2>"
        + G.tabela(["Cuándo", "Situación", "Lo que vas a lograr"], linhas)
        + '<div class="grid2">'
        + '<div class="card"><p class="k">El subjuntivo, por fin útil</p><p style="margin:0">En este capítulo, el subjuntivo deja de ser una regla del libro: es la herramienta para <b>recomendar</b> («les recomiendo que avancemos»), <b>pedir</b> («le agradecería que me confirmara»), '
        "<b>condicionar</b> («para que el equipo pueda») y <b>ceder sin perder</b>. Lo vas a usar en contexto, como bloque, antes de pensar en la regla.</p></div>"
        + '<div class="card"><p class="k">La regla de idioma</p><p class="es" style="margin:0 0 6px">Todo en español. El portugués solo aparece en las notas rápidas de los errores.</p>'
        + '<p style="margin:0">Las escenas siguen con traducción, para cuando la necesites. Las misiones con conversación guiada te ponen frente a clientes, comités y colegas que reaccionan.</p></div>'
        + "</div>"
        + '<div class="missao"><p class="k">Marco III · semanas 37 y 38</p><p style="margin:0">El capítulo termina con la segunda presentación comentada del Portal: '
        "de siete a diez minutos sobre una <b>propuesta real de tu trabajo</b>, seguidos de cinco minutos de preguntas difíciles de la turma, que hace de comité. "
        "El video de preparación se libera en la semana 33.</p></div>"
        + '<p class="nota">Un consejo para todo el capítulo: cada vez que tengas una idea en una reunión, pregúntate «¿cuál es mi argumento?». Si lo tienes, dila.</p>'
    )
    return G.pagina_livre("cap3/abertura.html", "Capítulo III · Posicionar", "Ser escuchado", "Diez situaciones para defender lo que piensas, y el tercer rito del Portal.", corpo, R)


def marco3():
    corpo = (
        '<div class="card dark"><p class="k">Qué es</p><p style="margin:0">Una presentación de siete a diez minutos, en español, sobre una propuesta real que quieres defender en tu trabajo: '
        "un proyecto, un cambio de proceso, una inversión, un nuevo cliente. Después, la turma hace de comité y te hace preguntas difíciles durante cinco minutos. "
        "En la Primera Voz el tema era libre; aquí, el tema es tu trabajo. Si puedes, elige algo que vas a presentar de verdad: así el Marco III también es tu ensayo.</p></div>"
        + "<h2>Cómo funciona</h2>"
        + G.tabela(["Cuándo", "Qué pasa"], [
            ["Semana 33", "Se libera el video de preparación. Eliges tu propuesta y la registras aquí."],
            ["Semanas 34 a 36", "Construyes la presentación y la lista de preguntas difíciles con sus respuestas."],
            ["Semana 37 · Marco III", "La mitad de la turma presenta: 10 minutos de presentación, 5 de preguntas del comité y 3 de comentario en vivo."],
            ["Semana 38 · Marco III", "Presenta la otra mitad. Cierre del Capítulo III."],
            ["Esa misma semana", "Recibes por escrito el análisis completo en las cinco dimensiones, con un foco para el Capítulo IV."],
        ])
        + "<h2>La estructura<small>Todo lo que viste en el capítulo, en cinco partes.</small></h2>"
        + G.tabela(["Parte", "Qué dices", "Semana"], [
            ["1 · Apertura", '<span class="es">El objetivo de hoy es…</span> y el mapa en tres partes.', "27"],
            ["2 · Situación actual", "Los datos: dónde mirar, número, comparación y causa.", "28"],
            ["3 · Nuestra propuesta", "Qué es, en qué fases, con qué plazos.", "29"],
            ["4 · Beneficios y riesgos", "Tres argumentos, el riesgo con su mitigación y los números que lo respaldan.", "29 y 30"],
            ["5 · Cierre", '<span class="es">Lo que les pido hoy es…</span>: un pedido concreto, antes de las preguntas.', "27"],
        ])
        + "<h2>Las preguntas del comité</h2>"
        + '<div class="grid2">'
        + '<div class="card"><p class="k">Antes</p><p style="margin:0">Retoma tu lista de las cinco preguntas más difíciles (semana 31). Elige las tres más probables y ensaya la respuesta en voz alta: '
        "acoger, responder, volver al punto. Si no sabes algo, ya sabes qué decir: «No tengo ese dato ahora; se lo confirmo hoy».</p></div>"
        + '<div class="card"><p class="k">El día</p><p style="margin:0">El comité tiene papeles: director financiero, cliente, director de operaciones. Cada uno pregunta desde su interés. '
        "Las preguntas no son un examen: son la oportunidad de mostrar que conoces tu propuesta a fondo.</p></div>"
        + "</div>"
        + "<h2>Lo que te llevas del capítulo<small>Toca para escuchar y repite en voz alta.</small></h2>"
        + expr_card([
            ("El objetivo de hoy es…", "Abrir con propósito."),
            ("Lo más relevante de este gráfico es…", "Dirigir la mirada antes del dato."),
            ("Les recomiendo que avancemos con…", "Recomendar con firmeza."),
            ("Entiendo la preocupación. Aunque…", "Acoger la objeción y sostener el argumento."),
            ("Si ustedes pueden…, nosotros podemos…", "Ceder con contrapartida."),
            ("Le agradecería que me confirmara…", "Pedir por escrito, con elegancia."),
        ])
        + '<div class="grid2">'
        + '<div class="card"><p class="k">El comentario en vivo</p><p style="margin:0">Primero, un miembro del comité dice qué argumento lo convenció más. Después, la facilitadora destaca lo que funcionó, '
        "en la presentación y en las respuestas, y, si tiene sentido, uno o dos puntos pequeños. Nunca una lista de errores en público: el análisis completo llega por escrito.</p></div>"
        + '<div class="card"><p class="k">Antes de presentar</p>'
        + '<div class="check">'
        + "".join(f'<label><input type="checkbox"> {t}</label>' for t in [
            "Elegí una propuesta real de mi trabajo",
            "Mi primera frase dice el objetivo",
            "Tengo un dato con comparación y causa",
            "Nombré el riesgo y su mitigación",
            "Mi última frase es un pedido concreto",
            "Ensayé las tres preguntas más probables",
            "Cronometré: entre 7 y 10 minutos",
        ])
        + "</div></div></div>"
        + '<p class="nota">La presentación se graba y va a tu Diario de Bordo. Después del rito, vas a escucharla junto a tu Primera Voz y tu Marco II.</p>'
    )
    return G.pagina_livre("cap3/marco-iii.html", "Rito · semanas 37 y 38", "Marco III: tu propuesta ante el comité", "Siete a diez minutos sobre una propuesta real de tu trabajo y cinco minutos de preguntas difíciles.", corpo, R)


def semana(s):
    url_ex, total = exercicios(s)
    titulo_m, texto_m, entrega, *resto = s["missao"]
    itens = [
        video(f"Preparación · {s['es']}"),
        {"tipo": "html", "titulo": "Kit de la situación", "url": kit(s)},
        {"tipo": "html", "titulo": f"Ejercicios ({total})", "url": url_ex, "exercicios": total},
        missao(f"Misión de la semana · {titulo_m}", texto_m, entrega=entrega, conversa=resto[0] if resto else None),
    ]
    if s["n"] == 33:
        itens.append(video("Video · Cómo preparar tu Marco III"))
        itens.append(missao(
            "Marco III · Mi propuesta",
            "Escribe qué propuesta real vas a presentar en el Marco III, a quién la presentarías en tu empresa y, en una frase, tu pedido final: «Lo que les pido hoy es…».",
            entrega="texto",
        ))
    return {"titulo": f"Semana {s['n']} · {s['es']}", "itens": itens}


def gerar():
    fases = [{"titulo": "Apertura del capítulo", "itens": [
        video("Video · Capítulo III, Posicionar"),
        {"tipo": "html", "titulo": "El Capítulo III: las diez situaciones", "url": abertura()},
    ]}]
    fases += [semana(s) for s in SEMANAS]
    fases.append({"titulo": "Marco III · semanas 37 y 38", "itens": [
        {"tipo": "html", "titulo": "Marco III: cómo funciona y la estructura", "url": marco3()},
        missao(
            "Marco III · El guion y las preguntas",
            "Antes del Marco III, entrega aquí el esqueleto de tu presentación en las cinco partes (apertura, situación actual con datos, propuesta, beneficios y riesgos, pedido) "
            "y las tres preguntas más difíciles que esperas del comité, cada una con tu respuesta.",
            entrega="texto",
        ),
        dict(missao(
            "Diario de Bordo · De la Primera Voz al Marco III",
            "Después del Marco III, escucha tu presentación junto a tu Primera Voz y tu Marco II. Escribe (o graba) qué cambió: en la estructura, en la seguridad con los números, en cómo respondiste a las preguntas, en tu presencia.\n\nCuando guardes este registro, el Capítulo III se cierra y recibes el sello del capítulo.",
            entrega="registro",
        ), conclui_modulo=True),
    ]})
    return {
        "titulo": "Capítulo III · Posicionar",
        "descricao": "Ser escuchado: estructurar presentaciones, comunicar datos, presentar y defender propuestas, responder objeciones, negociar plazos y precios, dar y recibir feedback y escribir para convencer. Termina en el Marco III.",
        "capa": "/capas-prontas/negociar.jpg",
        "fases": fases,
    }
