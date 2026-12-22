import type { Visao } from "@/lib/visao";
import RecadosConversa from "@/components/recados-conversa";

// Recados: o aluno fala com o professor por escrito, dentro da plataforma.
export default async function TelaRecados({ v }: { v: Visao }) {
  return (
    <div className="flex flex-col gap-5 max-w-2xl">
      <div className="flex flex-col gap-1.5">
        <p className="m-0 text-xs tracking-[0.1em] uppercase text-[var(--gold-text)] font-semibold">Fale com o professor</p>
        <h1 className="m-0 font-serif font-semibold text-[34px] leading-tight">Recados</h1>
        <p className="m-0 text-[15px] text-[var(--text-secondary)] leading-relaxed">
          Dúvidas, combinados e recados para o seu professor. Ele recebe por e-mail e responde aqui em até 24 horas, em dias úteis. A coordenação da Tu Prof
          também pode ler. Para avisar uma falta, use «Não vou poder ir» na aula.
        </p>
      </div>
      <RecadosConversa alunoId={v.alunoId} ladoAluno previa={v.previa} nomeAluno={v.nome} />
    </div>
  );
}
