"use client";

import { HtmlFrame, paginaEstatica } from "@/components/material-card";

// A ficha pode ser uma página (HTML guardado) ou um link (PDF, Google Docs, Canva…).
export default function FichaConteudo({ titulo, conteudoHtml, url }: { titulo: string; conteudoHtml: string | null; url: string | null }) {
  if (conteudoHtml || paginaEstatica(url)) {
    return (
      <div className="rounded-[18px] overflow-hidden border border-[var(--border)] bg-white">
        <HtmlFrame conteudoHtml={conteudoHtml} src={url} titulo={titulo} />
      </div>
    );
  }
  if (url && /\.pdf(\?|#|$)/i.test(url)) {
    return <iframe src={url} title={titulo} className="w-full h-[80vh] rounded-[18px] border border-[var(--border)] bg-white" />;
  }
  return url ? (
    <a
      href={url}
      target="_blank"
      rel="noopener noreferrer"
      className="h-[46px] rounded-xl bg-[var(--accent)] text-[var(--accent-contrast)] font-semibold text-[15px] flex items-center justify-center max-w-sm"
    >
      Abrir a ficha ↗
    </a>
  ) : null;
}
