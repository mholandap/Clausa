-- Testes da contagem de uso (supabase/eventos.sql). Rodar num banco vazio: psql -v ON_ERROR_STOP=1 -f tests/eventos.sql
\set ON_ERROR_STOP 1
\set QUIET 1
do $$ begin
  if not exists (select 1 from pg_roles where rolname='anon') then create role anon nologin; end if;
  if not exists (select 1 from pg_roles where rolname='authenticated') then create role authenticated nologin; end if;
end $$;
create schema if not exists auth;
create or replace function auth.uid() returns uuid language sql stable as $$ select nullif(current_setting('t.uid', true),'')::uuid $$;
grant usage on schema auth to anon, authenticated; grant usage on schema public to anon, authenticated;
alter default privileges in schema public grant execute on functions to anon, authenticated;

\i supabase/eventos.sql
\i supabase/eventos.sql
\echo 'ok  o SQL roda duas vezes sem erro'

set role authenticated;
select set_config('t.uid','11111111-1111-1111-1111-111111111111',false) \gset
insert into public.eventos (tipo, apontamentos) values ('analise', 25);
do $$ begin
  begin insert into public.eventos (user_id, tipo) values ('22222222-2222-2222-2222-222222222222','analise'); raise exception 'FALHOU: registrou evento em nome de outra pessoa';
  exception when insufficient_privilege then null; end;
  begin insert into public.eventos (tipo) values ('texto do contrato'); raise exception 'FALHOU: aceitou tipo livre (poderia guardar conteúdo)';
  exception when check_violation then null; end;
  begin update public.eventos set apontamentos = 1; if found then raise exception 'FALHOU: usuário alterou evento'; end if;
  exception when insufficient_privilege then null; end;
  begin delete from public.eventos; raise exception 'FALHOU: usuário apagou evento';
  exception when insufficient_privilege then null; end;
end $$;
\echo 'ok  cada um só registra em nome próprio, só o tipo "analise", e não altera nem apaga'

select set_config('t.uid','22222222-2222-2222-2222-222222222222',false) \gset
do $$ begin if (select count(*) from public.eventos) <> 0 then raise exception 'FALHOU: vê evento de outra pessoa'; end if; end $$;
reset role;
set role anon;
do $$ begin begin insert into public.eventos (tipo) values ('analise'); raise exception 'FALHOU: anônimo registrou';
  exception when insufficient_privilege then null; end; end $$;
reset role;
\echo 'ok  ninguém vê o evento dos outros e quem não está logado não registra'

do $$ begin if (select count(*) from information_schema.columns where table_schema='public' and table_name='eventos') <> 5 then raise exception 'FALHOU: a tabela ganhou colunas (conteúdo?)'; end if; end $$;
\echo 'ok  a tabela só tem quem, quando, tipo e quantidade'

-- Análises sem login (supabase/eventos-anonimos.sql)
\i supabase/eventos-anonimos.sql
\i supabase/eventos-anonimos.sql
\echo 'ok  o SQL das análises sem login roda duas vezes sem erro'

set role anon;
select set_config('t.uid','',false) \gset
select public.contar_analise(9999);
do $$ begin
  begin perform count(*) from public.eventos; raise exception 'FALHOU: anônimo leu a tabela';
  exception when insufficient_privilege then null; end;
  begin insert into public.eventos (tipo) values ('analise'); raise exception 'FALHOU: anônimo inseriu direto na tabela';
  exception when insufficient_privilege then null; end;
end $$;
reset role;
do $$ begin
  if (select count(*) from public.eventos where user_id is null and apontamentos = 500) <> 1 then raise exception 'FALHOU: análise sem login não foi contada (ou não limitou a 500)'; end if;
end $$;
\echo 'ok  sem login conta pela função, com user_id vazio, e não lê nem insere direto'

set role authenticated;
select set_config('t.uid','33333333-3333-3333-3333-333333333333',false) \gset
select public.contar_analise(-5);
reset role;
do $$ begin
  if (select apontamentos from public.eventos where user_id = '33333333-3333-3333-3333-333333333333') <> 0 then raise exception 'FALHOU: logado não contou pela função'; end if;
end $$;
\echo 'ok  logado conta pela função, com o próprio id'

insert into public.eventos (user_id, tipo, apontamentos, criado_em) select null, 'analise', 1, now() from generate_series(1, 5000 - (select count(*) from public.eventos where user_id is null));
set role anon;
select set_config('t.uid','',false) \gset
do $$ begin
  begin perform public.contar_analise(1); raise exception 'FALHOU: passou do limite de 5000 anônimos por dia';
  exception when sqlstate '54000' then null; end;
end $$;
reset role;
\echo 'ok  no máximo 5000 análises sem login por dia'

\echo 'TODOS OS TESTES DE EVENTOS PASSARAM'
