"""Capítulo III · Posicionar · semanas 32 a 36."""
from base import corr, fill, match, mc, multi, order
from cap2_b import cartao
from construir import audio



def vf(p, verdadeiro, e=""):
    """Verdadero o falso, com as opções em espanhol (Capítulo III)."""
    return {"t": "mc", "p": p, "o": ["Verdadero", "Falso"], "c": 0 if verdadeiro else 1, "e": e, "embaralhar": False, "tag": "verdadero o falso"}

S32 = {
    "n": 32, "es": "Negociar plazos y alcance", "pt": "Negociar prazos e escopo",
    "obj": "Proponer, contraproponer e intercambiar concesiones sobre plazo y alcance, y cerrar con un resumen del acuerdo.",
    "contexto": "Francisca, de Logística Andes (Santiago), necesita adelantar la entrega del sistema en sus tres bodegas. Ana negocia.",
    "cena": [
        ("Francisca", "Ana, necesitamos que el sistema esté funcionando en las tres bodegas el 1 de mayo, no el 15."),
        ("Ana", "Entiendo. Eso es difícil para nosotros, pero podemos buscar una solución. ¿Qué margen tenemos en el alcance?"),
        ("Francisca", "¿A qué te refieres?"),
        ("Ana", "¿Qué les parece si el 1 de mayo entregamos las dos bodegas de Santiago y la de Valparaíso el 15? Podríamos considerar una entrega parcial."),
        ("Francisca", "Mmm… La de Valparaíso es la más importante."),
        ("Ana", "Entonces, si ustedes pueden enviarnos los datos de Valparaíso esta semana, nosotros podemos empezar por esa bodega y entregarla el 1 de mayo. Las de Santiago irían el 15."),
        ("Francisca", "Trato hecho."),
        ("Ana", "Perfecto. Entonces quedamos en que ustedes mandan los datos el viernes y nosotros entregamos Valparaíso el 1 de mayo y Santiago el 15. Te lo confirmo por escrito."),
    ],
    "traducao": [
        "Ana, precisamos que o sistema esteja funcionando nos três armazéns no dia 1º de maio, não no dia 15.",
        "Entendo. Isso é difícil para nós, mas podemos buscar uma solução. Que margem temos no escopo?",
        "Como assim?",
        "O que acham se no dia 1º de maio entregarmos os dois armazéns de Santiago e o de Valparaíso no dia 15? Poderíamos considerar uma entrega parcial.",
        "Hum… O de Valparaíso é o mais importante.",
        "Então, se vocês puderem nos enviar os dados de Valparaíso esta semana, nós podemos começar por esse armazém e entregá-lo no dia 1º de maio. Os de Santiago iriam no dia 15.",
        "Fechado.",
        "Perfeito. Então combinamos que vocês mandam os dados na sexta e nós entregamos Valparaíso no dia 1º de maio e Santiago no dia 15. Confirmo por escrito.",
    ],
    "repare": [
        "Ana no dice ni «sí» ni «no». Dice <b>«sí, si…»</b>: cada concesión suya viene con una <b>contrapartida</b> (los datos a tiempo).",
        "Antes de proponer, <b>explora</b>: «¿qué margen tenemos en el alcance?». Quien pregunta primero descubre qué es negociable.",
        "El cierre es un <b>resumen del acuerdo</b> con responsables y fechas, y la promesa de ponerlo por escrito. Así nadie recuerda una versión distinta.",
    ],
    "expr": [
        ("Si ustedes pueden…, nosotros podemos…", "La frase de oro: cada concesión tiene una condición. Si + presente."),
        ("¿Qué margen tenemos en el plazo?", "Explora qué es negociable antes de proponer."),
        ("Eso es difícil para nosotros, pero…", "Un «no» que abre la puerta."),
        ("¿Qué les parece si…?", "Propuesta en forma de pregunta: invita a construir juntos."),
        ("Podríamos considerar una entrega parcial.", "El condicional suaviza la propuesta."),
        ("Entonces quedamos en que…", "El resumen del acuerdo: quién hace qué y cuándo."),
    ],
    "erros": [
        ("Si ustedes podrían", "Si ustedes pueden", "Depois de «si» condicional real, nunca o condicional."),
        ("El prazo", "El plazo", "«Prazo» é «plazo»."),
        ("Fechar el acuerdo", "Cerrar el acuerdo", "«Fechar» não existe em espanhol: «cerrar»."),
    ],
    "encontro": "Piensa en un plazo o un alcance que vas a negociar pronto. Escribe tu límite (lo que no puedes ceder) y dos contrapartidas que podrías pedir.",
    "chave": "Módulo 10 · Hipótesis y relatos.",
    "extra": "Nueve reinas: observa cómo los personajes negocian y persuaden. Solo para escuchar el ritmo rioplatense.",
    "ex": [
        {"titulo": "En la escena", "sub": "Escucha cómo se construye el acuerdo.", "itens": [
            mc("Escucha. ¿Qué hace Ana antes de proponer algo?", [
                "Pregunta qué margen hay en el alcance",
                "Acepta el 1 de mayo",
                "Explica por qué el plazo es imposible"], 0,
               audio="Entiendo. Eso es difícil para nosotros, pero podemos buscar una solución. ¿Qué margen tenemos en el alcance?"),
            mc("Escucha. ¿Cuál es la contrapartida que Ana pide?", [
                "Que envíen los datos de Valparaíso esta semana",
                "Un pago adicional por la urgencia",
                "Que acepten entregar todo el 15"], 0,
               audio="Entonces, si ustedes pueden enviarnos los datos de Valparaíso esta semana, nosotros podemos empezar por esa bodega y entregarla el 1 de mayo."),
            mc("¿Qué quedó acordado?", [
                "Valparaíso el 1 de mayo y Santiago el 15, con los datos el viernes",
                "Las tres bodegas el 1 de mayo",
                "Santiago el 1 de mayo y Valparaíso el 15"], 0,
               "El resumen final lo dice todo.",
               audio="Perfecto. Entonces quedamos en que ustedes mandan los datos el viernes y nosotros entregamos Valparaíso el 1 de mayo y Santiago el 15."),
        ]},
        {"titulo": "Conceder con contrapartida", "sub": "Las condiciones de la negociación.", "itens": [
            fill("Completa: «Si ustedes ___ (aprobar) el presupuesto hoy, nosotros empezamos el lunes.»", ["aprueban"], "Si + presente."),
            mc("El cliente pide adelantar una semana. ¿Qué respuesta protege tu posición?", [
                "Podemos adelantarla si reducimos el alcance de la primera entrega.",
                "Sí, claro, no hay problema.",
                "No, imposible."], 0, "Sí, si…: concesión con condición."),
            order("Ordena la propuesta:", "¿Qué les parece si entregamos una primera versión el viernes?", "Propuesta en forma de pregunta."),
            match("Relaciona cada momento de la negociación con su frase:", [
                ["Explorar", "¿Qué margen tenemos en el plazo?"],
                ["Proponer", "¿Qué les parece si…?"],
                ["Condicionar", "Si ustedes pueden…, nosotros podemos…"],
                ["Cerrar", "Entonces quedamos en que…"]]),
            multi("¿Qué frases ceden algo pidiendo algo a cambio?", [
                "Si nos confirman hoy, podemos reservar al equipo para mayo.",
                "Bueno, lo hacemos como ustedes quieran.",
                "Podemos incluir la tercera bodega si ampliamos el plazo dos semanas.",
                "No hay problema con nada."], [0, 2]),
        ]},
        {"titulo": "Los errores del brasileño", "sub": "Escribe la frase como la diría un nativo.", "itens": [
            corr("Si ustedes podrían enviar los datos, empezamos mañana.", ["Si ustedes pueden enviar los datos, empezamos mañana.", "Si ustedes pueden enviarnos los datos, empezamos mañana."], "Si + presente."),
            corr("Necesitamos un prazo mayor.", ["Necesitamos un plazo mayor.", "Necesitamos más plazo."], "«Plazo»."),
            corr("Vamos a fechar el acuerdo hoy.", ["Vamos a cerrar el acuerdo hoy."], "«Cerrar»."),
        ]},
    ],
    "missao": ("Negociar con Francisca",
               "Negocia un plazo con Francisca. Ella necesita la entrega antes de lo previsto; tú no puedes entregar todo. Explora, propone, condiciona y cierra con el resumen del acuerdo.",
               "audio",
               {"situacoes": [{"titulo": "Francisca quiere todo antes", "falas": [
                   {"texto": "Ana me dijo que tú llevas el proyecto ahora. Necesitamos la entrega completa dos semanas antes. ¿Es posible?", "audio": audio("Ana me dijo que tú llevas el proyecto ahora. Necesitamos la entrega completa dos semanas antes. ¿Es posible?", "cl"), "dica": "No digas ni sí ni no: acoge y explora el margen («¿Qué margen tenemos en…?»)."},
                   {"texto": "Lo más urgente para nosotros es el módulo de facturación. Lo demás puede esperar un poco.", "audio": audio("Lo más urgente para nosotros es el módulo de facturación. Lo demás puede esperar un poco.", "cl"), "dica": "Propón una entrega parcial: «¿Qué les parece si…?»."},
                   {"texto": "Bueno, pero para eso ustedes van a necesitar algo de nosotros, ¿no?", "audio": audio("Bueno, pero para eso ustedes van a necesitar algo de nosotros, ¿no?", "cl"), "dica": "Pide tu contrapartida: «Si ustedes pueden…, nosotros podemos…»."},
                   {"texto": "Perfecto. Trato hecho.", "audio": audio("Perfecto. Trato hecho.", "cl"), "dica": "Cierra con el resumen: «Entonces quedamos en que…» y promete confirmarlo por escrito."},
               ]}]}),
}

S33 = {
    "n": 33, "es": "Negociar precio y condiciones", "pt": "Negociar preço e condições",
    "obj": "Defender el valor, conceder solo con contrapartida y cerrar las condiciones por escrito.",
    "contexto": "Martín, del Banco Rioplata (Buenos Aires), pide un descuento. Ana defiende el precio y cierra.",
    "cena": [
        ("Martín", "Ana, la propuesta está muy bien, pero el precio no nos cierra. Necesitamos un quince por ciento menos."),
        ("Ana", "Entiendo. Antes de hablar de descuento, ¿con qué presupuesto cuentan para este año?"),
        ("Martín", "Más o menos cuarenta mil dólares."),
        ("Ana", "Nuestro precio refleja el soporte en español las veinticuatro horas y la implementación incluida, que la competencia cobra aparte. Un quince por ciento queda fuera de lo que podemos ofrecer. Pero podríamos hacer un descuento del ocho por ciento si firman un contrato de dos años."),
        ("Martín", "¿Y si pagamos todo por adelantado?"),
        ("Ana", "Con pago por adelantado y contrato de dos años, llegamos al diez por ciento. Esta es nuestra mejor propuesta."),
        ("Martín", "Dale. Diez por ciento, dos años, pago adelantado."),
        ("Ana", "Excelente. ¿Lo dejamos por escrito? Te mando la propuesta actualizada hoy."),
    ],
    "traducao": [
        "Ana, a proposta está muito boa, mas o preço não fecha para nós. Precisamos de 15% a menos.",
        "Entendo. Antes de falar de desconto, com que orçamento vocês contam para este ano?",
        "Mais ou menos quarenta mil dólares.",
        "O nosso preço reflete o suporte em espanhol 24 horas e a implementação incluída, que a concorrência cobra à parte. Quinze por cento fica fora do que podemos oferecer. Mas poderíamos dar 8% de desconto se vocês assinarem um contrato de dois anos.",
        "E se pagarmos tudo adiantado?",
        "Com pagamento adiantado e contrato de dois anos, chegamos a 10%. Esta é a nossa melhor proposta.",
        "Fechado. Dez por cento, dois anos, pagamento adiantado.",
        "Excelente. Deixamos por escrito? Mando a proposta atualizada hoje.",
    ],
    "repare": [
        "Ana no baja el precio enseguida: primero <b>pregunta por el presupuesto</b>. Información antes de concesión.",
        "Defiende el valor con <b>hechos</b> (qué incluye el precio y qué cobra aparte la competencia), no con adjetivos.",
        "Cada descuento llega con una <b>condición</b> (dos años, pago adelantado) y un límite anunciado: <b>«esta es nuestra mejor propuesta»</b>. Después, todo por escrito.",
    ],
    "expr": [
        ("Nuestro precio refleja…", "El valor detrás del número."),
        ("Podríamos hacer un descuento si…", "Concesión siempre condicionada."),
        ("¿Con qué presupuesto cuentan?", "Información antes de negociar."),
        ("Eso queda fuera de lo que podemos ofrecer.", "Un límite claro, sin agresividad."),
        ("Esta es nuestra mejor propuesta.", "Señala el final de la negociación."),
        ("¿Lo dejamos por escrito?", "Cierra y protege el acuerdo."),
    ],
    "erros": [
        ("Un desconto", "Un descuento", "«Desconto» → «descuento»."),
        ("El orçamento", "El presupuesto", "«Orçamento» → «presupuesto»."),
        ("¿Cuál es el valor?", "¿Cuál es el precio? / ¿Cuál es el monto?", "«Valor» em espanhol é mais abstrato: o número é «precio» ou «monto»."),
    ],
    "encontro": "Prepara la defensa del precio de algo que tu empresa vende (o de tu propio trabajo): qué incluye, qué lo diferencia y dos concesiones posibles, cada una con su condición.",
    "chave": "Módulo 10 · Hipótesis y relatos.",
    "extra": "El buen patrón: una escena de negociación dentro de la empresa. Observa quién cede y a cambio de qué.",
    "ex": [
        {"titulo": "En la escena", "sub": "Cada concesión, una condición.", "itens": [
            mc("Escucha. ¿Qué hace Ana cuando Martín pide un 15 %?", [
                "Pregunta con qué presupuesto cuentan",
                "Acepta el 15 % para no perder el negocio",
                "Dice que el precio no se negocia"], 0,
               audio="Entiendo. Antes de hablar de descuento, ¿con qué presupuesto cuentan para este año?"),
            mc("Escucha. ¿Cómo justifica Ana su precio?", [
                "Con el soporte 24 horas en español y la implementación incluida",
                "Con la calidad de su equipo",
                "Con el precio de la competencia"], 0,
               audio="Nuestro precio refleja el soporte en español las veinticuatro horas y la implementación incluida, que la competencia cobra aparte."),
            match("Relaciona cada descuento con su condición:", [
                ["8 %", "Contrato de dos años"],
                ["10 %", "Contrato de dos años y pago por adelantado"],
                ["15 %", "Fuera de lo que pueden ofrecer"]]),
        ]},
        {"titulo": "Defender el valor", "sub": "Límites, concesiones y cierre.", "itens": [
            mc("El cliente dice: «Su competidor cobra un 20 % menos». ¿Qué respuesta defiende mejor el valor?", [
                "Entiendo. ¿Su propuesta incluye la implementación y el soporte en español? En la nuestra, sí.",
                "Bueno, podemos bajar un 20 % también.",
                "Ese competidor es muy malo."], 0, "Hechos, no adjetivos."),
            fill("Completa: «Un 15 % queda ___ de lo que podemos ofrecer.»", ["fuera"], "Un límite claro."),
            fill("Completa: «Podríamos hacer un descuento ___ firman por dos años.»", ["si"], "Concesión condicionada."),
            order("Ordena la frase:", "Esta es nuestra mejor propuesta y la dejamos por escrito hoy.", "Límite + cierre."),
            multi("¿Qué frases ayudan a cerrar la negociación?", [
                "¿Lo dejamos por escrito?",
                "Bueno, vamos viendo.",
                "Entonces quedamos en un 10 %, dos años y pago adelantado.",
                "Después hablamos."], [0, 2]),
        ]},
        {"titulo": "Los errores del brasileño", "sub": "Escribe la frase como la diría un nativo.", "itens": [
            corr("Podemos dar un desconto del 5 %.", ["Podemos hacer un descuento del 5 %.", "Podemos dar un descuento del 5 %.", "Podemos ofrecer un descuento del 5 %."], "«Descuento»."),
            corr("¿Cuál es el orçamento para este año?", ["¿Cuál es el presupuesto para este año?", "¿Con qué presupuesto cuentan para este año?"], "«Presupuesto»."),
            corr("¿Cuál es el valor del proyecto?", ["¿Cuál es el precio del proyecto?", "¿Cuál es el monto del proyecto?", "¿Cuánto cuesta el proyecto?"], "«Precio», «monto»."),
        ]},
    ],
    "missao": ("Martín pide descuento",
               "Martín quiere un descuento grande. Defiende el valor de lo que vendes (tu empresa o tu trabajo), concede solo con contrapartida y cierra por escrito.",
               "audio",
               {"situacoes": [{"titulo": "La negociación con Martín", "falas": [
                   {"texto": "Mirá, la propuesta me gusta, pero el precio no nos cierra. Necesitamos un veinte por ciento menos.", "audio": audio("Mirá, la propuesta me gusta, pero el precio no nos cierra. Necesitamos un veinte por ciento menos.", "ar_m"), "dica": "No cedas enseguida: pregunta por el presupuesto o por lo que más valoran."},
                   {"texto": "Otro proveedor nos ofrece casi lo mismo por bastante menos.", "audio": audio("Otro proveedor nos ofrece casi lo mismo por bastante menos.", "ar_m"), "dica": "Defiende el valor con hechos: «Nuestro precio refleja…»."},
                   {"texto": "Bueno, ¿y qué podés hacer por nosotros?", "audio": audio("Bueno, ¿y qué podés hacer por nosotros?", "ar_m"), "dica": "Concede con condición: «Podríamos… si…». Anuncia tu límite."},
                   {"texto": "Dale, me parece razonable.", "audio": audio("Dale, me parece razonable.", "ar_m"), "dica": "Resume las condiciones y propón dejarlo por escrito."},
               ]}]}),
}

S34 = {
    "n": 34, "es": "Dar feedback", "pt": "Dar feedback",
    "obj": "Dar un feedback claro y respetuoso a alguien del equipo: hecho, impacto, pedido y pregunta.",
    "contexto": "Diego, analista del equipo de Lima, entregó un informe con errores. Primero escuchas la versión que no funciona; después, la que sí.",
    "cena": [
        ("Ana · versión 1", "Diego, el informe estaba lleno de errores. Así no puede ser."),
        ("Ana · versión 2", "Diego, ¿tienes un momento? Quería comentarte algo sobre el informe del martes."),
        ("Diego", "Sí, claro."),
        ("Ana · versión 2", "Noté que en el informe había tres números de ventas que no coincidían con el sistema. El impacto fue que el cliente nos pidió explicaciones y tuvimos que corregirlo delante de él. Te sugiero que, la próxima vez, compares los números con el sistema antes de enviarlo. No dejes de pedirme ayuda si tienes dudas. ¿Cómo lo ves tú?"),
        ("Diego", "Tienes razón. Estaba con prisa y no lo revisé. La próxima vez lo comparo antes."),
    ],
    "traducao": [
        "Diego, o relatório estava cheio de erros. Assim não dá.",
        "Diego, você tem um minuto? Queria comentar uma coisa sobre o relatório de terça.",
        "Sim, claro.",
        "Notei que no relatório havia três números de vendas que não batiam com o sistema. O impacto foi que o cliente nos pediu explicações e tivemos que corrigir na frente dele. Sugiro que, da próxima vez, você compare os números com o sistema antes de enviar. Não deixe de me pedir ajuda se tiver dúvidas. Como você vê isso?",
        "Você tem razão. Eu estava com pressa e não revisei. Da próxima vez comparo antes.",
    ],
    "repare": [
        "La versión 1 es directa, pero no dice <b>qué</b> errores, ni <b>qué impacto</b> tuvieron, ni <b>qué esperar</b>. Diego se defendería en lugar de mejorar.",
        "La versión 2 tiene cuatro partes: <b>hecho</b> observable, <b>impacto</b>, <b>pedido</b> y una <b>pregunta</b> que abre la conversación. Diego no se defiende porque no fue juzgado: fue informado.",
        "El subjuntivo y el imperativo negativo hacen el trabajo fino: <b>te sugiero que compares</b>, <b>no dejes de pedirme ayuda</b>. Y el imperfecto <b>quería comentarte</b> suaviza la entrada.",
    ],
    "expr": [
        ("¿Tienes un momento? Quería comentarte algo.", "Prepara a la persona. «Quería» suaviza."),
        ("Noté que en el último informe…", "Un hecho que se puede ver, no una opinión sobre la persona."),
        ("El impacto fue que…", "La consecuencia: explica por qué importa."),
        ("Te sugiero que la próxima vez…", "El pedido. «Sugerir que» + subjuntivo."),
        ("No dejes de revisar los números.", "Imperativo negativo: «no dejes de» = no te olvides de."),
        ("¿Cómo lo ves tú?", "Abre la conversación: la otra persona participa de la solución."),
    ],
    "erros": [
        ("Te sugiero que haces", "Te sugiero que hagas", "«Sugerir que» + subjuntivo."),
        ("No hace eso", "No hagas eso", "Imperativo negativo com tú: «no hagas»."),
        ("Começar pelo problema sem contexto", "Começar pelo fato observado", "Fato antes de julgamento."),
    ],
    "encontro": "Piensa en un feedback real que necesitas dar. Escríbelo en cuatro frases: hecho, impacto, pedido y pregunta.",
    "chave": "Módulo 8 · Opinar y aconsejar.",
    "extra": "Un artículo de carrera sobre feedback en una fuente hispana. Anota una frase que te gustaría usar.",
    "ex": [
        {"titulo": "En la escena", "sub": "Dos versiones, dos resultados.", "itens": [
            mc("Escucha la versión 1. ¿Qué le falta?", [
                "Hechos concretos, el impacto y lo que se espera",
                "Ser más directa",
                "Un tono más formal"], 0,
               audio="Diego, el informe estaba lleno de errores. Así no puede ser."),
            mc("Escucha la versión 2. ¿Cuál es el hecho observable?", [
                "Tres números de ventas no coincidían con el sistema",
                "Diego trabaja con prisa",
                "El informe era demasiado largo"], 0,
               audio="Noté que en el informe había tres números de ventas que no coincidían con el sistema."),
            vf("En la versión 2, Ana termina con una pregunta para Diego.", True, "«¿Cómo lo ves tú?»"),
        ]},
        {"titulo": "Hecho, impacto, pedido", "sub": "La gramática del feedback.", "itens": [
            match("Relaciona cada parte del feedback con un ejemplo:", [
                ["Hecho", "Noté que llegaste veinte minutos tarde a las dos últimas reuniones."],
                ["Impacto", "El cliente tuvo que esperar y empezamos sin la información de tu área."],
                ["Pedido", "Te sugiero que me avises con tiempo si no puedes llegar."],
                ["Pregunta", "¿Hay algo que te esté complicando los horarios?"]]),
            fill("Completa: «Te sugiero que ___ (revisar) el informe con Paulo antes de enviarlo.»", ["revises"], "Sugerir que + subjuntivo."),
            fill("Completa con imperativo negativo: «No ___ (dejar) de avisarme si necesitas ayuda.»", ["dejes"], "No + subjuntivo: no dejes."),
            mc("¿Cuál de estas frases describe un hecho y no un juicio?", [
                "Noté que la presentación tenía quince diapositivas de texto.",
                "Eres muy desorganizado con las presentaciones.",
                "Siempre haces todo a última hora."], 0, "Hecho observable, sin «siempre» ni adjetivos sobre la persona."),
            order("Ordena la frase:", "¿Tienes un momento? Quería comentarte algo sobre la reunión de ayer.", "La entrada que prepara."),
        ]},
        {"titulo": "Los errores del brasileño", "sub": "Escribe la frase como la diría un nativo.", "itens": [
            corr("Te sugiero que haces una revisión antes.", ["Te sugiero que hagas una revisión antes."], "Subjuntivo: hagas."),
            corr("No hace eso delante del cliente.", ["No hagas eso delante del cliente."], "Imperativo negativo: no hagas."),
            mc("¿Qué apertura de feedback evita poner a la persona a la defensiva?", [
                "¿Tienes un momento? Quería comentarte algo sobre el informe del martes.",
                "Tenemos que hablar. Hiciste todo mal.",
                "Otra vez el informe con errores."], 0),
        ]},
    ],
    "missao": ("El guion de un feedback real",
               "Escribe el guion de un feedback real que necesitas dar (a alguien de tu equipo, a un proveedor, a un colega): hecho, impacto, pedido y pregunta. Si puedes, dalo esta semana y cuenta cómo reaccionó la persona.",
               "texto"),
}

S35 = {
    "n": 35, "es": "Recibir feedback", "pt": "Receber feedback",
    "obj": "Escuchar, pedir un ejemplo y responder sin justificarse demasiado; después, contar a otra persona lo que te dijeron.",
    "contexto": "Lucía, de Ibérica Consultores, le da a Ana un feedback sobre la presentación de ayer. Más tarde, Ana se lo cuenta a Paulo.",
    "cena": [
        ("Lucía", "Ana, ¿te puedo dar un feedback sobre la presentación de ayer?"),
        ("Ana", "Claro, gracias por decírmelo."),
        ("Lucía", "El contenido era muy bueno, pero creo que te extendiste demasiado en los detalles técnicos y el cliente se perdió un poco."),
        ("Ana", "Entiendo lo que dices. ¿Me podrías dar un ejemplo?"),
        ("Lucía", "Por ejemplo, la parte de la integración: fueron casi diez minutos y el cliente solo quería saber cuánto tiempo llevaría."),
        ("Ana", "Tienes razón. Lo voy a tener en cuenta. ¿Qué esperarías de mí la próxima vez?"),
        ("Lucía", "Un resumen de dos minutos y los detalles en un anexo."),
        ("Ana", "Lucía me dijo que me había extendido mucho en la parte técnica y que el cliente se había perdido. Me sugirió que hiciera un resumen de dos minutos y que pusiera los detalles en un anexo."),
    ],
    "traducao": [
        "Ana, posso te dar um feedback sobre a apresentação de ontem?",
        "Claro, obrigada por me dizer.",
        "O conteúdo estava muito bom, mas acho que você se estendeu demais nos detalhes técnicos e o cliente se perdeu um pouco.",
        "Entendo o que você diz. Você poderia me dar um exemplo?",
        "Por exemplo, a parte da integração: foram quase dez minutos e o cliente só queria saber quanto tempo levaria.",
        "Você tem razão. Vou levar em conta. O que você esperaria de mim da próxima vez?",
        "Um resumo de dois minutos e os detalhes num anexo.",
        "(Mais tarde, para o Paulo) A Lucía me disse que eu tinha me estendido muito na parte técnica e que o cliente tinha se perdido. Ela me sugeriu que fizesse um resumo de dois minutos e colocasse os detalhes num anexo.",
    ],
    "repare": [
        "Recibir bien tiene cuatro pasos: <b>agradecer</b>, <b>pedir un ejemplo</b>, <b>no justificarse</b> y <b>preguntar qué se espera</b>. Ana no explica por qué habló diez minutos: escucha.",
        "Al contárselo a Paulo, los tiempos retroceden: <b>«te extendiste»</b> → <b>«me había extendido»</b>; <b>«haz un resumen»</b> → <b>«me sugirió que hiciera un resumen»</b>. Es el estilo indirecto.",
        "El condicional <b>¿me podrías…?</b>, <b>¿qué esperarías…?</b> es la cortesía de quien pide más información sin sonar defensivo.",
    ],
    "expr": [
        ("Gracias por decírmelo.", "La primera frase, siempre. Aunque no estés de acuerdo."),
        ("¿Me podrías dar un ejemplo?", "Convierte un comentario general en algo que puedes mejorar."),
        ("Entiendo lo que dices.", "Muestra que escuchaste, sin dar la razón ni discutir."),
        ("Lo voy a tener en cuenta.", "Compromiso sin promesas exageradas."),
        ("Me dijo que… y lo estoy trabajando.", "Estilo indirecto para contar un feedback recibido."),
        ("¿Qué esperarías de mí la próxima vez?", "Transforma la crítica en un acuerdo."),
    ],
    "erros": [
        ("Me falaron que…", "Me dijeron que…", "«Falar» não existe: «decir»."),
        ("Me dijo que va a llegar tarde", "Me dijo que iba a llegar tarde", "No estilo indireto, o tempo recua: va → iba."),
        ("Sí, pero es que…", "Entiendo. ¿Me das un ejemplo?", "Justificar-se na hora fecha a conversa."),
    ],
    "encontro": "Recuerda un feedback que recibiste en el trabajo. Escríbelo en estilo indirecto: «Mi jefe me dijo que… y me sugirió que…».",
    "chave": "Módulo 10 · Hipótesis y relatos.",
    "extra": "Relee un feedback que recibiste por escrito y reescríbelo en español, en estilo indirecto.",
    "ex": [
        {"titulo": "En la escena", "sub": "Escuchar primero.", "itens": [
            mc("Escucha. ¿Qué hace Ana después de la crítica?", [
                "Dice que entiende y pide un ejemplo",
                "Explica por qué habló tanto de la integración",
                "Cambia de tema"], 0,
               audio="Entiendo lo que dices. ¿Me podrías dar un ejemplo?"),
            mc("Escucha. ¿Qué espera Lucía la próxima vez?", [
                "Un resumen de dos minutos y los detalles en un anexo",
                "Una presentación sin detalles técnicos",
                "Que Ana presente con Paulo"], 0, voz="es",
               audio="Un resumen de dos minutos y los detalles en un anexo."),
            vf("Ana se justifica diciendo que el tema era muy complejo.", False, "No se justifica: agradece, pregunta y se compromete."),
        ]},
        {"titulo": "El estilo indirecto", "sub": "Contar lo que te dijeron.", "itens": [
            fill("Lucía: «Te extendiste demasiado». → Lucía me dijo que me ___ extendido demasiado.", ["había"], "Pretérito → pluscuamperfecto."),
            fill("Lucía: «Haz un resumen». → Lucía me sugirió que ___ un resumen.", ["hiciera", "hiciese"], "Imperativo → imperfecto de subjuntivo."),
            fill("Paulo: «Voy a llegar tarde». → Paulo me dijo que ___ a llegar tarde.", ["iba"], "Va → iba."),
            match("Relaciona la frase directa con la indirecta:", [
                ["«El cliente se perdió.»", "Me dijo que el cliente se había perdido."],
                ["«Pon los detalles en un anexo.»", "Me pidió que pusiera los detalles en un anexo."],
                ["«Estoy contenta con el resultado.»", "Me dijo que estaba contenta con el resultado."],
                ["«Lo vamos a revisar.»", "Me dijo que lo iban a revisar."]]),
            mc("¿Qué respuesta recibe mejor un feedback incómodo?", [
                "Gracias por decírmelo. ¿Me podrías dar un ejemplo concreto?",
                "Sí, pero es que nadie me avisó.",
                "No estoy de acuerdo."], 0),
        ]},
        {"titulo": "Los errores del brasileño", "sub": "Escribe la frase como la diría un nativo.", "itens": [
            corr("Me falaron que la presentación fue muy larga.", ["Me dijeron que la presentación fue muy larga.", "Me dijeron que la presentación había sido muy larga."], "«Decir»."),
            corr("Me dijo que va a llegar tarde.", ["Me dijo que iba a llegar tarde."], "Tiempo en retroceso."),
            corr("Sí, pero es que el cliente no entendió nada.", ["Entiendo. ¿Me das un ejemplo?", "Entiendo. ¿Me podrías dar un ejemplo?", "Entiendo lo que dices. ¿Me podrías dar un ejemplo?"], "Primero escuchar."),
        ]},
    ],
    "missao": ("Lucía te da un feedback",
               "Lucía te da un feedback sobre una presentación tuya. Recíbelo bien: agradece, pide un ejemplo, no te justifiques y pregunta qué espera. Después, escribe en el Diario, en estilo indirecto, un feedback real que hayas recibido y cómo respondiste.",
               "audio_texto",
               {"situacoes": [{"titulo": "El feedback de Lucía", "falas": [
                   {"texto": "Oye, ¿te puedo comentar algo sobre tu presentación de esta mañana?", "audio": audio("Oye, ¿te puedo comentar algo sobre tu presentación de esta mañana?", "es"), "dica": "Acepta y agradece."},
                   {"texto": "El contenido estaba muy bien, pero te noté muy nervioso al principio, y eso le quitó fuerza a tu propuesta.", "audio": audio("El contenido estaba muy bien, pero te noté muy nervioso al principio, y eso le quitó fuerza a tu propuesta.", "es"), "dica": "No te justifiques: muestra que entiendes y pide un ejemplo concreto."},
                   {"texto": "Pues, por ejemplo, empezaste pidiendo disculpas por tu español. No hacía falta: se te entendía perfectamente.", "audio": audio("Pues, por ejemplo, empezaste pidiendo disculpas por tu español. No hacía falta: se te entendía perfectamente.", "es"), "dica": "Agradece, di que lo vas a tener en cuenta y pregunta qué esperaría la próxima vez."},
                   {"texto": "Empezar directo con el objetivo. Con eso, ya estarías muy bien.", "audio": audio("Empezar directo con el objetivo. Con eso, ya estarías muy bien.", "es"), "dica": "Cierra con un compromiso concreto."},
               ]}]}),
}

S36 = {
    "n": 36, "es": "Escribir para convencer", "pt": "Escrever para convencer",
    "obj": "Escribir una propuesta corta que se lea en treinta segundos: asunto, propuesta, problema, beneficio con dato y pedido.",
    "contexto": "Ana escribe al Lic. Medina para proponer un nuevo servicio. Compara la primera versión con la final, línea a línea.",
    "cena_html": "<h2>Dos versiones del mismo correo<small>La educación no reemplaza la claridad.</small></h2>"
    + cartao("Versión 1", ["Estimado Jorge:", "Espero que esté muy bien. Como hablamos hace algunas semanas, estuvimos pensando en algunas posibilidades de mejora para el proyecto, y creemos que podría ser interesante, si ustedes estuvieran de acuerdo, analizar la posibilidad de un servicio de reportes.", "Quedo atenta.", "Saludos,", "Ana"])
    + cartao("Versión final", ["<b>Asunto:</b> Propuesta: reportes diarios para las tiendas de Monterrey", "Estimado Jorge:", "Le escribo para proponerle un servicio de reportes diarios para las tiendas de Monterrey.", "Actualmente, su equipo recibe el reporte de inventario una vez por semana, y las faltas de stock se detectan tarde.", "Nuestra propuesta permitiría tener el reporte cada mañana, antes de las ocho, y reducir las faltas de stock en un veinte por ciento, como ocurrió en Guadalajara.", "Le agradecería que me confirmara si podemos agendar una llamada de treinta minutos esta semana.", "Saludos cordiales,", "Ana Ribeiro"]),
    "repare": [
        "La versión 1 es educada, pero no dice nada: «algunas posibilidades», «podría ser interesante», «si ustedes estuvieran de acuerdo». Demasiadas capas de cortesía esconden la propuesta.",
        "La versión final tiene un <b>asunto</b> que ya contiene la propuesta, el <b>problema</b> desde el punto de vista del cliente, la <b>solución con un dato</b> y un <b>pedido pequeño y concreto</b>. Se lee en treinta segundos y se responde con un sí.",
        "<b>Le agradecería que me confirmara</b>: condicional + imperfecto de subjuntivo. Es la fórmula más elegante para pedir por escrito. Apréndela como bloque.",
    ],
    "expr": [
        ("Le escribo para proponerle…", "La propuesta en la primera línea."),
        ("Actualmente, su equipo…", "El problema, desde el punto de vista del cliente."),
        ("Nuestra propuesta permitiría…", "El beneficio en condicional, con un dato."),
        ("Le agradecería que me confirmara…", "Pedido elegante: que me confirmara, que me enviara, que me respondiera."),
        ("¿Podríamos agendar una llamada esta semana?", "Un pedido pequeño se acepta más fácil que «quedo atenta»."),
        ("Le agradezco de antemano.", "«De antemano»: agradeces antes de recibir la respuesta."),
    ],
    "erros": [
        ("Agradezco desde ya", "Le agradezco de antemano", "«Desde ya» se usa na Argentina, mas no registro formal prefira «de antemano»."),
        ("Le agradecería que me responde", "Le agradecería que me respondiera", "Condicional + imperfeito do subjuntivo."),
        ("Gostaria de proponer", "Me gustaría proponerle", "«Gostaria» → «me gustaría»."),
    ],
    "encontro": "Trae un correo real que tengas que escribir para convencer a alguien (un cliente, tu jefe, otra área). En el encuentro lo vas a reescribir con la estructura de la semana.",
    "chave": "Módulo 11 · Registro formal.",
    "extra": "En el Acervo: cinco modelos de propuesta corta para adaptar.",
    "ex": [
        {"titulo": "En el correo", "sub": "Qué cambió de una versión a otra.", "itens": [
            mc("¿Cuál es el principal problema de la versión 1?", [
                "No dice claramente qué propone ni qué pide",
                "Es demasiado informal",
                "Tiene errores de gramática"], 0),
            mc("¿Qué dato hace más convincente la versión final?", [
                "La reducción del 20 % de faltas, como en Guadalajara",
                "La mención a una conversación anterior",
                "El saludo «Estimado Jorge»"], 0, "Un beneficio con dato y un precedente."),
            vf("El asunto de la versión final ya contiene la propuesta.", True, "«Propuesta: reportes diarios para las tiendas de Monterrey»."),
        ]},
        {"titulo": "Escribir para que digan que sí", "sub": "Estructura y fórmulas.", "itens": [
            order("Ordena el correo (cada parte es una frase):", "Le escribo para proponerle un piloto. Actualmente, los pedidos llegan tarde. Nuestra propuesta permitiría reducir el plazo a la mitad. Le agradecería que me confirmara una llamada esta semana.", "Propuesta, problema, beneficio, pedido."),
            fill("Completa: «Le agradecería que me ___ (enviar) el contrato firmado antes del viernes.»", ["enviara", "enviase"], "Condicional + imperfecto de subjuntivo."),
            mc("¿Qué asunto funciona mejor?", [
                "Propuesta: soporte en español para el equipo de Lima",
                "Una idea",
                "Seguimiento"], 0, "El asunto anticipa la propuesta."),
            multi("¿Qué frases son pedidos concretos?", [
                "¿Podríamos agendar una llamada de treinta minutos el jueves?",
                "Quedo atenta.",
                "Le agradecería que me confirmara antes del viernes si avanzamos con el piloto.",
                "Cualquier cosa, me avisa."], [0, 2], "Qué, cuándo y cómo."),
            corr("Reescribe más directo: «Creemos que podría ser interesante, si ustedes estuvieran de acuerdo, analizar la posibilidad de un servicio de reportes.»",
                 ["Le escribo para proponerle un servicio de reportes.", "Les proponemos un servicio de reportes.", "Le propongo un servicio de reportes."],
                 "Una propuesta, sin capas de condicional."),
        ]},
        {"titulo": "Los errores del brasileño", "sub": "Escribe la frase como la diría un nativo.", "itens": [
            corr("Agradezco desde ya su atención.", ["Le agradezco de antemano su atención.", "Le agradezco de antemano."], "Registro formal: «de antemano»."),
            corr("Le agradecería que me responde hasta el viernes.", ["Le agradecería que me respondiera antes del viernes.", "Le agradecería que me respondiera hasta el viernes."], "Imperfecto de subjuntivo."),
            corr("Gostaria de proponer una reunión.", ["Me gustaría proponerle una reunión.", "Me gustaría proponer una reunión."], "«Me gustaría»."),
        ]},
    ],
    "missao": ("Una propuesta que convence",
               "Escribe y envía una propuesta o un correo persuasivo real en español: asunto con la propuesta, problema, beneficio con un dato y un pedido concreto. Pega aquí el texto final (puedes cambiar nombres y datos sensibles).",
               "texto"),
}
