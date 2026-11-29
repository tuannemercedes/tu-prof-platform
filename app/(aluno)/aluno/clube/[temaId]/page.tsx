import { TelaClubeFicha } from "@/components/telas-aluno/clube";
import { visaoDoAlunoLogado } from "@/lib/visao";

export default async function ClubeFichaPage({ params }: { params: Promise<{ temaId: string }> }) {
  const { temaId } = await params;
  return <TelaClubeFicha v={await visaoDoAlunoLogado()} id={temaId} />;
}
