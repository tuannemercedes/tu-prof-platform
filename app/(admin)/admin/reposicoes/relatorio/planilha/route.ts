import { NextResponse } from "next/server";
import { createClient } from "@/lib/supabase/server";
import { getProfile } from "@/lib/dal";
import { getRelatorioProfessores, mesAtualBR, mesValidoRel } from "@/lib/relatorio-professores";

// Planilha (CSV, abre no Excel e no Google Planilhas) do relatório mensal dos professores.
export async function GET(req: Request) {
  const eu = await getProfile();
  if (!eu || eu.role !== "admin") return new NextResponse("Sem acesso.", { status: 403 });
  const mes = mesValidoRel(new URL(req.url).searchParams.get("mes")) ?? mesAtualBR();
  const { linhas } = await getRelatorioProfessores(await createClient(), mes);
  const num = (v: number | null) => (v === null ? "" : v.toFixed(2).replace(".", ","));
  const cab = ["Professor", "Aulas dadas", "Reposições dadas", "Perdidas pelo aluno (pagas)", "Canceladas pelo professor", "Avisos no prazo", "A registrar", "Horas pagas", "Valor/hora", "A pagar"];
  const esc = (s: string) => (/[;"\n]/.test(s) ? `"${s.replace(/"/g, '""')}"` : s);
  const csv = [cab, ...linhas.map((l) => [l.nome, l.dadas, l.reposicoes, l.perdidas, l.canceladasProfessor, l.semPagamento, l.aRegistrar, num(l.minutosPagos / 60), num(l.valorHora), num(l.valor)])]
    .map((r) => r.map((x) => esc(String(x))).join(";"))
    .join("\r\n");
  return new NextResponse("﻿" + csv, {
    headers: { "content-type": "text/csv; charset=utf-8", "content-disposition": `attachment; filename="professores-${mes}.csv"` },
  });
}
