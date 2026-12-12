// Relatório final do O Portal · Inglês (Documento 4): oito partes + English summary.
import { configEvolucaoAluno, nivel, type Nivel } from "@/lib/evolucao";
import { periodo } from "@/lib/certificados";

export type DadosRelatorioFinal = {
  cargo?: string; // 1 · cargo e empresa, se o aluno autorizar
  area?: string; // 1 · área do kit
  crossing?: string; // 1 · título do Crossing
  quem_voce_e?: string; // 2 · espelho em português × Crossing
  gravacoes?: Record<string, string>; // 3 · uma frase por marco
  dimensoes?: string; // 4 · comentário curto
  mudou?: string; // 5 · 3 a 5 itens, um por linha
  fortes?: string; // 6 · 2 pontos fortes, um por linha
  rec_tecnica?: string; // 7
  rec_pratica?: string;
  rec_carreira?: string;
  en_recordings?: string; // English summary (partes 3 a 6, sem notas)
  en_progress?: string;
  en_work?: string;
  en_strengths?: string;
  professor?: string; // assinatura do English summary
};

export const MARCOS = [
  ["atrium", "The Atrium"],
  ["first_voice", "First Voice"],
  ["milestone2", "Milestone II"],
  ["milestone3", "Milestone III"],
  ["crossing", "The Crossing"],
] as const;

// eslint-disable-next-line @typescript-eslint/no-explicit-any
type Db = any;

export async function getRelatorioFinal(supabase: Db, alunoId: string, turmaId: string) {
  const [{ data: aluno }, { data: turma }, { data: rel }, { data: acesso }, { data: cks }, { data: cert }, { data: regua }] = await Promise.all([
    supabase.from("profiles").select("id, nome").eq("id", alunoId).maybeSingle(),
    supabase.from("turmas").select("id, nome").eq("id", turmaId).maybeSingle(),
    supabase.from("relatorios_finais").select("*").eq("aluno_id", alunoId).eq("turma_id", turmaId).maybeSingle(),
    supabase.from("portal_acessos").select("coorte_id, fim, portal_coortes(nome, inicio)").eq("aluno_id", alunoId).maybeSingle(),
    supabase.from("checkpoints").select("data, niveis").eq("aluno_id", alunoId).eq("turma_id", turmaId).order("data"),
    supabase.from("certificados").select("codigo, tipo, travessia, inicio, fim").eq("aluno_id", alunoId).eq("turma_id", turmaId).order("emitido_em", { ascending: false }).limit(1).maybeSingle(),
    configEvolucaoAluno(supabase, alunoId, "ingles"),
  ]);
  const coorte = (acesso?.portal_coortes ?? null) as { nome: string; inicio: string } | null;
  const lista = (cks ?? []) as { data: string; niveis: Record<string, number> | null }[];
  const r = regua.regua as { competencias: string[]; niveis: readonly Nivel[]; turmaId: string | null };
  const niveis = r.turmaId === turmaId ? r.niveis : undefined;
  const primeiro = lista[0]?.niveis ?? {};
  const ultimo = lista.length > 1 ? (lista[lista.length - 1].niveis ?? {}) : {};
  const dimensoes = (r.turmaId === turmaId ? r.competencias : Object.keys(primeiro)).map((d) => ({
    nome: d,
    inicio: primeiro[d] ? (nivel(primeiro[d], niveis)?.rotulo ?? String(primeiro[d])) : null,
    fim: ultimo[d] ? (nivel(ultimo[d], niveis)?.rotulo ?? String(ultimo[d])) : null,
    inicioN: primeiro[d] ?? null,
    fimN: ultimo[d] ?? null,
  }));
  const dados = (rel?.dados ?? {}) as DadosRelatorioFinal;
  return {
    aluno: aluno as { id: string; nome: string | null } | null,
    turma: turma as { id: string; nome: string } | null,
    relatorio: rel as { id: string; dados: DadosRelatorioFinal; mensagem_tuanne: string | null; publicado_em: string | null } | null,
    dados,
    coorte,
    periodo: periodo(cert?.inicio ?? coorte?.inicio ?? null, cert?.fim ?? acesso?.fim ?? null),
    certificado: cert as { codigo: string; tipo: string; travessia: string | null } | null,
    crossing: dados.crossing || cert?.travessia || null,
    dimensoes,
    temCheckpoints: lista.length > 0,
  };
}
export type RelatorioFinal = Awaited<ReturnType<typeof getRelatorioFinal>>;
