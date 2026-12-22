import TelaRecados from "@/components/telas-aluno/recados";
import { visaoDoAlunoLogado } from "@/lib/visao";

export default async function RecadosPage() {
  return <TelaRecados v={await visaoDoAlunoLogado()} />;
}
