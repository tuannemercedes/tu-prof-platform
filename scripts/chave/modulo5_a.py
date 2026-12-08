"""Espanhol Chave · Módulo 5 · aulas 1 a 6 (roteiro de 28/11/2026). Abre a Ampliação."""
from base import corr, fill, match, mc, multi, order, vf
from gerar import tabela

AULAS_A = [
    # ---------------------------------------------------------------- AULA 1
    {
        "n": 1,
        "titulo": "Ayer trabajé: o passado mais usado",
        "lead": "O pretérito indefinido dos verbos regulares, o acento que muda o tempo e os marcadores do passado.",
        "historia": [
            fill("Ayer yo ___ (trabajar) hasta tarde.", ["trabajé"], "O acento no «é» é o que faz o passado: trabajo (presente) × trabajé (passado)."),
            mc("¿Tú ___ el mole negro? (probar)", ["probaste", "probastes", "probó"], 0, "O «tú» do passado não tem S no fim: probaste."),
            fill("Valeria ___ (comer) dos platos.", ["comió"]),
            fill("Ellas ___ (volver) el domingo.", ["volvieron"]),
            mc("«Trabajo ayer» está:", ["errado: o certo é «trabajé ayer»", "certo", "certo só no México"], 0, "Sem acento, «trabajo» é presente: eu trabalho."),
            mc("«Ontem à noite» em espanhol:", ["anoche", "ayer noche", "antenoche"], 0, "Anoche. E «anteontem» é «anteayer»."),
            mc("Ouça a Camila. Quando elas chegaram a Oaxaca?", ["na sexta à noite", "no sábado de manhã", "no domingo"], 0,
               "«Llegamos el viernes por la noche.»", audio="¡Increíble! Llegamos el viernes por la noche. El sábado visitamos Monte Albán y caminamos toda la mañana.", voz="mx"),
        ],
        "trabalho": [
            mc("«Apresentei os resultados na segunda»:", ["Presenté los resultados el lunes.", "Presento los resultados el lunes.", "Presenté los resultados en el lunes."], 0, "Dia da semana sem «en»: el lunes."),
            fill("«Vocês enviaram o contrato?» → ¿___ el contrato? (enviar, ustedes)", ["Enviaron", "enviaron"]),
            corr("Corrija: «El cliente aprobo la propuesta ayer».", ["El cliente aprobó la propuesta ayer"], "Aprobó, com acento: é o que diferencia de «apruebo»."),
            order("Monte o resumo da semana para o gestor:", "El lunes presenté el informe y el viernes enviamos la propuesta.", "Nosotros: enviamos serve para o presente e o passado; o «el viernes» resolve."),
            match("Ligue os marcadores ao português:", [["anteayer", "anteontem"], ["anoche", "ontem à noite"], ["la semana pasada", "a semana passada"], ["el año pasado", "o ano passado"]]),
        ],
        "missao": ("O meu dia de ontem", "Escreva seis frases sobre o seu dia de ontem com verbos regulares: a que horas chegou, com quem falou, o que comeu, o que comprou, quando voltou para casa. Marque o acento em todas."),
        "prof": ("A minha semana de trabalho", "Escreva o resumo da sua última semana de trabalho para um gestor da Colômbia: «El lunes presenté…, el miércoles terminamos…, el viernes enviamos…»."),
        "entrega": "texto",
        "ficha": tabela(["Pessoa", "-ar · trabajar", "-er · comer", "-ir · vivir"], [["yo", "trabajé", "comí", "viví"], ["tú", "trabajaste", "comiste", "viviste"], ["usted, él, ella", "trabajó", "comió", "vivió"], ["nosotros", "trabajamos", "comimos", "vivimos"], ["ustedes, ellos", "trabajaron", "comieron", "vivieron"]])
        + '<div class="grid2"><div class="card"><p class="k">O acento muda o tempo</p><p style="margin:0"><span class="es">trabajo</span> = eu trabalho · <span class="es">trabajó</span> = ele trabalhou. Na fala, é a sílaba forte; na escrita, o acento.</p></div>'
        + '<div class="card"><p class="k">Marcadores</p><p style="margin:0"><span class="es">anteayer · ayer · anoche · el lunes pasado · la semana pasada · el mes pasado · el año pasado · en 2020 · hace dos días</span></p></div></div>'
        + '<p class="nota">«Trabajamos» é presente e passado: o contexto decide. «Ayer trabajamos.»</p>',
        "banco": ["ayer", "anteayer", "anoche", "la semana pasada", "el mes pasado", "el año pasado", "trabajé · trabajó", "comí · comió", "volví", "llegamos", "probar", "descansar", "¡increíble!"],
        "erros": [("trabajastes", "trabajaste"), ("trabajo ayer", "trabajé ayer"), ("comiu", "comió")],
    },
    # ---------------------------------------------------------------- AULA 2
    {
        "n": 2,
        "titulo": "Fui, tuve, hice: os irregulares essenciais",
        "lead": "Os doze irregulares que mais aparecem quando contamos uma história. Comece pelas formas «yo» e «él».",
        "historia": [
            fill("El domingo nosotros ___ (ir) a Hierve el Agua.", ["fuimos"], "Ser e ir têm o mesmo passado, como em português."),
            mc("___ mucho calor.", ["Hizo", "Hació", "Hice"], 0, "Hizo, com Z: o passado de «hace calor»."),
            fill("Valeria no ___ (poder) dormir.", ["pudo"]),
            fill("Yo ___ (tener) que caminar media hora.", ["tuve"]),
            fill("¿Qué ___ (decir) ella?", ["dijo"]),
            mc("«Eu fiz»:", ["hice", "hací", "hizo"], 0, "Hice (yo) · hizo (él). Nunca «hací»."),
            mc("Ouça a Camila. Por que a Valeria não dormiu na última noite?", ["o hotel pôs música até as duas", "fez muito calor", "ela teve que trabalhar"], 0,
               "«¡El hotel puso música hasta las dos!»", audio="Ella estuvo feliz todo el tiempo, pero la última noche no pudo dormir: ¡el hotel puso música hasta las dos!", voz="mx"),
        ],
        "trabalho": [
            fill("«Fiz a apresentação ontem» → ___ la presentación ayer.", ["Hice", "hice"]),
            mc("«Não pude participar da reunião»:", ["No pude participar en la reunión.", "No podí participar en la reunión.", "No puede participar en la reunión."], 0, "Pude (yo). «Puede» é presente."),
            corr("Corrija: «El director dició que sí».", ["El director dijo que sí"], "Decir: dije, dijo, dijeron."),
            match("Ligue o infinitivo à forma «yo»:", [["poner", "puse"], ["saber", "supe"], ["venir", "vine"], ["traer", "traje"]]),
            mc("Ouça o resumo da viagem de trabalho. Quantas reuniões a pessoa teve?", ["três", "duas", "cinco"], 0,
               "«Tuve tres reuniones.»", audio="Fui a Bogotá el martes, estuve dos días, tuve tres reuniones e hice una presentación para el equipo comercial.", voz="co_m"),
        ],
        "missao": ("O último lugar que visitei", "Grave um áudio de um minuto sobre o último lugar que você visitou: onde foi, como foi, o tempo que fez, o que você teve que fazer e o que não pôde fazer. Pelo menos cinco irregulares."),
        "prof": ("A última viagem de trabalho", "Grave como foi a sua última viagem de trabalho ou o último evento da sua área: «Fui a…, estuve dos días, tuve tres reuniones, hice una presentación…»."),
        "entrega": "audio",
        "ficha": tabela(["Pessoa", "ser · ir", "tener", "estar", "hacer", "poder"], [["yo", "fui", "tuve", "estuve", "hice", "pude"], ["tú", "fuiste", "tuviste", "estuviste", "hiciste", "pudiste"], ["usted, él, ella", "fue", "tuvo", "estuvo", "hizo", "pudo"], ["nosotros", "fuimos", "tuvimos", "estuvimos", "hicimos", "pudimos"], ["ustedes, ellos", "fueron", "tuvieron", "estuvieron", "hicieron", "pudieron"]])
        + tabela(["Verbo", "yo", "él, ella", "ellos"], [["poner", "puse", "puso", "pusieron"], ["saber", "supe", "supo", "supieron"], ["querer", "quise", "quiso", "quisieron"], ["venir", "vine", "vino", "vinieron"], ["decir", "dije", "dijo", "dijeron"], ["traer", "traje", "trajo", "trajeron"], ["dar · ver", "di · vi", "dio · vio", "dieron · vieron"]])
        + '<div class="card"><p class="k">As armadilhas</p><p style="margin:0">fiz → <span class="es">hice</span> · fez → <span class="es">hizo</span> · teve → <span class="es">tuvo</span> · trouxe → <span class="es">trajo</span>. Sem acento nenhum: hizo, tuvo, estuvo.</p></div>',
        "banco": ["fui · fue", "tuve · tuvo", "estuve · estuvo", "hice · hizo", "pude · pudo", "puse · puso", "supe · supo", "quise · quiso", "vine · vino", "dije · dijo", "traje · trajo", "di · dio", "vi · vio", "valer la pena", "lo mejor del viaje", "la reseña"],
        "erros": [("hació · hací", "hizo · hice"), ("dijieron", "dijeron"), ("estuvió", "estuvo")],
    },
    # ---------------------------------------------------------------- AULA 3
    {
        "n": 3,
        "titulo": "Hoy he trabajado: o pretérito perfecto",
        "lead": "Haber + particípio para o que aconteceu num período que ainda não terminou. E por que «tenho trabalhado» não é «he trabajado».",
        "historia": [
            fill("Esta semana nosotros ___ revisado la propuesta.", ["hemos"]),
            fill("¿___ visto mi correo? (tú)", ["Has", "has"]),
            fill("Particípio de «hacer»:", ["hecho"]),
            mc("Particípio de «escribir»:", ["escrito", "escribido", "escribiendo"], 0, "Irregulares: hecho, dicho, visto, escrito, puesto, vuelto, abierto, roto, resuelto."),
            mc("Qual ordem está certa?", ["Ya lo he leído.", "He ya lo leído.", "Lo he ya leído."], 0, "Haber e o particípio andam sempre juntos."),
            mc("Ouça o Javier. O que a equipe dele achou da proposta?", ["gostaram, mas têm dúvidas sobre o orçamento", "não gostaram", "ainda não leram"], 0,
               "«Nos ha gustado mucho. Pero hemos tenido algunas dudas sobre el presupuesto.»", audio="Nos ha gustado mucho. Pero hemos tenido algunas dudas sobre el presupuesto. ¿Has visto mi correo?", voz="es2"),
            mc("«Tenho trabalhado muito ultimamente»:", ["Últimamente estoy trabajando mucho.", "He trabajado mucho últimamente.", "Tengo trabajado mucho."], 0, "O «tenho trabalhado» (ação repetida até agora) não é o perfecto do espanhol."),
        ],
        "trabalho": [
            fill("«Hoje tive três reuniões» (para a Espanha) → Hoy ___ tenido tres reuniones.", ["he"]),
            mc("«Já enviamos o relatório»:", ["Ya hemos enviado el informe.", "Ya hemos enviados el informe.", "Hemos ya enviado el informe."], 0, "O particípio não concorda: enviado."),
            fill("«Vocês viram a nova versão?» → ¿___ visto la nueva versión?", ["Han", "han"]),
            corr("Corrija: «Esta semana hemos hacido tres entregas».", ["Esta semana hemos hecho tres entregas"], "Hacer → hecho."),
            multi("Marque os marcadores de período que ainda não terminou:", ["hoy", "esta semana", "ayer", "este mes"], [0, 1, 3], "«Ayer» já terminou: pede o indefinido."),
        ],
        "missao": ("O balanço de hoje", "No fim do dia, escreva o seu «balanço de hoje» com cinco frases no pretérito perfecto: o que você fez, o que leu, com quem falou, o que resolveu e o que ainda não fez."),
        "prof": ("O resumo semanal para a Espanha", "Escreva o resumo semanal para um cliente da Espanha: «Esta semana hemos terminado…, hemos tenido…, todavía no hemos recibido…»."),
        "entrega": "texto",
        "ficha": tabela(["Pessoa", "haber", "+ particípio"], [["yo", "he", "he trabajado"], ["tú", "has", "has comido"], ["usted, él, ella", "ha", "ha vivido"], ["nosotros", "hemos", "hemos revisado"], ["ustedes, ellos", "han", "han tenido"]])
        + '<div class="card"><p class="k">Particípios irregulares</p><p style="margin:0"><span class="es">hecho · dicho · visto · escrito · puesto · vuelto · abierto · roto · muerto · resuelto</span></p></div>'
        + '<div class="card dark"><p class="k">Tenho trabalhado × he trabajado</p><p style="margin:0">«Tenho trabalhado muito» (repetição até agora) → <span class="es">Últimamente estoy trabajando mucho</span>. «Hoje trabalhei oito horas» → <span class="es">Hoy he trabajado ocho horas</span>.</p></div>',
        "banco": ["he · has · ha", "hemos · han", "hecho", "dicho", "visto", "escrito", "puesto", "vuelto", "abierto", "roto", "resuelto", "¿qué te ha parecido?", "el presupuesto", "últimamente"],
        "erros": [("he hacido", "he hecho"), ("he escribido", "he escrito"), ("tenho trabalhado → he trabajado", "últimamente estoy trabajando")],
    },
    # ---------------------------------------------------------------- AULA 4
    {
        "n": 4,
        "titulo": "Espanha e América: qual passado escolher",
        "lead": "O perfecto da Espanha e o indefinido da América Latina para o «hoje», o vosotros para reconhecer e a recomendação da Tu Prof.",
        "historia": [
            mc("«Esta mañana fui al gimnasio» soa mais:", ["América Latina", "Espanha"], 0, embaralhar=False),
            mc("«Hoy he llegado tarde» soa mais:", ["Espanha", "América Latina"], 0, embaralhar=False),
            fill("Vosotros ___ (trabajar) juntos.", ["trabajáis"], "Vosotros: -áis, -éis, -ís."),
            mc("Na América Latina, para um grupo de amigos:", ["ustedes", "vosotros"], 0, "Na América, ustedes serve para qualquer grupo.", embaralhar=False),
            mc("«Vale», na boca do Javier:", ["ok, combinado", "vale-refeição", "custa"], 0),
            mc("«Ayer he trabajado mucho» soa:", ["estranho nas duas regiões", "natural na Espanha", "natural na América Latina"], 0, "Com «ayer», todo mundo usa o indefinido: ayer trabajé."),
            mc("Ouça. Espanha ou América Latina?", ["Espanha", "América Latina"], 0, "«Vale, os llamo luego»: vale e os são da Espanha.", audio="Vale, os llamo luego.", voz="es2", embaralhar=False),
        ],
        "trabalho": [
            mc("A equipe de Madri escreve: «¿Habéis recibido el informe?». Significa:", ["vocês receberam o relatório?", "vocês têm o relatório?", "nós recebemos o relatório?"], 0),
            fill("Para a equipe de Bogotá: «Vocês receberam o relatório?» → ¿___ el informe?", ["Recibieron", "recibieron"]),
            mc("«Os escribo mañana», na versão para a América Latina:", ["Les escribo mañana.", "Os escribo mañana.", "Vos escribo mañana."], 0),
            mc("Ouça. Espanha ou América Latina?", ["América Latina", "Espanha"], 0, "Indefinido para «esta mañana»: América Latina.", audio="Esta mañana llegué tarde a la oficina.", voz="mx2", embaralhar=False),
            mc("Você trabalha sobretudo com clientes do México e da Colômbia. A recomendação da Tu Prof:", ["indefinido como base para o «hoje»", "perfecto para tudo", "vosotros com os grupos"], 0, "O importante é ser coerente na mesma conversa."),
        ],
        "missao": ("O meu dia, duas versões", "Escreva o seu dia de hoje duas vezes: uma versão como diria o Javier, em Madri, e outra como diria o Diego, na Cidade do México. Depois escolha qual vai ser a sua."),
        "prof": ("O mesmo update, dois lados do oceano", "Escreva o mesmo update curto de projeto para uma equipe em Madri e para outra em Bogotá, ajustando o passado e o tratamento (vosotros × ustedes)."),
        "entrega": "texto",
        "ficha": tabela(["Situação", "Espanha", "América Latina"], [["hoje, esta semana", "Hoy he trabajado mucho.", "Hoy trabajé mucho."], ["ontem, semana passada", "Ayer trabajé mucho.", "Ayer trabajé mucho."], ["experiência de vida", "¿Has estado en México?", "¿Has estado en México? · ¿Estuviste en México?"]])
        + '<div class="grid2"><div class="card"><p class="k">Vosotros: só para reconhecer</p><p style="margin:0"><span class="es">trabajáis · coméis · vivís · habéis hecho · sois · estáis</span>. O pronome «os» = les, las: <span class="es">os dejo, os escribo</span>.</p></div>'
        + '<div class="card"><p class="k">A recomendação da Tu Prof</p><p style="margin:0">Fala mais com a América Latina? Indefinido como base. Trabalha com a Espanha? Perfecto para o «hoje» e a semana. Coerência na mesma conversa.</p></div></div>',
        "banco": ["vosotros, -as", "trabajáis · coméis · vivís", "habéis", "sois · estáis", "os (a vosotros)", "vale (Espanha)", "guay (Espanha)", "tardísimo", "quedarse en casa", "os dejo"],
        "erros": [("ayer he ido", "ayer fui"), ("vosotros com latino-americanos", "ustedes")],
    },
    # ---------------------------------------------------------------- AULA 5
    {
        "n": 5,
        "titulo": "Contar o fim de semana: os ajustes do passado",
        "lead": "Busqué, llegué, empecé (a escrita muda), pidió e durmió (a vogal muda) e leyó (o i vira y).",
        "historia": [
            mc("Yo ___ departamento. (buscar)", ["busqué", "buscé", "busqué/buscé"], 0, "-car → qu no «yo»: busqué."),
            fill("Yo ___ (llegar) a las nueve.", ["llegué"]),
            fill("Yo ___ (empezar) la mudanza el domingo.", ["empecé"]),
            mc("Su hijo se ___ en el sofá. (dormir)", ["durmió", "dormió", "duerme"], 0, "Verbos em -ir mudam a vogal em «él» e «ellos»: durmió."),
            fill("Los demás ___ (pedir) helado.", ["pidieron"]),
            fill("Ella ___ (leer) un libro.", ["leyó"]),
            mc("Ouça o Martín. Quantas pessoas foram ao asado?", ["doze", "duas", "nove"], 0,
               "«Vinieron doce personas.»", audio="¡Muy bien! Vinieron doce personas. Mi hijo menor se durmió en el sofá a las nueve y los demás pidieron helado a las once.", voz="ar_m"),
        ],
        "trabalho": [
            fill("«Eu expliquei o processo» → ___ el proceso.", ["Expliqué", "expliqué"]),
            fill("«O cliente pediu um desconto» → El cliente ___ un descuento.", ["pidió"]),
            corr("Corrija: «Yo organizé la reunión».", ["Yo organicé la reunión", "Organicé la reunión"], "-zar → c no «yo»: organicé."),
            mc("«Ele voltou cedo»:", ["Él volvió temprano.", "Él vuelvió temprano.", "Él volvé temprano."], 0, "Verbos em -er não mudam a raiz no passado: volvió."),
            multi("Marque as formas certas:", ["pagué", "prefirió", "pedió", "leyeron"], [0, 1, 3], "Pedir → pidió."),
        ],
        "missao": ("O meu último fim de semana", "Escreva o seu último fim de semana em oito frases, usando pelo menos dois verbos de cada grupo da aula. Poste na comunidade e responda a um colega com uma pergunta no passado."),
        "prof": ("A reunião difícil", "Escreva o resumo de uma reunião difícil: o que o cliente pidió, o que a equipe explicó, quem prefirió outra opção e como ela empezó e terminó."),
        "entrega": "texto",
        "ficha": tabela(["Terminação", "Verbos", "yo", "mas él"], [["-car → qu", "buscar · tocar · explicar", "busqué · toqué · expliqué", "buscó"], ["-gar → gu", "llegar · pagar · jugar", "llegué · pagué · jugué", "llegó"], ["-zar → c", "empezar · almorzar · organizar", "empecé · almorcé · organicé", "empezó"]])
        + tabela(["Verbo (-ir)", "yo", "él, ella", "ellos"], [["pedir", "pedí", "pidió", "pidieron"], ["preferir", "preferí", "prefirió", "prefirieron"], ["dormir", "dormí", "durmió", "durmieron"], ["divertirse", "me divertí", "se divirtió", "se divirtieron"]])
        + '<div class="card"><p class="k">O i vira y entre vogais</p><p style="margin:0"><span class="es">leer → leyó · oír → oyeron · caer → se cayó · construir → construyeron</span></p></div>'
        + '<p class="nota">A raiz muda no passado só nos verbos em -ir. Pensar, volver e empezar ficam regulares: pensé, volvió, empezó.</p>',
        "banco": ["busqué", "llegué", "pagué", "empecé", "expliqué", "pidió · pidieron", "durmió", "prefirió", "se divirtió", "leyó", "se cayó", "el departamento (México)", "la mudanza", "elegir", "¿qué tal salió?"],
        "erros": [("llegé · empezé · buscé", "llegué · empecé · busqué"), ("dormió · pedió", "durmió · pidió"), ("leió · vuelvió", "leyó · volvió")],
    },
    # ---------------------------------------------------------------- AULA 6
    {
        "n": 6,
        "titulo": "Ya, todavía, alguna vez: experiências",
        "lead": "Perguntar e contar experiências com o perfecto. E a regra de ouro: disse quando, mudou para o indefinido.",
        "historia": [
            fill("¿___ has ido a Teotihuacán? (já)", ["Ya", "ya"]),
            fill("No, ___ no. (ainda)", ["todavía", "aún"]),
            fill("Nunca ___ subido a una pirámide. (yo)", ["he"]),
            mc("O Diego diz «fui en marzo», no indefinido, porque:", ["disse quando: momento concreto", "é mexicano", "é uma experiência de vida"], 0),
            mc("«Eu também não»:", ["Yo tampoco.", "Yo también no.", "Yo no también."], 0),
            mc("«Ya no tengo miedo» significa:", ["não tenho mais medo", "já não tinha medo", "ainda tenho medo"], 0, "«Ya no» = não mais."),
            mc("Ouça o Diego. Quando ele foi a Teotihuacán pela última vez?", ["em março, com os primos", "no mês passado, sozinho", "nunca foi"], 0,
               "«La última vez fui en marzo, con mis primos.»", audio="¡Pues yo he ido mil veces! La última vez fui en marzo, con mis primos.", voz="mx2"),
        ],
        "trabalho": [
            mc("«Você já usou essa ferramenta?»:", ["¿Ya has usado esta herramienta?", "¿Ya usaste esta ferramienta?", "¿Has ya usado esta herramienta?"], 0),
            fill("«Ainda não recebemos o pagamento» → Todavía no ___ recibido el pago.", ["hemos"]),
            corr("Corrija: «He trabajado en Bogotá en 2021».", ["Trabajé en Bogotá en 2021"], "Com data, indefinido."),
            mc("Na entrevista: «¿Ha trabajado alguna vez con equipos internacionales?». A melhor resposta:", ["Sí, he trabajado con equipos de Chile y México. En 2022 coordiné un proyecto con Santiago.", "Sí, trabajé alguna vez.", "Sí, he trabajado en 2022 con Chile."], 0, "Experiência no perfecto, detalhe no indefinido."),
            order("Monte a frase:", "No he trabajado nunca en otro país.", "«Nunca» depois do verbo pede o «no» antes."),
        ],
        "missao": ("¿Alguna vez has…?", "Escreva cinco perguntas «¿Alguna vez has…?» e poste na comunidade. Responda às de dois colegas, sempre com o detalhe no indefinido."),
        "prof": ("A pergunta da entrevista", "Prepare a resposta para «¿Ha trabajado alguna vez con equipos internacionales?»: uma frase de experiência no perfecto e duas de detalhe no indefinido."),
        "entrega": "texto",
        "ficha": tabela(["Marcador", "Exemplo", "Em português"], [["ya", "¿Ya has visto la nueva oficina?", "já"], ["todavía no · aún no", "Todavía no he terminado.", "ainda não"], ["alguna vez", "¿Alguna vez has trabajado en otro país?", "alguma vez, já"], ["nunca", "Nunca he estado en Chile. · No he estado nunca en Chile.", "nunca"], ["varias veces · mil veces", "He ido varias veces.", "várias vezes"]])
        + '<div class="grid2"><div class="card dark"><p class="k">A regra de ouro</p><p style="margin:0">Disse quando, mudou para o indefinido. <span class="es">He estado en Lima</span> (experiência) · <span class="es">Estuve en Lima en 2022</span> (momento concreto).</p></div>'
        + '<div class="card"><p class="k">Ya no · tampoco</p><p style="margin:0"><span class="es">Ya no trabajo allí</span> = não trabalho mais lá. <span class="es">Yo tampoco</span> = eu também não.</p></div></div>',
        "banco": ["ya", "todavía no", "aún no", "alguna vez", "nunca", "varias veces", "ya no", "tampoco", "la pirámide", "los chapulines", "pruébalo y me dices", "la herramienta"],
        "erros": [("¿Has estado en Lima en 2022?", "¿Estuviste en Lima en 2022?"), ("yo también no", "yo tampoco")],
    },
]
