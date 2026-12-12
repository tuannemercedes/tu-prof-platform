import Link from "next/link";
import { notFound } from "next/navigation";
import { requireStaff } from "@/lib/dal";
import { createClient } from "@/lib/supabase/server";
import { getRelatorioFinal, MARCOS } from "@/lib/relatorio-final";
import RelatorioFinalDoc from "@/components/relatorio-final-doc";
import { BotaoImprimir } from "@/components/relatorio-acoes";
import { salvarRelatorioFinal } from "@/app/relatorio-final-actions";

const rotulo = "flex flex-col gap-1.5 text-[13px] font-semibold";
const campo = "rounded-[10px] border border-[#c8c2b4] px-3 py-2 text-[15px] font-normal leading-relaxed bg-white";
const grupo = "flex flex-col gap-3 border-t border-[#e6dfcf] pt-4";
const titulo = "m-0 text-[11px] font-semibold uppercase tracking-[0.14em] text-[#8a6a1f]";

// Relatório final do O Portal · Inglês (equipe): escrever as partes, a Tuanne escreve a 8, publicar e salvar em PDF.
export default async function RelatorioFinalEquipe({ params, searchParams }: { params: Promise<{ id: string }>; searchParams: Promise<{ p?: string; en?: string }> }) {
  const eu = await requireStaff();
  const [{ id }, sp] = await Promise.all([params, searchParams]);
  const supabase = await createClient();
  let turmaId = sp.p ?? null;
  if (!turmaId) {
    const { data } = await supabase.from("turmas").select("id").eq("nome", "O Portal · Inglês").maybeSingle();
    turmaId = data?.id ?? null;
  }
  if (!turmaId) notFound();
  const r = await getRelatorioFinal(supabase, id, turmaId);
  if (!r.aluno || !r.turma) notFound();
  const d = r.dados;
  const publicado = r.relatorio?.publicado_em;
  const soEnglish = sp.en === "1";

  return (
    <div className="min-h-screen bg-[#f3efe6] print:bg-white text-[#0e1b33] px-4 py-6 print:p-0 flex flex-col gap-5">
      <style>{`@page { size: A4 portrait; margin: 0; }`}</style>
      <div className="print:hidden max-w-[820px] w-full mx-auto flex flex-col gap-4">
        <div className="flex flex-wrap items-center justify-between gap-3">
          <Link href={`/admin/alunos/${id}?aba=evolucao`} className="text-sm font-semibold text-[#8a6a1f]">
            ← Voltar para {r.aluno.nome}
          </Link>
          <div className="flex items-center gap-2">
            <Link href={soEnglish ? `?p=${turmaId}` : `?p=${turmaId}&en=1`} className="h-10 px-3.5 rounded-xl border border-[#c8a66b] text-sm font-semibold flex items-center">
              {soEnglish ? "Relatório completo" : "Só o English summary"}
            </Link>
            <BotaoImprimir />
          </div>
        </div>

        {!soEnglish && (
          <form action={salvarRelatorioFinal} className="bg-white rounded-2xl p-5 flex flex-col gap-4 shadow-[0_4px_16px_rgba(14,27,51,0.06)]">
            <input type="hidden" name="aluno_id" value={id} />
            <input type="hidden" name="turma_id" value={turmaId} />
            <p className="m-0 text-[14px] text-[#5b6372] leading-relaxed">
              Semana 51, junto com o certificado. Duas páginas em português e uma em inglês. Escreva a partir das gravações, das três fichas do
              checkpoint e das devolutivas: as notas da parte 4 vêm das fichas, nunca de memória. {publicado ? "Publicado: o aluno já vê em Evolução." : "Ainda não publicado."}
            </p>

            <div className={grupo}>
              <p className={titulo}>1 · Identificação</p>
              <div className="grid gap-3 sm:grid-cols-2">
                <label className={rotulo}>
                  Cargo e empresa (se o aluno autorizar)
                  <input name="cargo" defaultValue={d.cargo ?? ""} className={campo} />
                </label>
                <label className={rotulo}>
                  Área do kit
                  <input name="area" defaultValue={d.area ?? ""} placeholder="Tecnologia, marketing, logística, finanças…" className={campo} />
                </label>
              </div>
              <label className={rotulo}>
                Título do Crossing
                <input name="crossing" defaultValue={d.crossing ?? r.certificado?.travessia ?? ""} className={campo} />
              </label>
            </div>

            <div className={grupo}>
              <p className={titulo}>2 · Quem você é, nas duas línguas</p>
              <textarea name="quem_voce_e" rows={3} defaultValue={d.quem_voce_e ?? ""} placeholder="Três a quatro linhas: o espelho em português do Atrium × o Crossing." className={campo} />
            </div>

            <div className={grupo}>
              <p className={titulo}>3 · A linha das gravações</p>
              {MARCOS.map(([c, nome]) => (
                <label key={c} className={rotulo}>
                  {nome}
                  <input name={`g_${c}`} defaultValue={d.gravacoes?.[c] ?? ""} placeholder="Uma frase de observação" className={campo} />
                </label>
              ))}
            </div>

            <div className={grupo}>
              <p className={titulo}>4 · Cinco dimensões, início e fim</p>
              <p className="m-0 text-[13px] text-[#5b6372]">
                A tabela usa o primeiro e o último checkpoint de {r.turma.nome} {r.temCheckpoints ? "" : "(ainda não há ficha)"}.
              </p>
              <textarea name="dimensoes" rows={2} defaultValue={d.dimensoes ?? ""} placeholder="Comentário curto sobre a evolução" className={campo} />
            </div>

            <div className={grupo}>
              <p className={titulo}>5 · O que mudou no trabalho</p>
              <textarea name="mudou" rows={4} defaultValue={d.mudou ?? ""} placeholder={"Uma situação real por linha, com o mês. Ex.:\nMarço: passou a conduzir sozinha a call semanal com Amsterdã."} className={campo} />
            </div>

            <div className={grupo}>
              <p className={titulo}>6 · Pontos fortes</p>
              <textarea name="fortes" rows={2} defaultValue={d.fortes ?? ""} placeholder="Dois, um por linha, cada um com uma frase dele das gravações" className={campo} />
            </div>

            <div className={grupo}>
              <p className={titulo}>7 · Recomendações</p>
              <label className={rotulo}>
                Técnica
                <input name="rec_tecnica" defaultValue={d.rec_tecnica ?? ""} className={campo} />
              </label>
              <label className={rotulo}>
                Prática
                <input name="rec_pratica" defaultValue={d.rec_pratica ?? ""} className={campo} />
              </label>
              <label className={rotulo}>
                Carreira (se fizer sentido, o caminho de continuidade, como recomendação e não oferta)
                <input name="rec_carreira" defaultValue={d.rec_carreira ?? ""} className={campo} />
              </label>
            </div>

            <div className={grupo}>
              <p className={titulo}>8 · Mensagem da Tuanne (em português)</p>
              {eu.role === "admin" ? (
                <textarea
                  name="mensagem_tuanne"
                  rows={4}
                  defaultValue={r.relatorio?.mensagem_tuanne ?? ""}
                  placeholder="Três a cinco linhas, pessoal e específica, citando um momento do ano deste aluno. Nunca um texto igual para dois alunos."
                  className={campo}
                />
              ) : (
                <p className="m-0 text-[14px] text-[#5b6372]">
                  A Tuanne escreve esta parte. Conte a ela um momento do ano deste aluno.
                  {r.relatorio?.mensagem_tuanne ? " (Já escrita.)" : ""}
                </p>
              )}
            </div>

            <div className={grupo}>
              <p className={titulo}>English summary (partes 3 a 6, em inglês, sem notas)</p>
              <label className={rotulo}>
                Recorded milestones
                <textarea name="en_recordings" rows={3} defaultValue={d.en_recordings ?? ""} className={campo} />
              </label>
              <label className={rotulo}>
                Progress (no scores: describe what changed)
                <textarea name="en_progress" rows={3} defaultValue={d.en_progress ?? ""} className={campo} />
              </label>
              <label className={rotulo}>
                At work (one item per line)
                <textarea name="en_work" rows={3} defaultValue={d.en_work ?? ""} className={campo} />
              </label>
              <label className={rotulo}>
                Strengths
                <textarea name="en_strengths" rows={2} defaultValue={d.en_strengths ?? ""} className={campo} />
              </label>
              <label className={rotulo}>
                Assinatura (professor de inglês)
                <input name="professor" defaultValue={d.professor ?? ""} placeholder="Nome do professor" className={campo} />
              </label>
            </div>

            <div className="flex flex-wrap items-center gap-2 border-t border-[#e6dfcf] pt-4">
              <button type="submit" name="acao" value="salvar" className="h-11 px-4 rounded-xl border border-[#c8c2b4] text-sm font-semibold">
                Salvar rascunho
              </button>
              {publicado ? (
                <button type="submit" name="acao" value="despublicar" className="h-11 px-4 rounded-xl border border-[#c8c2b4] text-sm font-semibold">
                  Tirar do ar
                </button>
              ) : (
                <button type="submit" name="acao" value="publicar" className="h-11 px-4 rounded-xl bg-[#0e1b33] text-white text-sm font-semibold">
                  Salvar e publicar para o aluno
                </button>
              )}
            </div>
          </form>
        )}
      </div>
      <RelatorioFinalDoc r={r} partes={soEnglish ? "en" : "tudo"} />
    </div>
  );
}
