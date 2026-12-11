import type { createClient } from "@/lib/supabase/server";

type Supa = Awaited<ReturnType<typeof createClient>>;

/** Última semana do plano semestral (Átrio + Capítulos I e II, até o Marco II). */
export const SEMANA_FIM_SEMESTRAL = 26;
/** Depois do fim do plano, o material das semanas cursadas fica aberto para consulta por estes meses. */
export const MESES_CONSULTA = 6;

export type Trava =
  | { tipo: "em_breve"; abre: string | null } // ainda não chegou no calendário (abre = data ISO, se a turma já tem início)
  | { tipo: "plano" } // fora do plano do aluno (semestral)
  | { tipo: "encerrado" } // plano terminou
  | { tipo: "sequencia"; depois: string } // programa em sequência: abre quando o módulo anterior for concluído
  | { tipo: "devolutiva"; de: string }; // abre com a devolutiva da equipe (Desafio da Ampliação, Desafio Final)

export type AcessoPortal = {
  /** Trava de cada fase do calendário (fases abertas não aparecem). */
  fases: Map<string, Trava>;
  /** Fases abertas só para consulta: as missões não aceitam entrega. */
  consulta: Set<string>;
  /** Material -> trava (via fase), para filtrar listas. */
  materiais: Map<string, Trava>;
  materiaisConsulta: Set<string>;
  /** Módulos inteiros travados pela sequência do programa. */
  modulos: Map<string, Trava>;
  /** Módulos concluídos nos programas em sequência (entrega do Checkpoint). */
  concluidos: Set<string>;
};

type AcessoRow = {
  plano: "semestral" | "anual";
  liberar_ate: number | null;
  fim: string | null;
  portal_coortes: { inicio: string } | null;
};

const DIA = 86_400_000;

function hojeISO() {
  // Dia de hoje no fuso da Tu Prof.
  return new Intl.DateTimeFormat("en-CA", { timeZone: "America/Bahia" }).format(new Date());
}

function somaDias(iso: string, dias: number) {
  return new Date(Date.parse(iso + "T12:00:00Z") + dias * DIA).toISOString().slice(0, 10);
}

function somaMeses(iso: string, meses: number) {
  const d = new Date(iso + "T12:00:00Z");
  d.setUTCMonth(d.getUTCMonth() + meses);
  return d.toISOString().slice(0, 10);
}

/** Data em que a semana n abre (a semana 1 abre no início da turma). */
export function aberturaDaSemana(inicio: string, n: number) {
  return somaDias(inicio, Math.max(0, n - 1) * 7);
}

/** Última semana aberta pelo calendário numa data. Antes do início, só a semana 0 (Átrio). */
function semanaNoDia(inicio: string | null, dia: string) {
  if (!inicio || dia < inicio) return 0;
  return Math.floor((Date.parse(dia) - Date.parse(inicio)) / DIA / 7) + 1;
}

/**
 * Regras do Portal para um aluno.
 * - Semana n abre na data da turma (semana 1 = início; o Átrio, semana 0, abre desde a matrícula).
 * - Semanas passadas ficam abertas; a equipe pode liberar antes (liberar_ate).
 * - Semestral: só até a semana 26. Anual: tudo.
 * - Depois do fim do plano: o que ele cursou fica para consulta por 6 meses (missões fechadas); depois, arquiva.
 * Só vale para fases com semana definida. Retorna null quando o aluno não tem nenhuma fase do calendário.
 */
export async function getAcessoPortal(supabase: Supa, alunoId: string): Promise<AcessoPortal | null> {
  const [cal, seq] = await Promise.all([calendario(supabase, alunoId), sequencia(supabase, alunoId)]);
  if (!cal && !seq.modulos.size && !seq.concluidos.size && !seq.materiais.size) return null;
  const r = cal ?? { fases: new Map(), consulta: new Set<string>(), materiais: new Map(), materiaisConsulta: new Set<string>(), modulos: new Map(), concluidos: new Set<string>() };
  for (const [id, t] of seq.materiais) if (!r.materiais.has(id)) r.materiais.set(id, t);
  r.modulos = seq.modulos;
  r.concluidos = seq.concluidos;
  return r;
}

async function calendario(supabase: Supa, alunoId: string): Promise<AcessoPortal | null> {
  const [{ data: fases }, { data: acesso }] = await Promise.all([
    supabase.from("fases").select("id, semana").not("semana", "is", null),
    supabase.from("portal_acessos").select("plano, liberar_ate, fim, portal_coortes(inicio)").eq("aluno_id", alunoId).maybeSingle(),
  ]);
  if (!fases?.length) return null;

  const a = acesso as unknown as AcessoRow | null;
  const inicio = a?.portal_coortes?.inicio ?? null;
  const teto = a?.plano === "semestral" ? SEMANA_FIM_SEMESTRAL : Infinity;
  const hoje = hojeISO();
  const encerrado = !!a?.fim && hoje > a.fim;
  const arquivado = encerrado && hoje > somaMeses(a!.fim!, MESES_CONSULTA);
  const diaRef = encerrado ? a!.fim! : hoje;
  const alcance = Math.min(Math.max(semanaNoDia(inicio, diaRef), a?.liberar_ate ?? 0), teto);

  const travas = new Map<string, Trava>();
  const consulta = new Set<string>();
  for (const f of fases as { id: string; semana: number }[]) {
    if (arquivado) travas.set(f.id, { tipo: "encerrado" });
    else if (f.semana > teto) travas.set(f.id, { tipo: "plano" });
    else if (f.semana > alcance) travas.set(f.id, encerrado ? { tipo: "encerrado" } : { tipo: "em_breve", abre: inicio ? aberturaDaSemana(inicio, f.semana) : null });
    else if (encerrado) consulta.add(f.id);
  }

  const ids = [...travas.keys(), ...consulta];
  const { data: mats } = ids.length
    ? await supabase.from("materiais").select("id, fase_id").in("fase_id", ids)
    : { data: [] as { id: string; fase_id: string }[] };
  const materiais = new Map<string, Trava>();
  const materiaisConsulta = new Set<string>();
  for (const m of mats ?? []) {
    const t = travas.get(m.fase_id as string);
    if (t) materiais.set(m.id, t);
    else materiaisConsulta.add(m.id);
  }
  return { fases: travas, consulta, materiais, materiaisConsulta, modulos: new Map(), concluidos: new Set<string>() };
}

/**
 * Programas em sequência (ex.: Espanhol Chave): o primeiro módulo está sempre aberto; cada um dos seguintes abre
 * quando o anterior é concluído. Concluir = entregar o item que fecha o módulo (o Checkpoint); se o módulo não tem esse item,
 * entregar todas as suas missões (ex.: as gravações do "Comece aqui"). A equipe pode liberar um módulo à mão.
 * Não vale para quem recebeu o programa por estar em outro que o inclui (mentoria, Portal…).
 */
async function sequencia(supabase: Supa, alunoId: string) {
  const vazio = { modulos: new Map<string, Trava>(), materiais: new Map<string, Trava>(), concluidos: new Set<string>() };
  const { data: membros } = await supabase.from("turma_membros").select("turma_id, turmas(sequencial)").eq("aluno_id", alunoId);
  const lista = (membros ?? []) as unknown as { turma_id: string; turmas: { sequencial: boolean } | null }[];
  let progs = lista.filter((m) => m.turmas?.sequencial).map((m) => m.turma_id);
  if (!progs.length) return vazio;
  // Quem ganhou o programa por estar em outro (ex.: a mentoria inclui o Espanhol Chave) tem tudo aberto:
  // ali o programa é material de apoio, e quem conduz o caminho é a professora.
  const { data: inclusoes } = await supabase
    .from("turma_inclui")
    .select("turma_id, inclui_id")
    .in("inclui_id", progs)
    .in("turma_id", lista.map((m) => m.turma_id));
  const incluidos = new Set((inclusoes ?? []).map((i) => i.inclui_id as string));
  progs = progs.filter((p) => !incluidos.has(p));
  if (!progs.length) return vazio;

  const { data: pms } = await supabase.from("programa_materias").select("turma_id, materia_id, ordem, materias(titulo)").in("turma_id", progs).order("ordem");
  const ids = [...new Set((pms ?? []).map((p) => p.materia_id as string))];
  if (!ids.length) return vazio;
  const [{ data: mats }, { data: feitos }, { data: entregas }, { data: manuais }] = await Promise.all([
    supabase.from("materiais").select("id, materia_id, tipo, titulo, conclui_modulo, recursos").in("materia_id", ids),
    supabase.from("progresso").select("material_id").eq("aluno_id", alunoId).eq("concluido", true),
    supabase.from("missao_entregas").select("material_id, comentario_em").eq("aluno_id", alunoId),
    supabase.from("modulo_liberacoes").select("materia_id").eq("aluno_id", alunoId),
  ]);
  const ok = new Set((feitos ?? []).map((f) => f.material_id as string));
  // Missão só conta com entrega de verdade (marcar como concluída não basta).
  const entregues = new Set((entregas ?? []).map((e) => e.material_id as string));
  // Missão com devolutiva (Desafios): só conta depois do comentário da equipe.
  const comentadas = new Set((entregas ?? []).filter((e) => e.comentario_em).map((e) => e.material_id as string));
  type Mat = { id: string; tipo: string; titulo: string; conclui_modulo: boolean; recursos: string[] | null };
  const comDevolutiva = (m: Mat) => (m.recursos ?? []).includes("devolutiva");
  const feita = (m: Mat) => (m.tipo === "missao" ? (comDevolutiva(m) ? comentadas.has(m.id) : entregues.has(m.id)) : ok.has(m.id));
  const nomeDesafio = (m: Mat) => m.titulo.split(" · ")[0];
  const liberadosMao = new Set((manuais ?? []).map((m) => m.materia_id as string));
  const porModulo = new Map<string, Mat[]>();
  for (const m of (mats ?? []) as (Mat & { materia_id: string })[]) porModulo.set(m.materia_id, [...(porModulo.get(m.materia_id) ?? []), m]);
  const concluido = (materiaId: string) => {
    const itens = porModulo.get(materiaId) ?? [];
    const fecho = itens.filter((m) => m.conclui_modulo);
    const exigidos = fecho.length ? fecho : itens.filter((m) => m.tipo === "missao");
    return exigidos.length > 0 && exigidos.every(feita);
  };

  // Um módulo abre se a equipe o liberou, ou se o anterior está aberto e foi concluído.
  // Exceção: se o anterior só espera a devolutiva da equipe (Desafio entregue), abre o começo
  // do módulo (itens «abre_na_entrega») e o resto fica travado até a devolutiva.
  const modulos = new Map<string, Trava>();
  const parciais = new Map<string, Trava>();
  for (const prog of progs) {
    const seq = (pms ?? []).filter((p) => p.turma_id === prog);
    let anteriorAberto = true;
    for (let i = 0; i < seq.length; i++) {
      const id = seq[i].materia_id as string;
      const aberto: boolean = i === 0 || liberadosMao.has(id) || (anteriorAberto && concluido(seq[i - 1].materia_id as string));
      if (!aberto) {
        const pendente = anteriorAberto
          ? (porModulo.get(seq[i - 1].materia_id as string) ?? []).find((m) => comDevolutiva(m) && entregues.has(m.id) && !comentadas.has(m.id))
          : undefined;
        const temComeco = (porModulo.get(id) ?? []).some((m) => (m.recursos ?? []).includes("abre_na_entrega"));
        if (pendente && temComeco) parciais.set(id, { tipo: "devolutiva", de: nomeDesafio(pendente) });
        else
          modulos.set(
            id,
            pendente
              ? { tipo: "devolutiva", de: nomeDesafio(pendente) }
              : { tipo: "sequencia", depois: (seq[i - 1].materias as unknown as { titulo: string } | null)?.titulo ?? "o módulo anterior" },
          );
      }
      anteriorAberto = aberto;
    }
  }
  const materiais = new Map<string, Trava>();
  for (const [id, t] of modulos) for (const m of porModulo.get(id) ?? []) materiais.set(m.id, t);
  for (const [id, t] of parciais) for (const m of porModulo.get(id) ?? []) if (!(m.recursos ?? []).includes("abre_na_entrega")) materiais.set(m.id, t);
  // Dentro de um módulo aberto: o que só abre com a devolutiva (vídeo de Fechamento, Encerramento).
  for (const [id, itens] of porModulo) {
    if (modulos.has(id)) continue;
    const desafio = itens.find(comDevolutiva);
    if (!desafio || comentadas.has(desafio.id)) continue;
    for (const m of itens) if ((m.recursos ?? []).includes("apos_devolutiva")) materiais.set(m.id, { tipo: "devolutiva", de: nomeDesafio(desafio) });
  }
  return { modulos, materiais, concluidos: new Set(ids.filter(concluido)) };
}

/** Material aberto para este aluno (sem trava do calendário). */
export function abertoNoPortal(acesso: AcessoPortal | null, materialId: string) {
  return !acesso || !acesso.materiais.has(materialId);
}

/** A missão aceita entrega? (fechada se travada ou em modo consulta). */
export function missaoAberta(acesso: AcessoPortal | null, materialId: string) {
  return !acesso || (!acesso.materiais.has(materialId) && !acesso.materiaisConsulta.has(materialId));
}

export function textoTrava(t: Trava) {
  if (t.tipo === "plano") return "Disponível no plano anual";
  if (t.tipo === "encerrado") return "Plano encerrado";
  if (t.tipo === "sequencia") return `Abre ao concluir ${t.depois.split(" · ")[0]}`;
  if (t.tipo === "devolutiva") return `Abre com a devolutiva do ${t.de}`;
  if (!t.abre) return "Abre quando a sua turma começar";
  const [, m, d] = t.abre.split("-");
  return `Abre em ${d}/${m}`;
}
