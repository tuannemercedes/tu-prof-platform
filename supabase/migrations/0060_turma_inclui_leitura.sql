-- O aluno precisa saber se ganhou um programa por estar em outro (ex.: mentoria inclui o Espanhol Chave),
-- para a sequência de módulos não valer nesse caso.
create policy "turma_inclui: leitura" on public.turma_inclui for select using (auth.uid() is not null);
