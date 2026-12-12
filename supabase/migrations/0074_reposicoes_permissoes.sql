-- Permissões das funções de reposição: o que é interno não pode ser chamado de fora;
-- aluno e equipe chamam só as ações (as regras e os dados ficam dentro das funções).
revoke execute on function public.criar_credito(uuid, text, text) from public, anon, authenticated;
revoke execute on function public.rotina_creditos() from public, anon, authenticated;
revoke execute on function public.reposicoes_no_mes(uuid, timestamptz) from public, anon, authenticated;
revoke execute on function public.reposicao_limite(uuid) from public, anon, authenticated;
revoke execute on function public.fim_do_contrato(uuid) from public, anon, authenticated;
revoke execute on function public.simular_falta(uuid) from public, anon;
revoke execute on function public.avisar_falta(uuid, text) from public, anon;
revoke execute on function public.cancelar_aula_professor(uuid, text) from public, anon;
revoke execute on function public.converter_em_reposicao(uuid, text) from public, anon;
revoke execute on function public.agendar_reposicao(uuid, uuid) from public, anon;
revoke execute on function public.reposicao_config() from public, anon;
grant execute on function public.simular_falta(uuid), public.avisar_falta(uuid, text), public.cancelar_aula_professor(uuid, text),
  public.converter_em_reposicao(uuid, text), public.agendar_reposicao(uuid, uuid), public.reposicao_config() to authenticated;
