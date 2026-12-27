import CartasFicha from "@/components/cartas-ficha";
import { fraseDoPhrasebank } from "@/lib/phrasebank";
import Link from "next/link";
import { notFound } from "next/navigation";
import { createClient } from "@/lib/supabase/server";
import { getProfile } from "@/lib/dal";
import { diaISO, quandoCompleto, diaCurtoComMes } from "@/lib/datas";
import { nivel, configEvolucao, configEvolucaoAluno, daRegua, ritoFinal, ROTULO_CONTINUIDADE, type DetalhesPortal } from "@/lib/evolucao";
import { idiomasDosProgramas, ROTULO_IDIOMA, type Idioma } from "@/lib/idioma";
import PreviaForm from "@/components/previa-form";
import AulaMudar from "@/components/aula-mudar";
import ConfirmarExclusao from "@/components/confirmar-exclusao";
import { fimDoPlano } from "@/lib/financeiro";
import { reativarAula, resolverPedido } from "@/app/remarcacao-actions";
import { alterarEmail, liberarAlunos } from "../actions";
import CertificadosAluno from "@/components/certificados-aluno";
import SubmitButton from "@/components/submit-button";
import RegistrarAulaForm from "@/components/registrar-aula-form";
import CheckpointForm from "@/components/checkpoint-form";
import GlossarioForm from "@/components/glossario-form";
import GlossarioImportForm from "@/components/glossario-import-form";
import GlossarioTermoRow from "@/components/glossario-termo-row";
import {
  agendarAula,
  aplicarModelo,
  comentarEntrega,
  criarTarefa,
  excluirAula,
  excluirEtapa,
  excluirTarefa,
  salvarDadosAluno,
  salvarEtapa,
  formarDupla,
  desfazerDupla,
  salvarFicha,
  excluirFicha,
  salvarNotasAluno,
  salvarPrivadoAluno,
  resolverPedidoConta,
  resolverPedidoRenovacao,
  salvarNotaInterna,
  salvarGravacao,
} from "./actions";
import { CicloMentoriaAdmin, EnviosDoAlunoAdmin } from "@/components/mentoria-admin";
import { ehMentorado } from "@/lib/mentoria";
import Avatar from "@/components/avatar";

const card = "bg-[var(--surface)] border border-[var(--border)] rounded-[18px] p-[22px] flex flex-col gap-3.5";
const h2 = "m-0 font-serif font-semibold text-[26px]";
const campo = "h-[42px] rounded-[10px] border border-[var(--border-strong)] bg-[var(--surface)] px-3 text-[15px] font-normal";
const botao = "h-[42px] px-4 rounded-xl bg-[var(--accent)] text-[var(--accent-contrast)] font-semibold text-sm";
const botaoLinha = "h-[38px] px-3.5 rounded-xl border border-[var(--border-strong)] text-sm font-medium hover:bg-[var(--surface-2)]";

const ENTREGA_ROTULO: Record<string, string> = {
  feito: "Marcar como feita",
  texto: "Texto",
  audio: "Áudio",
  link: "Link externo",
};

export default async function FichaAlunoPage({
  params,
  searchParams,
}: {
  params: Promise<{ id: string }>;
  searchParams: Promise<{ aba?: string; idioma?: string }>;
}) {
  const { id } = await params;
  const { aba = "aulas", idioma: idiomaParam } = await searchParams;
  const eu = await getProfile();
  const supabase = await createClient();

  const { data: aluno } = await supabase
    .from("profiles")
    .select("id, nome, apelido, email, role, professor_id, objetivo, foco, horario, plano_nome, link_aula, liberado_em, dupla_com, foto_url")
    .eq("id", id)
    .maybeSingle();
  if (!aluno || aluno.role !== "aluno") notFound();

  const [
    { data: membros },
    { data: todasAulas },
    { data: todasEtapas },
    { data: todosCheckpoints },
    { data: cfg },
    { data: todasTarefas },
    { data: entregas },
    { data: termosAluno },
    { data: professor },
    { data: pedidos },
    { data: planosFin },
    { data: outrosAlunos },
    { data: todasFichas },
    { data: todasNotas },
    { data: privado },
    { data: pedidoExclusao },
    { data: pedidoRenovacao },
    { data: notasInternas },
  ] = await Promise.all([
    supabase.from("turma_membros").select("turma_id, turmas(id, nome, idioma)").eq("aluno_id", id),
    supabase
      .from("aulas")
      .select("id, data, tema, descricao, resumo, status, idioma, previa, cancelamento, motivo, remarcada_de, reposicao_de, gravacao_url")
      .eq("aluno_id", id)
      .order("data", { ascending: false }),
    supabase.from("plano_etapas").select("id, periodo, tema, entrega, idioma").eq("aluno_id", id).order("ordem"),
    supabase
      .from("checkpoints")
      .select("id, data, titulo, niveis, comentario, idioma, turma_id, detalhes")
      .eq("aluno_id", id)
      .order("data", { ascending: false }),
    configEvolucao(supabase),
    supabase.from("tarefas").select("id, texto, entrega, prazo, created_at, aluno_id, idioma").eq("aluno_id", id).order("created_at", { ascending: false }),
    supabase.from("tarefa_entregas").select("tarefa_id, concluida, resposta, arquivo_path, comentario").eq("aluno_id", id),
    supabase.from("glossario_termos").select("id, termo, definicao, exemplo, categoria, idioma").eq("aluno_id", id).order("termo"),
    aluno.professor_id ? supabase.from("profiles").select("nome, email").eq("id", aluno.professor_id).maybeSingle() : Promise.resolve({ data: null }),
    supabase.from("pedidos_remarcacao").select("id, aula_id, mensagem, sugestao, criado_em").eq("aluno_id", id).is("resolvido_em", null).order("criado_em"),
    // Contrato do financeiro (só a admin enxerga): dá o prazo das reposições.
    supabase
      .from("planos_alunos")
      .select("inicio, meses, encerrado_em")
      .eq("aluno_id", id)
      .is("encerrado_em", null)
      .order("inicio", { ascending: false })
      .limit(1),
    supabase.from("profiles").select("id, nome, email").eq("role", "aluno").neq("id", id).order("nome"),
    supabase.from("fichas").select("id, titulo, descricao, idioma, aula_id, url, created_at").eq("aluno_id", id).order("created_at", { ascending: false }),
    supabase.from("aluno_notas").select("idioma, area, interesses, temas, evitar, observacoes").eq("aluno_id", id),
    // Só volta algo para a fundadora (RLS); para professores, fica vazio.
    supabase
      .from("aluno_privado")
      .select("empresa, cargo, telefone, email_contato, endereco, observacoes, cidade, linkedin, aniversario")
      .eq("aluno_id", id)
      .maybeSingle(),
    supabase.from("pedidos_conta").select("id, mensagem, criado_em").eq("aluno_id", id).is("resolvido_em", null).maybeSingle(),
    supabase.from("pedidos_renovacao").select("id, criado_em").eq("aluno_id", id).is("resolvido_em", null).limit(1).maybeSingle(),
    // O aluno não lê esta tabela (RLS): só a equipe.
    supabase.from("aula_notas_internas").select("aula_id, nota").eq("aluno_id", id),
  ]);
  const notaDaAula = new Map((notasInternas ?? []).map((n) => [n.aula_id, n.nota as string]));
  // Plano de estudo do Checkpoint do Módulo 12 do Espanhol Chave (base da devolutiva final).
  const { data: fontePlano } = await supabase.from("materiais").select("id").contains("recursos", ["plano_estudo"]).limit(1).maybeSingle();
  const { data: planoEstudo } = fontePlano
    ? await supabase
        .from("missao_entregas")
        .select("texto, created_at")
        .eq("aluno_id", id)
        .eq("material_id", fontePlano.id)
        .order("created_at", { ascending: false })
        .limit(1)
        .maybeSingle()
    : { data: null };
  const parceira = aluno.dupla_com ? (outrosAlunos ?? []).find((o) => o.id === aluno.dupla_com) : null;
  const nomeParceira = parceira ? (parceira.nome || parceira.email).split(" ")[0] : null;

  const programas = (membros ?? [])
    .map(
      (m) =>
        m.turmas as unknown as {
          id: string;
          nome: string;
          idioma: string;
        } | null,
    )
    .filter((t): t is { id: string; nome: string; idioma: string } => !!t);

  const idiomas = idiomasDosProgramas(programas.map((p) => p.idioma));
  const idioma: Idioma = idiomas.includes(idiomaParam as Idioma) ? (idiomaParam as Idioma) : idiomas[0];
  const mentoria = await ehMentorado(supabase, id, idioma);
  const bilingue = idiomas.length > 1;
  const doIdiomaAtual = (i: string | null | undefined) => !i || i === idioma;
  const aulas = (todasAulas ?? []).filter((a) => doIdiomaAtual(a.idioma));
  const etapas = (todasEtapas ?? []).filter((e) => doIdiomaAtual(e.idioma));
  const checkpoints = (todosCheckpoints ?? []).filter((c) => doIdiomaAtual(c.idioma));
  const tarefas = (todasTarefas ?? []).filter((t) => doIdiomaAtual(t.idioma));
  const q = (extra: string) => `?${extra}${bilingue ? `&idioma=${idioma}` : ""}`;

  const hoje = diaISO(new Date());
  const agora = new Date().toISOString();
  const aulaHoje = aulas.find((a) => a.status === "agendada" && a.data && diaISO(a.data) === hoje) ?? null;
  const proximas = aulas.filter((a) => a.status === "agendada" && a.data && a.data >= agora).reverse();
  const realizadas = aulas.filter((a) => a.status !== "agendada");
  // Reposições pendentes: aulas desmarcadas com aviso que ainda não têm uma aula de reposição.
  const repostas = new Set(aulas.map((a) => a.reposicao_de).filter(Boolean));
  const aRepor = aulas.filter((a) => a.status === "cancelada" && a.cancelamento === "repor" && !repostas.has(a.id));
  const temaDe = new Map(aulas.map((a) => [a.id, a]));
  const pedidoDe = new Map((pedidos ?? []).map((p) => [p.aula_id, p]));
  const voltarFicha = `/admin/alunos/${id}`;
  const fimContrato = planosFin?.[0] ? fimDoPlano(planosFin[0]) : null;

  // Régua do aluno no idioma da ficha: a do programa (O Portal) ou a padrão.
  const { data: reguaCfg } = await configEvolucaoAluno(supabase, id, idioma);
  // Frases que o aluno marcou no Phrasebank (O Portal · Inglês): sugestões para a ficha do checkpoint.
  const frasesPhrasebank =
    idioma === "ingles"
      ? ((await supabase.from("phrasebank_favoritos").select("chave").eq("aluno_id", id)).data ?? [])
          .map((f: { chave: string }) => fraseDoPhrasebank(f.chave))
          .filter((x): x is string => !!x)
      : [];
  const regua = reguaCfg.regua;
  const competencias = regua.competencias;
  const naRegua = checkpoints.filter((c) => daRegua(c, regua));
  const ultimo = naRegua[0];
  const entregaDe = new Map((entregas ?? []).map((e) => [e.tarefa_id, e]));
  const audios = new Map<string, string>();
  await Promise.all(
    (entregas ?? [])
      .filter((e) => e.arquivo_path)
      .map(async (e) => {
        const { data } = await supabase.storage.from("entregas").createSignedUrl(e.arquivo_path!, 3600);
        if (data?.signedUrl) audios.set(e.tarefa_id, data.signedUrl);
      }),
  );

  const nome = aluno.nome || aluno.email;
  const primeiroNome = nome.split(" ")[0];
  const nomeProf = professor ? professor.nome || professor.email : eu?.role === "admin" ? eu.nome || "você" : "—";
  const ehAdmin = eu?.role === "admin";

  const abas = [
    { chave: "aulas", label: "Aulas e tarefas" },
    { chave: "plano", label: "Plano" },
    { chave: "evolucao", label: "Evolução" },
    { chave: "fichas", label: "Fichas de aula" },
    { chave: "glossario", label: "Glossário" },
    { chave: "dados", label: "Dados do aluno" },
  ];

  const linha = [programas.map((p) => p.nome).join(", ") || "Sem programa", aluno.plano_nome, aluno.horario, `professor(a) ${nomeProf}`]
    .filter(Boolean)
    .join(" · ");

  const notas = (todasNotas ?? []).find((n) => n.idioma === idioma) ?? null;
  const resumoAula = [
    { r: "Área", v: notas?.area },
    { r: "Gosta de", v: notas?.interesses },
    { r: "Temas sugeridos", v: notas?.temas },
    { r: "Evitar em aula", v: notas?.evitar, alerta: true },
    { r: "Observações", v: notas?.observacoes },
  ].filter((x) => x.v);
  const resumoPrivado = ehAdmin
    ? [
        { r: "Empresa", v: [privado?.empresa, privado?.cargo].filter(Boolean).join(" · ") },
        { r: "WhatsApp", v: privado?.telefone },
        { r: "E-mail", v: privado?.email_contato || (aluno.email.endsWith(".invalid") ? null : aluno.email) },
        { r: "Endereço", v: [privado?.endereco, privado?.cidade].filter(Boolean).join(" · ") },
        { r: "LinkedIn", v: privado?.linkedin },
        { r: "Aniversário", v: privado?.aniversario },
        { r: "Nota", v: privado?.observacoes },
      ].filter((x) => x.v)
    : [];

  return (
    <div key={id} className="flex flex-col gap-6">
      <Link href="/admin/alunos" className="text-sm text-[var(--text-secondary)]">
        ← Todos os alunos
      </Link>

      <div className="bg-[var(--surface)] border border-[var(--border)] rounded-[20px] p-6 flex flex-wrap gap-6 items-center">
        <Avatar nome={nome} foto={aluno.foto_url} tamanho={72} />
        <div className="flex-[1_1_280px] flex flex-col gap-1.5">
          <h1 className="m-0 font-serif font-semibold text-[36px] leading-[1.05]">{nome}</h1>
          {aluno.apelido && <span className="text-sm text-[var(--text-secondary)]">Prefere ser chamado(a) de {aluno.apelido}</span>}
          {ehAdmin && pedidoExclusao && (
            <form action={resolverPedidoConta} className="flex flex-wrap items-center gap-2 rounded-xl bg-[var(--danger-bg,#fbeaea)] px-3 py-2 text-sm">
              <input type="hidden" name="id" value={pedidoExclusao.id} />
              <input type="hidden" name="aluno_id" value={id} />
              <b className="text-[var(--danger-text)]">Pediu a exclusão da conta</b>
              {pedidoExclusao.mensagem && <span className="text-[var(--text-secondary)]">“{pedidoExclusao.mensagem}”</span>}
              <SubmitButton className="underline font-semibold" pendingText="..." savedText="✓">
                Marcar como resolvido
              </SubmitButton>
            </form>
          )}
          {ehAdmin && pedidoRenovacao && (
            <form
              action={resolverPedidoRenovacao}
              className="flex flex-wrap items-center gap-2 rounded-xl bg-[var(--warning-bg)] border border-[var(--gold)] px-3 py-2 text-sm"
            >
              <input type="hidden" name="id" value={pedidoRenovacao.id} />
              <input type="hidden" name="aluno_id" value={id} />
              <b>Quer renovar o plano</b>
              <span className="text-[var(--text-secondary)]">pediu pelo Início da plataforma</span>
              <SubmitButton className="underline font-semibold" pendingText="..." savedText="✓">
                Marcar como resolvido
              </SubmitButton>
            </form>
          )}
          <span className="text-sm text-[var(--text-secondary)]">{linha}</span>
          {parceira && (
            <span className="text-sm">
              Em dupla com{" "}
              <Link href={`/admin/alunos/${parceira.id}`} className="font-semibold text-[var(--gold-text)]">
                {parceira.nome || parceira.email}
              </Link>
              <span className="text-[var(--text-secondary)]"> · aulas, remarcações e registros valem para as duas</span>
            </span>
          )}
          {planoEstudo?.texto && (
            <details className="rounded-xl border border-[var(--border)] px-3 py-2 text-sm">
              <summary className="cursor-pointer font-semibold">
                Plano de estudo para depois do Chave{" "}
                <span className="font-normal text-[var(--text-secondary)]">
                  · Checkpoint do Módulo 12, {new Date(planoEstudo.created_at).toLocaleDateString("pt-BR", { timeZone: "America/Bahia" })}
                </span>
              </summary>
              <p className="m-0 mt-2 whitespace-pre-wrap text-[15px]">{planoEstudo.texto}</p>
              <p className="m-0 mt-2 text-[var(--text-secondary)]">Use na devolutiva final para indicar Club Tu Prof, Portal, mentoria ou DELE.</p>
            </details>
          )}
          {eu?.role === "admin" && aluno.email.endsWith(".invalid") && !aluno.email.startsWith("demonstracao@") && (
            <form action={alterarEmail} className="flex flex-wrap items-center gap-2 text-sm">
              <input type="hidden" name="aluno_id" value={id} />
              <span className="font-semibold text-[var(--danger-text)]">Falta o e-mail real:</span>
              <input
                type="email"
                name="email"
                required
                placeholder="email@do-aluno.com"
                aria-label="E-mail do aluno"
                className="h-9 rounded-lg border border-[var(--border-strong)] bg-[var(--surface)] px-2.5 text-sm"
              />
              <SubmitButton className="h-9 px-3 rounded-lg bg-[var(--accent)] text-[var(--accent-contrast)] text-[13px] font-semibold">
                Salvar e-mail
              </SubmitButton>
            </form>
          )}
          {!aluno.liberado_em && (
            <span className="flex flex-wrap items-center gap-2 text-sm">
              <span className="text-[11px] font-semibold uppercase tracking-wide rounded-md px-2 py-0.5 bg-[var(--warning-bg)] text-[var(--gold-text)]">
                Em montagem
              </span>
              <span className="text-[var(--text-secondary)]">não recebe nenhum e-mail ainda.</span>
              {eu?.role === "admin" && !aluno.email.endsWith(".invalid") && (
                <form action={liberarAlunos}>
                  <input type="hidden" name="aluno_id" value={id} />
                  <SubmitButton className="text-sm font-semibold underline text-[var(--gold-text)]" pendingText="Liberando..." savedText="✓ Liberado">
                    Liberar acesso e enviar boas-vindas
                  </SubmitButton>
                </form>
              )}
            </span>
          )}
          {aluno.objetivo ? (
            <span className="text-sm">
              <b className="font-semibold">Objetivo:</b> {aluno.objetivo}
            </span>
          ) : (
            <Link href={`/admin/alunos/${id}${q("aba=dados")}`} className="text-sm font-semibold text-[var(--gold-text)]">
              Definir o objetivo do aluno →
            </Link>
          )}
          {resumoAula.length > 0 && (
            <dl className="m-0 mt-1 grid gap-x-4 gap-y-1 text-sm [grid-template-columns:auto_1fr]">
              {resumoAula.map((x) => (
                <div key={x.r} className="contents">
                  <dt className={`font-semibold ${x.alerta ? "text-[var(--danger-text)]" : ""}`}>{x.r}</dt>
                  <dd className="m-0 text-[var(--text-secondary)]">{x.v}</dd>
                </div>
              ))}
            </dl>
          )}
          {ehAdmin && (
            <div className="mt-2 rounded-xl border border-dashed border-[var(--border-strong)] px-3.5 py-2.5 flex flex-col gap-1">
              <span className="text-[11px] font-semibold uppercase tracking-wide text-[var(--text-secondary)] flex items-center gap-1.5">
                <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" aria-hidden="true">
                  <rect x="5" y="11" width="14" height="10" rx="2" />
                  <path d="M8 11V7a4 4 0 0 1 8 0v4" />
                </svg>
                Confidencial · só você vê
              </span>
              {resumoPrivado.length ? (
                <dl className="m-0 grid gap-x-4 gap-y-0.5 text-sm [grid-template-columns:auto_1fr]">
                  {resumoPrivado.map((x) => (
                    <div key={x.r} className="contents">
                      <dt className="font-semibold">{x.r}</dt>
                      <dd className="m-0 text-[var(--text-secondary)] break-words">{x.v}</dd>
                    </div>
                  ))}
                </dl>
              ) : (
                <Link href={`/admin/alunos/${id}${q("aba=dados")}`} className="text-sm font-semibold text-[var(--gold-text)]">
                  Preencher empresa, contato e endereço →
                </Link>
              )}
            </div>
          )}
          {resumoAula.length === 0 && (
            <Link href={`/admin/alunos/${id}${q("aba=dados")}#notas`} className="text-sm font-semibold text-[var(--gold-text)]">
              Anotar interesses, temas e o que evitar em aula →
            </Link>
          )}
        </div>
        <div className="flex flex-wrap gap-2">
          <Link
            href={`/relatorio/aluno/${id}`}
            className="h-11 px-[18px] rounded-xl border border-[var(--border-strong)] font-semibold text-sm flex items-center"
          >
            Relatório do mês
          </Link>
          <Link href={`/admin/recados/${id}`} className="h-11 px-[18px] rounded-xl border border-[var(--border-strong)] font-semibold text-sm flex items-center">
            Recados
          </Link>
          <Link href={`/previa/${id}`} className="h-11 px-[18px] rounded-xl border border-[var(--accent)] font-semibold text-sm flex items-center gap-2">
            <svg
              width="18"
              height="18"
              viewBox="0 0 24 24"
              fill="none"
              stroke="currentColor"
              strokeWidth="1.7"
              strokeLinecap="round"
              strokeLinejoin="round"
              aria-hidden="true"
            >
              <path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z" />
              <circle cx="12" cy="12" r="3" />
            </svg>
            Ver como aluno
          </Link>
        </div>
      </div>

      {bilingue && (
        <div className="flex flex-wrap items-center gap-3">
          <span className="text-sm text-[var(--text-secondary)]">Estuda dois idiomas. Você está vendo:</span>
          <div role="group" aria-label="Idioma" className="flex bg-[var(--surface-3)] rounded-full p-1 gap-1">
            {idiomas.map((i) => (
              <Link
                key={i}
                href={`/admin/alunos/${id}?aba=${aba}&idioma=${i}`}
                aria-current={i === idioma ? "page" : undefined}
                className={`h-9 px-4 rounded-full text-[13px] font-semibold flex items-center ${
                  i === idioma ? "bg-[var(--navy)] text-[var(--gold-light)]" : "text-[var(--text-secondary)]"
                }`}
              >
                {ROTULO_IDIOMA[i]}
              </Link>
            ))}
          </div>
        </div>
      )}

      <nav aria-label="Seções do aluno" className="flex gap-1.5 border-b border-[var(--border-strong)] flex-wrap">
        {abas.map((a) => {
          const on = aba === a.chave;
          return (
            <Link
              key={a.chave}
              href={`/admin/alunos/${id}${q(`aba=${a.chave}`)}`}
              aria-current={on ? "page" : undefined}
              className={`h-[46px] px-[18px] flex items-center text-[15px] -mb-px border-b-2 ${
                on ? "font-semibold border-[var(--gold)]" : "text-[var(--text-secondary)] font-medium border-transparent"
              }`}
            >
              {a.label}
            </Link>
          );
        })}
      </nav>

      {aba === "aulas" && (
        <div className="grid gap-5 items-start [grid-template-columns:repeat(auto-fit,minmax(320px,1fr))]">
          <div className="flex flex-col gap-5">
            <EnviosDoAlunoAdmin alunoId={id} primeiroNome={primeiroNome} />
            <RegistrarAulaForm
              alunoId={id}
              primeiroNome={primeiroNome}
              aulaHoje={aulaHoje ? { id: aulaHoje.id, tema: aulaHoje.tema } : null}
              idioma={idioma}
              dupla={nomeParceira}
            />

            <form action={agendarAula} className={card}>
              <h2 className={h2}>Agendar próxima aula</h2>
              <input type="hidden" name="aluno_id" value={id} />
              <input type="hidden" name="idioma" value={idioma} />
              <div className="flex flex-wrap gap-2">
                <label className="flex flex-col gap-1.5 text-[13px] font-semibold">
                  Data e hora
                  <input type="datetime-local" name="data" required className={campo} />
                </label>
                <label className="flex-1 min-w-[200px] flex flex-col gap-1.5 text-[13px] font-semibold">
                  Tema
                  <input name="tema" required placeholder="Ex.: Fechar uma reunião" className={campo} />
                </label>
              </div>
              <input name="descricao" placeholder="Descrição curta (opcional)" aria-label="Descrição" className={campo} />
              {aRepor.length > 0 && (
                <label className="flex flex-col gap-1.5 text-[13px] font-semibold">
                  É reposição de
                  <select name="reposicao_de" defaultValue="" className={campo}>
                    <option value="">Não, é uma aula normal</option>
                    {aRepor.map((a) => (
                      <option key={a.id} value={a.id}>
                        {a.tema} ({a.data ? diaCurtoComMes(diaISO(a.data)) : ""})
                      </option>
                    ))}
                  </select>
                </label>
              )}
              <div>
                <SubmitButton className={botao} pendingText="Agendando..." savedText="✓ Agendada">
                  Agendar
                </SubmitButton>
              </div>
            </form>

            {(pedidos ?? []).length > 0 && (
              <section className="rounded-[18px] border border-[var(--gold)] bg-[var(--warning-bg)] p-[22px] flex flex-col gap-3">
                <h2 className="m-0 font-serif font-semibold text-[22px]">{primeiroNome} pediu para remarcar</h2>
                {(pedidos ?? []).map((p) => {
                  const a = temaDe.get(p.aula_id);
                  return (
                    <div key={p.id} className="flex flex-col gap-1 text-sm border-t border-[var(--border-soft)] pt-2.5">
                      <span className="font-semibold">
                        {a?.tema ?? "Aula"}
                        {a?.data ? ` · ${quandoCompleto(a.data)}` : ""}
                      </span>
                      {p.sugestao && <span>Sugere: {p.sugestao}</span>}
                      {p.mensagem && <span className="text-[var(--text-secondary)]">“{p.mensagem}”</span>}
                      <span className="text-xs text-[var(--text-secondary)]">Remarque ou desmarque a aula logo abaixo; o pedido some sozinho. </span>
                      <form action={resolverPedido}>
                        <input type="hidden" name="pedido_id" value={p.id} />
                        <input type="hidden" name="voltar" value={voltarFicha} />
                        <button type="submit" className="text-xs underline text-[var(--text-secondary)]">
                          Já resolvi por fora
                        </button>
                      </form>
                    </div>
                  );
                })}
              </section>
            )}

            {(proximas.length > 0 || aRepor.length > 0) && (
              <section className={card}>
                <h2 className={h2}>Próximas aulas</h2>
                {aRepor.length > 0 && (
                  <p className="m-0 text-sm rounded-xl bg-[var(--surface-2)] px-3.5 py-2.5">
                    <b>
                      {aRepor.length} {aRepor.length === 1 ? "reposição pendente" : "reposições pendentes"}:
                    </b>{" "}
                    {aRepor.map((a) => `${a.tema}${a.data ? ` (${diaCurtoComMes(diaISO(a.data))})` : ""}`).join(", ")}.
                    {fimContrato ? ` Repor até ${diaCurtoComMes(fimContrato)}, fim do contrato.` : ""} Ao agendar, escolha “É reposição de”.
                  </p>
                )}
                <ul className="m-0 p-0 list-none flex flex-col">
                  {proximas.map((a) => (
                    <li key={a.id} className="flex flex-col gap-2 py-2.5 border-t border-[var(--border-soft)]">
                      <div className="flex items-center gap-3">
                        <span className="flex-1 flex flex-col">
                          <span className="text-[15px] font-semibold">
                            {a.tema}
                            {a.reposicao_de && <span className="ml-2 text-xs font-semibold text-[var(--gold-text)]">Reposição</span>}
                            {pedidoDe.has(a.id) && <span className="ml-2 text-xs font-semibold text-[var(--danger-text)]">Pedido de remarcação</span>}
                          </span>
                          <span className="text-[13px] text-[var(--text-secondary)]">
                            {quandoCompleto(a.data!)}
                            {a.remarcada_de && ` · remarcada (era ${quandoCompleto(a.remarcada_de)})`}
                          </span>
                        </span>
                        <form action={excluirAula}>
                          <input type="hidden" name="aluno_id" value={id} />
                          <input type="hidden" name="id" value={a.id} />
                          <button
                            type="submit"
                            title="Apagar (para aula agendada por engano)"
                            className="text-xs text-[var(--text-faint)] hover:text-[var(--danger-text)]"
                          >
                            Apagar
                          </button>
                        </form>
                      </div>
                      <AulaMudar aulaId={a.id} data={a.data} voltar={voltarFicha} />
                      <PreviaForm aulaId={a.id} data={a.data} previa={a.previa} voltar={voltarFicha} />
                    </li>
                  ))}
                </ul>
              </section>
            )}
          </div>

          <div className="flex flex-col gap-5">
            <section className={card}>
              <h2 className={h2}>Tarefas e entregas</h2>
              <p className="m-0 text-sm text-[var(--text-secondary)] leading-relaxed">
                As tarefas aparecem para {primeiroNome} no Início (com o prazo) e no Plano, na semana do prazo. Quando ele entrega, a resposta, o áudio ou o
                link aparecem aqui embaixo de cada tarefa para você comentar.
              </p>
              {tarefas.length ? (
                tarefas.map((t) => {
                  const e = entregaDe.get(t.id);
                  const audio = audios.get(t.id);
                  return (
                    <div key={t.id} className="py-3 border-b border-[var(--border-soft)] flex flex-col gap-2">
                      <div className="flex items-start justify-between gap-3">
                        <span className="flex flex-col gap-0.5">
                          <span className="text-[15px] font-semibold">{t.texto}</span>
                          <span className="text-xs text-[var(--text-secondary)]">
                            {ENTREGA_ROTULO[t.entrega]}
                            {t.prazo ? ` · até ${diaCurtoComMes(t.prazo)}` : ""}
                          </span>
                        </span>
                        <span
                          className="shrink-0 text-xs font-semibold px-2.5 py-1 rounded-[10px]"
                          style={
                            e?.concluida
                              ? {
                                  background: "var(--success-bg)",
                                  color: "var(--success-text)",
                                }
                              : {
                                  background: "var(--warning-bg)",
                                  color: "var(--warning-text)",
                                }
                          }
                        >
                          {e?.concluida ? "Entregue" : "Pendente"}
                        </span>
                      </div>
                      {e?.resposta && <p className="m-0 text-sm bg-[var(--surface-2)] rounded-lg p-3 whitespace-pre-line">{e.resposta}</p>}
                      {audio && <audio controls src={audio} className="w-full" />}
                      {e?.concluida && (
                        <form action={comentarEntrega} className="flex gap-2">
                          <input type="hidden" name="aluno_id" value={id} />
                          <input type="hidden" name="tarefa_id" value={t.id} />
                          <input
                            name="comentario"
                            defaultValue={e.comentario ?? ""}
                            placeholder="Comentário para o aluno"
                            aria-label="Comentário"
                            className={`${campo} flex-1`}
                          />
                          <SubmitButton className={botaoLinha}>Salvar</SubmitButton>
                        </form>
                      )}
                      <form action={excluirTarefa}>
                        <input type="hidden" name="aluno_id" value={id} />
                        <input type="hidden" name="id" value={t.id} />
                        <button type="submit" className="text-xs text-[var(--text-faint)] hover:text-[var(--danger-text)]">
                          Excluir tarefa
                        </button>
                      </form>
                    </div>
                  );
                })
              ) : (
                <p className="m-0 text-sm text-[var(--text-secondary)]">Nenhuma tarefa ainda.</p>
              )}
              <form action={criarTarefa} className="flex flex-col gap-2 pt-2">
                <input type="hidden" name="aluno_id" value={id} />
                <input type="hidden" name="idioma" value={idioma} />
                <input name="texto" required placeholder="Nova tarefa avulsa" aria-label="Nova tarefa" className={campo} />
                <div className="flex flex-wrap gap-2">
                  <select name="entrega" defaultValue="feito" aria-label="Como entrega" className={campo}>
                    <option value="feito">Marcar como feita</option>
                    <option value="texto">Texto</option>
                    <option value="audio">Áudio</option>
                    <option value="link">Link externo</option>
                  </select>
                  <input name="prazo" type="date" aria-label="Prazo" className={campo} />
                  <input name="link_url" type="url" placeholder="Link (se for externo)" aria-label="Link" className={`${campo} flex-1 min-w-[160px]`} />
                </div>
                <div>
                  <SubmitButton className={botaoLinha} pendingText="Adicionando..." savedText="✓ Adicionada">
                    Adicionar tarefa
                  </SubmitButton>
                </div>
              </form>
            </section>

            <section className={card}>
              <h2 className={h2}>Aulas anteriores</h2>
              <p className="m-0 text-sm text-[var(--text-secondary)] leading-relaxed">
                Cada aula registrada fica aqui, com o resumo. {primeiroNome} vê o mesmo resumo no Plano, na semana da aula, e ele entra no relatório do mês. A
                nota interna fica só com a equipe.
              </p>
              {realizadas.length ? (
                realizadas.map((a) => (
                  <div key={a.id} className="py-3 border-b border-[var(--border-soft)] flex flex-col gap-1">
                    <span className="flex justify-between gap-3 text-[15px] font-semibold">
                      <span className={a.status === "cancelada" ? "text-[var(--text-secondary)]" : ""}>
                        {a.tema}
                        {a.reposicao_de && <span className="ml-2 text-xs font-semibold text-[var(--gold-text)]">Reposição</span>}
                      </span>
                      <span className="text-[13px] font-normal text-[var(--text-secondary)]">{a.data ? diaCurtoComMes(diaISO(a.data)) : ""}</span>
                    </span>
                    {a.status === "cancelada" && (
                      <span className="flex flex-wrap items-center gap-2 text-[13px] text-[var(--text-secondary)]">
                        <span className="font-semibold text-[var(--danger-text)]">
                          {a.cancelamento === "sem_reposicao"
                            ? "Falta sem aviso (conta como dada)"
                            : repostas.has(a.id)
                              ? "Desmarcada · já reposta"
                              : "Desmarcada · reposição pendente"}
                        </span>
                        {a.motivo && <span>· {a.motivo}</span>}
                        <form action={reativarAula}>
                          <input type="hidden" name="aula_id" value={a.id} />
                          <input type="hidden" name="voltar" value={voltarFicha} />
                          <button type="submit" className="text-xs underline">
                            Desfazer
                          </button>
                        </form>
                      </span>
                    )}
                    {a.resumo && <span className="text-[13px] text-[var(--text-secondary)]">{a.resumo}</span>}
                    {a.status !== "cancelada" && (
                      <details className="text-[13px]">
                        <summary className="cursor-pointer w-fit text-[var(--text-secondary)]">
                          {notaDaAula.has(a.id) ? (
                            <>
                              <span className="font-semibold text-[var(--gold-text)]">Nota interna:</span> {notaDaAula.get(a.id)}
                            </>
                          ) : (
                            "+ Nota interna"
                          )}
                        </summary>
                        <form action={salvarNotaInterna} className="mt-2 flex flex-col gap-2">
                          <input type="hidden" name="aluno_id" value={id} />
                          <input type="hidden" name="aula_id" value={a.id} />
                          <textarea
                            name="nota_interna"
                            rows={2}
                            defaultValue={notaDaAula.get(a.id) ?? ""}
                            placeholder={`Só a equipe vê. ${primeiroNome} não vê.`}
                            className="rounded-[10px] border border-[var(--border-strong)] bg-[var(--surface-2)] px-3 py-2 text-[14px] resize-y"
                          />
                          <div>
                            <SubmitButton className={botaoLinha} pendingText="Salvando..." savedText="✓ Salva">
                              Salvar nota
                            </SubmitButton>
                          </div>
                        </form>
                      </details>
                    )}
                    {a.status === "realizada" && (
                      <form action={salvarGravacao} className="flex gap-2 items-center text-[13px]">
                        <input type="hidden" name="aluno_id" value={id} />
                        <input type="hidden" name="aula_id" value={a.id} />
                        <input
                          name="gravacao_url"
                          defaultValue={a.gravacao_url ?? ""}
                          placeholder="Link da gravação (opcional, o aluno vê)"
                          aria-label="Link da gravação"
                          className="h-9 flex-1 min-w-0 rounded-[10px] border border-[var(--border-strong)] bg-[var(--surface)] px-3 text-[13px]"
                        />
                        <SubmitButton className={botaoLinha} pendingText="..." savedText="✓">
                          Salvar
                        </SubmitButton>
                      </form>
                    )}
                  </div>
                ))
              ) : (
                <p className="m-0 text-sm text-[var(--text-secondary)]">Nenhuma aula registrada ainda.</p>
              )}
            </section>
          </div>
        </div>
      )}

      {aba === "plano" && mentoria && <CicloMentoriaAdmin alunoId={id} idioma={idioma} primeiroNome={primeiroNome} />}
      {aba === "plano" && (
        <section className={card}>
          <div className="flex flex-wrap gap-3 justify-between items-center">
            <div className="flex flex-col gap-1 max-w-xl">
              <h2 className={h2}>{mentoria ? "Etapas do ciclo" : "Plano do semestre"}</h2>
              <p className="m-0 text-sm text-[var(--text-secondary)] leading-relaxed">
                O mapa do semestre: em cada período, o tema e a <b>entrega real</b>, ou seja, o que {primeiroNome} vai conseguir fazer no trabalho ao final
                (ex.: conduzir a weekly em espanhol). Ele vê esse mapa no topo do Plano e acompanha o que já cumpriu. Para começar rápido, use o modelo do
                programa e ajuste.
              </p>
            </div>
            {programas.length > 0 && (
              <form action={aplicarModelo} className="flex gap-2 items-center">
                <input type="hidden" name="aluno_id" value={id} />
                <input type="hidden" name="idioma" value={idioma} />
                <select name="turma_id" aria-label="Modelo" className={campo}>
                  {programas.map((p) => (
                    <option key={p.id} value={p.id}>
                      Modelo: {p.nome}
                    </option>
                  ))}
                </select>
                <SubmitButton className={botaoLinha} pendingText="Aplicando..." savedText="✓ Aplicado">
                  Usar modelo
                </SubmitButton>
              </form>
            )}
          </div>
          {etapas.map((e) => (
            <form
              key={e.id}
              action={salvarEtapa}
              className="grid gap-2.5 items-center py-2.5 border-b border-[var(--border-soft)] [grid-template-columns:minmax(110px,140px)_minmax(0,1fr)_minmax(0,1fr)_auto_auto]"
            >
              <input type="hidden" name="aluno_id" value={id} />
              <input type="hidden" name="id" value={e.id} />
              <input name="periodo" defaultValue={e.periodo} aria-label="Período" className={`${campo} font-semibold`} />
              <input name="tema" defaultValue={e.tema} aria-label="Tema" className={campo} />
              <input name="entrega" defaultValue={e.entrega ?? ""} placeholder="Entrega real" aria-label="Entrega real" className={campo} />
              <SubmitButton className={botaoLinha}>Salvar</SubmitButton>
              <button formAction={excluirEtapa} className="text-xs text-[var(--text-faint)] hover:text-[var(--danger-text)]">
                Excluir
              </button>
            </form>
          ))}
          <form action={salvarEtapa} className="grid gap-2.5 items-center pt-2 [grid-template-columns:minmax(110px,140px)_minmax(0,1fr)_minmax(0,1fr)_auto]">
            <input type="hidden" name="aluno_id" value={id} />
            <input type="hidden" name="idioma" value={idioma} />
            <input name="periodo" required placeholder="Ex.: Janeiro" aria-label="Período" className={campo} />
            <input name="tema" required placeholder="Tema" aria-label="Tema" className={campo} />
            <input name="entrega" placeholder="Entrega real" aria-label="Entrega real" className={campo} />
            <SubmitButton className={botao} pendingText="..." savedText="✓">
              Adicionar
            </SubmitButton>
          </form>
        </section>
      )}

      {aba === "evolucao" && (
        <div className="grid gap-5 items-start [grid-template-columns:repeat(auto-fit,minmax(320px,1fr))]">
          <CheckpointForm
            alunoId={id}
            competencias={competencias}
            iniciais={(ultimo?.niveis ?? {}) as Record<string, number>}
            numero={naRegua.length + 1}
            idioma={idioma}
            niveis={regua.niveis}
            turmaId={regua.turmaId}
            programa={regua.programa}
            ficha={regua.ficha}
            frasesAluno={frasesPhrasebank}
          />
          <section className={card}>
            <h2 className={h2}>Histórico</h2>
            <p className="m-0 text-sm text-[var(--text-secondary)] leading-relaxed">
              {primeiroNome} vê os checkpoints em Evolução. Eles também alimentam o relatório do mês e, para alunos de empresas, o relatório do RH.
            </p>
            {checkpoints.length ? (
              checkpoints.map((c) => {
                const n = (c.niveis ?? {}) as Record<string, number>;
                // Checkpoints antigos (sem programa) são lidos na régua padrão.
                const rotulos = c.turma_id && c.turma_id === regua.turmaId ? regua.niveis : cfg?.niveis;
                const dt = (c.detalhes ?? {}) as DetalhesPortal;
                return (
                  <div key={c.id} className="py-3 border-b border-[var(--border-soft)] flex flex-col gap-1.5">
                    <span className="flex justify-between text-[15px] font-semibold">
                      <span>{c.titulo || "Checkpoint"}</span>
                      <span className="text-[13px] font-normal text-[var(--text-secondary)]">{diaCurtoComMes(c.data)}</span>
                    </span>
                    <span className="text-[13px] text-[var(--text-secondary)]">
                      {Object.entries(n)
                        .map(([k, v]) => `${k}: ${nivel(v, rotulos)?.rotulo ?? "—"}`)
                        .join(" · ")}
                    </span>
                    <DetalhesCheckpoint d={dt} idioma={idioma} />
                    {c.comentario && <span className="text-[13px]">{c.comentario}</span>}
                  </div>
                );
              })
            ) : (
              <p className="m-0 text-sm text-[var(--text-secondary)]">Nenhum checkpoint ainda. O primeiro funciona como diagnóstico.</p>
            )}
          </section>
          <CartasFicha alunoId={id} idioma={idioma} primeiroNome={primeiroNome} />
          {programas.some((p) => /o portal · ingl/i.test(p.nome)) && (
            <section className={card}>
              <h2 className={h2}>Relatório final · O Portal · Inglês</h2>
              <p className="m-0 text-sm text-[var(--text-secondary)] leading-relaxed">
                Semana 51: as oito partes, a mensagem da Tuanne e o English summary, em PDF. {primeiroNome} vê em Evolução depois de publicado.
              </p>
              <Link
                href={`/relatorio/final/${id}`}
                className="self-start h-10 px-4 rounded-xl border border-[var(--border-strong)] text-sm font-semibold flex items-center"
              >
                Abrir o relatório final
              </Link>
            </section>
          )}
          <CertificadosAluno
            alunoId={id}
            nome={aluno.nome || aluno.email}
            programaSugerido={programas[0]?.nome ?? ""}
            podeEmitir={eu?.role === "admin"}
            portal={programas.some((p) => /o portal/i.test(p.nome))}
          />
        </div>
      )}

      {aba === "fichas" && (
        <div className="grid gap-5 items-start [grid-template-columns:repeat(auto-fit,minmax(320px,1fr))]">
          <form action={salvarFicha} className={card}>
            <h2 className={h2}>Nova ficha</h2>
            <p className="m-0 text-sm text-[var(--text-secondary)]">
              A ficha aparece para {primeiroNome}
              {nomeParceira ? ` e ${nomeParceira}` : ""} em Plano → Fichas de aula e dentro da aula escolhida.
            </p>
            <input type="hidden" name="aluno_id" value={id} />
            <input type="hidden" name="idioma" value={idioma} />
            <label className="flex flex-col gap-1.5 text-[13px] font-semibold">
              Título
              <input name="titulo" required placeholder="Ficha 4 · Negociar prazos" className={campo} />
            </label>
            <label className="flex flex-col gap-1.5 text-[13px] font-semibold">
              Descrição (opcional)
              <input name="descricao" placeholder="O tema da aula numa frase" className={campo} />
            </label>
            <label className="flex flex-col gap-1.5 text-[13px] font-semibold">
              Aula
              <select name="aula_id" defaultValue="" className={campo}>
                <option value="">Sem aula ligada</option>
                {aulas
                  .filter((a) => a.data && a.status !== "cancelada")
                  .slice(0, 40)
                  .map((a) => (
                    <option key={a.id} value={a.id}>
                      {diaCurtoComMes(a.data!.slice(0, 10))} · {a.tema}
                    </option>
                  ))}
              </select>
            </label>
            <label className="flex flex-col gap-1.5 text-[13px] font-semibold">
              Link da ficha (PDF, Google Docs, Canva…)
              <input type="url" name="url" placeholder="https://..." className={campo} />
            </label>
            <label className="flex flex-col gap-1.5 text-[13px] font-semibold">
              Ou envie o arquivo da ficha (.html)
              <input type="file" name="arquivo" accept=".html,.htm,text/html" className="text-[13px] font-normal" />
            </label>
            <label className="flex flex-col gap-1.5 text-[13px] font-semibold">
              Ou cole o HTML da ficha
              <textarea
                name="conteudo_html"
                rows={5}
                className="rounded-[10px] border border-[var(--border-strong)] bg-[var(--surface)] p-3 text-[13px] font-mono font-normal"
              />
            </label>
            <div>
              <SubmitButton className={botao}>Publicar ficha</SubmitButton>
            </div>
          </form>
          <section className={card}>
            <h2 className={h2}>Fichas de {primeiroNome}</h2>
            {(todasFichas ?? []).filter((f) => doIdiomaAtual(f.idioma)).length ? (
              <ul className="m-0 p-0 list-none divide-y divide-[var(--border)] border border-[var(--border)] rounded-xl">
                {(todasFichas ?? [])
                  .filter((f) => doIdiomaAtual(f.idioma))
                  .map((f) => {
                    const aula = (todasAulas ?? []).find((a) => a.id === f.aula_id);
                    return (
                      <li key={f.id} className="p-3 flex items-start gap-3">
                        <div className="flex-1 min-w-0 flex flex-col gap-0.5">
                          <Link href={`/previa/${id}/fichas/${f.id}`} className="text-[15px] font-semibold hover:underline">
                            {f.titulo}
                          </Link>
                          <span className="text-xs text-[var(--text-secondary)]">
                            {aula ? `Aula: ${aula.tema}` : "Sem aula ligada"} · {f.url ? "link" : "página"}
                          </span>
                        </div>
                        <form action={excluirFicha}>
                          <input type="hidden" name="id" value={f.id} />
                          <input type="hidden" name="aluno_id" value={id} />
                          <ConfirmarExclusao rotulo="Excluir" aviso={`Excluir a ficha “${f.titulo}”? O aluno deixa de vê-la.`} />
                        </form>
                      </li>
                    );
                  })}
              </ul>
            ) : (
              <p className="m-0 text-sm text-[var(--text-secondary)]">Nenhuma ficha ainda.</p>
            )}
          </section>
        </div>
      )}

      {aba === "glossario" && (
        <div className="grid gap-5 items-start [grid-template-columns:repeat(auto-fit,minmax(320px,1fr))]">
          <section className={card}>
            <h2 className={h2}>Glossário de {primeiroNome}</h2>
            <p className="m-0 text-sm text-[var(--text-secondary)]">Termos exclusivos: só {primeiroNome} vê, junto com os glossários gerais.</p>
            <GlossarioForm categoria={null} alunoId={id} />
            <GlossarioImportForm categoria={null} alunoId={id} />
          </section>
          <section className={card}>
            <h2 className={h2}>Termos ({(termosAluno ?? []).filter((t) => !t.idioma || t.idioma === idioma || t.idioma === "espanhol_ingles").length})</h2>
            {(termosAluno ?? []).length ? (
              <ul className="m-0 p-0 list-none divide-y divide-[var(--border)] border border-[var(--border)] rounded-xl">
                {(termosAluno ?? [])
                  .filter((t) => !t.idioma || t.idioma === idioma || t.idioma === "espanhol_ingles")
                  .map((t) => (
                    <GlossarioTermoRow key={t.id} termo={t} categorias={[]} />
                  ))}
              </ul>
            ) : (
              <p className="m-0 text-sm text-[var(--text-secondary)]">Nenhum termo exclusivo ainda.</p>
            )}
          </section>
        </div>
      )}

      {aba === "dados" && (
        <>
          <form id="notas" action={salvarNotasAluno} className={`${card} max-w-2xl scroll-mt-6`}>
            <h2 className={h2}>Para quem dá aula · {ROTULO_IDIOMA[idioma]}</h2>
            <p className="m-0 text-sm text-[var(--text-secondary)]">
              Aparece no resumo do aluno para você e para os professores de {ROTULO_IDIOMA[idioma].toLowerCase()} dele.
            </p>
            <input type="hidden" name="aluno_id" value={id} />
            <input type="hidden" name="idioma" value={idioma} />
            {[
              { n: "area", l: "Área e profissão", v: notas?.area, p: "Ex.: engenharia de software, trabalha com times da América Latina" },
              { n: "interesses", l: "Gosta de", v: notas?.interesses, p: "Ex.: futebol, música, filmes, viagens, a filha" },
              { n: "temas", l: "Temas sugeridos para as aulas", v: notas?.temas, p: "Ex.: reuniões com o time do México, apresentações" },
              { n: "evitar", l: "Evitar em aula", v: notas?.evitar, p: "Ex.: política e religião" },
              { n: "observacoes", l: "Observações", v: notas?.observacoes, p: "Ex.: prefere correção no fim da aula" },
            ].map((c) => (
              <label key={c.n} className="flex flex-col gap-1.5 text-[13px] font-semibold">
                {c.l}
                <input name={c.n} defaultValue={c.v ?? ""} placeholder={c.p} className={campo} />
              </label>
            ))}
            <div>
              <SubmitButton className={botao} pendingText="Salvando..." savedText="✓ Salvo">
                Salvar
              </SubmitButton>
            </div>
          </form>

          {ehAdmin && (
            <form action={salvarPrivadoAluno} className={`${card} max-w-2xl`}>
              <h2 className={h2}>Confidencial · só você vê</h2>
              <p className="m-0 text-sm text-[var(--text-secondary)]">
                Nenhum professor vê estes dados, em nenhum idioma. O banco de dados também bloqueia o acesso.
              </p>
              <input type="hidden" name="aluno_id" value={id} />
              {[
                { n: "empresa", l: "Empresa", v: privado?.empresa, p: "" },
                { n: "cargo", l: "Cargo", v: privado?.cargo, p: "" },
                { n: "telefone", l: "WhatsApp", v: privado?.telefone, p: "+55 ..." },
                { n: "email_contato", l: "E-mail de contato (se for outro)", v: privado?.email_contato, p: "" },
                { n: "endereco", l: "Endereço", v: privado?.endereco, p: "" },
                { n: "observacoes", l: "Nota pessoal", v: privado?.observacoes, p: "Só para você" },
              ].map((c) => (
                <label key={c.n} className="flex flex-col gap-1.5 text-[13px] font-semibold">
                  {c.l}
                  <input name={c.n} defaultValue={c.v ?? ""} placeholder={c.p} className={campo} />
                </label>
              ))}
              <div>
                <SubmitButton className={botao} pendingText="Salvando..." savedText="✓ Salvo">
                  Salvar
                </SubmitButton>
              </div>
            </form>
          )}
          <section className={`${card} max-w-2xl`}>
            <h2 className={h2}>Mentoria em dupla</h2>
            {!ehAdmin ? (
              <p className="m-0 text-sm text-[var(--text-secondary)]">
                {parceira ? (
                  <>
                    {primeiroNome} faz aula em dupla com <b>{parceira.nome || parceira.email}</b>. Agendar, remarcar, desmarcar e registrar uma aula vale para
                    as duas.
                  </>
                ) : (
                  `${primeiroNome} faz aula individual.`
                )}{" "}
                Formar ou desfazer dupla fica com a administração da escola.
              </p>
            ) : parceira ? (
              <>
                <p className="m-0 text-sm">
                  {primeiroNome} faz aula em dupla com <b>{parceira.nome || parceira.email}</b>. Agendar, remarcar, desmarcar e registrar uma aula vale para as
                  duas; tarefas, glossário e evolução continuam individuais.
                </p>
                <form action={desfazerDupla}>
                  <input type="hidden" name="aluno_id" value={id} />
                  <ConfirmarExclusao
                    rotulo="Desfazer a dupla"
                    aviso="As próximas aulas passam a ser separadas (cada uma com a sua). O histórico continua como está."
                    confirmar="Sim, desfazer"
                  />
                </form>
              </>
            ) : (
              <form action={formarDupla} className="flex flex-wrap items-end gap-2">
                <input type="hidden" name="aluno_id" value={id} />
                <label className="flex flex-col gap-1.5 text-[13px] font-semibold flex-1 min-w-[200px]">
                  Fazer dupla com
                  <select name="dupla_com" required defaultValue="" className={campo}>
                    <option value="" disabled>
                      Escolha o aluno
                    </option>
                    {(outrosAlunos ?? [])
                      .filter((o) => !o.email.startsWith("demonstracao@"))
                      .map((o) => (
                        <option key={o.id} value={o.id}>
                          {o.nome || o.email}
                        </option>
                      ))}
                  </select>
                </label>
                <SubmitButton className={botao} pendingText="Salvando..." savedText="✓ Dupla formada">
                  Formar dupla
                </SubmitButton>
              </form>
            )}
          </section>
          <form action={salvarDadosAluno} className={`${card} max-w-2xl`}>
            <h2 className={h2}>Dados do aluno</h2>
            <input type="hidden" name="aluno_id" value={id} />
            {[
              {
                n: "objetivo",
                l: "Objetivo",
                v: aluno.objetivo,
                p: "Ex.: conduzir as reuniões com o time do México",
              },
              {
                n: "foco",
                l: "Foco do mês",
                v: aluno.foco,
                p: "Ex.: abrir e fechar reuniões",
              },
              {
                n: "horario",
                l: "Dia e horário das aulas",
                v: aluno.horario,
                p: "Ex.: quartas, 18h",
              },
              // O plano é comercial: só a administração muda.
              ...(ehAdmin
                ? [
                    {
                      n: "plano_nome",
                      l: "Plano",
                      v: aluno.plano_nome,
                      p: "Ex.: plano semestral",
                    },
                  ]
                : []),
              {
                n: "link_aula",
                l: "Link da sala de aula",
                v: aluno.link_aula,
                p: "https://meet.google.com/...",
              },
            ].map((c) => (
              <label key={c.n} className="flex flex-col gap-1.5 text-[13px] font-semibold">
                {c.l}
                <input name={c.n} defaultValue={c.v ?? ""} placeholder={c.p} className={campo} />
              </label>
            ))}
            <div>
              <SubmitButton className={botao} pendingText="Salvando..." savedText="✓ Salvo">
                Salvar dados
              </SubmitButton>
            </div>
            {ehAdmin && (
              <p className="m-0 text-[13px] text-[var(--text-secondary)]">
                Programas e professor responsável ficam em{" "}
                <Link href="/admin/alunos" className="font-semibold text-[var(--gold-text)]">
                  Pessoas
                </Link>
                .
              </p>
            )}
          </form>
        </>
      )}
    </div>
  );
}

// Ficha do checkpoint do Portal no histórico (só o que foi preenchido).
function DetalhesCheckpoint({ d, idioma }: { d: DetalhesPortal; idioma?: string | null }) {
  const linhas: [string, string][] = [];
  if (d.habilidade) linhas.push(["Habilidade do capítulo", d.habilidade]);
  for (const [k, v] of Object.entries(d.evidencias ?? {})) linhas.push([`Evidência · ${k}`, v]);
  if (d.espelho) linhas.push(["Espelho", d.espelho]);
  if (d.ponto_forte) linhas.push(["Ponto forte", d.ponto_forte]);
  if (d.focos?.length) linhas.push([d.focos.length > 1 ? "Focos" : "Foco", d.focos.join(" · ")]);
  if (d.frases?.length) linhas.push([idioma === "ingles" ? "Phrasebank" : "Frases", d.frases.join(" · ")]);
  if (d.meta) linhas.push(["Meta no trabalho real", d.meta]);
  if (d.habito) linhas.push(["Hábito fora da aula", d.habito]);
  if (d.continuidade)
    linhas.push([
      "Continuidade",
      `${ROTULO_CONTINUIDADE[d.continuidade]}${d.continuidade_data ? ` · ${d.continuidade_data.split("-").reverse().join("/")}` : ""}`,
    ]);
  if (d.travessia_candidata) linhas.push([`${ritoFinal(idioma)} candidata`, d.travessia_candidata]);
  if (d.candidatas?.length) linhas.push([`Candidatas ao ${ritoFinal(idioma)}`, d.candidatas.join(" · ")]);
  if (!linhas.length) return null;
  return (
    <dl className="m-0 grid gap-1 text-[13px]">
      {linhas.map(([k, v]) => (
        <div key={k}>
          <dt className="inline font-semibold">{k}: </dt>
          <dd className="inline m-0">{v}</dd>
        </div>
      ))}
    </dl>
  );
}
