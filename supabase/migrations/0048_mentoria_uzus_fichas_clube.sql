-- Mentoria inclui o Espanhol Chave · UZUS só para alguns programas ·
-- Fichas de aula · Clube do Prof (idioma, horário, ficha e confirmação até 24h antes).

-- 1. Um programa pode incluir outros: quem entra na Mentoria entra também no Espanhol Chave.
create table public.turma_inclui (
  turma_id uuid not null references public.turmas (id) on delete cascade,
  inclui_id uuid not null references public.turmas (id) on delete cascade,
  primary key (turma_id, inclui_id),
  check (turma_id <> inclui_id)
);
alter table public.turma_inclui enable row level security;
create policy "turma_inclui: admin manage" on public.turma_inclui
  for all using (public.is_admin()) with check (public.is_admin());
create policy "turma_inclui: staff select" on public.turma_inclui
  for select using (public.is_staff());

create or replace function public.incluir_programas()
returns trigger language plpgsql security definer set search_path = public as $$
begin
  insert into public.turma_membros (turma_id, aluno_id)
  select ti.inclui_id, new.aluno_id from public.turma_inclui ti where ti.turma_id = new.turma_id
  on conflict do nothing;
  return new;
end $$;

create trigger turma_membros_incluir after insert on public.turma_membros
  for each row execute function public.incluir_programas();

-- Quando um programa passa a incluir outro, quem já está nele também entra.
create or replace function public.incluir_membros_atuais()
returns trigger language plpgsql security definer set search_path = public as $$
begin
  insert into public.turma_membros (turma_id, aluno_id)
  select new.inclui_id, tm.aluno_id from public.turma_membros tm where tm.turma_id = new.turma_id
  on conflict do nothing;
  return new;
end $$;

create trigger turma_inclui_membros after insert on public.turma_inclui
  for each row execute function public.incluir_membros_atuais();

insert into public.turma_inclui (turma_id, inclui_id)
select m.id, c.id from public.turmas m, public.turmas c
where m.nome = 'Mentoria · Espanhol' and c.nome = 'Espanhol Chave';

-- 2. UZUS: só os programas marcados (Portal e Mentoria, e os equivalentes em inglês).
alter table public.turmas add column uzus boolean not null default false;
update public.turmas set uzus = true where nome in ('Mentoria · Espanhol', 'O Portal');

-- 3. Fichas de aula: materiais de cada aluno (ou da dupla), ligados ou não a uma aula.
create table public.fichas (
  id uuid primary key default gen_random_uuid(),
  aluno_id uuid not null references public.profiles (id) on delete cascade,
  aula_id uuid references public.aulas (id) on delete set null,
  titulo text not null,
  descricao text,
  idioma text not null default 'espanhol',
  conteudo_html text,
  url text,
  created_at timestamptz not null default now(),
  check (conteudo_html is not null or url is not null)
);
create index fichas_aluno on public.fichas (aluno_id);
create index fichas_aula on public.fichas (aula_id);
alter table public.fichas enable row level security;
create policy "fichas: staff manage" on public.fichas
  for all using (public.is_staff()) with check (public.is_staff());
-- O aluno vê as suas e as da pessoa com quem faz dupla.
create policy "fichas: aluno select" on public.fichas
  for select using (
    aluno_id = auth.uid()
    or exists (select 1 from public.profiles p where p.id = auth.uid() and p.dupla_com = fichas.aluno_id)
  );

-- 4. Clube do Prof.
alter table public.clube_temas drop constraint clube_temas_data_key;
alter table public.clube_temas
  add column idioma text not null default 'espanhol',
  add column hora time not null default '19:00',
  add column ficha_url text;
alter table public.clube_temas add constraint clube_temas_data_idioma_key unique (data, idioma);

-- A confirmação fecha 24 horas antes do encontro (horário de Brasília).
create or replace function public.clube_rsvp_aberto(p_tema uuid)
returns boolean language sql stable security definer set search_path = public as $$
  select coalesce((
    select ((t.data + t.hora) at time zone 'America/Sao_Paulo') - interval '24 hours' > now()
    from public.clube_temas t where t.id = p_tema
  ), false);
$$;

drop policy "clube_rsvps: aluno manage own" on public.clube_rsvps;
create policy "clube_rsvps: aluno select own" on public.clube_rsvps
  for select using (aluno_id = auth.uid());
create policy "clube_rsvps: aluno insert own" on public.clube_rsvps
  for insert with check (aluno_id = auth.uid() and public.clube_rsvp_aberto(tema_id));
create policy "clube_rsvps: aluno update own" on public.clube_rsvps
  for update using (aluno_id = auth.uid() and public.clube_rsvp_aberto(tema_id))
  with check (aluno_id = auth.uid() and public.clube_rsvp_aberto(tema_id));

-- Acesso: Espanhol Chave, O Portal e Mentoria.
insert into public.clube_turmas (turma_id)
select id from public.turmas where nome in ('Espanhol Chave', 'O Portal', 'Mentoria · Espanhol')
on conflict do nothing;
update public.clube_config set dia_horario = coalesce(dia_horario, 'Quartas, 19h') where id = 1;
