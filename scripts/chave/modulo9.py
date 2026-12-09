"""Espanhol Chave · Módulo 9 · Precisão (roteiro de dezembro de 2026).
Primeiro módulo do Aprofundamento: a partir daqui, tudo em espanhol."""
from base import checklist, corr, fill, mc, missao, montar_aula, semaforo, video
from gerar import audio, pagina_exercicios, pagina_livre, tabela
from modulo9_a import AULAS_A
from modulo9_b import AULAS_B
from modulo9_c import AULAS_C

R = "Espanhol Chave · Módulo 9"
AULAS = AULAS_A + AULAS_B + AULAS_C

LISTA_ROJA = tabela(["Nº", "Delata el portugués", "Correcto", "Aula"], [
    ["1", "Cuando llegarás · cuando llegar", "Cuando llegues", "1"],
    ["2", "Para tú revisar", "Para que revises", "2"],
    ["3", "Quien tendrá dudas, pregunte", "Quien tenga dudas, que pregunte", "3"],
    ["4", "Es muy interesado en el proyecto", "Está muy interesado en el proyecto", "6"],
    ["5", "Por cierto (= com certeza)", "Seguro · sin duda · claro", "7"],
    ["6", "Me acordé a las seis · acordé de ti", "Me desperté a las seis · me acordé de ti", "8"],
    ["7", "Veo María · conozco tu jefe", "Veo a María · conozco a tu jefe", "9"],
    ["8", "En el lunes · llegar en casa", "El lunes · llegar a casa", "9"],
    ["9", "Me duele mi cabeza", "Me duele la cabeza", "9"],
    ["10", "Asistí la serie", "Vi la serie · asistí a la reunión", "8"],
])


def pronuncia():
    frase = "También es difícil explicar en una reunión final por qué el informe del hotel de Brasil no tiene un nivel normal."
    secoes = [
        {"titulo": "Vocales limpias antes de M y N", "sub": "Pon la mano bajo la nariz: si sale aire durante la vocal, todavía estás nasalizando.", "itens": [
            mc("En español, la vocal antes de M o N:", ["se mantiene limpia y la N se pronuncia con la lengua", "se vuelve nasal, como en portugués"], 0, embaralhar=False),
            mc("Escucha. ¿Cómo suena la vocal?", ["limpia, sin nariz", "nasal, como «também»"], 0, audio="también", voz="cl", embaralhar=False),
            mc("Escucha y elige la palabra:", ["reunión", "reunião", "reuniones"], 0, audio="reunión", voz="cl"),
            mc("Escucha y elige la palabra:", ["canción", "cansado", "cansón"], 0, audio="canción", voz="cl"),
            mc("¿Cuántas sílabas tiene «comprender», con la N pronunciada?", ["tres: com-pren-der", "dos", "cuatro"], 0),
        ]},
        {"titulo": "La L al final", "sub": "La punta de la lengua toca detrás de los dientes de arriba y se queda ahí un instante.", "itens": [
            mc("En español, la L final se pronuncia:", ["como una L completa, con la lengua", "como una U: «papéu»"], 0, embaralhar=False),
            mc("Escucha. ¿Qué palabra es?", ["papel", "papá", "papeo"], 0, audio="papel", voz="cl"),
            mc("Escucha. ¿Qué palabra es?", ["español", "españo", "españoles"], 0, audio="español", voz="cl"),
            mc("Escucha. ¿Qué palabra es?", ["difícil", "difíciu", "difíciles"], 0, audio="difícil", voz="cl"),
            mc("Escucha la frase del desafío. ¿Cuántas palabras terminan en L?", ["seis: difícil, final, hotel, Brasil, nivel, normal", "dos", "cuatro"], 0, audio=frase, voz="cl"),
        ]},
    ]
    url, total = pagina_exercicios("m9/pronuncia-exercicios.html", "Módulo 9 · Pronúncia em Foco", "Nasales y L final",
        f"Dos sonidos que delatan el portugués incluso en personas con un español muy bueno. Diez ejercicios y el desafío: graba tres veces «{frase}», elige la mejor y compárala con la voz de Valeria.", secoes, R)
    return {"titulo": "Pronúncia em Foco · Nasales y L final", "itens": [video("Vídeo · Nasales y L final"), {"tipo": "html", "titulo": f"Ejercicios de escucha ({total})", "url": url, "exercicios": total}]}


def aprender():
    url = pagina_livre("m9/aprender-a-aprender.html", "Módulo 9 · Aprender a Aprender", "IA y correctores", "Si solo copias la versión corregida, el texto mejora, pero tu español no. Y en una reunión en vivo no hay corrector.",
        tabela(["Paso", "Cómo"], [
            ["1 · Revisa tú antes", "Haz las cuatro pasadas de la Aula 10 y solo después usa la herramienta. Así comparas tu revisión con la de la máquina."],
            ["2 · Pide explicación", "Por ejemplo: «Corrige este correo y explica cada cambio en una línea. No cambies el estilo si no hay error.»"],
            ["3 · Alimenta tu lista roja", "Cada error que la herramienta encuentre y tú no viste va a tu lista personal. Si aparece tres veces, se convierte en una carta de tu baraja."],
        ])
        + '<div class="card"><p class="k">Ejemplo de lista personal</p><p class="es" style="margin:0">1. cuando + futuro → subjuntivo (3 veces) · 2. llegar en → llegar a (2) · 3. por cierto ≠ com certeza (1)</p></div>'
        + '<div class="missao"><p class="k">Missão Chave · esta semana</p><h3>Yo contra la máquina</h3><p style="margin:0">Elige un texto tuyo de este módulo, revísalo con las cuatro pasadas y después con una herramienta, pidiendo explicaciones. Comparte en la comunidad cuántos errores encontraste tú y cuántos encontró la herramienta, y empieza tu lista roja personal.</p></div>'
        + '<p class="nota">Las herramientas también se equivocan, sobre todo con variantes regionales y con el tono: si una corrección te parece rara, pregunta en la comunidad. Y nunca pegues datos confidenciales de tu empresa en herramientas externas.</p>', R)
    return {"titulo": "Aprender a Aprender · IA y correctores", "itens": [video("Vídeo · IA y correctores"), {"tipo": "html", "titulo": "IA y correctores", "url": url}]}


def imersao():
    lento = ("Hola, les habla Renata. Tengo primos en Los Ángeles. Allá mucha gente habla español en casa e inglés en el trabajo, y a veces mezclan los dos: dicen «parquear» por estacionar o «el lonche» por el almuerzo. "
             "Se entiende, pero en un correo formal es mejor la forma general: no «aplicar para un trabajo», sino «postularse» o «solicitar un puesto».")
    rapido = "Oye, primo, te llamo para atrás en cinco minutos, que estoy parqueando la troca."
    secoes = [{"titulo": "El español en Estados Unidos", "sub": "Escucha primero la versión lenta, arriba, y después la versión real.", "itens": [
        mc("En Los Ángeles, la comunidad hispana más grande es:", ["mexicana", "cubana", "argentina"], 0),
        mc("En Miami predominan las comunidades:", ["cubana y venezolana", "mexicana y guatemalteca", "chilena y peruana"], 0),
        mc("En Nueva York son muy grandes las comunidades:", ["puertorriqueña y dominicana", "uruguaya y paraguaya", "española"], 0),
        mc("«Parquear» en el español general es:", ["estacionar", "pasear", "aparcar en un parque"], 0),
        mc("«El lonche» es:", ["el almuerzo", "la merienda", "el bocadillo"], 0),
        mc("En un correo profesional, en vez de «aplicar para un trabajo»:", ["postularse o solicitar un puesto", "aplicarse un trabajo", "llamar para atrás"], 0),
        mc("Escucha la versión real. ¿Qué está haciendo la persona?", ["estacionando la camioneta", "almorzando", "pasando la aspiradora"], 0, audio=rapido, voz="us_f", embaralhar=False),
        mc("«Te llamo para atrás» es un calco de:", ["to call back: «te devuelvo la llamada»", "un error de portugués", "una expresión de España"], 0),
    ]}]
    url, total = pagina_exercicios("m9/imersao.html", "Módulo 9 · Imersão Cultural", "El español en Estados Unidos",
        f'La familia de Renata: Los Ángeles, Miami y Nueva York, y el «spanglish» que nace del contacto con el inglés. <button type="button" class="ouvir" data-ouvir="{audio(lento, "us_f")}">▶ Escuchar la versión lenta</button><br><small>Voz sintética, solo para reconocer el acento.</small>'
        + tabela(["Expresión", "Viene de", "En el español general"], [["parquear", "to park", "estacionar"], ["la troca", "truck", "la camioneta"], ["el lonche", "lunch", "el almuerzo"], ["llamar para atrás", "to call back", "devolver la llamada"], ["vacunar la carpeta", "to vacuum the carpet", "pasar la aspiradora por la alfombra"], ["aplicar para un trabajo", "to apply for a job", "postularse, solicitar un puesto"]])
        + '<small>El spanglish es para reconocer: en contexto profesional, la forma general. Para el contacto ligero de la semana: las películas <i>Mujeres de verdad tienen curvas</i> e <i>In the Heights</i> (con subtítulos en español; la oferta en streaming cambia y algunos títulos no están en Brasil: si no lo encuentras, mira el tráiler oficial y una entrevista con quien lo dirigió, en YouTube) y la música de Selena y Gloria Estefan. Tarea ligera: busca una oferta de trabajo en español de una empresa estadounidense y marca los calcos del inglés.</small>',
        secoes, R)
    return {"titulo": "Imersão Cultural · El español en Estados Unidos", "itens": [{"tipo": "html", "titulo": f"El español en Estados Unidos ({total})", "url": url, "exercicios": total}]}


def revisao():
    secoes = [
        {"titulo": "Corrección relámpago", "sub": "Cinco segundos por frase: corrige en voz alta y después escribe.", "itens": [
            corr("«En cuanto tendré los datos, te aviso.»", ["En cuanto tenga los datos, te aviso."], "Aula 1."),
            corr("«Te llamo para tú confirmar.»", ["Te llamo para que confirmes."], "Aula 2."),
            corr("«Llamé el cliente en el martes.»", ["Llamé al cliente el martes."], "Aula 9."),
            corr("«Por cierto que voy.» (com certeza)", ["Claro que voy.", "Seguro que voy.", "Por supuesto que voy."], "Aula 7."),
            corr("«Me olvidé que era feriado.»", ["Me olvidé de que era feriado."], "Aula 8."),
            corr("«Soy muy lista para el puesto.» (preparada)", ["Estoy muy lista para el puesto.", "Estoy lista para el puesto."], "Aula 6."),
        ]},
        {"titulo": "Quiz del módulo", "sub": "Ocho preguntas, una por tema.", "itens": [
            fill("Cuando ___ (terminar, tú), avísame.", ["termines"]),
            fill("Te lo mando para que lo ___ (leer).", ["leas"]),
            fill("No hay nadie que ___ (saber) la contraseña.", ["sepa"]),
            fill("Aunque ___ (llover) mañana, vamos. (hipótesis)", ["llueva"]),
            fill("Espero que te ___ gustado.", ["haya"]),
            mc("«O jantar está gostoso»:", ["La cena está rica.", "La cena es rica.", "La cena está gustosa."], 0),
            mc("«Pelo jeito, vai chover»:", ["Por lo visto, va a llover.", "Por cierto, va a llover.", "Para lo visto, va a llover."], 0),
            mc("«Liguei para a Renata»:", ["Llamé a Renata.", "Llamé Renata.", "Llamé para Renata."], 0),
        ]},
    ]
    url, total = pagina_exercicios("m9/revisao-quiz.html", "Módulo 9 · Revisão Inteligente", "La lista roja de Valeria",
        "Los errores que todavía delatan el portugués, reunidos en un solo lugar. Esta ficha queda en tu Acervo: consúltala antes de enviar cualquier texto importante." + LISTA_ROJA, secoes, R)
    sem = pagina_livre("m9/revisao-semaforo.html", "Módulo 9 · Revisão Inteligente", "El semáforo del Módulo 9", "Verde: lo hago sin pensar. Amarillo: lo hago con esfuerzo. Rojo: todavía no. Cada amarillo o rojo muestra qué aula repasar.",
        semaforo([("Usar subjuntivo con cuando en el futuro", "Aula 1"), ("Usar para que", "Aula 2"), ("Usar subjuntivo en las relativas", "Aula 3"), ("Elegir el modo con aunque", "Aula 4"), ("Usar haya + participio", "Aula 5"), ("Elegir ser o estar con listo, rico, interesado", "Aula 6"), ("Usar las expresiones fijas con por y para", "Aula 7"), ("Acertar la preposición de los verbos", "Aula 8"), ("Usar la «a» personal", "Aula 9"), ("Revisar en cuatro pasadas", "Aula 10")]), R)
    return {"titulo": "Revisão Inteligente", "itens": [video("Vídeo · La lista roja"), {"tipo": "html", "titulo": f"Lista roja, corrección y quiz ({total})", "url": url, "exercicios": total}, {"tipo": "html", "titulo": "Semáforo: qué repasar", "url": sem}]}


def checkpoint():
    correo = ('<div class="card"><p class="k">El correo</p><p class="es" style="margin:0"><b>Asunto:</b> Reunión con el equipo<br><br>Hola, Andrés,<br><br>'
              'Te escribo para tú saber que en el jueves vamos a presentar el proyecto. Cuando llegarás a la oficina, busca Renata en la recepción. Ella es muy interesada en conocerte. Por cierto que vas a gustar del equipo: todos son muy listos y trabajadores.<br><br>'
              'Me acordé que necesitas el contrato. Te lo envío hoy para tú firmar antes de la reunión. Si tienes alguna duda, no hay nadie que sabe más del proyecto que Camila.<br><br>¡Hasta el jueves!</p></div>')
    url = pagina_livre("m9/checkpoint.html", "Módulo 9 · Checkpoint", "Diez errores, diez explicaciones", "Este correo tiene diez errores típicos del brasileño. Devuelve la versión corregida, con una línea que explique cada corrección. La entrega abre el Módulo 10.",
        correo
        + '<div class="grid2"><div class="card"><p class="k">Tres versiones</p><p style="margin:0"><b>Guiada:</b> usa la lista roja como guía, error por error. <b>Estándar (recomendada):</b> encuentra los diez errores solo, con las cuatro pasadas. <b>Ampliada:</b> además de corregir, reescribe el correo en un registro un poco más formal, para un director.</p></div>'
        + '<div class="card"><p class="k">Antes de enviar</p>' + checklist(["Encontré los diez errores", "Expliqué cada corrección con la regla, no solo con «suena mejor»", "Hice las cuatro pasadas", "Leí el texto final en voz alta", "Añadí a mi lista personal los errores que yo también cometería"]) + "</div></div>"
        + '<p class="nota">El monitor comenta en hasta 2 días hábiles, con atención especial a las explicaciones: muestran si entendiste la regla o acertaste por intuición. Recordatorio: la Misión destacada está en la Aula 10 (reescribir tu texto del Módulo 5).</p>', R)
    return {"titulo": "Checkpoint · Diez errores, diez explicaciones", "itens": [
        {"tipo": "html", "titulo": "Checkpoint: el correo con diez errores", "url": url},
        dict(missao("Entregar o Checkpoint do Módulo 9", "Escribe aquí el correo a Andrés corregido y, debajo, una línea por cada uno de los diez errores, con la regla que explica la corrección.", ("Versión ampliada", "Si quieres, añade al final el correo reescrito en un registro más formal, para un director."), "texto"), conclui_modulo=True),
    ]}


def gerar():
    fases = [{"titulo": "Boas-vindas", "itens": [video("Vídeo 0A · Bienvenido al Aprofundamento"), video("Vídeo 0B · La propuesta de Javier")]}]
    for a in AULAS:
        fases.append(montar_aula(9, a, R))
        if a["n"] == 9:
            fases.append(pronuncia())
        if a["n"] == 10:
            fases.append(aprender())
    fases += [imersao(), revisao(), checkpoint()]
    return {
        "titulo": "Módulo 9 · Precisão",
        "descricao": "Abre o Aprofundamento, agora todo em espanhol. Javier convida a Camila para dirigir o escritório do México e a Valeria anota a «lista roja»: subjuntivo no futuro, finalidade, relativas, aunque, haya + particípio, ser e estar, por e para, verbos com preposição, a «a» pessoal e a revisão em quatro passadas.",
        "capa": "/capas-prontas/correos.jpg",
        "fases": fases,
    }
