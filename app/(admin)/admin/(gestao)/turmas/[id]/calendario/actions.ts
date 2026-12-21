"use server";

import { revalidatePath } from "next/cache";
import { createClient } from "@/lib/supabase/server";
import { requireAdmin } from "@/lib/dal";

function caminho(turmaId: string) {
  return `/admin/turmas/${turmaId}/calendario`;
}

export async function salvarCoorte(formData: FormData) {
  await requireAdmin();
  const turmaId = String(formData.get("turma_id") || "");
  const id = String(formData.get("id") || "");
  const nome = String(formData.get("nome") || "").trim();
  const inicio = String(formData.get("inicio") || "");
  if (!nome || !/^\d{4}-\d{2}-\d{2}$/.test(inicio)) return;
  const supabase = await createClient();
  if (id) await supabase.from("portal_coortes").update({ nome, inicio }).eq("id", id);
  else await supabase.from("portal_coortes").insert({ nome, inicio });
  revalidatePath(caminho(turmaId));
}

export async function excluirCoorte(formData: FormData) {
  await requireAdmin();
  const turmaId = String(formData.get("turma_id") || "");
  const id = String(formData.get("id") || "");
  if (!id) return;
  const supabase = await createClient();
  await supabase.from("portal_coortes").delete().eq("id", id);
  revalidatePath(caminho(turmaId));
}

export async function salvarAcessoPortal(formData: FormData) {
  await requireAdmin();
  const turmaId = String(formData.get("turma_id") || "");
  const alunoId = String(formData.get("aluno_id") || "");
  if (!alunoId) return;
  const plano = formData.get("plano") === "semestral" ? "semestral" : "anual";
  const liberar = parseInt(String(formData.get("liberar_ate") || ""), 10);
  const fim = String(formData.get("fim") || "");
  const supabase = await createClient();
  await supabase.from("portal_acessos").upsert({
    aluno_id: alunoId,
    coorte_id: String(formData.get("coorte_id") || "") || null,
    plano,
    liberar_ate: Number.isFinite(liberar) && liberar > 0 ? Math.min(liberar, 60) : null,
    fim: /^\d{4}-\d{2}-\d{2}$/.test(fim) ? fim : null,
    updated_at: new Date().toISOString(),
  });
  // Renovou depois de o plano acabar: devolve os programas que vêm com o Portal (o Espanhol Chave).
  const hoje = new Intl.DateTimeFormat("en-CA", { timeZone: "America/Bahia" }).format(new Date());
  const { data: atual } = await supabase.from("portal_acessos").select("chave_encerrado_em").eq("aluno_id", alunoId).maybeSingle();
  if (atual?.chave_encerrado_em && (!fim || fim >= hoje)) {
    const { data: inclui } = await supabase.from("turma_inclui").select("inclui_id").eq("turma_id", turmaId);
    if (inclui?.length)
      await supabase.from("turma_membros").upsert(
        inclui.map((i) => ({ turma_id: i.inclui_id, aluno_id: alunoId })),
        { onConflict: "turma_id,aluno_id", ignoreDuplicates: true },
      );
    await supabase.from("portal_acessos").update({ chave_encerrado_em: null }).eq("aluno_id", alunoId);
  }
  revalidatePath(caminho(turmaId));
}

export async function alternarLiberacaoModulo(formData: FormData) {
  await requireAdmin();
  const turmaId = String(formData.get("turma_id") || "");
  const alunoId = String(formData.get("aluno_id") || "");
  const materiaId = String(formData.get("materia_id") || "");
  if (!alunoId || !materiaId) return;
  const supabase = await createClient();
  if (formData.get("liberar") === "1") await supabase.from("modulo_liberacoes").upsert({ aluno_id: alunoId, materia_id: materiaId });
  else await supabase.from("modulo_liberacoes").delete().eq("aluno_id", alunoId).eq("materia_id", materiaId);
  revalidatePath(caminho(turmaId));
}
