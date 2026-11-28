-- Roteiro de conversa guiada da Missão (Checkpoint): o personagem fala, o aluno responde,
-- e a plataforma grava os dois juntos.
-- Formato: {"situacoes":[{"titulo":"…","abre":"dica quando o aluno começa"?,"falas":[{"texto":"…","audio":"/audio/…mp3","dica":"…"?}]}]}
alter table public.materiais add column conversa jsonb;
