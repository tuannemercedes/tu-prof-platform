"use client";

import { useState, useTransition } from "react";
import CalendarGrid from "./calendar-grid";
import { saveTema, deleteTema } from "@/app/(admin)/admin/(gestao)/clube/actions";

type Tema = { id: string; data: string; tema: string; descricao: string | null; idioma: string; hora: string; ficha_url: string | null };

export default function ClubeCalendarManager({ temas }: { temas: Tema[] }) {
  const [selecionado, setSelecionado] = useState<string | null>(null);
  const [idioma, setIdioma] = useState<"espanhol" | "ingles">("espanhol");
  const doIdioma = temas.filter((t) => t.idioma === idioma);
  const [error, setError] = useState<string | null>(null);
  const [isPending, startTransition] = useTransition();

  const temaDoDia = doIdioma.find((t) => t.data === selecionado) ?? null;

  function handleSubmit(formData: FormData) {
    setError(null);
    startTransition(async () => {
      const result = await saveTema(formData);
      if (result?.error) setError(result.error);
      else setSelecionado(null);
    });
  }

  function handleDelete() {
    if (!temaDoDia) return;
    setError(null);
    startTransition(async () => {
      const fd = new FormData();
      fd.set("id", temaDoDia.id);
      await deleteTema(fd);
      setSelecionado(null);
    });
  }

  return (
    <div className="space-y-3">
      <div role="group" aria-label="Idioma do clube" className="inline-flex bg-[var(--surface-3)] rounded-full p-1 gap-1">
        {(["espanhol", "ingles"] as const).map((i) => (
          <button
            key={i}
            type="button"
            aria-pressed={idioma === i}
            onClick={() => {
              setIdioma(i);
              setSelecionado(null);
            }}
            className={`h-8 px-4 rounded-full text-[13px] font-semibold ${idioma === i ? "bg-[var(--navy)] text-[var(--gold-light)]" : "text-[var(--text-secondary)]"}`}
          >
            {i === "espanhol" ? "Espanhol" : "Inglês"}
          </button>
        ))}
      </div>
      <CalendarGrid
        eventos={doIdioma.map((t) => ({ data: t.data, tema: t.tema }))}
        selectedDate={selecionado}
        onDayClick={(data) => {
          setSelecionado(data);
          setError(null);
        }}
      />

      {selecionado && (
        <form action={handleSubmit} className="space-y-2 border border-[var(--border)] rounded-lg p-3">
          <input type="hidden" name="id" value={temaDoDia?.id ?? ""} />
          <input type="hidden" name="data" value={selecionado} />
          <input type="hidden" name="idioma" value={idioma} />
          <p className="text-xs text-[var(--text-secondary)]">
            {new Date(`${selecionado}T00:00:00`).toLocaleDateString("pt-BR", {
              day: "2-digit",
              month: "long",
              year: "numeric",
            })}
          </p>
          <input
            type="text"
            name="tema"
            required
            defaultValue={temaDoDia?.tema ?? ""}
            placeholder="Tema da conversa"
            className="bg-[var(--surface)] w-full rounded-md border border-[var(--border-strong)] px-3 py-2 text-sm"
          />
          <textarea
            name="descricao"
            defaultValue={temaDoDia?.descricao ?? ""}
            placeholder="Descrição (opcional)"
            rows={2}
            className="bg-[var(--surface)] w-full rounded-md border border-[var(--border-strong)] px-3 py-2 text-sm"
          />
          <div className="flex flex-wrap gap-2">
            <label className="flex flex-col gap-1 text-xs text-[var(--text-secondary)]">
              Horário
              <input
                type="time"
                name="hora"
                defaultValue={(temaDoDia?.hora ?? "19:00").slice(0, 5)}
                className="bg-[var(--surface)] rounded-md border border-[var(--border-strong)] px-3 py-2 text-sm"
              />
            </label>
            <label className="flex-1 min-w-[220px] flex flex-col gap-1 text-xs text-[var(--text-secondary)]">
              Ficha do encontro (link)
              <input
                type="text"
                name="ficha_url"
                defaultValue={temaDoDia?.ficha_url ?? ""}
                placeholder="/clube/espanhol/01-tema.html ou https://..."
                className="bg-[var(--surface)] w-full rounded-md border border-[var(--border-strong)] px-3 py-2 text-sm"
              />
            </label>
          </div>
          <div className="flex items-center gap-3">
            <button
              type="submit"
              disabled={isPending}
              className="rounded-md bg-[var(--accent)] text-[var(--accent-contrast)] text-sm font-medium px-3 py-1.5 disabled:opacity-50 btn-glow"
            >
              {isPending ? "Salvando..." : "Salvar"}
            </button>
            <button
              type="button"
              onClick={() => setSelecionado(null)}
              className="text-xs text-[var(--text-secondary)] hover:underline"
            >
              Cancelar
            </button>
            {temaDoDia && (
              <button
                type="button"
                onClick={handleDelete}
                disabled={isPending}
                className="text-xs text-[var(--text-faint)] hover:text-[var(--danger-text)] ml-auto"
              >
                Excluir
              </button>
            )}
          </div>
          {error && <p className="text-sm text-[var(--danger-text)]">{error}</p>}
        </form>
      )}
    </div>
  );
}
