"""Espanhol Chave · Módulo 12 · aulas 6 a 9."""
from base import corr, fill, match, mc
from gerar import tabela

MENSAJE_VOZ = ("Hola, Camila, ¿cómo tá? Te habla Yolanda, de Santo Domingo. Mira, lo de la reunión del jueves… ¿la podemo' pasar pa'l viernes en la tarde? "
               "Es que el jueves llega un cliente de Miami y no me da el tiempo. Y otra cosa: ¿puede ser en la oficina nueva? Así la conozco. Avísame, ¿sí? Un abrazo.")

COLUMNA = ('<div class="card"><p class="k">La columna de Camila, en resumen</p><p class="es" style="margin:0">Defiendo que no hace falta hablar perfecto para trabajar en otro idioma. Hace un año, yo no sabía pedir un café en español; hoy dirijo un equipo en México. '
           'Lo que me abrió las puertas no fue la gramática perfecta, sino la capacidad de escuchar, preguntar y explicar con claridad. Es cierto que los errores pueden restar credibilidad en un correo a un director; sin embargo, se corrigen con método. '
           'En definitiva, el idioma es la herramienta. La comunicación es lo que nos lleva lejos.</p></div>')

AULAS_B = [
    # ---------------------------------------------------------------- AULA 6
    {
        "n": 6,
        "titulo": "Ouvir em velocidade natural",
        "lead": "En la conversación real, las palabras se acortan y se unen. No es «mal español»: es español rápido. Cuatro estrategias para escuchar sin entender cada palabra.",
        "historia": [
            mc("«Pa' que veas» =", ["para que veas", "papá, que veas", "pasa y ves"], 0),
            mc("«Na' que ver» =", ["nada que ver", "no hay que ver", "nunca vi"], 0),
            mc("«¿Tá bien?» =", ["¿Está bien?", "¿Todo bien?", "¿Tan bien?"], 0),
            mc("«De a uno» significa:", ["um de cada vez", "só um", "de um em um euro"], 0),
            mc("La primera escucha sirve para:", ["la idea general", "cada palabra", "la ortografía"], 0),
            mc("«¡No manches!» es:", ["una expresión mexicana de sorpresa (informal)", "una orden de limpieza", "un insulto grave"], 0),
            mc("Escucha a Sofía. ¿Cuándo llegó?", ["hoy", "ayer", "la semana pasada"], 0,
               audio="Pa' que veas: llegué hoy, no le dije a nadie. ¡Sorpresa!", voz="pe"),
        ],
        "trabalho": [
            mc("Primera escucha del mensaje de voz (arriba en la ficha o aquí): ¿qué quiere Yolanda?", ["cambiar la reunión del jueves al viernes por la tarde", "cancelar la reunión", "conocer a Herrera"], 0, audio=MENSAJE_VOZ, voz="do_f"),
            mc("Segunda escucha: ¿por qué?", ["llega un cliente de Miami el jueves", "está enferma", "no tiene internet"], 0, audio=MENSAJE_VOZ, voz="do_f"),
            mc("¿Dónde quiere la reunión?", ["en la oficina nueva", "en Santo Domingo", "por videollamada"], 0),
            fill("«Pelo que entendi, a reunião muda para sexta» → Por lo que ___, la reunión pasa al viernes.", ["entendí"]),
            mc("En una llamada rápida, prioriza:", ["nombres, números y verbos principales", "los marcadores y las palabras pequeñas", "cada palabra por igual"], 0),
        ],
        "missao": ("Un pódcast entero", "Misión destacada del módulo. Escucha un episodio entero de un pódcast nativo, de 20 a 40 minutos, sobre un tema que te interese. Después, resume el episodio en cinco frases y graba un audio de un minuto con tu opinión."),
        "prof": ("El pódcast de mi área", "Elige un pódcast de tu área profesional en español. Resume un episodio en cinco frases, como si lo recomendaras a tu equipo, y añade una idea que podrías aplicar en tu trabajo."),
        "entrega": "audio_texto",
        "ficha": tabela(["Se escucha", "Es", "Dónde"], [["pa'", "para", "en casi todas partes"], ["na'", "nada", "en casi todas partes"], ["tá", "está", "Caribe, Chile, Andes"], ["-ao", "-ado (cansao, terminao)", "España, Caribe"], ["s aspirada o muda", "lo' amigo' = los amigos", "Caribe, Andalucía, Chile"], ["vamo'", "vamos", "Río de la Plata, Caribe"]])
        + tabela(["Estrategia", "Cómo"], [["1 · Predecir", "Antes de escuchar, piensa en el tema y en las palabras probables."], ["2 · Tres escuchas", "Idea general; detalles; con transcripción o subtítulos en español."], ["3 · Palabras fuertes", "Nombres, números, verbos principales: lo demás se puede perder sin perder el sentido."], ["4 · Tolerar la duda", "Entender el 70 % y deducir el resto, como en tu lengua en una fiesta ruidosa."]])
        + '<p class="nota">Las reducciones son para reconocer, no para imitar en el trabajo.</p>',
        "banco": ["pa'", "na'", "tá", "cansao", "vamo'", "de a uno", "por lo que entendí", "¿me lo repites?", "la idea general", "el pódcast", "el mensaje de voz"],
        "erros": [("pensar que «pa'» es un error", "es español rápido: para"), ("querer entender cada palabra", "buscar la idea general y los números")],
    },
    # ---------------------------------------------------------------- AULA 7
    {
        "n": 7,
        "titulo": "Ler um jornal em espanhol",
        "lead": "Noticia, reportaje, columna y editorial: cómo leer cada uno. Y el condicional periodístico, que avisa de que algo no está confirmado.",
        "historia": [
            mc("En una noticia, lo más importante va:", ["en el titular y el primer párrafo", "al final", "en el medio"], 0),
            mc("«Según fuentes de la empresa» sirve para:", ["citar sin identificar a la persona", "inventar datos", "citar al director con su nombre"], 0),
            mc("«El equipo crecerá un 40 %» está en:", ["futuro", "condicional", "pasado"], 0),
            mc("Texto firmado, con tesis y argumentos:", ["la columna de opinión", "la noticia", "el editorial"], 0),
            mc("«La empresa estaría negociando» indica:", ["información no confirmada", "algo seguro", "un deseo"], 0),
            mc("«La plantilla», en España:", ["el personal de la empresa", "un modelo de documento", "una planta pequeña"], 0, "También significa «modelo», según el contexto."),
            mc("Escucha a Valeria. ¿Por qué empieza con los números?", ["porque en una noticia lo más importante va primero", "porque no le gusta la historia de Camila", "porque se lo pidió Javier"], 0,
               audio="Porque en una noticia lo más importante va primero. El lector de negocios quiere saber qué, quién y cuánto en el primer párrafo.", voz="cl"),
        ],
        "trabalho": [
            fill("«Segundo o relatório, as vendas cresceram 12%» → ___ el informe, las ventas crecieron un 12 %.", ["Según"]),
            fill("«A empresa estaria planejando demissões» → La empresa ___ planeando despidos.", ["estaría"]),
            fill("«O faturamento trimestral caiu» → La ___ trimestral cayó.", ["facturación"]),
            mc("Lee: «Una cadena chilena estaría negociando la compra de 30 tiendas en Perú. Según fuentes cercanas, el acuerdo podría cerrarse antes de junio. La empresa no confirmó.» ¿Es certeza o rumor?", ["rumor", "certeza"], 0, "«Estaría», «podría», «no confirmó».", embaralhar=False),
            match("Une el género con cómo leerlo:", [["noticia", "titular, entradilla y primer párrafo"], ["reportaje", "subtítulos y citas destacadas primero"], ["columna", "tesis al principio, conclusión al final"], ["editorial", "la posición del medio"]]),
        ],
        "missao": ("Tres textos, tres géneros", "Elige un periódico de un país hispano y lee tres textos: una noticia, un reportaje y una columna de opinión. Para cada uno, escribe en dos frases el tema y el género, y por qué lo identificaste así."),
        "prof": ("El resumen para el equipo", "Lee una noticia en español sobre tu sector o sobre una empresa de tu mercado. Escribe un resumen de cinco líneas para tu equipo, citando la fuente con «según…»."),
        "entrega": "texto",
        "ficha": tabela(["Género", "Cómo es", "Cómo leerlo"], [["noticia", "pirámide invertida: lo más importante en el titular y el primer párrafo", "titular, entradilla y primer párrafo bastan para la idea"], ["reportaje", "más largo, con historias, datos y voces", "lee los subtítulos y las citas destacadas primero"], ["columna, opinión", "texto firmado, con tesis y argumentos", "busca la tesis al principio y la conclusión al final"], ["editorial", "opinión del periódico, sin firma", "identifica la posición del medio"]])
        + '<p class="nota">Vocabulario de la prensa económica: según, de acuerdo con, fuentes de, la cifra, el aumento, el crecimiento, la caída, la desaceleración, el alza de precios, la inversión, la facturación, la plantilla (España). No busques cada palabra en el diccionario: solo las que se repiten o impiden entender la idea principal.</p>',
        "banco": ["el titular", "la entradilla", "según", "fuentes de", "la cifra", "el crecimiento", "la desaceleración", "la facturación", "la plantilla", "estaría negociando", "la columna", "el editorial"],
        "erros": [("leer «estaría negociando» como un hecho", "es información no confirmada"), ("buscar cada palabra en el diccionario", "subrayar solo las clave")],
    },
    # ---------------------------------------------------------------- AULA 8
    {
        "n": 8,
        "titulo": "Escrever uma opinião bem argumentada",
        "lead": "Una columna en cuatro partes: tesis, argumentos con ejemplos, contraargumento con respuesta y una conclusión que se recuerde.",
        "historia": [
            mc("La tesis va:", ["al principio", "al final", "en el medio"], 0),
            mc("El mejor argumento de Camila es:", ["su propia historia", "una estadística", "una cita famosa"], 0),
            mc("«Es cierto que…; sin embargo…» sirve para:", ["responder al contraargumento", "empezar el texto", "dar un ejemplo"], 0),
            mc("Conector para concluir:", ["En definitiva", "Asimismo", "Es cierto que"], 0),
            mc("¿Cuántas ideas por párrafo?", ["una", "tres", "todas las posibles"], 0),
            mc("Antes de publicar:", ["revisar con las cuatro pasadas", "publicar rápido", "añadir más adjetivos"], 0),
            mc("Escucha a Valeria. ¿Qué tiene una columna?", ["tesis, argumentos, contraargumento y un final que se recuerde", "solo datos", "solo la historia personal"], 0,
               audio="Una columna tiene cuatro partes. Tu tesis, en la primera línea. Dos o tres argumentos con ejemplos. Lo que diría alguien que piensa lo contrario, y tu respuesta. Y un final que se recuerde.", voz="cl"),
        ],
        "trabalho": [
            fill("«Defendo que a empresa invista em formação» → Defiendo que la empresa ___ en formación.", ["invierta"]),
            fill("«Alguns sustentam que é caro, mas…» → Algunos ___ que es caro, pero…", ["sostienen"]),
            fill("«No fim, o que importa é o resultado» → Al ___, lo que importa es el resultado.", ["final"]),
            mc("«Defiendo que la empresa invierta» lleva subjuntivo porque:", ["es una propuesta", "es una afirmación", "es pasado"], 0, "«Defiendo que no hace falta», una afirmación, lleva indicativo."),
            match("Une la parte con la frase:", [["tesis", "Defiendo que…"], ["argumentos", "Un ejemplo claro es…"], ["contraargumento", "Algunos sostienen que…, pero…"], ["conclusión", "En definitiva…"]]),
        ],
        "missao": ("Mi columna", "Escribe una columna de opinión de 250 palabras sobre uno de estos temas o uno que te importe, con las cuatro partes: ¿el trabajo remoto debería ser la norma?, ¿la inteligencia artificial hará innecesario aprender idiomas?, ¿las reuniones deberían durar como máximo 30 minutos? Es el formato del Desafío Final. Tienes 48 horas."),
        "prof": ("Un artículo para mi perfil", "Escribe un artículo de opinión de 250 palabras sobre un tema de tu área, para publicar en tu perfil profesional en español. Incluye un ejemplo de tu experiencia y un contraargumento."),
        "entrega": "texto",
        "ficha": tabela(["Parte", "Función", "Frases útiles"], [["1 · Tesis", "tu posición, clara, al principio", "Defiendo que… · Estoy convencida de que… · En mi opinión…"], ["2 · Argumentos", "razones con ejemplos o datos", "En primer lugar… · Además… · Un ejemplo claro es…"], ["3 · Contraargumento", "lo que diría el otro lado y tu respuesta", "Es cierto que…; sin embargo… · Algunos sostienen que…, pero…"], ["4 · Conclusión", "resumen y una idea final memorable", "En definitiva… · Por eso… · Al final, lo que importa es…"]])
        + '<p class="nota">Estilo: una idea por párrafo; frases de longitud variada; un ejemplo concreto vale más que tres adjetivos. Revisa con las cuatro pasadas del Módulo 9.</p>' + COLUMNA,
        "banco": ["defiendo que", "estoy convencida de que", "un ejemplo claro es", "es cierto que…; sin embargo", "algunos sostienen que", "en definitiva", "al final, lo que importa es", "la tesis", "el contraargumento", "la columna"],
        "erros": [("la tesis al final", "la tesis al principio"), ("defiendo que la empresa invierte (propuesta)", "defiendo que la empresa invierta")],
    },
    # ---------------------------------------------------------------- AULA 9
    {
        "n": 9,
        "titulo": "Seu plano de estudo depois do Chave",
        "lead": "Un plan realista para los próximos seis meses: una meta principal concreta, metas intermedias, rutina, recursos y medición.",
        "historia": [
            mc("La meta principal de Camila:", ["presentar a la dirección de Madrid sin leer", "subir de nivel en un examen", "aprender inglés"], 0),
            mc("Su meta de dos meses:", ["dirigir las reuniones del equipo", "presentar a un cliente", "mudarse a Madrid"], 0),
            mc("¿Cómo mide su progreso?", ["se graba cada mes y compara", "hace un examen cada semana", "no lo mide"], 0),
            mc("«Dentro de seis meses» significa:", ["daqui a seis meses", "há seis meses", "durante seis meses"], 0),
            mc("Una buena meta es:", ["una situación concreta", "un nivel abstracto"], 0, embaralhar=False),
            mc("«¿Cómo lo va a lograr?» es tratamiento de:", ["usted", "tú", "vos"], 0),
            mc("Escucha a Camila. ¿Qué hace cada semana?", ["dos pódcasts, una columna corta y el club de los jueves", "una clase de gramática", "nada en especial"], 0,
               audio="Tres metas: en dos meses, dirigir las reuniones del equipo; en cuatro, presentar a un cliente; en seis, a Madrid. Cada semana: dos pódcasts, una columna corta y el club de los jueves.", voz="mx"),
        ],
        "trabalho": [
            fill("«Daqui a quatro meses, quero negociar com o fornecedor em espanhol» → ___ de cuatro meses, quiero negociar con el proveedor en español.", ["Dentro"]),
            fill("«Toda semana vou ouvir dois podcasts» → ___ semana voy a escuchar dos pódcasts.", ["Cada"]),
            fill("«Vou medir meu progresso com gravações mensais» → Voy a ___ mi progreso con grabaciones mensuales.", ["medir"]),
            mc("Convierte en meta concreta: «Mejorar mi español.»", ["Hacer una presentación de 10 minutos a un cliente de Bogotá.", "Estudiar más.", "Saber todo."], 0),
            match("Une la parte del plan con su pregunta:", [["meta principal", "¿Qué quiero poder hacer en seis meses?"], ["metas intermedias", "¿Qué pasos me llevan ahí?"], ["rutina", "¿Qué hago cada semana?"], ["medición", "¿Cómo sé que avanzo?"]]),
        ],
        "missao": ("El borrador de mis metas", "Escribe el borrador de tu meta principal para los próximos seis meses y de tus tres metas intermedias. El plan completo, con las cinco partes, es tu Checkpoint del módulo."),
        "prof": ("Una meta profesional", "Basa tu meta principal en una situación profesional real que vas a vivir en los próximos seis meses: una presentación, una negociación, un viaje, una entrevista."),
        "entrega": "texto",
        "ficha": tabela(["Parte", "Pregunta", "Ejemplo"], [["1 · Meta principal", "¿Qué quiero poder hacer en seis meses?", "Presentar a la dirección sin leer."], ["2 · Metas intermedias", "¿Qué pasos me llevan ahí?", "Dirigir reuniones (2 meses), presentar a un cliente (4 meses)."], ["3 · Rutina", "¿Qué hago cada semana y cuándo?", "Dos pódcasts en el coche, una columna el domingo, el club el jueves."], ["4 · Recursos", "¿Con qué y con quién?", "Club Tu Prof, pódcasts, prensa, banco de frases, lista roja."], ["5 · Medición", "¿Cómo sé que avanzo?", "Una grabación mensual comparada con la anterior."]])
        + tabela(["Después del Chave", "Para quién"], [["Club Tu Prof", "mantener la conversación cada semana"], ["Portal", "comunicación profesional en reuniones, presentaciones y negociaciones"], ["Mentoría individual", "objetivos muy específicos o puestos de liderazgo"], ["DELE", "quien quiere un certificado oficial"]])
        + '<p class="nota">Un plan realista que cumples vale más que un plan ambicioso que abandonas en dos semanas.</p>',
        "banco": ["dentro de seis meses", "la meta principal", "las metas intermedias", "la rutina semanal", "medir el progreso", "lograr", "cumplir un plan", "abandonar", "sin leer", "el DELE"],
        "erros": [("mejorar mi español (meta vaga)", "una situación concreta"), ("en seis meses atrás", "hace seis meses / dentro de seis meses")],
    },
]
