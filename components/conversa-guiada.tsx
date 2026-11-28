"use client";

import { useEffect, useRef, useState } from "react";
import type { AudioGravado } from "./gravador-audio";

export type Conversa = {
  situacoes: {
    titulo: string;
    abre?: string;
    falas: { texto: string; audio: string; dica?: string }[];
  }[];
};

type Passo =
  | { tipo: "fala"; sit: number; texto: string; audio: string }
  | { tipo: "voce"; sit: number; dica?: string };

function montarPassos(c: Conversa): Passo[] {
  const p: Passo[] = [];
  c.situacoes.forEach((s, sit) => {
    if (s.abre) p.push({ tipo: "voce", sit, dica: s.abre });
    s.falas.forEach((f) => {
      p.push({ tipo: "fala", sit, texto: f.texto, audio: f.audio });
      p.push({ tipo: "voce", sit, dica: f.dica });
    });
  });
  return p;
}

function mm(s: number) {
  return `${Math.floor(s / 60)}:${String(s % 60).padStart(2, "0")}`;
}

const LIMITE_SEG = 8 * 60;

// Conversa guiada: o personagem fala, o aluno responde em voz alta, e a plataforma
// grava os dois na mesma faixa, como uma conversa de verdade.
export default function ConversaGuiada({
  conversa,
  onPronto,
  onDescartar,
}: {
  conversa: Conversa;
  onPronto: (a: AudioGravado) => void;
  onDescartar: () => void;
}) {
  const passos = useRef(montarPassos(conversa)).current;
  const [estado, setEstado] = useState<"inicio" | "preparando" | "conversando" | "pronto">("inicio");
  const [i, setI] = useState(0);
  const [falando, setFalando] = useState(false);
  const [pausado, setPausado] = useState(false);
  const [mostrarTexto, setMostrarTexto] = useState(false);
  const [segundos, setSegundos] = useState(0);
  const [audio, setAudio] = useState<AudioGravado | null>(null);
  const [erro, setErro] = useState<string | null>(null);

  const ctx = useRef<AudioContext | null>(null);
  const destino = useRef<MediaStreamAudioDestinationNode | null>(null);
  const mic = useRef<MediaStream | null>(null);
  const rec = useRef<MediaRecorder | null>(null);
  const buffers = useRef<Map<string, AudioBuffer>>(new Map());
  const fonte = useRef<AudioBufferSourceNode | null>(null);
  const timer = useRef<ReturnType<typeof setInterval> | null>(null);
  const contagem = useRef(0);

  function limpar() {
    if (timer.current) clearInterval(timer.current);
    timer.current = null;
    try {
      fonte.current?.stop();
    } catch {}
    mic.current?.getTracks().forEach((t) => t.stop());
    ctx.current?.close().catch(() => {});
    ctx.current = null;
  }

  useEffect(() => limpar, []);

  function tocarFala(src: string) {
    const c = ctx.current;
    const buf = buffers.current.get(src);
    if (!c || !buf || !destino.current) return;
    try {
      fonte.current?.stop();
    } catch {}
    const s = c.createBufferSource();
    s.buffer = buf;
    s.connect(c.destination); // o aluno ouve
    s.connect(destino.current); // e a fala entra na gravação
    s.onended = () => {
      if (fonte.current !== s) return;
      setFalando(false);
      // Terminou a fala do personagem: a vez passa para o aluno.
      setI((n) => (passos[n]?.tipo === "fala" ? n + 1 : n));
    };
    fonte.current = s;
    setFalando(true);
    s.start();
  }

  function irPara(n: number) {
    setI(n);
    const p = passos[n];
    if (p?.tipo === "fala") tocarFala(p.audio);
    else setFalando(false);
  }

  async function comecar() {
    setErro(null);
    if (typeof window === "undefined" || !navigator.mediaDevices?.getUserMedia || typeof MediaRecorder === "undefined") {
      setErro("Este navegador não grava áudio. Abra no Chrome, no Safari ou no Edge atualizados.");
      return;
    }
    setEstado("preparando");
    try {
      const stream = await navigator.mediaDevices.getUserMedia({
        audio: { echoCancellation: true, noiseSuppression: true, autoGainControl: true },
      });
      mic.current = stream;
      const Ctx = window.AudioContext || (window as unknown as { webkitAudioContext: typeof AudioContext }).webkitAudioContext;
      const c = new Ctx();
      ctx.current = c;
      await c.resume();
      const d = c.createMediaStreamDestination();
      destino.current = d;
      c.createMediaStreamSource(stream).connect(d);

      // Carrega todas as falas antes de começar, para não ter espera no meio da conversa.
      const fontes = [...new Set(passos.flatMap((p) => (p.tipo === "fala" ? [p.audio] : [])))];
      await Promise.all(
        fontes.map(async (src) => {
          if (buffers.current.has(src)) return;
          const r = await fetch(src);
          buffers.current.set(src, await c.decodeAudioData(await r.arrayBuffer()));
        }),
      );

      const tipo = ["audio/webm;codecs=opus", "audio/webm", "audio/mp4", "audio/aac"].find((t) => MediaRecorder.isTypeSupported(t)) ?? "";
      const r = new MediaRecorder(d.stream, tipo ? { mimeType: tipo } : undefined);
      const partes: Blob[] = [];
      r.ondataavailable = (e) => e.data.size && partes.push(e.data);
      r.onstop = () => {
        const mime = r.mimeType || tipo || "audio/webm";
        const blob = new Blob(partes, { type: mime });
        const a = { blob, url: URL.createObjectURL(blob), ext: mime.includes("mp4") || mime.includes("aac") ? "m4a" : "webm" };
        setAudio(a);
        setEstado("pronto");
        onPronto(a);
        limpar();
      };
      rec.current = r;
      r.start(1000);
      contagem.current = 0;
      setSegundos(0);
      timer.current = setInterval(() => {
        if (rec.current?.state !== "recording") return;
        contagem.current += 1;
        setSegundos(contagem.current);
        if (contagem.current >= LIMITE_SEG) terminar();
      }, 1000);
      setPausado(false);
      setEstado("conversando");
      irPara(0);
    } catch (e) {
      limpar();
      setEstado("inicio");
      const nome = (e as { name?: string })?.name;
      setErro(
        nome === "NotAllowedError" || nome === "SecurityError"
          ? "O navegador bloqueou o microfone. Clique no cadeado ao lado do endereço do site, permita o microfone e tente de novo."
          : nome === "NotFoundError"
            ? "Não encontramos um microfone neste aparelho."
            : "Não foi possível começar a conversa. Verifique o microfone e a internet e tente de novo.",
      );
    }
  }

  function pausar() {
    if (!rec.current || !ctx.current) return;
    if (pausado) {
      rec.current.resume();
      ctx.current.resume();
      setPausado(false);
    } else {
      rec.current.pause();
      ctx.current.suspend();
      setPausado(true);
    }
  }

  function terminar() {
    try {
      fonte.current?.stop();
    } catch {}
    if (rec.current && rec.current.state !== "inactive") {
      if (rec.current.state === "paused") rec.current.resume();
      rec.current.stop();
    }
  }

  function gravarDeNovo() {
    setAudio(null);
    setI(0);
    setEstado("inicio");
    onDescartar();
  }

  const botao = "inline-flex items-center justify-center gap-2 h-11 px-4 rounded-xl text-sm font-semibold";

  if (estado === "pronto" && audio) {
    return (
      <div className="flex flex-col gap-3">
        <span className="text-[13px] text-[var(--text-secondary)]">
          A conversa foi gravada inteira (falas do personagem e as suas respostas). Ouça antes de enviar.
        </span>
        <audio src={audio.url} controls className="w-full" />
        <button type="button" onClick={gravarDeNovo} className="self-start text-sm text-[var(--text-secondary)] hover:underline">
          Fazer a conversa de novo
        </button>
      </div>
    );
  }

  if (estado !== "conversando") {
    return (
      <div className="rounded-2xl border border-[var(--border)] bg-[var(--surface-2)] p-5 flex flex-col gap-3">
        <span className="text-[11px] font-semibold uppercase tracking-[0.18em] text-[var(--gold-text)]">Conversa guiada</span>
        <p className="m-0 text-[15px] leading-relaxed">
          O personagem fala, você responde em voz alta e, quando terminar, toca em <b>Próxima fala</b>. A plataforma grava a conversa
          inteira, como uma ligação, e é isso que vai para a equipe.
        </p>
        <ul className="m-0 pl-5 text-[13.5px] text-[var(--text-secondary)] flex flex-col gap-1">
          <li>Use fone de ouvido, se puder: a gravação fica mais limpa.</li>
          <li>Pode pausar a qualquer momento e ouvir a fala de novo.</li>
          <li>
            {conversa.situacoes.length > 1 ? `${conversa.situacoes.length} situações` : "Uma conversa"} ·{" "}
            {passos.filter((p) => p.tipo === "fala").length} falas · até {LIMITE_SEG / 60} minutos.
          </li>
        </ul>
        <label className="flex items-center gap-2 text-[13.5px]">
          <input type="checkbox" checked={mostrarTexto} onChange={(e) => setMostrarTexto(e.target.checked)} />
          Mostrar o texto das falas (versão guiada)
        </label>
        <button
          type="button"
          onClick={comecar}
          disabled={estado === "preparando"}
          className={`${botao} self-start bg-[var(--accent)] text-[var(--accent-contrast)] disabled:opacity-60`}
        >
          {estado === "preparando" ? "Preparando a conversa…" : "▶ Começar a conversa"}
        </button>
        {erro && <p className="m-0 text-sm text-[var(--danger-text)]">{erro}</p>}
      </div>
    );
  }

  const p = passos[i];
  const sit = conversa.situacoes[p.sit];
  const ultimo = i === passos.length - 1;
  const anteriorFala = p.tipo === "voce" ? (passos[i - 1]?.tipo === "fala" ? (passos[i - 1] as Extract<Passo, { tipo: "fala" }>) : null) : null;
  const proximoMudaSituacao = !ultimo && passos[i + 1].sit !== p.sit;

  return (
    <div className="rounded-2xl bg-[linear-gradient(155deg,#1d3766,#0e1b33)] text-[#eef2f8] p-5 sm:p-6 flex flex-col gap-5" aria-live="polite">
      <div className="flex items-center justify-between gap-3 text-[12px]">
        <span className="font-semibold uppercase tracking-[0.16em] text-[#e9cf8a]">{sit.titulo}</span>
        <span className={`inline-flex items-center gap-2 font-semibold ${pausado ? "text-white/60" : "text-[#ff8a80]"}`}>
          <span className={`w-2 h-2 rounded-full ${pausado ? "bg-white/50" : "bg-[#ff5a4f] animate-pulse"}`} />
          {pausado ? "Pausado" : "Gravando"} · {mm(segundos)}
        </span>
      </div>

      {p.tipo === "fala" ? (
        <div className="flex flex-col gap-2 min-h-[96px]">
          <span className="text-sm text-white/70 inline-flex items-center gap-2">
            <span className="inline-flex gap-[3px] items-end h-4" aria-hidden>
              {[0, 1, 2, 3].map((k) => (
                <span key={k} className="w-[3px] rounded-full bg-[#e9cf8a] animate-pulse" style={{ height: `${6 + ((k * 5) % 10)}px`, animationDelay: `${k * 120}ms` }} />
              ))}
            </span>
            O personagem está falando… ouça e prepare a resposta.
          </span>
          {mostrarTexto && <p className="m-0 text-[20px] leading-snug font-semibold">{p.texto}</p>}
        </div>
      ) : (
        <div className="flex flex-col gap-2 min-h-[96px]">
          <span className="text-[22px] font-semibold">Sua vez.</span>
          <span className="text-[15px] text-white/85">{p.dica ?? "Responda em voz alta, com calma."}</span>
          {anteriorFala && mostrarTexto && <span className="text-[13px] text-white/55">Ele disse: «{anteriorFala.texto}»</span>}
        </div>
      )}

      <div className="flex flex-wrap gap-2">
        {p.tipo === "voce" && (
          <button
            type="button"
            onClick={() => (ultimo ? terminar() : irPara(i + 1))}
            disabled={pausado}
            className={`${botao} bg-[#e9cf8a] text-[#0e1b33] disabled:opacity-50`}
          >
            {ultimo ? "Terminar a conversa" : proximoMudaSituacao ? "Próxima situação ›" : "Próxima fala ›"}
          </button>
        )}
        {anteriorFala && (
          <button
            type="button"
            onClick={() => tocarFala(anteriorFala.audio)}
            disabled={pausado || falando}
            className={`${botao} border border-white/30 disabled:opacity-40`}
          >
            ↺ Ouvir de novo
          </button>
        )}
        <button type="button" onClick={pausar} className={`${botao} border border-white/30`}>
          {pausado ? "▶ Continuar" : "❚❚ Pausar"}
        </button>
      </div>

      <div className="flex items-center gap-1" aria-hidden>
        {passos.map((_, n) => (
          <span key={n} className={`h-1 flex-1 rounded-full ${n < i ? "bg-[#e9cf8a]" : n === i ? "bg-white" : "bg-white/20"}`} />
        ))}
      </div>
    </div>
  );
}
