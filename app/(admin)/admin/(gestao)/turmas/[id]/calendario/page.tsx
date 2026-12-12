import Link from "next/link";
import { notFound } from "next/navigation";
import { createClient } from "@/lib/supabase/server";
import SubmitButton from "@/components/submit-button";
import BotaoConfirmar from "@/components/botao-confirmar";
import { aberturaDaSemana, getAcessoPortal, MESES_CONSULTA, SEMANA_FIM_SEMESTRAL } from "@/lib/portal-acesso";
import { alternarLiberacaoModulo, excluirCoorte, salvarAcessoPortal, salvarCoorte } from "./actions";

const campo = "h-[40px] rounded-[10px] border border-[var(--border-strong)] bg-[var(--surface)] px-3 text-[14px]";
const botaoLinha = "h-10 px-3.5 rounded-xl border border-[var(--border-strong)] text-sm font-medium hover:bg-[var(--surface-2)] whitespace-nowrap";
const DIA = 86_400_000;

function hoje() {
  return new Intl.DateTimeFormat("en-CA", { timeZone: "America/Bahia" }).format(new Date());
}
function dataBR(iso: string) {
  const [a, m, d] = iso.split("-");
  return `${d}/${m}/${a}`;
}
function semanaHoje(inicio: string) {
  const h = hoje();
  return h < inicio ? 0 : Math.floor((Date.parse(h) - Date.parse(inicio)) / DIA / 7) + 1;
}

type Acesso = { aluno_id: string; coorte_id: string | null; plano: string; liberar_ate: number | null; fim: string | null };

export default async function CalendarioPortalPage({ params }: { params: Promise<{ id: string }> }) {
  const { id } = await params;
  const supabase = await createClient();
  const [{ data: turma }, { data: coortes }, { data: membros }, { data: acessos }, { data: pms }, { data: manuais }] = await Promise.all([
    supabase.from("turmas").select("id, nome, sequencial").eq("id", id).single(),
    supabase.from("portal_coortes").select("id, nome, inicio").order("inicio"),
    supabase.from("turma_membros").select("aluno_id, profiles(nome)").eq("turma_id", id),
    supabase.from("portal_acessos").select("aluno_id, coorte_id, plano, liberar_ate, fim"),
    supabase.from("programa_materias").select("materia_id, ordem, materias(titulo)").eq("turma_id", id).order("ordem"),
    supabase.from("modulo_liberacoes").select("aluno_id, materia_id"),
  ]);
  if (!turma) notFound();
  const modulosPrograma = (pms ?? []).map((p) => ({ id: p.materia_id as string, titulo: (p.materias as unknown as { titulo: string } | null)?.titulo ?? "Módulo" }));
  const { data: fasesCal } = modulosPrograma.length
    ? await supabase.from("fases").select("id").in("materia_id", modulosPrograma.map((m) => m.id)).not("semana", "is", null).limit(1)
    : { data: [] };
  const temCalendario = !!fasesCal?.length;
  const manual = new Set((manuais ?? []).map((m) => `${m.aluno_id}:${m.materia_id}`));

  const sequenciaPorAluno = new Map<string, Map<string, unknown>>();
  if (turma.sequencial) {
    const ids = ((membros ?? []) as { aluno_id: string }[]).map((m) => m.aluno_id);
    const res = await Promise.all(ids.map((a) => getAcessoPortal(supabase, a)));
    ids.forEach((a, i) => sequenciaPorAluno.set(a, res[i]?.modulos ?? new Map()));
  }
  const porAluno = new Map(((acessos ?? []) as Acesso[]).map((a) => [a.aluno_id, a]));
  const alunos = ((membros ?? []) as unknown as { aluno_id: string; profiles: { nome: string | null } | null }[])
    .map((m) => ({ id: m.aluno_id, nome: m.profiles?.nome ?? "Aluno", acesso: porAluno.get(m.aluno_id) }))
    .sort((a, b) => a.nome.localeCompare(b.nome));

  // O Portal · Inglês chama o Átrio de The Atrium.
  const atrio = /ingl[eê]s/i.test(turma.nome) ? "The Atrium" : "o Átrio";
  function situacao(a?: Acesso) {
    const c = (coortes ?? []).find((x) => x.id === a?.coorte_id);
    if (!a || !c) return `Sem turma: só ${atrio} está aberto.`;
    const teto = a.plano === "semestral" ? SEMANA_FIM_SEMESTRAL : 51;
    if (a.fim && hoje() > a.fim) return `Plano encerrado em ${dataBR(a.fim)}: consulta por ${MESES_CONSULTA} meses, missões fechadas.`;
    const s = Math.min(Math.max(semanaHoje(c.inicio), a.liberar_ate ?? 0), teto);
    if (s === 0) return `A turma começa em ${dataBR(c.inicio)}. Por enquanto, só ${atrio}.`;
    return `Aberto até a semana ${s}${s < teto ? ` · a semana ${s + 1} abre em ${dataBR(aberturaDaSemana(c.inicio, s + 1))}` : ""}.`;
  }

  return (
    <div className="flex flex-col gap-8 max-w-5xl">
      <div className="flex flex-col gap-1.5">
        <Link href={`/admin/turmas?p=${turma.id}`} className="text-sm font-semibold text-[var(--gold-text)]">
          ← {turma.nome}
        </Link>
        <h1 className="m-0 font-serif font-semibold text-[38px] leading-[1.05]">{temCalendario ? "Calendário e acesso" : "Acesso dos alunos"}</h1>
        {temCalendario && <p className="m-0 text-[15px] text-[var(--text-secondary)] max-w-3xl">
          Cada semana abre na data da turma (a semana 1 abre no dia de início; a semana 2, sete dias depois…). As semanas passadas ficam abertas e as
          próximas aparecem com a data. O semestral vai até a semana {SEMANA_FIM_SEMESTRAL} (Marco II); o anual vai até o encerramento. Quando o plano
          termina, o que o aluno cursou fica para consulta por {MESES_CONSULTA} meses, com as missões fechadas; o histórico dele (entregas, Diário de
          Bordo, certificados) fica para sempre.
        </p>}
      </div>

      {turma.sequencial && (
        <section className="flex flex-col gap-3">
          <h2 className="m-0 font-serif text-[24px] font-semibold">Módulos em sequência</h2>
          <p className="m-0 text-sm text-[var(--text-secondary)] max-w-3xl">
            O primeiro módulo está sempre aberto. Cada um dos seguintes abre quando o aluno entrega a missão que fecha o anterior (o Checkpoint; no
            &quot;Comece aqui&quot;, as gravações). Marcar como concluída não basta: precisa da entrega. Para uma exceção, libere o módulo à mão. Quem recebe este programa por estar em outro que o inclui (ex.: mentoria) tem tudo aberto.
          </p>
          {alunos.map((a) => {
            const travas = sequenciaPorAluno.get(a.id) ?? new Map();
            return (
              <div key={a.id} className="rounded-2xl border border-[var(--border)] bg-[var(--surface)] p-4 flex flex-col gap-3">
                <span className="font-semibold">{a.nome}</span>
                <div className="flex flex-wrap gap-2">
                  {modulosPrograma.map((m, i) => {
                    const aMao = manual.has(`${a.id}:${m.id}`);
                    const fechado = travas.has(m.id);
                    return (
                      <form key={m.id} action={alternarLiberacaoModulo}>
                        <input type="hidden" name="turma_id" value={turma.id} />
                        <input type="hidden" name="aluno_id" value={a.id} />
                        <input type="hidden" name="materia_id" value={m.id} />
                        <input type="hidden" name="liberar" value={aMao ? "0" : "1"} />
                        <button
                          type="submit"
                          disabled={i === 0}
                          title={i === 0 ? "Sempre aberto" : aMao ? "Liberado à mão: clique para voltar à sequência" : fechado ? "Fechado: clique para liberar" : "Aberto pela sequência: clique para garantir a liberação"}
                          className={`h-9 px-3 rounded-full text-xs font-semibold border ${
                            fechado
                              ? "border-[var(--border-strong)] text-[var(--text-secondary)]"
                              : "border-transparent bg-[var(--success-bg)] text-[var(--success-text)]"
                          }`}
                        >
                          {fechado ? "🔒 " : "✓ "}
                          {m.titulo.split(" · ")[0]}
                          {aMao ? " · à mão" : ""}
                        </button>
                      </form>
                    );
                  })}
                </div>
              </div>
            );
          })}
        </section>
      )}

      {temCalendario && <>
      <section className="flex flex-col gap-3">
        <h2 className="m-0 font-serif text-[24px] font-semibold">Turmas</h2>
        <p className="m-0 text-sm text-[var(--text-secondary)]">O início é a segunda-feira em que a semana 1 abre (a semana anterior ao primeiro encontro).</p>
        {(coortes ?? []).map((c) => (
          <div key={c.id} className="flex flex-wrap items-center gap-2">
            <form action={salvarCoorte} className="flex flex-wrap items-center gap-2">
              <input type="hidden" name="turma_id" value={turma.id} />
              <input type="hidden" name="id" value={c.id} />
              <input name="nome" defaultValue={c.nome} required aria-label="Nome da turma" className={campo} />
              <input type="date" name="inicio" defaultValue={c.inicio} required aria-label="Início" className={campo} />
              <span className="text-[13px] text-[var(--text-secondary)]">semana {semanaHoje(c.inicio)} hoje</span>
              <SubmitButton className={botaoLinha}>Salvar</SubmitButton>
            </form>
            <form action={excluirCoorte}>
              <input type="hidden" name="turma_id" value={turma.id} />
              <input type="hidden" name="id" value={c.id} />
              <BotaoConfirmar className={botaoLinha} mensagem={`Excluir a turma ${c.nome}? Os alunos dela voltam a ver só ${atrio}.`}>
                Excluir
              </BotaoConfirmar>
            </form>
          </div>
        ))}
        <form action={salvarCoorte} className="flex flex-wrap items-center gap-2">
          <input type="hidden" name="turma_id" value={turma.id} />
          <input name="nome" required placeholder="Ex.: Turma Março 2027" aria-label="Nome da nova turma" className={campo} />
          <input type="date" name="inicio" required aria-label="Início" className={campo} />
          <SubmitButton className={botaoLinha} pendingText="Criando..." savedText="✓ Criada">
            Nova turma
          </SubmitButton>
        </form>
      </section>

      <section className="flex flex-col gap-3">
        <h2 className="m-0 font-serif text-[24px] font-semibold">Alunos</h2>
        {alunos.length === 0 && <p className="m-0 text-sm text-[var(--text-secondary)]">Nenhum aluno matriculado neste programa.</p>}
        {alunos.map((a) => (
          <form
            key={a.id}
            action={salvarAcessoPortal}
            className="rounded-2xl border border-[var(--border)] bg-[var(--surface)] p-4 flex flex-col gap-3"
          >
            <input type="hidden" name="turma_id" value={turma.id} />
            <input type="hidden" name="aluno_id" value={a.id} />
            <div className="flex flex-wrap items-baseline justify-between gap-2">
              <span className="font-semibold">{a.nome}</span>
              <span className="text-[13px] text-[var(--text-secondary)]">{situacao(a.acesso)}</span>
            </div>
            <div className="flex flex-wrap items-end gap-3">
              <label className="flex flex-col gap-1 text-[12px] font-semibold">
                Turma
                <select name="coorte_id" defaultValue={a.acesso?.coorte_id ?? ""} className={campo}>
                  <option value="">Sem turma</option>
                  {(coortes ?? []).map((c) => (
                    <option key={c.id} value={c.id}>
                      {c.nome}
                    </option>
                  ))}
                </select>
              </label>
              <label className="flex flex-col gap-1 text-[12px] font-semibold">
                Plano
                <select name="plano" defaultValue={a.acesso?.plano ?? "anual"} className={campo}>
                  <option value="semestral">Semestral (até a semana {SEMANA_FIM_SEMESTRAL})</option>
                  <option value="anual">Anual (tudo)</option>
                </select>
              </label>
              <label className="flex flex-col gap-1 text-[12px] font-semibold">
                Liberar antes, até a semana
                <input type="number" name="liberar_ate" min={1} max={51} defaultValue={a.acesso?.liberar_ate ?? ""} placeholder="—" className={`${campo} w-24`} />
              </label>
              <label className="flex flex-col gap-1 text-[12px] font-semibold">
                Fim do plano
                <input type="date" name="fim" defaultValue={a.acesso?.fim ?? ""} className={campo} />
              </label>
              <SubmitButton className={botaoLinha}>Salvar</SubmitButton>
            </div>
          </form>
        ))}
      </section>
      </>}
    </div>
  );
}
