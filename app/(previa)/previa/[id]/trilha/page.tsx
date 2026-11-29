import { notFound } from "next/navigation";
import TelaTrilha from "@/components/telas-aluno/trilha";
import { createClient } from "@/lib/supabase/server";
import { visaoPrevia } from "@/lib/visao";

export default async function Previa({ params, searchParams }: { params: Promise<{ id: string }>; searchParams: Promise<{ idioma?: string; programa?: string }> }) {
  const [{ id }, { idioma, programa }] = await Promise.all([params, searchParams]);
  const v = await visaoPrevia(await createClient(), id, idioma);
  if (!v) notFound();
  return <TelaTrilha v={v} programa={programa} />;
}
