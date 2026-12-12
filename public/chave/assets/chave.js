/* Idioma da interface: do Capítulo III do Portal em diante, as páginas pedem espanhol (data-ui="es"). */
var UI_ES = document.documentElement.getAttribute("data-ui") === "es";
var UI_DIC = {"Baixar PDF ↓": "Descargar PDF ↓", "Perfeito. Agora é a Missão Chave.": "Perfecto. Ahora, la misión de la semana.", "Muito bom. Releia as explicações das que errou e siga para a Missão.": "Muy bien. Relee las explicaciones de las que fallaste y sigue con la misión.", "Vale rever a aula e refazer os que errou antes da Missão.": "Vale la pena repasar el kit y rehacer las que fallaste antes de la misión.", "Conferir": "Comprobar", "Escreva aqui": "Escribe aquí", "Escolha…": "Elige…", "Escolha uma opção em cada linha.": "Elige una opción en cada línea.", "Exercício ": "Ejercicio ", "▶ Ouvir": "▶ Escuchar", "<b>Isso.</b> ": "<b>Eso es.</b> ", "<b>Não é essa.</b> ": "<b>No es esa.</b> ", "<b>Faltou ou sobrou alguma.</b> ": "<b>Falta o sobra alguna.</b> ", "<b>Quase: falta o acento.</b> O certo é <b>": "<b>Casi: falta la tilde.</b> Lo correcto es <b>", "<b>Resposta:</b> ": "<b>Respuesta:</b> ", "<b>A ordem é:</b> ": "<b>El orden es:</b> ", "<b>Gabarito:</b> ": "<b>Respuesta:</b> ", " respondidas · ": " respondidas · ", " certas": " correctas", " de ": " de ", "marque todas as certas": "marca todas las correctas", "corrija": "corrige", "monte a frase": "ordena la frase", "ligue": "relaciona", "verdadeiro ou falso": "verdadero o falso", "Verdadeiro": "Verdadero", "Falso": "Falso"};
function t(s) { return UI_ES && UI_DIC[s] != null ? UI_DIC[s] : s; }
/* Baixar em PDF: nas páginas de leitura (kits, fichas, guias), um botão no topo abre
   a impressão do navegador ("Salvar como PDF"). Os áudios ficam de fora no PDF.
   As páginas de exercícios não têm o botão: elas são para fazer na tela. */
(function () {
  if (document.getElementById("exercicios")) return;
  var topo = document.querySelector(".topo");
  if (!topo) return;
  var b = document.createElement("button");
  b.type = "button";
  b.className = "baixar";
  b.textContent = t("Baixar PDF ↓");
  b.addEventListener("click", function () { window.print(); });
  topo.appendChild(b);
})();
/* Espanhol Chave · motor das páginas de aula.
   Lê o JSON em <script id="dados">, monta os exercícios, corrige na hora e mostra o placar. */
(function () {
  var D = JSON.parse(document.getElementById("dados").textContent);
  var tocando = null;
  var botaoTocando = null;
  function marcarBotao(b, on) {
    if (!b) return;
    b.classList.toggle("tocando", on);
    b.setAttribute("aria-pressed", on ? "true" : "false");
  }
  // Toque de novo no mesmo botão para pausar; outro botão troca o áudio.
  // Velocidade do áudio (como nas Cartas): Normal, Devagar e Bem devagar. Nos primeiros módulos do inglês
  // (Comece aqui e Base do Inglês Chave; Atrium e Express do Portal), a página já começa em «Devagar».
  // A escolha do aluno fica guardada por idioma e por faixa, então muda de novo quando o padrão muda.
  var VELS = [[1, "Normal"], [0.85, "Devagar"], [0.7, "Bem devagar"]];
  var padraoVel = /\/ingles-chave\/(comece|m[1-4])\//.test(location.pathname) || /\/portal-ingles\/(atrium|express)\//.test(location.pathname) ? 0.85 : 1;
  var chaveVel = "tp-velocidade-" + (document.documentElement.lang || "x") + "-" + padraoVel;
  var velocidade = padraoVel;
  try { var salva = Number(localStorage.getItem(chaveVel)); if (VELS.some(function (x) { return x[0] === salva; })) velocidade = salva; } catch (e) {}
  function seletorVelocidade() {
    if (!document.querySelector("[data-ouvir],[data-src]") && !(D.secoes || []).some(function (s) { return (s.itens || []).some(function (i) { return i.audio || i.src; }); })) return;
    var caixa = document.createElement("div");
    caixa.className = "velocidade";
    caixa.setAttribute("role", "group");
    caixa.setAttribute("aria-label", "Velocidade do áudio");
    caixa.innerHTML = "<span>Velocidade do áudio</span>";
    VELS.forEach(function (x) {
      var b = document.createElement("button");
      b.type = "button";
      b.textContent = x[1];
      b.setAttribute("aria-pressed", String(velocidade === x[0]));
      b.addEventListener("click", function () {
        velocidade = x[0];
        try { localStorage.setItem(chaveVel, String(x[0])); } catch (e) {}
        caixa.querySelectorAll("button").forEach(function (o) { o.setAttribute("aria-pressed", String(o === b)); });
        if (tocando) tocando.playbackRate = velocidade;
      });
      caixa.appendChild(b);
    });
    var alvo = document.querySelector(".lead") || document.querySelector("h1");
    if (alvo && alvo.parentNode) alvo.parentNode.insertBefore(caixa, alvo.nextSibling);
    else document.body.insertBefore(caixa, document.body.firstChild);
  }

  function tocar(src, botao) {
    if (!src) return;
    if (tocando && botao && botao === botaoTocando) {
      if (tocando.paused) { tocando.play().catch(function () {}); marcarBotao(botao, true); }
      else { tocando.pause(); marcarBotao(botao, false); }
      return;
    }
    if (tocando) tocando.pause();
    marcarBotao(botaoTocando, false);
    tocando = new Audio(src);
    tocando.playbackRate = velocidade;
    botaoTocando = botao || null;
    marcarBotao(botaoTocando, true);
    tocando.onended = function () { marcarBotao(botao, false); };
    tocando.play().catch(function () {});
  }
  function el(tag, cls, html) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (html != null) e.innerHTML = html;
    return e;
  }
  function norm(s) {
    return String(s || "")
      .normalize("NFC")
      .toLowerCase()
      .replace(/[¿?¡!.,;:«»"“”'’()]/g, " ")
      .replace(/\s+/g, " ")
      .trim();
  }
  function semAcento(s) {
    return norm(s).normalize("NFD").replace(/[̀-ͯ]/g, "");
  }
  function embaralhar(a) {
    a = a.slice();
    for (var i = a.length - 1; i > 0; i--) {
      var j = Math.floor(Math.random() * (i + 1));
      var t = a[i]; a[i] = a[j]; a[j] = t;
    }
    return a;
  }

  seletorVelocidade();

  // Banco Chave: chips que tocam o áudio
  document.querySelectorAll(".banco button[data-src]").forEach(function (b) {
    b.addEventListener("click", function () { tocar(b.dataset.src, b); });
  });
  document.querySelectorAll("[data-ouvir]").forEach(function (b) {
    b.addEventListener("click", function () { tocar(b.dataset.ouvir, b); });
  });

  // Listas de verificação e semáforo (só na tela, nada é salvo)
  document.querySelectorAll(".semaforo .linha").forEach(function (linha) {
    linha.querySelectorAll("button").forEach(function (b) {
      b.addEventListener("click", function () {
        linha.querySelectorAll("button").forEach(function (x) { x.classList.remove("on"); });
        b.classList.add("on");
        linha.classList.toggle("rev", !b.classList.contains("v"));
      });
    });
  });

  var raiz = document.getElementById("exercicios");
  if (!raiz || !D.secoes) return;

  var total = 0, respondidas = 0, certas = 0, estado = [];
  // Blocos que só abrem com bom resultado no anterior (sec.abre_com = 0.8): o Teste de Ponto de Partida do Inglês Chave.
  var blocos = [];
  var placar = document.getElementById("placar");
  var fim = document.getElementById("fim");

  function atualizar() {
    placar.querySelector("span").textContent = respondidas + " de " + total + " respondidas · " + certas + t(" certas");
    placar.querySelector(".barra i").style.width = (100 * respondidas / total) + "%";
    if (respondidas === total && D.resumo) {
      fim.classList.add("on");
      fim.querySelector(".grande").textContent = certas + "/" + total;
      var linhas = [], parou = -1;
      blocos.forEach(function (b, k) {
        if (!b.aberto) return;
        var n = 0, ac = 0;
        for (var j = b.ini; j < b.fim; j++) { n++; if (estado[j]) ac++; }
        linhas.push(b.sec.titulo + ": " + ac + " de " + n);
        if (parou < 0 && ac < Math.ceil(n * (D.resumo.corte || 0.8))) parou = k;
      });
      var onde = parou >= 0 ? "Você começa n" + D.resumo.etapas[parou] + "." : D.resumo.todos;
      fim.querySelector("p:not(.k)").innerHTML = "<b>" + linhas.join(" · ") + "</b><br>" + onde + " " + D.resumo.nota;
      fim.querySelectorAll("button").forEach(function (b) { b.style.display = "none"; });
    } else if (respondidas === total) {
      fim.classList.add("on");
      fim.querySelector(".grande").textContent = certas + "/" + total;
      var MSG = D.mensagens; // páginas que pedem outra mensagem final (Listening Lab do Portal · Inglês)
      var msg = certas === total ? (MSG ? MSG[0] : t("Perfeito. Agora é a Missão Chave.")) :
        certas >= Math.ceil(total * 0.8) ? (MSG ? MSG[1] : t("Muito bom. Releia as explicações das que errou e siga para a Missão.")) :
        (MSG ? MSG[2] : t("Vale rever a aula e refazer os que errou antes da Missão."));
      var depois = document.getElementById("depois"); // conteúdo que só abre no fim (a transcrição do Listening Lab)
      if (depois) depois.hidden = false;
      fim.querySelector("p:not(.k)").textContent = msg;
      fim.querySelector("[data-refazer-erros]").style.display = certas === total ? "none" : "";
    }
  }
  function registrar(i, ok) {
    if (estado[i] != null) return;
    estado[i] = ok;
    respondidas++;
    if (ok) certas++;
    portoes();
    atualizar();
  }
  function resposta(box, cls, texto) {
    box.className = "r " + cls;
    box.innerHTML = texto;
  }

  var construtores = {
    mc: function (it, q, i) {
      var r = el("div", "r");
      var ops = it.o.map(function (txt, k) { return { txt: txt, k: k }; });
      if (it.embaralhar !== false) ops = embaralhar(ops);
      ops.forEach(function (op) {
        var b = el("button", "op");
        b.type = "button";
        b.textContent = op.txt;
        b.addEventListener("click", function () {
          var ok = op.k === it.c;
          q.querySelectorAll(".op").forEach(function (x) { x.disabled = true; });
          b.classList.add(ok ? "ok" : "no");
          if (!ok) q.querySelectorAll(".op").forEach(function (x) { if (x.textContent === it.o[it.c]) x.classList.add("ok"); });
          q.classList.add(ok ? "certo" : "errado");
          resposta(r, ok ? "ok" : "no", (ok ? t("<b>Isso.</b> ") : t("<b>Não é essa.</b> ")) + (it.e || ""));
          registrar(i, ok);
        });
        q.appendChild(b);
      });
      q.appendChild(r);
    },
    multi: function (it, q, i) {
      var r = el("div", "r");
      var marcados = {};
      it.o.forEach(function (txt, k) {
        var b = el("button", "op");
        b.type = "button";
        b.textContent = txt;
        b.addEventListener("click", function () {
          marcados[k] = !marcados[k];
          b.classList.toggle("sel", !!marcados[k]);
        });
        q.appendChild(b);
      });
      var conf = el("button", "bt", t("Conferir"));
      conf.type = "button";
      conf.addEventListener("click", function () {
        var ok = it.o.every(function (_, k) { return !!marcados[k] === (it.c.indexOf(k) >= 0); });
        q.querySelectorAll(".op").forEach(function (b, k) {
          b.disabled = true;
          b.classList.remove("sel");
          if (it.c.indexOf(k) >= 0) b.classList.add("ok");
          else if (marcados[k]) b.classList.add("no");
        });
        conf.disabled = true;
        q.classList.add(ok ? "certo" : "errado");
        resposta(r, ok ? "ok" : "no", (ok ? t("<b>Isso.</b> ") : t("<b>Faltou ou sobrou alguma.</b> ")) + (it.e || ""));
        registrar(i, ok);
      });
      q.appendChild(conf);
      q.appendChild(r);
    },
    // Resposta aberta («No seu trabalho»): o aluno escreve (ou fala em voz alta) e compara com o modelo.
    // Não há certo ou errado: conta como feito quando ele abre o modelo.
    livre: function (it, q, i) {
      var r = el("div", "r");
      var area = null;
      if (!it.falar) {
        area = el("textarea", "livre");
        area.rows = 2;
        area.placeholder = it.ph || t("Escreva aqui");
        area.spellcheck = false;
        q.appendChild(area);
      }
      var b = el("button", "bt", t(it.falar ? "Já falei em voz alta · ver o modelo" : "Ver o modelo"));
      b.type = "button";
      b.addEventListener("click", function () {
        if (b.disabled) return;
        if (area && !area.value.trim()) { area.focus(); return; }
        b.disabled = true;
        if (area) area.readOnly = true;
        q.classList.add("certo");
        resposta(r, "ok", t("<b>Modelo:</b> ") + it.m + (it.e ? " " + it.e : "") + t(" <small>Compare com o seu e ajuste o que quiser. Não tem nota.</small>"));
        registrar(i, true);
      });
      q.appendChild(b); q.appendChild(r);
    },
    fill: function (it, q, i) {
      var r = el("div", "r");
      var c = el("div", "campo");
      var inp = el("input");
      inp.type = "text";
      inp.autocomplete = "off";
      inp.spellcheck = false;
      inp.setAttribute("autocapitalize", "off");
      inp.placeholder = it.ph || t("Escreva aqui");
      var b = el("button", "bt", t("Conferir"));
      b.type = "button";
      function conferir() {
        if (!inp.value.trim() || b.disabled) return;
        var v = norm(inp.value);
        var ok = it.a.some(function (a) { return norm(a) === v; });
        var quase = !ok && it.a.some(function (a) { return semAcento(a) === semAcento(inp.value); });
        inp.disabled = true; b.disabled = true;
        q.classList.add(ok ? "certo" : "errado");
        if (ok) resposta(r, "ok", t("<b>Isso.</b> ") + (it.e || ""));
        else if (quase) resposta(r, "quase", t("<b>Quase: falta o acento.</b> O certo é <b>") + it.a[0] + "</b>. " + (it.e || ""));
        else resposta(r, "no", t("<b>Resposta:</b> ") + it.a[0] + ". " + (it.e || ""));
        registrar(i, ok);
      }
      b.addEventListener("click", conferir);
      inp.addEventListener("keydown", function (e) { if (e.key === "Enter") conferir(); });
      c.appendChild(inp); c.appendChild(b);
      q.appendChild(c); q.appendChild(r);
    },
    order: function (it, q, i) {
      var r = el("div", "r");
      var palavras = it.w.split(" ");
      var montada = el("div", "montada");
      var banco = el("div", "chips");
      var escolhidas = [];
      embaralhar(palavras.map(function (w, k) { return { w: w, k: k }; })).forEach(function (p) {
        var b = el("button", "chip");
        b.type = "button";
        b.textContent = p.w;
        b.addEventListener("click", function () {
          b.disabled = true;
          var m = el("button", "chip");
          m.type = "button";
          m.textContent = p.w;
          m.addEventListener("click", function () {
            if (q.classList.contains("certo") || q.classList.contains("errado")) return;
            montada.removeChild(m);
            escolhidas.splice(escolhidas.indexOf(p.w), 1);
            b.disabled = false;
          });
          montada.appendChild(m);
          escolhidas.push(p.w);
        });
        banco.appendChild(b);
      });
      var conf = el("button", "bt", t("Conferir"));
      conf.type = "button";
      conf.addEventListener("click", function () {
        var frase = Array.prototype.map.call(montada.children, function (x) { return x.textContent; }).join(" ");
        if (!frase) return;
        var ok = [it.w].concat(it.alt || []).some(function (a) { return norm(a) === norm(frase); });
        conf.disabled = true;
        banco.querySelectorAll(".chip").forEach(function (x) { x.disabled = true; });
        q.classList.add(ok ? "certo" : "errado");
        resposta(r, ok ? "ok" : "no", (ok ? t("<b>Isso.</b> ") : t("<b>A ordem é:</b> ") + it.w + " ") + (it.e || ""));
        registrar(i, ok);
      });
      q.appendChild(montada); q.appendChild(banco); q.appendChild(conf); q.appendChild(r);
    },
    match: function (it, q, i) {
      var r = el("div", "r");
      var direitas = embaralhar(it.pares.map(function (p) { return p[1]; }));
      var sels = [];
      it.pares.forEach(function (p) {
        var linha = el("div", "par");
        linha.appendChild(el("b", "", p[0]));
        var s = el("select");
        s.appendChild(new Option(t("Escolha…"), ""));
        direitas.forEach(function (d) { s.appendChild(new Option(d, d)); });
        linha.appendChild(s);
        sels.push({ s: s, certo: p[1], linha: linha });
        q.appendChild(linha);
      });
      var conf = el("button", "bt", t("Conferir"));
      conf.type = "button";
      conf.style.marginTop = "6px";
      conf.addEventListener("click", function () {
        if (sels.some(function (x) { return !x.s.value; })) { resposta(r, "quase", t("Escolha uma opção em cada linha.")); return; }
        var ok = true;
        sels.forEach(function (x) {
          var bom = x.s.value === x.certo;
          if (!bom) ok = false;
          x.linha.classList.add(bom ? "ok" : "no");
          x.s.disabled = true;
          if (!bom) x.linha.appendChild(el("span", "", ""));
        });
        conf.disabled = true;
        q.classList.add(ok ? "certo" : "errado");
        var gab = it.pares.map(function (p) { return p[0] + " → " + p[1]; }).join(" · ");
        resposta(r, ok ? "ok" : "no", (ok ? t("<b>Isso.</b> ") : t("<b>Gabarito:</b> ") + gab + ". ") + (it.e || ""));
        registrar(i, ok);
      });
      q.appendChild(conf); q.appendChild(r);
    }
  };

  function portoes() {
    blocos.forEach(function (b, k) {
      if (b.aberto || k === 0) return;
      var a = blocos[k - 1];
      if (!a.aberto) return;
      var n = 0, feitas = 0, ac = 0;
      for (var j = a.ini; j < a.fim; j++) { n++; if (estado[j] != null) feitas++; if (estado[j]) ac++; }
      if (feitas < n) return;
      if (ac >= Math.ceil(n * b.sec.abre_com)) {
        b.aberto = true;
        b.wrap.style.display = "";
        b.aviso.style.display = "none";
        total += b.fim - b.ini;
      } else {
        b.aviso.innerHTML = "<b>O teste para aqui.</b> " + (b.sec.parada || "");
        b.parado = true;
        blocos.slice(k + 1).forEach(function (d) { d.aviso.style.display = "none"; if (d.tit) d.tit.style.display = "none"; });
      }
    });
  }

  function montar(apenasErros) {
    var anteriores = estado.slice();
    raiz.innerHTML = "";
    total = 0; respondidas = 0; certas = 0; estado = [];
    fim.classList.remove("on");
    var idx = 0;
    blocos = [];
    D.secoes.forEach(function (sec) {
      var ini = idx;
      var itens = sec.itens.map(function (it) { return { it: it, i: idx++ }; });
      if (apenasErros) itens = itens.filter(function (x) { return anteriores[x.i] === false; });
      if (!itens.length) return;
      var travado = !apenasErros && sec.abre_com && blocos.length > 0;
      var destino = raiz;
      if (!apenasErros) {
        var wrap = el("div", "bloco");
        var aviso = el("div", "card trava", "🔒 " + (sec.trava || "Este bloco abre quando você acertar pelo menos " + Math.ceil(itens.length * (sec.abre_com || 0.8)) + " das " + itens.length + " questões do bloco anterior."));
        var tit = null;
        if (travado) { wrap.style.display = "none"; tit = el("h2", "", sec.titulo); raiz.appendChild(tit); raiz.appendChild(aviso); } else aviso.style.display = "none";
        raiz.appendChild(wrap);
        destino = wrap;
        blocos.push({ sec: sec, wrap: wrap, aviso: aviso, tit: tit, ini: ini, fim: idx, aberto: !travado });
      }
      if (!travado) destino.appendChild(el("h2", "", sec.titulo + (sec.sub ? "<small>" + sec.sub + "</small>" : "")));
      else destino.appendChild(el("p", "lead", sec.sub || ""));
      itens.forEach(function (x) {
        var it = x.it;
        if (!travado) total++;
        var q = el("div", "q");
        q.appendChild(el("div", "n", t("Exercício ") + (x.i + 1) + (it.tag ? " · " + t(it.tag) : "")));
        if (it.ctx) q.appendChild(el("div", "ctx", it.ctx));
        if (it.src) {
          var o = el("button", "ouvir", t("▶ Ouvir"));
          o.type = "button";
          o.addEventListener("click", function () { tocar(it.src, o); });
          q.appendChild(o);
        }
        q.appendChild(el("p", "p", it.p));
        construtores[it.t](it, q, x.i);
        destino.appendChild(q);
      });
    });
    // mantém o resultado das que já estavam certas, para "refazer os que errei"
    if (apenasErros) anteriores.forEach(function (v, k) { if (v === true) estado[k] = true; });
    atualizar();
  }
  fim.querySelector("[data-refazer]").addEventListener("click", function () { montar(false); window.scrollTo(0, 0); });
  fim.querySelector("[data-refazer-erros]").addEventListener("click", function () { montar(true); window.scrollTo(0, 0); });
  montar(false);
})();
