"""Espanhol Chave · Módulo 7 · aulas 1 a 4 (roteiro de 29/11/2026)."""
from base import corr, fill, match, mc, multi, order, vf
from gerar import tabela

AULAS_A = [
    # ---------------------------------------------------------------- AULA 1
    {
        "n": 1,
        "titulo": "Se lo explico: pronomes combinados",
        "lead": "Dois pronomes juntos: primeiro a pessoa, depois a coisa. E a regra que define o nível: le e les viram «se».",
        "historia": [
            mc("¿Le diste la tarjeta? Sí, ___ di.", ["se la", "le la", "la le"], 0, "Le + la = se la. Nunca «le la»."),
            fill("¿Me escribes la contraseña? Sí, ___ escribo.", ["te la"]),
            fill("El manual ___ mando por correo. (a ti)", ["te lo"]),
            fill("Las llaves ___ doy yo. (a ella)", ["se las"]),
            mc("Qual ordem está certa?", ["me lo", "lo me"], 0, "Primeiro a pessoa, depois a coisa.", embaralhar=False),
            multi("«Vou explicar isso para ela». Marque as formas certas:", ["Voy a explicárselo.", "Se lo voy a explicar.", "Le lo voy a explicar.", "Voy a explicarselo."], [0, 1], "Com o pronome colado, a palavra ganha acento: explicárselo."),
            mc("Ouça a Lucía. Quem vai entregar as chaves do armário?", ["a própria Lucía, depois do almoço", "a Camila, agora", "a Renata"], 0,
               "«Las llaves del locker se las doy yo después del almuerzo.»", audio="Las llaves del locker se las doy yo después del almuerzo.", voz="co"),
        ],
        "trabalho": [
            fill("«Já enviei o relatório para ele» → Ya ___ envié.", ["se lo"]),
            fill("«Você me manda a apresentação?» → ¿___ mandas?", ["Me la", "me la"]),
            corr("Corrija: «¿Le mandaste el presupuesto a Lima? Sí, le lo mandé».", ["Sí, se lo mandé"], "Le + lo = se lo."),
            mc("«Les mandé las fotos» com dois pronomes:", ["Se las mandé.", "Les las mandé.", "Las les mandé."], 0),
            order("Monte a resposta:", "Sí, se la mandé esta mañana.", "Respostas curtas com dois pronomes economizam a frase inteira."),
        ],
        "missao": ("Respostas com dois pronomes", "Escreva oito perguntas e respostas curtas sobre o que você entregou, enviou ou explicou a alguém nesta semana, respondendo sempre com dois pronomes: «¿Le enviaste el contrato a tu jefe? Sí, se lo envié el martes»."),
        "prof": ("O status do projeto", "Responda a cinco perguntas de status de um gestor hispano sobre entregas do seu projeto, só com respostas curtas: «¿Ya le mandaste el presupuesto a Lima? Sí, se lo mandé esta mañana»."),
        "entrega": "texto",
        "ficha": tabela(["Pessoa (indireto)", "+ coisa (direto)", "Exemplo"], [["me", "lo, la, los, las", "¿Me lo explicas?"], ["te", "lo, la, los, las", "Te la mando ahora."], ["le, les → se", "lo, la, los, las", "Se lo di ayer."], ["nos", "lo, la, los, las", "Nos los enviaron."]])
        + '<div class="grid2"><div class="card dark"><p class="k">A regra que define o nível</p><p style="margin:0"><span class="es">le doy el informe → se lo doy · les mandé las fotos → se las mandé</span>. Nunca «le lo».</p></div>'
        + '<div class="card"><p class="k">A posição</p><p style="margin:0">Antes do verbo conjugado: <span class="es">se lo explico</span>. Colado no infinitivo, gerúndio e imperativo: <span class="es">explicárselo, explicándoselo, explícaselo</span>.</p></div></div>',
        "banco": ["me lo · te lo", "se lo · se la", "se los · se las", "nos lo", "explicárselo", "dámelo", "la tarjeta de acceso", "la contraseña", "el locker", "anotar", "hace un momento"],
        "erros": [("le lo di", "se lo di"), ("lo le di", "se lo di"), ("explicaselo", "explícaselo")],
    },
    # ---------------------------------------------------------------- AULA 2
    {
        "n": 2,
        "titulo": "Haz, no hagas: instruções completas",
        "lead": "O imperativo negativo com tú e usted, o truque da forma «yo» e os pronomes que mudam de lugar.",
        "historia": [
            mc("No ___ tarde: Javier es muy puntual.", ["llegues", "llegas", "llega"], 0, "Negativo: -ar ganha E. E o G vira GU para manter o som."),
            fill("No ___ (hablar) demasiado rápido.", ["hables"]),
            fill("No te ___ (quedar) callada.", ["quedes"]),
            mc("¿Le mando la presentación antes? No, no ___ mandes antes.", ["se la", "le la", "la se"], 0),
            fill("Afirmativo de «no se la muestres» (tú):", ["muéstrasela"]),
            mc("«Não faça isso» (tú):", ["No lo hagas.", "No lo haz.", "No hazlo."], 0, "O afirmativo curto (haz) não serve para o negativo."),
            mc("Ouça a Camila. O que a Renata deve fazer antes da reunião?", ["conectar-se cinco minutos antes e testar o microfone", "mandar a apresentação ao Javier", "chegar meia hora antes"], 0,
               "«Conéctate cinco minutos antes y prueba el micrófono.»", audio="Sí. Conéctate cinco minutos antes y prueba el micrófono. No llegues tarde: es muy puntual.", voz="mx"),
        ],
        "trabalho": [
            fill("«Não envie o contrato ainda» (usted) → No ___ el contrato todavía.", ["envíe"]),
            fill("«Não esqueça a senha» (tú) → No ___ la contraseña.", ["olvides"]),
            mc("«Fale com ele, mas não diga o preço» (tú):", ["Habla con él, pero no le digas el precio.", "Habla con él, pero no le di el precio.", "Hable con él, pero no le dices el precio."], 0),
            match("Ligue o afirmativo ao negativo (tú):", [["haz", "no hagas"], ["ve", "no vayas"], ["di", "no digas"], ["pon", "no pongas"]]),
            mc("Para um cliente, a forma mais suave:", ["Por favor, no olvide firmar la última página.", "No olvide firmar.", "¡No olvides firmar!"], 0, "Um imperativo seco para um cliente soa como ordem."),
        ],
        "missao": ("Dez dicas para a minha cidade", "Escreva dez dicas para alguém que vai morar na sua cidade: cinco afirmativas e cinco negativas, com pelo menos três pronomes. «Visita el centro el domingo; no lo visites el lunes, porque los museos cierran»."),
        "prof": ("O faça e não faça da reunião", "Escreva o «faça e não faça» de uma reunião com o seu maior cliente, para um colega novo: cinco instruções com tú e as mesmas cinco com usted, como se fossem para um diretor."),
        "entrega": "texto",
        "ficha": tabela(["Verbo", "tú +", "tú –", "usted +", "usted –"], [["hablar", "habla", "no hables", "hable", "no hable"], ["comer", "come", "no comas", "coma", "no coma"], ["escribir", "escribe", "no escribas", "escriba", "no escriba"], ["hacer", "haz", "no hagas", "haga", "no haga"], ["ir", "ve", "no vayas", "vaya", "no vaya"], ["decir", "di", "no digas", "diga", "no diga"], ["poner", "pon", "no pongas", "ponga", "no ponga"], ["llegar", "llega", "no llegues", "llegue", "no llegue"]])
        + '<div class="grid2"><div class="card"><p class="k">O truque da forma «yo»</p><p style="margin:0"><span class="es">hago → no hagas · tengo → no tengas · pongo → no pongas · digo → no digas</span></p></div>'
        + '<div class="card dark"><p class="k">Os pronomes mudam de lugar</p><p style="margin:0"><span class="es">hazlo × no lo hagas · dímelo × no me lo digas · mándasela × no se la mandes</span></p></div></div>',
        "banco": ["no hagas", "no vayas", "no digas", "no pongas", "no tengas", "no llegues", "no te quedes callado, -a", "no lo hagas", "no se lo digas", "pregúntaselo", "muéstrasela", "conectarse", "probar el micrófono"],
        "erros": [("no haz · no ve · no di", "no hagas · no vayas · no digas"), ("no hablas", "no hables"), ("no mándasela", "no se la mandes")],
    },
    # ---------------------------------------------------------------- AULA 3
    {
        "n": 3,
        "titulo": "Se dice, se usa: o se impessoal",
        "lead": "O «vende-se» do espanhol para costumes, processos e avisos. E a concordância: se venden casas.",
        "historia": [
            fill("¿Aquí cómo ___ dice «crachá»?", ["se"]),
            fill("Aquí ___ come a las dos.", ["se"]),
            mc("Se ___ las facturas a Madrid.", ["envían", "envía", "envían/envía"], 0, "O verbo concorda com a coisa: las facturas."),
            fill("Se ___ (necesitar) dos firmas.", ["necesitan"]),
            mc("«Procuram-se voluntários»:", ["Se buscan voluntarios.", "Se busca voluntarios.", "Buscan-se voluntarios."], 0),
            mc("«¿Quién se anima?» significa:", ["quem topa?", "quem está animado?", "quem se mexe?"], 0),
            mc("Ouça a Camila. Como se pedem os reembolsos?", ["preenche-se um formulário e enviam-se as notas a Madri", "pede-se ao Javier por telefone", "paga-se e depois se esquece"], 0,
               "«Se llena un formulario y se envían las facturas a Madrid.»", audio="Se llena un formulario y se envían las facturas a Madrid. Se necesitan dos firmas.", voz="mx"),
        ],
        "trabalho": [
            fill("«Alugam-se salas de reunião» → Se ___ salas de reuniones.", ["alquilan"]),
            fill("«Como se escreve o seu sobrenome?» → ¿Cómo se ___ su apellido?", ["escribe"]),
            corr("Corrija o anúncio: «Se busca diseñadores con experiencia».", ["Se buscan diseñadores con experiencia"]),
            mc("«Aqui se trabalha em inglês e espanhol»:", ["Aquí se trabaja en inglés y en español.", "Aquí se trabajan en inglés y en español.", "Aquí trabaja-se en inglés y español."], 0, "Costume geral, sem coisa: singular."),
            mc("«La factura», no trabalho, é:", ["a nota fiscal", "a fatura do cartão", "a fábrica"], 0),
        ],
        "missao": ("Um manual cultural do Brasil", "Escreva um «manual cultural» do Brasil para um colega hispano, com oito frases com «se»: horários, cumprimentos, refeições, pontualidade, como se fala com o chefe."),
        "prof": ("Um processo interno", "Explique, com «se», como funciona um processo interno da sua empresa: «Primero se abre una solicitud, se adjuntan los documentos y se espera la aprobación»."),
        "entrega": "texto",
        "ficha": tabela(["Uso", "Estrutura", "Exemplo"], [["costume, geral", "se + verbo (singular)", "Aquí se come a las dos. Se trabaja mucho."], ["com uma coisa", "se + verbo singular + coisa singular", "Se necesita una firma."], ["com várias coisas", "se + verbo plural + coisas plural", "Se necesitan dos firmas."], ["pergunta de uso", "¿Cómo se…?", "¿Cómo se dice? ¿Cómo se escribe?"]])
        + '<div class="card dark"><p class="k">A concordância</p><p style="margin:0"><s>se vende casas</s> → <span class="es">se venden casas · se alquilan oficinas · se buscan voluntarios</span></p></div>',
        "banco": ["¿cómo se dice?", "¿cómo se escribe?", "se necesita · se necesitan", "se busca · se buscan", "se alquila", "el gafete (México)", "el reembolso", "la factura", "llenar un formulario", "la firma", "¿quién se anima?"],
        "erros": [("se vende casas", "se venden casas"), ("se necesita dos firmas", "se necesitan dos firmas")],
    },
    # ---------------------------------------------------------------- AULA 4
    {
        "n": 4,
        "titulo": "Explicar um processo passo a passo",
        "lead": "Conectores de processo, antes de e después de com infinitivo, una vez que e o volver a + infinitivo.",
        "historia": [
            mc("___, el cliente nos manda el briefing.", ["Primero", "Por último", "Una vez que"], 0),
            mc("Antes de ___, las revisa la directora de arte.", ["enviarlas", "que las envía", "envíarlas"], 0, "Antes de + infinitivo."),
            fill("Después de la revisión, ___ presentamos al cliente. (las propuestas)", ["se las"]),
            fill("Se ___ (hacer) los ajustes.", ["hacen"]),
            fill("«Reenvia-se» → Se vuelve ___ enviar.", ["a"]),
            fill("___ que el cliente aprueba, se programa el lanzamiento.", ["Una vez", "una vez"]),
            mc("Ouça a Camila. Quanto tempo leva todo o processo?", ["entre três e quatro semanas", "uma semana", "dois meses"], 0,
               "«Normalmente, entre tres y cuatro semanas.»", audio="Una vez que el cliente aprueba la versión final, se programa el lanzamiento. Por último, medimos los resultados. Normalmente, entre tres y cuatro semanas.", voz="mx"),
        ],
        "trabalho": [
            fill("«Antes de assinar, leia o contrato» → Antes de ___, lee el contrato.", ["firmar"]),
            mc("«Depois de aprovar o orçamento, compramos o material»:", ["Después de aprobar el presupuesto, compramos el material.", "Después aprobar el presupuesto, compramos el material.", "Después de que aprobamos el presupuesto, compramos el material."], 0),
            fill("«Por último, enviamos o relatório ao cliente» → Por ___, le enviamos el informe al cliente.", ["último"]),
            order("Monte a etapa do processo de compra:", "A continuación, se elige la mejor opción.", "Se impessoal + conector."),
            match("Ligue a função ao conector:", [["começar", "en primer lugar"], ["continuar", "a continuación"], ["condição de etapa", "una vez que"], ["terminar", "por último"]]),
        ],
        "missao": ("Um processo em seis etapas", "Escolha um processo do seu dia a dia, como renovar um documento, organizar uma viagem ou fazer compras do mês, e explique em seis etapas, com seis conectores diferentes. Depois grave em áudio."),
        "prof": ("Um processo da minha área", "Explique um processo da sua área para um colega novo de outro país: como se aprova um orçamento, como se contrata um fornecedor, como se publica um conteúdo. Até um minuto e meio."),
        "entrega": "audio_texto",
        "ficha": tabela(["Função", "Conectores", "Exemplo"], [["começar", "primero · en primer lugar · para empezar", "Primero, el cliente manda el briefing."], ["continuar", "a continuación · luego · después · en segundo lugar", "A continuación, preparamos las propuestas."], ["anterioridade", "antes de + infinitivo · antes de + substantivo", "Antes de enviarlas… · Antes de la reunión…"], ["posterioridade", "después de + infinitivo · después de + substantivo", "Después de revisarlas… · Después de la revisión…"], ["condição de etapa", "una vez que + verbo conjugado", "Una vez que el cliente aprueba…"], ["terminar", "por último · finalmente · al final", "Por último, medimos los resultados."]])
        + '<div class="card"><p class="k">As três ferramentas juntas</p><p style="margin:0">O «se» para as etapas gerais (<span class="es">se hacen los ajustes</span>), o «nosotros» para quem faz (<span class="es">preparamos</span>) e os pronomes para não repetir (<span class="es">se las presentamos</span>).</p></div>',
        "banco": ["en primer lugar", "a continuación", "antes de + inf.", "después de + inf.", "una vez que", "por último", "volver a + inf.", "el briefing", "la propuesta", "los ajustes", "aprobar", "programar", "medir resultados"],
        "erros": [("antes de que envío", "antes de enviar"), ("después revisar", "después de revisar")],
    },
]
