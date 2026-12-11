"use client";

import { useRef, useState, useTransition } from "react";
import { adicionarListaRoja, removerListaRoja } from "@/app/(aluno)/aluno/acervo/lista-roja-actions";

// A «lista roja» da Valeria (Espanhol Chave, Módulo 9): os erros que ainda denunciam o português.
// Fica no Acervo para sempre, e o aluno acrescenta os próprios erros recorrentes.
export const LISTA_ROJA_BASE: [string, string][] = [
  ["Cuando llegarás · cuando llegar", "Cuando llegues"],
  ["Para tú revisar", "Para que revises"],
  ["Quien tendrá dudas, pregunte", "Quien tenga dudas, que pregunte"],
  ["Es muy interesado en el proyecto", "Está muy interesado en el proyecto"],
  ["Por cierto (= com certeza)", "Seguro · sin duda · claro"],
  ["Me acordé a las seis · acordé de ti", "Me desperté a las seis · me acordé de ti"],
  ["Veo María · conozco tu jefe", "Veo a María · conozco a tu jefe"],
  ["En el lunes · llegar en casa", "El lunes · llegar a casa"],
  ["Me duele mi cabeza", "Me duele la cabeza"],
  ["Asistí la serie", "Vi la serie · asistí a la reunión"],
];

type Proprio = { id: string; erro: string; correcao: string };

export default function ListaRoja({ proprios, readOnly, nota }: { proprios: Proprio[]; readOnly: boolean; nota?: string }) {
  const [erro, setErro] = useState<string | null>(null);
  const [pendente, start] = useTransition();
  const form = useRef<HTMLFormElement>(null);
  const linha = "grid grid-cols-[minmax(0,1fr)_minmax(0,1fr)] gap-3 py-2.5 border-b border-[var(--border)] text-[15px]";

  return (
    <section className="rounded-[20px] border border-[var(--border)] bg-[var(--surface)] p-5 sm:p-7">
      <p className="m-0 text-xs font-semibold uppercase tracking-[0.1em] text-[var(--gold-text)]">Espanhol Chave · ficha permanente</p>
      <h2 className="m-0 mt-1 font-serif font-semibold text-[26px]">La lista roja</h2>
      <p className="m-0 mt-2 text-sm text-[var(--text-secondary)]">
        Los errores que todavía delatan el portugués. Consúltala antes de enviar cualquier texto importante y añade los tuyos.
      </p>
      {nota && <p className="m-0 mt-2 text-[13px] rounded-lg bg-[var(--surface-2)] border border-[var(--border)] px-3 py-2">{nota}</p>}
      <div className="mt-4">
        <div className={`${linha} text-[11px] font-semibold uppercase tracking-[0.14em] text-[var(--gold-text)]`}>
          <span>Delata el portugués</span>
          <span>Correcto</span>
        </div>
        {LISTA_ROJA_BASE.map(([e, c]) => (
          <div key={e} className={linha}>
            <span className="line-through decoration-[#b33] decoration-1">{e}</span>
            <span className="font-semibold">{c}</span>
          </div>
        ))}
        {proprios.map((p) => (
          <div key={p.id} className={linha}>
            <span className="line-through decoration-[#b33] decoration-1">{p.erro}</span>
            <span className="flex items-start justify-between gap-2">
              <span className="font-semibold">{p.correcao}</span>
              {!readOnly && (
                <button
                  type="button"
                  aria-label="Tirar da lista"
                  className="shrink-0 text-xs text-[var(--text-secondary)] hover:text-[var(--text)]"
                  onClick={() => start(() => removerListaRoja(p.id))}
                >
                  Tirar
                </button>
              )}
            </span>
          </div>
        ))}
      </div>
      {!readOnly && (
        <form
          ref={form}
          className="mt-4 grid gap-2 sm:grid-cols-[minmax(0,1fr)_minmax(0,1fr)_auto]"
          action={(fd) =>
            start(async () => {
              setErro(null);
              const r = await adicionarListaRoja(fd);
              if (r?.error) setErro(r.error);
              else form.current?.reset();
            })
          }
        >
          <input name="erro" maxLength={200} placeholder="Mi error (p. ej.: «tengo trabajado»)" className="h-11 rounded-xl border border-[var(--border-strong)] bg-[var(--surface)] px-3 text-[15px]" />
          <input name="correcao" maxLength={200} placeholder="La forma correcta" className="h-11 rounded-xl border border-[var(--border-strong)] bg-[var(--surface)] px-3 text-[15px]" />
          <button disabled={pendente} className="botao-ouro h-11 px-5 rounded-xl text-sm font-semibold">
            Añadir
          </button>
          {erro && <p className="m-0 text-sm text-[var(--danger-text,#b33)] sm:col-span-3">{erro}</p>}
        </form>
      )}
    </section>
  );
}
