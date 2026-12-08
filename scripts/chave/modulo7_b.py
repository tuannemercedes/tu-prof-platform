"""Espanhol Chave · Módulo 7 · aulas 5 a 10 (roteiro de 29/11/2026)."""
from base import corr, fill, match, mc, multi, order, vf
from gerar import tabela

AULAS_B = [
    # ---------------------------------------------------------------- AULA 5
    {
        "n": 5,
        "titulo": "Como funciona: aparelhos, apps e serviços",
        "lead": "O vocabulário digital e os dois falsos amigos que mais confundem: apagar é desligar, borrar é apagar.",
        "historia": [
            fill("Primero, ___ la app. (baixar, tú)", ["descargas"]),
            fill("Luego, ___ sesión con tu correo. (fazer login, tú)", ["inicias"]),
            mc("Si te equivocas, ___ la reserva. (deletar)", ["borras", "apagas", "desligas"], 0, "Borrar = apagar, deletar."),
            mc("Primero, la ___ con este botón. (ligar, no México)", ["prendes", "ligas", "apagas"], 0, "Prender (México) ou encender."),
            fill("Al final del día, ___ (desligue-a, tú), por favor.", ["apágala"]),
            mc("«Desligar o telefone»:", ["colgar", "apagar el teléfono", "borrar"], 0),
            mc("Ouça o Diego. Por que a Renata se assustou?", ["achou que «apagar» a impressora ia apagar os documentos", "a impressora quebrou", "perdeu a senha"], 0,
               "«No, apagar es desconectarla. Tus documentos no se borran.»", audio="No, apagar es desconectarla. Tus documentos no se borran.", voz="mx2"),
        ],
        "trabalho": [
            mc("«Não apague o arquivo, é a versão final»:", ["No borres el archivo, es la versión final.", "No apagues el archivo, es la versión final.", "No borras el archivo, es la versión final."], 0),
            fill("«O sistema travou» (México) → El sistema se ___.", ["trabó"]),
            mc("«Suba o documento na pasta compartilhada»:", ["Sube el documento a la carpeta compartida.", "Baja el documento en la carpeta compartida.", "Sube el documento en la pasta compartida."], 0),
            match("Ligue o português ao espanhol:", [["ligar (o computador)", "encender"], ["desligar", "apagar"], ["apagar (um arquivo)", "borrar"], ["fazer login", "iniciar sesión"]]),
            mc("«Ligue para o suporte»:", ["Llama al soporte.", "Liga al soporte.", "Enciende el soporte."], 0, "Ligar para alguém: llamar."),
        ],
        "missao": ("Um aplicativo que uso todo dia", "Grave um áudio de um minuto explicando como usar um aplicativo que você usa todo dia, como o do banco, de transporte ou de entrega, para um amigo hispano que acabou de chegar ao Brasil."),
        "prof": ("Uma ferramenta da empresa", "Explique a um colega de outro país como acessar e usar uma ferramenta da sua empresa (CRM, intranet, sistema de chamados): como entrar, onde clicar, o que não fazer e a quem pedir ajuda."),
        "entrega": "audio",
        "ficha": tabela(["Português", "Espanhol", "Observação"], [["ligar", "encender · prender (México)", "ligar para alguém: llamar"], ["desligar", "apagar", "o telefone: colgar"], ["apagar, deletar", "borrar · eliminar", "«borrador» é rascunho"], ["baixar · subir", "descargar · subir, cargar", "«cargar el celular»: carregar a bateria"], ["fazer login", "iniciar sesión · entrar", "sair: cerrar sesión"], ["apertar, clicar", "pulsar · presionar · hacer clic", "«apretar» também se usa"], ["senha", "la contraseña", "o PIN: la clave"], ["o computador", "la computadora (América) · el ordenador (Espanha)", "«la compu», informal no México"]])
        + '<div class="card"><p class="k">Suporte técnico</p><p style="margin:0"><span class="es">No funciona. · Se trabó (México) · Se colgó (Espanha) · ¿Ya probaste reiniciarla?</span></p></div>',
        "banco": ["apagar = desligar", "borrar = apagar", "encender · prender", "colgar", "descargar", "subir un archivo", "iniciar sesión", "cerrar sesión", "la contraseña", "pulsar", "la carpeta compartida", "se trabó (México)", "reiniciar", "el borrador"],
        "erros": [("apagué el archivo (deletei)", "borré el archivo"), ("ligar (telefonar)", "llamar"), ("la computador", "la computadora")],
    },
    # ---------------------------------------------------------------- AULA 6
    {
        "n": 6,
        "titulo": "Regras e normas: se puede, está prohibido",
        "lead": "Permitido, obrigatório, proibido e desnecessário. E o falso amigo «contestar», que é responder.",
        "historia": [
            mc("___ usar la cocina todo el día.", ["Se puede", "Está prohibido", "Es obligatorio"], 0),
            fill("___ lavar lo que se usa. (obrigação geral)", ["Hay que", "hay que"]),
            fill("Es ___ reservar las salas en la app.", ["obligatorio"]),
            fill("Está ___ fumar en la terraza.", ["prohibido"]),
            mc("«No hace falta que lo conteste» significa:", ["não precisa atender", "é proibido atender", "tem que atender"], 0),
            mc("«Contestar el teléfono»:", ["atender o telefone", "questionar o telefone", "desligar o telefone"], 0, "Contestar = responder."),
            mc("Ouça a Lucía. Quantas horas seguidas se pode reservar uma sala?", ["no máximo duas", "quatro", "o dia todo"], 0,
               "«No se permite reservar más de dos horas seguidas.»", audio="Es obligatorio reservarlas en la app. No se permite reservar más de dos horas seguidas.", voz="co"),
        ],
        "trabalho": [
            fill("«É obrigatório usar o crachá» → Es ___ usar el gafete.", ["obligatorio"]),
            mc("«Não precisa imprimir o relatório»:", ["No hace falta imprimir el informe.", "No tiene que imprimir el informe está prohibido.", "Está prohibido imprimir el informe."], 0),
            fill("«O cliente não respondeu ao e-mail» → El cliente no ___ el correo.", ["contestó"]),
            mc("«No tienes que venir el viernes» significa:", ["você não precisa vir", "você não pode vir", "você tem que vir"], 0, "Para proibir: no puedes venir."),
            mc("«O cliente questionou o preço»:", ["El cliente cuestionó el precio.", "El cliente contestó el precio.", "El cliente preguntó el precio."], 0),
        ],
        "missao": ("As normas da casa", "Escreva as «normas da casa» de um lugar que você conhece bem, como o seu prédio, a sua academia ou a sua casa para visitas: oito normas, com pelo menos uma de cada grau."),
        "prof": ("Três políticas da empresa", "Explique a um colega estrangeiro três políticas reais da sua empresa (home office, viagens, reembolsos, segurança da informação), com o que se pode, o que é obrigatório e o que não é necessário."),
        "entrega": "texto",
        "ficha": tabela(["Grau", "Estruturas", "Exemplo"], [["permitido", "se puede · está permitido · se permite · puede + inf.", "Se puede usar la cocina."], ["obrigatório", "hay que · tiene que · es obligatorio · es necesario", "Es obligatorio reservar."], ["proibido", "no se puede · no se permite · está prohibido · prohibido + inf.", "Está prohibido fumar."], ["desnecessário", "no hace falta · no es necesario · no tiene que", "No hace falta contestar."]])
        + '<div class="grid2"><div class="card dark"><p class="k">Contestar × cuestionar</p><p style="margin:0"><span class="es">contestar el correo</span> = responder · <span class="es">cuestionar el precio</span> = questionar</p></div>'
        + '<div class="card"><p class="k">O tom</p><p style="margin:0">«Está prohibido» é para placas. Na conversa: <span class="es">aquí no se suele…, le pido que no…, mejor no…</span></p></div></div>',
        "banco": ["se puede", "está permitido", "hay que", "es obligatorio", "está prohibido", "no se permite", "no hace falta", "contestar = responder", "cuestionar", "las normas", "registrar", "seguidas (horas)"],
        "erros": [("no tiene que (para proibir)", "no puede · está prohibido"), ("contestar (questionar)", "cuestionar"), ("es prohibido", "está prohibido")],
    },
    # ---------------------------------------------------------------- AULA 7
    {
        "n": 7,
        "titulo": "Mañana lloverá: o futuro simples",
        "lead": "Infinitivo + é, ás, á, emos, án. Os dez irregulares, quando preferir «ir a» e o futuro de suposição.",
        "historia": [
            fill("En marzo ___ (abrir, nosotros) la oficina.", ["abriremos"]),
            mc("A final de año ___ diez personas.", ["tendremos", "teneremos", "tenemos"], 0, "Tener → tendr-."),
            mc("¿Y yo qué ___?", ["haré", "haceré", "hacré"], 0, "Hacer → har-."),
            fill("___ (venir, tú) dos semanas a Madrid.", ["Vendrás", "vendrás"]),
            fill("___ (haber) más proyectos, no menos.", ["Habrá", "habrá"]),
            mc("«Estará en otra reunión», sobre o Diego, significa:", ["deve estar em outra reunião", "vai estar numa reunião amanhã", "estava numa reunião"], 0, "Futuro de suposição sobre o presente."),
            mc("Ouça o Javier. Quantas pessoas a equipe terá no começo?", ["quatro", "dez", "duas"], 0,
               "«Al principio seremos cuatro personas, y a final de año tendremos diez.»", audio="Os cuento el plan. En marzo abriremos la oficina. Al principio seremos cuatro personas, y a final de año tendremos diez.", voz="es2"),
        ],
        "trabalho": [
            fill("«Enviarei a proposta amanhã» → Le ___ la propuesta mañana.", ["enviaré"]),
            fill("«O projeto terminará em junho» → El proyecto ___ en junio.", ["terminará"]),
            mc("«Poderemos entregar em duas semanas»:", ["Podremos entregar en dos semanas.", "Poderemos entregar en dos semanas.", "Podríamos entregar en dos semanas."], 0),
            match("Ligue o infinitivo à raiz do futuro:", [["salir", "saldr-"], ["poner", "pondr-"], ["decir", "dir-"], ["saber", "sabr-"]]),
            mc("Numa apresentação ao cliente, para soar mais firme:", ["El sistema estará listo en marzo.", "El sistema va a estar listo en marzo, creo.", "El sistema está listo en marzo."], 0, "O futuro simples soa mais firme em planos formais."),
        ],
        "missao": ("Carta para daqui a um ano", "Escreva a sua «carta para daqui a um ano»: oito frases no futuro simples sobre onde estará, o que fará e o que terá conseguido em espanhol. Use pelo menos quatro irregulares. Guarde para reler no fim da formação."),
        "prof": ("O slide de próximos passos", "Escreva o slide «Próximos pasos» de um projeto seu: cinco frases no futuro simples, com datas e responsáveis. «En enero, el equipo de TI hará las pruebas…»."),
        "entrega": "texto",
        "ficha": tabela(["Pessoa", "regular · trabajar", "irregular · tener"], [["yo", "trabajaré", "tendré"], ["tú", "trabajarás", "tendrás"], ["usted, él, ella", "trabajará", "tendrá"], ["nosotros", "trabajaremos", "tendremos"], ["ustedes, ellos", "trabajarán", "tendrán"]])
        + '<div class="card"><p class="k">Os dez irregulares</p><p style="margin:0"><span class="es">tener → tendré · poner → pondré · salir → saldré · venir → vendré · poder → podré · saber → sabré · querer → querré · hacer → haré · decir → diré · haber → habrá</span></p></div>'
        + '<div class="grid2"><div class="card"><p class="k">Ir a × futuro simples</p><p style="margin:0">No dia a dia: <span class="es">voy a llamarte</span>. Em planos formais, previsões e promessas: <span class="es">el proyecto terminará en junio</span>.</p></div>'
        + '<div class="card dark"><p class="k">Suposição</p><p style="margin:0"><span class="es">Estará en otra reunión</span> = deve estar em outra reunião. <span class="es">¿Qué hora será?</span></p></div></div>',
        "banco": ["tendré", "pondré", "saldré", "vendré", "podré", "sabré", "querré", "haré", "diré", "habrá", "a final de año", "la formación", "estará en…", "¿qué hora será?"],
        "erros": [("teneré · haceré · poderé", "tendré · haré · podré"), ("trabajara (sem acento)", "trabajará")],
    },
    # ---------------------------------------------------------------- AULA 8
    {
        "n": 8,
        "titulo": "Porque, por eso, así que: causa e consequência",
        "lead": "Conectores de causa e de consequência por registro, o «como» no começo da frase e o «pues» que não é «pois».",
        "historia": [
            mc("¿___ se retrasó el lanzamiento?", ["Por qué", "Porque", "Por que"], 0, "Para perguntar: separado e com acento."),
            mc("___ el cliente cambió el producto principal. (resposta)", ["Porque", "Por qué", "Como"], 0),
            mc("___ las fotos ya estaban hechas, tuvimos que repetirlas.", ["Como", "Porque", "Así que"], 0, "O «como» de causa vem sempre no começo."),
            fill("___ a las lluvias, el estudio cerró dos días.", ["Debido", "debido"]),
            mc("El estudio cerró, ___ el calendario se movió otra vez.", ["así que", "como", "ya que"], 0),
            mc("«Pois o cliente mudou o produto» (causa):", ["Ya que el cliente cambió el producto.", "Pues el cliente cambió el producto.", "Como que el cliente cambió el producto."], 0, "«Pues» é sobretudo «então», «bom»."),
            mc("Ouça a Camila. Por que a próxima campanha vai começar antes?", ["para não repetir o problema", "porque o cliente pediu", "por causa das chuvas"], 0,
               "«Empezaremos antes, ya que no queremos repetir el problema.»", audio="Empezaremos antes, ya que no queremos repetir el problema. Por lo tanto, el briefing tiene que llegar en enero.", voz="mx"),
        ],
        "trabalho": [
            fill("«Devido ao feriado, a entrega será na segunda» → Debido ___ feriado, la entrega será el lunes.", ["al"]),
            fill("«Como o orçamento é menor, vamos reduzir a equipe» → ___ el presupuesto es menor, vamos a reducir el equipo.", ["Como"]),
            mc("«O sistema caiu; portanto, reagendamos a reunião» (e-mail formal):", ["Se cayó el sistema; por lo tanto, reprogramamos la reunión.", "Se cayó el sistema; pues reprogramamos la reunión.", "Se cayó el sistema; como reprogramamos la reunión."], 0),
            corr("Corrija: «Debido que hubo una huelga, la reunión fue en línea».", ["Debido a la huelga, la reunión fue en línea", "Como hubo una huelga, la reunión fue en línea"], "«Debido a» pede substantivo."),
            match("Ligue cada conector ao registro:", [["por eso", "o mais comum na fala"], ["por lo tanto", "formal, escrita"], ["debido a", "formal, relatórios"], ["así que", "conversa e e-mail"]]),
        ],
        "missao": ("Uma decisão importante", "Explique uma decisão importante que você tomou, como mudar de emprego, de cidade ou de curso: duas causas e duas consequências, com quatro conectores diferentes. Grave em áudio."),
        "prof": ("O prazo que mudou", "Escreva um e-mail de até 100 palavras explicando a um cliente hispano por que um prazo mudou: causa com «debido a», consequência com «por lo tanto», e o próximo passo no futuro simples."),
        "entrega": "audio",
        "ficha": tabela(["Causa", "Uso", "Consequência", "Uso"], [["porque", "depois da ideia principal", "por eso", "o mais comum na fala"], ["como", "sempre no começo da frase", "así que", "natural, conversa e e-mail"], ["ya que · puesto que", "mais formal", "por lo tanto", "formal, escrita"], ["debido a + substantivo", "formal, relatórios", "entonces", "fala, conclusão"], ["por + substantivo", "«por la lluvia»", "por lo que", "formal, liga duas frases"]])
        + '<div class="card dark"><p class="k">Porque × por qué × pues</p><p style="margin:0"><span class="es">¿Por qué?</span> para perguntar · <span class="es">porque</span> para responder · <span class="es">pues</span> = então, bom (não é o «pois» de causa).</p></div>',
        "banco": ["porque", "¿por qué?", "como (no início)", "ya que", "debido a", "por eso", "así que", "por lo tanto", "por lo que", "además", "retrasarse", "el calendario", "el feriado (América)", "reprogramar"],
        "erros": [("como (no meio, de causa)", "porque"), ("pues (pois)", "ya que · porque"), ("debido que", "debido a")],
    },
    # ---------------------------------------------------------------- AULA 9
    {
        "n": 9,
        "titulo": "Por e para: o primeiro contraste",
        "lead": "Para olha para a frente (destino, objetivo, prazo); por olha para trás ou passa pelo meio (causa, meio, preço, caminho).",
        "historia": [
            fill("Salgo ___ Madrid el domingo por la noche.", ["para"]),
            fill("¿Cuánto pagaste ___ el vuelo?", ["por"]),
            fill("___ mí, es carísimo.", ["Para", "para"]),
            fill("Mándamelas ___ correo, no por WhatsApp.", ["por"]),
            fill("El informe es ___ el viernes.", ["para"], "Prazo: para."),
            mc("«Pela manhã»:", ["por la mañana", "pela mañana", "para la mañana"], 0, "Nunca contraia: «pelo», em espanhol, é cabelo."),
            mc("Ouça a Sofía. Como a Renata deve mandar as notas?", ["por e-mail", "por WhatsApp", "em papel"], 0,
               "«Mándamelas por correo, no por WhatsApp.»", audio="Guarda las facturas para el reembolso. Y mándamelas por correo, no por WhatsApp.", voz="pe"),
        ],
        "trabalho": [
            fill("«Preciso disso para amanhã» → Lo necesito ___ mañana.", ["para"]),
            mc("«Obrigado pela reunião»:", ["Gracias por la reunión.", "Gracias para la reunión.", "Gracias pela reunión."], 0),
            mc("«Trabalho para um banco espanhol»:", ["Trabajo para un banco español.", "Trabajo por un banco español.", "Trabajo en para un banco español."], 0),
            match("Por ou para?", [["Te llamo ___ teléfono.", "por"], ["Trabajo ___ una empresa española.", "para"], ["Llegué tarde ___ el tráfico.", "por"], ["Estudio ___ trabajar en Chile.", "para"]]),
            mc("«Me felicitaron por terminar a tiempo»: «por» + infinitivo indica:", ["a causa", "a finalidade", "o prazo"], 0),
        ],
        "missao": ("O plano de uma viagem", "Escreva o plano de uma viagem real ou imaginária em oito frases, usando por e para pelo menos quatro vezes cada: para onde vai, para quê, por quanto pagou, por onde vai passar, para quando precisa voltar."),
        "prof": ("A organização de uma entrega", "Escreva a mensagem de organização de uma entrega: para quem é o material, para quando é, por qual meio será enviado, por que houve mudança e o que é preciso para aprovar."),
        "entrega": "texto",
        "ficha": tabela(["Para · destino e objetivo", "Por · causa, meio e caminho"], [["destino: Salgo para Madrid.", "causa: Cerró por la lluvia. Gracias por todo."], ["finalidade: Guarda las facturas para el reembolso.", "meio: Mándamelo por correo."], ["prazo: El informe es para el viernes.", "preço, troca: Pagué quince mil por el vuelo."], ["destinatário: La formación es para el equipo.", "lugar de passagem: Pasa por la Gran Vía."], ["opinião: Para mí, es carísimo.", "tempo aproximado: por la noche, por la mañana."]])
        + '<div class="card dark"><p class="k">A imagem</p><p style="margin:0">Para vai para a frente. Por vem de trás ou passa pelo meio. E «pelo» é cabelo: <span class="es">por el camino, por la mañana</span>.</p></div>',
        "banco": ["salir para", "para el viernes", "para mí", "para + inf. (finalidade)", "por correo", "por la mañana", "pagar … por", "pasar por", "gracias por", "por el tráfico", "ida y vuelta", "el informe de gastos"],
        "erros": [("gracias para", "gracias por"), ("pelo · pela", "por el · por la"), ("trabajo por una empresa", "trabajo para una empresa")],
    },
    # ---------------------------------------------------------------- AULA 10
    {
        "n": 10,
        "titulo": "Ensinar algo que você sabe fazer: o tutorial",
        "lead": "As cinco partes de um tutorial e o imperativo de ustedes. O Martín ensina a preparar mate.",
        "historia": [
            mc("Para esto, ___ tres cosas. (ustedes)", ["necesitan", "necesitáis", "necesita"], 0),
            fill("Primero, ___ el mate hasta tres cuartos con yerba. (llenar, ustedes)", ["llenen"], "Imperativo de ustedes = forma do usted no plural."),
            mc("Una vez que está puesta la bombilla, no la ___.", ["muevan", "mueven", "muevas"], 0),
            mc("«Agua tibia» é:", ["água morna", "água fervendo", "água gelada"], 0),
            mc("Quem prepara o mate se chama:", ["cebador", "matero", "bombillero"], 0),
            mc("Quando não quiser mais mate, você diz:", ["gracias", "basta", "no quiero"], 0),
            mc("Ouça o Martín. Por que o cebador toma o primeiro mate?", ["porque é o mais amargo", "porque é o dono da casa", "porque é o mais quente"], 0,
               "«Siempre toma el primero, porque es el más amargo.»", audio="El que prepara el mate se llama cebador, y siempre toma el primero, porque es el más amargo.", voz="ar_m"),
        ],
        "trabajo": [],
        "trabalho": [
            mc("Para abrir um tutorial para a equipe:", ["Hoy vamos a ver cómo se cargan los gastos en el sistema.", "Hoy cargamos.", "Vamos ver como carga."], 0),
            fill("«Antes de começar, tenham à mão o login» → Antes de empezar, ___ a mano su usuario.", ["tengan"]),
            mc("Para um cuidado:", ["Ojo: no cierren la ventana antes de guardar.", "Ojo: no cierran la ventana.", "Ojo: no cerrad la ventana."], 0),
            match("Ligue cada parte do tutorial à frase:", [["anúncio", "Les voy a enseñar a…"], ["materiais", "Para esto, necesitan…"], ["passos", "A continuación…"], ["resultado", "Y listo."]]),
            mc("«Y listo» é:", ["e pronto", "e está esperto", "e lista"], 0),
        ],
        "missao": ("O meu tutorial (destaque)", "Missão de destaque do módulo, com prazo de 48 horas. Grave um tutorial em vídeo ou áudio, de até dois minutos, ensinando uma receita típica da sua família ou da sua região, nas cinco partes: anúncio, materiais, passos, cuidados e resultado. Mostre as mãos e os materiais, se quiser."),
        "prof": ("Um tutorial do trabalho", "Grave o tutorial de uma tarefa do seu trabalho para um colega novo de outro país: como montar um relatório, como abrir um chamado, como preparar uma apresentação. Mesmas cinco partes, até dois minutos."),
        "entrega": "audio",
        "ficha": tabela(["Parte", "O que dizer", "Frases úteis"], [["1 · Anúncio", "o que vai ensinar e por quê", "Les voy a enseñar a… · Hoy vamos a ver cómo…"], ["2 · Materiais", "o que é preciso", "Para esto, necesitan… · Antes de empezar, tengan a mano…"], ["3 · Passos", "imperativo ou se + conectores", "Primero… · A continuación… · Una vez que…"], ["4 · Cuidados", "imperativo negativo, causa", "Ojo: no… · Es importante que… · porque…"], ["5 · Resultado", "futuro, o que se consegue", "Así tendrán… · Y listo. · El resultado será…"]])
        + '<div class="grid2"><div class="card"><p class="k">Imperativo de ustedes</p><p style="margin:0"><span class="es">hablen · coman · pongan · llenen · no muevan</span>. Na Espanha, com amigos: <span class="es">llenad, poned</span> (só para reconhecer).</p></div>'
        + '<div class="card dark"><p class="k">O porquê de cada passo</p><p style="margin:0">Quem entende o motivo erra menos. Explique o costume por trás, como o Martín.</p></div></div>',
        "banco": ["les voy a enseñar a", "para esto, necesitan", "tengan a mano", "a continuación", "una vez que", "ojo: no…", "y listo", "tibio, -a", "hirviendo", "el mate", "la bombilla", "el cebador"],
        "erros": [("llenad (na América)", "llenen"), ("no mueven", "no muevan")],
    },
]
for a in AULAS_B:
    a.pop("trabajo", None)
