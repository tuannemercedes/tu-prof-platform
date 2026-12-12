"use server";

import { revalidatePath } from "next/cache";
import { createClient } from "@/lib/supabase/server";
import { getUser, requireAdmin, requireStaff } from "@/lib/dal";

// Avisos de falta e reposições. As regras (prazo, limite, validade, crédito) ficam nas funções do banco.

const txt = (f: FormData, k: string) => String(f.get(k) ?? "").trim() || null;
// "2026-11-25T18:00" digitado no navegador = horário de Brasília (UTC-3)
const paraTimestamp = (local: string | null) => (local ? new Date(`${local}:00-03:00`).toISOString() : null);
const erro = (e: { message?: string } | null, padrao: string) => (e?.message && !/^(permission|JWT)/i.test(e.message) ? e.message : padrao);

function atualizar() {
  revalidatePath("/aluno", "layout");
  revalidatePath("/admin", "layout");
}

export type Simulacao = { no_prazo: boolean; prazo_horas: number; limite: number; usados: number; gera_credito: boolean; validade_dias: number };

// O aluno vê o que vai acontecer antes de confirmar.
export async function simularFalta(aulaId: string): Promise<{ ok?: Simulacao; error?: string }> {
  const user = await getUser();
  if (!user) return { error: "Entre de novo na plataforma." };
  const supabase = await createClient();
  const { data, error } = await supabase.rpc("simular_falta", { p_aula: aulaId });
  if (error) return { error: erro(error, "Não foi possível conferir a aula.") };
  return { ok: data as Simulacao };
}

export async function avisarFalta(aulaId: string, justificativa: string): Promise<{ resultado?: string; error?: string }> {
  const user = await getUser();
  if (!user) return { error: "Entre de novo na plataforma." };
  if (!justificativa.trim()) return { error: "Conte o motivo da falta." };
  const supabase = await createClient();
  const { data, error } = await supabase.rpc("avisar_falta", { p_aula: aulaId, p_justificativa: justificativa.trim().slice(0, 1000) });
  if (error) return { error: erro(error, "Não foi possível registrar o aviso.") };
  atualizar();
  return { resultado: (data as { resultado: string }).resultado };
}

export async function agendarReposicao(formData: FormData) {
  const user = await getUser();
  if (!user) return;
  const supabase = await createClient();
  const { error } = await supabase.rpc("agendar_reposicao", { p_credito: String(formData.get("credito_id")), p_horario: String(formData.get("horario_id")) });
  if (error) throw new Error(erro(error, "Não foi possível agendar a reposição."));
  atualizar();
}

// ---------- equipe ----------
export async function cancelarAulaProfessor(formData: FormData) {
  await requireStaff();
  const supabase = await createClient();
  const { error } = await supabase.rpc("cancelar_aula_professor", { p_aula: String(formData.get("aula_id")), p_motivo: txt(formData, "motivo") });
  if (error) throw new Error(erro(error, "Não foi possível cancelar a aula."));
  atualizar();
}

export async function converterEmReposicao(formData: FormData) {
  await requireAdmin();
  const supabase = await createClient();
  const { error } = await supabase.rpc("converter_em_reposicao", { p_aula: String(formData.get("aula_id")), p_motivo: txt(formData, "motivo") });
  if (error) throw new Error(erro(error, "Não foi possível converter."));
  atualizar();
}

export async function criarHorario(formData: FormData) {
  const eu = await requireStaff();
  const inicio = paraTimestamp(txt(formData, "inicio"));
  const duracao = parseInt(String(formData.get("duracao") || "60"), 10);
  if (!inicio || new Date(inicio).getTime() < Date.now()) return;
  // A admin pode abrir horários para um professor; o professor, só para si.
  const professor = eu.role === "admin" ? txt(formData, "professor_id") || eu.id : eu.id;
  const supabase = await createClient();
  await supabase.from("horarios_reposicao").insert({ professor_id: professor, inicio, duracao_min: Number.isFinite(duracao) ? Math.min(240, Math.max(15, duracao)) : 60 });
  revalidatePath("/admin/reposicoes");
}

export async function removerHorario(formData: FormData) {
  await requireStaff();
  const supabase = await createClient();
  await supabase.from("horarios_reposicao").delete().eq("id", String(formData.get("id"))).eq("status", "livre");
  revalidatePath("/admin/reposicoes");
}

export async function salvarConfigReposicao(formData: FormData) {
  await requireAdmin();
  const n = (k: string, min: number, max: number) => {
    const v = parseFloat(String(formData.get(k) ?? ""));
    return Number.isFinite(v) ? Math.min(max, Math.max(min, v)) : null;
  };
  const prazo = n("prazo_horas", 1, 168);
  const validade = n("validade_dias", 1, 365);
  const l4 = n("limite_4", 0, 10);
  const l8 = n("limite_8", 0, 10);
  const lp = n("limite_padrao", 0, 10);
  const supabase = await createClient();
  const linhas = [
    prazo !== null && { chave: "reposicao_prazo_horas", valor: String(prazo) },
    validade !== null && { chave: "reposicao_validade_dias", valor: String(Math.round(validade)) },
    { chave: "reposicao_limites", valor: JSON.stringify({ "4": l4 ?? 1, "8": l8 ?? 2, padrao: lp ?? 1 }) },
  ].filter(Boolean);
  await supabase.from("configuracoes").upsert(linhas, { onConflict: "chave" });
  revalidatePath("/admin/reposicoes");
}

export async function salvarValorHora(formData: FormData) {
  await requireAdmin();
  const professor = String(formData.get("professor_id") || "");
  const v = parseFloat(String(formData.get("valor_hora") ?? "").replace(",", "."));
  if (!professor || !Number.isFinite(v) || v < 0) return;
  const supabase = await createClient();
  await supabase.from("equipe_valores").upsert({ professor_id: professor, valor_hora: v, updated_at: new Date().toISOString() });
  revalidatePath("/admin/reposicoes/relatorio");
}
