"""Inglês Chave · Comece aqui (documento de 11/12/2026, versão 1 para validação do professor)."""
import motor_ingles as M
from gerar import pagina_livre, pagina_exercicios, banco_html, tabela
from base import mc, missao, video

R = "Inglês Chave · Comece aqui"


def escuta(p, fala, voz, o, e):
    """Questão de escuta: o aluno ouve a fala do personagem e escolhe. A transcrição aparece com a explicação."""
    return mc(p, o, 0, f"{e} <br><small>Áudio: «{fala}»</small>", audio=fala, voz=voz)


def teste():
    b1 = [
        mc("Sarah: «Hi, I'm Sarah. Nice to meet you.» Bruno: «Nice to meet you, ___.»", ["too", "also", "either"], 0,
           "Na resposta, «too» fecha a frase. «Also» não vai no fim e «either» é para frases negativas."),
        mc("«Bruno ___ project coordinator at AgroRota.»", ["is a", "is", "has"], 0,
           "Profissão leva o artigo a ou an. E é o verbo to be, não have."),
        mc("«Sarah ___ the operations team in Toronto.»", ["manages", "manage", "is manage"], 0,
           "Com he, she e it, o verbo no presente ganha -s."),
        mc("Sarah: «___ you work remotely, Bruno?»", ["Do", "Are", "Does"], 0,
           "Pergunta com verbo no presente usa o motor do; does é só para he, she e it."),
        mc("«___ a coffee shop on the ground floor.»", ["There's", "Have", "It has"], 0,
           "Para dizer que algo existe num lugar, there is. «Have» é ter, possuir."),
        mc("«Could I have some ___ about the hotel?»", ["information", "informations", "an information"], 0,
           "Information é incontável: sem plural e sem a."),
        mc("«I can't talk now. I ___ on the report.»", ["am working", "work", "working"], 0,
           "O que acontece agora: to be + -ing."),
        mc("«Don't worry, I ___ send you the link now.»", ["will", "going", "am"], 0,
           "Decisão na hora e oferta: will."),
        escuta("Qual é o e-mail do Dan?", "My email is dan dot brooks at northline dot com.", "dan",
               ["dan.brooks@northline.com", "danbrooks@northline.com", "dan.brooks@north-line.com"], "«Dot» é ponto e «at» é @."),
        escuta("A que horas a Sarah começa às segundas?", "I usually start at eight, but on Mondays I start at seven-thirty.", "sarah",
               ["7h30", "8h", "7h"], "«Seven-thirty» é 7h30; às segundas ela começa mais cedo."),
        escuta("O Dan pode participar da call às 3h?", "I can't join at three. Can we do four?", "dan",
               ["Não, e propõe às 4h", "Sim, às 3h", "Sim, mas só às 3h30"], "Em «can't», a vogal é longa e forte; em «can», curta e fraca."),
        escuta("Que horas são em Curitiba, segundo a Chloe?", "It's nine a.m. here in Sydney, so it's seven p.m. for you in Curitiba, right?", "chloe",
               ["19h", "9h", "21h"], "«Seven p.m.» é 19h. «For you» indica o horário de quem ouve."),
    ]
    b2 = [
        mc("«We ___ the server yesterday, and it worked.»", ["restarted", "restart", "have restarted"], 0,
           "Com «yesterday», tempo terminado: past simple."),
        mc("«___ you get my email last night?»", ["Did", "Do", "Have"], 0,
           "Passado com data: motor did, verbo na forma básica."),
        mc("«I ___ at AgroRota since 2019.»", ["have worked", "work", "worked"], 0,
           "Começou no passado e continua: present perfect com since."),
        mc("«Northline's system is ___ than ours.»", ["faster", "more fast", "more faster"], 0,
           "Adjetivo curto: -er. «More» é para adjetivos longos."),
        mc("«The data ___ every hour.»", ["is updated", "updates", "is update"], 0,
           "O foco é o que acontece com os dados: voz passiva, be + particípio."),
        mc("«You ___ approve it. It's optional.»", ["don't have to", "mustn't", "haven't"], 0,
           "«Don't have to» é «não precisa». «Mustn't» é proibido."),
        mc("«If we launch in Mexico first, we ___ save time.»", ["will", "would", "are"], 0,
           "Condição real: if + presente, will no resultado."),
        mc("«I see your point, ___ the costs are higher.»", ["but", "so", "because"], 0,
           "Concordar em parte e discordar: «I see your point, but…»."),
        escuta("O que aconteceu durante a demonstração?", "We went to the Botanical Garden, had lunch downtown, and then the server crashed during the demo.", "dan",
               ["O servidor caiu", "Eles almoçaram", "Eles foram ao Jardim Botânico"], "«Crashed» é caiu, parou de funcionar."),
        escuta("A Priya ainda trabalha com dados de logística?", "I've worked with logistics data for six years.", "priya",
               ["Sim, há seis anos", "Não, trabalhou por seis anos e parou", "Vai começar daqui a seis anos"], "«I've worked» liga o passado ao presente; o «have» quase some na fala."),
        escuta("Qual é o primeiro passo?", "Once you log in, set up the filters and then turn on the alerts.", "priya",
               ["Fazer login", "Configurar os filtros", "Ligar os alertas"], "«Once you log in» quer dizer «assim que você fizer login»."),
        escuta("Qual é a posição da Andrea?", "Yeah, I mean… that could work, but I'm not sure about the costs.", "andrea",
               ["Tem dúvidas e discorda com cuidado", "Concorda totalmente", "Não tem opinião"], "«Yeah, I mean… that could work, but…» é o jeito educado de não concordar."),
    ]
    b3 = [
        mc("«Could you tell me where ___?»", ["the meeting room is", "is the meeting room", "is meeting room"], 0,
           "Pergunta dentro de outra frase volta à ordem de afirmação."),
        mc("«I look forward to ___ from you.»", ["hearing", "hear", "heard"], 0,
           "Em «look forward to», o to é preposição e pede -ing."),
        mc("«If we ___ it, we would have seen the bug.»", ["had tested", "have tested", "would test"], 0,
           "Hipótese sobre o passado: if + had + particípio."),
        mc("«Mike said he ___ call us the next day.»", ["would", "will", "is"], 0,
           "No discurso indireto, will vira would."),
        mc("Primeiro e-mail ao diretor de um cliente novo. A melhor abertura é:", ["«Dear Mr. Thompson,»", "«Hey Mike!»", "«To whom it may concern,»"], 0,
           "Primeiro contato formal com alguém de nome conhecido: Dear + sobrenome."),
        mc("«I'd appreciate it if you ___ confirm by Friday.»", ["could", "can", "will"], 0,
           "Depois de «I'd appreciate it if you», o modal fica no passado: could."),
        mc("«Just to make sure we're on the same ___.»", ["page", "line", "paper"], 0,
           "«On the same page» é estar alinhado."),
        mc("O Oliver, britânico, diz: «The results are not ideal.» O que ele provavelmente quer dizer?",
           ["Os resultados são um problema sério", "Os resultados estão um pouco abaixo, nada grave", "Os resultados são ótimos"], 0,
           "Understatement: no inglês britânico de negócios, «not ideal» costuma indicar algo grave."),
        escuta("Complete: «We need to discuss ___ budget.»", "We need to discuss the budget before we contact the client.", "priya",
               ["the", "a", "about the"], "O «the» é falado fraco e quase some. E discuss não leva «about»."),
        escuta("O que o Emeka quer dizer?", "We should've tested the integration before the launch.", "emeka",
               ["Deviam ter testado e não testaram", "Eles testaram", "Eles vão testar"], "«Should've» é «should have»: crítica sobre o passado."),
        escuta("Quanto as vendas subiram?", "Sales rose by fifteen percent, to two million.", "oliver",
               ["15%", "50%", "2%"], "«FifTEEN», com acento no fim, é 15; «FIFty» é 50. «By» é a diferença."),
        escuta("O que aconteceu?", "Honestly, it was kind of a mess, you know, but we figured it out.", "dan",
               ["Foi confuso, mas resolveram", "Foi tudo bem desde o começo", "Não conseguiram resolver"], "«A mess» é uma bagunça; «figured it out» é «descobrimos como resolver»."),
    ]
    secoes = [
        {"titulo": "Bloco 1 · Base", "sub": "8 questões de língua e 4 de escuta. Responda sem consultar nada.", "itens": b1},
        {"titulo": "Bloco 2 · Ampliação", "sub": "Você abriu o Bloco 2. Depois do teste, grave também a resposta da Ampliação (está no item «Resultado e gravações»).", "itens": b2,
         "abre_com": 0.8, "parada": "Você acertou menos de 10 das 12 do Bloco 1, então começa na Base, pelo Módulo 1. É o ponto certo: a Base destrava o que você já sabe."},
        {"titulo": "Bloco 3 · Aprofundamento", "sub": "Você abriu o último bloco. Depois do teste, grave também a resposta do Aprofundamento.", "itens": b3,
         "abre_com": 0.8, "parada": "Você acertou menos de 10 das 12 do Bloco 2, então começa na Ampliação (Módulo 5), se o monitor confirmar pela sua gravação."},
    ]
    url, total = pagina_exercicios(
        "comece/teste-ponto-de-partida.html", "Comece aqui · Ponto de partida", "Teste de Ponto de Partida",
        "Este teste mostra onde você começa. Responda sem consultar nada: errar aqui é útil, porque evita que você passe por cima do que precisa. "
        "Cada bloco tem 12 questões, 4 delas de escuta. Com 10 acertos ou mais (80%), abre o bloco seguinte. Leva de 10 a 30 minutos.",
        secoes, R)
    # O resultado por bloco aparece no fim, para o aluno copiar no item seguinte.
    caminho = os.path.join(M.PUB, url.lstrip("/"))
    s = open(caminho).read()
    resumo = {"etapas": ["a Base, pelo Módulo 1", "a Ampliação, pelo Módulo 5", "o Aprofundamento, pelo Módulo 9"], "corte": 0.8,
              "todos": "Você foi bem nos três blocos.",
              "nota": "Copie este resultado no item «Teste de Ponto de Partida · Resultado e gravações». O monitor ouve as suas gravações e confirma o seu ponto de início em até 1 dia útil: quando o teste e a fala não combinam, a fala decide."}
    s = s.replace('<script id="dados" type="application/json">{"secoes"', '<script id="dados" type="application/json">{"resumo": ' + json.dumps(resumo, ensure_ascii=False) + ', "secoes"')
    open(caminho, "w").write(s)
    return url, total


def gerar():
    motores = pagina_livre(
        "comece/os-4-motores.html", "Comece aqui · Atalho Chave", "Os 4 motores",
        "O primeiro item da sua Caixa de Atalhos: quatro palavras pequenas que fazem perguntas e negativas em praticamente qualquer situação.",
        tabela(["Motor", "Quando", "Pergunta", "Negativa"], [
            ["<b>do · does</b>", "presente (does com he, she, it)", "Do you work remotely?<br>Does she work in Toronto?", "I don't work on Fridays."],
            ["<b>did</b>", "passado", "Did you get my email?", "I didn't see it."],
            ["<b>will</b>", "futuro e decisão na hora", "Will you join the call?", "I won't be there, sorry."],
            ["<b>would</b>", "pedido educado e o que não é real", "Would you mind sharing your screen?", "I wouldn't change the date."],
        ])
        + '<div class="card ouro"><h3 style="margin:0">Uma regra: o motor carrega o tempo, o verbo fica na forma básica.</h3>'
          '<p style="margin:8px 0 0">É <b>did you get</b>, e não «did you got». É <b>does she work</b>, e não «does she works».</p></div>'
        + '<h2>Ouça e repita<small>Toque para ouvir e repita em voz alta.</small></h2>'
        + banco_html(["Do you work remotely?", "Does she work in Toronto?", "Did you get my email?", "I didn't see it.",
                      "Will you join the call?", "I won't be there, sorry.", "Would you mind sharing your screen?", "I wouldn't change the date."])
        + '<div class="card"><p class="k">Onde cada motor ganha a sua aula</p><p style="margin:0">do no Módulo 2 · will no Módulo 4 · did no Módulo 5 · would nos Módulos 8 e 10. '
          'O verbo to be, do Módulo 1, funciona sozinho: <b>you are</b> vira <b>are you?</b></p></div>',
        R,
    )
    partida = pagina_livre(
        "comece/ponto-de-partida.html", "Comece aqui · Tarefa", "Ponto de partida",
        "Uma gravação e um teste que se ajusta a você. Juntos, mostram onde você começa.",
        """
<div class="missao"><p class="k">Para todos · 1 a 3 min</p><h3>A gravação de partida: <span class="es">Tell me about yourself</span></h3>
<p>Grave um áudio de até um minuto respondendo <b>«Tell me about yourself.»</b> (fale sobre você). Fale como conseguir, sem preparar. Pode travar, pode misturar português.</p>
<p style="margin:0">Esta gravação não recebe nota. Ela fica guardada e volta no fim de cada etapa, para você ouvir o quanto mudou. Grave e envie no item seguinte, <b>«Gravação de partida»</b>.</p></div>
<div class="card dark"><p class="k">Para todos · 10 a 30 min</p><h3>O Teste de Ponto de Partida</h3>
<p style="margin:0">Responda sem consultar nada: errar aqui é útil, porque evita que você passe por cima do que precisa. Cada bloco tem 12 questões, 4 delas de escuta. Se for bem num bloco, abre o próximo, com uma pergunta curta para gravar.</p></div>
""" + tabela(["Bloco", "Questões", "Gravação extra, se você chegar ao bloco"], [
            ["1 · Base", "8 de língua + 4 de escuta", "A gravação de partida já cobre este bloco"],
            ["2 · Ampliação", "8 de língua + 4 de escuta", "«Tell me about a recent project: what happened and what was the result?» (1 min)"],
            ["3 · Aprofundamento", "8 de língua + 4 de escuta", "«If you could change one thing about your job, what would it be and why?» (1 min)"],
        ]) + """
<div class="grid2">
<div class="card"><p class="k">Como o resultado vira ponto de início</p><ul class="lista">
<li>Menos de 80% num bloco: o teste para ali, e a etapa é feita completa.</li>
<li>80% ou mais e uma gravação que acompanha: a etapa vira revisão rápida, com os Checkpoints obrigatórios.</li>
<li>80% ou mais, mas a gravação ainda não acompanha: o monitor recomenda a etapa completa, com um áudio explicando. A fala decide.</li>
<li>Quem começa na Ampliação faz o Desafio da Base para liberar o Club Tu Prof.</li></ul></div>
<div class="card"><p class="k">O monitor</p><ul class="lista">
<li>Ouve as suas gravações em até 1 dia útil.</li>
<li>Confirma ou ajusta o seu ponto de início.</li>
<li>Em caso de dúvida, marca 10 minutos por vídeo com você.</li></ul></div>
</div>
""",
        R,
    )
    url_teste, total = teste()
    semana = pagina_livre(
        "comece/monte-sua-semana.html", "Comece aqui · Tarefa", "Monte sua semana",
        "Três passos para a intenção de estudar virar agenda, antes da primeira aula.",
        tabela(["Ritmo", "Sessões", "Para quem"], [
            ["Recomendado", "3 por semana, de 30 a 35 min, e 10 min de escuta nos outros dias", "A maioria. Quem já estudou inglês antes conclui em cerca de 10 meses."],
            ["Intensivo", "5 por semana", "Quem tem um prazo, como uma viagem ou uma entrevista: 8 a 9 meses."],
        ]) + """
<p class="nota">Quem começa do zero leva de 15 a 18 meses no ritmo recomendado. Você pode mudar de ritmo quando quiser.</p>
<div class="card"><p class="k">Passo 2</p><h3>Marque dias e horários no Plano</h3><p style="margin:0">Escolha dias e horas que existem de verdade na sua agenda, como faria com uma reunião. Se um horário não funcionar, mude o horário, e não o dia.</p></div>
<div class="card"><p class="k">Passo 3</p><h3>Entre na comunidade</h3><p style="margin:0">O link da comunidade de inglês no WhatsApp chega na mensagem de boas-vindas do monitor. Ao entrar, o seu número fica visível para os outros participantes do grupo de conversa.</p></div>
<div class="card"><p class="k">Antes de sair desta página</p><div class="check">
<label><input type="checkbox"> Escolhi o meu ritmo</label>
<label><input type="checkbox"> Marquei os dias e horários no Plano</label>
<label><input type="checkbox"> Entrei na comunidade</label></div>
<p style="margin:10px 0 0">Depois, marque como feito o item <b>«Monte sua semana · Feito»</b>.</p></div>
<div class="card ouro"><h3 style="margin:0">All set! Com o Ponto de partida e a semana prontos, o Módulo 1 abre.</h3></div>
""",
        R,
    )
    combinados = pagina_livre(
        "comece/combinados.html", "Comece aqui · Página", "Combinados",
        "O que você precisa saber sobre a formação, num lugar só.",
        """
<div class="grid2">
<div class="card"><h3>Seu acesso</h3><p style="margin:0">Você tem acesso ao Inglês Chave pelo prazo do seu plano, contado a partir da compra, e pode assistir às aulas quantas vezes quiser.</p></div>
<div class="card"><h3>Garantia</h3><p style="margin:0">Nos primeiros 7 dias, se a formação não for para você, devolvemos o valor integral. É só falar com a gente.</p></div>
<div class="card"><h3>Certificado</h3><p style="margin:0">Ao concluir os 12 módulos, os Checkpoints e os três Desafios, você recebe o certificado de conclusão do Inglês Chave.</p></div>
<div class="card"><h3>Monitor</h3><p style="margin:0">Dúvidas sobre as aulas por texto, áudio de até 2 minutos ou vídeo de pronúncia, com resposta em até 1 dia útil. A correção completa dos seus textos e áudios acontece nos Desafios.</p></div>
<div class="card"><h3>Club Tu Prof</h3><p style="margin:0">As salas de inglês são liberadas ao concluir a Base. Quem perde um encontro participa do seguinte, sem reposição.</p></div>
<div class="card"><h3>Comunidade</h3><p style="margin:0">Respeito sempre. Tente em inglês, sem medo de errar. Dúvidas vão para o monitor. Nada de divulgação ou venda no grupo.</p></div>
<div class="card"><h3>Vozes nas aulas</h3><p style="margin:0">Algumas vozes dos personagens e da narradora são geradas por inteligência artificial, com sotaques de vários países. As explicações da Base, a pronúncia e as devolutivas são gravadas por pessoas da equipe.</p></div>
<div class="card"><h3>Suas gravações</h3><p style="margin:0">Seus áudios e vídeos ficam guardados na plataforma e são ouvidos só pela equipe da Tu Prof, para acompanhar a sua evolução. Nada é publicado sem a sua autorização por escrito.</p></div>
</div>
<p class="nota">Versão 1, para validação. Antes de abrir as vendas, conferir prazo de acesso (12 ou 18 meses), garantia e uso das gravações com os termos de compra e o contrato.</p>
""",
        R,
    )
    return {
        "titulo": "Comece aqui",
        "descricao": "O primeiro dia no Inglês Chave: como a formação funciona, o primeiro atalho, quem está com você, onde você começa e a sua semana marcada. Cerca de 20 minutos, mais o teste.",
        "capa": "/capas-prontas/pronta-mapa.jpg",
        "fases": [
            {"titulo": "Os quatro vídeos", "itens": [
                video("Vídeo 1 · Boas-vindas ao Inglês Chave"),
                video("Vídeo 2 · Como funciona a plataforma e a aula"),
                video("Vídeo 3 · Os 4 motores"),
                {"tipo": "html", "titulo": "Os 4 motores: o mapa", "url": motores},
                video("Vídeo 4 · Você não está só: monitor, comunidade, Club e Portal"),
            ]},
            {"titulo": "Ponto de partida", "itens": [
                {"tipo": "html", "titulo": "Ponto de partida: Tell me about yourself", "url": partida},
                missao("Gravação de partida · Tell me about yourself",
                       "Grave um áudio de até um minuto respondendo: «Tell me about yourself.» (fale sobre você). Fale como conseguir, sem preparar. Pode travar, pode misturar português.\n\nEsta gravação não recebe nota. Ela fica guardada e volta no fim de cada etapa, para você ouvir o quanto mudou.", None, "audio"),
                {"tipo": "html", "titulo": f"Teste de Ponto de Partida ({total})", "url": url_teste, "exercicios": total},
                missao("Teste de Ponto de Partida · Resultado e gravações",
                       "Escreva o resultado que apareceu no fim do teste (acertos em cada bloco).\n\nSe você abriu o Bloco 2, grave em até 1 minuto: «Tell me about a recent project: what happened and what was the result?»\nSe abriu também o Bloco 3, responda no mesmo áudio, em até mais 1 minuto: «If you could change one thing about your job, what would it be and why?»\n\nO monitor ouve e confirma o seu ponto de início em até 1 dia útil.", None, "audio_texto"),
            ]},
            {"titulo": "Antes da primeira aula", "itens": [
                {"tipo": "html", "titulo": "Monte sua semana", "url": semana},
                missao("Monte sua semana · Feito", "Marque como feito depois de escolher o ritmo, marcar os dias e horários no Plano e entrar na comunidade.", None, "feito"),
                {"tipo": "html", "titulo": "Combinados", "url": combinados},
            ]},
        ],
    }


import json, os  # noqa: E402
