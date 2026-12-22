"use client";

import SinoEquipe from "./sino-equipe";
import type { AvisoEquipe } from "@/lib/avisos-equipe";
import Link from "next/link";
import { useState } from "react";
import { usePathname, useSearchParams } from "next/navigation";
import Logo from "./logo";
import BotaoBarra from "./botao-barra";
import SignOutButton from "./sign-out-button";
import ThemeToggle from "./theme-toggle";

const ICONES: Record<string, React.ReactNode> = {
  inicio: <path d="M3 11l9-7 9 7v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z" />,
  pessoas: (
    <>
      <circle cx="9" cy="8" r="3.5" />
      <path d="M2.5 20a6.5 6.5 0 0 1 13 0" />
      <circle cx="17.5" cy="9" r="2.5" />
      <path d="M16 14.5a5 5 0 0 1 5.5 5" />
    </>
  ),
  programas: (
    <>
      <circle cx="6" cy="18" r="2" />
      <circle cx="18" cy="6" r="2" />
      <path d="M8 18h6a4 4 0 0 0 0-8h-4a4 4 0 0 1 0-8h6" />
    </>
  ),
  empresas: (
    <>
      <rect x="4" y="3" width="11" height="18" rx="1" />
      <path d="M15 9h4a1 1 0 0 1 1 1v11H15M8 7h3M8 11h3M8 15h3" />
    </>
  ),
  biblioteca: (
    <>
      <path d="M4 19V5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z" />
      <path d="M4 19a2 2 0 0 0 2 2h13" />
    </>
  ),
  missoes: (
    <>
      <rect x="9" y="3" width="6" height="11" rx="3" />
      <path d="M5.5 11a6.5 6.5 0 0 0 13 0M12 17.5V21" />
    </>
  ),
  encontros: (
    <>
      <rect x="3" y="5" width="18" height="16" rx="2" />
      <path d="M3 10h18M8 3v4M16 3v4M9 15l2 2 4-4" />
    </>
  ),
  reposicoes: (
    <>
      <path d="M3 12a9 9 0 1 0 3-6.7L3 8" />
      <path d="M3 3v5h5M12 7v5l3 2" />
    </>
  ),
  recados: (
    <>
      <rect x="3" y="5" width="18" height="14" rx="2" />
      <path d="M3 7l9 6 9-6" />
    </>
  ),
  avaliacoes: (
    <>
      <path d="M12 3.5l2.6 5.3 5.9.9-4.3 4.1 1 5.8-5.2-2.7-5.2 2.7 1-5.8-4.3-4.1 5.9-.9z" />
    </>
  ),
  financeiro: (
    <>
      <rect x="2.5" y="6" width="19" height="13" rx="2" />
      <path d="M2.5 10h19M6.5 15h3" />
    </>
  ),
  config: (
    <>
      <circle cx="12" cy="12" r="3" />
      <path d="M12 2v3M12 19v3M4.2 4.2l2.1 2.1M17.7 17.7l2.1 2.1M2 12h3M19 12h3M4.2 19.8l2.1-2.1M17.7 6.3l2.1-2.1" />
    </>
  ),
};

type Item = { chave: string; href: string; label: string; ativo: (p: string) => boolean };

const ITENS_ADMIN: Item[] = [
  { chave: "inicio", href: "/admin", label: "Início", ativo: (p) => p === "/admin" },
  { chave: "pessoas", href: "/admin/alunos", label: "Pessoas", ativo: (p) => p.startsWith("/admin/alunos") },
  {
    chave: "programas",
    href: "/admin/turmas",
    label: "Programas",
    ativo: (p) => ["/admin/turmas", "/admin/aulas", "/admin/materias"].some((r) => p.startsWith(r)),
  },
  { chave: "missoes", href: "/admin/missoes", label: "Missões", ativo: (p) => p.startsWith("/admin/missoes") },
  { chave: "encontros", href: "/admin/encontros", label: "Encontros", ativo: (p) => p.startsWith("/admin/encontros") },
  { chave: "reposicoes", href: "/admin/reposicoes", label: "Reposições", ativo: (p) => p.startsWith("/admin/reposicoes") },
  { chave: "recados", href: "/admin/recados", label: "Recados", ativo: (p) => p.startsWith("/admin/recados") },
  { chave: "avaliacoes", href: "/admin/avaliacoes", label: "Avaliações", ativo: (p) => p.startsWith("/admin/avaliacoes") },
  { chave: "empresas", href: "/admin/empresas", label: "Empresas", ativo: (p) => p.startsWith("/admin/empresas") },
  {
    chave: "biblioteca",
    href: "/admin/biblioteca",
    label: "Acervo",
    ativo: (p) => ["/admin/biblioteca", "/admin/fia", "/admin/glossario", "/admin/cartas"].some((r) => p.startsWith(r)),
  },
  { chave: "financeiro", href: "/admin/financeiro", label: "Financeiro", ativo: (p) => p.startsWith("/admin/financeiro") },
  {
    chave: "config",
    href: "/admin/configuracoes",
    label: "Configurações",
    ativo: (p) => ["/admin/configuracoes", "/admin/conta", "/admin/clube", "/admin/planner", "/admin/cronograma"].some((r) => p.startsWith(r)),
  },
];

const ITENS_PROFESSOR: Item[] = [
  ITENS_ADMIN[0],
  { ...ITENS_ADMIN[1], label: "Meus alunos" },
  ITENS_ADMIN[3],
  ITENS_ADMIN[4],
  ITENS_ADMIN[5],
  ITENS_ADMIN[6],
  ITENS_ADMIN[7],
  { chave: "config", href: "/admin/conta", label: "Minha conta", ativo: (p) => p.startsWith("/admin/conta") },
];

export default function EquipeSidebar({
  nome,
  papel,
  contagens = {},
  avisos,
  programas = [],
  foto = null,
}: {
  nome: string;
  papel: string;
  contagens?: Record<string, number>;
  avisos?: { pendencias: AvisoEquipe[]; novidades: AvisoEquipe[] };
  programas?: { id: string; nome: string }[];
  foto?: string | null;
}) {
  const pathname = usePathname();
  const programaAtual = useSearchParams().get("p");
  const [programasAbertos, setProgramasAbertos] = useState(false);
  const [menuAberto, setMenuAberto] = useState(false);
  const itens = papel === "admin" ? ITENS_ADMIN : ITENS_PROFESSOR;
  const iniciais = nome
    .split(" ")
    .filter(Boolean)
    .slice(0, 2)
    .map((p) => p[0]?.toUpperCase())
    .join("");

  return (
    <aside className="barra-lateral w-full sm:w-[248px] shrink-0 box-border bg-[var(--navy)] text-[var(--on-navy)] px-[18px] py-4 sm:py-7 flex flex-col gap-4 sm:gap-7 sticky top-0 z-30 sm:h-screen overflow-y-auto overflow-x-hidden">
      <div className="barra-topo ml-2.5 flex items-center justify-between gap-2">
        <span className="barra-texto">
          <Logo className="h-[26px] sm:h-[30px]" />
        </span>
            {/* eslint-disable-next-line @next/next/no-img-element */}
            <img src="/monograma-tp.png" alt="Tu Prof" className="barra-mono w-9 h-9" />
        {avisos && <SinoEquipe pendencias={avisos.pendencias} novidades={avisos.novidades} />}
        <BotaoBarra />
        {/* Celular: o menu abre e fecha por este botão */}
        <button
          type="button"
          onClick={() => setMenuAberto((v) => !v)}
          aria-expanded={menuAberto}
          aria-label="Menu"
          className="sm:hidden w-11 h-11 -mr-2 flex items-center justify-center rounded-lg"
        >
          <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" aria-hidden="true">
            {menuAberto ? <path d="M6 6l12 12M18 6L6 18" /> : <path d="M4 7h16M4 12h16M4 17h16" />}
          </svg>
        </button>
      </div>
      <nav
        aria-label="Menu da equipe"
        className={`${menuAberto ? "flex" : "hidden"} sm:flex flex-col gap-1`}
        onClick={(e) => {
          if ((e.target as HTMLElement).closest("a")) setMenuAberto(false);
        }}
      >
        {itens.map((item) => {
          const ativo = item.ativo(pathname);
          const link = (
            <Link
                key={item.chave}
                href={item.href}
                aria-current={ativo ? "page" : undefined}
                title={item.label}
                className={`barra-item flex items-center gap-3 h-11 px-3 rounded-[10px] text-[15px] ${
                  ativo ? "bg-[#1e3360] text-white font-semibold" : "text-[var(--on-navy-muted)] hover:text-white"
                }`}
              >
                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke={ativo ? "#d9b866" : "currentColor"} strokeWidth="1.7" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
                  {ICONES[item.chave]}
                </svg>
                <span className="barra-texto">{item.label}</span>
                {(contagens[item.chave] ?? 0) > 0 && (
                  <span
                    className="ml-auto min-w-[22px] h-[22px] px-1.5 rounded-full bg-[#d9b866] text-[#0e1b33] text-[11px] font-bold flex items-center justify-center"
                    aria-label={`${contagens[item.chave]} aguardando`}
                  >
                    {contagens[item.chave]! > 99 ? "99+" : contagens[item.chave]}
                  </span>
                )}
              </Link>
          );
          if (item.chave !== "programas" || programas.length === 0) return <div key={item.chave}>{link}</div>;
          // Programas: passando o mouse (ou tocando na setinha), abre a lista com os nomes.
          // Dentro de Programas, a lista fica aberta.
          const aberto = programasAbertos || ativo;
          return (
            <div key={item.chave} className="group/prog relative">
              <div className="relative">
                {link}
                <button
                  type="button"
                  onClick={() => setProgramasAbertos((v) => !v)}
                  aria-expanded={aberto}
                  aria-label={aberto ? "Fechar a lista de programas" : "Abrir a lista de programas"}
                  className="barra-texto absolute right-1 top-1/2 -translate-y-1/2 w-8 h-8 rounded-lg flex items-center justify-center text-[var(--on-navy-muted)] hover:text-white"
                >
                  <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" aria-hidden="true" className={`transition-transform ${aberto ? "rotate-180" : ""}`}>
                    <path d="M6 9l6 6 6-6" />
                  </svg>
                </button>
              </div>
              <ul
                className={`barra-texto m-0 mt-0.5 mb-1 pl-[42px] pr-1 list-none flex-col gap-0.5 ${
                  aberto ? "flex" : "hidden group-hover/prog:flex group-focus-within/prog:flex"
                }`}
              >
                {programas.map((p) => {
                  const atual = pathname.startsWith("/admin/turmas") && programaAtual === p.id;
                  return (
                    <li key={p.id}>
                      <Link
                        href={`/admin/turmas?p=${p.id}`}
                        aria-current={atual ? "page" : undefined}
                        className={`block truncate rounded-lg px-2.5 py-1.5 text-[13.5px] ${
                          atual ? "text-white font-semibold bg-[#1e3360]" : "text-[var(--on-navy-muted)] hover:text-white hover:bg-[#1e3360]/60"
                        }`}
                      >
                        {p.nome}
                      </Link>
                    </li>
                  );
                })}
              </ul>
            </div>
          );
        })}
      </nav>
      <div className={`${menuAberto ? "flex" : "hidden"} sm:flex mt-auto flex-col gap-3`}>
        <Link href="/admin/conta" title="Minha conta" className="barra-item flex items-center gap-2.5 p-3 rounded-xl bg-[var(--navy-2)] hover:ring-1 hover:ring-[var(--gold)]/60">
          {foto ? (
            // eslint-disable-next-line @next/next/no-img-element
            <img src={foto} alt="" className="w-9 h-9 shrink-0 rounded-full object-cover" />
          ) : (
            <span className="w-9 h-9 shrink-0 rounded-full bg-[var(--gold)] text-[var(--navy)] font-semibold flex items-center justify-center">
              {iniciais || "TP"}
            </span>
          )}
          <span className="barra-texto flex flex-col min-w-0">
            <span className="text-sm font-semibold truncate">{nome}</span>
            <span className="text-xs text-[var(--on-navy-muted)]">{papel === "admin" ? "Fundadora · admin" : "Professor"}</span>
          </span>
        </Link>
        <div className="barra-topo flex items-center justify-between px-1 [&_button]:!text-[var(--on-navy-muted)]">
          <span className="barra-texto">
            <SignOutButton />
          </span>
          <ThemeToggle />
        </div>
      </div>
    </aside>
  );
}
