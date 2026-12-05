-- Club: roteiro do encontro (o que faremos em sala) e materiais extras por tema.
-- Financeiro: arquivo do contrato assinado.

alter table public.clube_temas add column roteiro text;

create table public.clube_materiais (
  id uuid primary key default gen_random_uuid(),
  tema_id uuid not null references public.clube_temas (id) on delete cascade,
  titulo text not null,
  url text,
  arquivo_path text,
  para_alunos boolean not null default true,
  created_at timestamptz not null default now(),
  check (url is not null or arquivo_path is not null)
);
alter table public.clube_materiais enable row level security;
create policy "clube_materiais: equipe" on public.clube_materiais
  for all using (public.is_staff()) with check (public.is_staff());
-- Aluno vê os materiais liberados dos temas que ele já enxerga no Club.
create policy "clube_materiais: aluno" on public.clube_materiais
  for select using (para_alunos and exists (select 1 from public.clube_temas t where t.id = tema_id));

-- Arquivos do Club: leitura pública (como as fichas), só a equipe envia.
insert into storage.buckets (id, name, public, file_size_limit)
values ('clube', 'clube', true, 20971520)
on conflict (id) do nothing;
create policy "clube: leitura" on storage.objects for select using (bucket_id = 'clube');
create policy "clube: equipe envia" on storage.objects for insert with check (bucket_id = 'clube' and public.is_staff());
create policy "clube: equipe troca" on storage.objects for update using (bucket_id = 'clube' and public.is_staff());
create policy "clube: equipe apaga" on storage.objects for delete using (bucket_id = 'clube' and public.is_staff());

-- Contrato assinado: privado, só a administração.
alter table public.planos_alunos add column contrato_path text;
insert into storage.buckets (id, name, public, file_size_limit)
values ('contratos', 'contratos', false, 15728640)
on conflict (id) do nothing;
create policy "contratos: admin le" on storage.objects for select using (bucket_id = 'contratos' and public.is_admin());
create policy "contratos: admin envia" on storage.objects for insert with check (bucket_id = 'contratos' and public.is_admin());
create policy "contratos: admin troca" on storage.objects for update using (bucket_id = 'contratos' and public.is_admin());
create policy "contratos: admin apaga" on storage.objects for delete using (bucket_id = 'contratos' and public.is_admin());
