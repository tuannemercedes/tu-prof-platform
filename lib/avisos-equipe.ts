import type { createClient } from "@/lib/supabase/server";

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
    pendencias.push({ id: "missoes", titulo: `${missoes} ${missoes === 1 ? "missão esperando" : "missões esperando"} seu comentário`, href: "/admin/missoes", criadoEm: "" });
  ((remarcar ?? []) as unknown as ({ id: string; aluno_id: string; criado_em: string } & ComNome)[]).forEach((p) =>
    pendencias.push({ id: p.id, titulo: `${primeiro(p.profiles?.nome)} pediu para remarcar uma aula`, href: `/admin/alunos/${p.aluno_id}`, criadoEm: p.criado_em })
  );
  ((exclusoes ?? []) as unknown as ({ id: string; aluno_id: string; criado_em: string } & ComNome)[]).forEach((p) =>
    pendencias.push({ id: p.id, titulo: `${primeiro(p.profiles?.nome)} pediu a exclusão da conta`, href: `/admin/alunos/${p.aluno_id}`, criadoEm: p.criado_em })
  );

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
    porPesquisa.set(r.pesquisa_id, { n: (a?.n ?? 0) + 1, em: a?.em && a.em > r.criado_em ? a.em : r.criado_em, empresa: r.pesquisas.empresa_id, titulo: r.pesquisas.titulo });
  });
  porPesquisa.forEach((p, id) =>
    novidades.push({
      id: `p-${id}`,
      titulo: `${p.n} ${p.n === 1 ? "nova resposta" : "novas respostas"} na pesquisa “${p.titulo}”`,
      href: `/admin/empresas/${p.empresa}?aba=pesquisa`,
      criadoEm: p.em,
    })
  );
  novidades.sort((a, b) => (a.criadoEm < b.criadoEm ? 1 : -1));
  return { pendencias, novidades: novidades.slice(0, 20) };
}
