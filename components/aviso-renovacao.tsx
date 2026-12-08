"use client";

import { useState, useTransition } from "react";
import { pedirRenovacao } from "@/app/(aluno)/aluno/renovacao-actions";

function dataBR(iso: string) {
  const [, m, d] = iso.split("-");
  return `${d}/${m}`;
}

/** Aviso de fim de plano no Início do aluno, com o pedido de renovação. */
export default function AvisoRenovacao({ fim, encerrado, consultaAte, pedido }: { fim: string; encerrado: boolean; consultaAte: string | null; pedido: boolean }) {
  const [enviado, setEnviado] = useState(pedido);
  const [erro, setErro] = useState("");
  const [pendente, iniciar] = useTransition();

  return (
    <div className="mt-4 max-w-2xl flex flex-wrap items-center justify-between gap-3 rounded-2xl border border-[var(--gold)] bg-white/[0.06] px-4 py-3">
      <p className="m-0 text-sm leading-snug">
        {encerrado ? (
          <>
            Seu plano terminou em <b>{dataBR(fim)}</b>.{consultaAte ? <> O material do Portal fica para consulta até {dataBR(consultaAte)}.</> : null}
          </>
        ) : (
          <>
            Seu plano termina em <b>{dataBR(fim)}</b>. Quer continuar com a gente?
          </>
        )}
      </p>
      {enviado ? (
        <span className="text-sm font-semibold text-[var(--gold-light)]">Pedido enviado. A equipe vai falar com você.</span>
      ) : (
        <button
          type="button"
          disabled={pendente}
          onClick={() =>
            iniciar(async () => {
              const r = await pedirRenovacao();
              if (r?.error) setErro(r.error);
              else setEnviado(true);
            })
          }
          className="botao-ouro h-10 px-4 rounded-xl text-sm font-semibold disabled:opacity-60"
        >
          {pendente ? "Enviando..." : "Quero renovar"}
        </button>
      )}
      {erro && <p className="m-0 w-full text-xs text-[var(--gold-light)]">{erro}</p>}
    </div>
  );
}
