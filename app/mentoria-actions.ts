"use server";

import { revalidatePath } from "next/cache";
import { createClient } from "@/lib/supabase/server";
import { getProfile, requireStaff } from "@/lib/dal";
import { fimPadrao, type TipoCiclo } from "@/lib/mentoria";

const txt = (fd: FormData, k: string) => String(fd.get(k) ?? "").trim() || null;

// Aluno: «Para a próxima aula» (texto, link ou arquivo já enviado ao storage).
export async function enviarMaterial(formData: FormData): Promise<{ error?: string }> {
  const eu = await getProfile();
  if (!eu || eu.role !== "aluno") return { error: "Faça login de novo." };
  const texto = txt(formData, "texto");
  let link = txt(formData, "link");
  const arquivoPath = txt(formData, "arquivo_path");
  if (!texto && !link && !arquivoPath) return { error: "Escreva algo, cole um link ou anexe um arquivo." };
  if (link && !/^https?:\/\//i.test(link)) link = `https://${link}`;
  if (arquivoPath && !arquivoPath.startsWith(`${eu.id}/envios/`)) return { error: "Arquivo inválido." };
  const supabase = await createClient();
  const { error } = await supabase.from("envios_aluno").insert({
    aluno_id: eu.id,
    idioma: txt(formData, "idioma"),
    texto: texto?.slice(0, 2000) ?? null,
    link,
    arquivo_path: arquivoPath,
    arquivo_nome: txt(formData, "arquivo_nome"),
  });
  if (error) return { error: "Não deu para enviar. Tente de novo." };
  revalidatePath("/aluno/plano");
  return {};
}

export async function apagarEnvio(formData: FormData) {
  const eu = await getProfile();
  if (!eu) return;
  const supabase = await createClient();
  const id = String(formData.get("id"));
  const { data } = await supabase.from("envios_aluno").select("arquivo_path").eq("id", id).maybeSingle();
  const { error } = await supabase.from("envios_aluno").delete().eq("id", id);
  if (!error && data?.arquivo_path) await supabase.storage.from("entregas").remove([data.arquivo_path]);
  revalidatePath("/aluno/plano");
}

// Equipe: marcar o material como visto.
export async function marcarEnvioVisto(formData: FormData) {
  await requireStaff();
  const supabase = await createClient();
  await supabase
    .from("envios_aluno")
    .update({ visto_em: new Date().toISOString() })
    .eq("id", String(formData.get("id")));
  revalidatePath(`/admin/alunos/${String(formData.get("aluno_id"))}`);
}

// Equipe: abrir ou editar o ciclo da mentoria.
export async function salvarCiclo(formData: FormData) {
  await requireStaff();
  const alunoId = String(formData.get("aluno_id"));
  const id = txt(formData, "id");
  const tipo = (txt(formData, "tipo") ?? "regular") as TipoCiclo;
  const inicio = txt(formData, "inicio") ?? new Date().toISOString().slice(0, 10);
  const dados = {
    tipo,
    inicio,
    fim: txt(formData, "fim") ?? fimPadrao(inicio),
    foco: txt(formData, "foco"),
    evento_nome: tipo === "preparacao" ? txt(formData, "evento_nome") : null,
    evento_data: tipo === "preparacao" ? txt(formData, "evento_data") : null,
    encontros: tipo === "pontual" ? Number(formData.get("encontros")) || null : null,
  };
  const supabase = await createClient();
  const { error } = id
    ? await supabase.from("mentoria_ciclos").update(dados).eq("id", id)
    : await supabase.from("mentoria_ciclos").insert({ ...dados, aluno_id: alunoId, idioma: txt(formData, "idioma") });
  if (error) throw new Error("Não foi possível salvar o ciclo.");
  revalidatePath(`/admin/alunos/${alunoId}`);
}

// Equipe: fechamento do ciclo (o que avançou e o que vem). Publicar mostra ao aluno.
export async function salvarResumoCiclo(formData: FormData) {
  await requireStaff();
  const alunoId = String(formData.get("aluno_id"));
  const publicar = formData.get("acao") === "publicar";
  const supabase = await createClient();
  const { error } = await supabase
    .from("mentoria_ciclos")
    .update({ resumo: txt(formData, "resumo"), ...(publicar ? { resumo_publicado_em: new Date().toISOString() } : {}) })
    .eq("id", String(formData.get("id")));
  if (error) throw new Error("Não foi possível salvar o fechamento.");
  revalidatePath(`/admin/alunos/${alunoId}`);
}
