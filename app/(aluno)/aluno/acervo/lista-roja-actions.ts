"use server";

import { revalidatePath } from "next/cache";
import { createClient } from "@/lib/supabase/server";
import { getUser } from "@/lib/dal";

// Lista roja do Espanhol Chave: o aluno acrescenta os próprios erros recorrentes.
export async function adicionarListaRoja(formData: FormData) {
  const user = await getUser();
  if (!user) return { error: "Faça login de novo." };
  const erro = String(formData.get("erro") ?? "").trim().slice(0, 200);
  const correcao = String(formData.get("correcao") ?? "").trim().slice(0, 200);
  if (!erro || !correcao) return { error: "Escreva o erro e a forma correta." };
  const supabase = await createClient();
  const { error } = await supabase.from("lista_roja").insert({ aluno_id: user.id, erro, correcao });
  if (error) return { error: "Não foi possível guardar. Tente de novo." };
  revalidatePath("/aluno/acervo");
  return { success: true };
}

export async function removerListaRoja(id: string) {
  const user = await getUser();
  if (!user) return;
  const supabase = await createClient();
  await supabase.from("lista_roja").delete().eq("id", id).eq("aluno_id", user.id);
  revalidatePath("/aluno/acervo");
}
