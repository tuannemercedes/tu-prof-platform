import Link from "next/link";
import { createClient } from "@/lib/supabase/server";
import SubmitButton from "@/components/submit-button";
import BotaoConfirmar from "@/components/botao-confirmar";
import { getAcessoPortal } from "@/lib/portal-acesso";
import { salvarPonte, tirarDaPonte } from "./actions";

const campo = "h-[40px] rounded-[10px] border border-[var(--border-strong)] bg-[var(--surface)] px-3 text-[14px]";
const botaoLinha = "h-10 px-3.5 rounded-xl border border-[var(--border-strong)] text-sm font-medium hover:bg-[var(--surface-2)] whitespace-nowrap";
const curto = (titulo: string) => titulo.split(" · ")[0];
function dataBR(iso: string) {
  const [a, m, d] = iso.split("-");
  return `${d}/${m}/${a}`;
}

export default async function PontePage() {
  const supabase = await createClient();
  const [{ data: programas }, { data: ponte }] = await Promise.all([
    supabase.from("turmas").select("id, nome").in("nome", ["Espanhol Chave", "O Portal · Espanhol"]),
    supabase.from("ponte_alunos").select("aluno_id, inicio, meta_materia_id, observacoes, profiles(nome)").order("inicio"),
  ]);
  const chave = programas?.find((p) => p.nome === "Espanhol Chave");
  const portal = programas?.find((p) => p.nome === "O Portal · Espanhol");
  const [{ data: pms }, { data: membrosChave }, { data: membrosPortal }] = await Promise.all([
    supabase.from("programa_materias").select("materia_id, ordem, materias(titulo)").eq("turma_id", chave?.id ?? "").order("ordem"),
    supabase.from("turma_membros").select("aluno_id, profiles(nome)").eq("turma_id", chave?.id ?? ""),
    supabase.from("turma_membros").select("aluno_id").eq("turma_id", portal?.id ?? ""),
  ]);
  const modulos = (pms ?? []).map((p) => ({ id: p.materia_id as string, titulo: (p.materias as unknown as { titulo: string } | null)?.titulo ?? "Módulo" }));
  const noPortal = new Set((membrosPortal ?? []).map((m) => m.aluno_id as string));
  type Linha = { aluno_id: string; inicio: string; meta_materia_id: string | null; observacoes: string | null; profiles: { nome: string | null } | null };
  const linhas = (ponte ?? []) as unknown as Linha[];
  const naPonte = new Set(linhas.map((l) => l.aluno_id));
  const candidatos = ((membrosChave ?? []) as unknown as { aluno_id: string; profiles: { nome: string | null } | null }[])
    .filter((m) => !naPonte.has(m.aluno_id))
    .sort((a, b) => (a.profiles?.nome ?? "").localeCompare(b.profiles?.nome ?? ""));

  const acessos = await Promise.all(linhas.map((l) => getAcessoPortal(supabase, l.aluno_id)));
  const situacao = linhas.map((l, i) => {
    const a = acessos[i];
    const abertos = modulos.filter((m) => !a?.modulos.has(m.id));
    const atual = abertos[abertos.length - 1];
    const meta = modulos.find((m) => m.id === l.meta_materia_id);
    const pronto = !!meta && !!a?.concluidos.has(meta.id);
    return { atual, meta, pronto, portal: noPortal.has(l.aluno_id), feitos: modulos.filter((m) => a?.concluidos.has(m.id)).length };
  });

  return (
    <div className="flex flex-col gap-8 max-w-5xl">
      <div className="flex flex-col gap-1.5">
        <h1 className="m-0 font-serif font-semibold text-[38px] leading-[1.05]">A Ponte</h1>
        <p className="m-0 text-[15px] text-[var(--text-secondary)] max-w-3xl">
          Alunos do Espanhol Chave que estão se preparando para o Portal. Eles seguem a sequência do Chave: cada Checkpoint entregue abre o próximo
          módulo. Defina a meta (o módulo que precisa concluir) e acompanhe quem já está pronto. Quando entrar no Portal, lembre de abater os R$697 da
          Ponte na matrícula.
        </p>
      </div>

      <section className="flex flex-col gap-3">
        <h2 className="m-0 font-serif text-[24px] font-semibold">Alunos na Ponte</h2>
        {linhas.length === 0 && <p className="m-0 text-sm text-[var(--text-secondary)]">Ninguém na Ponte ainda.</p>}
        {linhas.map((l, i) => {
          const s = situacao[i];
          return (
            <div key={l.aluno_id} className="rounded-2xl border border-[var(--border)] bg-[var(--surface)] p-4 flex flex-col gap-3">
              <div className="flex flex-wrap items-center justify-between gap-2">
                <Link href={`/admin/alunos/${l.aluno_id}`} className="font-semibold hover:text-[var(--gold-text)]">
                  {l.profiles?.nome ?? "Aluno"}
                </Link>
                <span
                  className={`rounded-full px-3 py-1 text-xs font-semibold ${
                    s.portal
                      ? "bg-[var(--navy)] text-[var(--on-navy)]"
                      : s.pronto
                        ? "bg-[var(--success-bg)] text-[var(--success-text)]"
                        : "bg-[var(--surface-2)] text-[var(--text-secondary)]"
                  }`}
                >
                  {s.portal ? "Já no Portal · abater R$697" : s.pronto ? "Pronto para o Portal" : "Em andamento"}
                </span>
              </div>
              <p className="m-0 text-sm text-[var(--text-secondary)]">
                Na Ponte desde {dataBR(l.inicio)} · {s.feitos} {s.feitos === 1 ? "módulo concluído" : "módulos concluídos"} · está em{" "}
                <b className="text-[var(--text)]">{s.atual ? curto(s.atual.titulo) : "—"}</b>
                {s.meta ? <> · meta: concluir <b className="text-[var(--text)]">{curto(s.meta.titulo)}</b></> : " · sem meta definida"}
              </p>
              <form action={salvarPonte} className="flex flex-wrap items-end gap-2">
                <input type="hidden" name="aluno_id" value={l.aluno_id} />
                <label className="flex flex-col gap-1 text-[12px] font-semibold">
                  Meta
                  <select name="meta_materia_id" defaultValue={l.meta_materia_id ?? ""} className={campo}>
                    <option value="">Sem meta</option>
                    {modulos.map((m) => (
                      <option key={m.id} value={m.id}>
                        Concluir {m.titulo}
                      </option>
                    ))}
                  </select>
                </label>
                <label className="flex flex-col gap-1 text-[12px] font-semibold flex-1 min-w-[200px]">
                  Observações
                  <input name="observacoes" defaultValue={l.observacoes ?? ""} placeholder="Ex.: começa no Módulo 5 (liberado à mão)" className={campo} />
                </label>
                <SubmitButton className={botaoLinha}>Salvar</SubmitButton>
              </form>
              <form action={tirarDaPonte} className="self-end">
                <input type="hidden" name="aluno_id" value={l.aluno_id} />
                <BotaoConfirmar className="text-xs font-semibold text-[var(--text-secondary)] hover:text-[var(--danger-text)]" mensagem="Tirar este aluno da lista da Ponte? Ele continua no Espanhol Chave.">
                  Tirar da Ponte
                </BotaoConfirmar>
              </form>
            </div>
          );
        })}
      </section>

      <section className="flex flex-col gap-3">
        <h2 className="m-0 font-serif text-[24px] font-semibold">Colocar na Ponte</h2>
        <p className="m-0 text-sm text-[var(--text-secondary)]">
          Primeiro matricule a pessoa no Espanhol Chave (em Pessoas) e registre o plano &quot;A Ponte&quot; no Financeiro. Depois escolha aqui. Para ela
          começar mais adiante, libere os módulos à mão em{" "}
          {chave ? (
            <Link href={`/admin/turmas/${chave.id}/calendario`} className="font-semibold text-[var(--gold-text)]">
              Espanhol Chave → Acesso dos alunos
            </Link>
          ) : (
            "Acesso dos alunos"
          )}
          .
        </p>
        <form action={salvarPonte} className="flex flex-wrap items-end gap-2">
          <label className="flex flex-col gap-1 text-[12px] font-semibold">
            Aluno do Espanhol Chave
            <select name="aluno_id" required defaultValue="" className={campo}>
              <option value="" disabled>
                Escolha
              </option>
              {candidatos.map((c) => (
                <option key={c.aluno_id} value={c.aluno_id}>
                  {c.profiles?.nome ?? "Aluno"}
                </option>
              ))}
            </select>
          </label>
          <label className="flex flex-col gap-1 text-[12px] font-semibold">
            Meta
            <select name="meta_materia_id" defaultValue="" className={campo}>
              <option value="">Sem meta</option>
              {modulos.map((m) => (
                <option key={m.id} value={m.id}>
                  Concluir {m.titulo}
                </option>
              ))}
            </select>
          </label>
          <label className="flex flex-col gap-1 text-[12px] font-semibold">
            Início
            <input type="date" name="inicio" className={campo} />
          </label>
          <SubmitButton className={botaoLinha} pendingText="Salvando..." savedText="✓ Na Ponte">
            Colocar na Ponte
          </SubmitButton>
        </form>
      </section>
    </div>
  );
}
