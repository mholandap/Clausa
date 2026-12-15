-- Testes da verificação em duas etapas no banco (supabase/duas-etapas.sql). Rodar na raiz, num banco vazio:
-- psql -v ON_ERROR_STOP=1 -f tests/duas-etapas.sql
\set ON_ERROR_STOP 1
\set QUIET 1
do $$ begin
  if not exists (select 1 from pg_roles where rolname='anon') then create role anon nologin; end if;
  if not exists (select 1 from pg_roles where rolname='authenticated') then create role authenticated nologin; end if;
end $$;
create schema if not exists auth;
create or replace function auth.uid() returns uuid language sql stable as $$ select nullif(current_setting('t.uid', true),'')::uuid $$;
create or replace function auth.jwt() returns jsonb language sql stable as $$ select jsonb_build_object('aal', coalesce(nullif(current_setting('t.aal', true),''),'aal1')) $$;
create table if not exists auth.mfa_factors (id uuid primary key default gen_random_uuid(), user_id uuid not null, status text not null);
grant usage on schema auth to anon, authenticated; grant usage on schema public to anon, authenticated;
\i supabase/contracts.sql
\i supabase/duas-etapas.sql
\i supabase/duas-etapas.sql
\echo 'ok  o SQL roda duas vezes sem erro (sem as tabelas do escritório)'

-- Ana ligou a verificação; Bruno não
insert into auth.mfa_factors (user_id, status) values ('11111111-1111-1111-1111-111111111111','verified'),('22222222-2222-2222-2222-222222222222','unverified');
set role authenticated;
select set_config('t.uid','11111111-1111-1111-1111-111111111111',false), set_config('t.aal','aal2',false) \gset
insert into public.contracts (titulo, texto) values ('Da Ana', 'contrato da Ana');
select set_config('t.uid','22222222-2222-2222-2222-222222222222',false), set_config('t.aal','aal1',false) \gset
insert into public.contracts (titulo, texto) values ('Do Bruno', 'contrato do Bruno');
do $$ begin if (select count(*) from public.contracts)<>1 then raise exception 'FALHOU: quem não ligou a verificação perdeu o acesso aos próprios contratos'; end if; end $$;
\echo 'ok  quem não ligou a verificação continua entrando só com a senha'

-- alguém com a senha da Ana, mas sem o código (sessão aal1)
select set_config('t.uid','11111111-1111-1111-1111-111111111111',false), set_config('t.aal','aal1',false) \gset
do $$ begin
  if (select count(*) from public.contracts)<>0 then raise exception 'FALHOU: só com a senha, sem o código, leu os contratos'; end if;
  update public.contracts set texto='hackeado';
  delete from public.contracts;
  begin insert into public.contracts (titulo, texto) values ('Falso','x'); raise exception 'FALHOU: só com a senha, gravou contrato';
  exception when insufficient_privilege then null; end;
end $$;
select set_config('t.aal','aal2',false) \gset
do $$ begin if (select texto from public.contracts where titulo='Da Ana')<>'contrato da Ana' then raise exception 'FALHOU: com o código, a Ana não vê o contrato intacto'; end if; end $$;
reset role;
\echo 'ok  com a verificação ligada, só a sessão que passou pelo código lê ou mexe nos contratos'

set role anon;
do $$ begin begin perform public.passou_duas_etapas(); raise exception 'FALHOU: anônimo executa a função';
  exception when insufficient_privilege then null; end; end $$;
reset role;
\echo 'ok  anônimo não executa a função'
\echo 'TODOS OS TESTES DA VERIFICAÇÃO EM DUAS ETAPAS PASSARAM'
