-- Mantém o projeto do Supabase (plano grátis) ativo.
-- A tarefa .github/workflows/manter-banco-ativo.yml chama a função manter_ativo() todo dia.
-- Ela grava uma única linha com a data e a hora: nenhum dado de usuário é lido ou guardado.
-- Rodar uma vez no SQL Editor do Supabase.

create table if not exists public.batimento (
  id int primary key default 1 check (id = 1),
  em timestamptz not null default now(),
  vezes bigint not null default 0
);

alter table public.batimento enable row level security;
-- Sem políticas: ninguém lê nem escreve direto na tabela; só a função abaixo.

create or replace function public.manter_ativo()
returns timestamptz
language sql
security definer
set search_path = public
as $$
  insert into public.batimento (id, em, vezes) values (1, now(), 1)
  on conflict (id) do update set em = now(), vezes = public.batimento.vezes + 1
  returning em;
$$;

revoke all on function public.manter_ativo() from public;
grant execute on function public.manter_ativo() to anon, authenticated;
