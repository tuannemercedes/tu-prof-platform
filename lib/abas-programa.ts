// Abas da lista de alunos: uma por programa, com os grupos de empresa juntos em «Corporate».

export type TurmaAba = { id: string; nome: string; empresa_id?: string | null };
export type Aba = { chave: string; nome: string; n: number };

export const ABA_TODOS = "todos";
const CORPORATE = "corporate";
const SEM = "sem";

export function chaveDaTurma(t: TurmaAba) {
  return t.empresa_id ? CORPORATE : t.id;
}

// `turmas` já vem na ordem dos programas; `deCada` diz as turmas de cada aluno.
export function montarAbas(turmas: TurmaAba[], deCada: TurmaAba[][]): Aba[] {
  const conta = new Map<string, number>();
  let sem = 0;
  for (const ts of deCada) {
    const chaves = new Set(ts.map(chaveDaTurma));
    if (!chaves.size) sem++;
    chaves.forEach((c) => conta.set(c, (conta.get(c) ?? 0) + 1));
  }
  const abas: Aba[] = [{ chave: ABA_TODOS, nome: "Todos", n: deCada.length }];
  for (const t of turmas) {
    if (t.empresa_id) continue;
    const n = conta.get(t.id) ?? 0;
    if (n) abas.push({ chave: t.id, nome: t.nome, n });
  }
  if (conta.get(CORPORATE)) abas.push({ chave: CORPORATE, nome: "Corporate", n: conta.get(CORPORATE)! });
  if (sem) abas.push({ chave: SEM, nome: "Sem programa", n: sem });
  return abas;
}

export function estaNaAba(chave: string, ts: TurmaAba[]) {
  if (chave === ABA_TODOS) return true;
  if (chave === SEM) return ts.length === 0;
  return ts.some((t) => chaveDaTurma(t) === chave);
}

export function bateBusca(q: string, ...textos: (string | null | undefined)[]) {
  if (!q) return true;
  const norm = (x: string) =>
    x
      .normalize("NFD")
      .replace(/\p{Diacritic}/gu, "")
      .toLowerCase();
  const alvo = norm(q.trim());
  return textos.some((t) => t && norm(t).includes(alvo));
}
