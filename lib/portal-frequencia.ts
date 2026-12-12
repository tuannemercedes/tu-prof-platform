// Frequência nos Encontros dos Portais (tabela portal_presencas).
// Conta só os Encontros registrados para a turma: presenças ÷ Encontros registrados.

/** Semanas com Encontro ao vivo: capítulos e ritos. Recessos (13, 26, 39) têm só o checkpoint individual. */
export const SEMANAS_ENCONTRO = Array.from({ length: 50 }, (_, i) => i + 1).filter((s) => ![13, 26, 39].includes(s));

export const FREQUENCIA_PADRAO = 75;

// eslint-disable-next-line @typescript-eslint/no-explicit-any
type Db = any;

export async function frequenciaMinima(supabase: Db): Promise<number> {
  const { data } = await supabase.from("configuracoes").select("valor").eq("chave", "portal_frequencia_minima").maybeSingle();
  const n = Number(data?.valor);
  return Number.isFinite(n) && n > 0 && n <= 100 ? n : FREQUENCIA_PADRAO;
}

export type Frequencia = { foi: number; de: number; pct: number | null };

/** Frequência de cada aluno de uma turma (coorte) num programa. */
export async function frequenciasDaCoorte(supabase: Db, turmaId: string, coorteId: string, ateSemana = 53) {
  const { data } = await supabase
    .from("portal_presencas")
    .select("semana, aluno_id, presente")
    .eq("turma_id", turmaId)
    .eq("coorte_id", coorteId)
    .lte("semana", ateSemana);
  const linhas = (data ?? []) as { semana: number; aluno_id: string; presente: boolean }[];
  const registradas = new Set(linhas.map((l) => l.semana));
  const porAluno = new Map<string, number>();
  for (const l of linhas) if (l.presente) porAluno.set(l.aluno_id, (porAluno.get(l.aluno_id) ?? 0) + 1);
  const de = registradas.size;
  const de_aluno = (alunoId: string): Frequencia => {
    const foi = porAluno.get(alunoId) ?? 0;
    return { foi, de, pct: de ? Math.round((foi / de) * 100) : null };
  };
  return { semanas: [...registradas].sort((a, b) => a - b), linhas, de: de_aluno };
}

/** Frequência de um aluno no programa, na turma dele. */
export async function frequenciaDoAluno(supabase: Db, turmaId: string, alunoId: string, ateSemana = 53): Promise<Frequencia & { coorteId: string | null }> {
  const { data: a } = await supabase.from("portal_acessos").select("coorte_id").eq("aluno_id", alunoId).maybeSingle();
  if (!a?.coorte_id) return { foi: 0, de: 0, pct: null, coorteId: null };
  const f = await frequenciasDaCoorte(supabase, turmaId, a.coorte_id, ateSemana);
  return { ...f.de(alunoId), coorteId: a.coorte_id };
}

/** Semana do rito final ao vivo (Travessia Final / The Crossing). */
export const SEMANA_RITO_FINAL = 50;

export type Sugestao = {
  tipo: "conclusao" | "participacao";
  escopo: string | null;
  motivo: string;
};

/**
 * Regra do certificado dos Portais (Documento 4):
 * conclusão = rito final feito + frequência mínima; senão, participação com o período cursado;
 * quem sai no fim do semestral recebe a participação dos dois primeiros capítulos.
 */
export function sugerirCertificado(o: {
  ingles: boolean;
  plano: string | null;
  ritoFeito: boolean;
  pct: number | null;
  minima: number;
}): Sugestao {
  if (o.plano === "semestral")
    return {
      tipo: "participacao",
      escopo: o.ingles ? "os Capítulos I e II (Express e Connect)" : "os Capítulos I e II (Expressar e Conectar)",
      motivo: "Plano semestral: participação dos dois primeiros capítulos.",
    };
  const rito = o.ingles ? "Crossing" : "Travessia Final";
  const freqOk = o.pct !== null && o.pct >= o.minima;
  if (o.ritoFeito && freqOk) return { tipo: "conclusao", escopo: null, motivo: `${rito} feito e frequência de ${o.pct}%.` };
  const faltas = [!o.ritoFeito ? `${rito} não registrado` : null, !freqOk ? `frequência ${o.pct === null ? "sem registro" : `de ${o.pct}%`} (mínimo ${o.minima}%)` : null]
    .filter(Boolean)
    .join(" e ");
  return { tipo: "participacao", escopo: null, motivo: `Participação: ${faltas}.` };
}
