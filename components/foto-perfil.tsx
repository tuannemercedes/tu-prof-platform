"use client";

import { useRef, useState } from "react";
import { createClient } from "@/lib/supabase/client";
import { salvarFoto } from "@/app/(aluno)/aluno/perfil/actions";
import Avatar from "@/components/avatar";

// Recorta a foto no quadrado (centro), reduz para 512 px e envia. Funciona no celular (câmera ou galeria).
async function recortar(arquivo: File): Promise<Blob> {
  const img = await createImageBitmap(arquivo);
  const lado = Math.min(img.width, img.height);
  const c = document.createElement("canvas");
  c.width = c.height = 512;
  c.getContext("2d")!.drawImage(img, (img.width - lado) / 2, (img.height - lado) / 2, lado, lado, 0, 0, 512, 512);
  return new Promise((ok, erro) => c.toBlob((b) => (b ? ok(b) : erro(new Error("imagem"))), "image/jpeg", 0.86));
}

export default function FotoPerfil({ userId, nome, fotoAtual }: { userId: string; nome: string; fotoAtual: string | null }) {
  const [foto, setFoto] = useState(fotoAtual);
  const [estado, setEstado] = useState<"" | "enviando" | "erro">("");
  const entrada = useRef<HTMLInputElement>(null);

  async function escolher(arquivo: File | undefined) {
    if (!arquivo) return;
    setEstado("enviando");
    try {
      const blob = await recortar(arquivo);
      const supabase = createClient();
      const caminho = `${userId}/${Date.now()}.jpg`;
      const { error } = await supabase.storage.from("fotos").upload(caminho, blob, { contentType: "image/jpeg", upsert: true });
      if (error) throw error;
      const url = supabase.storage.from("fotos").getPublicUrl(caminho).data.publicUrl;
      const r = await salvarFoto(url);
      if (r?.error) throw new Error(r.error);
      setFoto(url);
      setEstado("");
    } catch {
      setEstado("erro");
    }
    if (entrada.current) entrada.current.value = "";
  }

  async function remover() {
    setEstado("enviando");
    await salvarFoto(null);
    setFoto(null);
    setEstado("");
  }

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
            {estado === "enviando" ? "Enviando..." : foto ? "Trocar foto" : "Adicionar foto"}
          </button>
          {foto && (
            <button type="button" onClick={remover} className="h-10 px-4 rounded-xl border border-[var(--border-strong)] text-sm font-semibold">
              Remover
            </button>
          )}
        </div>
        <span className="text-xs text-[var(--text-secondary)]">
          {estado === "erro" ? "Não deu para enviar. Tente outra foto (JPG ou PNG)." : "A foto aparece no seu menu e para a sua professora."}
        </span>
        <input ref={entrada} type="file" accept="image/*" className="hidden" onChange={(e) => escolher(e.target.files?.[0])} />
      </div>
    </div>
  );
}
