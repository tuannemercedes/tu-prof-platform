"use server";

import { revalidatePath } from "next/cache";
import { createClient } from "@/lib/supabase/server";
import { getUser } from "@/lib/dal";

// Resposta da pesquisa de satisfação (uma por pessoa; o banco só aceita com a pesquisa aberta).
export async function responderPesquisa(formData: FormData): Promise<{ error?: string }> {
  const user = await getUser();
  if (!user) return { error: "Faça login de novo." };
  const nota = Number(formData.get("nota"));
  if (!(nota >= 0 && nota <= 10)) return { error: "Escolha uma nota de 0 a 10." };
  const limpa = (k: string) => String(formData.get(k) ?? "").trim().slice(0, 600) || null;
  const supabase = await createClient();
  const { error } = await supabase.from("pesquisa_respostas").insert({
    pesquisa_id: String(formData.get("pesquisa_id")),
    aluno_id: user.id,
    nota,
    ajudou: limpa("ajudou"),
    melhorar: limpa("melhorar"),
  });
  if (error) return { error: "Esta pesquisa já foi respondida ou está fechada." };
  revalidatePath("/aluno");
  return {};
}

// Mudar a resposta: apaga a resposta da pessoa (só enquanto a pesquisa está aberta) para ela responder de novo.
export async function apagarRespostaPesquisa(pesquisaId: string): Promise<{ error?: string }> {
  const user = await getUser();
  if (!user) return { error: "Faça login de novo." };
  const supabase = await createClient();
  const { data, error } = await supabase.from("pesquisa_respostas").delete().eq("pesquisa_id", pesquisaId).eq("aluno_id", user.id).select("pesquisa_id");
  if (error || !data?.length) return { error: "Não deu para mudar: a pesquisa pode já ter sido encerrada." };
  revalidatePath("/aluno");
  return {};
}
