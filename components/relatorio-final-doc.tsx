import { MARCOS, type RelatorioFinal } from "@/lib/relatorio-final";

// Relatório final do O Portal · Inglês: duas páginas em português (oito partes) + uma em inglês (English summary).
// Sai em A4 em pé no PDF; o English summary começa numa página nova e não tem notas.
const k = "m-0 text-[11px] font-semibold uppercase tracking-[0.14em] text-[#8a6a1f]";
const pagina = "bg-white rounded-2xl print:rounded-none shadow-[0_4px_16px_rgba(14,27,51,0.06)] print:shadow-none p-8 print:p-[14mm] flex flex-col gap-5";
const linhas = (t?: string | null) =>
  (t ?? "")
    .split("\n")
    .map((x) => x.replace(/^[-•·]\s*/, "").trim())
    .filter(Boolean);

function Bloco({ n, titulo, children }: { n: number | string; titulo: string; children: React.ReactNode }) {
  return (
    <section className="flex flex-col gap-2 break-inside-avoid">
      <p className={k}>
        {n} · {titulo}
      </p>
      {children}
    </section>
  );
}

const vazio = <p className="m-0 text-[14px] text-[#8b93a1]">A preencher.</p>;
const vazioEn = <p className="m-0 text-[14px] text-[#8b93a1]">To be completed.</p>;
const texto = (t?: string | null, en = false) => (t?.trim() ? <p className="m-0 text-[15px] leading-relaxed whitespace-pre-line">{t}</p> : en ? vazioEn : vazio);

export default function RelatorioFinalDoc({ r, partes = "tudo" }: { r: RelatorioFinal; partes?: "tudo" | "en" }) {
  const d = r.dados;
  const nome = r.aluno?.nome ?? "Aluno";
  const codigo = r.certificado?.codigo;

  const english = (
    <article className={`${pagina} print:break-before-page`}>
      <header className="flex flex-col gap-1 border-b border-[#e6dfcf] pb-4">
        <p className={k}>Tu Prof · O Portal · English summary</p>
        <h1 className="m-0 font-serif font-semibold text-[30px] leading-tight">{nome}</h1>
        <p className="m-0 text-[14px] text-[#5b6372]">
          {[d.cargo, r.periodo?.replace(/^de /, "").replace(/ a /, " – ")].filter(Boolean).join(" · ")}
        </p>
        {r.crossing && (
          <p className="m-0 text-[14px]">
            <strong>The Crossing:</strong> «{r.crossing}»
          </p>
        )}
      </header>
      <p className="m-0 text-[14px] leading-relaxed text-[#3d4655]">
        O Portal · English is Tu Prof&apos;s one-year programme in professional and international communication: 38 workplace situations, weekly live
        sessions in English and four live milestones, ending with The Crossing, a real work situation conducted in English.
      </p>
      <Bloco n="1" titulo="Recorded milestones">
        {texto(d.en_recordings, true)}
      </Bloco>
      <Bloco n="2" titulo="Progress">
        {texto(d.en_progress, true)}
      </Bloco>
      <Bloco n="3" titulo="At work">
        {linhas(d.en_work).length ? (
          <ul className="m-0 pl-5 text-[15px] leading-relaxed">
            {linhas(d.en_work).map((x) => (
              <li key={x}>{x}</li>
            ))}
          </ul>
        ) : (
          vazioEn
        )}
      </Bloco>
      <Bloco n="4" titulo="Strengths">
        {texto(d.en_strengths, true)}
      </Bloco>
      <footer className="mt-auto pt-4 border-t border-[#e6dfcf] flex flex-wrap justify-between gap-3 text-[13px] text-[#5b6372]">
        <span>
          {d.professor && (
            <>
              <strong className="text-[#0e1b33]">{d.professor}</strong>
              <br />
            </>
          )}
          English Communication Lead, Tu Prof
        </span>
        {codigo && (
          <span className="text-right">
            Certificate code {codigo}
            <br />
            tuprof.com.br
          </span>
        )}
      </footer>
    </article>
  );
  if (partes === "en") return <div className="max-w-[820px] w-full mx-auto">{english}</div>;

  const fortes = linhas(d.fortes);
  const mudou = linhas(d.mudou);
  return (
    <div className="max-w-[820px] w-full mx-auto flex flex-col gap-5 print:gap-0">
      <article className={pagina}>
        <header className="flex flex-col gap-1 border-b border-[#e6dfcf] pb-4">
          <p className={k}>Tu Prof · {r.turma?.nome ?? "O Portal · Inglês"} · Relatório final</p>
          <h1 className="m-0 font-serif font-semibold text-[32px] leading-tight">{nome}</h1>
        </header>

        <Bloco n={1} titulo="Identificação">
          <dl className="m-0 grid gap-1 text-[15px] sm:grid-cols-2">
            {(
              [
                ["Cargo e empresa", d.cargo],
                ["Área do kit", d.area],
                ["Turma", r.coorte?.nome],
                ["Período", r.periodo],
              ] as const
            )
              .filter(([, v]) => v)
              .map(([a, b]) => (
                <div key={a}>
                  <dt className="inline font-semibold">{a}: </dt>
                  <dd className="inline m-0">{b}</dd>
                </div>
              ))}
          </dl>
          {r.crossing && (
            <p className="m-0 text-[15px]">
              <strong>Crossing:</strong> «{r.crossing}»
            </p>
          )}
        </Bloco>

        <Bloco n={2} titulo="Quem você é, nas duas línguas">
          {texto(d.quem_voce_e)}
        </Bloco>

        <Bloco n={3} titulo="A linha das gravações">
          <ul className="m-0 p-0 list-none flex flex-col gap-1.5">
            {MARCOS.map(([chave, rotulo]) => (
              <li key={chave} className="text-[15px] leading-relaxed">
                <strong>{rotulo}:</strong> {d.gravacoes?.[chave]?.trim() || <span className="text-[#8b93a1]">a preencher</span>}
              </li>
            ))}
          </ul>
        </Bloco>

        <Bloco n={4} titulo="Cinco dimensões, início e fim">
          {r.temCheckpoints ? (
            <table className="w-full text-[14px] border-collapse">
              <thead>
                <tr className="text-left text-[12px] uppercase tracking-[0.08em] text-[#5b6372]">
                  <th className="py-1.5">Dimensão</th>
                  <th className="py-1.5">Atrium</th>
                  <th className="py-1.5">Crossing</th>
                </tr>
              </thead>
              <tbody>
                {r.dimensoes.map((x) => (
                  <tr key={x.nome} className="border-t border-[#e6dfcf]">
                    <td className="py-1.5 font-semibold">{x.nome}</td>
                    <td className="py-1.5">{x.inicio ? `${x.inicioN} · ${x.inicio}` : "—"}</td>
                    <td className="py-1.5">{x.fim ? `${x.fimN} · ${x.fim}` : "—"}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          ) : (
            <p className="m-0 text-[14px] text-[#8b93a1]">As notas vêm das fichas do checkpoint: ainda não há ficha deste programa.</p>
          )}
          {d.dimensoes?.trim() && <p className="m-0 text-[15px] leading-relaxed">{d.dimensoes}</p>}
        </Bloco>
      </article>

      <article className={`${pagina} print:break-before-page`}>
        <Bloco n={5} titulo="O que mudou no trabalho">
          {mudou.length ? (
            <ul className="m-0 pl-5 text-[15px] leading-relaxed">
              {mudou.map((x) => (
                <li key={x}>{x}</li>
              ))}
            </ul>
          ) : (
            vazio
          )}
        </Bloco>
        <Bloco n={6} titulo="Pontos fortes">
          {fortes.length ? (
            <ul className="m-0 pl-5 text-[15px] leading-relaxed">
              {fortes.map((x) => (
                <li key={x}>{x}</li>
              ))}
            </ul>
          ) : (
            vazio
          )}
        </Bloco>
        <Bloco n={7} titulo="Recomendações">
          <ul className="m-0 p-0 list-none flex flex-col gap-1.5 text-[15px] leading-relaxed">
            <li>
              <strong>Técnica:</strong> {d.rec_tecnica || <span className="text-[#8b93a1]">a preencher</span>}
            </li>
            <li>
              <strong>Prática:</strong> {d.rec_pratica || <span className="text-[#8b93a1]">a preencher</span>}
            </li>
            <li>
              <strong>Carreira:</strong> {d.rec_carreira || <span className="text-[#8b93a1]">a preencher</span>}
            </li>
          </ul>
        </Bloco>
        <section className="rounded-2xl bg-[#0e1b33] text-[#f4f1ea] p-5 flex flex-col gap-2 break-inside-avoid print:[print-color-adjust:exact]">
          <p className="m-0 text-[11px] font-semibold uppercase tracking-[0.14em] text-[#e3c77d]">8 · Uma mensagem da Tuanne</p>
          {r.relatorio?.mensagem_tuanne?.trim() ? (
            <p className="m-0 text-[15px] leading-relaxed whitespace-pre-line">{r.relatorio.mensagem_tuanne}</p>
          ) : (
            <p className="m-0 text-[14px] opacity-70">A Tuanne escreve esta parte.</p>
          )}
          <p className="m-0 text-[13px] opacity-80">Tuanne Mercedes · Fundadora da Tu Prof</p>
        </section>
      </article>

      {english}
    </div>
  );
}
