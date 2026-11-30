-- Testes das regras de segurança da conta de equipe (supabase/escritorio.sql) num PostgreSQL comum.
-- Simula o Supabase: papéis anon/authenticated e auth.uid()/auth.jwt() a partir de configurações.
-- Rodar: psql -v ON_ERROR_STOP=1 -f tests/rls-escritorio.sql   (num banco vazio, como superusuário)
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
-- o Supabase dá EXECUTE ao anon por padrão em funções novas; simulamos isso para testar o "revoke"
alter default privileges in schema public grant execute on functions to anon, authenticated;

\i supabase/escritorio.sql
\i supabase/escritorio.sql
\echo 'ok  o SQL roda duas vezes sem erro'

-- Ana cria o escritório e vira admin
set role authenticated;
select set_config('t.uid','11111111-1111-1111-1111-111111111111',false), set_config('t.email','ana@x.com',false) \gset
do $$ begin perform public.criar_escritorio('Silva & Associados');
  if (select papel from public.membros where user_id=auth.uid())<>'admin' then raise exception 'FALHOU: quem cria deveria ser admin'; end if; end $$;
\echo 'ok  quem cria o escritório vira administrador'
do $$ begin begin perform public.criar_escritorio('Outro'); raise exception 'FALHOU: criou dois escritórios';
  exception when others then if sqlerrm like 'FALHOU%' then raise; end if; end; end $$;
\echo 'ok  a mesma pessoa não cria dois escritórios'

-- Bruno, de fora, não vê nada e não entra com convite errado
select set_config('t.uid','22222222-2222-2222-2222-222222222222',false), set_config('t.email','bruno@x.com',false) \gset
do $$ begin
  if (select count(*) from public.escritorios)<>0 or (select count(*) from public.membros)<>0 then raise exception 'FALHOU: quem é de fora vê dados do escritório'; end if;
  begin perform public.entrar_escritorio('convite-errado'); raise exception 'FALHOU: entrou com convite inválido';
  exception when others then if sqlerrm like 'FALHOU%' then raise; end if; end; end $$;
\echo 'ok  quem é de fora não vê nada e convite inválido é recusado'

-- Bruno entra com o convite certo e vira membro
reset role;
select convite as cod from public.escritorios \gset
set role authenticated;
select set_config('t.uid','22222222-2222-2222-2222-222222222222',false), set_config('t.email','bruno@x.com',false) \gset
select public.entrar_escritorio(:'cod') \gset
do $$ begin if (select count(*) from public.membros)<>2 then raise exception 'FALHOU: Bruno deveria ver a equipe de 2'; end if;
  if (select papel from public.membros where user_id=auth.uid())<>'membro' then raise exception 'FALHOU: convite deveria dar papel de membro'; end if; end $$;
\echo 'ok  convite certo coloca a pessoa na equipe como membro'

-- Membro não publica regras, não gera convite e não remove o admin
do $$ begin
  begin insert into public.escritorio_regras(escritorio_id, regras) select id,'[1]' from public.escritorios; raise exception 'FALHOU: membro publicou regras';
  exception when others then if sqlerrm like 'FALHOU%' then raise; end if; end;
  begin perform public.novo_convite(id) from public.escritorios; raise exception 'FALHOU: membro gerou convite';
  exception when others then if sqlerrm like 'FALHOU%' then raise; end if; end;
  delete from public.membros where user_id='11111111-1111-1111-1111-111111111111';
  if (select count(*) from public.membros where papel='admin')<>1 then raise exception 'FALHOU: membro removeu o admin'; end if; end $$;
\echo 'ok  membro não publica regras, não gera convite e não remove o admin'

-- Admin publica regras; membro lê
select set_config('t.uid','11111111-1111-1111-1111-111111111111',false) \gset
insert into public.escritorio_regras(escritorio_id, regras) select id,'[{"id":"r1"},{"id":"r2"}]' from public.escritorios;
select set_config('t.uid','22222222-2222-2222-2222-222222222222',false) \gset
do $$ begin if (select jsonb_array_length(regras) from public.escritorio_regras)<>2 then raise exception 'FALHOU: membro não leu as regras'; end if; end $$;
\echo 'ok  admin publica regras e a equipe lê'

-- Carla, de fora, não vê regras nem equipe
select set_config('t.uid','33333333-3333-3333-3333-333333333333',false) \gset
do $$ begin if (select count(*) from public.escritorio_regras)<>0 or (select count(*) from public.membros)<>0 then raise exception 'FALHOU: pessoa de fora vê regras ou equipe'; end if; end $$;
\echo 'ok  pessoa de fora não vê regras nem equipe'

-- Bruno sai sozinho; admin exclui o escritório (membros saem em cascata)
select set_config('t.uid','22222222-2222-2222-2222-222222222222',false) \gset
delete from public.membros where user_id=auth.uid();
select set_config('t.uid','11111111-1111-1111-1111-111111111111',false) \gset
delete from public.escritorios;
reset role;
do $$ begin if (select count(*) from public.escritorios)<>0 or (select count(*) from public.membros)<>0 then raise exception 'FALHOU: exclusão do escritório deixou restos'; end if; end $$;
\echo 'ok  membro sai sozinho e exclusão do escritório apaga a equipe'

-- Anônimo não executa as funções
set role anon;
do $$ begin begin perform public.criar_escritorio('x'); raise exception 'FALHOU: anônimo executou criar_escritorio';
  exception when insufficient_privilege then null; end; end $$;
reset role;
\echo 'ok  quem não está logado não executa as funções'
\echo 'TODOS OS TESTES DE SEGURANÇA PASSARAM'
