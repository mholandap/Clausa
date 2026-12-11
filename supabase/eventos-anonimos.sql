-- Clausa: contar também as análises feitas SEM login (continua sem nenhum conteúdo).
-- Como usar: Supabase → SQL Editor → New query → cole TUDO → Run. Pode rodar de novo sem problema.
-- Rode depois de supabase/eventos.sql (que já foi rodado em 02/12).
-- Guarda só: tipo ("analise"), quantos apontamentos, quando e, se a pessoa estiver logada, o id da conta.
-- Nunca o texto, o título, o nome, o e-mail ou o IP.

-- 1. Quem não está logado fica com user_id vazio (nulo).
alter table public.eventos alter column user_id drop not null;

-- 2. Única porta de entrada para contar uma análise (logado ou não). Não devolve nada.
create or replace function public.contar_analise(apontamentos int) returns void
language sql security definer set search_path = public as $$
  insert into public.eventos (user_id, tipo, apontamentos)
  values (auth.uid(), 'analise', least(greatest(coalesce($1, 0), 0), 500));
$$;
revoke all on function public.contar_analise(int) from public;
grant execute on function public.contar_analise(int) to anon, authenticated;

-- 3. Limite contra abuso: 500 por pessoa por dia; sem login, no máximo 5000 por dia no total.
create or replace function public.limite_eventos() returns trigger
language plpgsql security definer set search_path = public as $$
begin
  if new.user_id is null then
    if (select count(*) from eventos where user_id is null and criado_em > now() - interval '1 day') >= 5000 then
      raise exception 'limite diário de eventos anônimos atingido' using errcode = '54000';
    end if;
  elsif (select count(*) from eventos where user_id = new.user_id and criado_em > now() - interval '1 day') >= 500 then
    raise exception 'limite diário de eventos atingido' using errcode = '54000';
  end if;
  return new;
end $$;
revoke all on function public.limite_eventos() from public, anon, authenticated;

-- 4. Quem não está logado continua sem NENHUM acesso direto à tabela (nem leitura).
revoke all on public.eventos from anon;

-- Consulta para o Pedro (tire os "--" e rode no SQL Editor quando quiser ver os números):
-- select date_trunc('week', criado_em)::date as semana,
--        count(*) filter (where user_id is not null) as analises_com_login,
--        count(*) filter (where user_id is null)     as analises_sem_login,
--        count(distinct user_id)                     as usuarios_ativos
-- from public.eventos where tipo = 'analise'
-- group by 1 order by 1 desc limit 8;
