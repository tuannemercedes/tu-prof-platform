import type { createClient } from "@/lib/supabase/server";

type Supa = Awaited<ReturnType<typeof createClient>>;
export type Metal = "bronze" | "prata" | "ouro";

export const IMAGEM_SELO: Record<Metal | "vazio", string> = {
  bronze: "/selos/bronze.webp",
  prata: "/selos/prata.webp",
  ouro: "/selos/ouro.webp",
  vazio: "/selos/vazio.webp",
};

export const NOME_METAL: Record<Metal, string> = { bronze: "Bronze", prata: "Prata", ouro: "Ouro" };

export function romano(n: number) {
  const t: [number, string][] = [[10, "X"], [9, "IX"], [5, "V"], [4, "IV"], [1, "I"]];
  let r = "";
  for (const [v, s] of t) while (n >= v) { r += s; n -= v; }
  return r;
}

// Confere o que o aluno concluiu e concede os selos que faltam (regra no banco).
export async function concederSelos(supabase: Supa, alunoId: string) {
  const { data } = await supabase.rpc("conceder_selos", { p_aluno: alunoId });
  return typeof data === "number" ? data : 0;
}

export type SeloNovo = {
  id: string;
  tipo: "modulo" | "formacao";
  metal: Metal;
  numero: number | null;
  criadoEm: string;
  titulo: string;
  descricao: string | null;
  programa: string | null;
  materiaId: string | null;
  proximo: { id: string; titulo: string } | null;
};

// Selos ainda não vistos (a comemoração mostra um de cada vez).
export async function getSelosNaoVistos(supabase: Supa, alunoId: string): Promise<SeloNovo[]> {
  const { data } = await supabase
    .from("selos")
    .select("id, tipo, metal, numero, created_at, turma_id, materia_id, materias(titulo, descricao), turmas(nome)")
    .eq("aluno_id", alunoId)
    .is("visto_em", null)
    .order("created_at");
  type Row = {
    id: string; tipo: "modulo" | "formacao"; metal: Metal; numero: number | null; created_at: string;
    turma_id: string | null; materia_id: string | null;
    materias: { titulo: string; descricao: string | null } | null; turmas: { nome: string } | null;
  };
  const rows = (data ?? []) as unknown as Row[];
  return Promise.all(
    rows.map(async (r) => {
      // O próximo módulo do mesmo programa, para o botão "Seguir".
      let proximo: SeloNovo["proximo"] = null;
      if (r.tipo === "modulo" && r.turma_id && r.materia_id) {
        const { data: pm } = await supabase
          .from("programa_materias")
          .select("materia_id, ordem, materias(titulo, sem_selo)")
          .eq("turma_id", r.turma_id)
          .order("ordem");
        type P = { materia_id: string; ordem: number; materias: { titulo: string; sem_selo: boolean } | null };
        const lista = ((pm ?? []) as unknown as P[]).filter((x) => x.materias && !x.materias.sem_selo);
        const i = lista.findIndex((x) => x.materia_id === r.materia_id);
        const p = i >= 0 ? lista[i + 1] : undefined;
        if (p) proximo = { id: p.materia_id, titulo: p.materias!.titulo };
      }
      return {
        id: r.id,
        tipo: r.tipo,
        metal: r.metal,
        numero: r.numero,
        criadoEm: r.created_at,
        titulo: r.tipo === "formacao" ? r.turmas?.nome ?? "Formação" : r.materias?.titulo ?? "Módulo",
        descricao: r.tipo === "formacao" ? null : r.materias?.descricao ?? null,
        programa: r.turmas?.nome ?? null,
        materiaId: r.materia_id,
        proximo,
      };
    }),
  );
}

export type ColecaoPrograma = {
  turmaId: string;
  nome: string;
  metal: Metal;
  formacao: boolean;
  formacaoEm: string | null;
  modulos: { materiaId: string; numero: number; titulo: string; conquistadoEm: string | null }[];
};

// A coleção de selos por programa: conquistados e os que faltam.
export async function getColecaoSelos(supabase: Supa, alunoId: string, idioma?: string): Promise<ColecaoPrograma[]> {
  const [{ data: membros }, { data: selos }] = await Promise.all([
    supabase.from("turma_membros").select("turma_id, turmas(id, nome, idioma, selo_metal, selo_formacao)").eq("aluno_id", alunoId),
    supabase.from("selos").select("tipo, turma_id, materia_id, created_at").eq("aluno_id", alunoId),
  ]);
  type T = { turma_id: string; turmas: { id: string; nome: string; idioma: string | null; selo_metal: Metal; selo_formacao: boolean } | null };
  const turmas = ((membros ?? []) as unknown as T[])
    .map((m) => m.turmas)
    .filter((t): t is NonNullable<T["turmas"]> => !!t)
    .filter((t) => !idioma || !t.idioma || t.idioma === idioma || t.idioma === "espanhol_ingles");
  if (!turmas.length) return [];
  const { data: pms } = await supabase
    .from("programa_materias")
    .select("turma_id, materia_id, ordem, materias(titulo, sem_selo)")
    .in("turma_id", turmas.map((t) => t.id))
    .order("ordem");
  type P = { turma_id: string; materia_id: string; ordem: number; materias: { titulo: string; sem_selo: boolean } | null };
  const porModulo = new Map((selos ?? []).filter((s) => s.tipo === "modulo").map((s) => [s.materia_id, s.created_at]));
  return turmas
    .map((t) => {
      const mods = ((pms ?? []) as unknown as P[]).filter((p) => p.turma_id === t.id && p.materias && !p.materias.sem_selo);
      return {
        turmaId: t.id,
        nome: t.nome,
        metal: t.selo_metal,
        formacao: t.selo_formacao,
        formacaoEm: (selos ?? []).find((s) => s.tipo === "formacao" && s.turma_id === t.id)?.created_at ?? null,
        modulos: mods.map((p, i) => ({ materiaId: p.materia_id, numero: i + 1, titulo: p.materias!.titulo, conquistadoEm: porModulo.get(p.materia_id) ?? null })),
      };
    })
    .filter((c) => c.modulos.length > 0);
}
