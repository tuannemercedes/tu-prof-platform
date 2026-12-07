"""Capítulo III · Posicionar · semanas 27 a 31.

Regra de idioma do capítulo: tudo em espanhol; o português aparece só nas notas
rápidas do bloco de erros. As cenas mantêm a tradução, para consulta."""
from base import corr, fill, match, mc, multi, order
from construir import audio



def vf(p, verdadeiro, e=""):
    """Verdadero o falso, com as opções em espanhol (Capítulo III)."""
    return {"t": "mc", "p": p, "o": ["Verdadero", "Falso"], "c": 0 if verdadeiro else 1, "e": e, "embaralhar": False, "tag": "verdadero o falso"}

S27 = {
    "n": 27, "es": "Estructurar una presentación", "pt": "Estruturar uma apresentação",
    "obj": "Abrir con un propósito, anunciar las partes, hacer transiciones claras y cerrar con un pedido concreto.",
    "contexto": "Ana presenta a la dirección del Grupo Altamira los resultados del primer año del proyecto. Fíjate en la estructura, no en el contenido.",
    "cena": [
        ("Ana", "Buenos días a todos y gracias por el espacio. El objetivo de hoy es mostrarles los resultados del primer año del proyecto y proponerles los próximos pasos. Voy a dividir la presentación en tres partes: primero, los resultados; después, lo que aprendimos; y, al final, nuestra propuesta para el segundo año."),
        ("Ana", "Estos son los resultados. Pasemos ahora a lo que aprendimos en estos doce meses."),
        ("Ana", "Y esto nos lleva a nuestra propuesta para el segundo año."),
        ("Ana", "Para cerrar: en un año, redujimos las faltas de stock a la mitad. Lo que les pido hoy es la aprobación para llevar el sistema a las tiendas de Guadalajara y Monterrey. Muchas gracias. Con gusto respondo sus preguntas."),
    ],
    "traducao": [
        "Bom dia a todos e obrigada pelo espaço. O objetivo de hoje é mostrar os resultados do primeiro ano do projeto e propor os próximos passos. Vou dividir a apresentação em três partes: primeiro, os resultados; depois, o que aprendemos; e, no fim, a nossa proposta para o segundo ano.",
        "Estes são os resultados. Passemos agora ao que aprendemos nestes doze meses.",
        "E isso nos leva à nossa proposta para o segundo ano.",
        "Para fechar: em um ano, reduzimos as faltas de estoque pela metade. O que peço hoje é a aprovação para levar o sistema às lojas de Guadalajara e Monterrey. Muito obrigada. Com prazer respondo às perguntas.",
    ],
    "repare": [
        "En la apertura, Ana da el <b>objetivo</b> y el <b>mapa</b> en los primeros veinte segundos: el público sabe a dónde va y cuánto falta.",
        "Las transiciones no son decorativas: <b>«Pasemos ahora a…»</b> avisa que cambia de parte; <b>«Esto nos lleva a…»</b> conecta la lógica, porque lo anterior justifica lo que viene.",
        "El cierre tiene dos frases y un orden: el <b>resumen en un dato</b> y el <b>pedido</b>. Solo después abre para preguntas. Lo último que escucha la dirección es lo que Ana quiere que decida.",
    ],
    "expr": [
        ("El objetivo de hoy es…", "La primera frase. Sin rodeos ni disculpas."),
        ("Voy a dividir la presentación en tres partes.", "El mapa. Sigue con «primero…, después…, y al final…»."),
        ("Pasemos ahora a…", "La transición más limpia. Variantes: «Veamos ahora…», «Con esto, paso a…»."),
        ("Esto nos lleva a…", "Transición lógica: lo anterior explica lo que sigue."),
        ("Para cerrar, …", "Anuncia el final: el público recupera la atención."),
        ("Lo que les pido hoy es…", "El pedido: una aprobación, un presupuesto, una decisión."),
    ],
    "erros": [
        ("Para finalizar, gostaria de…", "Para terminar, me gustaría…", "No fim, cansado, o português volta. Deixe a última frase preparada."),
        ("Vamos a ver el próximo slide", "Pasemos a la siguiente diapositiva", "«Diapositiva» é o mais comum; no Chile, «lámina»."),
        ("Terminar com «¿Preguntas?»", "Terminar com o pedido; depois, abrir para perguntas", "A última frase é a que o público leva."),
    ],
    "encontro": "Elige una presentación real que tengas en las próximas semanas. Escribe solo el esqueleto: objetivo, mapa, tres transiciones y el pedido final.",
    "chave": "Módulo 7 · Explicar cómo funciona.",
    "extra": "Una charla TEDx en español: anota la primera y la última frase. ¿Tienen objetivo y pedido?",
    "ex": [
        {"titulo": "En la escena", "sub": "La estructura de Ana, pieza por pieza.", "itens": [
            mc("Escucha la apertura. ¿Qué hace Ana en los primeros segundos?", [
                "Dice el objetivo y anuncia las tres partes de la presentación",
                "Cuenta la historia del proyecto desde el inicio",
                "Agradece y pasa directamente a los números"], 0,
               "Objetivo + mapa: el público sabe a dónde va.",
               audio="Buenos días a todos y gracias por el espacio. El objetivo de hoy es mostrarles los resultados del primer año del proyecto y proponerles los próximos pasos. Voy a dividir la presentación en tres partes: primero, los resultados; después, lo que aprendimos; y, al final, nuestra propuesta para el segundo año."),
            mc("Escucha el cierre. ¿Qué pide Ana exactamente?", [
                "Aprobación para llevar el sistema a Guadalajara y Monterrey",
                "Más presupuesto para el primer año",
                "Una nueva reunión para discutir los resultados"], 0,
               "Un pedido concreto, con lugar y alcance.",
               audio="Para cerrar: en un año, redujimos las faltas de stock a la mitad. Lo que les pido hoy es la aprobación para llevar el sistema a las tiendas de Guadalajara y Monterrey."),
            vf("Ana abre para preguntas antes de hacer su pedido.", False, "Primero el resumen y el pedido; después, «con gusto respondo sus preguntas»."),
        ]},
        {"titulo": "La arquitectura", "sub": "Ordenar, conectar, cerrar.", "itens": [
            order("Ordena la apertura de una presentación:", "El objetivo de hoy es presentarles el plan de expansión y pedirles su aprobación.", "Objetivo y pedido anunciados desde la primera frase."),
            match("Relaciona cada momento con la frase que le corresponde:", [
                ["Apertura", "El objetivo de hoy es…"],
                ["Mapa", "Primero…, después…, y al final…"],
                ["Transición lógica", "Esto nos lleva a…"],
                ["Cierre", "Lo que les pido hoy es…"]], "Cada momento tiene su función."),
            mc("Terminaste los datos y quieres pasar a la propuesta. ¿Qué transición conecta mejor las dos partes?", [
                "Y estos números nos llevan directamente a nuestra propuesta.",
                "Bueno, ahora otra cosa.",
                "Siguiente diapositiva, por favor."], 0, "La transición lógica muestra que la propuesta nace de los datos."),
            fill("Completa el cierre: «Para ___, quiero recordarles una sola cifra: el 48 % menos de faltas.»", ["cerrar", "terminar"], "«Para cerrar» o «para terminar»."),
            multi("¿Cuáles de estos cierres terminan con un pedido claro?", [
                "Lo que les pido hoy es la aprobación del piloto en Monterrey.",
                "Bueno, eso es todo. ¿Preguntas?",
                "Necesitamos su decisión antes del 30 de abril para empezar en mayo.",
                "Espero que les haya gustado."], [0, 2], "Un pedido dice qué, quién y cuándo."),
        ]},
        {"titulo": "Los errores del brasileño", "sub": "Escribe la frase como la diría un nativo.", "itens": [
            corr("Para finalizar, gostaria de agradecer a todos.", ["Para terminar, me gustaría agradecerles a todos.", "Para terminar, me gustaría agradecer a todos.", "Para cerrar, me gustaría agradecerles a todos."], "«Gostaria» → «me gustaría»."),
            corr("Vamos a ver el próximo slide.", ["Pasemos a la siguiente diapositiva.", "Veamos la siguiente diapositiva.", "Pasemos a la próxima diapositiva."], "«Diapositiva» y una transición."),
            mc("¿Qué frase evita el «portuñol» del cierre?", ["Con gusto respondo sus preguntas.", "Fico à disposição para preguntas.", "Quedo a la disposición."], 0, "«Con gusto respondo sus preguntas» o «quedo a su disposición»."),
        ]},
    ],
    "missao": ("El guion de una presentación real",
               "Escribe el guion completo de una presentación real de tu trabajo: objetivo, mapa, las frases de transición, el resumen en un dato y el pedido final. Si ya la tienes elegida, puede ser la del Marco III.",
               "texto"),
}

S28 = {
    "n": 28, "es": "Presentar resultados y datos", "pt": "Apresentar resultados e dados",
    "obj": "Comunicar números, comparaciones y tendencias con precisión, y explicar qué los causó.",
    "contexto": "En la pantalla, el gráfico trimestral de la operación en México: ventas, costos y faltas de stock. Ana lo presenta al Lic. Medina.",
    "cena": [
        ("Ana", "Lo más relevante de este gráfico es la línea azul: las faltas de stock. En el primer trimestre, el catorce por ciento de los productos faltaba en las tiendas. Hoy, solo el seis por ciento. Es decir, casi la mitad."),
        ("Ana", "Las ventas crecieron un doce por ciento en comparación con el trimestre anterior. Los costos logísticos se mantuvieron estables. Y esto se explica por una razón principal: las tiendas reciben los productos antes de que se acaben."),
        ("Jorge", "¿Y el último mes? Veo que las ventas bajaron un poco."),
        ("Ana", "Sí, cayeron un tres por ciento en marzo. Fue por la Semana Santa: muchas tiendas cerraron dos días. Si comparamos marzo con marzo del año pasado, crecimos un nueve por ciento."),
    ],
    "traducao": [
        "O mais relevante deste gráfico é a linha azul: as faltas de estoque. No primeiro trimestre, 14% dos produtos faltavam nas lojas. Hoje, só 6%. Ou seja, quase a metade.",
        "As vendas cresceram 12% em comparação com o trimestre anterior. Os custos logísticos ficaram estáveis. E isso se explica por uma razão principal: as lojas recebem os produtos antes que acabem.",
        "E o último mês? Vejo que as vendas caíram um pouco.",
        "Sim, caíram 3% em março. Foi por causa da Semana Santa: muitas lojas fecharam dois dias. Se compararmos março com março do ano passado, crescemos 9%.",
    ],
    "repare": [
        "Ana no <b>lee</b> el gráfico: lo <b>interpreta</b>. Primero dice dónde mirar; después, el número, la comparación y la causa.",
        "Ante una caída, no se justifica: la <b>contextualiza con otro dato</b> (marzo contra marzo). Es la diferencia entre defenderse y explicar.",
        "Con porcentajes, el español usa artículo: <b>crecieron un 12 %</b>. Y los números grandes cambian: <b>mil millones</b> es el «bilhão» brasileño; «un billón» en español es un millón de millones.",
    ],
    "expr": [
        ("Las ventas crecieron un 12 %.", "Con porcentajes, «un»: subieron un 5 %, bajaron un 3 %."),
        ("Se mantuvo estable.", "Cuando un número no cambia. También: «no hubo variación»."),
        ("Disminuyeron casi a la mitad.", "Proporciones: la mitad, el doble, un tercio, una cuarta parte."),
        ("En comparación con el trimestre anterior, …", "Todo número necesita una referencia."),
        ("Lo más relevante de este gráfico es…", "Dirige la mirada antes de dar el dato."),
        ("Esto se explica por…", "La causa: transforma un dato en un argumento."),
    ],
    "erros": [
        ("Crecimos 12 %", "Crecimos un 12 %", "Com porcentagem, o espanhol pede o artigo «un»."),
        ("Un billón de reales (para R$ 1.000.000.000)", "Mil millones de reales", "«Billón» em espanhol = 10¹². O bilhão brasileiro é «mil millones»."),
        ("Uno millón de usuarios", "Un millón de usuarios", "Antes de substantivo, «uno» vira «un»."),
    ],
    "encontro": "Elige un gráfico o un indicador real de tu trabajo. Prepara cuatro frases: dónde mirar, el número, la comparación y la causa.",
    "chave": "Módulo 9 · Precisión.",
    "extra": "Una noticia de resultados trimestrales en Expansión: subraya los verbos de tendencia y cómo se comparan los periodos.",
    "ex": [
        {"titulo": "En la escena", "sub": "Escucha los números con atención.", "itens": [
            mc("Escucha. ¿Cuánto bajaron las faltas de stock?", ["Del 14 % al 6 %", "Del 40 % al 16 %", "Del 14 % al 9 %"], 0,
               "«El catorce por ciento… hoy, solo el seis por ciento.»",
               audio="En el primer trimestre, el catorce por ciento de los productos faltaba en las tiendas. Hoy, solo el seis por ciento. Es decir, casi la mitad."),
            mc("Escucha la respuesta de Ana a Jorge. ¿Cómo explica la caída de marzo?", [
                "Con la Semana Santa y una comparación con marzo del año anterior",
                "Dice que fue un error del sistema",
                "Promete que abril será mejor"], 0,
               "Explica la causa y relativiza la caída con otro dato.",
               audio="Sí, cayeron un tres por ciento en marzo. Fue por la Semana Santa: muchas tiendas cerraron dos días. Si comparamos marzo con marzo del año pasado, crecimos un nueve por ciento."),
            vf("Ana empieza leyendo el gráfico de izquierda a derecha.", False, "Empieza por «lo más relevante»: dirige la mirada."),
        ]},
        {"titulo": "La precisión", "sub": "Tendencias, proporciones y números grandes.", "itens": [
            fill("Escribe en letras: 1.000.000.000 de dólares = ___ de dólares.", ["mil millones"], "«Mil millones»; «un billón» sería 10¹²."),
            match("Relaciona cada dato con la frase precisa:", [
                ["De 200 a 100", "Disminuyó a la mitad."],
                ["De 100 a 200", "Se duplicó."],
                ["De 90 a 90", "Se mantuvo estable."],
                ["De 100 a 112", "Creció un 12 %."]], "Proporciones y verbos de tendencia."),
            mc("¿Qué frase presenta mejor un dato a la dirección?", [
                "Los costos bajaron un 8 % en comparación con el año pasado, sobre todo por la renegociación del transporte.",
                "Los costos bajaron.",
                "Aquí pueden ver los costos, que están en la línea roja, y la línea azul son las ventas, y la verde…"], 0,
               "Número + comparación + causa."),
            order("Ordena la frase:", "En comparación con el trimestre anterior, las ventas crecieron un doce por ciento.", "Referencia + verbo de tendencia + «un»."),
            multi("¿Qué verbos indican una caída?", ["disminuir", "repuntar", "caer", "bajar", "duplicarse"], [0, 2, 3], "«Repuntar» es volver a subir."),
        ]},
        {"titulo": "Los errores del brasileño", "sub": "Escribe la frase como la diría un nativo.", "itens": [
            corr("Crecimos 12 % este año.", ["Crecimos un 12 % este año.", "Este año crecimos un 12 %."], "Artículo «un» con porcentajes."),
            corr("La empresa facturó un billón de reales en 2025.", ["La empresa facturó mil millones de reales en 2025."], "El «bilhão» brasileño es «mil millones»."),
            corr("Tenemos uno millón de clientes.", ["Tenemos un millón de clientes."], "«Un millón»."),
        ]},
    ],
    "missao": ("Un resultado real en dos minutos",
               "Graba dos minutos presentando un resultado real de tu trabajo: dónde mirar, el número, la comparación y la causa. Después, responde a las preguntas del Lic. Medina como si él estuviera viendo tu gráfico.",
               "audio",
               {"situacoes": [{"titulo": "El Lic. Medina pregunta por tus números", "abre": "Tú empiezas: presenta en un minuto el resultado más importante de tu área en el último trimestre.", "falas": [
                   {"texto": "Interesante. ¿Y comparado con el mismo periodo del año pasado?", "audio": audio("Interesante. ¿Y comparado con el mismo periodo del año pasado?", "mx2"), "dica": "Da la comparación con un número y un verbo de tendencia."},
                   {"texto": "¿A qué se debe esa variación?", "audio": audio("¿A qué se debe esa variación?", "mx2"), "dica": "Explica la causa: «Esto se explica por…»."},
                   {"texto": "¿Y qué es lo que más le preocupa de estos números?", "audio": audio("¿Y qué es lo que más le preocupa de estos números?", "mx2"), "dica": "Señala un riesgo y lo que van a hacer al respecto."},
               ]}]}),
}

S29 = {
    "n": 29, "es": "Presentar un proyecto", "pt": "Apresentar um projeto",
    "obj": "Presentar alcance, fases, beneficio y riesgos de un proyecto, con el futuro, el condicional y «para que».",
    "contexto": "Ana presenta a Camilo, de Cafés del Sur, el proyecto piloto para conectar el inventario de las fincas con el sistema de Vértice.",
    "cena": [
        ("Ana", "Camilo, te presento el proyecto piloto. La propuesta consiste en conectar el inventario de Cafés del Sur con el sistema de Vértice, para que el equipo comercial pueda ver en tiempo real cuántos lotes especiales hay disponibles."),
        ("Ana", "En la primera fase, de abril a mayo, vamos a conectar dos fincas. En la segunda fase, en junio, sumamos las otras cinco. Esto les permitiría vender los lotes especiales antes de la cosecha, a un precio mejor."),
        ("Camilo", "Suena bien. ¿Y qué puede salir mal?"),
        ("Ana", "El principal riesgo es la conexión a internet en las fincas más lejanas. Por eso empezamos con las dos que tienen mejor señal. Si todo sale bien, en julio tendremos las siete fincas conectadas."),
    ],
    "traducao": [
        "Camilo, apresento o projeto piloto. A proposta consiste em conectar o inventário da Cafés del Sur com o sistema da Vértice, para que a equipe comercial possa ver em tempo real quantos lotes especiais há disponíveis.",
        "Na primeira fase, de abril a maio, vamos conectar duas fazendas. Na segunda fase, em junho, somamos as outras cinco. Isso permitiria vender os lotes especiais antes da colheita, a um preço melhor.",
        "Parece bom. E o que pode dar errado?",
        "O principal risco é a conexão de internet nas fazendas mais distantes. Por isso começamos pelas duas que têm melhor sinal. Se tudo der certo, em julho teremos as sete fazendas conectadas.",
    ],
    "repare": [
        "Ana responde a las cuatro preguntas que todo patrocinador tiene: <b>qué es, cómo se hace, qué gana y qué puede salir mal</b>.",
        "No esconde el riesgo: lo presenta <b>con su mitigación</b> («por eso empezamos con las dos que tienen mejor señal»). Eso genera confianza.",
        "<b>Para que</b> + subjuntivo marca la finalidad cuando cambia el sujeto: «para que el equipo <b>pueda</b> ver». Y el condicional suaviza la promesa: «esto les <b>permitiría</b>».",
    ],
    "expr": [
        ("La propuesta consiste en…", "«Consistir en», con «en». El proyecto en una frase."),
        ("En la primera fase, vamos a…", "Fases con fechas: da sensación de control."),
        ("Para que el equipo pueda…", "Finalidad con otro sujeto: subjuntivo."),
        ("Esto nos permitiría…", "El beneficio en condicional: prometes sin exagerar."),
        ("El principal riesgo es…", "Dilo tú antes de que te lo pregunten."),
        ("Si todo sale bien, en junio tendremos…", "Si + presente, futuro: el horizonte del proyecto."),
    ],
    "erros": [
        ("Para que el equipo puede", "Para que el equipo pueda", "«Para que» + subjuntivo, sempre."),
        ("Esto va a dar cierto", "Esto va a funcionar / va a salir bien", "«Dar certo» não existe em espanhol."),
        ("El riesgo es que no da tiempo", "El riesgo es que no lleguemos a tiempo", "Risco é hipótese: subjuntivo."),
    ],
    "encontro": "Piensa en un proyecto de tu trabajo, actual o futuro. Escribe una frase para cada parte: qué, cómo (fases), beneficio y riesgo con su mitigación.",
    "chave": "Módulo 10 · Hipótesis y relatos.",
    "extra": "Cracks Podcast: un episodio con un fundador explicando el origen del negocio. Anota cómo presenta las fases.",
    "ex": [
        {"titulo": "En la escena", "sub": "Las cuatro preguntas del patrocinador.", "itens": [
            mc("Escucha. ¿Para qué sirve el proyecto?", [
                "Para que el equipo comercial vea en tiempo real los lotes especiales disponibles",
                "Para reducir el costo de transporte de las fincas",
                "Para contratar más vendedores en Medellín"], 0,
               audio="La propuesta consiste en conectar el inventario de Cafés del Sur con el sistema de Vértice, para que el equipo comercial pueda ver en tiempo real cuántos lotes especiales hay disponibles."),
            mc("Escucha la respuesta sobre el riesgo. ¿Qué hace Ana con él?", [
                "Lo nombra y explica cómo lo reduce desde el inicio",
                "Dice que no hay riesgos importantes",
                "Pide a Camilo que lo resuelva"], 0, "Riesgo + mitigación.",
               audio="El principal riesgo es la conexión a internet en las fincas más lejanas. Por eso empezamos con las dos que tienen mejor señal."),
            vf("Ana promete que en junio todas las fincas estarán conectadas.", False, "En junio se suman; en julio estarán las siete, «si todo sale bien»."),
        ]},
        {"titulo": "Futuro, condicional y finalidad", "sub": "Las herramientas de quien propone.", "itens": [
            fill("Completa: «Vamos a capacitar al equipo para que ___ usar el sistema desde el primer día.» (poder)", ["pueda"], "Para que + subjuntivo."),
            fill("Completa: «El riesgo es que el proveedor no ___ a tiempo.» (entregar)", ["entregue"], "Hipótesis: subjuntivo."),
            mc("¿Qué frase promete el beneficio con prudencia?", [
                "Esto nos permitiría reducir el plazo de entrega en una semana.",
                "Esto va a reducir el plazo sí o sí.",
                "Esto reduce todo."], 0, "El condicional promete sin sobreprometer."),
            order("Ordena la frase:", "Si todo sale bien, en julio tendremos las siete fincas conectadas.", "Si + presente, futuro."),
            match("Relaciona cada pregunta del patrocinador con la frase que la responde:", [
                ["¿Qué es?", "La propuesta consiste en…"],
                ["¿Cómo se hace?", "En la primera fase, vamos a…"],
                ["¿Qué gano yo?", "Esto les permitiría…"],
                ["¿Qué puede salir mal?", "El principal riesgo es…"]]),
        ]},
        {"titulo": "Los errores del brasileño", "sub": "Escribe la frase como la diría un nativo.", "itens": [
            corr("Contratamos a un consultor para que el equipo puede avanzar más rápido.", ["Contratamos a un consultor para que el equipo pueda avanzar más rápido."], "«Para que» + subjuntivo."),
            corr("Estoy seguro de que esto va a dar cierto.", ["Estoy seguro de que esto va a funcionar.", "Estoy seguro de que esto va a salir bien."], "«Funcionar» / «salir bien»."),
            corr("El riesgo es que no da tiempo.", ["El riesgo es que no lleguemos a tiempo.", "El riesgo es que no nos dé tiempo."], "Subjuntivo para el riesgo."),
        ]},
    ],
    "missao": ("Tu proyecto ante el patrocinador",
               "Presenta un proyecto real de tu trabajo en cuatro minutos: qué es, fases, beneficio y riesgo con su mitigación. Después, Camilo hace de patrocinador y te pregunta lo que cualquier director preguntaría.",
               "audio",
               {"situacoes": [{"titulo": "Camilo, el patrocinador", "abre": "Tú empiezas: presenta tu proyecto en cuatro minutos, con las cuatro partes.", "falas": [
                   {"texto": "Bien. ¿Y cuánto nos va a costar todo esto?", "audio": audio("Bien. ¿Y cuánto nos va a costar todo esto?", "co_m"), "dica": "Da una cifra o un rango y compárala con el beneficio."},
                   {"texto": "¿Y si no llegan a tiempo con la primera fase?", "audio": audio("¿Y si no llegan a tiempo con la primera fase?", "co_m"), "dica": "Riesgo y plan B: «Si eso pasa, …»."},
                   {"texto": "¿Qué necesitas de mí para empezar?", "audio": audio("¿Qué necesitas de mí para empezar?", "co_m"), "dica": "El pedido concreto: qué, quién y cuándo."},
               ]}]}),
}

S30 = {
    "n": 30, "es": "Defender una propuesta", "pt": "Defender uma proposta",
    "obj": "Argumentar y recomendar con firmeza y cortesía: recomendación primero, tres argumentos, respuesta a la alternativa, urgencia y números.",
    "contexto": "Comité interno de Vértice, en español porque participa el equipo de Lima. Ana defiende contratar un socio local en Perú.",
    "cena": [
        ("Ricardo", "Ana, tienes tres minutos. ¿Por qué un socio local en Perú?"),
        ("Ana", "Les recomiendo que avancemos con un socio local por tres razones. Por un lado, los clientes peruanos prefieren tener soporte en su horario y en su país. Por otro, hoy perdemos en promedio dos días en cada visita técnica, porque el equipo viaja desde São Paulo. Además, un socio local nos abriría la puerta a clientes del sector minero."),
        ("Paulo", "¿Y no sería mejor contratar a nuestro propio equipo allá?"),
        ("Ana", "Es una opción, pero llevaría por lo menos un año. Por eso propongo empezar con un socio y revisar en doce meses. Es fundamental que tomemos esta decisión antes de junio, cuando empieza la temporada de contratos. Los números lo respaldan: el costo del socio es un treinta por ciento menor que el de un equipo propio en el primer año."),
    ],
    "traducao": [
        "Ana, você tem três minutos. Por que um parceiro local no Peru?",
        "Recomendo que avancemos com um parceiro local por três razões. Por um lado, os clientes peruanos preferem ter suporte no seu horário e no seu país. Por outro, hoje perdemos em média dois dias em cada visita técnica, porque a equipe viaja de São Paulo. Além disso, um parceiro local nos abriria as portas para clientes do setor de mineração.",
        "E não seria melhor contratar a nossa própria equipe lá?",
        "É uma opção, mas levaria pelo menos um ano. Por isso proponho começar com um parceiro e revisar em doze meses. É fundamental que tomemos essa decisão antes de junho, quando começa a temporada de contratos. Os números confirmam: o custo do parceiro é 30% menor que o de uma equipe própria no primeiro ano.",
    ],
    "repare": [
        "Ana empieza por la <b>recomendación</b>, no por el contexto. Con tres minutos, el comité necesita saber primero qué se decide.",
        "Ante la alternativa de Paulo, no la descarta: la <b>reconoce</b> («es una opción») y muestra su <b>costo</b> («llevaría un año»). Firmeza sin agresividad.",
        "El subjuntivo aparece donde hay influencia: <b>les recomiendo que avancemos</b>, <b>es fundamental que tomemos</b>. Es el modo de quien quiere mover una decisión.",
    ],
    "expr": [
        ("Les recomiendo que avancemos con…", "«Recomendar que» + subjuntivo: que avancemos, que esperemos."),
        ("Es fundamental que contemos con…", "También «es clave / necesario / importante que» + subjuntivo."),
        ("Por un lado…, por otro…", "Dos argumentos ordenados."),
        ("Además, …", "El tercer argumento, el que suma."),
        ("Por eso propongo…", "De los argumentos a la acción."),
        ("Los números lo respaldan.", "El cierre con evidencia."),
    ],
    "erros": [
        ("Recomiendo que hacemos", "Recomiendo que hagamos", "Recomendar que + subjuntivo."),
        ("Es importante que todos están", "Es importante que todos estén", "«Es importante que» + subjuntivo."),
        ("Yo acho que talvez seria bom…", "Propongo… / Les recomiendo que…", "Hedges demais tiram a força da proposta."),
    ],
    "encontro": "Elige una propuesta real que quieras defender. Escribe la recomendación en una frase, tres argumentos y un número que la respalde.",
    "chave": "Módulo 8 · Opinar y aconsejar.",
    "extra": "Una columna de opinión de economía en El País: identifica la tesis, los argumentos y cómo el autor responde a la objeción.",
    "ex": [
        {"titulo": "En la escena", "sub": "Cómo se gana un comité.", "itens": [
            mc("Escucha. ¿Cuál de estos NO es un argumento de Ana?", [
                "El socio local es más barato en el segundo año",
                "Los clientes prefieren soporte en su horario y en su país",
                "Hoy se pierden dos días en cada visita técnica"], 0,
               "El 30 % menos es en el primer año.",
               audio="Les recomiendo que avancemos con un socio local por tres razones. Por un lado, los clientes peruanos prefieren tener soporte en su horario y en su país. Por otro, hoy perdemos en promedio dos días en cada visita técnica, porque el equipo viaja desde São Paulo. Además, un socio local nos abriría la puerta a clientes del sector minero."),
            mc("Escucha la respuesta a Paulo. ¿Qué estrategia usa Ana?", [
                "Reconoce la alternativa, muestra su costo en tiempo y propone revisar en un año",
                "Dice que la idea de Paulo no tiene sentido",
                "Cambia de propuesta para evitar el conflicto"], 0,
               audio="Es una opción, pero llevaría por lo menos un año. Por eso propongo empezar con un socio y revisar en doce meses.", voz="mx"),
            vf("Ana empieza explicando la historia de la operación en Perú.", False, "Empieza por la recomendación."),
        ]},
        {"titulo": "El modo de quien influye", "sub": "Recomendar, exigir, proponer.", "itens": [
            fill("Completa: «Les recomiendo que ___ la decisión esta semana.» (tomar, nosotros)", ["tomemos"], "Recomendar que + subjuntivo."),
            fill("Completa: «Es clave que el equipo de Lima ___ en la reunión.» (estar)", ["esté"], "Es clave que + subjuntivo."),
            mc("¿Qué apertura funciona mejor ante un comité con poco tiempo?", [
                "Les recomiendo que aprobemos el piloto en Lima. Tengo tres razones.",
                "Bueno, para entender esto hay que volver a 2019, cuando empezamos…",
                "No sé si es la mejor idea, pero quizás podríamos pensar en algo en Lima."], 0,
               "Recomendación primero; contexto, si hace falta, después."),
            order("Ordena el argumento:", "Por un lado, reducimos los costos; por otro, ganamos velocidad.", "Dos argumentos en paralelo."),
            multi("¿Qué frases defienden la propuesta con firmeza y cortesía?", [
                "Entiendo la alternativa, pero los números muestran que el socio es más rápido.",
                "Eso que dices no tiene sentido.",
                "Es una opción válida; aun así, propongo empezar con un socio y revisar en un año.",
                "Bueno, si prefieren lo otro, no hay problema."], [0, 2],
                  "Reconocer la otra idea y sostener la tuya."),
        ]},
        {"titulo": "Los errores del brasileño", "sub": "Escribe la frase como la diría un nativo.", "itens": [
            corr("Recomiendo que hacemos una prueba primero.", ["Recomiendo que hagamos una prueba primero.", "Les recomiendo que hagamos una prueba primero."], "Subjuntivo: hagamos."),
            corr("Es importante que todos están en la reunión.", ["Es importante que todos estén en la reunión."], "Subjuntivo: estén."),
            mc("¿Cuál de estas frases conserva la fuerza de la propuesta?", [
                "Propongo empezar en junio.",
                "Yo creo que quizás tal vez podríamos empezar en junio, no sé.",
                "Acho que junio sería bueno."], 0, "Menos hedges, más claridad."),
        ]},
    ],
    "missao": ("Una idea defendida en una reunión real",
               "Defiende una idea en una reunión real esta semana (en español si es posible; si no, prepárala en español). Escribe aquí tu recomendación, los tres argumentos, la objeción que recibiste y el resultado.",
               "texto"),
}

S31 = {
    "n": 31, "es": "Responder objeciones", "pt": "Responder objeções",
    "obj": "Acoger la objeción, responder con claridad y volver al hilo de la presentación.",
    "contexto": "Final de la presentación de Ana para clientes. El Lic. Medina y Martín hacen tres preguntas duras, una tras otra.",
    "cena": [
        ("Jorge", "Ana, el precio es un veinte por ciento más alto que el de la competencia."),
        ("Ana", "Entiendo la preocupación. Aunque el costo es mayor, el retorno llega en ocho meses, porque reducimos las faltas de stock. Con la competencia, ese ahorro no existe."),
        ("Martín", "¿Y cuánto tiempo lleva la implementación? Porque nosotros no podemos parar."),
        ("Ana", "Es una muy buena pregunta. Si bien es cierto que la implementación lleva tres meses, el sistema actual sigue funcionando todo ese tiempo. No hay que parar nada."),
        ("Jorge", "¿Y cuántos clientes en México usan el sistema hoy?"),
        ("Ana", "No tengo el número exacto ahora; se lo confirmo hoy por la tarde. ¿Responde eso a sus preguntas? Entonces, volviendo a nuestra propuesta…"),
    ],
    "traducao": [
        "Ana, o preço é 20% mais alto que o da concorrência.",
        "Entendo a preocupação. Embora o custo seja maior, o retorno chega em oito meses, porque reduzimos as faltas de estoque. Com a concorrência, essa economia não existe.",
        "E quanto tempo leva a implementação? Porque nós não podemos parar.",
        "É uma ótima pergunta. Embora seja verdade que a implementação leva três meses, o sistema atual continua funcionando todo esse tempo. Não é preciso parar nada.",
        "E quantos clientes no México usam o sistema hoje?",
        "Não tenho o número exato agora; confirmo hoje à tarde. Isso responde às suas perguntas? Então, voltando à nossa proposta…",
    ],
    "repare": [
        "Tres objeciones, tres respuestas distintas: <b>reconocer y mostrar el beneficio</b>; <b>reconocer y aclarar</b>; y, cuando no sabe, <b>decirlo con honestidad y comprometerse</b> con un plazo.",
        "<b>Aunque</b> + indicativo concede un hecho real («aunque el costo es mayor») y prepara tu argumento en la segunda parte de la frase. <b>Si bien es cierto que…</b> es su versión más formal.",
        "Al final, Ana <b>vuelve a su propuesta</b>. No deja que las preguntas terminen la presentación por ella.",
    ],
    "expr": [
        ("Entiendo la preocupación.", "Acoge antes de responder: la persona se siente escuchada."),
        ("Es una muy buena pregunta.", "Úsala de vez en cuando: te da tres segundos para pensar."),
        ("Aunque el costo es mayor, el retorno…", "Concesión con hecho real (indicativo) + tu argumento."),
        ("Si bien es cierto que…, también…", "Versión formal de la concesión."),
        ("No tengo ese dato ahora; se lo confirmo hoy.", "Honestidad + compromiso con plazo. Nunca solo «no sé»."),
        ("¿Responde eso a su pregunta?", "Cierra la objeción y te devuelve el control."),
    ],
    "erros": [
        ("«Buena pregunta» para tudo", "Variar ou ir direto à resposta", "Repetida, soa como tática."),
        ("No sé.", "No tengo ese dato ahora; se lo confirmo hoy.", "Sem compromisso, «no sé» encerra a confiança."),
        ("Pero, pero…", "Entiendo, y justamente por eso…", "Começar com «pero» soa defensivo."),
    ],
    "encontro": "Escribe las cinco preguntas más difíciles que te pueden hacer sobre tu trabajo o tu propuesta. Para cada una, una respuesta: acoger, responder y volver al punto.",
    "chave": "Módulo 12 · Matices y autonomía.",
    "extra": "Una entrevista con un ejecutivo en un medio hispano: anota cómo maneja las preguntas difíciles.",
    "ex": [
        {"titulo": "En la escena", "sub": "Tres objeciones, tres estrategias.", "itens": [
            mc("Escucha. ¿Cómo responde Ana a la objeción del precio?", [
                "Reconoce que es más caro y muestra el retorno en ocho meses",
                "Ofrece un descuento del 20 %",
                "Dice que la competencia es de mala calidad"], 0,
               audio="Entiendo la preocupación. Aunque el costo es mayor, el retorno llega en ocho meses, porque reducimos las faltas de stock.", voz="mx"),
            mc("Escucha. ¿Qué hace Ana cuando no tiene el dato?", [
                "Lo dice con honestidad y se compromete a confirmarlo esa tarde",
                "Inventa un número aproximado",
                "Cambia de tema"], 0,
               audio="No tengo el número exacto ahora; se lo confirmo hoy por la tarde."),
            vf("Después de las preguntas, Ana da por terminada la presentación.", False, "«Entonces, volviendo a nuestra propuesta…»"),
        ]},
        {"titulo": "Conceder sin ceder", "sub": "La gramática de la concesión.", "itens": [
            mc("«Aunque el costo es mayor, …» ¿Qué expresa el indicativo aquí?", [
                "Que Ana reconoce un hecho real",
                "Que Ana duda de que el costo sea mayor",
                "Que es una hipótesis futura"], 0,
               "«Aunque es» = hecho. «Aunque sea» = hipótesis o algo que no importa."),
            fill("Completa con la forma formal: «Si bien es ___ que el plazo es corto, el equipo ya conoce el sistema.»", ["cierto"], "Si bien es cierto que…"),
            match("Relaciona cada objeción con la mejor respuesta:", [
                ["Es muy caro.", "Entiendo. Aunque la inversión es mayor, se paga en ocho meses."],
                ["Ya lo intentamos y no funcionó.", "Es importante saberlo. ¿Qué fue lo que no funcionó esa vez?"],
                ["¿Cuántos clientes lo usan?", "No tengo el número exacto; se lo confirmo hoy."],
                ["No tenemos tiempo para esto.", "Justamente por eso: la implementación no detiene la operación."]]),
            order("Ordena la respuesta:", "Entiendo la preocupación, y justamente por eso proponemos empezar con un piloto.", "Acoger + convertir la objeción en argumento."),
            multi("¿Qué respuestas acogen la objeción antes de responder?", [
                "Entiendo la preocupación. Le explico cómo lo resolvimos en Chile.",
                "No, eso no es así.",
                "Tiene razón en que es una inversión importante; por eso la dividimos en dos fases.",
                "Pero usted no entendió la propuesta."], [0, 2]),
        ]},
        {"titulo": "Los errores del brasileño", "sub": "Escribe la frase como la diría un nativo.", "itens": [
            corr("No sé.", ["No tengo ese dato ahora; se lo confirmo hoy.", "No tengo ese dato ahora, se lo confirmo hoy.", "No lo tengo ahora; se lo confirmo hoy."], "Honestidad + compromiso."),
            mc("Un cliente dice: «Es muy caro». ¿Qué respuesta evita sonar defensivo?", [
                "Entiendo, y justamente por eso le muestro el retorno.",
                "Pero, pero… no es caro.",
                "Bueno, es lo que hay."], 0),
            corr("Aunque sea más caro, el retorno es en ocho meses. (Ana sabe que es más caro.)", ["Aunque es más caro, el retorno llega en ocho meses.", "Aunque es más caro, el retorno es en ocho meses."], "Hecho real: indicativo."),
        ]},
    ],
    "missao": ("Fuego cruzado",
               "Presenta en un minuto una propuesta de tu trabajo. Después, el Lic. Medina y Martín te hacen cuatro objeciones. Responde a cada una: acoger, responder y volver al punto. Al final, guarda en el Diario tus cinco preguntas más difíciles con sus respuestas: las vas a usar en el Marco III.",
               "audio_texto",
               {"situacoes": [{"titulo": "Cuatro objeciones", "abre": "Tú empiezas: presenta tu propuesta en un minuto, con la recomendación primero.", "falas": [
                   {"texto": "Mire, todo eso suena bien, pero es caro. Bastante más caro de lo que esperábamos.", "audio": audio("Mire, todo eso suena bien, pero es caro. Bastante más caro de lo que esperábamos.", "mx2"), "dica": "Acoge y muestra el valor o el retorno: «Aunque la inversión es mayor, …»."},
                   {"texto": "Che, nosotros ya probamos algo parecido hace dos años y no funcionó.", "audio": audio("Che, nosotros ya probamos algo parecido hace dos años y no funcionó.", "ar_m"), "dica": "Pregunta qué no funcionó y explica qué es distinto ahora."},
                   {"texto": "¿Y cuántas empresas como la nuestra lo están usando?", "audio": audio("¿Y cuántas empresas como la nuestra lo están usando?", "mx2"), "dica": "Si no tienes el dato, dilo y comprométete con un plazo."},
                   {"texto": "La verdad, este año no tenemos tiempo para un proyecto así.", "audio": audio("La verdad, este año no tenemos tiempo para un proyecto así.", "ar_m"), "dica": "Convierte la objeción en argumento: «Justamente por eso…». Termina volviendo a tu pedido."},
               ]}]}),
}
