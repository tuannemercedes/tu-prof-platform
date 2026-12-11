"""Espanhol Chave · Módulo 12 · Nuances e autonomia (roteiro de dezembro de 2026).
Fecha a formação: Checkpoint, Desafio Final e Encerramento."""
from base import checklist, fill, match, mc, missao, montar_aula, semaforo, video
from gerar import audio, pagina_exercicios, pagina_livre, tabela
from modulo12_a import AULAS_A
from modulo12_b import AULAS_B

R = "Espanhol Chave · Módulo 12"

AULA_10 = {
    "n": 10,
    "titulo": "Do Módulo 1 ao 12: ouvir a própria evolução",
    "lead": "Escucha tus propias grabaciones de «¿Quién eres?» y reconoce, con datos concretos, el camino que hiciste. Y una recién llegada cierra el círculo de Camila.",
    "historia": [
        mc("¿Quién es Beatriz?", ["una brasileña recién llegada, como Camila en el Módulo 1", "una colega de Madrid", "la nueva jefa de Camila"], 0),
        mc("«Hace un año yo era tú» significa:", ["há um ano eu era você", "daqui a um ano serei você", "eu sou você há um ano"], 0),
        mc("«Dentro de un año»:", ["daqui a um ano", "há um ano", "durante um ano"], 0),
        mc("«Vas a estar recibiendo a alguien» es:", ["futuro con gerundio (acción en curso)", "pasado", "imperativo"], 0),
        mc("Camila trata a Beatriz de:", ["tú", "usted"], 0, embaralhar=False),
        mc("¿Qué dice Beatriz en portugués sin querer?", ["Desculpa", "Obrigada", "Tchau"], 0),
        mc("Escucha a Camila. ¿Qué le promete a Beatriz?", ["que dentro de un año ella recibirá a alguien en esa misma puerta", "que le va a enseñar portugués", "que le consigue trabajo"], 0,
           audio="Es el principio. Vas a ver: dentro de un año, vas a estar recibiendo a alguien en esta misma puerta.", voz="mx"),
    ],
    "trabalho": [
        fill("«Há um ano eu não conseguia fazer uma ligação em espanhol» → ___ un año no podía hacer una llamada en español.", ["Hace"]),
        fill("«Hoje lidero reuniões com a equipe de Bogotá» → Hoy ___ reuniones con el equipo de Bogotá.", ["dirijo"]),
        fill("«Eu teria gostado de começar antes» → Me ___ gustado empezar antes.", ["habría"]),
        mc("Para notar tu progreso, lo mejor es:", ["escuchar tus grabaciones una detrás de otra", "confiar en tu memoria", "comparar con otros alumnos"], 0),
        match("Une el criterio con su pregunta:", [["contenido", "¿De cuántas cosas hablo?"], ["fluidez", "¿Uso marcadores en lugar de silencios?"], ["precisión", "¿Qué errores de la lista roja ya no aparecen?"], ["seguridad", "¿Cómo suena mi voz?"]]),
    ],
    "missao": ("Carta a mí del primer día", "Escribe una carta corta, de 150 palabras, a la persona que eras el primer día del Espanhol Chave. Cuéntale lo que conseguiste, lo que fue difícil, lo que le aconsejarías y lo que te gustaría haber sabido. Usa todos los tiempos que aprendiste."),
    "prof": ("Lo que cambió en mi trabajo", "Escribe también, en tres frases, qué cambió en tu vida profesional gracias al español: una reunión, un cliente, una oportunidad."),
    "entrega": "texto",
    "ficha": tabela(["Mira", "Pregunta"], [["contenido", "¿De cuántas cosas hablo? ¿Hablo del pasado, de planes, de opiniones?"], ["fluidez", "¿Cuántas pausas hago? ¿Uso marcadores en lugar de silencios?"], ["precisión", "¿Qué errores de la «lista roja» ya no aparecen?"], ["seguridad", "¿Cómo suena mi voz? ¿Más tranquila, más firme?"]])
    + '<p class="nota">Escucha tus grabaciones de «¿Quién eres?»: la del primer día (Comece aqui), la del Desafío de la Base y la del Desafío de la Ampliación. La cuarta la grabas en el Desafío Final. Guárdalas: son el registro de algo que construiste.</p>',
    "banco": ["hace un año yo era…", "dentro de un año", "bienvenida", "mientras tanto", "la grabación", "la fluidez", "el progreso", "me habría gustado saber", "lo logré", "el principio"],
    "erros": [("en un año atrás", "hace un año"), ("en un año (futuro)", "dentro de un año")],
}
AULAS = AULAS_A + AULAS_B + [AULA_10]


def pronuncia():
    frase = "También es difícil hablar en una reunión en Brasil, pero en el trabajo, con la gente de Roma, todo es mejor."
    secoes = [{"titulo": "Los cinco sonidos que más importan", "sub": "Si cuidas estos cinco, tu español se entiende en cualquier país.", "itens": [
        mc("1 · Vocales puras. Escucha: ¿cómo suena «bien»?", ["limpia, sin nariz", "nasal, como «bẽin»"], 0, audio="bien, también, son, un, buen", voz="cl", embaralhar=False),
        mc("2 · «Tiempo» y «día» se pronuncian:", ["ti y di, sin «tchi» ni «dji»", "tchiempo, djía"], 0, audio="tiempo, día, difícil, partido", voz="cl", embaralhar=False),
        mc("3 · La L final:", ["una L completa: Brasil, papel", "como una U: Brasiu, papéu"], 0, audio="Brasil, papel, final, hotel", voz="cl", embaralhar=False),
        mc("4 · La RR de «perro» y la R inicial de «Roma»:", ["vibrante, con la lengua", "en la garganta, como en portugués"], 0, audio="perro, Roma, carro, reunión", voz="cl", embaralhar=False),
        mc("5 · La jota de «trabajo»:", ["fuerte, desde atrás de la boca", "muy suave, casi muda"], 0, audio="trabajo, jefe, gente, mejor", voz="cl", embaralhar=False),
        mc("Escucha la frase del desafío. ¿Cuántos de los cinco sonidos aparecen?", ["los cinco", "solo dos", "ninguno"], 0, audio=frase, voz="cl"),
        mc("Tener acento brasileño:", ["no es un problema: la meta es que te entiendan sin esfuerzo", "impide hablar bien español", "hay que eliminarlo del todo"], 0),
    ]}]
    url, total = pagina_exercicios("m12/pronuncia-exercicios.html", "Módulo 12 · Pronúncia em Foco", "Los cinco sonidos que más importan",
        f"En doce módulos trabajaste muchos sonidos; hoy te quedas con los cinco que más importan, y con tu propio acento. Javier habla con acento de Madrid, Valeria con acento chileno, Diego con acento mexicano: todos se entienden. Desafío: graba «{frase}», escúchala con la tabla delante y elige un sonido para trabajar este mes.",
        secoes, R)
    return {"titulo": "Pronúncia em Foco · Los cinco sonidos", "itens": [video("Vídeo · Los cinco sonidos y tu acento"), {"tipo": "html", "titulo": f"Ejercicios de escucha ({total})", "url": url, "exercicios": total}]}


def aprender():
    url = pagina_livre("m12/aprender-a-aprender.html", "Módulo 12 · Aprender a Aprender", "Mantener el español vivo", "Un idioma que no se usa se oxida. La clave es pequeña y constante: un hábito que puedas mantener incluso en una semana difícil.",
        tabela(["Hábito", "Cómo"], [
            ["1 · La rutina mínima", "Quince minutos al día, unidos a algo que ya haces: el café, el coche, el gimnasio. En una semana mala, haces los quince."],
            ["2 · Un ambiente en español", "El celular, una red social, las series, la música: lo que ya consumes, ahora en español."],
            ["3 · Un contacto humano cada semana", "El Club Tu Prof, un colega, un intercambio. Hablar con personas mantiene la fluidez."],
            ["4 · Una revisión mensual", "Mira tu lista roja, actualiza tu banco de frases y grábate respondiendo a una pregunta."],
        ])
        + '<div class="card"><p class="k">Mis cuatro líneas</p><p class="es" style="margin:0">Mi rutina: ___ minutos al día, cuando ___<br>Mi ambiente: ___<br>Mi contacto semanal: ___<br>Mi revisión: el día ___ de cada mes</p></div>'
        + '<div class="missao"><p class="k">Missão Chave · esta semana</p><h3>Mi rutina</h3><p style="margin:0">Completa las cuatro líneas y pon un recordatorio mensual en tu calendario para la revisión. Incluye estas líneas en el plan del Checkpoint.</p></div>', R)
    return {"titulo": "Aprender a Aprender · Mantener el español vivo", "itens": [video("Vídeo · Mantener el español vivo"), {"tipo": "html", "titulo": "Mantener el español vivo", "url": url}]}


def imersao():
    lento = ("Les habla Valeria. Para mi reportaje investigué un poco: según el Instituto Cervantes, cerca de seiscientos cuarenta millones de personas pueden comunicarse en español, y quinientos veinte millones lo tienen como lengua materna. "
             "Es lengua oficial en veinte países y en Puerto Rico, y convive con muchas otras: el guaraní en Paraguay, el catalán, el gallego y el vasco en España, el quechua en los Andes. "
             "Y Guinea Ecuatorial es el único país de África con el español como lengua oficial.")
    secoes = [{"titulo": "El español en el mundo", "sub": "Escucha a Valeria, arriba, y responde.", "itens": [
        mc("Según el Instituto Cervantes (anuario 2026), pueden comunicarse en español cerca de:", ["640 millones de personas", "60 millones", "2.000 millones"], 0, "De ellas, unos 520 millones lo tienen como lengua materna."),
        mc("El español es lengua oficial en:", ["20 países y Puerto Rico", "5 países", "50 países"], 0),
        mc("En Paraguay, la lengua cooficial que habla gran parte de la población es:", ["el guaraní", "el portugués", "el quechua"], 0),
        mc("El único país de África con el español como lengua oficial:", ["Guinea Ecuatorial", "Marruecos", "Angola"], 0),
        mc("«Chocolate», «tomate» y «aguacate» vienen del:", ["náhuatl", "árabe", "quechua"], 0),
        mc("«Almohada», «aceite» y «ojalá» vienen del:", ["árabe", "latín", "taíno"], 0),
        mc("«Huracán», «hamaca» y «canoa» vienen del:", ["taíno, del Caribe", "inglés", "francés"], 0),
        mc("«Jaguar» y «piraña» vienen del:", ["tupí-guaraní, la misma familia que dio palabras al portugués", "náhuatl", "árabe"], 0),
    ]}]
    url, total = pagina_exercicios("m12/imersao.html", "Módulo 12 · Imersão Cultural", "El español en el mundo: la lengua que llevas contigo",
        f'A partir del reportaje de Valeria, «Una oficina, ocho acentos», una mirada más amplia: el español como lengua de muchos países, culturas y mercados. <button type="button" class="ouvir" data-ouvir="{audio(lento, "cl")}">▶ Escuchar a Valeria</button>'
        + tabela(["Palabra", "Origen"], [["chocolate, tomate, aguacate", "náhuatl, la lengua de los aztecas"], ["papa, cancha, choclo", "quechua"], ["almohada, aceite, ojalá", "árabe, de los ocho siglos de presencia árabe en la Península"], ["huracán, hamaca, canoa", "taíno, del Caribe"], ["jaguar, piraña", "tupí-guaraní"]])
        + '<small>Solo por curiosidad: no hay que memorizar nada. Para el contacto ligero de la semana: el anuario «El español en el mundo», del Instituto Cervantes, con los números actualizados; un álbum entero de un artista de un país que todavía no conoces; y marcar en un mapa los países cuyos acentos ya reconoces.</small>',
        secoes, R)
    return {"titulo": "Imersão Cultural · El español en el mundo", "itens": [{"tipo": "html", "titulo": f"El español en el mundo ({total})", "url": url, "exercicios": total}]}


def revisao():
    reportaje = ("En la oficina de la Roma se escuchan ocho acentos. Bueno, nueve, si se cuenta el de la directora creativa, una brasileña que llegó hace un año sin saber pedir un cafecito. "
                 "Hoy dirige un equipo de seis personas y, según sus colegas, da en el clavo en cada presentación. La empresa estaría preparando una segunda oficina en Bogotá. "
                 "Mientras tanto, en la cocina, el debate sigue abierto: ¿se dice computadora u ordenador?")
    secoes = [
        {"titulo": "Lectura cazadora", "sub": "En el reportaje de Valeria, arriba, busca cada recurso del módulo.", "itens": [
            mc("Un marcador del discurso:", ["Bueno", "Hoy", "Mientras"], 0, "Aula 1."),
            mc("Una expresión idiomática:", ["da en el clavo", "sigue abierto", "llegó hace un año"], 0, "Aula 2."),
            mc("Una palabra que cambia según el país:", ["computadora u ordenador", "oficina", "equipo"], 0, "Aula 3."),
            mc("Un diminutivo:", ["cafecito", "brasileña", "presentación"], 0, "Aula 4."),
            mc("Un condicional periodístico:", ["estaría preparando", "se escuchan", "dirige"], 0, "Aula 7."),
        ]},
        {"titulo": "Quiz del módulo", "sub": "Ocho preguntas, una por tema.", "itens": [
            mc("Marcador para ganar tiempo sin silencio:", ["Bueno, a ver…", "Né…", "Tipo…"], 0),
            mc("«Meter la pata»:", ["cometer un error", "ayudar", "caminar mucho"], 0),
            mc("«Carro», en España:", ["coche", "auto", "carro"], 0),
            mc("«Ahorita», en México:", ["ahora, dentro de un rato o quizás nunca", "siempre ahora mismo", "ayer"], 0),
            mc("«¡Qué bien, otra reunión!», con tono cansado:", ["ironía", "alegría sincera"], 0, embaralhar=False),
            mc("«Pa'» en un audio rápido:", ["para", "papá", "pasa"], 0),
            mc("«La empresa estaría negociando»:", ["información no confirmada", "un hecho seguro"], 0, embaralhar=False),
            mc("En una columna de opinión, la tesis va:", ["al principio", "al final"], 0, embaralhar=False),
        ]},
    ]
    url, total = pagina_exercicios("m12/revisao-quiz.html", "Módulo 12 · Revisão Inteligente", "El reportaje de Valeria",
        f'Un fragmento de «Una oficina, ocho acentos», leído con ojos de quien terminó la formación.<div class="card" style="margin-top:10px"><p class="es" style="margin:0">{reportaje}</p></div>', secoes, R)
    sem = pagina_livre("m12/revisao-semaforo.html", "Módulo 12 · Revisão Inteligente", "El semáforo del Módulo 12", "Verde: lo hago sin pensar. Amarillo: lo hago con esfuerzo. Rojo: todavía no. Cada amarillo o rojo muestra qué aula repasar.",
        semaforo([("Usar marcadores en vez de silencios", "Aula 1"), ("Entender y usar expresiones idiomáticas", "Aula 2"), ("Reconocer palabras de varios países", "Aula 3"), ("Entender diminutivos y «ahorita»", "Aula 4"), ("Percibir la ironía", "Aula 5"), ("Seguir una conversación rápida", "Aula 6"), ("Leer una noticia", "Aula 7"), ("Escribir una opinión argumentada", "Aula 8"), ("Hacer un plan de estudio", "Aula 9"), ("Reconocer mi propio progreso", "Aula 10")]), R)
    return {"titulo": "Revisão Inteligente", "itens": [video("Vídeo · El reportaje de Valeria"), {"tipo": "html", "titulo": f"Lectura cazadora y quiz ({total})", "url": url, "exercicios": total}, {"tipo": "html", "titulo": "Semáforo: qué repasar", "url": sem}]}


def checkpoint():
    url = pagina_livre("m12/checkpoint.html", "Módulo 12 · Checkpoint", "Tu plan para los próximos seis meses", "Escribe, en español, tu plan de estudio para después de la formación, con las cinco partes de la Aula 9 y los cuatro hábitos de Aprender a Aprender. La entrega abre el Desafío Final.",
        '<div class="grid2"><div class="card"><p class="k">Lo que tiene que tener</p><p style="margin:0">Una meta principal: una situación concreta, dentro de seis meses. Tres metas intermedias, con plazo. La rutina semanal, con días y horarios. Los recursos y las personas: Club, pódcasts, prensa, banco de frases. La forma de medir: la grabación mensual y la lista roja.</p></div>'
        + '<div class="card"><p class="k">Si te bloqueas en la primera línea</p><p class="es" style="margin:0">«Dentro de seis meses quiero ___. Para lograrlo, en dos meses voy a ___, en cuatro meses ___ y en seis ___. Cada semana voy a ___. Voy a medir mi progreso con ___.»</p></div></div>'
        + tabela(["Criterio", "Qué observa el equipo"], [["Meta concreta", "La meta principal describe una situación real, no un nivel"], ["Realismo", "La rutina cabe en tu vida; si es demasiado ambiciosa, el equipo sugiere reducirla"], ["Medición", "Hay una forma clara y periódica de ver el progreso"], ["Escritura", "Futuro, «dentro de», conectores y vocabulario del módulo, con corrección"], ["Revisión", "Texto revisado con las cuatro pasadas, sin errores de la lista roja"]])
        + '<div class="grid2"><div class="card"><p class="k">Tres versiones</p><p style="margin:0"><b>Guiada:</b> con el modelo de arriba y la tabla de la Aula 9. <b>Estándar (recomendada):</b> el plan completo, sin apoyo. <b>Ampliada:</b> el plan y un audio de dos minutos explicándolo, como si se lo presentaras a un jefe.</p></div>'
        + '<div class="card"><p class="k">Antes de enviar</p>' + checklist(["Mi meta es una situación concreta", "Tengo tres metas intermedias con plazo", "Mi rutina cabe en una semana difícil", "Sé cómo voy a medir mi progreso", "Revisé con las cuatro pasadas"]) + "</div></div>"
        + '<p class="nota">El monitor comenta en hasta 2 días hábiles. Recordatorio: la Misión destacada está en la Aula 6 (el episodio entero de pódcast resumido en cinco frases).</p>', R)
    return {"titulo": "Checkpoint · Tu plan para los próximos seis meses", "itens": [
        {"tipo": "html", "titulo": "Checkpoint: tu plan de estudio", "url": url},
        dict(missao("Entregar o Checkpoint do Módulo 12", "Escribe aquí tu plan para los próximos seis meses, en español, con las cinco partes (meta principal, metas intermedias, rutina, recursos y medición) y tus cuatro hábitos. Si quieres, graba también el audio de la versión ampliada.", ("Una meta profesional", "Basa tu meta principal en una situación profesional real de los próximos seis meses."), "audio_texto"), conclui_modulo=True),
    ]}


def desafio():
    url = pagina_livre("m12/desafio-final.html", "Desafio Final", "«Mi español, mi mundo»", "La última producción con devolución de nuestro equipo. Reúne las tres etapas en una presentación grabada, una columna de opinión y la cuarta grabación de la pregunta de partida. No suspende a nadie: con la devolución, recibes tu certificado.",
        '<div class="grid2">'
        + '<div class="card"><p class="k">Parte 1 · oral · de 5 a 7 minutos</p><p style="margin:0">Una presentación sobre un tema que conoces y te gusta: tu trabajo, un proyecto, una ciudad, un pasatiempo. En video o audio, sin leer, con un máximo de tres puntos en pantalla. Con apertura, una historia vivida, una explicación, una opinión y un cierre.</p></div>'
        + '<div class="card"><p class="k">Parte 2 · escrita · 250 palabras</p><p style="margin:0">Una columna de opinión con el formato de la Aula 8: tesis, dos o tres argumentos con ejemplos, contraargumento con respuesta y conclusión. Puede ser sobre el mismo tema de la presentación o sobre otro. Revísala con las cuatro pasadas antes de enviarla.</p></div>'
        + '</div>'
        + '<div class="card dark"><p class="k">Parte 3 · espejo</p><h3>El último «¿Quién eres?»</h3><p style="margin:0">Responde otra vez a la pregunta de partida, en hasta tres minutos: quién eres, qué viviste en esta formación y adónde quieres llegar. Después, escucha las cuatro grabaciones, del primer día hasta hoy, una detrás de otra.</p></div>'
        + "<h2>Cómo va a mirar el equipo tu producción</h2>"
        + tabela(["Criterio", "Ya lo logras", "Casi", "Todavía no"], [
            ["Comunicación", "El mensaje llega entero; se te sigue sin esfuerzo", "Uno o dos fragmentos piden atención extra", "Partes importantes no se entienden"],
            ["Fluidez", "Usas marcadores en lugar de silencios y retomas cuando te pierdes", "Pausas largas en algunos momentos", "Pausas frecuentes que rompen el mensaje"],
            ["Precisión", "Tiempos verbales, subjuntivo e hipótesis con corrección; errores raros", "Errores puntuales que no cambian el sentido", "Errores de la lista roja frecuentes"],
            ["Argumentación", "La columna tiene tesis clara, ejemplos y respuesta al contraargumento", "Falta un ejemplo o el contraargumento", "Ideas sueltas, sin tesis"],
            ["Adecuación", "Registro y vocabulario adecuados al público y al tema", "El registro oscila en algunos fragmentos", "Tono inadecuado o portuñol frecuente"],
        ])
        + '<div class="grid2"><div class="card"><p class="k">La devolución</p><p style="margin:0">Un video o audio de 6 a 8 minutos, en español, con un resumen escrito en portugués: una conquista concreta de cada parte, la comparación de tus cuatro grabaciones, hasta tres ajustes y un comentario sobre tu plan del Checkpoint. Llega en hasta 3 días hábiles.</p></div>'
        + '<div class="card"><p class="k">El certificado</p><p style="margin:0">Con la devolución recibes el certificado de conclusión del Espanhol Chave y se abre el video de Cierre de la formación. El certificado reconoce la formación concluida; no menciona niveles internacionales (para eso existe el DELE).</p></div></div>', R)
    return {"titulo": "Desafio Final", "itens": [
        {"tipo": "html", "titulo": "Desafio Final: las tres partes", "url": url},
        missao("Desafio Final · Parte 1 · Oral", "Graba una presentación de 5 a 7 minutos, sin leer, sobre un tema que conoces y te gusta, con apertura, una historia vivida, una explicación, una opinión y un cierre. Puede ser en video o en audio.", entrega="audio"),
        missao("Desafio Final · Parte 2 · Escrita", "Escribe una columna de opinión de 250 palabras, con tesis, dos o tres argumentos con ejemplos, contraargumento con respuesta y conclusión. Revísala con las cuatro pasadas antes de enviarla.", entrega="texto"),
        missao("Desafio Final · Parte 3 · Espejo", "Responde otra vez, en hasta tres minutos, a «¿Quién eres?»: quién eres, qué viviste en esta formación y adónde quieres llegar. Después, escucha tus cuatro grabaciones, del primer día hasta hoy.", entrega="audio"),
    ]}


def gerar():
    fases = [{"titulo": "Boas-vindas", "itens": [video("Vídeo 0 · «¿Y ahora qué?»")]}]
    for a in AULAS:
        fases.append(montar_aula(12, a, R))
        if a["n"] == 9:
            fases.append(aprender())
        if a["n"] == 10:
            fases.append(pronuncia())
    fases += [imersao(), revisao(), checkpoint(), desafio(),
              {"titulo": "Encerramento da formação", "itens": [video("Vídeo · Encerramento do Espanhol Chave: ¡lo lograste!")]}]
    return {
        "titulo": "Módulo 12 · Nuances e autonomia",
        "descricao": "O último módulo. A inauguração do escritório da Roma, a reportagem da Valeria e uma brasileira recém-chegada. Marcadores da fala, expressões, vocabulário por país, diminutivos, ironia, áudio em velocidade real, imprensa, texto de opinião, plano de estudo e a própria evolução. Termina com o Desafio Final, o certificado e o Encerramento.",
        "capa": "/capas-prontas/pronta-constelacao.jpg",
        "fases": fases,
    }
