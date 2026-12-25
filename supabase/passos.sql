-- Clausa: em que passo as pessoas param (só somas por dia, sem ninguém identificado).
-- Como usar: Supabase → SQL Editor → New query → cole TUDO → Run. Pode rodar de novo sem problema.
-- Guarda só: o dia, o nome do passo e quantas vezes aconteceu. Nunca quem, IP, aparelho ou contrato.

create table if not exists public.passos_dia (
  dia   date not null default (now() at time zone 'America/Sao_Paulo')::date,
  passo text not null check (passo in ('abriu_app','viu_exemplo','testar_meu','analisou','baixou_relatorio','criou_lembrete','viu_plano','clicou_plano','ajudou_sim','ajudou_nao')),
  total int  not null default 0 check (total between 0 and 20000),
  primary key (dia, passo)
);
alter table public.passos_dia enable row level security;
revoke all on public.passos_dia from anon, authenticated;

-- Única porta de entrada: soma 1 no passo do dia. Passo desconhecido é ignorado; o máximo é 20000 por passo por dia.
create or replace function public.contar_passo(passo text) returns void
language sql security definer set search_path = public as $$
  insert into public.passos_dia as p (passo, total)
  select $1, 1 where $1 in ('abriu_app','viu_exemplo','testar_meu','analisou','baixou_relatorio','criou_lembrete','viu_plano','clicou_plano','ajudou_sim','ajudou_nao')
  on conflict (dia, passo) do update set total = least(p.total + 1, 20000);
$$;
revoke all on function public.contar_passo(text) from public;
grant execute on function public.contar_passo(text) to anon, authenticated;

-- Consulta para o Pedro: os últimos 7 dias, na ordem do caminho (tire os "--" e rode quando quiser ver).
-- select passo, sum(total) as vezes from public.passos_dia
-- where dia > (now() at time zone 'America/Sao_Paulo')::date - 7
-- group by passo
-- order by array_position(array['abriu_app','viu_exemplo','testar_meu','analisou','baixou_relatorio','criou_lembrete','viu_plano','clicou_plano','ajudou_sim','ajudou_nao'], passo);
