"use client";

import Link from "next/link";
import { useState, useTransition } from "react";
import { confirmarPresencaClube } from "@/app/(aluno)/aluno/clube/actions";
import { NOME_CLUBE } from "@/lib/clube-nome";

type Props = {
  temaId: string;
  tema: string;
  quando: string;
  confirmadoInicial: boolean | null;
  aberta: boolean;
  prazo: string;
  href: string;
  previa?: boolean;
};

// Cartão do próximo encontro no Início: "Vou" com um toque, até 24h antes.
export default function ClubeCartao({ temaId, tema, quando, confirmadoInicial, aberta, prazo, href, previa = false }: Props) {
  const [vou, setVou] = useState(confirmadoInicial === true);
  const [erro, setErro] = useState<string | null>(null);
  const [isPending, startTransition] = useTransition();

  function alternar() {
    const novo = !vou;
    setVou(novo);
    setErro(null);
    if (previa) return; // na prévia nada é salvo
    startTransition(async () => {
      const r = await confirmarPresencaClube(temaId, novo);
      if (r?.error) {
        setVou(!novo);
        setErro(r.error);
      }
    });
  }

  return (
    <div className="rounded-2xl border border-[var(--border)] bg-[var(--surface)] p-4 flex flex-col gap-2">
      <div className="flex items-center gap-3.5">
        <Link href={href} className="flex-1 min-w-0 flex flex-col gap-0.5">
          <span className="text-xs text-[var(--text-secondary)]">
            {NOME_CLUBE} · {quando}
          </span>
          <span className="text-[15px] font-semibold">{tema}</span>
          <span className="text-xs text-[var(--text-faint)]">
            {aberta ? `Confirme até ${prazo}` : vou ? "Presença confirmada" : "Confirmação encerrada"}
          </span>
        </Link>
        {aberta && (
          <button
            type="button"
            onClick={alternar}
            disabled={isPending}
            aria-pressed={vou}
            className={`min-w-[92px] h-11 rounded-full text-sm font-semibold border border-[var(--accent)] ${
              vou ? "bg-[var(--accent)] text-[var(--accent-contrast)]" : "bg-[var(--surface)] text-[var(--text-primary)]"
            }`}
          >
            {vou ? "Confirmado" : "Vou"}
          </button>
        )}
      </div>
      {erro && <p className="m-0 text-[13px] text-[var(--danger-text)]">{erro}</p>}
    </div>
  );
}
