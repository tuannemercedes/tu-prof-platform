import Link from "next/link";
import { createClient } from "@/lib/supabase/server";
import { quandoCompleto } from "@/lib/datas";
import { rota, type Visao } from "@/lib/visao";
import { TIPOS_CICLO, dataBR, diasAte, type Ciclo } from "@/lib/mentoria";
import type { FichaResumo } from "@/lib/fichas";
import EnvioAluno from "@/components/envio-aluno";
import { apagarEnvio } from "@/app/mentoria-actions";

const cartao = "rounded-[18px] border border-[var(--border)] bg-[var(--surface)] p-5 flex flex-col gap-3";
const h2 = "m-0 font-serif font-semibold text-2xl";

// Topo da «Minha mentoria»: objetivo, ciclo atual e, na preparação, a contagem até o momento.
export function CabecalhoMentoria({ v, ciclo, hoje }: { v: Visao; ciclo: Ciclo | null; hoje: string }) {
  const total = ciclo ? Math.max(1, diasAte(ciclo.fim, ciclo.inicio)) : 1;
  const feito = ciclo ? Math.min(100, Math.max(0, Math.round((diasAte(hoje, ciclo.inicio) / total) * 100))) : 0;
  const faltam = ciclo?.evento_data ? diasAte(ciclo.evento_data, hoje) : null;
  return (
    <div className="flex flex-col gap-4 mb-5">
      <div className="space-y-1.5">
        <p className="m-0 text-xs font-semibold uppercase tracking-[0.1em] text-[var(--gold-text)]">
          Minha mentoria{ciclo ? ` · ${TIPOS_CICLO[ciclo.tipo]}` : ""}
        </p>
        <h1 className="m-0 font-serif font-semibold text-[34px] leading-[1.05]">{ciclo?.foco || "Seu plano, feito para você"}</h1>
        {v.objetivo && <p className="m-0 text-[15px] text-[var(--text-secondary)]">Seu objetivo: {v.objetivo}</p>}
      </div>
      {ciclo && (
        <div className="rounded-[18px] bg-[var(--navy)] text-white px-5 py-4 flex flex-col gap-2.5">
          {ciclo.tipo === "preparacao" && ciclo.evento_data ? (
            <span className="flex flex-wrap items-baseline justify-between gap-2">
              <span className="text-sm font-semibold">
                {ciclo.evento_nome || "O seu momento"} · {dataBR(ciclo.evento_data)}
              </span>
              <span className="text-sm text-[var(--gold-light)]">
                {faltam! > 1 ? `faltam ${faltam} dias` : faltam === 1 ? "é amanhã" : faltam === 0 ? "é hoje" : "já aconteceu"}
              </span>
            </span>
          ) : (
            <span className="flex flex-wrap items-baseline justify-between gap-2">
              <span className="text-sm font-semibold">
                Ciclo de {dataBR(ciclo.inicio)} a {dataBR(ciclo.fim)}
                {ciclo.tipo === "pontual" && ciclo.encontros ? ` · ${ciclo.encontros} encontros` : ""}
              </span>
              <span className="text-sm text-[var(--gold-light)]">{feito}% do ciclo</span>
            </span>
          )}
          <span className="h-1.5 rounded-full bg-white/15 overflow-hidden" aria-hidden="true">
            <span className="block h-full rounded-full bg-[var(--gold)]" style={{ width: `${feito}%` }} />
          </span>
        </div>
      )}
    </div>
  );
}

// Fechamento publicado do ciclo anterior.
export function FechamentoCiclo({ ciclo }: { ciclo: Ciclo }) {
  return (
    <details className={`${cartao} mb-5`} open>
      <summary className="list-none cursor-pointer flex items-center justify-between gap-3">
        <span className="text-sm font-semibold">
          Fechamento do ciclo de {dataBR(ciclo.inicio)} a {dataBR(ciclo.fim)}
        </span>
        <span className="text-xs text-[var(--text-secondary)]">ver</span>
      </summary>
      <p className="m-0 whitespace-pre-line text-[15px] leading-relaxed">{ciclo.resumo}</p>
    </details>
  );
}

export function EtapasCiclo({ etapas }: { etapas: { id: string; periodo: string | null; tema: string; entrega: string | null }[] }) {
  if (!etapas.length) return null;
  return (
    <section className={`${cartao} mb-5`}>
      <h2 className={h2}>As etapas do ciclo</h2>
      <ol className="m-0 p-0 list-none flex flex-col gap-3">
        {etapas.map((e, i) => (
          <li key={e.id} className="flex gap-3">
            <span className="w-7 h-7 shrink-0 rounded-full bg-[var(--navy)] text-[var(--gold-light)] text-xs font-semibold flex items-center justify-center">
              {i + 1}
            </span>
            <span className="flex flex-col">
              {e.periodo && <span className="text-xs font-semibold uppercase tracking-[0.08em] text-[var(--gold-text)]">{e.periodo}</span>}
              <span className="text-[15px]">{e.tema}</span>
              {e.entrega && <span className="text-[13px] text-[var(--text-secondary)]">Entrega: {e.entrega}</span>}
            </span>
          </li>
        ))}
      </ol>
    </section>
  );
}

// «Para a próxima aula»: o aluno traz o que precisa resolver no trabalho.
export async function ParaProximaAula({ v }: { v: Visao }) {
  const supabase = await createClient();
  const { data } = await supabase
    .from("envios_aluno")
    .select("id, texto, link, arquivo_nome, criado_em, visto_em")
    .eq("aluno_id", v.alunoId)
    .order("criado_em", { ascending: false })
    .limit(5);
  return (
    <section className={`${cartao} mt-5`}>
      <div className="flex flex-col gap-1">
        <h2 className={h2}>Para a próxima aula</h2>
        <p className="m-0 text-[14px] text-[var(--text-secondary)]">
          Tem um e-mail para responder, uma apresentação ou uma reunião chegando? Mande aqui e a aula trabalha em cima disso.
        </p>
      </div>
      <EnvioAluno alunoId={v.alunoId} idioma={v.idioma} previa={v.previa} />
      {(data ?? []).length > 0 && (
        <ul className="m-0 p-0 list-none flex flex-col divide-y divide-[var(--border-soft)] border-t border-[var(--border-soft)]">
          {(data ?? []).map((e) => (
            <li key={e.id} className="py-2.5 flex flex-wrap items-start justify-between gap-2 text-[14px]">
              <span className="flex flex-col gap-0.5 min-w-0">
                <span className="line-clamp-2">{e.texto || e.arquivo_nome || e.link}</span>
                <span className="text-xs text-[var(--text-secondary)]">
                  {quandoCompleto(e.criado_em)} · {e.visto_em ? "visto pelo professor" : "aguardando o professor"}
                </span>
              </span>
              {!e.visto_em && !v.previa && (
                <form action={apagarEnvio}>
                  <input type="hidden" name="id" value={e.id} />
                  <button className="text-xs underline text-[var(--text-secondary)]">apagar</button>
                </form>
              )}
            </li>
          ))}
        </ul>
      )}
    </section>
  );
}

export type AulaFeita = { id: string; data: string; tema: string; resumo: string | null; gravacao_url: string | null };

// Histórico das aulas: resumo, ficha e gravação de cada uma.
export function AulasDaMentoria({ v, aulas, fichas }: { v: Visao; aulas: AulaFeita[]; fichas: FichaResumo[] }) {
  if (!aulas.length) return null;
  return (
    <section className={`${cartao} mt-5`}>
      <h2 className={h2}>As suas aulas</h2>
      <ul className="m-0 p-0 list-none flex flex-col divide-y divide-[var(--border-soft)]">
        {aulas.map((a) => {
          const daAula = fichas.filter((f) => f.aula_id === a.id);
          return (
            <li key={a.id} className="py-3 flex flex-col gap-1">
              <span className="flex flex-wrap items-baseline justify-between gap-2">
                <span className="text-[15px] font-semibold">{a.tema}</span>
                <span className="text-xs text-[var(--text-secondary)]">{quandoCompleto(a.data)}</span>
              </span>
              {a.resumo && <p className="m-0 text-[14px] text-[var(--text-secondary)] leading-normal">{a.resumo}</p>}
              {(daAula.length > 0 || a.gravacao_url) && (
                <span className="flex flex-wrap gap-x-4 gap-y-1 text-sm font-semibold text-[var(--gold-text)]">
                  {daAula.map((f) => (
                    <Link key={f.id} href={rota(v, `/fichas/${f.id}`)}>
                      Ficha: {f.titulo} →
                    </Link>
                  ))}
                  {a.gravacao_url && (
                    <a href={a.gravacao_url} target="_blank" rel="noopener noreferrer">
                      Gravação da aula ↗
                    </a>
                  )}
                </span>
              )}
            </li>
          );
        })}
      </ul>
    </section>
  );
}

// Atalhos para o que é só do aluno.
export function MeusMateriais({ v, nFichas }: { v: Visao; nFichas: number }) {
  const item =
    "rounded-[18px] border border-[var(--border)] bg-[var(--surface)] px-5 min-h-12 py-3 flex items-center justify-between gap-3 hover:border-[var(--gold)] transition-colors";
  return (
    <div className="grid gap-3 sm:grid-cols-3 mb-5">
      <Link href={rota(v, "/fichas")} className={item}>
        <span className="text-sm font-semibold">Fichas de aula</span>
        <span className="text-xs text-[var(--text-secondary)]">{nFichas ? `${nFichas} · ver` : "ver"}</span>
      </Link>
      <Link href={rota(v, "/glossario")} className={item}>
        <span className="text-sm font-semibold">Meu glossário</span>
        <span className="text-xs text-[var(--text-secondary)]">ver</span>
      </Link>
      <Link href={rota(v, "/recados")} className={item}>
        <span className="text-sm font-semibold">Recados</span>
        <span className="text-xs text-[var(--text-secondary)]">falar com o professor</span>
      </Link>
    </div>
  );
}
