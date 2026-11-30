-- Testes do log de auditoria (supabase/auditoria.sql) num PostgreSQL comum, simulando o Supabase.
-- Rodar na raiz do repositório, num banco vazio: psql -v ON_ERROR_STOP=1 -f tests/auditoria.sql
\set ON_ERROR_STOP 1
\set QUIET 1
do $$ begin
  if not exists (select 1 from pg_roles where rolname='anon') then create role anon nologin; end if;
  if not exists (select 1 from pg_roles where rolname='authenticated') then create role authenticated nologin; end if;
end $$;
create schema if not exists auth;
create or replace function auth.uid() returns uuid language sql stable as $$ select nullif(current_setting('t.uid', true),'')::uuid $$;
create or replace function auth.jwt() returns jsonb language sql stable as $$ select jsonb_build_object('email', current_setting('t.email', true)) $$;
grant usage on schema auth to anon, authenticated; grant usage on schema public to anon, authenticated;
alter default privileges in schema public grant execute on functions to anon, authenticated;

-- tabela de contratos como no app (cada um só vê os próprios)
create table if not exists public.contracts (
  id uuid primary key, user_id uuid not null default auth.uid(), titulo text, texto text, decisions jsonb default '{}',
  pinned boolean default false, label text, criado_em timestamptz default now(), atualizado_em timestamptz default now());
alter table public.contracts enable row level security;
drop policy if exists "dono" on public.contracts;
create policy "dono" on public.contracts for all to authenticated using (user_id = auth.uid()) with check (user_id = auth.uid());
grant select, insert, update, delete on public.contracts to authenticated;

\i supabase/escritorio.sql
\i supabase/auditoria.sql
\i supabase/auditoria.sql
\echo 'ok  o SQL roda duas vezes sem erro'

set role authenticated;
select set_config('t.uid','11111111-1111-1111-1111-111111111111',false), set_config('t.email','ana@x.com',false) \gset
insert into public.contracts (id, titulo, texto) values ('aaaaaaaa-0000-0000-0000-000000000001','Contrato X','SEGREDO DO CLIENTE: multa de R$ 1 milhão');
reset role;
do $$ begin
  if (select count(*) from public.auditoria where tabela='contracts' and acao='INSERT')<>1 then raise exception 'FALHOU: inserir contrato não gerou log'; end if;
  if exists (select 1 from public.auditoria where auditoria::text ilike '%SEGREDO%' or auditoria::text ilike '%Contrato X%') then raise exception 'FALHOU: o log guardou conteúdo do contrato'; end if;
end $$;
\echo 'ok  inserir contrato gera log SEM o conteúdo (nem texto, nem título)'

set role authenticated;
select set_config('t.uid','11111111-1111-1111-1111-111111111111',false) \gset
update public.contracts set atualizado_em = now() + interval '1 minute' where id='aaaaaaaa-0000-0000-0000-000000000001';
update public.contracts set texto = texto || ' (v2)' where id='aaaaaaaa-0000-0000-0000-000000000001';
reset role;
do $$ begin if (select count(*) from public.auditoria where tabela='contracts' and acao='UPDATE')<>1 then raise exception 'FALHOU: esperado 1 log de UPDATE (salvar sem mudança não registra)'; end if; end $$;
\echo 'ok  salvar sem mudança não polui o log; mudança real é registrada'

-- escritório: Ana cria, Bruno entra, Ana publica regras
set role authenticated;
select set_config('t.uid','11111111-1111-1111-1111-111111111111',false), set_config('t.email','ana@x.com',false) \gset
select (public.criar_escritorio('Silva & Associados')).id as esc \gset
reset role;
select convite as cod from public.escritorios \gset
set role authenticated;
select set_config('t.uid','22222222-2222-2222-2222-222222222222',false), set_config('t.email','bruno@x.com',false) \gset
select public.entrar_escritorio(:'cod') \gset
insert into public.contracts (id, titulo, texto) values ('bbbbbbbb-0000-0000-0000-000000000002','Do Bruno','texto do bruno');
select set_config('t.uid','11111111-1111-1111-1111-111111111111',false), set_config('t.email','ana@x.com',false) \gset
insert into public.escritorio_regras (escritorio_id, regras) values (:'esc','[{"id":"r1"},{"id":"r2"}]');
reset role;
do $$ begin
  if not exists (select 1 from public.auditoria where tabela='escritorio_regras' and detalhes->>'qtd_regras'='2') then raise exception 'FALHOU: publicar regras não gerou log'; end if;
  if exists (select 1 from public.auditoria where auditoria::text like '%' || (select convite from public.escritorios) || '%') then raise exception 'FALHOU: o log guardou o código de convite'; end if;
end $$;
\echo 'ok  criar escritório, entrar na equipe e publicar regras ficam registrados (sem o convite)'

-- quem vê o quê
set role authenticated;
select set_config('t.uid','22222222-2222-2222-2222-222222222222',false) \gset
do $$ begin if exists (select 1 from public.auditoria where usuario is distinct from auth.uid()) then raise exception 'FALHOU: membro vê log de outra pessoa'; end if;
  if (select count(*) from public.auditoria)=0 then raise exception 'FALHOU: membro não vê o próprio log'; end if; end $$;
select set_config('t.uid','11111111-1111-1111-1111-111111111111',false) \gset
do $$ begin if not exists (select 1 from public.auditoria where tabela='membros' and detalhes->>'membro'='bruno@x.com') then raise exception 'FALHOU: admin não vê o log do escritório'; end if; end $$;
select set_config('t.uid','33333333-3333-3333-3333-333333333333',false) \gset
do $$ begin if (select count(*) from public.auditoria)<>0 then raise exception 'FALHOU: pessoa de fora vê o log'; end if; end $$;
\echo 'ok  cada um vê o próprio histórico; o admin vê o do escritório; quem é de fora não vê nada'

-- ninguém mexe no log pela internet
select set_config('t.uid','11111111-1111-1111-1111-111111111111',false) \gset
do $$ begin
  begin insert into public.auditoria (acao, tabela) values ('INSERT','falso'); raise exception 'FALHOU: usuário gravou no log';
  exception when insufficient_privilege then null; end;
  begin delete from public.auditoria; raise exception 'FALHOU: usuário apagou o log';
  exception when insufficient_privilege then null; end;
end $$;
reset role;
\echo 'ok  ninguém grava nem apaga o log pela internet'

do $$ begin if exists (select 1 from pg_class c join pg_namespace n on n.oid=c.relnamespace where n.nspname='public' and c.relkind='r' and not c.relrowsecurity)
  then raise exception 'FALHOU: há tabela pública sem RLS'; end if; end $$;
\echo 'ok  todas as tabelas públicas têm RLS'
\echo 'TODOS OS TESTES DE AUDITORIA PASSARAM'
