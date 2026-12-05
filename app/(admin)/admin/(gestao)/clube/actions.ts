"use server";

import { revalidatePath } from "next/cache";
import { createClient } from "@/lib/supabase/server";
import { requireStaff } from "@/lib/dal";

export async function updateClubeConfig(formData: FormData) {
  const link_acesso = String(formData.get("link_acesso") || "").trim() || null;
  const dia_horario = String(formData.get("dia_horario") || "").trim() || null;

  const supabase = await createClient();
  await supabase.from("clube_config").update({ link_acesso, dia_horario }).eq("id", 1);

  revalidatePath("/admin/clube");
  revalidatePath("/aluno/clube");
}

export async function saveTema(formData: FormData) {
  const id = String(formData.get("id") || "");
  const data = String(formData.get("data") || "");
  const tema = String(formData.get("tema") || "").trim();
  const descricao = String(formData.get("descricao") || "").trim() || null;
  const idioma = formData.get("idioma") === "ingles" ? "ingles" : "espanhol";
  const hora = String(formData.get("hora") || "19:00");
  const ficha_url = String(formData.get("ficha_url") || "").trim() || null;
  const roteiro = String(formData.get("roteiro") || "").trim() || null;

  if (!data || !tema) return { error: "Preencha o tema." };

  const supabase = await createClient();

  const { error } = id
    ? await supabase.from("clube_temas").update({ data, tema, descricao, idioma, hora, ficha_url, roteiro }).eq("id", id)
    : await supabase.from("clube_temas").upsert({ data, tema, descricao, idioma, hora, ficha_url, roteiro }, { onConflict: "data,idioma" });

  if (error) return { error: error.message };

  revalidatePath("/admin/clube");
  revalidatePath("/aluno/clube");
  return { success: true };
}

export async function deleteTema(formData: FormData) {
  const id = String(formData.get("id") || "");
  if (!id) return;

  const supabase = await createClient();
  await supabase.from("clube_temas").delete().eq("id", id);

  revalidatePath("/admin/clube");
  revalidatePath("/aluno/clube");
}

export async function updateClubeAcesso(formData: FormData) {
  const turmaIds = formData.getAll("turmas").map(String);
  const alunoIds = formData.getAll("alunos").map(String);
  const visivel_todos = formData.get("todos") === "on";

  const supabase = await createClient();

  await supabase.from("clube_config").update({ visivel_todos }).eq("id", 1);
  await supabase.from("clube_turmas").delete().not("turma_id", "is", null);
  await supabase.from("clube_alunos").delete().not("aluno_id", "is", null);

  if (turmaIds.length) {
    await supabase.from("clube_turmas").insert(turmaIds.map((turma_id) => ({ turma_id })));
  }
  if (alunoIds.length) {
    await supabase.from("clube_alunos").insert(alunoIds.map((aluno_id) => ({ aluno_id })));
  }

  revalidatePath("/admin/clube");
  revalidatePath("/aluno/clube");
}

// Materiais extras de um encontro (arquivo enviado pelo navegador para o bucket "clube", ou um link).
export async function salvarMaterialClube(m: { tema_id: string; titulo: string; url?: string | null; arquivo_path?: string | null; para_alunos: boolean }) {
  await requireStaff();
  const titulo = m.titulo.trim();
  const url = m.url?.trim() || null;
  const arquivo_path = m.arquivo_path || null;
  if (!titulo) return { error: "Dê um nome ao material." };
  if (!url && !arquivo_path) return { error: "Envie um arquivo, cole um link ou o HTML." };
  if (url && !/^(https?:\/\/|\/)/.test(url)) return { error: "O link precisa começar com https:// ou /." };
  const supabase = await createClient();
  const { error } = await supabase.from("clube_materiais").insert({ tema_id: m.tema_id, titulo, url, arquivo_path, para_alunos: m.para_alunos });
  if (error) return { error: "Não foi possível salvar o material." };
  revalidatePath("/admin/clube");
  revalidatePath("/aluno/clube", "layout");
  return { ok: true };
}

export async function alternarMaterialClube(id: string, para_alunos: boolean) {
  await requireStaff();
  const supabase = await createClient();
  await supabase.from("clube_materiais").update({ para_alunos }).eq("id", id);
  revalidatePath("/admin/clube");
  revalidatePath("/aluno/clube", "layout");
}

export async function excluirMaterialClube(id: string) {
  await requireStaff();
  const supabase = await createClient();
  const { data } = await supabase.from("clube_materiais").delete().eq("id", id).select("arquivo_path").maybeSingle();
  if (data?.arquivo_path) await supabase.storage.from("clube").remove([data.arquivo_path]);
  revalidatePath("/admin/clube");
  revalidatePath("/aluno/clube", "layout");
}
