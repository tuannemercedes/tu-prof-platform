"""Espanhol Chave · Módulo 7 · Explicar como funciona (roteiro de 29/11/2026)."""
from base import checklist, corr, fill, match, mc, missao, montar_aula, multi, order, semaforo, video
from gerar import audio, pagina_exercicios, pagina_livre, tabela
from modulo7_a import AULAS_A
from modulo7_b import AULAS_B

R = "Espanhol Chave · Módulo 7"
AULAS = AULAS_A + AULAS_B


def pronuncia():
    secoes = [{"titulo": "A sílaba forte", "sub": "Use o botão Ouvir em cada exercício.", "itens": [
        mc("Palavras terminadas em vogal, N ou S têm a força:", ["na penúltima sílaba", "na última", "na antepenúltima"], 0, "casa · trabajan · reuniones"),
        mc("Terminadas em outra consoante («hablar», «ciudad»), a força cai:", ["na última sílaba", "na penúltima", "na primeira"], 0),
        mc("Quando a palavra foge da regra, ela:", ["ganha acento gráfico", "muda de letra", "perde uma sílaba"], 0, "O acento é um mapa: café, teléfono, árbol."),
        mc("Ouça. Onde está a força em «teléfono»?", ["te-LÉ-fo-no", "te-le-FO-no"], 0, audio="teléfono", voz="cl", embaralhar=False),
        mc("Ouça. Onde está a força em «policía»?", ["po-li-CÍ-a", "po-LI-cia"], 0, audio="policía", voz="cl", embaralhar=False),
        mc("Ouça. Onde está a força em «democracia»?", ["de-mo-CRA-cia", "de-mo-cra-CI-a"], 0, audio="democracia", voz="cl", embaralhar=False),
        mc("«Número», «numero», «numeró» são:", ["o substantivo, eu numero, ele numerou", "três grafias da mesma palavra", "erros de digitação"], 0),
        mc("Por que «explícaselo» tem acento?", ["porque, com os pronomes colados, a força continua em «pli»", "porque é imperativo", "porque é uma palavra longa"], 0),
        multi("Marque as formas do futuro com acento:", ["trabajaré", "trabajarás", "trabajaremos", "trabajarán"], [0, 1, 3], "Todas, menos nosotros."),
        mc("Ouça a frase do desafio. A Valeria acentua «teléfono» e «policía»:", ["como o espanhol pede", "como o português"], 0,
           audio="Llama por teléfono a la policía, explícaselo todo y mándame el número; yo lo terminaré después.", voz="cl", embaralhar=False),
    ]}]
    url, total = pagina_exercicios("m7/pronuncia-exercicios.html", "Módulo 7 · Pronúncia em Foco", "A sílaba forte", "Onde a palavra pesa. Dez exercícios e o desafio: grave «Llama por teléfono a la policía, explícaselo todo y mándame el número; yo lo terminaré después» três vezes e compare com a Valeria.", secoes, R)
    return {"titulo": "Pronúncia em Foco · A sílaba forte", "itens": [video("Vídeo · A sílaba forte"), {"tipo": "html", "titulo": f"Exercícios de escuta ({total})", "url": url, "exercicios": total}]}


def aprender():
    url = pagina_livre("m7/aprender-a-aprender.html", "Módulo 7 · Aprender a Aprender", "Ensinar para aprender", "Quem explica aprende duas vezes: o teste da explicação mostra se você entendeu ou só reconhece a regra.",
        tabela(["Passo", "Como"], [
            ["1 · Explicar", "Escolha uma regra (por e para, se lo). Feche o material e explique em voz alta, em espanhol, como para um colega que nunca a viu. Use um exemplo seu."],
            ["2 · Gravar e ouvir", "Onde você hesitou, errou o exemplo ou trocou para o português, está a lacuna. Anote."],
            ["3 · Voltar e explicar de novo", "Reveja só o trecho da aula que cobre a lacuna e explique outra vez. Na segunda vez, costuma sair em metade do tempo."],
        ])
        + '<div class="card"><p class="k">Exemplo de anotação</p><p style="margin:0" class="es">Por y para: me trabé en el plazo. Repasar: el informe es PARA el viernes.</p></div>'
        + '<div class="missao"><p class="k">Missão Chave · esta semana</p><h3>Duas regras em um minuto</h3><p style="margin:0">Escolha duas regras deste módulo e grave uma explicação de um minuto para cada uma, em espanhol. Poste uma delas na comunidade: a melhor explicação da semana vira material de apoio para os colegas.</p></div>', R)
    return {"titulo": "Aprender a Aprender · Ensinar para aprender", "itens": [video("Vídeo · Ensinar para aprender"), {"tipo": "html", "titulo": "Ensinar para aprender", "url": url}]}


def imersao():
    trecho = ("Hola, soy Valeria y soy de Santiago de Chile. Santiago está entre dos cordilleras: los Andes y la Cordillera de la Costa. "
              "A dos horas está Valparaíso, una ciudad de cerros y casas de colores; para subir los cerros se usan unos ascensores antiguos. "
              "En Chile, a las seis de la tarde se toma once: té, pan y palta. Y sí, hablamos rápido. ¿Cachai?")
    rapido = "Oye, ¿cachai que mañana hay harto trabajo? Llego al tiro, po."
    secoes = [{"titulo": "Chile: o país da Valeria", "sub": "Ouça a Valeria no alto da página antes de responder.", "itens": [
        mc("Entre quais cordilheiras fica Santiago?", ["os Andes e a Cordilheira da Costa", "os Andes e os Pireneus", "só os Andes"], 0),
        mc("Como se sobem os morros de Valparaíso?", ["em elevadores antigos", "de teleférico moderno", "só a pé"], 0),
        mc("«La once», no Chile, é:", ["o lanche do fim da tarde", "o almoço às onze", "um time de futebol"], 0),
        mc("«Palta», no Chile, é:", ["abacate", "pão", "manteiga"], 0),
        mc("«¿Cachai?»:", ["entendeu?, sacou?", "você caiu?", "você cansou?"], 0),
        mc("«Al tiro»:", ["já, na hora", "com uma arma", "atirando"], 0),
        mc("«Harto trabajo»:", ["muito trabalho", "trabalho chato", "trabalho fácil"], 0),
        mc("Ouça a versão rápida. O que a pessoa diz?", ["que amanhã tem muito trabalho e que chega já", "que está cansada", "que não vai amanhã"], 0, audio=rapido, voz="cl", embaralhar=False),
    ]}]
    url, total = pagina_exercicios("m7/imersao.html", "Módulo 7 · Imersão Cultural", "Chile: o país da Valeria",
        f'Santiago, Valparaíso, o Atacama, a Patagônia e o espanhol chileno, rápido e com finais suaves. <button type="button" class="ouvir" data-ouvir="{audio(trecho, "cl")}">▶ Ouvir a Valeria</button><br><small>Voz sintética, usada só para reconhecer o sotaque. Para reconhecer, não para usar: «po», «fome» (chato) e «pololo» (namorado). Para o contato leve da semana: os filmes <i>Una mujer fantástica</i> e <i>No</i> (a oferta no streaming muda e alguns títulos não estão no Brasil; se não encontrar, veja o trailer oficial e uma entrevista com quem dirigiu, no YouTube) e as músicas de Violeta Parra e Mon Laferte. Tarefa leve: anote três palavras que a Valeria «come» no fim e escreva-as completas.</small>',
        secoes, R)
    return {"titulo": "Imersão Cultural · Chile", "itens": [{"tipo": "html", "titulo": f"Chile e o espanhol de Santiago ({total})", "url": url, "exercicios": total}]}


def revisao():
    guia = ("¡Bienvenido! El primer día, la tarjeta de acceso le la damos en la recepción. Pela mañana, la oficina está tranquila. No haz ruido en la sala de silencio. "
            "Se alquila salas de reuniones por horas. Al final del día, apaga los archivos que no necesitas de la carpeta compartida. Si el cliente te escribe, contéstalo en 24 horas. "
            "El próximo año teneremos veinte personas. Gracias para leer esta guía.")
    secoes = [
        {"titulo": "Caça aos erros", "sub": "O «Guía de bienvenida» da Renata, no alto da página, tem oito erros. Corrija cada um.", "itens": [
            corr("«le la damos»", ["se la damos"], "Aula 1."),
            corr("«Pela mañana»", ["Por la mañana"], "Aula 9."),
            corr("«No haz ruido»", ["No hagas ruido"], "Aula 2."),
            corr("«Se alquila salas de reuniones»", ["Se alquilan salas de reuniones"], "Aula 3."),
            corr("«apaga los archivos» (deletar)", ["borra los archivos"], "Aula 5."),
            corr("«Si el cliente te escribe, contéstalo»", ["contéstale"], "Quem recebe a resposta é a pessoa: contesta el correo, contéstale al cliente."),
            corr("«teneremos»", ["tendremos"], "Aula 7."),
            corr("«Gracias para leer»", ["Gracias por leer"], "Aula 9."),
        ]},
        {"titulo": "Quiz do módulo", "sub": "Oito questões, uma por tema.", "itens": [
            fill("¿Le mandaste el informe al director? Sí, ___ mandé.", ["se lo"]),
            fill("Negativo de «hazlo» (tú):", ["no lo hagas"]),
            fill("Se ___ (necesitar) tres voluntarios.", ["necesitan"]),
            mc("«Desligue a luz» (tú):", ["Apaga la luz.", "Borra la luz.", "Desliga la luz."], 0),
            mc("«Não precisa vir»:", ["No hace falta venir.", "Está prohibido venir."], 0, embaralhar=False),
            fill("Futuro de «salir» (yo):", ["saldré"]),
            mc("___ llovía, cancelamos el evento. (no início)", ["Como", "Porque", "Así que"], 0),
            mc("El contrato es ___ el lunes.", ["para", "por"], 0, embaralhar=False),
        ]},
    ]
    url, total = pagina_exercicios("m7/revisao-quiz.html", "Módulo 7 · Revisão Inteligente", "O guia de boas-vindas da Renata",
        f'O primeiro rascunho do «Guía de bienvenida» para os próximos contratados, com oito erros de quem ainda está aprendendo.<div class="card" style="margin-top:10px"><p class="es" style="margin:0">{guia}</p></div>', secoes, R)
    sem = pagina_livre("m7/revisao-semaforo.html", "Módulo 7 · Revisão Inteligente", "O semáforo do Módulo 7", "Verde: consigo sem pensar. Amarelo: consigo com esforço. Vermelho: ainda não. Cada amarelo ou vermelho mostra qual aula rever.",
        semaforo([("Usar se lo, se la", "Aula 1"), ("Dar instruções negativas", "Aula 2"), ("Usar o se impessoal com concordância", "Aula 3"), ("Explicar um processo com conectores", "Aula 4"), ("Explicar o uso de um app", "Aula 5"), ("Explicar regras", "Aula 6"), ("Usar o futuro simples", "Aula 7"), ("Justificar com como, ya que, por eso", "Aula 8"), ("Escolher por e para", "Aula 9"), ("Gravar um tutorial", "Aula 10")]), R)
    return {"titulo": "Revisão Inteligente", "itens": [video("Vídeo · O guia de boas-vindas da Renata"), {"tipo": "html", "titulo": f"Caça aos erros e quiz ({total})", "url": url, "exercicios": total}, {"tipo": "html", "titulo": "Semáforo: o que rever", "url": sem}]}


def checkpoint():
    url = pagina_livre("m7/checkpoint.html", "Módulo 7 · Checkpoint", "Instruções para quem nunca usou", "Um texto de cerca de 120 palavras com instruções para alguém que vai usar algo pela primeira vez: um aplicativo, um aparelho, um serviço da sua cidade ou uma ferramenta do seu trabalho. A entrega abre o Módulo 8.",
        tabela(["Parte", "O que precisa ter", "Exemplo"], [
            ["1 · Para que serve", "O que é e para que se usa, com para", "El Bilhete Único es una tarjeta para usar el metro y los autobuses de São Paulo."],
            ["2 · Antes de começar", "O que é preciso, com antes de + infinitivo", "Antes de usarla, tienes que cargarla en una estación o en la app."],
            ["3 · Passo a passo", "Três ou quatro passos com conectores e imperativo ou se", "Primero, acerca la tarjeta al lector. A continuación, pasa por el torniquete…"],
            ["4 · Cuidados", "Duas instruções negativas, com uma causa", "No la dejes en el bolsillo con el celular, porque a veces no funciona."],
            ["5 · Resultado", "Uma frase no futuro simples", "Así podrás moverte por toda la ciudad con una sola tarjeta."],
        ])
        + '<div class="grid2"><div class="card"><p class="k">Três versões</p><p style="margin:0"><b>Guiada:</b> siga o modelo da tabela, trocando o objeto, com o Banco Chave aberto. <b>Escrita (recomendada):</b> o texto livre, nas cinco partes. <b>Ampliada:</b> o texto e a versão em áudio, explicando como se a pessoa estivesse ao seu lado.</p></div>'
        + '<div class="card"><p class="k">Antes de enviar</p>' + checklist(["Usei pelo menos três conectores de processo", "Usei imperativo afirmativo e negativo, ou o se impessoal", "Usei pelo menos um pronome combinado ou colado («cárgala», «se lo»)", "Expliquei pelo menos uma causa com porque, como ou ya que", "Usei por e para corretamente", "Terminei com uma frase no futuro simples"]) + "</div></div>"
        + '<p class="nota">O monitor comenta. A correção completa fica para o Desafio da Ampliação, ao fim do Módulo 8. Lembrete: a Missão de destaque está na Aula 10 (o tutorial).</p>', R)
    return {"titulo": "Checkpoint · Instruções para quem nunca usou", "itens": [
        {"tipo": "html", "titulo": "Checkpoint: instruções para quem nunca usou", "url": url},
        dict(missao("Entregar o Checkpoint do Módulo 7", "Escreva aqui as instruções, de cerca de 120 palavras, para alguém que vai usar algo pela primeira vez, nas cinco partes: para que serve, antes de começar, passo a passo, cuidados e resultado. Se quiser, grave também a versão em áudio.", ("Uma ferramenta do trabalho", "Se preferir, escreva as instruções de uma ferramenta ou de um processo do seu trabalho para um colega novo de outro país, sem dados confidenciais."), "audio_texto"), conclui_modulo=True),
    ]}


def gerar():
    fases = [{"titulo": "Boas-vindas", "itens": [video("Vídeo 0 · A notícia do Javier")]}]
    for a in AULAS:
        fases.append(montar_aula(7, a, R))
        if a["n"] == 2:
            fases.append(pronuncia())
        if a["n"] == 9:
            fases.append(aprender())
    fases += [imersao(), revisao(), checkpoint()]
    return {
        "titulo": "Módulo 7 · Explicar como funciona",
        "descricao": "A empresa do Javier abre operação no México e a Camila explica tudo à Renata: pronomes combinados, imperativo negativo, o se impessoal, processos, apps, regras, o futuro simples, causa e consequência, por e para e o tutorial.",
        "capa": "/capas-prontas/pronta-ondas.jpg",
        "fases": fases,
    }
