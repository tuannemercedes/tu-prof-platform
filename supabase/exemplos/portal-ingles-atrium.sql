-- O Portal · Inglês: The Atrium · Boas-vindas ao Portal (gerado de scripts/portal-ingles/estrutura.json)
do $$
declare
  m jsonb := '{"t": "The Atrium · Boas-vindas ao Portal", "d": "A entrada do Portal: perceber quanto inglês de trabalho você já tem, descobrir o que te trava numa call, escolher a sua área e gravar o seu espelho, em português e em inglês.", "c": "/capas-prontas/smalltalk.jpg", "f": [{"t": "Boas-vindas", "s": 0, "i": [["video", "Vídeo · Boas-vindas ao Portal, com a Tuanne", null, null, null, false, []], ["html", "Como funciona o Portal", "/portal-ingles/atrium/como-funciona.html", null, null, false, []]]}, {"t": "Semana 0a · Welcome to the Atrium", "s": 0, "i": [["video", "Preparação · Welcome to the Atrium", null, null, null, false, []], ["html", "Kit da semana: cena, escadas e a sua área", "/portal-ingles/atrium/s0a-kit.html", null, null, false, []], ["html", "Listening Lab (5)", "/portal-ingles/atrium/s0a-listening.html", null, null, false, []], ["html", "Leitura da semana", "/portal-ingles/atrium/s0a-leitura.html", null, null, false, []], ["missao", "Logbook · O espelho em português", null, "Grave 2 minutos respondendo, em português e sem roteiro: «Tell me about your work and a challenge you''re facing.» (fale do seu trabalho e de um desafio que você está enfrentando).\n\nEsta gravação mostra quem você já é. É o nosso ponto de chegada: a meta do ano é você ser em inglês quem já é em português.", "registro", false, ["logbook", "quien_eres"]], ["missao", "Logbook · O espelho em inglês", null, "Agora grave a mesma resposta em inglês: «Tell me about your work and a challenge you''re facing.» Sem se preocupar com erros. É o seu ponto de partida, e você vai ouvi-la de novo nos ritos do ano.", "registro", false, ["logbook", "quien_eres"]]]}, {"t": "Semana 0b · What stops you in a call?", "s": 0, "i": [["video", "Preparação · What stops you in a call?", null, null, null, false, []], ["html", "Kit da semana: cena, escadas e a sua área", "/portal-ingles/atrium/s0b-kit.html", null, null, false, []], ["html", "Listening Lab (5)", "/portal-ingles/atrium/s0b-listening.html", null, null, false, []], ["html", "Leitura da semana", "/portal-ingles/atrium/s0b-leitura.html", null, null, false, []], ["missao", "Missão da semana · What stops you in a call?", null, "Listar as 3 situações de trabalho que mais pesam no seu ano e usar um salva-vidas numa call real (ou no Club). Registrar no Logbook qual usou e o que aconteceu.", "registro", false, ["logbook"]]]}]}';
  prog uuid; f jsonb; it jsonb; mid uuid; fid uuid; matid uuid; ofa int := 0; oi int := 0;
begin
  select id into prog from turmas where nome = 'O Portal · Inglês';
  if prog is null then raise exception 'Programa O Portal · Inglês não encontrado'; end if;
  select materia_id into mid from programa_materias where turma_id = prog and ordem = 1;
  if mid is null then raise exception 'Capítulo não encontrado'; end if;
  -- A página provisória «em construção» do Átrio sai quando o Atrium de verdade entra.
  delete from materiais where materia_id = mid and url = '/portal-ingles/atrio/em-construcao.html';
  delete from fases where materia_id = mid and titulo = 'Em construção' and not exists (select 1 from materiais x where x.fase_id = fases.id);
  if exists (select 1 from materiais where materia_id = mid) then raise exception 'O capítulo já tem conteúdo'; end if;
  update materias set titulo = m->>'t', descricao = m->>'d', capa_path = m->>'c' where id = mid;
  for f in select * from jsonb_array_elements(m->'f') loop
    insert into fases(materia_id, titulo, ordem, semana) values (mid, f->>'t', ofa, (f->>'s')::int) returning id into fid;
    ofa := ofa + 1;
    for it in select * from jsonb_array_elements(f->'i') loop
      oi := oi + 1;
      insert into materiais(materia_id, fase_id, tipo, titulo, url, conteudo_html, entrega, conclui_modulo, ordem, idioma, visivel_todos, recursos)
      values (mid, fid, it->>0, it->>1, it->>2, it->>3, it->>4, (it->>5)::boolean, oi, 'ingles', false,
              coalesce(array(select jsonb_array_elements_text(it->6)), '{}')) returning id into matid;
      insert into material_turmas(material_id, turma_id) values (matid, prog);
    end loop;
  end loop;
end $$;
