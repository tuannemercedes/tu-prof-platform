"""Espanhol Chave · Módulo 4 · aulas 6 a 10 (roteiro de 28/11/2026)."""
from base import corr, fill, match, mc, multi, order, vf
from gerar import tabela

AULAS_B = [
    # ---------------------------------------------------------------- AULA 6
    {
        "n": 6,
        "titulo": "Haz esto: instruções com imperativo",
        "lead": "O imperativo afirmativo com tú e com usted, os oito irregulares de tú e o pronome colado no verbo.",
        "historia": [
            fill("(tú) ___ la leche en la olla. (poner)", ["Pon", "pon"], "Poner → pon. Nunca «pone»."),
            fill("(tú) ___ bolitas y hornéalas. (hacer)", ["Haz", "haz"], "Hacer → haz."),
            fill("(usted) ___ la luz verde. (esperar)", ["Espere", "espere"], "Com usted, -ar ganha E: espere."),
            fill("(usted) Si no funciona, ___ a recepción. (llamar)", ["llame", "Llame"]),
            fill("(tú) ___ mañana a la oficina. (venir)", ["Ven", "ven"]),
            mc("(usted) ir:", ["vaya", "va", "ve"], 0, "Ir e ser fogem da regra: vaya, sea."),
            mc("Ouça a Lucía. O que a Camila deve fazer depois de aproximar o cartão?", ["esperar a luz verde e empurrar a porta", "ligar para a recepção", "digitar uma senha"], 0,
               "«Acérquela al lector, espere la luz verde y empuje la puerta.»", audio="Aquí tiene su nueva tarjeta. Acérquela al lector, espere la luz verde y empuje la puerta. Si no funciona, llame a recepción.", voz="co"),
        ],
        "trabalho": [
            mc("Para um cliente que você trata por usted: «Abra o arquivo».", ["Abra el archivo.", "Abre el archivo.", "Abri el archivo."], 0),
            fill("(tú) «Envie o relatório hoje»: ___ el informe hoy.", ["Envía", "envía"], "Com tú, igual à forma de «él»: envía."),
            fill("(tú) «Faça uma cópia»: ___ una copia.", ["Haz", "haz"]),
            corr("Corrija (pronome no lugar certo, com usted): «Lo mande al cliente».", ["Mándelo al cliente"], "No imperativo afirmativo, o pronome vem depois e colado: mándelo, com acento."),
            mc("Um cliente que você ainda não conhece. Qual pedido soa melhor?", ["¿Me podría enviar el contrato firmado?", "Envíeme el contrato firmado.", "Manda el contrato."], 0,
               "O imperativo sozinho pode soar como ordem. Para pedidos, «¿me podría…?». Imperativo é para instruções e procedimentos."),
        ],
        "missao": ("A sua receita", "Grave a receita de um prato que você sabe fazer, com pelo menos seis verbos no imperativo com tú. Se não cozinha, explique como fazer um café do seu jeito."),
        "prof": ("O procedimento para o colega novo", "Escreva as instruções de acesso a um sistema ou de um procedimento da sua empresa para um colega novo do Peru, com usted: abra, complete, envíe, espere."),
        "ficha": tabela(["Verbo", "Tú", "Verbo", "Tú"], [["poner", "pon", "hacer", "haz"], ["tener", "ten", "decir", "di"], ["venir", "ven", "ir", "ve"], ["salir", "sal", "ser", "sé"]])
        + tabela(["Verbo", "Tú", "Usted"], [["esperar", "espera", "espere"], ["escribir", "escribe", "escriba"], ["hacer", "haz", "haga"], ["poner", "pon", "ponga"], ["ir", "ve", "vaya"]])
        + '<div class="card"><p class="k">A regra</p><p style="margin:0">Tú: igual à forma de «él» no presente (habla, come, escribe), menos os oito curtos. Usted: a vogal troca (-ar → e, -er/-ir → a), a partir do «yo» (tengo → tenga, hago → haga). Pronome depois e colado: <span class="es">acérquela, hornéalas, mándelo</span>. O imperativo negativo chega no Módulo 7.</p></div>',
        "banco": ["pon · ponga", "haz · haga", "ten · tenga", "di · diga", "ven · venga", "ve · vaya", "sal · salga", "sé · sea", "espere", "acérquela", "mezclar", "añadir · agregar", "hornear", "la olla", "el almidón de yuca"],
        "erros": [("pone (imperativo de tú)", "pon"), ("espera (com usted)", "espere"), ("la acerque", "acérquela")],
    },
    # ---------------------------------------------------------------- AULA 7
    {
        "n": 7,
        "titulo": "O tempo, as estações e o clima",
        "lead": "Hace calor, está nublado, llueve. O trio hace frío, está frío, tengo frío. E a «pauta» que em espanhol é «agenda».",
        "entrega": "audio",
        "historia": [
            mc("«Faz calor»:", ["Hace calor.", "Está calor.", "Tiene calor."], 0),
            mc("«Está frio» (o tempo, hoje):", ["Hace frío.", "Está frío.", "Es frío."], 0, "Para o tempo: hace frío. «Está frío» é para coisas: el café está frío."),
            fill("«Está chovendo»: Está ___.", ["lloviendo"]),
            fill("El café está ___ (frio). ¿Me lo calientas?", ["frío", "frio"]),
            fill("«Não tenho tempo»: No tengo ___.", ["tiempo"]),
            match("Ligue as estações:", [["la primavera", "primavera"], ["el verano", "verão"], ["el otoño", "outono"], ["el invierno", "inverno"]]),
            mc("Ouça a Valeria. Como vai estar o tempo em Oaxaca durante o dia?", ["sol e calor, uns 28 graus", "chuva e frio", "nublado e fresco"], 0,
               "«Va a hacer sol y calor durante el día. Unos veintiocho grados.»", audio="Según el pronóstico, va a hacer sol y calor durante el día. Unos veintiocho grados.", voz="cl"),
        ],
        "trabalho": [
            mc("Abrindo uma call com Bogotá: «Como está o tempo aí?»", ["¿Qué tal el clima por allá?", "¿Cómo está el tiempo por ahí?", "¿Qué tiempo está allá?"], 0, "Também: «¿Qué tiempo hace allá?»."),
            mc("«Está muito calor aqui em São Paulo»:", ["Hace mucho calor aquí en São Paulo.", "Está mucho calor aquí en São Paulo.", "Hay mucho calor aquí en São Paulo."], 0),
            mc("«Vamos à pauta» (da reunião):", ["Vamos a la agenda.", "Vamos a la pauta.", "Vamos al orden."], 0, "Em espanhol, «pauta» é diretriz. A pauta da reunião é «agenda» ou «orden del día»."),
            fill("«Estamos a 30 graus»: Estamos a treinta ___.", ["grados"]),
            vf("Em dezembro, é verão no Chile e no Brasil, e inverno no México.", True, "No hemisfério norte, o verão vai de junho a setembro."),
        ],
        "missao": ("O boletim do tempo", "Veja a previsão do tempo da sua cidade para os próximos três dias e grave um boletim de 30 segundos, como se fosse do jornal: hoy hace…, mañana va a…"),
        "prof": ("Os primeiros 30 segundos da call", "Grave os primeiros 30 segundos de uma call com uma equipe de outro país: você pergunta do tempo lá, comenta o tempo aqui e passa para a agenda."),
        "ficha": tabela(["Estrutura", "Exemplos"], [["hace + substantivo", "hace calor · hace frío · hace fresco · hace sol · hace viento · hace buen tiempo"], ["está + adjetivo", "está nublado · está soleado · está despejado"], ["verbos próprios", "llueve · está lloviendo · nieva · va a llover"], ["hay + substantivo", "hay niebla · hay tormenta · hay mucha humedad"], ["temperatura", "estamos a veintiocho grados · hace treinta grados"]])
        + '<div class="card"><p class="k">O trio</p><p style="margin:0"><span class="es">Hace frío</span> (o tempo) · <span class="es">El café está frío</span> (uma coisa) · <span class="es">Tengo frío</span> (uma pessoa).</p></div>',
        "banco": ["¿qué tiempo hace?", "hace calor · frío · fresco", "hace sol · viento", "está nublado", "llueve", "nieva", "hay niebla", "la tormenta", "el pronóstico", "los grados", "la temporada de lluvias", "la primavera · el verano", "el otoño · el invierno", "la agenda (pauta)"],
        "erros": [("está frío (para o tempo)", "hace frío"), ("vamos a la pauta", "vamos a la agenda"), ("hace frío (para uma pessoa)", "tengo frío")],
    },
    # ---------------------------------------------------------------- AULA 8
    {
        "n": 8,
        "titulo": "Mensagens curtas: WhatsApp e e-mail simples",
        "lead": "As convenções que denunciam o português: dois-pontos na saudação, dias e meses com minúscula, «adjunto» e o jajaja.",
        "entrega": "texto",
        "historia": [
            mc("Saudação de e-mail:", ["Hola, Lucía:", "Hola, Lucía,", "Olá, Lucía,"], 0, "Em espanhol, depois da saudação vêm dois-pontos, e o texto começa na linha de baixo."),
            mc("A risada no WhatsApp:", ["jajaja", "kkkk", "rsrsrs"], 0, "Ninguém entende kkkk."),
            mc("«tb» significa:", ["también", "tal vez", "trabajo"], 0),
            mc("A data certa:", ["el martes 1 de diciembre", "el Martes 1 de Diciembre", "Martes, 1 de Diciembre"], 0, "Dias e meses com minúscula."),
            mc("Uma despedida simples para um e-mail:", ["Un saludo,", "Abrazos de saludo,", "Beijos,"], 0),
            order("Monte o pedido do e-mail da Camila:", "Quería reservar la sala de juntas el martes de 10:00 a 11:30.", "O pedido educado do Módulo 3: quería…"),
            match("Ordene as partes do e-mail:", [["1", "el asunto"], ["2", "Hola, Lucía:"], ["3", "Quería… ¿Me podría…?"], ["4", "Un saludo, Camila"]], "Assunto, saudação, corpo, despedida."),
        ],
        "trabalho": [
            corr("Corrija a saudação do e-mail: «Olá, Carlos,».", ["Hola, Carlos:"], "Hola + dois-pontos."),
            mc("«Segue em anexo a proposta»:", ["Te envío adjunta la propuesta.", "Sigue en anexo la propuesta.", "Sigue anexada la propuesta."], 0, "Também: «Adjunto la propuesta»."),
            fill("«Abraços» (despedida): Un ___", ["abrazo"]),
            fill("«Desde já, obrigado» (quando você pede algo): Gracias de ___.", ["antemano"]),
            multi("Marque os erros deste e-mail: «Olá, Diego, Gostaria de confirmar nossa reunião de Segunda-Feira. Segue em anexo a agenda. Abraços, Camila».", ["«Olá» e a vírgula depois do nome", "«Segunda-Feira» com maiúscula", "«Segue em anexo»", "«Abraços»", "assinar com o nome"], [0, 1, 2, 3],
                  "Hola, Diego: · el lunes · te envío adjunta la agenda · Un abrazo. Assinar com o nome está certo."),
        ],
        "missao": ("Um WhatsApp e um e-mail", "Escreva duas mensagens: um WhatsApp para um amigo confirmando o café da Missão da Aula 4, e um e-mail curto para a recepção de um hotel pedindo um quarto para três noites."),
        "prof": ("O e-mail depois da reunião", "Escreva um e-mail de acompanhamento depois de uma reunião com um cliente: assunto, saudação com dois-pontos, três linhas sobre o que foi combinado, um anexo e a despedida."),
        "ficha": tabela(["Parte", "Modelo", "Cuidado"], [["asunto", "Reserva de sala, martes 1 de diciembre", "dia e mês com minúscula"], ["saudação", "Hola, Lucía:", "dois-pontos, não vírgula"], ["corpo", "Quería… ¿Me podría…?", "abrir ¿ e ¡"], ["despedida", "Un saludo, · Saludos, · Gracias de antemano.", "nada de «abraços»: un abrazo"]])
        + '<div class="card"><p class="k">No WhatsApp, entre amigos</p><p style="margin:0"><span class="es">q</span> (que) · <span class="es">xq</span> (porque) · <span class="es">tb</span> (también) · <span class="es">bss</span> (besos) · <span class="es">xfa</span> (por favor) · <span class="es">jajaja</span>. O e-mail formal completo, para clientes e diretores, chega no Módulo 11.</p></div>',
        "banco": ["el asunto", "Hola, …:", "Un saludo", "Saludos", "Un abrazo", "Gracias de antemano", "adjunto", "te envío adjunto…", "jajaja", "q · xq · tb · bss · xfa", "¡buen viaje!", "dale (Argentina)"],
        "erros": [("Hola, Lucía,", "Hola, Lucía:"), ("el Martes 1 de Diciembre", "el martes 1 de diciembre"), ("segue em anexo", "te envío adjunto…")],
    },
    # ---------------------------------------------------------------- AULA 9
    {
        "n": 9,
        "titulo": "Primero, después, luego: organizar ideias",
        "lead": "Os conectores de sequência, antes de e después de + infinitivo, e o grupo de falsos amigos luego, pronto, listo e logo.",
        "historia": [
            mc("«Depois»:", ["luego", "logo", "pronto"], 0, "Luego = depois. O nosso «logo» (em breve) é «pronto» ou «enseguida»."),
            mc("«O relatório está pronto»:", ["El informe está listo.", "El informe está pronto.", "El informe es listo."], 0, "Preparado: listo."),
            mc("«Até logo»:", ["Hasta luego.", "Hasta logo.", "Hasta listo."], 0, "Também: «hasta pronto»."),
            fill("Antes de ___ (salir), tengo que llamar a mi jefe.", ["salir"], "Depois de «antes de», o infinitivo."),
            mc("Para fechar uma sequência:", ["por último", "por primero", "al último"], 0),
            order("Monte o plano da Camila:", "Primero desayunamos, luego vamos a Monte Albán y por último cenamos.", "Início, meio e fim."),
            mc("Ouça a Camila. O que elas vão fazer primeiro no sábado?", ["tomar café da manhã no mercado", "ir a Monte Albán", "visitar Santo Domingo"], 0,
               "«Primero, vamos a desayunar en el mercado.»", audio="Primero, vamos a desayunar en el mercado. Después, vamos a Monte Albán."),
        ],
        "trabalho": [
            fill("«Depois da reunião»: ___ de la reunión.", ["Después", "después"]),
            mc("«Logo te mando» (em breve):", ["Enseguida te lo mando.", "Logo te lo mando.", "Luego te lo mando ya."], 0, "«Logo», em espanhol, é logotipo."),
            mc("«O orçamento está pronto»:", ["El presupuesto está listo.", "El presupuesto está pronto.", "El orzamento está listo."], 0),
            match("Ligue o português ao espanhol:", [["depois", "luego · después"], ["logo (em breve)", "pronto · enseguida"], ["pronto (preparado)", "listo"], ["o logo da empresa", "el logo"]], "O quadro para colar perto do computador."),
            order("Monte a explicação do processo:", "Primero analizamos los datos y después presentamos la propuesta.", "Processo em etapas, com conectores."),
        ],
        "missao": ("O dia de folga ideal", "Grave o roteiro ideal de um dia de folga numa cidade que você ama, usando primero, después, luego, más tarde, por último e pelo menos um «antes de» ou «después de»."),
        "prof": ("O processo da sua área", "Grave como você explicaria o processo de trabalho da sua área numa reunião, em quatro etapas: «Primero analizamos…, después…, luego…, por último…»."),
        "entrega": "audio",
        "ficha": tabela(["Ordem", "Conectores"], [["início", "primero · para empezar"], ["meio", "después · luego · más tarde · entonces"], ["fim", "por último · al final · para terminar"], ["antes e depois de algo", "antes de + infinitivo · después de + infinitivo ou substantivo"]])
        + tabela(["Português", "Espanhol"], [["depois", "luego · después"], ["logo (em breve)", "pronto · enseguida"], ["pronto (preparado)", "listo"], ["cedo", "temprano · pronto"]]),
        "banco": ["primero", "después", "luego", "más tarde", "entonces", "por último", "al final", "antes de…", "después de…", "listo, -a", "pronto", "enseguida", "el logo (logotipo)", "el mezcal"],
        "erros": [("logo te mando", "enseguida te lo mando"), ("el informe está pronto", "el informe está listo"), ("después de que salir", "después de salir")],
    },
    # ---------------------------------------------------------------- AULA 10
    {
        "n": 10,
        "titulo": "Juntando tudo: a Camila recebe quem chega",
        "lead": "Os seis movimentos de uma conversa com alguém novo, com as frases dos quatro módulos da Base.",
        "entrega": "audio",
        "historia": [
            fill("«Há um mês» (contando até agora): desde ___ un mes.", ["hace"]),
            mc("«Te mostro tudo»:", ["Te enseño todo.", "Te muestro todo de.", "Te mostro todo."], 0, "Enseñar é ensinar e também mostrar."),
            match("Ligue cada frase ao módulo em que você a aprendeu:", [["Me llamo Sofía, soy de Lima.", "Módulo 1"], ["Me encanta el barrio.", "Módulo 2"], ["Hay muchos cafés.", "Módulo 3"], ["¿Quedamos a las nueve?", "Módulo 4"]], "A conversa da aula usa toda a Base."),
            mc("Para devolver a pergunta:", ["¿Y tú?", "¿Y a ti?", "¿Y vos tú?"], 0),
            mc("Para dar as boas-vindas à Sofía:", ["¡Bienvenida!", "¡Bienvenido!", "¡Bien llegada!"], 0, "Concorda com a pessoa: bienvenida."),
            match("Ordene os seis movimentos:", [["1", "abrir"], ["2", "apresentar-se"], ["3", "perguntar e devolver"], ["4", "informar"], ["5", "oferecer e combinar"], ["6", "fechar"]], "A estrutura sugerida para o Desafio da Base."),
            mc("Ouça a Sofía. O que ela procura?", ["a recepção", "a cozinha", "a estação de metrô"], 0, "«¿Sabes dónde está la recepción?»", audio="Hola, perdón… ¿sabes dónde está la recepción?", voz="pe"),
        ],
        "trabalho": [
            fill("«Bem-vindo à equipe»: Bienvenido al ___.", ["equipo"]),
            mc("«Te mostro o escritório»:", ["Te enseño la oficina.", "Te muestro el escritorio.", "Te enseño el escritorio."], 0, "«Escritorio» é a mesa; o escritório é «la oficina»."),
            fill("«Se tiver dúvidas, me escreva»: Si tienes dudas, ___.", ["escríbeme", "escribeme"], "Imperativo com tú + pronome colado: escríbeme."),
            order("Monte o convite para o colega novo:", "Si quieres, el lunes te enseño la oficina y tomamos un café.", "Oferecer e combinar."),
            mc("Um colega novo da Espanha chega à sua equipe. Qual frase usa «hay que» para uma regra da empresa?", ["Aquí hay que registrar las horas los viernes.", "Aquí tienes que registrar las horas los viernes, tú.", "Aquí hay registrar las horas los viernes."], 0),
        ],
        "missao": ("Receber alguém novo", "Grave, em até dois minutos, como você receberia uma pessoa nova no seu prédio, na sua academia ou no seu bairro: apresentação, o que há por perto, um convite e um encontro combinado."),
        "prof": ("O colega que chega da Espanha", "Grave a recepção de um colega novo vindo da Espanha para a sua equipe: dê as boas-vindas, apresente-se, explique duas regras da empresa com «hay que» e combine um café para o primeiro dia."),
        "ficha": tabela(["Movimento", "Frases da Base"], [["abrir", "¡Hola! ¿Eres nueva? ¿Qué tal?"], ["apresentar-se", "Me llamo… Soy de… Trabajo en… Soy…"], ["perguntar e devolver", "¿Y tú? ¿De dónde eres? ¿A qué te dedicas?"], ["informar", "Hay… · Está al lado de… · El metro está cerca."], ["oferecer e combinar", "Si quieres, te enseño… · ¿Quedamos a las…?"], ["fechar", "Mucho gusto. · Nos vemos el lunes. · ¡Bienvenida!"]])
        + '<p class="nota">Esta aula prepara o Desafio da Base: os seis movimentos são a estrutura sugerida para a produção oral.</p>',
        "banco": ["¿eres nuevo, -a?", "mi primer día", "desde hace…", "enseñar (mostrar)", "si quieres…", "me voy a…", "¡bienvenido, -a!", "de verdad", "la mochila"],
        "erros": [("te muestro el escritorio", "te enseño la oficina"), ("¡bienvenido! (para uma mulher)", "¡bienvenida!"), ("hace un mes (contando até agora)", "desde hace un mes")],
    },
]
