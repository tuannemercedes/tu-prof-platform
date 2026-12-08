"""Espanhol Chave · Módulo 11 · aulas 1 a 5 (roteiro de dezembro de 2026)."""
from base import corr, fill, match, mc
from gerar import tabela

CORREO_HERRERA = ('<div class="card"><p class="k">El correo de Camila, revisado por Valeria</p><p class="es" style="margin:0"><b>Asunto:</b> Propuesta revisada y solicitud de reunión<br><br>Estimado señor Herrera:<br><br>'
                  'Le agradezco el tiempo que nos dedicó el martes pasado y sus comentarios sobre nuestra propuesta.<br><br>'
                  'Hemos preparado una nueva versión que incluye el análisis de costos y los resultados esperados para México y Colombia. Quería proponerle una segunda reunión para presentársela; ¿le vendría bien el jueves a las diez o el viernes a las once?<br><br>'
                  'Quedo a la espera de su respuesta.<br><br>Un cordial saludo,<br>Camila Rocha<br>Directora creativa · Oficina de México</p></div>')

RECLAMACION = ('<div class="card"><p class="k">La reclamación de Camila</p><p class="es" style="margin:0"><b>Asunto:</b> Reclamación · Pedido n.º 4518 · Entrega incompleta y con defectos<br><br>Estimados señores:<br><br>'
               'Les escribo en relación con el pedido n.º 4518, entregado ayer en nuestra oficina de la calle Colima. Lamentablemente, dos de las mesas llegaron rayadas y faltan cuatro de las doce sillas, como pueden ver en las fotos adjuntas.<br><br>'
               'Tenemos una reunión con un cliente el jueves, por lo que les solicitamos que sustituyan las mesas y entreguen las sillas antes del miércoles a las 18:00. En caso contrario, nos veremos obligados a cancelar la parte pendiente del pedido.<br><br>'
               'Quedamos a la espera de su confirmación.<br><br>Atentamente,<br>Camila Rocha</p></div>')

AULAS_A = [
    # ---------------------------------------------------------------- AULA 1
    {
        "n": 1,
        "titulo": "Tú, usted, vos: o tratamento pelo mundo hispânico",
        "lead": "El tratamiento cambia según el país, la jerarquía y el momento de la relación. Regla práctica: empieza con usted y espera la invitación al tú.",
        "historia": [
            mc("Al inicio, a Herrera: «¿___ sirvo un café?»", ["Le", "Te"], 0, embaralhar=False),
            mc("«Puede tutearme» significa:", ["pode me tratar por tú", "pode me chamar pelo sobrenome", "pode me dar um tapinha"], 0),
            mc("Después de la invitación, Camila dice:", ["te muestro", "le muestro"], 0, "Cambia y no vuelve atrás.", embaralhar=False),
            mc("En Bogotá, entre amigos, es común:", ["usted", "vos", "vosotros"], 0),
            mc("Pregunta natural para cambiar al tú:", ["¿Nos tuteamos?", "¿Podemos hablar de você?", "¿Usted me tutea?"], 0),
            mc("«¿Usted puede mandarme ___ propuesta?»", ["su", "tu"], 0, "Coherencia: usted → su.", embaralhar=False),
            mc("Escucha a Herrera. ¿Qué dice de su equipo de Bogotá?", ["que allá se tratan de usted hasta entre amigos", "que todos usan vos", "que no van a ver la propuesta"], 0,
               audio="Mi equipo de Bogotá también va a ver la propuesta. Allá se tratan de usted hasta entre amigos, así que no se sorprendan.", voz="mx_m4"),
        ],
        "trabalho": [
            mc("«O senhor pode me enviar o seu relatório?»", ["¿Me puede enviar su informe?", "¿Me puede enviar tu informe?", "¿El señor puede enviarme su informe?"], 0),
            mc("«Fique à vontade para me tratar por você»:", ["Puede tutearme, por favor.", "Puede llamarme de você.", "Puede usted tratarme."], 0),
            mc("Primera llamada con una directora de compras en Ciudad de México:", ["usted", "tú", "vos"], 0),
            mc("Un colega nuevo de tu edad en Madrid:", ["tú", "usted", "vosotros"], 0),
            match("Une el país con la tendencia en el trabajo:", [["España", "tú muy pronto, incluso con jefes"], ["México", "usted con clientes al principio"], ["Colombia", "usted incluso entre amigos"], ["Argentina", "vos entre colegas"]]),
        ],
        "missao": ("¿Tú o usted?", "Haz una lista de cinco personas hispanohablantes con las que hablas o podrías hablar, reales o imaginarias, y decide el tratamiento para cada una, explicando por qué en una frase."),
        "prof": ("El primer mensaje al cliente", "Escribe el primer mensaje a un cliente nuevo de otro país, en usted, y la respuesta que darías si él te pidiera que lo tutearas. Revisa la coherencia de pronombres y posesivos."),
        "entrega": "texto",
        "ficha": tabela(["País o región", "En el trabajo", "Observación"], [
            ["España", "tú muy pronto, incluso con jefes", "usted para personas mayores o situaciones muy formales"],
            ["México", "usted al principio con clientes y superiores; tú entre colegas", "se espera que el otro proponga el tú"],
            ["Colombia", "usted muy frecuente, incluso con amigos y familia", "el usted puede ser cariñoso, no distante"],
            ["Argentina, Uruguay", "vos entre colegas; usted en lo formal", "el tú casi no se usa"],
            ["Costa Rica, Centroamérica", "usted muy frecuente; vos en algunas zonas", "lo verás en la Imersión"],
            ["Perú, Chile", "usted con clientes; tú entre colegas", "en Chile, el voseo verbal aparece en lo informal"],
        ]) + '<p class="nota">Son tendencias generales, no reglas absolutas. Con un cliente o superior nuevo, empieza con «usted»; cuando te inviten al tú, cambia y no vuelvas atrás. <b>Lista roja:</b> mezclar «usted» con «tu equipo» → «su equipo».</p>',
        "banco": ["tutear", "puede tutearme", "trátame de tú", "¿nos tuteamos?", "hablar de usted", "¿le sirvo…?", "con gusto", "ya nos conocemos", "su equipo", "el voseo"],
        "erros": [("usted… tu equipo", "usted… su equipo"), ("¿será que usted podría…?", "¿podría…?")],
    },
    # ---------------------------------------------------------------- AULA 2
    {
        "n": 2,
        "titulo": "Vosotros e voseo: entender quem fala diferente",
        "lead": "Vosotros es el plural informal de España; vos, el singular informal del Río de la Plata. No necesitas usarlos, pero sí entenderlos sin esfuerzo.",
        "historia": [
            mc("«¿Habéis recibido el presupuesto?», en América:", ["¿Han recibido el presupuesto?", "¿Habéis recibido el presupuesto?", "¿Has recibido el presupuesto?"], 0),
            mc("«Quiero que lo reviséis», en América:", ["Quiero que lo revisen.", "Quiero que lo revisáis.", "Quiero que lo revises."], 0),
            mc("«Escribidme», en América:", ["Escríbanme.", "Escribidme.", "Escríbeme."], 0),
            mc("«¿Vos sabés?», con tú:", ["¿Tú sabes?", "¿Tú sabés?", "¿Usted sabe?"], 0),
            mc("«Avisame», con tú:", ["Avísame.", "Avisadme.", "Avise."], 0),
            mc("«Os paso el informe» significa:", ["les paso el informe (a ustedes)", "te paso el informe", "pasamos el informe"], 0),
            mc("Escucha a Martín. ¿Qué le pide a Camila que lleve?", ["el termo", "la yerba", "el informe"], 0,
               "«Traé el termo, que yo pongo la yerba.»", audio="Che, Cami, ¿vos sabés si mañana abren la terraza? Si vas, avisame y vamos juntos. Y traé el termo, que yo pongo la yerba.", voz="ar_m"),
        ],
        "trabalho": [
            mc("«¿Podés mandarme el archivo?» significa:", ["você pode me mandar o arquivo?", "vocês podem me mandar o arquivo?", "posso te mandar o arquivo?"], 0),
            mc("Para responder a un colega argentino, ¿tienes que usar vos?", ["No: tú o usted se entienden y se aceptan", "Sí, siempre"], 0, embaralhar=False),
            mc("«Sos muy amable»:", ["Eres muy amable.", "Es un error.", "Son muy amables."], 0),
            mc("«Sentaos, por favor», en América:", ["Siéntense, por favor.", "Siéntate, por favor.", "Sentados, por favor."], 0),
            match("Une la forma con tú o ustedes:", [["tenés", "tienes"], ["podés", "puedes"], ["habéis", "han"], ["vení", "ven"], ["decime", "dime"]]),
        ],
        "missao": ("A la caza del voseo", "Busca un video corto de un creador de contenido argentino o uruguayo y otro de España. Anota cinco formas de voseo y cinco de vosotros que escuches, con su equivalente con tú o ustedes."),
        "prof": ("Dos respuestas", "Escribe cómo responderías, en tu propio español, a dos mensajes: uno de una directora de Madrid («¿Podéis enviarme el informe hoy?») y otro de un colega de Buenos Aires («¿Vos tenés el contacto del proveedor?»)."),
        "entrega": "texto",
        "ficha": tabela(["Forma", "Vosotros (España)", "Vos (Río de la Plata)", "Tú (referencia)"], [
            ["presente", "habláis · tenéis · sois", "hablás · tenés · sos", "hablas · tienes · eres"],
            ["imperativo", "hablad · venid · escribidme", "hablá · vení · avisame", "habla · ven · avísame"],
            ["subjuntivo", "que reviséis", "que revises (o revisés)", "que revises"],
            ["pronombres", "os · vuestro", "te · tu (con «vos»)", "te · tu"],
        ]) + '<p class="nota">Pistas del voseo: el acento en la última sílaba (hablás, tenés, vení) y los irregulares que se vuelven regulares (tienes → tenés, puedes → podés, quieres → querés). Pista del vosotros: «os» y las terminaciones -áis, -éis, -ís. Solo reconocimiento: no tienes que producirlos.</p>',
        "banco": ["habéis · tenéis", "os paso", "vuestro", "escribidme", "vos sabés", "tenés · podés · querés", "sos", "vení · decime", "avisame", "che"],
        "erros": [("pensar que «sos» es un error", "«sos» = eres (voseo)"), ("confundir «os» con un artículo", "«os» = les, a ustedes (España)")],
    },
    # ---------------------------------------------------------------- AULA 3
    {
        "n": 3,
        "titulo": "Suavizar um pedido: ¿le importaría…?",
        "lead": "Pedir con cortesía: imperfecto de cortesía, condicional, imperfecto de subjuntivo y minimizadores. Uno o dos recursos, una razón clara y una propuesta.",
        "historia": [
            fill("___ pedirte algo. (imperfecto de cortesía)", ["Quería"]),
            fill("¿Te ___ (importar) revisar el presupuesto?", ["importaría"]),
            fill("Si ___ (ser) posible, nos vendría muy bien un 15 % más.", ["fuera", "fuese"]),
            fill("Nos ___ (venir) muy bien un quince por ciento más.", ["vendría"]),
            fill("Te agradecería que lo ___ (consultar) con Pilar.", ["consultaras", "consultases"]),
            mc("«Será que você poderia…?»:", ["¿Podrías…?", "¿Será que podrías…?", "¿Será que puedes…?"], 0),
            mc("Escucha a Camila. ¿Por qué necesita más presupuesto?", ["Herrera pidió dos versiones del video", "el video salió mal", "Javier se lo pidió"], 0,
               audio="Porque Herrera pidió dos versiones, una para México y otra para Colombia. Te agradecería que lo consultaras con Pilar.", voz="mx"),
        ],
        "trabalho": [
            fill("«Eu gostaria de pedir uma prorrogação» → Me ___ pedir una prórroga.", ["gustaría"]),
            mc("«O senhor se importaria de revisar até sexta?»", ["¿Le importaría revisarlo antes del viernes?", "¿Se importaría de revisarlo hasta viernes?", "¿Le importa que revisa antes del viernes?"], 0),
            mc("«Eu queria saber se seria possível antecipar o pagamento»:", ["Quería saber si sería posible adelantar el pago.", "Quería saber si fuera posible anticipar el pago.", "Quiero saber si será posible adelantar el pago."], 0),
            mc("¿Cuál suena más profesional?", ["Quería pedirle una reunión con su director: necesitamos cerrar el presupuesto esta semana.", "Disculpe que le moleste, quería preguntarle si quizás, si no es mucha molestia, sería posible…", "Quiero hablar con su director."], 0, "Un recurso, una razón clara."),
            mc("«¿Le importaría que lo ___ juntos?» (cambia el sujeto)", ["revisáramos", "revisar", "revisamos"], 0),
        ],
        "missao": ("Dos versiones", "Escribe tres pedidos reales que tienes que hacer esta semana, en el trabajo o en la vida, cada uno en dos versiones: una para un amigo y otra para alguien con más jerarquía."),
        "prof": ("Pedir más recursos", "Graba un audio pidiendo a un director más presupuesto, más plazo o más personas para un proyecto: un recurso de cortesía, una razón clara con un número y una propuesta."),
        "entrega": "audio_texto",
        "ficha": tabela(["Recurso", "Ejemplo", "Nivel"], [
            ["imperfecto de cortesía", "Quería pedirle… · Venía a preguntarle…", "neutro, muy natural"],
            ["condicional", "¿Podría…? · ¿Le importaría…? · Me gustaría…", "formal y amable"],
            ["condicional + imperfecto de subj.", "Le agradecería que… · Si fuera posible…", "muy formal"],
            ["pregunta indirecta", "¿Sabe si sería posible…? · Me preguntaba si…", "muy suave"],
            ["minimizadores", "un momento · solo · si no es molestia · cuando pueda", "reduce la presión"],
        ]) + '<p class="nota">Todos los recursos juntos suenan inseguros. Fórmula: un recurso + una razón clara + una propuesta. «¿Le importaría + infinitivo?» si la persona hace la acción; «¿le importaría que + subjuntivo?» si cambia el sujeto.</p>',
        "banco": ["quería pedirle", "¿le importaría…?", "¿podría…?", "me gustaría", "le agradecería que", "si fuera posible", "me preguntaba si", "si no es molestia", "cuando pueda", "nos vendría bien", "plantear", "la prórroga"],
        "erros": [("¿será que podría?", "¿podría?"), ("le agradecería que me envía", "le agradecería que me enviara")],
    },
    # ---------------------------------------------------------------- AULA 4
    {
        "n": 4,
        "titulo": "E-mail formal: abrir, pedir e fechar",
        "lead": "Asunto, saludo, apertura, pedido, cierre y despedida: el correo formal en español es más directo que el brasileño tradicional.",
        "historia": [
            mc("Saludo del correo a Herrera:", ["Estimado señor Herrera:", "Prezado señor Herrera,", "Apreciado Sr. Herrera,"], 0),
            fill("Le ___ el tiempo que nos dedicó el martes pasado.", ["agradezco"]),
            fill("¿Le ___ (venir) bien el jueves a las diez?", ["vendría"]),
            fill("Quedo a la ___ de su respuesta.", ["espera"]),
            mc("Despedida para un cliente:", ["Un cordial saludo,", "Atenciosamente,", "Sin más para el momento,"], 0),
            mc("Después del saludo va:", ["dos puntos", "coma", "punto"], 0),
            mc("Escucha a Valeria. ¿Cómo se empieza?", ["«Estimado señor Herrera», con dos puntos, y al grano", "«Apreciado señor», con coma", "«Prezado senhor»"], 0,
               audio="Nadie escribe así. «Estimado señor Herrera», con dos puntos, y al grano.", voz="cl"),
        ],
        "trabalho": [
            fill("«Venho por meio deste informar» → Le ___ para informarle.", ["escribo"]),
            mc("«Fico no aguardo»:", ["Quedo a la espera.", "Quedo en el aguardo.", "Fico a la espera."], 0),
            fill("«Estou à disposição para dúvidas» → Quedo a su ___ para cualquier duda.", ["disposición"]),
            corr("Reescribe: «Prezado Sr. Gómez, venho por meio deste solicitar o envio da fatura.»", ["Estimado señor Gómez: le escribo para solicitarle el envío de la factura.", "Estimado señor Gómez: Le escribo para solicitarle el envío de la factura."]),
            mc("«Atentamente» es mejor para:", ["cartas oficiales, reclamaciones e instituciones", "un cliente con quien ya trabajas", "un colega"], 0),
        ],
        "missao": ("Un correo formal", "Escribe un correo formal a una persona que no conoces, por ejemplo, la coordinadora de un curso o un posible proveedor, pidiendo información. Usa las seis partes de la tabla."),
        "prof": ("Pedir una reunión", "Escribe a un cliente real o posible un correo pidiendo una reunión, con dos opciones de horario y un motivo concreto. Revísalo con las cuatro pasadas del Módulo 9."),
        "entrega": "texto",
        "ficha": tabela(["Parte", "Fórmulas", "Evita (calco del portugués)"], [
            ["asunto", "claro y concreto: «Propuesta revisada y solicitud de reunión»", "«Reunión» sin contexto"],
            ["saludo", "Estimado señor Herrera: · Estimada Pilar: · Buenos días, Ricardo:", "«Prezado» (no existe)"],
            ["apertura", "Le agradezco… · Le escribo para… · En relación con…", "«Venho por meio deste»"],
            ["pedido", "Quería proponerle… · Le agradecería que… · ¿Le vendría bien…?", "imperativo seco"],
            ["cierre", "Quedo a la espera de su respuesta. · Quedo a su disposición.", "«Sem mais para o momento»"],
            ["despedida", "Un cordial saludo, · Saludos cordiales, · Atentamente,", "«Atentamente» para todo"],
        ]) + '<p class="nota">Dos puntos después del saludo; firma con nombre, cargo y empresa; propón opciones concretas de horario. En la duda, «Un cordial saludo» es la elección más segura.</p>' + CORREO_HERRERA,
        "banco": ["Estimado/a…:", "le escribo para", "en relación con", "le agradezco", "quería proponerle", "¿le vendría bien…?", "quedo a la espera", "quedo a su disposición", "un cordial saludo", "saludos cordiales", "atentamente", "al grano"],
        "erros": [("Prezado señor", "Estimado señor"), ("Estimado señor Herrera,", "Estimado señor Herrera:"), ("Sin más para el momento", "Quedo a la espera de su respuesta")],
    },
    # ---------------------------------------------------------------- AULA 5
    {
        "n": 5,
        "titulo": "Solicitar, reclamar e agradecer por escrito",
        "lead": "Una reclamación firme y educada: referencia, hechos, impacto, pedido concreto, plazo y consecuencia. Hechos, no emociones.",
        "historia": [
            fill("Les escribo en ___ con el pedido n.º 4518.", ["relación"]),
            fill("___, dos de las mesas llegaron rayadas.", ["Lamentablemente"]),
            fill("Les ___ que sustituyan las mesas.", ["solicitamos"]),
            mc("El plazo concreto:", ["antes del miércoles a las 18:00", "lo antes posible", "cuando puedan"], 0),
            fill("En caso ___, nos veremos obligados a cancelar la parte pendiente.", ["contrario"]),
            mc("Despedida de una reclamación:", ["Atentamente,", "Un abrazo,", "Besos,"], 0),
            mc("Escucha a Camila. ¿Cómo quiere ser en la reclamación?", ["firme, pero no dura", "muy dura", "muy suave, sin plazo"], 0,
               audio="Firme, sí. Dura, no. Queremos las sillas antes del jueves, no una pelea.", voz="mx"),
        ],
        "trabalho": [
            fill("«Infelizmente, o pagamento não foi registrado» → ___, el pago no se registró.", ["Lamentablemente"]),
            fill("«Solicitamos o reembolso em até cinco dias úteis» → Les solicitamos el reembolso en un plazo de cinco días ___.", ["hábiles", "laborables"]),
            mc("«Agradeço o apoio, foi fundamental para o lançamento»:", ["Le agradezco su apoyo, que fue clave para el lanzamiento.", "Agradezco el apoyo, fue fundamental al lanzamiento.", "Gracias por todo."], 0),
            mc("Convierte en hechos: «¡Es un absurdo! ¡Nunca más compro con ustedes!»", ["Lamentablemente, es la segunda vez que el pedido llega incompleto.", "Estamos muy indignados con ustedes.", "Exigimos una solución ya."], 0),
            match("Une el tipo con su estructura:", [["solicitar", "motivo, pedido, plazo, agradecimiento"], ["reclamar", "hechos, impacto, pedido, plazo, consecuencia"], ["agradecer", "qué, por qué importó, siguiente paso"]]),
        ],
        "missao": ("Mi reclamación", "Misión destacada del módulo (48 horas). Escribe un correo formal de reclamación a una empresa, sobre una situación real o inventada: un vuelo cancelado, un producto defectuoso, un cobro indebido. Usa las seis partes de la reclamación y cierra con «Atentamente»."),
        "prof": ("Reclamar y agradecer", "Escribe la reclamación de tu empresa a un proveedor por un incumplimiento, y después el correo de agradecimiento cuando lo resuelvan."),
        "entrega": "texto",
        "ficha": tabela(["Tipo", "Estructura", "Frases útiles"], [
            ["solicitar", "motivo, pedido, plazo, agradecimiento", "Les solicito… · Les agradecería que… · antes del…"],
            ["reclamar", "referencia, hechos, impacto, pedido concreto, plazo, consecuencia", "Lamentablemente… · Les solicitamos que… · En caso contrario…"],
            ["agradecer", "qué, por qué importó, siguiente paso", "Quería agradecerle… · Su apoyo fue clave para… · Esperamos seguir…"],
        ]) + '<p class="nota">Hechos, no emociones: el número de pedido, las fechas y las fotos hacen el trabajo. Plazo concreto, no «lo antes posible». Sin nombre: «Estimados señores:» o «Estimado equipo de atención al cliente:». «Días hábiles» en América; «días laborables» en España.</p>' + RECLAMACION,
        "banco": ["la reclamación", "el pedido n.º", "lamentablemente", "les solicitamos que", "en un plazo de", "días hábiles", "en caso contrario", "nos veremos obligados a", "adjunto las fotos", "Estimados señores:", "fue clave para", "rayado"],
        "erros": [("lo antes posible (sin plazo)", "antes del miércoles a las 18:00"), ("estamos indignados", "lamentablemente, faltan cuatro sillas")],
    },
]
