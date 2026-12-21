import Link from "next/link";
import { createClient } from "@/lib/supabase/server";
import { liberarAlunos, updateAlunoTurmas } from "./actions";
import AddAlunoForm from "@/components/add-aluno-form";
import ResetPasswordButton from "@/components/reset-password-button";
import SubmitButton from "@/components/submit-button";
import { rotuloIdioma } from "@/lib/programas";
import { getProfile } from "@/lib/dal";
import { getResumoEquipe } from "@/lib/equipe";
import AbasPrograma from "@/components/abas-programa";
import { ABA_TODOS, bateBusca, estaNaAba, montarAbas, type TurmaAba } from "@/lib/abas-programa";

type Pessoa = {
  id: string;
  nome: string | null;
  email: string;
  role: string;
  professor_id: string | null;
  liberado_em: string | null;
  turma_membros: { turma_id: string }[];
};

export default async function PessoasPage({ searchParams }: { searchParams: Promise<{ programa?: string; q?: string }> }) {
  const { programa = ABA_TODOS, q = "" } = await searchParams;
  const eu = await getProfile();
  const supabase = await createClient();

  if (eu?.role !== "admin") {
    const { alunos: todosMeus } = await getResumoEquipe(supabase, { soDe: eu!.id });
    const turmasVistas = new Map<string, TurmaAba>();
    todosMeus.forEach((a) => a.programas.forEach((t) => turmasVistas.set(t.id, t)));
    const abasProf = montarAbas(
      [...turmasVistas.values()],
      todosMeus.map((a) => a.programas),
    );
    const meus = todosMeus.filter((a) => estaNaAba(programa, a.programas) && bateBusca(q, a.nome, a.email));
    return (
      <div className="flex flex-col gap-6 max-w-3xl">
        <h1 className="m-0 font-serif font-semibold text-[40px] leading-[1.05]">Meus alunos</h1>
        {todosMeus.length > 0 && <AbasPrograma abas={abasProf} atual={programa} q={q} base="/admin/alunos" />}
        <div className="flex flex-col gap-3">
          {meus.length ? (
            meus.map((a) => (
              <Link
                key={a.id}
                href={`/admin/alunos/${a.id}`}
                className="bg-[var(--surface)] border border-[var(--border)] rounded-2xl p-4 flex items-center justify-between gap-4"
              >
                <span className="flex flex-col gap-0.5">
                  <span className="text-[15px] font-semibold">{a.nome}</span>
                  <span className="text-[13px] text-[var(--text-secondary)]">{a.programas.map((p) => p.nome).join(", ") || "Sem programa"}</span>
                </span>
                <span className="text-[13px] font-semibold text-[var(--gold-text)]">Abrir ficha →</span>
              </Link>
            ))
          ) : (
            <p className="text-sm text-[var(--text-secondary)]">{todosMeus.length ? "Nenhum aluno encontrado." : "Nenhum aluno com você ainda."}</p>
          )}
        </div>
      </div>
    );
  }

  const [{ data: pessoas }, { data: turmas }] = await Promise.all([
    supabase
      .from("profiles")
      .select("id, nome, email, role, professor_id, liberado_em, turma_membros(turma_id)")
      .in("role", ["aluno", "professor"])
      .order("nome"),
    supabase.from("turmas").select("id, nome, idioma, empresa_id").order("ordem").order("nome"),
  ]);

  const lista = (pessoas ?? []) as Pessoa[];
  const professores = lista.filter((p) => p.role === "professor");
  const alunos = lista.filter((p) => p.role === "aluno");
  const turmaPorId = new Map((turmas ?? []).map((t) => [t.id, t as TurmaAba]));
  const turmasDe = (a: Pessoa) => a.turma_membros.map((m) => turmaPorId.get(m.turma_id)).filter((t): t is TurmaAba => !!t);
  const abas = montarAbas(turmas ?? [], alunos.map(turmasDe));
  const alunosVistos = alunos.filter((a) => estaNaAba(programa, turmasDe(a)) && bateBusca(q, a.nome, a.email));
  // Os de demonstração (.invalid) não entram no "Liberar todos".
  const emMontagem = alunos.filter((a) => !a.liberado_em && !a.email.endsWith(".invalid"));
  const nomeProfessor = new Map(professores.map((p) => [p.id, p.nome || p.email]));

  return (
    <div className="space-y-8 max-w-3xl">
      <div id="adicionar">
        <h1 className="m-0 font-serif font-semibold text-[40px] leading-[1.05]">Pessoas</h1>
        <p className="text-sm text-[var(--text-secondary)]">
          Alunos e professores da Tu Prof. Aluno novo entra “em montagem”: você organiza tudo e só depois libera o acesso, que envia as boas-vindas com login e
          senha. O professor vê só os alunos que estão com ele.
        </p>
      </div>

      <AddAlunoForm turmas={turmas ?? []} professores={professores} />

      <section className="space-y-2">
        <h2 className="m-0 font-serif font-semibold text-[26px]">Professores ({professores.length})</h2>
        <ul className="divide-y divide-[var(--border)] border border-[var(--border)] rounded-[18px] bg-[var(--surface)]">
          {professores.length ? (
            professores.map((prof) => {
              const qtd = alunos.filter((a) => a.professor_id === prof.id).length;
              return (
                <li key={prof.id} className="p-4 flex items-center justify-between gap-4">
                  <div>
                    <p className="text-sm font-medium">{prof.nome || prof.email}</p>
                    <p className="text-xs text-[var(--text-secondary)]">
                      {prof.email} · {qtd} aluno(s)
                    </p>
                  </div>
                  <ResetPasswordButton alunoId={prof.id} />
                </li>
              );
            })
          ) : (
            <li className="p-4 text-sm text-[var(--text-secondary)]">
              Nenhum professor ainda. Adicione pelo formulário acima, escolhendo &quot;Professor&quot;.
            </li>
          )}
        </ul>
      </section>

      <section className="space-y-2">
        <h2 id="alunos" className="m-0 font-serif font-semibold text-[26px]">
          Alunos ({alunos.length})
        </h2>
        <AbasPrograma abas={abas} atual={programa} q={q} base="/admin/alunos" />
        {emMontagem.length > 0 && (
          <form
            action={liberarAlunos}
            className="rounded-[18px] border border-[var(--gold)] bg-[var(--warning-bg)] p-4 flex flex-wrap items-center gap-3 justify-between"
          >
            <p className="m-0 text-sm flex-1 min-w-[220px]">
              <b>
                {emMontagem.length} {emMontagem.length === 1 ? "aluno em montagem" : "alunos em montagem"}
              </b>
              : não recebem nenhum e-mail. Quando a plataforma estiver pronta, libere para enviar as boas-vindas (com uma senha nova) e ligar os avisos.
            </p>
            {emMontagem.map((a) => (
              <input key={a.id} type="hidden" name="aluno_id" value={a.id} />
            ))}
            <SubmitButton
              className="h-10 px-4 rounded-xl bg-[var(--accent)] text-[var(--accent-contrast)] text-sm font-semibold"
              pendingText="Liberando..."
              savedText="✓ Liberados"
            >
              Liberar todos
            </SubmitButton>
          </form>
        )}
        <ul className="divide-y divide-[var(--border)] border border-[var(--border)] rounded-[18px] bg-[var(--surface)]">
          {alunosVistos.length ? (
            alunosVistos.map((aluno) => {
              const turmaIdsDoAluno = new Set(aluno.turma_membros.map((t) => t.turma_id));
              return (
                <li key={aluno.id} className="p-4 space-y-3">
                  <div className="flex items-center justify-between gap-4">
                    <div>
                      <Link href={`/admin/alunos/${aluno.id}`} className="text-[15px] font-semibold">
                        {aluno.nome || aluno.email}
                      </Link>
                      {!aluno.liberado_em && (
                        <span className="ml-2 text-[11px] font-semibold uppercase tracking-wide rounded-md px-2 py-0.5 bg-[var(--warning-bg)] text-[var(--gold-text)]">
                          Em montagem
                        </span>
                      )}
                      <p className="text-xs text-[var(--text-secondary)]">
                        {aluno.email} · Professor: {aluno.professor_id ? (nomeProfessor.get(aluno.professor_id) ?? "—") : "você"}
                      </p>
                      <div className="flex flex-wrap gap-2 mt-2">
                        <Link
                          href={`/admin/alunos/${aluno.id}`}
                          className="text-xs font-semibold rounded-md bg-[var(--accent)] text-[var(--accent-contrast)] px-2.5 py-1"
                        >
                          Abrir ficha
                        </Link>
                        <Link
                          href={`/admin/alunos/${aluno.id}/conteudos`}
                          className="text-xs font-medium rounded-md border border-[var(--border-strong)] px-2.5 py-1 hover:bg-[var(--surface-2)]"
                        >
                          Conteúdos
                        </Link>
                        <Link
                          href={`/previa/${aluno.id}`}
                          className="text-xs font-medium rounded-md border border-[var(--border-strong)] px-2.5 py-1 hover:bg-[var(--surface-2)]"
                        >
                          Ver como aluno
                        </Link>
                      </div>
                    </div>
                    <ResetPasswordButton alunoId={aluno.id} />
                  </div>
                  <form action={updateAlunoTurmas} className="space-y-2">
                    <input type="hidden" name="aluno_id" value={aluno.id} />
                    <div className="flex flex-wrap items-center gap-3">
                      <span className="text-xs text-[var(--text-secondary)]">Programas:</span>
                      {turmas?.map((turma) => (
                        <label key={turma.id} className="flex items-center gap-1.5 text-xs">
                          <input type="checkbox" name="turmas" value={turma.id} defaultChecked={turmaIdsDoAluno.has(turma.id)} />
                          {turma.nome}
                          <span className="text-[var(--text-faint)]">· {rotuloIdioma(turma.idioma)}</span>
                        </label>
                      ))}
                    </div>
                    <div className="flex flex-wrap items-center gap-3">
                      <label className="flex items-center gap-2 text-xs">
                        <span className="text-[var(--text-secondary)]">Professor:</span>
                        <select
                          name="professor_id"
                          defaultValue={aluno.professor_id ?? ""}
                          className="bg-[var(--surface)] rounded-md border border-[var(--border-strong)] px-2 py-1 text-xs"
                        >
                          <option value="">Você</option>
                          {professores.map((p) => (
                            <option key={p.id} value={p.id}>
                              {p.nome || p.email}
                            </option>
                          ))}
                        </select>
                      </label>
                      <SubmitButton className="text-xs rounded-md border border-[var(--border-strong)] px-3 py-1 hover:bg-[var(--surface-2)] whitespace-nowrap">
                        Salvar
                      </SubmitButton>
                    </div>
                  </form>
                </li>
              );
            })
          ) : (
            <li className="p-4 text-sm text-[var(--text-secondary)]">{alunos.length ? "Nenhum aluno encontrado." : "Nenhum aluno ainda."}</li>
          )}
        </ul>
      </section>
    </div>
  );
}
