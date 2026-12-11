import { periodo, tituloDoTipo, dataExtenso, ehConclusaoPortal, idiomaDoPortal, type Certificado } from "@/lib/certificados";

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

export default function CertificadoArte({ c, verificacao, variante }: { c: Certificado; verificacao: string; variante?: VarianteCertificado }) {
  const k = CORES[variante ?? varianteDo(c)];
  const quando = periodo(c.inicio, c.fim);
  const portal = ehConclusaoPortal(c);
  const idiomaPortal = idiomaDoPortal(c.titulo);
  const subtitulo = tituloDoTipo(c.tipo).replace(/^Certificado\s+/i, "") + (portal ? " · O Portal" : "");
  const horas = c.carga_horaria ? `${c.carga_horaria} ${c.carga_horaria === 1 ? "hora" : "horas"}` : null;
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

        <div style={{ ...centro, top: u(212), fontFamily: serif, fontSize: u(46), lineHeight: 1.2, letterSpacing: "0.02em" }}>CERTIFICADO</div>
        <div style={{ ...centro, top: u(290), fontSize: u(15), fontWeight: 700, letterSpacing: "0.34em", textTransform: "uppercase", color: k.destaque }}>
          {subtitulo}
        </div>
        <div style={{ position: "absolute", top: u(330), left: "50%", transform: "translateX(-50%)", width: u(145), height: u(3), background: k.linha }} />

        <div style={{ ...centro, top: u(358), fontSize: u(19), color: k.suave }}>Certificamos que</div>
        <div style={{ ...centro, top: u(400), padding: `0 ${u(120)}`, fontFamily: serif, fontSize: u(54), fontWeight: 700, lineHeight: 1.15 }}>
          {c.nome_impresso}
        </div>
        <div style={{ position: "absolute", top: u(484), left: "50%", transform: "translateX(-50%)", width: u(205), height: u(4), background: k.linha }} />

        {portal ? (
          <p style={{ ...centro, top: u(530), margin: "0 auto", width: u(900), fontSize: u(20.5), lineHeight: 1.6, color: k.suave }}>
            concluiu O Portal, programa de comunicação profissional em {idiomaPortal} da Tu Prof
            {quando ? `, ${quando}` : ""}
            {horas ? `, com carga horária total de ${horas}` : ""}. Ao longo de 38 situações de trabalho e quatro ritos de passagem
            {c.travessia?.trim() ? (
              <>
                , conduziu em {idiomaPortal} a sua Travessia Final: <span style={{ color: k.texto }}>«{c.travessia.trim()}»</span>.
              </>
            ) : (
              "."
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
          <div style={{ marginTop: u(4), fontSize: u(15.5), color: k.suave }}>Fundadora e coordenadora pedagógica</div>
        </div>

        <div style={{ position: "absolute", right: u(214), top: u(906), width: u(560), textAlign: "right", fontSize: u(16), lineHeight: 1.75, color: k.suave }}>
          <div>Emitido em {dataExtenso(c.emitido_em)}</div>
          <div style={{ fontWeight: 700, color: k.destaque === k.texto ? k.texto : "#E3C77D" }}>tuprof.com.br</div>
          {/* Endereço longo quebra à direita, sem invadir o selo no centro. */}
          <div style={{ fontSize: u(11.5), lineHeight: 1.5, opacity: 0.75, overflowWrap: "anywhere" }}>
            Código {c.codigo} · verifique em {verificacao.replace(/^https?:\/\//, "")}
          </div>
        </div>
      </div>
    </div>
  );
}

// Verso do certificado de conclusão do Portal: mesma arte de fundo, competências
// desenvolvidas em quatro blocos. O selo de cera fica no centro, embaixo, na imagem
// (cerca de 720–880 px na horizontal e 855–1015 px na vertical): nenhum texto ali.
const BLOCOS_PORTAL = [
  ["I", "Expressar", "Apresentar-se, falar do próprio trabalho e da empresa, acompanhar reuniões, pedir esclarecimentos, dar updates e intervir com naturalidade."],
  ["II", "Conectar", "Opinar e discordar com cortesia, conduzir videochamadas e ligações, atender e reconquistar clientes, escrever e-mails e mensagens profissionais."],
  ["III", "Posicionar", "Estruturar apresentações, apresentar dados e projetos, defender propostas, responder objeções, negociar prazos e preços, dar e receber feedback."],
  ["IV", "Atuar", "Liderar reuniões, alinhar equipes de outros países, conduzir negociações com várias partes, entrevistas, networking, más notícias e conversas difíceis."],
] as const;

export function CertificadoVerso({ c, verificacao }: { c: Certificado; verificacao: string }) {
  const k = CORES.marinho;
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
          O Portal · Competências desenvolvidas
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
          {BLOCOS_PORTAL.map(([n, nome, texto]) => (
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
            <span style={{ fontWeight: 700, color: k.texto }}>Ritos concluídos:</span> Primeira Voz · Marco II · Marco III · Travessia Final
          </div>
          <div>Avaliação contínua em cinco dimensões: confiança, estrutura, clareza, impacto e técnica</div>
        </div>

        <div style={{ position: "absolute", right: u(214), top: u(950), width: u(560), textAlign: "right", fontSize: u(11.5), lineHeight: 1.5, color: k.suave, opacity: 0.75, overflowWrap: "anywhere" }}>
          Código {c.codigo} · verifique em {verificacao.replace(/^https?:\/\//, "")}
        </div>
      </div>
    </div>
  );
}
