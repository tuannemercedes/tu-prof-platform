import type { Conversa } from "@/components/conversa-guiada";
import { urlCapa } from "@/lib/capas";
import { notFound, redirect } from "next/navigation";
import { doIdioma } from "@/lib/idioma";
import { createClient } from "@/lib/supabase/server";
import { getLiberados, liberado, rota, type Visao } from "@/lib/visao";
import { type MaterialCardData } from "@/components/material-card";
import PlayerModulo from "@/components/player-modulo";
import { TrilhaProgressProvider } from "@/components/trilha-progress-context";
import { abertoNoPortal, getAcessoPortal, textoTrava } from "@/lib/portal-acesso";
import { fraseDoPhrasebank } from "@/lib/phrasebank";

export default async function TelaModulo({ v, id }: { v: Visao; id: string }) {
  const supabase = await createClient();
  const [lib, acesso] = await Promise.all([getLiberados(supabase, v), getAcessoPortal(supabase, v.alunoId)]);

  const [{ data: materia }, { data: materiais }, { data: progresso }, { data: fases }] = await Promise.all([
    supabase.from("materias").select("id, titulo, capa_path, descricao").eq("id", id).single(),
    supabase
      .from("materiais")
      .select("id, titulo, tipo, conteudo_html, arquivo_path, capa_path, url, ordem, fase_id, idioma, entrega, conversa, recursos")
      .eq("materia_id", id)
      .order("ordem")
      .order("created_at"),
    supabase.from("progresso").select("material_id, concluido").eq("aluno_id", v.alunoId),
    supabase.from("fases").select("id, titulo, ordem").eq("materia_id", id).order("ordem"),
  ]);

  if (!materia) notFound();

  // Entregas das Missões deste módulo (áudio com link temporário).
  const idsMissao = (materiais ?? []).filter((m) => m.tipo === "missao").map((m) => m.id);
  const { data: entregasBrutas } = idsMissao.length
    ? await supabase
        .from("missao_entregas")
        .select("id, material_id, created_at, texto, audio_path, comentario, comentario_em, comentario_nome, comentario_audio_path, phrasebank_chave")
        .eq("aluno_id", v.alunoId)
        .in("material_id", idsMissao)
        .order("created_at")
    : { data: [] };
  const entregas = await Promise.all(
    (entregasBrutas ?? []).map(async (e) => ({
      ...e,
      audioUrl: e.audio_path ? ((await supabase.storage.from("entregas").createSignedUrl(e.audio_path, 3600)).data?.signedUrl ?? null) : null,
      devolutivaUrl: e.comentario_audio_path
        ? ((await supabase.storage.from("entregas").createSignedUrl(e.comentario_audio_path, 3600)).data?.signedUrl ?? null)
        : null,
      phrasebank: fraseDoPhrasebank(e.phrasebank_chave),
    })),
  );

  // Recursos especiais do Espanhol Chave: o espelho de «¿Quién eres?» e a reescrita do Checkpoint do Módulo 5.
  const recursosDe = (m: { recursos?: string[] | null }) => m.recursos ?? [];
  const assinar = async (path: string | null) =>
    path ? ((await supabase.storage.from("entregas").createSignedUrl(path, 3600)).data?.signedUrl ?? null) : null;
  const rotuloEspelho = (titulo: string) =>
    titulo.startsWith("Gravação de partida")
      ? "Comece aqui"
      : titulo.startsWith("Desafio da Base")
        ? "Desafio da Base"
        : titulo.startsWith("Desafio da Ampliação")
          ? "Desafio da Ampliação"
          : titulo.startsWith("Desafio Final")
            ? "Desafio Final"
            : titulo;
  async function gravacoesEspelho(materialAtual: string) {
    // Só as gravações do mesmo idioma: quem faz o Espanhol Chave e o Inglês Chave tem dois espelhos separados.
    const { data: atual } = await supabase.from("materiais").select("idioma").eq("id", materialAtual).maybeSingle();
    let q = supabase.from("materiais").select("id, titulo").contains("recursos", ["quien_eres"]);
    if (atual?.idioma) q = q.eq("idioma", atual.idioma);
    const { data: fontes } = await q;
    const ids = (fontes ?? []).map((f) => f.id).filter((x) => x !== materialAtual);
    if (!ids.length) return [];
    const { data: es } = await supabase
      .from("missao_entregas")
      .select("material_id, created_at, audio_path")
      .eq("aluno_id", v.alunoId)
      .in("material_id", ids)
      .order("created_at", { ascending: false });
    // A última entrega de cada gravação, da mais antiga para a mais recente.
    const ultima = new Map<string, { material_id: string; created_at: string; audio_path: string | null }>();
    for (const e of es ?? []) if (!ultima.has(e.material_id)) ultima.set(e.material_id, e);
    const lista = [...ultima.values()].sort((a, b) => a.created_at.localeCompare(b.created_at));
    return Promise.all(
      lista.map(async (e) => ({
        titulo: rotuloEspelho((fontes ?? []).find((f) => f.id === e.material_id)?.titulo ?? ""),
        data: e.created_at,
        audioUrl: await assinar(e.audio_path),
      })),
    );
  }
  async function textoCheckpointM5() {
    const { data: fonte } = await supabase.from("materiais").select("id, titulo").contains("recursos", ["checkpoint_m5"]).limit(1).maybeSingle();
    if (!fonte) return null;
    const { data: e } = await supabase
      .from("missao_entregas")
      .select("texto, created_at")
      .eq("aluno_id", v.alunoId)
      .eq("material_id", fonte.id)
      .not("texto", "is", null)
      .order("created_at", { ascending: false })
      .limit(1)
      .maybeSingle();
    return e?.texto ? { titulo: "Checkpoint del Módulo 5", texto: e.texto as string, data: e.created_at as string } : null;
  }
  const precisaEspelho = (materiais ?? []).find((m) => recursosDe(m).includes("espelho"));
  const precisaTexto = (materiais ?? []).some((m) => recursosDe(m).includes("reescrever_m5"));
  const [espelho, textoAnterior] = await Promise.all([
    precisaEspelho ? gravacoesEspelho(precisaEspelho.id) : Promise.resolve([]),
    precisaTexto ? textoCheckpointM5() : Promise.resolve(null),
  ]);

  const progressoMap = new Map((progresso ?? []).map((p) => [p.material_id, p.concluido]));

  const materiaisComUrl: (MaterialCardData & { fase_id: string | null })[] = await Promise.all(
    (materiais ?? [])
      .filter((m) => liberado(lib, m.id) && doIdioma(m.idioma, v.idioma) && abertoNoPortal(acesso, m.id))
      .map(async (m) => {
        let signedUrl: string | null = null;
        if (m.tipo === "pdf" && m.arquivo_path) {
          const { data } = await supabase.storage.from("materiais").createSignedUrl(m.arquivo_path, 3600);
          signedUrl = data?.signedUrl ?? null;
        }
        const capaUrl = urlCapa(supabase, m.capa_path);
        return {
          id: m.id,
          titulo: m.titulo,
          tipo: m.tipo,
          conteudo_html: m.conteudo_html,
          url: m.url,
          signedUrl,
          capaUrl,
          concluido: progressoMap.get(m.id) ?? false,
          fase_id: m.fase_id,
          entrega: m.entrega,
          conversa: m.tipo === "missao" ? (m.conversa as Conversa | null) : null,
          fechada: m.tipo === "missao" && !!acesso?.materiaisConsulta.has(m.id),
          entregas: m.tipo === "missao" ? entregas.filter((e) => e.material_id === m.id) : undefined,
          recursos: recursosDe(m),
          espelho: recursosDe(m).includes("espelho") ? espelho : undefined,
          textoAnterior: recursosDe(m).includes("reescrever_m5") ? textoAnterior : null,
        };
      }),
  );

  // Módulo de outro idioma (ex.: trocou para inglês dentro de um módulo de espanhol): volta para a Trilha.
  // Fases do calendário do Portal que ainda não abriram (ou fora do plano), com a data.
  const travadas = (fases ?? [])
    .map((f) => ({ titulo: f.titulo as string, trava: acesso?.fases.get(f.id) }))
    .filter((f): f is { titulo: string; trava: NonNullable<typeof f.trava> } => !!f.trava);
  const travaModulo = acesso?.modulos.get(id);
  // Módulo aberto em parte (o resto espera a devolutiva de um Desafio).
  const travaParcial = (materiais ?? []).some((m) => recursosDe(m).includes("abre_na_entrega"))
    ? (materiais ?? []).map((m) => acesso?.materiais.get(m.id)).find((t) => t?.tipo === "devolutiva")
    : undefined;
  if (!materiaisComUrl.length && !travadas.length && !travaModulo && (materiais ?? []).some((m) => liberado(lib, m.id))) redirect(rota(v, "/trilha"));

  const semFase = materiaisComUrl.filter((m) => !m.fase_id);
  const totalConcluidos = materiaisComUrl.filter((m) => m.concluido).length;

  return (
    <TrilhaProgressProvider titulo={materia.titulo} total={materiaisComUrl.length} concluidosIniciais={totalConcluidos}>
      <div className="space-y-8">
        {(() => {
          const capa = urlCapa(supabase, materia.capa_path);
          const proximo = materiaisComUrl.find((m) => !m.concluido);
          const p = materiaisComUrl.length ? Math.round((totalConcluidos / materiaisComUrl.length) * 100) : 0;
          return (
            <header className="modulo-hero relative -mx-4 sm:mx-0 sm:rounded-[24px] overflow-hidden min-h-[220px] flex items-stretch gap-6 bg-[#060d18]">
              {capa ? (
                <>
                  {/* Fundo: a própria capa, desfocada, para qualquer formato de imagem caber bem. */}
                  {/* eslint-disable-next-line @next/next/no-img-element */}
                  <img src={capa} alt="" aria-hidden="true" className="absolute inset-0 w-full h-full object-cover scale-125 blur-2xl opacity-50" />
                  <div className="absolute inset-0 bg-gradient-to-r from-[#060d18]/95 via-[#060d18]/80 to-[#060d18]/40" />
                </>
              ) : (
                <>
                  <div className="capa-padrao absolute inset-0" />
                  <div className="absolute inset-0 bg-gradient-to-r from-[#060d18]/95 via-[#060d18]/70 to-transparent" />
                </>
              )}
              <div className="relative flex-1 min-w-0 self-end p-6 sm:p-8 flex flex-col gap-3 text-white max-w-xl">
                <span className="text-[11px] font-semibold uppercase tracking-[0.2em] text-[#e9cf8a]">Módulo</span>
                <h1 className="m-0 font-serif font-semibold text-[34px] sm:text-[40px] leading-[1.05] text-white">{materia.titulo}</h1>
                {materia.descricao && <p className="m-0 text-[15px] text-white/80">{materia.descricao}</p>}
                <div className="flex items-center gap-3 max-w-xs">
                  <div className="flex-1 h-1.5 rounded-full bg-white/20 overflow-hidden">
                    <div className="h-full rounded-full bg-[linear-gradient(90deg,#e9cf8a,#c9a24d)]" style={{ width: `${p}%` }} />
                  </div>
                  <span className="text-xs text-white/80">{p}%</span>
                </div>
                {proximo && (
                  <a
                    href={`#material-${proximo.id}`}
                    className="botao-ouro self-start inline-flex items-center gap-2 h-11 px-5 rounded-xl text-sm font-semibold"
                  >
                    <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">
                      <path d="M8 5v14l11-7z" />
                    </svg>
                    {totalConcluidos ? "Continuar" : "Começar"}: {proximo.titulo}
                  </a>
                )}
              </div>
              {capa && (
                // A capa inteira, sem cortes, do lado direito.
                // eslint-disable-next-line @next/next/no-img-element
                <img
                  src={capa}
                  alt=""
                  className="relative hidden md:block self-center ml-auto mr-6 my-6 max-h-[300px] max-w-[42%] w-auto h-auto object-contain rounded-2xl shadow-[0_20px_50px_rgba(0,0,0,0.45)] ring-1 ring-white/10"
                />
              )}
            </header>
          );
        })()}

        {travaModulo?.tipo === "devolutiva" && (
          <div className="rounded-[20px] border border-dashed border-[var(--gold)] bg-[var(--surface)] p-6 flex flex-col gap-2 max-w-2xl">
            <span className="text-[11px] font-semibold uppercase tracking-[0.18em] text-[var(--gold-text)]">Quase lá</span>
            <p className="m-0 text-[16px] font-semibold">Este módulo abre com a devolutiva do {travaModulo.de}.</p>
            <p className="m-0 text-sm text-[var(--text-secondary)]">A nossa equipe responde em até 3 dias úteis.</p>
          </div>
        )}
        {!travaModulo && travaParcial?.tipo === "devolutiva" && (
          <div className="rounded-[20px] border border-dashed border-[var(--gold)] bg-[var(--surface)] p-5 flex flex-col gap-1 max-w-2xl">
            <span className="text-[11px] font-semibold uppercase tracking-[0.18em] text-[var(--gold-text)]">Começo liberado</span>
            <p className="m-0 text-[15px]">
              A abertura e a primeira aula já estão abertas. O restante abre com a devolutiva do {travaParcial.de}, em até 3 dias úteis.
            </p>
          </div>
        )}
        {travaModulo?.tipo === "sequencia" && (
          <div className="rounded-[20px] border border-dashed border-[var(--gold)] bg-[var(--surface)] p-6 flex flex-col gap-2 max-w-2xl">
            <span className="text-[11px] font-semibold uppercase tracking-[0.18em] text-[var(--gold-text)]">Ainda fechado</span>
            <p className="m-0 text-[16px] font-semibold">Este módulo abre quando você concluir {travaModulo.depois}.</p>
            <p className="m-0 text-sm text-[var(--text-secondary)]">
              Para concluir, entregue a missão que fecha o módulo (o Checkpoint). Assim você chega aqui com a base pronta.
            </p>
          </div>
        )}

        {!travaModulo && (materiaisComUrl.length > 0 || !travadas.length) && <PlayerModulo
          readOnly={v.previa}
          alunoId={v.alunoId}
          grupos={[
            ...(fases ?? []).map((f) => ({ titulo: f.titulo as string | null, itens: materiaisComUrl.filter((m) => m.fase_id === f.id) })),
            { titulo: (fases?.length ?? 0) > 0 ? "Outros" : null, itens: semFase },
          ].filter((g) => g.itens.length)}
        />}

        {travadas.length > 0 && (
          <section className="flex flex-col gap-3">
            <h2 className="m-0 font-serif text-[22px] font-semibold">{materiaisComUrl.length ? "Próximas semanas" : "Este capítulo ainda não abriu"}</h2>
            <ul className="m-0 p-0 list-none grid gap-2 sm:grid-cols-2">
              {travadas.map((f) => (
                <li key={f.titulo} className="flex items-center justify-between gap-3 rounded-2xl border border-[var(--border)] bg-[var(--surface)] px-4 py-3 opacity-80">
                  <span className="flex items-center gap-2.5 min-w-0">
                    <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" aria-hidden="true" className="shrink-0 text-[var(--text-secondary)]">
                      <rect x="4" y="11" width="16" height="10" rx="2" />
                      <path d="M8 11V7a4 4 0 0 1 8 0v4" />
                    </svg>
                    <span className="text-[15px] font-medium truncate">{f.titulo}</span>
                  </span>
                  <span className="shrink-0 text-xs font-semibold text-[var(--gold-text)]">{textoTrava(f.trava)}</span>
                </li>
              ))}
            </ul>
          </section>
        )}
      </div>
    </TrilhaProgressProvider>
  );
}
