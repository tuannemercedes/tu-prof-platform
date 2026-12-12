import Link from "next/link";
import { createClient } from "@/lib/supabase/server";
import { requireStaff } from "@/lib/dal";
import SubmitButton from "@/components/submit-button";
import { quandoCompleto } from "@/lib/datas";
import { configReposicao, ROTULO_CANCELAMENTO, ROTULO_CREDITO, type Cancelamento } from "@/lib/reposicoes";
import { cancelarAulaProfessor, converterEmReposicao, criarHorario, removerHorario, salvarConfigReposicao } from "@/app/reposicao-actions";

const campo = "h-[40px] rounded-[10px] border border-[var(--border-strong)] bg-[var(--surface)] px-3 text-[14px]";
const rotulo = "flex flex-col gap-1 text-[13px] font-semibold";
const botao = "h-10 px-4 rounded-xl bg-[var(--accent)] text-[var(--accent-contrast)] text-sm font-semibold";
const card = "rounded-[18px] border border-[var(--border)] bg-[var(--surface)] p-5 flex flex-col gap-3";
const h2 = "m-0 font-serif text-[24px] font-semibold";
const DIA = 86_400_000;

type Rel<T> = T | T[] | null;
const um = <T,>(x: Rel<T>) => (Array.isArray(x) ? x[0] : x) ?? null;

// Reposições: horários livres do professor, próximas aulas (cancelar), avisos e cancelamentos,
// e, para a admin, as regras da escola e o relatório mensal dos professores.
export default async function ReposicoesPage() {
  const eu = await requireStaff();
  const admin = eu.role === "admin";
  const supabase = await createClient();
  const agora = new Date();
  const [cfg, { data: horarios }, { data: proximas }, { data: canceladas }, { data: equipe }] = await Promise.all([
    configReposicao(supabase),
    (() => {
      let q = supabase.from("horarios_reposicao").select("id, professor_id, inicio, duracao_min, status, aula_id").gte("inicio", new Date(agora.getTime() - DIA).toISOString()).order("inicio").limit(200);
      if (!admin) q = q.eq("professor_id", eu.id);
      return q;
    })(),
    supabase
      .from("aulas")
      .select("id, data, tema, status, reposicao_de, aluno_id, aluno:profiles!aulas_aluno_id_fkey(nome)")
      .is("turma_id", null)
      .eq("status", "agendada")
      .gte("data", agora.toISOString())
      .lte("data", new Date(agora.getTime() + 21 * DIA).toISOString())
      .order("data")
      .limit(100),
    supabase
      .from("aulas")
      .select("id, data, tema, cancelamento, motivo, avisado_em, aluno_id, aluno:profiles!aulas_aluno_id_fkey(nome), credito:creditos_reposicao!creditos_reposicao_aula_origem_id_fkey(status, validade)")
      .is("turma_id", null)
      .eq("status", "cancelada")
      .gte("data", new Date(agora.getTime() - 45 * DIA).toISOString())
      .order("data", { ascending: false })
      .limit(100),
    admin ? supabase.from("profiles").select("id, nome, role").in("role", ["admin", "professor"]).order("nome") : Promise.resolve({ data: [] }),
  ]);
  const nomes = new Map(((equipe ?? []) as { id: string; nome: string | null }[]).map((p) => [p.id, p.nome ?? "Equipe"]));

  return (
    <div className="flex flex-col gap-8 max-w-5xl">
      <div className="flex flex-col gap-1.5">
        <h1 className="m-0 font-serif font-semibold text-[40px] leading-[1.05]">Reposições</h1>
        <p className="m-0 text-[15px] text-[var(--text-secondary)] max-w-3xl">
          Aulas individuais. O aluno avisa a falta pela plataforma: com pelo menos {cfg.prazo_horas} horas de antecedência, a aula vira crédito de reposição
          (válido por {cfg.validade_dias} dias, dentro do contrato); fora do prazo, é aula perdida e o professor recebe. O aluno agenda a reposição num dos
          horários livres abertos aqui.
          {admin && (
            <>
              {" "}
              <Link href="/admin/reposicoes/relatorio" className="font-semibold text-[var(--gold-text)]">
                Relatório mensal dos professores →
              </Link>
            </>
          )}
        </p>
      </div>

      <section className={card}>
        <h2 className={h2}>{admin ? "Horários de reposição" : "Meus horários de reposição"}</h2>
        <form action={criarHorario} className="flex flex-wrap items-end gap-3">
          {admin && (
            <label className={rotulo}>
              Professor
              <select name="professor_id" defaultValue={eu.id} className={campo}>
                {[...nomes].map(([id, nome]) => (
                  <option key={id} value={id}>
                    {nome}
                  </option>
                ))}
              </select>
            </label>
          )}
          <label className={rotulo}>
            Dia e hora
            <input type="datetime-local" name="inicio" required className={campo} />
          </label>
          <label className={rotulo}>
            Duração
            <select name="duracao" defaultValue="60" className={campo}>
              {[30, 45, 60, 90].map((m) => (
                <option key={m} value={m}>
                  {m} min
                </option>
              ))}
            </select>
          </label>
          <SubmitButton className={botao} pendingText="Abrindo..." savedText="✓ Aberto">
            Abrir horário
          </SubmitButton>
        </form>
        {(horarios ?? []).length ? (
          <ul className="m-0 p-0 list-none flex flex-col">
            {(horarios ?? []).map((h) => (
              <li key={h.id} className="flex flex-wrap items-center justify-between gap-2 py-2 border-t border-[var(--border-soft)] text-[14px]">
                <span>
                  {quandoCompleto(h.inicio)} · {h.duracao_min} min{admin ? ` · ${nomes.get(h.professor_id) ?? "Professor"}` : ""}
                </span>
                {h.status === "livre" ? (
                  <form action={removerHorario}>
                    <input type="hidden" name="id" value={h.id} />
                    <button type="submit" className="text-xs font-semibold text-[var(--text-secondary)] underline">
                      Remover
                    </button>
                  </form>
                ) : (
                  <span className="text-xs font-semibold text-[var(--success-text)]">Reservado</span>
                )}
              </li>
            ))}
          </ul>
        ) : (
          <p className="m-0 text-sm text-[var(--text-secondary)]">Nenhum horário aberto. Os alunos com crédito só conseguem agendar nos horários abertos aqui.</p>
        )}
      </section>

      <section className={card}>
        <h2 className={h2}>Próximas aulas individuais</h2>
        <p className="m-0 text-sm text-[var(--text-secondary)]">
          Se precisar cancelar, use «Cancelar aula»: o aluno ganha um crédito de reposição e recebe um e-mail. O professor não recebe pela aula cancelada,
          só pela reposição.
        </p>
        {(proximas ?? []).length ? (
          (proximas ?? []).map((a) => (
            <div key={a.id} className="flex flex-col gap-2 py-2.5 border-t border-[var(--border-soft)]">
              <div className="flex flex-wrap justify-between gap-2 text-[14px]">
                <span>
                  <Link href={`/admin/alunos/${a.aluno_id}`} className="font-semibold hover:underline">
                    {um(a.aluno as Rel<{ nome: string | null }>)?.nome ?? "Aluno"}
                  </Link>{" "}
                  · {a.tema}
                </span>
                <span className="text-[var(--text-secondary)]">
                  {a.data ? quandoCompleto(a.data) : ""}
                  {a.reposicao_de ? " · reposição" : ""}
                </span>
              </div>
              <details>
                <summary className="cursor-pointer text-xs font-semibold text-[var(--gold-text)]">Cancelar aula</summary>
                <form action={cancelarAulaProfessor} className="flex flex-wrap items-end gap-2 mt-2">
                  <input type="hidden" name="aula_id" value={a.id} />
                  <input name="motivo" required placeholder="Motivo" aria-label="Motivo do cancelamento" className={`${campo} flex-1 min-w-[200px]`} />
                  <SubmitButton className="h-10 px-4 rounded-xl border border-[var(--danger-text)] text-[var(--danger-text)] text-sm font-semibold" pendingText="Cancelando..." savedText="✓ Cancelada">
                    Cancelar e gerar crédito
                  </SubmitButton>
                </form>
              </details>
            </div>
          ))
        ) : (
          <p className="m-0 text-sm text-[var(--text-secondary)]">Nenhuma aula individual nos próximos 21 dias.</p>
        )}
      </section>

      <section className={card}>
        <h2 className={h2}>Avisos e cancelamentos</h2>
        <p className="m-0 text-sm text-[var(--text-secondary)]">
          Os últimos 45 dias.{admin ? " Em emergência, ou para liberar uma exceção ao limite do mês, converta a aula em reposição (com o motivo)." : ""}
        </p>
        {(canceladas ?? []).length ? (
          (canceladas ?? []).map((a) => {
            const cr = um(a.credito as Rel<{ status: string; validade: string }>);
            const c = a.cancelamento as Cancelamento | null;
            return (
              <div key={a.id} className="flex flex-col gap-1.5 py-2.5 border-t border-[var(--border-soft)] text-[14px]">
                <div className="flex flex-wrap justify-between gap-2">
                  <span>
                    <Link href={`/admin/alunos/${a.aluno_id}`} className="font-semibold hover:underline">
                      {um(a.aluno as Rel<{ nome: string | null }>)?.nome ?? "Aluno"}
                    </Link>{" "}
                    · {a.tema}
                  </span>
                  <span className="text-[var(--text-secondary)]">{a.data ? quandoCompleto(a.data) : ""}</span>
                </div>
                <span className="text-[13px]">
                  <strong>{c ? ROTULO_CANCELAMENTO[c] : "Desmarcada"}</strong>
                  {a.avisado_em ? ` · aviso ${quandoCompleto(a.avisado_em)}` : ""}
                  {cr ? ` · crédito ${(ROTULO_CREDITO[cr.status] ?? cr.status).toLowerCase()} (até ${cr.validade.split("-").reverse().join("/")})` : ""}
                </span>
                {a.motivo && <span className="text-[13px] text-[var(--text-secondary)]">Motivo: {a.motivo}</span>}
                {admin && (c === "sem_reposicao" || c === "sem_credito") && (
                  <form action={converterEmReposicao} className="flex flex-wrap items-end gap-2">
                    <input type="hidden" name="aula_id" value={a.id} />
                    <input name="motivo" required placeholder="Motivo da conversão" aria-label="Motivo da conversão" className={`${campo} flex-1 min-w-[200px]`} />
                    <SubmitButton className="h-10 px-4 rounded-xl border border-[var(--border-strong)] text-sm font-semibold" pendingText="Convertendo..." savedText="✓ Convertida">
                      Converter em reposição
                    </SubmitButton>
                  </form>
                )}
              </div>
            );
          })
        ) : (
          <p className="m-0 text-sm text-[var(--text-secondary)]">Nenhum aviso ou cancelamento.</p>
        )}
      </section>

      {admin && (
        <form action={salvarConfigReposicao} className={card}>
          <h2 className={h2}>Regras da escola</h2>
          <div className="flex flex-wrap items-end gap-3">
            <label className={rotulo}>
              Prazo de aviso (horas)
              <input type="number" name="prazo_horas" min={1} max={168} defaultValue={cfg.prazo_horas} className={`${campo} w-28`} />
            </label>
            <label className={rotulo}>
              Validade do crédito (dias)
              <input type="number" name="validade_dias" min={1} max={365} defaultValue={cfg.validade_dias} className={`${campo} w-28`} />
            </label>
            <label className={rotulo}>
              Limite/mês · plano de 4 encontros
              <input type="number" name="limite_4" min={0} max={10} defaultValue={cfg.limites["4"] ?? 1} className={`${campo} w-28`} />
            </label>
            <label className={rotulo}>
              Limite/mês · plano de 8 encontros
              <input type="number" name="limite_8" min={0} max={10} defaultValue={cfg.limites["8"] ?? 2} className={`${campo} w-28`} />
            </label>
            <label className={rotulo}>
              Limite/mês · outros planos
              <input type="number" name="limite_padrao" min={0} max={10} defaultValue={cfg.limites.padrao ?? 1} className={`${campo} w-28`} />
            </label>
          </div>
          <p className="m-0 text-xs text-[var(--text-secondary)]">
            O tamanho do plano (4 ou 8 encontros por mês) fica no plano do aluno, em Financeiro. Cancelamentos do professor não contam no limite.
          </p>
          <div>
            <SubmitButton className={botao}>Salvar regras</SubmitButton>
          </div>
        </form>
      )}
    </div>
  );
}
