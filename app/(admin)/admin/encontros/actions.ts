"use server";

import { revalidatePath } from "next/cache";
import { createClient } from "@/lib/supabase/server";
import { requireAdmin, requireStaff } from "@/lib/dal";

// Presença de um Encontro do Portal: um envio com todos os alunos da turma naquela semana.
export async function salvarPresencas(formData: FormData) {
  const eu = await requireStaff();
  const turmaId = String(formData.get("turma_id") || "");
  const coorteId = String(formData.get("coorte_id") || "");
  const semana = parseInt(String(formData.get("semana") || ""), 10);
  const alunos = formData.getAll("aluno").map(String).filter(Boolean);
  if (!turmaId || !coorteId || !Number.isInteger(semana) || !alunos.length) return;
  const presentes = new Set(formData.getAll("presente").map(String));
  const supabase = await createClient();
  await supabase.from("portal_presencas").upsert(
    alunos.map((aluno_id) => ({
      turma_id: turmaId,
      coorte_id: coorteId,
      semana,
      aluno_id,
      presente: presentes.has(aluno_id),
      registrado_por: eu.id,
      updated_at: new Date().toISOString(),
    })),
    { onConflict: "turma_id,coorte_id,semana,aluno_id" },
  );
  revalidatePath("/admin/encontros");
}

// Apaga o registro de um Encontro (ex.: marcado na semana errada).
export async function apagarEncontro(formData: FormData) {
  await requireStaff();
  const turmaId = String(formData.get("turma_id") || "");
  const coorteId = String(formData.get("coorte_id") || "");
  const semana = parseInt(String(formData.get("semana") || ""), 10);
  if (!turmaId || !coorteId || !Number.isInteger(semana)) return;
  const supabase = await createClient();
  await supabase.from("portal_presencas").delete().eq("turma_id", turmaId).eq("coorte_id", coorteId).eq("semana", semana);
  revalidatePath("/admin/encontros");
}

// Frequência mínima para o certificado de conclusão dos Portais (só a admin muda).
export async function salvarFrequenciaMinima(formData: FormData) {
  await requireAdmin();
  const n = parseInt(String(formData.get("minima") || ""), 10);
  if (!Number.isInteger(n) || n < 1 || n > 100) return;
  const supabase = await createClient();
  await supabase.from("configuracoes").upsert({ chave: "portal_frequencia_minima", valor: String(n) }, { onConflict: "chave" });
  revalidatePath("/admin/encontros");
}
