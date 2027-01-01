# Kültürİz

<img src="assets/logo.jpg" alt="KültürİZ logosu" width="200">

Gezilen tarihi yerlerin paylaşıldığı, mobil öncelikli bir web uygulaması (sürüm 1.0 E).

## Neler çalışıyor

- **Giriş ekranı:** Arka planda Leaflet ile gösterilen fiziki dünya haritası (NASA Blue Marble görüntüsünden üretildi), ortada Kültürİz yazısı, "Kayıt Ol" ve "Giriş Yap" butonları, sağ altta "1.0 E".
- **Kayıt / giriş penceresi:** Ad soyad, e-posta ve şifre ile kayıt; e-posta ve şifre ile giriş; şifremi unuttum (e-postayla yeni şifre); altında "Google ile Giriş Yap" butonu.
- **Ana ekran:** Sol üstte menü, sağ üstte Ayarlar (tema, çıkış).
- **Gönderiler:** Gerçek fotoğraflar ve videolar. Beğen (çift dokunuşla da), yorum yap, gönder, kaydet.
- **Gönderi sayfası:** Fotoğraflar ve videolar, mekânın açıklaması ve tarihçesi, Google Haritalar'da tam konumu, benzer mekânların haritası ve listesi, yorumlar.

### Menü
- **+ Paylaş:** Fotoğraf ve video seç (en fazla 10; sürükle-bırak ve yapıştır da olur). Mekân adını ve şehri yazarken akıllı öneriler gelir, harf hatalarını tolere eder. Mekân seçilince yeri haritada kendiliğinden işaretlenir. Haritanın üstündeki arama kutusuyla yer aranabilir; haritaya dokunarak ya da "Konumumu kullan" ile de işaretlenebilir. Kendi gönderini silebilirsin.
- **Yönetim (yalnızca yöneticiler):** İstatistikler, tüm gönderiler ve yorumlar (silme), üyeler (kısıtlama, yönetici yapma).
- **Ana Sayfa:** Tüm gönderilerin akışı.
- **Keşfet:** Arama (mekân, şehir, tür), kategori filtreleri, fotoğraf ızgarası ve keşfedilecek mekânlar listesi.
- **Geçmiş:** Görüntülediğin, beğendiğin, kaydettiğin, yorum yaptığın, paylaştığın ve gönderdiğin her şey gün gün; türe göre filtre ve geçmişi temizleme.
- **Haritalar:** Bütün gönderiler (fotoğraflı işaretler) ve mekânlar tek haritada; Gönderiler / Mekânlar / Kaydedilenler filtresi; işarete dokununca bilgi kartı.
- **Kaydedilenler:** Kaydettiğin gönderiler.
- **Profil:** Profil fotoğrafı, ad soyad ve "Hakkımda" düzenleme; gönderilerin ve kaydettiklerin.
- **En altta:** Profil fotoğrafın, adın, e-postan ve gönderi/beğeni/kayıt sayıların.

## Siteyi herkese açık yapmak (Supabase + GitHub Pages)

Ayar yapılmadan uygulama **önizleme modunda** çalışır: hesaplar ve gönderiler yalnızca o tarayıcıda durur. Herkesin birbirinin gönderisini (fotoğraf ve videolar dahil) görmesi için ücretsiz bir Supabase projesi bağlanır. Supabase; giriş (Google dahil), veritabanı ve dosya deposunu tek yerde, kredi kartı istemeden sunar.

### 1. Supabase projesi aç (5 dakika)
1. https://supabase.com adresinde ücretsiz hesap aç, **New project** ile proje oluştur (ör. `kulturiz`, bölge: Frankfurt).
2. Sol menüden **SQL Editor > New query**: `supabase/kurulum.sql` dosyasının tamamını yapıştır ve **Run**'a bas. Tablolar, güvenlik kuralları ve `medya` adlı fotoğraf/video deposu kurulur.
3. Proje ana sayfasındaki **Connect** düğmesinden (ya da **Project Settings > API Keys**) **Project URL** ile **Publishable key**'i kopyala. Eski projelerde bu anahtarın adı **anon public**'tir; ikisi de olur.
4. `index.html` dosyasının en üstündeki betikte şu iki satırı doldur:
   ```js
   var SUPABASE_URL = "https://xxxxxxxx.supabase.co";
   var SUPABASE_ANON_KEY = "eyJhbGciOi...";
   ```
   Bu iki değer gizli değildir; sitede bulunmaları normaldir. Veriyi veritabanındaki kurallar korur.

### 2. Yönetici (admin) olmak
Siteye **ilk kayıt olan kişi otomatik olarak yönetici olur**. Kurulumdan hemen sonra siteye ilk sen kayıt ol. Menünün en altında **Yönetim** bölümü belirir:
- Tüm gönderileri ve yorumları görür, istediğini silersin.
- Üyeleri listeler (e-postaları yalnızca yöneticiye görünür), bir üyeyi **kısıtlayabilir** (paylaşım ve yorum yapamaz) ya da **yönetici yapabilirsin**.

Gerekirse bir hesabı elle yönetici yapmak için `supabase/kurulum.sql` dosyasının en altındaki komutu kullan.

### 3. E-posta ve Google ile giriş
- **Authentication > URL Configuration**: **Site URL** alanına sitenin adresini yaz (ör. `https://kullaniciadi.github.io/depo-adi/`) ve aynı adresi **Redirect URLs** listesine ekle.
- E-posta ile kayıtta Supabase onay e-postası gönderir; kullanıcı bağlantıya tıkladıktan sonra giriş yapar.
- **Google ile giriş** için: Google Cloud Console'da (https://console.cloud.google.com) bir OAuth istemcisi (Web application) oluştur. "Authorized redirect URIs" alanına Supabase'in **Authentication > Providers > Google** sayfasında yazan geri dönüş adresini ekle. Oradan aldığın Client ID ve Client Secret'ı aynı Supabase sayfasına yapıştırıp Google'ı etkinleştir.

### 4. Yayınlama (GitHub Pages)
1. Depo **Settings > Pages** sayfasında **Source** olarak **Deploy from a branch**'i seç.
2. **Branch** olarak `claude/site-yapimi-596xqf` ve klasör olarak `/ (root)` seç, **Save**'e bas.
3. 1-2 dakika sonra site açılır: `https://kulturiz.github.io/`. Bu dala yapılan her gönderim siteyi kendiliğinden günceller.

Supabase bağlanmadan yayınlanırsa site çalışır ama önizleme modundadır: her ziyaretçinin hesabı ve gönderileri yalnızca kendi tarayıcısında kalır.


### 5. E-posta doğrulama kodu ve yaş sınırı
- Supabase'de **SQL Editor**'de sırayla `supabase/guvenlik-1.sql` ve `supabase/guvenlik-2.sql` dosyalarını çalıştır (yeni kurulumda `kurulum.sql` hepsini içerir).
- **Authentication > Sign In / Providers > Email**: **Confirm email** açık olsun.
- **Authentication > Emails > Templates > Confirm signup**: konu `Kültürİz doğrulama kodun`, içerik `supabase/eposta-sablonu.html`. Böylece e-postaya bağlantı yerine 6 haneli kod gider.
- **Authentication > Emails > SMTP Settings**: Supabase'in hazır e-posta göndericisi yalnızca proje ekibine e-posta yollar. Herkese kod gidebilmesi için kendi SMTP hesabını gir (ör. Gmail uygulama şifresiyle `smtp.gmail.com`, port 465).
- Kayıtta doğum tarihi istenir; 13 yaşından küçükler kayıt olamaz. Doğum tarihi olmayan hesaplardan (ör. Google ile girenler) ilk girişte istenir, bir kez girilince değiştirilemez ve başkalarına görünmez.

### 6. Sansür, uzun metinler ve ilgi alanları
`supabase/guncelleme-3.sql` dosyasını SQL Editor'de çalıştır. Hakkımda 250, gönderi açıklaması 700 kelimeye çıkar; profile en fazla 3 ilgi alanı eklenir. Küfür ve uygunsuz ifadeler (ad, hakkımda, ilgi alanları, mekân, açıklama, yorum, şikayet) hem sitede hem veritabanında otomatik yıldızlanır; mevcut içerikler de temizlenir. Kelime listesi `index.html` içindeki `KUFUR_TAM`/`KUFUR_KOK` ile veritabanındaki `kufur_mu()` fonksiyonunda; ikisi aynı tutulmalı.

### 7. Okul bilgileri ve 7 dosya sınırı
`supabase/guncelleme-4.sql` dosyasını SQL Editor'de çalıştır. Kayıtta okul, şube ve okul numarası (en fazla 8 rakam) istenir; bu bilgileri yalnızca kişinin kendisi ve yönetici görür, bir kez girilince yalnızca yönetici değiştirebilir. Bir gönderiye en fazla 7 fotoğraf/video eklenebilir.

### 8. Gönderi düzenleme
`supabase/guncelleme-5.sql` dosyasını SQL Editor'de çalıştır. Gönderi sahibi kendi gönderisinin mekân adını, şehrini, türünü, açıklamasını, haritadaki yerini ve fotoğraf/videolarını (toplam en fazla 7) düzenleyebilir; yönetici her gönderiyi düzenleyebilir. Gönderinin sahibi ve paylaşım tarihi değişmez.

### 9. Mesajlaşma
`supabase/guncelleme-6.sql` dosyasını SQL Editor'de çalıştır. "Gönder" düğmesiyle bir gönderi, adı yazılarak bulunan herhangi bir üyeye (isteğe bağlı notla) gönderilir. Üst çubuktaki zarf simgesi mesaj kutusunu açar; okunmamış mesaj sayısı rozetle görünür. Mesajları yalnızca gönderen ve alan görür; metinler sansürlenir, kişi başı günde en fazla 300 mesaj gönderilebilir.

### 10. Haritada Bul oyunu
`supabase/guncelleme-7.sql` dosyasını SQL Editor'de çalıştır. Keşfet sayfasındaki "Haritada Bul" kartından açılır: 5 tarihî mekânın yerini haritada işaretlersin, yakınlığa göre tur başına en fazla 1000 puan alırsın (Türkiye ve Dünya modları). Her oyuncunun en iyi puanı sıralama tablosunda görünür. Puanlar 0–5000 aralığında olmalıdır, kimse başkası adına puan kaydedemez, günde en fazla 60 oyun kaydedilir; puanları yalnızca yönetici silebilir.

Oyundaki mekân fotoğrafları Wikimedia Commons'tandır (`assets/oyun/`, yazar ve lisans bilgisi `data/oyun-foto.json` içinde ve oyunda fotoğrafın üstünde yazar). Yeni mekân eklenince `python3 tools/oyun_foto.py` çalıştırılır; yanlış bir fotoğraf `python3 tools/oyun_foto.py "Mekân adı=Commons arama sözcükleri"` ile değiştirilir. Harita uzaktan fiziki harita, yakınlaştırınca uydu görüntüsüdür (Esri, ticari olmayan kullanım, atıf haritada); yer adları yalnızca tahminden sonra görünür.

### 11. Video sınırı ve depolama temizliği
`supabase/guncelleme-8.sql` dosyasını SQL Editor'de çalıştır. Videolar en fazla 15 MB ve 1 dakika olabilir (fotoğraflar site tarafından zaten küçültülür). Yönetim sayfasında depolama göstergesi (1 GB'ın ne kadarı dolu) görünür. Yönetici Yönetim sayfasını her açtığında, silinmiş gönderilerden, silinmiş hesaplardan, düzenlemede çıkarılan medyadan ve eski profil fotoğraflarından kalan dosyalar depodan kendiliğinden silinir.

### 12. Tam yasaklama (hesap + IP)
`supabase/guncelleme-9.sql` dosyasını SQL Editor'de çalıştır. Yönetim > Üyeler'de "Yasakla" denince hesap, yönetici yasağı kaldırana kadar hiçbir şekilde kullanılamaz (sunucu tüm tablolara erişimi keser, sitede "Erişimin engellendi" ekranı çıkar). Üyenin bağlandığı IP adresleri listelenir; işaretlenenlerden başka hesapla da girilemez. Aynı IP'yi başka üyeler de kullanıyorsa (okul, ev ağı) uyarı çıkar ve o IP varsayılan olarak işaretlenmez. "Yasağı kaldır" hesabı ve o üyeye ait IP engellerini birlikte kaldırır. Yöneticiler hiçbir engelden etkilenmez.

### 13. Takip, gizli hesap, engelleme, bildirimler ve daha fazlası
`supabase/guncelleme-10.sql` dosyasını SQL Editor'de çalıştır. Gelenler:
- **Takip** (profilde Takip et; ana sayfada "Takip ettiklerim" sekmesi; takipçi/takip listeleri) ve **gizli hesap** (Ayarlar; gönderileri yalnızca onaylı takipçiler görür, sunucu da bunu uygular).
- **Engelleme** (profilde ⋯ > Engelle; engellenen kişi mesaj atamaz, takip edemez, gönderi ve yorumları karşılıklı görünmez) ve Ayarlar > Engellenen kişiler.
- **Bildirimler** (zil): beğeni, yorum, yanıt, yorum beğenisi, takip, takip isteği (Onayla / Sil).
- **Yoruma yanıt** ve **yorum beğenme**; **yorum, mesaj ve kullanıcı şikayeti** (şikayet edilen içerik yöneticiye iletilir).
- **Hesabımı sil** (Ayarlar; her şey kalıcı olarak silinir) ve `gizlilik.html` (Gizlilik ve kurallar).
- **Anlık mesaj ve bildirim** (Supabase Realtime), akışta **sonsuz kaydırma**, profilde **gezgin pasaportu ve rozetler**, **ana ekrana ekle** (`manifest.webmanifest`, `sw.js`).

### 14. Tarih Yarışması
`supabase/guncelleme-11.sql` dosyasını SQL Editor'de çalıştır (sıralama tablosu için). Keşfet'te Haritada Bul'un altındadır: 10 soru, soru başına 20 saniye, doğru cevap 100 puan + hız bonusu (en fazla 1.500). Konular (10 kategori, 187 soru): İlk Türk Devletleri ve Türk-İslam, Osmanlı Tarihi, Haçlılar-Sırpsındığı-Kosova, Türk Tarihinin Savaşları, Trablusgarp ve Balkan Savaşları, 1. Dünya Savaşı, Çanakkale Cephesi, Kurtuluş Savaşı, Atatürk ve Cumhuriyet, 2. Dünya Savaşı; ayrıca Karışık (her konudan dengeli). Sorular: `tools/sorular_uret.py` + `tools/sorular_ek.py` → `data/sorular.json`.

### 15. Telif ve içerik güvenliği
`supabase/guncelleme-12.sql` dosyasını SQL Editor'de çalıştır. Gönderide kaynak bilgisi ve "içerik bana ait" onayı zorunlu; 3 farklı üyenin şikayet ettiği gönderi yönetici bakana kadar otomatik gizlenir; yönetici her gönderiyi gizleyip yayına alabilir; üye olmayanlar `telif.html` üzerinden telif/içerik kaldırma bildirimi gönderebilir. Yasal sayfalar: `gizlilik.html` (KVKK), `kosullar.html`, `telif.html`, `lisanslar.html` (kaynaklar ve yapay zekâ beyanı). TÜBİTAK 2204-A raporu için: `docs/TUBITAK-2204A-etik-telif-kvkk.md`.

### 16. Sürüm 1.6: video küçültme, içerik denetçisi, HEIC, şifre değiştirme
`supabase/guncelleme-13.sql` dosyasını SQL Editor'de çalıştır (şikayet kötüye kullanımına karşı önlem ve günlük sınırlar).
- **Video küçültme:** Seçilen video (en fazla 1 dakika) telefonda/bilgisayarda 1280 px'e ve ~14 MB altına küçültülür (MediaRecorder); yeniden kodlama GPS gibi gizli bilgileri de siler.
- **İçerik denetçisi:** Fotoğraflar ve video kareleri paylaşılmadan önce cihazda NSFWJS ile taranır; uygunsuz olanlar paylaşılamaz. Yönetim sayfası açılınca daha önce yüklenmiş fotoğraflar da taranır, şüpheliler gizlenir (silinmez) ve yöneticilere bildirim gider.
- **HEIC:** Tarayıcı açamıyorsa `heic.html` yardımcı sayfasında (heic2any) JPEG'e çevrilir.
- **Şikayet ve spam:** Otomatik gizleme için yalnızca 7 günden eski hesapların şikayetleri sayılır; günlük sınırlar: 30 gönderi, 300 yorum, 1.000 beğeni, 200 takip, 30 şikayet.
- **Ayarlar > Şifremi değiştir** (mevcut şifre doğrulanır).

### 17. Veri azaltma ve erişilebilirlik
`supabase/guncelleme-14.sql` dosyasını SQL Editor'de çalıştır. Doğum tarihi ve okul numarası artık toplanmaz (kayıtta "13 yaşından büyüğüm" onayı alınır); daha önce kaydedilenler silinir. Giriş formunda yalnızca e-posta ve şifre görünür. Tüm resimlerin alt metni vardır; site axe-core erişilebilirlik denetiminden (telefon, bilgisayar, açık ve koyu tema) hatasız geçer.

### 18. Mesaj silme
`supabase/guncelleme-15.sql` dosyasını SQL Editor'de çalıştır.
- **Geri al:** Sohbette kendi mesajının altındaki "Geri al" (iki kez dokun) mesajı iki taraftan da siler.
- **Sohbeti sil:** Mesaj kutusundaki "Sil" ya da sohbetin üstündeki "Sohbeti sil" sohbeti yalnızca senin kutundan kaldırır; karşı taraf görmeye devam eder. İki taraf da silerse mesajlar veritabanından tamamen silinir.

### 19. Misafir modu (jüri ve ziyaretçiler için)
Giriş ekranındaki **"Misafir olarak keşfet"** ile kayıt olmadan site gezilebilir: akış, gönderi ayrıntıları ve yorumlar, Keşfet, Haritalar, herkese açık profiller, Tarih Yarışması ve Haritada Bul. Beğeni, yorum, kaydetme, gönderme, paylaşım, takip, mesaj, bildirim ve şikayet için "Hesap gerekli" penceresi açılır. Misafirden hiçbir kişisel veri alınmaz; oyun puanı kaydedilmez. Gizli hesapların gönderileri misafire görünmez (veritabanı kuralı). Veritabanı güncellemesi gerekmez.

### 20. Bayrak Çiz oyunu
Keşfet > **Bayrak Çiz**: 1444, 1760, 1900, 1. ve 2. Dünya Savaşı ile günümüzden 119 bayrak. Araçlar: fırça, çizgi, dörtgen, daire, yıldız, doldurma (kova), silgi; bayrağın kendi renkleri ve genel palet, özel renk seçici; geri al, temizle, kılavuz çizgileri, örneği gizleme (ezberden çizme). Bitirince çizim gerçek bayrakla renk bölgesi bölgesi karşılaştırılır ve 0-100 benzerlik puanı verilir (her renk bölgesi eşit ağırlıklı). En iyi puanlar cihazda saklanır. Bayrak verisi `tools/bayraklar_uret.py` ile üretilir; veritabanı güncellemesi gerekmez.

### 21. Tarih Kazısı oyunu
Keşfet > **Tarih Kazısı**: açık uçlu tarih istekleri ("Bir Osmanlı padişahı söyle"); oyuncu cevabı 25 saniyede kendisi yazar. Az bilinen doğru cevaplar daha çok puan alır: Toprak 10, Çanak çömlek 30, Sikke 60, Mozaik 85, her isteğin tek saklı cevabı Hazine 100. Her puan 1 santim kazdırır (7 tur, en fazla 7 m).
- **Yanlış cevap turu bitirmez:** uyarı verilir, cevap sayılmaz ve süre bitene kadar yeniden denenebilir; aynı yanlış yeniden denetlenmez. Süre biterse 0 puan.
- **Soru bankası:** 228 istek, 4.701 hazır cevap (`tools/kazi_uret.py` + `tools/kazi_ek.py` + `tools/kazi_ek2.py` → `data/kazi.json`). Sınırsız kazıda bütün istekler bitmeden aynı istek tekrar gelmez; sık karıştırılan yanlış cevaplar (ör. hükümdar sorusunda Churchill) açıklamalı gösterilir.
- **Cevap kontrolü:** büyük/küçük harf, Türkçe karakter, Roma rakamı ("II." = "2." = "ikinci"), "Sultan/Paşa/Savaşı/Devleti" gibi ekler ve küçük yazım hataları tolere edilir ("Bunu mu demek istedin?"). Sık yapılan hatalara açıklama gösterilir.
- **Vikipedi doğrulaması:** listede olmayan cevap oyuncunun tarayıcısından Türkçe Vikipedi'de aranır; bulunan maddenin kategorileri, kısa tanımı ya da ilk cümleleri isteğin kuralına uyuyorsa (ör. "Roma imparatorları") cevap doğru sayılır ve maddenin kaç dilde yazıldığına göre puan alır (60+ dil: 30, 20+: 60, daha az: 85). Cevap listesi tam olan isteklerde (36 padişah, yedi harika vb.) bu kontrol yapılmaz. İsteğin kendi kelimesini yazmak ("imparator") puan almaz.
- **Günün kazısı:** herkese aynı 7 istek, günde bir kez. Puan, o gün diğer oyuncuların aynı cevabı verme oranına göre belirlenir (%30+: 10, %15+: 30, %6+: 60, daha az: 85; en az 5 kazıcı olunca). Seri sayacı ve günün kazıcıları arasındaki yüzdelik gösterilir. Bunun için `supabase/guncelleme-16.sql` çalıştırılmalıdır.
- **Sınırsız kazı:** rastgele 7 istek, sabit katman puanları, istenildiği kadar oynanır.
Oynanış biçimi açık uçlu "nadir cevap" bilgi oyunlarından esinlenmiştir; ad, tema ve içerik bu projeye özgüdür.

### 22. Sınır Çiz oyunu

Keşfet > **Sınır Çiz**: haritadan bir ülkenin sınırları silinir (kıyılar ve komşular kalır); oyuncu ülkeyi parmağıyla çizer. Puan, çizilen alanla gerçek ülkenin kesişiminin birleşimine oranıdır (0-100). 168 ülke, kıtaya göre süzme, ülke başına rekor. Kod: `assets/js/sinir.js` (yalnızca açılınca yüklenir).

### 23. Hâkimiyet (strateji oyunu)

Keşfet > **Hâkimiyet**: bugünün dünyasında sıra tabanlı strateji (her tur bir ay). 175 ülke, gerçek il sınırlarından birleştirilmiş **610 eyalete** bölünmüştür (Türkiye: İstanbul, İzmir, Ankara, Adana, Diyarbakır, Trabzon). Gelir GSYİH'den, insan gücü nüfustan; eyaletler şehir nüfuslarına göre pay alır.

- Asker alma (para + insan gücü), bakım gideri; ordular her tur bir eyalet ilerler, "komşu eyaletlerden asker topla" kısayolu.
- Savunma: işgal altı ×1,15, anavatan ×1,3, başkent ×1,6, kale başına +0,25. Başkenti düşen ülkenin geliri %25 azalır ve barışa yatkınlaşır.
- Yatırım: sanayi (eyalet geliri +%25, 3 seviye) ve kale (2 seviye).
- İşgal altındaki eyalette 3'ten az asker varsa halk ayaklanabilir; eyalet asıl ülkesine döner, yok olmuş ülke yeniden kurulur.
- Diplomasi: savaş ilanı, barış (işgal edilen eyaletler işgalcide kalır), ittifak, 10 turluk saldırmazlık paktı, hediye; NATO ve KGAÖ başlangıçta müttefiktir. Diplomasi haritası (◐).
- Yapay zekâ: asker alır, işgal eyaletlerine garnizon koyar, birliklerini cepheye yürütür, kazanabileceği savaşları açar, barış ister. Hassas/tartışmalı bölgelere (Filistin, İsrail, Kıbrıs, Tayvan, Kosova vb.) kendiliğinden savaş açmaz.
- Eyaletlerin %40'ını alan kazanır. Oyun cihazda kaydedilir.

Kod: `assets/js/hakimiyet.js`; ortak görünüm: `assets/js/dunya.js`; veri: `tools/eyalet_uret.py` → `data/eyaletler.json` (Natural Earth Admin-1 + Populated Places, kamu malı; shapely gerekir).

### 24. Vakanüvis (canlı, davetli oda oyunu)

Keşfet > **Vakanüvis**: arkadaşlarla canlı oynanan blöf oyunu. Oda sahibi "Oda kur" der, 6 haneli kodu ya da davet bağlantısını (`#vk-KOD`) paylaşır; yalnızca üyeler katılabilir.

- Her turda boşluklu, az bilinen ama gerçek bir tarih bilgisi gelir (111 soru, `tools/vakanuvis_uret.py` → `data/vakanuvis.json`).
- 60 saniye: herkes boşluğa inandırıcı bir yalan yazar (doğru cevabı ya da küfürlü bir şey yazan uyarılır, aynı yalanlar birleştirilir).
- 30 saniye: yalanlar ve gerçek karıştırılır; herkes doğru olduğunu düşündüğüne oy verir (kendi yalanına veremez).
- Sonuç: kim neyi yazdı, kim neye kandı açılır; gerçek bilginin açıklaması gösterilir. Doğruyu bulan +1000, yalanına kanan her oyuncu için +500.
- 5, 8 ya da 10 tur; sonunda kürsü ve "Aynı odada yeni oyun".
- **Bot odası:** kod yerine `000000` yazınca (ya da `#vk-000000`) Naima, Peçevi ve Âşıkpaşazade adlı üç botla internet gerektirmeden oynanır. Botlar her soru için hazırlanmış inandırıcı yalanlardan (sayısal sorularda gerçeğe yakın sayılardan) birini yazar, gerçeği yaklaşık %40 olasılıkla bulur, bazen oyuncunun yalanına kanar.

Teknik: Supabase Realtime yayın (broadcast) ve katılım (presence) kanalları; **veritabanına hiçbir şey yazılmaz, SQL güncellemesi gerekmez**. Odayı oda sahibinin cihazı yönetir (soruları seçer, yalanları denetler, puanlar, durumu yayınlar); doğru cevap oylama bitene kadar oyunculara gönderilmez. Oda sahibi ayrılırsa oyun biter. Kod: `assets/js/vakanuvis.js`.

### 25. Yorumlarda GIF (GIPHY)

`supabase/guncelleme-17.sql` dosyasını SQL Editor'de çalıştır (yorumlara `gif` sütunu; yalnızca `https://media.giphy.com/media/<kimlik>/200.webp|gif` adresleri kabul edilir, yalnızca GIF'ten oluşan yorum yazılabilir). `index.html` içindeki `GIPHY_ANAHTAR` değişkenine developers.giphy.com'dan alınan ücretsiz API anahtarını yaz; boşsa GIF düğmesi görünmez. Yorum kutusundaki **GIF** düğmesi arama panelini açar (popüler GIF'ler, arama; yalnızca `rating=g`). Seçilen GIF yorumun altında gösterilir; GIF'li yorumlar bildirimde "(GIF)" olarak görünür. GIPHY notu gizlilik ve lisans sayfalarında.

### Ücretsiz sınırlar
Supabase ücretsiz planında 500 MB veritabanı ve 1 GB dosya deposu vardır; video başına en fazla 50 MB yüklenebilir. Kullanılmayan ücretsiz projeler bir hafta hareketsiz kalınca duraklatılır, panelden tek tıkla yeniden açılır.

## Önizleme modu ve sınırlar

Supabase bağlanmadan önce gönderiler (fotoğraf ve videolarıyla tarayıcının IndexedDB deposunda), beğeniler, kayıtlar, yorumlar ve profil yalnızca o tarayıcıda saklanır. Önizlemede o tarayıcıda ilk açılan hesap yöneticidir. Supabase bağlanınca gönderiler, yorumlar, beğeniler, kayıtlar ve profiller herkese açık veritabanına taşınır. **Geçmiş** her zaman cihazda kalır. "Gönder" penceresindeki kişilere gönderim, mesajlaşma bölümü gelene kadar göstermeliktir; bağlantıyı kopyalama gerçekten çalışır.

Paylaşım sırasında mekân ve şehir alanları yazarken öneri verir ("top" → Topkapı Sarayı, "iskan" → İstanbul, Türkiye). Liste `data/mekanlar.json` (185 mekân) ve `data/sehirler.json` dosyalarından gelir; `tools/mekanlar_uret.py` içine satır ekleyip çalıştırarak yeni mekân eklenebilir. Listede olmayan bir yer haritada aranınca site yayındayken OpenStreetMap'te (Nominatim) aranır.

## Dosyalar

- `index.html`: Uygulamanın tamamı (HTML, CSS, JS)
- `tools/tek-dosya.py`: Her şeyi içine gömen tek dosyalık sürümü üretir (`python3 tools/tek-dosya.py cikti.html`)
- `supabase/kurulum.sql`: Veritabanı, güvenlik kuralları ve dosya deposu kurulumu
- `data/mekanlar.json`, `data/sehirler.json`: Arama önerileri için mekân ve şehir listeleri (`tools/mekanlar_uret.py` üretir)
- `data/gonderiler.json`: Örnek gönderiler, mekân açıklamaları, tarihçeler, benzer mekânlar, fotoğraf kaynakları
- `data/kiyilar.json`: Türkiye ve çevresinin kıyı çizgileri (Natural Earth 1:10m), internet haritası yüklenemezse kullanılır
- `assets/fiziki-harita.jpg`: Fiziki dünya haritası (NASA Blue Marble, kamu malı)
- `assets/foto/`, `assets/video/`: Wikimedia Commons'tan alınan fotoğraf ve videolar. Her birinin yazarı ve lisansı gönderi sayfasında "Fotoğraf ve video kaynakları" altında listelenir.
