"use client";

import { useMemo, useRef, useState, useSyncExternalStore, useTransition } from "react";
import { alternarPhrasebank } from "@/app/(aluno)/aluno/acervo/phrasebank-actions";
import FRASES from "@/lib/phrasebank-portal-ingles.json";

// Phrasebank Tu Prof (O Portal · Inglês): todas as escadas do ano, com áudio, filtro por capítulo,
// registro e busca. A estrela guarda a frase no Phrasebank pessoal do aluno.
type Frase = { k: string; cap: string; sem: string; sit: string; f: string; n: string; ex: string; c: string; ruim: boolean; a: string | null };
const TODAS = FRASES as Frase[];
const CAPS = ["Todos", "The Atrium", "Express", "Connect", "Position", "Act"];
const NIVEIS = ["Todos", "Segura", "Do dia a dia", "Elegante · formal", "O que o brasileiro diz"];
// Velocidade do áudio: só Normal e Devagar (nível do Portal); a escolha fica guardada no aparelho.
const VELS: [number, string][] = [[1, "Normal"], [0.85, "Devagar"]];
const CHAVE_VEL = "tp-velocidade-phrasebank";
const EVENTO_VEL = "tp-velocidade-phrasebank";

let velMemoria = 1; // se o navegador não deixar guardar, vale a escolha da visita

function lerVel() {
  try {
    const v = Number(localStorage.getItem(CHAVE_VEL));
    return VELS.some(([x]) => x === v) ? v : velMemoria;
  } catch {
    return velMemoria;
  }
}

function guardarVel(v: number) {
  velMemoria = v;
  try {
    localStorage.setItem(CHAVE_VEL, String(v));
  } catch {}
  window.dispatchEvent(new Event(EVENTO_VEL));
}

function assinarVel(aviso: () => void) {
  window.addEventListener("storage", aviso);
  window.addEventListener(EVENTO_VEL, aviso);
  return () => {
    window.removeEventListener("storage", aviso);
    window.removeEventListener(EVENTO_VEL, aviso);
  };
}

export default function Phrasebank({ favoritas, readOnly }: { favoritas: string[]; readOnly: boolean }) {
  const [cap, setCap] = useState("Todos");
  const [nivel, setNivel] = useState("Todos");
  const [busca, setBusca] = useState("");
  const [minhas, setMinhas] = useState(false);
  const [fav, setFav] = useState(() => new Set(favoritas));
  const [erro, setErro] = useState<string | null>(null);
  const [, start] = useTransition();
  const tocando = useRef<HTMLAudioElement | null>(null);
  const vel = useSyncExternalStore(assinarVel, lerVel, () => 1);

  function mudarVel(v: number) {
    if (tocando.current) tocando.current.playbackRate = v;
    guardarVel(v);
  }

  const lista = useMemo(() => {
    const q = busca.trim().toLowerCase();
    return TODAS.filter(
      (x) =>
        (cap === "Todos" || x.cap === cap) &&
        (nivel === "Todos" || x.n === nivel) &&
        (!minhas || fav.has(x.k)) &&
        (!q || `${x.ex} ${x.f} ${x.sit} ${x.c}`.toLowerCase().includes(q)),
    );
  }, [cap, nivel, busca, minhas, fav]);

  // Agrupa por semana e função, na ordem do ano.
  const grupos = useMemo(() => {
    const g: { chave: string; titulo: string; sub: string; itens: Frase[] }[] = [];
    for (const x of lista) {
      const chave = `${x.sem}|${x.f}`;
      let atual = g[g.length - 1];
      if (!atual || atual.chave !== chave) {
        atual = { chave, titulo: x.f, sub: `Semana ${x.sem} · ${x.sit}`, itens: [] };
        g.push(atual);
      }
      atual.itens.push(x);
    }
    return g;
  }, [lista]);

  function ouvir(src: string) {
    tocando.current?.pause();
    const a = new Audio(src);
    a.playbackRate = vel;
    tocando.current = a;
    a.play().catch(() => {});
  }

  function alternar(k: string) {
    if (readOnly) return;
    const marcar = !fav.has(k);
    setFav((s) => {
      const n = new Set(s);
      if (marcar) n.add(k);
      else n.delete(k);
      return n;
    });
    start(async () => {
      const r = await alternarPhrasebank(k, marcar);
      if (r?.error) {
        setErro(r.error);
        setFav((s) => {
          const n = new Set(s);
          if (marcar) n.delete(k);
          else n.add(k);
          return n;
        });
      }
    });
  }

  const chip = (on: boolean) =>
    `h-9 px-3 rounded-full border text-[13px] whitespace-nowrap ${on ? "bg-[var(--navy)] border-[var(--navy)] text-white" : "border-[var(--border-strong)] bg-[var(--surface)]"}`;

  return (
    <section className="rounded-[20px] border border-[var(--border)] bg-[var(--surface)] p-5 sm:p-7 space-y-4">
      <p className="m-0 text-[15px] text-[var(--text-secondary)]">
        As escadas do Portal, do jeito mais seguro ao mais elegante. Toque para ouvir e marque com a estrela as frases que são suas: elas formam o seu Phrasebank
        pessoal, para abrir cinco minutos antes de uma reunião importante.
      </p>
      <div className="flex flex-wrap gap-2">
        {CAPS.map((c) => (
          <button key={c} type="button" className={chip(cap === c)} onClick={() => setCap(c)}>
            {c}
          </button>
        ))}
      </div>
      <div className="flex flex-wrap gap-2 items-center">
        {NIVEIS.map((c) => (
          <button key={c} type="button" className={chip(nivel === c)} onClick={() => setNivel(c)}>
            {c}
          </button>
        ))}
        <button type="button" className={chip(minhas)} onClick={() => setMinhas((m) => !m)}>
          ★ Só as minhas ({fav.size})
        </button>
      </div>
      <input
        value={busca}
        onChange={(e) => setBusca(e.target.value)}
        placeholder="Buscar uma frase, uma situação ou uma palavra (ex.: deadline, follow up)"
        className="w-full h-11 rounded-xl border border-[var(--border-strong)] bg-[var(--surface)] px-3 text-[15px]"
      />
      {erro && <p className="m-0 text-sm text-[var(--danger,#b3261e)]">{erro}</p>}
      <div className="flex flex-wrap items-center justify-between gap-2">
        <p className="m-0 text-[13px] text-[var(--text-secondary)]">{lista.length} frases</p>
        <div className="flex items-center gap-2" role="group" aria-label="Velocidade do áudio">
          <span className="text-[13px] text-[var(--text-secondary)]">Velocidade do áudio</span>
          {VELS.map(([v, r]) => (
            <button key={v} type="button" aria-pressed={vel === v} className={chip(vel === v)} onClick={() => mudarVel(v)}>
              {r}
            </button>
          ))}
        </div>
      </div>
      {grupos.length === 0 && (
        <p className="m-0 text-[15px]">{minhas ? "Você ainda não marcou nenhuma frase. Toque na estrela ao lado das que quiser guardar." : "Nenhuma frase com esse filtro."}</p>
      )}
      <div className="space-y-5">
        {grupos.map((g) => (
          <div key={g.chave}>
            <p className="m-0 text-xs font-semibold uppercase tracking-[0.08em] text-[var(--gold-text)]">{g.titulo}</p>
            <p className="m-0 mb-1 text-[12.5px] text-[var(--text-secondary)]">{g.sub}</p>
            {g.itens.map((x) => (
              <div
                key={x.k}
                className={`grid grid-cols-[auto_minmax(0,1fr)_auto] gap-3 items-start py-2.5 border-b border-[var(--border)] ${x.ruim ? "bg-[#fbf1ee] rounded-lg px-2" : ""}`}
              >
                {x.a ? (
                  <button type="button" aria-label="Ouvir" onClick={() => ouvir(x.a!)} className="mt-0.5 w-8 h-8 rounded-full border border-[var(--border-strong)] text-[12px]">
                    ▶
                  </button>
                ) : (
                  <span className="w-8 text-center text-[13px] mt-1">✕</span>
                )}
                <div>
                  <p className={`m-0 text-[15.5px] ${x.ruim ? "line-through text-[#9b3b2a]" : ""}`}>{x.ex}</p>
                  <p className="m-0 text-[12.5px] text-[var(--text-secondary)]">
                    <b className="font-semibold">{x.n}</b> · {x.c}
                  </p>
                </div>
                {x.ruim ? (
                  <span />
                ) : (
                  <button
                    type="button"
                    aria-label={fav.has(x.k) ? "Tirar do meu Phrasebank" : "Guardar no meu Phrasebank"}
                    onClick={() => alternar(x.k)}
                    disabled={readOnly}
                    className={`text-[20px] leading-none mt-1 ${fav.has(x.k) ? "text-[var(--gold-text)]" : "text-[var(--border-strong)]"}`}
                  >
                    {fav.has(x.k) ? "★" : "☆"}
                  </button>
                )}
              </div>
            ))}
          </div>
        ))}
      </div>
    </section>
  );
}
