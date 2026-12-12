"use server";

import { revalidatePath } from "next/cache";
import { createClient } from "@/lib/supabase/server";
import { requireStaff } from "@/lib/dal";

// A professora ou o monitor deixa o comentário de correção de uma Missão.
export async function comentarMissao(formData: FormData) {
  const perfil = await requireStaff();
  if (perfil.role === "professor" && (perfil.permissoes as { missoes?: boolean } | null)?.missoes === false) return;
  const id = String(formData.get("id") || "");
  const comentario = String(formData.get("comentario") || "").trim().slice(0, 4000);
  if (!id) return;
  const supabase = await createClient();
  await supabase
    .from("missao_entregas")
    .update(
      comentario
        ? { comentario, comentario_em: new Date().toISOString(), comentario_por: perfil.id, comentario_nome: (perfil.nome ?? "").split(" ")[0] || null }
        : { comentario: null, comentario_em: null, comentario_por: null, comentario_nome: null },
    )
    .eq("id", id);
  revalidatePath("/admin/missoes");
}

// Devolutiva individual semanal do O Portal · Inglês: texto e/ou áudio e a frase «Para o Phrasebank»,
// que entra com estrela no Phrasebank pessoal do aluno.
export async function salvarDevolutiva(d: { id: string; comentario: string; audioPath: string | null; phrasebank: string | null }) {
  const perfil = await requireStaff();
  if (perfil.role === "professor" && (perfil.permissoes as { missoes?: boolean } | null)?.missoes === false) return { error: "Sem permissão para comentar Missões." };
  const supabase = await createClient();
  const { data: e } = await supabase.from("missao_entregas").select("id, aluno_id, comentario_audio_path").eq("id", d.id).maybeSingle();
  if (!e) return { error: "Entrega não encontrada." };
  if (d.audioPath && !d.audioPath.startsWith(`${e.aluno_id}/devolutivas/`)) return { error: "Áudio inválido." };
  const chave = d.phrasebank && /^[a-f0-9]{6,40}$/.test(d.phrasebank) ? d.phrasebank : null;
  const audio = d.audioPath ?? e.comentario_audio_path ?? null;
  let comentario = d.comentario.trim().slice(0, 4000);
  // Devolutiva só em áudio: um texto curto faz o aviso do sino e do e-mail sair.
  if (!comentario && audio) comentario = "A sua devolutiva desta semana está em áudio. Ouça aqui na Missão.";
  if (!comentario) return { error: "Escreva ou grave a devolutiva." };
  const { error } = await supabase
    .from("missao_entregas")
    .update({
      comentario,
      comentario_audio_path: audio,
      phrasebank_chave: chave,
      comentario_em: new Date().toISOString(),
      comentario_por: perfil.id,
      comentario_nome: (perfil.nome ?? "").split(" ")[0] || null,
    })
    .eq("id", d.id);
  if (error) return { error: "Não foi possível salvar a devolutiva." };
  if (chave) await supabase.from("phrasebank_favoritos").upsert({ aluno_id: e.aluno_id, chave }, { onConflict: "aluno_id,chave", ignoreDuplicates: true });
  revalidatePath("/admin/missoes");
  return { ok: true };
}
