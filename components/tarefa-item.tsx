"use client";

import { useState, useTransition } from "react";
import GravadorAudio, { type AudioGravado } from "./gravador-audio";
import { salvarEntrega } from "@/app/(aluno)/aluno/tarefas/actions";
import { createClient } from "@/lib/supabase/client";
import type { TarefaAluno } from "@/lib/tarefas";

type Props = {
  tarefa: TarefaAluno;
  alunoId: string;
  meta?: string | null;
  compacta?: boolean;
  previa?: boolean;
};

const AJUDA: Record<string, string> = {
  texto: "Escreva a sua resposta aqui",
  audio: "Grave um áudio aqui mesmo",
  link: "A atividade é feita fora da plataforma",
};

export default function TarefaItem({ tarefa, alunoId, meta, compacta = false, previa = false }: Props) {
  const [feita, setFeita] = useState(tarefa.concluida);
  const [aberta, setAberta] = useState(false);
  const [resposta, setResposta] = useState(tarefa.resposta ?? "");
  const [temAudio, setTemAudio] = useState(!!tarefa.arquivoPath);
  const [erro, setErro] = useState<string | null>(null);
  const [isPending, startTransition] = useTransition();
  const [audio, setAudio] = useState<AudioGravado | null>(null);
  const [chaveGravador, setChaveGravador] = useState(0);

  const simples = tarefa.entrega === "feito";

  function marcar(valor: boolean, extra: { resposta?: string; arquivoPath?: string } = {}) {
    setErro(null);
    setFeita(valor);
    if (previa) {
      // Prévia da equipe: mostra o efeito, mas não grava nada para o aluno.
      if (valor) setAberta(false);
      return;
    }
    startTransition(async () => {
      const r = await salvarEntrega(tarefa.id, { concluida: valor, ...extra });
      if (r?.error) {
        setErro(r.error);
        setFeita(!valor);
      } else if (valor) {
        setAberta(false);
      }
    });
  }

  function clicarCaixa() {
    if (simples || feita) marcar(!feita);
    else setAberta((a) => !a);
  }

  async function enviarAudio(a: AudioGravado) {
    setErro(null);
    if (previa) {
      setTemAudio(true);
      marcar(true);
      return;
    }
    const supabase = createClient();
    const caminho = `${alunoId}/${tarefa.id}/${Date.now()}.${a.ext}`;
    const { error } = await supabase.storage
      .from("entregas")
      .upload(caminho, a.blob, { upsert: true, contentType: a.blob.type || undefined });
    if (error) {
      setErro("Não foi possível enviar o áudio. Tente de novo.");
      return;
    }
    setTemAudio(true);
    setAudio(null);
    setChaveGravador((k) => k + 1);
    marcar(true, { arquivoPath: caminho });
  }

  return (
    <div
      className={`rounded-[14px] border border-[var(--border)] bg-[var(--surface)] ${
        compacta ? "" : ""
      }`}
    >
      <button
        type="button"
        onClick={clicarCaixa}
        disabled={isPending}
        aria-pressed={feita}
        className="w-full min-h-[60px] flex items-center gap-3.5 px-3.5 py-3 text-left"
      >
        <span
          className={`w-6 h-6 shrink-0 rounded-[7px] flex items-center justify-center ${
            feita
              ? "bg-[var(--gold)] border border-[var(--gold)]"
              : "bg-[var(--surface)] border-[1.5px] border-[#8f96a3]"
          }`}
        >
          {feita && (
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#0e1b33" strokeWidth="3" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
              <path d="M5 12l5 5L20 7" />
            </svg>
          )}
        </span>
        <span className="flex-1 min-w-0 flex flex-col gap-0.5">
          <span
            className={`text-[15px] font-medium ${
              feita ? "line-through text-[var(--text-secondary)]" : "text-[var(--text-primary)]"
            }`}
          >
            {tarefa.texto}
          </span>
          {(meta || (!simples && !feita)) && (
            <span className="text-xs text-[var(--text-secondary)]">
              {[meta, !simples && !feita ? AJUDA[tarefa.entrega] : null].filter(Boolean).join(" · ")}
            </span>
          )}
        </span>
      </button>

      {aberta && !feita && (
        <div className="px-3.5 pb-4 space-y-3 border-t border-[var(--border-soft)] pt-3">
          {tarefa.entrega === "texto" && (
            <>
              <label className="sr-only" htmlFor={`resp-${tarefa.id}`}>
                Sua resposta
              </label>
              <textarea
                id={`resp-${tarefa.id}`}
                rows={4}
                value={resposta}
                onChange={(e) => setResposta(e.target.value)}
                placeholder="Escreva aqui"
                className="w-full rounded-[10px] border border-[var(--border-strong)] bg-[var(--surface)] px-3.5 py-3 text-[15px]"
              />
              <button
                type="button"
                disabled={isPending || !resposta.trim()}
                onClick={() => marcar(true, { resposta: resposta.trim() })}
                className="h-11 px-5 rounded-xl bg-[var(--accent)] text-[var(--accent-contrast)] text-sm font-semibold disabled:opacity-50"
              >
                Enviar resposta
              </button>
            </>
          )}

          {tarefa.entrega === "audio" && (
            <div className="flex flex-col gap-3">
              {temAudio && <span className="text-xs text-[var(--text-secondary)]">Você já enviou um áudio. Pode gravar outro, se quiser.</span>}
              <GravadorAudio key={chaveGravador} onPronto={setAudio} onDescartar={() => setAudio(null)} />
              {audio && (
                <button
                  type="button"
                  disabled={isPending}
                  onClick={() => enviarAudio(audio)}
                  className="self-start h-11 px-5 rounded-xl bg-[var(--accent)] text-[var(--accent-contrast)] text-sm font-semibold disabled:opacity-50"
                >
                  Enviar áudio
                </button>
              )}
            </div>
          )}

          {tarefa.entrega === "link" && (
            <div className="flex flex-wrap gap-2">
              {tarefa.linkUrl && (
                <a
                  href={tarefa.linkUrl}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="h-11 px-5 rounded-xl bg-[var(--accent)] text-[var(--accent-contrast)] text-sm font-semibold flex items-center"
                >
                  Abrir atividade ↗
                </a>
              )}
              <button
                type="button"
                disabled={isPending}
                onClick={() => marcar(true)}
                className="h-11 px-5 rounded-xl border border-[var(--accent)] text-[var(--text-primary)] text-sm font-semibold"
              >
                Já fiz, marcar como feita
              </button>
            </div>
          )}
        </div>
      )}

      {feita && tarefa.comentario && (
        <p className="px-3.5 pb-3 text-[13px] text-[var(--text-secondary)]">
          <span className="font-semibold text-[var(--gold-text)]">Professora:</span> {tarefa.comentario}
        </p>
      )}

      {erro && (
        <p role="alert" className="px-3.5 pb-3 text-sm text-[var(--danger-text)]">
          {erro}
        </p>
      )}
    </div>
  );
}
