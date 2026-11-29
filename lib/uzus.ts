import type { createClient } from "@/lib/supabase/server";

// O UZUS (simulador) é só de alguns programas: O Portal e a Mentoria (e os
// equivalentes em inglês). O programa é marcado em Turmas, "Acesso ao UZUS".
export async function temUzus(supabase: Awaited<ReturnType<typeof createClient>>, alunoId: string): Promise<boolean> {
  const { data } = await supabase.from("turma_membros").select("turmas(uzus)").eq("aluno_id", alunoId);
  return (data ?? []).some((m) => (m.turmas as unknown as { uzus: boolean } | null)?.uzus);
}
