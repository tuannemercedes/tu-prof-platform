"""Espanhol Chave · Módulo 11 · aulas 6 a 9."""
from base import corr, fill, match, mc
from gerar import tabela

INFORME = ('<div class="card"><p class="k">El párrafo del informe, en registro formal</p><p class="es" style="margin:0">En cuanto a los resultados, el primer trimestre ha superado las previsiones. Asimismo, hemos recuperado la relación con el cliente del café. '
           'No obstante, la contratación avanza más despacio de lo previsto. Por consiguiente, proponemos ampliar el plazo de selección hasta abril. Cabe destacar que el presupuesto se ha ejecutado al cien por cien.</p></div>')

CUATRO = ('<div class="card"><p class="k">La misma noticia, cuatro mensajes</p><p class="es" style="margin:0"><b>A Diego (WhatsApp):</b> ¡¡Firmamos!! 🎉 Al final Herrera dijo que sí. Hoy invito yo las cervezas.<br><br>'
          '<b>Al equipo (chat interno):</b> Chicos, Herrera acaba de firmar. Gracias a todos por el esfuerzo de estas semanas. El lunes nos reunimos para planificar la producción.<br><br>'
          '<b>A Pilar y Javier (correo):</b> Asunto: Firma del contrato con el cliente del café. Hola, Pilar y Javier: os confirmo que hoy hemos firmado el contrato anual con el cliente del café. Adjunto el documento y el plan de producción. Un saludo, Camila.<br><br>'
          '<b>A Herrera (correo):</b> Estimado Ricardo: muchas gracias por la confianza en nuestro equipo. Será un placer trabajar con ustedes. La próxima semana le enviaremos el calendario de producción. Un cordial saludo, Camila.</p></div>')

AULAS_B = [
    # ---------------------------------------------------------------- AULA 6
    {
        "n": 6,
        "titulo": "Acabo de, vuelvo a, llevo años: perífrases",
        "lead": "Las perífrasis dan la foto del momento: qué acaba de pasar, qué sigue en curso, qué se repite y qué está a punto de ocurrir.",
        "historia": [
            fill("___ tres meses trabajando en México. (nosotros)", ["Llevamos"]),
            fill("___ de presentar la propuesta revisada. (nosotros)", ["Acabamos"]),
            fill("Estamos a punto ___ cerrar el contrato.", ["de"]),
            mc("Seguimos ___ dos personas para el equipo.", ["buscando", "a buscar", "buscar"], 0, "Seguir + gerundio."),
            fill("___ a reunirnos con ellos la semana pasada. (de nuevo)", ["Volvimos"]),
            mc("«Tenho visto ótimos relatórios»:", ["Últimamente estoy viendo muy buenos informes.", "He visto muy buenos informes.", "Tengo visto muy buenos informes."], 0, "La promesa del Módulo 5: «tenho + particípio» no es «he + participio»."),
            mc("Escucha a Camila. ¿Qué dejaron de hacer?", ["presentar sin datos", "reunirse con el cliente", "buscar personas"], 0,
               audio="Volvimos a reunirnos con ellos la semana pasada. Dejamos de presentar sin datos: ahora cada propuesta empieza por los números.", voz="mx"),
        ],
        "trabalho": [
            fill("«Acabei de receber o contrato» → ___ de recibir el contrato.", ["Acabo"]),
            mc("«Há duas semanas estou sem resposta do fornecedor»:", ["Llevo dos semanas sin respuesta del proveedor.", "Llevo dos semanas que no tengo respuesta.", "Hay dos semanas sin respuesta del proveedor."], 0),
            fill("«Vamos ajustando o plano conforme os resultados» → Vamos ___ el plan según los resultados.", ["ajustando"]),
            mc("«Tenho estudado muito ultimamente»:", ["Últimamente estoy estudiando mucho.", "He estudiado mucho últimamente.", "Tengo estudiado mucho."], 0),
            match("Une la perífrasis con su sentido:", [["acabar de", "pasó hace muy poco"], ["volver a", "repetición"], ["dejar de", "interrupción"], ["estar a punto de", "inminencia"], ["llevar + gerundio", "duración hasta ahora"]]),
        ],
        "missao": ("La foto de mi vida", "Graba un audio de un minuto con la «foto» de tu vida ahora: qué acabas de hacer, qué llevas tiempo haciendo, qué dejaste de hacer, qué volviste a hacer y qué estás a punto de empezar."),
        "prof": ("La diapositiva de estado", "Prepara la primera diapositiva de un informe de estado de tu proyecto, con cinco frases con perífrasis: «Llevamos…, acabamos de…, seguimos…, estamos a punto de…, dejamos de…»."),
        "entrega": "audio_texto",
        "ficha": tabela(["Perífrasis", "Significa", "En portugués"], [
            ["acabar de + infinitivo", "algo que pasó hace muy poco", "acabar de"], ["volver a + infinitivo", "repetición", "voltar a, de novo"],
            ["llevar + tiempo + gerundio", "duración hasta ahora", "há X tempo fazendo"], ["seguir / continuar + gerundio", "continuidad", "continuar fazendo"],
            ["dejar de + infinitivo", "interrupción", "parar de, deixar de"], ["empezar a · ponerse a + infinitivo", "inicio", "começar a, pôr-se a"],
            ["estar a punto de + infinitivo", "inminencia", "estar prestes a"], ["ir + gerundio", "progreso gradual", "ir fazendo"],
        ]) + '<p class="nota"><b>Lista roja:</b> «tenho trabalhado muito» no es «he trabajado mucho»: «últimamente estoy trabajando mucho» o «llevo semanas trabajando mucho». «Seguir» siempre con gerundio: «sigo trabajando», nunca «sigo a trabajar». Con «llevar», la negación usa «sin»: «llevo dos semanas sin hablar con él».</p>',
        "banco": ["acabar de", "volver a", "llevar + gerundio", "llevar … sin", "seguir + gerundio", "dejar de", "ponerse a", "estar a punto de", "ir + gerundio", "últimamente", "adelante", "compartir pantalla"],
        "erros": [("sigo a trabajar", "sigo trabajando"), ("tengo trabajado mucho", "últimamente estoy trabajando mucho"), ("acabo de recibí", "acabo de recibir")],
    },
    # ---------------------------------------------------------------- AULA 7
    {
        "n": 7,
        "titulo": "No obstante, por lo tanto: conectores formais",
        "lead": "La misma información, otro registro: conectores formales al principio de la frase, con coma, dos o tres por párrafo.",
        "historia": [
            mc("___ los resultados, el trimestre ha superado las previsiones.", ["En cuanto a", "Sobre que", "Inclusive"], 0),
            mc("___, hemos recuperado la relación con el cliente. (añadir)", ["Asimismo", "No obstante", "Por consiguiente"], 0),
            mc("___, la contratación avanza más despacio. (contraste)", ["No obstante", "Asimismo", "En cuanto a"], 0),
            mc("___, proponemos ampliar el plazo. (consecuencia)", ["Por consiguiente", "Sin embargo", "Asimismo"], 0),
            fill("___ destacar que el presupuesto se ha ejecutado al cien por cien.", ["Cabe"]),
            mc("«Porém» en español:", ["no obstante, sin embargo", "porém", "pero también"], 0),
            mc("Escucha a Renata. ¿Qué escribió primero?", ["frases cortas, como un chat", "un informe perfecto", "una lista de números"], 0,
               audio="Escribí: «Tuvimos buenos resultados. Pero la contratación está lenta. Y el presupuesto se acabó.» ¿Está bien?", voz="mx_f2"),
        ],
        "trabalho": [
            fill("«Com relação ao prazo, precisamos de mais duas semanas» → Con ___ al plazo, necesitamos dos semanas más.", ["respecto"]),
            mc("«Inclusive o diretor aprovou»:", ["Incluso el director lo aprobó.", "Inclusive el director lo aprobó.", "Hasta inclusive el director."], 0),
            mc("«Em suma, o projeto é viável»:", ["En definitiva, el proyecto es viable.", "En suma que el proyecto es viable.", "Aliás, el proyecto es viable."], 0),
            corr("Reescribe en registro formal: «Pero el equipo está cansado.»", ["No obstante, el equipo muestra signos de cansancio.", "Sin embargo, el equipo está cansado.", "No obstante, el equipo está cansado."]),
            match("Une la función con el conector formal:", [["añadir", "asimismo"], ["contrastar", "no obstante"], ["consecuencia", "por consiguiente"], ["introducir un tema", "en cuanto a"], ["concluir", "en definitiva"]]),
        ],
        "missao": ("El párrafo de informe", "Escribe un párrafo de 100 palabras sobre un tema de tu ciudad o de tu país, como si fuera para un informe: un tema, dos datos, un contraste, una consecuencia y una conclusión, con cinco conectores formales."),
        "prof": ("El resumen ejecutivo", "Escribe el resumen ejecutivo de un proyecto o de un trimestre de tu área, en un párrafo, con la estructura de la aula. Termina con «en definitiva» y una recomendación."),
        "entrega": "texto",
        "ficha": tabela(["Función", "Conversación", "Registro formal"], [
            ["ordenar", "primero, después", "en primer lugar · en segundo lugar · por último"], ["añadir", "y, también, además", "asimismo · igualmente · por otra parte"],
            ["introducir un tema", "sobre…", "en cuanto a · con respecto a · en lo que se refiere a"], ["contrastar", "pero", "no obstante · sin embargo · ahora bien"],
            ["consecuencia", "entonces, así que", "por consiguiente · por lo tanto · en consecuencia"], ["destacar", "lo importante es", "cabe destacar que · conviene señalar que"],
            ["concluir", "bueno, en fin", "en resumen · en definitiva · en conclusión"],
        ]) + '<p class="nota"><b>Lista roja:</b> «porém» no existe (no obstante, sin embargo); «inclusive» con sentido de «até mesmo» es «incluso»; «aliás» es «por cierto» o «además», nunca «alias». En un informe, el perfecto suena natural en España («ha superado») y el indefinido en América («superó»): elige uno y sé coherente.</p>' + INFORME,
        "banco": ["en primer lugar", "asimismo", "por otra parte", "en cuanto a", "con respecto a", "no obstante", "ahora bien", "por consiguiente", "en consecuencia", "cabe destacar que", "en definitiva", "incluso"],
        "erros": [("porém", "no obstante / sin embargo"), ("inclusive el director", "incluso el director"), ("alias (aliás)", "además / por cierto")],
    },
    # ---------------------------------------------------------------- AULA 8
    {
        "n": 8,
        "titulo": "O mesmo recado para o amigo e para o diretor",
        "lead": "La misma noticia en cuatro registros: amigo, colega, liderazgo y cliente. Antes de escribir: quién lee, qué relación tienen y qué necesita saber.",
        "historia": [
            mc("El mensaje con emoji es para:", ["Diego", "Pilar", "Herrera"], 0),
            mc("«Os confirmo» es para:", ["Pilar y Javier (España)", "el cliente", "el equipo de México"], 0),
            mc("Versión formal de «mandar»:", ["enviar", "despachar", "echar"], 0),
            mc("Versión formal de «arreglar»:", ["solucionar", "componer", "ajeitar"], 0),
            mc("Versión formal de «conseguir»:", ["lograr", "obtener que", "pegar"], 0),
            mc("¿Por qué Camila usa «le» con Ricardo en el correo?", ["prudencia: el correo queda registrado y otros pueden leerlo", "porque se enfadó con él", "porque no lo conoce"], 0),
            mc("Escucha el mensaje al equipo. ¿Qué pasa el lunes?", ["se reúnen para planificar la producción", "firman el contrato", "van a cenar"], 0,
               audio="Chicos, Herrera acaba de firmar. Gracias a todos por el esfuerzo de estas semanas. El lunes nos reunimos para planificar la producción.", voz="mx"),
        ],
        "trabalho": [
            mc("«Consegui o desconto» (para la dirección):", ["Logramos el descuento.", "Pillamos el descuento.", "Conseguí el descontón."], 0),
            fill("«Já resolvi o problema» (para el cliente) → El problema ya está ___.", ["solucionado", "resuelto"]),
            fill("«A reunião mudou para quarta» (para el cliente) → Le ___ de que la reunión se traslada al miércoles.", ["informo"]),
            mc("«La reunión del lunes se cambia al miércoles», a tu hermano:", ["Oye, al final lo del lunes es el miércoles.", "Estimado hermano: le informo de que…", "Pilar, te escribo para avisarte…"], 0),
            match("Une el destinatario con el cierre:", [["amigo", "emoji, invitación"], ["colega", "próximo paso"], ["liderazgo", "Un saludo"], ["cliente", "Un cordial saludo"]]),
        ],
        "missao": ("Una noticia, cuatro personas", "Elige una noticia de tu vida, por ejemplo, un cambio de casa o un viaje, y escríbela para cuatro personas: un amigo, un familiar mayor, un colega y una persona que no conoces bien."),
        "prof": ("Cuatro destinatarios", "Elige una noticia real de tu trabajo y escríbela para cuatro destinatarios: chat del equipo, tu jefe directo, la dirección y un cliente. Compara la longitud y el vocabulario de cada versión."),
        "entrega": "texto",
        "ficha": tabela(["Elemento", "Amigo", "Colega", "Liderazgo", "Cliente"], [
            ["saludo", "ninguno, o ¡Oye!", "Chicos · Hola, equipo", "Hola, Pilar y Javier:", "Estimado Ricardo:"],
            ["tratamiento", "tú", "tú, vosotros o ustedes", "tú (España)", "usted por escrito"],
            ["vocabulario", "firmamos, dijo que sí", "acaba de firmar", "os confirmo, adjunto", "muchas gracias por la confianza"],
            ["longitud", "una línea", "dos o tres frases", "contexto y documento", "agradecimiento y siguiente paso"],
            ["cierre", "emoji, invitación", "próximo paso", "Un saludo", "Un cordial saludo"],
        ]) + '<p class="nota">Pares de registro: mandar / enviar, arreglar / solucionar, conseguir / lograr. Ninguno está mal: cada uno tiene su lugar. «Le informo de que» es la forma normativa; «le informo que» es muy común en América.</p>' + CUATRO,
        "banco": ["mandar · enviar", "arreglar · solucionar", "conseguir · lograr", "os confirmo", "adjunto", "le informo de que", "trasladar", "disculpe las molestias", "gracias por la confianza", "será un placer", "planificar"],
        "erros": [("emoji en el correo al cliente", "Un cordial saludo"), ("«arreglamos el problema» para la dirección", "el problema está solucionado")],
    },
    # ---------------------------------------------------------------- AULA 9
    {
        "n": 9,
        "titulo": "Ouvir sotaques: Espanha, Rio da Prata, Caribe, México, Andes",
        "lead": "Las cinco grandes variedades: sus sonidos, su gramática y sus palabras. Ningún acento es más correcto, y el tuyo también es uno más en la mesa.",
        "historia": [
            mc("«¿Me escucháis bien?» viene de:", ["España", "Argentina", "México"], 0),
            mc("«Desde acá se escucha bárbaro» viene de:", ["el Río de la Plata", "España", "el Caribe"], 0),
            mc("«¿Mande?» es típico de:", ["México", "Perú", "España"], 0),
            mc("«Una cosita… pues» suena:", ["andino", "caribeño", "español"], 0),
            mc("Escucha. ¿De dónde es Tomás?", ["Buenos Aires", "Madrid", "Lima"], 0, audio="Perfecto, Pilar. Desde acá se escucha bárbaro. Yo arranco con el informe de ventas, ¿dale?", voz="ar_m", embaralhar=False),
            mc("Escucha. ¿De dónde es Yolanda?", ["Santo Domingo", "Ciudad de México", "Bogotá"], 0, audio="Buenos días desde Santo Domingo. Nosotros estamos listos también, ya mandamos los números.", voz="do_f", embaralhar=False),
            mc("Escucha. ¿Cuándo llega el informe de Lima?", ["el miércoles", "hoy", "el lunes"], 0, audio="Buenos días. Con permiso, solo una cosita: el informe de Lima llega el miércoles, pues.", voz="pe_m"),
        ],
        "trabalho": [
            mc("Escucha. ¿De qué región es?", ["España", "México", "Caribe"], 0, audio="Os escribo para pedir el presupuesto del proyecto de Valencia. Lo necesitamos antes del viernes, vale?", voz="es2", embaralhar=False),
            mc("Escucha. ¿De qué región es?", ["Río de la Plata", "Andes", "España"], 0, audio="Che, el envío llegó con una semana de atraso. Necesito que me digas qué pasó, porque el cliente ya me llamó dos veces.", voz="ar", embaralhar=False),
            mc("Escucha. ¿De qué región es?", ["Andes (Quito)", "Caribe", "Río de la Plata"], 0, audio="Buenos días. Quería consultarle una cosita sobre el pago de la factura de marzo. ¿Ya está aprobado, por favor?", voz="ec_f", embaralhar=False),
            mc("«Desculpe, pode repetir mais devagar?»", ["Perdón, ¿me lo puede repetir más despacio?", "Disculpa, ¿puede repetir más devagar?", "Perdone, ¿puede hablar más lento que antes?"], 0),
            mc("«Você se refere ao orçamento de março?»", ["¿Te refieres al presupuesto de marzo?", "¿Te refieres a la presupuesta de marzo?", "¿Hablas del orzamiento de marzo?"], 0),
        ],
        "missao": ("El acento que más me cuesta", "Elige la variedad que más te cuesta entender. Escucha durante la semana tres contenidos cortos de esa región (pódcasts, entrevistas o noticias) y anota en la comunidad tres marcas que reconociste."),
        "prof": ("El acento de mi cliente", "Elige el acento de tu cliente o colega principal y prepara una lista de diez palabras y expresiones típicas de ese país que te pueden aparecer en reuniones."),
        "entrega": "texto",
        "ficha": tabela(["Variedad", "Sonidos", "Gramática y palabras"], [
            ["España (centro y norte)", "«z» y «ce, ci» como «th»; jota fuerte; a veces «-ado» suena «-ao»", "vosotros; perfecto para «hoy»; vale, ordenador, coche"],
            ["Río de la Plata", "«ll» e «y» como «sh» (sho, cashe); entonación parecida al italiano", "vos; che; dale; bárbaro; acá"],
            ["Caribe", "«s» final aspirada o muda; ritmo rápido; «l» y «r» a veces se cruzan", "ustedes; guagua; chévere"],
            ["México", "consonantes claras; «s» bien marcada; entonación cantada", "¿mande?; ahorita; padre; chamba"],
            ["Andes", "consonantes muy claras; ritmo pausado; «s» firme", "usted frecuente; diminutivos (cosita); pues al final"],
        ]) + '<p class="nota">Tres estrategias: busca primero el tema y los números; pide aclaración sin vergüenza («¿me lo puedes repetir más despacio?», «¿te refieres a…?»); dale tiempo al oído, que se adapta en los primeros minutos. Voces sintéticas: sirven para reconocer las marcas de cada región.</p>',
        "banco": ["la distinción", "el seseo", "el voseo", "¿mande?", "ahorita", "dale", "arrancar", "la cosita", "¿me lo puede repetir?", "¿te refieres a…?", "el tiempo justo"],
        "erros": [("pensar que un acento es «más correcto»", "todos son correctos"), ("no entendí nada", "no entendí bien el último número")],
    },
]
