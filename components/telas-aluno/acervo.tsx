import ListaRoja from "@/components/lista-roja";
import Phrasebank from "@/components/phrasebank";
import { todas } from "@/lib/paginar";
import { getAcessoPortal } from "@/lib/portal-acesso";
import { createClient } from "@/lib/supabase/server";
import { doIdioma, TEXTOS_IDIOMA } from "@/lib/idioma";
import { getLiberados, liberado, rota, type Visao } from "@/lib/visao";
import { getGlossarioAcessoParaAluno } from "@/lib/glossario";
import { pastasDoGlossario } from "@/lib/glossario-pastas";
import { capaDoItem, TIPO_ROTULO, urlCapa } from "@/lib/capas";
import AcervoGaleria, { type ItemAcervo } from "@/components/acervo-galeria";

type Row = {
  id: string;
  titulo: string;
  tipo: string;
  url: string | null;
  capa_url: string | null;
  capa_path: string | null;
  idioma: string;
  materia_id: string;
  materias: { titulo: string; categoria: string } | null;
};

// A lista roja aparece no Acervo de quem já tem o Módulo 9 do Espanhol Chave aberto.
async function dadosListaRoja(supabase: Awaited<ReturnType<typeof createClient>>, v: Visao, lib: Awaited<ReturnType<typeof getLiberados>>) {
  const { data: m9 } = await supabase.from("materias").select("id, materiais(id)").eq("titulo", "Módulo 9 · Precisão").maybeSingle();
  const ids = ((m9?.materiais ?? []) as { id: string }[]).map((x) => x.id);
  if (!m9 || !ids.some((id) => liberado(lib, id))) return null;
  const acesso = await getAcessoPortal(supabase, v.alunoId);
  if (acesso?.modulos.has(m9.id)) return null;
  const { data } = await supabase.from("lista_roja").select("id, erro, correcao").eq("aluno_id", v.alunoId).order("created_at");
  return data ?? [];
}

// O Phrasebank aparece no Acervo de inglês de quem tem o O Portal · Inglês (algum conteúdo dele liberado).
async function dadosPhrasebank(supabase: Awaited<ReturnType<typeof createClient>>, v: Visao, lib: Awaited<ReturnType<typeof getLiberados>>) {
  const { data: portal } = await supabase.from("turmas").select("id, programa_materias(materia_id)").eq("nome", "O Portal · Inglês").maybeSingle();
  const mats = ((portal?.programa_materias ?? []) as { materia_id: string }[]).map((x) => x.materia_id);
  if (!mats.length) return null;
  const { data: itens } = await supabase.from("materiais").select("id").in("materia_id", mats).limit(400);
  if (!(itens ?? []).some((x) => liberado(lib, x.id))) return null;
  const { data } = await supabase.from("phrasebank_favoritos").select("chave").eq("aluno_id", v.alunoId);
  return (data ?? []).map((x) => x.chave as string);
}

export default async function TelaAcervo({ v, aba }: { v: Visao; aba?: string }) {
  const supabase = await createClient();
  const idioma = v.idioma;
  const lib = await getLiberados(supabase, v);
  const temGlossario = !v.previa || (await getGlossarioAcessoParaAluno(supabase, v.alunoId));

  const [{ data: materiais }, { data: termos }] = await Promise.all([
    todas((de, ate) =>
      supabase
        .from("materiais")
        .select("id, titulo, tipo, url, capa_url, capa_path, idioma, materia_id, materias(titulo, categoria)")
        .order("ordem")
        .order("id")
        .range(de, ate),
    ),
    supabase.from("glossario_termos").select("id, termo, definicao, exemplo, idioma, aluno_id, categoria").order("termo"),
  ]);

  const itens: ItemAcervo[] = [];
  ((materiais ?? []) as unknown as Row[]).forEach((m) => {
    const cat = m.materias?.categoria;
    if (cat !== "fia" && cat !== "biblioteca") return;
    if (!doIdioma(m.idioma, idioma) || !liberado(lib, m.id)) return;
    itens.push({
      id: m.id,
      area: cat,
      tipo: m.tipo,
      tag: TIPO_ROTULO[m.tipo] ?? "Item",
      titulo: m.titulo,
      colecao: m.materias?.titulo ?? "",
      capa: capaDoItem({
        url: m.url,
        capa_url: m.capa_url,
        capa_publica: urlCapa(supabase, m.capa_path),
      }),
      href: rota(v, `/materias/${m.materia_id}`, `#material-${m.id}`),
    });
  });
  const termosVisiveis = (termos ?? []).filter(
    (t) =>
      doIdioma(t.idioma, idioma) &&
      (!v.previa || (t.aluno_id ? t.aluno_id === v.alunoId : temGlossario))
  );
  // Cada tema do glossário vira uma "pasta" na galeria.
  pastasDoGlossario(termosVisiveis).forEach((p) => {
    itens.push({
      id: p.nome,
      area: "biblioteca",
      tipo: "glossario",
      tag: "Glossário",
      titulo: p.nome,
      colecao: idioma === "ingles" ? "Em inglês" : "Em espanhol",
      quantidade: p.termos.length,
      busca: p.termos.map((t) => `${t.termo} ${t.definicao ?? ""}`).join(" "),
      capa: null,
      href: rota(v, "/glossario", "", { tema: p.nome }),
    });
  });

  const listaRoja = idioma === "espanhol" ? await dadosListaRoja(supabase, v, lib) : null;
  const phrasebank = idioma === "ingles" ? await dadosPhrasebank(supabase, v, lib) : null;
  const extra = listaRoja
    ? { label: "Lista roja", sub: "Revisar: os erros que ainda delatam o português", conteudo: <ListaRoja proprios={listaRoja} readOnly={v.previa} /> }
    : phrasebank
      ? { label: "Phrasebank", sub: "As escadas do Portal, com áudio, e as frases que você marcou como suas", conteudo: <Phrasebank favoritas={phrasebank} readOnly={v.previa} /> }
      : null;

  return (
    <div>
      <div className="space-y-1.5 mb-5">
        <p className="m-0 text-xs font-semibold uppercase tracking-[0.1em] text-[var(--gold-text)]">Acervo</p>
        <h1 className="m-0 font-serif font-semibold text-[34px] leading-[1.05]">
          {TEXTOS_IDIOMA[idioma].foraDaAula}
        </h1>
      </div>
      <AcervoGaleria
        itens={itens}
        abaInicial={aba === "biblioteca" ? "biblioteca" : (aba === "lista-roja" || aba === "phrasebank") && extra ? "extra" : "fia"}
        extra={extra}
      />
    </div>
  );
}
