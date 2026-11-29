"use server";

import { revalidatePath } from "next/cache";
import { createClient } from "@/lib/supabase/server";
import { requireStaff } from "@/lib/dal";

const txt = (f: FormData, k: string) => {
  const v = String(f.get(k) ?? "").trim();
  return v || null;
};

// Minha conta (professora, monitor ou fundadora): nome, mini bio e link padrão do Meet.
export async function salvarMinhaConta(formData: FormData) {
  const eu = await requireStaff();
  const supabase = await createClient();
  const nome = txt(formData, "nome");
  await supabase
    .from("profiles")
    .update({ ...(nome ? { nome } : {}), bio: txt(formData, "bio"), link_aula: txt(formData, "link_aula") })
    .eq("id", eu.id);
  await supabase.from("aluno_privado").upsert({ aluno_id: eu.id, telefone: txt(formData, "telefone"), updated_at: new Date().toISOString() });
  revalidatePath("/admin", "layout");
}
