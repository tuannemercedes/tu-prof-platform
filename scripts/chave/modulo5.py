"""Espanhol Chave · Módulo 5 · Contar o que aconteceu (roteiro de 28/11/2026).
Abre a Ampliação: a professora explica metade em espanhol."""
from base import checklist, corr, fill, mc, missao, montar_aula, multi, semaforo, video
from gerar import audio, pagina_exercicios, pagina_livre, tabela
from modulo5_a import AULAS_A
from modulo5_b import AULAS_B

R = "Espanhol Chave · Módulo 5"
AULAS = AULAS_A + AULAS_B


def pronuncia():
    secoes = [{"titulo": "D suave, B e V", "sub": "Use o botão Ouvir em cada exercício.", "itens": [
        mc("Ouça. Como soa o D de «trabajado»?", ["suave, a língua encosta de leve nos dentes", "duro, como em «dado»", "como «dj»"], 0, "Entre vogais, o D fica suave.", audio="trabajado", embaralhar=False),
        mc("No começo da frase, como em «¿Dónde?», o D é:", ["firme, como em português", "suave", "mudo"], 0, "Firme no começo e depois de N e L: dónde, cuando, el día."),
        mc("Ouça. Qual você ouviu?", ["día", "djía"], 0, "O D nunca vira o «dj» de muitas regiões do Brasil.", audio="día", embaralhar=False),
        mc("Ouça. Qual você ouviu?", ["tarde", "tardji"], 0, audio="Buenas tardes.", embaralhar=False),
        mc("No fim da palavra («verdad», «usted»), o D:", ["fica muito leve e quase desaparece na América", "ganha uma vogal: «verdadji»", "soa como T"], 0),
        mc("Em espanhol, B e V:", ["soam igual", "soam como em português", "o V tem o dente no lábio"], 0, "Não existe o V do português."),
        mc("Ouça. Como soa o V de «Valeria»?", ["como o nosso B", "com o dente no lábio, como em português"], 0, "No começo da frase e depois de M ou N, B e V soam como o nosso B.", audio="Valeria vive en Valparaíso.", voz="cl", embaralhar=False),
        multi("Marque as palavras em que o D fica suave (entre vogais):", ["nada", "todo", "dónde", "comido"], [0, 1, 3], "«Dónde» começa com D: firme."),
        mc("Por que nativos às vezes trocam B e V na escrita?", ["porque na fala os dois são iguais", "porque é uma regra nova", "porque o V é mudo"], 0),
        mc("Ouça a frase do desafio. Em «ha trabajado todo el día», o D de «trabajado» e o de «todo» são:", ["suaves", "duros", "mudos"], 0,
           audio="La verdad, Valeria ha trabajado todo el día en la ciudad y ha vuelto a casa a las nueve.", voz="cl", embaralhar=False),
    ]}]
    url, total = pagina_exercicios("m5/pronuncia-exercicios.html", "Módulo 5 · Pronúncia em Foco", "D suave, B e V", "Os sons que entregam o sotaque. Dez exercícios de escuta e o desafio no fim: grave «La verdad, Valeria ha trabajado todo el día en la ciudad y ha vuelto a casa a las nueve» três vezes e escolha a melhor.", secoes, R)
    return {"titulo": "Pronúncia em Foco · D suave, B e V", "itens": [video("Vídeo · D suave, B e V"), {"tipo": "html", "titulo": f"Exercícios de escuta ({total})", "url": url, "exercicios": total}]}


def aprender():
    url = pagina_livre("m5/aprender-a-aprender.html", "Módulo 5 · Aprender a Aprender", "O platô e a falta de tempo", "Como seguir avançando quando parece que nada avança e a agenda está cheia.",
        '<div class="card"><p style="margin:0">Na Base, cada semana trazia algo novo e a evolução era visível. Na Ampliação, você já se vira, os erros ficam mais sutis e parece que nada avança. Isso tem nome: o platô do intermediário. Não é sinal de que você parou; é o momento em que o progresso fica menos visível.</p></div>'
        + tabela(["Estratégia", "Como", "Por quê"], [
            ["Micro-sessões", "Três momentos fixos de 15 minutos na semana, marcados na agenda como reunião", "Quinze minutos todos os dias valem mais que duas horas no domingo"],
            ["Metas situacionais", "Em vez de «melhorar o espanhol»: «contar o meu fim de semana na call de segunda com Bogotá»", "No fim do mês, você sabe se conseguiu"],
            ["Comparar gravações", "Ouvir a Missão do Módulo 1 e depois a da Aula 7 deste módulo", "A diferença que você não sente no dia a dia aparece na hora"],
        ])
        + '<div class="card"><p class="k">Exemplo de semana</p><p style="margin:0">segunda 7h40, 15 min de vídeo · quarta 12h30, cartas da plataforma · sexta 18h, gravar a Missão Chave.</p></div>'
        + '<div class="missao"><p class="k">Missão Chave · esta semana</p><h3>A meta do mês</h3><p style="margin:0">Defina uma meta situacional para este mês, marque três micro-sessões na sua agenda e poste a sua meta na comunidade. No fim do mês, conte lá se conseguiu.</p></div>', R)
    return {"titulo": "Aprender a Aprender · O platô e a falta de tempo", "itens": [video("Vídeo · O platô do intermediário"), {"tipo": "html", "titulo": "O platô e a falta de tempo", "url": url}]}


def imersao():
    trecho = "Hola, soy Javier. Vivo en Madrid, en Malasaña. Aquí comemos tarde, entre las dos y las cuatro, y cenamos después de las nueve. Al mediodía pedimos el menú del día y, después del trabajo, quedamos para tomar unas tapas. ¿Habéis estado alguna vez en Madrid? Vale, pues os espero."
    secoes = [{"titulo": "Espanha: o país do Javier", "sub": "Ouça o Javier no alto da página antes de responder.", "itens": [
        mc("Segundo o Javier, a que horas se almoça em Madri?", ["entre as duas e as quatro", "ao meio-dia em ponto", "às onze"], 0),
        mc("E o jantar?", ["depois das nove da noite", "às seis", "às sete"], 0),
        mc("«El menú del día» é:", ["o prato do dia com preço fechado no almoço", "o cardápio do jantar", "o café da manhã"], 0),
        mc("«Quedar para tomar unas tapas»:", ["combinar de sair para comer petiscos", "ficar em casa", "pedir comida"], 0),
        mc("Na Espanha, «el ordenador» é:", ["o computador", "o chefe", "o organizador"], 0, "Na América: la computadora."),
        mc("«El móvil» e «el coche» são:", ["o celular e o carro", "o móvel e a cozinha", "o motor e o carro"], 0, "Na América: el celular, el carro."),
        mc("«Currar», informal na Espanha:", ["trabalhar", "correr", "curar"], 0, "Para reconhecer, não precisa usar."),
        mc("No áudio, o Javier pergunta «¿Habéis estado…?». Ele fala com:", ["vosotros (um grupo, informal)", "usted", "ustedes"], 0),
    ]}]
    url, total = pagina_exercicios("m5/imersao.html", "Módulo 5 · Imersão Cultural", "Espanha: o país do Javier",
        f'Madri, o ritmo do dia espanhol e a variante que você já reconheceu na Aula 4. <button type="button" class="ouvir" data-ouvir="{audio(trecho, "es2")}">▶ Ouvir o Javier</button><br><small>Voz sintética, usada só para reconhecer o sotaque de Madri. Para o contato leve da semana: o filme <i>Dolor y gloria</i>, de Pedro Almodóvar, com legenda em espanhol (a oferta no streaming muda e alguns títulos não estão no Brasil; se não encontrar, veja o trailer oficial e uma entrevista com quem dirigiu, no YouTube), e as músicas de Alejandro Sanz e Rosalía. Tarefa leve: anote três frases no perfecto que um personagem usa para falar de «hoy».</small>',
        secoes, R)
    return {"titulo": "Imersão Cultural · Espanha", "itens": [{"tipo": "html", "titulo": f"Espanha e o espanhol de Madri ({total})", "url": url, "exercicios": total}]}


def revisao():
    diario = ("El viernes llegé a Oaxaca. El vuelo demoró dos horas. Ficamos en un hotel en el centro. El sábado visitemos Monte Albán y hació mucho calor. "
              "Valeria dormió poco. El domingo, aí, fuimos a Hierve el Agua. ¡Nossa, qué viaje!")
    secoes = [
        {"titulo": "Caça aos erros", "sub": "O «Diario de viaje» da Camila, no alto da página, tem oito erros de brasileiro. Corrija cada um.", "itens": [
            corr("«llegé»", ["llegué"], "Aula 5: -gar → gu."),
            corr("«El vuelo demoró dos horas»", ["El vuelo tardó dos horas"], "Aula 7: tardar."),
            corr("«Ficamos en un hotel»", ["Nos quedamos en un hotel"], "Aula 7: quedarse."),
            corr("«visitemos»", ["visitamos"], "Aula 1: nosotros = visitamos."),
            corr("«hació mucho calor»", ["hizo mucho calor"], "Aula 2: hizo."),
            corr("«Valeria dormió poco»", ["Valeria durmió poco"], "Aula 5: durmió."),
            corr("«El domingo, aí, fuimos»", ["El domingo, entonces, fuimos", "Entonces, el domingo fuimos", "El domingo fuimos"], "Aula 9: sem «aí»."),
            corr("«¡Nossa, qué viaje!»", ["¡Vaya, qué viaje!", "¡Guau, qué viaje!"], "Aula 10."),
        ]},
        {"titulo": "Quiz do módulo", "sub": "Oito questões, uma por tema.", "itens": [
            fill("Ayer yo ___ (trabajar) hasta las ocho.", ["trabajé"]),
            fill("El fin de semana ___ (hacer) mucho frío.", ["hizo"]),
            fill("Particípio de «escribir»:", ["escrito"]),
            mc("Na América Latina, mais natural:", ["Esta mañana fui al banco.", "Esta mañana he ido al banco."], 0, embaralhar=False),
            mc("¿___ has estado en Chile?", ["Alguna vez", "Hace", "Desde"], 0),
            mc("Trabajo aquí ___ tres años.", ["desde hace", "hace", "durante"], 0),
            mc("Conector de surpresa:", ["de repente", "al final", "luego"], 0),
            mc("Colega: «Me ascendieron». Você responde:", ["¡Qué buena noticia! ¿Desde cuándo?", "¡Qué lástima!", "¡Nossa!"], 0),
        ]},
    ]
    url, total = pagina_exercicios("m5/revisao-quiz.html", "Módulo 5 · Revisão Inteligente", "O diário de viagem da Camila",
        f'A Camila escreveu um texto para o boletim do Casa Común com oito erros que brasileiros costumam cometer.<div class="card" style="margin-top:10px"><p class="es" style="margin:0">{diario}</p></div>', secoes, R)
    sem = pagina_livre("m5/revisao-semaforo.html", "Módulo 5 · Revisão Inteligente", "O semáforo do Módulo 5", "Verde: consigo sem pensar. Amarelo: consigo com esforço. Vermelho: ainda não. Cada amarelo ou vermelho mostra qual aula rever.",
        semaforo([("Usar o indefinido regular com o acento", "Aula 1"), ("Usar fui, tuve, hice", "Aula 2"), ("Usar he + particípio", "Aula 3"), ("Escolher o passado conforme a região", "Aula 4"), ("Escrever llegué, empecé; dizer pidió, durmió", "Aula 5"), ("Perguntar «¿alguna vez has…?»", "Aula 6"), ("Contar uma viagem", "Aula 7"), ("Usar hace, desde hace, durante", "Aula 8"), ("Sequenciar sem «aí»", "Aula 9"), ("Reagir e perguntar", "Aula 10")])
        + '<p class="nota">Um detalhe para os mais atentos: no diário, «nunca he estado en Oaxaca antes de este viaje» soaria mais natural na América como «nunca había estado», uma forma que você reconhece no Módulo 6 e estuda no Módulo 10.</p>', R)
    return {"titulo": "Revisão Inteligente", "itens": [video("Vídeo · O diário de viagem da Camila"), {"tipo": "html", "titulo": f"Caça aos erros e quiz ({total})", "url": url, "exercicios": total}, {"tipo": "html", "titulo": "Semáforo: o que rever", "url": sem}]}


def checkpoint():
    url = pagina_livre("m5/checkpoint.html", "Módulo 5 · Checkpoint", "Meu último fim de semana", "O primeiro checkpoint da Ampliação é escrito: um relato de cerca de 100 palavras sobre o seu último fim de semana, como uma mensagem para um colega estrangeiro. Quem quiser envia também a versão em áudio. A entrega abre o Módulo 6.",
        tabela(["Parte", "O que precisa ter", "Exemplo"], [
            ["1 · Abertura", "Uma frase que anuncia a história", "Te cuento cómo fue mi fin de semana."],
            ["2 · Sábado", "Três ações no indefinido, com um irregular", "El sábado fui al mercado, compré fruta y cociné para mis padres."],
            ["3 · Domingo", "Um imprevisto ou surpresa com conectores", "El domingo salimos temprano, pero de repente empezó a llover. Entonces volvimos a casa."],
            ["4 · Experiência", "Uma frase com ya, todavía ou nunca", "Nunca he visto tanta lluvia en noviembre."],
            ["5 · Fechamento", "Uma avaliação e uma pergunta ao colega", "Al final, la pasamos muy bien. ¿Y tú? ¿Qué hiciste?"],
        ])
        + '<div class="grid2"><div class="card"><p class="k">Três versões</p><p style="margin:0"><b>Guiada:</b> siga o modelo da tabela, trocando os detalhes, com o Banco Chave aberto. <b>Escrita (recomendada):</b> o relato livre, seguindo as cinco partes. <b>Ampliada:</b> o relato e um áudio de até dois minutos contando a mesma história sem ler.</p></div>'
        + '<div class="card"><p class="k">Antes de enviar</p>' + checklist(["Usei o indefinido para ações com momento definido", "Acertei pelo menos três irregulares (fui, hice, tuve…)", "Coloquei os acentos: trabajé, comió, volví", "Usei pelo menos quatro conectores e nenhum «aí»", "Usei o perfecto só para experiência ou para o «hoje»", "Terminei com uma pergunta ao colega"]) + "</div></div>"
        + '<p class="nota">O monitor comenta o seu relato. A correção completa fica para o Desafio da Ampliação, ao fim do Módulo 8. Guarde este texto: no Módulo 9, você vai reescrevê-lo.</p>', R)
    return {"titulo": "Checkpoint · Meu último fim de semana", "itens": [
        {"tipo": "html", "titulo": "Checkpoint: meu último fim de semana", "url": url},
        dict(missao("Entregar o Checkpoint do Módulo 5", "Escreva aqui o relato de cerca de 100 palavras sobre o seu último fim de semana, nas cinco partes (abertura, sábado, domingo, experiência e fechamento com uma pergunta). Se quiser, grave também a versão em áudio, de até dois minutos, sem ler.", ("Na sua semana de trabalho", "Se preferir, conte a sua última semana de trabalho para um colega estrangeiro: o que fez, um imprevisto, uma experiência e uma pergunta no fim."), "audio_texto"), conclui_modulo=True),
        missao("Missão de destaque · A melhor viagem da minha vida", "Grave um áudio de dois minutos sobre a melhor viagem da sua vida: para onde, com quem, o que aconteceu de inesperado e como terminou. Os áudios escolhidos pela equipe aparecem no boletim da comunidade, com a sua autorização.", entrega="audio"),
    ]}


def gerar():
    fases = [{"titulo": "Boas-vindas à Ampliação", "itens": [video("Vídeo 0A · Abertura da Ampliação"), video("Vídeo 0B · A volta de Oaxaca")]}]
    for a in AULAS:
        fases.append(montar_aula(5, a, R))
        if a["n"] == 3:
            fases.append(pronuncia())
        if a["n"] == 6:
            fases.append(aprender())
    fases += [imersao(), revisao(), checkpoint()]
    return {
        "titulo": "Módulo 5 · Contar o que aconteceu",
        "descricao": "Abre a Ampliação. A volta de Oaxaca e um cliente em Madri: o indefinido, os irregulares, o pretérito perfecto, Espanha × América, experiências, viagens, marcar o tempo, sequenciar e reagir a uma história.",
        "capa": "/capas-prontas/presenting.jpg",
        "fases": fases,
    }
