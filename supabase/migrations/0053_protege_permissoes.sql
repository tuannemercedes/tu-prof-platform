-- Professor não altera as próprias permissões (nem papel, nem professor responsável).
create or replace function public.prevent_role_self_escalation()
returns trigger language plpgsql security definer set search_path = public as $$
begin
  if not public.is_admin() then
    if new.role is distinct from old.role then
      new.role := old.role;
    end if;
    if new.professor_id is distinct from old.professor_id then
      new.professor_id := old.professor_id;
    end if;
    -- Só a fundadora muda as permissões da equipe.
    if new.permissoes is distinct from old.permissoes then
      new.permissoes := old.permissoes;
    end if;
  end if;
  return new;
end;
$$;
