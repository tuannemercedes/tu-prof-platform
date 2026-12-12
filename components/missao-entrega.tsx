"use client";

import { useState, useTransition } from "react";
import GravadorAudio, { type AudioGravado } from "./gravador-audio";
import ConversaGuiada, { type Conversa } from "./conversa-guiada";
import { useRouter } from "next/navigation";
import { createClient } from "@/lib/supabase/client";
import { enviarMissao } from "@/app/(aluno)/aluno/missoes/actions";
import { dataHora } from "@/lib/data-hora";
import type { GravacaoEspelho } from "./material-card";

export type EntregaMissao = {
  id: string;
  created_at: string;
  texto: string | null;
  audioUrl: string | null;
  comentario: string | null;
  comentario_em: string | null;
  comentario_nome: string | null;
  devolutivaUrl?: string | null; // devolutiva em áudio (O Portal · Inglês)
  phrasebank?: string | null; // frase sugerida «Para o Phrasebank»
};

// Enunciado em texto simples: parágrafos separados por linha em branco;
// "Versão profissional:" no começo de um parágrafo vira destaque.
function Enunciado({ texto }: { texto: string }) {
  return (
    <div className="flex flex-col gap-3 text-[15.5px] leading-relaxed">
      {texto
        .split(/\n\s*\n/)
        .filter(Boolean)
        .map((par, i) => {
          const m = par.match(/^(Versão profissional:)\s*([\s\S]*)$/);
          return m ? (
            <div key={i} className="rounded-xl bg-[linear-gradient(155deg,#1d3766,#0e1b33)] text-[#eef2f8] px-4 py-3">
              <span className="block text-[11px] font-semibold uppercase tracking-[0.16em] text-[#e9cf8a] mb-1">Versão profissional</span>
              {m[2]}
            </div>
          ) : (
            <p key={i} className="m-0">
              {par}
            </p>
          );
        })}
    </div>
  );
}

export default function MissaoEntrega({
  materialId,
  titulo,
  enunciado,
  entrega,
  entregas,
  conversa,
  alunoId,
  readOnly,
  fechada = false,
  recursos = [],
  espelho = [],
  textoAnterior = null,
  onEnviada,
}: {
  materialId: string;
  titulo?: string;
  enunciado: string;
  entrega: string | null;
  entregas: EntregaMissao[];
  conversa?: Conversa | null;
  alunoId: string;
  readOnly: boolean;
  /** Plano encerrado: mostra as entregas, mas não aceita novas. */
  fechada?: boolean;
  /** materiais.recursos: destaque, espelho, reescrever_m5… */
  recursos?: string[];
  /** Espelho: gravações anteriores de «¿Quién eres?», para ouvir lado a lado. */
  espelho?: GravacaoEspelho[];
  /** Reescrita: o texto antigo que o aluno vai reescrever. */
  textoAnterior?: { titulo: string; texto: string; data: string } | null;
  onEnviada: () => void;
}) {
  const soMarcar = entrega === "feito";
  const registro = entrega === "registro";
  // O Portal · Inglês chama o Diário de Bordo de Logbook (recurso «logbook» nas missões).
  const logbook = recursos.includes("logbook");
  const diario = logbook ? "Logbook" : "Diário de Bordo";
  const pedeAudio = entrega !== "texto" && !soMarcar;
  const pedeTexto = entrega === "texto" || entrega === "audio_texto" || soMarcar || registro;
  const rotulo = registro
    ? diario
    : titulo?.startsWith("Missão da Semana")
      ? "Missão da Semana"
      : titulo && !titulo.startsWith("Missão Chave") && !titulo.startsWith("Entregar o Checkpoint")
        ? "Missão"
        : // O prazo segue o roteiro: 48 horas nas missões de destaque e nas produções longas.
          /48 (horas|h\b)/i.test(enunciado)
          ? "Missão Chave · 48 horas"
          : "Missão Chave · 24 horas";
  const router = useRouter();
  const [audio, setAudio] = useState<AudioGravado | null>(null);
  const [chaveGravador, setChaveGravador] = useState(0);
  const temConversa = !!conversa?.situacoes?.length;
  const [livre, setLivre] = useState(!temConversa);
  const [texto, setTexto] = useState("");
  const [erro, setErro] = useState<string | null>(null);
  const [abertoEstado, setAberto] = useState(entregas.length === 0);
  const aberto = abertoEstado && !fechada;
  // Na prévia, a entrega é simulada só na tela, para a equipe ver a experiência do aluno.
  const [simuladas, setSimuladas] = useState<EntregaMissao[]>([]);
  const lista = [...entregas, ...simuladas];
  const [enviando, startEnvio] = useTransition();

  function enviar() {
    setErro(null);
    if (!soMarcar && !audio && !texto.trim()) {
      setErro(pedeAudio ? "Grave o áudio antes de enviar." : "Escreva a sua resposta antes de enviar.");
      return;
    }
    if (readOnly) {
      setSimuladas((l) => [
        ...l,
        {
          id: `simulada-${l.length}`,
          created_at: new Date().toISOString(),
          texto: texto.trim() || null,
          audioUrl: audio?.url ?? null,
          comentario: null,
          comentario_em: null,
          comentario_nome: null,
        },
      ]);
      setAudio(null);
      setChaveGravador((k) => k + 1);
      setTexto("");
      setAberto(false);
      onEnviada();
      return;
    }
    startEnvio(async () => {
      let audioPath: string | null = null;
      if (audio) {
        audioPath = `${alunoId}/missoes/${materialId}/${Date.now()}.${audio.ext}`;
        const { error } = await createClient().storage.from("entregas").upload(audioPath, audio.blob, { contentType: audio.blob.type || undefined });
        if (error) {
          setErro("Não foi possível enviar o áudio. Tente de novo.");
          return;
        }
      }
      const r = await enviarMissao(materialId, audioPath, texto.trim() || null);
      if (r?.error) {
        setErro(r.error);
        return;
      }
      setAudio(null);
      setChaveGravador((k) => k + 1);
      setTexto("");
      setAberto(false);
      onEnviada();
      router.refresh();
    });
  }

  const botao = "inline-flex items-center gap-2 h-11 px-4 rounded-xl text-sm font-semibold";

  return (
    <div className="p-5 sm:p-7 flex flex-col gap-6 bg-[var(--surface)]">
      <div className="rounded-2xl border border-dashed border-[var(--gold)] bg-[#fffdf7] dark:bg-transparent p-5">
        <div className="flex flex-wrap items-center gap-2 mb-2">
          <span className="block text-[11px] font-semibold uppercase tracking-[0.18em] text-[var(--gold-text)]">{rotulo}</span>
          {recursos.includes("destaque") && (
            <span className="text-[11px] font-semibold uppercase tracking-[0.14em] px-2.5 py-0.5 rounded-full bg-[linear-gradient(155deg,#1d3766,#0e1b33)] text-[#e9cf8a]">
              ★ Missão de destaque
            </span>
          )}
        </div>
        <Enunciado texto={enunciado} />
      </div>

      {recursos.includes("espelho") && (
        <div className="flex flex-col gap-3">
          <span className="text-sm font-semibold">As suas gravações de «¿Quién eres?»</span>
          {espelho.length ? (
            <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-3">
              {espelho.map((g, i) => (
                <div key={i} className="rounded-2xl border border-[var(--border)] p-4 flex flex-col gap-2">
                  <span className="text-[11px] font-semibold uppercase tracking-[0.14em] text-[var(--gold-text)]">{g.titulo}</span>
                  <span className="text-xs text-[var(--text-secondary)]">{dataHora(g.data)}</span>
                  {g.audioUrl ? <audio src={g.audioUrl} controls preload="none" className="w-full" /> : <span className="text-sm">Sem áudio.</span>}
                </div>
              ))}
            </div>
          ) : (
            <p className="m-0 text-sm text-[var(--text-secondary)]">As gravações anteriores aparecem aqui assim que existirem.</p>
          )}
          <p className="m-0 text-[13px] text-[var(--text-secondary)]">Ouça uma depois da outra, da mais antiga para a mais recente. Depois de enviar, a de hoje entra nesta lista.</p>
        </div>
      )}

      {recursos.includes("reescrever_m5") && (
        <div className="rounded-2xl border border-[var(--border)] p-4 flex flex-col gap-2">
          <span className="text-[11px] font-semibold uppercase tracking-[0.14em] text-[var(--gold-text)]">El texto que vas a reescribir</span>
          {textoAnterior ? (
            <>
              <span className="text-xs text-[var(--text-secondary)]">
                {textoAnterior.titulo} · {dataHora(textoAnterior.data)}
              </span>
              <p className="m-0 text-[15px] whitespace-pre-wrap">{textoAnterior.texto}</p>
            </>
          ) : (
            <p className="m-0 text-sm text-[var(--text-secondary)]">
              No encontramos tu texto del Checkpoint del Módulo 5. Usa cualquier texto antiguo tuyo de la comunidad y pégalo junto con la nueva versión.
            </p>
          )}
        </div>
      )}

      {lista.length > 0 && (
        <div className="flex flex-col gap-3">
          <span className="text-sm font-semibold">{soMarcar ? "Feita" : registro ? `No seu ${diario}` : lista.length === 1 ? "A sua entrega" : "As suas entregas"}</span>
          {simuladas.length > 0 && (
            <span className="text-[13px] text-[var(--gold-text)]">Prévia: é assim que o aluno vê a entrega. Nada foi salvo nem enviado para a equipe.</span>
          )}
          {lista.map((e) => (
            <div key={e.id} className="rounded-2xl border border-[var(--border)] p-4 flex flex-col gap-3">
              <span className="text-xs text-[var(--text-secondary)]">
                {soMarcar ? "Você marcou como feita em" : registro ? "Guardado em" : "Enviada em"} {dataHora(e.created_at)}
              </span>
              {e.audioUrl && <audio src={e.audioUrl} controls preload="none" className="w-full" />}
              {e.texto && <p className="m-0 text-[15px] whitespace-pre-wrap">{e.texto}</p>}
              {e.comentario ? (
                <div className="rounded-xl bg-[var(--success-bg)] px-4 py-3">
                  <span className="block text-[11px] font-semibold uppercase tracking-[0.14em] text-[var(--success-text)] mb-1">
                    Comentário {e.comentario_nome ? `de ${e.comentario_nome}` : "da equipe"}
                    {e.comentario_em ? ` · ${dataHora(e.comentario_em)}` : ""}
                  </span>
                  <p className="m-0 text-[15px] whitespace-pre-wrap">{e.comentario}</p>
                  {e.devolutivaUrl && <audio src={e.devolutivaUrl} controls preload="none" className="w-full mt-2" />}
                  {e.phrasebank && (
                    <p className="m-0 mt-2 text-[14px]">
                      <span className="font-semibold">Para o seu Phrasebank:</span> ★ {e.phrasebank}{" "}
                      <span className="text-[var(--text-secondary)]">(já está nas suas frases, no Acervo)</span>
                    </p>
                  )}
                </div>
              ) : soMarcar || (registro && !logbook) ? null : (
                <span className="text-[13px] text-[var(--text-secondary)]">Aguardando o comentário da equipe (até 2 dias úteis).</span>
              )}
            </div>
          ))}
          {!aberto && !soMarcar && !fechada && (
            <button type="button" onClick={() => setAberto(true)} className="self-start text-sm font-semibold text-[var(--gold-text)]">
              {registro ? "Guardar mais um registro" : "Enviar uma nova versão"}
            </button>
          )}
        </div>
      )}

      {fechada && (
        <p className="m-0 text-sm text-[var(--text-secondary)]">
          O seu plano terminou: este material fica disponível para consulta, mas as missões não recebem novas entregas.
        </p>
      )}

      {aberto && (
        <div className="flex flex-col gap-4">
          {pedeAudio && (
            <div className="flex flex-col gap-3">
              <span className="text-sm font-semibold">{!livre ? "Faça a conversa" : registro ? "Grave (opcional, se preferir escrever)" : "Grave a sua resposta"}</span>
              {livre ? (
                <GravadorAudio key={chaveGravador} onPronto={setAudio} onDescartar={() => setAudio(null)} />
              ) : (
                <ConversaGuiada key={chaveGravador} conversa={conversa!} onPronto={setAudio} onDescartar={() => setAudio(null)} />
              )}
              {temConversa && !audio && (
                <button
                  type="button"
                  onClick={() => {
                    setLivre(!livre);
                    setChaveGravador((k) => k + 1);
                  }}
                  className="self-start text-[13px] text-[var(--text-secondary)] hover:underline"
                >
                  {livre ? "Voltar para a conversa guiada" : "Prefiro gravar livremente, sem o roteiro"}
                </button>
              )}
            </div>
          )}
          {pedeTexto && (
            <label className="flex flex-col gap-2">
              <span className="text-sm font-semibold">
                {soMarcar ? "Quer contar como foi? (opcional)" : registro ? (diario === "Logbook" ? "Ou escreva no Logbook" : "Ou escreva no Diário") : pedeAudio ? "Quer escrever também? (opcional)" : "Escreva a sua resposta"}
              </span>
              {soMarcar && (
                <span className="text-[13px] text-[var(--text-secondary)]">Esta missão não precisa de correção: é só marcar quando fizer.</span>
              )}
              {registro && (
                <span className="text-[13px] text-[var(--text-secondary)]">Fica guardado no seu {diario}, só para você rever depois. Não vai para correção.</span>
              )}
              <textarea
                value={texto}
                onChange={(e) => setTexto(e.target.value)}
                rows={soMarcar ? 3 : 5}
                className="rounded-xl border border-[var(--border-strong)] bg-[var(--surface)] px-3 py-2 text-[15px]"
              />
            </label>
          )}
          {erro && <p className="m-0 text-sm text-[var(--danger-text)]">{erro}</p>}
          <button
            type="button"
            onClick={enviar}
            disabled={enviando}
            className={`${botao} self-start bg-[var(--accent)] text-[var(--accent-contrast)] disabled:opacity-50`}
          >
            {enviando ? "Enviando…" : soMarcar ? "Fiz a missão" : registro ? (diario === "Logbook" ? "Guardar no Logbook" : "Guardar no Diário") : "Enviar missão"}
          </button>
        </div>
      )}
    </div>
  );
}
