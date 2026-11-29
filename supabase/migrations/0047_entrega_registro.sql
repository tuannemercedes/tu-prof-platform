-- Missão do tipo "registro no Diário de Bordo": o aluno grava ou escreve, fica guardado, sem correção.
alter table public.materiais drop constraint materiais_entrega_check;
alter table public.materiais add constraint materiais_entrega_check
  check (entrega in ('audio', 'texto', 'audio_texto', 'feito', 'registro'));
