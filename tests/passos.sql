-- Testes de supabase/passos.sql. Rodar num banco vazio: psql -v ON_ERROR_STOP=1 -f tests/passos.sql
\set ON_ERROR_STOP 1
\set QUIET 1
do $$ begin
  if not exists (select 1 from pg_roles where rolname='anon') then create role anon nologin; end if;
  if not exists (select 1 from pg_roles where rolname='authenticated') then create role authenticated nologin; end if;
end $$;
grant usage on schema public to anon, authenticated;
alter default privileges in schema public grant all on tables to anon, authenticated;
\i supabase/passos.sql
\i supabase/passos.sql
\echo 'ok  o SQL roda duas vezes sem erro'
set role anon;
select public.contar_passo('abriu_app');
select public.contar_passo('abriu_app');
select public.contar_passo('texto do contrato');
select public.contar_passo(null);
do $$ begin
  begin perform count(*) from public.passos_dia; raise exception 'FALHOU: anônimo leu a tabela';
  exception when insufficient_privilege then null; end;
  begin insert into public.passos_dia (passo, total) values ('abriu_app', 9); raise exception 'FALHOU: anônimo inseriu direto';
  exception when insufficient_privilege then null; end;
end $$;
set role authenticated;
select public.contar_passo('analisou');
do $$ begin
  begin perform count(*) from public.passos_dia; raise exception 'FALHOU: logado leu a tabela';
  exception when insufficient_privilege then null; end;
end $$;
reset role;
do $$ begin
  if (select total from public.passos_dia where passo='abriu_app') <> 2 then raise exception 'FALHOU: não somou'; end if;
  if (select count(*) from public.passos_dia) <> 2 then raise exception 'FALHOU: aceitou passo desconhecido'; end if;
  if (select count(*) from information_schema.columns where table_schema='public' and table_name='passos_dia') <> 3 then raise exception 'FALHOU: a tabela ganhou colunas'; end if;
  update public.passos_dia set total = 20000 where passo='abriu_app';
  perform public.contar_passo('abriu_app');
  if (select total from public.passos_dia where passo='abriu_app') <> 20000 then raise exception 'FALHOU: passou do limite'; end if;
end $$;
\echo 'TODOS OS TESTES DE PASSOS PASSARAM'
