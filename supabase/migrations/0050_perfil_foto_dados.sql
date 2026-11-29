-- Perfil com foto e dados que a própria pessoa atualiza; pedido de exclusão (LGPD).

-- Fotos de perfil: leitura pública (aparecem no menu e nas listas), cada pessoa só mexe na própria pasta.
insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
values ('fotos', 'fotos', true, 3145728, array['image/jpeg', 'image/png', 'image/webp'])
on conflict (id) do nothing;

create policy "fotos: leitura" on storage.objects for select using (bucket_id = 'fotos');
create policy "fotos: envia a propria" on storage.objects for insert
  with check (bucket_id = 'fotos' and ((storage.foldername(name))[1] = auth.uid()::text or public.is_admin()));
create policy "fotos: troca a propria" on storage.objects for update
  using (bucket_id = 'fotos' and ((storage.foldername(name))[1] = auth.uid()::text or public.is_admin()));
create policy "fotos: apaga a propria" on storage.objects for delete
  using (bucket_id = 'fotos' and ((storage.foldername(name))[1] = auth.uid()::text or public.is_admin()));

alter table public.profiles
  add column foto_url text,
  add column apelido text,
  add column fuso text,
  add column bio text;

-- Dados pessoais: a própria pessoa vê e edita os seus; professores continuam sem acesso.
alter table public.aluno_privado
  add column cidade text,
  add column linkedin text,
  add column aniversario text;

create policy "aluno_privado: a propria pessoa" on public.aluno_privado
  for all using (aluno_id = auth.uid()) with check (aluno_id = auth.uid());

-- Pedidos sobre a conta (por enquanto, exclusão). Chegam para a fundadora aprovar.
create table public.pedidos_conta (
  id uuid primary key default gen_random_uuid(),
  aluno_id uuid not null references public.profiles (id) on delete cascade,
  tipo text not null default 'exclusao' check (tipo in ('exclusao')),
  mensagem text,
  criado_em timestamptz not null default now(),
  resolvido_em timestamptz
);
alter table public.pedidos_conta enable row level security;
create policy "pedidos_conta: aluno cria e ve os seus" on public.pedidos_conta
  for select using (aluno_id = auth.uid());
create policy "pedidos_conta: aluno cria" on public.pedidos_conta
  for insert with check (aluno_id = auth.uid());
create policy "pedidos_conta: admin" on public.pedidos_conta
  for all using (public.is_admin()) with check (public.is_admin());
