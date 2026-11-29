"use client";

import { useState, useTransition } from "react";
import { confirmarPresencaClube } from "@/app/(aluno)/aluno/clube/actions";

type Props = {
  temaId: string;
  confirmadoInicial: boolean | null;
  aberta: boolean;
  prazo: string; // "terça, 2 fev, 19h"
  previa?: boolean;
};

// "Vou" / "Não vou", até 24 horas antes do encontro.
export default function ClubeRsvpButtons({ temaId, confirmadoInicial, aberta, prazo, previa = false }: Props) {
  const [confirmado, setConfirmado] = useState(confirmadoInicial);
  const [erro, setErro] = useState<string | null>(null);
  const [isPending, startTransition] = useTransition();

  function handleClick(value: boolean) {
    const antes = confirmado;
    setConfirmado(value);
    setErro(null);
    if (previa) return; // na prévia nada é salvo
    startTransition(async () => {
      const r = await confirmarPresencaClube(temaId, value);
      if (r?.error) {
        setConfirmado(antes);
        setErro(r.error);
      }
    });
  }

  if (!aberta) {
    return (
      <p className="m-0 text-[13px] text-[var(--text-secondary)]">
        Confirmação encerrada.{" "}
        {confirmado === true ? "Você confirmou presença." : confirmado === false ? "Você avisou que não vai." : "Você não respondeu."}
      </p>
    );
  }

  const base = "h-10 px-4 rounded-full text-sm font-semibold border transition-colors disabled:opacity-60";
  return (
    <div className="flex flex-col gap-2">
      <div className="flex flex-wrap items-center gap-2">
        <button
          type="button"
          onClick={() => handleClick(true)}
          disabled={isPending}
          aria-pressed={confirmado === true}
          className={`${base} ${
            confirmado === true
              ? "bg-[var(--accent)] text-[var(--accent-contrast)] border-[var(--accent)]"
              : "bg-[var(--surface)] border-[var(--border-strong)] hover:border-[var(--accent)]"
          }`}
        >
          {confirmado === true ? "Vou ✓" : "Vou"}
        </button>
        <button
          type="button"
          onClick={() => handleClick(false)}
          disabled={isPending}
          aria-pressed={confirmado === false}
          className={`${base} ${
            confirmado === false
              ? "bg-[var(--surface-3)] border-[var(--text-secondary)]"
              : "bg-[var(--surface)] border-[var(--border-strong)] hover:border-[var(--text-secondary)]"
          }`}
        >
          {confirmado === false ? "Não vou ✓" : "Não vou"}
        </button>
        <span className="text-xs text-[var(--text-secondary)]">Responda até {prazo}</span>
      </div>
      {erro && <p className="m-0 text-[13px] text-[var(--danger-text)]">{erro}</p>}
    </div>
  );
}
