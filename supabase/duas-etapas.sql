-- Clausa: verificação em duas etapas valendo também no banco (15/12/2026).
-- Sem isto, a tela pede o código, mas quem soubesse só a senha ainda poderia pedir os dados direto à API.
-- Com isto: se a pessoa LIGOU a verificação em duas etapas, o banco só entrega os contratos e os dados
-- do escritório para uma sessão que passou pelo código (aal2). Quem não ligou continua igual (só a senha).
-- Rodar uma vez no Supabase: SQL Editor → colar tudo → Run. Pode rodar de novo sem problema.
-- (Padrão da documentação do Supabase: "Enforce MFA for users who have enrolled".)

create or replace function public.passou_duas_etapas() returns boolean
language sql stable security definer set search_path = '' as $$
  select coalesce((auth.jwt() ->> 'aal') = 'aal2', false)
      or not exists (select 1 from auth.mfa_factors f
                     where f.user_id = (select auth.uid()) and f.status = 'verified');
$$;
revoke all on function public.passou_duas_etapas() from public, anon;
grant execute on function public.passou_duas_etapas() to authenticated;

-- política "restritiva": soma-se às que já existem (não abre nada, só exige o código de quem ligou)
drop policy if exists exige_duas_etapas on public.contracts;
create policy exige_duas_etapas on public.contracts as restrictive for all to authenticated
  using ((select public.passou_duas_etapas())) with check ((select public.passou_duas_etapas()));

do $$ begin
  if to_regclass('public.escritorios') is not null then
    execute 'drop policy if exists exige_duas_etapas on public.escritorios';
    execute 'create policy exige_duas_etapas on public.escritorios as restrictive for all to authenticated using ((select public.passou_duas_etapas())) with check ((select public.passou_duas_etapas()))';
  end if;
  if to_regclass('public.membros') is not null then
    execute 'drop policy if exists exige_duas_etapas on public.membros';
    execute 'create policy exige_duas_etapas on public.membros as restrictive for all to authenticated using ((select public.passou_duas_etapas())) with check ((select public.passou_duas_etapas()))';
  end if;
  if to_regclass('public.escritorio_regras') is not null then
    execute 'drop policy if exists exige_duas_etapas on public.escritorio_regras';
    execute 'create policy exige_duas_etapas on public.escritorio_regras as restrictive for all to authenticated using ((select public.passou_duas_etapas())) with check ((select public.passou_duas_etapas()))';
  end if;
end $$;

-- Conferência (deve listar as políticas "exige_duas_etapas"):
-- select tablename, policyname, permissive from pg_policies where policyname = 'exige_duas_etapas';

-- Se alguém perder o celular: Authentication → Users → a pessoa → apagar o fator "Clausa …" (MFA factors).
-- A conta volta a pedir só a senha e a pessoa pode ligar de novo.
