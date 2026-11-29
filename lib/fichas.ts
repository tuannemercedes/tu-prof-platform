import type { createClient } from "@/lib/supabase/server";
import { doIdioma } from "@/lib/idioma";
import type { Visao } from "@/lib/visao";

type Supa = Awaited<ReturnType<typeof createClient>>;

export type FichaResumo = { id: string; titulo: string; descricao: string | null; aula_id: string | null; created_at: string; idioma: string };

// Fichas de aula do aluno (e da dupla dele), do idioma em que ele está.
// Para o aluno, a RLS já filtra; na prévia da equipe, o filtro é refeito aqui.
export async function getFichas(supabase: Supa, v: Visao, aulaId?: string): Promise<FichaResumo[]> {
  const { data: perfil } = await supabase.from("profiles").select("dupla_com").eq("id", v.alunoId).maybeSingle();
  const donos = [v.alunoId, perfil?.dupla_com].filter((x): x is string => !!x);
  let q = supabase.from("fichas").select("id, titulo, descricao, aula_id, created_at, idioma").in("aluno_id", donos).order("created_at", { ascending: false });
  if (aulaId) q = q.eq("aula_id", aulaId);
  const { data } = await q;
  return (data ?? []).filter((f) => aulaId || doIdioma(f.idioma, v.idioma));
}

export async function getFicha(supabase: Supa, v: Visao, id: string) {
  const { data: perfil } = await supabase.from("profiles").select("dupla_com").eq("id", v.alunoId).maybeSingle();
  const { data } = await supabase
    .from("fichas")
    .select("id, titulo, descricao, conteudo_html, url, aluno_id, created_at, aulas(id, tema, data)")
    .eq("id", id)
    .maybeSingle();
  if (!data || (data.aluno_id !== v.alunoId && data.aluno_id !== perfil?.dupla_com)) return null;
  return data;
}
