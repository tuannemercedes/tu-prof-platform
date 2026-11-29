import Link from "next/link";

// Abas de Configurações (fundadora). "Minha conta" fica fora da área de gestão para os professores também usarem.
const ABAS = [
  { v: "conta", r: "Minha conta", href: "/admin/conta" },
  { v: "escola", r: "Escola", href: "/admin/configuracoes?aba=escola" },
  { v: "equipe", r: "Equipe", href: "/admin/configuracoes?aba=equipe" },
  { v: "avisos", r: "Avisos", href: "/admin/configuracoes?aba=avisos" },
  { v: "ferramentas", r: "Ferramentas", href: "/admin/configuracoes?aba=ferramentas" },
];

export default function AbasConfig({ atual }: { atual: string }) {
  return (
    <nav aria-label="Seções das configurações" className="flex gap-1.5 overflow-x-auto border-b border-[var(--border)]">
      {ABAS.map((a) => (
        <Link
          key={a.v}
          href={a.href}
          aria-current={atual === a.v ? "page" : undefined}
          className={`px-3.5 h-11 flex items-center whitespace-nowrap text-[15px] border-b-2 -mb-px ${
            atual === a.v ? "border-[var(--gold)] font-semibold" : "border-transparent text-[var(--text-secondary)]"
          }`}
        >
          {a.r}
        </Link>
      ))}
    </nav>
  );
}
