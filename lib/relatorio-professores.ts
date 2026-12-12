import { aulasDoMes, relatorioProfessores } from "@/lib/reposicoes";

// eslint-disable-next-line @typescript-eslint/no-explicit-any
type Db = any;

export function mesAtualBR() {
  return new Intl.DateTimeFormat("en-CA", { timeZone: "America/Bahia", year: "numeric", month: "2-digit" }).format(new Date());
}
export const mesValidoRel = (m?: string | null) => (m && /^\d{4}-\d{2}$/.test(m) ? m : null);
export function deslocarMes(mes: string, n: number) {
  const [a, m] = mes.split("-").map(Number);
  const d = new Date(Date.UTC(a, m - 1 + n, 1));
  return `${d.getUTCFullYear()}-${String(d.getUTCMonth() + 1).padStart(2, "0")}`;
}

export async function getRelatorioProfessores(supabase: Db, mes: string) {
  const [aulas, { data: equipe }, { data: valores }] = await Promise.all([
    aulasDoMes(supabase, mes),
    supabase.from("profiles").select("id, nome").in("role", ["admin", "professor"]),
    supabase.from("equipe_valores").select("professor_id, valor_hora"),
  ]);
  const nomes = new Map(((equipe ?? []) as { id: string; nome: string | null }[]).map((p) => [p.id, p.nome ?? "Equipe"]));
  const vals = new Map(((valores ?? []) as { professor_id: string; valor_hora: number }[]).map((v) => [v.professor_id, Number(v.valor_hora)]));
  return { linhas: relatorioProfessores(aulas, nomes, vals), equipe: (equipe ?? []) as { id: string; nome: string | null }[], valores: vals };
}
