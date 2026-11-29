"use client";

import { useState, useTransition } from "react";
import { criarAcessoRh } from "@/app/(admin)/admin/(gestao)/empresas/actions";

// Cria o login do RH e mostra a senha uma única vez para a fundadora repassar.
export default function AcessoRhForm({ empresaId, emailSugerido, nomeSugerido }: { empresaId: string; emailSugerido?: string | null; nomeSugerido?: string | null }) {
  const [res, setRes] = useState<{ error?: string; email?: string; senha?: string | null } | null>(null);
  const [pend, start] = useTransition();
  const campo = "h-[42px] rounded-[10px] border border-[var(--border-strong)] bg-[var(--surface)] px-3 text-[15px] font-normal";
  return (
    <form action={(fd) => start(async () => setRes(await criarAcessoRh(fd)))} className="flex flex-col gap-3">
      <input type="hidden" name="empresa_id" value={empresaId} />
      <div className="grid sm:grid-cols-2 gap-3">
        <label className="flex flex-col gap-1.5 text-[13px] font-semibold">
          Nome
          <input name="nome" defaultValue={nomeSugerido ?? ""} className={campo} />
        </label>
        <label className="flex flex-col gap-1.5 text-[13px] font-semibold">
          E-mail
          <input name="email" type="email" required defaultValue={emailSugerido ?? ""} className={campo} />
        </label>
      </div>
      <div>
        <button type="submit" disabled={pend} className="h-11 px-[18px] rounded-xl bg-[var(--accent)] text-[var(--accent-contrast)] font-semibold text-sm disabled:opacity-60">
          {pend ? "Criando..." : "Criar acesso do RH"}
        </button>
      </div>
      {res?.error && <p className="m-0 text-sm text-[var(--danger-text)]">{res.error}</p>}
      {res?.email && (
        <p className="m-0 rounded-xl bg-[var(--success-bg)] text-[var(--success-text)] p-3 text-sm">
          Acesso criado para <b>{res.email}</b>.{" "}
          {res.senha ? (
            <>
              Senha: <b className="font-mono">{res.senha}</b>. Anote agora (ela não aparece de novo) e envie junto com o link da plataforma.
            </>
          ) : (
            "O e-mail já tinha conta: a senha continua a mesma (use “Gerar nova senha” se precisar)."
          )}
        </p>
      )}
    </form>
  );
}
