import {
  periodo,
  periodoEn,
  tituloDoTipo,
  tituloEn,
  dataExtenso,
  dataExtensoEn,
  ehConclusaoPortal,
  ehPortal,
  idiomaDoPortal,
  type Certificado,
  type LinguaCertificado,
} from "@/lib/certificados";

// A arte do certificado no padrão oficial Tu Prof (o mesmo da Sensorama):
// fundo com o mapa iluminado, moldura dourada dupla e selo de cera já na imagem;
// logo original, textos e assinatura por cima. Medidas relativas à largura
// (desenho de 1600 px), então cabe no celular e sai em A4 deitado no PDF.
// As formações Chave (espanhol e inglês) usam a versão areia; os demais, a azul-marinho.
const u = (px: number) => `${(px / 16).toFixed(3)}cqw`;

export type VarianteCertificado = "marinho" | "areia";

export const varianteDo = (c: Pick<Certificado, "titulo">): VarianteCertificado => (/\bchave\b/i.test(c.titulo) ? "areia" : "marinho");

const CORES = {
  marinho: {
    fundo: "/certificado/fundo-marinho.jpg",
    logo: "/logo-tuprof.png",
    texto: "#F4F1EA",
    suave: "#D5DCE6",
    destaque: "#E3C77D",
    linha: "#D9B866",
    assinatura: "rgba(220,230,242,0.7)",
  },
  areia: {
    fundo: "/certificado/fundo-areia.jpg",
    logo: "/logo-tuprof-claro.png",
    texto: "#3B2A20",
    suave: "#3B2A20",
    destaque: "#3B2A20",
    linha: "#B8892E",
    assinatura: "rgba(59,42,32,0.75)",
  },
} as const;

const serif = "'Noto Serif', 'DejaVu Serif', Georgia, 'Times New Roman', serif";

export default function CertificadoArte({
  c,
  verificacao,
  variante,
  lingua = "pt",
}: {
  c: Certificado;
  verificacao: string;
  variante?: VarianteCertificado;
  lingua?: LinguaCertificado;
}) {
  const k = CORES[variante ?? varianteDo(c)];
  const en = lingua === "en";
  const quando = en ? periodoEn(c.inicio, c.fim) : periodo(c.inicio, c.fim);
  const portal = ehConclusaoPortal(c);
  const portalParticipacao = !portal && ehPortal(c.titulo);
  const idiomaPortal = idiomaDoPortal(c.titulo);
  const ingles = idiomaPortal === "inglês";
  const travessia = c.travessia?.trim() || null;
  // «De conclusão · O Portal · Inglês» (o nome do programa entra no subtítulo dos Portais)
  const subtitulo = en
    ? `${c.tipo === "participacao" ? "Of participation" : "Of completion"}${ehPortal(c.titulo) ? ` · ${tituloEn(c.titulo)}` : ""}`
    : tituloDoTipo(c.tipo).replace(/^Certificado\s+/i, "") + (ehPortal(c.titulo) ? ` · ${c.titulo}` : "");
  const horas = c.carga_horaria
    ? en
      ? `${c.carga_horaria} ${c.carga_horaria === 1 ? "hour" : "hours"}`
      : `${c.carga_horaria} ${c.carga_horaria === 1 ? "hora" : "horas"}`
    : null;
  const centro = { position: "absolute" as const, left: 0, right: 0, textAlign: "center" as const };

  return (
    <div className="certificado-caixa" style={{ containerType: "inline-size", width: "100%", maxWidth: 1123 }}>
      <div
        style={{
          position: "relative",
          aspectRatio: "1600 / 1131",
          overflow: "hidden",
          fontFamily: "'Arimo', 'Helvetica Neue', Helvetica, Arial, sans-serif",
          color: k.texto,
          backgroundImage: `url(${k.fundo})`,
          backgroundSize: "100% 100%",
          WebkitPrintColorAdjust: "exact",
          printColorAdjust: "exact",
        }}
      >
        {/* eslint-disable-next-line @next/next/no-img-element */}
        <img src={k.logo} alt="Tu Prof" style={{ position: "absolute", top: u(104), left: "50%", transform: "translateX(-50%)", width: u(340), height: "auto" }} />

        <div style={{ ...centro, top: u(212), fontFamily: serif, fontSize: u(46), lineHeight: 1.2, letterSpacing: "0.02em" }}>{en ? "CERTIFICATE" : "CERTIFICADO"}</div>
        <div style={{ ...centro, top: u(290), fontSize: u(15), fontWeight: 700, letterSpacing: "0.34em", textTransform: "uppercase", color: k.destaque }}>
          {subtitulo}
        </div>
        <div style={{ position: "absolute", top: u(330), left: "50%", transform: "translateX(-50%)", width: u(145), height: u(3), background: k.linha }} />

        <div style={{ ...centro, top: u(358), fontSize: u(19), color: k.suave }}>{en ? "This is to certify that" : "Certificamos que"}</div>
        <div style={{ ...centro, top: u(400), padding: `0 ${u(120)}`, fontFamily: serif, fontSize: u(54), fontWeight: 700, lineHeight: 1.15 }}>
          {c.nome_impresso}
        </div>
        <div style={{ position: "absolute", top: u(484), left: "50%", transform: "translateX(-50%)", width: u(205), height: u(4), background: k.linha }} />

        {portal && ingles ? (
          <p style={{ ...centro, top: u(530), margin: "0 auto", width: u(900), fontSize: u(20.5), lineHeight: 1.6, color: k.suave }}>
            {en ? (
              <>
                has completed {tituloEn(c.titulo)}, Tu Prof&apos;s programme in professional and international communication
                {quando ? `, ${quando}` : ""}, comprising 38 workplace situations, four live milestones and The Crossing
                {travessia ? (
                  <>
                    : <span style={{ color: k.texto }}>«{travessia}»</span>.
                  </>
                ) : (
                  "."
                )}
                {horas ? ` Total workload: ${horas}.` : ""}
              </>
            ) : (
              <>
                concluiu {c.titulo}, programa de comunicação profissional e internacional da Tu Prof{quando ? `, ${quando}` : ""}, com 38 situações de
                trabalho, quatro ritos ao vivo e o Crossing
                {travessia ? (
                  <>
                    : <span style={{ color: k.texto }}>«{travessia}»</span>.
                  </>
                ) : (
                  "."
                )}
                {horas ? ` Carga horária: ${horas}.` : ""}
              </>
            )}
          </p>
        ) : portal ? (
          <p style={{ ...centro, top: u(530), margin: "0 auto", width: u(900), fontSize: u(20.5), lineHeight: 1.6, color: k.suave }}>
            concluiu {c.titulo}, programa de comunicação profissional em {idiomaPortal} da Tu Prof
            {quando ? `, ${quando}` : ""}
            {horas ? `, com carga horária total de ${horas}` : ""}. Ao longo de 38 situações de trabalho e quatro ritos de passagem
            {travessia ? (
              <>
                , conduziu em {idiomaPortal} a sua Travessia Final: <span style={{ color: k.texto }}>«{travessia}»</span>.
              </>
            ) : (
              "."
            )}
          </p>
        ) : portalParticipacao ? (
          <p style={{ ...centro, top: u(542), margin: "0 auto", width: u(860), fontSize: u(20.5), lineHeight: 1.6, color: k.suave }}>
            {en ? (
              <>
                took part in {tituloEn(c.titulo)}, Tu Prof&apos;s programme in professional and international communication
                {c.escopo ? `, completing ${c.escopo}` : ""}
                {quando ? `, ${quando}` : ""}.
              </>
            ) : (
              <>
                participou do programa {c.titulo}, de comunicação profissional {ingles ? "e internacional" : `em ${idiomaPortal}`}, da Tu Prof
                {c.escopo ? `, cursando ${c.escopo}` : ""}
                {quando ? `, ${quando}` : ""}.
              </>
            )}
          </p>
        ) : (
        <p style={{ ...centro, top: u(542), margin: "0 auto", width: u(860), fontSize: u(20.5), lineHeight: 1.6, color: k.suave }}>
          {c.tipo === "participacao" ? "participou do " : "concluiu "}
          {c.titulo}
          {c.tipo === "participacao" ? (c.empresa ? `, oferecido pela Tu Prof à equipe da ${c.empresa}` : ", oferecido pela Tu Prof") : " na Tu Prof"}
          {quando ? `, ${quando}` : ""}
          {c.carga_horaria ? `, com carga horária total de ${c.carga_horaria} ${c.carga_horaria === 1 ? "hora" : "horas"}` : ""}.
        </p>
        )}

        <div style={{ position: "absolute", left: u(213), top: u(890), width: u(400) }}>
          <div style={{ height: 1, background: k.assinatura }} />
          <div style={{ marginTop: u(12), fontSize: u(19), fontWeight: 700, letterSpacing: "0.01em" }}>Tuanne Mercedes</div>
          <div style={{ marginTop: u(4), fontSize: u(15.5), color: k.suave }}>{en ? "Founder and Head of Learning" : "Fundadora e coordenadora pedagógica"}</div>
        </div>

        <div style={{ position: "absolute", right: u(214), top: u(906), width: u(560), textAlign: "right", fontSize: u(16), lineHeight: 1.75, color: k.suave }}>
          <div>{en ? `Issued on ${dataExtensoEn(c.emitido_em)}` : `Emitido em ${dataExtenso(c.emitido_em)}`}</div>
          <div style={{ fontWeight: 700, color: k.destaque === k.texto ? k.texto : "#E3C77D" }}>tuprof.com.br</div>
          {/* Endereço longo quebra à direita, sem invadir o selo no centro. */}
          <div style={{ fontSize: u(11.5), lineHeight: 1.5, opacity: 0.75, overflowWrap: "anywhere" }}>
            {en ? "Code" : "Código"} {c.codigo} · {en ? "verify at" : "verifique em"} {verificacao.replace(/^https?:\/\//, "")}
          </div>
        </div>
      </div>
    </div>
  );
}

// Verso do certificado de conclusão do Portal: mesma arte de fundo, competências
// desenvolvidas em quatro blocos. O selo de cera fica no centro, embaixo, na imagem
// (cerca de 720–880 px na horizontal e 855–1015 px na vertical): nenhum texto ali.
const BLOCOS_ESPANHOL = [
  ["I", "Expressar", "Apresentar-se, falar do próprio trabalho e da empresa, acompanhar reuniões, pedir esclarecimentos, dar updates e intervir com naturalidade."],
  ["II", "Conectar", "Opinar e discordar com cortesia, conduzir videochamadas e ligações, atender e reconquistar clientes, escrever e-mails e mensagens profissionais."],
  ["III", "Posicionar", "Estruturar apresentações, apresentar dados e projetos, defender propostas, responder objeções, negociar prazos e preços, dar e receber feedback."],
  ["IV", "Atuar", "Liderar reuniões, alinhar equipes de outros países, conduzir negociações com várias partes, entrevistas, networking, más notícias e conversas difíceis."],
] as const;

// O Portal · Inglês (Documento 4): Express, Connect, Position e Act.
const BLOCOS_INGLES = {
  pt: [
    ["I", "Express", "Apresentar-se e apresentar o próprio trabalho; atualizar o status; pedir e oferecer ajuda; small talk profissional."],
    ["II", "Connect", "Ler o interlocutor de outras culturas; e-mails e mensagens claros; atender queixas; fazer follow-up e networking."],
    ["III", "Position", "Apresentar resultados e recomendações; responder a perguntas difíceis; negociar; dar e receber feedback."],
    ["IV", "Act", "Conduzir reuniões; alinhar times em outros países; construir consenso; entrevistas; marca pessoal; conversas difíceis."],
  ],
  en: [
    ["I", "Express", "Introducing oneself and one's work; giving status updates; asking for and offering help; professional small talk."],
    ["II", "Connect", "Reading counterparts from other cultures; clear emails and messages; handling complaints; follow-up and networking."],
    ["III", "Position", "Presenting results and recommendations; answering difficult questions; negotiating; giving and receiving feedback."],
    ["IV", "Act", "Leading meetings; aligning teams across countries; building consensus; interviews; personal brand; difficult conversations."],
  ],
} as const;

export function CertificadoVerso({ c, verificacao, lingua = "pt" }: { c: Certificado; verificacao: string; lingua?: LinguaCertificado }) {
  const k = CORES.marinho;
  const en = lingua === "en";
  const ingles = idiomaDoPortal(c.titulo) === "inglês";
  const blocos = ingles ? BLOCOS_INGLES[en ? "en" : "pt"] : BLOCOS_ESPANHOL;
  const titulo = en ? `${tituloEn(c.titulo)} · Skills developed` : `${c.titulo} · Competências desenvolvidas`;
  const ritos = ingles ? "First Voice · Milestone II · Milestone III · The Crossing" : "Primeira Voz · Marco II · Marco III · Travessia Final";
  const centro = { position: "absolute" as const, left: 0, right: 0, textAlign: "center" as const };
  return (
    <div className="certificado-caixa certificado-verso" style={{ containerType: "inline-size", width: "100%", maxWidth: 1123 }}>
      <div
        style={{
          position: "relative",
          aspectRatio: "1600 / 1131",
          overflow: "hidden",
          fontFamily: "'Arimo', 'Helvetica Neue', Helvetica, Arial, sans-serif",
          color: k.texto,
          backgroundImage: `url(${k.fundo})`,
          backgroundSize: "100% 100%",
          WebkitPrintColorAdjust: "exact",
          printColorAdjust: "exact",
        }}
      >
        {/* eslint-disable-next-line @next/next/no-img-element */}
        <img src={k.logo} alt="Tu Prof" style={{ position: "absolute", top: u(100), left: "50%", transform: "translateX(-50%)", width: u(220), height: "auto" }} />
        <div style={{ ...centro, top: u(196), fontSize: u(17), fontWeight: 700, letterSpacing: "0.3em", textTransform: "uppercase", color: k.destaque }}>
          {titulo}
        </div>
        <div style={{ position: "absolute", top: u(236), left: "50%", transform: "translateX(-50%)", width: u(145), height: u(3), background: k.linha }} />

        <div
          style={{
            position: "absolute",
            top: u(290),
            left: u(230),
            right: u(230),
            display: "grid",
            gridTemplateColumns: "1fr 1fr",
            columnGap: u(80),
            rowGap: u(44),
          }}
        >
          {blocos.map(([n, nome, texto]) => (
            <div key={n}>
              <div style={{ fontFamily: serif, fontSize: u(27), fontWeight: 700, color: k.destaque, lineHeight: 1.2 }}>
                {n} · {nome}
              </div>
              <div style={{ marginTop: u(10), fontSize: u(17.5), lineHeight: 1.55, color: k.suave }}>{texto}</div>
            </div>
          ))}
        </div>

        <div style={{ ...centro, top: u(690), fontSize: u(17), lineHeight: 1.7, color: k.suave }}>
          <div>
            <span style={{ fontWeight: 700, color: k.texto }}>{en ? "Milestones completed:" : "Ritos concluídos:"}</span> {ritos}
          </div>
          <div>
            {en
              ? "Continuous assessment in five dimensions: confidence, structure, clarity, impact and technique"
              : "Avaliação contínua em cinco dimensões: confiança, estrutura, clareza, impacto e técnica"}
          </div>
        </div>

        <div style={{ position: "absolute", right: u(214), top: u(950), width: u(560), textAlign: "right", fontSize: u(11.5), lineHeight: 1.5, color: k.suave, opacity: 0.75, overflowWrap: "anywhere" }}>
          {en ? "Code" : "Código"} {c.codigo} · {en ? "verify at" : "verifique em"} {verificacao.replace(/^https?:\/\//, "")}
        </div>
      </div>
    </div>
  );
}
