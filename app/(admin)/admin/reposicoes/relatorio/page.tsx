import Link from "next/link";
import { createClient } from "@/lib/supabase/server";
import { requireAdmin } from "@/lib/dal";
import SubmitButton from "@/components/submit-button";
import { horas, moedaBR } from "@/lib/reposicoes";
import { deslocarMes, getRelatorioProfessores, mesAtualBR, mesValidoRel } from "@/lib/relatorio-professores";
import { salvarValorHora } from "@/app/reposicao-actions";

const nomeMes = (mes: string) => {
  const t = new Intl.DateTimeFormat("pt-BR", { month: "long", year: "numeric", timeZone: "UTC" }).format(new Date(`${mes}-15T12:00:00Z`));
  return t.charAt(0).toUpperCase() + t.slice(1);
};

// Relatório mensal por professor: o que foi dado, reposto, perdido (pago) e cancelado (não pago), horas e valor.
export default async function RelatorioProfessoresPage({ searchParams }: { searchParams: Promise<{ mes?: string }> }) {
  await requireAdmin();
  const mes = mesValidoRel((await searchParams).mes) ?? mesAtualBR();
  const supabase = await createClient();
  const { linhas, equipe, valores } = await getRelatorioProfessores(supabase, mes);
  const total = linhas.reduce((s, l) => s + (l.valor ?? 0), 0);
  const th = "px-3 py-2.5 text-left text-[11px] uppercase tracking-[0.08em] text-[var(--text-secondary)]";
  const td = "px-3 py-2.5";

  return (
    <div className="flex flex-col gap-6 max-w-6xl">
      <Link href="/admin/reposicoes" className="text-sm font-semibold text-[var(--gold-text)]">
        ← Reposições
      </Link>
      <div className="flex flex-wrap items-end justify-between gap-3">
        <div className="flex flex-col gap-1.5">
          <h1 className="m-0 font-serif font-semibold text-[40px] leading-[1.05]">Relatório dos professores</h1>
          <p className="m-0 text-[15px] text-[var(--text-secondary)] max-w-3xl">
            O professor recebe pelas aulas que acontecem (normais e reposições) e pelas aulas perdidas pelo aluno. Não recebe pelos avisos no prazo nem pelas
            aulas que ele cancelou. Aulas passadas ainda sem registro aparecem em «A registrar»: marque como dadas ou desmarcadas na ficha do aluno.
          </p>
        </div>
        <div className="flex items-center gap-2">
          <Link href={`?mes=${deslocarMes(mes, -1)}`} className="h-10 px-3 rounded-lg border border-[var(--border-strong)] text-sm flex items-center">
            ←
          </Link>
          <span className="text-sm font-semibold min-w-[150px] text-center">{nomeMes(mes)}</span>
          <Link href={`?mes=${deslocarMes(mes, 1)}`} className="h-10 px-3 rounded-lg border border-[var(--border-strong)] text-sm flex items-center">
            →
          </Link>
          <a href={`/admin/reposicoes/relatorio/planilha?mes=${mes}`} className="h-10 px-4 rounded-xl bg-[var(--accent)] text-[var(--accent-contrast)] text-sm font-semibold flex items-center">
            Baixar planilha
          </a>
        </div>
      </div>

      <div className="overflow-x-auto rounded-[18px] border border-[var(--border)] bg-[var(--surface)]">
        <table className="w-full text-[14px]">
          <thead>
            <tr>
              <th className={th}>Professor</th>
              <th className={th}>Aulas dadas</th>
              <th className={th}>Reposições dadas</th>
              <th className={th}>Perdidas pelo aluno (pagas)</th>
              <th className={th}>Canceladas pelo professor</th>
              <th className={th}>Avisos no prazo</th>
              <th className={th}>A registrar</th>
              <th className={th}>Horas pagas</th>
              <th className={th}>Valor/hora</th>
              <th className={th}>A pagar</th>
            </tr>
          </thead>
          <tbody>
            {linhas.map((l) => (
              <tr key={l.professorId} className="border-t border-[var(--border)]">
                <td className={`${td} font-semibold`}>{l.nome}</td>
                <td className={td}>{l.dadas}</td>
                <td className={td}>{l.reposicoes}</td>
                <td className={td}>{l.perdidas}</td>
                <td className={td}>{l.canceladasProfessor}</td>
                <td className={td}>{l.semPagamento}</td>
                <td className={`${td} ${l.aRegistrar ? "text-[var(--warning-text)] font-semibold" : ""}`}>{l.aRegistrar}</td>
                <td className={td}>{horas(l.minutosPagos)}</td>
                <td className={td}>{l.valorHora !== null ? moedaBR(l.valorHora) : "—"}</td>
                <td className={`${td} font-semibold`}>{l.valor !== null ? moedaBR(l.valor) : "—"}</td>
              </tr>
            ))}
            {!linhas.length && (
              <tr>
                <td colSpan={10} className={`${td} text-[var(--text-secondary)]`}>
                  Nenhuma aula neste mês.
                </td>
              </tr>
            )}
          </tbody>
          {linhas.length > 0 && (
            <tfoot>
              <tr className="border-t border-[var(--border)]">
                <td colSpan={9} className={`${td} text-right font-semibold`}>
                  Total
                </td>
                <td className={`${td} font-semibold`}>{moedaBR(total)}</td>
              </tr>
            </tfoot>
          )}
        </table>
      </div>

      <section className="flex flex-col gap-3">
        <h2 className="m-0 font-serif text-[24px] font-semibold">Valor por hora</h2>
        <p className="m-0 text-sm text-[var(--text-secondary)]">Só você vê. Vale para o cálculo de todos os meses.</p>
        <div className="flex flex-col gap-2">
          {equipe.map((p) => (
            <form key={p.id} action={salvarValorHora} className="flex flex-wrap items-center gap-2">
              <input type="hidden" name="professor_id" value={p.id} />
              <span className="min-w-[200px] text-[14px]">{p.nome ?? "Equipe"}</span>
              <input
                name="valor_hora"
                inputMode="decimal"
                defaultValue={valores.get(p.id) ?? ""}
                placeholder="R$ por hora"
                aria-label={`Valor por hora de ${p.nome ?? "Equipe"}`}
                className="h-10 w-36 rounded-[10px] border border-[var(--border-strong)] bg-[var(--surface)] px-3 text-[14px]"
              />
              <SubmitButton className="h-10 px-3 rounded-xl border border-[var(--border-strong)] text-sm font-semibold">Salvar</SubmitButton>
            </form>
          ))}
        </div>
      </section>
    </div>
  );
}
