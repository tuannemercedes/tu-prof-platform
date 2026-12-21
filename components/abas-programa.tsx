import Link from "next/link";
import type { Aba } from "@/lib/abas-programa";

// Abas por programa + busca por nome. Tudo por link (?programa=&q=), sem JavaScript.
export default function AbasPrograma({ abas, atual, q, base }: { abas: Aba[]; atual: string; q: string; base: string }) {
  const link = (chave: string, comBusca = true) => {
    const p = new URLSearchParams();
    if (chave !== "todos") p.set("programa", chave);
    if (q && comBusca) p.set("q", q);
    const s = p.toString();
    return s ? `${base}?${s}` : base;
  };
  return (
    <div className="flex flex-col gap-3">
      <nav aria-label="Programas" className="flex flex-wrap gap-2">
        {abas.map((a) => (
          <Link
            key={a.chave}
            href={link(a.chave)}
            aria-current={a.chave === atual ? "page" : undefined}
            className={`h-9 px-3.5 rounded-full text-[13px] font-medium border inline-flex items-center gap-1.5 ${
              a.chave === atual
                ? "bg-[var(--accent)] text-[var(--accent-contrast)] border-[var(--accent)]"
                : "bg-[var(--surface)] border-[var(--border-strong)] hover:bg-[var(--surface-2)]"
            }`}
          >
            {a.nome}
            <span className={a.chave === atual ? "opacity-80" : "text-[var(--text-faint)]"}>{a.n}</span>
          </Link>
        ))}
      </nav>
      <form method="get" action={base} className="flex gap-2">
        {atual !== "todos" && <input type="hidden" name="programa" value={atual} />}
        <input
          name="q"
          defaultValue={q}
          placeholder="Buscar aluno pelo nome ou e-mail"
          aria-label="Buscar aluno"
          className="flex-1 h-10 rounded-[10px] border border-[var(--border-strong)] bg-[var(--surface)] px-3.5 text-sm"
        />
        <button type="submit" className="h-10 px-4 rounded-[10px] border border-[var(--border-strong)] text-sm font-medium hover:bg-[var(--surface-2)]">
          Buscar
        </button>
        {q && (
          <Link href={link(atual, false)} className="h-10 px-3 inline-flex items-center text-sm underline">
            Limpar
          </Link>
        )}
      </form>
    </div>
  );
}
