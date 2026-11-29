import type { createClient } from "@/lib/supabase/server";
import { diaISO } from "@/lib/datas";

type Supa = Awaited<ReturnType<typeof createClient>>;

export type Contrato = {
  id: string;
  descricao: string | null;
  idioma: string;
  valor_mensal: number | null;
  max_acessos: number | null;
  aulas_mes: number | null;
  inicio: string | null;
  fim: string | null;
  observacoes: string | null;
};

export type Participante = { id: string; nome: string; email: string };

export type AulaGrupo = {
  id: string;
  turmaId: string;
  data: string | null;
  tema: string;
  resumo: string | null;
  status: string;
  presentes: string[]; // ids de quem foi
  temChamada: boolean;
  previa: unknown;
  vistas: string[]; // ids de quem abriu a prévia
};

export type Grupo = {
  id: string;
  nome: string;
  idioma: string;
  professorId: string | null;
  participantes: Participante[];
  aulas: AulaGrupo[];
};

export type Empresa = {
  id: string;
  nome: string;
  contato_nome: string | null;
  contato_email: string | null;
  contato_telefone: string | null;
  observacoes: string | null;
  contratos: Contrato[];
  grupos: Grupo[];
};

// Contrato que vale hoje (ou o mais recente, se nenhum estiver em vigor).
export function contratoAtual(contratos: Contrato[]) {
  const hoje = diaISO(new Date());
  const vigentes = contratos.filter((c) => (!c.inicio || c.inicio <= hoje) && (!c.fim || c.fim >= hoje));
  const ordem = (a: Contrato, b: Contrato) => ((a.inicio ?? "") < (b.inicio ?? "") ? 1 : -1);
  return [...vigentes].sort(ordem)[0] ?? [...contratos].sort(ordem)[0] ?? null;
}

export function moeda(v: number | null) {
  if (v == null) return "—";
  return new Intl.NumberFormat("pt-BR", { style: "currency", currency: "BRL" }).format(v);
}

export function dataCurta(iso: string | null) {
  if (!iso) return "—";
  const [a, m, d] = iso.slice(0, 10).split("-");
  return `${d}/${m}/${a}`;
}

// Frequência: das aulas realizadas com chamada, em quantas a pessoa esteve.
export function frequencia(aulas: AulaGrupo[], alunoId?: string) {
  const comChamada = aulas.filter((a) => a.status === "realizada" && a.temChamada);
  if (!comChamada.length) return null;
  if (alunoId) {
    const foi = comChamada.filter((a) => a.presentes.includes(alunoId)).length;
    return { foi, de: comChamada.length, pct: Math.round((foi / comChamada.length) * 100) };
  }
  const media = comChamada.reduce((s, a) => s + a.presentes.length, 0) / comChamada.length;
  return { media: Math.round(media * 10) / 10, aulas: comChamada.length };
}

export async function getEmpresas(supabase: Supa, empresaId?: string): Promise<Empresa[]> {
  let q = supabase
    .from("empresas")
    .select(
      "id, nome, contato_nome, contato_email, contato_telefone, observacoes, contratos(id, descricao, idioma, valor_mensal, max_acessos, aulas_mes, inicio, fim, observacoes)"
    )
    .order("nome");
  if (empresaId) q = q.eq("id", empresaId);
  const { data: empresas } = await q;
  if (!empresas?.length) return [];

  const ids = empresas.map((e) => e.id);
  const { data: turmas } = await supabase
    .from("turmas")
    .select("id, nome, idioma, professor_id, empresa_id, turma_membros(aluno_id, profiles(id, nome, email))")
    .in("empresa_id", ids)
    .order("nome");
  const turmaIds = (turmas ?? []).map((t) => t.id);
  const [{ data: aulas }, { data: presencas }, { data: vistas }] = turmaIds.length
    ? await Promise.all([
        supabase
          .from("aulas")
          .select("id, turma_id, data, tema, resumo, status, previa")
          .in("turma_id", turmaIds)
          .order("data", { ascending: true }),
        supabase.from("presencas").select("aula_id, aluno_id, presente"),
        supabase.from("previa_vistas").select("aula_id, aluno_id"),
      ])
    : [{ data: [] }, { data: [] }, { data: [] }];
  const vistasDe = new Map<string, string[]>();
  (vistas ?? []).forEach((x) => vistasDe.set(x.aula_id, [...(vistasDe.get(x.aula_id) ?? []), x.aluno_id]));

  const chamada = new Map<string, string[]>();
  (presencas ?? []).forEach((p) => {
    if (!chamada.has(p.aula_id)) chamada.set(p.aula_id, []);
    if (p.presente) chamada.get(p.aula_id)!.push(p.aluno_id);
  });
  const comChamada = new Set((presencas ?? []).map((p) => p.aula_id));

  return empresas.map((e) => ({
    id: e.id,
    nome: e.nome,
    contato_nome: e.contato_nome,
    contato_email: e.contato_email,
    contato_telefone: e.contato_telefone,
    observacoes: e.observacoes,
    contratos: ((e.contratos ?? []) as Contrato[]).map((c) => ({ ...c, valor_mensal: c.valor_mensal == null ? null : Number(c.valor_mensal) })),
    grupos: (turmas ?? [])
      .filter((t) => t.empresa_id === e.id)
      .map((t) => ({
        id: t.id,
        nome: t.nome,
        idioma: t.idioma,
        professorId: t.professor_id,
        participantes: ((t.turma_membros ?? []) as unknown as { profiles: Participante | null }[])
          .map((m) => m.profiles)
          .filter((p): p is Participante => !!p)
          .map((p) => ({ id: p.id, nome: p.nome || p.email, email: p.email }))
          .sort((a, b) => a.nome.localeCompare(b.nome)),
        aulas: (aulas ?? [])
          .filter((a) => a.turma_id === t.id)
          .map((a) => ({
            id: a.id,
            turmaId: t.id,
            data: a.data,
            tema: a.tema,
            resumo: a.resumo,
            status: a.status,
            presentes: chamada.get(a.id) ?? [],
            temChamada: comChamada.has(a.id),
            previa: a.previa,
            vistas: vistasDe.get(a.id) ?? [],
          })),
      })),
  }));
}

// Consumo do contrato: aulas feitas × previstas (no mês e desde o início) e dias até o fim.
export function consumoContrato(c: Contrato | null, grupos: Grupo[], hoje = diaISO(new Date())) {
  if (!c) return null;
  const doContrato = grupos.filter((g) => !c.idioma || g.idioma === c.idioma || c.idioma === "espanhol_ingles");
  const feitas = doContrato.flatMap((g) => g.aulas).filter((a) => a.status === "realizada" && a.data);
  const mes = hoje.slice(0, 7);
  const mesFeitas = feitas.filter((a) => diaISO(a.data!).slice(0, 7) === mes).length;
  const desde = c.inicio ?? null;
  const totalFeitas = feitas.filter((a) => !desde || diaISO(a.data!) >= desde).length;
  let mesesCorridos = 0;
  if (desde && desde <= hoje) {
    const [a1, m1] = desde.split("-").map(Number);
    const [a2, m2] = hoje.split("-").map(Number);
    mesesCorridos = (a2 - a1) * 12 + (m2 - m1) + 1;
  }
  const totalPrevistas = c.aulas_mes ? c.aulas_mes * mesesCorridos : null;
  const diasParaFim = c.fim ? Math.round((Date.parse(c.fim) - Date.parse(hoje)) / 86400000) : null;
  return {
    mesFeitas,
    mesPrevistas: c.aulas_mes,
    totalFeitas,
    totalPrevistas,
    diasParaFim,
    renovar: diasParaFim != null && diasParaFim >= 0 && diasParaFim <= 30,
  };
}
