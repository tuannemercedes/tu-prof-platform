"use server";

import { revalidatePath } from "next/cache";
import { redirect } from "next/navigation";
import { createClient } from "@/lib/supabase/server";
import { createAdminClient } from "@/lib/supabase/admin";
import { generatePassword } from "@/lib/password";
import { requireAdmin } from "@/lib/dal";

// Corporate: empresas, contratos, grupos, participantes, aulas de grupo e presença.
// Tudo passa pela RLS (dados comerciais = só admin). Criar login usa a chave
// de serviço, então também exige admin.

const txt = (f: FormData, k: string) => {
  const v = String(f.get(k) ?? "").trim();
  return v || null;
};
const num = (f: FormData, k: string) => {
  const v = txt(f, k);
  if (!v) return null;
  const n = Number(v.replace(/\./g, "").replace(",", "."));
  return Number.isFinite(n) ? n : null;
};
// "2026-11-25T18:00" digitado no navegador = horário de Brasília (UTC-3)
const paraTimestamp = (local: string | null) => (local ? new Date(`${local}:00-03:00`).toISOString() : null);

function atualizar(empresaId?: string | null) {
  revalidatePath("/admin/empresas");
  if (empresaId) revalidatePath(`/admin/empresas/${empresaId}`);
  revalidatePath("/admin");
}

export async function criarEmpresa(formData: FormData) {
  await requireAdmin();
  const nome = txt(formData, "nome");
  if (!nome) return;
  const supabase = await createClient();
  const { data, error } = await supabase.from("empresas").insert({ nome }).select("id").single();
  if (error || !data) throw new Error("Não foi possível criar a empresa.");
  atualizar();
  redirect(`/admin/empresas/${data.id}`);
}

export async function salvarEmpresa(formData: FormData) {
  await requireAdmin();
  const id = String(formData.get("id"));
  const supabase = await createClient();
  const { error } = await supabase
    .from("empresas")
    .update({
      nome: txt(formData, "nome") ?? undefined,
      contato_nome: txt(formData, "contato_nome"),
      contato_email: txt(formData, "contato_email"),
      contato_telefone: txt(formData, "contato_telefone"),
      observacoes: txt(formData, "observacoes"),
    })
    .eq("id", id);
  if (error) throw new Error("Não foi possível salvar.");
  atualizar(id);
}

export async function salvarContrato(formData: FormData) {
  await requireAdmin();
  const empresaId = String(formData.get("empresa_id"));
  const id = txt(formData, "id");
  const dados = {
    empresa_id: empresaId,
    descricao: txt(formData, "descricao"),
    idioma: txt(formData, "idioma") ?? "espanhol",
    valor_mensal: num(formData, "valor_mensal"),
    max_acessos: num(formData, "max_acessos"),
    aulas_mes: num(formData, "aulas_mes"),
    inicio: txt(formData, "inicio"),
    fim: txt(formData, "fim"),
    observacoes: txt(formData, "observacoes"),
  };
  const supabase = await createClient();
  const { error } = id
    ? await supabase.from("contratos").update(dados).eq("id", id)
    : await supabase.from("contratos").insert(dados);
  if (error) throw new Error("Não foi possível salvar o contrato.");
  atualizar(empresaId);
}

export async function excluirContrato(formData: FormData) {
  await requireAdmin();
  const supabase = await createClient();
  await supabase.from("contratos").delete().eq("id", String(formData.get("id")));
  atualizar(String(formData.get("empresa_id")));
}

export async function criarGrupo(formData: FormData) {
  await requireAdmin();
  const empresaId = String(formData.get("empresa_id"));
  const nome = txt(formData, "nome");
  if (!nome) return;
  const supabase = await createClient();
  const { error } = await supabase
    .from("turmas")
    .insert({ nome, idioma: txt(formData, "idioma") ?? "espanhol", empresa_id: empresaId, professor_id: txt(formData, "professor_id") });
  if (error) throw new Error("Não foi possível criar o grupo.");
  atualizar(empresaId);
  revalidatePath("/admin/turmas");
}

export async function salvarGrupo(formData: FormData) {
  await requireAdmin();
  const supabase = await createClient();
  const { error } = await supabase
    .from("turmas")
    .update({
      nome: txt(formData, "nome") ?? undefined,
      idioma: txt(formData, "idioma") ?? undefined,
      professor_id: txt(formData, "professor_id"),
    })
    .eq("id", String(formData.get("id")));
  if (error) throw new Error("Não foi possível salvar o grupo.");
  atualizar(String(formData.get("empresa_id")));
}

type Linha = { nome: string | null; email: string };
function lerLinhas(texto: string): Linha[] {
  const linhas: Linha[] = [];
  texto.split(/\n/).forEach((bruta) => {
    const l = bruta.trim();
    if (!l) return;
    const email = l.match(/[^\s<>,;]+@[^\s<>,;]+\.[^\s<>,;]+/)?.[0]?.toLowerCase();
    if (!email) return;
    const nome = l.replace(email, "").replace(/[<>,;\t]/g, " ").replace(/\s+/g, " ").trim() || null;
    linhas.push({ nome, email });
  });
  return linhas;
}

export type ResultadoParticipante = { nome: string | null; email: string; senha: string | null; erro?: string };

export async function adicionarParticipantes(
  empresaId: string,
  turmaId: string,
  texto: string,
  boasVindas = true
): Promise<{ resultados: ResultadoParticipante[]; error?: string }> {
  await requireAdmin();
  const linhas = lerLinhas(texto);
  if (!linhas.length) return { resultados: [], error: "Não encontrei nenhum e-mail. Use uma pessoa por linha: Nome, e-mail" };

  const admin = createAdminClient();
  const supabase = await createClient();
  const resultados: ResultadoParticipante[] = [];
  let lista: { id: string; email?: string }[] | null = null;

  for (const { nome, email } of linhas) {
    const senha = generatePassword();
    const { data, error } = await admin.auth.admin.createUser({ email, password: senha, email_confirm: true });
    let id = data?.user?.id;
    let nova = true;
    if (error) {
      if (!error.message.toLowerCase().includes("already")) {
        resultados.push({ nome, email, senha: null, erro: error.message });
        continue;
      }
      nova = false;
      if (!lista) lista = (await admin.auth.admin.listUsers({ perPage: 1000 })).data?.users ?? [];
      id = lista.find((u) => u.email?.toLowerCase() === email)?.id;
    }
    if (!id) {
      resultados.push({ nome, email, senha: null, erro: "Não foi possível criar." });
      continue;
    }
    const { data: atual } = await supabase.from("profiles").select("role").eq("id", id).single();
    if (atual && atual.role !== "aluno") {
      resultados.push({ nome, email, senha: null, erro: "Esse e-mail é de alguém da equipe." });
      continue;
    }
    if (nome) await supabase.from("profiles").update({ nome }).eq("id", id);
    await supabase.from("turma_membros").upsert({ turma_id: turmaId, aluno_id: id });
    if (nova && boasVindas) {
      await supabase.from("profiles").update({ liberado_em: new Date().toISOString() }).eq("id", id);
      await supabase.from("avisos_fila").insert({ tipo: "boas_vindas", destinatario: id, dados: { senha } });
    }
    resultados.push({ nome, email, senha: nova ? senha : null });
  }

  atualizar(empresaId);
  revalidatePath("/admin/alunos");
  return { resultados };
}

export async function removerParticipante(formData: FormData) {
  await requireAdmin();
  const supabase = await createClient();
  await supabase
    .from("turma_membros")
    .delete()
    .eq("turma_id", String(formData.get("turma_id")))
    .eq("aluno_id", String(formData.get("aluno_id")));
  atualizar(String(formData.get("empresa_id")));
}

export async function agendarAulaGrupo(formData: FormData) {
  const profile = await requireAdmin();
  const turmaId = String(formData.get("turma_id"));
  const tema = txt(formData, "tema");
  const inicio = paraTimestamp(txt(formData, "data"));
  // Repetir toda semana no mesmo dia e horário (ex.: 4 semanas = o mês inteiro)
  const semanas = Math.min(Math.max(Number(formData.get("semanas") || 1), 1), 26);
  if (!tema || !inicio) return;
  const supabase = await createClient();
  const { data: turma } = await supabase.from("turmas").select("idioma, professor_id").eq("id", turmaId).single();
  const idioma = turma?.idioma === "espanhol" || turma?.idioma === "ingles" ? turma.idioma : null;
  const base = new Date(inicio).getTime();
  const linhas = Array.from({ length: semanas }, (_, i) => ({
    turma_id: turmaId,
    professor_id: turma?.professor_id ?? profile.id,
    data: new Date(base + i * 7 * 24 * 60 * 60 * 1000).toISOString(),
    tema: semanas > 1 ? `${tema}${i ? ` (${i + 1})` : ""}` : tema,
    idioma,
  }));
  const { error } = await supabase.from("aulas").insert(linhas);
  if (error) throw new Error("Não foi possível agendar.");
  atualizar(String(formData.get("empresa_id")));
}

export async function registrarAulaGrupo(formData: FormData) {
  await requireAdmin();
  const aulaId = String(formData.get("aula_id"));
  const turmaId = String(formData.get("turma_id"));
  const presentes = new Set(formData.getAll("presente").map(String));
  const supabase = await createClient();

  const { error } = await supabase
    .from("aulas")
    .update({ tema: txt(formData, "tema") ?? undefined, resumo: txt(formData, "resumo"), status: "realizada" })
    .eq("id", aulaId);
  if (error) throw new Error("Não foi possível salvar a aula.");

  const { data: membros } = await supabase.from("turma_membros").select("aluno_id").eq("turma_id", turmaId);
  await supabase.from("presencas").delete().eq("aula_id", aulaId);
  if (membros?.length) {
    await supabase
      .from("presencas")
      .insert(membros.map((m) => ({ aula_id: aulaId, aluno_id: m.aluno_id, presente: presentes.has(m.aluno_id) })));
  }
  atualizar(String(formData.get("empresa_id")));
}

export async function excluirAulaGrupo(formData: FormData) {
  await requireAdmin();
  const supabase = await createClient();
  await supabase.from("aulas").delete().eq("id", String(formData.get("aula_id")));
  atualizar(String(formData.get("empresa_id")));
}

// Excluir o grupo apaga as aulas e a presença dele. As contas das pessoas
// continuam existindo (aparecem em Pessoas), só saem do grupo.
export async function excluirGrupo(formData: FormData) {
  await requireAdmin();
  const supabase = await createClient();
  const { error } = await supabase
    .from("turmas")
    .delete()
    .eq("id", String(formData.get("id")))
    .not("empresa_id", "is", null);
  if (error) throw new Error("Não foi possível excluir o grupo.");
  atualizar(String(formData.get("empresa_id")));
  revalidatePath("/admin/turmas");
}

// Excluir a empresa apaga contratos, grupos, aulas e presença.
export async function excluirEmpresa(formData: FormData) {
  await requireAdmin();
  const id = String(formData.get("id"));
  const supabase = await createClient();
  await supabase.from("turmas").delete().eq("empresa_id", id);
  const { error } = await supabase.from("empresas").delete().eq("id", id);
  if (error) throw new Error("Não foi possível excluir a empresa.");
  atualizar();
  revalidatePath("/admin/turmas");
  redirect("/admin/empresas");
}

// Diagnóstico de entrada de um colaborador. As competências ficam num checkpoint
// "Diagnóstico de entrada", que é o ponto de partida da evolução no relatório do RH.
export async function salvarDiagnostico(formData: FormData) {
  const eu = await requireAdmin();
  const aluno_id = String(formData.get("aluno_id"));
  const empresa_id = String(formData.get("empresa_id"));
  const data = txt(formData, "data") ?? new Date().toISOString().slice(0, 10);
  const niveis: Record<string, number> = {};
  for (const [k, v] of formData.entries()) {
    if (k.startsWith("comp:") && v) niveis[k.slice(5)] = Number(v);
  }
  const supabase = await createClient();
  const { data: atual } = await supabase.from("diagnosticos").select("checkpoint_id").eq("aluno_id", aluno_id).maybeSingle();
  let checkpoint_id = atual?.checkpoint_id ?? null;
  if (Object.keys(niveis).length) {
    const cp = { aluno_id, data, titulo: "Diagnóstico de entrada", niveis, idioma: txt(formData, "idioma") ?? "espanhol", created_by: eu.id };
    if (checkpoint_id) await supabase.from("checkpoints").update(cp).eq("id", checkpoint_id);
    else checkpoint_id = (await supabase.from("checkpoints").insert(cp).select("id").single()).data?.id ?? null;
  }
  await supabase.from("diagnosticos").upsert({
    aluno_id,
    empresa_id,
    data,
    nivel: txt(formData, "nivel"),
    objetivo: txt(formData, "objetivo"),
    uso: txt(formData, "uso"),
    desafio: txt(formData, "desafio"),
    checkpoint_id,
    updated_at: new Date().toISOString(),
  });
  revalidatePath(`/admin/empresas/${empresa_id}`);
}

// Portal do RH: cria o login (só leitura) de alguém do RH da empresa.
export async function criarAcessoRh(formData: FormData): Promise<{ error?: string; email?: string; senha?: string | null }> {
  await requireAdmin();
  const empresa_id = String(formData.get("empresa_id"));
  const email = String(formData.get("email") || "").trim().toLowerCase();
  const nome = txt(formData, "nome");
  if (!email) return { error: "Informe o e-mail." };
  const admin = createAdminClient();
  const senha = generatePassword();
  const { data, error } = await admin.auth.admin.createUser({ email, password: senha, email_confirm: true });
  let id = data?.user?.id;
  if (error) {
    if (!error.message.toLowerCase().includes("already")) return { error: error.message };
    const { data: lista } = await admin.auth.admin.listUsers();
    id = lista?.users.find((u) => u.email?.toLowerCase() === email)?.id;
  }
  if (!id) return { error: "Não foi possível criar o acesso." };
  const { data: atual } = await admin.from("profiles").select("role").eq("id", id).maybeSingle();
  if (atual?.role && atual.role !== "rh" && atual.role !== "aluno") return { error: "Esse e-mail já é de alguém da equipe." };
  if (atual?.role === "aluno") return { error: "Esse e-mail já é de um aluno. Use outro e-mail para o acesso do RH." };
  await admin.from("profiles").update({ role: "rh", empresa_id, ...(nome ? { nome } : {}) }).eq("id", id);
  revalidatePath(`/admin/empresas/${empresa_id}`);
  return { email, senha: error ? null : senha };
}

export async function removerAcessoRh(formData: FormData) {
  await requireAdmin();
  const id = String(formData.get("id"));
  const empresa_id = String(formData.get("empresa_id"));
  const admin = createAdminClient();
  await admin.auth.admin.deleteUser(id);
  revalidatePath(`/admin/empresas/${empresa_id}`);
}

// Pesquisa de satisfação: abre uma rodada para os participantes da empresa.
export async function abrirPesquisa(formData: FormData) {
  await requireAdmin();
  const empresa_id = String(formData.get("empresa_id"));
  const dias = Math.max(3, Math.min(30, Number(formData.get("dias")) || 14));
  const hoje = new Date();
  const fim = new Date(hoje.getTime() + dias * 86400000);
  const supabase = await createClient();
  await supabase.from("pesquisas").insert({
    empresa_id,
    titulo: txt(formData, "titulo") ?? "Como estão as aulas?",
    aberta_em: hoje.toISOString().slice(0, 10),
    fecha_em: fim.toISOString().slice(0, 10),
  });
  revalidatePath(`/admin/empresas/${empresa_id}`);
}

export async function encerrarPesquisa(formData: FormData) {
  await requireAdmin();
  const id = String(formData.get("id"));
  const empresa_id = String(formData.get("empresa_id"));
  const ontem = new Date(Date.now() - 86400000).toISOString().slice(0, 10);
  const supabase = await createClient();
  await supabase.from("pesquisas").update({ fecha_em: ontem }).eq("id", id);
  revalidatePath(`/admin/empresas/${empresa_id}`);
}
