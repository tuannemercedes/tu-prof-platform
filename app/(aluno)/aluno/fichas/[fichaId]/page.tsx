import { TelaFicha } from "@/components/telas-aluno/fichas";
import { visaoDoAlunoLogado } from "@/lib/visao";

export default async function FichaPage({ params }: { params: Promise<{ fichaId: string }> }) {
  const { fichaId } = await params;
  return <TelaFicha v={await visaoDoAlunoLogado()} id={fichaId} />;
}
