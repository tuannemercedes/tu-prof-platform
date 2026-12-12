"use server";

import { revalidatePath } from "next/cache";
import { createClient } from "@/lib/supabase/server";
import { getUser } from "@/lib/dal";

// Phrasebank pessoal (O Portal · Inglês): marcar ou desmarcar uma frase das escadas.
export async function alternarPhrasebank(chave: string, marcar: boolean) {
  const user = await getUser();
  if (!user) return { error: "Faça login de novo." };
  const k = String(chave).slice(0, 40);
  const supabase = await createClient();
  const { error } = marcar
    ? await supabase.from("phrasebank_favoritos").upsert({ aluno_id: user.id, chave: k })
    : await supabase.from("phrasebank_favoritos").delete().eq("aluno_id", user.id).eq("chave", k);
  if (error) return { error: "Não foi possível guardar. Tente de novo." };
  revalidatePath("/aluno/acervo");
  return { success: true };
}
