"""Espanhol Chave · Módulo 9 · aulas 1 a 3 (roteiro de dezembro de 2026). Abre o Aprofundamento: tudo em espanhol."""
from base import corr, fill, match, mc
from gerar import tabela

AULAS_A = [
    # ---------------------------------------------------------------- AULA 1
    {
        "n": 1,
        "titulo": "Cuando llegues: o subjuntivo no futuro",
        "lead": "Cuando, en cuanto, hasta que y antes de que: subjuntivo si la acción todavía no ocurrió, indicativo si es un hábito o algo del pasado.",
        "historia": [
            mc("Cuando ___ una respuesta, me escribes.", ["tengas", "tienes", "tendrás"], 0, "Acción futura: subjuntivo."),
            fill("En cuanto me ___ (decir) que sí, te mando el contrato.", ["digas"]),
            mc("Cuando ___ la oficina, en marzo.", ["abramos", "abriremos", "abrimos"], 0),
            fill("Necesito hablar con mi directora antes de que se ___ (enterar).", ["entere"]),
            mc("Siempre hago lo mismo: cuando alguien ___ de trabajo, le pido que hable con su jefe.", ["cambia", "cambie"], 0, "Es un hábito: indicativo.", embaralhar=False),
            mc("En portugués: «quando você chegar». En español:", ["cuando llegues", "cuando llegar", "cuando llegarás"], 0, "El futuro de subjuntivo no existe en el español actual."),
            mc("Escucha a Javier. ¿Cuándo empezaría Camila?", ["cuando abran la oficina, en marzo", "la semana que viene", "en cuanto firme el contrato"], 0,
               "«Cuando abramos la oficina, en marzo.»", audio="Cuando abramos la oficina, en marzo. Hasta que la oficina esté lista, puedes seguir en la agencia.", voz="es2"),
        ],
        "trabalho": [
            mc("«Quando o cliente aprovar, começamos»:", ["Cuando el cliente apruebe, empezamos.", "Cuando el cliente aprobará, empezamos.", "Cuando el cliente aprobar, empezamos."], 0),
            fill("«Assim que eu tiver os números, te envio» → En cuanto ___ los números, te los envío.", ["tenga"]),
            fill("«Não vamos publicar até que o jurídico revise» → No vamos a publicar hasta que el área legal lo ___.", ["revise"]),
            mc("«Siempre desayuno cuando ___ a la oficina.»", ["llego", "llegue"], 0, "Hábito: indicativo.", embaralhar=False),
            match("Une cada frase con su forma:", [["Cuando termine el informe…", "futuro"], ["Cuando terminé el informe…", "pasado"], ["Cuando termino el informe…", "hábito"], ["¿Cuándo terminas el informe?", "pregunta directa"]]),
        ],
        "missao": ("Mis planes", "Escribe ocho frases sobre tus planes para el próximo año con cuando, en cuanto, hasta que y antes de que («Cuando tenga vacaciones, voy a…»). Incluye dos frases de hábito, con indicativo, para comparar."),
        "prof": ("Los próximos pasos", "Escribe el plan de los próximos pasos de un proyecto para un cliente: «En cuanto recibamos su aprobación, empezaremos… Cuando el equipo termine las pruebas, le enviaremos…»."),
        "entrega": "texto",
        "ficha": tabela(["Futuro · subjuntivo", "Hábito o pasado · indicativo"], [
            ["Cuando llegues, llámame.", "Cuando llego, siempre te llamo."],
            ["En cuanto termine, te aviso.", "En cuanto terminé, te avisé."],
            ["Hasta que esté lista, no abrimos.", "Esperé hasta que estuvo lista."],
            ["Después de que firmes, empezamos.", "Después de que firmó, empezamos."],
        ]) + '<p class="nota">«Antes de que» siempre lleva subjuntivo. Con el mismo sujeto, infinitivo: «antes de salir», «después de firmar». «¿Cuándo?», con acento, es la pregunta directa. <b>Lista roja:</b> «cuando llegar» y «cuando llegarás» → «cuando llegues».</p>',
        "banco": ["cuando + subjuntivo", "en cuanto", "hasta que", "antes de que", "después de que", "mientras", "sin rodeos", "no hay prisa", "enterarse", "avisar", "el área legal"],
        "erros": [("cuando llegarás", "cuando llegues"), ("cuando tendré", "cuando tenga"), ("antes de que sale", "antes de que salga")],
    },
    # ---------------------------------------------------------------- AULA 2
    {
        "n": 2,
        "titulo": "Para que: finalidade",
        "lead": "Para + infinitivo si es la misma persona; para que + subjuntivo si es otra. Y las formas formales de finalidad.",
        "historia": [
            mc("Te mando los perfiles para que los ___.", ["revises", "revisar", "revisas"], 0, "Otra persona: para que + subjuntivo."),
            mc("¿___ es el ejercicio práctico? (finalidad)", ["Para qué", "Por qué", "Para que"], 0),
            fill("Para ___ (ver) cómo piensan.", ["ver"]),
            fill("Les damos tres días para que no ___ (trabajar) bajo presión.", ["trabajen"]),
            fill("Las grabamos para que Javier ___ (poder) verlas desde Madrid.", ["pueda"]),
            mc("En portugués: «para você revisar». En español:", ["para que revises", "para tú revisar", "para revisar tú"], 0),
            mc("Escucha a Renata. ¿Por qué todos tienen las mismas preguntas?", ["para ser justos", "para ganar tiempo", "para que Javier las vea"], 0,
               "«Con el objetivo de ser justos…»", audio="Las grabamos, con permiso, para que Javier pueda verlas desde Madrid. Con el objetivo de ser justos, todos tienen las mismas preguntas.", voz="mx_f2"),
        ],
        "trabalho": [
            mc("«Envio o contrato para você assinar»:", ["Te envío el contrato para que lo firmes.", "Te envío el contrato para tú firmarlo.", "Te envío el contrato para que lo firmas."], 0),
            mc("«Liguei para confirmar a reunião»:", ["Llamé para confirmar la reunión.", "Llamé para que confirme la reunión.", "Llamé por confirmar la reunión."], 0, "Misma persona: para + infinitivo."),
            fill("«Com o objetivo de reduzir custos…» → Con el ___ de reducir costos, cambiamos de proveedor.", ["objetivo"]),
            fill("En un correo formal: «Le escribo a fin de que nuestro equipo ___ (poder) avanzar.»", ["pueda"]),
            mc("Hablo despacio ___ el cliente me entienda.", ["para que", "para"], 0, embaralhar=False),
        ],
        "missao": ("¿Para qué lo hago?", "Explica en un audio de un minuto para qué haces cinco cosas de tu rutina de estudio o de trabajo, y para qué les pides algo a otras personas. Usa «para» tres veces y «para que» tres veces."),
        "prof": ("El correo al proveedor", "Escribe un correo pidiendo un documento a un proveedor, con la finalidad clara: «Le escribo para solicitar…, a fin de que nuestro equipo pueda…, con el objetivo de…»."),
        "entrega": "audio_texto",
        "ficha": tabela(["Misma persona", "Otra persona"], [
            ["Lo hago para ganar tiempo.", "Lo hago para que ganes tiempo."],
            ["Te llamo para explicarte el plan.", "Te llamo para que me expliques el plan."],
            ["Estudio para hablar mejor.", "Te corrijo para que hables mejor."],
        ]) + tabela(["Registro formal", "Ejemplo"], [["con el objetivo de + inf.", "Con el objetivo de reducir costos…"], ["con el fin de + inf.", "Con el fin de agilizar el proceso, les pedimos que…"], ["a fin de que + subj.", "…a fin de que el equipo pueda avanzar."]])
        + '<p class="nota">«¿Para qué?» pregunta la finalidad; «¿por qué?», la causa. «Costos» en América; «costes» en España. <b>Lista roja:</b> «para tú revisar» → «para que revises».</p>',
        "banco": ["para + infinitivo", "para que + subjuntivo", "con el objetivo de", "a fin de que", "con el fin de", "¿para qué?", "el proceso de selección", "el ejercicio práctico", "bajo presión", "agilizar"],
        "erros": [("para tú revisar", "para que revises"), ("para que revisas", "para que revises")],
    },
    # ---------------------------------------------------------------- AULA 3
    {
        "n": 3,
        "titulo": "Busco a alguien que: orações relativas",
        "lead": "Indicativo si la persona o la cosa existe y la conoces; subjuntivo si la buscas o dices que no existe.",
        "historia": [
            mc("Buscamos a una persona que ___ experiencia en marcas internacionales.", ["tenga", "tiene", "tendrá"], 0, "No sabemos quién es: subjuntivo."),
            mc("Tengo un candidato que ___ con ella en un proyecto.", ["trabajó", "trabaje"], 0, "Existe y lo conoce: indicativo.", embaralhar=False),
            fill("¿No conoces a alguien que ya ___ (trabajar) con Camila?", ["trabaje"]),
            fill("No existe nadie que ___ (saber) hacer de todo.", ["sepa"]),
            fill("Haz lo que ___ (querer). (cualquier cosa)", ["quieras"]),
            mc("«Quem tiver dúvidas, pergunte»:", ["Quien tenga dudas, que pregunte.", "Quien tiver dudas, que pregunte.", "Quien tendrá dudas, pregunte."], 0),
            mc("Escucha a Valeria. ¿Qué le pide a Renata que quite del anuncio?", ["«que sepa hacer de todo»", "«que hable inglés»", "«marcas internacionales»"], 0,
               "«No existe nadie que sepa hacer de todo.»", audio="Y quita «que sepa hacer de todo». No existe nadie que sepa hacer de todo.", voz="cl"),
        ],
        "trabalho": [
            fill("«Procuramos um fornecedor que aceite pagamento em 60 dias» → Buscamos un proveedor que ___ pago a 60 días.", ["acepte"]),
            mc("«Temos um cliente que compra todo mês»:", ["Tenemos un cliente que compra todos los meses.", "Tenemos un cliente que compre todos los meses."], 0, embaralhar=False),
            fill("«Não há ninguém na equipe que fale alemão» → No hay nadie en el equipo que ___ alemán.", ["hable"]),
            mc("¿Hay alguien aquí que ___ francés?", ["sepa", "sabe"], 0, embaralhar=False),
            mc("Los que ___ participar, avisen.", ["quieran", "quieren", "querrán"], 0),
        ],
        "missao": ("Lo ideal y lo real", "Describe tu casa ideal, tu trabajo ideal y tu compañero de viaje ideal, con tres frases cada uno: «Quiero una casa que…». Después, describe tu casa, tu trabajo y un amigo reales, con indicativo."),
        "prof": ("El anuncio de la vacante", "Escribe el anuncio de una vacante de tu área, en español, con cinco requisitos: «Buscamos a una persona que…, que tenga…, que sepa…». Revisa que no haya ningún requisito imposible."),
        "entrega": "texto",
        "ficha": tabela(["Conocido, existe · indicativo", "Desconocido o inexistente · subjuntivo"], [
            ["Tengo un colega que habla ruso.", "Busco a alguien que hable ruso."],
            ["Vivo en una casa que tiene jardín.", "Quiero una casa que tenga jardín."],
            ["Hay alguien que sabe la respuesta.", "No hay nadie que sepa la respuesta."],
            ["Haz lo que dice el manual.", "Haz lo que quieras."],
        ]) + '<p class="nota">«Lo que» + subjuntivo: «lo que tú digas», «come lo que te guste». Con una persona concreta va la «a» personal: «buscamos a una persona que…» (Aula 9). <b>Lista roja:</b> «quien tiver» o «quien tendrá» → «quien tenga».</p>',
        "banco": ["busco a alguien que + subjuntivo", "no hay nadie que", "¿hay alguien que…?", "lo que quieras", "quien tenga", "la vacante", "el requisito", "el candidato", "marcas internacionales", "justificar"],
        "erros": [("quien tendrá experiencia", "quien tenga experiencia"), ("busco a alguien que habla ruso", "busco a alguien que hable ruso")],
    },
]
