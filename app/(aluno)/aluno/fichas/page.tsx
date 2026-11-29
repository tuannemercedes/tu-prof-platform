import { TelaFichas } from "@/components/telas-aluno/fichas";
import { visaoDoAlunoLogado } from "@/lib/visao";

export default async function FichasPage() {
  return <TelaFichas v={await visaoDoAlunoLogado()} />;
}
