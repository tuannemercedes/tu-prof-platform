"use client";

import { useState, useTransition } from "react";
import Link from "next/link";
import { avisarFalta, simularFalta, type Simulacao } from "@/app/reposicao-actions";

const campo = "rounded-[10px] border border-[var(--border-strong)] bg-[var(--surface)] px-3.5 py-3 text-[15px] font-normal";
const botao = "h-[46px] px-5 rounded-xl bg-[var(--accent)] text-[var(--accent-contrast)] font-semibold text-[15px] disabled:opacity-60";

// O aluno avisa que não vai poder ir. Antes de confirmar, a plataforma mostra se o aviso está no prazo
// e se ainda há reposição disponível no mês (regras da escola).
export default function NaoVouPoderIr({ aulaId, demonstracao }: { aulaId: string; demonstracao?: boolean }) {
  const [etapa, setEtapa] = useState<"fechado" | "motivo" | "conferir" | "feito">("fechado");
  const [motivo, setMotivo] = useState("");
  const [sim, setSim] = useState<Simulacao | null>(null);
  const [resultado, setResultado] = useState<string | null>(null);
  const [erro, setErro] = useState<string | null>(null);
  const [pend, start] = useTransition();

  if (etapa === "feito") {
    return (
      <div className="flex flex-col gap-2">
        <p className="m-0 text-[15px]">
          {resultado === "credito"
            ? "Aviso registrado. Você ganhou um crédito de reposição: escolha o novo horário em Minhas reposições."
            : resultado === "limite"
              ? "Aviso registrado. Como você já usou as reposições deste mês, esta aula não gera crédito."
              : "Aviso registrado. Como foi fora do prazo, esta aula conta como dada e não tem reposição."}
        </p>
        {resultado === "credito" && (
          <Link href="/aluno/reposicoes" className="self-start text-sm font-semibold text-[var(--gold-text)]">
            Ir para Minhas reposições →
          </Link>
        )}
      </div>
    );
  }

  if (etapa === "fechado") {
    return (
      <button type="button" onClick={() => setEtapa("motivo")} className="self-start h-[46px] px-5 rounded-xl border border-[var(--border-strong)] font-semibold text-[15px]">
        Não vou poder ir
      </button>
    );
  }

  function conferir() {
    setErro(null);
    if (!motivo.trim()) {
      setErro("Conte o motivo da falta.");
      return;
    }
    start(async () => {
      const r = await simularFalta(aulaId);
      if (r.error) setErro(r.error);
      else {
        setSim(r.ok!);
        setEtapa("conferir");
      }
    });
  }

  function confirmar() {
    setErro(null);
    start(async () => {
      const r = await avisarFalta(aulaId, motivo);
      if (r.error) setErro(r.error);
      else {
        setResultado(r.resultado ?? null);
        setEtapa("feito");
      }
    });
  }

  return (
    <div className="flex flex-col gap-3">
      {etapa === "motivo" && (
        <>
          <label className="flex flex-col gap-1.5 text-[13px] font-semibold">
            Qual é o motivo?
            <textarea rows={2} value={motivo} onChange={(e) => setMotivo(e.target.value)} className={campo} placeholder="Ex.: viagem a trabalho" />
          </label>
          <div className="flex flex-wrap gap-2">
            <button type="button" onClick={conferir} disabled={pend || demonstracao} className={botao}>
              {pend ? "Conferindo..." : "Continuar"}
            </button>
            <button type="button" onClick={() => setEtapa("fechado")} className="h-[46px] px-4 text-sm font-semibold text-[var(--text-secondary)]">
              Voltar
            </button>
          </div>
        </>
      )}
      {etapa === "conferir" && sim && (
        <>
          <div className={`rounded-xl px-4 py-3 text-[15px] leading-relaxed ${sim.gera_credito ? "bg-[var(--success-bg)]" : "bg-[var(--surface-2)]"}`}>
            {!sim.no_prazo ? (
              <>
                <strong>Fora do prazo.</strong> O aviso precisa chegar com pelo menos {sim.prazo_horas} horas de antecedência. Esta aula vai contar como dada, sem
                reposição.
              </>
            ) : sim.gera_credito ? (
              <>
                <strong>No prazo.</strong> Você ganha um crédito de reposição, válido por {sim.validade_dias} dias (dentro do seu contrato). Reposições neste mês:{" "}
                {sim.usados + 1} de {sim.limite}.
              </>
            ) : (
              <>
                <strong>No prazo, mas sem reposição.</strong> Você já usou {sim.usados} de {sim.limite} {sim.limite === 1 ? "reposição" : "reposições"} deste mês,
                então esta aula não gera crédito. Se for uma emergência, fale com a escola.
              </>
            )}
          </div>
          <div className="flex flex-wrap gap-2">
            <button type="button" onClick={confirmar} disabled={pend || demonstracao} className={botao}>
              {pend ? "Enviando..." : "Confirmar o aviso"}
            </button>
            <button type="button" onClick={() => setEtapa("motivo")} className="h-[46px] px-4 text-sm font-semibold text-[var(--text-secondary)]">
              Voltar
            </button>
          </div>
        </>
      )}
      {erro && <p className="m-0 text-sm text-[var(--danger-text)]">{erro}</p>}
      {demonstracao && <p className="m-0 text-xs text-[var(--text-secondary)]">Na visualização da equipe o envio fica desligado.</p>}
    </div>
  );
}
