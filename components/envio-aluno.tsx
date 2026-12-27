"use client";

import { useRef, useState, useTransition } from "react";
import { createClient } from "@/lib/supabase/client";
import { enviarMaterial } from "@/app/mentoria-actions";

const LIMITE_MB = 25;

// «Para a próxima aula»: o aluno manda um material real do trabalho (e-mail, slides, documento).
export default function EnvioAluno({ alunoId, idioma, previa }: { alunoId: string; idioma: string; previa: boolean }) {
  const form = useRef<HTMLFormElement>(null);
  const [erro, setErro] = useState<string | null>(null);
  const [ok, setOk] = useState(false);
  const [pend, start] = useTransition();

  function enviar(fd: FormData) {
    setErro(null);
    setOk(false);
    start(async () => {
      if (previa) {
        setErro("Na prévia nada é enviado.");
        return;
      }
      const arquivo = fd.get("arquivo") as File | null;
      fd.delete("arquivo");
      if (arquivo && arquivo.size) {
        if (arquivo.size > LIMITE_MB * 1024 * 1024) return setErro(`O arquivo pode ter até ${LIMITE_MB} MB.`);
        const nome = arquivo.name
          .normalize("NFD")
          .replace(/[^\w.-]+/g, "_")
          .slice(-80);
        const caminho = `${alunoId}/envios/${Date.now()}-${nome}`;
        const { error } = await createClient()
          .storage.from("entregas")
          .upload(caminho, arquivo, { contentType: arquivo.type || undefined });
        if (error) return setErro("Não deu para enviar o arquivo. Tente de novo.");
        fd.set("arquivo_path", caminho);
        fd.set("arquivo_nome", arquivo.name);
      }
      const r = await enviarMaterial(fd);
      if (r.error) setErro(r.error);
      else {
        form.current?.reset();
        setOk(true);
      }
    });
  }

  return (
    <form ref={form} action={enviar} className="flex flex-col gap-3">
      <input type="hidden" name="idioma" value={idioma} />
      <label className="flex flex-col gap-1.5 text-[13px] font-semibold">
        O que você quer trabalhar
        <textarea
          name="texto"
          rows={3}
          maxLength={2000}
          placeholder="Ex.: preciso responder este e-mail do cliente até quinta; vou apresentar estes slides na reunião de segunda"
          className="rounded-[12px] border border-[var(--border-strong)] bg-[var(--surface)] px-3.5 py-3 text-[15px] font-normal resize-y"
        />
      </label>
      <div className="grid gap-3 sm:grid-cols-2">
        <label className="flex flex-col gap-1.5 text-[13px] font-semibold">
          Link (opcional)
          <input
            name="link"
            placeholder="Google Slides, Drive, documento..."
            className="h-11 rounded-[12px] border border-[var(--border-strong)] bg-[var(--surface)] px-3.5 text-[15px] font-normal"
          />
        </label>
        <label className="flex flex-col gap-1.5 text-[13px] font-semibold">
          Arquivo (opcional, até {LIMITE_MB} MB)
          <input
            name="arquivo"
            type="file"
            className="text-sm font-normal file:mr-3 file:h-10 file:px-3 file:rounded-lg file:border file:border-[var(--border-strong)] file:bg-[var(--surface-2)]"
          />
        </label>
      </div>
      {erro && <p className="m-0 text-sm text-[var(--danger-text)]">{erro}</p>}
      {ok && <p className="m-0 text-sm text-[var(--gold-text)]">Enviado. Seu professor vê antes da próxima aula.</p>}
      <div>
        <button
          type="submit"
          disabled={pend}
          className="h-11 px-5 rounded-xl bg-[var(--accent)] text-[var(--accent-contrast)] text-sm font-semibold disabled:opacity-60"
        >
          {pend ? "Enviando..." : "Enviar para a próxima aula"}
        </button>
      </div>
    </form>
  );
}
