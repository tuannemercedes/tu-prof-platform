import { Suspense } from "react";
import { requireAluno, getUser } from "@/lib/dal";
import AlunoNav from "@/components/aluno-nav";
import BarraVoltar from "@/components/barra-voltar";
import { createClient } from "@/lib/supabase/server";
import { getNovidadesParaAluno, getPendenciasDoAluno } from "@/lib/notificacoes";
import { getIdiomaDoAluno } from "@/lib/idioma";
import { getSelosNaoVistos } from "@/lib/selos";
import ComemoracaoSelo from "@/components/comemoracao-selo";
import { temUzus } from "@/lib/uzus";
import { getClubeAcessoParaAluno } from "@/lib/clube";
import { ehMentorado } from "@/lib/mentoria";

export default async function AlunoLayout({ children }: { children: React.ReactNode }) {
  const profile = await requireAluno();
  const user = await getUser();

  const supabase = await createClient();
  const [{ data: config }, novidades, pendencias, idioma, selosNovos, uzus, temClube] = await Promise.all([
    supabase.from("configuracoes").select("chave, valor"),
    getNovidadesParaAluno(supabase, user!.id, profile.ultimo_acesso_novidades),
    getPendenciasDoAluno(supabase, user!.id),
    getIdiomaDoAluno(supabase, user!.id),
    getSelosNaoVistos(supabase, user!.id),
    temUzus(supabase, user!.id),
    getClubeAcessoParaAluno(supabase, user!.id),
  ]);

  const mentoria = await ehMentorado(supabase, user!.id, idioma.atual);
  const valor = (chave: string) => config?.find((c) => c.chave === chave)?.valor;
  const primeiroNome = (profile.apelido || profile.nome || profile.email).split(" ")[0];

  return (
    <div className="min-h-screen flex flex-col sm:flex-row">
      <AlunoNav
        nome={primeiroNome}
        foto={profile.foto_url}
        nomeCompleto={profile.nome || profile.email}
        idioma={idioma}
        novidades={novidades}
        pendencias={pendencias}
        appUrl={uzus ? valor("app_treino_url") : undefined}
        temClube={temClube}
        mentoria={mentoria}
        appLabel={valor("app_treino_label")}
        contatoUrl={valor("contato_url")}
        contatoLabel={valor("contato_label")}
      />
      <main className="flex-1 min-w-0 px-4 sm:px-10 pt-6 sm:pt-10 pb-28 sm:pb-12">
        <Suspense>
          <BarraVoltar base={"/aluno"} />
        </Suspense>
        <div className="max-w-5xl mx-auto">{children}</div>
      </main>
      {selosNovos.length > 0 && <ComemoracaoSelo selos={selosNovos} />}
    </div>
  );
}
