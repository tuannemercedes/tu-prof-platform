import { NextResponse } from "next/server";
import { createClient } from "@/lib/supabase/server";

// LGPD: cópia dos dados da própria pessoa, em JSON.
export async function GET() {
  const supabase = await createClient();
  const {
    data: { user },
  } = await supabase.auth.getUser();
  if (!user) return new NextResponse("Faça login.", { status: 401 });
  const id = user.id;
  const [perfil, privado, programas, aulas, tarefas, missoes, glossario] = await Promise.all([
    supabase.from("profiles").select("nome, apelido, email, objetivo, plano_nome, horario, fuso, created_at").eq("id", id).maybeSingle(),
    supabase.from("aluno_privado").select("telefone, cidade, empresa, cargo, linkedin, aniversario").eq("aluno_id", id).maybeSingle(),
    supabase.from("turma_membros").select("turmas(nome, idioma)").eq("aluno_id", id),
    supabase.from("aulas").select("data, tema, resumo, status, idioma").eq("aluno_id", id).order("data"),
    supabase.from("tarefas").select("*").eq("aluno_id", id),
    supabase.from("missao_entregas").select("*").eq("aluno_id", id),
    supabase.from("glossario_alunos").select("*").eq("aluno_id", id),
  ]);
  const corpo = {
    gerado_em: new Date().toISOString(),
    perfil: perfil.data,
    dados_pessoais: privado.data,
    programas: programas.data,
    aulas: aulas.data,
    tarefas: tarefas.data,
    missoes: missoes.data,
    glossario: glossario.data,
  };
  return new NextResponse(JSON.stringify(corpo, null, 2), {
    headers: {
      "Content-Type": "application/json; charset=utf-8",
      "Content-Disposition": 'attachment; filename="meus-dados-tu-prof.json"',
    },
  });
}
