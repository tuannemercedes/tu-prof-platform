import { urlCapa } from "@/lib/capas";
import Link from "next/link";
import { createClient } from "@/lib/supabase/server";
import { getTrilhasDoAluno, pct } from "@/lib/trilhas";
import CabecalhoPagina from "@/components/cabecalho-pagina";
import { doIdioma } from "@/lib/idioma";
import { getLiberados, rota, type Visao } from "@/lib/visao";
import { getAcessoPortal, textoTrava, type Trava } from "@/lib/portal-acesso";

type Programa = { id: string; nome: string; descricao: string | null; ordem: number | null };

export default async function TelaTrilha({ v, programa }: { v: Visao; programa?: string }) {
  const supabase = await createClient();
  const idioma = v.idioma;
  const lib = await getLiberados(supabase, v);
  const [todas, { data: membros }, { data: pms }, acesso] = await Promise.all([
    getTrilhasDoAluno(supabase, v.alunoId, idioma, lib),
    supabase.from("turma_membros").select("turmas(id, nome, idioma, descricao, ordem)").eq("aluno_id", v.alunoId),
    supabase.from("programa_materias").select("turma_id, materia_id, ordem").order("ordem"),
    getAcessoPortal(supabase, v.alunoId),
  ]);
  // Módulo inteiro travado pelo calendário do Portal: a trava da primeira fase.
  const travaDoModulo = (t: (typeof todas)[number]): Trava | null => {
    if (!acesso) return null;
    const ids = [...t.fases.flatMap((f) => f.materiais), ...t.materiaisSemFase].map((m) => m.id);
    if (!ids.length || !ids.every((id) => acesso.materiais.has(id))) return null;
    const primeira = t.fases.flatMap((f) => f.materiais)[0] ?? t.materiaisSemFase[0];
    return acesso.materiais.get(primeira.id) ?? null;
  };
  const modulos = todas.filter((t) => t.categoria === "trilha");

  // Só os programas do aluno no idioma em estudo, cada um com os seus módulos.
  const programas = ((membros ?? []) as unknown as { turmas: (Programa & { idioma: string | null }) | null }[])
    .map((m) => m.turmas)
    .filter((t): t is Programa & { idioma: string | null } => !!t && doIdioma(t.idioma, idioma))
    .sort((a, b) => (a.ordem ?? 999) - (b.ordem ?? 999));
  const grupos = programas
    .map((p) => {
      const daqui = (pms ?? []).filter((x) => x.turma_id === p.id);
      const ordem = new Map(daqui.map((x) => [x.materia_id, x.ordem]));
      const ts = modulos.filter((t) => ordem.has(t.id)).sort((a, b) => (ordem.get(a.id) ?? 0) - (ordem.get(b.id) ?? 0));
      return { ...p, trilhas: ts };
    })
    .filter((g) => g.trilhas.length > 0);
  const emProgramas = new Set(grupos.flatMap((g) => g.trilhas.map((t) => t.id)));
  const avulsos = modulos.filter((t) => !emProgramas.has(t.id));
  if (avulsos.length) grupos.push({ id: "outros", nome: "Outros módulos", descricao: null, ordem: 999, idioma: null, trilhas: avulsos });

  const escolhido = grupos.length === 1 ? grupos[0] : grupos.find((g) => g.id === programa);

  if (grupos.length === 0) {
    return (
      <div>
        <CabecalhoPagina sobretitulo="Minha trilha" titulo="O caminho do seu programa" />
        <p className="text-sm text-[var(--text-secondary)]">
          Sua trilha ainda não foi liberada. Assim que a sua professora liberar, ela aparece aqui.
        </p>
      </div>
    );
  }

  // Mais de um programa e nenhum escolhido: um cartão por programa.
  if (!escolhido) {
    return (
      <div>
        <CabecalhoPagina sobretitulo="Minha trilha" titulo="Os seus programas" />
        <div className="grid gap-5 sm:grid-cols-2">
          {grupos.map((g) => {
            const total = g.trilhas.reduce((a, t) => a + t.total, 0);
            const feitos = g.trilhas.reduce((a, t) => a + t.concluidos, 0);
            const p = pct(feitos, total);
            const capa = urlCapa(supabase, g.trilhas.find((t) => t.capa_path)?.capa_path ?? null);
            return (
              <Link
                key={g.id}
                href={rota(v, "/trilha", "", { programa: g.id })}
                className="modulo-card group relative block rounded-[22px] overflow-hidden aspect-[16/10]"
              >
                {capa ? (
                  // eslint-disable-next-line @next/next/no-img-element
                  <img src={capa} alt="" className="absolute inset-0 w-full h-full object-cover transition-transform duration-500 group-hover:scale-105" />
                ) : (
                  <div className="capa-padrao absolute inset-0" />
                )}
                <div className="absolute inset-0 bg-gradient-to-t from-[#060d18] via-[#060d18]/60 to-[#060d18]/10" />
                <div className="absolute inset-x-0 bottom-0 p-5 flex flex-col gap-2 text-white">
                  <span className="text-[11px] font-semibold tracking-[0.16em] uppercase text-[#e9cf8a]">
                    {g.trilhas.length} {g.trilhas.length === 1 ? "módulo" : "módulos"}
                  </span>
                  <span className="font-serif font-semibold text-[28px] leading-tight">{g.nome}</span>
                  {g.descricao && <span className="text-[13.5px] text-white/75 line-clamp-2">{g.descricao}</span>}
                  <div className="flex items-center gap-2.5 pt-1">
                    <div className="flex-1 h-1.5 rounded-full bg-white/20 overflow-hidden">
                      <div className="h-full rounded-full bg-[linear-gradient(90deg,#e9cf8a,#c9a24d)]" style={{ width: `${p}%` }} />
                    </div>
                    <span className="text-xs text-white/80 whitespace-nowrap">{p === 100 ? "Concluído" : `${p}%`}</span>
                  </div>
                </div>
              </Link>
            );
          })}
        </div>
      </div>
    );
  }

  const trilhas = escolhido.trilhas;
  const total = trilhas.reduce((a, t) => a + t.total, 0);
  const feitos = trilhas.reduce((a, t) => a + t.concluidos, 0);
  const geral = pct(feitos, total);
  const aulas = trilhas.reduce((a, t) => a + t.aulas, 0);
  const aulasFeitas = trilhas.reduce((a, t) => a + t.aulasConcluidas, 0);

  return (
    <div>
      <CabecalhoPagina sobretitulo="Minha trilha" titulo={escolhido.nome} />

      {grupos.length > 1 && (
        <nav aria-label="Programas" className="flex flex-wrap gap-2 mb-5 -mt-2">
          {grupos.map((g) => (
            <Link
              key={g.id}
              href={rota(v, "/trilha", "", { programa: g.id })}
              aria-current={g.id === escolhido.id ? "page" : undefined}
              className={`rounded-full px-4 py-2 text-sm font-semibold border transition-colors ${
                g.id === escolhido.id
                  ? "bg-[var(--navy)] text-[var(--on-navy)] border-[var(--navy)]"
                  : "border-[var(--border-strong)] text-[var(--text-secondary)] hover:text-[var(--text-primary)]"
              }`}
            >
              {g.nome}
            </Link>
          ))}
          <Link href={rota(v, "/trilha")} className="px-2 py-2 text-sm text-[var(--text-secondary)] hover:underline">
            Ver todos
          </Link>
        </nav>
      )}

      <div className="space-y-4">
          <div className="flex items-center gap-5 rounded-[20px] bg-[var(--navy)] text-[var(--on-navy)] p-5">
            <div
              className="w-16 h-16 shrink-0 rounded-full flex items-center justify-center"
              style={{ background: `conic-gradient(var(--gold) 0 ${geral}%, var(--navy-2) ${geral}% 100%)` }}
              aria-hidden="true"
            >
              <span className="w-[50px] h-[50px] rounded-full bg-[var(--navy)] flex items-center justify-center text-sm font-semibold">
                {geral}%
              </span>
            </div>
            <div>
              <p className="text-[15px] font-semibold">
                {aulas
                  ? `${aulasFeitas} de ${aulas} aulas · ${feitos} de ${total} atividades`
                  : `${feitos} de ${total} atividades concluídas`}
              </p>
              <p className="text-sm text-[var(--on-navy-muted)]">
                {v.objetivo ? `Meta: ${v.objetivo}` : "Continue no seu ritmo."}
              </p>
            </div>
          </div>

          <div className="grid gap-5 sm:grid-cols-2 lg:grid-cols-3">
            {trilhas.map((t, i) => {
              const p = pct(t.concluidos, t.total);
              const capa = urlCapa(supabase, t.capa_path);
              const trava = travaDoModulo(t);
              const atual = !trava && i === trilhas.findIndex((x) => x.concluidos < x.total && !travaDoModulo(x));
              return (
                <Link
                  key={t.id}
                  href={rota(v, `/materias/${t.id}`)}
                  className="modulo-card group relative block rounded-[20px] overflow-hidden aspect-[4/5] sm:aspect-[3/4]"
                >
                  {capa ? (
                    // eslint-disable-next-line @next/next/no-img-element
                    <img src={capa} alt="" className="absolute inset-0 w-full h-full object-cover transition-transform duration-500 group-hover:scale-105" />
                  ) : (
                    <div className="capa-padrao absolute inset-0" />
                  )}
                  <div className="absolute inset-0 bg-gradient-to-t from-[#060d18] via-[#060d18]/55 to-transparent" />
                  <div className="absolute top-3 left-3 flex gap-1.5">
                    {atual && (
                      <span className="botao-ouro rounded-full px-2.5 py-1 text-[11px] font-semibold">Continue aqui</span>
                    )}
                    {trava && (
                      <span className="inline-flex items-center gap-1.5 rounded-full bg-black/55 backdrop-blur px-2.5 py-1 text-[11px] font-semibold text-white">
                        <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.2" aria-hidden="true">
                          <rect x="4" y="11" width="16" height="10" rx="2" />
                          <path d="M8 11V7a4 4 0 0 1 8 0v4" />
                        </svg>
                        {textoTrava(trava)}
                      </span>
                    )}
                  </div>
                  <div className="absolute inset-x-0 bottom-0 p-4 flex flex-col gap-2 text-white">
                    <span className="font-serif font-semibold text-[22px] leading-tight">{t.titulo}</span>
                    {t.descricao && <span className="text-[13px] text-white/75 line-clamp-2">{t.descricao}</span>}
                    <div className="flex items-center gap-2.5 pt-1">
                      <div className="flex-1 h-1.5 rounded-full bg-white/20 overflow-hidden">
                        <div className="h-full rounded-full bg-[linear-gradient(90deg,#e9cf8a,#c9a24d)]" style={{ width: `${p}%` }} />
                      </div>
                      <span className="text-xs text-white/80 whitespace-nowrap">
                        {p === 100 ? "Concluído" : `${t.concluidos} de ${t.total}`}
                      </span>
                    </div>
                  </div>
                </Link>
              );
            })}
          </div>
      </div>
    </div>
  );
}
