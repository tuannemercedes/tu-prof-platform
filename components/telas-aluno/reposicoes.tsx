import Link from "next/link";
import { createClient } from "@/lib/supabase/server";
import { quandoCompleto } from "@/lib/datas";
import { rota, type Visao } from "@/lib/visao";
import { agendarReposicao } from "@/app/reposicao-actions";
import { configReposicao, ROTULO_CREDITO } from "@/lib/reposicoes";
import SubmitButton from "@/components/submit-button";

const dataBR = (iso: string) => iso.slice(0, 10).split("-").reverse().join("/");

// Minhas reposições: créditos, validade e os horários livres do professor para agendar.
export default async function TelaReposicoes({ v }: { v: Visao }) {
  const supabase = await createClient();
  const [{ data: creditos }, cfg] = await Promise.all([
    supabase
      .from("creditos_reposicao")
      .select("id, status, validade, origem, professor_id, criado_em, aula_origem:aulas!creditos_reposicao_aula_origem_id_fkey(tema, data), aula_rep:aulas!creditos_reposicao_aula_reposicao_id_fkey(id, data, status)")
      .eq("aluno_id", v.alunoId)
      .order("criado_em", { ascending: false }),
    configReposicao(supabase),
  ]);
  type Cred = {
    id: string;
    status: string;
    validade: string;
    origem: string;
    professor_id: string | null;
    aula_origem: { tema: string; data: string | null } | null;
    aula_rep: { id: string; data: string | null; status: string } | null;
  };
  const lista = (creditos ?? []) as unknown as Cred[];
  const hoje = new Intl.DateTimeFormat("en-CA", { timeZone: "America/Bahia" }).format(new Date());
  const disponiveis = lista.filter((c) => c.status === "disponivel" && c.validade >= hoje);
  const profs = [...new Set(disponiveis.map((c) => c.professor_id).filter(Boolean))] as string[];
  const { data: horarios } = profs.length
    ? await supabase.from("horarios_reposicao").select("id, professor_id, inicio, duracao_min").in("professor_id", profs).eq("status", "livre").gt("inicio", new Date().toISOString()).order("inicio").limit(60)
    : { data: [] };

  return (
    <div className="flex flex-col gap-5 max-w-2xl">
      <Link href={rota(v, "/plano")} className="text-sm font-semibold text-[var(--gold-text)]">
        ← Plano
      </Link>
      <div className="flex flex-col gap-1.5">
        <p className="m-0 text-xs tracking-[0.1em] uppercase text-[var(--gold-text)] font-semibold">Aulas</p>
        <h1 className="m-0 font-serif font-semibold text-[34px] leading-tight">Minhas reposições</h1>
        <p className="m-0 text-[15px] text-[var(--text-secondary)] leading-relaxed">
          Quando você avisa com pelo menos {cfg.prazo_horas} horas de antecedência, ou quando o professor desmarca, a aula vira um crédito. Cada crédito vale{" "}
          {cfg.validade_dias} dias, sempre dentro do seu contrato. Para avisar uma falta, abra a aula no Plano e toque em «Não vou poder ir».
        </p>
      </div>

      {disponiveis.length === 0 && (
        <p className="m-0 bg-[var(--surface)] border border-[var(--border)] rounded-[18px] p-5 text-[15px] text-[var(--text-secondary)]">
          Você não tem crédito de reposição no momento.
        </p>
      )}

      {disponiveis.map((c) => {
        const livres = ((horarios ?? []) as { id: string; professor_id: string; inicio: string; duracao_min: number }[]).filter(
          (h) => h.professor_id === c.professor_id && h.inicio.slice(0, 10) <= c.validade,
        );
        return (
          <section key={c.id} className="bg-[var(--surface)] border border-[var(--border)] rounded-[18px] p-5 flex flex-col gap-3">
            <div className="flex flex-wrap items-baseline justify-between gap-2">
              <h2 className="m-0 font-serif font-semibold text-[22px]">Crédito de reposição</h2>
              <span className="text-[13px] font-semibold text-[var(--gold-text)]">Válido até {dataBR(c.validade)}</span>
            </div>
            <p className="m-0 text-[14px] text-[var(--text-secondary)]">
              {c.origem === "professor" ? "Aula desmarcada pelo professor" : "Aula desmarcada com aviso"}: {c.aula_origem?.tema}
              {c.aula_origem?.data ? ` · ${quandoCompleto(c.aula_origem.data)}` : ""}
            </p>
            {livres.length ? (
              <div className="flex flex-col gap-2">
                <span className="text-[13px] font-semibold">Escolha um horário livre</span>
                <div className="grid gap-2 sm:grid-cols-2">
                  {livres.map((h) => (
                    <form key={h.id} action={agendarReposicao} className="flex items-center justify-between gap-2 rounded-xl border border-[var(--border-strong)] px-3 py-2">
                      <input type="hidden" name="credito_id" value={c.id} />
                      <input type="hidden" name="horario_id" value={h.id} />
                      <span className="text-[14px]">
                        {quandoCompleto(h.inicio)} · {h.duracao_min} min
                      </span>
                      {v.previa ? (
                        <span className="text-xs text-[var(--text-secondary)]">Prévia</span>
                      ) : (
                        <SubmitButton className="h-9 px-3 rounded-lg bg-[var(--accent)] text-[var(--accent-contrast)] text-sm font-semibold" pendingText="Agendando..." savedText="✓ Agendada">
                          Agendar
                        </SubmitButton>
                      )}
                    </form>
                  ))}
                </div>
              </div>
            ) : (
              <p className="m-0 text-[14px]">O professor ainda não abriu horários de reposição até a validade deste crédito. Confira de novo em alguns dias ou fale com a escola.</p>
            )}
          </section>
        );
      })}

      {lista.some((c) => c.status !== "disponivel" || c.validade < hoje) && (
        <section className="flex flex-col gap-2">
          <h2 className="m-0 font-serif font-semibold text-[22px]">Histórico</h2>
          {lista
            .filter((c) => c.status !== "disponivel" || c.validade < hoje)
            .map((c) => (
              <div key={c.id} className="flex flex-wrap justify-between gap-2 py-2 border-b border-[var(--border-soft)] text-[14px]">
                <span>{c.aula_origem?.tema}</span>
                <span className="text-[var(--text-secondary)]">
                  {c.status === "usado" && c.aula_rep?.data
                    ? `Reposição ${quandoCompleto(c.aula_rep.data)}`
                    : c.status === "disponivel"
                      ? "Expirado"
                      : ROTULO_CREDITO[c.status] ?? c.status}
                </span>
              </div>
            ))}
        </section>
      )}
    </div>
  );
}
