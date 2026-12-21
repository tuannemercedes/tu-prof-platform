-- Só a administração coloca ou tira aluno de programa/grupo.
-- O professor responsável por um grupo continua vendo os membros (policy «staff select»).
drop policy if exists "turma_membros: professor do grupo" on public.turma_membros;
