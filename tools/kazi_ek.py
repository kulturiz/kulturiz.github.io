# Tarih Kazısı ek istekleri: tools/kazi_uret.py içinden çalıştırılır (istek() ve ISTEK oradan gelir).
# Biçim aynı: (cevap, puan, *diğer yazılışlar); puanlar 10/30/60/85/100, her istekte tek hazine (100).
# v verilmeyen isteklerin listesi tamdır; v verilenlerde listede olmayan cevap Vikipedi'de kategori/tanım/ilk cümleye göre denetlenir.

# ================= Türk ve Osmanlı tarihi =================
istek("osmanli-ada", "Osmanlı'nın bir dönem hâkimiyetinde bulunmuş bir ada söyle", "Osmanlı", [
    ("Kıbrıs", 10), ("Girit", 10), ("Rodos", 10), ("Midilli", 30), ("Sakız Adası", 30, "Sakız"), ("Limni", 30),
    ("Bozcaada", 30), ("Gökçeada", 30, "İmroz"), ("Eğriboz", 60, "Ağriboz", "Euboia"), ("Sisam", 60, "Samos"), ("İstanköy", 60, "Kos"),
    ("Taşoz", 60, "Thasos"), ("Cerbe", 85), ("Naksos", 85, "Nakşa"), ("Semadirek", 100),
], [("Malta", "Osmanlı 1565'te Malta'yı kuşattı ama alamadı."), ("Korfu", "Osmanlı Korfu'yu 1537 ve 1716'da kuşattı ama alamadı.", "Kerkira")],
   v=[["ada", "takımada"]])

istek("kurtulus-kadin", "Kurtuluş Savaşı'nda öne çıkmış bir kadın söyle", "Kurtuluş Savaşı", [
    ("Kara Fatma", 10, "Fatma Seher Erden"), ("Halide Edib Adıvar", 10, "Halide Edib", "Halide Edip"), ("Şerife Bacı", 10),
    ("Gördesli Makbule", 60, "Makbule Hanım"), ("Tayyar Rahmiye", 60), ("Kılavuz Hatice", 85),
    ("Nezahat Onbaşı", 60), ("Halime Çavuş", 100, "Halime Kocabıyık"),
], [("Nene Hatun", "Nene Hatun 1877-78 Osmanlı-Rus Savaşı'nda (93 Harbi) Erzurum'da savaştı.")],
   v=[["kurtuluş savaşı", "milli mücadele", "millî mücadele", "kuva-yi milliye", "türk-yunan savaşı"]])

istek("turk-sanat", "Geleneksel bir Türk el sanatı söyle", "Kültür Tarihi", [
    ("Ebru", 10), ("Hat", 10, "Hat sanatı"), ("Çini", 10), ("Halıcılık", 10, "Halı"), ("Minyatür", 30), ("Tezhip", 30),
    ("Kilim", 30), ("Telkari", 30), ("Seramik", 30), ("Oya", 30, "İğne oyası"), ("Bakırcılık", 60, "Bakır işçiliği"), ("Kündekari", 60),
    ("Sedefkârlık", 60, "Sedef kakma"), ("Ciltçilik", 60, "Cilt"), ("Katı'ı", 85, "Katı"), ("Lületaşı", 60, "Lüle taşı"),
    ("Yazmacılık", 85, "Yazma"), ("Hüsn-i hat", 30), ("Kalem işi", 60, "Kalemişi"), ("Vitray", 85, "Revzen"), ("Kaşıkçılık", 85),
    ("Okçuluk ve yay yapımı", 100, "Yay yapımı", "Kemankeşlik"),
], v=[["sanat", "zanaat", "el sanat", "süsleme", "dokuma", "el işi"]])

istek("turk-spor", "Geleneksel bir Türk sporu ya da oyunu söyle", "Kültür Tarihi", [
    ("Yağlı güreş", 10, "Yağlı pehlivan güreşi"), ("Cirit", 10), ("Okçuluk", 10, "Geleneksel okçuluk"), ("Aba güreşi", 30),
    ("Karakucak güreşi", 30, "Karakucak"), ("Kökbörü", 30, "Kökpar", "Buzkaşi"), ("Çöğen", 60, "Polo"), ("Matrak", 60),
    ("Aşık oyunu", 60, "Aşık"), ("Mangala", 30), ("Tomak", 85), ("Kuşak güreşi", 60), ("Tura", 85), ("Çelik çomak", 30),
    ("Kabak oyunu", 100, "Kabak atma"),
], v=[["spor", "güreş", "oyun", "binicilik", "atlı"]])

istek("osmanli-eyalet", "Bir Osmanlı eyaleti ya da beylerbeyliği söyle", "Osmanlı", [
    ("Rumeli Eyaleti", 10, "Rumeli"), ("Anadolu Eyaleti", 10, "Anadolu"), ("Mısır Eyaleti", 10, "Mısır"), ("Budin Eyaleti", 30, "Budin"),
    ("Bosna Eyaleti", 30, "Bosna"), ("Bağdat Eyaleti", 30, "Bağdat"), ("Şam Eyaleti", 30, "Şam"), ("Halep Eyaleti", 30, "Halep"),
    ("Trablusgarp Eyaleti", 30, "Trablusgarp"), ("Cezayir Eyaleti", 30, "Cezayir"), ("Tunus Eyaleti", 60, "Tunus"),
    ("Kıbrıs Eyaleti", 30, "Kıbrıs"), ("Karaman Eyaleti", 30, "Karaman"), ("Rum Eyaleti", 60, "Sivas Eyaleti"), ("Erzurum Eyaleti", 30, "Erzurum"),
    ("Diyarbekir Eyaleti", 30, "Diyarbakır Eyaleti", "Diyarbekir"), ("Musul Eyaleti", 60, "Musul"), ("Basra Eyaleti", 60, "Basra"),
    ("Yemen Eyaleti", 60, "Yemen"), ("Habeş Eyaleti", 85, "Habeş"), ("Kefe Eyaleti", 85, "Kefe"), ("Temeşvar Eyaleti", 85, "Temeşvar"),
    ("Cezayir-i Bahr-i Sefid Eyaleti", 85, "Cezayir-i Bahr-i Sefid"), ("Özi Eyaleti", 85, "Özi"), ("Lahsa Eyaleti", 85, "Lahsa"),
    ("Dulkadir Eyaleti", 60, "Dulkadir"), ("Trabzon Eyaleti", 60, "Trabzon"), ("Van Eyaleti", 60, "Van"), ("Girit Eyaleti", 60, "Girit"),
    ("Mora Eyaleti", 60, "Mora"), ("Silistre Eyaleti", 85, "Silistre"), ("Kanije Eyaleti", 85, "Kanije"), ("Eğri Eyaleti", 85, "Eğri"),
    ("Uyvar Eyaleti", 100, "Uyvar"),
], v=[["eyalet", "vilayet", "beylerbeyliği", "sancak"], ["osmanlı"]])

istek("yazit", "Bir eski Türk yazıtı ya da yazıt grubu söyle", "İslamiyet Öncesi", [
    ("Orhun Yazıtları", 10, "Orhun Abideleri", "Göktürk Yazıtları"), ("Kül Tigin Yazıtı", 10, "Kültigin Yazıtı", "Kül Tigin Anıtı"),
    ("Bilge Kağan Yazıtı", 10, "Bilge Kağan Anıtı"), ("Tonyukuk Yazıtı", 10, "Tonyukuk Anıtı"), ("Yenisey Yazıtları", 30),
    ("Ongin Yazıtı", 60), ("Küli Çor Yazıtı", 85, "İhe Hüşötü Yazıtı"), ("Şine Usu Yazıtı", 60, "Moyun Çor Yazıtı"),
    ("Talas Yazıtları", 60), ("Terhin Yazıtı", 85, "Tariat Yazıtı"), ("Tes Yazıtı", 85), ("Bugut Yazıtı", 85),
    ("Hoyto Tamir Yazıtları", 85), ("Karabalgasun Yazıtı", 85), ("Çoyr Yazıtı", 100, "Çoyren Yazıtı"),
], v=[["yazıt", "anıt", "abide"], ["türk", "göktürk", "uygur", "orhun", "yenisey", "kırgız"]])

istek("misir-turk", "Mısır'da hüküm sürmüş bir Türk devleti ya da hanedanı söyle", "Türk-İslam", [
    ("Memlükler", 10, "Memlük Devleti", "Memlük Sultanlığı", "Kölemenler"), ("Osmanlı Devleti", 10, "Osmanlı"),
    ("Tolunoğulları", 30, "Tolunoğulları Devleti", "Tulunoğulları"), ("İhşidiler", 60, "İhşidi Devleti", "İhşidoğulları"),
    ("Bahri Memlükleri", 85, "Bahriler", "Kıpçak Memlükleri"), ("Burci Memlükleri", 100, "Burciler", "Çerkez Memlükleri"),
], [("Eyyubiler", "Eyyubiler Kürt kökenli bir hanedandı."), ("Fatımiler", "Fatımiler Arap kökenli Şii bir hanedandı."),
    ("Kavalalı Mehmed Ali Paşa Hanedanı", "Kavalalı hanedanı Arnavut kökenliydi ve Osmanlı'ya bağlı bir hidivlikti.", "Kavalalılar", "Kavalalı")])

istek("seyhulislam", "Bir Osmanlı şeyhülislamı söyle", "Osmanlı", [
    ("Ebussuud Efendi", 10, "Ebussuud"), ("Molla Fenari", 30, "Şemseddin Fenari"), ("Kemalpaşazade", 30, "İbn Kemal"),
    ("Zenbilli Ali Cemali Efendi", 30, "Zembilli Ali Efendi", "Zenbilli"), ("Hoca Sadeddin Efendi", 60, "Hoca Sadeddin"),
    ("Dürrizade Abdullah Efendi", 60, "Dürrizade"), ("Mustafa Sabri Efendi", 85, "Mustafa Sabri"), ("Feyzullah Efendi", 60),
    ("Çatalcalı Ali Efendi", 85), ("Ürgüplü Mustafa Hayri Efendi", 85, "Mustafa Hayri Efendi"), ("Musa Kazım Efendi", 85),
    ("Yenişehirli Abdullah Efendi", 85), ("Medeni Mehmed Nuri Efendi", 100, "Medeni Mehmed Nuri"),
], v=[["şeyhülislam", "şeyh-ül islam", "şeyhü'l-islam"]])

istek("gazete", "Osmanlı ya da Kurtuluş Savaşı döneminden bir gazete ya da dergi söyle", "Kültür Tarihi", [
    ("Takvim-i Vekayi", 10, "Takvim-i Vekâyi"), ("Tercüman-ı Ahval", 10), ("Tasvir-i Efkâr", 10, "Tasvir-i Efkar"),
    ("Ceride-i Havadis", 30), ("Servet-i Fünun", 30), ("Hâkimiyet-i Milliye", 30, "Hakimiyet-i Milliye"), ("İrade-i Milliye", 30),
    ("Basiret", 60), ("İbret", 60), ("Hürriyet", 60), ("Tanin", 60), ("İkdam", 60), ("Sabah", 85), ("Genç Kalemler", 30),
    ("Sebilürreşad", 60, "Sırat-ı Müstakim"), ("Muhbir", 85), ("Diyojen", 85), ("Peyam-ı Sabah", 85), ("Malumat", 85),
    ("Mirat-ı Ahval", 100, "Mir'at-ı Ahval"),
], v=[["gazete", "dergi", "yayın", "mecmua"]])

istek("hoyuk", "Türkiye'den bir höyük ya da tarih öncesi yerleşim söyle", "Arkeoloji", [
    ("Göbeklitepe", 10, "Göbekli Tepe"), ("Çatalhöyük", 10), ("Karahantepe", 30), ("Çayönü", 30), ("Hacılar", 30, "Hacılar Höyük"),
    ("Alacahöyük", 30, "Alaca Höyük"), ("Kültepe", 30, "Kaniş", "Kaneş"), ("Aşıklı Höyük", 60), ("Arslantepe", 30, "Aslantepe"),
    ("Nevali Çori", 60), ("Boncuklu Höyük", 60), ("Domuztepe", 85), ("Yumuktepe", 60), ("Demircihöyük", 85), ("Ilıpınar", 85),
    ("Hoca Çeşme", 85), ("Kuruçay Höyük", 85), ("Norşuntepe", 85), ("Körtiktepe", 85), ("Yarımburgaz Mağarası", 85, "Yarımburgaz"),
    ("Karain Mağarası", 60, "Karain"), ("Hallan Çemi", 100),
], v=[["höyük", "neolitik", "kalkolitik", "tunç çağı", "arkeolojik", "prehistorik", "tarih öncesi", "paleolitik", "yerleşim", "mağara"],
      ["türkiye", "anadolu", " ili", "ilçe", "şanlıurfa", "konya", "çorum", "diyarbakır", "kayseri", "malatya"]])

istek("kurtulus-isyan", "Kurtuluş Savaşı sırasında Anadolu'da çıkan bir iç isyan söyle", "Kurtuluş Savaşı", [
    ("Anzavur İsyanı", 10, "Ahmet Anzavur İsyanı", "Anzavur"), ("Çerkez Ethem İsyanı", 10, "Çerkez Ethem"), ("Koçgiri İsyanı", 30, "Koçgiri"),
    ("Düzce İsyanı", 30, "Düzce"), ("Bolu İsyanı", 60), ("Yozgat İsyanı", 30, "Çapanoğlu İsyanı", "Çapanoğulları İsyanı"),
    ("Delibaş Mehmet İsyanı", 60, "Konya İsyanı", "Delibaş"), ("Demirci Mehmet Efe İsyanı", 60, "Demirci Mehmet Efe"),
    ("Hendek İsyanı", 60), ("Zile İsyanı", 85), ("Milli Aşireti İsyanı", 85, "Milli Aşiret İsyanı"), ("Adapazarı İsyanı", 85),
    ("Kuva-yi İnzibatiye", 60, "Kuvayı İnzibatiye", "Hilafet Ordusu"), ("Ali Batı İsyanı", 100, "Ali Batı"),
], v=[["isyan", "ayaklanma"], ["kurtuluş savaşı", "1919", "1920", "1921", "milli mücadele", "millî mücadele", "türkiye"]])

istek("cumhuriyet-isyan", "Cumhuriyet'in ilk yıllarında (1923-1938) yaşanmış bir isyan ya da olay söyle", "Cumhuriyet Tarihi", [
    ("Şeyh Said İsyanı", 10, "Şeyh Sait İsyanı", "Şeyh Said"), ("Menemen Olayı", 10, "Kubilay Olayı", "Menemen"),
    ("Ağrı İsyanları", 30, "Ağrı İsyanı"), ("Dersim İsyanı", 30, "Dersim Harekâtı"), ("Nasturi İsyanı", 60),
    ("İzmir Suikastı", 30, "İzmir Suikast Girişimi"), ("Zilan İsyanı", 85, "Zilan"), ("Raçkotan ve Raman Tenkil Harekâtı", 85, "Raçkotan"),
    ("Mutki İsyanı", 100),
], v=[["isyan", "ayaklanma", "olay", "suikast", "harekât", "harekat"], ["türkiye", "192", "193", "cumhuriyet"]])

istek("ataturk-aile", "Atatürk'ün ailesinden ya da manevi evlatlarından birini söyle", "Atatürk", [
    ("Zübeyde Hanım", 10, "Zübeyde"), ("Ali Rıza Efendi", 10, "Ali Rıza"), ("Makbule Atadan", 10, "Makbule"),
    ("Latife Uşaklıgil", 10, "Latife Hanım", "Latife"), ("Sabiha Gökçen", 10), ("Afet İnan", 10), ("Ülkü Adatepe", 30, "Ülkü"),
    ("Rukiye Erkin", 60, "Rukiye"), ("Nebile İrdelp", 60, "Nebile"), ("Zehra Aylin", 60, "Zehra"), ("Abdurrahim Tuncak", 60, "Abdurrahim"),
    ("Mustafa Demir", 85, "Çoban Mustafa"), ("Naciye", 85), ("Ragıp Bey", 100, "Ragıp Efendi"),
], v=[["atatürk"]])

istek("havaci", "Türk havacılık tarihinden bir isim söyle", "Bilim Tarihi", [
    ("Hezarfen Ahmed Çelebi", 10, "Hezarfen"), ("Sabiha Gökçen", 10), ("Vecihi Hürkuş", 10, "Vecihi"), ("Lagari Hasan Çelebi", 30, "Lagari"),
    ("Nuri Demirağ", 30), ("Fethi Bey", 60, "Tayyareci Fethi Bey", "Fethi"), ("Sadık Bey", 60, "Sadık"),
    ("Nuri Bey", 85, "Tayyareci Nuri Bey"), ("Bedriye Tahir Gökmen", 85, "Bedriye Tahir"), ("Fesa Evrensev", 100),
], v=[["havacı", "pilot", "uçak", "havacılık", "tayyare", "uçuş"]])

istek("ozan", "Bir halk ozanı ya da âşık söyle", "Kültür Tarihi", [
    ("Yunus Emre", 10), ("Karacaoğlan", 10), ("Âşık Veysel", 10, "Aşık Veysel", "Veysel"), ("Pir Sultan Abdal", 10, "Pir Sultan"),
    ("Neşet Ertaş", 10), ("Köroğlu", 30), ("Dadaloğlu", 30), ("Kaygusuz Abdal", 30), ("Âşık Mahzuni Şerif", 30, "Mahzuni Şerif", "Mahzuni"),
    ("Erzurumlu Emrah", 60), ("Âşık Ömer", 60), ("Gevheri", 60), ("Seyrani", 60), ("Âşık Dertli", 60, "Dertli"), ("Ruhsati", 85),
    ("Sümmani", 85), ("Bayburtlu Zihni", 85), ("Âşık Şenlik", 85), ("Âşık Daimi", 85), ("Âşık Ali İzzet", 85),
    ("Kul Nesimi", 85), ("Muhlis Abdal", 85), ("Teslim Abdal", 85), ("Âşık Reyhani", 85), ("Kul Himmet", 100),
], [("Nasreddin Hoca", "Nasreddin Hoca bir fıkra kahramanıdır; ozan ya da âşık değildir.")],
   v=[["ozan", "âşık", "aşık", "halk şair", "halk ozan", "halk müziği", "bağlama", "saz şair", "tekke şair", "alevi"]])

istek("dede-korkut", "Dede Korkut Hikâyeleri'nden bir kahraman söyle", "Kültür Tarihi", [
    ("Dede Korkut", 10), ("Deli Dumrul", 10), ("Bamsı Beyrek", 10, "Beyrek"), ("Tepegöz", 10), ("Salur Kazan", 10, "Kazan Han"),
    ("Basat", 30), ("Boğaç Han", 30, "Boğaç"), ("Dirse Han", 30), ("Banu Çiçek", 30), ("Bayındır Han", 30), ("Selcen Hatun", 60),
    ("Kan Turalı", 60), ("Uruz", 60, "Uruz Bey"), ("Burla Hatun", 60), ("Kazılık Koca", 60), ("Yegenek", 85), ("Segrek", 85),
    ("Egrek", 85), ("Bekil", 85), ("Emren", 85), ("Deli Karçar", 85), ("Aruz Koca", 85), ("Kıyan Selcük", 100),
], v=[["dede korkut"]])

istek("turk-mitoloji", "Türk mitolojisinden bir tanrı, ruh ya da varlık söyle", "İslamiyet Öncesi", [
    ("Gök Tanrı", 10, "Tengri", "Tanrı Ülgen"), ("Umay", 10, "Umay Ana"), ("Erlik", 10, "Erlik Han"), ("Ülgen", 30, "Bay Ülgen"),
    ("Asena", 10, "Bozkurt"), ("Kayra", 60, "Kayra Han"), ("Yer-Su", 30, "Yer Su"), ("Albastı", 30, "Albız"), ("Tulpar", 60),
    ("Ay Ata", 60), ("Kün Ana", 60, "Gün Ana"), ("Kızagan", 85), ("Mergen", 85), ("Ak Ana", 85), ("Od Ana", 85, "Ot Ana"),
    ("Yayık", 85), ("Şahmeran", 60), ("Ayzıt", 100),
], v=[["türk mitoloji", "türk-moğol", "türk moğol", "şamanizm", "tengri", "altay mitoloji", "yakut mitoloji"]])

istek("ataturk-okul", "Mustafa Kemal'in öğrenim gördüğü okullardan birini söyle", "Atatürk", [
    ("Harbiye", 10, "Mekteb-i Harbiye", "Harp Okulu", "Kara Harp Okulu"), ("Selanik Askeri Rüştiyesi", 10, "Askeri Rüştiye", "Selanik Askerî Rüştiyesi"),
    ("Manastır Askeri İdadisi", 10, "Manastır Askerî İdadisi", "Askeri İdadi"), ("Şemsi Efendi Okulu", 30, "Şemsi Efendi Mektebi"),
    ("Harp Akademisi", 30, "Mekteb-i Erkân-ı Harbiye", "Erkân-ı Harbiye", "Kurmay okulu"), ("Mahalle Mektebi", 60, "Hafız Mehmet Efendi Mahalle Mektebi"),
    ("Mülkiye Rüştiyesi", 100, "Selanik Mülkiye Rüştiyesi"),
], [("Harbiye Nezareti", "Harbiye Nezareti bir okul değil, Osmanlı'nın savaş bakanlığıdır.")])

istek("turk-cumhuriyet", "Bugün var olan bağımsız ya da özerk bir Türk cumhuriyeti söyle", "Dünya Tarihi", [
    ("Türkiye", 10), ("Azerbaycan", 10), ("Kazakistan", 10), ("Özbekistan", 10), ("Türkmenistan", 10), ("Kırgızistan", 10),
    ("Kuzey Kıbrıs Türk Cumhuriyeti", 10, "KKTC", "Kuzey Kıbrıs"), ("Tataristan", 30), ("Başkurdistan", 60), ("Nahçıvan", 30, "Nahçıvan Özerk Cumhuriyeti"),
    ("Saha Cumhuriyeti", 60, "Yakutistan", "Saha"), ("Çuvaşistan", 60), ("Tuva", 85, "Tuva Cumhuriyeti"), ("Hakasya", 100),
    ("Gagavuzya", 60, "Gagauz Yeri"), ("Karakalpakistan", 85), ("Altay Cumhuriyeti", 85, "Altay"),
], [("Moğolistan", "Moğolistan bir Moğol devletidir; Türk cumhuriyeti değildir.")])

istek("turk-dili", "Bir Türk dili ya da lehçesi söyle", "Kültür Tarihi", [
    ("Azerbaycan Türkçesi", 10, "Azerice", "Azerbaycanca"), ("Kazakça", 10, "Kazak Türkçesi"), ("Özbekçe", 10, "Özbek Türkçesi"),
    ("Türkmence", 10, "Türkmen Türkçesi"), ("Kırgızca", 10, "Kırgız Türkçesi"), ("Tatarca", 30, "Tatar Türkçesi", "Kazan Tatarcası"),
    ("Uygurca", 30, "Uygur Türkçesi"), ("Başkurtça", 60, "Başkurt Türkçesi"), ("Çuvaşça", 60), ("Yakutça", 60, "Sahaca", "Saha Türkçesi"),
    ("Gagavuzca", 60, "Gagauzca"), ("Kırım Tatarcası", 60), ("Karaçay-Balkarca", 85, "Karaçayca"), ("Kumukça", 85), ("Nogayca", 85),
    ("Tuvaca", 85), ("Hakasça", 85), ("Altayca", 85), ("Karakalpakça", 85), ("Çağatayca", 60, "Çağatay Türkçesi"), ("Halaçça", 85),
    ("Salarca", 85), ("Karayca", 85, "Karaimce"), ("Şorca", 85), ("Dolganca", 85), ("Osmanlı Türkçesi", 30, "Osmanlıca"),
    ("Hakaniye Türkçesi", 85, "Karahanlı Türkçesi"), ("Harezm Türkçesi", 85), ("Sarı Uygurca", 100),
], v=[["türk dil", "türk lehçe", "türki dil", "kıpçak", "oğuz dil", "karluk", "türkçe", "türk yazı dil"]])

istek("lale-devri", "Lale Devri'nden bir kişi, yapı ya da yenilik söyle", "Osmanlı", [
    ("Nevşehirli Damat İbrahim Paşa", 10, "Damat İbrahim Paşa", "Nevşehirli İbrahim Paşa"), ("III. Ahmed", 10),
    ("Matbaa", 10, "İlk Türk matbaası"), ("İbrahim Müteferrika", 10, "Müteferrika"), ("Nedim", 30), ("Patrona Halil", 30, "Patrona Halil İsyanı"),
    ("Sadabad Kasrı", 30, "Sadabad"), ("Yirmisekiz Mehmed Çelebi", 60, "Yirmisekiz Çelebi Mehmed Efendi"), ("Levni", 60, "Abdülcelil Levni"),
    ("Tulumbacı Ocağı", 60, "İtfaiye", "Tulumbacılar"), ("III. Ahmed Çeşmesi", 60), ("Çinicilik atölyesi (Tekfur Sarayı)", 85, "Tekfur Sarayı çini atölyesi"),
    ("Kâğıthane", 60, "Kağıthane"), ("Çırağan eğlenceleri", 85, "Çırağan şenlikleri"),
    ("Said Mehmed Efendi", 100, "Yirmisekizzade Said Mehmed"),
], v=[["lale devri", "iii\\. ahmed", "1718", "1730", "nevşehirli"]])

istek("osmanli-isyan", "Osmanlı tarihinden bir isyan ya da vaka söyle", "Osmanlı", [
    ("Celali İsyanları", 10, "Celali"), ("Patrona Halil İsyanı", 10, "Patrona Halil"), ("31 Mart Vakası", 10, "31 Mart"),
    ("Şeyh Bedreddin İsyanı", 30, "Şeyh Bedreddin"), ("Kabakçı Mustafa İsyanı", 30, "Kabakçı Mustafa"), ("Vaka-i Hayriye", 30),
    ("Edirne Vakası", 60), ("Kuleli Vakası", 60), ("Çınar Vakası", 60), ("Şahkulu İsyanı", 60, "Şahkulu"), ("Karayazıcı İsyanı", 60, "Karayazıcı"),
    ("Canbolatoğlu İsyanı", 85, "Canbolatoğlu"), ("Abaza Mehmed Paşa İsyanı", 60, "Abaza Mehmed Paşa"), ("Kalenderoğlu İsyanı", 100),
    ("Sırp İsyanı", 30, "Sırp Ayaklanması"), ("Mora İsyanı", 30, "Yunan İsyanı", "Rum İsyanı"), ("Tepedelenli Ali Paşa İsyanı", 60),
    ("Kavalalı Mehmed Ali Paşa İsyanı", 30, "Kavalalı İsyanı"), ("Alemdar Vakası", 85),
], v=[["isyan", "ayaklanma", "vaka", "olay", "darbe", "başkaldırı"], ["osmanlı", "türkiye", "anadolu", "selçuklu"]])

istek("balkan-sehir", "Balkan Savaşları'nda Osmanlı'nın kaybettiği bir şehir söyle", "Osmanlı", [
    ("Selanik", 10), ("Manastır", 10, "Bitola"), ("Üsküp", 10, "Skopje"), ("Yanya", 30, "Ioannina"), ("İşkodra", 30, "Shkodër"),
    ("Kırklareli", 60, "Kırkkilise"), ("Edirne", 30), ("Priştine", 60), ("Prizren", 60), ("Kavala", 60), ("Drama", 60), ("Serez", 60),
    ("Dedeağaç", 60, "Aleksandrupoli"), ("Gümülcine", 60, "Komotini"), ("Kumanova", 60), ("Ohri", 60), ("Kesriye", 85, "Kastoria"),
    ("İştip", 85), ("Kosova", 60), ("Debre", 85), ("Florina", 85, "Filorina"), ("Köprülü", 85, "Veles"), ("Tiran", 60), ("Dıraç", 85),
    ("Elbasan", 85), ("Avlonya", 85, "Vlora"), ("Mitroviça", 85), ("Yakova", 85), ("İpek", 85, "Peć"), ("Gostivar", 85), ("Kalkandelen", 85, "Tetovo"),
    ("Ustrumca", 100, "Strumica"),
], v=[["şehir", "kent", "belediye", "yerleşim", "ilçe", "başkent", "kasaba"],
      ["yunanistan", "bulgaristan", "sırbistan", "makedonya", "arnavutluk", "karadağ", "kosova", "balkan", "trakya"]])

istek("osmanli-okul", "Osmanlı'da kurulmuş bir okul ya da eğitim kurumu söyle", "Osmanlı", [
    ("Enderun", 10, "Enderun Mektebi"), ("Mekteb-i Harbiye", 10, "Harbiye"), ("Galatasaray Lisesi", 10, "Mekteb-i Sultani", "Galatasaray Sultanisi"),
    ("Darülfünun", 10, "İstanbul Darülfünunu"), ("Sahn-ı Seman Medreseleri", 30, "Sahn-ı Seman"), ("Süleymaniye Medresesi", 30, "Süleymaniye Medreseleri"),
    ("Mühendishane-i Bahri Hümayun", 30, "Mühendishane-i Bahri"), ("Mühendishane-i Berri Hümayun", 30, "Mühendishane-i Berri"),
    ("Mekteb-i Tıbbiye", 30, "Tıbbiye", "Tıbbiye-i Şahane"), ("Mekteb-i Mülkiye", 30, "Mülkiye"), ("Darülmuallimin", 60),
    ("Darüşşafaka", 30), ("Sanayi-i Nefise Mektebi", 60, "Sanayi-i Nefise"), ("Darülmuallimat", 85), ("Mekteb-i Maarif-i Adliye", 85),
    ("Mekteb-i Hukuk", 85), ("Darülelhan", 85), ("İnas Darülfünunu", 85), ("Orhan Gazi Medresesi", 100, "İznik Medresesi"),
], v=[["okul", "mektep", "mekteb", "medrese", "üniversite", "eğitim", "lise", "darülfünun", "akademi"], ["osmanlı", "istanbul", "türk", "bursa", "edirne", "iznik"]])

istek("ankara-yapi", "Ankara'dan tarihî bir yapı söyle", "Türkiye'de Tarih", [
    ("Anıtkabir", 10), ("Ankara Kalesi", 10), ("I. TBMM Binası", 10, "Birinci Meclis", "Kurtuluş Savaşı Müzesi", "I. Meclis"),
    ("Augustus Tapınağı", 30, "Augustus ve Roma Tapınağı"), ("Hacı Bayram Camii", 30, "Hacı Bayram-ı Veli Camii"),
    ("II. TBMM Binası", 30, "İkinci Meclis", "Cumhuriyet Müzesi"), ("Çankaya Köşkü", 30, "Pembe Köşk"), ("Etnografya Müzesi", 30, "Ankara Etnografya Müzesi"),
    ("Anadolu Medeniyetleri Müzesi", 30), ("Roma Hamamı", 60, "Ankara Roma Hamamı"), ("Julianus Sütunu", 60, "Belkız Minaresi"),
    ("Ankara Palas", 60), ("Aslanhane Camii", 60, "Ahi Şerafettin Camii"), ("Alaaddin Camii", 85, "Ankara Alaaddin Camii"),
    ("Ankara Garı", 60, "Ankara Tren Garı"), ("Gazi Lisesi", 85, "Gazi Eğitim Enstitüsü"),
    ("Ziraat Bankası Genel Müdürlük Binası", 85), ("Türk Ocağı Binası", 100, "Resim ve Heykel Müzesi"),
], v=[["ankara"]])

istek("bursa-yapi", "Bursa'dan tarihî bir yapı ya da yer söyle", "Türkiye'de Tarih", [
    ("Bursa Ulu Camii", 10, "Ulu Cami"), ("Yeşil Cami", 10, "Yeşil Camii"), ("Yeşil Türbe", 10), ("Cumalıkızık", 10),
    ("Muradiye Külliyesi", 30, "Muradiye"), ("Koza Han", 30, "Kozahan"), ("Osman Gazi ve Orhan Gazi Türbeleri", 30, "Osman Gazi Türbesi", "Orhan Gazi Türbesi"),
    ("Tophane Saat Kulesi", 30, "Bursa Saat Kulesi"), ("Emir Sultan Camii", 30), ("Yıldırım Bayezid Camii", 60, "Yıldırım Camii"),
    ("Orhan Gazi Camii", 60), ("Bursa Kalesi", 60, "Hisar"), ("Irgandı Köprüsü", 60), ("Eski Kaplıca", 85),
    ("Hüdavendigar Camii", 85, "I. Murad Camii"), ("Kapalıçarşı", 85, "Bursa Kapalıçarşı", "Bedesten"), ("Fidan Han", 85), ("Pirinç Han", 85),
    ("Tuz Pazarı", 85), ("Misi Köyü", 100, "Gümüştepe"),
], v=[["bursa"]])

istek("konya-yapi", "Konya'dan tarihî bir yapı ya da yer söyle", "Türkiye'de Tarih", [
    ("Mevlana Müzesi", 10, "Mevlana Türbesi"), ("Alaaddin Camii", 10, "Konya Alaaddin Camii"), ("İnce Minareli Medrese", 10),
    ("Karatay Medresesi", 30), ("Sırçalı Medrese", 60), ("Sahip Ata Külliyesi", 60, "Sahib Ata"), ("Şems-i Tebrizi Türbesi", 60, "Şems Türbesi"),
    ("Selimiye Camii", 60, "Konya Selimiye Camii"), ("Aziziye Camii", 60), ("Alaeddin Köşkü", 85), ("Sille", 60),
    ("Zazadin Han", 85, "Zazadin Hanı"), ("Horozlu Han", 85), ("Kilistra", 85), ("Çatalhöyük", 30),
    ("Beyşehir Eşrefoğlu Camii", 85, "Eşrefoğlu Camii"), ("Kubadabad Sarayı", 100, "Kubadabad"),
], [("Sultan Hanı", "Sultanhanı kervansarayı Aksaray'dadır (bir diğeri Kayseri'de); Konya'da değildir.", "Sultanhanı")],
   v=[["konya", "beyşehir"]])

istek("edirne-yapi", "Edirne'den tarihî bir yapı ya da yer söyle", "Türkiye'de Tarih", [
    ("Selimiye Camii", 10, "Selimiye"), ("Eski Cami", 30, "Eski Camii"), ("Üç Şerefeli Camii", 30, "Üç Şerefeli"),
    ("II. Bayezid Külliyesi", 30, "Edirne Darüşşifası", "Sağlık Müzesi"), ("Edirne Sarayı", 60, "Saray-ı Cedid-i Amire", "Edirne Yeni Sarayı"),
    ("Rüstem Paşa Kervansarayı", 60), ("Ali Paşa Çarşısı", 60), ("Meriç Köprüsü", 60), ("Karaağaç Garı", 60, "Karaağaç İstasyonu"),
    ("Sveti Georgi Kilisesi", 85, "Bulgar Kilisesi"), ("Büyük Sinagog", 85, "Edirne Büyük Sinagogu"), ("Muradiye Camii", 85, "Edirne Muradiye Camii"),
    ("Semiz Ali Paşa Çarşısı", 85, "Semiz Ali Paşa"), ("Makedon Kulesi", 85), ("Kasr-ı Adalet", 85, "Adalet Kasrı"), ("Kırkpınar", 30, "Kırkpınar Yağlı Güreşleri"),
    ("Gazi Mihal Köprüsü", 85, "Gazi Mihal Camii"), ("Şah Melek Paşa Camii", 100),
], v=[["edirne"]])

istek("kapadokya", "Kapadokya'dan bir yer ya da tarihî yapı söyle", "Türkiye'de Tarih", [
    ("Göreme", 10, "Göreme Açık Hava Müzesi"), ("Ürgüp", 10), ("Uçhisar", 10, "Uçhisar Kalesi"), ("Avanos", 10), ("Derinkuyu Yeraltı Şehri", 10, "Derinkuyu"),
    ("Kaymaklı Yeraltı Şehri", 30, "Kaymaklı"), ("Ihlara Vadisi", 30, "Ihlara"), ("Zelve", 30, "Zelve Açık Hava Müzesi"), ("Paşabağ", 30, "Paşabağları"),
    ("Ortahisar", 30), ("Mustafapaşa", 60, "Sinasos"), ("Soğanlı", 60, "Soğanlı Vadisi"), ("Çavuşin", 60), ("Selime Manastırı", 60, "Selime Katedrali"),
    ("Tokalı Kilise", 60), ("Karanlık Kilise", 60), ("Gülşehir", 60), ("Aşıklar Vadisi", 60), ("Güvercinlik Vadisi", 60), ("Özkonak Yeraltı Şehri", 85, "Özkonak"),
    ("Gümüşler Manastırı", 85), ("Açıksaray", 85, "Açık Saray"), ("Tatlarin Yeraltı Şehri", 85, "Tatlarin"), ("Keşlik Manastırı", 100),
], v=[["kapadokya", "nevşehir", "aksaray", "kayseri", "niğde"]])

istek("topkapi", "Topkapı Sarayı'ndan bir bölüm, kapı ya da köşk söyle", "Osmanlı", [
    ("Harem", 10, "Harem-i Hümayun"), ("Babüsselam", 10, "Orta Kapı"), ("Babıhümayun", 10, "Bab-ı Hümayun", "Saltanat Kapısı"),
    ("Kubbealtı", 10, "Divan-ı Hümayun Salonu"), ("Enderun", 30), ("Bab-üs Saade", 30, "Babüssaade", "Akağalar Kapısı"),
    ("Has Oda", 30, "Mukaddes Emanetler Dairesi", "Kutsal Emanetler", "Hırka-i Saadet Dairesi"), ("Bağdat Köşkü", 30), ("Revan Köşkü", 30),
    ("Adalet Kulesi", 30), ("Arz Odası", 30), ("Hazine Dairesi", 30, "Hazine", "Fatih Köşkü"), ("Saray Mutfakları", 30, "Matbah-ı Amire", "Mutfaklar"),
    ("Mecidiye Köşkü", 60), ("Sünnet Odası", 60), ("Valide Sultan Dairesi", 60), ("İftariye Kameriyesi", 60, "İftariye Köşkü"), ("Sofa Köşkü", 85, "Mustafa Paşa Köşkü"),
    ("III. Ahmed Kütüphanesi", 85, "Enderun Kütüphanesi"), ("Kuşhane Kapısı", 85), ("Ağalar Camii", 85), ("Çinili Köşk", 60), ("Has Ahırlar", 85),
    ("Hekimbaşı Odası", 100, "Başlala Kulesi"),
], v=[["topkapı sarayı", "topkapı"]])

istek("gemi", "Osmanlı ya da Türk tarihinden ünlü bir gemi söyle", "Osmanlı", [
    ("Ertuğrul Fırkateyni", 10, "Ertuğrul"), ("Bandırma Vapuru", 10, "Bandırma"), ("Nusret Mayın Gemisi", 10, "Nusret"),
    ("Yavuz Muharebe Kruvazörü", 10, "Yavuz", "Yavuz Sultan Selim", "Goeben"), ("Hamidiye Kruvazörü", 30, "Hamidiye"),
    ("Midilli Kruvazörü", 60, "Midilli", "Breslau"), ("Mesudiye Zırhlısı", 60, "Mesudiye"), ("Barbaros Hayreddin Zırhlısı", 60),
    ("Turgut Reis Zırhlısı", 60), ("Mahmudiye Kalyonu", 60, "Mahmudiye"), ("Muavenet-i Milliye", 100, "Muavenet"),
    ("Peyk-i Şevket", 85), ("Berk-i Satvet", 85), ("Abdülhamid Denizaltısı", 85, "Abdülhamit Denizaltısı"), ("Sultan Osman-ı Evvel", 85, "Reşadiye Zırhlısı"),
    ("Mecidiye Kruvazörü", 85, "Mecidiye"), ("Gülcemal Vapuru", 60, "Gülcemal"), ("Alemdar Gemisi", 85, "Alemdar"),
    ("Dumlupınar Denizaltısı", 60, "Dumlupınar"),
], v=[["gemi", "fırkateyn", "firkateyn", "zırhlı", "kruvazör", "denizaltı", "vapur", "muhrip", "kalyon", "korvet", "torpido"]])

istek("efe", "Bir efe, zeybek ya da Anadolu halk kahramanı söyle", "Kültür Tarihi", [
    ("Yörük Ali Efe", 10, "Yörük Ali"), ("Çakırcalı Mehmet Efe", 10, "Çakırcalı", "Çakıcı"), ("Köroğlu", 10), ("Demirci Mehmet Efe", 30),
    ("Atçalı Kel Mehmet", 30, "Kel Mehmet Efe", "Atçalı"), ("Sökeli Ali Efe", 60), ("Gökçen Efe", 60), ("Dadaloğlu", 60),
    ("Mestan Efe", 85), ("Gizik Duran", 100),
], [("İnce Memed", "İnce Memed, Yaşar Kemal'in romanındaki kurgusal bir kahramandır.", "İnce Mehmed")],
   v=[["efe", "zeybek", "eşkıya", "halk kahraman", "kuva-yi milliye", "kuvâ-yi milliye"]])

istek("guresci", "Ünlü bir Türk güreşçisi ya da pehlivanı söyle", "Kültür Tarihi", [
    ("Koca Yusuf", 10), ("Kurtdereli Mehmet Pehlivan", 10, "Kurtdereli"), ("Hamit Kaplan", 30), ("Yaşar Doğu", 10), ("Hamza Yerlikaya", 10),
    ("Taha Akgül", 10), ("Rıza Kayaalp", 10), ("Mustafa Dağıstanlı", 30), ("Gazanfer Bilge", 30), ("Adalı Halil", 30),
    ("Kara Ahmet", 60, "Kara Ahmet Pehlivan"), ("Hergeleci İbrahim", 60), ("Nasuh Akar", 60), ("Celal Atik", 60), ("Hüseyin Akbaş", 60),
    ("Mehmet Oktav", 85), ("Ahmet Bilek", 85), ("Recep Kara", 60), ("Ahmet Taşçı", 85), ("Müzahir Sille", 85), ("Kazım Ayvaz", 85),
    ("Mithat Bayrak", 85), ("Ahmet Kireççi", 100),
], [("Naim Süleymanoğlu", "Naim Süleymanoğlu haltercidir; güreşçi değildir.", "Naim")],
   v=[["güreşçi", "pehlivan", "güreş"]])

istek("kurtulus-roman", "Kurtuluş Savaşı'nı anlatan bir roman, destan ya da eser söyle", "Kültür Tarihi", [
    ("Nutuk", 10, "Söylev"), ("Ateşten Gömlek", 10), ("Kuvayi Milliye Destanı", 10, "Kurtuluş Savaşı Destanı", "Kuvâyi Milliye"),
    ("Yaban", 30), ("Vurun Kahpeye", 30), ("Yorgun Savaşçı", 30), ("Küçük Ağa", 30), ("Sodom ve Gomore", 60),
    ("Türk'ün Ateşle İmtihanı", 60), ("Esir Şehrin İnsanları", 60), ("İstiklal Marşı", 60, "İstiklâl Marşı"), ("Ankara", 85),
    ("Küçük Ağa Ankara'da", 100),
], [("Çalıkuşu", "Çalıkuşu, Kurtuluş Savaşı'nı değil bir öğretmenin Anadolu yıllarını anlatır.")],
   v=[["kurtuluş savaşı", "milli mücadele", "millî mücadele", "işgal"], ["roman", "eser", "kitap", "destan", "şiir", "anı", "hatırat", "film", "oyun"]])

# ================= Dünya tarihi =================
istek("mezopotamya-kral", "Mezopotamya'dan bir kral ya da hükümdar söyle", "İlk Çağ", [
    ("Hammurabi", 10), ("Gılgamış", 10, "Gilgamış", "Gilgameş"), ("Akadlı Sargon", 10, "Sargon", "I. Sargon"), ("II. Nebukadnezar", 10, "Nebukadnezar", "Buhtunnasır"),
    ("Asurbanipal", 30), ("Sanherib", 30), ("II. Sargon", 60), ("Ur-Nammu", 60), ("Naram-Sin", 60), ("III. Tiglat-Pileser", 60, "Tiglat-Pileser"),
    ("Gudea", 85), ("Şulgi", 85), ("Nabonid", 85, "Nabonidus"), ("Asarhaddon", 85), ("II. Asurnasirpal", 85, "Asurnasirpal"),
    ("III. Şalmaneser", 85, "Şalmaneser"), ("Lugalzagesi", 85), ("Eannatum", 85), ("Urukagina", 100, "Uruinimgina"),
], v=[["kral", "hükümdar", "kraliçe"], ["sümer", "akad", "babil", "asur", "mezopotamya", "ur hanedan", "lagaş", "uruk"]])

istek("misir-tanri", "Bir antik Mısır tanrısı ya da tanrıçası söyle", "İlk Çağ", [
    ("Ra", 10, "Re", "Amon-Ra"), ("Osiris", 10), ("İsis", 10, "Isis"), ("Horus", 10), ("Anubis", 10), ("Set", 30, "Seth"),
    ("Thoth", 30, "Tot"), ("Amon", 30, "Amun"), ("Bastet", 30), ("Hathor", 30), ("Ptah", 60), ("Aton", 30, "Aten"), ("Sobek", 60),
    ("Maat", 60), ("Nut", 60), ("Geb", 60), ("Sekhmet", 60, "Sahmet"), ("Neftis", 85, "Nephthys"), ("Şu", 85, "Shu"), ("Tefnut", 85),
    ("Khnum", 85, "Hnum"), ("Bes", 85), ("Apep", 85, "Apophis"), ("Montu", 85), ("Taweret", 85), ("Heket", 100, "Heqet"),
], v=[["mısır mitoloji", "mısır tanrı", "antik mısır", "mısır din"]])

istek("iskandinav-tanri", "İskandinav (Nors) mitolojisinden bir tanrı ya da varlık söyle", "Dünya Kültürü", [
    ("Odin", 10), ("Thor", 10), ("Loki", 10), ("Freya", 30, "Freyja"), ("Frigg", 30), ("Baldr", 30, "Balder"), ("Heimdall", 30),
    ("Tyr", 60), ("Freyr", 60), ("Hel", 60), ("Njord", 60, "Njörðr"), ("Fenrir", 30), ("Jörmungandr", 60, "Midgard Yılanı"),
    ("Valkür", 30, "Valkyrie", "Valküre"), ("Ymir", 60), ("Bragi", 85), ("Idun", 85, "Iðunn"), ("Sif", 85), ("Vidar", 85),
    ("Sleipnir", 60), ("Yggdrasil", 60), ("Hodr", 85, "Höðr"), ("Ullr", 85), ("Forseti", 100),
], v=[["iskandinav mitoloji", "nors mitoloji", "germen mitoloji", "iskandinav tanrı", "nors tanrı"]])

istek("yunan-kahraman", "Yunan mitolojisinden bir kahraman söyle", "Dünya Kültürü", [
    ("Herakles", 10, "Herkül", "Hercules"), ("Akhilleus", 10, "Aşil", "Achilles"), ("Odysseus", 10, "Ulysses"), ("Perseus", 10),
    ("Theseus", 30), ("Iason", 30, "Jason"), ("Hektor", 30, "Hector"), ("Agamemnon", 30), ("Paris", 30), ("Orpheus", 30, "Orfeus"),
    ("Aeneas", 60, "Aineias"), ("Aias", 60, "Ajax"), ("Menelaos", 60), ("Patroklos", 60), ("Bellerophon", 60), ("Atalante", 60, "Atalanta"),
    ("Oidipus", 60, "Ödipus"), ("Kadmos", 85), ("Meleagros", 85), ("Penelope", 60), ("Helen", 30, "Helena", "Truvalı Helen"),
    ("Diomedes", 85), ("Telemakhos", 85), ("Peleus", 85), ("Philoktetes", 100),
], v=[["yunan mitoloji", "troya savaşı", "truva savaşı", "yunan kahraman", "ilyada", "odysseia", "argonot"]])

istek("antik-bilim", "Antik Yunan ya da Helenistik dönemden bir bilim insanı söyle", "Bilim Tarihi", [
    ("Arkhimedes", 10, "Arşimet", "Archimedes"), ("Öklid", 10, "Eukleides"), ("Pisagor", 10, "Pythagoras"), ("Hipokrat", 10, "Hippokrates"),
    ("Thales", 10, "Miletli Thales"), ("Eratosthenes", 30), ("Batlamyus", 30, "Ptolemaios", "Klaudios Ptolemaios"), ("Galenos", 30, "Bergamalı Galenos", "Galen"),
    ("Hipparkhos", 60, "Hipparchus"), ("Aristarkhos", 60, "Sisamlı Aristarkhos"), ("Heron", 60, "İskenderiyeli Heron"), ("Hypatia", 60),
    ("Diophantos", 60, "Diofantus"), ("Strabon", 60), ("Pergeli Apollonios", 85, "Apollonios"), ("Dioskorides", 85, "Anazarbuslu Dioskorides"),
    ("Eudoksos", 85, "Knidoslu Eudoksos"), ("Ktesibios", 85), ("Herophilos", 85), ("Theophrastos", 85), ("Arkhytas", 100, "Archytas"),
], v=[["matematik", "astronom", "hekim", "mühendis", "mucit", "coğrafya", "bilim insan", "fizik", "botanik", "tıp", "geometri"],
      ["antik", "yunan", "helenistik", "iskenderiye", "roma", "m\\.ö", "mö ", "miletli", "bergama", "sisam"]])

istek("mucit", "Tarihten ünlü bir mucit söyle", "Bilim Tarihi", [
    ("Thomas Edison", 10, "Edison"), ("Nikola Tesla", 10, "Tesla"), ("Johannes Gutenberg", 10, "Gutenberg"), ("Graham Bell", 10, "Alexander Graham Bell", "Bell"),
    ("Wright Kardeşler", 10, "Wright", "Orville Wright", "Wilbur Wright"), ("Leonardo da Vinci", 10, "Da Vinci"), ("James Watt", 30, "Watt"),
    ("Guglielmo Marconi", 30, "Marconi"), ("Alfred Nobel", 30, "Nobel"), ("Samuel Morse", 30, "Morse"), ("Karl Benz", 30, "Benz"),
    ("Rudolf Diesel", 30, "Diesel"), ("Lumière Kardeşler", 60, "Lumière"), ("Benjamin Franklin", 30, "Franklin"), ("Gottlieb Daimler", 60, "Daimler"),
    ("George Stephenson", 60, "Stephenson"), ("Alessandro Volta", 60, "Volta"), ("Cezeri", 30, "El-Cezeri"), ("Hezarfen Ahmed Çelebi", 60, "Hezarfen"),
    ("Tim Berners-Lee", 60), ("John Logie Baird", 85, "Baird"), ("Louis Braille", 60, "Braille"), ("George Eastman", 85, "Eastman"),
    ("Elisha Otis", 85, "Otis"), ("Charles Babbage", 60, "Babbage"), ("Joseph Niépce", 85, "Niépce"), ("Edmund Cartwright", 85),
    ("Richard Arkwright", 85), ("Denis Papin", 100, "Papin"),
], v=[["mucit", "icat", "mühendis", "bilim insan", "fizikçi", "kimyager", "sanayici", "girişimci", "matbaa"]])

istek("bilim-avrupa", "Yeni Çağ ya da sonrasından bir bilim insanı söyle (Avrupa/Amerika)", "Bilim Tarihi", [
    ("Isaac Newton", 10, "Newton"), ("Albert Einstein", 10, "Einstein"), ("Galileo Galilei", 10, "Galileo", "Galile"), ("Kopernik", 10, "Nikolaus Kopernikus", "Copernicus"),
    ("Charles Darwin", 10, "Darwin"), ("Marie Curie", 10, "Curie", "Madam Curie"), ("Johannes Kepler", 30, "Kepler"), ("Louis Pasteur", 30, "Pasteur"),
    ("Michael Faraday", 30, "Faraday"), ("Gregor Mendel", 30, "Mendel"), ("Stephen Hawking", 10, "Hawking"), ("Niels Bohr", 30, "Bohr"),
    ("Max Planck", 30, "Planck"), ("Antoine Lavoisier", 30, "Lavoisier"), ("Dmitri Mendeleyev", 30, "Mendeleyev"), ("James Clerk Maxwell", 60, "Maxwell"),
    ("Alexander Fleming", 30, "Fleming"), ("Ernest Rutherford", 60, "Rutherford"), ("Werner Heisenberg", 60, "Heisenberg"), ("John Dalton", 60, "Dalton"),
    ("Blaise Pascal", 60, "Pascal"), ("Leonhard Euler", 60, "Euler"), ("Carl Friedrich Gauss", 60, "Gauss"), ("Carl Linnaeus", 60, "Linnaeus", "Linne"),
    ("Tycho Brahe", 60), ("Robert Boyle", 60, "Boyle"), ("Christiaan Huygens", 85, "Huygens"), ("Wilhelm Röntgen", 60, "Röntgen"),
    ("Enrico Fermi", 60, "Fermi"), ("Erwin Schrödinger", 60, "Schrödinger"), ("Edwin Hubble", 60, "Hubble"), ("Lise Meitner", 85, "Meitner"),
    ("Andreas Vesalius", 85, "Vesalius"), ("William Harvey", 85, "Harvey"), ("Robert Hooke", 85, "Hooke"), ("Antonie van Leeuwenhoek", 85, "Leeuwenhoek"),
    ("André-Marie Ampère", 85, "Ampère"), ("Alfred Wegener", 85, "Wegener"), ("Emmy Noether", 85, "Noether"), ("Ignaz Semmelweis", 100, "Semmelweis"),
], v=[["fizikçi", "kimyager", "matematikçi", "astronom", "biyolog", "bilim insan", "doğa bilimci", "doğabilimci", "hekim", "mucit",
       "botanikçi", "jeolog", "mühendis", "bilim adam", "fizyolog", "mikrobiyolog", "genetikçi"]])

istek("tr-bilim", "Cumhuriyet döneminden bir Türk bilim insanı söyle", "Bilim Tarihi", [
    ("Aziz Sancar", 10), ("Cahit Arf", 10), ("Gazi Yaşargil", 10, "Mahmut Gazi Yaşargil"), ("Hulusi Behçet", 10), ("Feza Gürsey", 30),
    ("Oktay Sinanoğlu", 30), ("Canan Dağdeviren", 30), ("Türkan Saylan", 30), ("Celal Şengör", 30, "A. M. Celal Şengör"), ("Mustafa İnan", 60),
    ("Erdal İnönü", 60), ("Gökhan Hotamışlıgil", 60), ("Behram Kurşunoğlu", 60), ("Ratip Berker", 85), ("Kerim Erim", 85),
    ("Muzaffer Şerif", 60), ("Afet İnan", 60), ("Uğur Şahin", 30), ("Özlem Türeci", 30), ("Nüzhet Gökdoğan", 85),
    ("Mazhar Osman", 85, "Mazhar Osman Uzman"), ("Akil Muhtar Özden", 85), ("Hamit Dilgan", 100),
], v=[["bilim insan", "fizikçi", "matematikçi", "kimyager", "hekim", "mühendis", "akademisyen", "profesör", "bilim adam", "tıp", "biyolog",
       "jeolog", "psikolog", "tarihçi", "astronom", "doktor", "cerrah"], ["türk"]])

istek("cumhuriyet-mimar", "Cumhuriyet döneminden bir Türk mimarı söyle", "Kültür Tarihi", [
    ("Mimar Kemaleddin", 10, "Kemaleddin Bey"), ("Vedat Tek", 10, "Mimar Vedat"), ("Sedad Hakkı Eldem", 10, "Sedad Eldem"),
    ("Seyfi Arkan", 30), ("Arif Hikmet Koyunoğlu", 30), ("Emin Onat", 30), ("Orhan Arda", 60), ("Behruz Çinici", 30),
    ("Turgut Cansever", 30), ("Şevki Balmumcu", 60), ("Zeki Sayar", 85), ("Vedat Dalokay", 30), ("Hilmi Şenalp", 85),
    ("Cengiz Bektaş", 60), ("Rüknettin Güney", 85), ("Utarit İzgi", 85), ("Leman Tomsu", 100),
], [("Mimar Sinan", "Mimar Sinan 16. yüzyılda yaşamış bir Osmanlı mimarıdır.", "Sinan")],
   v=[["mimar"], ["türk", "türkiye"]])

istek("amerika-uygarlik", "Kolomb öncesi Amerika'dan bir uygarlık ya da halk söyle", "Dünya Tarihi", [
    ("Mayalar", 10, "Maya", "Maya uygarlığı"), ("Aztekler", 10, "Aztek", "Aztek İmparatorluğu"), ("İnkalar", 10, "İnka", "İnka İmparatorluğu"),
    ("Olmekler", 30, "Olmek"), ("Toltekler", 60, "Toltek"), ("Zapotekler", 60, "Zapotek"), ("Teotihuacan", 60), ("Nazca", 60, "Nazka"),
    ("Mixtekler", 85, "Mişteka"), ("Moche", 85), ("Chavín", 85, "Chavin"), ("Tiwanaku", 85, "Tiahuanaco"), ("Chimú", 85, "Çimu"),
    ("Anasazi", 85, "Atalar Pueblosu"), ("Mississippi kültürü", 85), ("Taínolar", 85, "Taino"), ("Muisca", 85), ("Wari", 85, "Huari"),
    ("Caral", 100, "Norte Chico"),
], v=[["uygarlık", "medeniyet", "kültür", "halk", "imparatorluk", "kent", "şehir", "arkeolojik"],
      ["amerika", "mezoamerika", "meksika", "peru", "bolivya", "kolomb öncesi", "kolomb", "and dağları", "yerli"]])

istek("afrika-devlet", "Afrika tarihinden bir krallık ya da imparatorluk söyle (Mısır hariç)", "Dünya Tarihi", [
    ("Kartaca", 10), ("Mali İmparatorluğu", 10, "Mali"), ("Etiyopya İmparatorluğu", 30, "Habeşistan"), ("Gana İmparatorluğu", 30, "Gana"),
    ("Songay İmparatorluğu", 30, "Songay"), ("Aksum Krallığı", 30, "Aksum"), ("Kuş Krallığı", 60, "Kuş", "Kush", "Nubya"), ("Zulu Krallığı", 30, "Zulu"),
    ("Büyük Zimbabve", 60, "Zimbabve Krallığı"), ("Benin Krallığı", 60, "Benin"), ("Kongo Krallığı", 60, "Kongo"), ("Numidya", 60),
    ("Aşanti İmparatorluğu", 85, "Asante", "Aşanti"), ("Kanem-Bornu", 85, "Kanem"), ("Oyo İmparatorluğu", 85, "Oyo"), ("Dahomey Krallığı", 85, "Dahomey"),
    ("Meroe", 85), ("Mutapa", 85, "Monomotapa"), ("Kilva Sultanlığı", 85, "Kilwa"), ("Sokoto Halifeliği", 85, "Sokoto"), ("Merina Krallığı", 100, "Madagaskar Krallığı"),
], v=[["krallık", "imparatorluk", "devlet", "sultanlık", "uygarlık", "halifelik", "kent"],
      ["afrika", "mali", "gana", "nijer", "sudan", "etiyopya", "nijerya", "zimbabve", "tunus", "madagaskar", "kongo", "benin", "çad"]])

istek("babur", "Babür İmparatorluğu'ndan bir hükümdar ya da yapı söyle", "Türk-İslam", [
    ("Babür Şah", 10, "Babür", "Zahireddin Muhammed Babür"), ("Ekber Şah", 10, "Ekber", "Celaleddin Ekber"), ("Şah Cihan", 10),
    ("Tac Mahal", 10, "Taj Mahal"), ("Hümayun", 30, "Hümayun Şah"), ("Cihangir", 30, "Cihangir Şah"), ("Evrengzib", 30, "Alemgir", "Aurangzeb"),
    ("Kızıl Kale", 30, "Lal Kale", "Delhi Kızıl Kalesi"), ("Hümayun Türbesi", 60), ("Agra Kalesi", 60), ("Fatihpur Sikri", 60),
    ("Cuma Mescidi", 85, "Delhi Cuma Camii", "Jama Mescidi"), ("II. Bahadır Şah", 60, "Bahadır Şah Zafer"), ("Nur Cihan", 60), ("Mümtaz Mahal", 60),
    ("Badşahi Camii", 85, "Lahor Badşahi Camii"), ("Şalimar Bahçeleri", 85), ("Dara Şükuh", 85), ("Farruh Siyer", 85), ("I. Bahadır Şah", 85),
    ("Muhammed Şah", 85), ("Bibi Ka Makbara", 100),
], v=[["babür", "moğol imparatorluğu \\(hindistan\\)", "hindistan'daki"]])

istek("timurlu", "Timurlu Devleti'nden bir kişi ya da yapı söyle", "Türk-İslam", [
    ("Timur", 10, "Aksak Timur", "Emir Timur"), ("Uluğ Bey", 10), ("Ali Şir Nevai", 10, "Nevai"), ("Şahruh", 30, "Şahruh Mirza"),
    ("Hüseyin Baykara", 30, "Sultan Hüseyin Baykara"), ("Gevher Şad", 60, "Gevherşad"), ("Registan", 30, "Registan Meydanı"),
    ("Gur-i Emir", 30, "Gur Emir", "Timur Türbesi"), ("Bibi Hanım Camii", 60), ("Uluğ Bey Rasathanesi", 30, "Semerkant Rasathanesi"),
    ("Şah-ı Zinde", 60, "Şah-i Zinde"), ("Ak Saray", 60, "Şehrisebz Ak Saray"), ("Miran Şah", 60, "Miranşah"), ("Halil Sultan", 85),
    ("Ebu Said Mirza", 85, "Ebu Said"), ("Baysungur Mirza", 85, "Baysungur"), ("Kadızade-i Rumi", 60), ("Hüseyin Baykara Medresesi", 85),
    ("Ahmed Yesevi Türbesi", 60, "Hoca Ahmed Yesevi Türbesi"), ("Ömer Şeyh Mirza", 85), ("Bediüzzaman Mirza", 100),
], v=[["timurlu", "timur"]])

istek("mogol", "Moğol İmparatorluğu ya da ondan doğan devletlerden bir hükümdar söyle", "Dünya Tarihi", [
    ("Cengiz Han", 10, "Temuçin"), ("Kubilay Han", 10, "Kubilay"), ("Hülagü Han", 10, "Hülagü"), ("Batu Han", 30, "Batu"),
    ("Ögeday Han", 30, "Ögeday", "Ögedey"), ("Möngke Han", 60, "Möngke", "Mengü"), ("Güyük Han", 60, "Güyük"), ("Çağatay Han", 30, "Çağatay"),
    ("Cuci", 60, "Cuci Han"), ("Tuluy", 60, "Tolui"), ("Berke Han", 60, "Berke"), ("Gazan Han", 60, "Mahmud Gazan"), ("Abaka Han", 60, "Abaka"),
    ("Toktamış Han", 60, "Toktamış"), ("Özbek Han", 60), ("Olcaytu", 85, "Olcaytu Hudabende"), ("Ebu Said Bahadır Han", 85, "Ebu Said"),
    ("Arıg Böke", 85), ("Kaydu", 85), ("Mamay", 85), ("Tarmaşirin", 85), ("Tokta", 85), ("Berdibek", 100),
], v=[["moğol", "ilhanlı", "altın orda", "yuan", "çağatay", "cuci ulus", "hanlığı"]])

istek("kirim-han", "Kırım Hanlığı'ndan bir han söyle", "Türk-İslam", [
    ("Hacı Giray", 10, "I. Hacı Giray"), ("Mengli Giray", 10, "I. Mengli Giray"), ("Şahin Giray", 30), ("Devlet Giray", 30, "I. Devlet Giray"),
    ("Sahib Giray", 30, "I. Sahib Giray"), ("Gazi Giray", 30, "II. Gazi Giray", "Bora Gazi Giray"), ("Kırım Giray", 60), ("İslam Giray", 60, "III. İslam Giray"),
    ("Canibek Giray", 60), ("Mehmed Giray", 60, "I. Mehmed Giray"), ("Selim Giray", 60, "I. Selim Giray"), ("Kaplan Giray", 85),
    ("Saadet Giray", 85), ("Arslan Giray", 85), ("Mübarek Giray", 100),
], v=[["kırım han", "giray", "kırım hanlığı"]])

istek("endulus", "Endülüs'ten bir şehir, yapı ya da hükümdar söyle", "İslam Tarihi", [
    ("Elhamra Sarayı", 10, "Elhamra", "Alhambra"), ("Kurtuba Camii", 10, "Córdoba Camii", "Mezquita", "Kurtuba Ulu Camii"), ("Gırnata", 10, "Granada"),
    ("Kurtuba", 10, "Córdoba", "Kordoba"), ("İşbiliye", 30, "Sevilla"), ("Tuleytula", 30, "Toledo"), ("Medinetü'z-Zehra", 60, "Medinetüzzehra"),
    ("I. Abdurrahman", 30, "Abdurrahman ed-Dahil"), ("III. Abdurrahman", 30), ("Tarık bin Ziyad", 10, "Tarık"), ("Giralda", 60),
    ("Sevilla Alcazarı", 60, "Alcázar"), ("Malaka", 60, "Málaga"), ("Meriye", 85, "Almería"), ("Sarakusta", 85, "Zaragoza"), ("Musa bin Nusayr", 60),
    ("Mansur", 60, "El-Mansur", "Almanzor"), ("XII. Muhammed", 60, "Boabdil", "Ebu Abdullah"), ("Generalife", 85), ("Belensiye", 85, "Valensiya"),
    ("Mürsiye", 85, "Murcia"), ("Aljafería Sarayı", 85, "Caferiye Sarayı"), ("II. Hakem", 85, "II. el-Hakem"), ("Batalyevs", 100, "Badajoz"),
], v=[["endülüs", "emevi", "nasri", "beni ahmer", "murabıt", "muvahhid", "granada", "kurtuba", "sevilla", "taifa", "tavaif", "córdoba"]])

istek("memluk", "Bir Memlük sultanı söyle", "Türk-İslam", [
    ("Baybars", 10, "Sultan Baybars", "I. Baybars", "Zahir Baybars"), ("Kutuz", 10, "Seyfeddin Kutuz"), ("Kalavun", 30, "Seyfeddin Kalavun"),
    ("Kansu Gavri", 10, "Kansu Gori", "Kansu el-Gavri"), ("Tomanbay", 10, "Tuman Bay", "II. Tumanbay"), ("Şecerüddür", 30, "Şecerüddürr"),
    ("İzzeddin Aybek", 30, "Aybek"), ("Nasır Muhammed", 60, "en-Nasır Muhammed"), ("Berkuk", 60), ("Eşref Halil", 60, "el-Eşref Halil"),
    ("Kayıtbay", 60), ("Barsbay", 60), ("Çakmak", 85, "Seyfeddin Çakmak"), ("Ferec", 85, "Nasır Ferec"), ("Şeyh el-Mahmudi", 85, "Müeyyed Şeyh"),
    ("Hoşkadem", 85), ("Ketboğa", 85), ("Lacin", 85, "Hüsameddin Lacin"), ("Baybars el-Caşnigir", 100, "II. Baybars"),
], v=[["memlük", "kölemen"]])

istek("iran-hukumdar", "İran tarihinden bir hükümdar ya da şah söyle", "Dünya Tarihi", [
    ("Büyük Kiros", 10, "Kiros", "II. Kiros", "Keyhüsrev"), ("I. Darius", 10, "Darius", "Dara"), ("Şah İsmail", 10, "I. İsmail", "Hatayi"),
    ("I. Abbas", 10, "Büyük Abbas", "Şah Abbas"), ("Nadir Şah", 10, "Nadir Şah Afşar"), ("Muhammed Rıza Pehlevi", 10, "Muhammed Rıza Şah"),
    ("Rıza Şah Pehlevi", 30, "Rıza Şah"), ("I. Kserkses", 30, "Kserkses", "Xerxes", "Serhas"), ("I. Tahmasb", 30, "Şah Tahmasb"),
    ("Kerim Han Zend", 60, "Kerim Han"), ("Ağa Muhammed Han", 60, "Ağa Muhammed Han Kaçar"), ("Feth Ali Şah", 60, "Feth Ali Şah Kaçar"),
    ("Nasırüddin Şah", 60, "Nasreddin Şah"), ("I. Hüsrev", 30, "Nuşirevan", "Enuşirvan", "I. Kisra"), ("I. Şapur", 30, "Şapur"),
    ("I. Erdeşir", 60, "Erdeşir", "Ardaşir"), ("II. Hüsrev", 60, "Hüsrev Perviz"), ("III. Yezdicerd", 60, "Yezdicerd"), ("III. Darius", 60),
    ("Kambises", 60, "II. Kambises"), ("Muzaffereddin Şah", 85), ("Ahmed Şah Kaçar", 85), ("I. Mitridates", 85, "Mithridates"),
    ("Behram-ı Gur", 85, "V. Behram", "Bahram Gur"), ("Sultan Hüseyin", 85, "Şah Sultan Hüseyin"), ("Astyages", 100, "Astiyag"),
], v=[["safevi", "afşar", "kaçar", "pehlevi", "zend", "iran şah", "iran hükümdar", "pers kral", "ahameniş", "sasani", "part", "med kral", "iran kral"]])

istek("islam-savas", "İslam tarihinin ilk dönemlerinden (632-751) bir savaş ya da olay söyle", "İslam Tarihi", [
    ("Bedir Savaşı", 10, "Bedir Gazvesi", "Bedir"), ("Uhud Savaşı", 10, "Uhud Gazvesi", "Uhud"), ("Hendek Savaşı", 10, "Hendek Gazvesi", "Hendek"),
    ("Mekke'nin Fethi", 10, "Mekke Fethi"), ("Hicret", 10), ("Kerbela Olayı", 10, "Kerbela", "Kerbela Savaşı"), ("Hayber Gazvesi", 30, "Hayber"),
    ("Hudeybiye Antlaşması", 30, "Hudeybiye"), ("Huneyn Gazvesi", 60, "Huneyn"), ("Tebük Seferi", 60, "Tebük"), ("Mute Savaşı", 60, "Mute"),
    ("Kadisiye Savaşı", 30, "Kadisiye"), ("Yermük Savaşı", 30, "Yermük"), ("Cemel Vakası", 30, "Cemel Savaşı", "Cemel"), ("Sıffin Savaşı", 30, "Sıffin"),
    ("Talas Savaşı", 10, "Talas"), ("Nihavend Savaşı", 60, "Nihavend"), ("Veda Haccı", 60), ("Zatüssevari Savaşı", 85, "Zatü's-Savari"),
    ("Taif Kuşatması", 85), ("Ridde Savaşları", 85, "Ridde"), ("Kudüs'ün Fethi (637)", 60, "Kudüs'ün fethi"), ("Mısır'ın Fethi", 85),
    ("Endülüs'ün Fethi", 60, "Guadalete Savaşı"), ("Puvatya Savaşı", 30, "Tours Savaşı", "Poitiers Savaşı"), ("Zap Suyu Savaşı", 85, "Zab Savaşı"),
    ("Yemame Savaşı", 100, "Yemame"),
], v=[["savaş", "gazve", "muharebe", "seriyye", "antlaşma", "olay", "fetih", "fethi", "kuşatma", "hac"],
      ["islam", "muhammed", "raşidin", "emevi", "abbasi", "halife", "sahabe", "hicr", "müslüman", "mekke", "medine", "arap"]])

istek("sahabe", "Hz. Muhammed'in sahabelerinden birini söyle", "İslam Tarihi", [
    ("Hz. Ebubekir", 10, "Ebubekir", "Ebu Bekir"), ("Hz. Ömer", 10, "Ömer bin Hattab", "Ömer"), ("Hz. Osman", 10, "Osman bin Affan"),
    ("Hz. Ali", 10, "Ali bin Ebu Talib", "Ali"), ("Bilal-i Habeşi", 10, "Bilal"), ("Halid bin Velid", 10, "Halid"), ("Hz. Hamza", 30, "Hamza"),
    ("Ebu Eyyub el-Ensari", 30, "Eyüp Sultan", "Ebu Eyyub"), ("Selman-ı Farisi", 30, "Selman"), ("Ebu Hureyre", 30), ("Sad bin Ebi Vakkas", 30),
    ("Abdurrahman bin Avf", 60), ("Zübeyr bin Avvam", 60, "Zübeyr"), ("Talha bin Ubeydullah", 60, "Talha"), ("Ebu Ubeyde bin Cerrah", 60, "Ebu Ubeyde"),
    ("Muaz bin Cebel", 60), ("Amr bin As", 60), ("Muaviye", 60, "Muaviye bin Ebu Süfyan"), ("Abdullah bin Mesud", 60, "İbn Mesud"),
    ("Enes bin Malik", 60), ("Mus'ab bin Umeyr", 85, "Musab bin Umeyr"), ("Ammar bin Yasir", 85), ("Ebu Zer el-Gıfari", 85, "Ebu Zer"),
    ("Zeyd bin Harise", 85), ("Hz. Hatice", 30, "Hatice"), ("Hz. Aişe", 30, "Aişe"), ("Hz. Fatıma", 30, "Fatıma"), ("Sümeyye", 85, "Sümeyye bint Hayyat"),
    ("Üsame bin Zeyd", 85), ("Huzeyfe bin Yeman", 100, "Huzeyfe"),
], v=[["sahabe", "sahabi", "ashab", "halife", "aşere-i mübeşşere", "muhammed'in eş", "ehl-i beyt", "ehlibeyt"]])

istek("dusunur", "Yeni Çağ ya da Aydınlanma döneminden bir Avrupalı düşünür söyle", "Dünya Tarihi", [
    ("Voltaire", 10), ("Jean-Jacques Rousseau", 10, "Rousseau"), ("Montesquieu", 10), ("John Locke", 10, "Locke"), ("Immanuel Kant", 10, "Kant"),
    ("René Descartes", 10, "Descartes"), ("Niccolò Machiavelli", 10, "Machiavelli", "Makyavel"), ("Martin Luther", 30, "Luther"), ("Thomas Hobbes", 30, "Hobbes"),
    ("Denis Diderot", 30, "Diderot"), ("Baruch Spinoza", 30, "Spinoza"), ("Erasmus", 30, "Rotterdamlı Erasmus"), ("Jean Calvin", 30, "Kalvin", "Calvin"),
    ("Francis Bacon", 30, "Bacon"), ("Thomas More", 30, "More"), ("David Hume", 30, "Hume"), ("Adam Smith", 30), ("Gottfried Leibniz", 60, "Leibniz"),
    ("Blaise Pascal", 60), ("Hugo Grotius", 85, "Grotius"), ("Cesare Beccaria", 85, "Beccaria"), ("d'Alembert", 85, "Jean le Rond d'Alembert"),
    ("George Berkeley", 85, "Berkeley"), ("Giordano Bruno", 60, "Bruno"), ("Thomas Paine", 85, "Paine"), ("Mary Wollstonecraft", 85, "Wollstonecraft"),
    ("Jean Bodin", 85, "Bodin"), ("Giambattista Vico", 85, "Vico"), ("Pierre Bayle", 100, "Bayle"),
], [("Sokrates", "Sokrates antik Yunan filozofudur; Yeni Çağ'da yaşamadı.", "Socrates"), ("Platon", "Platon antik Yunan filozofudur.", "Eflatun"),
    ("Aristoteles", "Aristoteles antik Yunan filozofudur.", "Aristo"), ("Karl Marx", "Marx 19. yüzyıl düşünürüdür; Aydınlanma'dan sonra yaşadı.", "Marx"),
    ("Friedrich Nietzsche", "Nietzsche 19. yüzyıl filozofudur.", "Nietzsche")],
   v=[["filozof", "düşünür", "felsefe", "ilahiyatçı", "reformcu", "iktisatçı", "hümanist", "teolog", "siyaset bilim", "hukukçu"],
      ["1[5-8]\\. yüzyıl", "1[5-8]\\d\\d", "aydınlanma", "rönesans", "reform", "yeni çağ", "erken modern"]])

# ================= Karma: Avrupa, Asya, kültür =================
istek("devrimci", "Dünya tarihinden bir devrimci ya da bağımsızlık önderi söyle", "Dünya Tarihi", [
    ("Mustafa Kemal Atatürk", 10, "Atatürk", "Mustafa Kemal"), ("Mahatma Gandhi", 10, "Gandhi"), ("Vladimir Lenin", 10, "Lenin"), ("Simón Bolívar", 10, "Bolivar"),
    ("Che Guevara", 10, "Che"), ("Fidel Castro", 10, "Castro"), ("George Washington", 10, "Washington"), ("Nelson Mandela", 10, "Mandela"),
    ("Giuseppe Garibaldi", 30, "Garibaldi"), ("Maximilien Robespierre", 30, "Robespierre"), ("Mao Zedong", 30, "Mao"), ("Ho Chi Minh", 30),
    ("Lev Troçki", 30, "Troçki"), ("Sun Yat-sen", 60), ("José de San Martín", 60, "San Martin"), ("Toussaint Louverture", 60, "Louverture"),
    ("Lajos Kossuth", 60, "Kossuth"), ("Emiliano Zapata", 60, "Zapata"), ("Pancho Villa", 60), ("Georges Danton", 60, "Danton"), ("Jean-Paul Marat", 60, "Marat"),
    ("Cemal Abdünnasır", 60, "Nasır", "Nasser"), ("Ahmed Ben Bella", 85, "Ben Bella"), ("Kwame Nkrumah", 85, "Nkrumah"), ("Patrice Lumumba", 85, "Lumumba"),
    ("Miguel Hidalgo", 85, "Hidalgo"), ("Bernardo O'Higgins", 85, "O'Higgins"), ("Tadeusz Kościuszko", 85, "Kosciuszko"), ("Jomo Kenyatta", 85, "Kenyatta"),
    ("Sukarno", 85), ("Ömer Muhtar", 30), ("Abdülkadir el-Cezairi", 60, "Emir Abdülkadir"), ("İmam Şamil", 60, "Şeyh Şamil"),
    ("İsmail Kemal Bey", 100, "Ismail Qemali", "İsmail Kemal"),
], v=[["devrimci", "devrim", "bağımsızlık", "milliyetçi", "önder", "lider", "kurtarıcı", "gerilla", "direniş", "isyancı"]])

istek("alman", "Almanya tarihinden bir hükümdar ya da şansölye söyle", "Avrupa Tarihi", [
    ("Otto von Bismarck", 10, "Bismarck"), ("II. Wilhelm", 10, "Kayzer Wilhelm"), ("Büyük Friedrich", 10, "II. Friedrich", "Büyük Frederick"),
    ("Friedrich Barbarossa", 30, "Barbarossa", "I. Friedrich"), ("I. Wilhelm", 30), ("Konrad Adenauer", 30, "Adenauer"), ("Angela Merkel", 10, "Merkel"),
    ("Helmut Kohl", 30, "Kohl"), ("Willy Brandt", 30, "Brandt"), ("I. Otto", 60, "Büyük Otto"), ("Gerhard Schröder", 30, "Schröder"),
    ("Helmut Schmidt", 60), ("Olaf Scholz", 30, "Scholz"), ("Ludwig Erhard", 60, "Erhard"), ("I. Friedrich Wilhelm", 85, "Asker Kral"),
    ("Gustav Stresemann", 85, "Stresemann"), ("Leo von Caprivi", 85, "Caprivi"), ("Bernhard von Bülow", 85, "Bülow"), ("III. Friedrich", 85),
    ("Heinrich Brüning", 85, "Brüning"), ("Kurt Georg Kiesinger", 100, "Kiesinger"),
], v=[["alman", "prusya", "kutsal roma", "almanya"], ["kral", "imparator", "hükümdar", "şansölye", "başbakan", "kayzer", "dük", "cumhurbaşkan", "devlet başkan"]])

istek("habsburg", "Habsburg hanedanından ya da Avusturya tarihinden bir hükümdar söyle", "Avrupa Tarihi", [
    ("Maria Theresia", 10, "Maria Theresa"), ("Franz Joseph", 10, "I. Franz Joseph", "Frants Josef"), ("V. Karl", 10, "Şarlken", "Charles Quint"),
    ("I. Ferdinand", 30, "Ferdinand"), ("II. Joseph", 30), ("I. Leopold", 30), ("II. Rudolf", 60), ("I. Maximilian", 60), ("II. Franz", 60, "I. Franz"),
    ("VI. Karl", 60), ("II. Ferdinand", 60), ("II. Maximilian", 60), ("I. Karl", 60, "Son Avusturya imparatoru"), ("Prenses Sisi", 30, "Sisi", "Elisabeth"),
    ("III. Ferdinand", 85), ("II. Leopold", 85), ("I. Rudolf", 85, "Habsburglu Rudolf"), ("I. Matthias", 85, "Matthias"), ("III. Friedrich", 100),
], [("Franz Ferdinand", "Arşidük Franz Ferdinand veliahttı; tahta çıkmadan 1914'te Saraybosna'da öldürüldü.")],
   v=[["habsburg", "avusturya", "kutsal roma", "macaristan kral", "ispanya kral"], ["imparator", "kral", "arşidük", "hükümdar", "kraliçe", "imparatoriçe", "dük"]])

istek("japon", "Japonya tarihinden bir kişi ya da dönem söyle", "Dünya Tarihi", [
    ("Meiji", 10, "İmparator Meiji", "Meiji Restorasyonu"), ("Tokugawa Ieyasu", 10, "Tokugawa"), ("Oda Nobunaga", 10, "Nobunaga"), ("Hirohito", 10),
    ("Toyotomi Hideyoshi", 30, "Hideyoshi"), ("Miyamoto Musashi", 30, "Musashi"), ("Edo Dönemi", 30, "Edo"), ("Sengoku Dönemi", 30, "Sengoku"),
    ("Heian Dönemi", 60, "Heian"), ("Kamakura Dönemi", 60, "Kamakura"), ("Minamoto no Yoritomo", 60, "Yoritomo"), ("Hideki Tojo", 60, "Tojo"),
    ("Isoroku Yamamoto", 60, "Yamamoto"), ("Saigō Takamori", 60, "Saigo Takamori"), ("Akihito", 30), ("Naruhito", 30), ("Prens Shōtoku", 85, "Shotoku"),
    ("Muromachi Dönemi", 85, "Muromachi"), ("Nara Dönemi", 85, "Nara"), ("Asuka Dönemi", 85), ("Jōmon Dönemi", 85, "Jomon"), ("Yayoi Dönemi", 85, "Yayoi"),
    ("Sakamoto Ryōma", 85, "Sakamoto Ryoma"), ("Murasaki Shikibu", 85), ("Himiko", 100),
], v=[["japon", "japonya"]])

istek("cin-kisi", "Çin tarihinden ünlü bir kişi söyle", "Dünya Tarihi", [
    ("Konfüçyüs", 10, "Konfüçyus"), ("Mao Zedong", 10, "Mao", "Mao Zedung"), ("Qin Shi Huang", 10, "Çin Şi Huang", "Shi Huangdi"), ("Sun Tzu", 10, "Sun Zi"),
    ("Lao Tzu", 30, "Laozi", "Lao Zi"), ("Kubilay Han", 30, "Kubilay"), ("Sun Yat-sen", 30), ("Çan Kay-şek", 30, "Chiang Kai-shek"), ("Deng Xiaoping", 30),
    ("Puyi", 30, "Pu Yi", "Son İmparator"), ("Zheng He", 60), ("Wu Zetian", 60), ("Han Wudi", 60, "İmparator Wu"), ("Cao Cao", 60),
    ("Zhuge Liang", 60), ("Mencius", 60, "Mengzi"), ("Li Bai", 60), ("Dowager Cixi", 60, "Cixi", "İmparatoriçe Cixi"), ("Zhou Enlai", 60),
    ("Kangxi", 85, "Kangxi İmparatoru"), ("Qianlong", 85, "Qianlong İmparatoru"), ("Yongle", 85, "Yongle İmparatoru"), ("Zhu Yuanzhang", 85, "Hongwu"),
    ("Xuanzang", 85), ("Liu Bang", 85), ("Cai Lun", 100),
], [("Marco Polo", "Marco Polo Çin'e giden Venedikli bir gezgindir; Çinli değildir.")],
   v=[["çin"]])

istek("roma-kisi", "Antik Roma'dan imparator olmayan ünlü bir kişi söyle", "İlk Çağ", [
    ("Julius Caesar", 10, "Sezar", "Jül Sezar", "Caesar"), ("Spartaküs", 10, "Spartacus"), ("Cicero", 10), ("Marcus Antonius", 10, "Mark Antony", "Antonius"),
    ("Pompeius", 30, "Büyük Pompeius"), ("Brutus", 30, "Marcus Brutus"), ("Crassus", 30), ("Scipio Africanus", 30, "Scipio"), ("Romulus", 30),
    ("Seneca", 30), ("Vergilius", 30, "Virgil"), ("Ovidius", 60), ("Sulla", 60), ("Gaius Marius", 60, "Marius"), ("Yaşlı Cato", 60, "Cato"),
    ("Gracchus Kardeşler", 60, "Tiberius Gracchus", "Gaius Gracchus"), ("Agrippa", 60, "Marcus Agrippa"), ("Tacitus", 60), ("Livius", 60, "Titus Livius"),
    ("Yaşlı Plinius", 60, "Plinius"), ("Horatius", 60), ("Cincinnatus", 85), ("Lucretia", 85), ("Cornelia", 85), ("Catilina", 85),
    ("Coriolanus", 100),
], [("Hannibal", "Hannibal Romalı değil, Kartacalı bir komutandı.", "Hanibal"), ("Kleopatra", "Kleopatra Mısır kraliçesiydi; Romalı değildi.", "VII. Kleopatra"),
    ("Augustus", "Augustus ilk Roma imparatorudur.", "Octavianus"), ("Neron", "Neron bir Roma imparatoruydu.", "Nero")],
   v=[["roma"], ["devlet adam", "komutan", "general", "politikacı", "senatör", "konsül", "hatip", "yazar", "şair", "tarihçi", "filozof", "diktatör", "gladyatör", "kurucu", "efsane"]])

istek("yunan-devlet", "Antik Yunan'dan bir devlet adamı, kral ya da komutan söyle", "İlk Çağ", [
    ("Büyük İskender", 10, "İskender", "III. Aleksandros"), ("Perikles", 10), ("Leonidas", 10, "I. Leonidas"), ("Solon", 10), ("II. Filip", 30, "Makedonyalı Filip"),
    ("Themistokles", 30), ("Kleisthenes", 30), ("Drakon", 30), ("Lykurgos", 30), ("Alkibiades", 60), ("Demosthenes", 30), ("Miltiades", 60),
    ("Peisistratos", 60), ("Pyrrhos", 60, "Pirus"), ("Epaminondas", 60), ("Lysandros", 85), ("Kimon", 85), ("Pausanias", 85), ("Brasidas", 85),
    ("Agesilaos", 85, "II. Agesilaos"), ("Nikias", 85), ("Kleon", 85), ("Aristeides", 85), ("Pelopidas", 100),
], v=[["antik yunan", "atina", "sparta", "makedon", "yunan", "teb", "epir"], ["devlet adam", "komutan", "general", "kral", "politikacı", "hatip", "yasa koyucu", "tiran", "strateg", "lider"]])

istek("iskender", "Büyük İskender'in yaptığı bir savaş, kuşatma ya da fethettiği bir yer söyle", "İlk Çağ", [
    ("İssos Savaşı", 10, "İssos"), ("Gaugamela Savaşı", 10, "Gaugamela", "Arbela Savaşı"), ("Granikos Savaşı", 10, "Granikos", "Biga Çayı Savaşı"),
    ("Mısır", 30), ("Babil", 30), ("Persepolis", 30), ("Sur Kuşatması", 30, "Tyros Kuşatması", "Tir Kuşatması"), ("Hydaspes Savaşı", 60, "Hydaspes", "Jhelum Savaşı"),
    ("Gordion", 30, "Gordion Düğümü"), ("Halikarnassos Kuşatması", 60, "Halikarnas Kuşatması"), ("Gazze Kuşatması", 60), ("Khaironeia Savaşı", 60, "Khaironeia"),
    ("Siva Vahası", 85, "Siwa"), ("Sogdiana Kayası", 85), ("Teb'in Yıkılışı", 85, "Teb"), ("Aornos Kuşatması", 85), ("Milet Kuşatması", 85),
    ("Persis Kapısı Savaşı", 85, "Pers Kapıları"), ("Baktriya", 85), ("İskenderiye", 30), ("Jaxartes Savaşı", 100, "Seyhun Savaşı"),
], v=[["iskender", "aleksandros", "makedon"]])

istek("kulliye", "Osmanlı döneminden bir külliye söyle", "Osmanlı", [
    ("Süleymaniye Külliyesi", 10, "Süleymaniye"), ("Fatih Külliyesi", 10, "Fatih Camii"), ("Selimiye Külliyesi", 10, "Selimiye"),
    ("Sultanahmet Külliyesi", 10, "Sultanahmet"), ("Edirne II. Bayezid Külliyesi", 30, "II. Bayezid Külliyesi"), ("Bayezid Külliyesi", 30, "Beyazıt Külliyesi"),
    ("Muradiye Külliyesi", 30), ("Yeşil Külliye", 30, "Bursa Yeşil Külliyesi"), ("Şehzade Külliyesi", 30, "Şehzadebaşı"),
    ("Atik Valide Külliyesi", 60), ("Nuruosmaniye Külliyesi", 60), ("Yeni Cami Külliyesi", 60), ("Mihrimah Sultan Külliyesi", 60),
    ("Haseki Külliyesi", 60, "Haseki Sultan Külliyesi"), ("Sokullu Külliyesi", 60, "Lüleburgaz Sokullu Külliyesi"), ("Kılıç Ali Paşa Külliyesi", 60),
    ("Laleli Külliyesi", 85), ("Yıldırım Bayezid Külliyesi", 60, "Yıldırım Külliyesi"), ("Hüsrev Paşa Külliyesi", 85),
    ("Amasya II. Bayezid Külliyesi", 85), ("Manisa Muradiye Külliyesi", 85), ("Sultan Süleyman Külliyesi (Şam)", 85, "Süleymaniye Tekkesi"),
    ("Hafsa Sultan Külliyesi", 85, "Manisa Sultan Külliyesi"), ("Kurşunlu Külliyesi", 85), ("Orhan Gazi Külliyesi", 100, "Orhan Gazi İmareti"),
], v=[["külliye", "cami", "medrese", "imaret"], ["osmanlı", "sinan", "istanbul", "edirne", "bursa", "manisa", "amasya"]])

istek("makam", "Türk müziğinden bir makam söyle", "Kültür Tarihi", [
    ("Rast", 10), ("Hicaz", 10), ("Uşşak", 10), ("Hüseyni", 10), ("Nihavend", 10), ("Segah", 30), ("Saba", 30), ("Kürdi", 30),
    ("Hüzzam", 30), ("Muhayyer", 30), ("Karcığar", 30), ("Kürdilihicazkar", 30), ("Mahur", 60), ("Acemaşiran", 60), ("Eviç", 60),
    ("Sultaniyegah", 60), ("Neva", 60), ("Bayati", 60), ("Suzinak", 60), ("Nikriz", 60), ("Ferahfeza", 85), ("Şehnaz", 85), ("Isfahan", 85),
    ("Dügah", 85), ("Hicazkar", 60), ("Evcara", 85), ("Şevkefza", 85), ("Ferahnak", 85), ("Bestenigar", 100),
], v=[["makam"]])

istek("halk-dans", "Bir Türk halk oyunu ya da dansı söyle", "Kültür Tarihi", [
    ("Halay", 10), ("Horon", 10), ("Zeybek", 10), ("Bar", 30), ("Kaşık Oyunları", 30, "Kaşık oyunu"), ("Karşılama", 30), ("Hora", 30),
    ("Semah", 30), ("Teke Zortlatması", 60), ("Çiftetelli", 30), ("Kolbastı", 30), ("Hoşbilezik", 100), ("Sinsin", 85), ("Tamzara", 85),
    ("Delilo", 85), ("Kılıç Kalkan", 60, "Bursa Kılıç Kalkan"), ("Misket", 85), ("Ağırlama", 85), ("Seymen", 60, "Seymen Alayı"),
], v=[["halk oyun", "halk dans", "dans", "oyun", "semah"], ["türk", "anadolu", "karadeniz", "ege", "trakya", "erzurum", "kars", "alevi", "türkiye"]])

istek("geleneksel-tiyatro", "Geleneksel Türk tiyatrosundan bir tür ya da karakter söyle", "Kültür Tarihi", [
    ("Karagöz", 10), ("Hacivat", 10), ("Ortaoyunu", 10, "Orta oyunu"), ("Meddah", 10), ("Kukla", 30), ("Pişekar", 30), ("Kavuklu", 30),
    ("Tuluat", 60, "Tuluat tiyatrosu"), ("Köy seyirlik oyunları", 60, "Köy seyirlik oyunu"), ("Zenne", 60), ("Tuzsuz Deli Bekir", 60),
    ("Beberuhi", 60), ("Çelebi", 85), ("Tiryaki", 85), ("Hayali", 85, "Hayalî"), ("Perde gazeli", 100),
], v=[["karagöz", "orta oyunu", "ortaoyunu", "meddah", "geleneksel türk tiyatro", "gölge oyun", "türk tiyatro"]])

istek("ww2-taraf", "2. Dünya Savaşı'nda savaşan taraflardan (Mihver ya da Müttefik) bir devlet söyle", "Dünya Tarihi", [
    ("Almanya", 10, "Nazi Almanyası"), ("İtalya", 10), ("Japonya", 10), ("ABD", 10, "Amerika Birleşik Devletleri", "Amerika"),
    ("Sovyetler Birliği", 10, "SSCB", "Sovyet Rusya"), ("Birleşik Krallık", 10, "İngiltere", "Britanya"), ("Fransa", 10), ("Çin", 30, "Çin Cumhuriyeti"),
    ("Polonya", 10), ("Kanada", 30), ("Avustralya", 30), ("Yeni Zelanda", 60), ("Güney Afrika", 60), ("Hindistan", 60), ("Yunanistan", 30),
    ("Yugoslavya", 30), ("Norveç", 60), ("Hollanda", 30), ("Belçika", 30), ("Macaristan", 30), ("Romanya", 30), ("Bulgaristan", 30),
    ("Finlandiya", 30), ("Brezilya", 60), ("Meksika", 85), ("Çekoslovakya", 60), ("Hırvatistan", 85, "Bağımsız Hırvatistan Devleti"),
    ("Slovakya", 85), ("Tayland", 85), ("Etiyopya", 85), ("Filipinler", 85), ("Moğolistan", 85), ("Mısır", 85),
    ("Irak", 85), ("İran", 85), ("Türkiye", 85), ("Arjantin", 85), ("Mançukuo", 100, "Mançurya Devleti"),
], [("İsviçre", "İsviçre savaş boyunca tarafsız kaldı."), ("İsveç", "İsveç savaş boyunca tarafsız kaldı."),
    ("İspanya", "İspanya resmen tarafsız kaldı."), ("Portekiz", "Portekiz tarafsız kaldı."), ("İrlanda", "İrlanda tarafsız kaldı.")])

istek("soguk-savas", "Soğuk Savaş döneminden bir olay, kriz ya da örgüt söyle", "Dünya Tarihi", [
    ("Berlin Duvarı", 10, "Berlin Duvarı'nın yıkılışı"), ("Küba Füze Krizi", 10, "Küba Krizi"), ("Kore Savaşı", 10), ("Vietnam Savaşı", 10),
    ("NATO", 10), ("Varşova Paktı", 10), ("Marshall Planı", 30), ("Truman Doktrini", 30), ("Uzay Yarışı", 30), ("Sputnik", 30, "Sputnik 1"),
    ("Ay'a iniş", 30, "Apollo 11"), ("Berlin Ablukası", 30, "Berlin Hava Köprüsü"), ("Sovyet-Afgan Savaşı", 30, "Afganistan Savaşı"),
    ("Prag Baharı", 60), ("1956 Macar Devrimi", 60, "Macar Devrimi"), ("Domuzlar Körfezi Çıkarması", 60, "Domuzlar Körfezi"), ("Çernobil", 60, "Çernobil faciası"),
    ("Glasnost", 60), ("Perestroyka", 60), ("Helsinki Nihai Senedi", 85, "Helsinki Senedi"), ("Jüpiter Füzeleri", 85, "Jüpiter füzeleri krizi"),
    ("U-2 Olayı", 85, "U-2 krizi"), ("Süveyş Krizi", 60), ("Yom Kippur Savaşı", 60, "1973 Arap-İsrail Savaşı"), ("Bağlantısızlar Hareketi", 85),
    ("SALT Antlaşmaları", 85, "SALT"), ("Able Archer 83", 100),
], v=[["soğuk savaş", "sovyet", "nato", "varşova paktı", "nükleer", "berlin", "komünist", "abd", "amerika", "uzay"]])

istek("istanbul-fetih", "İstanbul'un fethiyle (1453) ilgili bir kişi, yer ya da olay söyle", "Osmanlı", [
    ("Fatih Sultan Mehmed", 10, "Fatih", "II. Mehmed"), ("Ulubatlı Hasan", 10), ("Akşemseddin", 10), ("Rumeli Hisarı", 10, "Boğazkesen"),
    ("Gemilerin karadan yürütülmesi", 10, "Gemiler karadan", "Gemilerin karadan geçirilmesi"), ("Haliç", 30), ("XI. Konstantinos", 30, "Konstantin", "XI. Konstantin"),
    ("Şahi topları", 30, "Şahi topu"), ("Urban", 60, "Macar Urban", "Orban"), ("Çandarlı Halil Paşa", 30, "Çandarlı Halil"), ("Zağanos Paşa", 60),
    ("Anadolu Hisarı", 30, "Güzelce Hisar"), ("Giustiniani", 60, "Giovanni Giustiniani"), ("Baltaoğlu Süleyman Bey", 60, "Baltaoğlu"),
    ("Topkapı Surları", 60, "Theodosius Surları", "İstanbul surları"), ("Karaca Paşa", 85), ("Haliç zinciri", 60, "Zincir"), ("Kerkoporta", 85),
    ("Lukas Notaras", 85, "Notaras"), ("Ayasofya", 30), ("Molla Gürani", 85), ("Gennadios Skolarios", 100, "Gennadios"),
], v=[["istanbul'un fethi", "konstantinopolis'in düşüşü", "1453", "konstantinopolis kuşatması", "fetih", "ii\\. mehmed", "fatih sultan mehmed"]])

istek("osmanli-para", "Osmanlı'da kullanılmış bir para birimi ya da sikke söyle", "Osmanlı", [
    ("Akçe", 10), ("Kuruş", 10), ("Para", 10), ("Lira", 10, "Osmanlı lirası"), ("Altın", 30, "Sultani", "Osmanlı altını"), ("Mecidiye", 30),
    ("Kaime", 30), ("Mangır", 30), ("Beşlik", 60), ("Pul", 60), ("Eşrefi", 60, "Eşrefi altını"), ("Zolota", 100), ("Rubiye", 85),
    ("Cedid", 85, "Cedid Mahmudiye", "Mahmudiye"), ("Zer-i mahbub", 85, "Zermahbub"), ("Tuğralı altın", 85), ("Hayriye", 85), ("Yüzlük", 85),
   
], v=[["para", "sikke", "akçe", "nakit", "madeni", "altın", "kağıt para", "banknot"], ["osmanlı"]])

istek("osmanli-vergi", "Osmanlı'da alınan bir vergi söyle", "Osmanlı", [
    ("Cizye", 10), ("Öşür", 10, "Uşr"), ("Haraç", 30), ("Avarız", 30), ("Çift resmi", 30, "Çift akçesi"), ("İspençe", 60), ("Bac", 60),
    ("Gümrük", 30), ("Ağnam resmi", 60, "Ağnam"), ("Temettü", 60, "Temettü vergisi"), ("Bedel-i askeri", 60, "Bedel-i askerî"), ("Çiftbozan", 60),
    ("Nüzul", 85), ("Sürsat", 85), ("Cürm-i cinayet", 85), ("Bennak resmi", 85), ("Resm-i arus", 85, "Gerdek resmi"), ("Tekalif-i şakka", 85),
    ("Zekât", 60, "Zekat"), ("Yava resmi", 85), ("Deştbani", 85), ("Kovan resmi", 85), ("Asiyab resmi", 100, "Değirmen resmi"),
], v=[["vergi", "resmi", "resim", "harç", "tekalif"], ["osmanlı", "islam", "tımar"]])

istek("toprak", "Osmanlı ya da Selçuklu toprak düzeninden bir terim söyle", "Osmanlı", [
    ("Tımar", 10), ("Zeamet", 10), ("Has", 10), ("Dirlik", 10), ("İkta", 10), ("Mülk", 30), ("Vakıf", 30), ("Miri arazi", 30, "Miri"),
    ("İltizam", 30), ("Malikane", 60), ("Paşmaklık", 60), ("Ocaklık", 60), ("Mukataa", 60), ("Yurtluk", 60, "Yurtluk-ocaklık"), ("Çiftlik", 60),
    ("Arpalık", 85), ("Reaya çiftliği", 85, "Raiyyet çiftliği"), ("Hassa çiftliği", 85), ("Eşkinci", 85), ("Kılıç", 85, "Kılıç tımarı"),
    ("Mevkufat", 85), ("Tapu", 60, "Tapu resmi"), ("Hassa-i hümayun", 100, "Havass-ı hümayun"),
], v=[["toprak", "dirlik", "tımar", "vergi", "mülk", "ikta", "arazi", "vakıf"], ["osmanlı", "selçuklu", "islam", "türk"]])

istek("darussifa", "Selçuklu ya da Osmanlı döneminden bir darüşşifa (hastane) söyle", "Bilim Tarihi", [
    ("Divriği Darüşşifası", 10, "Divriği Ulu Camii ve Darüşşifası", "Turan Melek Darüşşifası"), ("Gevher Nesibe Darüşşifası", 10, "Gevher Nesibe", "Kayseri Darüşşifası"),
    ("Edirne II. Bayezid Darüşşifası", 10, "Edirne Darüşşifası", "II. Bayezid Darüşşifası"), ("Sivas Darüşşifası", 30, "İzzeddin Keykavus Darüşşifası", "Keykavus Şifahanesi"),
    ("Amasya Darüşşifası", 30, "Amasya Bimarhanesi"), ("Süleymaniye Darüşşifası", 30), ("Fatih Darüşşifası", 60), ("Çankırı Darüşşifası", 60, "Cemaleddin Ferruh Darüşşifası"),
    ("Manisa Darüşşifası", 60, "Hafsa Sultan Darüşşifası", "Manisa Bimarhanesi"), ("Kastamonu Darüşşifası", 100, "Ali bin Süleyman Darüşşifası"),
    ("Atik Valide Darüşşifası", 85), ("Haseki Darüşşifası", 85), ("Tokat Darüşşifası", 85, "Gök Medrese"), ("Bursa Yıldırım Darüşşifası", 85),
    ("Sultanahmet Darüşşifası", 85), ("Konya Darüşşifası", 85), ("Mardin Darüşşifası", 85),
], v=[["darüşşifa", "şifahane", "bimarhane", "hastane", "dârüşşifa", "şifaiye"]])

istek("kutuphane", "Türkiye'den tarihî bir kütüphane söyle", "Kültür Tarihi", [
    ("Süleymaniye Kütüphanesi", 10, "Süleymaniye Yazma Eser Kütüphanesi"), ("Beyazıt Devlet Kütüphanesi", 10, "Beyazıt Kütüphanesi"),
    ("Millet Kütüphanesi", 30, "Millet Yazma Eser Kütüphanesi", "Feyzullah Efendi Kütüphanesi"), ("Topkapı Sarayı Kütüphanesi", 30, "III. Ahmed Kütüphanesi"),
    ("Milli Kütüphane", 30, "Millî Kütüphane"), ("Atıf Efendi Kütüphanesi", 60), ("Köprülü Kütüphanesi", 60), ("Ragıp Paşa Kütüphanesi", 60),
    ("Nuruosmaniye Kütüphanesi", 60), ("Hacı Selimağa Kütüphanesi", 60), ("Yusuf Ağa Kütüphanesi", 85), ("Murad Molla Kütüphanesi", 85),
    ("Atatürk Kitaplığı", 60, "Atatürk Kütüphanesi"), ("Rami Kütüphanesi", 30, "Rami Kışlası"),
    ("Veliyüddin Efendi Kütüphanesi", 85), ("Kılıç Ali Paşa Kütüphanesi", 85), ("Hekimoğlu Ali Paşa Kütüphanesi", 85), ("Şehid Ali Paşa Kütüphanesi", 100),
], v=[["kütüphane", "kitaplık"]])

istek("kurtulus-tarih", "1919-1923 arasından önemli bir tarih söyle (gün ve ay)", "Kurtuluş Savaşı", [
    ("19 Mayıs 1919", 10, "19 Mayıs"), ("23 Nisan 1920", 10, "23 Nisan"), ("30 Ağustos 1922", 10, "30 Ağustos"), ("29 Ekim 1923", 10, "29 Ekim"),
    ("9 Eylül 1922", 30, "9 Eylül"), ("24 Temmuz 1923", 30, "24 Temmuz"), ("26 Ağustos 1922", 30, "26 Ağustos"), ("22 Haziran 1919", 60, "22 Haziran"),
    ("23 Temmuz 1919", 60, "23 Temmuz"), ("4 Eylül 1919", 60, "4 Eylül"), ("15 Mayıs 1919", 60, "15 Mayıs"), ("16 Mart 1920", 60, "16 Mart"),
    ("13 Eylül 1921", 60, "13 Eylül"), ("1 Kasım 1922", 60, "1 Kasım"), ("13 Ekim 1923", 60, "13 Ekim"), ("10 Ağustos 1920", 60, "10 Ağustos"),
    ("11 Ekim 1922", 60, "11 Ekim"), ("10 Ocak 1921", 85, "10 Ocak"), ("1 Nisan 1921", 85, "1 Nisan"), ("12 Mart 1921", 85, "12 Mart"),
    ("20 Ocak 1921", 85, "20 Ocak"), ("16 Mart 1921", 85), ("13 Ekim 1921", 85), ("20 Ekim 1921", 85, "20 Ekim"), ("3 Aralık 1920", 85, "3 Aralık"),
    ("27 Aralık 1919", 85, "27 Aralık"), ("28 Ocak 1920", 100, "28 Ocak"),
])

istek("dunya-anit", "Türkiye dışından ünlü bir tarihî anıt ya da yapı söyle", "Dünya Tarihi", [
    ("Çin Seddi", 10), ("Tac Mahal", 10, "Taj Mahal"), ("Kolezyum", 10, "Colosseum"), ("Gize Piramitleri", 10, "Keops Piramidi", "Piramitler"),
    ("Machu Picchu", 10), ("Petra", 10), ("Eyfel Kulesi", 10, "Eiffel Kulesi"), ("Stonehenge", 30), ("Pisa Kulesi", 10, "Piza Kulesi"),
    ("Partenon", 30, "Parthenon", "Akropolis"), ("Angkor Wat", 30), ("Chichen Itza", 30), ("Notre-Dame", 30, "Notre Dame Katedrali"),
    ("Versay Sarayı", 30, "Versailles"), ("Kremlin", 30), ("Özgürlük Heykeli", 10), ("Big Ben", 10), ("Sagrada Familia", 30),
    ("Elhamra Sarayı", 30, "Elhamra"), ("Büyük Sfenks", 30, "Sfenks"), ("Kubbetü's-Sahra", 30, "Kubbetüssahra"), ("Mescid-i Aksa", 30),
    ("Moai Heykelleri", 60, "Moai"), ("Borobudur", 60), ("Persepolis", 60), ("Ebu Simbel", 60, "Abu Simbel"), ("Neuschwanstein Şatosu", 60, "Neuschwanstein"),
    ("Brandenburg Kapısı", 60), ("Kurtarıcı İsa Heykeli", 30, "Kurtarıcı İsa"), ("Westminster Abbey", 60, "Westminster Manastırı"), ("Londra Kulesi", 60, "Tower of London"),
    ("Pantheon", 60, "Panteon"), ("Aziz Basil Katedrali", 60, "Aziz Vasil Katedrali"), ("Karnak Tapınağı", 60, "Karnak"), ("Bagan", 85),
    ("Ur Zigguratı", 85, "Zigurat"), ("Mostar Köprüsü", 60), ("Lalibela", 85, "Lalibela kiliseleri"), ("Prambanan", 85),
    ("Mont Saint-Michel", 85), ("Potala Sarayı", 85, "Potala"), ("Leptis Magna", 85), ("Tikal", 85), ("Ellora Mağaraları", 85, "Ellora"),
    ("Kalyan Minaresi", 100, "Buhara Kalyan Minaresi"),
], v=[["anıt", "yapı", "tapınak", "saray", "kule", "katedral", "dünya mirası", "kale", "heykel", "cami", "piramit", "harabe", "antik", "kilise",
       "manastır", "türbe", "şato", "köprü", "mozole", "minare", "sur"]])

istek("antik-kent-dunya", "Türkiye dışından bir antik kent ya da kayıp şehir söyle", "İlk Çağ", [
    ("Pompeii", 10, "Pompei"), ("Babil", 10), ("Kartaca", 10), ("Atina", 10), ("Sparta", 10), ("Roma", 10), ("İskenderiye", 30),
    ("Mohenjo-daro", 30, "Mohenjo Daro"), ("Ur", 30), ("Uruk", 30), ("Ninova", 30), ("Teb", 30, "Thebes", "Luksor"), ("Memfis", 30, "Memphis"),
    ("Petra", 30), ("Machu Picchu", 30), ("Knossos", 30), ("Mikene", 30, "Mykene"), ("Herculaneum", 60, "Herkulaneum"), ("Palmira", 60, "Palmyra", "Tedmür"),
    ("Baalbek", 60), ("Leptis Magna", 60), ("Harappa", 60), ("Teotihuacan", 60), ("Tikal", 60), ("Delfi", 30, "Delphi"), ("Olympia", 60, "Olimpia"),
    ("Korint", 60, "Korintos"), ("Sur", 60, "Tyros"), ("Sidon", 60, "Sayda"), ("Biblos", 60, "Byblos"), ("Ugarit", 85), ("Mari", 85), ("Ebla", 85),
    ("Kudüs", 30), ("Persepolis", 60), ("Pasargad", 85), ("Ktesifon", 85), ("Angkor", 60), ("Masada", 85), ("Cerash", 85, "Gerasa", "Jerash"),
    ("Dura-Europos", 85), ("Hatra", 85), ("Akhetaton", 85, "Amarna"), ("Akrotiri", 100),
], [("Troya", "Troya (Truva) Çanakkale'dedir; Türkiye'deki bir antik kenttir.", "Truva"), ("Efes", "Efes İzmir'dedir; Türkiye'deki bir antik kenttir.")],
   v=[["antik kent", "antik şehir", "arkeolojik", "harabe", "antik", "ören", "kayıp şehir", "polis"]])

istek("icat", "Tarihte çağ açan bir icat ya da buluş söyle", "Bilim Tarihi", [
    ("Yazı", 10), ("Tekerlek", 10), ("Matbaa", 10), ("Barut", 10), ("Pusula", 10), ("Kağıt", 10, "Kâğıt"), ("Buhar makinesi", 10), ("Telefon", 10),
    ("Ampul", 10, "Elektrik ampulü"), ("Para", 30), ("Telgraf", 30), ("Uçak", 30), ("İnternet", 30), ("Radyo", 30), ("Televizyon", 30), ("Bilgisayar", 30),
    ("Saat", 30, "Mekanik saat"), ("Gözlük", 60), ("Teleskop", 30), ("Mikroskop", 30), ("Otomobil", 30), ("Lokomotif", 30, "Tren"),
    ("Fotoğraf makinesi", 60, "Fotoğraf"), ("Penisilin", 30), ("Aşı", 30), ("Dinamit", 60), ("Takvim", 60), ("Alfabe", 60), ("Cam", 60), ("Pulluk", 60, "Saban"),
    ("Su değirmeni", 60, "Değirmen"), ("Yel değirmeni", 85), ("Usturlap", 85), ("Barometre", 85), ("Termometre", 85), ("Dikiş makinesi", 85),
    ("Paratoner", 85), ("Konserve", 85), ("Ateşli silah", 60, "Tüfek"), ("Üzengi", 100),
], v=[["icat", "buluş", "teknoloji", "alet", "aygıt", "makine", "cihaz", "araç", "malzeme", "ilaç", "keşif"]])

istek("yazi-sistemi", "Tarihte kullanılmış bir yazı sistemi ya da alfabe söyle (Türk alfabeleri hariç)", "Kültür Tarihi", [
    ("Çivi yazısı", 10), ("Hiyeroglif", 10, "Mısır hiyeroglifi"), ("Latin alfabesi", 10, "Latin"), ("Arap alfabesi", 10, "Arap"),
    ("Fenike alfabesi", 30, "Fenike"), ("Yunan alfabesi", 30, "Yunan"), ("Kiril alfabesi", 30, "Kiril"), ("Çin yazısı", 30, "Çin karakterleri"),
    ("Runik alfabe", 30, "Run yazısı", "Runik"), ("Aramice", 60, "Arami alfabesi"), ("İbrani alfabesi", 30, "İbrani"), ("Lineer B", 60),
    ("Lineer A", 60), ("Maya yazısı", 60), ("Luvi hiyeroglifi", 60, "Anadolu hiyeroglifi", "Hitit hiyeroglifi"), ("Brahmi", 85),
    ("Devanagari", 60), ("Hangul", 60, "Kore alfabesi"), ("Glagolitik alfabe", 85, "Glagolitik"), ("Ermeni alfabesi", 60), ("Gürcü alfabesi", 60),
    ("Demotik", 85), ("Hiyeratik", 85), ("Ogam", 85), ("Kana", 60, "Hiragana", "Katakana"), ("Etrüsk alfabesi", 85), ("Soğd alfabesi", 85),
    ("Pehlevi alfabesi", 85), ("Kharoşthi", 100, "Kharosthi"),
], [("Göktürk alfabesi", "İstek Türk alfabeleri dışında bir yazı istiyor.", "Orhun alfabesi", "Köktürk alfabesi"),
    ("Uygur alfabesi", "İstek Türk alfabeleri dışında bir yazı istiyor.")],
   v=[["yazı", "alfabe", "abece", "yazı sistemi", "hece yazı", "yazım"]])

istek("turk-din", "Türklerin tarih boyunca benimsediği bir din ya da inanç söyle", "Kültür Tarihi", [
    ("İslam", 10, "İslamiyet", "Müslümanlık"), ("Gök Tanrı inancı", 10, "Gök Tanrı", "Tengricilik", "Tengrizm"), ("Şamanizm", 10, "Şamanlık"),
    ("Budizm", 30, "Budacılık"), ("Maniheizm", 60, "Mani dini", "Manicilik"), ("Atalar kültü", 30, "Ata kültü", "Atalar ruhu"),
    ("Tabiat kültü", 30, "Doğa kültü", "Yer-Su kültü"), ("Hristiyanlık", 60, "Hıristiyanlık", "Ortodoksluk"), ("Yahudilik", 85, "Musevilik"),
    ("Nesturilik", 100, "Nasturilik", "Nesturi Hristiyanlık"), ("Animizm", 60), ("Totemizm", 60),
], [("Zerdüştlük", "Zerdüştlük İran halklarının diniydi; Türkler arasında yaygınlaşmadı.", "Mecusilik")])

istek("turk-unvan", "Türk tarihinde kullanılmış bir hükümdar ya da yönetici unvanı söyle", "Türk-İslam", [
    ("Kağan", 10, "Hakan"), ("Han", 10), ("Sultan", 10), ("Padişah", 10), ("Bey", 10), ("Tanhu", 30, "Şanyü"), ("Yabgu", 30),
    ("Atabey", 30), ("Şad", 60), ("Tegin", 60, "Tigin"), ("Halife", 30), ("Melik", 60), ("Emir", 30), ("İlteber", 85, "Elteber"), ("Tudun", 85),
    ("Tarkan", 85), ("Buyruk", 85), ("Hatun", 30), ("Beylerbeyi", 30), ("Hüdavendigar", 60), ("Hünkar", 30), ("Kayser-i Rum", 85),
    ("Subaşı", 60), ("İdikut", 100, "İduk kut"),
], v=[["unvan", "rütbe", "makam", "yönetici", "hükümdar", "san"]])

istek("cag-donem", "Tarihten bir çağ ya da dönem adı söyle", "Genel Tarih", [
    ("Orta Çağ", 10, "Ortaçağ"), ("İlk Çağ", 10, "İlkçağ", "Antik Çağ"), ("Yeni Çağ", 10, "Yeniçağ"), ("Yakın Çağ", 10, "Yakınçağ"),
    ("Taş Devri", 10, "Taş Çağı"), ("Rönesans", 10), ("Tunç Çağı", 30, "Bronz Çağı"), ("Demir Çağı", 30), ("Neolitik Çağ", 30, "Cilalı Taş Devri", "Neolitik"),
    ("Paleolitik Çağ", 30, "Yontma Taş Devri", "Paleolitik"), ("Lale Devri", 30), ("Tanzimat", 30, "Tanzimat Dönemi"), ("Aydınlanma Çağı", 30, "Aydınlanma"),
    ("Reform", 30, "Reformasyon"), ("Sanayi Devrimi", 30), ("Fetret Devri", 30), ("Kalkolitik Çağ", 60, "Bakır Çağı", "Kalkolitik"),
    ("Mezolitik Çağ", 60, "Orta Taş Devri", "Mezolitik"), ("Helenistik Dönem", 60, "Helenistik Çağ"), ("I. Meşrutiyet", 30), ("II. Meşrutiyet", 30),
    ("Kadınlar Saltanatı", 60), ("Viktorya Dönemi", 60), ("Belle Époque", 85, "Güzel Dönem"), ("Barok", 60, "Barok dönemi"),
    ("Keşifler Çağı", 30, "Coğrafi Keşifler"), ("Karanlık Çağ", 60), ("Edo Dönemi", 85), ("Kuruluş Dönemi", 30), ("Yükselme Dönemi", 30),
    ("Duraklama Dönemi", 30), ("Gerileme Dönemi", 30), ("Dağılma Dönemi", 30), ("Hellas Karanlık Çağı", 100, "Yunan Karanlık Çağı"),
], v=[["çağ", "dönem", "devir", "devri", "devrim", "hareket", "akım"]])

istek("kusatma", "Tarihte ünlü bir kuşatma söyle", "Genel Tarih", [
    ("Viyana Kuşatması", 10, "Viyana", "II. Viyana Kuşatması"), ("İstanbul Kuşatması", 10, "İstanbul'un Fethi", "Konstantinopolis Kuşatması"),
    ("Truva Kuşatması", 10, "Troya Kuşatması"), ("Leningrad Kuşatması", 30, "Leningrad"), ("Plevne Kuşatması", 10, "Plevne", "Plevne Müdafaası"),
    ("Kut'ül Amare Kuşatması", 30, "Kut'ül Amare", "Kutülamare"), ("Malta Kuşatması", 30), ("Rodos Kuşatması", 30, "Rodos'un Fethi"),
    ("Belgrad Kuşatması", 30), ("Kartaca Kuşatması", 30), ("Alesia Kuşatması", 60, "Alesia"), ("Akka Kuşatması", 60, "Akka"),
    ("Sivastopol Kuşatması", 60, "Sivastopol"), ("Orléans Kuşatması", 60, "Orleans"), ("Kudüs Kuşatması (1099)", 60, "Kudüs Kuşatması"),
    ("Bağdat Kuşatması (1258)", 60, "Bağdat'ın Düşüşü"), ("Edirne Kuşatması", 60, "Edirne Müdafaası"), ("Tenochtitlan Kuşatması", 85),
    ("Masada Kuşatması", 85, "Masada"), ("Saraybosna Kuşatması", 60), ("Sigetvar Kuşatması", 30, "Zigetvar", "Sigetvar"), ("Kandiye Kuşatması", 60, "Kandiye"),
    ("Eğri Kuşatması", 60), ("Tyros Kuşatması", 85, "Sur Kuşatması"), ("Numantia Kuşatması", 85), ("Siraküza Kuşatması", 100),
], v=[["kuşatma", "muhasara", "müdafaa"]])

istek("deniz-savas", "Tarihte ünlü bir deniz savaşı söyle", "Genel Tarih", [
    ("Preveze Deniz Savaşı", 10, "Preveze"), ("İnebahtı Deniz Savaşı", 10, "İnebahtı", "Lepanto"), ("Trafalgar Savaşı", 10, "Trafalgar"),
    ("Salamis Savaşı", 30, "Salamis"), ("Aktium Savaşı", 30, "Aktium", "Actium"), ("Midway Muharebesi", 30, "Midway"), ("Pearl Harbor Baskını", 10, "Pearl Harbor"),
    ("Çeşme Baskını", 30, "Çeşme"), ("Navarin Deniz Savaşı", 30, "Navarin"), ("Sinop Baskını", 30, "Sinop"), ("Jutland Muharebesi", 60, "Jutland"),
    ("Tsuşima Muharebesi", 60, "Tsuşima", "Tsushima"), ("İspanyol Armadası", 30, "Armada"), ("Cerbe Deniz Savaşı", 60, "Cerbe"),
    ("18 Mart Deniz Zaferi", 10, "18 Mart", "Çanakkale Deniz Savaşı"), ("Mercan Denizi Muharebesi", 60, "Mercan Denizi"), ("Leyte Körfezi Muharebesi", 60, "Leyte"),
    ("Zonchio Deniz Savaşı", 85, "Sapienza", "Zonchio"), ("Diu Muharebesi", 85, "Diu"), ("Elli Deniz Muharebesi", 85, "Elli"), ("Limni Deniz Muharebesi", 85),
    ("Nil Muharebesi", 60, "Ebukır", "Abukir"), ("Zatüssevari Savaşı", 60, "Zatü's-Savari"), ("Myle Muharebesi", 100, "Mylae"),
], v=[["deniz", "donanma", "filo", "baskın"], ["savaş", "muharebe", "baskın", "çatışma", "zafer"]])

istek("musluman-devlet", "Türk olmayan bir Müslüman devlet ya da hanedan söyle (Orta Çağ)", "İslam Tarihi", [
    ("Emeviler", 10, "Emevi Devleti"), ("Abbasiler", 10, "Abbasi Devleti"), ("Fatımiler", 10, "Fatımi Devleti"), ("Eyyubiler", 10, "Eyyubi Devleti"),
    ("Endülüs Emevileri", 30), ("Murabıtlar", 30, "Murabıt Devleti"), ("Muvahhidler", 30, "Muvahhid Devleti"), ("Samaniler", 30, "Samani Devleti"),
    ("Büveyhiler", 30, "Büveyhoğulları"), ("Hamdaniler", 60, "Hamdani Devleti"), ("İdrisiler", 60), ("Ağlebiler", 60, "Ağlebi Devleti"),
    ("Tahiriler", 60, "Tahiri Devleti"), ("Saffariler", 60, "Saffari Devleti"), ("Hafsiler", 60), ("Merinîler", 60, "Merini Devleti"),
    ("Nasriler", 60, "Beni Ahmer", "Gırnata Emirliği"), ("Safeviler", 30, "Safevi Devleti"), ("Mervaniler", 85, "Mervani Devleti"),
    ("Ziyariler", 85), ("Rüstemiler", 85), ("Zeyyaniler", 85, "Abdülvadiler"), ("Sicilya Emirliği", 100),
], [("Selçuklular", "Selçuklular bir Türk devletiydi.", "Büyük Selçuklu"), ("Gazneliler", "Gazneliler bir Türk devletiydi."),
    ("Karahanlılar", "Karahanlılar bir Türk devletiydi."), ("Memlükler", "Memlük Devleti'ni Türk (Kıpçak) kökenli memlükler kurdu."),
    ("Osmanlı", "Osmanlı bir Türk devletiydi.", "Osmanlı Devleti"), ("Tolunoğulları", "Tolunoğulları Türk kökenliydi."), ("İhşidiler", "İhşidiler Türk kökenliydi.")],
   v=[["hanedan", "devlet", "halifelik", "emirlik", "sultanlık", "hanedanlık"], ["islam", "arap", "fars", "kürt", "berberi", "müslüman", "emevi", "abbasi", "fatımi", "iran"]])

istek("sovyet-lider", "Sovyetler Birliği'ni yönetmiş bir lider söyle", "Dünya Tarihi", [
    ("Vladimir Lenin", 10, "Lenin"), ("Josef Stalin", 10, "Stalin"), ("Mihail Gorbaçov", 10, "Gorbaçov"), ("Nikita Kruşçev", 30, "Kruşçev"),
    ("Leonid Brejnev", 30, "Brejnev"), ("Yuri Andropov", 60, "Andropov"), ("Konstantin Çernenko", 85, "Çernenko"), ("Georgi Malenkov", 100, "Malenkov"),
], [("Boris Yeltsin", "Yeltsin, SSCB dağıldıktan sonra Rusya Federasyonu'nun ilk devlet başkanı oldu.", "Yeltsin"),
    ("Vladimir Putin", "Putin Rusya Federasyonu'nu yönetiyor; SSCB'yi yönetmedi.", "Putin"),
    ("Lev Troçki", "Troçki önemli bir Bolşevik önderdi ama SSCB'yi yönetmedi.", "Troçki"),
    ("II. Nikolay", "II. Nikolay son Rus çarıydı; Sovyetler'den önce.", "Çar Nikolay")])

istek("ingiliz-basbakan", "Bir Birleşik Krallık (İngiltere) başbakanı söyle", "Avrupa Tarihi", [
    ("Winston Churchill", 10, "Churchill"), ("Margaret Thatcher", 10, "Thatcher"), ("Tony Blair", 10, "Blair"), ("Boris Johnson", 10),
    ("David Lloyd George", 30, "Lloyd George"), ("Neville Chamberlain", 30, "Chamberlain"), ("Benjamin Disraeli", 30, "Disraeli"),
    ("William Gladstone", 30, "Gladstone"), ("Theresa May", 30), ("David Cameron", 30, "Cameron"), ("Gordon Brown", 30), ("Rishi Sunak", 30, "Sunak"),
    ("Keir Starmer", 30, "Starmer"), ("Liz Truss", 30, "Truss"), ("Clement Attlee", 60, "Attlee"), ("Genç William Pitt", 60, "William Pitt", "Pitt"),
    ("Robert Walpole", 60, "Walpole"), ("Lord Palmerston", 60, "Palmerston"), ("Harold Wilson", 60), ("Harold Macmillan", 60, "Macmillan"),
    ("Anthony Eden", 60, "Eden"), ("John Major", 60), ("Edward Heath", 85, "Heath"), ("Stanley Baldwin", 85, "Baldwin"),
    ("Ramsay MacDonald", 85, "MacDonald"), ("Lord Salisbury", 85, "Salisbury"), ("Wellington Dükü", 85, "Wellington"), ("H. H. Asquith", 85, "Asquith"),
    ("Lord Melbourne", 85, "Melbourne"), ("Bonar Law", 100),
], [("Kraliçe Victoria", "Victoria hükümdardı; başbakan değil.", "Victoria"), ("II. Elizabeth", "II. Elizabeth hükümdardı; başbakan değil.", "Kraliçe Elizabeth")],
   v=[["başbakan"], ["birleşik krallık", "ingiltere", "britanya", "ingiliz"]])

istek("fransa-cumhurbaskani", "Bir Fransa cumhurbaşkanı söyle", "Avrupa Tarihi", [
    ("Charles de Gaulle", 10, "De Gaulle"), ("Emmanuel Macron", 10, "Macron"), ("François Mitterrand", 30, "Mitterrand"), ("Jacques Chirac", 30, "Chirac"),
    ("Nicolas Sarkozy", 30, "Sarkozy"), ("François Hollande", 30, "Hollande"), ("Georges Pompidou", 60, "Pompidou"), ("Valéry Giscard d'Estaing", 60, "Giscard d'Estaing", "Giscard"),
    ("Raymond Poincaré", 60, "Poincaré"), ("Adolphe Thiers", 85, "Thiers"), ("Louis-Napoléon Bonaparte", 60, "Louis Napolyon"), ("Patrice de Mac-Mahon", 85, "Mac-Mahon"),
    ("Albert Lebrun", 85, "Lebrun"), ("René Coty", 85, "Coty"), ("Vincent Auriol", 85, "Auriol"), ("Sadi Carnot", 85, "Carnot"), ("Félix Faure", 85),
    ("Paul Doumer", 100, "Doumer"),
], [("Napolyon Bonapart", "Napolyon imparatordu; cumhurbaşkanı değildi.", "Napolyon"), ("XIV. Louis", "XIV. Louis kraldı.")],
   v=[["fransa cumhurbaşkan", "fransız cumhurbaşkan", "fransa devlet başkan", "fransa cumhuriyeti'nin cumhurbaşkan"]])

istek("orgut", "Türkiye'nin kurucusu ya da üyesi olduğu bir uluslararası örgüt ya da pakt söyle", "Cumhuriyet Tarihi", [
    ("NATO", 10, "Kuzey Atlantik Antlaşması Örgütü"), ("Birleşmiş Milletler", 10, "BM"), ("Avrupa Konseyi", 30), ("İslam İşbirliği Teşkilatı", 30, "İİT"),
    ("G20", 30), ("OECD", 30), ("Balkan Antantı", 30, "Balkan Paktı"), ("Sadabat Paktı", 30), ("Bağdat Paktı", 30, "CENTO"), ("Milletler Cemiyeti", 30),
    ("Türk Devletleri Teşkilatı", 30, "Türk Konseyi"), ("Karadeniz Ekonomik İşbirliği", 60, "KEİ"), ("D-8", 60), ("Ekonomik İşbirliği Teşkilatı", 60, "ECO"),
    ("AGİT", 60, "Avrupa Güvenlik ve İşbirliği Teşkilatı"), ("IMF", 60, "Uluslararası Para Fonu"), ("Dünya Bankası", 60), ("Dünya Ticaret Örgütü", 60, "DTÖ"),
    ("UNESCO", 60), ("Dünya Sağlık Örgütü", 60, "DSÖ"), ("Avrupa Ekonomik İşbirliği Örgütü", 85, "OEEC"), ("Bölgesel Kalkınma İçin İşbirliği", 85, "RCD"),
    ("Asya'da İşbirliği ve Güven Artırıcı Önlemler Konferansı", 85, "CICA"), ("Balkan Paktı (1953)", 100, "Bled Antlaşması"),
], [("Avrupa Birliği", "Türkiye AB'ye aday ülkedir ama üye değildir.", "AB"), ("Varşova Paktı", "Varşova Paktı Sovyet bloğunun örgütüydü.")],
   v=[["örgüt", "teşkilat", "pakt", "antlaşma", "birlik", "konsey", "topluluk", "fon", "banka", "cemiyet", "antant", "konferans", "forum"]])

istek("saat-kulesi", "Türkiye'den tarihî bir saat kulesi söyle", "Türkiye'de Tarih", [
    ("İzmir Saat Kulesi", 10, "Konak Saat Kulesi"), ("Dolmabahçe Saat Kulesi", 10), ("Yıldız Hamidiye Saat Kulesi", 30, "Yıldız Saat Kulesi"),
    ("Tophane Saat Kulesi (Bursa)", 30, "Bursa Saat Kulesi"), ("Çorum Saat Kulesi", 30), ("Adana Büyük Saat", 30, "Büyük Saat"),
    ("Amasya Saat Kulesi", 60), ("Tokat Saat Kulesi", 60), ("Ankara Hisar Saat Kulesi", 60, "Ankara Saat Kulesi"), ("Bolu Saat Kulesi", 60),
    ("Yozgat Saat Kulesi", 60), ("Kütahya Saat Kulesi", 60), ("Balıkesir Saat Kulesi", 60), ("Çanakkale Saat Kulesi", 60), ("Antalya Saat Kulesi", 60),
    ("Mardin Saat Kulesi", 85), ("Sivas Saat Kulesi", 85), ("Afyon Saat Kulesi", 85), ("Merzifon Saat Kulesi", 100), ("Tophane Saat Kulesi (İstanbul)", 85, "Nusretiye Saat Kulesi"),
    ("Tekirdağ Saat Kulesi", 85), ("Safranbolu Saat Kulesi", 85), ("Kastamonu Saat Kulesi", 85),
], v=[["saat kulesi", "saat kuleleri"]])

istek("hamam", "Türkiye'den tarihî bir hamam ya da kaplıca söyle", "Türkiye'de Tarih", [
    ("Çemberlitaş Hamamı", 10), ("Cağaloğlu Hamamı", 10), ("Hürrem Sultan Hamamı", 10, "Ayasofya Hürrem Sultan Hamamı", "Haseki Hürrem Hamamı"),
    ("Galatasaray Hamamı", 30), ("Süleymaniye Hamamı", 30), ("Kılıç Ali Paşa Hamamı", 30), ("Çinili Hamam", 30, "Çinili Hamamı"),
    ("Eski Kaplıca", 30, "Bursa Eski Kaplıca"), ("Yeni Kaplıca", 60, "Bursa Yeni Kaplıca"), ("Sokullu Mehmed Paşa Hamamı", 60, "Edirne Sokullu Hamamı"),
    ("Gedik Paşa Hamamı", 60), ("Mahmut Paşa Hamamı", 60), ("Ankara Roma Hamamı", 60, "Roma Hamamı"), ("Kara Mustafa Paşa Hamamı", 85, "Merzifon Hamamı"),
    ("Tahtakale Hamamı", 85), ("Ağa Hamamı", 85), ("Mihrimah Sultan Hamamı", 85), ("Çardaklı Hamam", 100),
], v=[["hamam", "kaplıca"]])

istek("salgin", "Tarihte büyük bir salgın hastalık söyle", "Genel Tarih", [
    ("Kara Veba", 10, "Kara Ölüm", "Veba"), ("İspanyol gribi", 10), ("COVID-19", 10, "Kovid", "Korona", "Koronavirüs"), ("Kolera", 10),
    ("Çiçek hastalığı", 10, "Çiçek"), ("Justinianus Vebası", 30), ("Tifüs", 30), ("Sıtma", 30), ("Verem", 30, "Tüberküloz"), ("Cüzzam", 30),
    ("AIDS", 30, "HIV"), ("Kızamık", 30), ("Çocuk felci", 60, "Polio"), ("Sarıhumma", 60, "Sarı humma"), ("Asya gribi", 60), ("Hong Kong gribi", 60),
    ("Domuz gribi", 60, "H1N1"), ("Ebola", 60), ("Antoninus Vebası", 85), ("Atina Vebası", 85), ("Kiprianus Vebası", 85), ("Frengi", 60),
    ("Londra Büyük Vebası", 85), ("Rus gribi", 85), ("Kokoliztli", 100),
], v=[["salgın", "pandemi", "epidemi", "hastalık", "enfeksiyon", "veba", "grip", "virüs", "bakteri"]])

istek("kudus", "Kudüs'ten tarihî bir yapı ya da yer söyle", "Dünya Tarihi", [
    ("Kubbetü's-Sahra", 10, "Kubbetüssahra", "Kaya Kubbesi"), ("Mescid-i Aksa", 10, "Aksa Camii"), ("Ağlama Duvarı", 10, "Batı Duvarı", "Burak Duvarı"),
    ("Kutsal Kabir Kilisesi", 30, "Kıyamet Kilisesi"), ("Kudüs Surları", 30, "Kanuni Surları"), ("Şam Kapısı", 60), ("Davut Kulesi", 60, "Kudüs Kalesi"),
    ("Yafa Kapısı", 60), ("Zeytin Dağı", 30), ("Getsemani Bahçesi", 60, "Getsemani"), ("Via Dolorosa", 60), ("Altın Kapı", 60, "Rahmet Kapısı"),
    ("Harem-i Şerif", 30, "Tapınak Tepesi", "Mabet Tepesi"), ("Haseki Sultan İmareti", 85), ("Aslanlı Kapı", 85), ("Siyon Dağı", 85),
    ("Hezekiel Tüneli", 85, "Hizkiya Tüneli"), ("Kanuni Sebilleri", 100, "Sultan Süleyman sebilleri"),
], v=[["kudüs"]])

istek("balkan-yapi", "Balkanlarda Osmanlı'dan kalan bir yapı söyle", "Osmanlı", [
    ("Mostar Köprüsü", 10, "Stari Most"), ("Drina Köprüsü", 10, "Sokullu Mehmed Paşa Köprüsü", "Vişegrad Köprüsü"), ("Gazi Hüsrev Bey Camii", 30),
    ("Başçarşı", 30, "Saraybosna Başçarşı"), ("Üsküp Taş Köprü", 30, "Taş Köprü"), ("Mustafa Paşa Camii", 60, "Üsküp Mustafa Paşa Camii"),
    ("Kurşunlu Han", 60, "Üsküp Kurşunlu Han"), ("Beyaz Kule", 30, "Selanik Beyaz Kulesi"), ("Ferhadiye Camii", 60, "Banja Luka Ferhadiye"),
    ("Banya Başı Camii", 60, "Sofya Banya Başı Camii"), ("Ethem Bey Camii", 60, "Tiran Ethem Bey Camii"), ("Gül Baba Türbesi", 30),
    ("Rudas Hamamı", 60), ("Belgrad Kalesi", 30, "Kalemegdan"), ("Tombul Camii", 85, "Şumnu Tombul Camii"), ("Sinan Paşa Camii", 85, "Prizren Sinan Paşa Camii"),
    ("Fatih Camii (Priştine)", 85, "Priştine Fatih Camii", "Çarşı Camii"), ("Hamza Bey Camii", 85, "Selanik Hamza Bey Camii", "Alkazar"),
    ("Kiraly Hamamı", 85, "Király"), ("Bayraklı Camii", 85, "Belgrad Bayraklı Camii"),
    ("Morića Han", 85, "Moriçe Han"), ("Ali Paşa Camii (Saraybosna)", 85), ("Arslan Paşa Camii", 85), ("Alaca Cami", 100, "Foça Alaca Camii", "Aladža"),
], v=[["osmanlı"], ["bosna", "saraybosna", "makedonya", "üsküp", "kosova", "arnavutluk", "bulgaristan", "sırbistan", "yunanistan", "macaristan",
      "budapeşte", "belgrad", "balkan", "hersek", "mostar", "karadağ", "selanik", "sofya", "tiran", "priştine", "prizren"]])

istek("kopru", "Tarihî bir köprü söyle (Selçuklu, Osmanlı ya da daha eski)", "Türkiye'de Tarih", [
    ("Mostar Köprüsü", 10), ("Drina Köprüsü", 10, "Sokullu Mehmed Paşa Köprüsü"), ("Malabadi Köprüsü", 30), ("Büyükçekmece Köprüsü", 30, "Kanuni Sultan Süleyman Köprüsü"),
    ("Uzunköprü", 30, "Ergene Köprüsü"), ("On Gözlü Köprü", 30, "Dicle Köprüsü", "Diyarbakır On Gözlü Köprü"), ("Irgandı Köprüsü", 30),
    ("Taşköprü (Adana)", 30, "Adana Taşköprü"), ("Meriç Köprüsü", 60), ("Çobandede Köprüsü", 60), ("Kırkgöz Köprüsü", 85), ("Cendere Köprüsü", 60, "Septimius Severus Köprüsü"),
    ("Karamağara Köprüsü", 100), ("Justinianus Köprüsü", 60, "Sangarius Köprüsü", "Beşköprü"),
    ("Kesik Köprü", 85),
    ("Alara Köprüsü", 85), ("Batman Köprüsü", 60, "Batman Çayı Köprüsü"), ("Hasankeyf Köprüsü", 60, "Eski Hasankeyf Köprüsü"), ("Gazi Mihal Köprüsü", 85),
], v=[["köprü"], ["osmanlı", "selçuklu", "artuklu", "tarihî", "tarihi", "yüzyıl", "mimar sinan", "eyyubi", "mervani", "bizans", "roma", "antik"]])

istek("tr-edebiyat", "Cumhuriyet döneminden bir Türk yazar ya da şair söyle", "Kültür Tarihi", [
    ("Nazım Hikmet", 10, "Nazım Hikmet Ran"), ("Orhan Veli", 10, "Orhan Veli Kanık"), ("Sabahattin Ali", 10), ("Yaşar Kemal", 10), ("Orhan Pamuk", 10),
    ("Ahmet Hamdi Tanpınar", 10, "Tanpınar"), ("Sait Faik", 10, "Sait Faik Abasıyanık"), ("Necip Fazıl Kısakürek", 10, "Necip Fazıl"), ("Aziz Nesin", 10),
    ("Cahit Sıtkı Tarancı", 30, "Cahit Sıtkı"), ("Attila İlhan", 30), ("Orhan Kemal", 30), ("Kemal Tahir", 30), ("Peyami Safa", 30), ("Reşat Nuri Güntekin", 30, "Reşat Nuri"),
    ("Yakup Kadri Karaosmanoğlu", 30, "Yakup Kadri"), ("Oğuz Atay", 30), ("Cemal Süreya", 30), ("Can Yücel", 30), ("Haldun Taner", 60), ("Rıfat Ilgaz", 30),
    ("Fakir Baykurt", 60), ("Sevgi Soysal", 60), ("Tomris Uyar", 60), ("Adalet Ağaoğlu", 60), ("Ahmet Arif", 30), ("Behçet Necatigil", 60),
    ("Ahmet Muhip Dıranas", 60), ("Ece Ayhan", 60), ("Turgut Uyar", 60), ("Edip Cansever", 60), ("Sabahattin Eyüboğlu", 85), ("Ziya Osman Saba", 85),
    ("Bilge Karasu", 85), ("Vüs'at O. Bener", 100, "Vüsat Bener"),
], [("Namık Kemal", "Namık Kemal Tanzimat dönemi yazarıdır (Cumhuriyet'ten önce öldü)."), ("Fuzuli", "Fuzuli 16. yüzyıl divan şairidir.")],
   v=[["yazar", "şair", "romancı", "öykücü", "hikâyeci", "hikayeci", "oyun yazar", "edebiyat", "deneme"], ["türk"]])

istek("dunya-edebiyat", "Dünya edebiyatından klasik bir yazar ya da şair söyle (Türk olmayan)", "Kültür Tarihi", [
    ("William Shakespeare", 10, "Shakespeare"), ("Lev Tolstoy", 10, "Tolstoy"), ("Fyodor Dostoyevski", 10, "Dostoyevski"), ("Miguel de Cervantes", 10, "Cervantes"),
    ("Victor Hugo", 10, "Hugo"), ("Franz Kafka", 10, "Kafka"), ("Homeros", 10, "Homer"), ("Dante Alighieri", 30, "Dante"), ("Johann Wolfgang von Goethe", 30, "Goethe"),
    ("Charles Dickens", 30, "Dickens"), ("Aleksandr Puşkin", 30, "Puşkin"), ("Anton Çehov", 30, "Çehov"), ("Jules Verne", 30, "Verne"), ("Mark Twain", 30),
    ("Ernest Hemingway", 30, "Hemingway"), ("Jane Austen", 30, "Austen"), ("Honoré de Balzac", 60, "Balzac"), ("Nikolay Gogol", 60, "Gogol"), ("Molière", 60),
    ("Gustave Flaubert", 60, "Flaubert"), ("Émile Zola", 60, "Zola"), ("Stendhal", 60), ("Firdevsi", 60, "Ferdowsi"), ("Sadi Şirazi", 60, "Sadi"),
    ("Hafız Şirazi", 60, "Hafız"), ("Rabindranath Tagore", 60, "Tagore"), ("Edgar Allan Poe", 60, "Poe"), ("George Orwell", 30, "Orwell"), ("Albert Camus", 30, "Camus"),
    ("Charles Baudelaire", 60, "Baudelaire"), ("Ömer Hayyam", 60, "Hayyam"), ("Gabriel García Márquez", 30, "Marquez"), ("John Steinbeck", 60, "Steinbeck"),
    ("Herman Melville", 60, "Melville"), ("Ivan Turgenyev", 85, "Turgenyev"), ("Ovidius", 85), ("Geoffrey Chaucer", 85, "Chaucer"), ("Rabelais", 85, "François Rabelais"),
    ("Petrarca", 85, "Petrarch"), ("Kalidasa", 100),
], [("Yunus Emre", "Yunus Emre Türk şairidir; istek Türk olmayan bir yazar istiyor.")],
   v=[["yazar", "şair", "romancı", "oyun yazar", "edebiyat", "öykücü", "deneme"]])

istek("besteci", "Klasik Batı müziğinden bir besteci söyle", "Kültür Tarihi", [
    ("Wolfgang Amadeus Mozart", 10, "Mozart"), ("Ludwig van Beethoven", 10, "Beethoven"), ("Johann Sebastian Bach", 10, "Bach"), ("Frédéric Chopin", 10, "Chopin"),
    ("Antonio Vivaldi", 10, "Vivaldi"), ("Pyotr Çaykovski", 10, "Çaykovski", "Tchaikovsky"), ("Giuseppe Verdi", 30, "Verdi"), ("Richard Wagner", 30, "Wagner"),
    ("Joseph Haydn", 30, "Haydn"), ("Franz Schubert", 30, "Schubert"), ("Johannes Brahms", 30, "Brahms"), ("Franz Liszt", 30, "Liszt"),
    ("Georg Friedrich Händel", 30, "Händel", "Handel"), ("Claude Debussy", 30, "Debussy"), ("Gioachino Rossini", 60, "Rossini"), ("Giacomo Puccini", 60, "Puccini"),
    ("Gustav Mahler", 60, "Mahler"), ("Igor Stravinski", 60, "Stravinski"), ("Maurice Ravel", 60, "Ravel"), ("Edvard Grieg", 60, "Grieg"),
    ("Antonín Dvořák", 60, "Dvorak"), ("Felix Mendelssohn", 60, "Mendelssohn"), ("Georges Bizet", 60, "Bizet"), ("Sergey Rahmaninov", 60, "Rahmaninov"),
    ("Modest Musorgski", 85, "Musorgski"), ("Nikolay Rimski-Korsakov", 85, "Rimski-Korsakov"), ("Robert Schumann", 60, "Schumann"), ("Claudio Monteverdi", 85, "Monteverdi"),
    ("Niccolò Paganini", 60, "Paganini"), ("Johann Strauss", 30, "Strauss"), ("Camille Saint-Saëns", 85, "Saint-Saens"), ("Hector Berlioz", 85, "Berlioz"),
    ("Erik Satie", 85, "Satie"), ("Dmitri Şostakoviç", 85, "Şostakoviç"), ("Sergey Prokofyev", 85, "Prokofyev"), ("Gaetano Donizetti", 60, "Donizetti"),
    ("Hildegard von Bingen", 100, "Hildegard"),
], [("Ahmet Adnan Saygun", "Saygun Türk Beşleri'nden bir Türk bestecisidir; Batı'dan değil.", "Adnan Saygun")],
   v=[["besteci", "bestekâr", "piyanist", "müzisyen", "orkestra şefi"]])
