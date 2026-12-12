"use server";

import { revalidatePath } from "next/cache";
import { createClient } from "@/lib/supabase/server";
import { requireStaff } from "@/lib/dal";
import { MARCOS, type DadosRelatorioFinal } from "@/lib/relatorio-final";

const t = (f: FormData, k: string) => String(f.get(k) ?? "").trim().slice(0, 3000) || undefined;

// Salva o relatório final (partes 1 a 7 e English summary). A parte 8 só a admin escreve.
// «publicar» deixa o relatório visível para o aluno; «despublicar» tira.
export async function salvarRelatorioFinal(formData: FormData) {
  const eu = await requireStaff();
  const alunoId = String(formData.get("aluno_id") || "");
  const turmaId = String(formData.get("turma_id") || "");
  if (!alunoId || !turmaId) return;
  const gravacoes = Object.fromEntries(MARCOS.map(([c]) => [c, t(formData, `g_${c}`)]).filter(([, v]) => v));
  const dados: DadosRelatorioFinal = JSON.parse(
    JSON.stringify({
      cargo: t(formData, "cargo"),
      area: t(formData, "area"),
      crossing: t(formData, "crossing"),
      quem_voce_e: t(formData, "quem_voce_e"),
      gravacoes: Object.keys(gravacoes).length ? gravacoes : undefined,
      dimensoes: t(formData, "dimensoes"),
      mudou: t(formData, "mudou"),
      fortes: t(formData, "fortes"),
      rec_tecnica: t(formData, "rec_tecnica"),
      rec_pratica: t(formData, "rec_pratica"),
      rec_carreira: t(formData, "rec_carreira"),
      en_recordings: t(formData, "en_recordings"),
      en_progress: t(formData, "en_progress"),
      en_work: t(formData, "en_work"),
      en_strengths: t(formData, "en_strengths"),
      professor: t(formData, "professor"),
    }),
  );
  const acao = String(formData.get("acao") || "salvar");
  const linha: Record<string, unknown> = { aluno_id: alunoId, turma_id: turmaId, dados, updated_by: eu.id, updated_at: new Date().toISOString() };
  if (eu.role === "admin") linha.mensagem_tuanne = t(formData, "mensagem_tuanne") ?? null;
  if (acao === "publicar") linha.publicado_em = new Date().toISOString();
  if (acao === "despublicar") linha.publicado_em = null;
  const supabase = await createClient();
  await supabase.from("relatorios_finais").upsert(linha, { onConflict: "aluno_id,turma_id" });
  revalidatePath(`/relatorio/final/${alunoId}`);
  revalidatePath("/aluno/evolucao");
}
