import Link from "next/link";
import { createClient } from "@/lib/supabase/server";
import { requireStaff } from "@/lib/dal";
import SubmitButton from "@/components/submit-button";
import { diaCurtoComMes, diaISO } from "@/lib/datas";
import { intervaloAvaliacao, ROTULO_NOTA } from "@/lib/avaliacoes";
import { salvarIntervaloAvaliacao } from "@/app/avaliacao-actions";

const card = "rounded-[18px] border border-[var(--border)] bg-[var(--surface)] p-5 flex flex-col gap-3";
const h2 = "m-0 font-serif text-[24px] font-semibold";
const DIA = 86_400_000;

type Rel<T> = T | T[] | null;
const um = <T,>(x: Rel<T>) => (Array.isArray(x) ? x[0] : x) ?? null;

// Avaliações das aulas pelos alunos. A fundadora vê todas; o professor, só as que o aluno liberou (RLS).
export default async function AvaliacoesPage() {
  const eu = await requireStaff();
  const admin = eu.role === "admin";
  const supabase = await createClient();
  const agora = new Date().getTime();
  const [{ data }, intervalo, { data: equipe }] = await Promise.all([
    supabase
      .from("avaliacoes_aula")
      .select(
        "id, nota, comentario, mostrar_professor, criado_em, professor_id, aluno:profiles!avaliacoes_aula_aluno_id_fkey(id, nome, email), aula:aulas(tema, data)",
      )
      .not("nota", "is", null)
      .gte("criado_em", new Date(agora - 365 * DIA).toISOString())
      .order("criado_em", { ascending: false })
      .limit(300),
    intervaloAvaliacao(supabase),
    admin ? supabase.from("profiles").select("id, nome, email").in("role", ["admin", "professor"]) : Promise.resolve({ data: [] }),
  ]);
  const lista = data ?? [];
  const nomeDe = new Map((equipe ?? []).map((p) => [p.id, p.nome || p.email]));

  // Resumo por professor nos últimos 90 dias (só a fundadora: com um aluno só, a média identificaria quem respondeu).
  const desde = agora - 90 * DIA;
  const porProf = new Map<string, number[]>();
  lista
    .filter((a) => Date.parse(a.criado_em) >= desde)
    .forEach((a) => {
      const k = a.professor_id ?? "";
      porProf.set(k, [...(porProf.get(k) ?? []), a.nota as number]);
    });
  const resumo = [...porProf.entries()]
    .map(([id, ns]) => ({ nome: nomeDe.get(id) ?? "Sem professor", n: ns.length, media: ns.reduce((s, x) => s + x, 0) / ns.length }))
    .sort((a, b) => a.nome.localeCompare(b.nome));

  return (
    <div className="flex flex-col gap-6 max-w-3xl">
      <div>
        <h1 className="m-0 font-serif font-semibold text-[40px] leading-[1.05]">Avaliações</h1>
        <p className="text-sm text-[var(--text-secondary)]">
          {admin
            ? `De ${intervalo} em ${intervalo} dias, o aluno recebe no Início um pedido para avaliar a última aula individual: nota de 1 a 5 e um comentário opcional. Você lê todas. O professor só vê as que o aluno marcou «pode mostrar ao meu professor».`
            : "Avaliações que os seus alunos escolheram mostrar a você. As outras ficam só com a coordenação."}
        </p>
      </div>

      {admin && (
        <section className={card}>
          <h2 className={h2}>Últimos 90 dias</h2>
          {resumo.length ? (
            <ul className="m-0 p-0 list-none flex flex-col divide-y divide-[var(--border-soft)]">
              {resumo.map((r) => (
                <li key={r.nome} className="py-2 flex justify-between gap-3 text-[15px]">
                  <span className="font-semibold">{r.nome}</span>
                  <span>
                    média <b>{r.media.toFixed(1).replace(".", ",")}</b>{" "}
                    <span className="text-[var(--text-secondary)]">
                      · {r.n} {r.n === 1 ? "avaliação" : "avaliações"}
                    </span>
                  </span>
                </li>
              ))}
            </ul>
          ) : (
            <p className="m-0 text-sm text-[var(--text-secondary)]">Nenhuma avaliação nos últimos 90 dias.</p>
          )}
          <form action={salvarIntervaloAvaliacao} className="flex flex-wrap items-end gap-2 pt-2 border-t border-[var(--border-soft)]">
            <label className="flex flex-col gap-1 text-[13px] font-semibold">
              Pedir avaliação a cada (dias)
              <input
                name="dias"
                type="number"
                min={7}
                max={365}
                defaultValue={intervalo}
                className="h-10 w-28 rounded-[10px] border border-[var(--border-strong)] bg-[var(--surface)] px-3 text-sm"
              />
            </label>
            <SubmitButton
              className="h-10 px-4 rounded-xl border border-[var(--border-strong)] text-sm font-medium hover:bg-[var(--surface-2)]"
              pendingText="Salvando..."
              savedText="✓ Salvo"
            >
              Salvar
            </SubmitButton>
          </form>
        </section>
      )}

      <section className={card}>
        <h2 className={h2}>{admin ? "Todas as avaliações" : "Avaliações liberadas"}</h2>
        {lista.length ? (
          <ul className="m-0 p-0 list-none flex flex-col divide-y divide-[var(--border-soft)]">
            {lista.map((a) => {
              const aluno = um(a.aluno as Rel<{ id: string; nome: string | null; email: string }>);
              const aula = um(a.aula as Rel<{ tema: string; data: string | null }>);
              const nota = a.nota as number;
              return (
                <li key={a.id} className="py-3 flex flex-col gap-1">
                  <span className="flex flex-wrap items-center justify-between gap-2">
                    <span className="text-[15px] font-semibold">
                      <span className={nota <= 2 ? "text-[var(--danger-text)]" : "text-[var(--gold-text)]"}>
                        {nota} · {ROTULO_NOTA[nota]}
                      </span>{" "}
                      {aluno && (
                        <Link href={`/admin/alunos/${aluno.id}`} className="font-normal">
                          · {aluno.nome || aluno.email}
                        </Link>
                      )}
                    </span>
                    <span className="text-[13px] text-[var(--text-secondary)]">{diaCurtoComMes(diaISO(a.criado_em))}</span>
                  </span>
                  <span className="text-[13px] text-[var(--text-secondary)]">
                    {aula ? `Aula «${aula.tema}»${aula.data ? `, ${diaCurtoComMes(diaISO(aula.data))}` : ""}` : "Aula removida"}
                    {admin && ` · ${nomeDe.get(a.professor_id ?? "") ?? "sem professor"}`}
                    {admin && (a.mostrar_professor ? " · o professor vê" : " · só você vê")}
                  </span>
                  {a.comentario && <p className="m-0 text-[15px] leading-normal whitespace-pre-line">{a.comentario}</p>}
                </li>
              );
            })}
          </ul>
        ) : (
          <p className="m-0 text-sm text-[var(--text-secondary)]">Nenhuma avaliação ainda.</p>
        )}
      </section>
    </div>
  );
}
