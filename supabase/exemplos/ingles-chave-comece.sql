-- Inglês Chave · Comece aqui (gerado por scripts/ingles-chave/sql_modulo.py)
do $$
declare
  m jsonb := '{"t":"Comece aqui","d":"O primeiro dia no Inglês Chave: como a formação funciona, o primeiro atalho, quem está com você, onde você começa e a sua semana marcada. Cerca de 20 minutos, mais o teste.","c":"/capas-prontas/pronta-mapa.jpg","f":[{"t":"Os quatro vídeos","i":[["video","Vídeo 1 · Boas-vindas ao Inglês Chave",null,null,null,false,[],null],["video","Vídeo 2 · Como funciona a plataforma e a aula",null,null,null,false,[],null],["video","Vídeo 3 · Os 4 motores",null,null,null,false,[],null],["html","Os 4 motores: o mapa","/ingles-chave/comece/os-4-motores.html",null,null,false,[],null],["video","Vídeo 4 · Você não está só: monitor, comunidade, Club e Portal",null,null,null,false,[],null]]},{"t":"Ponto de partida","i":[["html","Ponto de partida: Tell me about yourself","/ingles-chave/comece/ponto-de-partida.html",null,null,false,[],null],["missao","Gravação de partida · Tell me about yourself",null,"Grave um áudio de até um minuto respondendo: «Tell me about yourself.» (fale sobre você). Fale como conseguir, sem preparar. Pode travar, pode misturar português.\n\nEsta gravação não recebe nota. Ela fica guardada e volta no fim de cada etapa, para você ouvir o quanto mudou.","audio",false,["quien_eres"],null],["html","Teste de Ponto de Partida (36)","/ingles-chave/comece/teste-ponto-de-partida.html",null,null,false,[],null],["missao","Teste de Ponto de Partida · Resultado e gravações",null,"Escreva o resultado que apareceu no fim do teste (acertos em cada bloco).\n\nSe você abriu o Bloco 2, grave em até 1 minuto: «Tell me about a recent project: what happened and what was the result?»\nSe abriu também o Bloco 3, responda no mesmo áudio, em até mais 1 minuto: «If you could change one thing about your job, what would it be and why?»\n\nO monitor ouve e confirma o seu ponto de início em até 1 dia útil.","audio_texto",false,[],null]]},{"t":"Antes da primeira aula","i":[["html","Monte sua semana","/ingles-chave/comece/monte-sua-semana.html",null,null,false,[],null],["missao","Monte sua semana · Feito",null,"Marque como feito depois de escolher o ritmo, marcar os dias e horários no Plano e entrar na comunidade.","feito",false,[],null],["html","Combinados","/ingles-chave/comece/combinados.html",null,null,false,[],null]]}]}'::jsonb;
  prog uuid := '1ba47ac0-0e46-4775-aaa1-5ae465df9c71';
  f jsonb; it jsonb; mid uuid; fid uuid; matid uuid; ofa int := 0; oi int := 0;
begin
  select pm.materia_id into mid from programa_materias pm join materias x on x.id = pm.materia_id
   where pm.turma_id = prog and x.titulo = m->>'t';
  if mid is null then raise exception 'Módulo não encontrado no Inglês Chave'; end if;
  if exists (select 1 from materiais where materia_id = mid) then raise exception 'O módulo já tem conteúdo'; end if;
  update materias set descricao = m->>'d', capa_path = m->>'c' where id = mid;
  for f in select * from jsonb_array_elements(m->'f') loop
    insert into fases(materia_id, titulo, ordem) values (mid, f->>'t', ofa) returning id into fid;
    ofa := ofa + 1;
    for it in select * from jsonb_array_elements(f->'i') loop
      oi := oi + 1;
      insert into materiais(materia_id, fase_id, tipo, titulo, url, conteudo_html, entrega, conclui_modulo, ordem, idioma, visivel_todos, recursos, conversa)
      values (mid, fid, it->>0, it->>1, it->>2, it->>3, it->>4, (it->>5)::boolean, oi, 'ingles', false,
              coalesce(array(select jsonb_array_elements_text(it->6)), '{}'),
              case when jsonb_typeof(it->7) = 'object' then it->7 else null end) returning id into matid;
      insert into material_turmas(material_id, turma_id) values (matid, prog);
    end loop;
  end loop;
end $$;
