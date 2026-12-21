import { createClient } from "@/lib/supabase/server";
import { requireStaff } from "@/lib/dal";
import FotoPerfil from "@/components/foto-perfil";
import SenhaForm from "@/components/senha-form";
import SubmitButton from "@/components/submit-button";
import AvisosPreferencias from "@/components/avisos-preferencias";
import AbasConfig from "@/components/abas-config";
import { AVISOS_ADMIN, AVISOS_EQUIPE } from "@/lib/avisos";
import { salvarMinhaConta } from "./actions";

const card = "bg-[var(--surface)] border border-[var(--border)] rounded-[18px] p-5 flex flex-col gap-4";
const h2 = "m-0 font-serif font-semibold text-2xl";
const campo = "h-11 rounded-xl border border-[var(--border-strong)] bg-[var(--surface)] px-3 text-[15px] font-normal";

export default async function MinhaContaPage() {
  const eu = await requireStaff();
  const supabase = await createClient();
  const { data: privado } = await supabase.from("aluno_privado").select("telefone").eq("aluno_id", eu.id).maybeSingle();
  return (
    <div className="flex flex-col gap-6 max-w-2xl">
      <div className="space-y-1.5">
        <h1 className="m-0 font-serif font-semibold text-[40px] leading-[1.05]">{eu.role === "admin" ? "Configurações" : "Minha conta"}</h1>
        <p className="m-0 text-[15px] text-[var(--text-secondary)]">A sua foto e o seu nome aparecem para os alunos no recado e nas aulas.</p>
      </div>
      {eu.role === "admin" && <AbasConfig atual="conta" />}

      <section className={card}>
        <FotoPerfil userId={eu.id} nome={eu.nome || eu.email} fotoAtual={eu.foto_url ?? null} />
      </section>

      <form action={salvarMinhaConta} className={card}>
        <h2 className={h2}>Meus dados</h2>
        <label className="flex flex-col gap-1.5 text-[13px] font-semibold">
          Nome
          <input name="nome" defaultValue={eu.nome ?? ""} className={campo} />
        </label>
        <label className="flex flex-col gap-1.5 text-[13px] font-semibold">
          Mini bio (aparece para os alunos)
          <textarea
            name="bio"
            rows={3}
            defaultValue={eu.bio ?? ""}
            placeholder="Ex.: Professora de espanhol para negócios, 10 anos com executivos de multinacionais."
            className="rounded-xl border border-[var(--border-strong)] bg-[var(--surface)] p-3 text-[15px] font-normal"
          />
        </label>
        <label className="flex flex-col gap-1.5 text-[13px] font-semibold">
          Link padrão da sala (Meet)
          <input name="link_aula" defaultValue={eu.link_aula ?? ""} placeholder="https://meet.google.com/..." className={campo} />
        </label>
        <label className="flex flex-col gap-1.5 text-[13px] font-semibold">
          WhatsApp (só a direção vê)
          <input name="telefone" defaultValue={privado?.telefone ?? ""} className={campo} />
        </label>
        <div>
          <SubmitButton className="h-11 px-5 rounded-xl bg-[var(--accent)] text-[var(--accent-contrast)] text-sm font-semibold" savedText="✓ Salvo">
            Salvar
          </SubmitButton>
        </div>
      </form>

      <section className={card}>
        <h2 className={h2}>Senha</h2>
        <SenhaForm />
      </section>

      <section className={card}>
        <h2 className={h2}>Os seus avisos por e-mail</h2>
        <AvisosPreferencias opcoes={eu.role === "admin" ? [...AVISOS_EQUIPE, ...AVISOS_ADMIN] : AVISOS_EQUIPE} atuais={(eu.avisos ?? {}) as Record<string, unknown>} />
      </section>
    </div>
  );
}
