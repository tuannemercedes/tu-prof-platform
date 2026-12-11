-- Base do inglês: o que era fixo do Espanhol Chave passa a valer para qualquer formação em
-- sequência (Espanhol Chave, Inglês Chave), e o Inglês Chave nasce com os 13 módulos vazios.

-- 1) Carga horária do certificado por formação (antes: configuracoes.chave_carga_horaria).
alter table public.turmas add column if not exists carga_horaria integer;
update public.turmas t
   set carga_horaria = nullif(regexp_replace(coalesce(c.valor, ''), '\D', '', 'g'), '')::int
  from public.configuracoes c
 where c.chave = 'chave_carga_horaria' and t.nome = 'Espanhol Chave' and t.carga_horaria is null;

-- 2) Certificado automático com a devolutiva do Desafio Final, para a formação do material.
create or replace function public.emitir_certificado_chave() returns trigger
language plpgsql security definer set search_path = public as $$
declare
  prog record; nome text; ini date;
begin
  if new.comentario_em is null or old.comentario_em is not null then return new; end if;
  if not exists (select 1 from materiais where id = new.material_id and 'certificado' = any(recursos)) then return new; end if;
  select t.id, t.nome, t.carga_horaria into prog
    from materiais m
    join programa_materias pm on pm.materia_id = m.materia_id
    join turmas t on t.id = pm.turma_id and t.sequencial
   where m.id = new.material_id
   limit 1;
  if prog.id is null then return new; end if;
  if exists (select 1 from certificados where aluno_id = new.aluno_id and titulo = prog.nome) then return new; end if;
  select coalesce(nullif(trim(p.nome), ''), p.email) into nome from profiles p where p.id = new.aluno_id;
  select min(e.created_at)::date into ini
    from missao_entregas e
    join materiais m on m.id = e.material_id
    join programa_materias pm on pm.materia_id = m.materia_id
   where e.aluno_id = new.aluno_id and pm.turma_id = prog.id;
  insert into certificados(aluno_id, turma_id, tipo, titulo, nome_impresso, carga_horaria, inicio, fim, created_by)
  values (new.aluno_id, prog.id, 'conclusao', prog.nome, nome, prog.carga_horaria, ini, current_date, new.comentario_por);
  return new;
end $$;

-- 3) Lista roja / red list: cada linha do aluno é de um idioma.
alter table public.lista_roja add column if not exists idioma text not null default 'espanhol';

-- 4) Inglês Chave: programa em sequência, em inglês, com Comece aqui + 12 módulos (sem aulas ainda).
do $$
declare
  t uuid; m uuid; i int;
  mods text[][] := array[
    ['Comece aqui', 'O primeiro dia no Inglês Chave: como a formação funciona, quem está com você, o Teste de Ponto de Partida, a gravação «Tell me about yourself» e a sua semana marcada.'],
    ['Módulo 1 · First contacts', 'Apresentar-se e apresentar o trabalho: to be, perguntas com wh-, soletrar nome e e-mail, números e cargos.'],
    ['Módulo 2 · My routine, my work', 'Falar da rotina e da função: present simple, do/does, o -s da 3ª pessoa, frequência e gostos.'],
    ['Módulo 3 · Getting things done', 'Resolver o dia a dia: there is/are, can, pedidos educados, preços, contáveis e incontáveis, some/any.'],
    ['Módulo 4 · Plans, now and messages', 'Combinar, agendar e escrever: present continuous, going to, will para oferta, imperativo, fuso horário, e-mail e Slack simples.'],
    ['Módulo 5 · What happened', 'Contar fatos: past simple, irregulares, a pronúncia do -ed e conectores de sequência.'],
    ['Módulo 6 · Experiences and results', 'Falar de experiência e resultado: present perfect × past simple, for/since, comparativos, descrever pessoas e lugares.'],
    ['Módulo 7 · Explaining how it works', 'Explicar processo e regra: voz passiva, sequência, modais de obrigação, causa e consequência, phrasal verbs de trabalho.'],
    ['Módulo 8 · Opinions and recommendations', 'Opinar, concordar e discordar com diplomacia: should/could/would, 1ª condicional, suavizadores, intervir em reunião.'],
    ['Módulo 9 · Precision', 'Corrigir os erros que denunciam o brasileiro: artigos, preposições, ordem das palavras, falsos cognatos e a red list.'],
    ['Módulo 10 · Hypotheses and reports', 'Levantar hipóteses e relatar conversas: 2ª e 3ª condicionais, past perfect, discurso indireto e wish.'],
    ['Módulo 11 · Register and formal situations', 'Escolher o tom certo: e-mail formal e informal, ligações e videochamadas, apresentação de resultados e sotaques.'],
    ['Módulo 12 · Nuances and autonomy', 'Entender o nativo e seguir sozinho: expressões idiomáticas, small talk, humor, escuta em velocidade natural e plano de 6 meses.']
  ];
begin
  if exists (select 1 from turmas where nome = 'Inglês Chave') then return; end if;
  insert into turmas (nome, idioma, descricao, ordem, sequencial, selo_metal)
  values ('Inglês Chave', 'ingles', 'Formação de inglês do zero ao B2 em três etapas: Base, Ampliação e Aprofundamento.',
          (select coalesce(max(ordem), 0) + 1 from turmas), true, 'prata')
  returning id into t;
  for i in 1 .. array_length(mods, 1) loop
    insert into materias (titulo, descricao, categoria, ordem, sem_selo)
    values (mods[i][1], mods[i][2], 'trilha', 200 + i, i = 1)
    returning id into m;
    insert into programa_materias (turma_id, materia_id, ordem) values (t, m, i);
  end loop;
end $$;
