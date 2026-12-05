"use client";

import { useState, useTransition } from "react";
import { createClient } from "@/lib/supabase/client";
import MaterialClubeBotoes from "@/components/material-clube-botoes";
import { alternarMaterialClube, excluirMaterialClube, salvarMaterialClube } from "@/app/(admin)/admin/(gestao)/clube/actions";
import type { MaterialClube } from "@/components/clube-calendar-manager";

type Tema = { id: string; data: string; hora: string; tema: string; descricao: string | null; ficha_url: string | null; roteiro: string | null };

const quandoLongo = (t: Tema) => {
  const dia = new Intl.DateTimeFormat("pt-BR", { weekday: "long", day: "numeric", month: "long", timeZone: "UTC" }).format(new Date(t.data + "T12:00:00Z"));
  const [h, m] = (t.hora || "19:00").split(":");
  return `${dia} · ${m === "00" ? `${Number(h)}h` : `${Number(h)}h${m}`}`;
};

const rotulo = "text-[11px] font-semibold uppercase tracking-[0.12em] text-[var(--gold-text)]";
const campo = "bg-[var(--surface)] w-full rounded-md border border-[var(--border-strong)] px-3 py-2 text-sm text-[var(--text-primary)]";

// O encontro aberto na tela da equipe: o que o aluno vê, o roteiro da aula e os materiais.
export default function DetalheEncontro({
  tema,
  confirmados,
  materiais,
  onEditar,
  onFechar,
}: {
  tema: Tema;
  confirmados: number;
  materiais: MaterialClube[];
  onEditar: () => void;
  onFechar: () => void;
}) {
  const [novo, setNovo] = useState(false);
  const [isPending, startTransition] = useTransition();

  return (
    <article className="rounded-2xl border border-[var(--border)] bg-[var(--surface)] p-5 flex flex-col gap-5">
      <header className="flex flex-wrap items-start justify-between gap-3">
        <div className="flex flex-col gap-1 min-w-0">
          <span className={`${rotulo} first-letter:uppercase`}>{quandoLongo(tema)}</span>
          <h3 className="m-0 font-serif font-semibold text-[26px] leading-tight">{tema.tema}</h3>
          <span className="text-xs text-[var(--text-secondary)]">
            {confirmados ? `${confirmados} confirmado${confirmados > 1 ? "s" : ""}` : "Ninguém confirmou ainda"}
          </span>
        </div>
        <div className="flex gap-2">
          <button type="button" onClick={onEditar} className="h-9 px-3.5 rounded-full border border-[var(--border-strong)] text-xs font-semibold">
            Editar
          </button>
          <button type="button" onClick={onFechar} aria-label="Fechar" className="h-9 w-9 rounded-full border border-[var(--border-strong)] text-sm">
            ×
          </button>
        </div>
      </header>

      <section className="flex flex-col gap-1.5">
        <span className={rotulo}>O que o aluno vê</span>
        <p className="m-0 text-[15px] leading-relaxed">{tema.descricao || <em className="text-[var(--text-secondary)]">Sem descrição.</em>}</p>
      </section>

      <section className="flex flex-col gap-1.5">
        <span className={rotulo}>O que faremos em sala · só a equipe vê</span>
        {tema.roteiro ? (
          <p className="m-0 text-[15px] leading-relaxed whitespace-pre-line">{tema.roteiro}</p>
        ) : (
          <p className="m-0 text-sm text-[var(--text-secondary)]">
            Ainda sem roteiro.{" "}
            <button type="button" onClick={onEditar} className="font-semibold underline">
              Escrever agora
            </button>
          </p>
        )}
      </section>

      <section className="flex flex-col gap-2.5">
        <span className={rotulo}>Materiais</span>
        {!tema.ficha_url && materiais.length === 0 && (
          <p className="m-0 text-sm text-[var(--text-secondary)]">Nenhum material ainda. Adicione a ficha ou um arquivo abaixo.</p>
        )}
        {tema.ficha_url && (
          <div className="flex flex-wrap items-center justify-between gap-2 rounded-xl border border-[var(--border)] px-3.5 py-3">
            <div className="flex flex-col">
              <span className="text-sm font-semibold">Ficha do encontro</span>
              <span className="text-xs text-[var(--text-secondary)]">Os alunos veem e baixam pelo Club</span>
            </div>
            <MaterialClubeBotoes url={tema.ficha_url} titulo={tema.tema} compacto />
          </div>
        )}
        {materiais.map((m) => (
          <div key={m.id} className="flex flex-wrap items-center justify-between gap-2 rounded-xl border border-[var(--border)] px-3.5 py-3">
            <div className="flex flex-col min-w-0">
              <span className="text-sm font-semibold">{m.titulo}</span>
              <label className="inline-flex items-center gap-1.5 text-xs text-[var(--text-secondary)]">
                <input
                  type="checkbox"
                  checked={m.para_alunos}
                  disabled={isPending}
                  onChange={(e) => startTransition(() => alternarMaterialClube(m.id, e.target.checked))}
                />
                {m.para_alunos ? "Liberado para os alunos" : "Só a equipe vê"}
              </label>
            </div>
            <div className="flex items-center gap-1.5">
              <MaterialClubeBotoes url={m.url} titulo={m.titulo} compacto />
              <button
                type="button"
                disabled={isPending}
                onClick={() => {
                  if (confirm(`Excluir “${m.titulo}”?`)) startTransition(() => excluirMaterialClube(m.id));
                }}
                className="h-8 px-2 text-xs text-[var(--text-faint)] hover:text-[var(--danger-text)]"
              >
                Excluir
              </button>
            </div>
          </div>
        ))}
        {novo ? (
          <NovoMaterial temaId={tema.id} onPronto={() => setNovo(false)} />
        ) : (
          <button
            type="button"
            onClick={() => setNovo(true)}
            className="self-start h-9 px-3.5 rounded-full border border-dashed border-[var(--gold)] text-xs font-semibold text-[var(--gold-text)]"
          >
            + Adicionar material
          </button>
        )}
      </section>
    </article>
  );
}

function NovoMaterial({ temaId, onPronto }: { temaId: string; onPronto: () => void }) {
  const [modo, setModo] = useState<"arquivo" | "link" | "html">("arquivo");
  const [titulo, setTitulo] = useState("");
  const [link, setLink] = useState("");
  const [html, setHtml] = useState("");
  const [arquivo, setArquivo] = useState<File | null>(null);
  const [paraAlunos, setParaAlunos] = useState(true);
  const [erro, setErro] = useState<string | null>(null);
  const [enviando, setEnviando] = useState(false);

  async function salvar() {
    setErro(null);
    if (!titulo.trim()) return setErro("Dê um nome ao material.");
    setEnviando(true);
    try {
      let arquivo_path: string | null = null;
      if (modo !== "link") {
        const supabase = createClient();
        const corpo: Blob | null = modo === "arquivo" ? arquivo : html.trim() ? new Blob([html], { type: "text/html" }) : null;
        if (!corpo) throw new Error(modo === "arquivo" ? "Escolha um arquivo." : "Cole o HTML do material.");
        const nome = modo === "arquivo" && arquivo ? arquivo.name : "material.html";
        const limpo = nome.normalize("NFD").replace(/[^\w.-]+/g, "-").toLowerCase();
        arquivo_path = `${temaId}/${Date.now()}-${limpo}`;
        const { error } = await supabase.storage.from("clube").upload(arquivo_path, corpo, { contentType: corpo.type || undefined });
        if (error) throw new Error("Não deu para enviar o arquivo (até 20 MB).");
      }
      const r = await salvarMaterialClube({ tema_id: temaId, titulo, url: modo === "link" ? link : null, arquivo_path, para_alunos: paraAlunos });
      if (r?.error) throw new Error(r.error);
      onPronto();
    } catch (e) {
      setErro(e instanceof Error ? e.message : "Não deu para salvar.");
    }
    setEnviando(false);
  }

  return (
    <div className="rounded-xl border border-[var(--border-strong)] p-3.5 flex flex-col gap-2.5">
      <input value={titulo} onChange={(e) => setTitulo(e.target.value)} placeholder="Nome do material (ex.: Slides do encontro)" className={campo} />
      <div role="group" aria-label="Tipo de material" className="inline-flex self-start bg-[var(--surface-3)] rounded-full p-1 gap-1">
        {(
          [
            ["arquivo", "Arquivo (PDF, imagem, HTML)"],
            ["link", "Link"],
            ["html", "Colar HTML"],
          ] as const
        ).map(([k, r]) => (
          <button
            key={k}
            type="button"
            aria-pressed={modo === k}
            onClick={() => setModo(k)}
            className={`h-7 px-3 rounded-full text-xs font-semibold ${modo === k ? "bg-[var(--navy)] text-[var(--gold-light)]" : "text-[var(--text-secondary)]"}`}
          >
            {r}
          </button>
        ))}
      </div>
      {modo === "arquivo" && <input type="file" onChange={(e) => setArquivo(e.target.files?.[0] ?? null)} className="text-sm" />}
      {modo === "link" && <input value={link} onChange={(e) => setLink(e.target.value)} placeholder="https://... (Canva, Google Docs, YouTube...)" className={campo} />}
      {modo === "html" && (
        <textarea value={html} onChange={(e) => setHtml(e.target.value)} rows={5} placeholder="<!doctype html>..." className={`${campo} font-mono text-xs`} />
      )}
      <label className="inline-flex items-center gap-2 text-sm">
        <input type="checkbox" checked={paraAlunos} onChange={(e) => setParaAlunos(e.target.checked)} />
        Liberar para os alunos (aparece na ficha do encontro)
      </label>
      {erro && <p className="m-0 text-sm text-[var(--danger-text)]">{erro}</p>}
      <div className="flex gap-2">
        <button
          type="button"
          onClick={salvar}
          disabled={enviando}
          className="h-9 px-4 rounded-lg bg-[var(--accent)] text-[var(--accent-contrast)] text-sm font-semibold disabled:opacity-60"
        >
          {enviando ? "Enviando..." : "Salvar material"}
        </button>
        <button type="button" onClick={onPronto} className="h-9 px-3 text-sm text-[var(--text-secondary)]">
          Cancelar
        </button>
      </div>
    </div>
  );
}
