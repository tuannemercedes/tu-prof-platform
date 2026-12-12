import Link from "next/link";
import { createClient } from "@/lib/supabase/server";
import { requireStaff } from "@/lib/dal";
import SubmitButton from "@/components/submit-button";
import { frequenciaMinima, frequenciasDaCoorte, SEMANAS_ENCONTRO, SEMANA_RITO_FINAL, sugerirCertificado } from "@/lib/portal-frequencia";
import { aberturaDaSemana } from "@/lib/portal-acesso";
import { emitirCertificado } from "@/app/certificado-actions";
import { tituloDoTipo } from "@/lib/certificados";
import type { DetalhesPortal } from "@/lib/evolucao";
import { apagarEncontro, salvarFrequenciaMinima, salvarPresencas } from "./actions";

const DIA = 86_400_000;
const campo = "h-[40px] rounded-[10px] border border-[var(--border-strong)] bg-[var(--surface)] px-3 text-[14px]";
const botao = "h-10 px-4 rounded-xl bg-[var(--accent)] text-[var(--accent-contrast)] text-sm font-semibold";

function hoje() {
  return new Intl.DateTimeFormat("en-CA", { timeZone: "America/Bahia" }).format(new Date());
}
function semanaHoje(inicio: string) {
  const h = hoje();
  return h < inicio ? 0 : Math.floor((Date.parse(h) - Date.parse(inicio)) / DIA / 7) + 1;
}

// Frequência nos Encontros dos Portais: a equipe marca quem esteve em cada Encontro.
// É a base da regra do certificado de conclusão (rito final + frequência mínima).
export default async function EncontrosPage({ searchParams }: { searchParams: Promise<{ p?: string; c?: string; s?: string }> }) {
  const eu = await requireStaff();
  const { p, c, s } = await searchParams;
  const supabase = await createClient();
  const [{ data: programas }, { data: coortes }, minima] = await Promise.all([
    supabase.from("turmas").select("id, nome, carga_horaria_certificado").like("nome", "O Portal%").order("nome"),
    supabase.from("portal_coortes").select("id, nome, inicio").order("inicio"),
    frequenciaMinima(supabase),
  ]);
  const programa = (programas ?? []).find((x) => x.id === p) ?? (programas ?? [])[0] ?? null;
  const coorte = (coortes ?? []).find((x) => x.id === c) ?? (coortes ?? []).slice(-1)[0] ?? null;

  const atual = coorte ? Math.min(semanaHoje(coorte.inicio), 51) : 0;
  const semanasAteHoje = SEMANAS_ENCONTRO.filter((x) => x <= Math.max(atual, 1));
  const semana = SEMANAS_ENCONTRO.includes(Number(s)) ? Number(s) : (semanasAteHoje.slice(-1)[0] ?? 1);

  let alunos: { id: string; nome: string; plano: string | null; fimPlano: string | null }[] = [];
  let freq: Awaited<ReturnType<typeof frequenciasDaCoorte>> | null = null;
  if (programa && coorte) {
    const [{ data: membros }, { data: acessos }] = await Promise.all([
      supabase.from("turma_membros").select("aluno_id, profiles(nome)").eq("turma_id", programa.id),
      supabase.from("portal_acessos").select("aluno_id, plano, fim").eq("coorte_id", coorte.id),
    ]);
    const naCoorte = new Map((acessos ?? []).map((a) => [a.aluno_id, a]));
    alunos = ((membros ?? []) as unknown as { aluno_id: string; profiles: { nome: string | null } | null }[])
      .filter((m) => naCoorte.has(m.aluno_id))
      .map((m) => ({ id: m.aluno_id, nome: m.profiles?.nome ?? "Aluno", plano: naCoorte.get(m.aluno_id)?.plano ?? null, fimPlano: naCoorte.get(m.aluno_id)?.fim ?? null }))
      .sort((a, b) => a.nome.localeCompare(b.nome));
    freq = await frequenciasDaCoorte(supabase, programa.id, coorte.id);
  }
  // Certificados: o que já foi emitido neste programa e as candidatas ao rito final das fichas (semana 39).
  const ids = alunos.map((a) => a.id);
  const [{ data: emitidos }, { data: fichas }] =
    eu.role === "admin" && programa && ids.length
      ? await Promise.all([
          supabase.from("certificados").select("aluno_id, codigo, tipo").eq("turma_id", programa.id).in("aluno_id", ids),
          supabase.from("checkpoints").select("aluno_id, detalhes, data").eq("turma_id", programa.id).in("aluno_id", ids).order("data"),
        ])
      : [{ data: [] }, { data: [] }];
  const candidata = new Map<string, string>();
  for (const f of (fichas ?? []) as { aluno_id: string; detalhes: DetalhesPortal }[]) {
    const c = f.detalhes?.candidatas?.[0] ?? f.detalhes?.travessia_candidata;
    if (c) candidata.set(f.aluno_id, c);
  }
  const ingles = /ingl[eê]s/i.test(programa?.nome ?? "");
  const rito = ingles ? "The Crossing" : "Travessia Final";
  const hojeIso = hoje();
  const daSemana = new Map((freq?.linhas ?? []).filter((l) => l.semana === semana).map((l) => [l.aluno_id, l.presente]));
  const registrada = daSemana.size > 0;
  return (
    <div className="flex flex-col gap-8 max-w-5xl">
      <div className="flex flex-col gap-1.5">
        <h1 className="m-0 font-serif font-semibold text-[40px] leading-[1.05]">Encontros</h1>
        <p className="m-0 text-[15px] text-[var(--text-secondary)] max-w-3xl">
          A presença nos Encontros ao vivo dos Portais. Marque quem esteve em cada Encontro logo depois da aula. A frequência conta só os Encontros
          registrados e é um dos critérios do certificado de conclusão: rito final feito e pelo menos {minima}% de presença.
        </p>
      </div>

      {!programa || !coorte ? (
        <p className="m-0 rounded-[18px] border border-dashed border-[var(--border-strong)] p-6 text-sm text-[var(--text-secondary)]">
          Ainda não há turma de Portal com data de início. A admin cria a turma em Programas → O Portal → Calendário.
        </p>
      ) : (
        <>
          <form className="flex flex-wrap items-end gap-3" action="/admin/encontros">
            <label className="flex flex-col gap-1 text-[13px] font-semibold">
              Programa
              <select name="p" defaultValue={programa.id} className={campo}>
                {(programas ?? []).map((x) => (
                  <option key={x.id} value={x.id}>
                    {x.nome}
                  </option>
                ))}
              </select>
            </label>
            <label className="flex flex-col gap-1 text-[13px] font-semibold">
              Turma
              <select name="c" defaultValue={coorte.id} className={campo}>
                {(coortes ?? []).map((x) => (
                  <option key={x.id} value={x.id}>
                    {x.nome}
                  </option>
                ))}
              </select>
            </label>
            <label className="flex flex-col gap-1 text-[13px] font-semibold">
              Encontro
              <select name="s" defaultValue={semana} className={campo}>
                {SEMANAS_ENCONTRO.map((x) => (
                  <option key={x} value={x}>
                    Semana {x}
                    {freq?.semanas.includes(x) ? " · registrado" : x > atual ? " · ainda não chegou" : ""}
                  </option>
                ))}
              </select>
            </label>
            <button type="submit" className="h-10 px-4 rounded-xl border border-[var(--border-strong)] text-sm font-semibold">
              Abrir
            </button>
          </form>

          <section className="flex flex-col gap-3 rounded-[18px] border border-[var(--border)] bg-[var(--surface)] p-5">
            <h2 className="m-0 font-serif text-[24px] font-semibold">
              Semana {semana} · {coorte.nome}
            </h2>
            {alunos.length ? (
              <form action={salvarPresencas} className="flex flex-col gap-3">
                <input type="hidden" name="turma_id" value={programa.id} />
                <input type="hidden" name="coorte_id" value={coorte.id} />
                <input type="hidden" name="semana" value={semana} />
                <ul className="m-0 p-0 list-none flex flex-col gap-1.5">
                  {alunos.map((a) => (
                    <li key={a.id}>
                      <input type="hidden" name="aluno" value={a.id} />
                      <label className="flex items-center gap-3 text-[15px]">
                        <input type="checkbox" name="presente" value={a.id} defaultChecked={registrada ? daSemana.get(a.id) === true : true} className="size-5" />
                        {a.nome}
                      </label>
                    </li>
                  ))}
                </ul>
                <div className="flex flex-wrap items-center gap-3">
                  <SubmitButton className={botao} pendingText="Salvando...">
                    {registrada ? "Atualizar presença" : "Registrar presença"}
                  </SubmitButton>
                  <span className="text-xs text-[var(--text-secondary)]">Desmarque quem faltou.</span>
                </div>
              </form>
            ) : (
              <p className="m-0 text-sm text-[var(--text-secondary)]">Nenhum aluno deste programa está nesta turma.</p>
            )}
            {registrada && (
              <form action={apagarEncontro}>
                <input type="hidden" name="turma_id" value={programa.id} />
                <input type="hidden" name="coorte_id" value={coorte.id} />
                <input type="hidden" name="semana" value={semana} />
                <button type="submit" className="text-xs font-semibold text-[var(--text-secondary)] underline">
                  Apagar o registro deste Encontro
                </button>
              </form>
            )}
          </section>

          <section className="flex flex-col gap-3">
            <h2 className="m-0 font-serif text-[24px] font-semibold">Frequência da turma</h2>
            <p className="m-0 text-sm text-[var(--text-secondary)]">{freq?.semanas.length ?? 0} Encontros registrados.</p>
            <div className="overflow-x-auto rounded-[18px] border border-[var(--border)] bg-[var(--surface)]">
              <table className="w-full text-[14px]">
                <thead>
                  <tr className="text-left text-[12px] uppercase tracking-[0.08em] text-[var(--text-secondary)]">
                    <th className="px-4 py-3">Aluno</th>
                    <th className="px-4 py-3">Presenças</th>
                    <th className="px-4 py-3">Frequência</th>
                  </tr>
                </thead>
                <tbody>
                  {alunos.map((a) => {
                    const f = freq!.de(a.id);
                    const abaixo = f.pct !== null && f.pct < minima;
                    return (
                      <tr key={a.id} className="border-t border-[var(--border)]">
                        <td className="px-4 py-2.5">
                          <Link href={`/admin/alunos/${a.id}`} className="hover:underline">
                            {a.nome}
                          </Link>
                        </td>
                        <td className="px-4 py-2.5">
                          {f.foi} de {f.de}
                        </td>
                        <td className={`px-4 py-2.5 font-semibold ${abaixo ? "text-[var(--warning-text)]" : ""}`}>
                          {f.pct === null ? "—" : `${f.pct}%`}
                          {abaixo ? " · abaixo do mínimo" : ""}
                        </td>
                      </tr>
                    );
                  })}
                </tbody>
              </table>
            </div>
          </section>
        </>
      )}

      {eu.role === "admin" && programa && coorte && alunos.length > 0 && freq && (
        <section className="flex flex-col gap-3">
          <h2 className="m-0 font-serif text-[24px] font-semibold">Certificados da turma</h2>
          <p className="m-0 text-sm text-[var(--text-secondary)] max-w-3xl">
            A sugestão segue a regra dos Portais: conclusão com o {rito} feito (presença no Encontro da semana {SEMANA_RITO_FINAL}) e frequência de
            pelo menos {minima}%; senão, participação com o período cursado. Quem fez o semestral recebe a participação dos dois primeiros
            capítulos. Confira o título do rito, que vai impresso, e emita. As horas vêm do programa.
          </p>
          <div className="flex flex-col gap-3">
            {alunos.map((a) => {
              const f = freq.de(a.id);
              const ritoFeito = freq.linhas.some((l) => l.semana === SEMANA_RITO_FINAL && l.aluno_id === a.id && l.presente);
              const sug = sugerirCertificado({ ingles, plano: a.plano, ritoFeito, pct: f.pct, minima });
              const ja = (emitidos ?? []).filter((x) => x.aluno_id === a.id);
              const fimSemestral = aberturaDaSemana(coorte.inicio, 26);
              const fim = a.plano === "semestral" ? (a.fimPlano && a.fimPlano < fimSemestral ? a.fimPlano : fimSemestral) : (a.fimPlano && a.fimPlano < hojeIso ? a.fimPlano : hojeIso);
              return (
                <form key={a.id} action={emitirCertificado} className="rounded-[18px] border border-[var(--border)] bg-[var(--surface)] p-4 flex flex-col gap-2.5">
                  <input type="hidden" name="aluno_id" value={a.id} />
                  <input type="hidden" name="turma_id" value={programa.id} />
                  <input type="hidden" name="titulo" value={programa.nome} />
                  <input type="hidden" name="nome_impresso" value={a.nome} />
                  <input type="hidden" name="tipo" value={sug.tipo} />
                  <input type="hidden" name="inicio" value={coorte.inicio} />
                  <input type="hidden" name="fim" value={fim} />
                  {sug.escopo && <input type="hidden" name="escopo" value={sug.escopo} />}
                  {sug.tipo === "conclusao" && programa.carga_horaria_certificado && (
                    <input type="hidden" name="carga_horaria" value={programa.carga_horaria_certificado} />
                  )}
                  <div className="flex flex-wrap items-baseline justify-between gap-2">
                    <span className="font-semibold text-[15px]">{a.nome}</span>
                    <span className={`text-[13px] font-semibold ${sug.tipo === "conclusao" ? "text-[var(--success-text)]" : "text-[var(--gold-text)]"}`}>
                      {tituloDoTipo(sug.tipo)}
                    </span>
                  </div>
                  <span className="text-[13px] text-[var(--text-secondary)]">
                    {sug.motivo} Plano {a.plano ?? "anual"} · frequência {f.pct === null ? "—" : `${f.pct}%`} ({f.foi} de {f.de}).
                  </span>
                  {sug.tipo === "conclusao" && (
                    <input
                      name="travessia"
                      defaultValue={candidata.get(a.id) ?? ""}
                      placeholder={`Título do ${rito}, como vai impresso no certificado`}
                      aria-label={`Título do ${rito} de ${a.nome}`}
                      className={campo}
                    />
                  )}
                  <div className="flex flex-wrap items-center gap-3">
                    {ja.length ? (
                      ja.map((x) => (
                        <Link key={x.codigo} href={`/certificado/${x.codigo}`} target="_blank" className="text-sm font-semibold text-[var(--gold-text)]">
                          {tituloDoTipo(x.tipo)} emitido · {x.codigo} ↗
                        </Link>
                      ))
                    ) : (
                      <SubmitButton className={botao} pendingText="Emitindo...">
                        Emitir {sug.tipo === "conclusao" ? "o de conclusão" : "o de participação"}
                      </SubmitButton>
                    )}
                  </div>
                </form>
              );
            })}
          </div>
        </section>
      )}

      {eu.role === "admin" && (
        <form action={salvarFrequenciaMinima} className="flex flex-wrap items-end gap-3">
          <label className="flex flex-col gap-1 text-[13px] font-semibold">
            Frequência mínima para o certificado de conclusão (%)
            <input type="number" name="minima" min={1} max={100} defaultValue={minima} className={`${campo} w-28`} />
          </label>
          <SubmitButton className={botao} pendingText="Salvando...">
            Salvar
          </SubmitButton>
          <span className="text-xs text-[var(--text-secondary)]">Vale para os dois Portais.</span>
        </form>
      )}
    </div>
  );
}
