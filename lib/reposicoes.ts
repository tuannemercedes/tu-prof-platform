// Avisos de falta, reposições e relatório dos professores (especificação de 12/12/2026).
// As regras ficam no banco (funções avisar_falta, cancelar_aula_professor, converter_em_reposicao,
// agendar_reposicao); aqui ficam os rótulos e as contas do relatório.

// eslint-disable-next-line @typescript-eslint/no-explicit-any
type Db = any;

export type Cancelamento = "repor" | "sem_reposicao" | "professor" | "sem_credito";

export const ROTULO_CANCELAMENTO: Record<Cancelamento, string> = {
  repor: "Aviso no prazo · crédito de reposição",
  sem_reposicao: "Aula perdida · sem reposição (o professor recebe)",
  professor: "Cancelada pelo professor · crédito de reposição",
  sem_credito: "Aviso no prazo, além do limite do mês · sem crédito",
};

export const ROTULO_CREDITO: Record<string, string> = {
  disponivel: "Disponível",
  usado: "Usado",
  expirado: "Expirado",
  cancelado: "Cancelado",
};

export type ConfigReposicao = { prazo_horas: number; validade_dias: number; limites: Record<string, number> };

export async function configReposicao(supabase: Db): Promise<ConfigReposicao> {
  const { data } = await supabase.from("configuracoes").select("chave, valor").in("chave", ["reposicao_prazo_horas", "reposicao_validade_dias", "reposicao_limites"]);
  const m = new Map(((data ?? []) as { chave: string; valor: string }[]).map((x) => [x.chave, x.valor]));
  let limites: Record<string, number> = { "4": 1, "8": 2, padrao: 1 };
  try {
    limites = { ...limites, ...JSON.parse(m.get("reposicao_limites") ?? "{}") };
  } catch {}
  return { prazo_horas: Number(m.get("reposicao_prazo_horas") ?? 12) || 12, validade_dias: Number(m.get("reposicao_validade_dias") ?? 30) || 30, limites };
}

// ---------- relatório mensal dos professores ----------
export type AulaRel = {
  id: string;
  data: string;
  status: string;
  cancelamento: Cancelamento | null;
  reposicao_de: string | null;
  duracao_min: number | null;
  professor_id: string | null;
  turma_id: string | null;
  par_id: string | null;
};

export type LinhaProfessor = {
  professorId: string;
  nome: string;
  dadas: number;
  reposicoes: number;
  perdidas: number;
  canceladasProfessor: number;
  semPagamento: number; // avisos no prazo (com ou sem crédito): não pagos
  aRegistrar: number; // aulas passadas ainda «agendada»
  minutosPagos: number;
  valorHora: number | null;
  valor: number | null;
};

/** Aulas de um mês (no horário de Brasília), uma vez por aula (a dupla tem duas linhas com o mesmo par_id). */
export async function aulasDoMes(supabase: Db, mes: string) {
  const [a, m] = mes.split("-").map(Number);
  const inicio = new Date(Date.UTC(a, m - 1, 1, 3)).toISOString();
  const fim = new Date(Date.UTC(m === 12 ? a + 1 : a, m === 12 ? 0 : m, 1, 3)).toISOString();
  const { data } = await supabase
    .from("aulas")
    .select("id, data, status, cancelamento, reposicao_de, duracao_min, professor_id, turma_id, par_id, aluno_id, profiles!aulas_aluno_id_fkey(professor_id), turmas(professor_id)")
    .gte("data", inicio)
    .lt("data", fim)
    .limit(5000);
  const vistos = new Set<string>();
  const out: AulaRel[] = [];
  for (const x of (data ?? []) as (AulaRel & { profiles: { professor_id: string | null } | null; turmas: { professor_id: string | null } | null })[]) {
    if (x.par_id) {
      if (vistos.has(x.par_id)) continue;
      vistos.add(x.par_id);
    }
    out.push({ ...x, professor_id: x.professor_id ?? x.turmas?.professor_id ?? x.profiles?.professor_id ?? null });
  }
  return out;
}

export function relatorioProfessores(aulas: AulaRel[], nomes: Map<string, string>, valores: Map<string, number>): LinhaProfessor[] {
  const agora = new Date().toISOString();
  const por = new Map<string, LinhaProfessor>();
  for (const a of aulas) {
    if (!a.professor_id) continue;
    let l = por.get(a.professor_id);
    if (!l) {
      l = {
        professorId: a.professor_id,
        nome: nomes.get(a.professor_id) ?? "Professor",
        dadas: 0,
        reposicoes: 0,
        perdidas: 0,
        canceladasProfessor: 0,
        semPagamento: 0,
        aRegistrar: 0,
        minutosPagos: 0,
        valorHora: valores.get(a.professor_id) ?? null,
        valor: null,
      };
      por.set(a.professor_id, l);
    }
    const min = a.duracao_min ?? 60;
    if (a.status === "realizada") {
      if (a.reposicao_de) l.reposicoes++;
      else l.dadas++;
      l.minutosPagos += min;
    } else if (a.status === "cancelada") {
      if (a.cancelamento === "sem_reposicao") {
        l.perdidas++;
        l.minutosPagos += min;
      } else if (a.cancelamento === "professor") l.canceladasProfessor++;
      else l.semPagamento++;
    } else if (a.status === "agendada" && a.data < agora) l.aRegistrar++;
  }
  for (const l of por.values()) l.valor = l.valorHora !== null ? Math.round((l.minutosPagos / 60) * l.valorHora * 100) / 100 : null;
  return [...por.values()].sort((x, y) => x.nome.localeCompare(y.nome));
}

export const horas = (min: number) => `${Math.floor(min / 60)}h${min % 60 ? String(min % 60).padStart(2, "0") : ""}`;
export const moedaBR = (v: number) => v.toLocaleString("pt-BR", { style: "currency", currency: "BRL" });
