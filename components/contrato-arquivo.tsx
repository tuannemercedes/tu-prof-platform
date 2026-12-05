"use client";

import { useRef, useState } from "react";
import { createClient } from "@/lib/supabase/client";
import { linkContratoArquivo, salvarContratoArquivo } from "@/app/(admin)/admin/(gestao)/financeiro/actions";

const botao = "h-9 px-3.5 rounded-lg border border-[var(--border-strong)] text-[13px] font-semibold disabled:opacity-60";

// Anexo do contrato assinado (PDF ou foto). Fica num espaço privado: só a administração abre.
export default function ContratoArquivo({ planoId, path }: { planoId: string; path: string | null }) {
  const [atual, setAtual] = useState(path);
  const [estado, setEstado] = useState<"" | "enviando" | "abrindo">("");
  const [erro, setErro] = useState<string | null>(null);
  const entrada = useRef<HTMLInputElement>(null);
  const nome = atual?.split("/").pop()?.replace(/^\d+-/, "");

  async function enviar(arquivo: File | undefined) {
    if (entrada.current) entrada.current.value = "";
    if (!arquivo) return;
    setErro(null);
    setEstado("enviando");
    const limpo = arquivo.name.normalize("NFD").replace(/[^\w.-]+/g, "-").toLowerCase();
    const caminho = `${planoId}/${Date.now()}-${limpo}`;
    const { error } = await createClient().storage.from("contratos").upload(caminho, arquivo, { contentType: arquivo.type || undefined });
    const r = error ? { error: "Não deu para enviar (até 15 MB)." } : await salvarContratoArquivo(planoId, caminho);
    if (r?.error) setErro(r.error);
    else setAtual(caminho);
    setEstado("");
  }

  async function abrir() {
    setErro(null);
    const w = window.open("", "_blank");
    setEstado("abrindo");
    const r = await linkContratoArquivo(planoId);
    setEstado("");
    if ("url" in r && r.url && w) w.location.href = r.url;
    else {
      w?.close();
      setErro(("error" in r && r.error) || "Não foi possível abrir.");
    }
  }

  async function remover() {
    if (!confirm("Remover o arquivo do contrato?")) return;
    setEstado("enviando");
    const r = await salvarContratoArquivo(planoId, null);
    if (r?.error) setErro(r.error);
    else setAtual(null);
    setEstado("");
  }

  return (
    <div className="flex flex-col gap-2 rounded-xl bg-[var(--surface-2)] p-3">
      <span className="text-[13px] font-semibold">Contrato assinado</span>
      {atual ? (
        <div className="flex flex-wrap items-center gap-2">
          <span className="text-[13px] text-[var(--text-secondary)] break-all">📎 {nome}</span>
          <button type="button" onClick={abrir} disabled={!!estado} className={botao}>
            {estado === "abrindo" ? "Abrindo..." : "Abrir ↗"}
          </button>
          <button type="button" onClick={() => entrada.current?.click()} disabled={!!estado} className={botao}>
            Trocar
          </button>
          <button type="button" onClick={remover} disabled={!!estado} className="h-9 px-2 text-[13px] text-[var(--text-faint)] hover:text-[var(--danger-text)]">
            Remover
          </button>
        </div>
      ) : (
        <div className="flex flex-wrap items-center gap-2">
          <button type="button" onClick={() => entrada.current?.click()} disabled={!!estado} className={botao}>
            {estado === "enviando" ? "Enviando..." : "Anexar arquivo"}
          </button>
          <span className="text-xs text-[var(--text-secondary)]">PDF ou foto do contrato assinado. Só você vê.</span>
        </div>
      )}
      {erro && <span className="text-[13px] font-semibold text-[var(--danger-text)]">{erro}</span>}
      <input ref={entrada} type="file" accept="application/pdf,image/*" className="hidden" onChange={(e) => enviar(e.target.files?.[0])} />
    </div>
  );
}
