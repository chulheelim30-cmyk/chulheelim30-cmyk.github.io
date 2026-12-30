-- SuziQ 계정 저장 사업지 (2026-12-30): 로그인한 이용자가 '저장'을 누른 사업지만. 본인만 읽고 쓴다
create table if not exists public.suji_sites (
  user_id uuid not null default auth.uid() references auth.users(id) on delete cascade,
  id text not null check (char_length(id) between 1 and 40),
  name text not null check (char_length(name) between 1 and 80),
  margin numeric,
  data jsonb not null check (jsonb_typeof(data) = 'object' and octet_length(data::text) < 40000),
  updated_at timestamptz not null default now(),
  primary key (user_id, id)
);
alter table public.suji_sites enable row level security;
revoke all on public.suji_sites from anon, public;
revoke all on public.suji_sites from authenticated;
grant select, insert, update, delete on public.suji_sites to authenticated;
drop policy if exists "own sites" on public.suji_sites;
create policy "own sites" on public.suji_sites for all to authenticated using (user_id = (select auth.uid())) with check (user_id = (select auth.uid()));
-- 1인 50개, 저장 시각은 서버 시각
create or replace function public.suji_sites_guard() returns trigger language plpgsql security invoker set search_path = '' as $$
begin
  new.updated_at := now();
  if tg_op = 'INSERT' and not exists (select 1 from public.suji_sites where user_id = new.user_id and id = new.id)
     and (select count(*) from public.suji_sites where user_id = new.user_id) >= 50 then
    raise exception 'SITES_FULL' using errcode = 'P0001';
  end if;
  return new;
end $$;
revoke all on function public.suji_sites_guard() from public, anon, authenticated;
drop trigger if exists suji_sites_guard on public.suji_sites;
create trigger suji_sites_guard before insert or update on public.suji_sites for each row execute function public.suji_sites_guard();
-- 풍년 커뮤니티 연결을 끊어도, SuziQ에 저장한 사업지가 있으면 로그인 계정을 지우지 않는다
create or replace function public.pung_social_gone() returns trigger language plpgsql security definer set search_path = '' as $$
begin
  delete from auth.users u where u.id = old.auth_uid
    and not exists (select 1 from public.suji_profiles s where s.id = u.id and (s.plan = 'pro' or s.pro_until > now()))
    and not exists (select 1 from public.suji_sites t where t.user_id = u.id);
  return old;
end $$;
