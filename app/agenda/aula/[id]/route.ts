import { NextResponse } from "next/server";
import { createClient } from "@/lib/supabase/server";

// Arquivo .ics de uma aula, para o aluno e o professor colocarem na própria agenda.
// Precisa estar logado (a RLS só mostra a aula a quem tem acesso a ela).
export async function GET(req: Request, { params }: { params: Promise<{ id: string }> }) {
  const { id } = await params;
  const supabase = await createClient();
  const { data: a } = await supabase.from("aulas").select("id, data, tema, duracao_min, status").eq("id", id).maybeSingle();
  if (!a?.data) return NextResponse.redirect(new URL("/login", req.url));
  const inicio = new Date(a.data);
  const fim = new Date(inicio.getTime() + (a.duracao_min ?? 60) * 60000);
  const f = (d: Date) => d.toISOString().replace(/[-:]/g, "").replace(/\.\d{3}/, "");
  const esc = (s: string) => s.replace(/[\;,]/g, (c) => `\\${c}`).replace(/\n/g, "\\n");
  const ics = [
    "BEGIN:VCALENDAR",
    "VERSION:2.0",
    "PRODID:-//Tu Prof//Plataforma//PT",
    "METHOD:PUBLISH",
    "BEGIN:VEVENT",
    `UID:aula-${a.id}@tuprof`,
    `DTSTAMP:${f(new Date())}`,
    `DTSTART:${f(inicio)}`,
    `DTEND:${f(fim)}`,
    `SUMMARY:${esc(`Tu Prof · ${a.tema}`)}`,
    a.status === "cancelada" ? "STATUS:CANCELLED" : "STATUS:CONFIRMED",
    "END:VEVENT",
    "END:VCALENDAR",
  ].join("\r\n");
  return new NextResponse(ics, { headers: { "content-type": "text/calendar; charset=utf-8", "content-disposition": `attachment; filename="aula-tu-prof.ics"` } });
}
