"use client";

// Botões "Abrir" e "Baixar PDF" de um material do Club.
// Páginas HTML são abertas numa janela própria (o armazenamento não as exibe
// como página); PDFs e outros arquivos abrem ou baixam direto.
const ehHtml = (url: string) => /\.html?(\?|#|$)/i.test(url);
const ehPdf = (url: string) => /\.pdf(\?|#|$)/i.test(url);
const ehDaPlataforma = (url: string) => url.startsWith("/");

// No armazenamento do Supabase, "?download=" força o download em vez de abrir.
const paraBaixar = (url: string) =>
  url.includes("/storage/v1/object/public/") ? `${url}${url.includes("?") ? "&" : "?"}download=` : url;

async function abrirJanela(url: string, titulo: string, imprimir: boolean) {
  const w = window.open("", "_blank");
  if (!w) return;
  if (ehDaPlataforma(url)) {
    w.location.href = url;
    if (imprimir) w.addEventListener("load", () => setTimeout(() => w.print(), 900));
    return;
  }
  try {
    const html = await (await fetch(url)).text();
    w.document.open();
    w.document.write(html);
    w.document.close();
    w.document.title = titulo;
    if (imprimir)
      setTimeout(() => {
        try {
          w.focus();
          w.print();
        } catch {}
      }, 1200);
  } catch {
    w.location.href = url;
  }
}

export default function MaterialClubeBotoes({ url, titulo, compacto = false }: { url: string; titulo: string; compacto?: boolean }) {
  const botao = `inline-flex items-center gap-1.5 rounded-full border text-xs font-semibold ${compacto ? "h-8 px-3" : "h-9 px-3.5"}`;
  const html = ehHtml(url) || ehDaPlataforma(url);
  return (
    <div className="flex flex-wrap gap-1.5">
      {html ? (
        <button type="button" onClick={() => abrirJanela(url, titulo, false)} className={`${botao} border-[var(--border-strong)]`}>
          Abrir ↗
        </button>
      ) : (
        <a href={url} target="_blank" rel="noopener noreferrer" className={`${botao} border-[var(--border-strong)]`}>
          Abrir ↗
        </a>
      )}
      {html ? (
        <button type="button" onClick={() => abrirJanela(url, titulo, true)} className={`${botao} border-[var(--gold)] text-[var(--gold-text)]`}>
          Baixar PDF ↓
        </button>
      ) : (
        <a href={paraBaixar(url)} download target="_blank" rel="noopener noreferrer" className={`${botao} border-[var(--gold)] text-[var(--gold-text)]`}>
          {ehPdf(url) ? "Baixar PDF ↓" : "Baixar ↓"}
        </a>
      )}
    </div>
  );
}
