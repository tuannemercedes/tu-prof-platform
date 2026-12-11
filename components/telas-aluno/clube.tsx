import Link from "next/link";
import { notFound } from "next/navigation";
import { createClient } from "@/lib/supabase/server";
import FichaConteudo from "@/components/ficha-conteudo";
import MaterialClubeBotoes from "@/components/material-clube-botoes";
import { rota } from "@/lib/visao";
import ClubeRsvpButtons from "@/components/clube-rsvp-buttons";
import { doIdioma } from "@/lib/idioma";
import { confirmacaoAberta, encontroAindaVem, getClubeAcessoParaAluno, NOME_CLUBE, quandoEncontro, rotuloPrazo } from "@/lib/clube";
import type { Visao } from "@/lib/visao";

const MES = (data: string) =>
  new Intl.DateTimeFormat("pt-BR", { month: "long", year: "numeric", timeZone: "UTC" }).format(new Date(data + "T12:00:00Z"));

export default async function TelaClube({ v }: { v: Visao }) {
  const supabase = await createClient();
  const temAcesso = !v.previa || (await getClubeAcessoParaAluno(supabase, v.alunoId));
  const [{ data: config }, { data: todos }, { data: rsvps }, { data: mats }] = await Promise.all([
    supabase.from("clube_config").select("link_acesso, dia_horario").eq("id", 1).maybeSingle(),
    supabase.from("clube_temas").select("id, data, hora, tema, descricao, ficha_url, idioma").order("data"),
    supabase.from("clube_rsvps").select("tema_id, confirmado").eq("aluno_id", v.alunoId),
    supabase.from("clube_materiais").select("tema_id").eq("para_alunos", true),
  ]);
  const comMaterial = new Set((mats ?? []).map((m) => m.tema_id));

  if (!config || !temAcesso) {
    return (
      <p className="max-w-2xl m-0 bg-[var(--surface)] border border-[var(--border)] rounded-[18px] p-5 text-[15px] text-[var(--text-secondary)]">
        O {NOME_CLUBE} é um benefício dos alunos das formações Chave, do Portal e da mentoria.
      </p>
    );
  }

  const temas = (todos ?? []).filter((t) => doIdioma(t.idioma, v.idioma) && encontroAindaVem(t));
  const resposta = new Map((rsvps ?? []).map((r) => [r.tema_id, r.confirmado as boolean]));
  const proximo = temas[0];
  const meses = new Map<string, typeof temas>();
  temas.forEach((t) => {
    const m = MES(t.data);
    meses.set(m, [...(meses.get(m) ?? []), t]);
  });

  return (
    <div className="flex flex-col gap-6 max-w-3xl">
      <div className="space-y-1.5">
        <p className="m-0 text-xs font-semibold uppercase tracking-[0.1em] text-[var(--gold-text)]">Benefício Tu Prof</p>
        <h1 className="m-0 font-serif font-semibold text-[34px] leading-[1.05]">{NOME_CLUBE}</h1>
        <p className="m-0 text-[15px] text-[var(--text-secondary)]">
          Um encontro por semana, ao vivo, para conversar sobre um tema do trabalho ou do dia a dia.
        </p>
      </div>

      <section className="rounded-[18px] bg-[var(--navy)] text-white p-5 flex flex-col gap-3">
        <p className="m-0 text-xs font-semibold uppercase tracking-[0.1em] text-[var(--gold-light)]">Como funciona</p>
        <ul className="m-0 pl-5 flex flex-col gap-1.5 text-[15px] leading-normal">
          {config.dia_horario && <li>Os encontros são às {config.dia_horario.toLowerCase()}, pelo Google Meet.</li>}
          <li>Confirme se vai ou não até 24 horas antes. Os grupos são montados com quem confirmou.</li>
          <li>Antes do encontro, abra a ficha do tema: vocabulário, expressões e as perguntas da conversa.</li>
        </ul>
        {proximo && config.link_acesso && (
          <a
            href={config.link_acesso}
            target="_blank"
            rel="noopener noreferrer"
            className="botao-ouro self-start rounded-xl text-sm font-semibold px-4 py-2.5"
          >
            Entrar na sala ↗
          </a>
        )}
      </section>

      {temas.length === 0 ? (
        <p className="m-0 bg-[var(--surface)] border border-[var(--border)] rounded-[18px] p-5 text-[15px] text-[var(--text-secondary)]">
          Os próximos temas aparecem aqui assim que forem publicados.
        </p>
      ) : (
        [...meses.entries()].map(([mes, lista]) => (
          <section key={mes} className="flex flex-col gap-3">
            <h2 className="m-0 font-serif font-semibold text-[24px] first-letter:uppercase">{mes}</h2>
            {lista.map((t) => {
              const destaque = t.id === proximo?.id;
              return (
                <article
                  key={t.id}
                  className={`rounded-[18px] border bg-[var(--surface)] p-5 flex flex-col gap-3 ${
                    destaque ? "border-[var(--gold)] shadow-[0_0_0_1px_var(--gold)]" : "border-[var(--border)]"
                  }`}
                >
                  <div className="flex flex-col gap-1">
                    <span className="text-xs font-semibold uppercase tracking-[0.08em] text-[var(--gold-text)]">
                      {destaque ? "Próximo encontro · " : ""}
                      {quandoEncontro(t)}
                    </span>
                    <h3 className="m-0 text-[18px] font-semibold leading-snug">{t.tema}</h3>
                    {t.descricao && <p className="m-0 text-[14px] text-[var(--text-secondary)] leading-normal">{t.descricao}</p>}
                  </div>
                  <div className="flex flex-wrap items-center gap-3 justify-between">
                    <ClubeRsvpButtons
                      temaId={t.id}
                      confirmadoInicial={resposta.has(t.id) ? resposta.get(t.id)! : null}
                      aberta={confirmacaoAberta(t)}
                      prazo={rotuloPrazo(t)}
                      previa={v.previa}
                    />
                    {(t.ficha_url || comMaterial.has(t.id)) && (
                      <Link
                        href={rota(v, `/clube/${t.id}`)}
                        className="h-10 px-4 rounded-full border border-[var(--gold)] text-sm font-semibold text-[var(--gold-text)] flex items-center"
                      >
                        Ficha do encontro →
                      </Link>
                    )}
                  </div>
                </article>
              );
            })}
          </section>
        ))
      )}
    </div>
  );
}

// A ficha de um encontro, dentro da plataforma (com "Baixar PDF" na própria ficha).
export async function TelaClubeFicha({ v, id }: { v: Visao; id: string }) {
  const supabase = await createClient();
  const temAcesso = !v.previa || (await getClubeAcessoParaAluno(supabase, v.alunoId));
  const [{ data: t }, { data: rsvp }, { data: mats }] = await Promise.all([
    supabase.from("clube_temas").select("id, data, hora, tema, descricao, ficha_url").eq("id", id).maybeSingle(),
    supabase.from("clube_rsvps").select("confirmado").eq("tema_id", id).eq("aluno_id", v.alunoId).maybeSingle(),
    supabase.from("clube_materiais").select("id, titulo, url, arquivo_path").eq("tema_id", id).eq("para_alunos", true).order("created_at"),
  ]);
  const materiais = (mats ?? []).map((m) => ({
    id: m.id,
    titulo: m.titulo,
    url: m.arquivo_path ? supabase.storage.from("clube").getPublicUrl(m.arquivo_path).data.publicUrl : (m.url as string),
  }));
  if (!t || !temAcesso) notFound();
  return (
    <div className="flex flex-col gap-5">
      <Link href={rota(v, "/clube")} className="text-sm font-semibold text-[var(--gold-text)]">
        ← {NOME_CLUBE}
      </Link>
      <div className="space-y-1.5">
        <p className="m-0 text-xs font-semibold uppercase tracking-[0.1em] text-[var(--gold-text)]">{quandoEncontro(t)}</p>
        <h1 className="m-0 font-serif font-semibold text-[30px] leading-tight">{t.tema}</h1>
        {t.descricao && <p className="m-0 text-[15px] text-[var(--text-secondary)]">{t.descricao}</p>}
      </div>
      <ClubeRsvpButtons
        temaId={t.id}
        confirmadoInicial={rsvp ? (rsvp.confirmado as boolean) : null}
        aberta={confirmacaoAberta(t)}
        prazo={rotuloPrazo(t)}
        previa={v.previa}
      />
      {materiais.length > 0 && (
        <section className="flex flex-col gap-2">
          <h2 className="m-0 text-sm font-semibold uppercase tracking-[0.1em] text-[var(--text-secondary)]">Materiais do encontro</h2>
          {materiais.map((m) => (
            <div
              key={m.id}
              className="flex flex-wrap items-center justify-between gap-2 rounded-2xl border border-[var(--border)] bg-[var(--surface)] px-4 py-3"
            >
              <span className="text-[15px] font-semibold">{m.titulo}</span>
              <MaterialClubeBotoes url={m.url} titulo={m.titulo} />
            </div>
          ))}
        </section>
      )}
      {t.ficha_url ? (
        <FichaConteudo titulo={t.tema} conteudoHtml={null} url={t.ficha_url} />
      ) : (
        !materiais.length && <p className="m-0 text-[15px] text-[var(--text-secondary)]">A ficha deste encontro ainda não foi publicada.</p>
      )}
    </div>
  );
}
