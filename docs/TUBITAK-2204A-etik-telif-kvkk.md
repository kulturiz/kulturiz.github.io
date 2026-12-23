# KültürİZ — Etik, Telif Hakkı ve KVKK Uygunluğu

Bu belge, TÜBİTAK 2204-A raporunun **Yöntem** ve **Etik** bölümlerine aktarılmak üzere hazırlanmıştır. Her başlıkta önce ilke, sonra sitede bu ilkenin nasıl uygulandığı yazılıdır.

Site adresi: https://kulturiz.github.io

---

## 1. Özgün tasarım

**İlke:** Arayüz, başka bir uygulamanın (ör. Instagram) birebir kopyası olmamalıdır.

**Uygulama:**
- Logo ve beğen/yorum/gönder/kaydet simgeleri proje ekibinden bir öğrenci tarafından çizilmiştir.
- Giriş ekranı görseli danışman öğretmen tarafından sağlanmıştır; yalnızca yazım hatası (tekrarlanan "Birlikte" kelimesi) düzeltilmiş ve ekran boyutlarına uyarlanmıştır. Görsel bir yapay zekâ aracıyla üretildiyse araç adı 8. bölüme eklenmelidir. Simgeler kültürel temalıdır: açık avuçlar, el sıkışma, mühür ve işaret eden el.
- Diğer arayüz simgeleri proje için çizilmiş basit SVG'lerdir. Hazır ya da ücretli simge seti kullanılmamıştır.
- Akış, beğeni ve yorum gibi genel sosyal ağ kalıpları kullanılmış, ancak hiçbir uygulamanın logosu, renk paleti ya da görseli kopyalanmamıştır.
- Kültürİz'e özgü öğeler:
  - mekân odaklı gönderi yapısı (tür, konum, tarihçe, benzer mekânlar);
  - fiziki harita;
  - gezgin pasaportu ve rozetler;
  - Haritada Bul ve Tarih Yarışması oyunları.

## 2. Açık lisanslı yazılım ve varlıklar

**İlke:** Kütüphane, yazı tipi ve görseller eğitsel kullanıma uygun açık lisanslı olmalıdır.

| Bileşen | Lisans |
|---|---|
| Leaflet 1.9.4 (harita kütüphanesi, sitenin içinde barındırılır) | BSD 2-Clause |
| supabase-js 2.57.4 (üyelik ve veritabanı istemcisi, sitenin içinde barındırılır) | MIT |
| Figtree, Montserrat, Young Serif yazı tipleri (sitenin içinde barındırılır) | SIL Open Font License 1.1 |
| Fiziki dünya haritası (NASA Blue Marble, three-globe paketinden) | Kamu malı / MIT |
| Kıyı çizgileri (Natural Earth) | Kamu malı |
| Sokak haritası (OpenStreetMap) | ODbL, atıf haritada gösterilir |
| Haritada Bul fiziki harita, uydu görüntüsü ve yer adları (Esri) | Esri koşulları: ticari olmayan/eğitim amaçlı kullanım, atıf haritada gösterilir. Ticarileşirse açık lisanslı bir katmanla (ör. Sentinel-2 cloudless, CC BY 4.0) değiştirilmelidir. |
| Örnek gönderi ve oyun fotoğrafları (Wikimedia Commons, ~200 eser) | CC BY, CC BY-SA, CC0, kamu malı; her biri eser sahibiyle listelenir |

Tüm liste, lisans metinlerinin bağlantılarıyla birlikte sitedeki **Kaynaklar ve Lisanslar** sayfasındadır (`lisanslar.html`). Yazı tipleri ve kütüphaneler dış sunuculardan (Google, CDN) değil sitenin kendi içinden yüklenir; böylece ziyaretçilerin IP adresi üçüncü taraflara aktarılmaz (KVKK). Filigranlı ya da telifli üçüncü kişi görseli kullanılmamıştır.

## 3. Kültürel miras ve kaynak gösterimi

**İlke:** Paylaşılan fotoğraf ve bilgilerin kaynağı açıkça belirtilmelidir.

**Uygulama:**
- Gönderi oluşturma formunda **"Fotoğraf ve videolar kime ait?"** sorusu zorunludur. Seçenekler:
  - kendi çekimim;
  - başkasının çekimi (izinli; çekenin adı yazılır);
  - açık lisanslı kaynak (kaynak ve lisans yazılır).
- Seçilen kaynak gönderinin altında herkese gösterilir.
- Örnek gönderiler akışta "Örnek gönderi" etiketiyle gösterilir; fotoğrafçının adı akışta, tüm eser sahipleri ve lisans bağlantıları gönderinin altında görünür. Böylece fotoğraflar örnek hesaba aitmiş gibi gösterilmez (CC BY atıf koşulu).
- Kullanım Koşulları müze içi sergiler, özel koleksiyonlar ve fotoğraf çekiminin yasak olduğu alanlar konusunda kullanıcıyı uyarır.

## 4. Kullanıcı içerikleri (UGC)

**Özgünlük onayı:** Gönderi paylaşmadan önce kullanıcı şunu onaylamak zorundadır: *"Paylaştığım fotoğraf, video ve metinlerin bana ait olduğunu ya da kullanma hakkım olduğunu; başkalarının telif ve kişilik haklarına saygı gösterdiğimi onaylıyorum."* Onay kutusu işaretlenmeden paylaşım yapılamaz; onay veritabanına da kaydedilir.

**Kullanım Koşulları** (`kosullar.html`) şunları içerir:
- içerik sorumluluğu;
- telif kuralları;
- müzik ve kişi fotoğrafı kuralları;
- topluluk kuralları;
- moderasyon;
- sorumluluk reddi.

Kayıt ekranında bu koşullara bağlantı verilir.

**Telif / İçerik Kaldırma Bildirimi** (`telif.html`): Üye olmayan hak sahipleri de form doldurarak bildirim yapabilir. Bildirimleri yalnızca yönetici görür. Kötüye kullanıma karşı saatlik sınır vardır.

**Otomatik içerik denetçisi:** Fotoğraflar ve video kareleri paylaşılmadan önce kullanıcının cihazında açık kaynaklı NSFWJS (MobileNetV2) modeliyle taranır; müstehcen/uygunsuz bulunanlar paylaşılamaz. Yönetici paneli açıldığında daha önce yüklenmiş fotoğraflar da taranır; şüpheli gönderiler silinmez, yönetici incelemesine kadar gizlenir. Görüntüler bu tarama için hiçbir üçüncü tarafa gönderilmez.

**Video gizliliği:** Videolar yüklenmeden önce cihazda yeniden kodlanır (en uzun kenar 1280 px, ~14 MB); bu işlem videonun içindeki GPS konumu gibi gizli bilgileri de siler.

**Moderasyon:**
- **Şikâyet edilebilenler:** gönderi, yorum, mesaj ve kullanıcı. Şikâyet nedenlerinden biri "telif hakkı ihlali"dir.
- **Otomatik gizleme:** 3 farklı üyenin şikâyet ettiği gönderi, yönetici inceleyene kadar otomatik olarak gizlenir.
- **Yönetici işlemleri:**
  - herhangi bir gönderiyi tek dokunuşla gizleyebilir, yayına alabilir ya da silebilir;
  - hesapları (gerekirse IP ile) yasaklayabilir.
- **Küfür:** Küfür ve uygunsuz ifadeler hem tarayıcıda hem sunucuda otomatik sansürlenir.
- **Engelleme ve gizli hesap:** Öğrenciler birbirini engelleyebilir ve hesabını gizli yapabilir.

## 5. Ses, müzik, video ve harita

- Sitede hiçbir müzik dosyası barındırılmaz. Ayarlar'daki gizli sürpriz şarkısı YouTube'un resmî gömme oynatıcısıyla YouTube üzerinden çalar.
- Kullanım Koşulları telifli müzik içeren video paylaşımını yasaklar.
- Videolar en fazla 15 MB ve 1 dakika olabilir.
- Bütün harita katmanları açık lisanslıdır ve sağlayıcının atfı (attribution) harita üzerinde gösterilir. Google Haritalar yalnızca resmî gömme bağlantısıyla kullanılır.

## 6. Kod ve altyapı

- Projenin kodu bu proje için yazılmıştır. Başka projelerden lisansı belirsiz kod kopyalanmamıştır.
- Kullanılan dış kütüphaneler yalnızca MIT ve BSD lisanslıdır (Leaflet, supabase-js).
- Altyapı: GitHub Pages (statik site) ve Supabase (PostgreSQL veritabanı, üyelik, dosya depolama).
- **Güvenlik:** Her tabloda satır düzeyi güvenlik (RLS) vardır. Kurallar sunucuda uygulanır, yani sitenin kodu değiştirilse bile aşılamaz.

## 7. KVKK ve kişisel veriler

- **Aydınlatma metni:** KVKK Aydınlatma Metni (`gizlilik.html`) giriş ekranından, kayıt penceresinden ve Ayarlar'dan erişilebilir. Metin şunları açıklar:
  - hangi verinin neden toplandığı;
  - kimin görebildiği;
  - nerede saklandığı;
  - kullanıcının hakları.
- **Veri azaltma:**
  - Okul, şube, okul numarası, doğum tarihi, e-posta ve IP adresi diğer üyelere hiçbir zaman gösterilmez.
  - Konum olarak yalnızca kullanıcının haritadan seçtiği mekân kaydedilir; cihazın anlık konumu alınmaz.
- **Açık rıza:** Kayıtta iki onay zorunludur: Kullanım Koşulları ile Aydınlatma Metni onayı ve verilerin yurt dışındaki sunucularda (Supabase) saklanmasına açık rıza (KVKK md. 9). 18 yaş altındakilere bu onayları veli bilgisiyle vermeleri hatırlatılır.
- **Üçüncü taraflar:** Aydınlatma Metni; GitHub Pages, harita hizmetleri (OpenStreetMap, Esri, Google Haritalar), Nominatim ve YouTube'a hangi durumda IP adresinin ulaştığını açıklar. Reklam ya da takip (analitik) aracı kullanılmaz.
- **Yaş sınırı:** 13 yaşından küçükler kayıt olamaz. Doğum tarihi istenmez; kayıtta "13 yaşından büyüğüm" onayı alınır ve bu onay olmadan sunucu hesabı oluşturmaz.
- **Veri azaltma (ölçülülük):** Doğum tarihi ve okul numarası toplanmaz; daha önce toplanmış olanlar veritabanından silinmiştir. Yalnızca okul adı ve şube istenir ve bunlar diğer kullanıcılara gösterilmez.
- **Silme hakkı:** Kullanıcı Ayarlar > Hesabımı sil ile hesabını ve tüm verilerini kalıcı olarak silebilir.
- **Mesaj gizliliği:** Mesajları yönetici dahil hiç kimse okuyamaz. Yalnızca şikâyet edilen mesaj yöneticiye iletilir.
- **Prototip verileri:** Prototip ve sunumlarda gerçek öğrenci verileri yerine örnek hesaplar (Ayşe Yılmaz, Mehmet Kaya, Elif Demir) ve örnek gönderiler kullanılabilir.

## 8. Yapay zekâ kullanım beyanı

- Sitenin kodu, veritabanı kuralları, mekân açıklamaları, Tarih Yarışması soruları ve yasal metinler, proje ekibinin yönlendirmesi ve kontrolüyle **Claude Code** (Anthropic) yapay zekâ kodlama asistanı kullanılarak hazırlanmıştır.
- Yapay zekâya verilen isteklerde hiçbir ticari marka, logo ya da karakterin kopyalanması istenmemiştir.
- Fotoğraflar yapay zekâ ile üretilmemiştir.
- **Ekip tarafından tamamlanacak:** Giriş ekranı görseli ya da logo bir yapay zekâ aracıyla üretildiyse, kullanılan araç bu bölüme ve sitedeki Kaynaklar ve Lisanslar sayfasına eklenmelidir.

## 9. Marka ve isim

- "KültürİZ" adı ve logosu için Türk Patent ve Marka Kurumu'nun marka arama sistemi (https://www.turkpatent.gov.tr → Marka Araştırma) üzerinden benzer marka araştırması yapılmalıdır.
- Proje eğitim amaçlı ve ticari olmadığı için şu aşamada tescil zorunlu değildir. İleride ticarileştirme düşünülürse araştırma sonucuna göre tescil başvurusu yapılmalıdır.


## 10. Jüri için: veriler nerede, şifreler güvende mi?

**Veriler nerede saklanıyor?**
- Site sayfaları GitHub Pages'ten yayınlanır; bu sunucularda kişisel veri tutulmaz.
- Hesaplar, gönderiler, mesajlar ve fotoğraflar **Supabase**'te saklanır. Supabase, açık kaynaklı ve PostgreSQL tabanlı bir altyapıdır; Firebase değildir.
- Bütün bağlantılar HTTPS ile şifrelidir.

**Şifreler güvende mi?**
- Şifreler hiçbir zaman düz metin olarak saklanmaz. Supabase Auth, şifreleri **bcrypt** ile tek yönlü özetleyerek saklar.
- Proje ekibi ve yöneticiler dahil hiç kimse bir kullanıcının şifresini göremez.
- Şifre en az 8 karakter olmalı, harf ve rakam içermelidir.
- Şifre değiştirmek için mevcut şifre yeniden doğrulanır.

**Kim neye erişebiliyor?**
- Her tabloda **satır düzeyi güvenlik (RLS)** vardır ve kurallar sunucuda uygulanır. Sitenin kodu değiştirilse bile bir kullanıcı başkasının mesajını, gizli hesabın gönderilerini ya da okul bilgilerini okuyamaz.
- Sitede bulunan anahtar, Supabase'in herkese açık olmak üzere tasarlanmış "publishable" anahtarıdır. Gizli yönetici anahtarı sitede ya da GitHub'da hiçbir zaman yer almaz.
- Mesajları yönetici dahil hiç kimse okuyamaz.
- Okul ve şube bilgisini yalnızca kişinin kendisi ve yönetici görür.
- IP adreslerini yalnızca yönetici görür; yalnızca yasaklama amacıyla kullanılır.

**Kötüye kullanıma karşı önlemler**
- Küfür sansürü.
- Uygunsuz görsel denetçisi (gönderi fotoğrafları, videolar ve profil fotoğrafları; cihazda çalışır).
- Şikâyet sistemi ve otomatik gizleme.
- Günlük spam sınırları.
- Hesap ve IP yasağı.
- Kullanıcı engelleme.

**Toplanan veriler**
- Ad soyad, e-posta, şifre (özetlenmiş), okul, şube, 13 yaş onayı.
- Kullanıcının kendi paylaştığı içerikler.
- Doğum tarihi, okul numarası, telefon numarası ve cihazın anlık konumu toplanmaz.

**Siteyi kayıt olmadan incelemek (misafir modu)**
- Giriş ekranındaki "Misafir olarak keşfet" düğmesiyle hesap açmadan akış, gönderiler, haritalar, herkese açık profiller ve oyunlar incelenebilir.
- Misafirden hiçbir kişisel veri alınmaz; misafir veritabanına hiçbir şey yazamaz (sunucu kuralı).
- Beğeni, yorum, paylaşım, takip ve mesaj için hesap gerekir.
- Kaynak kodu GitHub'da açıktır; güvenlik, kodun gizliliğine değil sunucudaki erişim kurallarına ve gizli tutulan yönetici anahtarına dayanır.
