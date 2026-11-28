import { IMAGEM_SELO, NOME_METAL, romano, type ColecaoPrograma } from "@/lib/selos";
import { diaCurtoComMes } from "@/lib/datas";

// "Meus selos": um selo de cera por módulo concluído, colecionado por programa.
export default function ColecaoSelos({ colecao }: { colecao: ColecaoPrograma[] }) {
  if (!colecao.length) return null;
  return (
    <section className="bg-[var(--navy)] text-white rounded-[18px] p-5 sm:p-7 flex flex-col gap-6">
      <div className="space-y-1">
        <p className="m-0 text-xs tracking-[0.12em] uppercase text-[#d9b46a] font-semibold">Meus selos</p>
        <p className="m-0 text-sm text-white/70 max-w-xl">
          Cada módulo concluído, com o Checkpoint entregue, ganha um selo. Eles ficam aqui, como registro do caminho.
        </p>
      </div>
      {colecao.map((p) => {
        const feitos = p.modulos.filter((m) => m.conquistadoEm).length;
        return (
          <div key={p.turmaId} className="flex flex-col gap-3">
            <div className="flex items-baseline justify-between gap-3 border-b border-white/15 pb-2">
              <p className="m-0 font-serif text-lg">{p.nome}</p>
              <p className="m-0 text-xs text-white/60 whitespace-nowrap">
                {feitos} de {p.modulos.length} · {NOME_METAL[p.metal]}
              </p>
            </div>
            <ul className="m-0 p-0 list-none grid grid-cols-3 sm:grid-cols-5 lg:grid-cols-6 gap-x-3 gap-y-5">
              {p.modulos.map((m) => {
                const tem = !!m.conquistadoEm;
                return (
                  <li key={m.materiaId} className="flex flex-col items-center text-center gap-1.5" title={m.titulo}>
                    {/* eslint-disable-next-line @next/next/no-img-element */}
                    <img
                      src={tem ? IMAGEM_SELO[p.metal] : IMAGEM_SELO.vazio}
                      alt={tem ? `Selo do módulo ${m.numero}` : `Módulo ${m.numero} ainda por concluir`}
                      className={`w-[76px] h-[76px] object-contain ${tem ? "drop-shadow-[0_6px_10px_rgba(0,0,0,0.45)]" : "opacity-25"}`}
                    />
                    <span className={`text-[11px] tracking-[0.18em] font-semibold ${tem ? "text-[#d9b46a]" : "text-white/35"}`}>
                      {romano(m.numero)}
                    </span>
                    <span className={`text-[11px] leading-tight line-clamp-2 ${tem ? "text-white/85" : "text-white/35"}`}>{m.titulo}</span>
                    {tem && <span className="text-[10px] text-white/50">{diaCurtoComMes(m.conquistadoEm!.slice(0, 10))}</span>}
                  </li>
                );
              })}
              {p.formacao && (
                <li className="flex flex-col items-center text-center gap-1.5 col-span-1">
                  {/* eslint-disable-next-line @next/next/no-img-element */}
                  <img
                    src={p.formacaoEm ? IMAGEM_SELO.ouro : IMAGEM_SELO.vazio}
                    alt="Selo de formação"
                    className={`w-[92px] h-[92px] object-contain ${p.formacaoEm ? "drop-shadow-[0_8px_14px_rgba(0,0,0,0.5)]" : "opacity-25"}`}
                  />
                  <span className={`text-[11px] tracking-[0.18em] font-semibold uppercase ${p.formacaoEm ? "text-[#d9b46a]" : "text-white/35"}`}>
                    Formação
                  </span>
                  <span className={`text-[11px] leading-tight ${p.formacaoEm ? "text-white/85" : "text-white/35"}`}>
                    {p.formacaoEm ? diaCurtoComMes(p.formacaoEm.slice(0, 10)) : "Selo dourado ao concluir tudo"}
                  </span>
                </li>
              )}
            </ul>
          </div>
        );
      })}
    </section>
  );
}
