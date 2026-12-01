-- Clausa: contagem de uso SEM conteúdo ("uma análise foi feita").
-- Como usar: Supabase → SQL Editor → New query → cole TUDO → Run. Pode rodar de novo sem problema.
-- Guarda só: quem, quando e quantos apontamentos. Nunca o texto, o título ou as cláusulas do contrato.
-- Serve para medir "usuários ativos na semana" (regra da decisão sobre a IA).

create table if not exists public.eventos (
  id          bigint generated always as identity primary key,
  user_id     uuid not null default auth.uid(),
  tipo        text not null check (tipo in ('analise')),
  apontamentos int check (apontamentos between 0 and 500),
  criado_em   timestamptz not null default now()
);
create index if not exists eventos_quando on public.eventos (criado_em desc);
alter table public.eventos enable row level security;

drop policy if exists "eventos: registra o proprio" on public.eventos;
create policy "eventos: registra o proprio" on public.eventos for insert to authenticated with check (user_id = auth.uid());
drop policy if exists "eventos: ve o proprio" on public.eventos;
create policy "eventos: ve o proprio" on public.eventos for select to authenticated using (user_id = auth.uid());
revoke all on public.eventos from anon, authenticated;
grant select, insert on public.eventos to authenticated;

-- limite contra abuso: no máximo 500 registros por pessoa por dia
create or replace function public.limite_eventos() returns trigger
language plpgsql security definer set search_path = public as $$
begin
  if (select count(*) from eventos where user_id = new.user_id and criado_em > now() - interval '1 day') >= 500 then
    raise exception 'limite diário de eventos atingido' using errcode = '54000';
  end if;
  return new;
end $$;
revoke all on function public.limite_eventos() from public, anon, authenticated;
drop trigger if exists limite_eventos on public.eventos;
create trigger limite_eventos before insert on public.eventos for each row execute function public.limite_eventos();

-- Consulta para o Pedro (rodar no SQL Editor quando quiser ver os números):
-- usuários que fizeram ao menos 1 análise em cada semana
select date_trunc('week', criado_em)::date as semana,
       count(distinct user_id) as usuarios_ativos,
       count(*) as analises
from public.eventos where tipo = 'analise'
group by 1 order by 1 desc limit 8;
