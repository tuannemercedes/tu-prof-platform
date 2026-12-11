// O Supabase devolve no máximo 1000 linhas por consulta. Com o Espanhol Chave, o Portal e o Inglês Chave,
// a tabela de materiais passou disso: estas consultas buscam em páginas para não perder itens.
// Use sempre com uma ordenação estável (termine o .order com "id").
// eslint-disable-next-line @typescript-eslint/no-explicit-any
export async function todas<T = any>(
  pagina: (de: number, ate: number) => PromiseLike<{ data: unknown[] | null; error: unknown }>,
  passo = 1000,
): Promise<{ data: T[] }> {
  const linhas: T[] = [];
  for (let de = 0; ; de += passo) {
    const { data, error } = await pagina(de, de + passo - 1);
    if (error) break;
    const lote = (data ?? []) as T[];
    linhas.push(...lote);
    if (lote.length < passo) break;
  }
  return { data: linhas };
}
