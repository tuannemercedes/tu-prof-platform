import Link from "next/link";
import { createClient } from "@/lib/supabase/server";
import { getUser } from "@/lib/dal";
import SenhaForm from "@/components/senha-form";
import CabecalhoPagina from "@/components/cabecalho-pagina";
import AvisosPreferencias from "@/components/avisos-preferencias";
import FotoPerfil from "@/components/foto-perfil";
import MeusDadosForm from "@/components/meus-dados-form";
import SubmitButton from "@/components/submit-button";
import { AVISOS_ALUNO } from "@/lib/avisos";
import { fimDoPlano } from "@/lib/financeiro";
import { pedirExclusao } from "./actions";

const dataLonga = (iso: string) =>
  new Intl.DateTimeFormat("pt-BR", { day: "numeric", month: "long", year: "numeric", timeZone: "UTC" }).format(new Date(iso + "T12:00:00Z"));

const secao = "pt-7 border-t border-[var(--border-soft)] flex flex-col gap-3 scroll-mt-6";
const h2 = "m-0 font-serif font-semibold text-[22px]";

export default async function AlunoPerfilPage() {
  const user = await getUser();
  const supabase = await createClient();
  const [{ data: profile }, { data: privado }, { data: membros }, { data: plano }, { data: pedido }] = await Promise.all([
    supabase.from("profiles").select("nome, email, avisos, foto_url, apelido, fuso, plano_nome, horario, professor_id").eq("id", user!.id).single(),
    supabase.from("aluno_privado").select("telefone, cidade, empresa, cargo, linkedin, aniversario").eq("aluno_id", user!.id).maybeSingle(),
    supabase.from("turma_membros").select("turmas(nome)").eq("aluno_id", user!.id),
    supabase.rpc("meu_plano").maybeSingle(),
    supabase.from("pedidos_conta").select("criado_em").eq("aluno_id", user!.id).is("resolvido_em", null).maybeSingle(),
  ]);
  const { data: prof } = profile?.professor_id
    ? await supabase.from("profiles").select("nome").eq("id", profile.professor_id).maybeSingle()
    : { data: null };
  const programas = (membros ?? []).map((m) => (m.turmas as unknown as { nome: string } | null)?.nome).filter(Boolean);
  const p = plano as { produto: string | null; inicio: string | null; meses: number | null; encerrado_em: string | null } | null;
  const fim = p?.encerrado_em ?? (p?.inicio ? fimDoPlano({ inicio: p.inicio, meses: p.meses }) : null);
  const nome = profile?.nome || profile?.email || "";

  return (
    <div className="flex flex-col gap-7 max-w-2xl">
      <CabecalhoPagina sobretitulo="Minha conta" titulo="Meu perfil" descricao={profile?.email} />

      <FotoPerfil userId={user!.id} nome={nome} fotoAtual={profile?.foto_url ?? null} />

      <section className={secao}>
        <h2 className={h2}>Meus dados</h2>
        <MeusDadosForm d={{ nome: profile?.nome, apelido: profile?.apelido, fuso: profile?.fuso, ...(privado ?? {}) }} />
      </section>

      <section className={secao}>
        <h2 className={h2}>Meu plano</h2>
        <dl className="m-0 grid gap-x-6 gap-y-2 text-[15px] [grid-template-columns:auto_1fr]">
          <dt className="font-semibold">Plano</dt>
          <dd className="m-0 text-[var(--text-secondary)]">{profile?.plano_nome || p?.produto || "—"}</dd>
          <dt className="font-semibold">Programas</dt>
          <dd className="m-0 text-[var(--text-secondary)]">{programas.join(", ") || "—"}</dd>
          {profile?.horario && (
            <>
              <dt className="font-semibold">Aulas</dt>
              <dd className="m-0 text-[var(--text-secondary)]">{profile.horario}</dd>
            </>
          )}
          {prof?.nome && (
            <>
              <dt className="font-semibold">Professora</dt>
              <dd className="m-0 text-[var(--text-secondary)]">{prof.nome}</dd>
            </>
          )}
          {p?.inicio && (
            <>
              <dt className="font-semibold">Vigência</dt>
              <dd className="m-0 text-[var(--text-secondary)]">
                de {dataLonga(p.inicio)}
                {fim ? ` até ${dataLonga(fim)}` : ""}
              </dd>
            </>
          )}
        </dl>
        <p className="m-0 text-xs text-[var(--text-secondary)]">Para mudar de plano ou de horário, fale com a sua professora.</p>
      </section>

      <section className={secao}>
        <h2 className={h2}>Senha</h2>
        <SenhaForm />
      </section>

      <section id="avisos" className={secao}>
        <h2 className={h2}>Avisos por e-mail</h2>
        <p className="m-0 text-[13px] text-[var(--text-secondary)]">Enviados para {profile?.email}. Escolha o que quer receber.</p>
        <AvisosPreferencias opcoes={AVISOS_ALUNO} atuais={(profile?.avisos ?? {}) as Record<string, unknown>} />
      </section>

      <section className={secao}>
        <h2 className={h2}>Privacidade</h2>
        <p className="m-0 text-sm text-[var(--text-secondary)]">
          Pela LGPD, você pode baixar uma cópia dos seus dados ou pedir a exclusão da sua conta.
        </p>
        <div className="flex flex-wrap gap-2">
          <Link href="/aluno/perfil/meus-dados" prefetch={false} className="h-10 px-4 rounded-xl border border-[var(--border-strong)] text-sm font-semibold flex items-center">
            Baixar meus dados
          </Link>
        </div>
        {pedido ? (
          <p className="m-0 text-sm">Recebemos o seu pedido de exclusão. A Tu Prof vai entrar em contato para confirmar.</p>
        ) : (
          <details className="text-sm">
            <summary className="cursor-pointer font-semibold text-[var(--danger-text)]">Pedir a exclusão da minha conta</summary>
            <form action={pedirExclusao} className="mt-3 flex flex-col gap-2">
              <textarea
                name="mensagem"
                rows={3}
                placeholder="Se quiser, conte o motivo (opcional)"
                className="rounded-xl border border-[var(--border-strong)] bg-[var(--surface)] p-3 text-sm"
              />
              <div>
                <SubmitButton className="h-10 px-4 rounded-xl bg-[var(--danger-text)] text-white text-sm font-semibold">Enviar pedido</SubmitButton>
              </div>
            </form>
          </details>
        )}
      </section>
    </div>
  );
}
