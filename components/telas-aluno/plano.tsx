import { createClient } from "@/lib/supabase/server";
import { getTarefasDoAluno } from "@/lib/tarefas";
import { diaISO, quandoCompleto, rotuloIntervalo, segundaDaSemana, somarDias } from "@/lib/datas";
import PlanoSemanas, { type Semana } from "@/components/plano-semanas";
import { doIdioma } from "@/lib/idioma";
import { getLiberados, rota, type Visao, filtroAulas } from "@/lib/visao";
import { lerPrevia, previaLiberada } from "@/lib/previa";
import { encontroAindaVem, getClubeAcessoParaAluno, quandoEncontro } from "@/lib/clube";
import { getFichas } from "@/lib/fichas";
import Link from "next/link";

export default async function TelaPlano({ v }: { v: Visao }) {
  const supabase = await createClient();
  const hoje = diaISO(new Date());
  const agora = new Date().toISOString();
  const idioma = v.idioma;
  const lib = await getLiberados(supabase, v);
  const temClube = !v.previa || (await getClubeAcessoParaAluno(supabase, v.alunoId));

  const fichas = await getFichas(supabase, v);
  const [todasTarefas, { data: aulas }, { data: temas }, { data: clubeCfg }, { data: todasEtapas }, { count: creditos }] = await Promise.all([
    getTarefasDoAluno(supabase, v.alunoId, lib),
    supabase
      .from("aulas")
      .select("id, data, tema, descricao, resumo, status, previa, aluno_id, remarcada_de, idioma")
      .or(filtroAulas(v))
      .order("data"),
    supabase.from("clube_temas").select("id, data, hora, tema, idioma").order("data"),
    supabase.from("clube_config").select("dia_horario").eq("id", 1).maybeSingle(),
    supabase.from("plano_etapas").select("id, periodo, tema, entrega, idioma").eq("aluno_id", v.alunoId).order("ordem"),
    supabase
      .from("creditos_reposicao")
      .select("id", { count: "exact", head: true })
      .eq("aluno_id", v.alunoId)
      .eq("status", "disponivel")
      .gte("validade", hoje),
  ]);
  // Rota de aprendizagem (etapas do plano), só do idioma em que a pessoa está.
  const etapas = (todasEtapas ?? []).filter((e) => doIdioma(e.idioma, idioma));

  const tarefas = todasTarefas.filter((t) => doIdioma(t.idioma, idioma));
  const mapa = new Map<string, Semana>();
  const semanaDe = (iso: string) => {
    const inicio = segundaDaSemana(iso);
    if (!mapa.has(inicio)) {
      mapa.set(inicio, { inicio, rotulo: "", intervalo: rotuloIntervalo(inicio), aulas: [], tarefas: [], club: [] });
    }
    return mapa.get(inicio)!;
  };

  semanaDe(hoje);

  (aulas ?? []).filter((a) => doIdioma(a.idioma, idioma)).forEach((a) => {
    if (!a.data) return;
    semanaDe(diaISO(a.data)).aulas.push({
      id: a.id,
      quando: quandoCompleto(a.data),
      tema: a.tema,
      descricao: a.resumo || a.descricao,
      realizada: a.status === "realizada",
      desmarcada: a.status === "cancelada",
      remarcadaDe: a.remarcada_de ? quandoCompleto(a.remarcada_de) : null,
      remarcarHref: a.status === "agendada" && a.aluno_id && a.data > agora ? rota(v, `/aula/${a.id}`, "#remarcar") : null,
      previaHref: lerPrevia(a.previa) && previaLiberada(a.data) ? rota(v, `/aula/${a.id}`) : null,
    });
  });

  tarefas.forEach((t) => {
    const ref = t.prazo ?? diaISO(t.criadaEm);
    semanaDe(ref).tarefas.push(t);
  });

  if (clubeCfg && temClube) {
    (temas ?? [])
      .filter((c) => doIdioma(c.idioma, idioma))
      .forEach((c) => {
        semanaDe(c.data).club.push({ id: c.id, tema: c.tema, quando: quandoEncontro(c), href: rota(v, "/clube") });
      });
  }

  // Atalho fixo para o Clube: o próximo encontro do idioma atual.
  const proximoClube =
    clubeCfg && temClube ? (temas ?? []).find((c) => doIdioma(c.idioma, idioma) && encontroAindaVem(c)) ?? null : null;

  const inicioAtual = segundaDaSemana(hoje);
  const semanas = [...mapa.values()].sort((a, b) => (a.inicio < b.inicio ? -1 : 1));
  semanas.forEach((s, i) => {
    s.rotulo = `Semana ${i + 1}${s.inicio === inicioAtual ? " · esta semana" : ""}`;
  });
  const indiceAtual = semanas.findIndex((s) => s.inicio === inicioAtual);

  return (
    <div>
      <div className="space-y-1.5 mb-5">
        <p className="m-0 text-xs font-semibold uppercase tracking-[0.1em] text-[var(--gold-text)]">Meu plano</p>
        <h1 className="m-0 font-serif font-semibold text-[34px] leading-[1.05]">Tudo da semana num lugar só</h1>
      </div>
      {clubeCfg && temClube && (
        <Link
          href={rota(v, "/clube")}
          className="mb-3 rounded-[18px] bg-[var(--navy)] text-white px-5 min-h-12 py-3 flex items-center justify-between gap-3"
        >
          <span className="flex flex-col">
            <span className="text-sm font-semibold">Club Tu Prof</span>
            <span className="text-xs text-[var(--gold-light)]">
              {proximoClube ? `Próximo: ${quandoEncontro(proximoClube)} · ${proximoClube.tema}` : "Temas e confirmação de presença"}
            </span>
          </span>
          <span className="text-xs text-[var(--gold-light)]">ver temas →</span>
        </Link>
      )}
      {fichas.length > 0 && (
        <Link
          href={rota(v, "/fichas")}
          className="mb-5 rounded-[18px] border border-[var(--border)] bg-[var(--surface)] px-5 min-h-12 py-3 flex items-center justify-between gap-3 hover:border-[var(--gold)] transition-colors"
        >
          <span className="text-sm font-semibold">Fichas de aula</span>
          <span className="text-xs text-[var(--text-secondary)]">
            {fichas.length} {fichas.length === 1 ? "ficha" : "fichas"} · ver
          </span>
        </Link>
      )}
      {etapas.length > 0 && (
        <details className="mb-5 rounded-[18px] border border-[var(--border)] bg-[var(--surface)]">
          <summary className="list-none cursor-pointer px-5 min-h-12 py-3 flex items-center justify-between gap-3">
            <span className="text-sm font-semibold">Sua rota de aprendizagem</span>
            <span className="text-xs text-[var(--text-secondary)]">{etapas.length} etapas · ver</span>
          </summary>
          <ol className="m-0 px-5 pb-5 list-none flex flex-col gap-3">
            {etapas.map((e, i) => (
              <li key={e.id} className="flex gap-3">
                <span className="w-7 h-7 shrink-0 rounded-full bg-[var(--navy)] text-[var(--gold-light)] text-xs font-semibold flex items-center justify-center">{i + 1}</span>
                <span className="flex flex-col">
                  <span className="text-xs font-semibold uppercase tracking-[0.08em] text-[var(--gold-text)]">{e.periodo}</span>
                  <span className="text-[15px]">{e.tema}</span>
                  {e.entrega && <span className="text-[13px] text-[var(--text-secondary)]">Entrega: {e.entrega}</span>}
                </span>
              </li>
            ))}
          </ol>
        </details>
      )}
      {!!creditos && (
        <Link
          href={rota(v, "/reposicoes")}
          className="mb-4 flex flex-wrap items-center justify-between gap-2 rounded-[18px] border border-[var(--gold)] bg-[var(--surface)] px-5 py-3.5"
        >
          <span className="text-[15px]">
            Você tem <strong>{creditos} {creditos === 1 ? "crédito de reposição" : "créditos de reposição"}</strong> para agendar.
          </span>
          <span className="text-sm font-semibold text-[var(--gold-text)]">Minhas reposições →</span>
        </Link>
      )}
      <PlanoSemanas semanas={semanas} indiceInicial={indiceAtual} alunoId={v.alunoId} previa={v.previa} proximaSegunda={somarDias(inicioAtual, 7)} />
      <p className="mt-5 text-[13px] text-[var(--text-secondary)] leading-normal">
        O plano é montado pela sua professora a partir do modelo do programa e ajustado ao seu objetivo.
      </p>
    </div>
  );
}
