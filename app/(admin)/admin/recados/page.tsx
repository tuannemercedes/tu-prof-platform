import Link from "next/link";
import { createClient } from "@/lib/supabase/server";
import { requireStaff } from "@/lib/dal";
import { quandoCompleto } from "@/lib/datas";

type Linha = {
  aluno_id: string;
  autor_id: string;
  texto: string;
  criado_em: string;
  lido_em: string | null;
  aluno: { nome: string | null; email: string } | null;
};

// Caixa de recados da equipe: uma conversa por aluno. A RLS mostra ao professor só os alunos dele.
export default async function RecadosEquipePage() {
  const eu = await requireStaff();
  const supabase = await createClient();
  const { data } = await supabase
    .from("recados")
    .select("aluno_id, autor_id, texto, criado_em, lido_em, aluno:profiles!recados_aluno_id_fkey(nome, email)")
    .order("criado_em", { ascending: false })
    .limit(500);
  const conversas = new Map<string, { ultima: Linha; naoLidas: number }>();
  for (const r of (data ?? []) as unknown as Linha[]) {
    const c = conversas.get(r.aluno_id);
    const naoLida = r.autor_id === r.aluno_id && !r.lido_em ? 1 : 0;
    if (c) c.naoLidas += naoLida;
    else conversas.set(r.aluno_id, { ultima: r, naoLidas: naoLida });
  }
  const lista = [...conversas.values()];
  const esperando = lista.filter((c) => c.ultima.autor_id === c.ultima.aluno_id);

  return (
    <div className="flex flex-col gap-6 max-w-3xl">
      <div>
        <h1 className="m-0 font-serif font-semibold text-[40px] leading-[1.05]">Recados</h1>
        <p className="text-sm text-[var(--text-secondary)]">
          {eu.role === "admin"
            ? "As conversas de todos os alunos com a equipe. O professor responsável recebe cada recado por e-mail; os alunos sem professor, você."
            : "As conversas dos seus alunos com você. Cada recado novo chega também por e-mail. Combinado da escola: responder em até 24 horas, em dias úteis."}
          {esperando.length > 0 && ` ${esperando.length} ${esperando.length === 1 ? "conversa espera" : "conversas esperam"} resposta.`}
        </p>
      </div>
      <ul className="m-0 p-0 list-none rounded-[18px] border border-[var(--border)] bg-[var(--surface)] divide-y divide-[var(--border-soft)]">
        {lista.length ? (
          lista.map(({ ultima: u, naoLidas }) => {
            const doAluno = u.autor_id === u.aluno_id;
            return (
              <li key={u.aluno_id}>
                <Link href={`/admin/recados/${u.aluno_id}`} className="flex flex-col gap-0.5 p-4 hover:bg-[var(--surface-2)]">
                  <span className="flex items-center justify-between gap-3">
                    <span className="text-[15px] font-semibold">{u.aluno?.nome || u.aluno?.email || "Aluno"}</span>
                    <span className="text-xs text-[var(--text-secondary)]">{quandoCompleto(u.criado_em)}</span>
                  </span>
                  <span className="text-[14px] text-[var(--text-secondary)] line-clamp-1">
                    {doAluno ? "" : "Você/equipe: "}
                    {u.texto}
                  </span>
                  {doAluno && (
                    <span className="text-xs font-semibold text-[var(--danger-text)]">
                      Espera resposta{naoLidas ? ` · ${naoLidas} ${naoLidas === 1 ? "nova" : "novas"}` : ""}
                    </span>
                  )}
                </Link>
              </li>
            );
          })
        ) : (
          <li className="p-4 text-sm text-[var(--text-secondary)]">Nenhum recado ainda.</li>
        )}
      </ul>
    </div>
  );
}
