export type Nivel = { valor: number; rotulo: string; texto: string; barra: string };

export const NIVEIS: readonly Nivel[] = [
  { valor: 1, rotulo: "Travando", texto: "var(--danger-text)", barra: "#c2553e" },
  { valor: 2, rotulo: "Em progresso", texto: "var(--gold-text)", barra: "#c9a24d" },
  { valor: 3, rotulo: "Segura", texto: "var(--success-text)", barra: "#2e8a61" },
];

export const COMPETENCIAS_PADRAO = ["Falar em reuniões", "Entender o que dizem", "Escrever e-mails", "Apresentar"];

export function lerCompetencias(valor: string | null | undefined): string[] {
  try {
    const lista = JSON.parse(valor || "");
    if (Array.isArray(lista) && lista.every((x) => typeof x === "string") && lista.length) return lista;
  } catch {}
  return COMPETENCIAS_PADRAO;
}

// Os três níveis têm cores fixas; os nomes podem ser trocados em Configurações → Ferramentas.
export function lerNiveis(valor: string | null | undefined): Nivel[] {
  try {
    const nomes = JSON.parse(valor || "");
    if (Array.isArray(nomes) && nomes.length === NIVEIS.length && nomes.every((x) => typeof x === "string" && x.trim()))
      return NIVEIS.map((n, i) => ({ ...n, rotulo: String(nomes[i]).trim() }));
  } catch {}
  return [...NIVEIS];
}

export function nivel(v: unknown, niveis: readonly Nivel[] = NIVEIS) {
  return niveis.find((n) => n.valor === Number(v)) ?? null;
}

// Lê competências e nomes dos níveis de uma vez. Devolve no mesmo formato de
// uma consulta (data.valor = competências) para encaixar nos Promise.all.
// eslint-disable-next-line @typescript-eslint/no-explicit-any
export async function configEvolucao(supabase: any) {
  const { data } = await supabase.from("configuracoes").select("chave, valor").in("chave", ["competencias", "niveis_rotulos"]);
  const v = (k: string) => ((data ?? []) as { chave: string; valor: string | null }[]).find((r) => r.chave === k)?.valor ?? null;
  return { data: { valor: v("competencias"), niveis: lerNiveis(v("niveis_rotulos")) } };
}

// ---------- Régua por programa ----------
// Um programa (turma) pode ter competências e níveis próprios (turmas.regua),
// como O Portal. Sem isso, vale o padrão de Configurações. Mentoria e Corporate
// não têm régua própria e seguem exatamente como antes.

export type Regua = {
  competencias: string[];
  niveis: Nivel[];
  turmaId: string | null; // null = régua padrão
  programa: string | null;
  ficha: string | null; // "portal" = ficha completa do checkpoint do Portal
};

type ReguaBruta = { competencias?: unknown; niveis?: unknown; ficha?: unknown } | null;

export function lerRegua(r: ReguaBruta): Pick<Regua, "competencias" | "niveis" | "ficha"> | null {
  if (!r || !Array.isArray(r.competencias) || !Array.isArray(r.niveis)) return null;
  const competencias = r.competencias.filter((x): x is string => typeof x === "string" && !!x.trim());
  const niveis = (r.niveis as { rotulo?: unknown; barra?: unknown; texto?: unknown }[])
    .filter((n) => n && typeof n.rotulo === "string")
    .map((n, i) => ({
      valor: i + 1,
      rotulo: String(n.rotulo),
      barra: typeof n.barra === "string" ? n.barra : "#c9a24d",
      texto: typeof n.texto === "string" ? n.texto : "var(--gold-text)",
    }));
  if (!competencias.length || !niveis.length) return null;
  return { competencias, niveis, ficha: typeof r.ficha === "string" ? r.ficha : null };
}

// Régua de um aluno: a do primeiro programa dele que tem régua própria (no idioma
// pedido, quando houver idioma); senão, a padrão. Mesmo formato de configEvolucao
// (data.valor = competências em JSON) para encaixar nos Promise.all, mais data.regua.
// eslint-disable-next-line @typescript-eslint/no-explicit-any
export async function configEvolucaoAluno(supabase: any, alunoId: string, idioma?: string | null) {
  const [{ data: padrao }, { data: membros }] = await Promise.all([
    configEvolucao(supabase),
    supabase.from("turma_membros").select("turmas(id, nome, idioma, regua)").eq("aluno_id", alunoId),
  ]);
  const programas = ((membros ?? []) as { turmas: { id: string; nome: string; idioma: string | null; regua: ReguaBruta } | null }[])
    .map((m) => m.turmas)
    .filter((t): t is NonNullable<typeof t> => !!t && !!lerRegua(t.regua))
    .filter((t) => !idioma || !t.idioma || t.idioma === idioma);
  const t = programas[0];
  const propria = t ? lerRegua(t.regua) : null;
  const reguaPadrao: Regua = { competencias: lerCompetencias(padrao.valor), niveis: padrao.niveis, turmaId: null, programa: null, ficha: null };
  const regua: Regua = t && propria ? { ...propria, turmaId: t.id, programa: t.nome } : reguaPadrao;
  return { data: { valor: JSON.stringify(regua.competencias), niveis: regua.niveis, regua, padrao: reguaPadrao } };
}

// Escolhe a régua para mostrar uma lista de checkpoints: a do programa, se já houver
// checkpoint nela; senão, a padrão com os checkpoints antigos (nada some da tela).
export function checkpointsNaRegua<T extends { turma_id?: string | null }>(todos: T[], regua: Regua, padrao: Regua) {
  const proprios = todos.filter((c) => daRegua(c, regua));
  if (proprios.length || !regua.turmaId) return { lista: proprios, regua };
  return { lista: todos.filter((c) => daRegua(c, padrao)), regua: padrao };
}

// Um checkpoint pertence à régua do aluno quando foi feito nela (turma_id igual;
// null = padrão). Assim os checkpoints antigos continuam lidos na régua antiga.
export const daRegua = (c: { turma_id?: string | null }, r: Pick<Regua, "turmaId">) => (c.turma_id ?? null) === r.turmaId;

// Ficha do checkpoint do Portal (checkpoints.detalhes).
export type DetalhesPortal = {
  momento?: "regular" | "semana13" | "semana26" | "semana39";
  habilidade?: string; // habilidade do capítulo, em uma frase, com o efeito no interlocutor
  evidencias?: Record<string, string>;
  espelho?: string; // onde o aluno já é na outra língua quem é em português, e onde ainda não
  frases?: string[]; // até 3 frases que viraram dele no capítulo (Phrasebank / minhas frases)
  ponto_forte?: string;
  focos?: string[];
  meta?: string;
  habito?: string;
  continuidade?: "segue" | "nao_segue" | "vai_pensar";
  continuidade_data?: string;
  travessia_candidata?: string; // registro antigo (um campo só)
  candidatas?: string[]; // semana 39: duas ou três situações candidatas ao rito final
};

/** Nome do rito final de cada Portal. */
export const ritoFinal = (idioma?: string | null) => (idioma === "ingles" ? "Crossing" : "Travessia");

export const ROTULO_CONTINUIDADE = { segue: "Segue", nao_segue: "Não segue", vai_pensar: "Vai pensar" } as const;
