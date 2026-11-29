"use client";

import { useState, useTransition } from "react";
import { salvarMeusDados } from "@/app/(aluno)/aluno/perfil/actions";

type Dados = Record<string, string | null | undefined>;

const FUSOS = [
  ["America/Sao_Paulo", "Brasília (Brasil)"],
  ["America/Manaus", "Manaus (Brasil)"],
  ["America/Mexico_City", "Cidade do México"],
  ["America/Bogota", "Bogotá / Lima"],
  ["America/Santiago", "Santiago"],
  ["America/Argentina/Buenos_Aires", "Buenos Aires"],
  ["America/New_York", "Nova York"],
  ["Europe/Lisbon", "Lisboa"],
  ["Europe/Madrid", "Madri"],
];

export default function MeusDadosForm({ d }: { d: Dados }) {
  const [msg, setMsg] = useState<string | null>(null);
  const [pend, start] = useTransition();
  const campo = "h-11 rounded-xl border border-[var(--border-strong)] bg-[var(--surface)] px-3 text-[15px] font-normal w-full";
  const C = (n: string, l: string, p?: string, t = "text") => (
    <label key={n} className="flex flex-col gap-1.5 text-[13px] font-semibold">
      {l}
      <input name={n} type={t} defaultValue={d[n] ?? ""} placeholder={p} className={campo} />
    </label>
  );
  return (
    <form
      action={(fd) =>
        start(async () => {
          const r = await salvarMeusDados(fd);
          setMsg(r?.error ?? "✓ Salvo");
        })
      }
      className="flex flex-col gap-4"
    >
      <div className="grid gap-3 sm:grid-cols-2">
        {C("nome", "Nome completo")}
        {C("apelido", "Como prefere ser chamado(a)", "Ex.: Luis")}
        {C("telefone", "WhatsApp", "+55 11 9…", "tel")}
        {C("cidade", "Cidade", "Ex.: São Paulo")}
        {C("cargo", "Cargo", "Ex.: Gerente de projetos")}
        {C("empresa", "Empresa")}
        {C("linkedin", "LinkedIn (opcional)", "linkedin.com/in/…")}
        {C("aniversario", "Aniversário (dia e mês)", "Ex.: 14/03")}
        <label className="flex flex-col gap-1.5 text-[13px] font-semibold sm:col-span-2">
          Fuso horário
          <select name="fuso" defaultValue={d.fuso ?? "America/Sao_Paulo"} className={campo}>
            {FUSOS.map(([v, r]) => (
              <option key={v} value={v}>
                {r}
              </option>
            ))}
          </select>
        </label>
      </div>
      <p className="m-0 text-xs text-[var(--text-secondary)]">
        WhatsApp, cidade, empresa, cargo, LinkedIn e aniversário ficam só entre você e a direção da Tu Prof.
      </p>
      <div className="flex items-center gap-3">
        <button type="submit" disabled={pend} className="h-11 px-5 rounded-xl bg-[var(--accent)] text-[var(--accent-contrast)] text-sm font-semibold disabled:opacity-60">
          {pend ? "Salvando..." : "Salvar meus dados"}
        </button>
        {msg && <span className="text-sm">{msg}</span>}
      </div>
    </form>
  );
}
