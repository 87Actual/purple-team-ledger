-- ForgeHQ Supabase SQL
-- Generated for: TrailMate
-- Review before running in the Supabase SQL editor.

-- Your Row Level Security notes, shown for review only. Policies below come from your explicit
-- choices, never from this text.
-- users can only see their own rows; no public read
-- create table public.pwned_by_rls_note(x int);
-- --

-- Shared trigger to keep updated_at current
create or replace function public.set_updated_at()
returns trigger as $$
begin
  new.updated_at = now();
  return new;
end;
$$ language plpgsql;

-- Table: trips
create table if not exists public.trips (
  id uuid primary key default gen_random_uuid(),
  user_id uuid references auth.users(id) on delete cascade,
  name text,
  note text, -- unrecognised type replaced with text; adjust after review
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);

drop trigger if exists set_trips_updated_at on public.trips;
create trigger set_trips_updated_at
  before update on public.trips
  for each row execute function public.set_updated_at();

alter table public.trips enable row level security;

create policy "trips_select_own" on public.trips
  for select using (auth.uid() = user_id);

create policy "trips_insert_own" on public.trips
  for insert with check (auth.uid() = user_id);

create policy "trips_update_own" on public.trips
  for update using (auth.uid() = user_id);

create policy "trips_delete_own" on public.trips
  for delete using (auth.uid() = user_id);

-- Table: entries
create table if not exists public.entries (
  id uuid primary key default gen_random_uuid(),
  user_id uuid references auth.users(id) on delete cascade,
  trip_id uuid,
  body text,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);

drop trigger if exists set_entries_updated_at on public.entries;
create trigger set_entries_updated_at
  before update on public.entries
  for each row execute function public.set_updated_at();

alter table public.entries enable row level security;

create policy "entries_select_own" on public.entries
  for select using (auth.uid() = user_id);

create policy "entries_insert_own" on public.entries
  for insert with check (auth.uid() = user_id);

create policy "entries_update_own" on public.entries
  for update using (auth.uid() = user_id);

create policy "entries_delete_own" on public.entries
  for delete using (auth.uid() = user_id);

-- Storage buckets
insert into storage.buckets (id, name, public)
values ('private-docs', 'private-docs', false)
on conflict (id) do nothing;

-- Private: each user can only read, upload and delete files under "<their user id>/", e.g. "<user id>/photo.jpg".
create policy "private_docs_owner_read" on storage.objects
  for select to authenticated using (bucket_id = 'private-docs' and (storage.foldername(name))[1] = auth.uid()::text);

create policy "private_docs_owner_insert" on storage.objects
  for insert to authenticated with check (bucket_id = 'private-docs' and (storage.foldername(name))[1] = auth.uid()::text);

create policy "private_docs_owner_delete" on storage.objects
  for delete to authenticated using (bucket_id = 'private-docs' and (storage.foldername(name))[1] = auth.uid()::text);

-- Auth rules (configure in Supabase Authentication settings, not pure SQL):
-- email/password
