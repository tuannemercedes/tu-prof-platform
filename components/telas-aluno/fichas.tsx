import Link from "next/link";
import { notFound } from "next/navigation";
import { createClient } from "@/lib/supabase/server";
import { quandoCompleto } from "@/lib/datas";
import { getFicha, getFichas, type FichaResumo } from "@/lib/fichas";
import { rota, type Visao } from "@/lib/visao";
import FichaConteudo from "@/components/ficha-conteudo";

const dataCurta = (iso: string) => new Date(iso).toLocaleDateString("pt-BR", { day: "numeric", month: "short", timeZone: "America/Sao_Paulo" }).replace(".", "");

// Cartões das fichas (no Plano, na aula e na página das fichas).
export function ListaFichas({ v, fichas }: { v: Visao; fichas: FichaResumo[] }) {
  return (
    <div className="grid gap-3 [grid-template-columns:repeat(auto-fill,minmax(230px,1fr))]">
      {fichas.map((f) => (
        <Link
          key={f.id}
          href={rota(v, `/fichas/${f.id}`)}
          className="group rounded-[18px] border border-[var(--border)] bg-[var(--surface)] p-4 flex flex-col gap-2 min-h-[132px] hover:border-[var(--gold)] transition-colors"
        >
          <span className="w-9 h-9 rounded-xl bg-[var(--navy)] text-[var(--gold-light)] flex items-center justify-center" aria-hidden="true">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.7" strokeLinecap="round" strokeLinejoin="round">
              <path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z" />
              <path d="M14 3v5h5M9 13h6M9 17h4" />
            </svg>
          </span>
          <span className="text-[15px] font-semibold leading-snug">{f.titulo}</span>
          {f.descricao && <span className="text-[13px] text-[var(--text-secondary)] leading-snug line-clamp-2">{f.descricao}</span>}
          <span className="mt-auto text-xs text-[var(--text-faint)]">{dataCurta(f.created_at)}</span>
        </Link>
      ))}
    </div>
  );
}

export async function TelaFichas({ v }: { v: Visao }) {
  const supabase = await createClient();
  const fichas = await getFichas(supabase, v);
  return (
    <div className="flex flex-col gap-5">
      <Link href={rota(v, "/plano")} className="text-sm font-semibold text-[var(--gold-text)]">
        ← Plano
      </Link>
      <div className="space-y-1.5">
        <p className="m-0 text-xs font-semibold uppercase tracking-[0.1em] text-[var(--gold-text)]">Mentoria</p>
        <h1 className="m-0 font-serif font-semibold text-[34px] leading-[1.05]">Fichas de aula</h1>
        <p className="m-0 text-[15px] text-[var(--text-secondary)]">Os materiais das suas aulas, para revisar quando quiser.</p>
      </div>
      {fichas.length ? (
        <ListaFichas v={v} fichas={fichas} />
      ) : (
        <p className="m-0 bg-[var(--surface)] border border-[var(--border)] rounded-[18px] p-5 text-[15px] text-[var(--text-secondary)]">
          As fichas das suas aulas aparecem aqui assim que a sua professora publicar.
        </p>
      )}
    </div>
  );
}

export async function TelaFicha({ v, id }: { v: Visao; id: string }) {
  const supabase = await createClient();
  const ficha = await getFicha(supabase, v, id);
  if (!ficha) notFound();
  const aula = ficha.aulas as unknown as { id: string; tema: string; data: string | null } | null;
  return (
    <div className="flex flex-col gap-5">
      <Link href={rota(v, "/fichas")} className="text-sm font-semibold text-[var(--gold-text)]">
        ← Fichas de aula
      </Link>
      <div className="space-y-1.5">
        <p className="m-0 text-xs font-semibold uppercase tracking-[0.1em] text-[var(--gold-text)]">Ficha de aula</p>
        <h1 className="m-0 font-serif font-semibold text-[30px] leading-tight">{ficha.titulo}</h1>
        {aula && (
          <p className="m-0 text-[15px] text-[var(--text-secondary)]">
            Aula: <Link href={rota(v, `/aula/${aula.id}`)} className="underline underline-offset-2">{aula.tema}</Link>
            {aula.data ? ` · ${quandoCompleto(aula.data)}` : ""}
          </p>
        )}
      </div>
      <FichaConteudo titulo={ficha.titulo} conteudoHtml={ficha.conteudo_html} url={ficha.url} />
    </div>
  );
}
