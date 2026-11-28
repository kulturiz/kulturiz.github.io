-- =====================================================================
-- Kültürİz güncelleme 12: telif ve içerik güvenliği
--  * Gönderide fotoğraf/metin kaynağı ve "bu içerik bana ait" onayı
--  * Gönderi gizleme (moderasyon): yönetici gizler; 3 farklı kişi şikayet edince otomatik gizlenir
--  * Telif hakkı / içerik kaldırma bildirimleri (üye olmayanlar da gönderebilir)
-- Supabase panelinde: SQL Editor > New query > bu dosyanın tamamını yapıştır > Run
-- Birden fazla kez çalıştırmak güvenlidir.
-- =====================================================================

-- ---------- Kaynak ve özgünlük onayı ----------
alter table public.gonderiler add column if not exists kaynak text not null default 'Kendi çekimim';
alter table public.gonderiler add column if not exists hak_onayi boolean not null default false;
alter table public.gonderiler drop constraint if exists kaynak_gecerli;
alter table public.gonderiler add constraint kaynak_gecerli check (char_length(kaynak) between 1 and 200);
grant select (kaynak, hak_onayi) on public.gonderiler to anon, authenticated;
grant insert (kaynak, hak_onayi) on public.gonderiler to authenticated;
grant update (kaynak, hak_onayi) on public.gonderiler to authenticated;

-- ---------- Gizleme (moderasyon) ----------
alter table public.gonderiler add column if not exists gizlendi boolean not null default false;
alter table public.gonderiler add column if not exists gizlenme_nedeni text not null default '';
grant select (gizlendi, gizlenme_nedeni) on public.gonderiler to anon, authenticated;
grant update (gizlendi, gizlenme_nedeni) on public.gonderiler to authenticated;

-- Gizlenen gönderiyi yalnızca sahibi ve yönetici görür.
drop policy if exists "gonderiler_oku" on public.gonderiler;
create policy "gonderiler_oku" on public.gonderiler for select
  using (public.profil_gorulebilir(kullanici_id) and (not gizlendi or kullanici_id = auth.uid() or public.yonetici_mi()));

-- Gönderi korunur: sahibi, kimliği, tarihi değişmez; gizleme yalnızca yöneticiye (ya da otomatik moderasyona) aittir.
create or replace function public.gonderi_koru() returns trigger
language plpgsql as $$
begin
  new.id := old.id;
  new.kullanici_id := old.kullanici_id;
  new.olusturma := old.olusturma;
  if not public.yonetici_mi() and coalesce(current_setting('kulturiz.oto_gizle', true), '') <> '1' then
    new.gizlendi := old.gizlendi;
    new.gizlenme_nedeni := old.gizlenme_nedeni;
  end if;
  -- Yalnızca gizleme durumu değiştiyse "düzenlendi" işareti konmaz.
  if (new.yer, new.konum, new.kategori, new.enlem, new.boylam, new.notu, new.medya, new.kaynak)
     is distinct from (old.yer, old.konum, old.kategori, old.enlem, old.boylam, old.notu, old.medya, old.kaynak) then
    new.duzenlendi := now();
  else
    new.duzenlendi := old.duzenlendi;
  end if;
  return new;
end $$;
drop trigger if exists gonderi_koru on public.gonderiler;
create trigger gonderi_koru before update on public.gonderiler for each row execute function public.gonderi_koru();

-- 3 farklı üye aynı gönderiyi şikayet edince gönderi yönetici bakana kadar otomatik gizlenir.
create or replace function public.oto_gizle() returns trigger
language plpgsql security definer set search_path = public as $$
begin
  if coalesce(new.tur, 'gonderi') = 'gonderi'
     and (select count(distinct kullanici_id) from public.sikayetler where gonderi_id = new.gonderi_id and coalesce(tur, 'gonderi') = 'gonderi') >= 3 then
    perform set_config('kulturiz.oto_gizle', '1', true);
    update public.gonderiler set gizlendi = true, gizlenme_nedeni = 'Birden fazla şikayet aldığı için yönetici incelemesine kadar gizlendi.'
      where id::text = new.gonderi_id and not gizlendi;
    perform set_config('kulturiz.oto_gizle', '', true);
  end if;
  return new;
end $$;
drop trigger if exists oto_gizle on public.sikayetler;
create trigger oto_gizle after insert on public.sikayetler for each row execute function public.oto_gizle();

-- ---------- Telif hakkı / içerik kaldırma bildirimleri ----------
create table if not exists public.telif_bildirimleri (
  id         uuid primary key default gen_random_uuid(),
  ad         text not null check (char_length(btrim(ad)) between 2 and 80),
  eposta     text not null check (eposta ~ '^[^@\s]+@[^@\s]+\.[^@\s]+$' and char_length(eposta) <= 120),
  baglanti   text not null default '' check (char_length(baglanti) <= 300),
  aciklama   text not null check (char_length(btrim(aciklama)) between 10 and 2000),
  hak_sahibi boolean not null default false,
  olusturma  timestamptz not null default now()
);
alter table public.telif_bildirimleri enable row level security;
drop policy if exists "telif_gonder" on public.telif_bildirimleri;
create policy "telif_gonder" on public.telif_bildirimleri for insert to anon, authenticated with check (hak_sahibi);
drop policy if exists "telif_oku" on public.telif_bildirimleri;
create policy "telif_oku" on public.telif_bildirimleri for select to authenticated using (public.yonetici_mi());
drop policy if exists "telif_sil" on public.telif_bildirimleri;
create policy "telif_sil" on public.telif_bildirimleri for delete to authenticated using (public.yonetici_mi());
revoke all on public.telif_bildirimleri from anon, authenticated;
grant insert on public.telif_bildirimleri to anon, authenticated;
grant select, delete on public.telif_bildirimleri to authenticated;

-- Kötüye kullanıma karşı: saatte en fazla 20 bildirim; zaman sunucudan alınır.
create or replace function public.telif_tetik() returns trigger
language plpgsql security definer set search_path = public as $$
begin
  if (select count(*) from public.telif_bildirimleri where olusturma > now() - interval '1 hour') >= 20 then
    raise exception 'Şu an çok fazla bildirim var. Biraz sonra tekrar dene.' using errcode = 'P0001';
  end if;
  new.olusturma := now();
  return new;
end $$;
drop trigger if exists telif_tetik on public.telif_bildirimleri;
create trigger telif_tetik before insert on public.telif_bildirimleri for each row execute function public.telif_tetik();

notify pgrst, 'reload schema';
