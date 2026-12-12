import FRASES from "@/lib/phrasebank-portal-ingles.json";

// Frases do Phrasebank Tu Prof (O Portal · Inglês), pela chave guardada no banco.
type Frase = { k: string; ex: string; f: string; n: string; sem: string; cap: string };
const POR_CHAVE = new Map((FRASES as Frase[]).map((x) => [x.k, x]));

export const fraseDoPhrasebank = (chave: string | null | undefined) => (chave ? (POR_CHAVE.get(chave)?.ex ?? null) : null);
export const dadosDaFrase = (chave: string | null | undefined) => (chave ? (POR_CHAVE.get(chave) ?? null) : null);
