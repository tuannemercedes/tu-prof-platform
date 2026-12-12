import Link from "next/link";
import { notFound } from "next/navigation";
import { createClient } from "@/lib/supabase/server";
import { getUser } from "@/lib/dal";
import { getRelatorioFinal } from "@/lib/relatorio-final";
import RelatorioFinalDoc from "@/components/relatorio-final-doc";
import { BotaoImprimir } from "@/components/relatorio-acoes";

// Relatório final do O Portal · Inglês, como o aluno vê (depois de publicado).
// ?en=1 mostra só o English summary, para encaminhar a um gestor ou recrutador.
export default async function RelatorioFinalDoAluno({ searchParams }: { searchParams: Promise<{ en?: string }> }) {
  const { en } = await searchParams;
  const user = await getUser();
  if (!user) notFound();
  const supabase = await createClient();
  const { data: rel } = await supabase.from("relatorios_finais").select("turma_id").eq("aluno_id", user.id).not("publicado_em", "is", null).limit(1).maybeSingle();
  if (!rel) notFound();
  const r = await getRelatorioFinal(supabase, user.id, rel.turma_id);
  if (!r.relatorio?.publicado_em) notFound();
  return (
    <div className="flex flex-col gap-4">
      <style>{`@page { size: A4 portrait; margin: 0; }`}</style>
      <div className="print:hidden flex flex-wrap items-center justify-between gap-3">
        <Link href="/aluno/evolucao" className="text-sm font-semibold text-[var(--gold-text)]">
          ← Evolução
        </Link>
        <div className="flex items-center gap-2">
          <Link href={en ? "/aluno/relatorios/final" : "/aluno/relatorios/final?en=1"} className="h-10 px-3.5 rounded-xl border border-[var(--border-strong)] text-sm font-semibold flex items-center">
            {en ? "Relatório completo" : "Só o English summary"}
          </Link>
          <BotaoImprimir />
        </div>
      </div>
      <RelatorioFinalDoc r={r} partes={en ? "en" : "tudo"} />
    </div>
  );
}
