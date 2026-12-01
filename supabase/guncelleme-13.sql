-- =====================================================================
-- Kültürİz güncelleme 13: şikayetin kötüye kullanılmasına karşı önlem ve spam sınırları
--  * Otomatik gizleme için yalnızca 7 günden eski hesapların şikayetleri sayılır
--  * Bir gönderi otomatik gizlenince ya da otomatik denetimde yakalanınca yöneticilere bildirim gider
--  * Günlük sınırlar: gönderi, yorum, beğeni, takip, şikayet
-- Supabase panelinde: SQL Editor > New query > bu dosyanın tamamını yapıştır > Run
-- Birden fazla kez çalıştırmak güvenlidir.
-- =====================================================================

-- ---------- Yöneticilere bildirim: yeni bildirim türü ----------
alter table public.bildirimler drop constraint if exists bildirimler_tur_check;
alter table public.bildirimler drop constraint if exists bildirim_tur_gecerli;
alter table public.bildirimler add constraint bildirim_tur_gecerli check (tur in (
  'begeni', 'yorum', 'yanit', 'takip', 'takip_istegi', 'takip_onay', 'yorum_begeni', 'gizlendi'));

create or replace function public.yoneticilere_bildir(yapan uuid, gid text, m text) returns void
language plpgsql security definer set search_path = public as $$
begin
  insert into public.bildirimler (alici_id, yapan_id, tur, gonderi_id, metin)
  select p.id, yapan, 'gizlendi', gid, left(coalesce(m, ''), 120)
    from public.profiller p where p.rol = 'admin' and p.id <> yapan;
end $$;
revoke all on function public.yoneticilere_bildir(uuid, text, text) from public, anon, authenticated;

-- ---------- Otomatik gizleme: yalnızca 7 günden eski hesaplar sayılır ----------
create or replace function public.oto_gizle() returns trigger
language plpgsql security definer set search_path = public as $$
declare sahip uuid;
begin
  if coalesce(new.tur, 'gonderi') <> 'gonderi' then return new; end if;
  if (select count(distinct s.kullanici_id)
        from public.sikayetler s join public.profiller p on p.id = s.kullanici_id
       where s.gonderi_id = new.gonderi_id and coalesce(s.tur, 'gonderi') = 'gonderi'
         and p.olusturma < now() - interval '7 days') >= 3 then
    select kullanici_id into sahip from public.gonderiler where id::text = new.gonderi_id and not gizlendi;
    if sahip is null then return new; end if;
    perform set_config('kulturiz.oto_gizle', '1', true);
    update public.gonderiler set gizlendi = true, gizlenme_nedeni = 'Birden fazla şikayet aldığı için yönetici incelemesine kadar gizlendi.'
      where id::text = new.gonderi_id;
    perform set_config('kulturiz.oto_gizle', '', true);
    perform public.yoneticilere_bildir(sahip, new.gonderi_id, 'Şikayetler nedeniyle otomatik gizlendi; incelemen gerekiyor.');
  end if;
  return new;
end $$;
drop trigger if exists oto_gizle on public.sikayetler;
create trigger oto_gizle after insert on public.sikayetler for each row execute function public.oto_gizle();

-- Yönetici bir gönderiyi gizleyince (ör. otomatik içerik denetimi) diğer yöneticilere de haber verilir.
create or replace function public.gizleme_bildir() returns trigger
language plpgsql security definer set search_path = public as $$
begin
  if new.gizlendi and not old.gizlendi and public.yonetici_mi() and new.gizlenme_nedeni like 'Otomatik içerik denetimi%' then
    perform public.yoneticilere_bildir(new.kullanici_id, new.id::text, new.gizlenme_nedeni);
  end if;
  return new;
end $$;
drop trigger if exists gizleme_bildir on public.gonderiler;
create trigger gizleme_bildir after update of gizlendi on public.gonderiler for each row execute function public.gizleme_bildir();

-- ---------- Günlük sınırlar (spam koruması) ----------
create or replace function public.gunluk_sinir() returns trigger
language plpgsql security definer set search_path = public as $$
declare n int; sinir int; kim uuid; ad text;
begin
  if public.yonetici_mi() then return new; end if;
  if tg_table_name = 'gonderiler' then kim := new.kullanici_id; sinir := 30; ad := 'gönderi';
    select count(*) into n from public.gonderiler where kullanici_id = kim and olusturma > now() - interval '24 hours';
  elsif tg_table_name = 'yorumlar' then kim := new.kullanici_id; sinir := 300; ad := 'yorum';
    select count(*) into n from public.yorumlar where kullanici_id = kim and olusturma > now() - interval '24 hours';
  elsif tg_table_name = 'begeniler' then kim := new.kullanici_id; sinir := 1000; ad := 'beğeni';
    select count(*) into n from public.begeniler where kullanici_id = kim and olusturma > now() - interval '24 hours';
  elsif tg_table_name = 'takipler' then kim := new.takip_eden; sinir := 200; ad := 'takip';
    select count(*) into n from public.takipler where takip_eden = kim and olusturma > now() - interval '24 hours';
  elsif tg_table_name = 'sikayetler' then kim := new.kullanici_id; sinir := 30; ad := 'şikayet';
    select count(*) into n from public.sikayetler where kullanici_id = kim and olusturma > now() - interval '24 hours';
  else return new;
  end if;
  if n >= sinir then
    raise exception 'Günlük % sınırına ulaştın (%). Yarın tekrar dene.', ad, sinir using errcode = 'P0001';
  end if;
  return new;
end $$;
do $$
declare t text;
begin
  foreach t in array array['gonderiler', 'yorumlar', 'begeniler', 'takipler', 'sikayetler'] loop
    execute format('drop trigger if exists gunluk_sinir on public.%I', t);
    execute format('create trigger gunluk_sinir before insert on public.%I for each row execute function public.gunluk_sinir()', t);
  end loop;
end $$;

notify pgrst, 'reload schema';
