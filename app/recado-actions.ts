"use server";

import { revalidatePath } from "next/cache";
import { createClient } from "@/lib/supabase/server";
import { getProfile } from "@/lib/dal";

// Recado na conversa do aluno com a equipe. O aluno só escreve na conversa dele;
// a equipe, na dos alunos que pode gerir (a RLS confere).
export async function enviarRecado(formData: FormData): Promise<{ error?: string }> {
  const eu = await getProfile();
  if (!eu) return { error: "Faça login de novo." };
  const texto = String(formData.get("texto") ?? "").trim();
  if (!texto) return { error: "Escreva o recado." };
  if (texto.length > 2000) return { error: "O recado pode ter até 2.000 caracteres." };
  const alunoId = eu.role === "aluno" ? eu.id : String(formData.get("aluno_id") ?? "");
  const supabase = await createClient();
  const { error } = await supabase.from("recados").insert({ aluno_id: alunoId, texto });
  if (error) return { error: "Não deu para enviar. Tente de novo." };
  revalidatePath(eu.role === "aluno" ? "/aluno/recados" : `/admin/recados/${alunoId}`);
  revalidatePath("/admin/recados");
  return {};
}
