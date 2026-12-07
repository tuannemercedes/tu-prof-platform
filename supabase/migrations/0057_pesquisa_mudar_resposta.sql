-- O participante pode apagar a própria resposta (para responder de novo) enquanto a pesquisa está aberta.
create policy "pesquisa_respostas: apaga a propria enquanto aberta" on public.pesquisa_respostas for delete
  using (
    aluno_id = auth.uid()
    and exists (select 1 from public.pesquisas p where p.id = pesquisa_id and current_date between p.aberta_em and p.fecha_em)
  );
