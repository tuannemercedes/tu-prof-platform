"""Espanhol Chave · Módulo 6 · aulas 4 a 8 (roteiro de 29/11/2026)."""
from base import corr, fill, match, mc, multi, order, vf
from gerar import tabela

AULAS_B = [
    # ---------------------------------------------------------------- AULA 4
    {
        "n": 4,
        "titulo": "Uma situação vivida no trabalho: contexto, ação, resultado",
        "lead": "O formato que recrutadores e gestores esperam ouvir, em quatro partes, cada uma com o seu tempo verbal.",
        "historia": [
            fill("Yo ___ (ser) diseñadora junior.", ["era"]),
            fill("El cliente ___ (cambiar) de opinión cada semana.", ["cambiaba"], "Hábito, contexto: imperfecto."),
            mc("Un viernes, ___ una campaña totalmente nueva.", ["pidió", "pedía", "pedió"], 0, "Fato concreto que muda a história: indefinido."),
            fill("___ (organizar, yo) una reunión con él.", ["Organicé", "organicé"]),
            fill("Al final, ___ (entregar, nosotros) a tiempo.", ["entregamos"]),
            mc("«¿Qué hicisteis?», na América Latina:", ["¿Qué hicieron?", "¿Qué hicisteis?", "¿Qué hacían?"], 0),
            mc("Ouça a Camila. O que ela aprendeu com o cliente difícil?", ["que é melhor propor opções do que esperar instruções", "que é melhor mudar de agência", "que clientes sempre mudam de opinião"], 0,
               "«Que es mejor proponer opciones que esperar instrucciones.»", audio="Que es mejor proponer opciones que esperar instrucciones. Desde entonces, siempre lo hago así.", voz="mx"),
        ],
        "trabalho": [
            fill("«Eu era responsável pelo time de vendas» → Era responsable ___ equipo de ventas.", ["del"], "Responsable DE."),
            mc("«Propus uma nova solução»:", ["Propuse una nueva solución.", "Propusí una nueva solución.", "Proponí una nueva solución."], 0, "Proponer → propuse, como poner → puse."),
            fill("«Desde então, sempre faço uma revisão antes» → Desde ___, siempre hago una revisión antes.", ["entonces"]),
            match("Ligue cada parte do caso ao tempo verbal:", [["1 · Contexto", "imperfecto"], ["2 · Problema", "indefinido + imperfecto"], ["3 · Ação", "indefinido"], ["4 · Aprendizado", "indefinido + presente"]]),
            mc("Na parte da ação, o entrevistador quer ouvir:", ["o que você fez: decidí, organicé, negocié", "o que a empresa costumava fazer", "como era o cliente"], 0),
        ],
        "missao": ("O meu caso em quatro partes", "Escreva o seu caso em quatro partes: uma situação difícil que você viveu no trabalho e resolveu. Depois grave em áudio, sem ler, em até um minuto e meio."),
        "prof": ("Um segundo caso", "Esta Missão já é profissional. Para ir além, prepare um segundo caso para a pergunta «Cuénteme de un logro del que esté orgulloso», com o mesmo formato."),
        "entrega": "audio_texto",
        "ficha": tabela(["Parte", "Tempo", "Frases úteis"], [["1 · Contexto", "imperfecto", "Yo trabajaba en… · Era responsable de… · Teníamos un cliente que…"], ["2 · Problema", "indefinido + imperfecto", "Un día… · El problema era que… · De repente, el cliente pidió…"], ["3 · Ação", "indefinido", "Decidí… · Organicé… · Hablé con… · Propuse…"], ["4 · Resultado e aprendizado", "indefinido + presente", "Al final… · Conseguimos… · Aprendí que… · Desde entonces…"]])
        + '<div class="grid2"><div class="card dark"><p class="k">A parte que conta</p><p style="margin:0">Na ação, fale de você: <span class="es">decidí, organicé, propuse, negocié, resolví</span>.</p></div>'
        + '<div class="card"><p class="k">Do Javier</p><p style="margin:0"><span class="es">¿Qué hicisteis?</span> (Espanha) = <span class="es">¿Qué hicieron?</span> (América). <span class="es">¡Madre mía!</span> = Meu Deus!</p></div></div>',
        "banco": ["yo era responsable de", "el problema era que", "decidí", "propuse", "negocié", "resolví", "conseguimos", "aprendí que", "desde entonces", "el lanzamiento", "entregar a tiempo", "¡madre mía! (Espanha)"],
        "erros": [("fui diseñadora (contexto)", "era diseñadora"), ("propusí", "propuse")],
    },
    # ---------------------------------------------------------------- AULA 5
    {
        "n": 5,
        "titulo": "Descrever pessoas: aparência e personalidade",
        "lead": "Ser, tener, llevar, estar e parecer para descrever alguém. E os falsos amigos do cabelo: rubio, pelirrojo, moreno.",
        "historia": [
            fill("Javier ___ alto y delgado.", ["es"]),
            fill("___ unos cuarenta años.", ["Tiene", "tiene"]),
            mc("___ gafas negras.", ["Lleva", "Tiene", "Es"], 0, "O que a pessoa está usando: llevar."),
            fill("Si ___ cansado después del vuelo, le ofrezco un café.", ["está"]),
            mc("«Ruivo»:", ["pelirrojo", "rubio", "rojo"], 0, "Rubio = loiro."),
            mc("«Cabelo comprido»:", ["pelo largo", "pelo comprido", "pelo ancho"], 0),
            mc("Ouça a Camila. Como é o Javier de personalidade?", ["simpático e divertido, embora pareça sério", "sério e exigente", "tímido e calado"], 0,
               "«Es muy simpático y divertido, aunque al principio parece un poco serio.»", audio="Es muy simpático y divertido, aunque al principio parece un poco serio. Ah, y es muy puntual.", voz="mx"),
        ],
        "trabalho": [
            fill("«A nova diretora é muito organizada» → La nueva directora ___ muy organizada.", ["es"]),
            mc("«Ele parece sério, mas é muito simpático»:", ["Parece serio, pero es muy simpático.", "Está serio, pero es muy simpático.", "Parece serio, pero está muy simpático."], 0),
            fill("«O cliente estava nervoso na reunião» → El cliente ___ nervioso en la reunión.", ["estaba"]),
            mc("«Es muy educado» significa:", ["é muito gentil, bem-educado", "estudou muito", "é professor"], 0, "Para quem estudou muito: culto, preparado."),
            mc("Para descrever um gestor de forma diplomática:", ["Es un poco exigente.", "Es exigentísimo y difícil.", "Es malo."], 0, "O «un poco» suaviza, como em português."),
        ],
        "missao": ("Uma pessoa importante", "Descreva em seis frases uma pessoa importante na sua vida: como ela é por fora, como é de personalidade e o que costuma usar. Poste na comunidade sem dizer quem é; os colegas fazem uma pergunta cada."),
        "prof": ("Um colega que admiro", "Descreva um colega ou um gestor que você admira para alguém que vai conhecê-lo: aparência para reconhecê-lo numa reunião presencial e três características profissionais."),
        "entrega": "texto",
        "ficha": tabela(["Verbo", "Para", "Exemplos"], [["ser", "características e personalidade", "Es alto, delgado, simpático, puntual."], ["tener", "idade, cabelo, olhos, barba", "Tiene cuarenta años, el pelo castaño, los ojos verdes."], ["llevar", "o que a pessoa está usando", "Lleva gafas, traje, una camisa azul."], ["estar", "estado do momento", "Está cansado, nervioso, contento."], ["parecer", "impressão", "Parece serio, parece joven."]])
        + '<div class="grid2"><div class="card dark"><p class="k">Falsos amigos</p><p style="margin:0"><span class="es">rubio</span> = loiro · <span class="es">pelirrojo</span> = ruivo · <span class="es">pelo largo</span> = comprido · <span class="es">educado</span> = gentil</p></div>'
        + '<div class="card"><p class="k">Personalidade no trabalho</p><p style="margin:0"><span class="es">simpático · amable · serio · abierto · puntual · organizado · exigente · tranquilo · divertido</span></p></div></div>'
        + '<p class="nota">No México também se diz «lentes» para os óculos. «Moreno» pode se referir ao tom de pele; para o cabelo, prefira «castaño» ou «de pelo oscuro».</p>',
        "banco": ["alto · bajo", "delgado", "el pelo castaño", "rubio = loiro", "pelirrojo = ruivo", "la barba", "las gafas", "los lentes (América)", "el traje", "simpático", "puntual", "exigente", "parecer", "¿cómo es de carácter?"],
        "erros": [("tiene gafas", "lleva gafas"), ("es cansado", "está cansado"), ("rubio (para ruivo)", "pelirrojo")],
    },
    # ---------------------------------------------------------------- AULA 6
    {
        "n": 6,
        "titulo": "Descrever lugares e cidades: como é e como era",
        "lead": "Es, está, hay, era, había para descrever lugares. E duas armadilhas: «apenas» e «polvo».",
        "historia": [
            fill("El barrio ___ muy verde. (característica)", ["es"]),
            fill("___ lleno de cafés.", ["Está", "está"]),
            fill("Antes ___ más tranquilo. (ser)", ["era"]),
            fill("___ un mercado pequeño y una iglesia. (haber)", ["Había", "había"]),
            mc("«Apenas había vida por la noche» significa:", ["quase não havia vida à noite", "só havia vida à noite", "havia muita vida à noite"], 0, "Apenas = quase não. Para «somente»: solo."),
            mc("«Que bairro bonito!»:", ["¡Qué barrio tan bonito!", "¡Qué barrio más lindo tan!", "¡Cómo barrio bonito!"], 0),
            mc("Ouça o Javier. Como é o bairro dele em Madri?", ["central, barulhento e sempre animado", "residencial e tranquilo", "verde e cheio de cafés"], 0,
               "«Es céntrico, ruidoso y siempre está animado.»", audio="Pues mi barrio en Madrid es todo lo contrario: es céntrico, ruidoso y siempre está animado.", voz="es2"),
        ],
        "trabalho": [
            mc("«O escritório fica numa região central e segura»:", ["La oficina está en una zona céntrica y segura.", "La oficina es en una zona céntrica y segura.", "La oficina hay en una zona céntrica y segura."], 0, "Localização: estar."),
            mc("«Só há um restaurante perto»:", ["Solo hay un restaurante cerca.", "Apenas hay un restaurante cerca.", "Solo tiene un restaurante cerca."], 0, "«Apenas hay» significaria «quase não há»."),
            fill("«O escritório antigo era pequeno e barulhento» → La oficina antigua era pequeña y ___.", ["ruidosa"]),
            match("Ligue os opostos:", [["tranquilo", "ruidoso"], ["seguro", "peligroso"], ["céntrico", "alejado"], ["limpio", "sucio"]]),
            mc("«La ciudad tenía mucho polvo»:", ["a cidade tinha muita poeira", "a cidade tinha muito polvo", "a cidade tinha muita gente"], 0, "Polvo = pó. O animal é «el pulpo»."),
        ],
        "missao": ("A cidade onde cresci (destaque)", "Missão de destaque do módulo, com prazo de 48 horas. Grave um áudio de dois minutos descrevendo a cidade ou o bairro onde você cresceu, como era: como eram as ruas, o que havia, como era a vida, o que as pessoas costumavam fazer. Termine com uma frase sobre como está hoje."),
        "prof": ("A cidade da sede", "Descreva a cidade onde fica a sede da sua empresa para um colega estrangeiro que vai visitá-la: como é, como está hoje, o bairro do escritório e onde há bons lugares para almoçar."),
        "entrega": "audio",
        "ficha": tabela(["Estrutura", "Para", "Exemplo"], [["es / era + adjetivo", "característica do lugar", "Es verde. Era tranquilo."], ["está / estaba + adjetivo", "estado, situação do momento", "Está de moda. Estaba vacío."], ["está lleno de", "muito de algo", "Está lleno de cafés."], ["hay / había", "o que existe", "Había un mercado pequeño."], ["está / estaba en", "localização", "Estaba en el centro."]])
        + '<div class="grid2"><div class="card dark"><p class="k">Apenas e polvo</p><p style="margin:0"><span class="es">apenas</span> = quase não · <span class="es">solo</span> = apenas · <span class="es">el polvo</span> = o pó · <span class="es">el pulpo</span> = o polvo</p></div>'
        + '<div class="card"><p class="k">Pares de adjetivos</p><p style="margin:0"><span class="es">tranquilo/ruidoso · seguro/peligroso · limpio/sucio · moderno/antiguo · céntrico/alejado · animado/aburrido · caro/barato</span></p></div></div>',
        "banco": ["tranquilo · ruidoso", "seguro · peligroso", "céntrico · alejado", "animado", "residencial", "de moda", "estar lleno de", "apenas = quase não", "solo = apenas", "el polvo = pó", "la plaza", "¡qué … tan …!", "depende"],
        "erros": [("apenas hay (para «somente há»)", "solo hay"), ("tenía un mercado (existência)", "había un mercado")],
    },
    # ---------------------------------------------------------------- AULA 7
    {
        "n": 7,
        "titulo": "Más que, tan como: comparar",
        "lead": "Superioridade, inferioridade e igualdade, os quatro irregulares e duas armadilhas: «más de» com números e «tan × tanto».",
        "historia": [
            mc("México es ___ grande ___ Madrid.", ["más · que", "más · de", "tan · que"], 0),
            mc("En la zona metropolitana viven ___ veinte millones de personas.", ["más de", "más que", "tanto como"], 0, "Com quantidade: más de."),
            mc("El tráfico es ___ (pior).", ["peor", "más malo", "más peor"], 0),
            mc("La comida es ___ buena ___ en España.", ["tan · como", "tanto · como", "tan · que"], 0, "Tan + adjetivo + como."),
            fill("Aquí se trabaja ___ como allí.", ["tanto"], "Depois de verbo: tanto como."),
            mc("«No se lo digáis a mi madre», na América Latina:", ["No le digan a mi madre.", "No se lo digáis a mi madre.", "No le decís a mi madre."], 0),
            mc("Ouça o Javier. O que é mais barato no México?", ["o metrô", "a comida", "o aluguel"], 0,
               "«Sí, pero el metro es más barato.»", audio="Sí, pero el metro es más barato. Y la comida es tan buena como en España.", voz="es2"),
        ],
        "trabalho": [
            mc("«Este trimestre tivemos mais clientes que no anterior»:", ["Este trimestre tuvimos más clientes que el anterior.", "Este trimestre tuvimos más clientes de el anterior.", "Este trimestre tuvimos tantos clientes que el anterior."], 0),
            fill("«A nova ferramenta não é tão cara quanto a outra» → La nueva herramienta no es ___ cara como la otra.", ["tan"]),
            fill("«Temos tantas reuniões quanto antes» → Tenemos ___ reuniones como antes.", ["tantas"], "Tanto concorda com o substantivo."),
            corr("Corrija: «El proveedor A es más mejor que el B».", ["El proveedor A es mejor que el B"]),
            match("Ligue ao comparativo irregular:", [["bueno", "mejor"], ["malo", "peor"], ["grande (idade)", "mayor"], ["pequeño (idade)", "menor"]]),
        ],
        "missao": ("A minha cidade e uma cidade hispânica", "Escreva uma comparação de oito frases entre a sua cidade e uma cidade hispânica que você conhece ou gostaria de conhecer: tamanho, custo de vida, trânsito, comida e ritmo de trabalho. Use as cinco estruturas e pelo menos dois irregulares."),
        "prof": ("Duas opções para uma decisão", "Compare duas opções para uma decisão do seu trabalho, como dois fornecedores, duas ferramentas ou dois planos: «El proveedor A es más barato que el B, pero no es tan rápido…». É a base de qualquer recomendação numa reunião."),
        "entrega": "texto",
        "ficha": tabela(["Comparação", "Estrutura", "Exemplo"], [["superioridade", "más + adjetivo + que", "Es más grande que Madrid."], ["inferioridade", "menos + adjetivo + que", "Es menos caro que Madrid."], ["igualdade com adjetivo", "tan + adjetivo + como", "Es tan buena como en España."], ["igualdade com substantivo", "tanto, -a, -os, -as + subst. + como", "Hay tantos parques como allí."], ["igualdade com verbo", "verbo + tanto como", "Se trabaja tanto como allí."]])
        + '<div class="grid2"><div class="card"><p class="k">Irregulares</p><p style="margin:0"><span class="es">mejor · peor · mayor · menor</span>. Nunca «más bueno» (qualidade) nem «más mejor».</p></div>'
        + '<div class="card dark"><p class="k">Más que × más de</p><p style="margin:0">Com números: <span class="es">más de veinte millones</span>. Para comparar duas coisas: <span class="es">más grande que Madrid</span>.</p></div></div>',
        "banco": ["más … que", "menos … que", "tan … como", "tanto, -a … como", "más de + número", "mejor · peor", "mayor · menor", "parecido", "la misma … que", "la zona metropolitana", "me siento en casa", "¿qué te parece…?"],
        "erros": [("más que veinte millones", "más de veinte millones"), ("tan buenos parques como", "tantos parques buenos como"), ("más mejor", "mejor")],
    },
    # ---------------------------------------------------------------- AULA 8
    {
        "n": 8,
        "titulo": "El mejor, el peor: superlativos",
        "lead": "Destacar dentro de um grupo (la más picante de todas) e intensificar (picantísima). E o «exquisito» que é elogio.",
        "historia": [
            mc("Es ___ mejor taquería ___ la ciudad.", ["la · de", "la · en", "el · de"], 0, "O grupo vem com «de»."),
            fill("Los tacos al pastor son los ___ famosos de México.", ["más"]),
            fill("La salsa verde es la ___ picante.", ["menos"]),
            mc("«¡Están exquisitos!» significa:", ["estão deliciosos", "estão esquisitos", "estão caros"], 0, "Exquisito = delicioso. Esquisito = raro."),
            mc("O absoluto de «rico»:", ["riquísimo", "ricísimo", "muy riquísimo"], 0, "O C vira QU para manter o som."),
            mc("«O mais típico»:", ["lo más típico", "el más típico", "lo más típica"], 0, "Neutro: lo."),
            mc("Ouça o Diego. Qual é o molho menos picante?", ["o verde", "o vermelho", "os dois são iguais"], 0,
               "«La salsa verde es la menos picante.»", audio="Los tacos al pastor. Son los más famosos de México. Y la salsa verde es la menos picante.", voz="mx2"),
        ],
        "trabalho": [
            mc("«É o nosso cliente mais importante»:", ["Es nuestro cliente más importante.", "Es nuestro cliente el más importante de.", "Es nuestro más importante cliente."], 0),
            fill("«Foi o melhor trimestre do ano» → Fue el mejor trimestre ___ año.", ["del"]),
            fill("«Isso é importantíssimo» → Esto es ___.", ["importantísimo"]),
            corr("Corrija: «Es el mejor producto en el mercado».", ["Es el mejor producto del mercado"], "O grupo vem com «de»."),
            mc("O cliente prova o café e diz «Tiene un sabor raro». Ele achou:", ["estranho", "delicioso", "forte"], 0),
        ],
        "missao": ("O meu guia da cidade", "Faça o seu «guia pessoal» da sua cidade para um visitante hispano: o melhor restaurante, o lugar mais bonito, o bairro mais animado, o prato mais típico e o que é lo más importante saber. Poste na comunidade."),
        "prof": ("O nosso produto mais importante", "Apresente o produto ou serviço mais importante da sua empresa a um cliente hispano: «Es nuestro producto más vendido, el más completo del mercado, y lo mejor es que…»."),
        "entrega": "texto",
        "ficha": tabela(["Relativo", "Absoluto"], [["Es la salsa más picante de todas.", "Es picantísima."], ["Es el peor día del año.", "Es un día malísimo."], ["Es lo más importante del proyecto.", "Es importantísimo."]])
        + '<div class="grid2"><div class="card dark"><p class="k">Exquisito × raro</p><p style="margin:0"><span class="es">¡Qué exquisito!</span> = que delícia! · <span class="es">un sabor raro</span> = um sabor esquisito</p></div>'
        + '<div class="card"><p class="k">-ísimo</p><p style="margin:0"><span class="es">buenísimo · riquísimo · carísimo · larguísimo · amabilísimo</span></p></div></div>'
        + '<p class="nota">No México, «la colonia» é o bairro: colonia Roma, colonia Condesa.</p>',
        "banco": ["el mejor … de", "el más … de", "-ísimo", "buenísimo", "riquísimo", "carísimo", "exquisito = delicioso", "raro = esquisito", "lo más típico", "lo mejor", "picante", "la colonia (México)", "los tacos al pastor"],
        "erros": [("el más mejor", "el mejor"), ("el mejor en la ciudad", "el mejor de la ciudad"), ("ricísimo", "riquísimo")],
    },
]
