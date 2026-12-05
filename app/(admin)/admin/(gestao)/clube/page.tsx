import { createClient } from "@/lib/supabase/server";
import SubmitButton from "@/components/submit-button";
import ClubeCalendarManager from "@/components/clube-calendar-manager";
import LiberacaoFields from "@/components/liberacao-fields";
import { encontroAindaVem, getResumoRsvpTema, quandoEncontro, rotuloPrazo } from "@/lib/clube";
import { updateClubeConfig, updateClubeAcesso } from "./actions";

export default async function ClubePage() {
  const supabase = await createClient();

  const [{ data: config }, { data: temas }, { data: turmas }, { data: alunos }, { data: turmasLiberadas }, { data: alunosLiberados }] =
    await Promise.all([
      supabase.from("clube_config").select("link_acesso, dia_horario, visivel_todos").eq("id", 1).single(),
      supabase.from("clube_temas").select("id, data, hora, tema, descricao, idioma, ficha_url, roteiro").order("data"),
      supabase.from("turmas").select("id, nome").order("nome"),
      supabase.from("profiles").select("id, nome, email").eq("role", "aluno").order("nome"),
      supabase.from("clube_turmas").select("turma_id"),
      supabase.from("clube_alunos").select("aluno_id"),
    ]);

  const turmaIdsLiberadas = new Set((turmasLiberadas ?? []).map((t) => t.turma_id));
  const alunoIdsLiberados = new Set((alunosLiberados ?? []).map((a) => a.aluno_id));

  // Quantos confirmaram em cada encontro (para a lista ao lado do calendário).
  const { data: sim } = await supabase.from("clube_rsvps").select("tema_id").eq("confirmado", true);
  const presencas: Record<string, number> = {};
  const { data: mats } = await supabase.from("clube_materiais").select("id, tema_id, titulo, url, arquivo_path, para_alunos").order("created_at");
  const materiais = (mats ?? []).map((m) => ({
    id: m.id,
    tema_id: m.tema_id,
    titulo: m.titulo,
    para_alunos: m.para_alunos,
    url: m.arquivo_path ? supabase.storage.from("clube").getPublicUrl(m.arquivo_path).data.publicUrl : (m.url as string),
  }));
  (sim ?? []).forEach((r) => (presencas[r.tema_id] = (presencas[r.tema_id] ?? 0) + 1));

  // O próximo encontro (o de espanhol primeiro; o de inglês, quando houver).
  const proximoTema = (temas ?? []).filter((t) => encontroAindaVem(t)).sort((a, b) => (a.data < b.data ? -1 : 1))[0] ?? null;
  const resumoRsvp = proximoTema ? await getResumoRsvpTema(supabase, proximoTema.id) : null;

  return (
    <div className="space-y-8 max-w-5xl">
      <div>
        <h1 className="text-lg font-semibold">Club Tu Prof</h1>
        <p className="text-sm text-[var(--text-secondary)]">
          Link da sala, dia e horário, e os temas de cada encontro (espanhol e inglês). A confirmação de
          presença fecha 24 horas antes de cada encontro.
        </p>
      </div>

      <section className="space-y-3">
        <h2 className="text-sm font-semibold text-[var(--text-secondary)] uppercase tracking-wide">
          Acesso
        </h2>
        <form action={updateClubeConfig} className="space-y-3">
          <div>
            <label className="text-xs text-[var(--text-secondary)] block mb-1">
              Link de acesso (Zoom, Meet, etc.)
            </label>
            <input
              type="url"
              name="link_acesso"
              defaultValue={config?.link_acesso ?? ""}
              placeholder="https://..."
              className="bg-[var(--surface)] w-full rounded-md border border-[var(--border-strong)] px-3 py-2 text-sm"
            />
          </div>
          <div>
            <label className="text-xs text-[var(--text-secondary)] block mb-1">Dia e horário fixo</label>
            <input
              type="text"
              name="dia_horario"
              defaultValue={config?.dia_horario ?? ""}
              placeholder="Ex: Quintas-feiras, 19h"
              className="bg-[var(--surface)] w-full rounded-md border border-[var(--border-strong)] px-3 py-2 text-sm"
            />
          </div>
          <SubmitButton className="rounded-md bg-[var(--accent)] text-[var(--accent-contrast)] text-sm font-medium px-4 py-2 btn-glow">
            Salvar
          </SubmitButton>
        </form>
      </section>

      {proximoTema && resumoRsvp && (
        <section className="space-y-3">
          <h2 className="text-sm font-semibold text-[var(--text-secondary)] uppercase tracking-wide">
            Confirmações do próximo encontro
          </h2>
          <div className="rounded-lg border border-[var(--border)] bg-[var(--surface)] p-4 space-y-4 card-elevated">
            <p className="text-sm">
              <span className="font-medium">{proximoTema.tema}</span>{" "}
              <span className="text-[var(--text-secondary)]">
                ({quandoEncontro(proximoTema)} · confirmação até {rotuloPrazo(proximoTema)})
              </span>
            </p>

            <div className="grid gap-4 sm:grid-cols-3">
              <div>
                <p className="text-xs font-semibold text-[var(--success-text)] uppercase tracking-wide mb-1.5">
                  Vão ({resumoRsvp.confirmados.length})
                </p>
                {resumoRsvp.confirmados.length > 0 ? (
                  <ul className="space-y-0.5">
                    {resumoRsvp.confirmados.map((a) => (
                      <li key={a.id} className="text-sm">{a.nome}</li>
                    ))}
                  </ul>
                ) : (
                  <p className="text-xs text-[var(--text-faint)]">Ninguém ainda.</p>
                )}
              </div>

              <div>
                <p className="text-xs font-semibold text-[var(--danger-text)] uppercase tracking-wide mb-1.5">
                  Não vão ({resumoRsvp.recusados.length})
                </p>
                {resumoRsvp.recusados.length > 0 ? (
                  <ul className="space-y-0.5">
                    {resumoRsvp.recusados.map((a) => (
                      <li key={a.id} className="text-sm">{a.nome}</li>
                    ))}
                  </ul>
                ) : (
                  <p className="text-xs text-[var(--text-faint)]">Ninguém ainda.</p>
                )}
              </div>

              <div>
                <p className="text-xs font-semibold text-[var(--text-faint)] uppercase tracking-wide mb-1.5">
                  Ainda não responderam ({resumoRsvp.pendentes.length})
                </p>
                {resumoRsvp.pendentes.length > 0 ? (
                  <ul className="space-y-0.5">
                    {resumoRsvp.pendentes.map((a) => (
                      <li key={a.id} className="text-sm text-[var(--text-secondary)]">{a.nome}</li>
                    ))}
                  </ul>
                ) : (
                  <p className="text-xs text-[var(--text-faint)]">Todo mundo respondeu.</p>
                )}
              </div>
            </div>
          </div>
        </section>
      )}

      <section className="space-y-3">
        <h2 className="text-sm font-semibold text-[var(--text-secondary)] uppercase tracking-wide">
          Temas por data
        </h2>
        <p className="text-xs text-[var(--text-secondary)]">
          Clique num encontro da lista (ou num dia do calendário) para ver o roteiro e os materiais, baixar, adicionar novos ou editar.
        </p>
        <ClubeCalendarManager temas={temas ?? []} presencas={presencas} materiais={materiais} />
      </section>

      <section className="space-y-3">
        <h2 className="text-sm font-semibold text-[var(--text-secondary)] uppercase tracking-wide">
          Liberar botão para quem
        </h2>
        <form action={updateClubeAcesso} className="space-y-3">
          <LiberacaoFields
            turmas={turmas ?? []}
            alunos={alunos ?? []}
            turmaIdsLiberadas={turmaIdsLiberadas}
            alunoIdsLiberados={alunoIdsLiberados}
            todosInicial={config?.visivel_todos ?? false}
          />

          <SubmitButton className="rounded-md bg-[var(--accent)] text-[var(--accent-contrast)] text-sm font-medium px-4 py-2 btn-glow">
            Salvar liberação
          </SubmitButton>
        </form>
      </section>
    </div>
  );
}
