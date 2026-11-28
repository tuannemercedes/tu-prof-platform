"""Espanhol Chave · Módulo 3 · Resolver o dia a dia (roteiro de 28/11/2026)."""
from base import checklist, corr, fill, match, mc, missao, montar_aula, multi, order, semaforo, vf, video
from gerar import audio, pagina_exercicios, pagina_livre, tabela

R = "Espanhol Chave · Módulo 3"

AULAS = [
    # ---------------------------------------------------------------- AULA 1
    {
        "n": 1,
        "entrega": "texto",
        "titulo": "Hay ou está: o que existe e onde fica",
        "lead": "Hay para o que existe, estar para onde fica, tener só para o que alguém possui. A troca que mais denuncia o portunhol.",
        "historia": [
            mc("«Tem uma farmácia por aqui?»", ["¿Hay una farmacia por aquí?", "¿Tiene una farmacia por aquí?", "¿Está una farmacia por aquí?"], 0, "Para perguntar se algo existe: hay. «¿Tiene…?» pergunta se a pessoa possui."),
            fill("¿Dónde ___ la estación?", ["está"], "Lugar específico, já conhecido: está."),
            fill("En el centro ___ muchos museos.", ["hay"], "Hay serve para singular e plural."),
            corr("Corrija: «Hay el banco en la esquina».", ["El banco está en la esquina"], "Depois de hay não vem artigo definido. Para um lugar específico: está."),
            fill("¿Dónde ___ los baños?", ["están"], "Plural: están."),
            mc("Na América Latina, «cuadra» é:", ["quarteirão", "quadro", "quadra de esportes"], 0, "Na Espanha se diz manzana."),
            fill("¿Usted ___ cambio de 500 pesos? (possui)", ["tiene"], "Aqui é posse: tener."),
        ],
        "trabalho": [
            mc("«Tem uma sala livre às três?»", ["¿Hay una sala libre a las tres?", "¿Tiene una sala libre a las tres?", "¿Está una sala libre a las tres?"], 0, "Existência: hay."),
            fill("¿Dónde ___ la sala de reuniones?", ["está"]),
            fill("En nuestra oficina ___ tres salas de reuniones.", ["hay"]),
            mc("Um cliente chega ao seu prédio e pergunta: «¿Hay estacionamiento?». Você responde:", ["Sí, está en el sótano.", "Sí, hay en el sótano el estacionamiento.", "Sí, tiene en el sótano."], 0, "Ele perguntou se existe; você diz onde fica: está."),
            mc("No e-mail de boas-vindas a um visitante: «Cerca del hotel ___ varios restaurantes y la oficina ___ a dos cuadras».", ["hay … está", "está … hay", "hay … hay"], 0, "O que existe: hay. Onde fica a oficina: está."),
        ],
        "missao": ("O seu bairro de trabalho", "Pense no bairro onde você trabalha. Escreva cinco frases: três com «hay» (o que existe ali) e duas com «está» (onde fica um lugar específico). Exemplo: «En mi barrio hay dos farmacias. La estación de metro está cerca de mi oficina.»"),
        "prof": ("Receber um cliente", "Você vai receber um cliente da Colômbia no seu escritório. Escreva a mensagem dizendo o que há perto (hotel, restaurante, estação) e onde fica a sala de reunião."),
        "ficha": tabela(["Quero saber", "Use", "Exemplo"], [["se existe", "hay + un, una, unos, número, nada", "¿Hay una farmacia por aquí?"], ["onde fica algo já conhecido", "está, están + el, la, los, las", "¿Dónde está la estación?"], ["o que uma pessoa possui", "tener", "¿Tiene cambio?"]])
        + '<div class="card"><p class="k">Atalho</p><p style="margin:0">Depois de <b>hay</b>, nunca el ou la. Depois de <b>está</b>, o nome com el, la. As duas perguntas de qualquer viagem: <span class="es">¿Hay… por aquí?</span> e <span class="es">¿Dónde está…?</span></p></div>',
        "banco": ["hay", "¿hay una farmacia por aquí?", "¿dónde está…?", "por aquí", "la plaza", "la calle", "la cuadra", "el cajero automático", "los baños", "al fondo", "tener cambio", "el estacionamiento"],
        "erros": [("¿Tiene un café por aquí? (para perguntar se existe)", "¿Hay un café por aquí?"), ("hay el museo", "el museo está"), ("está un banco", "hay un banco")],
    },
    # ---------------------------------------------------------------- AULA 2
    {
        "n": 2,
        "titulo": "Cerca, lejos, a la derecha: localizar-se",
        "lead": "As locuções de lugar, o «de + el = del» e a distância com «a». Use o botão Ouvir nos exercícios de escuta.",
        "historia": [
            fill("«Perto do hotel» → ___ del hotel", ["cerca"]),
            mc("«Em frente à igreja»:", ["enfrente de la iglesia", "en frente a la iglesia", "enfrente a la iglesia"], 0, "Enfrente, junto, e com de."),
            fill("Al lado ___ banco.", ["del"], "De + el = del."),
            mc("«Esquerda» em espanhol:", ["izquierda", "esquerda", "siniestra"], 0, "A palavra que «não parece nada»."),
            fill("Está ___ diez minutos caminando.", ["a"], "A distância sempre com a."),
            mc("Ouça e escolha onde fica a farmácia:", ["na esquina, ao lado do banco", "atrás da igreja", "longe, a vinte minutos"], 0, "«En la esquina, al lado del banco.»", audio="La farmacia está en la esquina, al lado del banco."),
            fill("El café está ___ el banco y la librería.", ["entre"]),
        ],
        "trabalho": [
            mc("«A sala fica ao lado do elevador»:", ["La sala está al lado del elevador.", "La sala está al lado de el elevador.", "La sala hay al lado del elevador."], 0),
            mc("«O estacionamento fica atrás do prédio»:", ["El estacionamiento está detrás del edificio.", "El estacionamiento está atrás de el edificio.", "El estacionamiento queda delante del edificio."], 0, "Detrás de + el = detrás del."),
            fill("El hotel está a cinco minutos ___ la oficina.", ["de"]),
            mc("Para orientar um visitante na recepção: «Mi oficina está en el tercer piso, ___ de la sala de juntas».", ["a la izquierda", "a la esquerda", "en la izquierda de"], 0),
            mc("«Librería» é:", ["livraria", "biblioteca", "papelaria"], 0, "Biblioteca é biblioteca. Um falso amigo leve."),
        ],
        "missao": ("O mapa do seu trabalho", "Abra o mapa do seu celular no endereço do seu trabalho. Grave um áudio de 40 segundos dizendo o que há ao redor e onde fica cada coisa: o café, o estacionamento, a estação, a farmácia mais próxima."),
        "prof": ("Da recepção até a sua sala", "Um visitante estrangeiro vai à sua empresa pela primeira vez. Grave como ele encontra a sua sala a partir da recepção: o que fica ao lado, em frente, à direita."),
        "ficha": tabela(["Espanhol", "Português"], [["cerca de · lejos de", "perto de · longe de"], ["al lado de", "ao lado de"], ["enfrente de", "em frente a"], ["delante de · detrás de", "na frente de · atrás de"], ["a la derecha · a la izquierda", "à direita · à esquerda"], ["entre … y …", "entre … e …"], ["en la esquina", "na esquina"]])
        + '<div class="card"><p class="k">Dois detalhes</p><p style="margin:0">de + el = <b>del</b> (al lado del banco); com la não junta. Distância com <b>a</b>: está a diez minutos caminando, a dos cuadras.</p></div>',
        "banco": ["cerca de", "lejos de", "al lado de", "enfrente de", "detrás de", "a la derecha", "a la izquierda", "entre", "en la esquina", "a diez minutos caminando", "a pie", "la librería"],
        "erros": [("en frente a", "enfrente de"), ("esquerda", "izquierda"), ("de el banco", "del banco"), ("está diez minutos", "está a diez minutos")],
    },
    # ---------------------------------------------------------------- AULA 3
    {
        "n": 3,
        "titulo": "Como chegar: pedir e entender um caminho",
        "lead": "Pedir o caminho, entender as instruções no presente e repetir para confirmar.",
        "historia": [
            fill("Pergunta: ¿Cómo ___ al museo?", ["llego"]),
            mc("«Siga em frente» (usted):", ["Sigue recto.", "Segue reto.", "Sigue derecho a la derecha."], 0, "Seguir: sigo, sigues, sigue. Recto = em frente."),
            mc("«Vire à esquerda» (tú):", ["Giras a la izquierda.", "Giras a la esquerda.", "Viras a la izquierda."], 0),
            mc("«Desça em Balderas» (usted):", ["Se baja en Balderas.", "Baja en Balderas usted.", "Desce en Balderas."], 0, "Bajarse é reflexivo: se baja."),
            mc("Para pegar o metrô, a palavra segura em toda a América Latina:", ["tomar", "coger", "agarrar"], 0, "«Coger» tem sentido vulgar no México e em boa parte da América Latina."),
            mc("Ouça o caminho. Onde a pessoa chega?", ["ao café em frente ao banco", "à estação ao lado do parque", "ao museu atrás da igreja"], 0, "Recto dos cuadras, a la derecha, el café a la izquierda, enfrente del banco.", audio="Sigue recto dos cuadras, gira a la derecha y el café está a la izquierda, enfrente del banco."),
            fill("Yo ___ (seguir) por esta avenida.", ["sigo"]),
        ],
        "trabalho": [
            mc("Por e-mail, a um colega que chega amanhã: «Pegue um táxi no aeroporto».", ["Toma un taxi en el aeropuerto.", "Coge un taxi en el aeropuerto.", "Pega un taxi en el aeropuerto."], 0),
            mc("«Desça na estação Faria Lima»:", ["Se baja en la estación Faria Lima.", "Baja en la estación Faria Lima, se.", "Desce en la estación Faria Lima."], 0),
            fill("¿Cómo ___ a su oficina desde el hotel?", ["llego"]),
            mc("O cliente explicou o caminho rápido demais. A atitude mais profissional:", ["Repetir em voz alta para confirmar: «Entonces, recto hasta la avenida y a la derecha, ¿correcto?»", "Dizer «sí, sí» e procurar no mapa depois", "Pedir que mande tudo por escrito"], 0, "Repetir para confirmar evita erro e mostra atenção."),
            order("Monte a frase:", "Toma la línea 1 y se baja en Insurgentes.", "Instrução com usted, no presente."),
        ],
        "missao": ("Até a sua porta", "Grave as instruções, em espanhol, para alguém chegar da estação ou do ponto de ônibus mais próximo até a sua casa ou o seu trabalho. Use pelo menos quatro verbos da aula."),
        "prof": ("Do aeroporto ao escritório", "Escreva o e-mail para um colega estrangeiro que vem à sua cidade: como chegar do aeroporto ao escritório, com táxi, metrô ou aplicativo."),
        "ficha": tabela(["Verbo", "Com tú", "Com usted", "Significa"], [["seguir", "sigues recto", "sigue recto", "seguir em frente"], ["cruzar", "cruzas la calle", "cruza la calle", "atravessar"], ["girar · doblar", "giras a la derecha", "gira a la derecha", "virar"], ["tomar", "tomas la línea 3", "toma la línea 3", "pegar (metrô, ônibus)"], ["bajarse", "te bajas en…", "se baja en…", "descer em…"], ["cambiar", "cambias a la línea 1", "cambia a la línea 1", "fazer baldeação"]])
        + '<div class="card dark"><p class="k">A técnica da Camila</p><p style="margin:0">Repita o caminho em voz alta para confirmar: «Línea 3 hasta Balderas, luego línea 1, dos estaciones».</p></div>',
        "banco": ["¿cómo llego a…?", "¿está lejos?", "seguir recto", "cruzar", "girar", "doblar", "tomar el metro", "bajarse en", "cambiar de línea", "la estación", "dirección", "la avenida"],
        "erros": [("segue reto", "sigue recto"), ("coger el metro", "tomar el metro"), ("baja en (sem o se)", "se baja en")],
        "nota": "Linhas e estações do metrô citadas no vídeo devem ser conferidas no mapa oficial do Metro da Cidade do México antes de gravar.",
    },
    # ---------------------------------------------------------------- AULA 4
    {
        "n": 4,
        "entrega": "feito",
        "titulo": "Este, ese, aquel: apontar sem errar",
        "lead": "Em espanhol, a distância conta: este comigo, ese com você, aquel longe dos dois. E os neutros para o que não tem nome.",
        "historia": [
            mc("O livro está na sua mão:", ["este libro", "ese libro", "aquel libro"], 0),
            mc("A caneta está com a outra pessoa:", ["esa pluma", "esta pluma", "aquella pluma"], 0, "Pluma é caneta no México."),
            mc("As montanhas ao longe:", ["aquellas montañas", "esas montañas", "aquelas montañas"], 0),
            fill("Você não sabe o nome do objeto: ¿Qué es ___?", ["eso"], "Neutro, sem nome depois."),
            corr("Corrija: «Estos es todo».", ["Esto es todo"], "Neutro singular: esto."),
            mc("Plural de «este»:", ["estos", "estes", "estas (masculino)"], 0),
        ],
        "trabalho": [
            mc("O gráfico na sua tela, que você compartilha: ___ gráfico", ["este", "ese", "aquel"], 0, "Está com você: este."),
            mc("O número que o cliente está mostrando na tela dele: ___ número", ["ese", "este", "aquel"], 0, "Está com quem ouve: ese."),
            mc("O projeto do ano passado: ___ proyecto", ["aquel", "este", "ese"], 0, "Longe no tempo também vale aquel."),
            mc("Um diretor resume a reunião: «___ es lo más importante: entregar en marzo».", ["Esto", "Este", "Estos"], 0, "Uma ideia, não um objeto: neutro."),
            mc("No e-mail: «Le envío ___ documentos que me pidió».", ["los", "estes", "esto"], 0, "Pode ser «estos documentos» ou simplesmente «los documentos»; «estes» e «esto documentos» não existem."),
            order("Monte a frase da call:", "Ese dato que usted mencionó es muy útil.", "O dado que o cliente mencionou: ese."),
        ],
        "missao": ("Apontar à sua volta", "Olhe à sua volta, no escritório ou em casa, e diga em voz alta seis frases: duas com este ou esta, duas com ese ou esa, duas com aquel ou aquella. Exemplo: «Esta taza es mía. Aquella planta es de mi compañera.» Quando terminar, é só marcar que fez."),
        "prof": ("Apontando dados numa call", "Numa call, você compartilha a tela com um relatório. Diga três frases apontando dados: «este gráfico…», «esa cifra que usted mencionó…», «aquel proyecto del año pasado…»."),
        "ficha": tabela(["Distância", "Masculino", "Feminino", "Neutro"], [["perto de quem fala (aquí)", "este · estos", "esta · estas", "esto"], ["perto de quem ouve (ahí)", "ese · esos", "esa · esas", "eso"], ["longe dos dois (allí, allá)", "aquel · aquellos", "aquella · aquellas", "aquello"]]),
        "banco": ["este", "esta", "ese", "esa", "aquel", "aquella", "esto", "eso", "aquello", "aquí", "ahí", "allá", "¿qué es eso?", "eso es todo", "¿qué le doy?", "la pluma"],
        "erros": [("estes", "estos"), ("ese para tudo", "este, ese ou aquel conforme a distância"), ("esto libro", "este libro")],
    },
    # ---------------------------------------------------------------- AULA 5
    {
        "n": 5,
        "titulo": "¿Cuánto cuesta?: números grandes e preços",
        "lead": "Centenas, milhares e milhões, com as três irregulares que mais enganam. Use o botão Ouvir.",
        "historia": [
            fill("100 →", ["cien"], "Cem sozinho: cien."),
            fill("105 →", ["ciento cinco"], "Com outro número depois: ciento."),
            fill("500 →", ["quinientos"]),
            mc("700 →", ["setecientos", "sietecientos", "setecentos"], 0),
            mc("900 →", ["novecientos", "nuevecientos", "novecentos"], 0),
            fill("Ouça o preço e digite só o número:", ["3950", "3.950", "3 950"], "Tres mil novecientos cincuenta.", audio="tres mil novecientos cincuenta pesos", ph="Ex.: 1200"),
            mc("Para perguntar o total:", ["¿Cuánto es?", "¿Cuánto cuesta?", "¿Cuánto cuestan?"], 0, "¿Cuánto cuesta? é para uma coisa; ¿cuánto es?, para o total."),
        ],
        "trabalho": [
            fill("R$ 250.000 → ___ reales", ["doscientos cincuenta mil"]),
            mc("1.500.000 →", ["un millón quinientos mil", "un millón y quinientos mil", "mil quinientos mil"], 0),
            fill("«Orçamento» de um projeto → el ___", ["presupuesto"]),
            mc("«Duzentas pessoas no evento»:", ["doscientas personas", "doscientos personas", "dos cientas personas"], 0, "As centenas concordam em gênero."),
            fill("Ouça o valor da proposta e digite só o número:", ["1850000", "1.850.000"], "Un millón ochocientos cincuenta mil.", audio="El presupuesto total es de un millón ochocientos cincuenta mil pesos.", ph="Ex.: 1500000"),
        ],
        "missao": ("Leia os valores", "Pegue um extrato, uma nota fiscal ou um carrinho de compras online. Leia em voz alta, em espanhol, cinco valores acima de cem e o total. Grave e envie."),
        "prof": ("O orçamento em voz alta", "Leia em voz alta um orçamento ou uma proposta do seu trabalho com pelo menos cinco valores e o total: «El presupuesto total es de…»."),
        "ficha": tabela(["Número", "Espanhol", "Cuidado"], [["100 · 120", "cien · ciento veinte", "cien sozinho"], ["500", "quinientos", "nada de «cincocientos»"], ["700", "setecientos", "sem o «i» de siete"], ["900", "novecientos", "sem o «nue» de nueve"], ["1.000 · 2.000", "mil · dos mil", "nunca «un mil»"], ["1.000.000", "un millón (de pesos)", "com «de» antes do nome"]])
        + '<div class="card"><p class="k">Para pagar</p><p style="margin:0">¿Cuánto cuesta? · ¿Cuánto cuestan? · ¿Cuánto es? · Me llevo… · ¿Aceptan tarjeta? · En efectivo.</p></div>',
        "banco": ["¿cuánto cuesta?", "¿cuánto es?", "cien", "ciento veinte", "quinientos", "setecientos", "novecientos", "mil", "un millón de", "me llevo", "¿aceptan tarjeta?", "en efectivo", "el presupuesto"],
        "erros": [("cincocientos", "quinientos"), ("sietecientos", "setecientos"), ("nuevecientos", "novecientos"), ("un mil", "mil")],
    },
    # ---------------------------------------------------------------- AULA 6
    {
        "n": 6,
        "entrega": "texto",
        "titulo": "Na loja: cores, tamanhos e lo, la",
        "lead": "Comprar roupa sem repetir o nome da peça: lo, la, los, las antes do verbo ou colados no infinitivo.",
        "historia": [
            fill("La camisa: ¿___ tiene en blanco?", ["La"]),
            fill("Los zapatos: ¿___ tiene en el 39?", ["Los"]),
            fill("El abrigo: ___ quiero en negro.", ["Lo"]),
            mc("«Posso provar?» (a chaqueta):", ["¿Puedo probarla?", "¿Puedo probar ella?", "¿Puedo la probar?"], 0, "Também está certo: ¿La puedo probar?"),
            fill("Una camisa ___ (preto).", ["negra"], "Cor em -o concorda."),
            mc("Tamanho de roupa:", ["la talla", "el número", "el tamaño de ropa"], 0, "Número é para sapato."),
            mc("«Ficou grande em mim»:", ["Me queda grande.", "Me quedó grande en mí.", "Me queda grande a mí en mí."], 0),
        ],
        "trabalho": [
            fill("As camisetas do evento: ¿___ tienen en azul marino?", ["Las"]),
            fill("O crachá (el gafete): ¿___ puede imprimir hoy?", ["Lo"]),
            mc("«Os uniformes ficaram grandes em nós»:", ["Los uniformes nos quedan grandes.", "Los uniformes quedan grandes en nosotros.", "Los uniformes nos queda grande."], 0),
            mc("O fornecedor pergunta se você quer as camisetas em branco. Você responde sem repetir «camisetas»:", ["Sí, las queremos en blanco.", "Sí, queremos ellas en blanco.", "Sí, queremos en blanco ellas."], 0),
            mc("No México, «café» como cor é:", ["marrom", "preto", "bege"], 0, "Una chaqueta café: marrom."),
        ],
        "missao": ("Diálogo de compra", "Entre no site de uma loja de roupa de um país hispânico e escolha uma peça. Escreva o diálogo de compra com o vendedor: cor, tamanho, provar, como ficou e o preço. Use lo, la, los ou las pelo menos três vezes."),
        "prof": ("O pedido para a feira", "Sua empresa vai a uma feira em Bogotá. Escreva ao fornecedor pedindo camisetas e crachás: cor, tamanhos e quantidades, usando lo, la, los, las."),
        "ficha": tabela(["Objeto", "Pronome", "Exemplo"], [["el pantalón", "lo", "¿Lo tiene en gris?"], ["la chaqueta", "la", "¿La tiene en negro?"], ["los zapatos", "los", "¿Los tiene en el 38?"], ["las camisas", "las", "Las quiero en blanco."]])
        + '<div class="card"><p class="k">Na loja</p><p style="margin:0">talla (roupa) · número (sapato) · chica, mediana, grande · me queda bien, grande, chica · el probador · ¿me la puedo probar?</p></div>',
        "banco": ["¿le puedo ayudar?", "busco", "la chaqueta", "el pantalón", "la camisa", "los zapatos", "la talla", "el número", "mediana", "el probador", "me queda bien", "me queda grande", "negro", "azul marino", "el gafete"],
        "erros": [("¿tiene ella en negro?", "¿la tiene en negro?"), ("una camisa negro", "una camisa negra"), ("talla para sapato", "número")],
    },
    # ---------------------------------------------------------------- AULA 7
    {
        "n": 7,
        "titulo": "No restaurante: pedir, recomendar e pagar",
        "lead": "Uma refeição inteira em espanhol, do «buenas noches» à gorjeta. E os falsos amigos da mesa.",
        "historia": [
            mc("«Gorjeta»:", ["la propina", "el soborno", "la gorjeta"], 0, "Propina é gorjeta, e não suborno."),
            mc("«Jantar» (substantivo):", ["la cena", "la sobremesa", "el almuerzo"], 0),
            mc("«Sobremesa» (o doce):", ["el postre", "la sobremesa", "el dulce de mesa"], 0, "Sobremesa, em espanhol, é a conversa depois da refeição."),
            mc("Um copo de água:", ["un vaso de agua", "una copa de agua", "una taza de agua"], 0),
            mc("Uma taça de vinho:", ["una copa de vino", "un vaso de vino tinto de taza", "una taza de vino"], 0),
            mc("Para pedir a conta:", ["¿Me trae la cuenta, por favor?", "¿Me trae la conta, por favor?", "¿Me da la factura de la mesa?"], 0),
            fill("Conta de 1.200 pesos, gorjeta de 10%: ___ pesos", ["ciento veinte"]),
        ],
        "trabalho": [
            mc("«Tenho uma reserva em nome da Vértice»:", ["Tengo una reserva a nombre de Vértice.", "Tengo una reserva en nombre de Vértice.", "Tengo una reservación al nombre Vértice."], 0, "A nombre de. No México também se diz reservación."),
            mc("«Pode me trazer a nota fiscal?»", ["¿Me trae la factura?", "¿Me trae la nota fiscal?", "¿Me trae el ticket de la empresa?"], 0, "Factura é a nota fiscal formal, útil para reembolso."),
            mc("Num almoço com cliente, para dizer que você paga:", ["Yo invito.", "Yo pago a ti.", "Es mi convite."], 0),
            mc("Para perguntar ao cliente o que ele recomenda, com usted:", ["¿Qué me recomienda?", "¿Qué me recomiendas, usted?", "¿Qué recomendás?"], 0),
            fill("«A gorjeta está incluída?» → ¿La ___ está incluida?", ["propina"]),
        ],
        "missao": ("O cardápio de verdade", "Abra o cardápio online de um restaurante da Cidade do México, de Buenos Aires ou de Madri. Grave o seu pedido completo, do «buenas noches» até a conta: bebida, prato principal, sobremesa e uma pergunta sobre um prato que você não conhece. Esta é a Missão de destaque do módulo."),
        "prof": ("Almoço de negócios", "Grave a reserva de uma mesa para quatro em nome da sua empresa, a recomendação que você pede ao cliente, o pedido da conta e da nota fiscal."),
        "ficha": tabela(["Momento", "Frases"], [["chegar", "Una mesa para dos, por favor. · Tengo una reserva a nombre de…"], ["escolher", "¿Me trae la carta? · ¿Qué me recomienda? · ¿Qué lleva este plato? · ¿Pica?"], ["pedir", "Para mí, … · De primero, … y de segundo, … · De postre, … · De tomar, …"], ["pagar", "¿Me trae la cuenta? · ¿Aceptan tarjeta? · ¿La propina está incluida?"]])
        + tabela(["Espanhol", "É", "Não é"], [["la propina", "gorjeta", "suborno"], ["el postre", "sobremesa (o doce)", "—"], ["la sobremesa", "a conversa depois de comer", "o doce"], ["el vaso · la copa · la taza", "copo · taça · xícara", "—"]]),
        "banco": ["la carta", "¿qué me recomienda?", "¿qué lleva?", "¿pica?", "para mí", "de tomar", "de postre", "la cuenta", "la propina", "la cena", "la sobremesa", "el vaso", "la copa", "el mesero", "la factura", "yo invito"],
        "erros": [("la conta", "la cuenta"), ("sobremesa (para o doce)", "el postre"), ("copo", "vaso")],
        "nota": "No México, a gorjeta em restaurante com serviço de mesa costuma ficar entre 10% e 15% e normalmente não vem incluída. É costume, não regra legal.",
    },
    # ---------------------------------------------------------------- AULA 8
    {
        "n": 8,
        "entrega": "texto",
        "titulo": "Quería, ¿podría?: pedir com educação",
        "lead": "Três fórmulas para pedir em qualquer balcão, e-mail ou reunião sem soar seco.",
        "historia": [
            mc("Mais educado:", ["Quería un café, por favor.", "Quiero un café.", "Dame un café."], 0),
            mc("Com usted:", ["¿Me podría ayudar?", "¿Me podrías ayudar?", "¿Me puede ayudas?"], 0),
            mc("Com tú:", ["¿Me podrías ayudar?", "¿Me podría ayudar usted?", "¿Me podés ayudar usted?"], 0),
            fill("Me ___ reservar una mesa.", ["gustaría"]),
            fill("«Receita médica» → la ___", ["receta"]),
            mc("Resposta gentil a um pedido:", ["Con gusto.", "Con gustoso.", "De nada gusto."], 0),
        ],
        "trabalho": [
            mc("«Mande o contrato», com educação, a um cliente:", ["¿Me podría enviar el contrato?", "Mándeme el contrato ya.", "Quiero el contrato."], 0),
            mc("«Quero mudar a reunião», no tom certo:", ["Quería cambiar la reunión.", "Quiero cambiar la reunión.", "Cambio la reunión."], 0, "Quería é o pedido educado, como o nosso «eu queria»."),
            fill("Com um colega (tú): ¿Me ___ revisar el informe?", ["podrías"]),
            mc("Para abrir um e-mail com um pedido a um fornecedor:", ["Me gustaría solicitar una cotización actualizada.", "Quiero una cotización nueva ahora.", "Necesito cotización, gracias."], 0),
            mc("Qual é a melhor sequência para um pedido no hotel?", ["Buenas noches. Quería cambiar de habitación. ¿Me podría ayudar?", "Quiero otra habitación.", "¿Puede otra habitación?"], 0),
            order("Monte o pedido:", "¿Me podría enviar la factura por correo, por favor?"),
        ],
        "missao": ("Três pedidos de viagem", "Pense em três pedidos que você faz numa viagem de trabalho: no check-in do hotel, na recepção de um escritório, num táxi. Escreva cada um com uma fórmula diferente: quería, ¿me podría…?, me gustaría."),
        "prof": ("Um e-mail com três pedidos", "Escreva um e-mail curto a um fornecedor ou cliente hispânico com três pedidos, um com cada fórmula: quería, ¿me podría…?, me gustaría."),
        "ficha": tabela(["Fórmula", "Exemplo", "Tom"], [["quería + algo ou infinitivo", "Quería un café. · Quería cambiar la reserva.", "educado e neutro, o mais usado"], ["¿(me) podría + infinitivo?", "¿Me podría ayudar? · ¿Podría repetir?", "pedido de ajuda, com usted"], ["me gustaría + infinitivo", "Me gustaría reservar una mesa.", "desejo, gentil"]]),
        "banco": ["quería", "¿me podría…?", "¿me podrías…?", "me gustaría", "con gusto", "imprimir", "el contrato", "la receta", "el dolor de cabeza", "la maleta", "la habitación", "¿algo más?", "eso es todo"],
        "erros": [("¿me podrías? (com usted)", "¿me podría?"), ("quiero (seco, no atendimento)", "quería"), ("recepta", "receta")],
        "nota": "Para qualquer problema de saúde real, o conselho é sempre falar com um médico ou farmacêutico.",
    },
    # ---------------------------------------------------------------- AULA 9
    {
        "n": 9,
        "entrega": "texto",
        "titulo": "El viaje, la leche: palavras que mudam de gênero",
        "lead": "O grupo pequeno de palavras que trocam de gênero, várias delas do vocabulário de trabalho.",
        "historia": [
            mc("___ viaje a Oaxaca", ["el", "la"], 0, "-aje: masculino.", embaralhar=False),
            mc("___ leche", ["la", "el"], 0, embaralhar=False),
            mc("___ sal", ["la", "el"], 0, embaralhar=False),
            mc("O sinal do celular na estrada:", ["la señal", "el señal"], 0, embaralhar=False),
            mc("Palavras terminadas em -aje são, em geral:", ["masculinas", "femininas"], 0, embaralhar=False),
            corr("Corrija: «La análisis está lista».", ["El análisis está listo"], "Artigo e concordância."),
            mc("___ costumbre mexicana", ["la", "el"], 0, "-umbre: feminino.", embaralhar=False),
        ],
        "trabalho": [
            fill("«A mensagem do cliente» → ___ mensaje del cliente", ["el"]),
            fill("«A equipe de vendas» → ___ equipo de ventas", ["el"]),
            mc("«A análise de dados está pronta»:", ["El análisis de datos está listo.", "La análisis de datos está lista.", "El análisis de datos está lista."], 0),
            multi("Marque as masculinas em espanhol:", ["viaje", "equipo", "origen", "leche", "señal"], [0, 1, 2], "Leche e señal são femininas."),
            corr("Corrija o status: «La equipo envió la mensaje con la análisis».", ["El equipo envió el mensaje con el análisis"]),
        ],
        "missao": ("Cinco frases sem errar o artigo", "Escreva cinco frases sobre o seu trabalho usando el equipo, el análisis, el mensaje, la señal e el viaje. Exemplo: «El equipo prepara el análisis para el viaje de la próxima semana.»"),
        "prof": ("O parágrafo de status", "Escreva um parágrafo de status de projeto para o seu gestor usando el equipo, el análisis, el mensaje, la señal e el viaje, sem errar nenhum artigo."),
        "ficha": tabela(["Em espanhol são masculinas", "Em espanhol são femininas"], [["el viaje, el paisaje, el mensaje, el lenguaje", "la leche, la sal, la miel, la sangre"], ["el equipo, el análisis, el origen", "la nariz, la señal, la costumbre, la legumbre"], ["el árbol, el puente, el color, el dolor", "la cumbre"]])
        + '<div class="card"><p class="k">Duas pistas</p><p style="margin:0">-aje é quase sempre masculino (el viaje, el mensaje). -umbre é feminino (la costumbre, la cumbre).</p></div>',
        "banco": ["el viaje", "el paisaje", "el mensaje", "el equipo", "el análisis", "el origen", "el color", "el dolor", "la leche", "la sal", "la señal", "la costumbre", "la carretera", "¡qué lío!"],
        "erros": [("la viaje", "el viaje"), ("el leche", "la leche"), ("la análisis está lista", "el análisis está listo")],
    },
    # ---------------------------------------------------------------- AULA 10
    {
        "n": 10,
        "titulo": "Resolver um imprevisto: trocar, reclamar, pedir ajuda",
        "lead": "Quatro passos para resolver um problema com educação e firmeza, numa loja ou num hotel de viagem de trabalho.",
        "historia": [
            mc("«Queria trocar esta camisa»:", ["Quería cambiar esta camisa.", "Quería trocar esta camisa.", "Quiero cambio esta camisa."], 0),
            mc("«Está quebrado» (el cargador):", ["Está roto.", "Está quebrado roto.", "Es roto."], 0, "Roto é entendido em todos os países."),
            fill("Le ___ dos botones.", ["faltan"], "Funciona como gustar: le falta un botón, le faltan dos."),
            mc("«Zíper», no México:", ["el cierre", "el zíper", "la cremallera (só no México)"], 0, "Em outros países também se diz cremallera."),
            mc("Nota fiscal formal:", ["la factura", "la nota", "el ticket de compra formal"], 0),
            mc("Pedir para falar com o responsável:", ["¿Puedo hablar con el encargado, por favor?", "¿Puedo hablar con el jefe de la tienda, ya?", "Quiero el gerente aquí."], 0, "Firme, sem perder o tom."),
        ],
        "trabalho": [
            mc("«Cobraram duas vezes» (frase pronta):", ["Me cobraron dos veces.", "Me cobró dos vez.", "Cobraron a mí dos veces."], 0),
            mc("«Pode me enviar a fatura corrigida?»", ["¿Me podría enviar la factura corregida?", "¿Me podría mandar la nota corrigida?", "Envíe la factura corrigida."], 0),
            mc("«Gostaria de falar com o responsável pela conta»:", ["Me gustaría hablar con el encargado de la cuenta.", "Quisiera falar con el responsable de la cuenta.", "Me gustaría hablar al encargado por la cuenta."], 0),
            mc("O atendente oferece uma alternativa que não serve. A resposta que reconhece e mantém o pedido:", ["Entiendo, pero prefiero el reembolso.", "No, eso no sirve.", "Bueno, está bien, no importa."], 0, "Reconhecer antes de insistir."),
            match("Ligue cada passo à frase:", [["dizer o que quer", "Quería devolver esta chaqueta."], ["explicar o problema", "El cierre no funciona."], ["negociar", "¿Hay otra opción?"], ["subir o nível", "¿Puedo hablar con la encargada?"]]),
            order("Monte a reclamação:", "Quería hacer una reclamación: me cobraron dos veces la habitación."),
        ],
        "missao": ("Um problema real", "Lembre de um problema real que você já teve numa compra ou num hotel. Grave em espanhol, em até um minuto, como você resolveria hoje: o que quer, qual é o problema, a alternativa que você prefere e, se precisar, o pedido para falar com o responsável."),
        "prof": ("A reclamação ao hotel", "O hotel da sua viagem de trabalho cobrou duas vezes a diária. Escreva a reclamação por e-mail: o problema, o pedido de estorno e da fatura corrigida, e o pedido para falar com o responsável se não resolverem."),
        "ficha": tabela(["Passo", "Frases"], [["dizer o que você quer", "Quería cambiar… · Quería devolver… · Quería hacer una reclamación."], ["explicar o problema", "No funciona. · Está roto. · Le falta un botón. · Tiene una mancha. · Me cobraron dos veces."], ["negociar", "Prefiero… · ¿Me podría devolver el dinero? · ¿Hay otra opción?"], ["subir o nível", "Entiendo, pero… · ¿Puedo hablar con el encargado, la encargada?"]]),
        "banco": ["cambiar", "devolver", "no funciona", "está roto", "le falta", "tiene una mancha", "me cobraron dos veces", "el reembolso", "el ticket", "la factura", "la reclamación", "el encargado", "el cierre", "entiendo, pero", "muy amable"],
        "erros": [("quería trocar", "quería cambiar"), ("está quebrado (fora de alguns países)", "está roto"), ("o tom de ameaça", "entiendo, pero prefiero…")],
    },
]


def pronuncia():
    secoes = [{"titulo": "LL, Y, Ñ e CH", "sub": "Use o botão Ouvir em cada exercício.", "itens": [
        mc("Ouça. Como soa o LL de «calle»?", ["como um «j» suave", "como o LH de «calha»"], 0, audio="calle", embaralhar=False),
        mc("Ouça. Qual você ouviu?", ["pollo", "polho"], 0, "LL nunca é LH.", audio="pollo", embaralhar=False),
        mc("Na Argentina e no Uruguai, LL e Y soam:", ["como «sh» ou um «j» forte", "como LH", "como L"], 0),
        mc("«Tengo treinta y un ___»:", ["años", "anos"], 0, "Sempre com Ñ: año é ano. Sem o til, é outra palavra, e constrangedora.", embaralhar=False),
        mc("O Ñ soa como:", ["o nosso NH", "N + I", "o nosso LH"], 0),
        mc("Ouça. O CH de «chaqueta» soa como:", ["o «tch» de «tchau»", "o «x» de «chuva»"], 0, audio="chaqueta", embaralhar=False),
        mc("Ouça. Qual você ouviu?", ["mucho", "muxo"], 0, audio="mucho", embaralhar=False),
        multi("Marque as palavras com o som de «tch»:", ["noche", "Chile", "leche", "calle"], [0, 1, 2], "Calle tem LL."),
        mc("Ouça a frase. Qual palavra NÃO tem o som de NH?", ["calle", "año", "pequeña"], 0, audio="Este año, en la calle, hay una tienda pequeña."),
        mc("Ouça. Qual frase você ouviu?", ["Me llamo Lucía y llego mañana.", "Me lhamo Lucía y lhego manhana."], 0, audio="Me llamo Lucía y llego mañana.", embaralhar=False),
    ]}]
    url, total = pagina_exercicios("m3/pronuncia-exercicios.html", "Módulo 3 · Pronúncia em Foco", "LL, Y, Ñ e CH", "Letras que o português lê diferente. Dez exercícios de escuta.", secoes, R)
    return {"titulo": "Pronúncia em Foco · LL, Y, Ñ e CH", "itens": [video("Vídeo · LL, Y, Ñ e CH"), {"tipo": "html", "titulo": f"Exercícios de escuta ({total})", "url": url, "exercicios": total}]}


def aprender():
    url = pagina_livre("m3/aprender-a-aprender.html", "Módulo 3 · Aprender a Aprender", "O seu baralho de revisão", "Transforme os seus erros em cartas e revise cinco minutos por sessão.",
        '<div class="grid2"><div class="card"><p class="k">Regra 1</p><h3>Frase inteira</h3><p style="margin:0">Em vez de «propina = gorjeta», a carta é «¿La propina está incluida?». Você aprende a palavra e o uso de uma vez.</p></div>'
        + '<div class="card"><p class="k">Regra 2</p><h3>Os seus erros viram cartas</h3><p style="margin:0">Na frente, a forma que você costuma falar errado: «¿Tiene un café por aquí?». No verso, a correta: «¿Hay un café por aquí?». É o formato das Cartas da plataforma.</p></div></div>'
        + '<div class="card dark"><p class="k">Regra 3</p><h3>Três montes</h3><p style="margin:0">Acertou de primeira: a carta volta em uma semana. Com esforço: em três dias. Errou: amanhã. Cinco minutos no começo de cada sessão bastam.</p></div>'
        + '<div class="missao"><p class="k">Missão Chave · esta semana</p><h3>15 cartas suas</h3><p style="margin:0">Cinco com erros que você cometeu neste módulo, cinco com frases de restaurante e loja, cinco com o que você mais usaria numa viagem de trabalho. Revise nas próximas três sessões. Use também as Cartas da plataforma, na categoria do seu trabalho.</p></div>', R)
    return {"titulo": "Aprender a Aprender · O seu baralho de revisão", "itens": [video("Vídeo · Banco Chave e cartas"), {"tipo": "html", "titulo": "O seu baralho de revisão", "url": url}]}


def imersao():
    trecho = "Hola, soy de Rosario, en Argentina. Yo me llamo Martín y trabajo en una empresa de energía. Los domingos, en mi casa, siempre hay asado y tomamos mate con la familia."
    secoes = [{"titulo": "Argentina: o país do Martín", "sub": "Ouça o trecho no alto da página antes de responder.", "itens": [
        mc("No trecho, como soam o LL de «llamo» e o Y de «yo»?", ["como «sh»", "como um «j» suave mexicano", "como LH"], 0, "É a marca mais clara do espanhol do Rio da Prata."),
        mc("«¡Che!»", ["Ei! (para chamar alguém, amigável)", "Que pena!", "Tchau"], 0),
        mc("«Dale»", ["combinado, pode ser, vamos", "dê para ele", "chega"], 0),
        mc("«Laburo»", ["trabalho", "laboratório", "festa"], 0),
        mc("«¡Bárbaro!»", ["Ótimo!", "Que grosseiro!", "Que bárbaro (violento)!"], 0),
        mc("Garçom, na Argentina:", ["mozo", "mesero", "camarero"], 0, "Mesero no México, camarero na Espanha."),
        mc("«¿Cómo andás?» é um exemplo de:", ["voseo, estudado no Módulo 11", "erro de conjugação", "espanhol da Espanha"], 0),
        mc("O mate se toma:", ["numa roda, compartilhado", "sempre sozinho", "só no café da manhã do hotel"], 0),
    ]}]
    url, total = pagina_exercicios("m3/imersao.html", "Módulo 3 · Imersão Cultural", "Argentina: o país do Martín",
        f'Rosario, às margens do rio Paraná; Buenos Aires, com San Telmo e Palermo; o mate e o asado de domingo. <button type="button" class="ouvir" data-ouvir="{audio(trecho, "ar")}">▶ Ouvir um trecho com sotaque argentino</button><br><small>Voz sintética, usada só para reconhecer o sotaque. Para o contato leve da semana: os filmes <i>El secreto de sus ojos</i> e <i>Relatos salvajes</i>, e as músicas de Mercedes Sosa e Soda Stereo.</small>', secoes, R)
    return {"titulo": "Imersão Cultural · Argentina", "itens": [{"tipo": "html", "titulo": f"Argentina e o espanhol rioplatense ({total})", "url": url, "exercicios": total}]}


def revisao():
    secoes = [{"titulo": "Quiz final", "sub": "Um dia inteiro pela cidade.", "itens": [
        fill("¿___ un banco por aquí?", ["Hay"]),
        mc("El hotel está ___ parque (em frente ao).", ["enfrente del", "en frente al", "enfrente al"], 0),
        mc("«Siga em frente» (usted):", ["Sigue recto.", "Segue reto."], 0, embaralhar=False),
        fill("700 →", ["setecientos"]),
        fill("La chaqueta: ¿___ tiene en negro?", ["La"]),
        mc("«Gorjeta»:", ["propina", "soborno", "postre"], 0),
        mc("Mais educado:", ["Quería la cuenta, por favor.", "Quiero la cuenta."], 0, embaralhar=False),
        mc("___ viaje · ___ leche", ["el · la", "la · el", "el · el"], 0),
        mc("Na farmácia, com educação:", ["Quería algo para el dolor de cabeza.", "Quiero algo contra cabeza.", "Dame algo para la cabeza."], 0),
        mc("Para confirmar o caminho:", ["Entonces, recto dos cuadras y a la derecha, ¿verdad?", "Sí, sí, entendí todo.", "Ok, gracias, adiós."], 0),
        mc("Na loja, o zíper não funciona:", ["Quería cambiar esta chaqueta: el cierre no funciona.", "Quería trocar: está quebrada la chaqueta.", "Esta chaqueta es mala."], 0),
        mc("No almoço de negócios, você paga:", ["Yo invito.", "Yo pago a usted.", "Es mi convite."], 0),
    ]}]
    url, total = pagina_exercicios("m3/revisao-quiz.html", "Módulo 3 · Revisão Inteligente", "Quiz do Módulo 3", "Doze questões. Depois, marque o semáforo.", secoes, R)
    sem = pagina_livre("m3/revisao-semaforo.html", "Módulo 3 · Revisão Inteligente", "O semáforo do Módulo 3", "Verde: consigo sem pensar. Amarelo: consigo com esforço. Vermelho: ainda não. Cada amarelo ou vermelho mostra qual aula rever.",
        semaforo([("Usar hay e está", "Aula 1"), ("Dizer onde fica", "Aula 2"), ("Entender um caminho e repetir para confirmar", "Aula 3"), ("Apontar com este, ese, aquel", "Aula 4"), ("Entender preços e números grandes", "Aula 5"), ("Comprar roupa com lo, la", "Aula 6"), ("Pedir no restaurante, do começo à conta", "Aula 7"), ("Pedir com educação", "Aula 8"), ("Acertar el viaje, la leche, el equipo", "Aula 9"), ("Resolver um problema numa loja ou hotel", "Aula 10")])
        + '<p class="nota">Nada aqui é salvo: é um retrato honesto para você decidir o que rever antes do Checkpoint.</p>', R)
    return {"titulo": "Revisão Inteligente", "itens": [video("Vídeo · Um dia inteiro pela cidade"), {"tipo": "html", "titulo": f"Quiz do módulo ({total})", "url": url, "exercicios": total}, {"tipo": "html", "titulo": "Semáforo: o que rever", "url": sem}]}


def checkpoint():
    situacoes = [
        ("1 · Restaurante", ["Buenas noches. ¿Ya sabe qué va a pedir?", "¿Algo de tomar?", "¿Algo más?"], "¿Qué me recomienda? · Para mí, el pescado, y un vaso de agua, por favor. · No, gracias. ¿Me trae la cuenta? ¿La propina está incluida?"),
        ("2 · Caminho", ["Mire, sigue recto dos cuadras, gira a la izquierda y la estación está enfrente del parque."], "(você começa) Disculpe, ¿cómo llego a la estación? · Dos cuadras recto, a la izquierda y enfrente del parque. ¡Muchas gracias!"),
        ("3 · Troca", ["Buenas tardes, ¿en qué le puedo ayudar?", "¿Tiene el ticket?", "No la tenemos en otro color."], "Quería cambiar esta camisa. Tiene una mancha. · Sí, aquí está. · Entiendo. ¿Me podría devolver el dinero?"),
    ]
    linhas = []
    for nome, falas, modelo in situacoes:
        botoes = " ".join(f'<button type="button" class="ouvir" data-ouvir="{audio(f)}">▶ {f}</button>' for f in falas)
        linhas.append([nome, botoes, modelo])
    url = pagina_livre("m3/checkpoint.html", "Módulo 3 · Checkpoint", "Três situações reais: você resolve", "Aqui você conhece as três situações e as respostas modelo. A conversa de verdade acontece no item seguinte, «Entregar o Checkpoint»: o personagem fala, você responde em voz alta e a plataforma grava tudo. Não tem nota: a correção humana chega no Desafio da Base, ao fim do Módulo 4.",
        tabela(["Situação", "O personagem diz", "Resposta modelo"], linhas)
        + '<div class="grid2"><div class="card"><p class="k">Versões</p><ul class="lista"><li><b>Guiada:</b> escrever as respostas, com as frases-chave visíveis.</li><li><b>Oral (recomendada):</b> responder em áudio, sem ler.</li><li><b>Ampliada:</b> acrescentar em cada situação uma pergunta ou um pedido que não estava no roteiro.</li></ul></div>'
        + '<div class="card"><p class="k">Antes de enviar</p>' + checklist(["Usei «hay» para perguntar se existe e «está» para onde fica", "Usei usted com todos os atendentes", "Repeti o caminho para confirmar", "Usei «quería» ou «¿me podría…?» nos pedidos", "Usei lo, la no lugar de repetir o objeto", "Não troquei propina, cena, vaso ou postre"]) + "</div></div>", R)
    return {"titulo": "Checkpoint · Três situações reais", "itens": [
        {"tipo": "html", "titulo": "Checkpoint: três situações reais", "url": url},
        missao("Entregar o Checkpoint do Módulo 3", "Três situações reais, na ordem: restaurante, caminho e troca. O personagem fala, você responde em voz alta e toca em «Próxima fala». A plataforma grava a conversa inteira, e é ela que vai para a equipe.\n\nNa versão ampliada, acrescente em cada situação uma pergunta ou um pedido extra.", ("Numa viagem de trabalho", "Se quiser, grave também como você resolveria a situação 3 num hotel que cobrou duas vezes a sua diária."), "audio",
            conversa={"situacoes": [
                {"titulo": "Situação 1 · Restaurante", "falas": [
                    {"texto": "Buenas noches. ¿Ya sabe qué va a pedir?", "audio": audio("Buenas noches. ¿Ya sabe qué va a pedir?"), "dica": "Peça uma recomendação e faça o seu pedido."},
                    {"texto": "¿Algo de tomar?", "audio": audio("¿Algo de tomar?"), "dica": "Peça a bebida, com «por favor»."},
                    {"texto": "¿Algo más?", "audio": audio("¿Algo más?"), "dica": "Agradeça, peça a conta e pergunte se a gorjeta está incluída."}]},
                {"titulo": "Situação 2 · Caminho", "abre": "Você começa: aborde alguém na rua e pergunte, com usted, como chegar à estação.", "falas": [
                    {"texto": "Mire, sigue recto dos cuadras, gira a la izquierda y la estación está enfrente del parque.", "audio": audio("Mire, sigue recto dos cuadras, gira a la izquierda y la estación está enfrente del parque."), "dica": "Repita o caminho para confirmar e agradeça."}]},
                {"titulo": "Situação 3 · Troca", "falas": [
                    {"texto": "Buenas tardes, ¿en qué le puedo ayudar?", "audio": audio("Buenas tardes, ¿en qué le puedo ayudar?"), "dica": "Diga que quer trocar a camisa e explique o problema."},
                    {"texto": "¿Tiene el ticket?", "audio": audio("¿Tiene el ticket?"), "dica": "Responda e entregue o comprovante."},
                    {"texto": "No la tenemos en otro color.", "audio": audio("No la tenemos en otro color."), "dica": "Peça o dinheiro de volta, com «¿me podría…?»."}]},
            ]}),
    ]}


def gerar():
    fases = [{"titulo": "Boas-vindas", "itens": [video("Vídeo 0 · A Camila sai à rua")]}]
    for a in AULAS:
        fases.append(montar_aula(3, a, R))
        if a["n"] == 6:
            fases.append(pronuncia())
        if a["n"] == 7:
            fases.append(aprender())
    fases += [imersao(), revisao(), checkpoint()]
    return {
        "titulo": "Módulo 3 · Resolver o dia a dia",
        "descricao": "Um sábado em Coyoacán e uma semana resolvendo a vida: onde fica, como chegar, preços, compras, restaurante, pedidos com educação e um imprevisto numa loja.",
        "capa": "/capas-prontas/pronta-mapa.jpg",
        "fases": fases,
    }
