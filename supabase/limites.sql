-- Clausa: limites para ninguém encher o banco (proteção contra abuso no plano grátis).
-- Como usar: Supabase → SQL Editor → New query → cole TUDO → Run. Pode rodar de novo sem problema.
-- Limites (generosos para uso real):
--  • contrato: até 600 mil caracteres de texto (≈ 300 páginas) e título de até 200 caracteres;
--  • até 2.000 contratos salvos por pessoa;
--  • regras do escritório: até 300 KB.
-- Se um limite for atingido, o banco recusa só aquela gravação; nada é apagado.

create or replace function public.limite_contratos() returns trigger
language plpgsql security definer set search_path = public as $$
begin
  if length(coalesce(new.texto, '')) > 600000 then raise exception 'contrato grande demais (limite: 600 mil caracteres)' using errcode = '54000'; end if;
  if length(coalesce(new.titulo, '')) > 200 then raise exception 'título grande demais (limite: 200 caracteres)' using errcode = '54000'; end if;
  if pg_column_size(new.decisions) > 200000 then raise exception 'decisões grandes demais' using errcode = '54000'; end if;
  if tg_op = 'INSERT' and (select count(*) from contracts where user_id = new.user_id) >= 2000 then
    raise exception 'limite de 2.000 contratos salvos atingido' using errcode = '54000';
  end if;
  return new;
end $$;

create or replace function public.limite_regras() returns trigger
language plpgsql security definer set search_path = public as $$
begin
  if pg_column_size(new.regras) > 300000 then raise exception 'regras grandes demais (limite: 300 KB)' using errcode = '54000'; end if;
  return new;
end $$;

revoke all on function public.limite_contratos(), public.limite_regras() from public, anon, authenticated;

do $$ begin
  if to_regclass('public.contracts') is not null then
    drop trigger if exists limite_contratos on public.contracts;
    create trigger limite_contratos before insert or update on public.contracts for each row execute function public.limite_contratos();
  end if;
  if to_regclass('public.escritorio_regras') is not null then
    drop trigger if exists limite_regras on public.escritorio_regras;
    create trigger limite_regras before insert or update on public.escritorio_regras for each row execute function public.limite_regras();
  end if;
end $$;

select 'Pronto: limites ligados.' as resultado;
