import { createClient } from "@/lib/supabase/server";
import { quandoCompleto } from "@/lib/datas";
import RecadoForm from "@/components/recado-form";

type Recado = { id: string; autor_id: string; autor_nome: string | null; texto: string; criado_em: string; lido_em: string | null };

// A conversa de um aluno com a equipe. `ladoAluno`: quem está olhando é o aluno.
// Abrir a conversa marca como lidas as mensagens do outro lado (menos na prévia).
export default async function RecadosConversa({
  alunoId,
  ladoAluno,
  previa = false,
  nomeAluno,
}: {
  alunoId: string;
  ladoAluno: boolean;
  previa?: boolean;
  nomeAluno: string;
}) {
  const supabase = await createClient();
  const { data } = await supabase
    .from("recados")
    .select("id, autor_id, autor_nome, texto, criado_em, lido_em")
    .eq("aluno_id", alunoId)
    .order("criado_em")
    .limit(300);
  const lista = (data ?? []) as Recado[];
  if (!previa && lista.some((r) => !r.lido_em && (r.autor_id === alunoId) !== ladoAluno)) {
    await supabase.rpc("marcar_recados_lidos", { p_aluno: alunoId });
  }

  return (
    <div className="flex flex-col gap-4">
      {lista.length ? (
        <ol className="m-0 p-0 list-none flex flex-col gap-3" aria-label="Conversa">
          {lista.map((r) => {
            const doAluno = r.autor_id === alunoId;
            const meu = doAluno === ladoAluno;
            return (
              <li key={r.id} className={`flex flex-col max-w-[85%] gap-1 ${meu ? "self-end items-end" : "self-start items-start"}`}>
                <span className="text-xs text-[var(--text-secondary)]">
                  {doAluno ? (ladoAluno ? "Você" : nomeAluno) : r.autor_nome || "Tu Prof"} · {quandoCompleto(r.criado_em)}
                </span>
                <p
                  className={`m-0 whitespace-pre-line text-[15px] leading-normal px-4 py-2.5 rounded-2xl border ${
                    meu ? "bg-[var(--accent)] text-[var(--accent-contrast)] border-[var(--accent)]" : "bg-[var(--surface)] border-[var(--border)]"
                  }`}
                >
                  {r.texto}
                </p>
                {meu && r.lido_em && <span className="text-[11px] text-[var(--text-faint)]">Lido</span>}
              </li>
            );
          })}
        </ol>
      ) : (
        <p className="m-0 bg-[var(--surface)] border border-[var(--border)] rounded-[18px] p-5 text-[15px] text-[var(--text-secondary)]">
          {ladoAluno ? "Nenhum recado ainda. Escreva quando precisar falar com o seu professor." : "Nenhum recado ainda."}
        </p>
      )}
      {previa ? (
        <p className="m-0 text-sm text-[var(--text-secondary)]">Na prévia não dá para enviar recados.</p>
      ) : (
        <RecadoForm alunoId={alunoId} placeholder={ladoAluno ? "Escreva o seu recado..." : `Responder para ${nomeAluno.split(" ")[0]}...`} />
      )}
    </div>
  );
}
