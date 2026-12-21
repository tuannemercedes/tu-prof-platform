"use client";

import { useState, useTransition } from "react";
import { avaliarAula } from "@/app/avaliacao-actions";
// Rótulos repetidos aqui: lib/avaliacoes importa código só de servidor.
const ROTULO_NOTA = ["", "Fraca", "Regular", "Boa", "Muito boa", "Excelente"];

// Cartão no Início, de vez em quando: o aluno avalia a última aula para a escola.
export default function AvaliacaoCartao({ aulaId, tema, quando, previa = false }: { aulaId: string; tema: string; quando: string; previa?: boolean }) {
  const [nota, setNota] = useState<number | null>(null);
  const [feito, setFeito] = useState<"" | "enviado" | "dispensado" | "previa">("");
  const [erro, setErro] = useState<string | null>(null);
  const [pend, start] = useTransition();

  function enviar(fd: FormData) {
    setErro(null);
    start(async () => {
      if (previa) return setFeito("previa");
      const r = await avaliarAula(fd);
      if (r.error) setErro(r.error);
      else setFeito(fd.get("acao") === "agora_nao" ? "dispensado" : "enviado");
    });
  }

  if (feito === "previa") {
    return (
      <div className="rounded-2xl border border-[var(--gold)] bg-[var(--surface)] p-4 text-sm flex flex-col gap-1">
        <strong>Isto é a prévia: a avaliação não foi enviada.</strong>
        <span className="text-[var(--text-secondary)]">Na prévia você vê a tela como o aluno, mas nada é gravado.</span>
      </div>
    );
  }
  if (feito) {
    return (
      <div className="rounded-2xl border border-[var(--border)] bg-[var(--surface)] p-4 text-sm">
        {feito === "enviado"
          ? "Obrigada pela avaliação! Ela ajuda a Tu Prof a deixar as aulas cada vez melhores."
          : "Tudo bem. Pedimos de novo mais para a frente."}
      </div>
    );
  }

  return (
    <form action={enviar} className="rounded-2xl border border-[var(--gold)] bg-[var(--surface)] p-4 flex flex-col gap-3">
      <input type="hidden" name="aula_id" value={aulaId} />
      <input type="hidden" name="nota" value={nota ?? ""} />
      <div className="flex flex-col gap-0.5">
        <span className="text-xs font-semibold uppercase tracking-wide text-[var(--gold-text)]">Sua opinião · 1 minuto</span>
        <span className="text-[15px] font-semibold">Como foi a aula «{tema}»?</span>
        <span className="text-[13px] text-[var(--text-secondary)]">{quando}</span>
      </div>
      <div role="group" aria-label="Nota de 1 a 5" className="grid grid-cols-5 gap-1.5">
        {[1, 2, 3, 4, 5].map((n) => (
          <button
            key={n}
            type="button"
            aria-pressed={nota === n}
            onClick={() => setNota(n)}
            className={`min-h-12 rounded-lg border px-1 py-1.5 flex flex-col items-center justify-center leading-tight ${
              nota === n ? "bg-[var(--accent)] text-[var(--accent-contrast)] border-[var(--accent)]" : "border-[var(--border-strong)]"
            }`}
          >
            <span className="text-sm font-semibold">{n}</span>
            <span className="text-[11px]">{ROTULO_NOTA[n]}</span>
          </button>
        ))}
      </div>
      <label className="flex flex-col gap-1.5 text-[13px] font-semibold">
        Quer contar algo para a escola? (opcional)
        <textarea
          name="comentario"
          rows={2}
          maxLength={1200}
          placeholder="O que ajudou, o que pode melhorar..."
          className="rounded-[10px] border border-[var(--border-strong)] bg-[var(--surface)] px-3 py-2 text-[14px] font-normal resize-y"
        />
      </label>
      <label className="flex items-start gap-2 text-[13px]">
        <input type="checkbox" name="mostrar_professor" value="1" className="mt-0.5 w-[18px] h-[18px] shrink-0" />
        <span>
          Pode mostrar esta avaliação ao meu professor
          <span className="block text-[var(--text-secondary)]">Se você não marcar, só a coordenação da Tu Prof lê.</span>
        </span>
      </label>
      {erro && <p className="m-0 text-sm text-[var(--danger-text)]">{erro}</p>}
      <div className="flex flex-wrap items-center gap-3">
        <button
          type="submit"
          name="acao"
          value="enviar"
          disabled={pend || nota === null}
          className="h-10 px-4 rounded-xl bg-[var(--accent)] text-[var(--accent-contrast)] text-sm font-semibold disabled:opacity-50"
        >
          {pend ? "Enviando..." : "Enviar avaliação"}
        </button>
        <button type="submit" name="acao" value="agora_nao" formNoValidate disabled={pend} className="text-sm underline underline-offset-2 disabled:opacity-60">
          Agora não
        </button>
      </div>
    </form>
  );
}
