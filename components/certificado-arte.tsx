import { periodo, tituloDoTipo, dataExtenso, type Certificado } from "@/lib/certificados";

// A arte do certificado no padrão oficial Tu Prof (o mesmo da Sensorama):
// fundo com o mapa iluminado, moldura dourada dupla e selo de cera já na imagem;
// logo original, textos e assinatura por cima. Medidas relativas à largura
// (desenho de 1600 px), então cabe no celular e sai em A4 deitado no PDF.
// Espanhol Chave usa a versão areia; os demais, a azul-marinho.
const u = (px: number) => `${(px / 16).toFixed(3)}cqw`;

export type VarianteCertificado = "marinho" | "areia";

export const varianteDo = (c: Pick<Certificado, "titulo">): VarianteCertificado => (/espa(nh|ñ|n)ol\s+chave/i.test(c.titulo) ? "areia" : "marinho");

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
  const subtitulo = tituloDoTipo(c.tipo).replace(/^Certificado\s+/i, "");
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

        <p style={{ ...centro, top: u(542), margin: "0 auto", width: u(860), fontSize: u(20.5), lineHeight: 1.6, color: k.suave }}>
          {c.tipo === "participacao" ? "participou do " : "concluiu "}
          {c.titulo}
          {c.tipo === "participacao" ? (c.empresa ? `, oferecido pela Tu Prof à equipe da ${c.empresa}` : ", oferecido pela Tu Prof") : " na Tu Prof"}
          {quando ? `, ${quando}` : ""}
          {c.carga_horaria ? `, com carga horária total de ${c.carga_horaria} ${c.carga_horaria === 1 ? "hora" : "horas"}` : ""}.
        </p>

        <div style={{ position: "absolute", left: u(213), top: u(890), width: u(400) }}>
          <div style={{ height: 1, background: k.assinatura }} />
          <div style={{ marginTop: u(12), fontSize: u(19), fontWeight: 700, letterSpacing: "0.01em" }}>Tuanne Mercedes</div>
          <div style={{ marginTop: u(4), fontSize: u(15.5), color: k.suave }}>Fundadora e coordenadora pedagógica</div>
        </div>

        <div style={{ position: "absolute", right: u(214), top: u(906), textAlign: "right", fontSize: u(16), lineHeight: 1.75, color: k.suave }}>
          <div>Emitido em {dataExtenso(c.emitido_em)}</div>
          <div style={{ fontWeight: 700, color: k.destaque === k.texto ? k.texto : "#E3C77D" }}>tuprof.com.br</div>
          <div style={{ fontSize: u(11.5), opacity: 0.75 }}>
            Código {c.codigo} · verifique em {verificacao.replace(/^https?:\/\//, "")}
          </div>
        </div>
      </div>
    </div>
  );
}
