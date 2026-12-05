import Link from "next/link";
import { IMAGEM_SELO, romano, type ColecaoPrograma } from "@/lib/selos";

type Etapa = { id: string; periodo: string; tema: string };

// A linha da jornada no Início: os módulos do programa como uma trilha,
// com o selo de cera em cada um já concluído e o módulo atual em destaque.
// Sem módulos (mentoria), mostra as etapas do plano como um roteiro.
export default function JornadaAluno({ colecao, etapas, href }: { colecao: ColecaoPrograma[]; etapas: Etapa[]; href: string }) {
  const p = colecao[0];
  if (p) {
    const feitos = p.modulos.filter((m) => m.conquistadoEm).length;
    const atual = p.modulos.findIndex((m) => !m.conquistadoEm);
    const pct = p.modulos.length ? Math.round((feitos / p.modulos.length) * 100) : 0;
    return (
      <section className="bg-[var(--navy)] text-[var(--on-navy)] rounded-[18px] p-5 sm:p-6 flex flex-col gap-5 overflow-hidden relative">
        <div className="flex flex-wrap items-end justify-between gap-2">
          <div className="flex flex-col gap-1">
            <span className="text-xs tracking-[0.12em] uppercase text-[var(--gold-light)] font-semibold">Sua jornada · {p.nome}</span>
            <span className="font-serif text-[22px] font-semibold leading-tight">
              {feitos === p.modulos.length
                ? "Todos os módulos concluídos"
                : atual >= 0
                  ? `Módulo ${romano(atual + 1)} · ${p.modulos[atual].titulo}`
                  : ""}
            </span>
          </div>
          <Link href={href} className="text-sm font-semibold text-[var(--gold-light)] whitespace-nowrap">
            {feitos} de {p.modulos.length} selos →
          </Link>
        </div>

        <div className="overflow-x-auto -mx-1 px-1 pb-1">
          <ol className="m-0 p-0 list-none flex items-start min-w-max">
            {p.modulos.map((m, i) => {
              const tem = !!m.conquistadoEm;
              const eAtual = i === atual;
              return (
                <li key={m.materiaId} className="flex items-start" title={m.titulo}>
                  {i > 0 && (
                    <span
                      aria-hidden="true"
                      className={`mt-[27px] h-[3px] w-6 sm:w-10 rounded-full ${i <= (atual < 0 ? p.modulos.length : atual) ? "bg-[var(--gold)]" : "bg-white/15"}`}
                    />
                  )}
                  <span className="flex flex-col items-center gap-1.5 w-[58px]">
                    {tem ? (
                      // eslint-disable-next-line @next/next/no-img-element
                      <img src={IMAGEM_SELO[p.metal]} alt={`Selo do módulo ${m.numero}`} className="w-[56px] h-[56px] object-contain drop-shadow-[0_5px_8px_rgba(0,0,0,0.45)]" />
                    ) : (
                      <span
                        className={`w-[56px] h-[56px] rounded-full flex items-center justify-center font-serif text-[15px] font-semibold ${
                          eAtual
                            ? "border-2 border-[var(--gold)] text-[var(--gold-light)] shadow-[0_0_0_6px_rgba(201,162,77,0.18)]"
                            : "border border-white/20 text-white/40"
                        }`}
                      >
                        {romano(m.numero)}
                      </span>
                    )}
                    <span className={`text-[10.5px] leading-tight text-center line-clamp-2 ${tem || eAtual ? "text-white/85" : "text-white/40"}`}>
                      {eAtual ? "Agora" : tem ? "Concluído" : `Módulo ${m.numero}`}
                    </span>
                  </span>
                </li>
              );
            })}
            {p.formacao && (
              <li className="flex items-start" title="Selo de formação">
                <span aria-hidden="true" className={`mt-[27px] h-[3px] w-6 sm:w-10 rounded-full ${p.formacaoEm ? "bg-[var(--gold)]" : "bg-white/15"}`} />
                <span className="flex flex-col items-center gap-1.5 w-[64px]">
                  {/* eslint-disable-next-line @next/next/no-img-element */}
                  <img
                    src={p.formacaoEm ? IMAGEM_SELO.ouro : IMAGEM_SELO.vazio}
                    alt="Selo de formação"
                    className={`w-[56px] h-[56px] object-contain ${p.formacaoEm ? "drop-shadow-[0_5px_8px_rgba(0,0,0,0.45)]" : "opacity-30"}`}
                  />
                  <span className={`text-[10.5px] leading-tight text-center ${p.formacaoEm ? "text-[var(--gold-light)]" : "text-white/40"}`}>Formação</span>
                </span>
              </li>
            )}
          </ol>
        </div>

        <div className="flex items-center gap-3">
          <span className="flex-1 h-1.5 rounded-full bg-white/10 overflow-hidden">
            <span className="block h-full rounded-full bg-[var(--gold)]" style={{ width: `${pct}%` }} />
          </span>
          <span className="text-xs text-white/70">{pct}% do caminho</span>
        </div>
      </section>
    );
  }

  if (!etapas.length) return null;
  return (
    <section className="bg-[var(--navy)] text-[var(--on-navy)] rounded-[18px] p-5 sm:p-6 flex flex-col gap-4">
      <div className="flex flex-wrap items-end justify-between gap-2">
        <span className="text-xs tracking-[0.12em] uppercase text-[var(--gold-light)] font-semibold">Sua jornada · o plano</span>
        <Link href={href} className="text-sm font-semibold text-[var(--gold-light)]">
          Ver o plano →
        </Link>
      </div>
      <div className="overflow-x-auto -mx-1 px-1 pb-1">
        <ol className="m-0 p-0 list-none flex items-start min-w-max">
          {etapas.slice(0, 8).map((e, i) => (
            <li key={e.id} className="flex items-start">
              {i > 0 && <span aria-hidden="true" className="mt-[17px] h-[3px] w-6 sm:w-10 rounded-full bg-[var(--gold)]/40" />}
              <span className="flex flex-col items-center gap-1.5 w-[110px]">
                <span className="w-9 h-9 rounded-full border-2 border-[var(--gold)] text-[var(--gold-light)] flex items-center justify-center font-serif text-sm font-semibold">
                  {i + 1}
                </span>
                <span className="text-[11px] uppercase tracking-[0.08em] text-[var(--gold-light)] font-semibold text-center">{e.periodo}</span>
                <span className="text-xs leading-tight text-center text-white/85 line-clamp-3">{e.tema}</span>
              </span>
            </li>
          ))}
        </ol>
      </div>
    </section>
  );
}
