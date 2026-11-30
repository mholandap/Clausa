-- Testes dos limites (supabase/limites.sql). Rodar na raiz, num banco vazio: psql -v ON_ERROR_STOP=1 -f tests/limites.sql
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
create table if not exists public.contracts (id uuid primary key default gen_random_uuid(), user_id uuid not null default auth.uid(), titulo text, texto text, decisions jsonb default '{}', atualizado_em timestamptz default now());
alter table public.contracts enable row level security;
drop policy if exists "dono" on public.contracts;
create policy "dono" on public.contracts for all to authenticated using (user_id = auth.uid()) with check (user_id = auth.uid());
grant select, insert, update, delete on public.contracts to authenticated;
\i supabase/escritorio.sql
\i supabase/limites.sql
\i supabase/limites.sql
set role authenticated;
select set_config('t.uid','11111111-1111-1111-1111-111111111111',false) \gset
insert into public.contracts (titulo, texto) values ('normal', repeat('a', 100000));
\echo 'ok  contrato normal (100 mil caracteres) é aceito'
do $$ begin begin insert into public.contracts (titulo, texto) values ('gigante', repeat('a', 600001)); raise exception 'FALHOU: aceitou contrato gigante';
  exception when program_limit_exceeded then null; end; end $$;
\echo 'ok  contrato acima de 600 mil caracteres é recusado'
do $$ begin begin insert into public.contracts (titulo, texto) values (repeat('t', 201), 'x'); raise exception 'FALHOU: aceitou título gigante';
  exception when program_limit_exceeded then null; end; end $$;
\echo 'ok  título acima de 200 caracteres é recusado'
reset role;
insert into public.contracts (user_id, titulo, texto) select '22222222-2222-2222-2222-222222222222', 'c'||g, 'x' from generate_series(1,2000) g;
set role authenticated;
select set_config('t.uid','22222222-2222-2222-2222-222222222222',false) \gset
do $$ begin begin insert into public.contracts (titulo, texto) values ('2001º', 'x'); raise exception 'FALHOU: passou de 2.000 contratos';
  exception when program_limit_exceeded then null; end;
  update public.contracts set texto='editado' where titulo='c1'; end $$;
\echo 'ok  a pessoa com 2.000 contratos não cria mais, mas continua editando'
reset role;
\echo 'TODOS OS TESTES DE LIMITES PASSARAM'
