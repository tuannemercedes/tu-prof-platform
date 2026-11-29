import { notFound } from "next/navigation";
import { TelaFicha } from "@/components/telas-aluno/fichas";
import { createClient } from "@/lib/supabase/server";
import { visaoPrevia } from "@/lib/visao";

export default async function Previa({ params, searchParams }: { params: Promise<{ id: string; fichaId: string }>; searchParams: Promise<{ idioma?: string }> }) {
  const [{ id, fichaId }, { idioma }] = await Promise.all([params, searchParams]);
  const v = await visaoPrevia(await createClient(), id, idioma);
  if (!v) notFound();
  return <TelaFicha v={v} id={fichaId} />;
}
