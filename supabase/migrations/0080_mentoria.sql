-- Área «Minha mentoria»: ciclos de 3 meses, gravação da aula e materiais que o aluno traz para a aula.

-- Quais programas são mentoria (o aluno vê «Minha mentoria» no lugar do Plano).
alter table public.turmas add column if not exists mentoria boolean not null default false;
update public.turmas set mentoria = true where nome ilike 'Mentoria%';

-- Ciclo da mentoria: regular (3 meses), preparação para um momento ou treino pontual.
create table if not exists public.mentoria_ciclos (
  id uuid primary key default gen_random_uuid(),
  aluno_id uuid not null references public.profiles(id) on delete cascade,
  idioma text,
  tipo text not null default 'regular' check (tipo in ('regular', 'preparacao', 'pontual')),
  inicio date not null,
  fim date not null,
  foco text,
  evento_nome text,
  evento_data date,
  encontros int,
  resumo text,
  resumo_publicado_em timestamptz,
  created_at timestamptz not null default now()
);
create index if not exists mentoria_ciclos_aluno on public.mentoria_ciclos(aluno_id, inicio desc);
alter table public.mentoria_ciclos enable row level security;
create policy "mentoria_ciclos: aluno lê" on public.mentoria_ciclos for select to authenticated using (aluno_id = auth.uid());
create policy "mentoria_ciclos: equipe" on public.mentoria_ciclos for all to authenticated
  using (public.pode_gerir_aluno(aluno_id)) with check (public.pode_gerir_aluno(aluno_id));
revoke all on public.mentoria_ciclos from anon;

-- Etapas do cronograma pertencem a um ciclo (a nova etapa entra no ciclo atual).
alter table public.plano_etapas add column if not exists ciclo_id uuid references public.mentoria_ciclos(id) on delete set null;
create or replace function public.etapa_no_ciclo()
returns trigger language plpgsql security definer set search_path = public as $$
begin
  if new.ciclo_id is null then
    select c.id into new.ciclo_id from public.mentoria_ciclos c
     where c.aluno_id = new.aluno_id and (c.idioma is null or new.idioma is null or c.idioma = new.idioma)
     order by c.inicio desc limit 1;
  end if;
  return new;
end $$;
revoke all on function public.etapa_no_ciclo() from public, anon, authenticated;
drop trigger if exists etapa_no_ciclo on public.plano_etapas;
create trigger etapa_no_ciclo before insert on public.plano_etapas for each row execute function public.etapa_no_ciclo();

-- Link da gravação da aula (opcional).
alter table public.aulas add column if not exists gravacao_url text;

-- «Para a próxima aula»: material real do trabalho que o aluno envia (texto, link ou arquivo).
create table if not exists public.envios_aluno (
  id uuid primary key default gen_random_uuid(),
  aluno_id uuid not null references public.profiles(id) on delete cascade,
  idioma text,
  texto text check (char_length(texto) <= 2000),
  link text,
  arquivo_path text,
  arquivo_nome text,
  criado_em timestamptz not null default now(),
  visto_em timestamptz
);
create index if not exists envios_aluno_aluno on public.envios_aluno(aluno_id, criado_em desc);
alter table public.envios_aluno enable row level security;
create policy "envios: aluno lê" on public.envios_aluno for select to authenticated using (aluno_id = auth.uid());
create policy "envios: aluno envia" on public.envios_aluno for insert to authenticated
  with check (aluno_id = auth.uid() and visto_em is null and (arquivo_path is null or arquivo_path like auth.uid()::text || '/envios/%'));
create policy "envios: aluno apaga não vistos" on public.envios_aluno for delete to authenticated using (aluno_id = auth.uid() and visto_em is null);
create policy "envios: equipe" on public.envios_aluno for all to authenticated
  using (public.pode_gerir_aluno(aluno_id)) with check (public.pode_gerir_aluno(aluno_id));
revoke all on public.envios_aluno from anon;
