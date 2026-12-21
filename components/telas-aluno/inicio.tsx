import Link from "next/link";
import { todas } from "@/lib/paginar";
import { createClient } from "@/lib/supabase/server";
import { getTarefasDoAluno, formatarPrazo } from "@/lib/tarefas";
import { diaISO, diaDoMes, diaSemanaCurto, hojePorExtenso, hora, quandoCompleto, segundaDaSemana, somarDias } from "@/lib/datas";
import { rotuloIdioma } from "@/lib/programas";
import { doIdioma, TEXTOS_IDIOMA } from "@/lib/idioma";
import { lerPrevia, liberaEm, previaLiberada } from "@/lib/previa";
import { abertoNoPortal, getAcessoPortal } from "@/lib/portal-acesso";
import { getLiberados, liberado, nomeDoProfessor, rota, type Visao, filtroAulas } from "@/lib/visao";
import TarefaItem from "@/components/tarefa-item";
import PesquisaCartao from "@/components/pesquisa-cartao";
import AvaliacaoCartao from "@/components/avaliacao-cartao";
import { avaliacaoPendente } from "@/lib/avaliacoes";
import AvisoRenovacao from "@/components/aviso-renovacao";
import { MESES_CONSULTA } from "@/lib/portal-acesso";
import ClubeCartao from "@/components/clube-cartao";
import JornadaAluno from "@/components/jornada-aluno";
import { getColecaoSelos } from "@/lib/selos";
import { sequenciaDeDias, hojeISO as hojeCartas } from "@/lib/cartas";
import { confirmacaoAberta, encontroAindaVem, getClubeAcessoParaAluno, quandoEncontro, rotuloPrazo } from "@/lib/clube";

type MateriaRelation = { id: string; titulo: string; categoria: string } | null;

export default async function TelaInicio({ v }: { v: Visao }) {
  const supabase = await createClient();
  const agora = new Date().toISOString();
  const hoje = diaISO(new Date());

  const idioma = v.idioma;
  const [lib, acesso] = await Promise.all([getLiberados(supabase, v), getAcessoPortal(supabase, v.alunoId)]);

  const [
    todasTarefas,
    { data: proximas },
    { data: todosMateriais },
    { data: progresso },
    { data: config },
    { data: programas },
    professor,
    { data: clubeTemas },
    colecao,
    { data: etapasTodas },
    { count: aulasFeitas },
    { data: diasCartas },
  ] = await Promise.all([
    getTarefasDoAluno(supabase, v.alunoId, lib),
    supabase
      .from("aulas")
      .select("id, data, tema, aluno_id, previa, idioma")
      .or(filtroAulas(v))
      .eq("status", "agendada")
      .gte("data", agora)
      .order("data")
      .limit(20),
    todas((de, ate) =>
      supabase.from("materiais").select("id, titulo, materia_id, idioma, materias(id, titulo, categoria)").order("ordem").order("id").range(de, ate),
    ),
    supabase.from("progresso").select("material_id, concluido, acessado_em").eq("aluno_id", v.alunoId),
    supabase.from("configuracoes").select("chave, valor").eq("chave", "recado_mentora"),
    supabase.from("turma_membros").select("turmas(nome, idioma)").eq("aluno_id", v.alunoId),
    nomeDoProfessor(supabase, v),
    supabase.from("clube_temas").select("id, data, hora, tema, idioma").gte("data", hoje).order("data").limit(6),
    getColecaoSelos(supabase, v.alunoId, idioma),
    supabase.from("plano_etapas").select("id, periodo, tema, idioma").eq("aluno_id", v.alunoId).order("ordem"),
    supabase.from("aulas").select("id", { count: "exact", head: true }).or(filtroAulas(v)).eq("status", "realizada").or(`idioma.is.null,idioma.eq.${idioma}`),
    supabase.from("cartas_dias").select("dia").eq("aluno_id", v.alunoId).order("dia", { ascending: false }).limit(120),
  ]);
  const etapas = (etapasTodas ?? []).filter((e) => doIdioma(e.idioma, idioma));
  const sequencia = sequenciaDeDias((diasCartas ?? []).map((d) => d.dia as string), hojeCartas());

  const tarefas = todasTarefas.filter((t) => doIdioma(t.idioma, idioma));
  const materiais = (todosMateriais ?? []).filter((m) => doIdioma(m.idioma, idioma) && liberado(lib, m.id) && abertoNoPortal(acesso, m.id));

  // Tarefas da semana: pendentes + as feitas com prazo nesta semana
  const segunda = segundaDaSemana(hoje);
  const domingo = somarDias(segunda, 6);
  const daSemana = tarefas.filter(
    (t) => !t.concluida || (t.prazo && t.prazo >= segunda && t.prazo <= domingo)
  );
  const visiveis = daSemana.slice(0, 4);
  const entregues = tarefas.filter((t) => t.concluida).length;
  const feitas = daSemana.filter((t) => t.concluida).length;

  // Continue de onde parou
  let ultimo: { titulo: string; trilhaId: string; trilhaTitulo: string; pct: number } | null = null;
  const acessos = (progresso ?? [])
    .filter((p) => p.acessado_em)
    .sort((a, b) => (a.acessado_em! < b.acessado_em! ? 1 : -1));
  if (acessos.length) {
    const material = materiais.find((m) => m.id === acessos[0].material_id);
    const materia = material?.materias as unknown as MateriaRelation;
    if (material && materia) {
      const daTrilha = materiais.filter((m) => m.materia_id === materia.id);
      const ok = daTrilha.filter((m) => (progresso ?? []).some((p) => p.material_id === m.id && p.concluido)).length;
      ultimo = {
        titulo: material.titulo,
        trilhaId: materia.id,
        trilhaTitulo: materia.titulo,
        pct: daTrilha.length ? Math.round((ok / daTrilha.length) * 100) : 0,
      };
    }
  }

  // Pesquisa de satisfação aberta para a empresa da pessoa. Se já respondeu,
  // o cartão fica pequeno, com a opção de mudar a resposta enquanto estiver aberta.
  const hojeISO = new Date().toISOString().slice(0, 10);
  const { data: abertas } = await supabase
    .from("pesquisas")
    .select("id, titulo, empresa_id, pesquisa_respostas(aluno_id)")
    .lte("aberta_em", hojeISO)
    .gte("fecha_em", hojeISO)
    .order("aberta_em", { ascending: false });
  let candidatas = abertas ?? [];
  if (v.previa && candidatas.length) {
    // Na prévia (equipe vê tudo), só as empresas de que a pessoa participa.
    const { data: delas } = await supabase.from("turma_membros").select("turmas!inner(empresa_id)").eq("aluno_id", v.alunoId);
    const empresas = new Set(((delas ?? []) as unknown as { turmas: { empresa_id: string | null } }[]).map((d) => d.turmas?.empresa_id));
    candidatas = candidatas.filter((q) => empresas.has(q.empresa_id));
  }
  const respondeu = (q: (typeof candidatas)[number]) => (q.pesquisa_respostas ?? []).some((r: { aluno_id: string }) => r.aluno_id === v.alunoId);
  const escolhida = candidatas.find((q) => !respondeu(q)) ?? candidatas[0] ?? null;
  const pesquisa = escolhida ? { ...escolhida, respondida: respondeu(escolhida) } : null;
  // Avaliação da última aula individual, de vez em quando (não aparece junto com a pesquisa da empresa).
  const avaliacao = pesquisa ? null : await avaliacaoPendente(supabase, v.alunoId, idioma);

  // Club Tu Prof: o próximo encontro do idioma em que a pessoa está.
  let clube: { id: string; tema: string; quando: string; vou: boolean | null; aberta: boolean; prazo: string } | null = null;
  const tema = (clubeTemas ?? []).find((t) => doIdioma(t.idioma, idioma) && encontroAindaVem(t));
  const temClube = !v.previa || (await getClubeAcessoParaAluno(supabase, v.alunoId));
  if (tema && temClube) {
    const [{ data: cfg }, { data: rsvp }] = await Promise.all([
      supabase.from("clube_config").select("dia_horario").eq("id", 1).maybeSingle(),
      supabase.from("clube_rsvps").select("confirmado").eq("tema_id", tema.id).eq("aluno_id", v.alunoId).maybeSingle(),
    ]);
    if (cfg) {
      clube = {
        id: tema.id,
        tema: tema.tema,
        quando: quandoEncontro(tema),
        vou: rsvp ? rsvp.confirmado : null,
        aberta: confirmacaoAberta(tema),
        prazo: rotuloPrazo(tema),
      };
    }
  }

  const nome = (v.nome || "").split(" ")[0];
  const recado = config?.[0]?.valor ?? null;
  const nomeProfessor = professor?.split(" ")[0] ?? null;
  const progs = (programas ?? [])
    .map((p) => p.turmas as unknown as { nome: string; idioma: string } | null)
    .filter((p): p is { nome: string; idioma: string } => !!p);
  const prog = progs.find((p) => doIdioma(p.idioma, idioma)) ?? progs[0];
  // Só a aula do idioma em que a pessoa está agora (espanhol ou inglês).
  const proxima = (proximas ?? []).find((a) => doIdioma(a.idioma, idioma));

  // Fim do plano: aviso a partir de 30 dias antes (e por um tempo depois que termina), com o pedido de renovação.
  let renovacao: { fim: string; encerrado: boolean; consultaAte: string | null; pedido: boolean } | null = null;
  if (!v.previa) {
    const [{ data: fim }, { data: pedido }, { data: portal }] = await Promise.all([
      supabase.rpc("meu_fim_de_plano"),
      supabase.from("pedidos_renovacao").select("id").eq("aluno_id", v.alunoId).is("resolvido_em", null).limit(1),
      supabase.from("portal_acessos").select("fim").eq("aluno_id", v.alunoId).maybeSingle(),
    ]);
    const hoje = new Intl.DateTimeFormat("en-CA", { timeZone: "America/Bahia" }).format(new Date());
    const dias = fim ? Math.round((Date.parse(fim as string) - Date.parse(hoje)) / 864e5) : null;
    if (fim && dias !== null && dias <= 30 && dias >= -90) {
      let consultaAte: string | null = null;
      if (portal?.fim && portal.fim === fim) {
        const d = new Date(fim + "T12:00:00Z");
        d.setUTCMonth(d.getUTCMonth() + MESES_CONSULTA);
        consultaAte = d.toISOString().slice(0, 10);
      }
      renovacao = { fim: fim as string, encerrado: dias < 0, consultaAte, pedido: !!pedido?.length };
    }
  }

  return (
    <div className="-mx-4 sm:-mx-10 -mt-6 sm:-mt-10">
      <header className="bg-[var(--navy)] text-[var(--on-navy)] px-6 sm:px-10 pt-7 pb-14 flex flex-col gap-1">
        <p className="m-0 text-[13px] text-[var(--on-navy-muted)]">{hojePorExtenso()}</p>
        <h1 className="m-0 font-serif font-semibold text-[36px] leading-[1.05]">{TEXTOS_IDIOMA[idioma].ola}
          {nome ? `, ${nome}` : ""}!</h1>
        {prog && (
          <p className="mt-1 text-sm text-[var(--on-navy-muted)]">
            {prog.nome} · {rotuloIdioma(prog.idioma)}
          </p>
        )}
        {v.objetivo && (
          <div className="mt-4 max-w-2xl flex gap-3 items-start rounded-2xl border border-[var(--gold)]/35 bg-white/[0.04] px-4 py-3">
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="var(--gold-light)" strokeWidth="1.6" strokeLinecap="round" aria-hidden="true" className="mt-0.5 shrink-0">
              <circle cx="12" cy="12" r="9" />
              <circle cx="12" cy="12" r="5" />
              <circle cx="12" cy="12" r="1.5" fill="var(--gold-light)" />
            </svg>
            <span className="flex flex-col gap-0.5">
              <span className="text-[11px] tracking-[0.12em] uppercase text-[var(--gold-light)] font-semibold">Seu objetivo</span>
              <span className="text-[15px] leading-snug text-[var(--on-navy)]">{v.objetivo}</span>
            </span>
          </div>
        )}
        {renovacao && <AvisoRenovacao {...renovacao} />}
      </header>

      <div className="px-5 sm:px-10">
        <section className="-mt-9 relative bg-[var(--surface)] rounded-[18px] p-5 shadow-[0_8px_24px_rgba(14,27,51,0.10)] flex flex-col gap-3.5">
          <p className="m-0 text-xs tracking-[0.1em] uppercase text-[var(--gold-text)] font-semibold">Próxima aula</p>
          {proxima?.data ? (
            <>
              <div className="flex gap-3.5 items-center">
                <div className="w-14 h-[60px] shrink-0 rounded-xl bg-[var(--navy)] text-[var(--on-navy)] flex flex-col items-center justify-center">
                  <span className="text-[11px] text-[var(--gold-light)]">{diaSemanaCurto(proxima.data)}</span>
                  <span className="font-serif text-[26px] font-semibold leading-none">{diaDoMes(proxima.data)}</span>
                </div>
                <div className="flex flex-col gap-0.5 min-w-0">
                  <span className="text-base font-semibold">{proxima.tema}</span>
                  <span className="text-[13px] text-[var(--text-secondary)]">
                    {hora(proxima.data)}
                    {nomeProfessor ? ` · com ${nomeProfessor}` : ""}
                  </span>
                </div>
              </div>
              {lerPrevia(proxima.previa) &&
                (previaLiberada(proxima.data) ? (
                  <Link
                    href={rota(v, `/aula/${proxima.id}`)}
                    className="h-[46px] rounded-xl border border-[var(--gold)] text-[var(--text-primary)] font-semibold text-[15px] flex items-center justify-center gap-2"
                  >
                    Ver a prévia da aula →
                  </Link>
                ) : (
                  <p className="m-0 text-[13px] text-[var(--text-secondary)]">
                    A prévia desta aula abre {quandoCompleto(liberaEm(proxima.data).toISOString())}.
                  </p>
                ))}
              {v.linkAula && proxima.aluno_id && (
                <a
                  href={v.linkAula}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="h-[46px] rounded-xl bg-[var(--accent)] text-[var(--accent-contrast)] font-semibold text-[15px] flex items-center justify-center"
                >
                  Entrar na aula
                </a>
              )}
            </>
          ) : (
            <p className="m-0 text-sm text-[var(--text-secondary)]">
              Nenhuma aula agendada por enquanto. Assim que a sua professora marcar, ela aparece aqui.
            </p>
          )}
        </section>

        <section className="pt-5 grid grid-cols-3 gap-2.5 sm:gap-3" aria-label="Seus números">
          {[
            { v: aulasFeitas ?? 0, l: (aulasFeitas ?? 0) === 1 ? "aula feita" : "aulas feitas", href: rota(v, "/evolucao") },
            { v: entregues, l: entregues === 1 ? "tarefa entregue" : "tarefas entregues", href: rota(v, "/plano") },
            { v: sequencia, l: sequencia === 1 ? "dia seguido nas Cartas" : "dias seguidos nas Cartas", href: rota(v, "/cartas") },
          ].map((n) => (
            <Link key={n.l} href={n.href} className="bg-[var(--surface)] border border-[var(--border)] rounded-2xl px-3.5 py-3 sm:px-4 sm:py-3.5 flex flex-col gap-0.5">
              <span className="font-serif text-[26px] sm:text-[30px] font-semibold leading-none">{n.v}</span>
              <span className="text-[12px] sm:text-[13px] text-[var(--text-secondary)] leading-tight">{n.l}</span>
            </Link>
          ))}
        </section>

        <div className="pt-5">
          <JornadaAluno colecao={colecao} etapas={etapas} href={rota(v, colecao.length ? "/evolucao" : "/plano")} />
        </div>

        <div className="grid gap-x-6 items-start lg:grid-cols-2">
        {daSemana.length > 0 && (
          <section className="pt-7 flex flex-col gap-3">
            <div className="flex items-baseline justify-between">
              <h2 className="m-0 font-serif font-semibold text-2xl">Tarefas da semana</h2>
              <span className="text-[13px] text-[var(--text-secondary)]">
                {feitas} de {daSemana.length}
              </span>
            </div>
            {visiveis.map((t) => (
              <TarefaItem key={t.id} tarefa={t} alunoId={v.alunoId} previa={v.previa} meta={formatarPrazo(t.prazo) ?? t.origem} />
            ))}
            {daSemana.length > visiveis.length && (
              <Link href={rota(v, "/plano")} className="text-sm font-semibold text-[var(--gold-text)]">
                Ver todas no Plano →
              </Link>
            )}
          </section>
        )}

        {ultimo && (
          <section className="pt-7 flex flex-col gap-3">
            <h2 className="m-0 font-serif font-semibold text-2xl">Continue de onde parou</h2>
            <Link
              href={rota(v, `/materias/${ultimo.trilhaId}`)}
              className="bg-[var(--surface)] border border-[var(--border)] rounded-2xl p-4 flex gap-3.5 items-center"
            >
              <span className="w-16 h-16 shrink-0 rounded-xl bg-[var(--navy-2)] flex items-center justify-center text-[var(--gold-light)]">
                <svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.6" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
                  <path d="M8 5v14l11-7z" />
                </svg>
              </span>
              <span className="flex-1 min-w-0 flex flex-col gap-1.5">
                <span className="text-xs text-[var(--text-secondary)]">{ultimo.trilhaTitulo}</span>
                <span className="text-[15px] font-semibold truncate">{ultimo.titulo}</span>
                <span className="h-1.5 rounded-[3px] bg-[var(--surface-3)]">
                  <span className="block h-1.5 rounded-[3px] bg-[var(--gold)]" style={{ width: `${ultimo.pct}%` }} />
                </span>
              </span>
            </Link>
          </section>
        )}

        {(recado || clube || pesquisa || avaliacao) && (
          <section className="pt-7 flex flex-col gap-3 lg:col-span-2">
            {recado && (
              <div className="bg-[var(--warning-bg)] rounded-2xl p-[18px] flex flex-col gap-2">
                <span className="text-xs tracking-[0.1em] uppercase text-[var(--warning-text)] font-semibold">
                  Recado da sua professora
                </span>
                <p className="m-0 text-[15px] leading-normal whitespace-pre-line">{recado}</p>
                {nomeProfessor && <span className="text-[13px] text-[var(--text-secondary)]">{nomeProfessor}</span>}
              </div>
            )}
            {avaliacao && <AvaliacaoCartao aulaId={avaliacao.aulaId} tema={avaliacao.tema} quando={quandoCompleto(avaliacao.data)} previa={v.previa} />}
            {pesquisa && <PesquisaCartao id={pesquisa.id} titulo={pesquisa.titulo} previa={v.previa} respondida={pesquisa.respondida} />}
            {clube && (
              <ClubeCartao
                temaId={clube.id}
                tema={clube.tema}
                quando={clube.quando}
                confirmadoInicial={clube.vou}
                aberta={clube.aberta}
                prazo={clube.prazo}
                href={rota(v, "/clube")}
                previa={v.previa}
              />
            )}
          </section>
        )}
        </div>
      </div>
    </div>
  );
}
