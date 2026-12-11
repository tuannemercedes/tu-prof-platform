"""Espanhol Chave · Módulo 10 · Hipóteses e relatos (roteiro de dezembro de 2026)."""
from base import checklist, corr, fill, mc, missao, montar_aula, semaforo, video
from gerar import audio, pagina_exercicios, pagina_livre, tabela
from modulo10_a import AULAS_A
from modulo10_b import AULAS_B

R = "Espanhol Chave · Módulo 10"

HISTORIA_CAMILA = ("Cuando llegué, no conocía a nadie. Nunca había vivido fuera de Brasil y mi español era muy básico. "
                   "El primer día, Lucía me preguntó si necesitaba algo y yo le dije que sí… a todo, porque no había entendido la pregunta. "
                   "Creo que todo cambió en el viaje a Oaxaca. Ahí me di cuenta de que ya podía contar una historia entera en español. "
                   "Después llegó Javier, y un día me dijo que quería que yo dirigiera la oficina de México. "
                   "Ojalá hubiera empezado a estudiar antes. Pero si no hubiera venido, no estaría aquí contándote esto.")

AULA_10 = {
    "n": 10,
    "titulo": "Uma história completa, com idas e vindas no tempo",
    "lead": "Las cinco capas de una historia: escenario, antes del escenario, hechos, voces y reflexión. Y los marcadores para ir y volver en el tiempo sin perder al oyente.",
    "historia": [
        fill("Cuando llegué, no ___ (conocer) a nadie.", ["conocía"]),
        fill("Nunca ___ vivido fuera de Brasil.", ["había"]),
        mc("Lucía me preguntó ___ necesitaba algo.", ["si", "que", "cuándo"], 0),
        fill("Me dijo que quería que yo ___ (dirigir) la oficina.", ["dirigiera", "dirigiese"]),
        fill("Si no hubiera venido, no ___ (estar) aquí.", ["estaría"]),
        mc("La capa de la reflexión usa:", ["si hubiera…, ojalá, presente", "solo imperfecto", "solo indefinido"], 0),
        mc("Escucha a Camila. ¿Cuándo cambió todo?", ["en el viaje a Oaxaca", "cuando llegó Javier", "el primer día"], 0, audio=HISTORIA_CAMILA, voz="mx"),
    ],
    "trabalho": [
        fill("«Naquela época, eu nunca tinha apresentado para um diretor» → En aquella época, nunca ___ presentado ante un director.", ["había"]),
        fill("«A partir daquele momento, tudo mudou» → A partir de ese ___, todo cambió.", ["momento"]),
        mc("«Olhando para trás, eu teria aceitado antes»:", ["Mirando atrás, habría aceptado antes.", "Mirando atrás, tendría aceptado antes.", "Mirando para atrás, hubiera aceptado antes."], 0),
        mc("¿Con qué capa empieza esta historia? «Hoy coordino un equipo de ocho personas. En aquella época era analista y nunca había liderado a nadie…»", ["por el final: el presente", "por el escenario", "por las voces"], 0),
        mc("Para empezar por el final y volver atrás:", ["«Hoy dirijo una oficina en México. Hace un año, no sabía pedir un café.»", "«Había una vez una oficina.»", "«Primero, segundo, tercero.»"], 0),
    ],
    "missao": ("La historia de un cambio", "Graba un audio de hasta tres minutos con la historia de un cambio importante en tu vida (una mudanza, un trabajo, una decisión), con las cinco capas y al menos cuatro marcadores de tiempo. Si quieres, empieza por el final. Tienes 48 horas."),
    "prof": ("Mi trayectoria", "Cuenta tu trayectoria profesional como la contarías en una entrevista o al presentarte ante un equipo nuevo, con las cinco capas y una reflexión final."),
    "entrega": "audio",
    "ficha": tabela(["Capa", "Tiempo", "Función"], [
        ["1 · Escenario", "imperfecto", "Cómo era todo: no conocía a nadie."],
        ["2 · Antes del escenario", "pluscuamperfecto", "Lo que ya había pasado: nunca había vivido fuera."],
        ["3 · Hechos", "indefinido", "Lo que pasó: llegó Javier, me dijo…"],
        ["4 · Voces", "estilo indirecto", "Lo que dijeron otros: me preguntó si quería…"],
        ["5 · Reflexión", "si hubiera… · ojalá · presente", "Lo que aprendiste: si no hubiera venido, no estaría aquí."],
    ]) + '<p class="nota">Marcadores: al principio, en aquella época, unos meses antes, poco después, a partir de ese momento, hoy, mirando atrás. Recurso de buenos narradores: empezar por el final y volver atrás.</p>',
    "banco": ["al principio", "en aquella época", "unos meses antes", "poco después", "a partir de ese momento", "mirando atrás", "arrepentirse de", "darse cuenta de", "disfrutar", "dirigir"],
    "erros": [("había hacido", "había hecho"), ("me dijo que quería que yo dirija", "me dijo que quería que yo dirigiera")],
}
AULAS = AULAS_A + AULAS_B + [AULA_10]


def pronuncia():
    secoes = [{"titulo": "Ritmo de narración", "sub": "Pausas para cambiar de época, velocidad para la acción, énfasis para el momento clave.", "itens": [
        mc("¿Dónde haces una pausa corta?", ["antes de cada marcador de tiempo", "en medio de cada palabra larga", "solo al final de la historia"], 0),
        mc("El escenario, en imperfecto, se cuenta:", ["más despacio", "más rápido"], 0, embaralhar=False),
        mc("La acción, en indefinido, se cuenta:", ["un poco más rápido", "más despacio"], 0, embaralhar=False),
        mc("Escucha. ¿Es escenario o acción?", ["escenario", "acción"], 0, audio="Era octubre… llovía… la ciudad estaba en silencio.", voz="cl", embaralhar=False),
        mc("Escucha. ¿Es escenario o acción?", ["acción", "escenario"], 0, audio="Salí, vi el letrero y entré.", voz="cl", embaralhar=False),
        mc("En la reflexión final, la voz:", ["baja la velocidad y marca las palabras clave", "acelera para terminar pronto", "sube el volumen en todas las palabras"], 0),
        mc("Escucha la reflexión de Camila. ¿Qué palabra se repite con énfasis?", ["no", "venido", "aquí"], 0, audio="Si no hubiera venido… no estaría aquí.", voz="mx"),
        mc("Escucha la historia de Camila. ¿Cuántas épocas distintas hay?", ["varias: la llegada, Oaxaca, Javier y hoy", "solo una", "dos: antes y después"], 0, audio=HISTORIA_CAMILA, voz="mx"),
    ]}]
    url, total = pagina_exercicios("m10/pronuncia-exercicios.html", "Módulo 10 · Pronúncia em Foco", "Ritmo de narración",
        "Una historia bien construida puede perderse si la contamos sin respirar. Ocho ejercicios y el desafío: graba la historia de Camila de la Aula 10 leyendo con pausas; después, grábala sin leer, solo con los marcadores de tiempo como guía, y compara.", secoes, R)
    return {"titulo": "Pronúncia em Foco · Ritmo de narración", "itens": [video("Vídeo · Ritmo de narración"), {"tipo": "html", "titulo": f"Ejercicios de escucha ({total})", "url": url, "exercicios": total}]}


def aprender():
    url = pagina_livre("m10/aprender-a-aprender.html", "Módulo 10 · Aprender a Aprender", "Shadowing: hablar en sombra", "Muchos alumnos saben la gramática, pero hablan con un ritmo que todavía suena a portugués. El shadowing consiste en repetir un audio al mismo tiempo que el hablante nativo, como si fueras su sombra.",
        tabela(["Paso", "Cómo"], [
            ["1 · Elige", "Un audio corto, de uno o dos minutos, con transcripción: un diálogo de la plataforma, un pódcast, una entrevista."],
            ["2 · Escucha", "Una vez, leyendo la transcripción, sin hablar."],
            ["3 · Repite", "Frase por frase, pausando el audio. Imita la melodía, no solo las palabras."],
            ["4 · Habla en sombra", "Junto con el audio, sin pausas, mirando la transcripción. Cuando te salga bien, sin mirar."],
        ])
        + '<p class="nota">Material sugerido: los diálogos de Javier (España), Martín (Argentina) y Valeria (Chile) en las aulas. Cinco minutos por día valen más que una hora por semana. Si al principio te quedas atrás, es normal.</p>'
        + '<div class="missao"><p class="k">Missão Chave · esta semana</p><h3>Tres sesiones</h3><p style="margin:0">Elige un diálogo de este módulo y haz tres sesiones de shadowing esta semana. En la tercera, grábate hablando junto con el audio y compártelo en la comunidad.</p></div>', R)
    return {"titulo": "Aprender a Aprender · Shadowing", "itens": [video("Vídeo · Shadowing"), {"tipo": "html", "titulo": "Shadowing: hablar en sombra", "url": url}]}


def imersao():
    lento = ("Che, les cuento de Uruguay. En Montevideo, la gente camina por la rambla, junto al Río de la Plata, con el mate en la mano. "
             "A una hora y media está Colonia del Sacramento, una ciudad histórica preciosa. Y si escuchan tambores en la calle, es el candombe, música de origen africano. "
             "Ah, y los uruguayos dicen «ta» para todo: ta, nos vemos mañana.")
    rapido = "Bo, gurí, ¿vos qué decís? ¿Vamos a la rambla? Ponete los championes, que está bárbaro el día. Ta, te espero."
    secoes = [{"titulo": "Uruguay", "sub": "Escucha primero la versión lenta, arriba, y después la versión real.", "itens": [
        mc("La rambla de Montevideo es:", ["el paseo junto al Río de la Plata", "un mercado", "un barrio de oficinas"], 0),
        mc("Colonia del Sacramento es:", ["una ciudad histórica, Patrimonio de la Humanidad", "una playa del Caribe", "un barrio de Buenos Aires"], 0),
        mc("El candombe es:", ["música y danza de origen africano", "una bebida", "un plato típico"], 0),
        mc("«Ta» significa:", ["tá, ok", "tarde", "tanto"], 0),
        mc("«Championes» son:", ["tênis (calçado)", "campeões", "cogumelos"], 0),
        mc("«Bárbaro» en Uruguay:", ["ótimo, excelente", "violento", "estrangeiro"], 0),
        mc("Escucha la versión real. ¿Qué propone?", ["ir a la rambla", "tomar un mate en casa", "ir a Colonia"], 0, audio=rapido, voz="ar_m", embaralhar=False),
        mc("«¿Vos qué decís?» es:", ["el voseo: «¿y tú qué opinas?»", "una forma de vosotros", "un error"], 0),
    ]}]
    url, total = pagina_exercicios("m10/imersao.html", "Módulo 10 · Imersão Cultural", "Uruguay: el país que elegiría Andrés",
        f'En la Aula 2, Andrés dijo que, si pudiera, viviría en Uruguay. Martín, vecino rioplatense, presenta el país. <button type="button" class="ouvir" data-ouvir="{audio(lento, "ar_m")}">▶ Escuchar la versión lenta</button><br><small>Voz sintética, solo para reconocer el acento rioplatense.</small>'
        + tabela(["Expresión", "Significa"], [["ta", "tá, ok"], ["bo", "chamado informal, como «ô» ou «cara»"], ["gurí, gurisa", "menino, menina (también «guri» en el sur de Brasil)"], ["championes", "tênis (calçado)"], ["bárbaro", "ótimo, excelente"], ["¿vos qué decís?", "e você, o que acha? (voseo)"]])
        + '<small>Solo para reconocer. Para el contacto ligero de la semana: la película <i>Whisky</i> (con subtítulos en español; la oferta en streaming cambia y algunos títulos no están en Brasil: si no lo encuentras, mira el tráiler oficial y una entrevista con quien lo dirigió, en YouTube), la música de Jorge Drexler y el candombe de Rubén Rada, y un poema o cuento corto de Mario Benedetti. Tarea ligera: cuenta en tres frases qué harías en un día en Montevideo, con «si pudiera…».</small>',
        secoes, R)
    return {"titulo": "Imersão Cultural · Uruguay", "itens": [{"tipo": "html", "titulo": f"Uruguay ({total})", "url": url, "exercicios": total}]}


def revisao():
    acta = ("Andrés reconoció que llevó la versión de enero porque no la tenía revisado. Dijo que si tendría más tiempo, la habría revisado tres veces. "
            "Renata dijo que si hubiera probado el proyector, no hubiéramos perdido tiempo. Camila explicó que el cliente nos pidió que le mandamos los números y que nos preguntó que cuándo podíamos reunirnos. "
            "Todos actuaron como si no ha pasado nada. Ojalá hubiéramos tenido más cuidado. Si el cliente acepta la nueva propuesta, empezaremos en marzo.")
    secoes = [
        {"titulo": "Caza de errores", "sub": "El acta de Renata, arriba, tiene ocho errores. Corrige cada fragmento.", "itens": [
            corr("«reconoció que llevó la versión de enero» (acción anterior)", ["reconoció que había llevado la versión de enero"], "Aula 1."),
            corr("«no la tenía revisado»", ["no la había revisado"], "Aula 1."),
            corr("«si tendría más tiempo, la habría revisado»", ["si hubiera tenido más tiempo, la habría revisado", "si hubiese tenido más tiempo, la habría revisado"], "Aula 4."),
            corr("«no hubiéramos perdido tiempo» (texto formal)", ["no habríamos perdido tiempo"], "Aula 5. En la conversación, «hubiéramos» se acepta."),
            corr("«nos pidió que le mandamos los números»", ["nos pidió que le mandáramos los números", "nos pidió que le mandásemos los números"], "Aula 7."),
            corr("«nos preguntó que cuándo podíamos reunirnos»", ["nos preguntó cuándo podíamos reunirnos"], "Aula 7."),
            corr("«como si no ha pasado nada»", ["como si no hubiera pasado nada", "como si no hubiese pasado nada"], "Aula 8."),
            corr("«Todos actuaron como si…» (solo era Andrés)", ["Andrés actuó como si no hubiera pasado nada", "Andrés actuó como si nada"], "Atención al contenido."),
            mc("«Ojalá hubiéramos tenido más cuidado» y «si el cliente acepta…, empezaremos»:", ["están correctas", "tienen errores"], 0, "No todo lo que parece raro es un error.", embaralhar=False),
        ]},
        {"titulo": "Quiz del módulo", "sub": "Ocho preguntas, una por tema.", "itens": [
            fill("Cuando llegué, la reunión ya ___ empezado.", ["había"]),
            fill("Si ___ (tener) más dinero, viajaría más.", ["tuviera", "tuviese"]),
            mc("«Se eu tiver tempo, vou»:", ["Si tengo tiempo, voy.", "Si tenga tiempo, voy.", "Si tuviera tiempo, voy."], 0),
            fill("Si lo ___ sabido, te habría avisado.", ["hubiera", "hubiese"]),
            fill("«Volveré en abril» → Dijo que ___ en abril.", ["volvería"]),
            fill("«Llámame» → Me pidió que lo ___.", ["llamara", "llamase"]),
            fill("Habla como si ___ (saber) todo.", ["supiera", "supiese"]),
            fill("Ojalá ___ (estar, tú) aquí ahora. (imposible)", ["estuvieras", "estuvieses"]),
        ]},
    ]
    url, total = pagina_exercicios("m10/revisao-quiz.html", "Módulo 10 · Revisão Inteligente", "El acta de la reunión de análisis",
        f'Renata escribió el acta con prisa. Encuentra los ocho errores.<div class="card" style="margin-top:10px"><p class="es" style="margin:0">{acta}</p></div>', secoes, R)
    sem = pagina_livre("m10/revisao-semaforo.html", "Módulo 10 · Revisão Inteligente", "El semáforo del Módulo 10", "Verde: lo hago sin pensar. Amarillo: lo hago con esfuerzo. Rojo: todavía no. Cada amarillo o rojo muestra qué aula repasar.",
        semaforo([("Usar había + participio", "Aula 1"), ("Usar si + presente y si + imperfecto de subjuntivo", "Aula 2"), ("Formar el imperfecto de subjuntivo", "Aula 3"), ("Usar si hubiera…, habría…", "Aula 4"), ("Evaluar con habría y debería haber", "Aula 5"), ("Contar lo que alguien dijo", "Aula 6"), ("Contar pedidos y preguntas", "Aula 7"), ("Usar como si", "Aula 8"), ("Usar los tres ojalá", "Aula 9"), ("Narrar con cinco capas", "Aula 10")]), R)
    return {"titulo": "Revisão Inteligente", "itens": [video("Vídeo · El acta de la reunión"), {"tipo": "html", "titulo": f"Caza de errores y quiz ({total})", "url": url, "exercicios": total}, {"tipo": "html", "titulo": "Semáforo: qué repasar", "url": sem}]}


def checkpoint():
    url = pagina_livre("m10/checkpoint.html", "Módulo 10 · Checkpoint", "Contar una conversación real", "Unas 150 palabras contando una conversación real y reciente, de trabajo o personal, a alguien que no estuvo. La entrega abre el Módulo 11.",
        tabela(["Parte", "Qué tiene que tener", "Ejemplo"], [
            ["1 · Contexto", "Cuándo, dónde, quién; con imperfecto y pluscuamperfecto", "El lunes tuve una reunión con mi jefa. Yo le había mandado el informe el viernes."],
            ["2 · Lo que dijo", "Dos frases relatadas, con verbos introductorios variados", "Me comentó que le había gustado el análisis y aseguró que lo presentaría a la dirección."],
            ["3 · Lo que pidió o preguntó", "Un pedido y una pregunta relatados", "Me pidió que incluyera los datos de Chile y me preguntó si podía terminarlo antes del jueves."],
            ["4 · Lo que respondiste", "Tu propia respuesta, relatada", "Le dije que sí, pero que necesitaría ayuda de finanzas."],
            ["5 · Reflexión", "Una hipótesis o un lamento", "Si hubiera incluido Chile desde el principio, me habría ahorrado trabajo."],
        ])
        + '<div class="grid2"><div class="card"><p class="k">Tres versiones</p><p style="margin:0"><b>Guiada:</b> sigue el ejemplo de la tabla, cambiando los datos. <b>Escrita (recomendada):</b> el relato libre de unas 150 palabras, con las cinco partes. <b>Ampliada:</b> el relato escrito y la versión en audio, contada como a un colega en el café.</p></div>'
        + '<div class="card"><p class="k">Antes de enviar</p>' + checklist(["Cambié los tiempos al contar lo que dijeron", "Usé al menos tres verbos introductorios diferentes", "Conté un pedido con imperfecto de subjuntivo", "Conté una pregunta con «si» o con palabra interrogativa", "Hice una reflexión con «si hubiera…» u «ojalá»", "Revisé con las cuatro pasadas del Módulo 9"]) + "</div></div>"
        + '<p class="nota">El monitor comenta en hasta 2 días hábiles. Recordatorio: la Misión destacada está en la Aula 2 («si pudieras vivir en cualquier país hispano…»).</p>', R)
    return {"titulo": "Checkpoint · Contar una conversación real", "itens": [
        {"tipo": "html", "titulo": "Checkpoint: contar una conversación real", "url": url},
        dict(missao("Entregar o Checkpoint do Módulo 10", "Escribe aquí tu relato de unas 150 palabras, con las cinco partes: contexto, lo que dijo la otra persona, lo que pidió o preguntó, lo que respondiste y una reflexión. Si quieres, graba también la versión en audio.", ("Una conversación de trabajo", "Si prefieres, cuenta una reunión real con tu jefe, un cliente o un proveedor."), "audio_texto"), conclui_modulo=True),
    ]}


def gerar():
    fases = [{"titulo": "Boas-vindas", "itens": [video("Vídeo 0 · «¿Y si…?»")]}]
    for a in AULAS:
        fases.append(montar_aula(10, a, R))
        if a["n"] == 6:
            fases.append(aprender())
        if a["n"] == 9:
            fases.append(pronuncia())
    fases += [imersao(), revisao(), checkpoint()]
    return {
        "titulo": "Módulo 10 · Hipóteses e relatos",
        "descricao": "A Sofía embarca para Madri, o Andrés entra na equipe e a primeira reunião com um cliente dá errado. Passado do passado, hipóteses com «si», imperfecto de subjuntivo, «si hubiera… habría…», discurso indireto, «como si», «ojalá hubiera» e uma história completa com idas e vindas no tempo.",
        "capa": "/capas-prontas/pronta-globo.jpg",
        "fases": fases,
    }
