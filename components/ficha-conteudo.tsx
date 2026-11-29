"use client";

import { HtmlFrame, paginaEstatica } from "@/components/material-card";

// Abre a ficha sozinha numa janela e chama a impressão: lá a pessoa escolhe "Salvar como PDF".
function baixarPdf(html: string, titulo: string) {
  const w = window.open("", "_blank");
  if (!w) return;
  w.document.open();
  w.document.write(html);
  w.document.close();
  w.document.title = titulo;
  // Espera as fontes e o ajuste das páginas antes de imprimir.
  setTimeout(() => {
    try {
      w.focus();
      w.print();
    } catch {}
  }, 1200);
}

// A ficha pode ser uma página (HTML guardado) ou um link (PDF, Google Docs, Canva…).
export default function FichaConteudo({ titulo, conteudoHtml, url }: { titulo: string; conteudoHtml: string | null; url: string | null }) {
  if (conteudoHtml || paginaEstatica(url)) {
    return (
      <div className="flex flex-col gap-3">
        {/* As páginas da plataforma (Chave, Portal, Club) têm o botão dentro delas. */}
        {conteudoHtml && (
          <button
            type="button"
            onClick={() => baixarPdf(conteudoHtml, titulo)}
            className="self-start h-10 px-4 rounded-full border border-[var(--gold)] text-sm font-semibold text-[var(--gold-text)]"
          >
            Baixar PDF ↓
          </button>
        )}
        <div className="rounded-[18px] overflow-hidden border border-[var(--border)] bg-white">
          <HtmlFrame conteudoHtml={conteudoHtml} src={url} titulo={titulo} />
        </div>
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
