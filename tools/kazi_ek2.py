# Tarih Kazısı ek istekleri (2. grup): tools/kazi_uret.py içinden çalıştırılır.
# Biçim: (cevap, puan, *diğer yazılışlar); puanlar 10/30/60/85/100, her istekte tek hazine (100).
# v verilmeyen isteklerin listesi tamdır; v verilenlerde listede olmayan cevap Vikipedi'de denetlenir.

istek("onalti-devlet", "Cumhurbaşkanlığı forsundaki 16 Türk devletinden birini söyle", "Türk Tarihi", [
    ("Osmanlı İmparatorluğu", 10, "Osmanlı", "Osmanlı Devleti"), ("Büyük Selçuklu İmparatorluğu", 10, "Büyük Selçuklu", "Selçuklu"),
    ("Göktürk Kağanlığı", 10, "Göktürk", "Göktürkler", "Kök Türk"), ("Büyük Hun İmparatorluğu", 10, "Büyük Hun", "Asya Hun", "Hun"),
    ("Uygur Kağanlığı", 30, "Uygur", "Uygurlar"), ("Karahanlı Devleti", 30, "Karahanlı", "Karahanlılar"), ("Gazneli Devleti", 30, "Gazneli", "Gazneliler"),
    ("Avrupa Hun İmparatorluğu", 30, "Avrupa Hun"), ("Altın Orda Devleti", 30, "Altın Orda"), ("Babür İmparatorluğu", 30, "Babür"),
    ("Timur İmparatorluğu", 30, "Timur", "Timurlu", "Timurlular"), ("Harzemşahlar Devleti", 60, "Harzemşah", "Harzemşahlar"),
    ("Avar Kağanlığı", 60, "Avar", "Avarlar"), ("Hazar Kağanlığı", 60, "Hazar", "Hazarlar"), ("Batı Hun İmparatorluğu", 85, "Batı Hun"),
    ("Ak Hun İmparatorluğu", 100, "Ak Hun", "Eftalit", "Eftalitler"),
], [("Memlükler", "Memlükler forsta yer almaz."), ("Anadolu Selçuklu Devleti", "Forsta Anadolu Selçuklu değil, Büyük Selçuklu yer alır.", "Anadolu Selçuklu"),
    ("Kırım Hanlığı", "Kırım Hanlığı forsta yer almaz.")])

istek("ataturk-ilke", "Atatürk ilkelerinden birini söyle (temel ya da bütünleyici)", "Atatürk", [
    ("Cumhuriyetçilik", 10), ("Milliyetçilik", 10), ("Laiklik", 10), ("Halkçılık", 10), ("Devletçilik", 10), ("İnkılapçılık", 10, "Devrimcilik", "İnkılâpçılık"),
    ("Millî Egemenlik", 30, "Milli Egemenlik", "Ulusal Egemenlik"), ("Millî Birlik ve Beraberlik", 60, "Milli Birlik ve Beraberlik", "Milli Birlik"),
    ("Özgürlük ve Bağımsızlık", 60, "Tam Bağımsızlık", "Bağımsızlık"), ("Akılcılık ve Bilimsellik", 60, "Bilimsellik", "Akılcılık"),
    ("Çağdaşlaşma", 60, "Muasırlaşma"), ("Barış", 85, "Yurtta sulh cihanda sulh", "Yurtta barış dünyada barış"), ("İnsan ve İnsanlık Sevgisi", 100, "İnsanlık sevgisi"),
])

istek("lozan-konu", "Lozan Konferansı'nda görüşülen bir konu söyle", "Cumhuriyet Tarihi", [
    ("Kapitülasyonlar", 10), ("Boğazlar", 10, "Boğazlar meselesi"), ("Musul", 10, "Musul meselesi"), ("Nüfus mübadelesi", 10, "Mübadele"),
    ("Azınlıklar", 30, "Azınlık hakları"), ("Osmanlı borçları", 30, "Düyun-u Umumiye", "Borçlar"), ("Ege adaları", 30, "Adalar"),
    ("Batı Trakya", 60, "Trakya sınırı"), ("Patrikhane", 60, "Fener Rum Patrikhanesi"), ("Savaş tazminatı", 60, "Karaağaç", "Tazminat"),
    ("Yabancı okullar", 85), ("Meriç sınırı", 85, "Meriç"),
    ("Suriye sınırı", 85), ("Gökçeada ve Bozcaada", 100, "İmroz ve Bozcaada", "Gökçeada"),
])

istek("ww1-cephe", "1. Dünya Savaşı'nda Osmanlı'nın savaştığı bir cephe söyle", "Osmanlı", [
    ("Çanakkale Cephesi", 10, "Çanakkale"), ("Kafkas Cephesi", 10, "Kafkas"), ("Kanal Cephesi", 10, "Süveyş Kanalı", "Kanal"),
    ("Irak Cephesi", 30, "Irak"), ("Filistin-Suriye Cephesi", 30, "Filistin Cephesi", "Suriye Cephesi"), ("Hicaz-Yemen Cephesi", 30, "Hicaz", "Yemen"),
    ("Galiçya Cephesi", 60, "Galiçya"), ("Romanya Cephesi", 60, "Romanya"), ("Makedonya Cephesi", 60, "Makedonya"), ("İran Cephesi", 85, "İran"),
    ("Libya Cephesi", 100, "Trablusgarp Cephesi", "Kuzey Afrika"),
], [("Sakarya", "Sakarya, Kurtuluş Savaşı'nın meydan muharebesidir."), ("Batı Cephesi", "Batı Cephesi Kurtuluş Savaşı'na aittir.")])

istek("osmanli-rus", "Osmanlı-Rus savaşlarında geçen bir yer ya da muharebe söyle", "Osmanlı", [
    ("Plevne", 10, "Plevne Savunması"), ("Kars", 10), ("Sivastopol", 30, "Sivastopol Kuşatması"), ("Erzurum", 30, "Aziziye Tabyaları"),
    ("Şıpka Geçidi", 30, "Şıpka"), ("Sinop Baskını", 30, "Sinop"), ("Çeşme Baskını", 30, "Çeşme"), ("Prut", 30, "Prut Seferi", "Prut Savaşı"),
    ("Silistre", 60, "Silistre Kuşatması"), ("İsmail Kalesi", 60, "İzmail", "İsmail"), ("Özi", 60, "Özi Kalesi", "Oçakov"), ("Kartal Savaşı", 60, "Kagul"),
    ("Batum", 60), ("Ardahan", 60), ("Rusçuk", 85), ("Kılburun", 85), ("Gözleve", 85, "Gözleve Muharebesi"), ("Alma Muharebesi", 85, "Alma"),
    ("Balaklava", 85), ("Köprüköy", 85), ("Sarıkamış", 30, "Sarıkamış Harekâtı"), ("Gedikler", 100, "Gedikler Muharebesi"),
], v=[["osmanlı-rus", "rus-türk", "kırım savaşı", "93 harbi", "osmanlı–rus", "rus-osmanlı"]])

istek("hitit", "Hititlerden kalan bir şehir, eser ya da kişi söyle", "Anadolu Uygarlıkları", [
    ("Hattuşa", 10, "Boğazköy"), ("Yazılıkaya", 10), ("Kadeş Antlaşması", 10, "Kadeş"), ("Alacahöyük", 30), ("Aslanlı Kapı", 30),
    ("Şapinuva", 60, "Ortaköy"), ("Kral Kapı", 60), ("Hitit Güneş Kursu", 60, "Güneş Kursu"), ("III. Hattuşili", 60, "Hattuşili"),
    ("II. Muvatalli", 60, "Muvatalli"), ("I. Şuppiluliuma", 60, "Şuppiluliuma"), ("Puduhepa", 85), ("I. Hattuşili", 85), ("Anitta", 85),
    ("Telipinu Fermanı", 85, "Telipinu"), ("Eflatunpınar", 85), ("Arinna", 85), ("Kaneş", 60, "Kültepe"), ("Fasıllar Anıtı", 85, "Fasıllar"),
    ("I. Murşili", 100, "Murşili"),
], v=[["hitit"]])

istek("urartu", "Urartulardan kalan bir şehir, kale ya da eser söyle", "Anadolu Uygarlıkları", [
    ("Van Kalesi", 10, "Tuşpa"), ("Çavuştepe", 30, "Çavuştepe Kalesi"), ("Ayanis Kalesi", 30, "Ayanis"), ("Menua Kanalı", 30, "Şamram Kanalı", "Şamram"),
    ("Altıntepe", 60), ("Toprakkale", 60, "Rusahinili"), ("Erebuni", 60), ("Kef Kalesi", 85, "Adilcevaz"), ("Anzaf Kaleleri", 85, "Anzaf"),
    ("Karmir Blur", 85, "Teişebaini"), ("Bastam", 85), ("Meher Kapı", 85, "Meher Kapısı"), ("Argişti", 60, "I. Argişti"), ("Menua", 60),
    ("Sarduri", 60, "I. Sarduri"), ("Rusa", 85, "I. Rusa"), ("Haldi", 85), ("Argiştihinili", 100, "Armavir"),
], v=[["urartu"]])

istek("frig-lidya", "Frigya ya da Lidya'dan kalan bir şehir, eser ya da kişi söyle", "Anadolu Uygarlıkları", [
    ("Midas", 10, "Kral Midas"), ("Gordion", 10), ("Sardes", 10, "Sart"), ("Kroisos", 30, "Karun", "Krezus"), ("Gordion Düğümü", 30),
    ("Midas Anıtı", 30, "Yazılıkaya (Eskişehir)", "Midas Şehri"), ("Kybele", 30, "Kibele"), ("Kral Yolu", 30), ("Gyges", 60), ("Alyattes", 60),
    ("Bin Tepeler", 60, "Bintepeler"), ("Paktolos", 85, "Sart Çayı"), ("Gordios", 60), ("Aslantaş", 85), ("Ardys", 100),
], v=[["frig", "lidya", "midas", "sardes"]])

istek("bizans-cami", "Camiye çevrilmiş bir Bizans kilisesi söyle", "Bizans", [
    ("Ayasofya", 10, "Ayasofya Camii"), ("Kariye Camii", 10, "Kariye", "Khora"), ("Küçük Ayasofya Camii", 30, "Küçük Ayasofya"),
    ("Fethiye Camii", 30, "Pammakaristos"), ("Zeyrek Camii", 30, "Pantokrator", "Zeyrek"), ("Kalenderhane Camii", 60, "Kalenderhane"),
    ("Gül Camii", 60), ("Fenari İsa Camii", 60, "Lips Manastırı"), ("Bodrum Camii", 85, "Myrelaion"), ("Eski İmaret Camii", 85, "Eski İmaret"),
    ("Arap Camii", 60), ("Atik Mustafa Paşa Camii", 85), ("Koca Mustafa Paşa Camii", 85, "Sümbül Efendi Camii"), ("Vefa Kilise Camii", 85),
    ("Trabzon Ayasofya", 60, "Trabzon Ayasofya Camii"), ("İznik Ayasofya", 60, "Orhan Camii (İznik)"), ("Sancaktar Mescidi", 100),
], v=[["kilise", "bizans", "manastır", "bazilika"], ["cami", "mescit", "mescid"]])

istek("canakkale-kahraman", "Çanakkale Savaşları'ndan bir kahraman ya da komutan söyle", "Çanakkale", [
    ("Mustafa Kemal", 10, "Atatürk"), ("Seyit Onbaşı", 10, "Koca Seyit", "Seyit Çabuk"), ("Esat Paşa", 30, "Esat Bülkat"),
    ("Cevat Paşa", 30, "Cevat Çobanlı"), ("Ezineli Yahya Çavuş", 30, "Yahya Çavuş"), ("Hüseyin Avni Bey", 60, "Yarbay Hüseyin Avni"),
    ("Nazmi Bey", 60), ("Hakkı Bey", 60), ("Liman von Sanders", 30), ("Mehmet Şefik Aker", 60, "Şefik Bey"), ("Halis Bey", 85),
    ("Kâzım Karabekir", 85), ("Vehip Paşa", 60, "Vehip Kaçı"), ("Mehmet Ali Paşa", 85), ("Cevat Bey", 85),
    ("Albay Halil Sami", 100, "Halil Sami Bey"),
], v=[["çanakkale", "gelibolu"]])

istek("ataturk-kurum", "Atatürk döneminde kurulan bir kurum, banka ya da kuruluş söyle", "Atatürk", [
    ("Türk Tarih Kurumu", 10, "TTK"), ("Türk Dil Kurumu", 10, "TDK"), ("Türkiye İş Bankası", 10, "İş Bankası"), ("Merkez Bankası", 10, "TCMB"),
    ("Anadolu Ajansı", 10), ("Halkevleri", 30, "Halkevi"), ("Türk Hava Kurumu", 30, "THK"), ("Sümerbank", 30), ("Etibank", 30),
    ("Ankara Üniversitesi Dil ve Tarih-Coğrafya Fakültesi", 60, "DTCF"), ("Gazi Eğitim Enstitüsü", 60, "Gazi Orta Muallim Mektebi"),
    ("Atatürk Orman Çiftliği", 60, "AOÇ"), ("Devlet Konservatuvarı", 60, "Ankara Devlet Konservatuvarı"), ("Himaye-i Etfal Cemiyeti", 85, "Çocuk Esirgeme Kurumu"),
    ("Cumhuriyet Halk Fırkası", 30, "CHP"), ("Türkiye Büyük Millet Meclisi", 10, "TBMM"), ("Ziraat Bankası", 30), ("İstanbul Üniversitesi", 60),
    ("Türk Maarif Cemiyeti", 85), ("Musiki Muallim Mektebi", 85), ("Türkiye Emlak Kredi Bankası", 85, "Emlak Bankası"),
    ("Yüksek Ziraat Enstitüsü", 100),
], v=[["kurum", "banka", "üniversite", "ajans", "parti", "fırka", "enstitü", "fakülte", "çiftlik", "halkevi", "konservatuvar", "cemiyet", "dernek", "kuruluş"],
      ["atatürk", "192", "193", "türkiye", "cumhuriyet"]])

istek("ataturk-unvan", "Mustafa Kemal'in taşıdığı bir rütbe ya da unvan söyle", "Atatürk", [
    ("Gazi", 10), ("Mareşal", 10, "Müşir"), ("Başkomutan", 10), ("Atatürk", 10), ("Paşa", 30), ("Kurmay Yüzbaşı", 30, "Yüzbaşı"),
    ("Binbaşı", 30), ("Yarbay", 30), ("Albay", 30), ("Tuğgeneral", 60, "Mirliva"), ("Korgeneral", 60, "Ferik"), ("Kolağası", 100),
    ("TBMM Başkanı", 60, "Meclis Başkanı"), ("Cumhurbaşkanı", 10), ("Ebedî Şef", 85, "Ebedi Şef")
])

istek("kurulus-yer", "Osmanlı'nın kuruluş yıllarıyla (1299-1362) ilgili bir yer söyle", "Osmanlı", [
    ("Söğüt", 10), ("Bursa", 10, "Bursa'nın Fethi"), ("Bilecik", 10), ("İznik", 30), ("İzmit", 30, "Nikomedia"), ("Karacahisar", 30),
    ("Domaniç", 30), ("Yenişehir", 60), ("İnegöl", 60), ("Koyunhisar", 60, "Bafeus", "Bapheus Savaşı"), ("Ertuğrul Gazi Türbesi", 60),
    ("Palekanon", 85, "Pelekanon", "Maltepe Savaşı"), ("Edirne", 30), ("Gelibolu", 60, "Çimpe Kalesi", "Çimpe"), ("Karesi", 60),
    ("Mudanya", 85), ("Ankara", 85), ("Sırpsındığı", 60, "Sırpsındığı Savaşı"), ("Dimetoka", 85), ("Kulaca Hisar", 100, "Kulacahisar"),
])

istek("dunya-antlasma", "Dünya tarihinden önemli bir antlaşma söyle (Osmanlı'nın taraf olmadığı)", "Dünya Tarihi", [
    ("Versay Antlaşması", 10, "Versay", "Versailles"), ("Vestfalya Barışı", 10, "Vestfalya", "Westphalia"), ("Magna Carta", 30),
    ("Tordesillas Antlaşması", 30, "Tordesillas"), ("Brest-Litovsk Antlaşması", 30, "Brest-Litovsk"), ("Maastricht Antlaşması", 30, "Maastricht"),
    ("Roma Antlaşması", 30), ("Utrecht Antlaşması", 60, "Utrecht"), ("Münih Anlaşması", 30, "Münih"), ("Molotov-Ribbentrop Paktı", 30, "Molotov-Ribbentrop"),
    ("Augsburg Barışı", 60, "Augsburg"), ("Verdun Antlaşması", 60, "Verdun"), ("Nankin Antlaşması", 60, "Nanking"), ("Portsmouth Antlaşması", 60, "Portsmouth"),
    ("Saint-Germain Antlaşması", 60, "Saint-Germain"), ("Trianon Antlaşması", 60, "Trianon"), ("Neuilly Antlaşması", 60, "Neuilly"),
    ("Pireneler Antlaşması", 85, "Pireneler"), ("Nerçinsk Antlaşması", 85, "Nerçinsk"), ("Shimonoseki Antlaşması", 85, "Shimonoseki"),
    ("Gent Antlaşması", 85, "Ghent"), ("Rapallo Antlaşması", 85, "Rapallo"), ("Kellogg-Briand Paktı", 85, "Kellogg-Briand"),
    ("Kadeş Antlaşması", 30), ("Nystad Antlaşması", 100, "Nystad"),
], [("Lozan Antlaşması", "Lozan'da Türkiye taraftı (Osmanlı'nın devamı sayılır)."), ("Sevr Antlaşması", "Sevr'i Osmanlı imzaladı."),
    ("Karlofça Antlaşması", "Karlofça'yı Osmanlı imzaladı.")],
   v=[["antlaşma", "anlaşma", "barış", "pakt", "sözleşme"]])

istek("seyyah", "Türk ya da İslam dünyasından bir seyyah (gezgin) ya da coğrafyacı söyle", "Kültür Tarihi", [
    ("Evliya Çelebi", 10), ("İbn Battuta", 10, "İbni Battuta"), ("Piri Reis", 10), ("Kâtip Çelebi", 30, "Katip Çelebi"), ("Seydi Ali Reis", 30),
    ("İbn Fadlan", 30, "İbni Fadlan"), ("İdrisi", 30, "El-İdrisi"), ("Mesudi", 60, "El-Mesudi"), ("Kaşgarlı Mahmud", 60, "Kâşgarlı Mahmud"),
    ("Ahmed bin Mâcid", 60, "İbn Mâcid"), ("İbn Havkal", 85), ("İstahri", 85, "El-İstahri"), ("Yakut el-Hamevi", 85, "Yakut"),
    ("Mehmed Âşık", 85, "Mehmed Aşık"), ("Ebubekir Ratib Efendi", 85), ("İbn Cübeyr", 100, "İbni Cübeyr"),
], v=[["seyyah", "gezgin", "coğrafyacı", "kâşif", "kaşif", "denizci", "seyahatname", "haritacı"],
      ["türk", "osmanlı", "arap", "islam", "müslüman", "fas", "endülüs", "fars"]])

istek("halk-hikaye", "Bir Türk halk hikâyesi, masalı ya da masal kahramanı söyle", "Kültür Tarihi", [
    ("Keloğlan", 10), ("Nasreddin Hoca", 10), ("Kerem ile Aslı", 10), ("Ferhat ile Şirin", 10), ("Leyla ile Mecnun", 10),
    ("Köroğlu", 30), ("Tahir ile Zühre", 30), ("Arzu ile Kamber", 30), ("Âşık Garip", 30, "Aşık Garip"), ("Yusuf ile Züleyha", 30),
    ("Battal Gazi", 30, "Battalname"), ("Danişmendname", 60), ("Hz. Ali Cenkleri", 85), ("Şah İsmail hikâyesi", 85, "Şah İsmail ile Gülizar"),
    ("Âşık Kerem", 30), ("Emrah ile Selvihan", 85), ("Kirmanşah", 85), ("Hurşit ile Mahmihri", 100),
], v=[["halk hikâye", "halk hikaye", "masal", "destan", "mesnevi", "efsane", "hikâye", "hikaye", "fıkra"]])

istek("mutfak", "Osmanlı ya da geleneksel Türk mutfağından bir yemek, tatlı ya da içecek söyle", "Kültür Tarihi", [
    ("Baklava", 10), ("Lokum", 10, "Türk lokumu"), ("Türk kahvesi", 10, "Kahve"), ("Kebap", 10), ("Döner", 10), ("Aşure", 10),
    ("Mantı", 30), ("Güllaç", 30), ("Keşkek", 30), ("Hünkâr beğendi", 30, "Hünkar beğendi"), ("Sütlaç", 30), ("İmam bayıldı", 30),
    ("Dolma", 30), ("Sarma", 30), ("Pilav", 30), ("Boza", 30), ("Şerbet", 30), ("Helva", 30), ("Zerde", 60), ("Pastırma", 60),
    ("Kaymak", 60), ("Ayran", 30), ("Tavuk göğsü", 60), ("Kazandibi", 60), ("Lahmacun", 30), ("Mutancana", 85), ("Etli ekmek", 60),
    ("Kuzu tandır", 60), ("Revani", 60), ("Hoşaf", 60), ("Herise", 85), ("Perde pilavı", 85), ("Kuru köfte", 85), ("Ekşili köfte", 85),
    ("Mahmudiye", 100),
], v=[["yemek", "tatlı", "mutfak", "içecek", "hamur", "pilav", "çorba", "kebap", "köfte", "meze", "şerbet"], ["türk", "osmanlı", "anadolu"]])

istek("selcuklu-vezir", "Bir Selçuklu veziri ya da devlet adamı söyle", "Türk-İslam", [
    ("Nizamülmülk", 10, "Nizam-ül Mülk"), ("Celaleddin Karatay", 30, "Karatay"), ("Sahip Ata Fahreddin Ali", 30, "Sahip Ata"),
    ("Sadeddin Köpek", 30, "Köpek"), ("Muineddin Pervane", 30, "Pervane"), ("Amidülmülk Kündüri", 60, "Kündüri"), ("Tacülmülk", 85),
    ("Şemseddin İsfahani", 85), ("Ziyaeddin Kara Arslan", 85), ("Emir Çavlı", 85), ("Fahreddin Behramşah", 100),
], v=[["selçuklu"], ["vezir", "devlet adam", "atabey", "emir", "naib", "pervane", "bürokrat"]])

istek("cumhuriyet-olay2", "Türkiye'de 1946-2000 arasında yaşanmış önemli bir olay söyle", "Cumhuriyet Tarihi", [
    ("Çok partili hayata geçiş", 10, "Çok partili sistem", "1946 seçimleri"), ("NATO üyeliği", 10, "NATO'ya giriş"), ("Kıbrıs Barış Harekâtı", 10, "Kıbrıs Harekâtı", "1974 Kıbrıs"),
    ("Kore Savaşı", 10, "Kore'ye asker gönderilmesi"), ("27 Mayıs Darbesi", 30, "27 Mayıs", "1960 darbesi"), ("12 Eylül Darbesi", 30, "12 Eylül", "1980 darbesi"),
    ("12 Mart Muhtırası", 30, "12 Mart"), ("1950 seçimleri", 30, "Demokrat Parti iktidarı"), ("Boğaziçi Köprüsü'nün açılışı", 30, "Boğaziçi Köprüsü"),
    ("1999 Marmara Depremi", 10, "17 Ağustos Depremi", "Gölcük depremi"), ("Gümrük Birliği", 30, "Avrupa Gümrük Birliği"), ("24 Ocak Kararları", 60),
    ("6-7 Eylül Olayları", 60), ("1961 Anayasası", 30), ("1982 Anayasası", 30), ("Keban Barajı", 60), ("Atatürk Barajı", 60), ("Fatih Sultan Mehmet Köprüsü", 60),
    ("Köy Enstitülerinin kapatılması", 85), ("Varlık Vergisi", 60), ("Avrupa Konseyi üyeliği", 85), ("Yassıada duruşmaları", 100),
], v=[["türkiye", "türk"], ["19[4-9]\\d", "olay", "harekât", "darbe", "muhtıra", "deprem", "seçim", "köprü", "baraj", "anayasa", "kanun"]])

istek("carsi", "Türkiye'den tarihî bir çarşı ya da bedesten söyle", "Türkiye'de Tarih", [
    ("Kapalıçarşı", 10, "Kapalı Çarşı", "Büyük Çarşı"), ("Mısır Çarşısı", 10, "Mısır Çarşısı (İstanbul)"), ("Kemeraltı", 10, "Kemeraltı Çarşısı"),
    ("Arasta Çarşısı", 30, "Arasta"), ("Bursa Kapalıçarşı", 30), ("Ali Paşa Çarşısı", 30), ("Selimiye Arastası", 60, "Kavaflar Arastası"),
    ("Safranbolu Arastası", 60, "Yemeniciler Arastası"), ("Kayseri Kapalıçarşı", 60), ("Zincirli Bedesten", 60, "Gaziantep Zincirli Bedesten"),
    ("Şanlıurfa Kapalı Çarşı", 60, "Urfa Kapalıçarşı", "Sipahi Pazarı"), ("Bakırcılar Çarşısı", 60), ("Tire Bedesteni", 85, "Tire Bedesten"),
    ("Sandal Bedesteni", 85), ("Mardin Çarşısı", 85), ("Amasya Taşhan", 85), ("Merzifon Bedesteni", 100, "Kara Mustafa Paşa Bedesteni"),
], v=[["çarşı", "bedesten", "arasta", "pazar"]])

istek("dunya-kadin", "Dünya tarihinden ünlü bir kadın söyle (Türk olmayan)", "Dünya Tarihi", [
    ("Kleopatra", 10, "VII. Kleopatra"), ("Jeanne d'Arc", 10, "Jan Dark", "Joan of Arc"), ("Marie Curie", 10, "Madam Curie"), ("I. Elizabeth", 10),
    ("Kraliçe Victoria", 10, "Victoria"), ("II. Katerina", 30, "Büyük Katerina"), ("Florence Nightingale", 30), ("Rosa Parks", 30), ("Frida Kahlo", 30),
    ("Anne Frank", 30), ("Hypatia", 30), ("Nefertiti", 30), ("Ada Lovelace", 30), ("Indira Gandhi", 30), ("Rahibe Teresa", 30, "Mother Teresa"),
    ("Maria Theresia", 60, "Maria Theresa"), ("Harriet Tubman", 60), ("Amelia Earhart", 60), ("Valentina Tereşkova", 60, "Tereşkova"),
    ("Hatşepsut", 60, "Hatshepsut"), ("Zenobia", 60), ("Theodora", 60), ("Wu Zetian", 60), ("Boudica", 85, "Boudicca"), ("Sappho", 85, "Safo"),
    ("Helen Keller", 60), ("Eva Perón", 60, "Evita"), ("Benazir Butto", 60, "Benazir Bhutto"), ("Lise Meitner", 85), ("Emmeline Pankhurst", 85),
    ("Rani Lakshmibai", 85, "Jhansi Rani"), ("Olympe de Gouges", 100),
], [("Hürrem Sultan", "Hürrem Sultan Osmanlı tarihine aittir; istek Türk olmayan bir kadın istiyor.", "Hürrem"),
    ("Halide Edib", "Halide Edib bir Türk yazarıdır.")],
   v=[["kadın", "kraliçe", "imparatoriçe", "prenses", "azize", "rahibe", "firavun"]])

istek("hindistan", "Hindistan tarihinden bir kişi, devlet ya da yapı söyle", "Dünya Tarihi", [
    ("Mahatma Gandhi", 10, "Gandhi"), ("Tac Mahal", 10, "Taj Mahal"), ("Jawaharlal Nehru", 30, "Nehru"), ("Ashoka", 30, "Aşoka"),
    ("Babür İmparatorluğu", 30, "Babür"), ("Maurya İmparatorluğu", 30, "Maurya"), ("Gupta İmparatorluğu", 60, "Gupta"), ("Delhi Sultanlığı", 30),
    ("Indira Gandhi", 30), ("Chandragupta Maurya", 60, "Chandragupta"), ("Kutub Minar", 60, "Kutub Minare"), ("İndus Uygarlığı", 30, "Harappa", "İndus"),
    ("Tipu Sultan", 60), ("Shivaji", 85), ("Subhas Chandra Bose", 85), ("Ajanta Mağaraları", 85, "Ajanta"), ("Vijayanagara İmparatorluğu", 85, "Vijayanagara"),
    ("Chola Hanedanı", 85, "Chola"), ("Raziye Sultan", 85, "Razia Sultan"), ("Kutbeddin Aybek", 60), ("Rabindranath Tagore", 60, "Tagore"),
    ("Harşa", 100, "Harsha"),
], v=[["hindistan", "hint", "babür", "maurya", "gupta", "delhi", "bengal"]])

istek("yeni-devlet", "Osmanlı'nın dağılmasından sonra Orta Doğu ve Kafkasya'da kurulan bir devlet ya da manda yönetimi söyle (1918-1932)", "Dünya Tarihi", [
    ("Türkiye Cumhuriyeti", 10, "Türkiye"), ("Irak Krallığı", 10, "Irak"), ("Suriye", 10, "Fransız Suriye Mandası", "Suriye Mandası"),
    ("Lübnan", 30, "Büyük Lübnan"), ("Ürdün", 30, "Maveraürdün", "Maveraürdün Emirliği"), ("Suudi Arabistan", 30), ("Hicaz Krallığı", 60, "Hicaz"),
    ("Necd Sultanlığı", 60, "Necd"), ("Filistin Manda Yönetimi", 60, "Filistin Mandası", "İngiliz Filistin Mandası"), ("Yemen Mütevekkilî Krallığı", 60, "Yemen"),
    ("Mısır Krallığı", 60, "Mısır"), ("Azerbaycan Demokratik Cumhuriyeti", 60, "Azerbaycan"), ("Gürcistan Demokratik Cumhuriyeti", 85, "Gürcistan"),
    ("Ermenistan Demokratik Cumhuriyeti", 85, "Ermenistan"), ("Asir Emirliği", 100, "Asir"),
], [("İsrail", "İsrail 1948'de kuruldu; istek 1918-1932 dönemini soruyor.")])

istek("hali", "Bir Türk halısı ya da kilimi türü (yöresi) söyle", "Kültür Tarihi", [
    ("Hereke halısı", 10, "Hereke"), ("Uşak halısı", 10, "Uşak"), ("Kayseri halısı", 30, "Kayseri"), ("Milas halısı", 30, "Milas"),
    ("Konya halısı", 30, "Konya", "Lâdik halısı", "Ladik"), ("Gördes halısı", 60, "Gördes"), ("Kula halısı", 60, "Kula"), ("Bergama halısı", 60, "Bergama"),
    ("Döşemealtı halısı", 60, "Döşemealtı"), ("Yağcıbedir halısı", 60, "Yağcıbedir"), ("Kars halısı", 60, "Kars"), ("Sivas halısı", 60, "Sivas"),
    ("Isparta halısı", 60, "Isparta"), ("Bünyan halısı", 60, "Bünyan"), ("Ezine halısı", 85, "Ezine"), ("Holbein halısı", 85, "Holbein"),
    ("Lotto halısı", 85, "Lotto"), ("Selçuklu halıları", 60, "Selçuklu halısı"), ("Konya Selçuklu halıları", 85), ("Kilim", 30), ("Cicim", 60),
    ("Zili", 85), ("Sumak", 85), ("Pazırık halısı", 100, "Pazırık"),
], v=[["halı", "kilim", "dokuma", "cicim"]])

istek("komsu", "Türkiye'nin kara sınırı olan bir komşusunu söyle", "Türkiye", [
    ("Yunanistan", 10), ("Bulgaristan", 10), ("Gürcistan", 10), ("Suriye", 10), ("İran", 10), ("Irak", 30), ("Ermenistan", 30),
    ("Azerbaycan", 100, "Nahçıvan"),
], [("Kıbrıs", "Kıbrıs bir adadır; Türkiye ile kara sınırı yoktur.", "KKTC"), ("Rusya", "Rusya ile deniz (Karadeniz) komşusuyuz; kara sınırımız yok.")])

istek("kutuphane-dunya", "Tarihte ünlü bir kütüphane, okul ya da bilim merkezi söyle (Türkiye dışı ya da antik)", "Bilim Tarihi", [
    ("İskenderiye Kütüphanesi", 10, "İskenderiye"), ("Beytülhikme", 10, "Beyt'ül Hikme", "Bilgelik Evi"), ("Akademia", 30, "Platon'un Akademisi"),
    ("Bergama Kütüphanesi", 30), ("Celsus Kütüphanesi", 30), ("Nizamiye Medreseleri", 30, "Nizamiye"), ("Ezher Üniversitesi", 30, "El-Ezher"),
    ("Oxford Üniversitesi", 30, "Oxford"), ("Bologna Üniversitesi", 60, "Bologna"), ("Sorbonne", 60, "Paris Üniversitesi"),
    ("Karaviyyin Üniversitesi", 60, "Karaviyyin"), ("Lykeion", 60, "Likeion"), ("Asurbanipal Kütüphanesi", 60, "Ninova Kütüphanesi"),
    ("Cündişapur", 85, "Gundişapur"), ("Nalanda", 85), ("Taksila", 85), ("Semerkant Rasathanesi", 60, "Uluğ Bey Rasathanesi"),
    ("Meraga Rasathanesi", 85), ("Kurtuba Kütüphanesi", 85), ("Musaion", 100, "Museion"),
], v=[["kütüphane", "akademi", "medrese", "üniversite", "okul", "rasathane", "gözlemevi", "bilim merkezi"]])

istek("feodal", "Avrupa Orta Çağı'ndan bir kavram, kurum ya da olay söyle", "Dünya Tarihi", [
    ("Feodalite", 10, "Feodalizm"), ("Şövalye", 10), ("Haçlı Seferleri", 10, "Haçlı"), ("Serf", 30, "Serflik"), ("Senyör", 30), ("Vasal", 30, "Vassal"),
    ("Engizisyon", 30), ("Magna Carta", 30), ("Kara Veba", 30, "Kara Ölüm"), ("Yüz Yıl Savaşları", 30, "Yüzyıl Savaşları"), ("Lonca", 60),
    ("Skolastik", 60, "Skolastisizm"), ("Derebeyi", 30), ("Manastır", 60), ("Aforoz", 60), ("Kutsal Roma İmparatorluğu", 30), ("Endülüjans", 85, "Endüljans"),
    ("Büyük Schisma", 85, "Büyük Ayrılık", "1054 Ayrılığı"), ("Hansa Birliği", 85, "Hansa"), ("Güller Savaşı", 85), ("Jakerie", 100, "Jacquerie"),
],
   v=[["orta çağ", "ortaçağ", "feodal", "avrupa"]])

istek("turk-dunyasi", "Türk dünyasından (Anadolu dışı) ünlü bir kişi söyle", "Türk Dünyası", [
    ("Oğuz Kağan", 10), ("Alp Er Tunga", 10), ("Manas", 10), ("İsmail Gaspıralı", 30, "Gaspıralı İsmail"), ("Ali Şir Nevai", 30, "Nevai"),
    ("Cengiz Aytmatov", 10, "Aytmatov"), ("Abay Kunanbayev", 30, "Abay"), ("Zeki Velidi Togan", 30, "Zeki Velidi"), ("Mustafa Çokay", 60, "Çokay"),
    ("Ahmet Baytursun", 60, "Baytursunov"), ("Mehmet Emin Resulzade", 30, "Resulzade"), ("Fuzuli", 30), ("Nesimi", 60, "İmadeddin Nesimi"),
    ("Mahtumkulu", 30, "Mahdumkulu"), ("Abdullah Tukay", 60, "Tukay"), ("Musa Celil", 60), ("Yusuf Akçura", 60), ("Ahmet Ağaoğlu", 60),
    ("Üzeyir Hacıbeyli", 60, "Üzeyir Hacıbeyov"), ("Cafer Cabbarlı", 85), ("Kaşgarlı Mahmud", 30), ("Babür Şah", 30, "Babür"),
    ("Mağcan Cumabay", 85, "Magjan Jumabayev"), ("Bahtiyar Vahapzade", 60), ("Şehriyar", 60, "Muhammed Hüseyin Şehriyar"), ("Alihan Bökeyhan", 100, "Bökeyhanov"),
], v=[["türk", "kazak", "kırgız", "özbek", "tatar", "azerbaycan", "türkmen", "uygur", "başkurt", "çağatay", "kırım"]])
