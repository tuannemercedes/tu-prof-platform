"use client";

import Link from "next/link";
import { useState } from "react";
import { usePathname, useSearchParams } from "next/navigation";
import SignOutButton from "./sign-out-button";
import ThemeToggle from "./theme-toggle";
import Avatar from "./avatar";
import Logo from "./logo";
import BotaoBarra from "./botao-barra";
import NotificationBell from "./notification-bell";
import ChaveIdioma from "./chave-idioma";
import type { Novidade } from "@/lib/notificacoes";

type Props = {
  nome: string;
  idioma: { atual: "espanhol" | "ingles"; opcoes: ("espanhol" | "ingles")[] };
  novidades?: Novidade[];
  pendencias?: Novidade[];
  appUrl?: string | null;
  appLabel?: string | null;
  contatoUrl?: string | null;
  contatoLabel?: string | null;
  base?: string;
  previa?: boolean;
  temClube?: boolean;
  foto?: string | null;
  nomeCompleto?: string;
  // Mentorado: o Plano aparece como «Minha mentoria».
  mentoria?: boolean;
};

const ICONES: Record<string, React.ReactNode> = {
  inicio: <path d="M3 11l9-7 9 7v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z" />,
  trilha: (
    <>
      <circle cx="6" cy="18" r="2" />
      <circle cx="18" cy="6" r="2" />
      <path d="M8 18h6a4 4 0 0 0 0-8h-4a4 4 0 0 1 0-8h6" />
    </>
  ),
  plano: (
    <>
      <rect x="3" y="5" width="18" height="16" rx="2" />
      <path d="M3 10h18M8 3v4M16 3v4" />
    </>
  ),
  biblioteca: (
    <>
      <path d="M4 19V5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z" />
      <path d="M4 19a2 2 0 0 0 2 2h13" />
    </>
  ),
  clube: (
    <>
      <path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z" />
      <path d="M9 11h.01M12.5 11h.01M16 11h.01" />
    </>
  ),
  recados: (
    <>
      <rect x="3" y="5" width="18" height="14" rx="2" />
      <path d="M3 7l9 6 9-6" />
    </>
  ),
  evolucao: <path d="M4 20V10M10 20V4M16 20v-7M22 20H2" />,
  cartas: (
    <>
      <rect x="7.5" y="3" width="12" height="16" rx="2" transform="rotate(10 13.5 11)" />
      <rect x="4" y="5" width="12" height="16" rx="2" />
    </>
  ),
};

// Caminhos relativos à base ("/aluno" para o aluno, "/previa/<id>" na prévia da equipe).
// soNaLateral: no celular fica no menu «Mais» (a barra de baixo tem 6 lugares).
const ITENS: { chave: string; caminho: string; label: string; ativo: (p: string) => boolean; soComClube?: boolean; soNaLateral?: boolean }[] = [
  { chave: "inicio", caminho: "", label: "Início", ativo: (p: string) => p === "" },
  {
    chave: "trilha",
    caminho: "/trilha",
    label: "Trilha",
    ativo: (p: string) => p.startsWith("/trilha") || p.startsWith("/materias"),
  },
  {
    chave: "plano",
    caminho: "/plano",
    label: "Plano",
    ativo: (p: string) => ["/plano", "/planner", "/cronograma", "/calendario", "/aula", "/fichas"].some((r) => p.startsWith(r)),
  },
  // Só aparece para quem tem o Club (barra lateral e menu "Mais" do celular).
  { chave: "clube", caminho: "/clube", label: "Club Tu Prof", ativo: (p: string) => p.startsWith("/clube"), soComClube: true },
  {
    chave: "biblioteca",
    caminho: "/acervo",
    label: "Acervo",
    ativo: (p: string) => ["/acervo", "/biblioteca", "/busca", "/glossario"].some((r) => p.startsWith(r)),
  },
  { chave: "cartas", caminho: "/cartas", label: "Cartas", ativo: (p: string) => p.startsWith("/cartas") },
  {
    chave: "evolucao",
    caminho: "/evolucao",
    label: "Evolução",
    ativo: (p: string) => p.startsWith("/evolucao") || p.startsWith("/perfil") || p.startsWith("/relatorios"),
  },
  { chave: "recados", caminho: "/recados", label: "Recados", ativo: (p: string) => p.startsWith("/recados"), soNaLateral: true },
];

function Icone({ nome, ativo }: { nome: string; ativo: boolean }) {
  return (
    <svg
      width="22"
      height="22"
      viewBox="0 0 24 24"
      fill="none"
      stroke={ativo ? "var(--gold)" : "currentColor"}
      strokeWidth={ativo ? 1.9 : 1.6}
      strokeLinecap="round"
      strokeLinejoin="round"
      aria-hidden="true"
    >
      {ICONES[nome]}
    </svg>
  );
}

function LinksExtras({ appUrl, appLabel, contatoUrl, contatoLabel }: Omit<Props, "nome" | "novidades" | "pendencias" | "idioma" | "base" | "previa" | "temClube" | "foto" | "nomeCompleto" | "mentoria">) {
  return (
    <>
      {appUrl && (
        <a
          href={appUrl}
          target="_blank"
          rel="noopener noreferrer"
          className="botao-ouro botao-extra block text-center rounded-xl text-sm font-semibold px-3 py-2.5"
        >
          {appLabel || "UZUS · seu simulador"} ↗
        </a>
      )}
      {contatoUrl && (
        <a
          href={contatoUrl}
          target="_blank"
          rel="noopener noreferrer"
          className="botao-extra block text-center rounded-xl border border-current text-sm font-semibold px-3 py-2.5 opacity-90 hover:opacity-100"
        >
          {contatoLabel || "Fale com a coordenação"} ↗
        </a>
      )}
    </>
  );
}

export default function AlunoNav({ nome, novidades = [], pendencias = [], idioma: idiomaBase, base = "/aluno", previa = false, temClube = false, foto = null, nomeCompleto, mentoria = false, ...extras }: Props) {
  const pathname = usePathname();
  const pedido = useSearchParams().get("idioma");
  // Na prévia o idioma escolhido vem do endereço.
  const idioma =
    previa && pedido && (idiomaBase.opcoes as string[]).includes(pedido)
      ? { ...idiomaBase, atual: pedido as "espanhol" | "ingles" }
      : idiomaBase;
  const relativo = pathname.startsWith(base) ? pathname.slice(base.length) : pathname;
  const q = previa ? `?idioma=${idioma.atual}` : "";
  const href = (caminho: string) => `${base}${caminho}${q}`;
  const [maisAberto, setMaisAberto] = useState(false);
  const rotulo = (item: { chave: string; label: string }) => (item.chave === "plano" && mentoria ? "Minha mentoria" : item.label);

  return (
    <>
      {/* ===== Computador: barra lateral azul-marinho ===== */}
      <aside className="barra-lateral barra-aluno hidden sm:flex sm:w-64 shrink-0 flex-col gap-8 bg-[var(--navy)] text-[var(--on-navy)] px-5 py-7 sm:h-screen sm:sticky sm:top-0 overflow-y-auto overflow-x-hidden">
        <div className="space-y-1 px-2 barra-topo-wrap">
          <div className="barra-topo flex items-center justify-between gap-2">
            <span className="barra-texto">
              <Logo className="h-7" />
            </span>
            {/* eslint-disable-next-line @next/next/no-img-element */}
            <img src="/monograma-tp.png" alt="Tu Prof" className="barra-mono w-9 h-9" />
            <BotaoBarra />
          </div>
          <Link href={previa ? "#" : "/aluno/perfil"} className="barra-texto flex items-center gap-2.5 pt-2 text-[var(--on-navy-muted)] hover:text-white">
            <Avatar nome={nomeCompleto || nome} foto={foto} tamanho={34} className="ring-1 ring-[var(--gold)]/60" />
            <span className="text-xs truncate">Olá, {nome}</span>
          </Link>
          {idioma.opcoes.length > 1 && (
            <div className="barra-texto pt-3">
              <ChaveIdioma atual={idioma.atual} opcoes={idioma.opcoes} previa={previa} />
            </div>
          )}
        </div>

        <nav aria-label="Menu principal" className="flex flex-col gap-1">
          {ITENS.filter((item) => !item.soComClube || temClube).map((item) => {
            const ativo = item.ativo(relativo);
            return (
              <Link
                key={item.chave}
                href={href(item.caminho)}
                aria-current={ativo ? "page" : undefined}
                title={rotulo(item)}
                className={`barra-item flex items-center gap-3 h-11 px-3 rounded-xl text-[15px] transition-colors ${
                  ativo
                    ? "bg-[var(--navy-2)] text-white font-semibold"
                    : "text-[var(--on-navy-muted)] hover:bg-[var(--navy-2)] hover:text-white"
                }`}
              >
                <Icone nome={item.chave} ativo={ativo} />
                <span className="barra-texto">{rotulo(item)}</span>
              </Link>
            );
          })}
        </nav>

        <div className="mt-auto space-y-3">
          <div className="barra-texto space-y-3">
            <LinksExtras {...extras} />
          </div>
          <div className="barra-topo flex items-center justify-between gap-2 px-2 pt-3 border-t border-[var(--navy-2)] text-[var(--on-navy-muted)]">
            <span className="barra-texto flex items-center gap-3 text-sm [&_button]:!text-[var(--on-navy-muted)] [&_button]:text-sm">
              <Link href={previa ? "#" : "/aluno/perfil"} className="hover:text-white">
                Meu perfil
              </Link>
              {!previa && (
                <>
                  <span aria-hidden="true" className="opacity-40">·</span>
                  <SignOutButton />
                </>
              )}
            </span>
            <div className="barra-topo flex items-center gap-3">
              {!previa && <NotificationBell novidades={novidades} pendencias={pendencias} />}
              <ThemeToggle />
            </div>
          </div>
        </div>
      </aside>

      {/* ===== Celular: barra do topo ===== */}
      <header className="sm:hidden sticky top-0 z-30 flex items-center justify-between px-4 h-14 bg-[var(--navy)] text-[var(--on-navy)]">
        <Logo className="h-6" />
        <div className="flex items-center gap-2">
          {!previa && <NotificationBell novidades={novidades} pendencias={pendencias} />}
          <button
            type="button"
            onClick={() => setMaisAberto(true)}
            aria-label="Mais opções"
            className="w-11 h-11 flex items-center justify-center rounded-full"
          >
            <svg width="22" height="22" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">
              <circle cx="5" cy="12" r="1.8" />
              <circle cx="12" cy="12" r="1.8" />
              <circle cx="19" cy="12" r="1.8" />
            </svg>
          </button>
        </div>
      </header>
      {idioma.opcoes.length > 1 && (
        <div className="sm:hidden sticky top-14 z-20 flex justify-center pb-2.5 bg-[var(--navy)]">
          <ChaveIdioma atual={idioma.atual} opcoes={idioma.opcoes} previa={previa} />
        </div>
      )}

      {maisAberto && (
        <div className="sm:hidden fixed inset-0 z-50" role="dialog" aria-modal="true" aria-label="Mais opções">
          <button
            type="button"
            aria-label="Fechar"
            className="absolute inset-0 bg-black/40"
            onClick={() => setMaisAberto(false)}
          />
          <div
            className="absolute bottom-0 inset-x-0 rounded-t-3xl bg-[var(--navy)] text-[var(--on-navy)] p-6 pb-10 space-y-4"
            onClick={(e) => {
              if ((e.target as HTMLElement).closest("a")) setMaisAberto(false);
            }}
          >
            <div className="flex items-center justify-between">
              <span className="flex items-center gap-2.5 text-sm text-[var(--on-navy-muted)]">
                <Avatar nome={nomeCompleto || nome} foto={foto} tamanho={36} />
                Olá, {nome}
              </span>
              <ThemeToggle />
            </div>
            {temClube && (
              <Link href={href("/clube")} className="block text-center rounded-xl border border-current text-sm font-semibold px-3 py-2.5">
                Club Tu Prof
              </Link>
            )}
            <Link href={href("/recados")} className="block text-center rounded-xl border border-current text-sm font-semibold px-3 py-2.5">
              Recados
            </Link>
            <LinksExtras {...extras} />
            <Link href={previa ? "#" : "/aluno/perfil"} className="block text-sm py-2">
              Meu perfil
            </Link>
            <div className="[&_button]:!text-[var(--on-navy-muted)]">
              {!previa && <SignOutButton />}
            </div>
          </div>
        </div>
      )}

      {/* ===== Celular: abas de baixo ===== */}
      <nav
        aria-label="Menu principal"
        className="sm:hidden fixed bottom-0 inset-x-0 z-30 grid grid-cols-6 bg-[var(--surface)] border-t border-[var(--border)] pb-[env(safe-area-inset-bottom)]"
      >
        {ITENS.filter((item) => !item.soComClube && !item.soNaLateral).map((item) => {
          const ativo = item.ativo(relativo);
          return (
            <Link
              key={item.chave}
              href={href(item.caminho)}
              aria-current={ativo ? "page" : undefined}
              className={`flex flex-col items-center justify-center gap-1 h-16 text-[10.5px] ${
                ativo ? "text-[var(--text-primary)] font-semibold" : "text-[var(--text-secondary)]"
              }`}
            >
              <Icone nome={item.chave} ativo={ativo} />
              {item.chave === "plano" && mentoria ? "Mentoria" : item.label}
            </Link>
          );
        })}
      </nav>
    </>
  );
}
