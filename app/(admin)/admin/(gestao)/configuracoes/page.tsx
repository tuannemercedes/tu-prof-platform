import { createClient } from "@/lib/supabase/server";
import Link from "next/link";
import { salvarCompetencias, updateConfiguracoes } from "./actions";
import { lerCompetencias, lerNiveis, lerRegua } from "@/lib/evolucao";
import SubmitButton from "@/components/submit-button";
import BotaoTesteEmail from "@/components/botao-teste-email";
import { ROTULO_TIPO } from "@/lib/avisos";
import { getProfile } from "@/lib/dal";
import { quandoCompleto } from "@/lib/datas";
import AbasConfig from "@/components/abas-config";
import Avatar from "@/components/avatar";
import AddAlunoForm from "@/components/add-aluno-form";
import ResetPasswordButton from "@/components/reset-password-button";
import { salvarCargas, salvarEscola, salvarProfessor } from "./actions";

export default async function ConfiguracoesPage({ searchParams }: { searchParams: Promise<{ aba?: string }> }) {
  const { aba = "escola" } = await searchParams;
  const supabase = await createClient();
  const [{ data: config }, profile, { data: historico }, { data: turmasRegua }, { data: formacoes }] = await Promise.all([
    supabase.from("configuracoes").select("chave, valor"),
    getProfile(),
    supabase
      .from("avisos_fila")
      .select("id, tipo, status, erro, criado_em, enviado_em, profiles(nome, email)")
      .order("criado_em", { ascending: false })
      .limit(15),
    supabase.from("turmas").select("id, nome, regua").not("regua", "is", null).order("ordem"),
    supabase.from("turmas").select("id, nome, carga_horaria").eq("sequencial", true).order("ordem"),
  ]);
  // Programas com régua própria (O Portal): competências e níveis fixos do programa.
  const reguasProprias = (turmasRegua ?? [])
    .map((t) => ({ nome: t.nome as string, r: lerRegua(t.regua as Parameters<typeof lerRegua>[0]) }))
    .filter((t) => t.r);
  let emailStatus: { chave?: boolean; remetente?: string; ultima_execucao?: string } = {};
  try {
    emailStatus = JSON.parse(config?.find((c) => c.chave === "email_status")?.valor ?? "{}");
  } catch {}

  const appTreinoUrl = config?.find((c) => c.chave === "app_treino_url")?.valor ?? "";
  const appTreinoLabel =
    config?.find((c) => c.chave === "app_treino_label")?.valor ?? "UZUS - Seu simulador";
  const contatoUrl = config?.find((c) => c.chave === "contato_url")?.valor ?? "";
  const contatoLabel =
    config?.find((c) => c.chave === "contato_label")?.valor ?? "Fale comigo";
  const recadoMentora = config?.find((c) => c.chave === "recado_mentora")?.valor ?? "";
  const cfg = (k: string) => config?.find((c) => c.chave === k)?.valor ?? "";
  const [{ data: professores }, { data: turmas }, { data: alunos }] =
    aba === "equipe"
      ? await Promise.all([
          supabase.from("profiles").select("id, nome, email, foto_url, permissoes").eq("role", "professor").order("nome"),
          supabase.from("turmas").select("id, nome, idioma, professor_id, empresa_id").order("ordem"),
          supabase.from("profiles").select("professor_id").eq("role", "aluno"),
        ])
      : [{ data: null }, { data: null }, { data: null }];
  const competencias = lerCompetencias(config?.find((c) => c.chave === "competencias")?.valor);
  const niveis = lerNiveis(config?.find((c) => c.chave === "niveis_rotulos")?.valor);

  return (
    <div className="space-y-6 max-w-2xl">
      <div className="space-y-1.5">
        <h1 className="m-0 font-serif font-semibold text-[40px] leading-[1.05]">Configurações</h1>
      </div>
      <AbasConfig atual={aba} />

      {aba === "escola" && (
        <form action={salvarEscola} className="bg-[var(--surface)] border border-[var(--border)] rounded-[18px] p-5 flex flex-col gap-4">
          <div className="space-y-1">
            <h2 className="m-0 font-serif font-semibold text-2xl">Dados da Tu Prof</h2>
            <p className="m-0 text-[13px] text-[var(--text-secondary)]">Usados em contratos, recibos, relatórios para empresas e certificados.</p>
          </div>
          <div className="grid gap-3 sm:grid-cols-2">
            {[
              ["escola_nome", "Nome da empresa (razão social)", "Tu Prof"],
              ["escola_cnpj", "CNPJ", "00.000.000/0001-00"],
              ["escola_email", "E-mail de contato", "contato@tuprof.com.br"],
              ["escola_whatsapp", "WhatsApp", "+55 ..."],
              ["escola_site", "Site", "https://tuprof.com.br"],
              ["escola_instagram", "Instagram", "@somostuprof"],
              ["escola_endereco", "Endereço", ""],
              ["escola_assinatura", "Assinatura dos certificados", "Tuanne Mercedes · Fundadora"],
            ].map(([k, l, ph]) => (
              <label key={k} className={`flex flex-col gap-1.5 text-[13px] font-semibold ${k === "escola_endereco" || k === "escola_assinatura" ? "sm:col-span-2" : ""}`}>
                {l}
                <input name={k} defaultValue={cfg(k)} placeholder={ph} className="h-11 rounded-xl border border-[var(--border-strong)] bg-[var(--surface)] px-3 text-[15px] font-normal" />
              </label>
            ))}
          </div>
          <div>
            <SubmitButton className="h-11 px-5 rounded-xl bg-[var(--accent)] text-[var(--accent-contrast)] text-sm font-semibold" savedText="✓ Salvo">
              Salvar
            </SubmitButton>
          </div>
        </form>
      )}

      {aba === "escola" && (
        <form action={salvarCargas} className="bg-[var(--surface)] border border-[var(--border)] rounded-[18px] p-5 flex flex-col gap-4">
          <div className="space-y-1">
            <h2 className="m-0 font-serif font-semibold text-2xl">Carga horária dos certificados</h2>
            <p className="m-0 text-[13px] text-[var(--text-secondary)]">
              Vai no certificado que a formação emite sozinha com a devolutiva do Desafio Final. Vale para os certificados emitidos depois de salvar.
            </p>
          </div>
          <div className="grid gap-3 sm:grid-cols-2">
            {(formacoes ?? []).map((f) => (
              <label key={f.id} className="flex flex-col gap-1.5 text-[13px] font-semibold">
                {f.nome} (horas)
                <input
                  name={`carga_${f.id}`}
                  inputMode="numeric"
                  defaultValue={f.carga_horaria ?? ""}
                  placeholder="Ainda não definida"
                  className="h-11 rounded-xl border border-[var(--border-strong)] bg-[var(--surface)] px-3 text-[15px] font-normal"
                />
              </label>
            ))}
          </div>
          <div>
            <SubmitButton className="h-11 px-5 rounded-xl bg-[var(--accent)] text-[var(--accent-contrast)] text-sm font-semibold" savedText="✓ Salvo">
              Salvar
            </SubmitButton>
          </div>
        </form>
      )}

      {aba === "equipe" && (
        <>
          <section className="flex flex-col gap-3">
            <h2 className="m-0 font-serif font-semibold text-2xl">Professores e monitores ({professores?.length ?? 0})</h2>
            {(professores ?? []).length === 0 && (
              <p className="m-0 text-sm text-[var(--text-secondary)]">Ninguém na equipe ainda. Convide abaixo.</p>
            )}
            {(professores ?? []).map((pr) => {
              const perm = (pr.permissoes ?? {}) as { idiomas?: string[]; missoes?: boolean };
              const qtd = (alunos ?? []).filter((a) => a.professor_id === pr.id).length;
              return (
                <form key={pr.id} action={salvarProfessor} className="bg-[var(--surface)] border border-[var(--border)] rounded-[18px] p-5 flex flex-col gap-4">
                  <input type="hidden" name="id" value={pr.id} />
                  <div className="flex items-center gap-3">
                    <Avatar nome={pr.nome || pr.email} foto={pr.foto_url} tamanho={44} />
                    <div className="flex-1 min-w-0">
                      <p className="m-0 text-[15px] font-semibold">{pr.nome || pr.email}</p>
                      <p className="m-0 text-xs text-[var(--text-secondary)]">
                        {pr.email} · {qtd} {qtd === 1 ? "aluno" : "alunos"} sob responsabilidade
                      </p>
                    </div>
                    <ResetPasswordButton alunoId={pr.id} />
                  </div>
                  <fieldset className="flex flex-wrap gap-4 text-sm">
                    <legend className="text-[13px] font-semibold mb-1.5">Idiomas que ensina</legend>
                    {[
                      ["espanhol", "Espanhol"],
                      ["ingles", "Inglês"],
                    ].map(([v, r]) => (
                      <label key={v} className="flex items-center gap-2">
                        <input type="checkbox" name="idiomas" value={v} defaultChecked={(perm.idiomas ?? []).includes(v)} /> {r}
                      </label>
                    ))}
                  </fieldset>
                  <fieldset className="flex flex-col gap-1.5 text-sm">
                    <legend className="text-[13px] font-semibold mb-1.5">Programas que conduz</legend>
                    {(turmas ?? [])
                      .filter((t) => !t.empresa_id || t.professor_id === pr.id)
                      .map((t) => (
                        <label key={t.id} className="flex items-center gap-2">
                          <input type="checkbox" name="turmas" value={t.id} defaultChecked={t.professor_id === pr.id} />
                          {t.nome}
                          {t.professor_id && t.professor_id !== pr.id && <span className="text-xs text-[var(--text-secondary)]">(hoje com outra pessoa)</span>}
                        </label>
                      ))}
                  </fieldset>
                  <label className="flex items-center gap-2 text-sm">
                    <input type="checkbox" name="missoes" defaultChecked={perm.missoes !== false} />
                    Corrige as missões dos alunos
                  </label>
                  <p className="m-0 text-xs text-[var(--text-secondary)]">
                    O professor vê os próprios alunos e os dos programas que conduz, e as notas de aula do idioma que ensina. Dados confidenciais e o
                    financeiro ficam só com você.
                  </p>
                  <div>
                    <SubmitButton className="h-10 px-4 rounded-xl bg-[var(--accent)] text-[var(--accent-contrast)] text-sm font-semibold" savedText="✓ Salvo">
                      Salvar acessos
                    </SubmitButton>
                  </div>
                </form>
              );
            })}
          </section>
          <section className="flex flex-col gap-3">
            <h2 className="m-0 font-serif font-semibold text-2xl">Convidar para a equipe</h2>
            <AddAlunoForm turmas={[]} professores={[]} soProfessor />
          </section>
        </>
      )}

      {aba === "avisos" && (
        <>
      <section id="avisos" className="bg-[var(--surface)] border border-[var(--border)] rounded-[18px] p-5 space-y-4 scroll-mt-6">
        <div className="space-y-1">
          <h2 className="m-0 font-serif font-semibold text-2xl">Avisos por e-mail</h2>
          <p className="m-0 text-[13px] text-[var(--text-secondary)]">
            Lembretes de aula, tarefas novas, prazos, comentários e o resumo da semana saem sozinhos para os alunos.
            Cada aluno escolhe o que quer receber em &quot;Meu perfil&quot;.
          </p>
        </div>
        <div
          className={`rounded-xl p-3.5 text-sm ${emailStatus.chave ? "bg-[var(--success-bg)] text-[var(--success-text)]" : "bg-[var(--warning-bg)] text-[var(--warning-text)]"}`}
        >
          {emailStatus.chave ? (
            <>
              <strong>Ligado.</strong> Remetente: {emailStatus.remetente}.
            </>
          ) : (
            <>
              <strong>Ainda não está enviando.</strong> Falta cadastrar a chave do Resend. Enquanto isso, os avisos ficam guardados na fila.
            </>
          )}
          {emailStatus.ultima_execucao && (
            <span className="block text-[12px] opacity-80 mt-1">Última verificação: {quandoCompleto(emailStatus.ultima_execucao)}</span>
          )}
        </div>
        <BotaoTesteEmail email={profile?.email ?? ""} />
        {historico && historico.length > 0 && (
          <details className="rounded-xl border border-[var(--border)]">
            <summary className="cursor-pointer px-3.5 h-11 flex items-center text-sm font-semibold">Últimos avisos</summary>
            <ul className="m-0 p-0 list-none divide-y divide-[var(--border-soft)] border-t border-[var(--border)]">
              {historico.map((h) => {
                const quem = h.profiles as unknown as { nome: string | null; email: string } | null;
                const cor =
                  h.status === "enviado"
                    ? "text-[var(--success-text)]"
                    : h.status === "erro"
                      ? "text-[var(--danger-text)]"
                      : "text-[var(--text-secondary)]";
                return (
                  <li key={h.id} className="px-3.5 py-2.5 flex flex-wrap items-baseline gap-x-3 gap-y-0.5 text-[13px]">
                    <span className="font-semibold">{ROTULO_TIPO[h.tipo] ?? h.tipo}</span>
                    <span className="text-[var(--text-secondary)]">{quem?.nome || quem?.email}</span>
                    <span className={`ml-auto font-semibold ${cor}`}>
                      {h.status === "enviado" ? "enviado" : h.status === "pendente" ? "na fila" : h.status}
                    </span>
                    {h.erro && h.status !== "enviado" && <span className="basis-full text-[12px] text-[var(--text-secondary)]">{h.erro}</span>}
                  </li>
                );
              })}
            </ul>
          </details>
        )}
      </section>

        </>
      )}

      {aba === "ferramentas" && (
        <>
      <section className="bg-[var(--surface)] border border-[var(--border)] rounded-[18px] p-5 space-y-3">
        <h2 className="m-0 font-serif font-semibold text-2xl">Ferramentas</h2>
        <div className="grid gap-2.5 [grid-template-columns:repeat(auto-fit,minmax(200px,1fr))]">
          {[
            { href: "/admin/materias", t: "Módulos e aulas", d: "Conteúdo das trilhas" },
            { href: "/admin/clube", t: "Club Tu Prof", d: "Temas, link e presença" },
            { href: "/admin/glossario", t: "Glossário", d: "Termos e categorias" },
            { href: "/admin/fia", t: "Coleções da FIA", d: "Organização da biblioteca" },
          ].map((f) => (
            <Link key={f.href} href={f.href} className="rounded-xl border border-[var(--border)] bg-[var(--surface-2)] p-3.5 flex flex-col gap-0.5">
              <span className="text-[15px] font-semibold">{f.t}</span>
              <span className="text-[13px] text-[var(--text-secondary)]">{f.d}</span>
            </Link>
          ))}
        </div>
      </section>

      <form action={updateConfiguracoes} className="space-y-3 bg-[var(--surface)] border border-[var(--border)] rounded-[18px] p-5">
        <div>
          <label className="text-xs text-[var(--text-secondary)] block mb-1">
            Recado para os alunos (aparece no Início) — opcional
          </label>
          <textarea
            name="recado_mentora"
            defaultValue={recadoMentora}
            rows={3}
            placeholder="Ex: Bem-vindo(a)! Esse é o seu espaço para evoluir no inglês com confiança."
            className="bg-[var(--surface)] w-full rounded-md border border-[var(--border-strong)] px-3 py-2 text-sm resize-y"
          />
        </div>
        <hr className="border-[var(--border-soft)]" />
        <div>
          <label className="text-xs text-[var(--text-secondary)] block mb-1">Link do UZUS</label>
          <input
            type="url"
            name="app_treino_url"
            defaultValue={appTreinoUrl}
            placeholder="https://..."
            className="bg-[var(--surface)] w-full rounded-md border border-[var(--border-strong)] px-3 py-2 text-sm"
          />
        </div>
        <div>
          <label className="text-xs text-[var(--text-secondary)] block mb-1">Texto do botão</label>
          <input
            type="text"
            name="app_treino_label"
            defaultValue={appTreinoLabel}
            className="bg-[var(--surface)] w-full rounded-md border border-[var(--border-strong)] px-3 py-2 text-sm"
          />
        </div>
        <hr className="border-[var(--border-soft)]" />
        <div>
          <label className="text-xs text-[var(--text-secondary)] block mb-1">
            Link de contato (WhatsApp, e-mail...) — opcional
          </label>
          <input
            type="url"
            name="contato_url"
            defaultValue={contatoUrl}
            placeholder="https://wa.me/55..."
            className="bg-[var(--surface)] w-full rounded-md border border-[var(--border-strong)] px-3 py-2 text-sm"
          />
        </div>
        <div>
          <label className="text-xs text-[var(--text-secondary)] block mb-1">Texto do link de contato</label>
          <input
            type="text"
            name="contato_label"
            defaultValue={contatoLabel}
            className="bg-[var(--surface)] w-full rounded-md border border-[var(--border-strong)] px-3 py-2 text-sm"
          />
        </div>
        <SubmitButton className="rounded-md bg-[var(--accent)] text-[var(--accent-contrast)] text-sm font-medium px-4 py-2 btn-glow whitespace-nowrap">
          Salvar
        </SubmitButton>
      </form>
      <form action={salvarCompetencias} className="bg-[var(--surface)] border border-[var(--border)] rounded-[18px] p-5 space-y-3">
        <h2 className="m-0 font-serif font-semibold text-2xl">Checkpoint: régua padrão</h2>
        <p className="text-[13px] text-[var(--text-secondary)]">
          Vale para a mentoria individual, o Corporate e qualquer programa sem régua própria.
        </p>
        <p className="text-[13px] text-[var(--text-secondary)]">
          Competências: uma por linha. São as categorias avaliadas em cada checkpoint, no relatório do aluno e no do RH.
          Se você renomear uma competência, os checkpoints antigos com o nome anterior deixam de aparecer na comparação.
        </p>
        <textarea
          name="competencias"
          rows={5}
          defaultValue={competencias.join("\n")}
          aria-label="Competências"
          className="bg-[var(--surface)] w-full rounded-[10px] border border-[var(--border-strong)] px-3 py-2 text-sm"
        />
        <fieldset className="flex flex-col gap-2">
          <legend className="text-[13px] font-semibold mb-1">Nomes dos três níveis (do mais baixo ao mais alto)</legend>
          <div className="grid gap-2 sm:grid-cols-3">
            {niveis.map((n) => (
              <label key={n.valor} className="flex flex-col gap-1 text-xs text-[var(--text-secondary)]">
                <span className="flex items-center gap-1.5">
                  <span className="w-2.5 h-2.5 rounded-full" style={{ background: n.barra }} aria-hidden="true" />
                  Nível {n.valor}
                </span>
                <input
                  name={`nivel_${n.valor}`}
                  defaultValue={n.rotulo}
                  required
                  maxLength={30}
                  className="h-10 bg-[var(--surface)] rounded-[10px] border border-[var(--border-strong)] px-3 text-sm text-[var(--text-primary)]"
                />
              </label>
            ))}
          </div>
        </fieldset>
        <SubmitButton className="h-10 px-4 rounded-xl bg-[var(--accent)] text-[var(--accent-contrast)] text-sm font-semibold">
          Salvar
        </SubmitButton>
      </form>

      {reguasProprias.map(({ nome, r }) => (
        <section key={nome} className="bg-[var(--surface)] border border-[var(--border)] rounded-[18px] p-5 space-y-3">
          <h2 className="m-0 font-serif font-semibold text-2xl">Checkpoint: régua de {nome}</h2>
          <p className="m-0 text-[13px] text-[var(--text-secondary)]">
            Régua própria do programa, a mesma do material dos alunos. Os checkpoints de quem está em {nome} usam esta régua; para mudar,
            peça ajuste no sistema (não muda por aqui, para não desencontrar do material).
          </p>
          <p className="m-0 text-sm">
            <strong>Dimensões:</strong> {r!.competencias.join(" · ")}
          </p>
          <div className="grid gap-2 sm:grid-cols-4">
            {r!.niveis.map((n) => (
              <span key={n.valor} className="flex items-center gap-2 text-sm rounded-[10px] border border-[var(--border)] px-3 py-2">
                <span className="w-2.5 h-2.5 rounded-full shrink-0" style={{ background: n.barra }} aria-hidden="true" />
                {n.valor} · {n.rotulo}
              </span>
            ))}
          </div>
        </section>
      ))}

        </>
      )}
    </div>
  );
}
