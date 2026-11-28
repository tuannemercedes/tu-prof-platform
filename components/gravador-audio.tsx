"use client";

import { useEffect, useRef, useState } from "react";

export type AudioGravado = { blob: Blob; url: string; ext: string };

const LIMITE_PADRAO = 180;

function mm(s: number) {
  return `${Math.floor(s / 60)}:${String(s % 60).padStart(2, "0")}`;
}

// Gravador de voz no navegador (computador e celular), com opção de enviar um arquivo.
// Quem usa decide o que fazer com o áudio pronto (onPronto) e quando limpar (chave).
export default function GravadorAudio({
  onPronto,
  onDescartar,
  limiteSeg = LIMITE_PADRAO,
  rotulo = "Gravar áudio",
}: {
  onPronto: (a: AudioGravado) => void;
  onDescartar?: () => void;
  limiteSeg?: number;
  rotulo?: string;
}) {
  const [estado, setEstado] = useState<"parado" | "gravando" | "gravado">("parado");
  const [segundos, setSegundos] = useState(0);
  const [audio, setAudio] = useState<AudioGravado | null>(null);
  const [erro, setErro] = useState<string | null>(null);
  const rec = useRef<MediaRecorder | null>(null);
  const timer = useRef<ReturnType<typeof setInterval> | null>(null);
  const contagem = useRef(0);

  useEffect(
    () => () => {
      if (timer.current) clearInterval(timer.current);
      rec.current?.stream.getTracks().forEach((t) => t.stop());
    },
    [],
  );

  function definir(a: AudioGravado) {
    setAudio(a);
    setEstado("gravado");
    onPronto(a);
  }

  async function gravar() {
    setErro(null);
    if (typeof window === "undefined" || !navigator.mediaDevices?.getUserMedia || typeof MediaRecorder === "undefined") {
      setErro("Este navegador não grava áudio. Use o Chrome, o Edge ou o Safari atualizados, ou envie um arquivo de áudio.");
      return;
    }
    try {
      const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
      const tipo = ["audio/webm;codecs=opus", "audio/webm", "audio/mp4", "audio/aac"].find((t) => MediaRecorder.isTypeSupported(t)) ?? "";
      const r = new MediaRecorder(stream, tipo ? { mimeType: tipo } : undefined);
      const partes: Blob[] = [];
      r.ondataavailable = (e) => {
        if (e.data.size) partes.push(e.data);
      };
      r.onstop = () => {
        stream.getTracks().forEach((t) => t.stop());
        const mime = r.mimeType || tipo || "audio/webm";
        const blob = new Blob(partes, { type: mime });
        definir({ blob, url: URL.createObjectURL(blob), ext: mime.includes("mp4") || mime.includes("aac") ? "m4a" : "webm" });
      };
      rec.current = r;
      r.start(1000);
      contagem.current = 0;
      setSegundos(0);
      setEstado("gravando");
      timer.current = setInterval(() => {
        contagem.current += 1;
        setSegundos(contagem.current);
        if (contagem.current >= limiteSeg) parar();
      }, 1000);
    } catch (e) {
      const nome = (e as { name?: string })?.name;
      setErro(
        nome === "NotAllowedError" || nome === "SecurityError"
          ? "O navegador bloqueou o microfone. Clique no cadeado ao lado do endereço do site, permita o microfone e tente de novo."
          : nome === "NotFoundError"
            ? "Nenhum microfone encontrado neste aparelho. Conecte um microfone ou envie um arquivo de áudio."
            : "Não conseguimos acessar o microfone. Tente de novo ou envie um arquivo de áudio.",
      );
    }
  }

  function parar() {
    if (timer.current) clearInterval(timer.current);
    if (rec.current?.state === "recording") rec.current.stop();
  }

  function descartar() {
    if (audio) URL.revokeObjectURL(audio.url);
    setAudio(null);
    setEstado("parado");
    onDescartar?.();
  }

  function escolherArquivo(f: File | undefined) {
    if (!f) return;
    setErro(null);
    if (f.size > 20 * 1024 * 1024) {
      setErro("O arquivo passa de 20 MB. Grave aqui mesmo ou envie um áudio mais curto.");
      return;
    }
    if (audio) URL.revokeObjectURL(audio.url);
    definir({ blob: f, url: URL.createObjectURL(f), ext: (f.name.split(".").pop() || "m4a").toLowerCase().slice(0, 5) });
  }

  const botao = "inline-flex items-center gap-2 h-11 px-4 rounded-xl text-sm font-semibold";

  return (
    <div className="flex flex-col gap-2.5">
      {estado === "parado" && (
        <div className="flex flex-wrap items-center gap-3">
          <button type="button" onClick={gravar} className={`${botao} botao-ouro`}>
            <span className="w-2.5 h-2.5 rounded-full bg-[#b3261e]" aria-hidden="true" /> {rotulo}
          </button>
          <label className="text-sm text-[var(--text-secondary)] cursor-pointer hover:underline">
            ou envie um arquivo de áudio
            <input type="file" accept="audio/*" className="sr-only" onChange={(e) => escolherArquivo(e.target.files?.[0])} />
          </label>
        </div>
      )}
      {estado === "gravando" && (
        <div className="flex flex-wrap items-center gap-3">
          <span className="inline-flex items-center gap-2 text-sm font-semibold text-[#b3261e]" aria-live="polite">
            <span className="w-2.5 h-2.5 rounded-full bg-[#b3261e] animate-pulse" aria-hidden="true" /> Gravando {mm(segundos)}
          </span>
          <span className="text-xs text-[var(--text-secondary)]">até {mm(limiteSeg)}</span>
          <button type="button" onClick={parar} className={`${botao} bg-[var(--accent)] text-[var(--accent-contrast)]`}>
            Parar
          </button>
        </div>
      )}
      {estado === "gravado" && audio && (
        <div className="flex flex-col gap-2">
          <audio src={audio.url} controls className="w-full" />
          <button type="button" onClick={descartar} className="self-start text-sm text-[var(--text-secondary)] hover:underline">
            Apagar e gravar de novo
          </button>
        </div>
      )}
      {erro && <p className="m-0 text-sm text-[var(--danger-text)]">{erro}</p>}
    </div>
  );
}
