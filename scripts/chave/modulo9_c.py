"""Espanhol Chave · Módulo 9 · aulas 7 a 10."""
from base import corr, fill, match, mc
from gerar import tabela

CORREO = ('<div class="card"><p class="k">El correo de Camila, ya revisado</p><p class="es" style="margin:0"><b>Asunto:</b> Mi respuesta a tu propuesta<br><br>Hola, Javier:<br><br>'
          'Gracias por la confianza. Lo he pensado con calma y acepto la propuesta: me encantaría dirigir la creación de la oficina de México.<br><br>'
          'El martes hablé con mi directora, que me apoya, así que puedo empezar el 1 de marzo. Antes de que firmemos, te pido dos cosas: que Renata participe en la selección del equipo creativo y que tengamos una reunión mensual para revisar los objetivos.<br><br>'
          'Cuando hayas revisado estos puntos, avísame y te envío mis datos para el contrato.<br><br>Un abrazo,<br>Camila</p></div>')

AULAS_C = [
    # ---------------------------------------------------------------- AULA 7
    {
        "n": 7,
        "titulo": "Por e para: os casos difíceis",
        "lead": "«Por» mira hacia atrás (causa, agente, persona que motiva); «para», hacia delante (objetivo, destinatario). Y las expresiones fijas, que se aprenden como bloques.",
        "historia": [
            fill("___ ahora tenemos el contrato, la oficina y dos candidatos.", ["Por", "por"]),
            mc("Lo demás está ___ hacer. (pendiente)", ["por", "para"], 0, embaralhar=False),
            mc("Fue diseñado ___ el equipo de Javier. (quién lo hizo)", ["por", "para"], 0, embaralhar=False),
            mc("___ ser diciembre, esto parece marzo.", ["Para", "Por"], 0, "Comparación con lo esperado.", embaralhar=False),
            mc("Gracias por quedarte hasta tarde: lo hiciste ___ el equipo. (motivo)", ["por", "para"], 0, embaralhar=False),
            mc("«Por cierto» significa:", ["aliás, a propósito", "com certeza", "por certo, sem dúvida"], 0),
            mc("Escucha a Renata. ¿Por qué manda la lista por correo?", ["por si acaso", "porque Camila se la pidió", "para que la firme Javier"], 0,
               "«Por si acaso, te mando la lista por correo.»", audio="Por si acaso, te mando la lista por correo. Y gracias por quedarte hasta tarde: lo hiciste por el equipo.", voz="mx_f2"),
        ],
        "trabalho": [
            fill("«Pelo jeito, o cliente não leu o e-mail» → Por lo ___, el cliente no leyó el correo.", ["visto"]),
            fill("«Por via das dúvidas, envio de novo» → Por si ___, lo envío otra vez.", ["acaso"]),
            mc("«A campanha foi criada pela agência»:", ["La campaña fue creada por la agencia.", "La campaña fue creada para la agencia.", "La campaña fue creada pela agencia."], 0),
            mc("Lo hice ___ ti. (es un regalo)", ["para", "por"], 0, embaralhar=False),
            match("Une la expresión con su sentido:", [["por ahora", "por enquanto"], ["por lo visto", "pelo jeito"], ["por si acaso", "por via das dúvidas"], ["por cierto", "aliás"], ["por suerte", "por sorte"]]),
        ],
        "missao": ("Mi semana, con por", "Escribe un mensaje a un amigo contándole tu semana con seis expresiones fijas de la aula: por ahora, por cierto, por lo visto, por si acaso, por lo menos y por suerte."),
        "prof": ("El estado del proyecto", "Escribe el estado de un proyecto para tu jefe: lo que está hecho, lo que está por hacer, quién diseñó qué («fue diseñado por…»), y una nota con «por si acaso» y otra con «por cierto»."),
        "entrega": "texto",
        "ficha": tabela(["Por", "Para"], [
            ["Lo hice por ti. (por tu causa, en tu lugar)", "Lo hice para ti. (es un regalo para ti)"],
            ["Trabajo por mi familia. (motivo)", "Trabajo para una empresa española. (destino)"],
            ["Fue diseñado por el equipo. (agente)", "Fue diseñado para el equipo. (destinatario)"],
            ["Está por hacer. (pendiente)", "Para ser diciembre, hace calor. (comparación)"],
        ]) + tabela(["Expresión", "En portugués"], [["por ahora", "por enquanto"], ["por cierto", "aliás, a propósito"], ["por lo visto", "pelo jeito"], ["por si acaso", "por via das dúvidas"], ["por lo menos", "pelo menos"], ["por poco", "por pouco"], ["por suerte", "por sorte"], ["para siempre", "para sempre"], ["no estar para bromas", "não estar para brincadeiras"]])
        + '<p class="nota"><b>Lista roja:</b> «por cierto» no significa «com certeza»; para eso, «seguro», «claro», «sin duda». «Estar por» en América suele ser «estar a punto de»; en España, «estar pendiente».</p>',
        "banco": ["por ahora", "por cierto", "por lo visto", "por si acaso", "por lo menos", "por poco", "por suerte", "estar por + infinitivo", "para ser…", "para mí", "lo hice por ti", "no estar para bromas"],
        "erros": [("por cierto (com certeza)", "seguro / sin duda"), ("fue diseñado para el equipo (quién lo hizo)", "fue diseñado por el equipo")],
    },
    # ---------------------------------------------------------------- AULA 8
    {
        "n": 8,
        "titulo": "Pensar en, depender de: verbos com preposição",
        "lead": "Los verbos con preposición más usados, sobre todo donde el portugués usa otra. Y tres trampas de la lista roja: acordarse, asistir y gustar.",
        "historia": [
            fill("Me acuerdo mucho ___ ustedes.", ["de"]),
            mc("Pueden contar ___.", ["conmigo", "con mí", "comigo"], 0),
            fill("¿En qué ___ (consistir) el trabajo nuevo?", ["consiste"]),
            fill("Sueño ___ esto desde que llegué.", ["con"]),
            fill("Me di cuenta ___ que estaba lista.", ["de"]),
            mc("«Acordei às seis»:", ["Me desperté a las seis.", "Me acordé a las seis.", "Acordé a las seis."], 0, "«Acordarse» es lembrar; «acordar», decidir."),
            mc("Escucha a Camila. ¿En qué piensa cuando abre un archivo viejo?", ["en su antiguo equipo", "en Javier", "en México"], 0,
               "«Pienso en ustedes cada vez que abro un archivo viejo.»", audio="Nunca. Pienso en ustedes cada vez que abro un archivo viejo.", voz="mx"),
        ],
        "trabalho": [
            mc("«Assisti à palestra do diretor»:", ["Asistí a la charla del director.", "Asistí la charla del director.", "Vi a la charla del director."], 0),
            fill("«Combinamos de entregar na sexta» → ___ en entregar el viernes.", ["Quedamos"]),
            mc("«O fornecedor demorou uma semana para responder»:", ["El proveedor tardó una semana en contestar.", "El proveedor tardó una semana para contestar.", "El proveedor demoró una semana para contestar."], 0),
            fill("Todo depende ___ la aprobación.", ["de"]),
            match("Une el verbo con su preposición:", [["pensar", "en"], ["soñar", "con"], ["acordarse", "de"], ["asistir", "a"], ["tardar", "en"]]),
        ],
        "missao": ("Sueños y recuerdos", "Graba un audio de un minuto sobre tus sueños y tus recuerdos: con qué sueñas, de qué te acuerdas de tu infancia, en qué piensas antes de dormir, con quién cuentas siempre. Usa al menos seis verbos de la tabla."),
        "prof": ("Mi puesto", "Escribe la descripción de tu puesto para tu perfil profesional: «Mi trabajo consiste en…, dependo de…, cuento con un equipo de…, asisto a…». Que no haya ni una preposición traducida."),
        "entrega": "audio_texto",
        "ficha": tabela(["Español", "En portugués", "Ejemplo"], [
            ["acordarse de", "lembrar-se de", "Me acuerdo de ustedes."], ["pensar en", "pensar em", "Pienso en el proyecto."], ["soñar con", "sonhar com", "Sueño con viajar."],
            ["contar con", "contar com", "Cuento contigo."], ["consistir en", "consistir em", "Consiste en dirigir…"], ["tardar en", "demorar para", "Tardó dos días en contestar."],
            ["darse cuenta de", "perceber", "Me di cuenta de que…"], ["casarse con · enamorarse de", "casar com · apaixonar-se por", "Se enamoró de Madrid."],
            ["asistir a", "comparecer a", "Asistí a la reunión."], ["quedar en", "combinar de", "Quedamos en vernos el lunes."],
        ]) + '<p class="nota"><b>Lista roja:</b> «acordar» sin «se» es decidir («acordamos una fecha»); lembrar es «acordarse de»; despertar es «despertarse». «Asistir a» es estar presente; «assistir TV» es «ver la tele». «Me gusta el café», nunca «me gusta de café».</p>',
        "banco": ["acordarse de", "olvidarse de", "pensar en", "soñar con", "contar con", "consistir en", "tardar en", "darse cuenta de", "asistir a", "quedar en", "despertarse", "acordar (decidir)"],
        "erros": [("me acordé a las seis", "me desperté a las seis"), ("tardó dos días para", "tardó dos días en"), ("me gusta de", "me gusta")],
    },
    # ---------------------------------------------------------------- AULA 9
    {
        "n": 9,
        "titulo": "A pessoal e outros detalhes",
        "lead": "La «a» antes de personas y los detalles de artículo, preposición y posesivo que delatan el portugués.",
        "historia": [
            mc("Hablé con mi directora ___ jueves.", ["el", "en el", "en"], 0),
            mc("Llegué ___ casa pensando en la propuesta.", ["a", "en"], 0, embaralhar=False),
            fill("Conozco ___ tu equipo.", ["a"]),
            fill("Admiro ___ Renata.", ["a"]),
            mc("Me duele ___ cabeza.", ["la", "mi"], 0, "Con partes del cuerpo, artículo y pronombre.", embaralhar=False),
            mc("¿Cuál está bien?", ["Tengo dos hermanos.", "Tengo a dos hermanos."], 0, "Con «tener», sin «a».", embaralhar=False),
            mc("Escucha a Valeria. ¿Cuántos errores hay en la primera línea?", ["dos", "uno", "tres"], 0,
               "«Dos errores en una línea.»", audio="«Hablé con mi directora en el jueves y llegué en casa pensando en la propuesta.» Dos errores en una línea.", voz="cl"),
        ],
        "trabalho": [
            mc("«Liguei para o cliente na terça»:", ["Llamé al cliente el martes.", "Llamé el cliente en el martes.", "Llamé para el cliente en martes."], 0),
            mc("«15% das vendas vêm do Chile»:", ["El 15 % de las ventas viene de Chile.", "15 % de las ventas viene de Chile.", "El 15 % de ventas vienen del Chile."], 0),
            mc("«Entrei na empresa há três anos»:", ["Entré en la empresa hace tres años.", "Entré en la empresa hay tres años.", "Entré a la empresa ha tres años."], 0),
            corr("Corrige: «Visité mi abuela en el domingo.»", ["Visité a mi abuela el domingo."], "«A» personal y días sin «en»."),
            corr("Corrige: «Me corté mi dedo.»", ["Me corté el dedo."], "Partes del cuerpo con artículo."),
        ],
        "missao": ("Mis mensajes, con lupa", "Toma tres mensajes que escribiste en español en el último mes, en la comunidad o en el trabajo, y búscales estos detalles: «a» personal, días, llegar a, partes del cuerpo, porcentajes y «hace». Anota lo que encontraste."),
        "prof": ("El resumen de la semana", "Escribe un resumen de cinco líneas de tu última semana de trabajo con al menos dos personas, un día, un porcentaje y un tiempo pasado. Revísalo con la tabla antes de enviarlo."),
        "entrega": "texto",
        "ficha": '<p>Con una persona concreta, o un animal querido, el objeto directo lleva «a»: «veo a María», «llamé a Javier», «quiero a mi perro». Con cosas, no: «veo la oficina». Con «tener», no: «tengo dos hermanos». Con personas indeterminadas, puede ir sin «a»: «buscamos diseñadores».</p>'
        + tabela(["En portugués", "Error típico", "Correcto"], [
            ["na segunda-feira", "en el lunes", "el lunes"], ["chegar em casa", "llegar en casa", "llegar a casa"], ["ir no escritório", "ir en la oficina", "ir a la oficina"],
            ["minha cabeça dói", "me duele mi cabeza", "me duele la cabeza"], ["lavo minhas mãos", "lavo mis manos", "me lavo las manos"], ["20% dos clientes", "20 % de los clientes", "el 20 % de los clientes"],
            ["às 3h", "a las 3h", "a las tres · a las 15:00"], ["há dois anos", "hay dos años", "hace dos años"],
        ]) + '<p class="nota"><b>Lista roja:</b> «veo María» sin «a». «Entrar en» es lo más común en España y «entrar a», en parte de América; los dos se aceptan. Cuidado con el exceso: «veo a la oficina» está mal.</p>',
        "banco": ["veo a María", "llamé a…", "conozco a…", "tengo (sin a)", "el lunes", "llegar a casa", "ir a la oficina", "me duele la cabeza", "me lavo las manos", "el 20 % de", "hace dos años", "el borrador"],
        "erros": [("conozco tu director", "conozco a tu director"), ("en el lunes", "el lunes"), ("hay dos años", "hace dos años")],
    },
    # ---------------------------------------------------------------- AULA 10
    {
        "n": 10,
        "titulo": "Revisar o próprio texto: as quatro passadas",
        "lead": "Revisar un texto importante con método: sentido, verbos, lista roja y forma. Y el correo de Camila, revisado y enviado.",
        "historia": [
            mc("La primera pasada de Valeria es:", ["el sentido", "los acentos", "los verbos"], 0),
            corr("«Cuando firmaremos»", ["Cuando firmemos"], "Aula 1."),
            corr("«Para tú revisar»", ["Para que revises"], "Aula 2."),
            corr("«En el martes»", ["El martes"], "Aula 9."),
            mc("Después de «Hola, Javier» va:", ["dos puntos", "coma", "punto"], 0),
            mc("Un truco para encontrar errores:", ["leer el texto en voz alta", "leerlo más rápido", "leerlo solo una vez"], 0),
            mc("Escucha a Valeria. ¿En qué orden hay que revisar?", ["sentido, verbos, lista roja, acentos y puntuación", "acentos, verbos, sentido", "solo la lista roja"], 0,
               audio="Primero, léelo entero: ¿se entiende qué le dices a Javier? Ahora solo los verbos. Después, la lista roja. Y al final, acentos y puntuación.", voz="cl"),
        ],
        "trabalho": [
            fill("«Obrigada pela confiança» → Gracias ___ la confianza.", ["por"]),
            fill("«Antes que assinemos» → Antes de que ___ (firmar, nosotros).", ["firmemos"]),
            mc("«Quando você tiver revisado, me avise»:", ["Cuando lo hayas revisado, avísame.", "Cuando lo habrás revisado, avísame.", "Cuando lo tengas revisado, me avises."], 0),
            corr("Pasada 3: «En el lunes conocí el nuevo director.»", ["El lunes conocí al nuevo director."]),
            corr("Pasada 3: «Me acordé que tenía una reunión y llegué en la sala tarde.»", ["Me acordé de que tenía una reunión y llegué a la sala tarde.", "Me acordé de que tenía una reunión y llegué tarde a la sala."]),
        ],
        "missao": ("Mi texto del Módulo 5, reescrito", "Misión destacada del módulo. Recupera el texto que escribiste en el Checkpoint del Módulo 5, el relato de tu fin de semana (si no lo tienes, usa cualquier texto antiguo tuyo de la comunidad). Revísalo con las cuatro pasadas y reescríbelo con todo lo que sabes ahora. Envía las dos versiones, la antigua y la nueva, con una lista de lo que cambiaste. Tienes 48 horas."),
        "prof": ("Un correo real, antes y después", "Aplica las cuatro pasadas a un correo real en español que tengas que enviar esta semana. Envía la versión de antes y la de después de la revisión."),
        "entrega": "texto",
        "ficha": tabela(["Pasada", "Foco", "Preguntas"], [
            ["1 · Sentido", "el mensaje", "¿Se entiende qué quiero? ¿El pedido está claro? ¿Sobra algo?"],
            ["2 · Verbos", "tiempos y modos", "¿Pasado correcto? ¿Subjuntivo después de cuando, para que, no creo que, quiero que?"],
            ["3 · Lista roja", "los calcos del portugués", "¿«A» personal? ¿Preposiciones de los verbos? ¿Artículos con días y porcentajes? ¿Falsos amigos?"],
            ["4 · Forma", "la superficie", "¿Acentos? ¿Signos ¿ ¡? ¿Días y meses en minúscula? ¿Dos puntos después del saludo?"],
        ]) + '<p class="nota">Lee el texto en voz alta: el oído encuentra lo que el ojo no ve. Si es muy importante, déjalo descansar unos minutos antes de la pasada final.</p>' + CORREO,
        "banco": ["revisar en pasadas", "leer en voz alta", "gracias por la confianza", "lo he pensado con calma", "acepto la propuesta", "me apoya", "antes de que firmemos", "te pido dos cosas", "el asunto", "un abrazo"],
        "erros": [("cuando firmaremos", "cuando firmemos"), ("Hola, Javier,", "Hola, Javier:")],
    },
]
