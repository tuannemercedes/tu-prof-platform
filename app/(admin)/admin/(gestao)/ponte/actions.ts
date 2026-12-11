"use server";

import { revalidatePath } from "next/cache";
import { createClient } from "@/lib/supabase/server";

export async function salvarPonte(formData: FormData) {
  const alunoId = String(formData.get("aluno_id") || "");
  if (!alunoId) return;
  const inicio = String(formData.get("inicio") || "");
  const supabase = await createClient();
  await supabase.from("ponte_alunos").upsert({
    aluno_id: alunoId,
    meta_materia_id: String(formData.get("meta_materia_id") || "") || null,
    observacoes: String(formData.get("observacoes") || "").trim() || null,
    ...(/^\d{4}-\d{2}-\d{2}$/.test(inicio) ? { inicio } : {}),
  });
  revalidatePath("/admin/ponte");
}

export async function tirarDaPonte(formData: FormData) {
  const alunoId = String(formData.get("aluno_id") || "");
  if (!alunoId) return;
  const supabase = await createClient();
  await supabase.from("ponte_alunos").delete().eq("aluno_id", alunoId);
  revalidatePath("/admin/ponte");
}
