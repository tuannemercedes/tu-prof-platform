"use client";

import { useRef, useState, useTransition } from "react";
import Link from "next/link";
import { marcarNovidadesVistas } from "@/app/(aluno)/actions";
import type { AvisoEquipe } from "@/lib/avisos-equipe";

function tempoRelativo(iso: string) {
  const min = Math.floor((Date.now() - new Date(iso).getTime()) / 60000);
  if (min < 1) return "agora";
  if (min < 60) return `há ${min} min`;
  const h = Math.floor(min / 60);
  if (h < 24) return `há ${h}h`;
  return `há ${Math.floor(h / 24)}d`;
}

// Sino da equipe na barra lateral. O painel abre fixo na tela (a barra corta o que passa da largura dela).
export default function SinoEquipe({ pendencias, novidades }: { pendencias: AvisoEquipe[]; novidades: AvisoEquipe[] }) {
  const [aberto, setAberto] = useState(false);
  const [visto, setVisto] = useState(false);
  const [pos, setPos] = useState<{ top: number; left: number } | null>(null);
  const botao = useRef<HTMLButtonElement>(null);
  const [, startTransition] = useTransition();
  const total = pendencias.length + (visto ? 0 : novidades.length);

  function alternar() {
    const r = botao.current?.getBoundingClientRect();
    if (r) {
      const largura = Math.min(340, window.innerWidth - 24);
      const left = window.innerWidth < 640 ? 12 : Math.min(r.right + 10, window.innerWidth - largura - 12);
      setPos({ top: window.innerWidth < 640 ? r.bottom + 8 : r.top, left });
    }
    const abrir = !aberto;
    setAberto(abrir);
    if (abrir && !visto && novidades.length) {
      setVisto(true);
      startTransition(() => marcarNovidadesVistas());
    }
  }

  return (
    <>
      <button
        ref={botao}
        type="button"
        onClick={alternar}
        aria-label={total ? `Avisos (${total})` : "Avisos"}
        aria-expanded={aberto}
        className="relative w-9 h-9 shrink-0 flex items-center justify-center rounded-full text-[var(--on-navy)] hover:bg-white/10"
      >
        <svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.7" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
          <path d="M6 9a6 6 0 1 1 12 0c0 6 2.5 7.5 2.5 7.5h-17S6 15 6 9z" />
          <path d="M10 20a2 2 0 0 0 4 0" />
        </svg>
        {total > 0 && (
          <span className="absolute -top-0.5 -right-0.5 min-w-[17px] h-[17px] px-1 rounded-full bg-[#d9b866] text-[#0e1b33] text-[10px] leading-[17px] text-center font-bold">
            {total > 9 ? "9+" : total}
          </span>
        )}
      </button>
      {aberto && pos && (
        <>
          <div className="fixed inset-0 z-[60]" onClick={() => setAberto(false)} />
          <div
            role="dialog"
            aria-label="Avisos"
            className="fixed z-[61] w-[min(340px,calc(100vw-24px))] max-h-[70vh] overflow-y-auto rounded-xl border border-[var(--border)] bg-[var(--surface)] text-[var(--text-primary)] shadow-2xl"
            style={{ top: pos.top, left: pos.left }}
          >
            {pendencias.length > 0 && (
              <>
                <p className="px-3.5 pt-3 pb-1 m-0 text-[11px] font-semibold uppercase tracking-[0.14em] text-[var(--gold-text)]">Para resolver</p>
                <ul className="m-0 p-0 list-none divide-y divide-[var(--border-soft)]">
                  {pendencias.map((n) => (
                    <li key={`p-${n.id}`}>
                      <Link href={n.href} onClick={() => setAberto(false)} className="flex gap-2.5 items-start px-3.5 py-3 text-sm hover:bg-[var(--surface-3)]">
                        <span className="mt-1.5 w-2 h-2 rounded-full shrink-0 bg-[#d9b866]" aria-hidden="true" />
                        <span>{n.titulo}</span>
                      </Link>
                    </li>
                  ))}
                </ul>
              </>
            )}
            <p className="px-3.5 pt-3 pb-1 m-0 text-[11px] font-semibold uppercase tracking-[0.14em] text-[var(--text-faint)] border-t border-[var(--border-soft)] first:border-t-0">
              Novidades
            </p>
            {novidades.length ? (
              <ul className="m-0 p-0 list-none divide-y divide-[var(--border-soft)]">
                {novidades.map((n) => (
                  <li key={n.id}>
                    <Link href={n.href} onClick={() => setAberto(false)} className="block px-3.5 py-3 text-sm hover:bg-[var(--surface-3)]">
                      <span className="block">{n.titulo}</span>
                      <span className="block text-xs text-[var(--text-faint)] mt-0.5">{tempoRelativo(n.criadoEm)}</span>
                    </Link>
                  </li>
                ))}
              </ul>
            ) : (
              <p className="m-0 px-3.5 pb-4 pt-1 text-sm text-[var(--text-secondary)]">
                Nada novo. Aqui aparecem tarefas entregues, confirmações no Club e respostas de pesquisa.
              </p>
            )}
          </div>
        </>
      )}
    </>
  );
}
