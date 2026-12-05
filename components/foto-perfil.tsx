"use client";

import { useEffect, useRef, useState } from "react";
import { createClient } from "@/lib/supabase/client";
import { salvarFoto } from "@/app/(aluno)/aluno/perfil/actions";
import Avatar from "@/components/avatar";

const V = 280; // lado da área de recorte na tela
const SAIDA = 512; // lado da foto salva

type Ajuste = { url: string; bmp: ImageBitmap; zoom: number; x: number; y: number };

// Escala para a foto cobrir o quadro, multiplicada pelo zoom.
const escala = (a: Ajuste) => (V / Math.min(a.bmp.width, a.bmp.height)) * a.zoom;

// Mantém a foto cobrindo todo o círculo (sem sobrar fundo vazio).
function prender(a: Ajuste): Ajuste {
  const s = escala(a);
  const w = a.bmp.width * s;
  const h = a.bmp.height * s;
  return { ...a, x: Math.min(0, Math.max(V - w, a.x)), y: Math.min(0, Math.max(V - h, a.y)) };
}

function recortar(a: Ajuste): Promise<Blob> {
  const s = escala(a);
  const c = document.createElement("canvas");
  c.width = c.height = SAIDA;
  const ctx = c.getContext("2d")!;
  ctx.imageSmoothingQuality = "high";
  ctx.drawImage(a.bmp, -a.x / s, -a.y / s, V / s, V / s, 0, 0, SAIDA, SAIDA);
  return new Promise((ok, erro) => c.toBlob((b) => (b ? ok(b) : erro(new Error("imagem"))), "image/jpeg", 0.88));
}

export default function FotoPerfil({ userId, nome, fotoAtual }: { userId: string; nome: string; fotoAtual: string | null }) {
  const [foto, setFoto] = useState(fotoAtual);
  const [estado, setEstado] = useState<"" | "enviando" | "erro">("");
  const [ajuste, setAjuste] = useState<Ajuste | null>(null);
  const entrada = useRef<HTMLInputElement>(null);
  const arrasto = useRef<{ px: number; py: number; x: number; y: number } | null>(null);

  useEffect(() => {
    if (!ajuste) return;
    const fechar = (e: KeyboardEvent) => e.key === "Escape" && cancelar();
    window.addEventListener("keydown", fechar);
    return () => window.removeEventListener("keydown", fechar);
  });

  async function escolher(arquivo: File | undefined) {
    if (entrada.current) entrada.current.value = "";
    if (!arquivo) return;
    try {
      const bmp = await createImageBitmap(arquivo);
      const base: Ajuste = { url: URL.createObjectURL(arquivo), bmp, zoom: 1, x: 0, y: 0 };
      const s = escala(base);
      setAjuste(prender({ ...base, x: (V - bmp.width * s) / 2, y: (V - bmp.height * s) / 2 }));
      setEstado("");
    } catch {
      setEstado("erro");
    }
  }

  function cancelar() {
    if (ajuste) URL.revokeObjectURL(ajuste.url);
    setAjuste(null);
  }

  // Zoom mantendo fixo o centro do círculo.
  function mudarZoom(z: number) {
    if (!ajuste) return;
    const zoom = Math.min(4, Math.max(1, z));
    const s0 = escala(ajuste);
    const cx = (V / 2 - ajuste.x) / s0;
    const cy = (V / 2 - ajuste.y) / s0;
    const novo = { ...ajuste, zoom };
    const s1 = escala(novo);
    setAjuste(prender({ ...novo, x: V / 2 - cx * s1, y: V / 2 - cy * s1 }));
  }

  async function confirmar() {
    if (!ajuste) return;
    setEstado("enviando");
    try {
      const blob = await recortar(ajuste);
      const supabase = createClient();
      const caminho = `${userId}/${Date.now()}.jpg`;
      const { error } = await supabase.storage.from("fotos").upload(caminho, blob, { contentType: "image/jpeg", upsert: true });
      if (error) throw error;
      const url = supabase.storage.from("fotos").getPublicUrl(caminho).data.publicUrl;
      const r = await salvarFoto(url);
      if (r?.error) throw new Error(r.error);
      setFoto(url);
      setEstado("");
      cancelar();
    } catch {
      setEstado("erro");
    }
  }

  async function remover() {
    setEstado("enviando");
    await salvarFoto(null);
    setFoto(null);
    setEstado("");
  }

  const s = ajuste ? escala(ajuste) : 1;

  return (
    <div className="flex items-center gap-4">
      <Avatar nome={nome} foto={foto} tamanho={84} />
      <div className="flex flex-col gap-2">
        <div className="flex flex-wrap gap-2">
          <button
            type="button"
            onClick={() => entrada.current?.click()}
            disabled={estado === "enviando"}
            className="h-10 px-4 rounded-xl bg-[var(--accent)] text-[var(--accent-contrast)] text-sm font-semibold disabled:opacity-60"
          >
            {estado === "enviando" && !ajuste ? "Enviando..." : foto ? "Trocar foto" : "Adicionar foto"}
          </button>
          {foto && (
            <button type="button" onClick={remover} className="h-10 px-4 rounded-xl border border-[var(--border-strong)] text-sm font-semibold">
              Remover
            </button>
          )}
        </div>
        <span className="text-xs text-[var(--text-secondary)]">
          {estado === "erro" && !ajuste
            ? "Não deu para abrir essa foto. Tente outra (JPG ou PNG)."
            : "Depois de escolher, você ajusta o enquadramento. A foto aparece no seu menu e para a sua professora."}
        </span>
        <input ref={entrada} type="file" accept="image/*" className="hidden" onChange={(e) => escolher(e.target.files?.[0])} />
      </div>

      {ajuste && (
        <div className="fixed inset-0 z-50 bg-black/60 flex items-center justify-center p-4" role="dialog" aria-modal="true" aria-label="Ajustar foto">
          <div className="bg-[var(--surface)] text-[var(--text-primary)] rounded-[22px] p-6 w-full max-w-[360px] flex flex-col gap-4 shadow-2xl">
            <div>
              <h2 className="m-0 font-serif font-semibold text-2xl">Ajustar foto</h2>
              <p className="m-0 mt-1 text-sm text-[var(--text-secondary)]">Arraste para posicionar e use o zoom para enquadrar.</p>
            </div>
            <div
              className="relative mx-auto overflow-hidden rounded-2xl bg-black touch-none select-none cursor-grab active:cursor-grabbing"
              style={{ width: V, height: V }}
              onPointerDown={(e) => {
                (e.target as HTMLElement).setPointerCapture(e.pointerId);
                arrasto.current = { px: e.clientX, py: e.clientY, x: ajuste.x, y: ajuste.y };
              }}
              onPointerMove={(e) => {
                const d = arrasto.current;
                if (!d) return;
                setAjuste(prender({ ...ajuste, x: d.x + e.clientX - d.px, y: d.y + e.clientY - d.py }));
              }}
              onPointerUp={() => (arrasto.current = null)}
              onPointerCancel={() => (arrasto.current = null)}
              onWheel={(e) => mudarZoom(ajuste.zoom - e.deltaY * 0.0015)}
            >
              {/* eslint-disable-next-line @next/next/no-img-element */}
              <img
                src={ajuste.url}
                alt=""
                draggable={false}
                className="absolute max-w-none pointer-events-none"
                style={{ left: ajuste.x, top: ajuste.y, width: ajuste.bmp.width * s, height: ajuste.bmp.height * s }}
              />
              {/* Máscara: escurece fora do círculo, que é como a foto aparece na plataforma */}
              <div className="absolute inset-0 pointer-events-none rounded-full" style={{ boxShadow: "0 0 0 999px rgba(0,0,0,0.55)" }} />
              <div className="absolute inset-0 pointer-events-none rounded-full border-2 border-white/80" />
            </div>
            <label className="flex items-center gap-3 text-sm">
              <span aria-hidden="true">−</span>
              <input
                type="range"
                min={1}
                max={4}
                step={0.01}
                value={ajuste.zoom}
                onChange={(e) => mudarZoom(Number(e.target.value))}
                aria-label="Zoom"
                className="flex-1 accent-[var(--gold)]"
              />
              <span aria-hidden="true">+</span>
            </label>
            {estado === "erro" && <p className="m-0 text-sm font-semibold text-[var(--danger-text)]">Não deu para enviar. Tente de novo.</p>}
            <div className="flex gap-2 justify-end">
              <button type="button" onClick={cancelar} className="h-11 px-4 rounded-xl border border-[var(--border-strong)] text-sm font-semibold">
                Cancelar
              </button>
              <button
                type="button"
                onClick={confirmar}
                disabled={estado === "enviando"}
                className="h-11 px-5 rounded-xl bg-[var(--accent)] text-[var(--accent-contrast)] text-sm font-semibold disabled:opacity-60"
              >
                {estado === "enviando" ? "Salvando..." : "Usar esta foto"}
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
