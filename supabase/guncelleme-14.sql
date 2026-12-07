-- =====================================================================
-- Kültürİz güncelleme 14: veri azaltma (KVKK ölçülülük ilkesi)
--  * Doğum tarihi artık toplanmaz; yerine "13 yaşından büyüğüm" onayı alınır.
--  * Okul numarası artık toplanmaz.
--  * Daha önce kaydedilmiş doğum tarihleri ve okul numaraları kalıcı olarak silinir.
-- Supabase panelinde: SQL Editor > New query > bu dosyanın tamamını yapıştır > Run
-- Birden fazla kez çalıştırmak güvenlidir.
-- =====================================================================

alter table public.profiller add column if not exists yas_onayi boolean not null default false;

-- Mevcut üyeler: doğum tarihine göre 13 yaşını geçmiş olanların onayı işaretlenir, sonra tarih ve okul numarası silinir.
update public.profiller set yas_onayi = true where not yas_onayi and dogum_tarihi is not null and public.yas_uygun(dogum_tarihi);
update public.profiller set dogum_tarihi = null, okul_no = null where dogum_tarihi is not null or okul_no is not null;

grant update (yas_onayi) on public.profiller to authenticated;
revoke update (dogum_tarihi, okul_no) on public.profiller from authenticated;

-- Kişinin kendi gizli bilgileri
create or replace function public.benim_bilgilerim() returns json
language sql stable security definer set search_path = public as $$
  select json_build_object('yas_onayi', yas_onayi, 'okul', okul, 'sube', sube)
  from public.profiller where id = auth.uid();
$$;
revoke all on function public.benim_bilgilerim() from public, anon;
grant execute on function public.benim_bilgilerim() to authenticated;

-- Kayıt: 13 yaş onayı zorunlu; doğum tarihi ve okul numarası kaydedilmez.
create or replace function public.yeni_kullanici() returns trigger
language plpgsql security definer set search_path = public as $$
declare o text; s text; m jsonb := coalesce(new.raw_user_meta_data, '{}'::jsonb);
begin
  if coalesce(m->>'yas_onayi', '') <> 'true' then
    raise exception 'Kültürİz için en az 13 yaşında olmalısın.' using errcode = 'P0001';
  end if;
  o := nullif(btrim(coalesce(m->>'okul', '')), '');
  s := nullif(btrim(coalesce(m->>'sube', '')), '');
  if o is not null and char_length(o) not between 2 and 80 then o := null; end if;
  if s is not null and char_length(s) > 10 then s := null; end if;
  insert into public.profiller (id, ad, foto_url, rol, yas_onayi, okul, sube)
  values (
    new.id,
    left(coalesce(nullif(m->>'ad', ''), nullif(m->>'full_name', ''), nullif(m->>'name', ''), split_part(new.email, '@', 1)), 60),
    coalesce(m->>'avatar_url', ''),
    case when exists (select 1 from public.profiller where rol = 'admin') then 'uye' else 'admin' end,
    true, o, s
  )
  on conflict (id) do nothing;
  return new;
end $$;

-- Profil koruması: rol ve yasak yalnızca yöneticide; okul/şube bir kez girilir; yaş onayı geri alınamaz;
-- doğum tarihi ve okul numarası hiçbir zaman saklanmaz.
create or replace function public.profil_koru() returns trigger
language plpgsql security definer set search_path = public as $$
begin
  if not public.yonetici_mi() then
    new.rol := old.rol;
    new.yasakli := old.yasakli;
    if old.okul is not null then new.okul := old.okul; end if;
    if old.sube is not null then new.sube := old.sube; end if;
    new.yas_onayi := old.yas_onayi or new.yas_onayi;
  end if;
  new.dogum_tarihi := null;
  new.okul_no := null;
  new.id := old.id;
  return new;
end $$;

-- (güncelleme 9 çalıştırılmadıysa IP engeli fonksiyonu yoktur; boş bir sürümü oluşturulur)
do $$
begin
  if to_regprocedure('public.ip_engelli()') is null then
    execute 'create function public.ip_engelli() returns boolean language sql stable as $f$ select false $f$';
  end if;
end $$;

-- Yazma yetkisi: yasaklı değil, 13 yaş onayı var ve IP'si engelli değil.
create or replace function public.aktif_uye() returns boolean
language sql stable security definer set search_path = public as $$
  select exists (select 1 from public.profiller where id = auth.uid() and not yasakli and yas_onayi)
     and not public.ip_engelli();
$$;

notify pgrst, 'reload schema';
