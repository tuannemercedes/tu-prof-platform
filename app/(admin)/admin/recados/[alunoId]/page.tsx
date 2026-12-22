import Link from "next/link";
import { notFound } from "next/navigation";
import { createClient } from "@/lib/supabase/server";
import { requireStaff } from "@/lib/dal";
import RecadosConversa from "@/components/recados-conversa";

export default async function RecadosDoAlunoPage({ params }: { params: Promise<{ alunoId: string }> }) {
  await requireStaff();
  const { alunoId } = await params;
  const supabase = await createClient();
  const { data: aluno } = await supabase.from("profiles").select("id, nome, email").eq("id", alunoId).maybeSingle();
  if (!aluno) notFound();
  const nome = aluno.nome || aluno.email;
  return (
    <div className="flex flex-col gap-5 max-w-2xl">
      <div className="flex flex-wrap gap-4 text-sm font-semibold text-[var(--gold-text)]">
        <Link href="/admin/recados">← Recados</Link>
        <Link href={`/admin/alunos/${alunoId}`}>Ficha de {nome.split(" ")[0]}</Link>
      </div>
      <h1 className="m-0 font-serif font-semibold text-[34px] leading-tight">Recados · {nome}</h1>
      <RecadosConversa alunoId={alunoId} ladoAluno={false} nomeAluno={nome} />
    </div>
  );
}
