"use client";

import { useEffect, useState, useTransition } from "react";
import { useRouter } from "next/navigation";
import { marcarSeloVisto } from "@/app/(aluno)/aluno/selos-actions";
import { IMAGEM_SELO, NOME_METAL, romano, type SeloNovo } from "@/lib/selos";

const dataLonga = (iso: string) =>
  new Intl.DateTimeFormat("pt-BR", { day: "numeric", month: "long", year: "numeric", timeZone: "America/Sao_Paulo" }).format(new Date(iso));

// A cerimônia de entrega do selo: aparece uma vez para cada selo novo.
export default function ComemoracaoSelo({ selos }: { selos: SeloNovo[] }) {
  const [vistos, setVistos] = useState<string[]>([]);
  const fila = selos.filter((s) => !vistos.includes(s.id));
  const [, start] = useTransition();
  const router = useRouter();
  const selo = fila[0];

  useEffect(() => {
    if (!selo) return;
    const esc = (e: KeyboardEvent) => e.key === "Escape" && fechar();
    window.addEventListener("keydown", esc);
    return () => window.removeEventListener("keydown", esc);
  });

  if (!selo) return null;

  function fechar(destino?: string) {
    const atual = fila[0];
    setVistos((v) => [...v, atual.id]);
    start(async () => {
      await marcarSeloVisto(atual.id);
      if (destino) router.push(destino);
    });
  }

  const formacao = selo.tipo === "formacao";

  return (
    <div
      role="dialog"
      aria-modal="true"
      aria-labelledby="selo-titulo"
      className="fixed inset-0 z-[100] flex items-center justify-center p-5 bg-[rgba(8,16,32,0.88)] backdrop-blur-sm animate-[selo-fundo_400ms_ease-out]"
    >
      <div className="relative w-full max-w-lg text-center text-[var(--on-navy)] flex flex-col items-center gap-5">
        <div className="relative">
          <div className="absolute inset-0 rounded-full bg-[#d9b46a]/20 blur-3xl animate-[selo-brilho_2.4s_ease-out_forwards]" />
          {/* eslint-disable-next-line @next/next/no-img-element */}
          <img
            src={IMAGEM_SELO[selo.metal]}
            alt={`Selo ${NOME_METAL[selo.metal].toLowerCase()}`}
            className={`relative object-contain drop-shadow-[0_18px_30px_rgba(0,0,0,0.55)] animate-[selo-carimbo_900ms_cubic-bezier(.2,.9,.25,1.15)_both] ${
              formacao ? "w-[230px] h-[230px]" : "w-[180px] h-[180px]"
            }`}
          />
        </div>

        <div className="space-y-2 animate-[selo-texto_700ms_ease-out_500ms_both]">
          <p className="m-0 text-xs tracking-[0.22em] uppercase text-[#d9b46a] font-semibold">
            {formacao ? "Formação concluída" : `Módulo ${selo.numero ? romano(selo.numero) : ""} concluído`}
          </p>
          <h2 id="selo-titulo" className="m-0 font-serif text-[30px] leading-[1.1] font-semibold">
            {selo.titulo}
          </h2>
          <p className="m-0 text-sm text-[var(--on-navy-muted)]">{dataLonga(selo.criadoEm)}</p>
          {formacao ? (
            <p className="m-0 pt-2 text-[15px] leading-relaxed text-white/85">
              Você percorreu todo o programa. Este é o selo dourado: o registro de que a base agora é sua.
            </p>
          ) : selo.descricao ? (
            <p className="m-0 pt-2 text-[15px] leading-relaxed text-white/85">{selo.descricao}</p>
          ) : null}
        </div>

        <div className="flex flex-col sm:flex-row gap-2.5 w-full pt-2 animate-[selo-texto_700ms_ease-out_800ms_both]">
          {selo.proximo ? (
            <button
              type="button"
              onClick={() => fechar(`/aluno/materias/${selo.proximo!.id}`)}
              className="sm:flex-1 h-12 whitespace-nowrap rounded-full bg-[#d9b46a] text-[#0e1b33] font-semibold text-sm px-5"
            >
              Seguir para o próximo módulo
            </button>
          ) : (
            <button
              type="button"
              onClick={() => fechar()}
              className="sm:flex-1 h-12 whitespace-nowrap rounded-full bg-[#d9b46a] text-[#0e1b33] font-semibold text-sm px-5"
            >
              Continuar
            </button>
          )}
          <button
            type="button"
            onClick={() => fechar("/aluno/evolucao")}
            className="sm:flex-1 h-12 whitespace-nowrap rounded-full border border-white/30 text-white font-medium text-sm px-5"
          >
            Ver meus selos
          </button>
        </div>
        {fila.length > 1 && <p className="m-0 text-xs text-white/50">Mais {fila.length - 1} selo{fila.length > 2 ? "s" : ""} a receber</p>}
      </div>
    </div>
  );
}
