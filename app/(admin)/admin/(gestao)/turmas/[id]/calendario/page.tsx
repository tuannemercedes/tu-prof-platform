import Link from "next/link";
import { notFound } from "next/navigation";
import { createClient } from "@/lib/supabase/server";
import SubmitButton from "@/components/submit-button";
import BotaoConfirmar from "@/components/botao-confirmar";
import { aberturaDaSemana, MESES_CONSULTA, SEMANA_FIM_SEMESTRAL } from "@/lib/portal-acesso";
import { excluirCoorte, salvarAcessoPortal, salvarCoorte } from "./actions";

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
  const [{ data: turma }, { data: coortes }, { data: membros }, { data: acessos }] = await Promise.all([
    supabase.from("turmas").select("id, nome").eq("id", id).single(),
    supabase.from("portal_coortes").select("id, nome, inicio").order("inicio"),
    supabase.from("turma_membros").select("aluno_id, profiles(nome)").eq("turma_id", id),
    supabase.from("portal_acessos").select("aluno_id, coorte_id, plano, liberar_ate, fim"),
  ]);
  if (!turma) notFound();

  const porAluno = new Map(((acessos ?? []) as Acesso[]).map((a) => [a.aluno_id, a]));
  const alunos = ((membros ?? []) as unknown as { aluno_id: string; profiles: { nome: string | null } | null }[])
    .map((m) => ({ id: m.aluno_id, nome: m.profiles?.nome ?? "Aluno", acesso: porAluno.get(m.aluno_id) }))
    .sort((a, b) => a.nome.localeCompare(b.nome));

  function situacao(a?: Acesso) {
    const c = (coortes ?? []).find((x) => x.id === a?.coorte_id);
    if (!a || !c) return "Sem turma: só o Átrio está aberto.";
    const teto = a.plano === "semestral" ? SEMANA_FIM_SEMESTRAL : 51;
    if (a.fim && hoje() > a.fim) return `Plano encerrado em ${dataBR(a.fim)}: consulta por ${MESES_CONSULTA} meses, missões fechadas.`;
    const s = Math.min(Math.max(semanaHoje(c.inicio), a.liberar_ate ?? 0), teto);
    if (s === 0) return `A turma começa em ${dataBR(c.inicio)}. Por enquanto, só o Átrio.`;
    return `Aberto até a semana ${s}${s < teto ? ` · a semana ${s + 1} abre em ${dataBR(aberturaDaSemana(c.inicio, s + 1))}` : ""}.`;
  }

  return (
    <div className="flex flex-col gap-8 max-w-5xl">
      <div className="flex flex-col gap-1.5">
        <Link href={`/admin/turmas?p=${turma.id}`} className="text-sm font-semibold text-[var(--gold-text)]">
          ← {turma.nome}
        </Link>
        <h1 className="m-0 font-serif font-semibold text-[38px] leading-[1.05]">Calendário e acesso</h1>
        <p className="m-0 text-[15px] text-[var(--text-secondary)] max-w-3xl">
          Cada semana abre na data da turma (a semana 1 abre no dia de início; a semana 2, sete dias depois…). As semanas passadas ficam abertas e as
          próximas aparecem com a data. O semestral vai até a semana {SEMANA_FIM_SEMESTRAL} (Marco II); o anual vai até o encerramento. Quando o plano
          termina, o que o aluno cursou fica para consulta por {MESES_CONSULTA} meses, com as missões fechadas; o histórico dele (entregas, Diário de
          Bordo, certificados) fica para sempre.
        </p>
      </div>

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
              <BotaoConfirmar className={botaoLinha} mensagem={`Excluir a turma ${c.nome}? Os alunos dela voltam a ver só o Átrio.`}>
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
    </div>
  );
}
