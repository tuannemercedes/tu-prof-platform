"use client";

import { useMemo, useState, useTransition } from "react";
import { createClient } from "@/lib/supabase/client";
import GravadorAudio, { type AudioGravado } from "./gravador-audio";
import { salvarDevolutiva } from "@/app/(admin)/admin/missoes/actions";
import FRASES from "@/lib/phrasebank-portal-ingles.json";

// Devolutiva individual semanal do O Portal · Inglês (Documento 4, seção 03):
// quatro movimentos (efeito · um acerto · até dois focos com escada · uma frase para o Phrasebank),
// por escrito ou em áudio. A frase escolhida entra com estrela no Phrasebank do aluno.
type Frase = { k: string; cap: string; sem: string; f: string; n: string; ex: string; ruim: boolean };
const TODAS = (FRASES as Frase[]).filter((x) => !x.ruim);

export default function DevolutivaPortal({
  entregaId,
  alunoId,
  nomeAluno,
  comentario,
  audioUrl,
  phrasebank,
  modo,
}: {
  entregaId: string;
  alunoId: string;
  nomeAluno: string;
  comentario: string | null;
  audioUrl: string | null;
  phrasebank: string | null;
  modo: "fala" | "escrita";
}) {
  const [texto, setTexto] = useState(comentario ?? "");
  const [audio, setAudio] = useState<AudioGravado | null>(null);
  const [chave, setChave] = useState(phrasebank ?? "");
  const [busca, setBusca] = useState("");
  const [msg, setMsg] = useState<{ ok: boolean; t: string } | null>(null);
  const [pend, start] = useTransition();

  const escolhida = TODAS.find((x) => x.k === chave) ?? null;
  const opcoes = useMemo(() => {
    const q = busca.trim().toLowerCase();
    if (q.length < 2) return [];
    return TODAS.filter((x) => `${x.ex} ${x.f}`.toLowerCase().includes(q)).slice(0, 8);
  }, [busca]);

  function salvar() {
    setMsg(null);
    start(async () => {
      let audioPath: string | null = null;
      if (audio) {
        audioPath = `${alunoId}/devolutivas/${entregaId}-${Date.now()}.${audio.ext}`;
        const { error } = await createClient()
          .storage.from("entregas")
          .upload(audioPath, audio.blob, { contentType: audio.blob.type || undefined });
        if (error) {
          setMsg({ ok: false, t: "Não foi possível enviar o áudio. Tente de novo." });
          return;
        }
      }
      const r = await salvarDevolutiva({ id: entregaId, comentario: texto, audioPath, phrasebank: chave || null });
      if (r?.error) setMsg({ ok: false, t: r.error });
      else {
        setAudio(null);
        setMsg({ ok: true, t: "Devolutiva enviada. O aluno vê na Missão e recebe aviso no sino e por e-mail." });
      }
    });
  }

  return (
    <div className="flex flex-col gap-3 rounded-2xl border border-[var(--border)] bg-[var(--surface-2)] p-4">
      <p className="m-0 text-[13px] text-[var(--text-secondary)]">
        <strong className="text-[var(--text)]">Semana de {modo}.</strong> Quatro movimentos: o efeito · um acerto (a frase exata) · até dois focos, cada um com
        a versão segura e a elegante · uma frase para o Phrasebank. {modo === "fala" ? "Se quiser, responda em áudio." : "Responda por escrito."}
      </p>
      <textarea
        rows={5}
        value={texto}
        onChange={(e) => setTexto(e.target.value)}
        placeholder={"Effect: …\nWhat worked: «…»\nFocus: You said «…». Safe: «…». More polished: «…»"}
        aria-label={`Devolutiva para ${nomeAluno}`}
        className="rounded-xl border border-[var(--border-strong)] bg-[var(--surface)] px-3 py-2 text-[15px]"
      />
      <div className="flex flex-col gap-1.5">
        <span className="text-[13px] font-semibold">Devolutiva em áudio {modo === "escrita" ? "(opcional)" : ""}</span>
        {audioUrl && !audio && <audio src={audioUrl} controls preload="none" className="w-full" />}
        <GravadorAudio onPronto={setAudio} onDescartar={() => setAudio(null)} limiteSeg={300} rotulo={audioUrl ? "Gravar de novo" : "Gravar a devolutiva"} />
      </div>
      <div className="flex flex-col gap-1.5">
        <span className="text-[13px] font-semibold">Para o Phrasebank</span>
        {escolhida ? (
          <div className="flex flex-wrap items-center gap-2 rounded-xl border border-[var(--border-strong)] bg-[var(--surface)] px-3 py-2">
            <span className="text-[15px]">★ {escolhida.ex}</span>
            <span className="text-xs text-[var(--text-secondary)]">
              {escolhida.f} · {escolhida.n}
            </span>
            <button type="button" className="ml-auto text-xs font-semibold text-[var(--gold-text)]" onClick={() => setChave("")}>
              Trocar
            </button>
          </div>
        ) : (
          <>
            <input
              value={busca}
              onChange={(e) => setBusca(e.target.value)}
              placeholder="Busque a frase das escadas (ex.: by Friday, follow up)"
              className="h-10 rounded-xl border border-[var(--border-strong)] bg-[var(--surface)] px-3 text-[14px]"
            />
            {opcoes.length > 0 && (
              <ul className="m-0 p-0 list-none flex flex-col rounded-xl border border-[var(--border)] bg-[var(--surface)] overflow-hidden">
                {opcoes.map((x) => (
                  <li key={x.k}>
                    <button
                      type="button"
                      className="w-full text-left px-3 py-2 text-[14px] hover:bg-[var(--surface-2)]"
                      onClick={() => {
                        setChave(x.k);
                        setBusca("");
                      }}
                    >
                      {x.ex}{" "}
                      <span className="text-xs text-[var(--text-secondary)]">
                        · semana {x.sem} · {x.n}
                      </span>
                    </button>
                  </li>
                ))}
              </ul>
            )}
          </>
        )}
        <span className="text-xs text-[var(--text-secondary)]">A frase entra com estrela no Phrasebank pessoal do aluno.</span>
      </div>
      <div className="flex flex-wrap items-center gap-3">
        <button
          type="button"
          onClick={salvar}
          disabled={pend || (!texto.trim() && !audio && !audioUrl)}
          className="h-10 px-4 rounded-xl bg-[var(--accent)] text-[var(--accent-contrast)] text-sm font-semibold disabled:opacity-50"
        >
          {pend ? "Enviando..." : comentario || audioUrl ? "Atualizar devolutiva" : "Enviar devolutiva"}
        </button>
        {msg && <span className={`text-[13px] ${msg.ok ? "text-[var(--success-text)]" : "text-[var(--danger,#b3261e)]"}`}>{msg.t}</span>}
      </div>
    </div>
  );
}
