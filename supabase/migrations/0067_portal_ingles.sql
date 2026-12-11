-- O Portal em dois idiomas (11/12/2026): «O Portal» passa a «O Portal · Espanhol» e nasce «O Portal · Inglês»,
-- montado vazio (Átrio + quatro capítulos) até os roteiros em inglês ficarem prontos.
update public.turmas set nome = 'O Portal · Espanhol' where nome = 'O Portal';

do $$
declare
  novo uuid;
  mid uuid;
  cap record;
begin
  if exists (select 1 from public.turmas where nome = 'O Portal · Inglês') then return; end if;
  insert into public.turmas (nome, idioma, descricao, ordem, selo_metal, uzus, sequencial, regua)
  values (
    'O Portal · Inglês', 'ingles',
    'Comunicação profissional em inglês: doze meses, quatro capítulos e uma situação de trabalho por semana, com Encontro de Carreira ao vivo.',
    93, 'ouro', true, false,
    '{"ficha":"portal","niveis":[{"barra":"#E3D3A6","texto":"var(--text-secondary)","rotulo":"Still hard for me"},{"barra":"#D0AD5C","texto":"var(--gold-text)","rotulo":"I can with support"},{"barra":"#A7822F","texto":"var(--gold-text)","rotulo":"I do it with ease"},{"barra":"#6F5418","texto":"var(--gold-text)","rotulo":"I''ve mastered it"}],"competencias":["Confiança","Estrutura","Clareza","Impacto","Técnica"]}'::jsonb
  ) returning id into novo;

  for cap in select * from (values
    (1, 'O Átrio · Boas-vindas ao Portal', 'A entrada do Portal: como funcionam os doze meses, os combinados da turma, a primeira linha do Diário de Bordo e a gravação do seu ponto zero.', '/capas-prontas/smalltalk.jpg'),
    (2, 'Capítulo I · Express', 'Sair do silêncio: apresentar-se, falar do trabalho e da empresa, acompanhar a reunião, pedir esclarecimentos, dar status, combinar próximos passos e fazer a sua intervenção. Termina no primeiro rito do Portal.', '/capas-prontas/apresentar.jpg'),
    (3, 'Capítulo II · Connect', 'Do falar ao conversar: opinar, concordar e discordar, conduzir videochamadas, ligar, atender e acalmar um cliente, escrever e-mails e mensagens, almoçar com um cliente e contar um caso. Termina no Marco II.', '/capas-prontas/smalltalk.jpg'),
    (4, 'Capítulo III · Position', 'Ser ouvido: estruturar apresentações, comunicar dados, apresentar e defender propostas, responder objeções, negociar prazos e preços, dar e receber feedback e escrever para convencer. Termina no Marco III.', '/capas-prontas/negociar.jpg'),
    (5, 'Capítulo IV · Act', 'Atuar como líder: conduzir reuniões e equipes internacionais, atender clientes insatisfeitos, entrevistas, networking, más notícias e conversas difíceis. Termina na Travessia Final e no encerramento do Portal.', '/capas-prontas/pronta-globo.jpg')
  ) as t(ordem, titulo, descricao, capa) loop
    insert into public.materias (titulo, categoria, ordem, descricao, capa_path)
    values (cap.titulo, 'trilha', 300 + cap.ordem, cap.descricao, cap.capa) returning id into mid;
    insert into public.programa_materias (turma_id, materia_id, ordem) values (novo, mid, cap.ordem);
  end loop;

  -- Como no espanhol: o Portal inclui a formação Chave do mesmo idioma e entra no Club Tu Prof.
  insert into public.turma_inclui (turma_id, inclui_id) select novo, id from public.turmas where nome = 'Inglês Chave';
  insert into public.clube_turmas (turma_id) values (novo);
end $$;
