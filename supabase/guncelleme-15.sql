-- =====================================================================
-- Kültürİz güncelleme 15: mesaj silme
--  * Kendi mesajını geri alma: mesaj iki taraftan da silinir (zaten vardı: gönderen silebilir).
--  * Sohbeti silme: sohbet yalnızca silen kişinin kutusundan kaldırılır; karşı taraf görmeye devam eder.
-- Supabase panelinde: SQL Editor > New query > bu dosyanın tamamını yapıştır > Run
-- Birden fazla kez çalıştırmak güvenlidir.
-- =====================================================================

alter table public.mesajlar add column if not exists gonderen_sildi boolean not null default false;
alter table public.mesajlar add column if not exists alici_sildi boolean not null default false;

-- Kişi, kendi kutusundan sildiği mesajları görmez.
drop policy if exists "mesajlar_oku" on public.mesajlar;
create policy "mesajlar_oku" on public.mesajlar for select to authenticated
  using ((gonderen_id = auth.uid() and not gonderen_sildi) or (alici_id = auth.uid() and not alici_sildi));

-- "okundu" yalnızca alan kişi tarafından değiştirilebilir (önceki gibi); "sildim" bilgileri yalnızca
-- aşağıdaki sohbeti_sil() işleviyle değişir (doğrudan güncellenemez).
revoke update on public.mesajlar from anon, authenticated;
grant update (okundu) on public.mesajlar to authenticated;
drop trigger if exists mesaj_temizle on public.mesajlar;
drop function if exists public.mesaj_temizle();
drop trigger if exists mesaj_koru on public.mesajlar;
drop function if exists public.mesaj_koru();

-- Sohbeti yalnızca kendi kutundan sil. İki taraf da sildiyse mesajlar tamamen silinir.
create or replace function public.sohbeti_sil(karsi uuid) returns void
language plpgsql security definer set search_path = public as $$
declare ben uuid := auth.uid();
begin
  if ben is null then raise exception 'Giriş yapmalısın.'; end if;
  update public.mesajlar set gonderen_sildi = true where gonderen_id = ben and alici_id = karsi;
  update public.mesajlar set alici_sildi = true where alici_id = ben and gonderen_id = karsi;
  delete from public.mesajlar where gonderen_sildi and alici_sildi
    and ((gonderen_id = ben and alici_id = karsi) or (gonderen_id = karsi and alici_id = ben));
end $$;
revoke all on function public.sohbeti_sil(uuid) from public, anon;
grant execute on function public.sohbeti_sil(uuid) to authenticated;

notify pgrst, 'reload schema';
