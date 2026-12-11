"use server";

import { abertoNoPortal, getAcessoPortal } from "@/lib/portal-acesso";
import { createClient } from "@/lib/supabase/server";

export type ResultadoBusca = {
  id: string;
  titulo: string;
  tipo: string;
  materiaId: string;
  materiaTitulo: string;
};

export async function buscarMateriais(termo: string): Promise<ResultadoBusca[]> {
  if (!termo.trim()) return [];

  const supabase = await createClient();
  const { data } = await supabase
    .from("materiais")
    .select("id, titulo, tipo, materia_id, materias(titulo)")
    .ilike("titulo", `%${termo.trim()}%`)
    .order("titulo")
    .limit(20);

  const { data: auth } = await supabase.auth.getUser();
  const acesso = auth.user ? await getAcessoPortal(supabase, auth.user.id) : null;
  return (data ?? []).filter((m) => abertoNoPortal(acesso, m.id)).map((m) => ({
    id: m.id,
    titulo: m.titulo,
    tipo: m.tipo,
    materiaId: m.materia_id,
    materiaTitulo: (m.materias as unknown as { titulo: string } | null)?.titulo ?? "",
  }));
}
