import type { createClient } from "@/lib/supabase/server";

type Supa = Awaited<ReturnType<typeof createClient>>;

/** Última semana do plano semestral (Átrio + Capítulos I e II, até o Marco II). */
export const SEMANA_FIM_SEMESTRAL = 26;
/** Depois do fim do plano, o material das semanas cursadas fica aberto para consulta por estes meses. */
export const MESES_CONSULTA = 6;

export type Trava =
  | { tipo: "em_breve"; abre: string | null } // ainda não chegou no calendário (abre = data ISO, se a turma já tem início)
  | { tipo: "plano" } // fora do plano do aluno (semestral)
  | { tipo: "encerrado" }; // plano terminou

export type AcessoPortal = {
  /** Trava de cada fase do calendário (fases abertas não aparecem). */
  fases: Map<string, Trava>;
  /** Fases abertas só para consulta: as missões não aceitam entrega. */
  consulta: Set<string>;
  /** Material -> trava (via fase), para filtrar listas. */
  materiais: Map<string, Trava>;
  materiaisConsulta: Set<string>;
};

type AcessoRow = {
  plano: "semestral" | "anual";
  liberar_ate: number | null;
  fim: string | null;
  portal_coortes: { inicio: string } | null;
};

const DIA = 86_400_000;

function hojeISO() {
  // Dia de hoje no fuso da Tu Prof.
  return new Intl.DateTimeFormat("en-CA", { timeZone: "America/Bahia" }).format(new Date());
}

function somaDias(iso: string, dias: number) {
  return new Date(Date.parse(iso + "T12:00:00Z") + dias * DIA).toISOString().slice(0, 10);
}

function somaMeses(iso: string, meses: number) {
  const d = new Date(iso + "T12:00:00Z");
  d.setUTCMonth(d.getUTCMonth() + meses);
  return d.toISOString().slice(0, 10);
}

/** Data em que a semana n abre (a semana 1 abre no início da turma). */
export function aberturaDaSemana(inicio: string, n: number) {
  return somaDias(inicio, Math.max(0, n - 1) * 7);
}

/** Última semana aberta pelo calendário numa data. Antes do início, só a semana 0 (Átrio). */
function semanaNoDia(inicio: string | null, dia: string) {
  if (!inicio || dia < inicio) return 0;
  return Math.floor((Date.parse(dia) - Date.parse(inicio)) / DIA / 7) + 1;
}

/**
 * Regras do Portal para um aluno.
 * - Semana n abre na data da turma (semana 1 = início; o Átrio, semana 0, abre desde a matrícula).
 * - Semanas passadas ficam abertas; a equipe pode liberar antes (liberar_ate).
 * - Semestral: só até a semana 26. Anual: tudo.
 * - Depois do fim do plano: o que ele cursou fica para consulta por 6 meses (missões fechadas); depois, arquiva.
 * Só vale para fases com semana definida. Retorna null quando o aluno não tem nenhuma fase do calendário.
 */
export async function getAcessoPortal(supabase: Supa, alunoId: string): Promise<AcessoPortal | null> {
  const [{ data: fases }, { data: acesso }] = await Promise.all([
    supabase.from("fases").select("id, semana").not("semana", "is", null),
    supabase.from("portal_acessos").select("plano, liberar_ate, fim, portal_coortes(inicio)").eq("aluno_id", alunoId).maybeSingle(),
  ]);
  if (!fases?.length) return null;

  const a = acesso as unknown as AcessoRow | null;
  const inicio = a?.portal_coortes?.inicio ?? null;
  const teto = a?.plano === "semestral" ? SEMANA_FIM_SEMESTRAL : Infinity;
  const hoje = hojeISO();
  const encerrado = !!a?.fim && hoje > a.fim;
  const arquivado = encerrado && hoje > somaMeses(a!.fim!, MESES_CONSULTA);
  const diaRef = encerrado ? a!.fim! : hoje;
  const alcance = Math.min(Math.max(semanaNoDia(inicio, diaRef), a?.liberar_ate ?? 0), teto);

  const travas = new Map<string, Trava>();
  const consulta = new Set<string>();
  for (const f of fases as { id: string; semana: number }[]) {
    if (arquivado) travas.set(f.id, { tipo: "encerrado" });
    else if (f.semana > teto) travas.set(f.id, { tipo: "plano" });
    else if (f.semana > alcance) travas.set(f.id, encerrado ? { tipo: "encerrado" } : { tipo: "em_breve", abre: inicio ? aberturaDaSemana(inicio, f.semana) : null });
    else if (encerrado) consulta.add(f.id);
  }

  const ids = [...travas.keys(), ...consulta];
  const { data: mats } = ids.length
    ? await supabase.from("materiais").select("id, fase_id").in("fase_id", ids)
    : { data: [] as { id: string; fase_id: string }[] };
  const materiais = new Map<string, Trava>();
  const materiaisConsulta = new Set<string>();
  for (const m of mats ?? []) {
    const t = travas.get(m.fase_id as string);
    if (t) materiais.set(m.id, t);
    else materiaisConsulta.add(m.id);
  }
  return { fases: travas, consulta, materiais, materiaisConsulta };
}

/** Material aberto para este aluno (sem trava do calendário). */
export function abertoNoPortal(acesso: AcessoPortal | null, materialId: string) {
  return !acesso || !acesso.materiais.has(materialId);
}

/** A missão aceita entrega? (fechada se travada ou em modo consulta). */
export function missaoAberta(acesso: AcessoPortal | null, materialId: string) {
  return !acesso || (!acesso.materiais.has(materialId) && !acesso.materiaisConsulta.has(materialId));
}

export function textoTrava(t: Trava) {
  if (t.tipo === "plano") return "Disponível no plano anual";
  if (t.tipo === "encerrado") return "Plano encerrado";
  if (!t.abre) return "Abre quando a sua turma começar";
  const [, m, d] = t.abre.split("-");
  return `Abre em ${d}/${m}`;
}
