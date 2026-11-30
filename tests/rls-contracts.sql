-- Testes da proteção da tabela de contratos (supabase/contracts.sql). Rodar na raiz, num banco vazio:
-- psql -v ON_ERROR_STOP=1 -f tests/rls-contracts.sql
\set ON_ERROR_STOP 1
\set QUIET 1
do $$ begin
  if not exists (select 1 from pg_roles where rolname='anon') then create role anon nologin; end if;
  if not exists (select 1 from pg_roles where rolname='authenticated') then create role authenticated nologin; end if;
end $$;
create schema if not exists auth;
create or replace function auth.uid() returns uuid language sql stable as $$ select nullif(current_setting('t.uid', true),'')::uuid $$;
grant usage on schema auth to anon, authenticated; grant usage on schema public to anon, authenticated;
\i supabase/contracts.sql
\i supabase/contracts.sql
-- como no Supabase, o anônimo tem permissão na tabela; quem barra é a RLS
grant select, insert, update, delete on public.contracts to anon;
\echo 'ok  o SQL roda duas vezes sem erro'

set role authenticated;
select set_config('t.uid','11111111-1111-1111-1111-111111111111',false) \gset
insert into public.contracts (titulo, texto) values ('Da Ana', 'contrato da Ana');
select set_config('t.uid','22222222-2222-2222-2222-222222222222',false) \gset
insert into public.contracts (titulo, texto) values ('Do Bruno', 'contrato do Bruno');
do $$ begin
  if (select count(*) from public.contracts)<>1 then raise exception 'FALHOU: Bruno vê contrato de outra pessoa'; end if;
  update public.contracts set texto='hackeado' where titulo='Da Ana';
  delete from public.contracts where titulo='Da Ana';
  begin insert into public.contracts (user_id, titulo, texto) values ('11111111-1111-1111-1111-111111111111','Falso','x'); raise exception 'FALHOU: Bruno criou contrato em nome da Ana';
  exception when insufficient_privilege then null; end;
end $$;
reset role;
do $$ begin if (select texto from public.contracts where titulo='Da Ana')<>'contrato da Ana' then raise exception 'FALHOU: Bruno alterou ou apagou o contrato da Ana'; end if; end $$;
\echo 'ok  cada pessoa só vê e mexe nos próprios contratos (ler, alterar, apagar, criar em nome de outro)'

set role anon;
select set_config('t.uid','',false) \gset
do $$ begin if (select count(*) from public.contracts)<>0 then raise exception 'FALHOU: anônimo vê contratos'; end if;
  begin insert into public.contracts (user_id, titulo, texto) values ('11111111-1111-1111-1111-111111111111','x','x'); raise exception 'FALHOU: anônimo gravou contrato';
  exception when insufficient_privilege or not_null_violation then null; end; end $$;
reset role;
\echo 'ok  sem login não se lê nem se grava contrato'
\echo 'TODOS OS TESTES DOS CONTRATOS PASSARAM'
