"""Espanhol Chave · Módulo 11 · Registro e situações formais (roteiro de dezembro de 2026)."""
from base import checklist, corr, fill, match, mc, missao, montar_aula, semaforo, video
from gerar import audio, pagina_exercicios, pagina_livre, tabela
from modulo11_a import AULAS_A
from modulo11_b import AULAS_B

R = "Espanhol Chave · Módulo 11"

AULA_10 = {
    "n": 10,
    "titulo": "Ligações formais: marcar, confirmar, remarcar",
    "lead": "Una llamada formal tiene partes claras: saludo, presentación, pedido, propuesta, negociación, confirmación y despedida. La frase clave: «Entonces quedamos…».",
    "historia": [
        fill("Buenos días, Mariela. Le ___ Camila Rocha, de la oficina de México.", ["habla"]),
        fill("¿Se ___ el señor Herrera?", ["encuentra"]),
        fill("¿Desea dejarle algún ___?", ["recado"]),
        fill("Le ___ para fijar la reunión de arranque. (imperfecto de cortesía)", ["llamaba"]),
        fill("Entonces ___ el martes 16 a las diez, en sus oficinas.", ["quedamos"]),
        mc("«Quem fala?», en lo formal:", ["¿De parte de quién?", "¿Quién habla?", "¿Quién es usted?"], 0),
        mc("Escucha a Mariela. ¿Qué día propone?", ["el martes 16 a la misma hora", "el lunes 15 a las diez", "el viernes"], 0,
           audio="Déjeme revisar su agenda… El lunes lo tiene ocupado. ¿Qué le parece el martes 16 a la misma hora?", voz="cr_f"),
    ],
    "trabalho": [
        mc("«Aguarde um momento, vou transferir»:", ["Un momento, por favor, le paso.", "Aguarde un momento, voy a transferir.", "Espere, le transfiero ya."], 0),
        fill("«Peça para ele me retornar» → Dígale, por favor, que me ___ la llamada.", ["devuelva"]),
        fill("«Infelizmente preciso remarcar» → ___, tengo que cambiar la reunión.", ["Lamentablemente"]),
        mc("Para cambiar una reunión:", ["razón breve, alternativa concreta y una sola disculpa", "explicar todo con detalle y disculparse varias veces", "no dar ninguna razón"], 0),
        match("Une el momento con la frase:", [["presentarse", "Le habla…"], ["pedir por alguien", "¿Se encuentra…?"], ["si no está", "¿Desea dejar un recado?"], ["confirmar", "Entonces quedamos…"], ["problemas técnicos", "Se corta un poco."]]),
    ],
    "missao": ("Dos llamadas", "Graba dos llamadas simuladas de un minuto cada una: en la primera, marcas una cita con un médico, un abogado o un servicio; en la segunda, la cambias por un imprevisto."),
    "prof": ("Marcar con un cliente", "Graba la llamada en la que marcas una reunión con un cliente o proveedor real o posible, con presentación, propuesta, negociación de horario y confirmación final."),
    "entrega": "audio",
    "ficha": tabela(["Momento", "Frases útiles"], [
        ["presentarse", "Le habla… de… · Soy… de la empresa…"], ["pedir por alguien", "¿Se encuentra…? · ¿Podría hablar con…? · ¿Me comunica con…?"],
        ["si no está", "¿Desea dejar un recado? · ¿Le digo que le devuelva la llamada? · Le paso con…"], ["proponer", "Le llamaba para… · ¿Le vendría bien…? · ¿Qué le parece…?"],
        ["confirmar", "Entonces quedamos… · Le confirmo… · ¿Me lo confirma por correo?"], ["cambiar", "Lamentablemente, tengo que cambiar… · ¿Sería posible pasarla al…? · Disculpe las molestias."],
        ["problemas técnicos", "Se corta un poco. · ¿Me escucha? · Le vuelvo a llamar."],
    ]) + '<p class="nota">Repetir día, hora y lugar evita confusiones. «Aguarde um momento» es «un momento, por favor» o «no cuelgue». Para cambiar una reunión: razón breve, alternativa concreta y una sola disculpa; explicar demasiado suena a excusa.</p>',
    "banco": ["le habla…", "¿se encuentra…?", "¿de parte de quién?", "le paso con…", "dejar un recado", "devolver la llamada", "no cuelgue", "le llamaba para", "¿le vendría bien…?", "entonces quedamos", "la reunión de arranque", "que tenga buen día"],
    "erros": [("¿quién habla? (formal)", "¿de parte de quién?"), ("aguarde un momento", "un momento, por favor")],
}
AULAS = AULAS_A + AULAS_B + [AULA_10]


def pronuncia():
    secoes = [{"titulo": "Soletrear, dictar y hablar por teléfono", "sub": "Para aclarar una letra, usa un nombre: «R de Roma», «V de Valencia».", "itens": [
        mc("La letra H se llama:", ["hache", "agá", "jota"], 0),
        mc("La letra Y se llama:", ["i griega o ye", "ípsilon", "jota"], 0),
        mc("Para distinguir B y V en América:", ["be larga y ve corta", "be y uve, siempre", "no se distinguen"], 0),
        mc("@ se dice:", ["arroba", "arrouba", "en"], 0),
        mc("«_» se dice:", ["guion bajo", "underline", "raya baja"], 0),
        mc("Escucha. ¿Qué apellido deletrea?", ["Rocha", "Roca", "Rosa"], 0, audio="Rocha: erre, o, ce, hache, a. R de Roma, C de Cádiz, H de Honduras.", voz="mx"),
        mc("Escucha. ¿Cuál es el correo?", ["camila.rocha@empresa.com", "camilarocha@empresa.com", "camila-rocha@empresa.com"], 0, audio="camila punto rocha arroba empresa punto com, todo en minúsculas.", voz="mx"),
        mc("Escucha. ¿Cuál es el número?", ["55 32 18 07", "55 23 18 07", "55 32 80 07"], 0, audio="Cincuenta y cinco, treinta y dos, dieciocho, cero siete.", voz="cr_f"),
        mc("Para no confundir «seis» y «siete» en una mala conexión:", ["«seis, el número seis», y pedir confirmación", "hablar más rápido", "decirlo en inglés"], 0),
    ]}]
    url, total = pagina_exercicios("m11/pronuncia-exercicios.html", "Módulo 11 · Pronúncia em Foco", "Soletrear, dictar y hablar por teléfono",
        "El momento más delicado de una llamada formal es cuando dictas tu apellido, tu correo o un número. Nueve ejercicios y el desafío: graba tu nombre deletreado, tu correo y tu teléfono (puede ser un correo inventado) y pide a un colega de la comunidad que lo escriba a partir de tu audio.", secoes, R)
    return {"titulo": "Pronúncia em Foco · Soletrear y dictar", "itens": [video("Vídeo · Soletrear, dictar y hablar por teléfono"), {"tipo": "html", "titulo": f"Ejercicios de escucha ({total})", "url": url, "exercicios": total}]}


def aprender():
    url = pagina_livre("m11/aprender-a-aprender.html", "Módulo 11 · Aprender a Aprender", "Tu banco de frases", "Los profesionales que escriben bien en una segunda lengua no inventan cada frase desde cero: tienen un repertorio. Este módulo te dio muchas fórmulas; ahora, guárdalas de forma que te sirvan.",
        tabela(["Paso", "Cómo"], [
            ["1 · Por situación", "Organiza por situación, no por gramática: abrir un correo, pedir, reclamar, agradecer, confirmar, cambiar una reunión, llamadas, reuniones."],
            ["2 · Frases completas", "Guarda frases reales con espacios para completar y anota el registro: formal, neutro o informal."],
            ["3 · Aliméntalo", "Cuando un cliente o colega te escriba una frase que te guste, cópiala en tu banco."],
        ])
        + '<div class="card"><p class="k">Ejemplo</p><p class="es" style="margin:0">Pedir · formal · ¿Le importaría ___ antes del ___?<br>Confirmar · neutro · Entonces quedamos el ___ a las ___.<br>Reclamar · formal · Lamentablemente, ___. Les solicitamos que ___ en un plazo de ___.</p></div>'
        + '<div class="missao"><p class="k">Missão Chave · esta semana</p><h3>Treinta fórmulas</h3><p style="margin:0">Crea tu banco de frases con al menos 30 fórmulas de este módulo, organizadas en las ocho carpetas. Compártelo con tu monitor para que lo revise antes de usarlo en el trabajo.</p></div>'
        + '<p class="nota">Puede ser un documento simple, una nota en el celular o una lista. Te prepara para la autonomía del Módulo 12.</p>', R)
    return {"titulo": "Aprender a Aprender · Tu banco de frases", "itens": [video("Vídeo · Tu banco de frases"), {"tipo": "html", "titulo": "Tu banco de frases", "url": url}]}


def imersao():
    lento = ("Con mucho gusto les cuento de Costa Rica. Aquí nos tratamos de usted hasta en la familia y entre amigos, y no es distancia: es cariño. "
             "Somos un país sin ejército desde 1948, con volcanes, bosques nubosos como Monteverde y playas en el Pacífico y en el Caribe. "
             "Y si alguien les pregunta cómo están, la respuesta es fácil: ¡pura vida!")
    rapido = "Diay, mae, ¿todo bien? ¡Pura vida! Ese plan está tuanis. Con mucho gusto le ayudo, usted solo me avisa."
    secoes = [{"titulo": "Costa Rica y Centroamérica", "sub": "Escucha primero la versión lenta, arriba, y después la versión real.", "itens": [
        mc("En Costa Rica, el «usted» entre amigos y familia es señal de:", ["cariño, no distancia", "enfado", "mucha formalidad"], 0),
        mc("Costa Rica no tiene ejército desde:", ["1948", "1990", "1821"], 0),
        mc("«¡Pura vida!» significa:", ["tudo bem, ótimo, obrigado, tchau", "vida difícil", "só natureza"], 0),
        mc("«Mae» es:", ["cara, amigo (informal)", "mãe", "senhor"], 0),
        mc("«Tuanis» es:", ["legal, bacana", "atrasado", "caro"], 0),
        mc("«Tico, tica» es:", ["costarriquenho, costarriquenha", "pequeno", "turista"], 0),
        mc("Escucha la versión real. ¿Cómo trata a su amigo?", ["de usted, aunque le dice «mae»", "de vos", "de vosotros"], 0, audio=rapido, voz="cr_f", embaralhar=False),
        mc("Como respuesta a «gracias», en Costa Rica y Colombia es muy común:", ["Con mucho gusto.", "De nada, che.", "Vale."], 0),
    ]}]
    url, total = pagina_exercicios("m11/imersao.html", "Módulo 11 · Imersão Cultural", "Costa Rica y Centroamérica: el país de Mariela",
        f'Mariela, la asistente del señor Herrera, presenta Costa Rica, donde el «usted» se usa hasta con la familia, y una región con mucha variedad de tratamiento. <button type="button" class="ouvir" data-ouvir="{audio(lento, "cr_f")}">▶ Escuchar la versión lenta</button><br><small>Voz sintética, solo para reconocer el acento.</small>'
        + tabela(["Expresión", "Significa"], [["¡Pura vida!", "tudo bem, ótimo, obrigado, tchau"], ["mae", "cara, amigo (informal)"], ["tuanis", "legal, bacana (informal)"], ["con mucho gusto", "de nada, com prazer (respuesta a «gracias»)"], ["diay", "interjeição: «ué», «então»"], ["tico, tica", "costarriquenho, costarriquenha"]])
        + '<small>Solo para reconocer; «con mucho gusto» sí vale adoptarlo en contextos formales. Para el contacto ligero de la semana: la película <i>Ceniza negra</i> (con subtítulos en español; la oferta en streaming cambia y algunos títulos no están en Brasil: si no lo encuentras, mira el tráiler oficial y una entrevista con quien lo dirigió, en YouTube) y la música de Rubén Blades, de Panamá. Tarea ligera: escucha una radio o un pódcast costarricense diez minutos y cuenta cuántas veces aparece «usted».</small>',
        secoes, R)
    return {"titulo": "Imersão Cultural · Costa Rica", "itens": [{"tipo": "html", "titulo": f"Costa Rica y Centroamérica ({total})", "url": url, "exercicios": total}]}


def revisao():
    secoes = [
        {"titulo": "La bandeja de salida", "sub": "Los borradores de Camila antes de revisar. Cada uno tiene un problema de registro o de forma.", "itens": [
            corr("A Herrera: «Prezado Sr. Herrera, venho por meio deste…»", ["Estimado señor Herrera: le escribo para…", "Estimado señor Herrera: le escribo para", "Estimado señor Herrera: Le escribo para…"], "Aula 4."),
            corr("A Herrera, al inicio: «¿Usted puede revisar tu propuesta?»", ["¿Puede revisar su propuesta?", "¿Usted puede revisar su propuesta?"], "Aula 1."),
            mc("Al proveedor: «¡Es un absurdo! Exigimos todo YA.» ¿Qué falta?", ["hechos, un pedido concreto y un plazo", "más emoción", "nada"], 0, "Aula 5."),
            mc("A Diego: «Estimado Diego: le informo que firmamos.» El problema:", ["demasiado formal para un amigo", "falta un emoji obligatorio", "está perfecto"], 0, "Aula 8."),
            corr("A Pilar, en el informe: «Pero la contratación está lenta.»", ["No obstante, la contratación avanza más despacio de lo previsto.", "Sin embargo, la contratación avanza más despacio de lo previsto.", "No obstante, la contratación está lenta."], "Aula 7."),
            mc("A un cliente con quien trabaja hace un año: «Atentamente,». Mejor:", ["Un cordial saludo,", "Besos,", "Sin más,"], 0, "Aula 4."),
            corr("A Javier: «Tengo trabajado mucho en el proyecto.»", ["Últimamente estoy trabajando mucho en el proyecto.", "Llevo semanas trabajando mucho en el proyecto."], "Aula 6."),
            corr("Llamada formal: «¿Quién habla?»", ["¿De parte de quién?"], "Aula 10."),
        ]},
        {"titulo": "Quiz del módulo", "sub": "Ocho preguntas, una por tema.", "itens": [
            mc("Saludo para un cliente nuevo:", ["Estimado señor…:", "Prezado señor…,", "Querido señor…:"], 0),
            mc("«Vos tenés», con tú:", ["tú tienes", "tú tenés", "usted tiene"], 0),
            mc("La forma más suave:", ["¿Le importaría enviarlo hoy?", "Envíelo hoy."], 0, embaralhar=False),
            mc("Despedida para una reclamación formal:", ["Atentamente,", "Un abrazo,", "Chao,"], 0),
            fill("«Acabei de chegar» → ___ de llegar.", ["Acabo"]),
            mc("Conector formal de consecuencia:", ["por consiguiente", "asimismo", "no obstante"], 0),
            mc("«¿Mande?» es típico de:", ["México", "Argentina", "España"], 0),
            mc("Para confirmar una reunión por teléfono:", ["Entonces quedamos el… a las…", "Vale, ya veremos.", "Bueno, chau."], 0),
        ]},
    ]
    url, total = pagina_exercicios("m11/revisao-quiz.html", "Módulo 11 · Revisão Inteligente", "La bandeja de salida de Camila",
        "Los mensajes que Camila escribió antes de revisar, con los problemas de registro para que los encuentres.", secoes, R)
    sem = pagina_livre("m11/revisao-semaforo.html", "Módulo 11 · Revisão Inteligente", "El semáforo del Módulo 11", "Verde: lo hago sin pensar. Amarillo: lo hago con esfuerzo. Rojo: todavía no. Cada amarillo o rojo muestra qué aula repasar.",
        semaforo([("Elegir el tratamiento por país", "Aula 1"), ("Entender el vosotros y el voseo", "Aula 2"), ("Pedir con cortesía", "Aula 3"), ("Escribir un correo formal", "Aula 4"), ("Reclamar con hechos y plazo", "Aula 5"), ("Usar perífrasis", "Aula 6"), ("Usar conectores formales", "Aula 7"), ("Cambiar de registro", "Aula 8"), ("Entender cinco acentos", "Aula 9"), ("Hacer llamadas formales", "Aula 10")]), R)
    return {"titulo": "Revisão Inteligente", "itens": [video("Vídeo · La bandeja de salida"), {"tipo": "html", "titulo": f"Bandeja de salida y quiz ({total})", "url": url, "exercicios": total}, {"tipo": "html", "titulo": "Semáforo: qué repasar", "url": sem}]}


def checkpoint():
    url = pagina_livre("m11/checkpoint.html", "Módulo 11 · Checkpoint", "De lo informal a lo formal, y de vuelta", "Reescribe dos mensajes: uno informal en registro formal y uno formal en registro informal, sin perder ninguna información. La entrega abre el Módulo 12.",
        '<div class="grid2"><div class="card"><p class="k">Mensaje 1 · reescribir en registro formal</p><h3>Para la directora de una empresa cliente</h3><p class="es" style="margin:0">«Oye, Laura, ¿qué tal? Al final no vamos a poder mandar lo del video el viernes, se nos complicó la edición. ¿Te parece si te lo mando el martes? Perdón por el lío. Abrazo.»</p></div>'
        + '<div class="card"><p class="k">Mensaje 2 · reescribir en registro informal</p><h3>Para un colega cercano, por WhatsApp</h3><p class="es" style="margin:0">«Estimado Andrés: le informo de que la reunión prevista para mañana a las 9:00 se traslada al jueves a la misma hora, debido a un imprevisto del cliente. Le agradecería que confirmara su asistencia. Un cordial saludo.»</p></div></div>'
        + tabela(["Criterio", "Qué observa el equipo"], [["Información", "Se mantienen todos los datos: quién, qué, cuándo, por qué"], ["Tratamiento", "Usted coherente en la formal; tú en la informal"], ["Apertura y cierre", "Estimada…: y Un cordial saludo en la formal; sin calcos del portugués"], ["Vocabulario", "Enviar, solucionar, debido a en la formal; mandar, se complicó en la informal"], ["Cortesía", "Pedido suavizado y una sola disculpa en la formal"]])
        + '<div class="grid2"><div class="card"><p class="k">Tres versiones</p><p style="margin:0"><b>Guiada:</b> con la tabla de la Aula 4 a la vista. <b>Estándar (recomendada):</b> las dos versiones, sin apoyo. <b>Ampliada:</b> las dos versiones y una tercera del mensaje 1, para el equipo interno.</p></div>'
        + '<div class="card"><p class="k">Antes de enviar</p>' + checklist(["Mantuve toda la información", "Usé un tratamiento coherente de principio a fin", "Usé al menos un recurso de cortesía en la formal", "Evité calcos del portugués", "Revisé con las cuatro pasadas"]) + "</div></div>"
        + '<p class="nota">El monitor comenta en hasta 2 días hábiles. Recordatorio: la Misión destacada está en la Aula 5 (el correo formal de reclamación).</p>', R)
    return {"titulo": "Checkpoint · De lo informal a lo formal", "itens": [
        {"tipo": "html", "titulo": "Checkpoint: de lo informal a lo formal", "url": url},
        dict(missao("Entregar o Checkpoint do Módulo 11", "Escribe aquí las dos versiones: el mensaje a Laura en registro formal y el mensaje a Andrés en registro informal, sin perder ninguna información.", ("Versión ampliada", "Si quieres, añade una tercera versión del mensaje a Laura, para el equipo interno."), "texto"), conclui_modulo=True),
    ]}


def gerar():
    fases = [{"titulo": "Boas-vindas", "itens": [video("Vídeo 0 · «¿Cómo le escribo?»")]}]
    for a in AULAS:
        fases.append(montar_aula(11, a, R))
        if a["n"] == 8:
            fases.append(aprender())
        if a["n"] == 10:
            fases.append(pronuncia())
    fases += [imersao(), revisao(), checkpoint()]
    return {
        "titulo": "Módulo 11 · Registro e situações formais",
        "descricao": "A segunda chance com o senhor Herrera, uma reclamação ao fornecedor, a apresentação para Madri e a primeira reunião regional. Tú, usted e vos, vosotros e voseo, cortesia, e-mail formal, reclamação, perífrases, conectores formais, mudança de registro, cinco sotaques e ligações formais.",
        "capa": "/capas-prontas/apresentar.jpg",
        "fases": fases,
    }
