"use server";

import { revalidatePath } from "next/cache";
import { concederSelos } from "@/lib/selos";
import { createClient } from "@/lib/supabase/server";
import { getUser } from "@/lib/dal";

export async function toggleProgresso(materialId: string, concluido: boolean) {
  const user = await getUser();
  if (!user) return;

  const supabase = await createClient();
  await supabase.from("progresso").upsert({
    aluno_id: user.id,
    material_id: materialId,
    concluido,
    updated_at: new Date().toISOString(),
  });

  // Concluiu o último item de um módulo? Concede o selo (a comemoração aparece no layout).
  const novos = concluido ? await concederSelos(supabase, user.id) : 0;
  revalidatePath("/aluno", novos ? "layout" : "page");
  return { novoSelo: novos > 0 };
}

export async function recordAccess(materialId: string) {
  const user = await getUser();
  if (!user) return;

  const supabase = await createClient();
  await supabase.from("progresso").upsert(
    {
      aluno_id: user.id,
      material_id: materialId,
      acessado_em: new Date().toISOString(),
    },
    { onConflict: "aluno_id,material_id" }
  );
}
