-- Devolutiva individual semanal do O Portal · Inglês.
-- 1) A equipe pode responder a Missão também em áudio (comentario_audio_path, no bucket «entregas»,
--    na pasta do aluno: <aluno>/devolutivas/<arquivo>, para o aluno conseguir ouvir).
-- 2) «Para o Phrasebank»: a frase sugerida pela equipe (chave do Phrasebank Tu Prof). Ao salvar,
--    a frase entra com estrela no Phrasebank pessoal do aluno (phrasebank_favoritos).
-- 3) Os registros do Logbook (Missões do Portal · Inglês) passam a entrar na fila de correção.

alter table public.missao_entregas add column if not exists comentario_audio_path text;
alter table public.missao_entregas add column if not exists phrasebank_chave text check (phrasebank_chave is null or char_length(phrasebank_chave) between 4 and 40);

-- A equipe grava a devolutiva na pasta do aluno.
create policy "entregas storage: equipe envia devolutiva" on storage.objects for insert
  with check (bucket_id = 'entregas' and (storage.foldername(name))[2] = 'devolutivas' and public.is_staff());
create policy "entregas storage: equipe troca devolutiva" on storage.objects for update
  using (bucket_id = 'entregas' and (storage.foldername(name))[2] = 'devolutivas' and public.is_staff());

-- A equipe põe a frase sugerida no Phrasebank do aluno (e só isso: não apaga as dele).
create policy "phrasebank: staff insert" on public.phrasebank_favoritos for insert with check (public.is_staff());

-- Registros do Logbook já entregues e ainda sem comentário entram na fila.
update public.missao_entregas e
set precisa_correcao = true
from public.materiais m
where m.id = e.material_id and m.entrega = 'registro' and 'logbook' = any(m.recursos)
  and e.comentario_em is null and not e.precisa_correcao
  and (e.audio_path is not null or nullif(trim(e.texto), '') is not null);
