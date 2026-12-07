"""Capítulo IV · Actuar · semanas 44 a 47."""
from base import corr, fill, match, mc, multi, order
from cap4_a import vf
from construir import audio

S44 = {
    "n": 44, "es": "Entrevista de trabajo II", "pt": "Las preguntas que incomodan",
    "obj": "Responder las preguntas difíciles (por qué te vas, cuánto quieres ganar) y hacer las preguntas de quien ya piensa como alguien del puesto.",
    "contexto": "Segunda etapa de la entrevista de Ana con Carmen: por qué quiere salir de Vértice, su expectativa salarial y sus preguntas al final.",
    "cena": [
        ("Carmen", "Ana, ¿por qué quiere dejar Vértice?"),
        ("Ana", "Vértice me dio la oportunidad de crecer en América Latina y estoy muy agradecida. Hoy busco un desafío en el que pueda liderar la operación de toda la región, con equipos en varios países. Esta posición es exactamente eso."),
        ("Carmen", "¿Y cuál es su expectativa salarial?"),
        ("Ana", "Considerando el alcance regional del puesto, mi expectativa salarial está en torno a cuarenta y cinco mil reales mensuales, más el bono anual. Estaría abierta a conversarlo dentro del paquete completo."),
        ("Carmen", "Muy bien. ¿Tiene alguna pregunta para nosotros?"),
        ("Ana", "Sí, dos. Me gustaría saber cómo mide la empresa el éxito en este puesto durante el primer año. Y ¿cuáles serían los próximos pasos del proceso?"),
    ],
    "repare": [
        "Sobre la salida, Ana no habla mal de su empresa: habla de <b>lo que busca</b>. «Busco un desafío en el que pueda…»: subjuntivo para algo que todavía no tiene.",
        "Sobre el salario, da <b>un número concreto con su justificación</b> («considerando el alcance regional») y deja espacio para negociar con el condicional: <b>estaría abierta a conversarlo</b>.",
        "Al final, sus preguntas muestran que ya piensa como alguien que ocupa el puesto: <b>cómo se mide el éxito</b> y <b>cuáles son los próximos pasos</b>.",
    ],
    "expr": [
        ("Busco un desafío en el que pueda…", "«En el que» + subjuntivo: algo que buscas y aún no tienes."),
        ("Mi expectativa salarial está en torno a…", "«En torno a», «alrededor de»: un número sin cerrarlo del todo."),
        ("Estaría abierta a conversarlo.", "El condicional muestra flexibilidad sin debilidad."),
        ("¿Cómo mide la empresa el éxito en este puesto?", "La pregunta de quien ya piensa en resultados."),
        ("¿Cuáles serían los próximos pasos del proceso?", "Cierra con claridad y muestra interés."),
        ("Me interesa mucho esta posición porque…", "Termina siempre con tu motivación y una razón concreta."),
    ],
    "erros": [
        ("Mi pretensión salarial", "Mi expectativa salarial / aspiración salarial", "«Pretensión» suena arrogante en español: «tiene muchas pretensiones»."),
        ("Salario líquido", "Salario neto", "Neto (después de impuestos) y bruto."),
        ("Hablar mal de la empresa actual", "Busco un nuevo desafío / crecer en…", "Hablar de lo que buscas, no de lo que te molesta."),
    ],
    "encontro": "Escribe tu respuesta a las tres preguntas que más temes en una entrevista (por qué te vas, salario, un error grande o un vacío en el currículum) y dos preguntas para hacer al final.",
    "chave": "Módulo 10 · Hipótesis y relatos.",
    "extra": "Un artículo de carrera sobre entrevistas en una fuente hispana. Anota una pregunta para hacer al entrevistador.",
    "ex": [
        {"titulo": "En la escena", "sub": "Tres momentos delicados.", "itens": [
            mc("Escucha. ¿Cómo explica Ana por qué quiere salir?", [
                "Habla de lo que busca: liderar la operación de toda la región",
                "Dice que en Vértice no la valoran",
                "Dice que quiere ganar más"], 0,
               audio="Vértice me dio la oportunidad de crecer en América Latina y estoy muy agradecida. Hoy busco un desafío en el que pueda liderar la operación de toda la región, con equipos en varios países."),
            mc("Escucha. ¿Cómo responde Ana sobre el salario?", [
                "Da un número con su justificación y se abre a conversar el paquete",
                "Dice que prefiere que la empresa haga una oferta",
                "Pregunta cuánto paga la empresa"], 0,
               audio="Considerando el alcance regional del puesto, mi expectativa salarial está en torno a cuarenta y cinco mil reales mensuales, más el bono anual. Estaría abierta a conversarlo dentro del paquete completo."),
            vf("Ana termina la entrevista sin preguntas para no parecer insegura.", False, "Hace dos preguntas de quien ya piensa en el puesto."),
        ]},
        {"titulo": "Seguridad y cortesía", "sub": "Subjuntivo, condicional y la pregunta justa.", "itens": [
            fill("Completa: «Busco un puesto en el que ___ (poder) liderar equipos internacionales.»", ["pueda"], "Algo que buscas: subjuntivo."),
            fill("Completa: «___ (estar) abierto a conversar el paquete completo.»", ["Estaría"], "Condicional de flexibilidad."),
            mc("¿Cuál es la mejor respuesta a «¿por qué quiere dejar su empresa?»?", [
                "Aprendí muchísimo allí; hoy busco un desafío en el que pueda liderar a nivel regional.",
                "Mi jefe no reconoce mi trabajo.",
                "Porque aquí van a pagar más."], 0),
            multi("¿Qué preguntas conviene hacer al final de una entrevista?", [
                "¿Cómo mide la empresa el éxito en este puesto durante el primer año?",
                "¿Cuántos días de vacaciones tengo desde el primer mes?",
                "¿Cuáles serían los próximos pasos del proceso?",
                "¿Cuál es el mayor desafío del equipo hoy?"], [0, 2, 3], "Preguntas de alguien que piensa en resultados."),
            order("Ordena la frase:", "Mi expectativa salarial está en torno a treinta mil reales mensuales.", "Un número con «en torno a»."),
        ]},
        {"titulo": "Los errores del brasileño", "sub": "Escribe la frase como la diría un nativo.", "itens": [
            corr("Mi pretensión salarial es de veinte mil reales.", ["Mi expectativa salarial es de veinte mil reales.", "Mi expectativa salarial está en torno a veinte mil reales.", "Mi aspiración salarial es de veinte mil reales."], "«Expectativa» o «aspiración»."),
            corr("¿Ese valor es el salario líquido?", ["¿Ese valor es el salario neto?", "¿Ese monto es el salario neto?", "¿Es el salario neto?"], "«Neto»."),
            mc("¿Qué frase evita hablar mal de la empresa actual?", ["Busco un nuevo desafío con alcance regional.", "Allí no hay futuro.", "Mi jefe es muy difícil."], 0),
        ]},
    ],
    "missao": ("Las preguntas que más temes",
               "Carmen te hace las preguntas más incómodas de una entrevista. Responde con seguridad y termina con tus dos preguntas. Antes de grabar, escribe aquí tu expectativa salarial y su justificación (puedes usar un valor ficticio).",
               "audio_texto",
               {"situacoes": [{"titulo": "Segunda etapa con Carmen", "falas": [
                   {"texto": "Hablemos con franqueza: ¿por qué quiere dejar su empresa actual?", "audio": audio("Hablemos con franqueza: ¿por qué quiere dejar su empresa actual?", "us_f"), "dica": "Habla de lo que buscas: «Busco un desafío en el que pueda…»."},
                   {"texto": "Veo en su currículum un periodo de casi un año sin trabajo formal. ¿Qué pasó?", "audio": audio("Veo en su currículum un periodo de casi un año sin trabajo formal. ¿Qué pasó?", "us_f"), "dica": "Explica con calma y muestra lo que hiciste o aprendiste en ese tiempo."},
                   {"texto": "¿Y cuál es su expectativa salarial?", "audio": audio("¿Y cuál es su expectativa salarial?", "us_f"), "dica": "Un número con contexto y «estaría abierto/a a conversarlo»."},
                   {"texto": "Perfecto. ¿Tiene alguna pregunta para nosotros?", "audio": audio("Perfecto. ¿Tiene alguna pregunta para nosotros?", "us_f"), "dica": "Dos preguntas: cómo se mide el éxito y los próximos pasos."},
               ]}]}),
}

S45 = {
    "n": 45, "es": "Networking y eventos", "pt": "Entrar, conectar y salir",
    "obj": "Entrar en una conversación, presentarse en una frase, conectar a otras personas, salir con elegancia y dejar un próximo paso.",
    "contexto": "Congreso de logística en Bogotá. Ana se suma a un grupo, conoce a Andrés y lo presenta a Camilo.",
    "cena": [
        ("Ana", "Hola, ¿puedo sumarme? Estaba escuchando lo que decían sobre trazabilidad y me pareció muy interesante."),
        ("Andrés", "¡Claro! Andrés Mejía, mucho gusto. ¿Y tú a qué te dedicas?"),
        ("Ana", "Ana Ribeiro. Dirijo las operaciones de Vértice para América Latina; trabajamos con inventarios en tiempo real. ¿Y tú?"),
        ("Andrés", "Estoy en innovación en un banco. Estamos buscando justamente soluciones de trazabilidad para clientes del agro."),
        ("Ana", "Entonces tienes que conocer a Camilo. ¡Camilo! Te presento a Andrés, que trabaja en innovación en un banco. Camilo es gerente de Cafés del Sur y ya usa nuestro sistema en sus fincas."),
        ("Ana", "Andrés, me encantaría seguir la conversación con más calma. ¿Te parece si conectamos por LinkedIn y agendamos un café la semana que viene?"),
        ("Andrés", "Perfecto. Te escribo."),
        ("Ana", "Fue un gusto. Los dejo conversar; voy a saludar a una colega de Madrid."),
    ],
    "repare": [
        "Ana entra con un <b>motivo real</b>: el tema de la conversación. Se presenta en una frase (quién es, qué hace) y devuelve la pregunta.",
        "El gesto más valioso de un evento: <b>conectar a dos personas</b> que pueden ayudarse, con el motivo de la presentación. La persona más recordada no es la que más habla: es la que conecta.",
        "Sale con un <b>próximo paso concreto</b> (LinkedIn y un café) y una <b>excusa elegante</b> para dejar la conversación.",
    ],
    "expr": [
        ("¿Puedo sumarme?", "La entrada más natural. Mejor con un motivo: «estaba escuchando…»."),
        ("¿Y tú a qué te dedicas?", "La pregunta clásica. Más formal: «¿Y usted a qué se dedica?»."),
        ("Te presento a Camilo, que trabaja en…", "Presentar a dos personas con un motivo."),
        ("Me encantaría seguir la conversación.", "Convierte la charla en un próximo paso."),
        ("¿Te parece si conectamos por LinkedIn?", "Concreto y fácil de aceptar."),
        ("Fue un gusto. Te dejo seguir.", "Salir es tan importante como entrar."),
    ],
    "erros": [
        ("«Prazer»", "Mucho gusto / Un placer / Encantado", "«Placer» solo no se usa como saludo."),
        ("Vamos a marcar un café", "Tomemos un café un día de estos", "«Marcar» no se usa para quedar: «quedar», «agendar», «tomar un café»."),
        ("Te adiciono en LinkedIn", "Te agrego en LinkedIn", "«Agregar», o «conectamos por LinkedIn»."),
    ],
    "encontro": "Prepara tu presentación de evento en una frase (quién eres y qué haces) y piensa a quién de tu red podrías presentar a quién, y por qué.",
    "chave": "Módulos 1 y 11.",
    "extra": "Actualiza el título y el resumen de tu LinkedIn en español.",
    "ex": [
        {"titulo": "En la escena", "sub": "La persona que conecta.", "itens": [
            mc("Escucha. ¿Con qué motivo entra Ana en el grupo?", [
                "El tema de la trazabilidad que estaban discutiendo",
                "Quiere vender su sistema",
                "Busca a Camilo"], 0,
               audio="Hola, ¿puedo sumarme? Estaba escuchando lo que decían sobre trazabilidad y me pareció muy interesante."),
            mc("Escucha. ¿Por qué Ana presenta a Andrés y Camilo?", [
                "Porque Andrés busca soluciones de trazabilidad para el agro y Camilo ya usa el sistema",
                "Porque son del mismo país",
                "Para salir de la conversación"], 0,
               audio="Te presento a Andrés, que trabaja en innovación en un banco. Camilo es gerente de Cafés del Sur y ya usa nuestro sistema en sus fincas."),
            vf("Ana sale de la conversación sin explicar por qué.", False, "«Voy a saludar a una colega de Madrid»: una excusa elegante."),
        ]},
        {"titulo": "Entrar, conectar, salir", "sub": "Las frases de un buen evento.", "itens": [
            match("Relaciona cada momento con su frase:", [
                ["Entrar", "¿Puedo sumarme? Estaban hablando de…"],
                ["Presentarte", "Dirijo el área comercial de una empresa de software."],
                ["Conectar", "Te presento a Lucía, que también trabaja con…"],
                ["Salir", "Fue un gusto. Te dejo seguir."]]),
            mc("¿Qué presentación en una frase funciona mejor en un evento?", [
                "Soy Ana; dirijo las operaciones de Vértice para América Latina.",
                "Bueno, yo trabajo en una empresa, en el área de… es un poco complicado de explicar.",
                "Soy Ana. Me encanta viajar."], 0),
            fill("Completa: «Me ___ seguir la conversación con más calma.» (encantar)", ["encantaría"], "Condicional de cortesía."),
            order("Ordena la frase:", "¿Te parece si conectamos por LinkedIn y tomamos un café la semana que viene?", "Un próximo paso concreto."),
            multi("¿Qué frases sirven para salir de una conversación con elegancia?", [
                "Fue un gusto. Te dejo seguir; voy a saludar a un colega.",
                "Bueno, chau.",
                "Me voy a buscar algo de tomar; ¿seguimos por LinkedIn?",
                "Ya me aburrí."], [0, 2]),
        ]},
        {"titulo": "Los errores del brasileño", "sub": "Escribe la frase como la diría un nativo.", "itens": [
            corr("Vamos a marcar un café la semana que viene.", ["Tomemos un café la semana que viene.", "Quedemos para un café la semana que viene.", "Agendemos un café la semana que viene."], "«Tomar», «quedar», «agendar»."),
            corr("Te adiciono en LinkedIn.", ["Te agrego en LinkedIn.", "Te agrego a LinkedIn."], "«Agregar»."),
            mc("Al conocer a alguien, ¿qué dices?", ["Mucho gusto.", "Placer.", "Prazer."], 0),
        ]},
    ],
    "missao": ("El seguimiento",
               "Escribe (y, si puedes, envía) un mensaje de seguimiento en LinkedIn, en español, para alguien que conociste o que te gustaría conocer: recuerda dónde se conocieron, el motivo para seguir hablando y un próximo paso concreto. Pega aquí el texto.",
               "texto"),
}

S46 = {
    "n": 46, "es": "Malas noticias", "pt": "Avisar antes, con un plan",
    "obj": "Comunicar un retraso, un error o un problema con responsabilidad, sin rodeos y con un plan.",
    "contexto": "Una entrega para el Grupo Altamira se va a retrasar dos semanas. Ana llama a Jorge antes de que él se entere por otra vía.",
    "cena": [
        ("Ana", "Jorge, buenos días. Gracias por atenderme. Tengo que comunicarle algo importante sobre la entrega de Monterrey."),
        ("Jorge", "Dígame."),
        ("Ana", "Lamentablemente, no vamos a poder entregar el día 20. Se había previsto la integración con su sistema de cobro para el lunes, pero ayer detectamos un problema de seguridad que tenemos que resolver antes. Prefiero entregar dos semanas después que entregar algo que no sea seguro."),
        ("Jorge", "Ana, eso nos complica mucho. Ya anunciamos el lanzamiento."),
        ("Ana", "Lo entiendo, y asumimos la responsabilidad. Ya estamos trabajando en la corrección con un equipo dedicado. Les propongo el siguiente plan: el día 20 activamos las tiendas que no dependen del cobro, para que el lanzamiento se mantenga, y el 3 de junio completamos la integración. Le voy a enviar un informe cada dos días hasta la entrega."),
        ("Jorge", "Está bien. Gracias por avisar a tiempo."),
    ],
    "repare": [
        "La noticia llega <b>en la primera frase después del saludo</b>, entera, sin rodeos ni charla previa.",
        "La causa en una frase, con el pluscuamperfecto y el «se» impersonal: <b>se había previsto…, pero…</b>. Explica sin buscar culpables. Y luego: <b>asumimos la responsabilidad</b>.",
        "Ana escucha el impacto y llega con un <b>plan que reduce el daño</b> y un seguimiento. Al final, Jorge le agradece: una mala noticia bien dada fortalece la confianza.",
    ],
    "expr": [
        ("Tengo que comunicarles algo importante.", "Prepara al otro, en una frase."),
        ("Lamentablemente, no vamos a poder entregar el día 20.", "La noticia, entera, en la primera frase."),
        ("Se había previsto…, pero…", "Pluscuamperfecto + «se» impersonal: lo planeado y el cambio."),
        ("Asumimos la responsabilidad.", "Sin culpar al sistema, al proveedor ni a otro equipo."),
        ("Ya estamos trabajando en…", "Muestra que la solución ya empezó."),
        ("Les propongo el siguiente plan.", "El plan con fechas: lo que convierte el problema en gestión."),
    ],
    "erros": [
        ("Infelizmente", "Lamentablemente / Desafortunadamente", "«Infelizmente» no existe en español."),
        ("La culpa fue del sistema", "Hubo una falla, y asumimos la responsabilidad", "Culpar a otro destruye la confianza."),
        ("Se atrasó un poquito (para minimizar)", "Va a haber un retraso de dos semanas", "Minimizar hace que el cliente desconfíe de todo lo demás."),
    ],
    "encontro": "Piensa en una mala noticia real o probable de tu trabajo. Escríbela en cinco frases: aviso, noticia, causa, responsabilidad y plan con fechas.",
    "chave": "Módulo 9 · Precisión.",
    "extra": "Un comunicado público de una empresa sobre un problema: marca las fórmulas de responsabilidad.",
    "ex": [
        {"titulo": "En la escena", "sub": "La llamada que nadie quiere hacer.", "itens": [
            mc("Escucha. ¿Cuándo da Ana la noticia?", [
                "En la primera frase después del saludo",
                "Después de hablar de los avances del proyecto",
                "Al final de la llamada"], 0,
               audio="Lamentablemente, no vamos a poder entregar el día 20."),
            mc("Escucha. ¿Qué propone Ana para que el lanzamiento se mantenga?", [
                "Activar el día 20 las tiendas que no dependen del cobro",
                "Postergar todo el lanzamiento",
                "Entregar sin resolver el problema de seguridad"], 0,
               audio="El día 20 activamos las tiendas que no dependen del cobro, para que el lanzamiento se mantenga, y el 3 de junio completamos la integración."),
            vf("Ana culpa al equipo técnico por el problema.", False, "«Asumimos la responsabilidad»."),
        ]},
        {"titulo": "Responsabilidad y plan", "sub": "Pluscuamperfecto, «se» impersonal y fechas.", "itens": [
            fill("Completa: «Se ___ (prever) la entrega para el lunes, pero detectamos un error.»", ["había previsto"], "Pluscuamperfecto impersonal."),
            mc("¿Qué frase comunica el retraso con responsabilidad?", [
                "Va a haber un retraso de dos semanas; asumimos la responsabilidad y ya estamos trabajando en la solución.",
                "Se atrasó un poquito por culpa del proveedor.",
                "Tuvimos unos problemitas, pero nada grave."], 0),
            match("Relaciona cada parte de la llamada con su frase:", [
                ["Aviso", "Tengo que comunicarle algo importante."],
                ["Noticia", "Lamentablemente, no vamos a poder entregar el día 20."],
                ["Causa", "Se había previsto…, pero detectamos un problema."],
                ["Plan", "Les propongo el siguiente plan."]]),
            order("Ordena la frase:", "Lamentablemente, no vamos a poder entregar el informe el viernes.", "La noticia entera."),
            multi("¿Qué hace que una mala noticia fortalezca la confianza?", [
                "Avisar antes de que el cliente se entere por otra vía",
                "Minimizar el problema",
                "Llegar con un plan y fechas",
                "Explicar quién tuvo la culpa"], [0, 2]),
        ]},
        {"titulo": "Los errores del brasileño", "sub": "Escribe la frase como la diría un nativo.", "itens": [
            corr("Infelizmente, la entrega se va a retrasar.", ["Lamentablemente, la entrega se va a retrasar.", "Desafortunadamente, la entrega se va a retrasar."], "«Lamentablemente»."),
            corr("La culpa fue del sistema.", ["Hubo una falla en el sistema, y asumimos la responsabilidad.", "Hubo una falla, y asumimos la responsabilidad."], "Asumir, no culpar."),
            mc("¿Qué frase evita minimizar el problema?", ["Va a haber un retraso de dos semanas.", "Se atrasó un poquito.", "Hay un pequeño detalle con la fecha."], 0),
        ]},
    ],
    "missao": ("Llamar a Jorge con una mala noticia",
               "Escribe aquí el guion de una mala noticia real o probable de tu trabajo (aviso, noticia, causa, responsabilidad y plan). Después, da la noticia a Jorge, que va a reaccionar de verdad.",
               "audio_texto",
               {"situacoes": [{"titulo": "Jorge recibe la noticia", "abre": "Tú empiezas: saluda y da la noticia en la primera frase después del saludo.", "falas": [
                   {"texto": "¿Cómo que no? Esto ya lo habíamos acordado hace un mes. ¿Qué pasó?", "audio": audio("¿Cómo que no? Esto ya lo habíamos acordado hace un mes. ¿Qué pasó?", "mx2"), "dica": "La causa en una frase: «Se había previsto…, pero…». Asume la responsabilidad."},
                   {"texto": "Mire, esto nos deja en una posición muy difícil con nuestra dirección.", "audio": audio("Mire, esto nos deja en una posición muy difícil con nuestra dirección.", "mx2"), "dica": "Escucha el impacto, reconócelo y presenta tu plan con fechas."},
                   {"texto": "¿Y cómo sé que la nueva fecha no se va a mover también?", "audio": audio("¿Y cómo sé que la nueva fecha no se va a mover también?", "mx2"), "dica": "Ofrece seguimiento concreto: informes, un responsable, un punto de control."},
               ]}]}),
}

S47 = {
    "n": 47, "es": "Conversaciones difíciles", "pt": "Escucha y firmeza",
    "obj": "Conducir una conversación de conflicto o de desempeño con escucha y firmeza, hasta un acuerdo de los dos lados.",
    "contexto": "Videollamada individual. El día anterior, Sergio, coordinador en Lima, contradijo a Ana con dureza delante del cliente.",
    "cena": [
        ("Ana", "Sergio, gracias por el tiempo. Me gustaría que habláramos de lo que pasó ayer en la reunión con Pacífico."),
        ("Sergio", "Sí, me imaginé."),
        ("Ana", "Cuando dijiste delante de Rosa que el plazo que yo había propuesto era imposible, el cliente empezó a dudar de todo el plan. Me preocupa que el cliente perciba que no estamos alineados. Antes de seguir, ¿cómo lo estás viviendo tú?"),
        ("Sergio", "Mira, Ana, el plazo es imposible. Mi equipo ya está trabajando los sábados y nadie me preguntó antes de proponerlo."),
        ("Ana", "Tienes razón en algo importante: debí consultarte antes. Eso lo voy a cambiar. Al mismo tiempo, necesito que los desacuerdos los hablemos entre nosotros antes de las reuniones con clientes. ¿Qué te ayudaría a llegar a esas reuniones con la información que necesitas?"),
        ("Sergio", "Una reunión de quince minutos el día anterior."),
        ("Ana", "Hecho. Acordemos cómo seguimos: yo te consulto los plazos antes de proponerlos, tú me traes los desacuerdos antes de la reunión con el cliente, y nos vemos quince minutos el día anterior a cada reunión importante. Y hoy revisamos juntos el plazo de Pacífico con números reales."),
    ],
    "repare": [
        "Ana abre sin rodeos y describe <b>un hecho y su impacto</b>, sin atacar a la persona. Después <b>escucha</b>: «¿cómo lo estás viviendo tú?».",
        "Cuando Sergio tiene razón, ella <b>lo reconoce</b> («debí consultarte antes»). Pero no renuncia a lo que necesita: lo pide con claridad, con <b>necesito que</b> + subjuntivo.",
        "La conversación termina con un <b>acuerdo de los dos lados</b>. Escucha y firmeza al mismo tiempo: eso es liderazgo.",
    ],
    "expr": [
        ("Me gustaría que habláramos de lo que pasó.", "Apertura firme y respetuosa, con imperfecto de subjuntivo."),
        ("Me preocupa que…", "Hablas de tu preocupación, no del defecto del otro. Con subjuntivo."),
        ("¿Cómo lo estás viviendo tú?", "Abre espacio para la otra versión de los hechos."),
        ("Necesito que…", "El pedido claro, sin disculpas. «Que» + subjuntivo."),
        ("¿Qué te ayudaría a…?", "La solución se construye con la otra persona."),
        ("Acordemos cómo seguimos.", "Un acuerdo con compromisos de los dos lados."),
    ],
    "erros": [
        ("Necesito que tú haces", "Necesito que hagas", "«Necesitar que» + subjuntivo."),
        ("Me preocupa que no entregó", "Me preocupa que no haya entregado", "«Preocupar que» + subjuntivo: aquí, perfecto de subjuntivo."),
        ("«Tú siempre…» (generalizar)", "«La semana pasada, en la reunión…» (un hecho concreto)", "Las generalizaciones ponen a la otra persona a la defensiva."),
    ],
    "encontro": "Piensa en una conversación difícil que estás evitando. Escribe la apertura, el hecho con su impacto, la pregunta para escuchar y lo que necesitas.",
    "chave": "Módulo 12 · Matices y autonomía.",
    "extra": "El Encargado: observa los conflictos de convivencia y el tono rioplatense.",
    "ex": [
        {"titulo": "En la escena", "sub": "Escuchar sin renunciar.", "itens": [
            mc("Escucha. ¿Cómo describe Ana lo que pasó?", [
                "Con un hecho concreto y su impacto en el cliente",
                "Diciendo que Sergio es poco profesional",
                "Pidiéndole que no vuelva a hablar en las reuniones"], 0,
               audio="Cuando dijiste delante de Rosa que el plazo que yo había propuesto era imposible, el cliente empezó a dudar de todo el plan."),
            mc("Escucha. ¿En qué le da la razón Ana a Sergio?", [
                "En que debió consultarlo antes de proponer el plazo",
                "En que el plazo es imposible",
                "En que su equipo debe trabajar menos"], 0,
               audio="Tienes razón en algo importante: debí consultarte antes. Eso lo voy a cambiar."),
            vf("Al final, solo Sergio asume compromisos.", False, "Los dos: Ana consulta los plazos y Sergio trae los desacuerdos antes."),
        ]},
        {"titulo": "Escucha y firmeza", "sub": "La gramática de las conversaciones difíciles.", "itens": [
            fill("Completa: «Necesito que ___ (avisar, tú) antes de cambiar la fecha.»", ["avises"], "Necesitar que + subjuntivo."),
            fill("Completa: «Me preocupa que el equipo no ___ (recibir) la información a tiempo la semana pasada.»", ["haya recibido"], "Perfecto de subjuntivo."),
            fill("Completa: «Me gustaría que ___ (hablar, nosotros) de lo que pasó ayer.»", ["habláramos", "hablásemos"], "Imperfecto de subjuntivo."),
            match("Relaciona cada paso con su frase:", [
                ["Abrir", "Me gustaría que habláramos de lo que pasó."],
                ["Escuchar", "¿Cómo lo estás viviendo tú?"],
                ["Pedir", "Necesito que los desacuerdos los hablemos antes."],
                ["Acordar", "Acordemos cómo seguimos."]]),
            mc("¿Qué frase describe un hecho sin generalizar?", [
                "Ayer, en la reunión con Pacífico, dijiste delante del cliente que el plazo era imposible.",
                "Tú siempre me contradices.",
                "Nunca apoyas al equipo."], 0),
        ]},
        {"titulo": "Los errores del brasileño", "sub": "Escribe la frase como la diría un nativo.", "itens": [
            corr("Necesito que tú haces el informe hoy.", ["Necesito que hagas el informe hoy.", "Necesito que tú hagas el informe hoy."], "Subjuntivo: hagas."),
            corr("Me preocupa que el proveedor no entregó a tiempo.", ["Me preocupa que el proveedor no haya entregado a tiempo."], "Perfecto de subjuntivo."),
            mc("¿Qué apertura evita poner a la otra persona a la defensiva?", ["Me gustaría que habláramos de lo que pasó ayer.", "Tú siempre haces lo mismo.", "Tenemos un problema contigo."], 0),
        ]},
    ],
    "missao": ("La conversación con Sergio",
               "Conduce la conversación difícil con Sergio: abre, describe el hecho y su impacto, escucha, reconoce lo que corresponde, pide lo que necesitas y cierra con un acuerdo. Después, trae la semana que viene el borrador del guion de tu Travesía.",
               "audio",
               {"situacoes": [{"titulo": "Sergio, después de la reunión", "abre": "Tú empiezas: abre la conversación y describe el hecho y su impacto, sin generalizar.", "falas": [
                   {"texto": "Mira, yo solo dije la verdad. Ese plazo no se puede cumplir y alguien tenía que decirlo.", "audio": audio("Mira, yo solo dije la verdad. Ese plazo no se puede cumplir y alguien tenía que decirlo.", "pe_m"), "dica": "No discutas el plazo todavía: pregunta cómo lo está viviendo."},
                   {"texto": "Mi equipo ya trabaja los sábados y nadie me consultó antes de prometerle eso al cliente.", "audio": audio("Mi equipo ya trabaja los sábados y nadie me consultó antes de prometerle eso al cliente.", "pe_m"), "dica": "Reconoce lo que es justo y, al mismo tiempo, di lo que necesitas: «Necesito que…»."},
                   {"texto": "Está bien. ¿Y qué propones?", "audio": audio("Está bien. ¿Y qué propones?", "pe_m"), "dica": "Pregunta qué le ayudaría y cierra con un acuerdo de los dos lados: «Acordemos cómo seguimos»."},
               ]}]}),
}
