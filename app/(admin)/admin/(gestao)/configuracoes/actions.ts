"use server";

import { revalidatePath } from "next/cache";
import { createClient } from "@/lib/supabase/server";
import { requireAdmin } from "@/lib/dal";

export async function updateConfiguracoes(formData: FormData) {
  const app_treino_url = String(formData.get("app_treino_url") || "").trim();
  const app_treino_label = String(formData.get("app_treino_label") || "").trim();
  const contato_url = String(formData.get("contato_url") || "").trim();
  const contato_label = String(formData.get("contato_label") || "").trim();
  const recado_mentora = String(formData.get("recado_mentora") || "").trim();

  const supabase = await createClient();
  await supabase
    .from("configuracoes")
    .upsert([
      { chave: "app_treino_url", valor: app_treino_url || null },
      { chave: "app_treino_label", valor: app_treino_label || "UZUS - Seu simulador" },
      { chave: "contato_url", valor: contato_url || null },
      { chave: "contato_label", valor: contato_label || "Fale comigo" },
      { chave: "recado_mentora", valor: recado_mentora || null },
    ]);

  revalidatePath("/admin/configuracoes");
  revalidatePath("/aluno");
  revalidatePath("/previa/[id]", "layout");
}

export async function salvarCompetencias(formData: FormData) {
  const lista = String(formData.get("competencias") || "")
    .split("\n")
    .map((s) => s.trim())
    .filter(Boolean);
  await requireAdmin();
  const nomes = [1, 2, 3].map((n) => String(formData.get(`nivel_${n}`) || "").trim().slice(0, 30));
  const supabase = await createClient();
  const linhas = [];
  if (lista.length) linhas.push({ chave: "competencias", valor: JSON.stringify(lista) });
  if (nomes.every(Boolean)) linhas.push({ chave: "niveis_rotulos", valor: JSON.stringify(nomes) });
  if (!linhas.length) return;
  await supabase.from("configuracoes").upsert(linhas);
  revalidatePath("/admin/configuracoes");
}

const CHAVES_ESCOLA = ["escola_nome", "escola_cnpj", "escola_email", "escola_whatsapp", "escola_site", "escola_instagram", "escola_endereco", "escola_assinatura"];

export async function salvarEscola(formData: FormData) {
  await requireAdmin();
  const supabase = await createClient();
  await supabase
    .from("configuracoes")
    .upsert(CHAVES_ESCOLA.map((chave) => ({ chave, valor: String(formData.get(chave) || "").trim() || null })));
  revalidatePath("/admin/configuracoes");
}

// Carga horária do certificado de cada formação em sequência (Espanhol Chave, Inglês Chave).
export async function salvarCargas(formData: FormData) {
  await requireAdmin();
  const supabase = await createClient();
  for (const [k, v] of formData.entries()) {
    if (!k.startsWith("carga_")) continue;
    const n = parseInt(String(v).replace(/\D/g, ""), 10);
    await supabase.from("turmas").update({ carga_horaria: Number.isFinite(n) && n > 0 ? n : null }).eq("id", k.slice(6)).eq("sequencial", true);
  }
  revalidatePath("/admin/configuracoes");
}

// Acessos de um professor: idiomas, programas que conduz e se corrige missões.
export async function salvarProfessor(formData: FormData) {
  await requireAdmin();
  const id = String(formData.get("id") || "");
  if (!id) return;
  const idiomas = formData.getAll("idiomas").map(String);
  const turmas = formData.getAll("turmas").map(String);
  const supabase = await createClient();
  await supabase.from("profiles").update({ permissoes: { idiomas, missoes: formData.get("missoes") === "on" } }).eq("id", id).eq("role", "professor");
  // Programas: marca os escolhidos e solta os que eram dele e foram desmarcados.
  await supabase.from("turmas").update({ professor_id: null }).eq("professor_id", id);
  if (turmas.length) await supabase.from("turmas").update({ professor_id: id }).in("id", turmas);
  revalidatePath("/admin/configuracoes");
  revalidatePath("/admin/turmas");
}
