"use server";

import { createClient } from "@/lib/supabase/server";

export async function marcarSeloVisto(seloId: string) {
  const supabase = await createClient();
  await supabase.rpc("marcar_selo_visto", { p_selo: seloId });
}
