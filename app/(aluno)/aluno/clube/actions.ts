"use server";

import { revalidatePath } from "next/cache";
import { createClient } from "@/lib/supabase/server";
import { getUser } from "@/lib/dal";

// A confirmação fecha 24h antes do encontro (o banco também confere).
export async function confirmarPresencaClube(temaId: string, confirmado: boolean): Promise<{ error?: string }> {
  const user = await getUser();
  if (!user) return { error: "Faça login de novo." };

  const supabase = await createClient();
  const { error } = await supabase.from("clube_rsvps").upsert({
    tema_id: temaId,
    aluno_id: user.id,
    confirmado,
    updated_at: new Date().toISOString(),
  });
  if (error) return { error: "A confirmação deste encontro já fechou (24 horas antes)." };

  revalidatePath("/aluno/clube");
  revalidatePath("/aluno");
  revalidatePath("/admin/clube");
  return {};
}
