"use server";

import { revalidatePath } from "next/cache";
import { createClient } from "@/lib/supabase/server";
import { getUser } from "@/lib/dal";

export async function updateNome(formData: FormData) {
  const nome = String(formData.get("nome") || "").trim();
  const user = await getUser();
  if (!user) return;

  const supabase = await createClient();
  await supabase.from("profiles").update({ nome: nome || null }).eq("id", user.id);

  revalidatePath("/aluno/perfil");
  revalidatePath("/aluno");
}

export async function updatePassword(formData: FormData) {
  const senhaAtual = String(formData.get("senhaAtual") || "");
  const novaSenha = String(formData.get("novaSenha") || "");
  const confirmarSenha = String(formData.get("confirmarSenha") || "");

  const user = await getUser();
  if (!user?.email) return { error: "Sessão inválida." };

  if (novaSenha.length < 6) return { error: "A nova senha precisa ter pelo menos 6 caracteres." };
  if (novaSenha !== confirmarSenha) return { error: "As senhas não coincidem." };

  const supabase = await createClient();

  const { error: authError } = await supabase.auth.signInWithPassword({
    email: user.email,
    password: senhaAtual,
  });
  if (authError) return { error: "Senha atual incorreta." };

  const { error: updateError } = await supabase.auth.updateUser({ password: novaSenha });
  if (updateError) return { error: "Não foi possível atualizar a senha." };

  return { success: true };
}

const txt = (f: FormData, k: string) => {
  const v = String(f.get(k) ?? "").trim();
  return v || null;
};

// Foto de perfil: o arquivo já foi enviado pelo navegador para fotos/<id>/...; aqui só guardamos o endereço.
export async function salvarFoto(url: string | null) {
  const user = await getUser();
  if (!user) return { error: "Faça login de novo." };
  const base = `${process.env.NEXT_PUBLIC_SUPABASE_URL}/storage/v1/object/public/fotos/${user.id}/`;
  if (url && !url.startsWith(base)) return { error: "Foto inválida." };
  const supabase = await createClient();
  await supabase.from("profiles").update({ foto_url: url }).eq("id", user.id);
  revalidatePath("/", "layout");
  return {};
}

// Dados que a própria pessoa atualiza. Os pessoais ficam numa tabela que professores não leem.
export async function salvarMeusDados(formData: FormData) {
  const user = await getUser();
  if (!user) return { error: "Faça login de novo." };
  const supabase = await createClient();
  const nome = txt(formData, "nome");
  const [{ error: e1 }, { error: e2 }] = await Promise.all([
    supabase
      .from("profiles")
      .update({ ...(nome ? { nome } : {}), apelido: txt(formData, "apelido"), fuso: txt(formData, "fuso") })
      .eq("id", user.id),
    supabase.from("aluno_privado").upsert({
      aluno_id: user.id,
      telefone: txt(formData, "telefone"),
      cidade: txt(formData, "cidade"),
      empresa: txt(formData, "empresa"),
      cargo: txt(formData, "cargo"),
      linkedin: txt(formData, "linkedin"),
      aniversario: txt(formData, "aniversario"),
      updated_at: new Date().toISOString(),
    }),
  ]);
  if (e1 || e2) return { error: "Não foi possível salvar. Tente de novo." };
  revalidatePath("/aluno/perfil");
  revalidatePath("/aluno");
  return {};
}

// LGPD: pedido de exclusão da conta. Chega para a fundadora, que confirma com a pessoa.
export async function pedirExclusao(formData: FormData) {
  const user = await getUser();
  if (!user) return;
  const supabase = await createClient();
  const { data: aberto } = await supabase.from("pedidos_conta").select("id").eq("aluno_id", user.id).is("resolvido_em", null).maybeSingle();
  if (!aberto) await supabase.from("pedidos_conta").insert({ aluno_id: user.id, mensagem: txt(formData, "mensagem") });
  revalidatePath("/aluno/perfil");
}
