"""Espanhol Chave · Módulo 9 · aulas 4 a 6."""
from base import fill, match, mc
from gerar import tabela

AULAS_B = [
    # ---------------------------------------------------------------- AULA 4
    {
        "n": 4,
        "titulo": "Aunque llueva: concessão",
        "lead": "Aunque + indicativo informa un hecho; aunque + subjuntivo imagina una posibilidad o presenta un hecho que no cambia nada.",
        "historia": [
            mc("Aunque el sueldo ___ mejor, tengo miedo. (lo sabe)", ["es", "sea"], 0, "Un hecho que informa: indicativo.", embaralhar=False),
            fill("Aunque te ___ (pagar) el doble, no vale la pena. (si te pagan)", ["paguen"]),
            fill("Aunque ___ (ser) difícil, es lo que quiero hacer.", ["sea"]),
            fill("Me voy a Madrid, aunque ___ (hacer) frío.", ["haga"]),
            mc("Por más que lo ___, la respuesta es la misma. (de hecho lo piensa)", ["pienso", "piense"], 0, embaralhar=False),
            mc("«Mesmo assim»:", ["aun así", "aún así", "aun que así"], 0, "«Aun», sin acento, cuando significa «incluso»."),
            mc("Escucha a Sofía. ¿Qué decidió?", ["irse a Madrid", "quedarse en México", "volver a Lima"], 0,
               "«Yo ya decidí: me voy a Madrid.»", audio="Yo ya decidí: me voy a Madrid. Aunque haga frío, aunque esté lejos de mi familia.", voz="pe"),
        ],
        "trabalho": [
            mc("«Mesmo que atrase, vamos entregar com qualidade»:", ["Aunque se retrase, vamos a entregar con calidad.", "Aunque se retrasa, vamos a entregar con calidad.", "Mismo que se retrase, vamos a entregar con calidad."], 0),
            mc("«Embora o prazo seja curto, conseguimos» (o prazo é curto, é um fato):", ["Aunque el plazo es corto, lo logramos.", "Aunque el plazo sea corto, lo logramos."], 0, "En español, el hecho conocido va en indicativo.", embaralhar=False),
            fill("«Por mais que eu explique, ele não entende» → Por más que le ___, no lo entiende.", ["explico"]),
            fill("Aunque el cliente ___ (decir) que no, vamos a intentarlo. (todavía no contestó)", ["diga"]),
            match("Une la frase con su sentido:", [["Aunque llueve, vamos.", "está lloviendo"], ["Aunque llueva, vamos.", "llueva o no"], ["Aun así, vamos.", "mesmo assim"]]),
        ],
        "missao": ("Una decisión difícil", "Graba un audio de un minuto sobre una decisión difícil que tomaste o que vas a tomar. Usa «aunque» con indicativo para los hechos y con subjuntivo para las posibilidades, además de «por más que» y «aun así»."),
        "prof": ("La objeción del cliente", "Responde a una objeción de un cliente con una concesión: «Aunque el precio es más alto, … Aunque surjan imprevistos, nos comprometemos a…»."),
        "entrega": "audio",
        "ficha": tabela(["Aunque + indicativo", "Aunque + subjuntivo"], [
            ["Informo un hecho real que el otro quizás no sabe.", "Hablo de una hipótesis, o de un hecho que no cambia nada."],
            ["Aunque el sueldo es mejor, tengo miedo.", "Aunque te paguen el doble, no vale la pena."],
            ["Aunque llueve, vamos. (está lloviendo)", "Aunque llueva, vamos. (llueva o no)"],
        ]) + '<p class="nota">En portugués: «embora esteja chovendo» informa; «mesmo que chova» imagina. En español, la misma palabra y el modo hace el trabajo. «Por más que» sigue la misma lógica. «Aun así», sin acento. «Extrañar» es sentir falta (en España también «echar de menos»).</p>',
        "banco": ["aunque + indicativo (hecho)", "aunque + subjuntivo (hipótesis)", "aunque sea", "por más que", "aun así", "el sueldo", "valer la pena", "extrañar", "brindar", "de rodillas", "comprometerse a"],
        "erros": [("aún así", "aun así"), ("aunque el plazo sea corto (hecho conocido)", "aunque el plazo es corto")],
    },
    # ---------------------------------------------------------------- AULA 5
    {
        "n": 5,
        "titulo": "Que te haya ido bien: o perfecto de subjuntivo",
        "lead": "Haya + participio para reaccionar, dudar y desear sobre algo que ya pasó, y para lo que estará terminado antes de otra acción.",
        "historia": [
            mc("¿Y? Espero que le ___ ido bien.", ["haya", "ha", "habrá"], 0),
            fill("Me alegra que se lo ___ dicho yo, y no otra persona.", ["haya"]),
            fill("No creo que lo ___ esperado.", ["haya"]),
            fill("Me parece muy profesional que la ___ llamado antes de decidir.", ["haya"]),
            mc("Cuando ___ terminado el correo, se lo enseño a Valeria. (yo)", ["haya", "habré", "he"], 0),
            mc("Antes de la entrevista se dice:", ["Que te vaya bien.", "Que te haya ido bien."], 0, "«Que te haya ido bien» se dice después.", embaralhar=False),
            mc("Escucha a Camila. ¿Cómo reaccionó la directora?", ["se sorprendió, pero dijo que es una gran oportunidad", "se enfadó mucho", "ya lo sabía"], 0,
               "«Se sorprendió… Pero dijo que es una gran oportunidad.»", audio="Se sorprendió. No creo que lo haya esperado. Pero dijo que es una gran oportunidad.", voz="mx"),
        ],
        "trabalho": [
            fill("«Fico feliz que tenham aprovado o orçamento» → Me alegra que ___ aprobado el presupuesto.", ["hayan"]),
            mc("«Não acredito que ele tenha enviado o arquivo errado»:", ["No creo que haya enviado el archivo equivocado.", "No creo que ha enviado el archivo equivocado.", "No creo que habrá enviado el archivo equivocado."], 0),
            mc("«Quando vocês tiverem revisado, me avisem»:", ["Cuando lo hayan revisado, avísenme.", "Cuando lo habrán revisado, avísenme.", "Cuando lo revisaren, avísenme."], 0),
            fill("En un correo de seguimiento: «Espero que la reunión le ___ resultado útil.»", ["haya"]),
            fill("Es raro que el cliente no ___ contestado en una semana.", ["haya"]),
        ],
        "missao": ("Tres respuestas", "Responde por escrito a tres mensajes reales o imaginarios de esta semana: alguien que volvió de un viaje, alguien que tuvo un problema y alguien que logró algo. En cada respuesta, una frase con «haya» + participio."),
        "prof": ("El correo de seguimiento", "Escribe un correo de seguimiento después de una reunión con un cliente: «Espero que la reunión le haya resultado útil. Me alegra que hayamos podido… En cuanto hayan revisado la propuesta, …»."),
        "entrega": "texto",
        "ficha": tabela(["Persona", "Haber", "+ participio"], [["yo", "haya", "haya hablado"], ["tú", "hayas", "hayas hecho"], ["usted, él, ella", "haya", "haya ido"], ["nosotros", "hayamos", "hayamos terminado"], ["ustedes, ellos", "hayan", "hayan visto"]])
        + tabela(["Uso", "Ejemplo"], [["emoción", "Me alegra que hayas venido."], ["duda", "No creo que lo haya leído."], ["deseo", "Espero que te haya gustado."], ["valoración", "Es raro que no haya contestado."], ["futuro terminado", "Cuando hayas terminado, avísame."]])
        + '<p class="nota">En portugués: «tenha falado», «tiver terminado». «Que te vaya bien» antes; «que te haya ido bien» después. «Enseñar» en el sentido de mostrar es común en España y México.</p>',
        "banco": ["haya · hayas", "hayamos · hayan", "espero que te haya ido bien", "me alegra que hayas…", "no creo que haya…", "es raro que no haya…", "cuando hayas terminado", "mejor de lo que pensaba", "enseñar (mostrar)", "dar seguimiento"],
        "erros": [("espero que te ha ido bien", "espero que te haya ido bien"), ("cuando habrás terminado", "cuando hayas terminado")],
    },
    # ---------------------------------------------------------------- AULA 6
    {
        "n": 6,
        "titulo": "Ser listo, estar listo: mudanças de sentido",
        "lead": "Los adjetivos que cambian de sentido con ser y estar, y los dos que pueden crear problemas en el trabajo.",
        "historia": [
            mc("¡Qué rico ___ este ceviche!", ["está", "es"], 0, "«Está rico» = sabroso. «Es rico» = tiene dinero.", embaralhar=False),
            mc("¿___ lista para Madrid? (preparada)", ["Estás", "Eres"], 0, embaralhar=False),
            mc("Tranquila, ___ muy lista. (inteligente)", ["eres", "estás"], 0, embaralhar=False),
            mc("No ___ aburrido. ___ aburrido de tus chistes.", ["Soy · Estoy", "Estoy · Soy", "Soy · Soy"], 0, "El primero: característica. El segundo: lo que siente."),
            fill("___ muy orgullosa de ustedes.", ["Estoy"]),
            mc("«Ele é interesseiro»:", ["Es muy interesado.", "Está muy interesado.", "Es muy interesante."], 0),
            mc("Escucha a Sofía. ¿Qué está listo?", ["las maletas", "ella", "la casa"], 0,
               "«Las maletas están listas. Yo, no tanto.»", audio="Las maletas están listas. Yo, no tanto.", voz="pe"),
        ],
        "trabalho": [
            mc("«O relatório está pronto»:", ["El informe está listo.", "El informe es listo.", "El informe está pronto."], 0),
            mc("«O cliente está interessado na proposta»:", ["El cliente está interesado en la propuesta.", "El cliente es interesado en la propuesta."], 0, "«Es interesado» = interesseiro.", embaralhar=False),
            fill("«O projeto ainda está verde» → El proyecto todavía ___ verde.", ["está"]),
            fill("Este barrio ___ seguro. (sin peligro)", ["es"]),
            match("Une cada frase con su sentido:", [["Es listo.", "inteligente"], ["Está listo.", "preparado"], ["Está malo.", "enfermo"], ["Es cansado.", "que cansa"]]),
        ],
        "missao": ("Ser y estar", "Escribe diez frases, dos con cada uno de cinco adjetivos de la tabla: una con «ser» y otra con «estar». Que sean frases de tu vida real."),
        "prof": ("El perfil del candidato", "Escribe un breve perfil de un candidato para un puesto en tu empresa, usando con precisión «es listo», «está interesado», «es seguro de sí mismo» y «está listo para…». Revisa que nada suene ambiguo."),
        "entrega": "texto",
        "ficha": tabela(["Adjetivo", "Con ser", "Con estar"], [
            ["listo", "inteligente", "preparado, terminado"], ["rico", "con mucho dinero", "sabroso"], ["aburrido", "que aburre a los demás", "que siente aburrimiento"],
            ["malo", "mala persona, de mala calidad", "enfermo, en mal estado"], ["verde", "de color verde", "que no está maduro, sin experiencia"], ["despierto", "espabilado, rápido", "que no duerme"],
            ["cansado", "que cansa", "que siente cansancio"], ["interesado", "que solo piensa en su beneficio", "que tiene interés"], ["seguro", "sin peligro", "sin dudas"],
        ]) + '<p class="nota"><b>Lista roja:</b> «es interesado» para decir que alguien tiene interés → «está interesado en…». Y «es cansado» describe una tarea: «el viaje es cansado»; si tú lo sientes, «estoy cansado».</p>',
        "banco": ["ser listo · estar listo", "estar rico", "ser aburrido · estar aburrido", "estar malo", "estar verde", "ser interesado", "estar interesado en", "ser cansado", "estar seguro de", "estar orgulloso de", "maduro"],
        "erros": [("es interesado en el proyecto", "está interesado en el proyecto"), ("el ceviche es rico", "el ceviche está rico")],
    },
]
