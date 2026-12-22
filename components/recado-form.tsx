"use client";

import { useRef, useState, useTransition } from "react";
import { enviarRecado } from "@/app/recado-actions";

export default function RecadoForm({ alunoId, placeholder }: { alunoId: string; placeholder: string }) {
  const ref = useRef<HTMLFormElement>(null);
  const [erro, setErro] = useState<string | null>(null);
  const [pend, start] = useTransition();
  return (
    <form
      ref={ref}
      action={(fd) =>
        start(async () => {
          setErro(null);
          const r = await enviarRecado(fd);
          if (r.error) setErro(r.error);
          else ref.current?.reset();
        })
      }
      className="flex flex-col gap-2"
    >
      <input type="hidden" name="aluno_id" value={alunoId} />
      <label className="sr-only" htmlFor="recado-texto">
        Recado
      </label>
      <textarea
        id="recado-texto"
        name="texto"
        rows={3}
        maxLength={2000}
        required
        placeholder={placeholder}
        className="rounded-[12px] border border-[var(--border-strong)] bg-[var(--surface)] px-3.5 py-3 text-[15px] resize-y"
      />
      {erro && <p className="m-0 text-sm text-[var(--danger-text)]">{erro}</p>}
      <div>
        <button
          type="submit"
          disabled={pend}
          className="h-11 px-5 rounded-xl bg-[var(--accent)] text-[var(--accent-contrast)] text-sm font-semibold disabled:opacity-60"
        >
          {pend ? "Enviando..." : "Enviar recado"}
        </button>
      </div>
    </form>
  );
}
