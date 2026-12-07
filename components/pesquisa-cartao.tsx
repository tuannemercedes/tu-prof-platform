"use client";

import { useState, useTransition } from "react";
import { apagarRespostaPesquisa, responderPesquisa } from "@/app/(aluno)/aluno/pesquisa-actions";

// Pesquisa de 1 minuto no Início dos participantes de empresas.
export default function PesquisaCartao({ id, titulo, previa = false, respondida = false }: { id: string; titulo: string; previa?: boolean; respondida?: boolean }) {
  const [nota, setNota] = useState<number | null>(null);
  const [feito, setFeito] = useState<"" | "enviado" | "previa">(respondida ? "enviado" : "");
  const [erro, setErro] = useState<string | null>(null);
  const [pend, start] = useTransition();

  if (feito === "previa") {
    return (
      <div className="rounded-2xl border border-[var(--gold)] bg-[var(--surface)] p-4 text-sm flex flex-col gap-1">
        <strong>Isto é a prévia: a resposta não foi enviada.</strong>
        <span className="text-[var(--text-secondary)]">
          Na prévia você vê a tela como o aluno, mas nada é gravado. Para testar de verdade, entre com o login do aluno (de preferência numa janela anônima).
        </span>
      </div>
    );
  }
  if (feito) {
    return (
      <div className="rounded-2xl border border-[var(--border)] bg-[var(--surface)] p-4 text-sm flex flex-wrap items-center justify-between gap-2">
        <span>
          <strong>{titulo}</strong> · obrigada pela resposta! Ela ajuda a deixar as aulas melhores.
        </span>
        <button
          type="button"
          disabled={pend}
          onClick={() =>
            start(async () => {
              if (!previa) {
                const r = await apagarRespostaPesquisa(id);
                if (r.error) return setErro(r.error);
              }
              setNota(null);
              setErro(null);
              setFeito("");
            })
          }
          className="text-sm font-semibold underline underline-offset-2 disabled:opacity-60"
        >
          {pend ? "Abrindo..." : "Mudar minha resposta"}
        </button>
        {erro && <p className="m-0 w-full text-sm text-[var(--danger-text)]">{erro}</p>}
      </div>
    );
  }
  return (
    <form
      action={(fd) =>
        start(async () => {
          if (previa) return setFeito("previa");
          const r = await responderPesquisa(fd);
          if (r.error) setErro(r.error);
          else setFeito("enviado");
        })
      }
      className="rounded-2xl border border-[var(--gold)] bg-[var(--surface)] p-4 flex flex-col gap-3"
    >
      <input type="hidden" name="pesquisa_id" value={id} />
      <input type="hidden" name="nota" value={nota ?? ""} />
      <div className="flex flex-col gap-0.5">
        <span className="text-xs font-semibold uppercase tracking-wide text-[var(--gold-text)]">Pesquisa rápida · 1 minuto</span>
        <span className="text-[15px] font-semibold">{titulo}</span>
        <span className="text-[13px] text-[var(--text-secondary)]">De 0 a 10, quanto você recomendaria estas aulas a um colega?</span>
      </div>
      <div role="group" aria-label="Nota de 0 a 10" className="grid grid-cols-11 gap-1">
        {Array.from({ length: 11 }, (_, n) => (
          <button
            key={n}
            type="button"
            aria-pressed={nota === n}
            onClick={() => setNota(n)}
            className={`h-10 rounded-lg text-sm font-semibold border ${
              nota === n ? "bg-[var(--accent)] text-[var(--accent-contrast)] border-[var(--accent)]" : "border-[var(--border-strong)]"
            }`}
          >
            {n}
          </button>
        ))}
      </div>
      {nota != null && (
        <>
          <input name="ajudou" placeholder="O que mais ajudou até agora? (opcional)" className="h-11 rounded-xl border border-[var(--border-strong)] bg-[var(--surface)] px-3 text-sm" />
          <input name="melhorar" placeholder="O que podemos melhorar? (opcional)" className="h-11 rounded-xl border border-[var(--border-strong)] bg-[var(--surface)] px-3 text-sm" />
          <div className="flex items-center gap-3">
            <button type="submit" disabled={pend} className="h-10 px-4 rounded-xl bg-[var(--accent)] text-[var(--accent-contrast)] text-sm font-semibold disabled:opacity-60">
              {pend ? "Enviando..." : "Enviar"}
            </button>
            <span className="text-xs text-[var(--text-secondary)]">Anônima no relatório da empresa.</span>
          </div>
        </>
      )}
      {erro && <p className="m-0 text-sm text-[var(--danger-text)]">{erro}</p>}
    </form>
  );
}
