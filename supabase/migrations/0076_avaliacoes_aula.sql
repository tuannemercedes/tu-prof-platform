-- Avaliação da aula pelo aluno, de vez em quando (padrão: uma a cada 30 dias).
-- Por padrão só a fundadora lê; o professor só vê se o aluno marcar «pode mostrar ao professor».
-- nota nula = o aluno tocou em «Agora não» (conta como pedido feito neste período).
create table if not exists public.avaliacoes_aula (
  id uuid primary key default gen_random_uuid(),
  aluno_id uuid not null references public.profiles(id) on delete cascade,
  aula_id uuid references public.aulas(id) on delete set null,
  professor_id uuid references public.profiles(id) on delete set null,
  nota smallint check (nota between 1 and 5),
  comentario text check (char_length(comentario) <= 1200),
  mostrar_professor boolean not null default false,
  criado_em timestamptz not null default now(),
  unique (aula_id, aluno_id)
);
create index if not exists avaliacoes_aula_aluno on public.avaliacoes_aula(aluno_id, criado_em desc);
create index if not exists avaliacoes_aula_prof on public.avaliacoes_aula(professor_id, criado_em desc);

-- O professor da avaliação vem sempre da aula (o aluno não escolhe).
create or replace function public.avaliacao_preenche_professor()
returns trigger language plpgsql security definer set search_path = public as $$
begin
  select coalesce(a.professor_id, p.professor_id) into new.professor_id
    from public.aulas a join public.profiles p on p.id = a.aluno_id
   where a.id = new.aula_id;
  return new;
end $$;
revoke all on function public.avaliacao_preenche_professor() from public, anon, authenticated;

create trigger avaliacao_preenche_professor before insert on public.avaliacoes_aula
  for each row execute function public.avaliacao_preenche_professor();

alter table public.avaliacoes_aula enable row level security;

create policy "avaliacoes: aluno insere" on public.avaliacoes_aula for insert to authenticated
  with check (
    aluno_id = auth.uid()
    and exists (select 1 from public.aulas a where a.id = aula_id and a.aluno_id = auth.uid() and a.status = 'realizada')
  );
create policy "avaliacoes: aluno lê as suas" on public.avaliacoes_aula for select to authenticated
  using (aluno_id = auth.uid());
create policy "avaliacoes: fundadora" on public.avaliacoes_aula for select to authenticated
  using (public.is_admin());
create policy "avaliacoes: professor só as liberadas" on public.avaliacoes_aula for select to authenticated
  using (mostrar_professor and nota is not null and professor_id = auth.uid());

revoke all on public.avaliacoes_aula from anon;

insert into public.configuracoes (chave, valor) values ('avaliacao_intervalo_dias', '30')
on conflict (chave) do nothing;
