import type { createClient } from "@/lib/supabase/server";

// Usado nas páginas de admin (preview "ver como aluno") — o admin bypassa a
// RLS do clube, então checamos o acesso na aplicação, igual já fazemos pra
// materiais/cronograma/planner.
export async function getClubeAcessoParaAluno(
  supabase: Awaited<ReturnType<typeof createClient>>,
  alunoId: string
): Promise<boolean> {
  const [{ data: config }, { data: membros }, { data: turmasAcesso }, { data: alunoAcesso }] = await Promise.all([
    supabase.from("clube_config").select("visivel_todos").eq("id", 1).single(),
    supabase.from("turma_membros").select("turma_id").eq("aluno_id", alunoId),
    supabase.from("clube_turmas").select("turma_id"),
    supabase.from("clube_alunos").select("aluno_id").eq("aluno_id", alunoId),
  ]);

  if (config?.visivel_todos) return true;

  const turmaIds = new Set((membros ?? []).map((m) => m.turma_id));
  const temPorTurma = (turmasAcesso ?? []).some((t) => turmaIds.has(t.turma_id));
  const temIndividual = (alunoAcesso ?? []).length > 0;

  return temPorTurma || temIndividual;
}

type AlunoBasico = { id: string; nome: string; email: string };

// Lista de todos os alunos que têm acesso ao clube agora (via "todos",
// turma ou individual) — usado pra montar o resumo de confirmações no
// painel do admin.
export async function getAlunosComAcessoClube(
  supabase: Awaited<ReturnType<typeof createClient>>
): Promise<AlunoBasico[]> {
  const [{ data: config }, { data: turmasAcesso }, { data: alunoAcesso }, { data: todosAlunos }] =
    await Promise.all([
      supabase.from("clube_config").select("visivel_todos").eq("id", 1).single(),
      supabase.from("clube_turmas").select("turma_id"),
      supabase.from("clube_alunos").select("aluno_id"),
      supabase.from("profiles").select("id, nome, email").eq("role", "aluno").order("nome"),
    ]);

  const alunos = todosAlunos ?? [];
  if (config?.visivel_todos) return alunos;

  const turmaIds = (turmasAcesso ?? []).map((t) => t.turma_id);
  const alunoIdsIndividuais = new Set((alunoAcesso ?? []).map((a) => a.aluno_id));

  let alunoIdsPorTurma = new Set<string>();
  if (turmaIds.length > 0) {
    const { data: membros } = await supabase
      .from("turma_membros")
      .select("aluno_id")
      .in("turma_id", turmaIds);
    alunoIdsPorTurma = new Set((membros ?? []).map((m) => m.aluno_id));
  }

  return alunos.filter((a) => alunoIdsIndividuais.has(a.id) || alunoIdsPorTurma.has(a.id));
}

export type ResumoRsvpTema = {
  confirmados: AlunoBasico[];
  recusados: AlunoBasico[];
  pendentes: AlunoBasico[];
};

// Cruza os alunos com acesso ao clube com as respostas registradas pra um
// tema (encontro) específico, pra mentora ver quem vai, quem não vai e
// quem ainda não respondeu.
export async function getResumoRsvpTema(
  supabase: Awaited<ReturnType<typeof createClient>>,
  temaId: string
): Promise<ResumoRsvpTema> {
  const [alunosComAcesso, { data: rsvps }] = await Promise.all([
    getAlunosComAcessoClube(supabase),
    supabase.from("clube_rsvps").select("aluno_id, confirmado").eq("tema_id", temaId),
  ]);

  const rsvpMap = new Map((rsvps ?? []).map((r) => [r.aluno_id, r.confirmado]));

  const confirmados: AlunoBasico[] = [];
  const recusados: AlunoBasico[] = [];
  const pendentes: AlunoBasico[] = [];

  for (const aluno of alunosComAcesso) {
    const status = rsvpMap.get(aluno.id);
    if (status === true) confirmados.push(aluno);
    else if (status === false) recusados.push(aluno);
    else pendentes.push(aluno);
  }

  return { confirmados, recusados, pendentes };
}

// ── Clube do Prof: horário do encontro e prazo da confirmação ──────────────
export { NOME_CLUBE } from "@/lib/clube-nome";
export const HORAS_CONFIRMACAO = 24;

export type TemaClube = { id: string; data: string; hora: string | null; tema: string; descricao?: string | null; ficha_url?: string | null; idioma?: string | null };

// Início do encontro (horário de Brasília, UTC-3).
export function inicioEncontro(t: { data: string; hora: string | null }) {
  return new Date(`${t.data}T${(t.hora || "19:00").slice(0, 5)}:00-03:00`);
}
export function prazoConfirmacao(t: { data: string; hora: string | null }) {
  return new Date(inicioEncontro(t).getTime() - HORAS_CONFIRMACAO * 60 * 60 * 1000);
}
export function confirmacaoAberta(t: { data: string; hora: string | null }) {
  return Date.now() < prazoConfirmacao(t).getTime();
}
export function horaCurta(hora: string | null) {
  const [h, m] = (hora || "19:00").split(":");
  return m === "00" ? `${Number(h)}h` : `${Number(h)}h${m}`;
}
// "quarta, 3 fev · 19h"
export function quandoEncontro(t: { data: string; hora: string | null }) {
  const dia = new Intl.DateTimeFormat("pt-BR", { weekday: "long", day: "numeric", month: "short", timeZone: "UTC" })
    .format(new Date(t.data + "T12:00:00Z"))
    .replace("-feira", "")
    .replace(".", "");
  return `${dia} · ${horaCurta(t.hora)}`;
}
// "terça, 19h"
export function rotuloPrazo(t: { data: string; hora: string | null }) {
  const p = prazoConfirmacao(t);
  const dia = new Intl.DateTimeFormat("pt-BR", { weekday: "long", day: "numeric", month: "short", timeZone: "America/Sao_Paulo" })
    .format(p)
    .replace("-feira", "")
    .replace(".", "");
  const hora = new Intl.DateTimeFormat("pt-BR", { hour: "2-digit", minute: "2-digit", timeZone: "America/Sao_Paulo" }).format(p);
  return `${dia}, ${horaCurta(hora)}`;
}
// O encontro continua na lista até 2 horas depois do início.
export function encontroAindaVem(t: { data: string; hora: string | null }) {
  return Date.now() < inicioEncontro(t).getTime() + 2 * 60 * 60 * 1000;
}
