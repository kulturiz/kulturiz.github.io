#!/usr/bin/env python3
"""Vakanüvis soru bankası: data/vakanuvis.json

Her soru: (boşluklu cümle "____", doğru cevap, [doğru sayılan diğer yazılışlar], kısa açıklama).
Oyuncular boşluğa inandırıcı bir YALAN yazar; doğru cevap yalanların arasına karıştırılır.
Cevaplar kısa olmalı (1-4 kelime) ki yalan yazmak kolay olsun.
"""
import json, os

S = [
# ---------------- Osmanlı ----------------
("Fatih Sultan Mehmed şiirlerinde '____' mahlasını kullanırdı.", "Avni", [], "Fatih iyi bir şairdi; Farsça ve Türkçe şiirlerini 'Avni' mahlasıyla yazdı."),
("Kanuni Sultan Süleyman şiirlerinde '____' mahlasını kullanırdı.", "Muhibbi", ["Muhibbî"], "Kanuni'nin 'Muhibbi' mahlasıyla yazdığı yaklaşık 3.000 şiir bir divanda toplanmıştır."),
("Yavuz Sultan Selim Farsça şiirlerini '____' mahlasıyla yazdı.", "Selimi", ["Selimî"], "Yavuz'un Farsça divanı vardır; mahlası 'Selimi'dir."),
("Osmanlı'da en uzun süre tahtta kalan padişah ____'dır.", "Kanuni Sultan Süleyman", ["Kanuni", "I. Süleyman", "Süleyman"], "Kanuni 1520-1566 arasında 46 yıl padişahlık yaptı."),
("En kısa süre tahtta kalan Osmanlı padişahı V. Murad, yalnızca ____ gün padişahlık yaptı.", "93", ["doksan üç"], "V. Murad 1876'da 93 gün tahtta kaldı; sağlık durumu gerekçesiyle tahttan indirildi."),
("IV. Mehmed tahta çıktığında yalnızca ____ yaşındaydı.", "6", ["altı", "6 yaşında"], "IV. Mehmed 1648'de 6 yaşında tahta çıktı; en genç yaşta padişah olan Osmanlı hükümdarıdır."),
("II. Abdülhamid'in en sevdiği uğraşlardan biri ____ idi.", "marangozluk", ["doğramacılık", "ahşap işçiliği"], "II. Abdülhamid usta bir marangozdu; Yıldız Sarayı'ndaki atölyesinde mobilyalar yaptı."),
("İstanbul'daki ilk kahvehane 1554'te ____ semtinde açıldı.", "Tahtakale", [], "Şamlı Şems ve Halepli Hakem adlı iki tüccar ilk kahvehaneyi Tahtakale'de açtı."),
("Lale Devri'nde bazı lale soğanlarının fiyatı o kadar yükseldi ki devlet lale fiyatlarına ____ koydu.", "narh", ["fiyat sınırı", "tavan fiyat", "sabit fiyat"], "III. Ahmed döneminde lale soğanları için resmî fiyat listesi (narh) yayımlandı."),
("Lale Devri'nin ünlü Sadabad Kasrı, İstanbul'da ____ deresinin kıyısında yapıldı.", "Kağıthane", ["Kâğıthane"], "Sadabad Kasrı 1722'de Kağıthane Deresi kıyısında Damat İbrahim Paşa'nın isteğiyle yapıldı."),
("İstanbul'da ilk itfaiye teşkilatı olan Tulumbacı Ocağı'nı 1720'de ____ kurdu.", "Gerçek Davud Ağa", ["Davud Ağa", "Davut Ağa"], "Fransız asıllı Gerçek Davud Ağa, Avrupa'dan getirdiği tulumbalarla ilk itfaiye birliğini kurdu."),
("Yeniçeriler isyan edeceklerini göstermek için ____ devirirlerdi.", "kazan", ["kazanlarını", "kazanı"], "Yeniçeriler için kazan kutsaldı; 'kazan kaldırmak' isyanın işaretiydi."),
("Osmanlı'da sefere çıkılacağı, sarayın önüne ____ dikilerek duyurulurdu.", "tuğ", ["at kuyruğu", "tuğlar"], "Ucuna at kılı bağlanan tuğ, sefer başlarken sarayın ya da otağın önüne dikilirdi."),
("Mehter takımında kullanılan en büyük davula ____ denir.", "kös", ["kos"], "Kös, deve ya da fil sırtında taşınabilen çok büyük bir davuldur."),
("Ramazan'ın 15. günü sarayda yeniçerilere baklava dağıtılan törene ____ denirdi.", "Baklava Alayı", ["baklava alayı"], "Her yeniçeri ortasına bir tepsi baklava verilir, askerler tepsileri kışlalarına coşkuyla taşırdı."),
("Osmanlı'da 'kafes usulü'nde şehzadeler sancağa gönderilmek yerine ____ yaşatılırdı.", "sarayda", ["Topkapı Sarayı'nda", "saray içinde"], "17. yüzyıldan itibaren şehzadeler Topkapı Sarayı'ndaki 'kafes' denen dairelerde tutuldu."),
("Topkapı Sarayı'ndaki 86 kıratlık ünlü elmasın adı ____'dır.", "Kaşıkçı Elması", ["Kaşıkçı"], "Rivayete göre bir çöplükte bulunan taş, bir kaşıkçıya üç kaşık karşılığında verildiği için bu adı aldı."),
("Mimar Sinan devşirme olarak bugünkü ____ ilinden alındı.", "Kayseri", ["Ağırnas"], "Sinan, Kayseri'nin Ağırnas köyünde doğdu."),
("Mimar Sinan'ın hayatını ve eserlerini yazıya geçiren şair ____'dir.", "Sai Mustafa Çelebi", ["Sai Çelebi", "Sâî Mustafa Çelebi"], "Sai Mustafa Çelebi, Sinan'ın anlattıklarından 'Tezkiretü'l-Bünyan'ı yazdı."),
("Mimar Sinan'ın türbesi ____ Camii'nin yanındadır.", "Süleymaniye", ["Süleymaniye Külliyesi"], "Sinan kendi türbesini Süleymaniye Külliyesi'nin köşesine, mütevazı bir yapı olarak tasarladı."),
("İstanbul'un fethinde kullanılan dev toplara ____ topu denirdi.", "Şahi", ["şahi"], "Macar usta Urban'ın döktüğü şahi topları Bizans surlarında gedikler açtı."),
("Osmanlı'da kadıların verdiği hükümlerin yazıldığı defterlere ____ denir.", "şer'iye sicili", ["şeriye sicili", "kadı sicili", "şer'iyye sicili"], "Şer'iye sicilleri bugün Osmanlı sosyal tarihinin en önemli kaynaklarındandır."),
("Evliya Çelebi'nin Seyahatnamesi ____ ciltten oluşur.", "10", ["on"], "Evliya Çelebi yaklaşık 40 yıllık gezilerini 10 ciltlik Seyahatname'de anlattı."),
("Rivayete göre Hezarfen Ahmed Çelebi Galata Kulesi'nden uçarak ____'a indi.", "Üsküdar", ["Doğancılar"], "Evliya Çelebi, Hezarfen'in kanatlarla Galata'dan Üsküdar Doğancılar'a süzüldüğünü yazar."),
("Lagari Hasan Çelebi'nin Sarayburnu'ndan ____ ile havalandığı anlatılır.", "roket", ["barutlu roket", "füze"], "Evliya Çelebi'ye göre Lagari Hasan, barutla çalışan yedi kollu bir roketle yükselip denize indi."),
("Kâtip Çelebi'nin ünlü coğrafya kitabının adı ____'dır.", "Cihannüma", ["Cihan-nüma"], "Cihannüma, Osmanlı'da Avrupa kaynaklarından da yararlanan ilk büyük coğrafya kitabıdır."),
("Piri Reis'in 1513 tarihli dünya haritası 1929'da ____ Sarayı'nda bulundu.", "Topkapı", ["Topkapı Sarayı"], "Harita, Topkapı Sarayı müzeye çevrilirken yapılan çalışmalarda bulundu."),
("Piri Reis haritası ____ derisi üzerine çizilmiştir.", "ceylan", ["ceylan derisi", "geyik"], "Harita, ceylan derisinden yapılmış parşömen üzerine çizilmiştir."),
("Osmanlı'da ilk demiryolu hattı 1866'da ____ arasında tamamlandı.", "İzmir-Aydın", ["İzmir ile Aydın", "İzmir Aydın"], "İzmir-Aydın demiryolu bir İngiliz şirketi tarafından yapıldı."),
("İstanbul'daki Tünel (1875), dünyanın ____ en eski metrosu sayılır.", "ikinci", ["2.", "ikinci en eski"], "Karaköy-Beyoğlu arasındaki Tünel, Londra metrosundan sonra dünyanın en eski yeraltı hattıdır."),
("Osmanlı'da ilk nüfus sayımı II. Mahmud döneminde ____ yılında yapıldı.", "1831", [], "1831 sayımında yalnızca erkek nüfus sayıldı; amaç asker ve vergi kaynaklarını belirlemekti."),
("Osmanlı'nın ilk resmî gazetesi Takvim-i Vekayi'nin ilk sayısı ____ yılında çıktı.", "1831", [], "Takvim-i Vekayi II. Mahmud döneminde Türkçe ve Fransızca olarak yayımlanmaya başladı."),
("Çanakkale'de Nusret mayın gemisi Karanlık Liman'a ____ mayın döşedi.", "26", ["yirmi altı"], "8 Mart 1915 gecesi döşenen 26 mayın, 18 Mart'ta İtilaf donanmasının büyük gemilerini batırdı."),
("Ertuğrul Fırkateyni 1890'da ____ açıklarında battı.", "Japonya", ["Kuşimoto", "Kushimoto"], "Japonya dönüşünde fırtınaya yakalanan gemi Kuşimoto açıklarında battı; 69 denizci kurtarıldı."),
("Ertuğrul faciasında kurtulan denizcileri İstanbul'a getiren Japon gemilerinden biri ____ adını taşıyordu.", "Hiei", ["Kongo"], "Hiei ve Kongo adlı iki Japon savaş gemisi kurtulanları 1891'de İstanbul'a getirdi."),
("Seyit Onbaşı'nın sırtladığı top mermisinin yaklaşık ____ kilogram olduğu anlatılır.", "215", ["iki yüz on beş"], "Rumeli Mecidiye Tabyası'nda vinci bozulan topa Seyit Onbaşı'nın 215 kiloluk mermiyi taşıdığı anlatılır."),

# ---------------- Atatürk ve Cumhuriyet ----------------
("Mustafa'ya 'Kemal' adını Selanik Askerî Rüştiyesi'ndeki ____ öğretmeni verdi.", "matematik", ["matematik öğretmeni", "hesap"], "Matematik öğretmeni Mustafa Bey, iki Mustafa'yı ayırmak için ona 'Kemal' (olgunluk) adını verdi."),
("Mustafa Kemal'in Samsun'a çıktığı Bandırma Vapuru'nun Osmanlı'ya alınmadan önceki adı ____'dır.", "Panama", ["Trocadero"], "1878'de İskoçya'da yapılan gemi Panama adıyla alındı ve 1910'da Bandırma adını aldı."),
("Çanakkale'de Mustafa Kemal'in hayatını kurtaran cep saatini, Atatürk savaştan sonra ____'a hediye etti.", "Liman von Sanders", ["Liman Paşa", "von Sanders"], "Liman von Sanders karşılığında kendi aile saatini Mustafa Kemal'e verdi."),
("Atatürk'ün Kurtuluş Savaşı'nda bindiği ünlü atın adı ____ idi.", "Sakarya", [], "Doru renkli Sakarya, Atatürk'ün en sevdiği atlardan biriydi."),
("Atatürk'ün çok sevdiği köpeğinin adı ____'tı.", "Foks", ["Fox"], "Foks adlı tilki teriyeri Atatürk'ün yanından ayrılmazdı."),
("Çankaya Köşkü'nün bulunduğu bağ evi Atatürk'e verilmeden önce ____ ailesine aitti.", "Kasapyan", ["Kasapyanlar"], "Bağ evi 1921'de Kasapyan ailesinden satın alındı ve Atatürk'e armağan edildi."),
("İstiklal Marşı yarışmasına toplam ____ şiir katıldı.", "724", ["yedi yüz yirmi dört"], "Yarışmaya katılan 724 şiir beğenilmeyince Mehmet Akif'ten özel olarak şiir istendi."),
("Mehmet Akif, İstiklal Marşı için verilen 500 liralık ödülü ____ bağışladı.", "Darülmesai", ["Darülmesai'ye"], "Darülmesai, kadınlara ve yetimlere iş öğreten bir hayır kurumuydu."),
("1934'te çıkan bir kanunla '____' soyadını Mustafa Kemal'den başkasının kullanması yasaklandı.", "Atatürk", [], "2622 sayılı kanunla 'Atatürk' soyadı yalnızca Mustafa Kemal'e verildi."),
("Atatürk'ün Sabiha'ya verdiği 'Gökçen' soyadı '____' anlamına gelir.", "göğe ait", ["gök ile ilgili", "göksel", "göğe ait olan"], "Sabiha Gökçen'e soyadını Atatürk, uçmaya duyduğu ilgiden dolayı verdi."),
("Türkiye'nin ilk kadın muhtarı 1933'te seçilen ____'dir.", "Gül Esin", [], "Gül Esin, Aydın'ın Demircidere köyünde muhtar seçildi."),
("Türkiye'nin ilk kadın belediye başkanı 1950'de Mersin'de seçilen ____'dır.", "Müfide İlhan", [], "Müfide İlhan, Türkiye'nin ilk kadın belediye başkanıdır."),
("Türkiye'nin ilk kadın avukatı ____'dır.", "Süreyya Ağaoğlu", [], "Süreyya Ağaoğlu 1925'te İstanbul Darülfünunu Hukuk Fakültesi'ni bitirdi ve Türkiye'nin ilk kadın avukatı oldu."),
("Türkiye'nin ilk kadın doktoru ____'dır.", "Safiye Ali", [], "Safiye Ali Almanya'da tıp okudu ve 1922'de İstanbul'da muayenehane açtı."),
("Sahneye çıkan ilk Müslüman Türk kadın tiyatro oyuncusu ____'dir.", "Afife Jale", [], "Afife Jale 1920'de sahneye çıktı; o dönemde Müslüman kadınların sahneye çıkması yasaktı."),
("1932'de Dünya Güzeli seçilen ilk Türk kadını ____'tir.", "Keriman Halis", ["Keriman Halis Ece"], "Keriman Halis, Belçika'daki yarışmada dünya güzeli seçildi."),
("Türkiye'nin ilk yerli otomobilinin adı ____'dir.", "Devrim", [], "Devrim otomobilleri 1961'de Eskişehir'de 129 günde üretildi."),
("Devrim otomobili tören günü birkaç yüz metre gittikten sonra ____ bittiği için durdu.", "benzin", ["benzini", "yakıt"], "Taşıma sırasında depo boşaltılmıştı; araç benzin bitince durdu."),
("Türkiye'de ilk televizyon yayını 1952'de ____ tarafından yapıldı.", "İstanbul Teknik Üniversitesi", ["İTÜ"], "İTÜ'nün deneme yayınları, TRT'nin 1968'deki yayınlarından çok önce başladı."),
("Anıtkabir'in Aslanlı Yolu'nda toplam ____ aslan heykeli vardır.", "24", ["yirmi dört"], "24 aslan, 24 Oğuz boyunu ve gücü simgeler."),
("Anıtkabir'i tasarlayan mimarlar Emin Onat ve ____'dır.", "Orhan Arda", [], "Onat ve Arda'nın projesi 1942'deki uluslararası yarışmayı kazandı."),
("Dolmabahçe Sarayı'ndaki saatler Atatürk'ün vefat saati olan ____'i gösterir.", "09.05", ["9.05", "09:05", "dokuzu beş geçe"], "Atatürk 10 Kasım 1938'de saat 09.05'te vefat etti."),
("Türkiye'ye ilk olimpiyat altın madalyasını 1936 Berlin'de kazandıran güreşçi ____'dır.", "Yaşar Erkan", [], "Yaşar Erkan grekoromen güreşte altın madalya kazandı."),
("Türkiye 1954 Dünya Kupası'na İspanya ile eşit kalınca gözleri bağlı bir ____ çocuğun çektiği kurayla katıldı.", "İtalyan", ["İtalyan çocuğun"], "Roma'daki maç berabere bitince kurayı 14 yaşındaki Luigi Franco Gemma çekti."),
("Boğaziçi Köprüsü 1973'te açıldığında ____'nın en uzun asma köprüsüydü.", "Avrupa", [], "Köprü açıldığında dünyanın dördüncü, Avrupa'nın en uzun asma köprüsüydü."),
("Türkiye'nin ilk uçak fabrikası 1925'te ____'de kuruldu.", "Kayseri", [], "Kayseri Tayyare Fabrikası (TOMTAŞ) Alman ortaklığıyla kuruldu."),

# ---------------- Anadolu ve dünya tarihi ----------------
("Göbeklitepe'deki dikilitaşlar yaklaşık ____ yıllıktır.", "12.000", ["12000", "11.600", "on iki bin"], "Göbeklitepe yaklaşık 12 bin yıl önce yapıldı; bilinen en eski anıtsal yapılardandır."),
("Tarihin bilinen ilk yazılı barış antlaşması olan Kadeş Antlaşması Hititler ile ____ arasında imzalandı.", "Mısır", ["Mısırlılar", "II. Ramses"], "Antlaşma MÖ 1259 civarında Hitit kralı III. Hattuşili ile Mısır firavunu II. Ramses arasında imzalandı."),
("Kadeş Antlaşması'nın büyütülmüş bir kopyası bugün ____ binasında sergilenir.", "Birleşmiş Milletler", ["BM", "BM binası"], "Antlaşmanın kopyası New York'taki BM genel merkezinde asılıdır."),
("Dünyada bilinen ilk madenî parayı ____ bastı.", "Lidyalılar", ["Lidya"], "Lidyalılar MÖ 7. yüzyılda elektrum (altın-gümüş karışımı) sikkeler bastı."),
("Antik dünyanın yedi harikasından Artemis Tapınağı bugünkü ____ ilçesindedir.", "Selçuk", [], "Artemis Tapınağı'nın kalıntıları İzmir'in Selçuk ilçesinde, Efes'in yakınındadır."),
("Antik dünyanın yedi harikasından biri olan Mausoleion (Mozole), bugünkü ____ şehrindeydi.", "Bodrum", ["Halikarnas"], "Mozole Halikarnas'ta (Bodrum) Karya kralı Mausolos için yapıldı; 'mozole' kelimesi buradan gelir."),
("Noel Baba olarak bilinen Aziz Nikolaos, bugünkü ____ ilçesinde piskoposluk yaptı.", "Demre", ["Myra"], "Aziz Nikolaos 4. yüzyılda Myra'da (Antalya, Demre) yaşadı."),
("Truva'yı 1871'de kazan Alman iş adamı ____'dir.", "Heinrich Schliemann", ["Schliemann"], "Schliemann'ın bulup yurt dışına kaçırdığı hazineye 'Priamos Hazinesi' dedi."),
("Bergama'daki Zeus Sunağı bugün ____ şehrindeki bir müzede sergilenir.", "Berlin", ["Bergama Müzesi (Berlin)"], "Sunak 19. yüzyılda Alman kazıcılar tarafından Berlin'e götürüldü."),
("Mısır hiyerogliflerini ilk çözen bilim insanı ____'dır.", "Champollion", ["Jean-François Champollion"], "Champollion 1822'de Rosetta Taşı'nın yardımıyla hiyeroglifleri çözdü."),
("Rosetta Taşı bugün ____ şehrinde sergilenir.", "Londra", ["British Museum"], "Rosetta Taşı 1802'den beri Londra'daki British Museum'dadır."),
("Kleopatra, aslen ____ kökenli Ptolemaios hanedanının son hükümdarıdır.", "Makedon", ["Yunan", "Makedonyalı"], "Ptolemaioslar Büyük İskender'in generali Ptolemaios'un soyundandır; Kleopatra Mısırca öğrenen ilk Ptolemaios'tu."),
("Roma'daki Kolezyum'un asıl adı ____ Amfitiyatrosu'dur.", "Flavius", ["Flavian"], "Kolezyum, Flavius hanedanı döneminde yapıldı; adı yanındaki dev Neron heykelinden (Colossus) gelir."),
("İstanbul'daki Yerebatan Sarnıcı'nda ters ve yan duran iki ____ başı vardır.", "Medusa", ["Medusa başı"], "Sütun kaidesi olarak kullanılan Medusa başlarının neden ters konduğu bilinmiyor."),
("Yerebatan Sarnıcı'nı Bizans İmparatoru ____ yaptırdı.", "Justinianus", ["I. Justinianus", "Jüstinyen"], "Sarnıç 532'de Justinianus döneminde yapıldı."),
("Galata Kulesi'ni 1348'de ____ yaptırdı.", "Cenevizliler", ["Ceneviz"], "Galata'da koloni kuran Cenevizliler kuleyi 'İsa Kulesi' adıyla yaptı."),
("Ayasofya camiye çevrilmeden önce yaklaşık ____ yıl kilise olarak kullanıldı.", "916", ["dokuz yüz on altı"], "Ayasofya 537'de açıldı; 1453'te camiye çevrildi."),
("Kız Kulesi efsanesinde padişahın kızı bir üzüm sepetinden çıkan ____ yüzünden ölür.", "yılan", ["yılanın sokması"], "Kızının yılan sokmasıyla öleceğini öğrenen padişah onu kuleye kapattı ama yılan bir sepetle geldi."),
("Moskova'daki Kızıl Meydan'ın adındaki 'kızıl' kelimesi eski Rusçada '____' anlamına gelir.", "güzel", [], "Eski Rusçada 'krasnaya' hem 'kırmızı' hem 'güzel' demekti; meydanın adı komünizmden önce de böyleydi."),
("Tac Mahal'i Şah Cihan, eşi ____ için yaptırdı.", "Mümtaz Mahal", ["Mümtaz"], "Mümtaz Mahal 1631'de doğum sırasında öldü; türbenin yapımı yaklaşık 20 yıl sürdü."),
("Machu Picchu'yu 1911'de dünyaya tanıtan kâşif ____'dır.", "Hiram Bingham", ["Bingham"], "Yerel halk kenti biliyordu; Bingham'ın yazıları onu dünyaya duyurdu."),
("Eyfel Kulesi ____ yılında Paris Dünya Fuarı için yapıldı.", "1889", [], "Kule geçici olarak yapılmıştı; radyo anteni olarak kullanılınca yıkılmaktan kurtuldu."),
("Özgürlük Heykeli ABD'ye ____ tarafından hediye edildi.", "Fransa", ["Fransızlar"], "Heykel 1886'da ABD'nin bağımsızlığının 100. yılı için Fransa'dan hediye edildi."),
("1. Dünya Savaşı'ndaki 1914 Noel ateşkesinde İngiliz ve Alman askerleri cepheler arasında ____ oynadı.", "futbol", ["top", "maç"], "Bazı birlikler Noel'de siperlerden çıkıp hediyeleşti ve futbol oynadı."),
("2. Dünya Savaşı'nda Alman Enigma şifresinin çözülmesinde önemli rol oynayan İngiliz matematikçi ____'dir.", "Alan Turing", ["Turing"], "Turing'in tasarladığı makineler bugünkü bilgisayarların atası sayılır."),
("Alexander Fleming penisilini 1928'de laboratuvarda unuttuğu bir kaptaki ____ sayesinde buldu.", "küf", ["mantar", "küf mantarı"], "Tatilden dönen Fleming, küf üreyen kapta bakterilerin ölmüş olduğunu fark etti."),
("Napolyon'un boyu, sanıldığının aksine döneminin ____ bir boyuydu.", "ortalama", ["normal", "ortalama erkek"], "'Kısa Napolyon' efsanesi Fransız ve İngiliz ölçü birimlerinin karıştırılmasından ve İngiliz karikatürlerinden doğdu."),

# ---------------- Bilim ve kültür ----------------
("'Algoritma' kelimesi Müslüman matematikçi ____'nin adından gelir.", "Harezmi", ["El-Harezmi"], "Harezmi'nin adı Latincede 'Algoritmi' olarak yazıldı."),
("El-Cezeri'nin en ünlü icatlarından biri ____ saatidir.", "fil", ["fil saati"], "Fil saati, su ve mekanik düzeneklerle zamanı gösteren, üstünde fil figürü olan bir saattir."),
("İbn-i Sina'nın Avrupa'da yüzyıllarca ders kitabı olan tıp eserinin adı ____'dır.", "El-Kanun fi't-Tıb", ["Kanun", "El-Kanun", "Kanun fi't-Tıb"], "Eser 17. yüzyıla kadar Avrupa üniversitelerinde okutuldu."),
("Orhun Yazıtları'nı 1893'te ilk kez okuyan bilim insanı ____'dir.", "Vilhelm Thomsen", ["Thomsen", "Wilhelm Thomsen"], "Danimarkalı dilbilimci Thomsen, ilk çözdüğü kelimelerin 'Tanrı' ve 'Türk' olduğunu açıkladı."),
("Divanü Lügati't-Türk'ün bilinen tek nüshasını 1914'te İstanbul'da bir sahafta bulan kişi ____'dir.", "Ali Emiri", ["Ali Emiri Efendi"], "Ali Emiri Efendi eseri bir sahaftan 30 altına satın aldı."),
("Divanü Lügati't-Türk'ün içinde Türklerin yaşadığı coğrafyayı gösteren bir ____ vardır.", "harita", ["dünya haritası"], "Kaşgarlı Mahmud'un haritası Türk dünyasını merkeze alan bilinen en eski haritadır."),
("Dede Korkut Hikâyeleri'nin bilinen el yazmalarından biri Almanya'nın ____ şehrindeki kütüphanededir.", "Dresden", ["Vatikan"], "İki büyük nüsha Dresden ve Vatikan'dadır; 2018'de Türkmenistan'da üçüncü bir nüsha bulundu."),
("Mevlana'nın Mesnevi'si ____ dilinde yazılmıştır.", "Farsça", ["Fars"], "Mevlana eserlerini çoğunlukla dönemin edebiyat dili olan Farsçayla yazdı."),
("Nasreddin Hoca'nın Akşehir'deki türbesinin kapısı kilitlidir ama türbenin ____ yoktur.", "duvarı", ["duvarları", "duvar"], "Bu durum Hoca'nın mizahına uygun bir şaka olarak anlatılır."),
("Keloğlan masallarında Keloğlan çoğunlukla ____ ile birlikte yaşar.", "annesi", ["anası", "yaşlı annesi"], "Masalların çoğu 'Keloğlan ile anası' diye başlar."),
("Efsaneye göre Karagöz ve Hacivat, Bursa'daki ____ Camii'nin inşaatında çalışan iki ustaydı.", "Orhan", ["Orhan Gazi", "Orhan Camii"], "Şakalarıyla işi aksattıkları için idam edildikleri, sonra pişman olan hükümdarı avutmak için gölge oyununun doğduğu anlatılır."),
("Türk kahvesi 2013'te UNESCO'nun ____ Listesi'ne girdi.", "Somut Olmayan Kültürel Miras", ["somut olmayan kültürel miras"], "Türk kahvesi kültürü ve geleneği bu listede yer alır."),
("Efsaneye göre kahve ilk kez ____'da bir keçi çobanı tarafından keşfedildi.", "Etiyopya", ["Habeşistan"], "Kaldi adlı çobanın keçilerinin kahve çekirdeklerini yedikten sonra hareketlendiğini fark ettiği anlatılır."),
("Türkiye'de çay tarımı 1930'larda ____ ilinde başlatıldı.", "Rize", [], "Çay yetiştiriciliği için 1924'te kanun çıkarıldı; ilk büyük çay bahçeleri Rize'de kuruldu."),
("İngilizcede lokuma '____' denir.", "Turkish delight", ["Türk zevki"], "Lokum 18. yüzyıldan sonra Avrupa'da 'Turkish delight' adıyla ünlendi."),
("Simit, Osmanlı kayıtlarında ilk kez ____ yılında geçer.", "1525", [], "1525 tarihli Üsküdar kadı sicillerinde simitçilerden söz edilir."),
("Robert Kolej, ABD dışında hâlâ faaliyette olan en eski ____ okuludur.", "Amerikan", ["Amerikan okulu"], "Robert Kolej 1863'te İstanbul'da kuruldu."),
("Galatasaray Lisesi'nin eski adı ____'dir.", "Mekteb-i Sultani", ["Mekteb-i Sultani", "Galatasaray Mekteb-i Sultanisi"], "Okul 1868'de Fransızca eğitim veren Mekteb-i Sultani olarak yeniden düzenlendi."),
("İstanbul Üniversitesi'nin kökeni ____ yılına dayandırılır.", "1453", [], "Üniversite, Fatih'in fetihten sonra kurduğu medreseyi kuruluş tarihi olarak kabul eder."),
("Kapalıçarşı'da yaklaşık ____ dükkân vardır.", "4.000", ["4000", "dört bin"], "Kapalıçarşı, dünyanın en eski ve en büyük kapalı çarşılarından biridir."),
("Sultanahmet Camii'ne Avrupalılar iç süslemesinden dolayı '____ Cami' der.", "Mavi", ["Mavi Cami"], "Caminin içindeki 20 binden fazla İznik çinisi ağırlıklı mavi tonlardadır."),
("Sultanahmet Camii'nin ____ minaresi vardır.", "6", ["altı"], "Altı minare, yapıldığı dönemde Mekke'deki Mescid-i Haram'la eşitlik tartışmasına yol açmıştı."),
]

# Botların yazacağı inandırıcı yalanlar (doğru cevaba göre). Sayısal cevaplarda botlar gerçeğe yakın sayı uydurur.
BOT = {
    "Avni": ["Fatihi", "Sultani", "Mehmedi", "Gazi"], "Muhibbi": ["Kanuni", "Adli", "Sultani", "Muhteşem"], "Selimi": ["Yavuzi", "Kahri", "Şahi", "Adli"],
    "Kanuni Sultan Süleyman": ["II. Abdülhamid", "IV. Murad", "Fatih Sultan Mehmed", "I. Ahmed"],
    "marangozluk": ["hat sanatı", "okçuluk", "saat tamiri", "bahçıvanlık"], "Tahtakale": ["Eminönü", "Beyazıt", "Galata", "Üsküdar"],
    "narh": ["yasak", "vergi", "gümrük", "kota"], "Kağıthane": ["Göksu", "Alibey", "Ayamama", "Küçüksu"],
    "Gerçek Davud Ağa": ["Hezarfen Ahmed Çelebi", "İbrahim Müteferrika", "Kâtip Çelebi", "Lagari Hasan Çelebi"],
    "kazan": ["bayrak", "sancak", "kılıç", "çadır"], "tuğ": ["sancak", "çadır", "mızrak", "kazan"], "kös": ["nakkare", "zil", "def", "nevbet"],
    "Baklava Alayı": ["Helva Sohbeti", "Şerbet Alayı", "Lokma Günü", "Tatlı Bayramı"], "sarayda": ["Manisa'da", "Amasya'da", "Bursa'da", "Edirne'de"],
    "Kaşıkçı Elması": ["Ay Yıldız Elması", "Fatih Elması", "Hünkâr Elması", "Topkapı Pırlantası"], "Kayseri": ["Sivas", "Konya", "Karaman", "Eskişehir"],
    "Sai Mustafa Çelebi": ["Evliya Çelebi", "Baki", "Nefi", "Kâtip Çelebi"], "Süleymaniye": ["Selimiye", "Şehzade", "Mihrimah Sultan", "Fatih"],
    "Şahi": ["Balyemez", "Havan", "Kolomborna", "Ejder"], "şer'iye sicili": ["tahrir defteri", "ruznamçe", "divan defteri", "kanunname"],
    "Topkapı": ["Dolmabahçe", "Yıldız", "Beylerbeyi", "Çırağan"], "ceylan": ["dana", "keçi", "deve", "at"],
    "İzmir-Aydın": ["İstanbul-Edirne", "Bursa-Mudanya", "Haydarpaşa-İzmit", "Mersin-Adana"], "ikinci": ["üçüncü", "ilk", "dördüncü", "beşinci"],
    "Japonya": ["Çin", "Hindistan", "Endonezya", "Kore"], "Hiei": ["Yamato", "Fuji", "Asahi", "Sakura"],
    "matematik": ["tarih", "Fransızca", "coğrafya", "hat"], "Panama": ["Kalkuta", "Bosfor", "Şark", "Neptün"],
    "Liman von Sanders": ["Enver Paşa", "Esat Paşa", "Kâzım Karabekir", "Fevzi Çakmak"], "Sakarya": ["Kocatepe", "Dumlupınar", "Yıldırım", "Akıncı"],
    "Foks": ["Karabaş", "Paşa", "Fındık", "Duman"], "Kasapyan": ["Bilezikçiyan", "Ayvazyan", "Hacıbekiroğlu", "Karakaşyan"],
    "Darülmesai": ["Kızılay", "Darülaceze", "Darüşşafaka", "Himaye-i Etfal"], "Atatürk": ["Türkoğlu", "Ulu", "Başbuğ", "Önder"],
    "göğe ait": ["gök gibi", "göçebe", "yiğit kız", "uçan kız"],
    "Gül Esin": ["Saadet Kaya", "Melek Arslan", "Nimet Yılmaz", "Hatice Çiftçi"], "Müfide İlhan": ["Nermin Aksoy", "Leman Yücel", "Sabahat Er", "Türkan Demir"],
    "Süreyya Ağaoğlu": ["Bedia Akarsu", "Şükûfe Nihal", "Nezihe Tekin", "Mihrünnisa Şen"], "Safiye Ali": ["Zehra Fevzi", "Fatma Nur", "Leyla Saz", "Melahat Kurt"],
    "Afife Jale": ["Bedia Muvahhit", "Neyyire Neyir", "Şaziye Moral", "Cahide Sonku"], "Keriman Halis": ["Feriha Tevfik", "Naşide Saffet", "Günseli Başar", "Mübeccel Namık"],
    "Devrim": ["Anadol", "Murat", "Ankara", "Yıldız"], "benzin": ["akü", "su", "yağ", "fren"],
    "İstanbul Teknik Üniversitesi": ["TRT", "Ankara Radyosu", "Boğaziçi Üniversitesi", "Hava Kuvvetleri"],
    "Orhan Arda": ["Sedad Hakkı Eldem", "Vedat Tek", "Mimar Kemaleddin", "Seyfi Arkan"], "Yaşar Erkan": ["Yaşar Doğu", "Hamit Kaplan", "Celal Atik", "Nasuh Akar"],
    "İtalyan": ["Alman", "İsviçreli", "Fransız", "İspanyol"], "Avrupa": ["Asya", "dünya", "Akdeniz", "Ortadoğu"],
    "Mısır": ["Asur", "Babil", "Pers", "Urartu"], "Birleşmiş Milletler": ["Avrupa Parlamentosu", "NATO", "UNESCO", "Louvre"],
    "Lidyalılar": ["Sümerler", "Fenikeliler", "Hititler", "Frigler"], "Selçuk": ["Bergama", "Milas", "Didim", "Kuşadası"],
    "Bodrum": ["Milas", "Marmaris", "Datça", "Fethiye"], "Demre": ["Kaş", "Fethiye", "Kemer", "Side"],
    "Heinrich Schliemann": ["Arthur Evans", "Howard Carter", "Carl Humann", "Lord Elgin"], "Berlin": ["Londra", "Paris", "Viyana", "Münih"],
    "Champollion": ["Thomas Young", "Napolyon", "Howard Carter", "Flinders Petrie"], "Londra": ["Paris", "Kahire", "Berlin", "İskenderiye"],
    "Makedon": ["Mısırlı", "Romalı", "Pers", "Nubyalı"], "Flavius": ["Neron", "Augustus", "Sezar", "Hadrianus"],
    "Medusa": ["aslan", "boğa", "Zeus", "kartal"], "Justinianus": ["Konstantin", "Theodosius", "Herakleios", "Valens"],
    "Cenevizliler": ["Venedikliler", "Bizanslılar", "Osmanlılar", "Latinler"], "yılan": ["akrep", "örümcek", "arı", "çıyan"],
    "güzel": ["kanlı", "büyük", "kutsal", "eski"], "Mümtaz Mahal": ["Nur Cihan", "Cihan Ara", "Gevher Şad", "Ercüment Banu"],
    "Hiram Bingham": ["Howard Carter", "Francisco Pizarro", "Alexander von Humboldt", "Percy Fawcett"], "Fransa": ["İngiltere", "İspanya", "Kanada", "Hollanda"],
    "futbol": ["kart", "satranç", "beyzbol", "kriket"], "Alan Turing": ["John von Neumann", "Charles Babbage", "Niels Bohr", "Albert Einstein"],
    "küf": ["toz", "ekmek kırıntısı", "süt", "çamur"], "ortalama": ["kısa", "çok kısa", "cüce", "uzun"],
    "Harezmi": ["Farabi", "İbn-i Sina", "Biruni", "Cabir"], "fil": ["deve", "kartal", "kale", "su"],
    "El-Kanun fi't-Tıb": ["Kitabü'ş-Şifa", "Tıbb-ı Nebevi", "El-Havi", "Zahire"], "Vilhelm Thomsen": ["Wilhelm Radloff", "Ármin Vámbéry", "Max Müller", "Friedrich Hirth"],
    "Ali Emiri": ["Ahmed Vefik Paşa", "Ziya Gökalp", "Fuad Köprülü", "Necib Asım"], "harita": ["takvim", "şecere", "kaside", "dua"],
    "Dresden": ["Berlin", "Londra", "Paris", "Viyana"], "Farsça": ["Arapça", "Türkçe", "Çağatayca", "Rumca"],
    "duvarı": ["çatısı", "penceresi", "mezar taşı", "bekçisi"], "annesi": ["kız kardeşi", "dedesi", "ninesi", "babası"],
    "Orhan": ["Ulu", "Yeşil", "Emir Sultan", "Muradiye"], "Somut Olmayan Kültürel Miras": ["Dünya Mirası", "Dünya Belleği", "Gastronomi Mirası", "Yaşayan Hazineler"],
    "Etiyopya": ["Yemen", "Mısır", "Arabistan", "Hindistan"], "Rize": ["Trabzon", "Artvin", "Giresun", "Ordu"],
    "Turkish delight": ["Turkish candy", "Sultan's sweet", "Istanbul jelly", "Ottoman gum"], "Amerikan": ["İngiliz", "Fransız", "misyoner", "Alman"],
    "Mekteb-i Sultani": ["Mekteb-i Harbiye", "Darülfünun", "Mekteb-i Mülkiye", "Darüşşafaka"], "Mavi": ["Beyaz", "Yeşil", "Altın", "Turkuaz"],
    "Kanuni": [], "Üsküdar": ["Kadıköy", "Beşiktaş", "Eyüp", "Fındıklı"], "roket": ["balon", "kanat", "uçurtma", "sal"],
    "Cihannüma": ["Kitab-ı Bahriye", "Menazır", "Acaibü'l-Mahlukat", "Seyahatname"],
}


def main():
    kok = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    out = []
    for i, (s, c, e, a) in enumerate(S):
        assert "____" in s and s.count("____") == 1, s
        assert 0 < len(c) <= 40, c
        b = [x for x in BOT.get(c, []) if x.lower() != c.lower() and x.lower() not in [y.lower() for y in e]]
        out.append({"id": i + 1, "s": s, "c": c, "e": e, "a": a, "b": b})
    assert len({q["s"] for q in out}) == len(out)
    json.dump(out, open(os.path.join(kok, "data", "vakanuvis.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    sayisal = [q for q in out if not q["b"] and not all(ch.isdigit() or ch in ".:" for ch in q["c"])]
    print(len(out), "soru;", sum(1 for q in out if q["b"]), "soruda hazır bot yalanı; bot yalanı olmayan sözel soru:", [q["c"] for q in sayisal])


if __name__ == "__main__":
    main()
