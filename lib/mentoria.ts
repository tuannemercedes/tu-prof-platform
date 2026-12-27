import type { createClient } from "@/lib/supabase/server";
import { doIdioma, type Idioma } from "@/lib/idioma";

type Db = Awaited<ReturnType<typeof createClient>>;

export const TIPOS_CICLO = {
  regular: "Mentoria regular",
  preparacao: "Preparação para um momento",
  pontual: "Treino pontual",
} as const;
export type TipoCiclo = keyof typeof TIPOS_CICLO;
export const MESES_CICLO = 3;

export type Ciclo = {
  id: string;
  idioma: string | null;
  tipo: TipoCiclo;
  inicio: string;
  fim: string;
  foco: string | null;
  evento_nome: string | null;
  evento_data: string | null;
  encontros: number | null;
  resumo: string | null;
  resumo_publicado_em: string | null;
};

// O aluno está numa mentoria deste idioma? (Ele vê «Minha mentoria» no lugar do Plano.)
export async function ehMentorado(supabase: Db, alunoId: string, idioma: Idioma) {
  const { data } = await supabase.from("turma_membros").select("turmas!inner(idioma, mentoria)").eq("aluno_id", alunoId).eq("turmas.mentoria", true);
  return (data ?? []).some((m) => doIdioma((m.turmas as unknown as { idioma: string | null }).idioma, idioma));
}

export async function ciclosDoAluno(supabase: Db, alunoId: string, idioma?: Idioma): Promise<Ciclo[]> {
  const { data } = await supabase
    .from("mentoria_ciclos")
    .select("id, idioma, tipo, inicio, fim, foco, evento_nome, evento_data, encontros, resumo, resumo_publicado_em")
    .eq("aluno_id", alunoId)
    .order("inicio", { ascending: false });
  return ((data ?? []) as Ciclo[]).filter((c) => !idioma || doIdioma(c.idioma, idioma));
}

// Fim padrão do ciclo: 3 meses depois do início, menos um dia.
export function fimPadrao(inicio: string) {
  const d = new Date(`${inicio}T12:00:00Z`);
  d.setUTCMonth(d.getUTCMonth() + MESES_CICLO);
  d.setUTCDate(d.getUTCDate() - 1);
  return d.toISOString().slice(0, 10);
}

export const dataBR = (iso: string) => iso.slice(0, 10).split("-").reverse().join("/");

export function diasAte(iso: string, hoje: string) {
  return Math.round((Date.parse(`${iso}T12:00:00Z`) - Date.parse(`${hoje}T12:00:00Z`)) / 864e5);
}
