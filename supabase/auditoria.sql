-- Clausa: log de auditoria (quem fez o quê e quando).
-- Como usar: Supabase → SQL Editor → New query → cole TUDO → Run. Pode rodar de novo sem problema.
-- Rode DEPOIS do escritorio.sql (usa a função sou_admin).
--
-- Regras:
--  • Grava só METADADOS: ação, tabela, id do registro, usuário, data e hora. Nunca o texto do contrato,
--    nunca as regras, nunca o código de convite.
--  • Ninguém grava no log pela internet: só os gatilhos do próprio banco.
--  • Cada pessoa vê o próprio histórico; o administrador do escritório vê o histórico do escritório.
--  • Guarda 12 meses.

create table if not exists public.auditoria (
  id            bigint generated always as identity primary key,
  quando        timestamptz not null default now(),
  usuario       uuid,
  email         text,
  acao          text not null,            -- INSERT, UPDATE ou DELETE
  tabela        text not null,
  registro      text,                     -- id do registro alterado
  escritorio_id uuid,
  detalhes      jsonb                     -- só metadados (ex.: tamanho do texto, quantidade de regras)
);
create index if not exists auditoria_usuario_quando on public.auditoria (usuario, quando desc);
create index if not exists auditoria_escritorio_quando on public.auditoria (escritorio_id, quando desc);
alter table public.auditoria enable row level security;

drop policy if exists "aud: ve o proprio ou do escritorio" on public.auditoria;
create policy "aud: ve o proprio ou do escritorio" on public.auditoria for select to authenticated
  using (usuario = auth.uid() or (escritorio_id is not null and public.sou_admin(escritorio_id)));
revoke all on public.auditoria from anon, authenticated;
grant select on public.auditoria to authenticated;

create or replace function public.auditar() returns trigger
language plpgsql security definer set search_path = public as $$
declare
  r   jsonb := to_jsonb(coalesce(new, old));
  det jsonb;
  esc uuid;
begin
  -- upsert do app sem mudança real (só a data de atualização): não registra
  if tg_op = 'UPDATE' and (to_jsonb(new) - 'atualizado_em') = (to_jsonb(old) - 'atualizado_em') then
    return new;
  end if;
  -- metadados por tabela (nunca o conteúdo)
  if tg_table_name = 'contracts' then
    det := jsonb_build_object('tamanho_texto', length(r ->> 'texto'), 'decisoes', jsonb_typeof(r -> 'decisions'));
  elsif tg_table_name = 'escritorio_regras' then
    det := jsonb_build_object('qtd_regras', case when jsonb_typeof(r -> 'regras') = 'array' then jsonb_array_length(r -> 'regras') end);
  elsif tg_table_name = 'membros' then
    det := jsonb_build_object('membro', r ->> 'email', 'papel', r ->> 'papel');
  elsif tg_table_name = 'escritorios' then
    det := jsonb_build_object('nome', r ->> 'nome');
  end if;
  esc := case when tg_table_name = 'escritorios' then (r ->> 'id')::uuid
              when r ? 'escritorio_id' then (r ->> 'escritorio_id')::uuid end;
  insert into auditoria (usuario, email, acao, tabela, registro, escritorio_id, detalhes)
  values (auth.uid(), auth.jwt() ->> 'email', tg_op, tg_table_name,
          coalesce(r ->> 'id', r ->> 'user_id', r ->> 'escritorio_id'), esc, det);
  -- limpeza: registros com mais de 12 meses (de vez em quando, para não pesar)
  if random() < 0.01 then delete from auditoria where quando < now() - interval '12 months'; end if;
  return coalesce(new, old);
end $$;
revoke all on function public.auditar() from public, anon, authenticated;

-- liga o log nas tabelas que existirem
do $$
declare t text;
begin
  foreach t in array array['contracts','escritorios','membros','escritorio_regras'] loop
    if to_regclass('public.' || t) is not null then
      execute format('drop trigger if exists auditar_%1$s on public.%1$I', t);
      execute format('create trigger auditar_%1$s after insert or update or delete on public.%1$I for each row execute function public.auditar()', t);
    end if;
  end loop;
end $$;

-- Conferência de segurança: tabelas públicas SEM proteção por linha (RLS). Deve vir vazio.
select coalesce(string_agg(c.relname, ', '), 'nenhuma — todas as tabelas têm RLS') as "tabelas sem RLS (deve ser nenhuma)"
from pg_class c join pg_namespace n on n.oid = c.relnamespace
where n.nspname = 'public' and c.relkind = 'r' and not c.relrowsecurity;
