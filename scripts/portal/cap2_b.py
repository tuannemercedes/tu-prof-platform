"""Capítulo II · Conectar · semanas 19 a 22."""
from base import corr, fill, match, mc, multi, order, vf


def cartao(titulo, linhas):
    corpo = "".join(f'<p style="margin:0 0 4px">{l}</p>' for l in linhas)
    return f'<div class="card" style="margin:10px 0"><p class="k">{titulo}</p><div class="es" style="font-weight:400;font-size:15.5px">{corpo}</div></div>'


S19 = {
    "n": 19, "es": "Un cliente insatisfecho", "pt": "Um cliente insatisfeito: ouvir, assumir, propor.",
    "obj": "Ouvir a reclamação, assumir o que cabe e propor uma solução sem prometer demais.",
    "contexto": "O Lic. Medina, do Grupo Altamira, liga irritado: o sistema não atualizou os preços e a campanha do fim de semana saiu com os preços antigos.",
    "cena": [
        ("Jorge", "Ana, le voy a ser muy sincero: estoy molesto. El sistema no actualizó los precios y la campaña del fin de semana salió con los precios viejos. Perdimos dinero."),
        ("Ana", "Lamento mucho lo ocurrido, Jorge. Entiendo perfectamente su molestia."),
        ("Jorge", "No es la primera vez."),
        ("Ana", "Tiene razón. Ya revisamos qué pasó. Lo que pasó fue que el viernes estábamos actualizando el servidor y la sincronización de precios se detuvo. Nadie lo vio hasta el lunes. Fue un error nuestro."),
        ("Jorge", "¿Y qué van a hacer?"),
        ("Ana", "Lo que vamos a hacer es lo siguiente: desde hoy, tenemos una alerta automática si la sincronización se detiene. Y le propongo una reunión el jueves con su equipo de finanzas para revisar el impacto de la campaña. Lo mantengo informado todos los días hasta entonces."),
        ("Jorge", "Está bien. Espero que no se repita."),
    ],
    "traducao": [
        "Ana, vou ser muito sincero: estou incomodado. O sistema não atualizou os preços e a campanha do fim de semana saiu com os preços antigos. Perdemos dinheiro.",
        "Lamento muito o ocorrido, Jorge. Entendo perfeitamente o seu incômodo.",
        "Não é a primeira vez.",
        "O senhor tem razão. Já verificamos o que aconteceu. O que aconteceu foi que, na sexta, estávamos atualizando o servidor e a sincronização de preços parou. Ninguém viu até segunda. Foi um erro nosso.",
        "E o que vocês vão fazer?",
        "O que vamos fazer é o seguinte: a partir de hoje, temos um alerta automático se a sincronização parar. E proponho uma reunião na quinta com a sua equipe de finanças para revisar o impacto da campanha. Mantenho o senhor informado todos os dias até lá.",
        "Está bem. Espero que não se repita.",
    ],
    "repare": [
        "Jorge e Ana se tratam por tú, mas hoje, incomodado, o Jorge volta ao usted. É um sinal de distância, e a Ana o acompanha no usted até a relação se recuperar.",
        "A Ana não interrompeu, não se defendeu e não culpou o sistema: escutou, assumiu o erro, explicou em duas frases e propôs algo concreto. E não prometeu o que não podia cumprir.",
    ],
    "expr": [
        ("Lamento mucho lo ocurrido.", "Mostra empatia sem entrar em detalhes ainda."),
        ("Entiendo perfectamente su molestia.", "«Molestia» é incômodo, irritação. Reconhecer o sentimento acalma."),
        ("Lo que pasó fue que…", "Para explicar os fatos: o cenário no imperfecto (estábamos actualizando), o fato no indefinido (se detuvo)."),
        ("Lo que vamos a hacer es lo siguiente:", "Anuncia o plano e dá segurança."),
        ("Le propongo una reunión el jueves.", "Uma ação concreta, com data."),
        ("Lo mantengo informado.", "O compromisso de continuar presente. «La mantengo informada», para uma mulher."),
    ],
    "erros": [
        ("Pedimos desculpas por el transtorno", "Le pedimos disculpas por las molestias", "«Trastorno» se usa muito para distúrbio de saúde. Para incômodo: «molestias», «inconvenientes»."),
        ("El sistema caía y no lo vimos", "El sistema se cayó y no lo vimos", "A queda é um fato pontual: indefinido. O imperfecto fica para o cenário."),
        ("No es culpa nuestra", "Vamos a revisar qué falló de nuestro lado", "Começar se defendendo piora a conversa. Primeiro escute e investigue."),
    ],
    "encontro": "Pense numa reclamação que você recebeu no trabalho. Como responderia hoje, com os quatro passos: escutar, assumir, explicar, propor?",
    "chave": "Módulo 6 · Descrever como era (imperfecto e indefinido).",
    "extra": "Leia uma resposta pública de empresa a uma crise e anote as fórmulas de desculpa.",
    "ex": [
        {"titulo": "Na cena", "sub": "A reclamação do Grupo Altamira.", "itens": [
            mc("Ouça o Jorge. O que deu errado?", ["a campanha saiu com os preços antigos", "o envio atrasou", "a fatura veio errada"], 0,
               "«La campaña del fin de semana salió con los precios viejos.»", audio="El sistema no actualizó los precios y la campaña del fin de semana salió con los precios viejos. Perdimos dinero.", voz="mx2"),
            mc("Ouça a Ana. O que aconteceu, segundo ela?", ["estavam atualizando o servidor e a sincronização parou", "o cliente mandou os preços errados", "a internet caiu no fim de semana"], 0,
               "«Estábamos actualizando el servidor y la sincronización de precios se detuvo.»", audio="Lo que pasó fue que el viernes estábamos actualizando el servidor y la sincronización de precios se detuvo."),
            multi("O que a Ana propõe?", ["um alerta automático a partir de hoje", "uma reunião na quinta com a equipe de finanças", "devolver todo o dinheiro da campanha", "trocar de sistema"], [0, 1], "Ela não promete o que não pode cumprir."),
        ]},
        {"titulo": "As expressões", "sub": "Escutar, assumir, explicar, propor.", "itens": [
            match("Ligue cada passo à frase:", [["escutar", "Entiendo perfectamente su molestia."], ["assumir", "Fue un error nuestro."], ["explicar", "Lo que pasó fue que…"], ["propor", "Le propongo una reunión el jueves."]]),
            fill("Complete (cenário): «El viernes ___ actualizando el servidor…» (estar, nós)", ["estábamos"], "O cenário no imperfecto."),
            fill("Complete (fato): «…y la sincronización se ___.» (detener)", ["detuvo"], "O fato no indefinido."),
            fill("Para uma cliente: «La mantengo ___.»", ["informada"]),
        ]},
        {"titulo": "Os erros do brasileiro", "sub": "Escreva a frase como um nativo diria.", "itens": [
            corr("Pedimos desculpas por el transtorno.", ["Le pedimos disculpas por las molestias.", "Pedimos disculpas por las molestias.", "Le pedimos disculpas por los inconvenientes."], "Molestias, inconvenientes."),
            corr("El sistema caía el viernes y nadie lo vio.", ["El sistema se cayó el viernes y nadie lo vio."], "Fato pontual: se cayó."),
            mc("O cliente diz que o atraso foi culpa da sua empresa. Qual é a melhor primeira resposta?", ["Lamento mucho lo ocurrido. Vamos a revisar qué falló de nuestro lado.", "No es culpa nuestra, fue el proveedor.", "Eso no es verdad."], 0),
        ]},
    ],
    "missao": ("Responder a uma reclamação",
               "Responda por escrito a uma reclamação, real (sem dados sigilosos) ou esta: «El pedido llegó con tres días de retraso y sin factura». Siga os quatro passos: escutar, assumir, explicar e propor, sem prometer demais.",
               "texto"),
}

S20 = {
    "n": 20, "es": "El correo profesional", "pt": "O e-mail profissional: objetivo na primeira linha.",
    "obj": "Escrever um e-mail claro, com objetivo na primeira linha, tom adequado e fecho correto.",
    "contexto": "Dois e-mails da Ana lado a lado: um para o Jorge (formal, México) e outro para o Martín (próximo, Argentina).",
    "cena_html": "<h2>Os dois e-mails<small>A mesma estrutura, dois registros.</small></h2>"
    + cartao("Correo 1 · para o Jorge, com usted", ["<b>Asunto:</b> Propuesta ajustada · Grupo Altamira", "Estimado Jorge:", "Le escribo para enviarle la propuesta ajustada que acordamos el martes. Adjunto encontrará el documento con los nuevos plazos.", "Quedo atenta a sus comentarios.", "Saludos cordiales,", "Ana Ribeiro"])
    + cartao("Correo 2 · para o Martín, com tú", ["<b>Asunto:</b> Números de marzo", "Hola, Martín:", "Te escribo para mandarte los números de marzo. Te adjunto el informe.", "Si tienes alguna duda, me avisas.", "Un saludo,", "Ana"]),
    "repare": [
        "Os dois e-mails têm a mesma estrutura: saudação, objetivo na primeira linha, o anexo, uma frase de fechamento e a despedida. O que muda é o registro: com o Jorge, usted e «Estimado»; com o Martín, tú e «Hola».",
        "O assunto diz exatamente do que trata o e-mail. Com um bom assunto, o seu e-mail é aberto antes.",
    ],
    "expr": [
        ("Estimado Jorge: · Hola, Martín:", "Depois da saudação, dois-pontos. «Estimado/a» para o formal; «Hola» para o próximo."),
        ("Te escribo para… · Le escribo para…", "O objetivo na primeira linha. Se o leitor só ler uma frase, que seja esta."),
        ("Te adjunto el informe. · Adjunto encontrarás…", "As duas formas estão certas."),
        ("Quedo atenta a tus comentarios.", "A mesma fórmula das ligações, agora por escrito."),
        ("Saludos cordiales, · Un saludo,", "«Saludos cordiales», mais formal; «Un saludo», mais próximo. «Atentamente», muito formal, para cartas e documentos."),
        ("Quedo a tu disposición para cualquier duda.", "Um fecho cordial que convida a responder."),
    ],
    "erros": [
        ("Prezado señor", "Estimado señor", "«Prezado» não existe em espanhol."),
        ("Segue anexo el archivo", "Te adjunto el archivo · Adjunto encontrarás", "O «segue anexo» é uma das marcas mais claras de tradução do português."),
        ("Hola Jorge, (vírgula) · Att.", "Hola, Jorge: · despedida por extenso", "O nome entre vírgula e dois-pontos. E nada de «Att.»: a despedida vem por extenso."),
    ],
    "encontro": "Separe três e-mails que você escreveu esta semana, em português ou espanhol, sem dados confidenciais. No encontro, vamos reescrevê-los juntos.",
    "chave": "Módulo 11 · Registro formal.",
    "extra": "No Acervo: 10 modelos de e-mail (pedido, cobrança gentil, resumo, agradecimento).",
    "ex": [
        {"titulo": "Os dois e-mails", "sub": "Leia os e-mails no alto da página.", "itens": [
            mc("O que muda entre o e-mail para o Jorge e o para o Martín?", ["o registro: usted e «Estimado» × tú e «Hola»", "a estrutura do e-mail", "o idioma"], 0),
            mc("Onde a Ana diz o objetivo do e-mail?", ["na primeira linha", "no assunto e no fim", "só no anexo"], 0),
            vf("No e-mail para o Martín, a Ana usa «Atentamente» na despedida.", False, "«Un saludo». «Atentamente» é muito formal, para cartas e documentos."),
        ]},
        {"titulo": "As expressões", "sub": "Assunto, saudação, objetivo, conteúdo, fecho, despedida.", "itens": [
            match("Ordene as partes do e-mail:", [["1", "Asunto: Propuesta ajustada"], ["2", "Estimado Jorge:"], ["3", "Le escribo para…"], ["4", "Adjunto encontrará…"], ["5", "Quedo atenta a sus comentarios."], ["6", "Saludos cordiales,"]]),
            fill("Complete o objetivo: «Le ___ para confirmar la reunión del jueves.»", ["escribo"]),
            mc("Para uma diretora de banco que você não conhece:", ["Estimada señora Rojas:", "Querida señora Rojas,", "Hola Rojas,"], 0),
            order("Monte o fecho do e-mail:", "Quedo a su disposición para cualquier duda. Saludos cordiales,", "Fecho cordial + despedida formal."),
        ]},
        {"titulo": "Os erros do brasileiro", "sub": "Corrija este e-mail, parte por parte.", "itens": [
            corr("Prezado Jorge,", ["Estimado Jorge:"], "Estimado + dois-pontos."),
            corr("Segue anexo la propuesta.", ["Le adjunto la propuesta.", "Adjunto encontrará la propuesta.", "Te adjunto la propuesta.", "Adjunto la propuesta."], "Nada de «segue anexo»."),
            mc("O e-mail termina com «Att., Ana». Como fica em espanhol?", ["Saludos cordiales, Ana", "Att., Ana", "Atenciosamente, Ana"], 0, "A despedida vem por extenso."),
        ]},
    ],
    "missao": ("Três e-mails reescritos",
               "Reescreva em espanhol três e-mails reais do seu trabalho (sem dados sigilosos), com objetivo na primeira linha, o registro certo para cada destinatário, saudação com dois-pontos e despedida por extenso. Cole os três aqui. Se algum puder ser enviado de verdade, envie!",
               "texto"),
}

S21 = {
    "n": 21, "es": "Mensajes rápidos", "pt": "Mensagens rápidas: o chat do trabalho.",
    "obj": "Pedir, acompanhar e responder por chat (WhatsApp, Slack, Teams) com tom profissional e próximo.",
    "contexto": "Uma manhã de mensagens entre a Ana, a Francisca e o Martín: um pedido, um acompanhamento de pendência e uma mudança de horário.",
    "cena_html": "<h2>Três chats de uma manhã<small>Curto, amável e claro.</small></h2>"
    + cartao("Chat 1 · Ana e Francisca", ["<b>Ana:</b> Hola, Francisca, ¿me ayudas con algo rápido? Necesito el número de seguimiento del envío de abril.", "<b>Francisca:</b> Claro, te lo mando en cinco minutos.", "<b>Ana:</b> ¡Gracias!"])
    + cartao("Chat 2 · Ana e Martín", ["<b>Ana:</b> Hola, Martín. Te escribo para hacerle seguimiento al contrato. ¿Cómo vamos con la firma? Sin apuro, solo para organizarme.", "<b>Martín:</b> Hola, Ana. Legal lo está revisando, te aviso apenas tenga noticias.", "<b>Ana:</b> Perfecto, quedamos así. ¡Gracias!"])
    + cartao("Chat 3 · Francisca e Ana", ["<b>Francisca:</b> Ana, mañana no puedo a las diez, ¿te va bien a las once?", "<b>Ana:</b> Dale, a las once. 👍"]),
    "repare": [
        "Mensagens curtas, mas nunca secas: um «hola», um «gracias», um «sin apuro». Com o Martín, a Ana pediu uma resposta sem pressionar. Com a Francisca, que já é próxima, um «dale» basta.",
        "Na América Latina, <b>apenas</b> também quer dizer «assim que». Na Espanha se diz mais «en cuanto tenga noticias».",
    ],
    "expr": [
        ("¿Me ayudas con algo rápido?", "Avisa que é um pedido pequeno: a pessoa responde mais rápido."),
        ("Te escribo para hacerle seguimiento al contrato.", "«Hacer seguimiento» é acompanhar um tema pendente."),
        ("¿Cómo vamos con la firma?", "Pergunta por uma pendência sem acusar. «Vamos» inclui os dois."),
        ("Sin apuro.", "Tira a pressão, e a pessoa responde antes. Na Espanha: «sin prisa»."),
        ("Te aviso apenas tenga noticias.", "«Apenas» = assim que, na América Latina."),
        ("Perfecto, quedamos así. Gracias.", "Fecha a conversa com o acordo claro."),
    ],
    "erros": [
        ("Cobrar al proveedor la respuesta", "Hacerle seguimiento al proveedor", "Em espanhol, «cobrar» é cobrar dinheiro. Para cobrar uma resposta: «hacer seguimiento», «recordarle»."),
        ("Ok, combinado", "Perfecto, quedamos así", "«Combinado» não se usa assim. «Quedamos así», «de acuerdo» ou, na Argentina, «dale»."),
        ("kkkk", "jaja", "«kkk» não significa nada para um hispano."),
    ],
    "encontro": "Olhe as suas mensagens de trabalho de hoje. Como ficariam em espanhol? Escreva as suas respostas rápidas favoritas para ter no celular.",
    "chave": "Módulo 4 · Planos e mensagens.",
    "extra": "Monte a sua lista de respostas rápidas para o celular.",
    "ex": [
        {"titulo": "Os três chats", "sub": "Leia as mensagens no alto da página.", "itens": [
            mc("No chat 2, como a Ana pede uma resposta sem pressionar o Martín?", ["«Sin apuro, solo para organizarme.»", "«Necesito la firma hoy.»", "«¿Y la firma?»"], 0),
            mc("O que o Martín quer dizer com «te aviso apenas tenga noticias»?", ["que avisa assim que tiver notícias", "que mal tem notícias", "que só avisa se tiver notícias ruins"], 0, "Na América Latina, «apenas» = assim que."),
            mc("Por que, no chat 3, um «dale» basta?", ["porque a Ana e a Francisca já são próximas", "porque é uma mensagem formal", "porque a Francisca é argentina"], 0),
        ]},
        {"titulo": "As expressões", "sub": "Pedir, acompanhar, confirmar.", "itens": [
            match("Classifique o tom de cada mensagem:", [["¿Y el informe?", "seca"], ["Hola, ¿cómo vamos con el informe? Sin apuro.", "adequada"], ["Hola!!! Perdón por molestarte otra vez, sé que estás ocupadísima, pero si puedes, cuando puedas…", "exagerada"]], "O termômetro de tom do encontro."),
            fill("Complete: «Te escribo para hacerle ___ al pedido de abril.»", ["seguimiento"]),
            order("Monte o pedido rápido:", "Hola, ¿me ayudas con algo rápido? Necesito el número del pedido.", "Avisar que é rápido e dizer o que precisa."),
            fill("Na Espanha: «Sin ___.» (sem pressa)", ["prisa"]),
        ]},
        {"titulo": "Os erros do brasileiro", "sub": "Escreva a mensagem como um nativo escreveria.", "itens": [
            corr("Voy a cobrar al proveedor la respuesta.", ["Voy a hacerle seguimiento al proveedor.", "Le voy a hacer seguimiento al proveedor.", "Voy a recordarle al proveedor la respuesta."], "Cobrar é dinheiro."),
            corr("Ok, combinado, a las once.", ["Perfecto, quedamos así, a las once.", "De acuerdo, a las once.", "Dale, a las once.", "Perfecto, a las once."], "Quedamos así, de acuerdo, dale."),
            mc("A risada escrita num chat com um colega chileno:", ["jaja", "kkkk", "rsrs"], 0),
        ]},
    ],
    "missao": ("Uma semana de chat em espanhol",
               "Durante uma semana, escreva as suas mensagens de trabalho em espanhol (reais ou no grupo da turma). No fim, escreva aqui as três frases que você mais usou e uma mensagem que você reescreveu para ficar menos seca.",
               "texto"),
}

S22 = {
    "n": 22, "es": "Almuerzo de negocios", "pt": "Almoço de negócios: a relação fora da reunião.",
    "obj": "Pedir, conversar e conduzir uma refeição com cliente com naturalidade.",
    "contexto": "O Lic. Medina leva a Ana a um restaurante na Cidade do México: o cardápio, a conversa pessoal, o negócio no fim e a disputa educada pela conta.",
    "cena": [
        ("Jorge", "Ana, bienvenida a México. Este lugar es de mis favoritos."),
        ("Ana", "¡Qué bonito! Muchas gracias por la invitación. ¿Qué me recomiendas?"),
        ("Jorge", "El mole es muy bueno. Y para empezar, ¿pedimos algo para compartir? Unas quesadillas."),
        ("Mesero", "Buenas tardes. ¿Ya saben qué van a pedir?"),
        ("Ana", "Para mí, el mole, por favor. Y un agua de jamaica."),
        ("Jorge", "¿Y tú de dónde eres originalmente? ¿De São Paulo?"),
        ("Ana", "No, soy de Recife, en el noreste, pero vivo en São Paulo desde hace diez años. ¿Y tú, siempre viviste en la Ciudad de México?"),
        ("Jorge", "Bueno, Ana, y sobre lo de abril…"),
        ("Ana", "Sí, te cuento cómo vamos… Ah, y la cuenta: esta vez invito yo."),
        ("Jorge", "De ninguna manera, estás en mi país. La próxima, en São Paulo, invitas tú."),
        ("Ana", "Trato hecho. Muchas gracias, estuvo delicioso."),
    ],
    "traducao": [
        "Ana, bem-vinda ao México. Este lugar é um dos meus favoritos.",
        "Que bonito! Muito obrigada pelo convite. O que você me recomenda?",
        "O mole é muito bom. E para começar, pedimos algo para dividir? Umas quesadillas.",
        "Boa tarde. Já sabem o que vão pedir?",
        "Para mim, o mole, por favor. E uma água de jamaica.",
        "E você é de onde, originalmente? De São Paulo?",
        "Não, sou de Recife, no Nordeste, mas moro em São Paulo há dez anos. E você, sempre morou na Cidade do México?",
        "Bem, Ana, e sobre aquilo de abril…",
        "Sim, vou te contar como estamos… Ah, e a conta: desta vez, eu convido.",
        "De jeito nenhum, você está no meu país. Na próxima, em São Paulo, você convida.",
        "Combinado. Muito obrigada, estava delicioso.",
    ],
    "repare": [
        "A ordem: primeiro a comida, depois a vida pessoal e, só no fim, o trabalho. E a conta: a Ana ofereceu pagar, o Jorge não aceitou e ficou para a próxima. É assim em muitos países.",
        "O mole é um molho tradicional mexicano; a água de jamaica, uma bebida de flor de hibisco. Pedir o típico mostra interesse pela cultura do outro.",
    ],
    "expr": [
        ("¿Qué me recomiendas?", "A melhor pergunta para começar: o anfitrião se sente valorizado."),
        ("Para mí, el pescado, por favor.", "O jeito mais natural de pedir. Também: «¿Me trae…, por favor?»."),
        ("¿Pedimos algo para compartir?", "Dividir pratos cria proximidade."),
        ("¿Y tú de dónde eres originalmente?", "Uma pergunta pessoal segura: abre conversa sobre cidades, família e viagens."),
        ("La cuenta, por favor.", "Para pedir a conta ao garçom."),
        ("Esta vez invito yo.", "À mesa, «invitar» é pagar pelo outro."),
    ],
    "erros": [
        ("Un suco de naranja", "Un jugo de naranja (ES: un zumo)", "«Suco» não existe. Na América Latina, «jugo»; na Espanha, «zumo»."),
        ("¡Garçom!", "Mesero (MX) · Mozo (AR) · Camarero (ES)", "Cada país tem a sua palavra. Para chamar, um gesto e «disculpe» ou «por favor»."),
        ("Quiero un café (seco, ao garçom)", "¿Me trae un café, por favor?", "«Quiero», sem «por favor», pode soar ríspido."),
    ],
    "encontro": "Pense em três temas pessoais de que você gosta de falar (a sua cidade, uma viagem, a comida) e em duas perguntas para fazer a um cliente num almoço.",
    "chave": "Módulo 3 · Resolver o dia a dia (restaurante).",
    "extra": "La casa de las flores: uma cena de jantar em família. Observe as fórmulas de cortesia mexicanas.",
    "ex": [
        {"titulo": "Na cena", "sub": "Um almoço na Cidade do México.", "itens": [
            mc("Ouça. O que o Jorge recomenda?", ["o mole, e quesadillas para dividir", "o peixe e uma salada", "tacos e cerveja"], 0,
               "«El mole es muy bueno… ¿pedimos algo para compartir? Unas quesadillas.»", audio="El mole es muy bueno. Y para empezar, ¿pedimos algo para compartir? Unas quesadillas.", voz="mx2"),
            mc("Ouça a Ana. De onde ela é?", ["de Recife, mas mora em São Paulo há dez anos", "de São Paulo", "de Recife, e mora lá"], 0,
               audio="No, soy de Recife, en el noreste, pero vivo en São Paulo desde hace diez años."),
            mc("Quem paga a conta?", ["o Jorge: ela está no país dele; na próxima, em São Paulo, paga a Ana", "a Ana", "dividem a conta"], 0),
        ]},
        {"titulo": "As expressões", "sub": "Comida, vida, negócio, conta.", "itens": [
            fill("Complete: «¿Qué me ___?» (recomendar, tú)", ["recomiendas"]),
            match("Ligue o garçom ao país:", [["mesero", "México"], ["mozo", "Argentina"], ["camarero", "Espanha"]]),
            order("Monte o pedido:", "Para mí, el pescado y un jugo de naranja, por favor.", "Pedido natural e educado."),
            mc("Num almoço com cliente, quando entrar no assunto de negócios?", ["no fim, depois da comida e da conversa pessoal", "logo ao sentar", "nunca"], 0),
        ]},
        {"titulo": "Os erros do brasileiro", "sub": "Escreva a frase como um nativo diria.", "itens": [
            corr("Un suco de naranja, por favor.", ["Un jugo de naranja, por favor.", "Un zumo de naranja, por favor."], "Jugo (América Latina) ou zumo (Espanha)."),
            corr("Quiero un café.", ["¿Me trae un café, por favor?", "Un café, por favor.", "Me trae un café, por favor."], "Com «por favor», em pergunta."),
            mc("Você convidou o cliente e quer pagar. O que dizer?", ["Esta vez invito yo.", "Esta vez convido yo.", "Esta vez pago a usted."], 0),
        ]},
    ],
    "missao": ("Um almoço de networking",
               "Grave a simulação de um almoço com um cliente (2 a 3 minutos, você fazendo os dois papéis ou com um colega): pedir, uma pergunta pessoal, a transição para o negócio e a conta.\n\nQuando o UZUS estiver disponível para a turma, faça também a simulação de networking num almoço.",
               "audio"),
}

S23 = {
    "n": 23, "es": "Contar un caso para conectar", "pt": "Contar um caso: a história que aproxima.",
    "obj": "Contar uma história de trabalho com cenário, virada, solução e aprendizado, em 2 minutos.",
    "contexto": "Num café em Madri, a Lucía pergunta à Ana qual foi o dia mais difícil dela na Vértice.",
    "cena": [
        ("Lucía", "¿Y cuál fue el día más difícil que tuviste en Vértice?"),
        ("Ana", "Te cuento algo que me pasó el año pasado. Resulta que estábamos a un día del lanzamiento en México. Era viernes, eran las seis de la tarde y todo el equipo estaba celebrando."),
        ("Ana", "De repente, me llamó Jorge: el sistema no mostraba los precios. Nadie sabía qué pasaba. Llamé al equipo técnico, pedimos pizza y nos quedamos hasta las dos de la mañana."),
        ("Ana", "Al final, encontramos el error: era un número mal escrito en una tabla. Lanzamos a tiempo. Lo que aprendí es que el último día siempre necesita un plan B."),
        ("Lucía", "¡Qué historia! Me recuerda algo que nos pasó en Madrid…"),
    ],
    "traducao": [
        "E qual foi o dia mais difícil que você teve na Vértice?",
        "Vou te contar uma coisa que aconteceu comigo no ano passado. Acontece que estávamos a um dia do lançamento no México. Era sexta, eram seis da tarde e a equipe toda estava comemorando.",
        "De repente, o Jorge me ligou: o sistema não mostrava os preços. Ninguém sabia o que estava acontecendo. Liguei para a equipe técnica, pedimos pizza e ficamos até as duas da manhã.",
        "No fim, encontramos o erro: era um número digitado errado numa tabela. Lançamos a tempo. O que eu aprendi é que o último dia sempre precisa de um plano B.",
        "Que história! Me lembra uma coisa que aconteceu com a gente em Madri…",
    ],
    "repare": [
        "A história da Ana tem quatro partes: um cenário («estábamos a un día del lanzamiento»), uma virada («de repente, me llamó Jorge»), uma solução e um aprendizado. E o mais importante: fez a Lucía contar a dela. Isso é conectar.",
        "Os verbos: o cenário vai no imperfecto (estábamos, era, estaba); o que aconteceu, no indefinido (me llamó, encontramos, lanzamos).",
    ],
    "expr": [
        ("Te cuento algo que me pasó…", "Uma entrada natural que anuncia uma história."),
        ("Resulta que…", "Muito usada para começar o relato. É o «aconteceu que…» do português."),
        ("Estábamos en plena reunión cuando…", "«En plena reunión», «en pleno lanzamiento»: no meio de algo importante."),
        ("De repente, …", "Marca a virada. Faça uma pequena pausa antes de dizer."),
        ("Al final, …", "Leva à solução."),
        ("Lo que aprendí es que…", "O fecho que transforma uma anedota num caso profissional."),
    ],
    "erros": [
        ("Estuve en una reunión cuando llamó", "Estaba en una reunión cuando llamó", "A reunião é o cenário: imperfecto. A ligação é o fato que interrompe: indefinido."),
        ("Daí, el cliente…", "Entonces, el cliente… · Y ahí el cliente…", "O nosso «daí» não existe em espanhol. Use «entonces», «y ahí» ou «después»."),
        ("Contar tudo no presente", "Imperfecto para o cenário, indefinido para os fatos", "Fugir para o presente é uma estratégia comum de quem está inseguro. Às vezes funciona, mas o caso perde clareza."),
    ],
    "encontro": "Escolha um caso do seu trabalho (um problema que resolveu, um cliente difícil, um dia que não esquece) e organize nas quatro partes. Pense também na conversa do seu Marco II, daqui a duas semanas.",
    "chave": "Módulos 5 e 6 · Contar no passado e descrever como era.",
    "extra": "Radio Ambulante: um episódio curto. Repare como o narrador monta o cenário e anuncia a virada.",
    "ex": [
        {"titulo": "Na cena", "sub": "O dia mais difícil da Ana.", "itens": [
            mc("Ouça. Onde estava a equipe quando o Jorge ligou?", ["comemorando, a um dia do lançamento", "numa reunião com o cliente", "em casa, no fim de semana"], 0,
               audio="Resulta que estábamos a un día del lanzamiento en México. Era viernes, eran las seis de la tarde y todo el equipo estaba celebrando."),
            mc("Ouça. Qual era o erro?", ["um número digitado errado numa tabela", "o servidor tinha caído", "faltava um produto no estoque"], 0,
               audio="Al final, encontramos el error: era un número mal escrito en una tabla. Lanzamos a tiempo."),
            mc("O que a Lucía faz quando a Ana termina?", ["conta uma história parecida", "muda de assunto", "pergunta pelo preço"], 0, "«Me recuerda algo que nos pasó en Madrid…» Isso é conectar."),
        ]},
        {"titulo": "As expressões", "sub": "Cenário, virada, solução, aprendizado.", "itens": [
            match("Ligue cada parte à frase da Ana:", [["cenário", "Estábamos a un día del lanzamiento."], ["virada", "De repente, me llamó Jorge."], ["solução", "Al final, encontramos el error."], ["aprendizado", "Lo que aprendí es que…"]]),
            fill("Cenário: «Todo el equipo ___ celebrando.» (estar)", ["estaba"], "O cenário no imperfecto."),
            fill("Fato: «De repente, me ___ Jorge.» (llamar)", ["llamó"], "O fato que interrompe, no indefinido."),
            order("Monte a abertura da história:", "Te cuento algo que me pasó el año pasado.", "Anuncia uma história."),
        ]},
        {"titulo": "Os erros do brasileiro", "sub": "Escreva a frase como um nativo diria.", "itens": [
            corr("Estuve en una reunión cuando llamó el cliente.", ["Estaba en una reunión cuando llamó el cliente."], "Cenário no imperfecto."),
            corr("Daí, el cliente cambió de idea.", ["Entonces, el cliente cambió de idea.", "Y ahí el cliente cambió de idea.", "Después, el cliente cambió de idea.", "Entonces el cliente cambió de idea."], "Entonces, y ahí, después."),
            mc("Qual frase fecha bem um caso profissional?", ["Lo que aprendí es que siempre hay que tener un plan B.", "Y eso fue todo.", "Bueno, nada más."], 0),
        ]},
    ],
    "missao": ("Um caso em dois minutos",
               "Grave o seu caso de trabalho em até 2 minutos, nas quatro partes: cenário (imperfecto), virada, solução e aprendizado. Depois, conte a mesma história no Club Tu Prof desta semana.",
               "audio"),
}
