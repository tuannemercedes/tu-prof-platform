"""Capítulo IV · Actuar · semanas 40 a 43.

Regra de idioma do capítulo: só espanhol, inclusive nas notas dos erros e sem tradução
das cenas. O registro sobe: é o espanhol de quem lidera."""
from base import corr, fill, match, mc, multi, order
from construir import audio


def vf(p, verdadeiro, e=""):
    return {"t": "mc", "p": p, "o": ["Verdadero", "Falso"], "c": 0 if verdadeiro else 1, "e": e, "embaralhar": False, "tag": "verdadero o falso"}


S40 = {
    "n": 40, "es": "Liderar una reunión", "pt": "Tiempo, personas y decisiones",
    "obj": "Abrir con un objetivo, administrar el tiempo, equilibrar las voces y cerrar con decisiones, responsables y fechas.",
    "contexto": "Reunión trimestral con tres clientes. Martín habla demasiado; Rosa casi no habla. Ana conduce.",
    "cena": [
        ("Ana", "Buenos días a todos. El objetivo de esta reunión es definir las prioridades del próximo trimestre. Tenemos cuarenta minutos y tres temas: los plazos de abril, el nuevo módulo de reportes y el calendario de capacitaciones."),
        ("Ana", "Martín, es un punto importante y quiero que lo veamos con calma. Para no extendernos, ¿te parece si lo agendamos para una reunión específica el jueves? Rosa, ¿cómo lo ven ustedes desde Lima?"),
        ("Rosa", "Para nosotros, lo urgente son los reportes. Sin ellos, no podemos planificar."),
        ("Ana", "Gracias, Rosa. Retomemos el punto dos, entonces: los reportes."),
        ("Ana", "¿Alguien quiere añadir algo antes de cerrar? Bien. Quisiera resumir lo que decidimos: primero, el módulo de reportes es la prioridad y lo entregamos el 30 de abril; Francisca valida los datos de Andes antes del 15. Segundo, el tema de Martín lo vemos el jueves a las diez. Y tercero, el calendario de capacitaciones lo envío yo el lunes. Les mando el acta hoy. Muchas gracias a todos."),
    ],
    "repare": [
        "Ana nunca le quita la palabra a nadie con brusquedad. A Martín le <b>reconoce la importancia</b> del tema y le da <b>otro espacio</b>. A Rosa le da la palabra <b>por su nombre</b>, con una pregunta abierta.",
        "Decir el tiempo en voz alta («tenemos cuarenta minutos y tres temas») es un <b>acuerdo con el grupo</b>: te autoriza a cortar después sin parecer descortés.",
        "El cierre convierte la conversación en <b>decisiones con responsables y fechas</b>. Es lo que distingue a quien coordina una reunión de quien la lidera.",
    ],
    "expr": [
        ("El objetivo de esta reunión es…", "Tu herramienta para volver al foco cuando la conversación se desvía."),
        ("Tenemos treinta minutos y tres temas.", "El tiempo dicho en voz alta es un acuerdo con el grupo."),
        ("Para no extendernos, ¿te parece si…?", "Frenar con elegancia: reconoces el tema y le das otro espacio."),
        ("Rosa, ¿cómo lo ven desde Lima?", "Nombre + pregunta abierta: así incluyes a quien no se anima."),
        ("Retomemos el punto dos.", "Volver a la agenda sin discutir."),
        ("Quisiera resumir lo que decidimos.", "«Quisiera»: la forma más cortés de anunciar algo."),
    ],
    "erros": [
        ("La pauta de la reunión", "La agenda / El orden del día", "En español, «pauta» es una norma o una guía: «las pautas de la empresa»."),
        ("La ata de la reunión", "El acta / La minuta", "«Acta» en España y en buena parte de América Latina; «minuta» en México."),
        ("Terminar la reunión sin resumen", "Cerrar con decisiones, responsables y fechas", "Sin resumen, cada uno sale con una versión distinta."),
    ],
    "encontro": "Piensa en una reunión real que podrías conducir. Escribe el objetivo en una frase, los temas con su tiempo y cómo vas a cerrar.",
    "chave": "Módulo 11 · Registro formal.",
    "extra": "Velvet o El buen patrón: una reunión conducida por un líder. Anota las frases de conducción.",
    "ex": [
        {"titulo": "En la escena", "sub": "Conducir sin imponer.", "itens": [
            mc("Escucha. ¿Cómo frena Ana a Martín?", [
                "Reconoce la importancia del tema y propone verlo en otra reunión",
                "Le dice que ese tema no está en la agenda",
                "Lo deja hablar hasta que termine"], 0,
               audio="Martín, es un punto importante y quiero que lo veamos con calma. Para no extendernos, ¿te parece si lo agendamos para una reunión específica el jueves?"),
            mc("Escucha el cierre. ¿Qué tiene cada decisión?", [
                "Un responsable y una fecha",
                "Una justificación técnica",
                "Una votación del grupo"], 0,
               audio="Primero, el módulo de reportes es la prioridad y lo entregamos el 30 de abril; Francisca valida los datos de Andes antes del 15."),
            vf("Ana da la palabra a Rosa con una pregunta cerrada, de sí o no.", False, "«¿Cómo lo ven ustedes desde Lima?»: pregunta abierta y con nombre."),
        ]},
        {"titulo": "Las herramientas de quien conduce", "sub": "Tiempo, voces y cierre.", "itens": [
            match("Relaciona cada problema de una reunión con la frase que lo resuelve:", [
                ["Alguien se extiende demasiado", "Para no extendernos, ¿te parece si lo vemos aparte?"],
                ["Alguien no habla", "Diego, ¿cómo lo ves tú desde el equipo técnico?"],
                ["La conversación se desvía", "Retomemos el punto dos."],
                ["La reunión termina sin claridad", "Quisiera resumir lo que decidimos."]]),
            fill("Completa con la forma más cortés: «___ resumir lo que acordamos hoy.» (querer)", ["Quisiera"], "Imperfecto de subjuntivo de cortesía."),
            mc("¿Qué apertura da más control al que conduce?", [
                "El objetivo de hoy es cerrar el presupuesto. Tenemos treinta minutos y dos temas.",
                "Bueno, ¿empezamos? ¿Quién quiere hablar primero?",
                "Gracias por venir. Vamos viendo cómo sale."], 0),
            order("Ordena el cierre:", "Quisiera resumir lo que decidimos: Rosa envía los datos el lunes y nosotros entregamos el informe el viernes.", "Decisión + responsable + fecha."),
            multi("¿Qué frases incluyen a alguien sin presionarlo?", [
                "Rosa, me interesa mucho tu mirada: ¿cómo lo ven desde Lima?",
                "Rosa, ¿no vas a decir nada?",
                "Antes de seguir, quiero escuchar a quienes todavía no hablaron. ¿Diego?",
                "Si nadie dice nada, sigo."], [0, 2]),
        ]},
        {"titulo": "Los errores del brasileño", "sub": "Escribe la frase como la diría un nativo.", "itens": [
            corr("Les mando la pauta de la reunión mañana.", ["Les mando la agenda de la reunión mañana.", "Les mando el orden del día mañana.", "Les mando la agenda mañana."], "«Agenda» u «orden del día»."),
            corr("¿Quién va a hacer la ata?", ["¿Quién va a hacer el acta?", "¿Quién va a redactar el acta?", "¿Quién va a hacer la minuta?"], "«Acta» o «minuta»."),
            fill("Completa: «Les envío el ___ de la reunión esta tarde.»", ["acta", "resumen"], "El documento con las decisiones."),
        ]},
    ],
    "missao": ("Conducir la reunión trimestral",
               "Conduce una reunión con Martín, Rosa y Francisca: abre con objetivo y tiempo, frena a quien se extiende, incluye a quien no habla y cierra con decisiones, responsables y fechas. Si puedes, conduce también una reunión real (o parte de ella) en español esta semana.",
               "audio",
               {"situacoes": [{"titulo": "La reunión trimestral", "abre": "Tú empiezas: abre la reunión con el objetivo, el tiempo y los temas.", "falas": [
                   {"texto": "Antes de empezar, che, quiero volver a lo del año pasado, porque la verdad que el soporte nos falló varias veces y nadie nos explicó bien por qué, y además…", "audio": audio("Antes de empezar, che, quiero volver a lo del año pasado, porque la verdad que el soporte nos falló varias veces y nadie nos explicó bien por qué, y además…", "ar_m"), "dica": "Reconoce el tema de Martín y dale otro espacio: «Para no extendernos, ¿te parece si…?»."},
                   {"texto": "Por nosotros está bien.", "audio": audio("Por nosotros está bien.", "pe"), "dica": "Rosa habla poco: pregúntale por su nombre, con una pregunta abierta."},
                   {"texto": "Desde Andes necesitamos saber cuándo llegan los reportes. Sin eso no podemos cerrar el trimestre.", "audio": audio("Desde Andes necesitamos saber cuándo llegan los reportes. Sin eso no podemos cerrar el trimestre.", "cl"), "dica": "Responde, define una fecha y avanza en la agenda."},
                   {"texto": "Bueno, ¿entonces cómo quedamos?", "audio": audio("Bueno, ¿entonces cómo quedamos?", "ar_m"), "dica": "Cierra: «Quisiera resumir lo que decidimos…», con responsables y fechas."},
               ]}]}),
}

S41 = {
    "n": 41, "es": "Alinear a un equipo de otro país", "pt": "Comunicar una decisión a distancia",
    "obj": "Comunicar una decisión que tomó otra persona, explicar el porqué, definir expectativas y escuchar, adaptando el registro a cada país.",
    "contexto": "La dirección decidió centralizar el soporte técnico en São Paulo. Ana lo comunica primero al equipo de Lima y después al de Madrid.",
    "cena": [
        ("Ana", "Buenos días, equipo. Les cuento lo que se decidió ayer en la reunión de dirección. A partir de junio, el soporte técnico de nivel dos se va a centralizar en São Paulo. La dirección nos pidió que, hasta entonces, documentáramos todos los casos abiertos. Lo que esperamos de ustedes es que sigan siendo el primer contacto con los clientes: ese rol no cambia. ¿Hay algo que les preocupe?"),
        ("Diego", "Sí. Los clientes nos van a preguntar si vamos a perder calidad."),
        ("Ana", "Es una preocupación legítima. Les voy a mandar hoy un argumentario para esas conversaciones. Y cuenten conmigo para hablar con cualquier cliente que lo necesite."),
        ("Ana", "Hola, Javier; hola a todos. Os cuento lo que se decidió ayer: desde junio, el soporte de nivel dos se centraliza en São Paulo. Os pedimos que documentéis los casos abiertos antes de esa fecha. ¿Qué os parece? ¿Veis algún riesgo?"),
        ("Javier", "Lo vemos bien, pero necesitamos saber el horario de soporte, por la diferencia horaria."),
        ("Ana", "Muy buen punto. Os lo confirmo el viernes. Os mando un resumen por escrito hoy mismo."),
    ],
    "repare": [
        "El mismo mensaje, dos registros. Con Lima, <b>ustedes</b>. Con Madrid, <b>vosotros</b>, porque Ana ya conoce al equipo y quiere sonar cercana.",
        "La estructura: <b>la decisión, el porqué, lo que cambia y lo que no cambia</b>, y un espacio para las preocupaciones. Lo que no cambia («ese rol no cambia») baja la ansiedad del equipo.",
        "Ana nunca dice «no estoy de acuerdo con la dirección». Un líder comunica la decisión <b>como propia del equipo</b>, con el «se» impersonal: <b>se decidió</b>.",
    ],
    "expr": [
        ("Les cuento lo que se decidió.", "«Se» impersonal: la decisión es institucional, no personal."),
        ("La dirección nos pidió que documentáramos…", "Pedido en pasado → imperfecto de subjuntivo."),
        ("Lo que esperamos de ustedes es que…", "Expectativas claras evitan malentendidos. «Que» + subjuntivo."),
        ("¿Hay algo que les preocupe?", "Mejor escuchar la preocupación en la reunión que en el pasillo."),
        ("Es una preocupación legítima.", "Reconoces sin prometer lo que no depende de ti."),
        ("Cuenten conmigo para… · Contad conmigo para…", "El equipo se siente acompañado. Con vosotros: «contad»."),
    ],
    "erros": [
        ("Nos pidieron que enviamos", "Nos pidieron que enviáramos", "Pedido en pasado: imperfecto de subjuntivo."),
        ("Ustedes van tener que", "Ustedes van a tener que", "La perífrasis lleva siempre «a»: ir a + infinitivo."),
        ("Usar «vosotros» con Lima", "«Ustedes» en América Latina; «vosotros», solo en España", "En América Latina, «ustedes» sirve para el trato formal e informal."),
    ],
    "encontro": "Piensa en una decisión que tuviste (o tendrías) que comunicar a un equipo. Escríbela en cinco partes: decisión, porqué, qué cambia, qué no cambia y una pregunta para escuchar.",
    "chave": "Módulo 10 · Hipótesis y relatos.",
    "extra": "Hoy en EL PAÍS: un episodio, prestando atención al «vosotros» y al perfecto peninsular.",
    "ex": [
        {"titulo": "En la escena", "sub": "Una decisión, dos equipos.", "itens": [
            mc("Escucha. ¿Qué NO cambia para el equipo de Lima?", [
                "Siguen siendo el primer contacto con los clientes",
                "El horario de soporte",
                "La ciudad donde se resuelven los casos de nivel dos"], 0,
               audio="Lo que esperamos de ustedes es que sigan siendo el primer contacto con los clientes: ese rol no cambia."),
            mc("Escucha. ¿Por qué Ana usa «vosotros» con el equipo de Madrid?", [
                "Porque en España «vosotros» es el plural informal y ella conoce al equipo",
                "Porque es más formal que «ustedes»",
                "Porque Javier es su jefe"], 0, voz="mx",
               audio="Hola, Javier; hola a todos. Os cuento lo que se decidió ayer."),
            vf("Ana critica la decisión de la dirección delante del equipo.", False, "La comunica como decisión del equipo: «se decidió»."),
        ]},
        {"titulo": "Comunicar y escuchar", "sub": "Estilo indirecto, expectativas y registro.", "itens": [
            fill("La dirección dijo: «Documenten los casos». → La dirección nos pidió que ___ los casos.", ["documentáramos", "documentásemos"], "Imperfecto de subjuntivo."),
            fill("Completa: «Lo que esperamos de ustedes es que ___ (avisar) a los clientes esta semana.»", ["avisen"], "«Que» + subjuntivo."),
            match("Pasa cada frase de «ustedes» (Lima) a «vosotros» (Madrid):", [
                ["¿Qué les parece?", "¿Qué os parece?"],
                ["Les cuento lo que se decidió.", "Os cuento lo que se decidió."],
                ["Cuenten conmigo.", "Contad conmigo."],
                ["¿Ven algún riesgo?", "¿Veis algún riesgo?"]]),
            mc("Un colaborador dice: «Esto nos va a dar más trabajo». ¿Qué respuesta mantiene la confianza?", [
                "Es una preocupación legítima. Veamos juntos qué tareas podemos reorganizar.",
                "La decisión ya está tomada.",
                "Yo tampoco estoy de acuerdo, pero hay que hacerlo."], 0),
            order("Ordena la frase:", "Les cuento lo que se decidió ayer en la reunión de dirección.", "La apertura de un alineamiento."),
        ]},
        {"titulo": "Los errores del brasileño", "sub": "Escribe la frase como la diría un nativo.", "itens": [
            corr("Nos pidieron que enviamos el informe el lunes.", ["Nos pidieron que enviáramos el informe el lunes.", "Nos pidieron que enviásemos el informe el lunes."], "Imperfecto de subjuntivo."),
            corr("Ustedes van tener que actualizar el sistema.", ["Ustedes van a tener que actualizar el sistema."], "Ir a + infinitivo."),
            mc("Equipo de Lima. ¿Qué frase es la adecuada?", ["¿Qué les parece la propuesta?", "¿Qué os parece la propuesta?"], 0, "En América Latina, «ustedes»."),
        ]},
    ],
    "missao": ("Alinear a Lima y a Madrid",
               "Comunica una decisión real de tu empresa (o una inventada) primero al equipo de Lima y después al de Madrid, adaptando el registro. Responde a las preguntas de cada uno. Si puedes, haz también un alineamiento real por correo o videollamada en español.",
               "audio",
               {"situacoes": [
                   {"titulo": "El equipo de Lima", "abre": "Tú empiezas: comunica la decisión con «ustedes»: qué se decidió, por qué, qué cambia y qué no.", "falas": [
                       {"texto": "Entiendo, pero ¿esto quiere decir que vamos a perder gente en el equipo?", "audio": audio("Entiendo, pero ¿esto quiere decir que vamos a perder gente en el equipo?", "pe_m"), "dica": "Reconoce la preocupación y responde solo lo que sabes; promete confirmar lo que no."},
                       {"texto": "¿Y qué le decimos a los clientes si preguntan?", "audio": audio("¿Y qué le decimos a los clientes si preguntan?", "pe_m"), "dica": "Define lo que esperas de ellos y ofrece apoyo: «Cuenten conmigo para…»."},
                   ]},
                   {"titulo": "El equipo de Madrid", "abre": "Ahora, la misma decisión con «vosotros».", "falas": [
                       {"texto": "Vale, lo entendemos. Pero nos preocupa la diferencia horaria. ¿Quién nos atiende por la mañana?", "audio": audio("Vale, lo entendemos. Pero nos preocupa la diferencia horaria. ¿Quién nos atiende por la mañana?", "es2"), "dica": "Responde con «vosotros» y comprométete con una fecha para confirmar."},
                   ]},
               ]}),
}

S42 = {
    "n": 42, "es": "Negociación compleja", "pt": "Varias partes, intereses ocultos",
    "obj": "Negociar con varias partes, descubrir el interés detrás de cada posición y construir hipótesis en las que todos ganen.",
    "contexto": "Contrato a tres para exportar café: Cafés del Sur produce, Logística Andes transporta y Vértice pone el sistema. Las posiciones parecen incompatibles.",
    "cena": [
        ("Camilo", "Nosotros necesitamos que el café salga en marzo. Si no, perdemos la temporada."),
        ("Francisca", "En marzo no tenemos contenedores. Abril, como muy pronto."),
        ("Ana", "Pongamos todo sobre la mesa. Camilo, ¿qué pasa exactamente si el café sale en abril?"),
        ("Camilo", "El comprador de Europa abre su compra anual en abril. Si llegamos después, compra a otro productor."),
        ("Ana", "Entonces lo importante no es que salga en marzo, sino que el comprador confirme la compra en abril. Francisca, ¿qué necesitarían ustedes para tener contenedores a fines de marzo?"),
        ("Francisca", "Si tuviéramos el volumen confirmado en enero, podríamos reservar los contenedores con anticipación."),
        ("Ana", "Y si nuestro sistema le mostrara al comprador el lote disponible en tiempo real, Camilo podría cerrar la venta en abril aunque el café salga unos días después. Busquemos una solución que funcione para todos: Camilo confirma el volumen en enero, Francisca reserva los contenedores para fines de marzo y nosotros conectamos al comprador al sistema en febrero."),
        ("Camilo", "Eso sí nos sirve."),
        ("Ana", "Entonces, si entendí bien, el acuerdo es este. Propongo que hagamos una pausa, cada uno lo valide con su equipo y lo retomemos el lunes para firmar."),
    ],
    "repare": [
        "Las posiciones eran incompatibles: «marzo» contra «abril». Ana pregunta por el <b>interés detrás de cada posición</b> y descubre que el problema real no es la fecha de salida, sino la fecha de compra.",
        "Las hipótesis permiten explorar sin comprometerse: <b>si tuviéramos…, podríamos…</b>; <b>si nuestro sistema le mostrara…, Camilo podría…</b>. Si + imperfecto de subjuntivo, condicional en la otra parte.",
        "Ana no fuerza el cierre: <b>propone una pausa</b> para validar. En una negociación a varias bandas, un acuerdo que nadie validó no es un acuerdo.",
    ],
    "expr": [
        ("Si tuviéramos más plazo, podríamos…", "Hipótesis: si + imperfecto de subjuntivo, y condicional."),
        ("Pongamos todo sobre la mesa.", "Invita a todas las partes a decir lo que de verdad necesitan."),
        ("¿Qué necesitarían ustedes para aceptar…?", "Transforma un «no» en condiciones."),
        ("Lo importante no es…, sino…", "Separa la posición del interés."),
        ("Busquemos una solución que funcione para todos.", "Más natural que «ganar-ganar»."),
        ("Propongo que hagamos una pausa y lo retomemos.", "Validar antes de cerrar."),
    ],
    "erros": [
        ("Si tendríamos más plazo", "Si tuviéramos más plazo", "Después de «si» hipotético, nunca condicional: imperfecto de subjuntivo."),
        ("Una solución ganar-ganar", "Una solución en la que todos ganemos", "«Ganar-ganar» se entiende, pero suena a traducción del inglés."),
        ("Ceder sin pedir nada a cambio", "Ceder a cambio de algo", "Cada concesión, una contrapartida."),
    ],
    "encontro": "Piensa en una negociación con más de dos partes (áreas de tu empresa, proveedores, clientes). Escribe la posición de cada parte y el interés que podría haber detrás.",
    "chave": "Módulos 10 y 12.",
    "extra": "El buen patrón: observa las negociaciones en las que todos esconden un interés.",
    "ex": [
        {"titulo": "En la escena", "sub": "De las posiciones a los intereses.", "itens": [
            mc("Escucha a Camilo. ¿Cuál es su interés real?", [
                "Que el comprador europeo confirme la compra en abril",
                "Que el café salga exactamente en marzo",
                "Pagar menos por el transporte"], 0,
               audio="El comprador de Europa abre su compra anual en abril. Si llegamos después, compra a otro productor.", voz="co_m"),
            mc("Escucha a Francisca. ¿Qué necesitaría para tener contenedores antes?", [
                "El volumen confirmado en enero",
                "Un pago adicional",
                "Un mes más de plazo"], 0,
               audio="Si tuviéramos el volumen confirmado en enero, podríamos reservar los contenedores con anticipación.", voz="cl"),
            vf("Ana cierra el acuerdo en la misma reunión, sin pausas.", False, "Propone una pausa para que cada parte lo valide."),
        ]},
        {"titulo": "Hipótesis y reformulación", "sub": "La gramática de la negociación avanzada.", "itens": [
            fill("Completa: «Si ___ (tener) el volumen en enero, podríamos reservar los contenedores.»", ["tuviéramos", "tuviésemos"], "Si + imperfecto de subjuntivo."),
            fill("Completa: «Si el cliente ___ (aceptar) dos entregas, todos ganaríamos tiempo.»", ["aceptara", "aceptase"], "Hipótesis."),
            fill("Completa: «Si tuviéramos más presupuesto, ___ (poder) contratar a un socio local.»", ["podríamos"], "Condicional en la otra parte."),
            mc("Dos áreas discuten: Ventas quiere lanzar en mayo; Producto, en agosto. ¿Qué intervención busca el interés?", [
                "¿Qué pasa exactamente si lanzamos en agosto? ¿Y qué necesitaría Producto para lanzar antes?",
                "Hagamos un promedio: junio.",
                "Que decida la dirección."], 0),
            order("Ordena la reformulación:", "Lo importante no es la fecha de salida, sino la fecha de compra.", "Lo importante no es…, sino…"),
        ]},
        {"titulo": "Los errores del brasileño", "sub": "Escribe la frase como la diría un nativo.", "itens": [
            corr("Si tendríamos más plazo, podríamos incluir a Chile.", ["Si tuviéramos más plazo, podríamos incluir a Chile.", "Si tuviésemos más plazo, podríamos incluir a Chile."], "Nunca condicional después de «si»."),
            corr("Busquemos una solución ganar-ganar.", ["Busquemos una solución que funcione para todos.", "Busquemos una solución en la que todos ganemos."], "Más natural."),
            mc("¿Qué frase cede con contrapartida?", ["Podemos adelantar la entrega si ustedes confirman el volumen esta semana.", "Bueno, adelantamos la entrega.", "Está bien, como ustedes prefieran."], 0),
        ]},
    ],
    "missao": ("Una negociación a tres",
               "Conduce la negociación entre Camilo y Francisca. Pregunta por el interés detrás de cada posición, construye una hipótesis en la que todos ganen y propone validar antes de cerrar.",
               "audio",
               {"situacoes": [{"titulo": "Café, contenedores y un comprador", "abre": "Tú empiezas: abre la negociación e invita a todos a poner todo sobre la mesa.", "falas": [
                   {"texto": "Para nosotros es simple: o el café sale en marzo, o este contrato no nos sirve.", "audio": audio("Para nosotros es simple: o el café sale en marzo, o este contrato no nos sirve.", "co_m"), "dica": "No discutas la posición: pregunta qué pasa exactamente si sale en abril."},
                   {"texto": "Y nosotros en marzo no tenemos contenedores. No es una cuestión de voluntad.", "audio": audio("Y nosotros en marzo no tenemos contenedores. No es una cuestión de voluntad.", "cl"), "dica": "Pregunta qué necesitarían para tenerlos: «¿Qué necesitarían ustedes para…?»."},
                   {"texto": "Si tuviéramos la confirmación del volumen antes, podríamos intentarlo.", "audio": audio("Si tuviéramos la confirmación del volumen antes, podríamos intentarlo.", "cl"), "dica": "Construye la hipótesis que une los intereses: «Si…, podríamos…»."},
                   {"texto": "Eso me interesa, pero lo tengo que consultar con mi socio.", "audio": audio("Eso me interesa, pero lo tengo que consultar con mi socio.", "co_m"), "dica": "Resume el acuerdo y propone una pausa para validar y retomarlo."},
               ]}]}),
}

S43 = {
    "n": 43, "es": "Entrevista de trabajo I", "pt": "Trayectoria y competencias",
    "obj": "Responder sobre trayectoria y competencias con ejemplos concretos: situación, acción, resultado y aprendizaje.",
    "contexto": "Entrevista por videollamada para el puesto de directora regional de operaciones para América Latina en una multinacional. Carmen entrevista a Ana.",
    "cena": [
        ("Carmen", "Ana, cuénteme una situación en la que tuvo que liderar un equipo en un momento difícil."),
        ("Ana", "Con gusto. En mi último puesto, en Vértice, me tocó liderar la implementación en México cuando el cliente más importante amenazó con cancelar el contrato por los retrasos. El equipo estaba desmotivado y había perdido a dos personas clave. Lo que hice fue, primero, reunirme con el cliente para entender qué era innegociable para él. Después, reorganicé el equipo en dos frentes y fijé entregas semanales visibles para el cliente. Como resultado, entregamos el proyecto con dos semanas de retraso en lugar de dos meses, el cliente renovó por tres años y la rotación del equipo bajó a cero ese año."),
        ("Carmen", "¿Y qué haría diferente hoy?"),
        ("Ana", "Hablaría con el cliente un mes antes, cuando aparecieron las primeras señales. Uno de los aspectos que estoy desarrollando es justamente anticipar las conversaciones difíciles."),
    ],
    "repare": [
        "Una respuesta en tres tiempos: la <b>situación</b>, con el contexto justo; la <b>acción</b>, en primera persona («lo que hice fue…»); y el <b>resultado</b>, con números.",
        "Los pasados trabajan juntos: imperfecto para el escenario (<b>estaba desmotivado</b>), pluscuamperfecto para lo anterior (<b>había perdido</b>) e indefinido para las acciones (<b>reorganicé, fijé</b>).",
        "Ante «¿qué haría diferente?», Ana muestra <b>madurez</b>: reconoce un punto de mejora real, que ya está trabajando, sin destruirse.",
    ],
    "expr": [
        ("En mi último puesto, …", "«Puesto» es el cargo. También: «en mi posición anterior»."),
        ("Me tocó liderar un proyecto en el que…", "Un desafío que llegó a tus manos. Muy natural en América Latina."),
        ("Lo que hice fue…", "En primera persona: quieren saber qué hiciste tú."),
        ("Como resultado, …", "Siempre con un número o un hecho verificable."),
        ("Uno de mis puntos fuertes es…", "Y enseguida una prueba: «…y un ejemplo es…»."),
        ("Un aspecto que estoy desarrollando es…", "El punto débil dicho con madurez."),
    ],
    "erros": [
        ("Tengo experiencia de diez años", "Tengo diez años de experiencia", "El número va antes: diez años de experiencia."),
        ("Soy formada en Derecho", "Soy abogada / Estudié Derecho", "«Formado en» no se usa así: «licenciado en», «estudié»."),
        ("Un resultado vago: «fue muy bueno»", "Un resultado con número o hecho", "«Renovó por tres años», «la rotación bajó a cero»."),
    ],
    "encontro": "Elige tres competencias que el puesto que quieres exige. Para cada una, prepara un caso real en situación, acción, resultado y aprendizaje.",
    "chave": "Módulos 5 y 6.",
    "extra": "El método (2005): todo el proceso de selección, en español peninsular y argentino.",
    "ex": [
        {"titulo": "En la escena", "sub": "Situación, acción, resultado.", "itens": [
            mc("Escucha. ¿Qué hizo Ana primero?", [
                "Se reunió con el cliente para entender qué era innegociable",
                "Contrató a dos personas nuevas",
                "Pidió más plazo a la dirección"], 0,
               audio="Lo que hice fue, primero, reunirme con el cliente para entender qué era innegociable para él."),
            mc("Escucha. ¿Cuál de estos NO es un resultado que Ana menciona?", [
                "Un aumento de presupuesto",
                "El cliente renovó por tres años",
                "La rotación del equipo bajó a cero"], 0,
               audio="Como resultado, entregamos el proyecto con dos semanas de retraso en lugar de dos meses, el cliente renovó por tres años y la rotación del equipo bajó a cero ese año."),
            vf("Ante «¿qué haría diferente?», Ana dice que no cambiaría nada.", False, "Reconoce un punto de mejora real."),
        ]},
        {"titulo": "Contar con precisión", "sub": "Los pasados de una buena respuesta.", "itens": [
            match("Relaciona cada parte de la respuesta con su ejemplo:", [
                ["Situación", "El cliente más importante amenazaba con cancelar."],
                ["Acción", "Reorganicé el equipo en dos frentes."],
                ["Resultado", "El cliente renovó por tres años."],
                ["Aprendizaje", "Hoy hablaría con el cliente un mes antes."]]),
            fill("Completa: «Cuando llegué, el equipo ya ___ (perder) a dos personas.»", ["había perdido"], "Pluscuamperfecto: lo anterior al relato."),
            fill("Completa: «El equipo ___ (estar) desmotivado cuando asumí el proyecto.»", ["estaba"], "Imperfecto: el escenario."),
            mc("¿Qué respuesta es más fuerte en una entrevista?", [
                "Lo que hice fue renegociar los plazos con el proveedor; como resultado, ahorramos un 15 %.",
                "El equipo hizo un muy buen trabajo y todo salió bien.",
                "Siempre fui muy dedicada y responsable."], 0, "Acción en primera persona + resultado medible."),
            order("Ordena la frase:", "Uno de los aspectos que estoy desarrollando es delegar más.", "El punto débil, con madurez."),
        ]},
        {"titulo": "Los errores del brasileño", "sub": "Escribe la frase como la diría un nativo.", "itens": [
            corr("Tengo experiencia de quince años en logística.", ["Tengo quince años de experiencia en logística."], "El número va antes."),
            corr("Soy formado en Ingeniería.", ["Soy ingeniero.", "Estudié Ingeniería.", "Soy licenciado en Ingeniería."], "«Estudié», «soy ingeniero»."),
            mc("¿Cuál de estas frases cierra mejor la respuesta?", [
                "Como resultado, reducimos los costos un 12 % en seis meses.",
                "El resultado fue muy bueno.",
                "Al final, todo salió bien gracias al equipo."], 0, "Un resultado con número o hecho verificable."),
        ]},
    ],
    "missao": ("Entrevista por competencias",
               "Carmen te entrevista para el puesto que quieres (o que te gustaría tener). Responde a cada pregunta con un caso real: situación, acción, resultado y aprendizaje.",
               "audio",
               {"situacoes": [{"titulo": "Entrevista con Carmen", "falas": [
                   {"texto": "Buenos días. Para empezar, cuénteme brevemente su trayectoria y por qué este puesto tiene sentido para usted.", "audio": audio("Buenos días. Para empezar, cuénteme brevemente su trayectoria y por qué este puesto tiene sentido para usted.", "us_f"), "dica": "Trayectoria en un minuto, terminando en lo que buscas."},
                   {"texto": "Cuénteme una situación en la que tuvo que tomar una decisión difícil sin toda la información.", "audio": audio("Cuénteme una situación en la que tuvo que tomar una decisión difícil sin toda la información.", "us_f"), "dica": "Situación, acción en primera persona, resultado con número."},
                   {"texto": "¿Y cuál diría que es su principal punto fuerte? Deme un ejemplo.", "audio": audio("¿Y cuál diría que es su principal punto fuerte? Deme un ejemplo.", "us_f"), "dica": "«Uno de mis puntos fuertes es…, y un ejemplo es…»."},
                   {"texto": "¿Y qué aspecto está desarrollando hoy?", "audio": audio("¿Y qué aspecto está desarrollando hoy?", "us_f"), "dica": "Un punto real, que ya estás trabajando, sin destruirte."},
               ]}]}),
}
