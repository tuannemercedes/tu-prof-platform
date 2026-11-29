// Foto da pessoa ou, sem foto, as iniciais num círculo azul.
export default function Avatar({ nome, foto, tamanho = 40, className = "" }: { nome: string; foto?: string | null; tamanho?: number; className?: string }) {
  const iniciais =
    nome
      .split(" ")
      .filter(Boolean)
      .slice(0, 2)
      .map((p) => p[0]?.toUpperCase())
      .join("") || "TP";
  const estilo = { width: tamanho, height: tamanho, fontSize: Math.round(tamanho * 0.38) };
  if (foto) {
    // eslint-disable-next-line @next/next/no-img-element
    return <img src={foto} alt={nome} style={estilo} className={`rounded-full object-cover shrink-0 ${className}`} />;
  }
  return (
    <span
      aria-hidden="true"
      style={estilo}
      className={`rounded-full shrink-0 bg-[var(--navy)] text-[var(--gold-light)] font-serif font-semibold flex items-center justify-center ${className}`}
    >
      {iniciais}
    </span>
  );
}
