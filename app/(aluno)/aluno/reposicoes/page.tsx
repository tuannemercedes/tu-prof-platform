import TelaReposicoes from "@/components/telas-aluno/reposicoes";
import { visaoDoAlunoLogado } from "@/lib/visao";

export default async function ReposicoesPage() {
  return <TelaReposicoes v={await visaoDoAlunoLogado()} />;
}
