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
