import { requireRh } from "@/lib/dal";
import { createAdminClient } from "@/lib/supabase/admin";
import RelatorioEmpresaView from "@/components/relatorio-empresa";
import SignOutButton from "@/components/sign-out-button";

export const metadata = { title: "Portal da empresa · Tu Prof" };

// Portal do RH: só leitura, só a própria empresa. Os dados são lidos no servidor
// (com a chave de serviço) depois de confirmar quem é a pessoa e de qual empresa ela é.
export default async function PortalRh({ searchParams }: { searchParams: Promise<{ de?: string; ate?: string }> }) {
  const eu = await requireRh();
  const sp = await searchParams;
  return (
    <div className="relative">
      <div className="absolute right-5 top-5 z-10 print:hidden">
        <SignOutButton />
      </div>
      <RelatorioEmpresaView supabase={createAdminClient()} id={eu.empresa_id as string} sp={sp} modo="rh" />
    </div>
  );
}
