import TelaClube from "@/components/telas-aluno/clube";
import { visaoDoAlunoLogado } from "@/lib/visao";

export default async function AlunoClubePage() {
  return <TelaClube v={await visaoDoAlunoLogado()} />;
}
