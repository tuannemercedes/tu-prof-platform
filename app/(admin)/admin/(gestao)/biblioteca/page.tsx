import Link from "next/link";
import { createClient } from "@/lib/supabase/server";
import { rotuloIdioma } from "@/lib/programas";
import { capaDoItem, TIPO_ROTULO, urlCapa } from "@/lib/capas";
import BibliotecaAdicionar from "@/components/biblioteca-adicionar";
import AcervoGaleria, { type ItemAcervo } from "@/components/acervo-galeria";
import ListaRoja from "@/components/lista-roja";
import { pastasDoGlossario } from "@/lib/glossario-pastas";
import { excluirItemBiblioteca } from "./actions";

type Row = {
  id: string;
  titulo: string;
  tipo: string;
  url: string | null;
  capa_url: string | null;
  capa_path: string | null;
  idioma: string;
  visivel_todos: boolean;
  materias: { titulo: string; categoria: string } | null;
  material_turmas: { turmas: { nome: string } | null }[];
  material_alunos: { profiles: { nome: string | null; email: string } | null }[];
};

export default async function AcervoEquipePage({
  searchParams,
}: {
  searchParams: Promise<{ area?: string; idioma?: string }>;
}) {
  const { area = "fia", idioma = "todos" } = await searchParams;
  const supabase = await createClient();
  const [{ data: itens }, { data: turmas }, { data: alunos }, { data: colecoes }, { data: glossario }] = await Promise.all([
    supabase
      .from("materiais")
      .select(
        "id, titulo, tipo, url, capa_url, capa_path, idioma, visivel_todos, materias!inner(titulo, categoria), material_turmas(turmas(nome)), material_alunos(profiles(nome, email))"
      )
      .in("materias.categoria", ["fia", "biblioteca"])
      .order("created_at", { ascending: false }),
    supabase.from("turmas").select("id, nome").order("ordem").order("nome"),
    supabase.from("profiles").select("id, nome, email").eq("role", "aluno").order("nome"),
    supabase.from("materias").select("id, titulo, categoria").in("categoria", ["fia", "biblioteca"]).order("ordem"),
    supabase.from("glossario_termos").select("id, termo, definicao, exemplo, categoria, idioma, aluno_id").is("aluno_id", null),
  ]);
  const termos = glossario?.length ?? 0;

  const doIdiomaEscolhido = (i: string | null) => idioma === "todos" || i === idioma || i === "espanhol_ingles";
  const lista = ((itens ?? []) as unknown as Row[]).filter(
    (r) => (r.materias?.categoria === "fia" || r.materias?.categoria === "biblioteca") && doIdiomaEscolhido(r.idioma)
  );

  const quemVe = (r: Row) => {
    if (r.visivel_todos) return "Todos os alunos";
    const partes = [
      ...r.material_turmas.map((t) => t.turmas?.nome).filter(Boolean),
      ...r.material_alunos.map((a) => (a.profiles ? `Só ${a.profiles.nome || a.profiles.email}` : null)).filter(Boolean),
    ];
    return partes.join(", ") || "Ninguém ainda";
  };

  // Mesma galeria do aluno, com quem vê e Excluir embaixo de cada item.
  const galeria: ItemAcervo[] = lista.map((r) => ({
    id: r.id,
    area: r.materias?.categoria === "fia" ? "fia" : "biblioteca",
    tipo: r.tipo,
    tag: TIPO_ROTULO[r.tipo] ?? "Item",
    titulo: r.titulo,
    colecao: `${rotuloIdioma(r.idioma)} · ${quemVe(r)}`,
    capa: capaDoItem({ url: r.url, capa_url: r.capa_url, capa_publica: urlCapa(supabase, r.capa_path) }),
    href: r.url ?? "#",
    externo: true,
    rodape: (
      <form action={excluirItemBiblioteca} className="px-0.5">
        <input type="hidden" name="id" value={r.id} />
        <button type="submit" className="text-xs text-[var(--text-faint)] hover:text-[var(--danger-text)]">
          Excluir
        </button>
      </form>
    ),
  }));
  // O glossário entra na Biblioteca como pastas por tema, como o aluno vê.
  pastasDoGlossario((glossario ?? []).filter((t) => doIdiomaEscolhido(t.idioma))).forEach((p) =>
    galeria.push({
      id: p.nome,
      area: "biblioteca",
      tipo: "glossario",
      tag: "Glossário",
      titulo: p.nome,
      colecao: "Todos os alunos com glossário",
      quantidade: p.termos.length,
      busca: p.termos.map((t) => `${t.termo} ${t.definicao ?? ""}`).join(" "),
      capa: null,
      href: "/admin/glossario",
    })
  );

  const link = (a: string, i: string) => `/admin/biblioteca?area=${a}&idioma=${i}`;
  const chip = (on: boolean) =>
    `h-10 px-4 rounded-full text-sm font-medium flex items-center border ${
      on ? "bg-[var(--accent)] text-[var(--accent-contrast)] border-[var(--accent)]" : "bg-[var(--surface)] border-[var(--border-strong)]"
    }`;

  return (
    <div className="flex flex-col gap-6">
      <div className="flex flex-col gap-1.5">
        <h1 className="m-0 font-serif font-semibold text-[40px] leading-[1.05]">Acervo</h1>
        <p className="m-0 text-[15px] text-[var(--text-secondary)]">
          FIA para praticar (séries, filmes, podcasts, playlists) e Biblioteca para estudar (leituras, PDFs, glossário).
          Para adicionar, é só colar o link.
        </p>
      </div>

      <BibliotecaAdicionar
        turmas={turmas ?? []}
        alunos={(alunos ?? []).map((a) => ({ id: a.id, nome: a.nome || a.email }))}
        colecoes={colecoes ?? []}
        idiomaInicial={idioma}
      />

      <section className="bg-[var(--surface)] border border-[var(--border)] rounded-[18px] p-[22px] flex flex-col gap-4">
        <div className="flex flex-wrap gap-3 justify-between items-center">
          <span className="text-[13px] text-[var(--text-secondary)]">Mostrar itens em:</span>
          <div className="flex gap-2">
            {[
              { v: "todos", l: "Todos os idiomas" },
              { v: "espanhol", l: "Espanhol" },
              { v: "ingles", l: "Inglês" },
            ].map((i) => (
              <Link key={i.v} href={link(area, i.v)} className={chip(idioma === i.v)}>
                {i.l}
              </Link>
            ))}
          </div>
        </div>

        {(
          <div className="flex flex-wrap gap-x-6 gap-y-1">
            <Link href="/admin/glossario" className="text-sm font-semibold text-[var(--gold-text)]">
              Editar o glossário ({termos} termos) →
            </Link>
            <Link href="/admin/cartas" className="text-sm font-semibold text-[var(--gold-text)]">
              Editar as Cartas (jogo dos alunos) →
            </Link>
          </div>
        )}

        <AcervoGaleria
          itens={galeria}
          abaInicial={area === "biblioteca" ? "biblioteca" : area === "lista-roja" && idioma !== "ingles" ? "extra" : "fia"}
          extra={
            idioma === "ingles"
              ? null
              : {
                  label: "Lista roja",
                  sub: "Revisar: os erros que ainda delatam o português",
                  conteudo: (
                    <ListaRoja
                      proprios={[]}
                      readOnly
                      nota="Visão da equipe: estes são os 10 itens da Valeria. Cada aluno vê a lista no Acervo a partir do Módulo 9 do Espanhol Chave e acrescenta os próprios erros, que ficam só na conta dele."
                    />
                  ),
                }
          }
        />
      </section>
    </div>
  );
}
