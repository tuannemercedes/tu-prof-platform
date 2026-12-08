"use server";

import { revalidatePath } from "next/cache";
import { createClient } from "@/lib/supabase/server";

export async function pedirRenovacao() {
  const supabase = await createClient();
  const {
    data: { user },
  } = await supabase.auth.getUser();
  if (!user) return { error: "Entre na sua conta de novo." };
  const { data: aberto } = await supabase.from("pedidos_renovacao").select("id").eq("aluno_id", user.id).is("resolvido_em", null).maybeSingle();
  if (!aberto) {
    const { error } = await supabase.from("pedidos_renovacao").insert({ aluno_id: user.id });
    if (error) return { error: "Não deu para enviar agora. Tente de novo em instantes." };
  }
  revalidatePath("/aluno");
  return {};
}
