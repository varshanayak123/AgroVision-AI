create table if not exists public.scan_history (
  id uuid primary key default gen_random_uuid(),
  client_id uuid not null,
  crop_name text not null,
  disease_name text not null,
  confidence numeric(4,1) not null check (confidence between 0 and 100),
  symptoms text not null default '',
  prevention_tips text not null default '',
  created_at timestamptz not null default now()
);
create index if not exists scan_history_client_idx on public.scan_history (client_id, created_at desc);
-- RLS on with no policies: browsers cannot access the table; only the backend's secret key can.
alter table public.scan_history enable row level security;
grant select, insert on public.scan_history to service_role;
