import TelaTrilha from "@/components/telas-aluno/trilha";
import { visaoDoAlunoLogado } from "@/lib/visao";

export default async function TrilhaPage({ searchParams }: { searchParams: Promise<{ programa?: string }> }) {
  const { programa } = await searchParams;
  return <TelaTrilha v={await visaoDoAlunoLogado()} programa={programa} />;
}
