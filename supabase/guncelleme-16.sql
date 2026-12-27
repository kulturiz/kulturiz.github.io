-- =====================================================================
-- Kültürİz güncelleme 16: Tarih Kazısı "Günün kazısı" istatistikleri
--  * Günün kazısında her oyuncunun cevabı kaydedilir; bir cevabın puanı, o gün diğer oyuncuların
--    aynı cevabı ne kadar sık verdiğine göre belirlenir (çok verilen cevap az puan alır).
--  * Ham satırlar kimseye gösterilmez; yalnızca toplu sayılar (dağılım ve günün puanları) okunabilir.
-- Supabase panelinde: SQL Editor > New query > bu dosyanın tamamını yapıştır > Run
-- Birden fazla kez çalıştırmak güvenlidir.
-- =====================================================================

create table if not exists public.kazi_cevaplar (
  gun          date not null,
  istek        text not null check (char_length(istek) between 1 and 40),
  cevap        text not null check (char_length(cevap) between 1 and 120),
  kullanici_id uuid not null default auth.uid() references public.profiller(id) on delete cascade,
  puan         int  not null default 0 check (puan between 0 and 100),
  olusturma    timestamptz not null default now(),
  primary key (gun, istek, kullanici_id)
);
create index if not exists kazi_cevaplar_gun_istek on public.kazi_cevaplar (gun, istek);
alter table public.kazi_cevaplar enable row level security;

-- Üye yalnızca kendi adına, yalnızca bugün (saat dilimi payıyla ±1 gün) ve her istek için bir kez cevap ekler.
drop policy if exists "kazi_ekle" on public.kazi_cevaplar;
create policy "kazi_ekle" on public.kazi_cevaplar for insert to authenticated
  with check (kullanici_id = auth.uid() and gun between current_date - 1 and current_date + 1 and public.aktif_uye());
revoke all on public.kazi_cevaplar from anon, authenticated;
grant insert on public.kazi_cevaplar to authenticated;

-- Bir isteğe o gün verilen cevapların dağılımı (çağıran kişinin kendi cevabı hariç).
create or replace function public.kazi_dagilim(g date, i text)
returns table (cevap text, sayi int)
language sql stable security definer set search_path = public as $$
  select k.cevap, count(*)::int from public.kazi_cevaplar k
  where k.gun = g and k.istek = i and k.cevap <> '-' and k.kullanici_id is distinct from auth.uid()
  group by k.cevap;
$$;
revoke all on function public.kazi_dagilim(date, text) from public;
grant execute on function public.kazi_dagilim(date, text) to anon, authenticated;

-- Günün kazısını bitirenlerin toplam puanları (kim olduğu gösterilmez; yalnızca yüzdelik hesap için).
create or replace function public.kazi_gun_puanlar(g date)
returns table (puan int)
language sql stable security definer set search_path = public as $$
  select sum(k.puan)::int from public.kazi_cevaplar k where k.gun = g group by k.kullanici_id having count(*) >= 7;
$$;
revoke all on function public.kazi_gun_puanlar(date) from public;
grant execute on function public.kazi_gun_puanlar(date) to anon, authenticated;

-- Eski kayıtlar 60 gün sonra temizlenir (veri azaltma).
create or replace function public.kazi_temizle() returns trigger
language plpgsql security definer set search_path = public as $$
begin
  delete from public.kazi_cevaplar where gun < current_date - 60;
  return null;
end $$;
drop trigger if exists kazi_temizle on public.kazi_cevaplar;
create trigger kazi_temizle after insert on public.kazi_cevaplar for each statement execute function public.kazi_temizle();

notify pgrst, 'reload schema';
