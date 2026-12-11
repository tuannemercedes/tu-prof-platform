"""Espanhol Chave · Módulo 10 · aulas 6 a 9."""
from base import corr, fill, match, mc
from gerar import tabela

AULAS_B = [
    # ---------------------------------------------------------------- AULA 6
    {
        "n": 6,
        "titulo": "Me dijo que: contar o que alguém disse",
        "lead": "Al contar lo que alguien dijo, los tiempos retroceden un paso, igual que en portugués. Y cambian las personas, los lugares y las referencias de tiempo.",
        "historia": [
            fill("«Me gustó la idea» → Dijo que le ___ gustado la idea.", ["había"]),
            fill("«Estamos revisando dos propuestas» → Dijo que ___ revisando dos propuestas.", ["estaban"]),
            mc("«Volveré a reunirme con ustedes» → Dijo que ___ a reunirse con nosotros.", ["volvería", "volverá", "volviera"], 0),
            fill("«Si mandan algo mejor» → si ___ algo mejor. (nosotros)", ["mandábamos"]),
            mc("«Mañana», en el relato:", ["al día siguiente", "mañana siempre", "ayer"], 0),
            mc("Para algo que el cliente admitió, el mejor verbo introductorio es:", ["reconoció", "dijo", "preguntó"], 0),
            mc("Escucha a Camila. ¿Qué le pareció el equipo a Herrera?", ["joven y con energía", "poco preparado", "demasiado grande"], 0,
               audio="Que el equipo le parecía joven y con energía. Y que volvería a reunirse con nosotros si mandábamos algo mejor esta semana.", voz="mx"),
        ],
        "trabalho": [
            mc("«O diretor disse que o orçamento estava aprovado»:", ["El director dijo que el presupuesto estaba aprobado.", "El director dijo que el presupuesto está aprobado ayer.", "El director dijo que el presupuesto había sido aprobará."], 0),
            fill("«Ela comentou que tinha falado com o cliente» → Comentó que ___ hablado con el cliente.", ["había"]),
            fill("«Eles garantiram que entregariam na sexta» → Aseguraron que ___ el viernes.", ["entregarían"]),
            corr("Cuéntalo: Javier: «Volveré a México en abril.» → Javier dijo que…", ["Javier dijo que volvería a México en abril."]),
            match("Une lo que dijo con lo que cuentas:", [["«estamos revisando»", "estaban revisando"], ["«me gustó»", "le había gustado"], ["«volveré»", "volvería"], ["«vamos a decidir»", "iban a decidir"], ["«estaba cansado»", "estaba cansado"]]),
        ],
        "missao": ("Una conversación de esta semana", "Piensa en una conversación importante de esta semana, con tu familia, un amigo o un colega. Escribe seis frases contando lo que dijo la otra persona, con al menos tres verbos introductorios diferentes."),
        "prof": ("El resumen para quien no estuvo", "Escribe el resumen de una reunión para alguien que no estuvo: lo que dijo el cliente o el jefe, con «comentó que», «aclaró que», «aseguró que», y lo que se decidió."),
        "entrega": "texto",
        "ficha": tabela(["Lo que dijo", "Lo que cuentas"], [
            ["presente: «estamos revisando»", "imperfecto: dijo que estaban revisando"], ["indefinido o perfecto: «me gustó»", "pluscuamperfecto: dijo que le había gustado"],
            ["futuro: «volveré»", "condicional: dijo que volvería"], ["ir a: «vamos a decidir»", "iba a: dijo que iban a decidir"], ["imperfecto: «estaba cansado»", "no cambia: dijo que estaba cansado"],
        ]) + '<p class="nota">También cambian: «me» → «le», «ustedes» → «nosotros», «aquí» → «allí», «mañana» → «al día siguiente». Si lo que dijo sigue siendo verdad, puedes mantener el presente. Varía el verbo: comentó, explicó, aclaró, reconoció, mencionó, insistió en que, aseguró.</p>',
        "banco": ["dijo que", "comentó que", "explicó que", "aclaró que", "reconoció que", "aseguró que", "insistió en que", "mencionó que", "al día siguiente", "la semana siguiente", "exactamente"],
        "erros": [("dijo que me gustó la idea", "dijo que le había gustado la idea"), ("dijo que volverá (ya no vale)", "dijo que volvería")],
    },
    # ---------------------------------------------------------------- AULA 7
    {
        "n": 7,
        "titulo": "Me pidió que: pedidos e perguntas relatados",
        "lead": "Al contar un pedido, el imperativo pasa a subjuntivo. Las preguntas se cuentan con «si» o con la palabra interrogativa, que mantiene el acento.",
        "historia": [
            fill("Herrera nos pidió que le ___ (mandar) los números antes del lunes.", ["mandáramos", "mandásemos"]),
            fill("Que no ___ (cambiar, nosotros) la idea creativa.", ["cambiáramos", "cambiásemos"]),
            mc("Me preguntó ___ podíamos reunirnos otra vez el martes.", ["si", "que", "cuándo"], 0),
            fill("Javier me recomendó que ___ (ser) yo quien presentara.", ["fuera", "fuese"]),
            mc("Quería saber ___ íbamos a tener la versión final.", ["cuándo", "cuando", "si"], 0, "En la pregunta relatada, la palabra interrogativa mantiene el acento."),
            mc("«Me dijo que viniera» es:", ["un pedido", "una información"], 0, embaralhar=False),
            mc("Escucha a Camila. ¿Qué pidió Herrera?", ["que le mandaran los números antes del lunes", "que cambiaran la idea creativa", "que presentara Andrés"], 0,
               audio="Hablé con Javier y con la asistente de Herrera. Herrera nos pidió que le mandáramos los números antes del lunes.", voz="mx"),
        ],
        "trabalho": [
            fill("«O diretor pediu que revisássemos o orçamento» → El director pidió que ___ el presupuesto.", ["revisáramos", "revisásemos"]),
            mc("«Ela perguntou se o relatório estava pronto»:", ["Preguntó si el informe estaba listo.", "Preguntó que el informe estaba listo.", "Preguntó si el informe esté listo."], 0),
            fill("«O cliente quis saber quanto tempo levaria» → El cliente quiso saber ___ tiempo tardaría.", ["cuánto"]),
            corr("Cuéntalo en pasado: Javier: «Llámame mañana.»", ["Javier me pidió que lo llamara al día siguiente.", "Javier me pidió que lo llamase al día siguiente.", "Javier me pidió que le llamara al día siguiente."]),
            corr("Cuéntalo en pasado: Renata: «¿Ya terminaste la presentación?»", ["Renata me preguntó si ya había terminado la presentación."]),
        ],
        "missao": ("Mi primer día", "Recuerda tu primer día en un trabajo o en un curso. Escribe cinco cosas que te pidieron o te recomendaron y tres preguntas que te hicieron, todo en estilo indirecto."),
        "prof": ("Los pedidos del cliente", "Escribe a tu equipo el resumen de los pedidos de un cliente después de una reunión: «El cliente nos pidió que…, insistió en que…, preguntó si…, quería saber cuándo…». Termina con los próximos pasos."),
        "entrega": "texto",
        "ficha": tabela(["Lo que dijo", "Lo que cuentas"], [["«Mándenme los números.»", "Nos pide que le mandemos… · Nos pidió que le mandáramos…"], ["«No cambien la idea.»", "Nos pidió que no cambiáramos la idea."], ["«Preséntalo tú.»", "Me recomendó que lo presentara yo."], ["«¿Podemos reunirnos?»", "Me preguntó si podíamos reunirnos."], ["«¿Cuándo tendrán la versión final?»", "Quería saber cuándo íbamos a tener la versión final."]])
        + '<p class="nota">Verbos de pedido: pedir, decir (= pedir), recomendar, aconsejar, sugerir, insistir en, ordenar, rogar. De pregunta: preguntar, querer saber, consultar. «Me dijo que venía» informa; «me dijo que viniera» pide.</p>',
        "banco": ["me pidió que", "me recomendó que", "me sugirió que", "insistió en que", "me preguntó si", "quería saber cuándo", "quiso saber cuánto", "consultar", "la versión final", "la asistente"],
        "erros": [("nos pidió que le mandamos", "nos pidió que le mandáramos"), ("quería saber cuando (pregunta)", "quería saber cuándo")],
    },
    # ---------------------------------------------------------------- AULA 8
    {
        "n": 8,
        "titulo": "Como si: comparações irreais",
        "lead": "«Como si» siempre va con subjuntivo en pasado: fuera para lo irreal en el mismo momento, hubiera + participio para lo irreal anterior.",
        "historia": [
            fill("Anda como si no ___ pasado nada.", ["hubiera", "hubiese"]),
            fill("Habla como si ya ___ ganado el cliente. (nosotros)", ["hubiéramos", "hubiésemos"]),
            mc("Mejor así que como si ___ el fin del mundo.", ["fuera", "es", "era"], 0),
            fill("¿Por qué me miran como si ___ (ser) un fantasma?", ["fuera", "fuese"]),
            mc("«Como se nada fosse»:", ["como si nada", "como si es nada", "como nada"], 0),
            mc("«Mirá», con acento, es la forma de:", ["vos (Argentina)", "vosotros", "usted"], 0),
            mc("Escucha a Martín. ¿Cómo anda Andrés?", ["como si no hubiera pasado nada", "muy preocupado", "enfermo"], 0,
               audio="Mirá a tu colega. Anda como si no hubiera pasado nada.", voz="ar_m"),
        ],
        "trabalho": [
            fill("«Ele fala como se fosse o diretor» → Habla como si ___ el director.", ["fuera", "fuese"]),
            mc("«Ela agiu como se não tivesse recebido o e-mail»:", ["Actuó como si no hubiera recibido el correo.", "Actuó como si no ha recibido el correo.", "Actuó como si no recibía el correo."], 0),
            fill("«E, como se não bastasse, o sistema caiu» → Y, como si fuera ___, se cayó el sistema.", ["poco"]),
            mc("Para protestar: «até parece que é meu chefe!»", ["¡Ni que fuera mi jefe!", "¡Como si es mi jefe!", "¡Ni que es mi jefe!"], 0),
            match("Une la comparación con la forma:", [["irreal en el mismo momento", "como si fuera"], ["irreal anterior", "como si hubiera pasado"], ["sin dar importancia", "como si nada"]]),
        ],
        "missao": ("Personajes que todos conocemos", "Describe, con humor y sin nombres, cinco tipos de personas que todos conocemos: el que habla en las reuniones como si…, el que contesta los correos como si…, el que llega tarde como si… Usa también «como si nada» y «ni que fuera»."),
        "prof": ("Ante un error", "Escribe un párrafo sobre cómo te gustaría que tu equipo actuara ante un error: «Prefiero que hablemos del error como si fuera…, y no como si…»."),
        "entrega": "texto",
        "ficha": tabela(["Compara con…", "Estructura", "Ejemplo"], [["algo irreal en el mismo momento", "como si + imperfecto de subj.", "Habla como si fuera el jefe."], ["algo irreal anterior", "como si + pluscuamperfecto de subj.", "Actúa como si no hubiera pasado nada."]])
        + '<p class="nota"><b>Lista roja:</b> nunca «como si es» ni «como si era». Expresiones: «como si nada» (como se nada fosse), «como si fuera poco» (como se não bastasse), «¡ni que fuera…!» (até parece que…). El voseo de Martín («mirá») lo estudias en el Módulo 11.</p>',
        "banco": ["como si fuera", "como si hubiera…", "como si nada", "como si fuera poco", "¡ni que fuera…!", "dormir como un bebé", "silbar", "el fantasma", "mirá (voseo)"],
        "erros": [("como si es", "como si fuera"), ("como si ha pasado", "como si hubiera pasado")],
    },
    # ---------------------------------------------------------------- AULA 9
    {
        "n": 9,
        "titulo": "Ojalá hubiera: arrependimentos e desejos",
        "lead": "Tres «ojalá»: posible (presente), difícil o imposible ahora (imperfecto) y lamento por el pasado (hubiera + participio).",
        "historia": [
            mc("Ojalá ___ aquí: Madrid es preciosa.", ["estuvieras", "estés", "estabas"], 0, "Casi imposible ahora: imperfecto de subjuntivo."),
            fill("Diego dice que ojalá ___ salido antes de casa ese día.", ["hubiera", "hubiese"]),
            fill("Me ___ gustado despedirme de él.", ["habría"]),
            fill("Ojalá ___ estudiado más el vocabulario de aquí. (yo)", ["hubiera", "hubiese"]),
            fill("Ojalá que pronto ___ (poder, tú) visitarnos.", ["puedas"]),
            mc("«Quem me dera!»:", ["¡Quién pudiera!", "¡Quién diera!", "¡Ojalá me diera!"], 0),
            mc("Escucha a Sofía. ¿Qué palabra no entiende nadie en Madrid?", ["chamba", "piso", "abrigo"], 0,
               audio="Bien, pero ojalá hubiera estudiado más el vocabulario de aquí. ¡Nadie entiende cuando digo «chamba»!", voz="pe"),
        ],
        "trabalho": [
            fill("«Quem dera tivéssemos mais tempo» → Ojalá ___ más tiempo.", ["tuviéramos", "tuviésemos"]),
            fill("«Quem dera eu tivesse falado com o cliente antes» → Ojalá ___ hablado con el cliente antes.", ["hubiera", "hubiese"]),
            mc("«Eu teria gostado de participar do projeto»:", ["Me habría gustado participar en el proyecto.", "Me hubiera gustado de participar del proyecto.", "Me gustaría haber participado del proyecto ayer."], 0),
            mc("Mañana tienes una entrevista:", ["Ojalá me vaya bien.", "Ojalá me fuera bien.", "Ojalá me hubiera ido bien."], 0),
            match("Une la situación con el deseo:", [["posible", "Ojalá puedas venir."], ["imposible ahora", "Ojalá estuvieras aquí."], ["lamento", "Ojalá hubiera salido antes."]]),
        ],
        "missao": ("Carta a mí mismo", "Escribe una carta corta a ti mismo de hace diez años: tres cosas que ojalá hubieras hecho, dos que te habría gustado vivir antes y tres deseos para los próximos años, con «ojalá» + presente."),
        "prof": ("El balance constructivo", "Escribe un breve balance de un proyecto con un lamento constructivo: «Ojalá hubiéramos…; me habría gustado…; para el próximo proyecto, ojalá podamos…»."),
        "entrega": "texto",
        "ficha": tabela(["Deseo", "Estructura", "Ejemplo", "En portugués"], [
            ["posible", "ojalá + presente de subj.", "Ojalá puedas venir.", "tomara que você possa"],
            ["difícil o imposible, presente", "ojalá + imperfecto de subj.", "Ojalá estuvieras aquí.", "quem dera você estivesse"],
            ["imposible, pasado (lamento)", "ojalá + pluscuamperfecto de subj.", "Ojalá hubiera salido antes.", "quem dera eu tivesse saído"],
        ]) + '<p class="nota">Otras formas de lamentar: «me habría gustado + infinitivo», «debería haber + participio», «si lo hubiera sabido…». Para desear con fuerza: «¡quién pudiera!». En el trabajo, el lamento útil mira adelante: «ojalá lo hubiéramos detectado antes; la próxima vez, vamos a…».</p>',
        "banco": ["ojalá puedas", "ojalá estuvieras", "ojalá hubiera…", "me habría gustado", "¡quién pudiera!", "despedirse", "extrañar", "el piso (España)", "la chamba (Perú, México)", "no pasa nada"],
        "erros": [("ojalá habría", "ojalá hubiera"), ("ojalá estés aquí (imposible)", "ojalá estuvieras aquí")],
    },
]
