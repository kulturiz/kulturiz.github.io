-- =====================================================================
-- Kültürİz güncelleme 17: yorumlara GIF
-- Yorumlara GIPHY'den seçilen bir GIF eklenebilir. Güvenlik için yalnızca
-- https://media.giphy.com/media/<kimlik>/200.webp (ya da .gif) biçimindeki adresler kabul edilir;
-- başka bir bağlantı ya da dosya bu alana yazılamaz. Yalnızca GIF'ten oluşan yorum da yazılabilir.
-- Supabase > SQL Editor'de bir kez çalıştır. Tekrar çalıştırmak zararsızdır.
-- =====================================================================
alter table public.yorumlar add column if not exists gif text;

-- Eski kural: metin 1-500 karakter. Yeni kural: metin en fazla 500 karakter; metin ya da GIF'ten biri dolu olmalı.
alter table public.yorumlar drop constraint if exists yorumlar_metin_check;
alter table public.yorumlar drop constraint if exists yorum_metin_veya_gif;
alter table public.yorumlar add constraint yorum_metin_veya_gif
  check (char_length(metin) <= 500 and (char_length(btrim(metin)) >= 1 or gif is not null));

alter table public.yorumlar drop constraint if exists yorum_gif_giphy;
alter table public.yorumlar add constraint yorum_gif_giphy
  check (gif is null or gif ~ '^https://media\.giphy\.com/media/[A-Za-z0-9]{5,40}/200\.(webp|gif)$');

grant select (gif) on public.yorumlar to anon, authenticated;
grant insert (gif) on public.yorumlar to authenticated;
