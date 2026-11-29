import { notFound } from "next/navigation";
import { TelaClubeFicha } from "@/components/telas-aluno/clube";
import { createClient } from "@/lib/supabase/server";
import { visaoPrevia } from "@/lib/visao";

export default async function Previa({ params, searchParams }: { params: Promise<{ id: string; temaId: string }>; searchParams: Promise<{ idioma?: string }> }) {
  const [{ id, temaId }, { idioma }] = await Promise.all([params, searchParams]);
  const v = await visaoPrevia(await createClient(), id, idioma);
  if (!v) notFound();
  return <TelaClubeFicha v={v} id={temaId} />;
}
