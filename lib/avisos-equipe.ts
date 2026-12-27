import type { createClient } from "@/lib/supabase/server";
import { fimDoPlano } from "@/lib/financeiro";

// O sino da equipe: o que precisa de ação (fica até ser resolvido) e as
// novidades desde a última vez que a pessoa abriu o sino. Tudo calculado
// a partir das tabelas; a RLS já limita o professor aos alunos dele.
export type AvisoEquipe = { id: string; titulo: string; href: string; criadoEm: string };

type Supa = Awaited<ReturnType<typeof createClient>>;
const primeiro = (nome: string | null | undefined) => (nome || "Aluno").split(" ")[0];

export async function getAvisosEquipe(supabase: Supa, eu: { id: string; role: string }) {
  const admin = eu.role === "admin";
  const { data: perfil } = await supabase.from("profiles").select("ultimo_acesso_novidades").eq("id", eu.id).maybeSingle();
  const desde = perfil?.ultimo_acesso_novidades ?? new Date(Date.now() - 7 * 864e5).toISOString();
  const semana = new Date(Date.now() - 14 * 864e5).toISOString();
  const nada = Promise.resolve({ data: null });

  const [{ count: missoes }, { data: remarcar }, { data: exclusoes }, { data: entregas }, { data: rsvps }, { data: respostas }] = await Promise.all([
    supabase.from("missao_entregas").select("id", { count: "exact", head: true }).is("comentario_em", null).eq("precisa_correcao", true),
    supabase.from("pedidos_remarcacao").select("id, aluno_id, criado_em, profiles(nome)").is("resolvido_em", null).order("criado_em"),
    admin ? supabase.from("pedidos_conta").select("id, aluno_id, criado_em, profiles(nome)").is("resolvido_em", null) : nada,
    supabase
      .from("tarefa_entregas")
      .select("tarefa_id, aluno_id, updated_at, tarefas(texto), profiles(nome)")
      .eq("concluida", true)
      .gt("updated_at", desde > semana ? desde : semana)
      .order("updated_at", { ascending: false })
      .limit(15),
    supabase
      .from("clube_rsvps")
      .select("tema_id, aluno_id, updated_at, clube_temas(tema), profiles(nome)")
      .eq("confirmado", true)
      .gt("updated_at", desde > semana ? desde : semana)
      .order("updated_at", { ascending: false })
      .limit(10),
    admin
      ? supabase
          .from("pesquisa_respostas")
          .select("pesquisa_id, criado_em, pesquisas(empresa_id, titulo)")
          .gt("criado_em", desde > semana ? desde : semana)
          .order("criado_em", { ascending: false })
      : nada,
  ]);

  type ComNome = { profiles: { nome: string | null } | null };
  const pendencias: AvisoEquipe[] = [];
  if (missoes)
    pendencias.push({
      id: "missoes",
      titulo: `${missoes} ${missoes === 1 ? "missão esperando" : "missões esperando"} seu comentário`,
      href: "/admin/missoes",
      criadoEm: "",
    });
  ((remarcar ?? []) as unknown as ({ id: string; aluno_id: string; criado_em: string } & ComNome)[]).forEach((p) =>
    pendencias.push({
      id: p.id,
      titulo: `${primeiro(p.profiles?.nome)} pediu para remarcar uma aula`,
      href: `/admin/alunos/${p.aluno_id}`,
      criadoEm: p.criado_em,
    }),
  );
  ((exclusoes ?? []) as unknown as ({ id: string; aluno_id: string; criado_em: string } & ComNome)[]).forEach((p) =>
    pendencias.push({
      id: p.id,
      titulo: `${primeiro(p.profiles?.nome)} pediu a exclusão da conta`,
      href: `/admin/alunos/${p.aluno_id}`,
      criadoEm: p.criado_em,
    }),
  );

  // Recados esperando resposta (a última mensagem da conversa é do aluno).
  // Professor: os dele (RLS). Fundadora: os dos alunos sem professor ou dela, e qualquer um parado há mais de 24 h.
  {
    const { data: recados } = await supabase
      .from("recados")
      .select("aluno_id, autor_id, criado_em, aluno:profiles!recados_aluno_id_fkey(nome, professor_id)")
      .gt("criado_em", new Date(Date.now() - 60 * 864e5).toISOString())
      .order("criado_em", { ascending: false })
      .limit(400);
    type R = { aluno_id: string; autor_id: string; criado_em: string; aluno: { nome: string | null; professor_id: string | null } | null };
    const vistos = new Set<string>();
    ((recados ?? []) as unknown as R[]).forEach((r) => {
      if (vistos.has(r.aluno_id)) return;
      vistos.add(r.aluno_id);
      if (r.autor_id !== r.aluno_id) return;
      const meu = !admin || !r.aluno?.professor_id || r.aluno.professor_id === eu.id;
      const parado = Date.now() - Date.parse(r.criado_em) > 24 * 36e5;
      if (!meu && !parado) return;
      pendencias.push({
        id: `rec-${r.aluno_id}`,
        titulo: `${primeiro(r.aluno?.nome)} mandou um recado${parado ? " (há mais de 24 h)" : ""}`,
        href: `/admin/recados/${r.aluno_id}`,
        criadoEm: r.criado_em,
      });
    });
  }

  // Material que o mentorado mandou para a próxima aula e ninguém viu ainda (RLS: professor, só os dele).
  {
    const { data: envios } = await supabase
      .from("envios_aluno")
      .select("aluno_id, criado_em, aluno:profiles!envios_aluno_aluno_id_fkey(nome)")
      .is("visto_em", null)
      .order("criado_em", { ascending: false })
      .limit(50);
    const vistos = new Set<string>();
    ((envios ?? []) as unknown as { aluno_id: string; criado_em: string; aluno: { nome: string | null } | null }[]).forEach((e) => {
      if (vistos.has(e.aluno_id)) return;
      vistos.add(e.aluno_id);
      pendencias.push({
        id: `env-${e.aluno_id}`,
        titulo: `${primeiro(e.aluno?.nome)} mandou material para a próxima aula`,
        href: `/admin/alunos/${e.aluno_id}`,
        criadoEm: e.criado_em,
      });
    });
  }

  // Fim de plano (só a fundadora): pedidos de renovação e planos que terminam nos próximos 30 dias.
  if (admin) {
    const hoje = new Intl.DateTimeFormat("en-CA", { timeZone: "America/Bahia" }).format(new Date());
    const em30 = new Date(Date.parse(hoje) + 30 * 864e5).toISOString().slice(0, 10);
    const [{ data: renovar }, { data: planos }, { data: portal }] = await Promise.all([
      supabase.from("pedidos_renovacao").select("id, aluno_id, criado_em, profiles(nome)").is("resolvido_em", null).order("criado_em"),
      supabase.from("planos_alunos").select("id, aluno_id, cliente, inicio, meses").is("encerrado_em", null).not("meses", "is", null),
      supabase.from("portal_acessos").select("aluno_id, fim, profiles(nome)").gte("fim", hoje).lte("fim", em30),
    ]);
    ((renovar ?? []) as unknown as ({ id: string; aluno_id: string; criado_em: string } & ComNome)[]).forEach((p) =>
      pendencias.push({
        id: `r-${p.id}`,
        titulo: `${primeiro(p.profiles?.nome)} quer renovar o plano`,
        href: `/admin/alunos/${p.aluno_id}`,
        criadoEm: p.criado_em,
      }),
    );
    const dataBR = (iso: string) => iso.split("-").reverse().slice(0, 2).join("/");
    const avisados = new Set<string>();
    (planos ?? []).forEach((p) => {
      const fim = fimDoPlano(p as { inicio: string; meses: number });
      if (!fim || fim < hoje || fim > em30) return;
      if (p.aluno_id) avisados.add(p.aluno_id as string);
      pendencias.push({
        id: `f-${p.id}`,
        titulo: `O plano de ${primeiro(p.cliente as string)} termina em ${dataBR(fim)}`,
        href: p.aluno_id ? `/admin/alunos/${p.aluno_id}` : "/admin/financeiro",
        criadoEm: "",
      });
    });
    ((portal ?? []) as unknown as ({ aluno_id: string; fim: string } & ComNome)[]).forEach((p) => {
      if (avisados.has(p.aluno_id)) return;
      pendencias.push({
        id: `fp-${p.aluno_id}`,
        titulo: `O Portal de ${primeiro(p.profiles?.nome)} termina em ${dataBR(p.fim)}`,
        href: `/admin/alunos/${p.aluno_id}`,
        criadoEm: "",
      });
    });
  }

  const novidades: AvisoEquipe[] = [];
  ((entregas ?? []) as unknown as ({ tarefa_id: string; aluno_id: string; updated_at: string; tarefas: { texto: string } | null } & ComNome)[]).forEach((e) => {
    if (e.updated_at <= desde) return;
    novidades.push({
      id: `t-${e.tarefa_id}-${e.aluno_id}`,
      titulo: `${primeiro(e.profiles?.nome)} entregou: ${e.tarefas?.texto ?? "uma tarefa"}`,
      href: `/admin/alunos/${e.aluno_id}?aba=aulas`,
      criadoEm: e.updated_at,
    });
  });
  ((rsvps ?? []) as unknown as ({ tema_id: string; aluno_id: string; updated_at: string; clube_temas: { tema: string } | null } & ComNome)[]).forEach((r) => {
    if (r.updated_at <= desde) return;
    novidades.push({
      id: `c-${r.tema_id}-${r.aluno_id}`,
      titulo: `${primeiro(r.profiles?.nome)} confirmou presença no Club: ${r.clube_temas?.tema ?? ""}`,
      href: "/admin/clube",
      criadoEm: r.updated_at,
    });
  });
  // Respostas de pesquisa: uma linha por pesquisa (são anônimas no relatório).
  const porPesquisa = new Map<string, { n: number; em: string; empresa: string; titulo: string }>();
  ((respostas ?? []) as unknown as { pesquisa_id: string; criado_em: string; pesquisas: { empresa_id: string; titulo: string } | null }[]).forEach((r) => {
    if (r.criado_em <= desde || !r.pesquisas) return;
    const a = porPesquisa.get(r.pesquisa_id);
    porPesquisa.set(r.pesquisa_id, {
      n: (a?.n ?? 0) + 1,
      em: a?.em && a.em > r.criado_em ? a.em : r.criado_em,
      empresa: r.pesquisas.empresa_id,
      titulo: r.pesquisas.titulo,
    });
  });
  porPesquisa.forEach((p, id) =>
    novidades.push({
      id: `p-${id}`,
      titulo: `${p.n} ${p.n === 1 ? "nova resposta" : "novas respostas"} na pesquisa “${p.titulo}”`,
      href: `/admin/empresas/${p.empresa}?aba=pesquisa`,
      criadoEm: p.em,
    }),
  );
  // Avaliações das aulas: uma linha só, com quantas chegaram desde a última vez que o sino foi aberto.
  // A RLS dá à fundadora todas e ao professor só as que o aluno liberou.
  const { data: avaliacoes } = await supabase.from("avaliacoes_aula").select("nota, criado_em").not("nota", "is", null).gt("criado_em", desde);
  if (avaliacoes?.length) {
    const n = avaliacoes.length;
    const baixas = avaliacoes.filter((a) => (a.nota as number) <= 2).length;
    novidades.push({
      id: `av-${avaliacoes
        .map((a) => a.criado_em)
        .sort()
        .at(-1)}`,
      titulo: `${n} ${n === 1 ? "nova avaliação" : "novas avaliações"} de aula${baixas ? ` (${baixas} com nota baixa)` : ""}`,
      href: "/admin/avaliacoes",
      criadoEm: avaliacoes
        .map((a) => a.criado_em as string)
        .sort()
        .at(-1)!,
    });
  }
  novidades.sort((a, b) => (a.criadoEm < b.criadoEm ? 1 : -1));
  return { pendencias, novidades: novidades.slice(0, 20) };
}
