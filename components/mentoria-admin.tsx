import { createClient } from "@/lib/supabase/server";
import SubmitButton from "@/components/submit-button";
import { quandoCompleto } from "@/lib/datas";
import { TIPOS_CICLO, ciclosDoAluno, dataBR, fimPadrao } from "@/lib/mentoria";
import type { Idioma } from "@/lib/idioma";
import { marcarEnvioVisto, salvarCiclo, salvarResumoCiclo } from "@/app/mentoria-actions";

const card = "bg-[var(--surface)] border border-[var(--border)] rounded-[18px] p-[22px] flex flex-col gap-3.5";
const h2 = "m-0 font-serif font-semibold text-[26px]";
const campo = "h-[42px] rounded-[10px] border border-[var(--border-strong)] bg-[var(--surface)] px-3 text-[15px] font-normal";
const rotulo = "flex flex-col gap-1.5 text-[13px] font-semibold";
const botao = "h-[42px] px-4 rounded-xl bg-[var(--accent)] text-[var(--accent-contrast)] font-semibold text-sm";
const botaoLinha = "h-[38px] px-3.5 rounded-xl border border-[var(--border-strong)] text-sm font-medium hover:bg-[var(--surface-2)]";

// Ficha do aluno › Plano: o ciclo da mentoria (3 meses), aberto e fechado pela equipe.
export async function CicloMentoriaAdmin({ alunoId, idioma, primeiroNome }: { alunoId: string; idioma: Idioma; primeiroNome: string }) {
  const supabase = await createClient();
  const ciclos = await ciclosDoAluno(supabase, alunoId, idioma);
  const hoje = new Intl.DateTimeFormat("en-CA", { timeZone: "America/Bahia" }).format(new Date());
  const atual = ciclos[0] ?? null;

  const formCiclo = (c: (typeof ciclos)[number] | null) => (
    <form action={salvarCiclo} className="grid gap-3 sm:grid-cols-2">
      <input type="hidden" name="aluno_id" value={alunoId} />
      <input type="hidden" name="idioma" value={idioma} />
      {c && <input type="hidden" name="id" value={c.id} />}
      <label className={rotulo}>
        Tipo
        <select name="tipo" defaultValue={c?.tipo ?? "regular"} className={campo}>
          {Object.entries(TIPOS_CICLO).map(([k, l]) => (
            <option key={k} value={k}>
              {l}
            </option>
          ))}
        </select>
      </label>
      <label className={rotulo}>
        Foco do ciclo (é o título que {primeiroNome} vê)
        <input name="foco" defaultValue={c?.foco ?? ""} placeholder="Ex.: conduzir as reuniões com o time de Bogotá" className={campo} />
      </label>
      <label className={rotulo}>
        Início
        <input name="inicio" type="date" required defaultValue={c?.inicio ?? hoje} className={campo} />
      </label>
      <label className={rotulo}>
        Fim (vazio = 3 meses)
        <input name="fim" type="date" defaultValue={c?.fim ?? ""} placeholder={fimPadrao(hoje)} className={campo} />
      </label>
      <label className={rotulo}>
        Preparação: qual é o momento
        <input name="evento_nome" defaultValue={c?.evento_nome ?? ""} placeholder="Ex.: entrevista na Mercado Livre" className={campo} />
      </label>
      <label className={rotulo}>
        Preparação: data do momento
        <input name="evento_data" type="date" defaultValue={c?.evento_data ?? ""} className={campo} />
      </label>
      <label className={rotulo}>
        Treino pontual: número de encontros
        <input name="encontros" type="number" min={1} max={60} defaultValue={c?.encontros ?? ""} className={campo} />
      </label>
      <div className="flex items-end">
        <SubmitButton className={c ? botaoLinha : botao} pendingText="Salvando..." savedText="✓ Salvo">
          {c ? "Salvar o ciclo" : "Abrir o ciclo"}
        </SubmitButton>
      </div>
    </form>
  );

  return (
    <section className={card}>
      <div className="flex flex-col gap-1 max-w-2xl">
        <h2 className={h2}>Ciclo da mentoria</h2>
        <p className="m-0 text-sm text-[var(--text-secondary)] leading-relaxed">
          Cada ciclo dura 3 meses. O foco vira o título da «Minha mentoria» de {primeiroNome}, e as etapas que você cadastrar abaixo entram no ciclo atual. No
          fim, escreva o fechamento (o que avançou e o que vem) e publique: {primeiroNome} vê no topo da mentoria.
        </p>
      </div>
      {atual ? (
        <>
          <p className="m-0 text-[15px]">
            <b>Ciclo atual:</b> {TIPOS_CICLO[atual.tipo]}, de {dataBR(atual.inicio)} a {dataBR(atual.fim)}
            {atual.fim < hoje && <span className="text-[var(--danger-text)]"> · terminou: escreva o fechamento e abra o próximo</span>}
          </p>
          <details>
            <summary className="cursor-pointer text-sm font-semibold text-[var(--gold-text)]">Editar o ciclo atual</summary>
            <div className="pt-3">{formCiclo(atual)}</div>
          </details>
          <form action={salvarResumoCiclo} className="flex flex-col gap-2">
            <input type="hidden" name="aluno_id" value={alunoId} />
            <input type="hidden" name="id" value={atual.id} />
            <label className={rotulo}>
              Fechamento do ciclo {atual.resumo_publicado_em ? "(publicado)" : "(ainda não publicado)"}
              <textarea
                name="resumo"
                rows={4}
                defaultValue={atual.resumo ?? ""}
                placeholder="O que avançou, o que ainda pede atenção e o foco do próximo ciclo."
                className="rounded-[10px] border border-[var(--border-strong)] bg-[var(--surface)] px-3 py-2.5 text-[15px] font-normal resize-y"
              />
            </label>
            <div className="flex flex-wrap gap-2">
              <button name="acao" value="salvar" className={botaoLinha}>
                Salvar rascunho
              </button>
              <button name="acao" value="publicar" className={botao}>
                {atual.resumo_publicado_em ? "Atualizar publicado" : "Publicar para " + primeiroNome}
              </button>
            </div>
          </form>
          <details>
            <summary className="cursor-pointer text-sm font-semibold text-[var(--gold-text)]">Abrir o próximo ciclo</summary>
            <div className="pt-3">{formCiclo(null)}</div>
          </details>
          {ciclos.length > 1 && (
            <p className="m-0 text-[13px] text-[var(--text-secondary)]">
              Ciclos anteriores:{" "}
              {ciclos
                .slice(1)
                .map((c) => `${dataBR(c.inicio)} a ${dataBR(c.fim)}`)
                .join(" · ")}
            </p>
          )}
        </>
      ) : (
        formCiclo(null)
      )}
    </section>
  );
}

// Ficha do aluno › Aulas: o que o aluno mandou para a próxima aula.
export async function EnviosDoAlunoAdmin({ alunoId, primeiroNome }: { alunoId: string; primeiroNome: string }) {
  const supabase = await createClient();
  const { data } = await supabase
    .from("envios_aluno")
    .select("id, texto, link, arquivo_path, arquivo_nome, criado_em, visto_em")
    .eq("aluno_id", alunoId)
    .order("criado_em", { ascending: false })
    .limit(10);
  const lista = data ?? [];
  if (!lista.length) return null;
  const urls = await Promise.all(
    lista.map(async (e) => (e.arquivo_path ? ((await supabase.storage.from("entregas").createSignedUrl(e.arquivo_path, 3600)).data?.signedUrl ?? null) : null)),
  );
  const novos = lista.filter((e) => !e.visto_em).length;
  return (
    <section className={`${card} ${novos ? "border-[var(--gold)]" : ""}`}>
      <h2 className={h2}>Para a próxima aula{novos ? ` · ${novos} ${novos === 1 ? "novo" : "novos"}` : ""}</h2>
      <p className="m-0 text-sm text-[var(--text-secondary)]">Materiais reais do trabalho que {primeiroNome} mandou para trabalhar na aula.</p>
      <ul className="m-0 p-0 list-none flex flex-col divide-y divide-[var(--border-soft)]">
        {lista.map((e, i) => (
          <li key={e.id} className="py-3 flex flex-col gap-1.5">
            <span className="text-xs text-[var(--text-secondary)]">
              {quandoCompleto(e.criado_em)} · {e.visto_em ? "visto" : "novo"}
            </span>
            {e.texto && <p className="m-0 whitespace-pre-line text-[15px]">{e.texto}</p>}
            <span className="flex flex-wrap gap-x-4 text-sm font-semibold text-[var(--gold-text)]">
              {e.link && (
                <a href={e.link} target="_blank" rel="noopener noreferrer">
                  Abrir o link ↗
                </a>
              )}
              {urls[i] && (
                <a href={urls[i]!} target="_blank" rel="noopener noreferrer">
                  Baixar {e.arquivo_nome || "o arquivo"} ↗
                </a>
              )}
            </span>
            {!e.visto_em && (
              <form action={marcarEnvioVisto}>
                <input type="hidden" name="id" value={e.id} />
                <input type="hidden" name="aluno_id" value={alunoId} />
                <SubmitButton className={botaoLinha} pendingText="..." savedText="✓">
                  Marcar como visto
                </SubmitButton>
              </form>
            )}
          </li>
        ))}
      </ul>
    </section>
  );
}
