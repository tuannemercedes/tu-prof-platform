"use client";

import { useState, useTransition } from "react";
import CalendarGrid from "./calendar-grid";
import DetalheEncontro from "./clube-detalhe-encontro";
import { saveTema, deleteTema } from "@/app/(admin)/admin/(gestao)/clube/actions";

type Tema = {
  id: string;
  data: string;
  tema: string;
  descricao: string | null;
  idioma: string;
  hora: string;
  ficha_url: string | null;
  roteiro: string | null;
};
export type MaterialClube = { id: string; tema_id: string; titulo: string; url: string; para_alunos: boolean };

const quando = (t: Tema) => {
  const dia = new Intl.DateTimeFormat("pt-BR", { weekday: "short", day: "numeric", month: "short", timeZone: "UTC" })
    .format(new Date(t.data + "T12:00:00Z"))
    .replace(/\./g, "");
  const [h, m] = (t.hora || "19:00").split(":");
  return `${dia} · ${m === "00" ? `${Number(h)}h` : `${Number(h)}h${m}`}`;
};
const mes = (data: string) =>
  new Intl.DateTimeFormat("pt-BR", { month: "long", year: "numeric", timeZone: "UTC" }).format(new Date(data + "T12:00:00Z"));

export default function ClubeCalendarManager({
  temas,
  presencas = {},
  materiais = [],
}: {
  temas: Tema[];
  presencas?: Record<string, number>;
  materiais?: MaterialClube[];
}) {
  const [selecionado, setSelecionadoBase] = useState<string | null>(null);
  const [editando, setEditando] = useState(false);
  const setSelecionado = (d: string | null) => {
    setSelecionadoBase(d);
    setEditando(false);
  };
  const [idioma, setIdioma] = useState<"espanhol" | "ingles">("espanhol");
  const doIdioma = temas.filter((t) => t.idioma === idioma);
  const [error, setError] = useState<string | null>(null);
  const [isPending, startTransition] = useTransition();

  const hoje = new Date().toISOString().slice(0, 10);
  const proximos = doIdioma.filter((t) => t.data >= hoje).sort((a, b) => (a.data < b.data ? -1 : 1));
  const temaDoDia = doIdioma.find((t) => t.data === selecionado) ?? null;

  function handleSubmit(formData: FormData) {
    setError(null);
    startTransition(async () => {
      const result = await saveTema(formData);
      if (result?.error) setError(result.error);
      else setEditando(false);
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
      <div className="grid gap-5 items-start lg:grid-cols-[minmax(0,1fr)_340px]">
      <div className="space-y-3 min-w-0">
      <CalendarGrid
        eventos={doIdioma.map((t) => ({ data: t.data, tema: t.tema }))}
        selectedDate={selecionado}
        onDayClick={(data) => {
          setSelecionado(data);
          setError(null);
        }}
      />

      {selecionado && temaDoDia && !editando && (
        <DetalheEncontro
          tema={temaDoDia}
          confirmados={presencas[temaDoDia.id] ?? 0}
          materiais={materiais.filter((m) => m.tema_id === temaDoDia.id)}
          onEditar={() => setEditando(true)}
          onFechar={() => setSelecionado(null)}
        />
      )}

      {selecionado && (!temaDoDia || editando) && (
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
          <label className="flex flex-col gap-1 text-xs text-[var(--text-secondary)]">
            Descrição (o aluno vê)
            <textarea
              name="descricao"
              defaultValue={temaDoDia?.descricao ?? ""}
              placeholder="Uma frase sobre o tema"
              rows={2}
              className="bg-[var(--surface)] w-full rounded-md border border-[var(--border-strong)] px-3 py-2 text-sm text-[var(--text-primary)]"
            />
          </label>
          <label className="flex flex-col gap-1 text-xs text-[var(--text-secondary)]">
            O que faremos em sala (roteiro · só a equipe vê)
            <textarea
              name="roteiro"
              defaultValue={temaDoDia?.roteiro ?? ""}
              placeholder={"1. Abertura: pergunta para todos\n2. Vocabulário da ficha\n3. Conversa em duplas\n4. Roda aberta\n5. Fechamento"}
              rows={7}
              className="bg-[var(--surface)] w-full rounded-md border border-[var(--border-strong)] px-3 py-2 text-sm text-[var(--text-primary)]"
            />
          </label>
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
              Ficha principal do encontro (link)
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
              onClick={() => (temaDoDia ? setEditando(false) : setSelecionado(null))}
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
                Excluir encontro
              </button>
            )}
          </div>
          {error && <p className="text-sm text-[var(--danger-text)]">{error}</p>}
        </form>
      )}
      </div>

      {/* A mesma lista que o aluno vê: próximos encontros por mês. Clique para editar. */}
      <aside className="rounded-xl border border-[var(--border)] bg-[var(--surface)] p-3 flex flex-col gap-3 lg:max-h-[640px] lg:overflow-y-auto">
        <p className="m-0 text-xs font-semibold uppercase tracking-wide text-[var(--text-secondary)]">Próximos encontros</p>
        {proximos.length === 0 && <p className="m-0 text-sm text-[var(--text-secondary)]">Nenhum tema publicado.</p>}
        {[...new Set(proximos.map((t) => mes(t.data)))].map((m) => (
          <div key={m} className="flex flex-col gap-1">
            <p className="m-0 text-[13px] font-semibold first-letter:uppercase">{m}</p>
            {proximos
              .filter((t) => mes(t.data) === m)
              .map((t) => (
                <button
                  key={t.id}
                  type="button"
                  onClick={() => {
                    setSelecionado(t.data);
                    setError(null);
                  }}
                  className={`text-left rounded-lg px-2.5 py-2 flex flex-col gap-0.5 border ${
                    selecionado === t.data ? "border-[var(--gold)] bg-[var(--surface-2)]" : "border-transparent hover:bg-[var(--surface-2)]"
                  }`}
                >
                  <span className="text-[11px] font-semibold uppercase tracking-wide text-[var(--gold-text)]">{quando(t)}</span>
                  <span className="text-sm font-medium leading-snug">{t.tema}</span>
                  <span className="text-xs text-[var(--text-secondary)]">
                    {presencas[t.id] ? `${presencas[t.id]} confirmado${presencas[t.id] > 1 ? "s" : ""}` : "ninguém confirmou ainda"}
                    {t.ficha_url ? " · com ficha" : " · sem ficha"}
                    {materiais.some((m) => m.tema_id === t.id) ? ` · +${materiais.filter((m) => m.tema_id === t.id).length} material` : ""}
                  </span>
                </button>
              ))}
          </div>
        ))}
      </aside>
      </div>
    </div>
  );
}
