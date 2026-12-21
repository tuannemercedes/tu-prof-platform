"use server";

import { revalidatePath } from "next/cache";
import { createClient } from "@/lib/supabase/server";
import { getUser, requireAdmin } from "@/lib/dal";

// Avaliação da aula pelo aluno. «Agora não» grava sem nota, para não pedir de novo neste período.
export async function avaliarAula(formData: FormData): Promise<{ error?: string }> {
  const user = await getUser();
  if (!user) return { error: "Faça login de novo." };
  const agoraNao = formData.get("acao") === "agora_nao";
  const nota = Number(formData.get("nota"));
  if (!agoraNao && !(nota >= 1 && nota <= 5)) return { error: "Escolha uma nota de 1 a 5." };
  const comentario =
    String(formData.get("comentario") ?? "")
      .trim()
      .slice(0, 1200) || null;
  const supabase = await createClient();
  const { error } = await supabase.from("avaliacoes_aula").insert({
    aluno_id: user.id,
    aula_id: String(formData.get("aula_id")),
    nota: agoraNao ? null : nota,
    comentario: agoraNao ? null : comentario,
    mostrar_professor: !agoraNao && formData.get("mostrar_professor") === "1",
  });
  if (error) return { error: "Não deu para enviar. Esta aula pode já ter sido avaliada." };
  revalidatePath("/aluno");
  return {};
}

export async function salvarIntervaloAvaliacao(formData: FormData) {
  await requireAdmin();
  const dias = Math.round(Number(formData.get("dias")));
  if (!(dias >= 7 && dias <= 365)) return;
  const supabase = await createClient();
  await supabase.from("configuracoes").upsert({ chave: "avaliacao_intervalo_dias", valor: String(dias) }, { onConflict: "chave" });
  revalidatePath("/admin/avaliacoes");
}
