"use client";

import { useState, useTransition } from "react";
import { salvarCheckpoint } from "@/app/(admin)/admin/alunos/[id]/actions";
import Link from "next/link";
import { NIVEIS, type Nivel, type DetalhesPortal } from "@/lib/evolucao";

type Props = {
  alunoId: string;
  competencias: string[];
  iniciais: Record<string, number>;
  numero: number;
  idioma: "espanhol" | "ingles" | null;
  niveis?: readonly Nivel[];
  turmaId?: string | null; // régua de um programa (O Portal); sem isso, régua padrão
  programa?: string | null;
  ficha?: string | null; // "portal" = ficha completa
};

const campoTexto = "rounded-[10px] border border-[var(--border-strong)] bg-[var(--surface)] px-3 py-2.5 text-[14px] font-normal";
const rotuloCampo = "flex flex-col gap-1.5 text-[13px] font-semibold";

export default function CheckpointForm({ alunoId, competencias, iniciais, numero, idioma, niveis: rotulos, turmaId = null, programa, ficha }: Props) {
  const portal = ficha === "portal";
  const escala = rotulos?.length ? rotulos : NIVEIS;
  const longa = escala.length > 3 || escala.some((n) => n.rotulo.length > 14);
  const [d, setD] = useState<DetalhesPortal>({ momento: "regular", evidencias: {}, focos: ["", ""] });
  const mudar = (p: Partial<DetalhesPortal>) => setD((x) => ({ ...x, ...p }));
  const [niveis, setNiveis] = useState<Record<string, number>>(iniciais);
  const [comentario, setComentario] = useState("");
  const [titulo, setTitulo] = useState(numero === 1 ? "Diagnóstico inicial" : `Checkpoint ${numero - 1}`);
  const [msg, setMsg] = useState<{ ok: boolean; texto: string } | null>(null);
  const [isPending, startTransition] = useTransition();

  function salvar() {
    setMsg(null);
    startTransition(async () => {
      const r = await salvarCheckpoint(alunoId, niveis, comentario, titulo, idioma, turmaId, portal ? limpar(d) : {});
      if (r?.error) setMsg({ ok: false, texto: r.error });
      else {
        setComentario("");
        if (portal) setD({ momento: "regular", evidencias: {}, focos: ["", ""] });
        setMsg({ ok: true, texto: "Checkpoint salvo. O aluno já vê em Evolução." });
      }
    });
  }

  return (
    <section className="bg-[var(--surface)] border border-[var(--border)] rounded-[18px] p-[22px] flex flex-col gap-4">
      <h2 className="m-0 font-serif font-semibold text-[26px]">Novo checkpoint</h2>
      <p className="m-0 text-sm text-[var(--text-secondary)] leading-relaxed">
        Quem preenche é a professora, mais ou menos a cada 4 aulas (o Início avisa quando chega a hora). Em cada competência, marque como o
        aluno está hoje e escreva um comentário curto. O primeiro checkpoint é o diagnóstico: é o ponto de partida para mostrar a evolução.
        Clicar de novo num nível marcado desmarca.
        {!programa && (
          <>
            {" "}Para mudar as competências ou o nome dos níveis, vá em{" "}
            <Link href="/admin/configuracoes?aba=ferramentas" className="font-semibold underline">
              Configurações → Ferramentas
            </Link>
            .
          </>
        )}
      </p>
      {programa && (
        <p className="m-0 text-[13px] rounded-xl bg-[var(--surface-2)] border border-[var(--border)] px-3.5 py-2.5">
          Régua de <strong>{programa}</strong>: {competencias.length} dimensões e escala de {(rotulos ?? NIVEIS).length} níveis, a mesma do material
          do aluno. Ela é fixa do programa (não muda em Configurações) e vale para todos os alunos dele.
        </p>
      )}
      <label className="flex flex-col gap-1.5 text-[13px] font-semibold max-w-sm">
        Nome
        <input
          value={titulo}
          onChange={(e) => setTitulo(e.target.value)}
          className="h-[42px] rounded-[10px] border border-[var(--border-strong)] bg-[var(--surface)] px-3 text-[15px] font-normal"
        />
      </label>
      {competencias.map((c) => (
        <div key={c} className="flex flex-wrap gap-3 items-center justify-between py-2 border-b border-[var(--border-soft)]">
          <span className="text-[15px] font-semibold">{c}</span>
          {/* Escalas com rótulos longos (O Portal) ocupam a linha inteira, um botão por nível. */}
          <div
            className={longa ? "grid gap-1.5 w-full" : "flex gap-1.5"}
            style={longa ? { gridTemplateColumns: `repeat(${escala.length}, minmax(0, 1fr))` } : undefined}
            role="group"
            aria-label={c}
          >
            {escala.map((n) => {
              const on = niveis[c] === n.valor;
              return (
                <button
                  key={n.valor}
                  type="button"
                  aria-pressed={on}
                  onClick={() => {
                    // Clicar de novo no nível marcado desmarca (a competência fica sem avaliação).
                    const novo = { ...niveis };
                    if (on) delete novo[c];
                    else novo[c] = n.valor;
                    setNiveis(novo);
                  }}
                  title={on ? "Clique de novo para desmarcar" : undefined}
                  className={`${longa ? "min-h-[44px] py-1.5 px-2 rounded-[12px] leading-tight" : "h-[38px] px-3 rounded-full"} text-[13px] font-medium border ${
                    on
                      ? "bg-[var(--accent)] text-[var(--accent-contrast)] border-[var(--accent)]"
                      : "bg-[var(--surface)] text-[var(--text-secondary)] border-[var(--border-strong)]"
                  }`}
                >
                  {n.rotulo}
                </button>
              );
            })}
          </div>
          {portal && (
            <input
              aria-label={`Evidência · ${c}`}
              value={d.evidencias?.[c] ?? ""}
              onChange={(e) => mudar({ evidencias: { ...d.evidencias, [c]: e.target.value } })}
              placeholder="Evidência: uma frase sobre o que você observou"
              className={`${campoTexto} w-full`}
            />
          )}
        </div>
      ))}
      {portal && (
        <div className="flex flex-col gap-3">
          <label className={rotuloCampo}>
            Momento
            <select value={d.momento} onChange={(e) => mudar({ momento: e.target.value as DetalhesPortal["momento"] })} className={`${campoTexto} max-w-sm`}>
              <option value="regular">Checkpoint</option>
              <option value="semana26">Semana 26 (continuidade)</option>
              <option value="semana39">Semana 39 (Travessia)</option>
            </select>
          </label>
          <label className={rotuloCampo}>
            Ponto forte
            <input value={d.ponto_forte ?? ""} onChange={(e) => mudar({ ponto_forte: e.target.value })} className={campoTexto} />
          </label>
          <div className="grid gap-2 sm:grid-cols-2">
            {[0, 1].map((i) => (
              <label key={i} className={rotuloCampo}>
                Foco {i + 1}
                <input
                  value={d.focos?.[i] ?? ""}
                  onChange={(e) => {
                    const f = [...(d.focos ?? ["", ""])];
                    f[i] = e.target.value;
                    mudar({ focos: f });
                  }}
                  placeholder={i ? "Opcional" : ""}
                  className={campoTexto}
                />
              </label>
            ))}
          </div>
          <label className={rotuloCampo}>
            Meta no trabalho real
            <input value={d.meta ?? ""} onChange={(e) => mudar({ meta: e.target.value })} className={campoTexto} />
          </label>
          <label className={rotuloCampo}>
            Hábito fora da aula
            <input
              value={d.habito ?? ""}
              onChange={(e) => mudar({ habito: e.target.value })}
              placeholder="Club Tu Prof, FIA ou UZUS: o quê e com que frequência"
              className={campoTexto}
            />
          </label>
          {d.momento === "semana26" && (
            <div className="grid gap-2 sm:grid-cols-2">
              <label className={rotuloCampo}>
                Continuidade
                <select
                  value={d.continuidade ?? ""}
                  onChange={(e) => mudar({ continuidade: (e.target.value || undefined) as DetalhesPortal["continuidade"] })}
                  className={campoTexto}
                >
                  <option value="">—</option>
                  <option value="segue">Segue</option>
                  <option value="nao_segue">Não segue</option>
                  <option value="vai_pensar">Vai pensar</option>
                </select>
              </label>
              <label className={rotuloCampo}>
                Data
                <input type="date" value={d.continuidade_data ?? ""} onChange={(e) => mudar({ continuidade_data: e.target.value })} className={campoTexto} />
              </label>
            </div>
          )}
          {d.momento === "semana39" && (
            <label className={rotuloCampo}>
              Travessia candidata
              <input
                value={d.travessia_candidata ?? ""}
                onChange={(e) => mudar({ travessia_candidata: e.target.value })}
                placeholder="Situação real que o aluno vai conduzir na Travessia Final"
                className={campoTexto}
              />
            </label>
          )}
        </div>
      )}
      <label className="flex flex-col gap-1.5 text-[13px] font-semibold">
        Comentário para o aluno
        <textarea
          rows={3}
          value={comentario}
          onChange={(e) => setComentario(e.target.value)}
          placeholder="O que melhorou e qual é o próximo foco"
          className="rounded-[10px] border border-[var(--border-strong)] bg-[var(--surface)] px-3.5 py-3 text-[15px] font-normal"
        />
      </label>
      <p className="m-0 text-[13px] text-[var(--text-secondary)]">
        Esses checkpoints viram o relatório do aluno e, no Corporate, o relatório enviado à empresa.
      </p>
      <div className="flex items-center gap-3.5 flex-wrap">
        <button
          type="button"
          onClick={salvar}
          disabled={isPending}
          className="h-[46px] px-[22px] rounded-xl bg-[var(--accent)] text-[var(--accent-contrast)] font-semibold text-[15px] disabled:opacity-60"
        >
          {isPending ? "Salvando..." : "Salvar checkpoint"}
        </button>
        {msg && (
          <span role="status" className={`text-sm font-semibold ${msg.ok ? "text-[var(--success-text)]" : "text-[var(--danger-text)]"}`}>
            {msg.texto}
          </span>
        )}
      </div>
    </section>
  );
}

// Só guarda o que foi preenchido; continuidade e Travessia só no momento certo.
function limpar(d: DetalhesPortal): DetalhesPortal {
  const t = (x?: string) => x?.trim() || undefined;
  const evidencias = Object.fromEntries(Object.entries(d.evidencias ?? {}).map(([k, v]) => [k, v.trim()]).filter(([, v]) => v));
  const focos = (d.focos ?? []).map((f) => f.trim()).filter(Boolean).slice(0, 2);
  const out: DetalhesPortal = {
    momento: d.momento,
    evidencias: Object.keys(evidencias).length ? evidencias : undefined,
    ponto_forte: t(d.ponto_forte),
    focos: focos.length ? focos : undefined,
    meta: t(d.meta),
    habito: t(d.habito),
  };
  if (d.momento === "semana26") {
    out.continuidade = d.continuidade;
    out.continuidade_data = t(d.continuidade_data);
  }
  if (d.momento === "semana39") out.travessia_candidata = t(d.travessia_candidata);
  return JSON.parse(JSON.stringify(out));
}
