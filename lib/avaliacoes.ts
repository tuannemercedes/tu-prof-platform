import type { createClient } from "@/lib/supabase/server";
import { doIdioma, type Idioma } from "@/lib/idioma";

type Db = Awaited<ReturnType<typeof createClient>>;

export const ROTULO_NOTA = ["", "Fraca", "Regular", "Boa", "Muito boa", "Excelente"] as const;
export const INTERVALO_PADRAO = 30;
const DIA = 86_400_000;
// Só pede a avaliação de uma aula recente (até 7 dias depois).
const JANELA_DIAS = 7;

export async function intervaloAvaliacao(supabase: Db) {
  const { data } = await supabase.from("configuracoes").select("valor").eq("chave", "avaliacao_intervalo_dias").maybeSingle();
  return Number(data?.valor) || INTERVALO_PADRAO;
}

export type AvaliacaoPendente = { aulaId: string; tema: string; data: string };

// A aula individual mais recente que o aluno pode avaliar agora, ou null.
// Regra: no máximo um pedido a cada N dias (responder ou «Agora não» contam igual).
export async function avaliacaoPendente(supabase: Db, alunoId: string, idioma: Idioma): Promise<AvaliacaoPendente | null> {
  const [intervalo, { data: ultima }, { data: aulas }] = await Promise.all([
    intervaloAvaliacao(supabase),
    supabase.from("avaliacoes_aula").select("criado_em").eq("aluno_id", alunoId).order("criado_em", { ascending: false }).limit(1).maybeSingle(),
    supabase
      .from("aulas")
      .select("id, tema, data, idioma")
      .eq("aluno_id", alunoId)
      .eq("status", "realizada")
      .gte("data", new Date(Date.now() - JANELA_DIAS * DIA).toISOString())
      .lte("data", new Date().toISOString())
      .order("data", { ascending: false })
      .limit(5),
  ]);
  if (ultima && Date.now() - Date.parse(ultima.criado_em) < intervalo * DIA) return null;
  const aula = (aulas ?? []).find((a) => doIdioma(a.idioma, idioma));
  if (!aula?.data) return null;
  return { aulaId: aula.id, tema: aula.tema, data: aula.data };
}
