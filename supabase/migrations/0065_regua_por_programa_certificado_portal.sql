-- Régua de avaliação por programa e certificado específico do Portal.
--
-- 1) turmas.regua: competências e níveis próprios de um programa. Sem regua, vale
--    o padrão de Configurações (competencias / niveis_rotulos), como sempre foi.
--    Formato: {"competencias": [..], "niveis": [{"rotulo","barra","texto"}, ..], "ficha": "portal"}
-- 2) checkpoints.turma_id: de qual programa é a régua do checkpoint (null = padrão,
--    como todos os checkpoints que já existem) e checkpoints.detalhes: a ficha do
--    Portal (evidências por dimensão, ponto forte, focos, meta, hábito, continuidade,
--    Travessia candidata).
-- 3) certificados.travessia: título da Travessia Final, impresso no certificado do Portal.

alter table public.turmas add column if not exists regua jsonb;
alter table public.checkpoints add column if not exists turma_id uuid references public.turmas (id) on delete set null;
alter table public.checkpoints add column if not exists detalhes jsonb not null default '{}'::jsonb;
alter table public.certificados add column if not exists travessia text;

update public.turmas
set regua = '{
  "ficha": "portal",
  "competencias": ["Confiança", "Estrutura", "Clareza", "Impacto", "Técnica"],
  "niveis": [
    {"rotulo": "Todavía me cuesta", "barra": "#E3D3A6", "texto": "var(--text-secondary)"},
    {"rotulo": "Lo logro con apoyo", "barra": "#D0AD5C", "texto": "var(--gold-text)"},
    {"rotulo": "Lo hago con soltura", "barra": "#A7822F", "texto": "var(--gold-text)"},
    {"rotulo": "Lo domino", "barra": "#6F5418", "texto": "var(--gold-text)"}
  ]
}'::jsonb
where nome = 'O Portal';

-- A verificação pública passa a devolver também a Travessia (o tipo de retorno muda,
-- então a função é recriada).
drop function if exists public.certificado_por_codigo(text);
create function public.certificado_por_codigo(p_codigo text)
returns table (codigo text, tipo text, titulo text, empresa text, carga_horaria integer, inicio date, fim date, nome_impresso text, emitido_em date, travessia text)
language sql
stable
security definer
set search_path = public
as $$
  select codigo, tipo, titulo, empresa, carga_horaria, inicio, fim, nome_impresso, emitido_em, travessia
  from public.certificados where codigo = upper(trim(p_codigo));
$$;
grant execute on function public.certificado_por_codigo(text) to anon, authenticated;
