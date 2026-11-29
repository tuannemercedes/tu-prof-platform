import { requireAdmin } from "@/lib/dal";
import { createClient } from "@/lib/supabase/server";
import RelatorioEmpresaView from "@/components/relatorio-empresa";

// Relatório para o RH: a fundadora revisa, escreve o comentário e salva em PDF.
export default async function RelatorioEmpresa({
  params,
  searchParams,
}: {
  params: Promise<{ id: string }>;
  searchParams: Promise<{ de?: string; ate?: string }>;
}) {
  await requireAdmin();
  const [{ id }, sp] = await Promise.all([params, searchParams]);
  return <RelatorioEmpresaView supabase={await createClient()} id={id} sp={sp} />;
}
