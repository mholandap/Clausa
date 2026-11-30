-- Clausa: tabela de contratos salvos na nuvem (estrutura do banco em produção, conferida em 30/11/2026).
-- Criada originalmente pelo painel do Supabase; este arquivo deixa a estrutura versionada e reproduzível.
-- Pode rodar sem problema num banco que já tem a tabela: não apaga nada (create if not exists).
-- Observação: os valores padrão (default) abaixo foram reconstituídos a partir de como o app grava;
-- as colunas, os "not null", a RLS e a política são exatamente as de produção.

create table if not exists public.contracts (
  id            uuid        primary key default gen_random_uuid(),
  user_id       uuid        not null default auth.uid(),
  titulo        text        not null default '',
  texto         text        not null default '',
  decisions     jsonb       not null default '{}'::jsonb,   -- aprovações/rejeições por regra
  findings      jsonb       not null default '[]'::jsonb,   -- (reservado; o app recalcula os apontamentos)
  redrafts      jsonb       not null default '{}'::jsonb,   -- (reservado)
  pinned        boolean     not null default false,
  label         text,                                       -- etiqueta: urgente / importante / tranquilo
  criado_em     timestamptz not null default now(),
  atualizado_em timestamptz not null default now()
);

-- Proteção por linha: cada pessoa só lê, cria, altera e apaga os próprios contratos.
alter table public.contracts enable row level security;
drop policy if exists contratos_proprios_all on public.contracts;
create policy contratos_proprios_all on public.contracts
  for all using (auth.uid() = user_id) with check (auth.uid() = user_id);

grant select, insert, update, delete on public.contracts to authenticated;
