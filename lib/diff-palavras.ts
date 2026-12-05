// Compara a frase errada com a correta, palavra por palavra (LCS), para
// destacar no verso da carta só o que foi corrigido.
export type Trecho = { texto: string; mudou: boolean };

const normal = (p: string) =>
  p
    .toLowerCase()
    .normalize("NFC")
    .replace(/^[¿¡"“”'‘’(«]+|[.,;:!?"“”'‘’)»…]+$/g, "");

function tokens(frase: string) {
  // Mantém os espaços junto da palavra anterior para remontar a frase igual.
  return frase.match(/\S+\s*/g) ?? [];
}

export function diffPalavras(errada: string, correta: string): { errada: Trecho[]; correta: Trecho[] } {
  const a = tokens(errada);
  const b = tokens(correta);
  const na = a.map((t) => normal(t.trim()));
  const nb = b.map((t) => normal(t.trim()));
  const m = a.length;
  const n = b.length;
  const lcs: number[][] = Array.from({ length: m + 1 }, () => new Array(n + 1).fill(0));
  for (let i = m - 1; i >= 0; i--)
    for (let j = n - 1; j >= 0; j--) lcs[i][j] = na[i] === nb[j] ? lcs[i + 1][j + 1] + 1 : Math.max(lcs[i + 1][j], lcs[i][j + 1]);

  const mudouA = new Array(m).fill(true);
  const mudouB = new Array(n).fill(true);
  let i = 0;
  let j = 0;
  while (i < m && j < n) {
    if (na[i] === nb[j]) {
      mudouA[i++] = false;
      mudouB[j++] = false;
    } else if (lcs[i + 1][j] >= lcs[i][j + 1]) i++;
    else j++;
  }

  const juntar = (ts: string[], mudou: boolean[]): Trecho[] => {
    const out: Trecho[] = [];
    ts.forEach((t, k) => {
      const ultimo = out[out.length - 1];
      if (ultimo && ultimo.mudou === mudou[k]) ultimo.texto += t;
      else out.push({ texto: t, mudou: mudou[k] });
    });
    return out;
  };

  // Se quase tudo mudou (frases reescritas), não vale destacar: devolve sem marcas.
  const iguais = mudouB.filter((x) => !x).length;
  if (n && iguais / n < 0.3) return { errada: [{ texto: errada, mudou: false }], correta: [{ texto: correta, mudou: false }] };
  return { errada: juntar(a, mudouA), correta: juntar(b, mudouB) };
}
