# -*- coding: utf-8 -*-
"""Tarih Kazısı oyunu: data/kazi.json üretir.

Her istek ("Bir Osmanlı padişahı söyle") için kabul edilen cevaplar ve puanları:
  10  Toprak        herkesin ilk aklına gelen cevap
  30  Çanak çömlek  bilinen ama ilk akla gelmeyen
  60  Sikke         az kişinin hatırladığı
  85  Mozaik        uzman bilgisi
  100 Hazine        her isteğin tek, özel cevabı
"y" (yanlış) listesi: sık yapılan hatalar; 0 puan alır ama oyuncuya kısa bir açıklama gösterilir.
Cevap karşılaştırması sitede yapılır: büyük/küçük harf, Türkçe karakter, Roma rakamı ("II." = "2."),
"Sultan/Paşa/Savaşı/Devleti" gibi ekler ve tek harflik yazım hataları tolere edilir.

Çalıştırma: python3 tools/kazi_uret.py
"""
import json, os

ISTEK = []


def istek(id_, soru, konu, cevaplar, yanlis=()):
    hazine = [c for c in cevaplar if c[1] == 100]
    assert len(hazine) == 1, (id_, "tam bir hazine olmalı")
    ISTEK.append({"id": id_, "s": soru, "k": konu,
                  "c": [{"a": c[0], "p": c[1], "e": list(c[2:])} for c in cevaplar],
                  "y": [{"a": y[0], "n": y[1], "e": list(y[2:])} for y in yanlis]})


istek("padisah", "Bir Osmanlı padişahı söyle", "Osmanlı", [
    ("Osman Gazi", 30, "I. Osman", "Osman Bey", "Osman"),
    ("Orhan Gazi", 30, "Orhan Bey", "Orhan"),
    ("I. Murad", 60, "Hüdavendigar", "Murad Hüdavendigar"),
    ("Yıldırım Bayezid", 30, "I. Bayezid", "Yıldırım"),
    ("Çelebi Mehmed", 60, "I. Mehmed"),
    ("II. Murad", 30),
    ("Fatih Sultan Mehmed", 10, "II. Mehmed", "Fatih", "Mehmed"),
    ("II. Bayezid", 30, "Bayezid-i Veli"),
    ("Yavuz Sultan Selim", 10, "I. Selim", "Yavuz", "Selim"),
    ("Kanuni Sultan Süleyman", 10, "I. Süleyman", "Kanuni", "Muhteşem Süleyman", "Süleyman"),
    ("II. Selim", 60, "Sarı Selim"),
    ("III. Murad", 60),
    ("III. Mehmed", 60),
    ("I. Ahmed", 60, "Ahmed"),
    ("I. Mustafa", 85),
    ("Genç Osman", 60, "II. Osman"),
    ("IV. Murad", 30, "Bağdat Fatihi"),
    ("Sultan İbrahim", 60, "İbrahim", "Deli İbrahim"),
    ("IV. Mehmed", 60, "Avcı Mehmed"),
    ("II. Süleyman", 85),
    ("II. Ahmed", 85),
    ("II. Mustafa", 85),
    ("III. Ahmed", 60),
    ("I. Mahmud", 85),
    ("III. Osman", 100),
    ("III. Mustafa", 85),
    ("I. Abdülhamid", 85),
    ("III. Selim", 30),
    ("IV. Mustafa", 85),
    ("II. Mahmud", 30, "Mahmud"),
    ("Abdülmecid", 30, "I. Abdülmecid"),
    ("Abdülaziz", 60),
    ("V. Murad", 85),
    ("II. Abdülhamid", 10, "Abdülhamid", "Abdülhamid Han"),
    ("Mehmed Reşad", 60, "V. Mehmed", "Reşad"),
    ("Vahdettin", 30, "VI. Mehmed", "Mehmed Vahdettin", "Vahideddin"),
], [("Ertuğrul Gazi", "Ertuğrul Gazi, Osman Gazi'nin babasıdır; padişah değil, Kayı boyunun beyiydi.", "Ertuğrul"),
    ("Cem Sultan", "Cem Sultan, II. Bayezid'le taht kavgası yaptı ama hiç padişah olmadı.", "Cem"),
    ("Abdülmecid Efendi", "Abdülmecid Efendi (II. Abdülmecid) yalnızca halifeydi; saltanat 1922'de kaldırılmıştı.", "II. Abdülmecid")])

istek("selcuklu", "Bir Selçuklu sultanı söyle (Büyük ya da Anadolu Selçuklu)", "Selçuklu", [
    ("Tuğrul Bey", 10, "Tuğrul"),
    ("Çağrı Bey", 30, "Çağrı"),
    ("Alparslan", 10, "Alp Arslan"),
    ("Melikşah", 10, "Melik Şah"),
    ("Berkyaruk", 60),
    ("Muhammed Tapar", 100, "Tapar"),
    ("Sultan Sencer", 60, "Sencer", "Sancar"),
    ("Kutalmışoğlu Süleyman Şah", 30, "I. Süleyman Şah", "Süleyman Şah", "Kutalmışoğlu Süleyman"),
    ("I. Kılıç Arslan", 60),
    ("II. Kılıç Arslan", 30, "Kılıç Arslan", "Kılıçarslan"),
    ("I. Mesud", 60, "Mesud"),
    ("I. Gıyaseddin Keyhüsrev", 60, "Keyhüsrev", "Gıyaseddin Keyhüsrev", "I. Keyhüsrev"),
    ("I. İzzeddin Keykavus", 60, "Keykavus", "İzzeddin Keykavus", "I. Keykavus"),
    ("I. Alaeddin Keykubad", 10, "Alaeddin Keykubad", "Keykubad", "I. Keykubad", "Alaaddin Keykubat"),
    ("II. Gıyaseddin Keyhüsrev", 60, "II. Keyhüsrev"),
    ("II. İzzeddin Keykavus", 85, "II. Keykavus"),
    ("IV. Kılıç Arslan", 85),
    ("II. Rükneddin Süleyman Şah", 85, "Rükneddin Süleyman Şah", "II. Süleyman Şah"),
    ("III. Gıyaseddin Keyhüsrev", 85, "III. Keyhüsrev"),
    ("II. Mesud", 85),
], [("Osman Gazi", "Osman Gazi Selçuklu sultanı değil, Osmanlı Beyliği'nin kurucusudur.", "Osman")])

istek("anadolu-uygarlik", "Antik Anadolu'da yaşamış bir uygarlık ya da krallık söyle", "Antik Çağ", [
    ("Hititler", 10, "Hitit", "Etiler", "Eti"),
    ("Frigler", 10, "Frig", "Frigya", "Firigya"),
    ("Lidyalılar", 10, "Lidya"),
    ("Urartular", 10, "Urartu"),
    ("İyonlar", 30, "İyon", "İyonya", "Ionia"),
    ("Likyalılar", 30, "Likya"),
    ("Truvalılar", 30, "Troya", "Truva", "Troyalılar"),
    ("Karyalılar", 60, "Karya"),
    ("Luviler", 60, "Luvi"),
    ("Hattiler", 60, "Hatti"),
    ("Asurlular", 60, "Asur", "Asur Ticaret Kolonileri"),
    ("Galatlar", 60, "Galat", "Galatya"),
    ("Bergama Krallığı", 60, "Pergamon", "Bergama"),
    ("Pontus Krallığı", 60, "Pontus"),
    ("Kapadokya Krallığı", 60, "Kapadokya"),
    ("Kimmerler", 85, "Kimmer"),
    ("Misyalılar", 85, "Misya", "Mysia"),
    ("Pisidyalılar", 85, "Pisidya"),
    ("Bitinya Krallığı", 85, "Bitinya", "Bithynia"),
    ("Kommagene Krallığı", 85, "Kommagene"),
    ("Arzava", 85, "Arzava Krallığı"),
    ("Kizzuwatna", 100, "Kizuvatna", "Kizzuvatna"),
], [("Sümerler", "Sümerler Mezopotamya'da yaşadı, Anadolu'da değil.", "Sümer"),
    ("Mısırlılar", "Mısır uygarlığı Nil kıyısında gelişti, Anadolu'da değil.", "Mısır")])

istek("kurtulus-muharebe", "Kurtuluş Savaşı'ndan bir muharebe ya da cephe söyle", "Kurtuluş Savaşı", [
    ("Sakarya Meydan Muharebesi", 10, "Sakarya"),
    ("Büyük Taarruz", 10, "Başkomutan Meydan Muharebesi", "Dumlupınar", "Başkomutanlık Meydan Muharebesi"),
    ("I. İnönü Muharebesi", 10, "I. İnönü", "Birinci İnönü"),
    ("II. İnönü Muharebesi", 10, "II. İnönü", "İkinci İnönü", "İnönü"),
    ("Batı Cephesi", 10, "Batı"),
    ("Doğu Cephesi", 30, "Doğu", "Ermeni Cephesi"),
    ("Güney Cephesi", 30, "Güney"),
    ("Maraş Savunması", 30, "Kahramanmaraş", "Maraş"),
    ("Antep Savunması", 30, "Gaziantep", "Antep"),
    ("Urfa Savunması", 60, "Şanlıurfa", "Urfa"),
    ("Kütahya-Eskişehir Muharebeleri", 60, "Kütahya Eskişehir", "Eskişehir", "Kütahya"),
    ("Kars'ın Alınması", 60, "Kars", "Sarıkamış Kars Harekâtı"),
    ("Aslıhanlar Muharebesi", 85, "Aslıhanlar"),
    ("Gediz Taarruzu", 100, "Gediz"),
], [("Çanakkale", "Çanakkale Savaşları 1. Dünya Savaşı'ndaydı (1915), Kurtuluş Savaşı'ndan önce.", "Çanakkale Savaşı"),
    ("Sarıkamış", "Sarıkamış Harekâtı 1. Dünya Savaşı'ndaydı (1914-1915).", "Sarıkamış Harekatı")])

istek("sinan", "Mimar Sinan'ın bir eserini söyle", "Mimarlık", [
    ("Süleymaniye Camii", 10, "Süleymaniye", "Süleymaniye Külliyesi"),
    ("Selimiye Camii", 10, "Selimiye", "Selimiye Külliyesi"),
    ("Şehzade Camii", 30, "Şehzade", "Şehzadebaşı Camii"),
    ("Mihrimah Sultan Camii", 60, "Mihrimah", "Mihrimah Camii"),
    ("Rüstem Paşa Camii", 60, "Rüstem Paşa"),
    ("Kanuni Sultan Süleyman Türbesi", 60, "Kanuni Türbesi"),
    ("Haseki Hürrem Sultan Hamamı", 60, "Hürrem Sultan Hamamı", "Ayasofya Hürrem Sultan Hamamı"),
    ("Sokollu Mehmed Paşa Camii", 85, "Sokollu Camii", "Sokollu Mehmet Paşa Camii"),
    ("Kılıç Ali Paşa Camii", 85, "Kılıç Ali Paşa"),
    ("Atik Valide Camii", 85, "Atik Valide"),
    ("Cenabi Ahmed Paşa Camii", 85, "Cenabi Ahmet Paşa", "Cenabi Ahmed Paşa"),
    ("Büyükçekmece Köprüsü", 85, "Kanuni Sultan Süleyman Köprüsü", "Büyükçekmece"),
    ("Drina Köprüsü", 85, "Sokollu Mehmed Paşa Köprüsü", "Vişegrad Köprüsü"),
    ("Sokollu Külliyesi (Lüleburgaz)", 85, "Lüleburgaz Sokollu Külliyesi"),
    ("Mağlova Kemeri", 100, "Mağlova Su Kemeri", "Mağlova"),
], [("Mostar Köprüsü", "Mostar Köprüsü'nü Mimar Hayreddin yaptı (1566), Mimar Sinan değil.", "Mostar"),
    ("Sultanahmet Camii", "Sultanahmet Camii'nin mimarı Sinan'ın öğrencisi Sedefkâr Mehmed Ağa'dır.", "Sultanahmet", "Mavi Cami"),
    ("Ayasofya", "Ayasofya Bizans döneminde (537) yapıldı; Mimar Sinan ona yalnızca payanda ve minareler ekledi.")])

istek("turk-islam", "İslamiyet'i kabul etmiş bir Türk devleti söyle", "Türk-İslam Devletleri", [
    ("Büyük Selçuklu Devleti", 10, "Selçuklu", "Büyük Selçuklu", "Selçuklular"),
    ("Osmanlı Devleti", 10, "Osmanlı", "Osmanlı İmparatorluğu"),
    ("Anadolu Selçuklu Devleti", 10, "Anadolu Selçuklu", "Türkiye Selçuklu"),
    ("Karahanlılar", 30, "Karahanlı"),
    ("Gazneliler", 30, "Gazne", "Gazneli"),
    ("Babür İmparatorluğu", 30, "Babür", "Babürlüler"),
    ("Timurlular", 30, "Timur İmparatorluğu", "Timurlu"),
    ("Harzemşahlar", 60, "Harzemşah", "Harezmşahlar"),
    ("Memlükler", 60, "Memlük", "Memlük Devleti", "Kölemenler"),
    ("Altın Orda Devleti", 60, "Altın Orda"),
    ("Akkoyunlular", 60, "Akkoyunlu"),
    ("Karakoyunlular", 60, "Karakoyunlu"),
    ("Kırım Hanlığı", 60, "Kırım"),
    ("Safeviler", 60, "Safevi"),
    ("Kazan Hanlığı", 85, "Kazan"),
    ("Delhi Türk Sultanlığı", 85, "Delhi Sultanlığı", "Delhi"),
    ("Tolunoğulları", 85, "Tolunoğlu"),
    ("İhşidiler", 100, "İhşidi", "İhşidoğulları"),
], [("Göktürkler", "Göktürkler İslamiyet'ten önceki bir Türk devletidir.", "Göktürk"),
    ("Uygurlar", "Uygurlar İslamiyet'ten önce kurulan bir Türk devletidir.", "Uygur")])

istek("islam-oncesi", "İslamiyet'ten önce kurulmuş bir Türk devleti söyle", "İlk Türk Devletleri", [
    ("Asya Hun Devleti", 10, "Asya Hun", "Büyük Hun", "Hun", "Hunlar"),
    ("Göktürk Devleti", 10, "Göktürk", "Göktürkler", "Kök Türk"),
    ("Uygur Devleti", 10, "Uygur", "Uygurlar"),
    ("Avrupa Hun Devleti", 30, "Avrupa Hun"),
    ("II. Göktürk (Kutluk) Devleti", 30, "Kutluk", "Kutluk Devleti", "II. Göktürk"),
    ("Avarlar", 30, "Avar"),
    ("Hazarlar", 60, "Hazar"),
    ("Kırgızlar", 60, "Kırgız"),
    ("Bulgarlar", 60, "Bulgar", "İtil Bulgar", "Tuna Bulgar"),
    ("Peçenekler", 60, "Peçenek"),
    ("Kumanlar", 60, "Kuman", "Kıpçaklar", "Kıpçak"),
    ("Ak Hunlar", 60, "Ak Hun", "Eftalitler"),
    ("Karluklar", 60, "Karluk"),
    ("Oğuz Yabgu Devleti", 85, "Oğuz Yabgu", "Oğuzlar"),
    ("Sabarlar", 85, "Sabar"),
    ("Tabgaçlar", 85, "Tabgaç"),
    ("Türgişler", 100, "Türgiş"),
], [("Karahanlılar", "Karahanlılar İslamiyet'i kabul eden ilk Türk devletidir.", "Karahanlı")])

istek("kongre", "Kurtuluş Savaşı döneminde toplanmış bir kongre söyle", "Kurtuluş Savaşı", [
    ("Erzurum Kongresi", 10, "Erzurum"),
    ("Sivas Kongresi", 10, "Sivas"),
    ("Balıkesir Kongresi", 30, "Balıkesir"),
    ("Alaşehir Kongresi", 30, "Alaşehir"),
    ("İzmir İktisat Kongresi", 30, "İzmir", "İktisat Kongresi"),
    ("Nazilli Kongresi", 60, "Nazilli"),
    ("Edirne Kongresi", 85, "Edirne", "Trakya Paşaeli Kongresi"),
    ("Kars Kongresi", 85, "Kars"),
    ("Pozantı Kongresi", 100, "Pozantı"),
], [("Lozan", "Lozan bir kongre değil, 1923'teki barış konferansı ve antlaşmasıdır.", "Lozan Konferansı"),
    ("Amasya", "Amasya'da kongre değil, Amasya Genelgesi (1919) ve Amasya Görüşmeleri yapıldı.", "Amasya Genelgesi")])

istek("ataturk-yer", "Mustafa Kemal'in 1911-1922 arasında savaştığı bir yer ya da cephe söyle", "Atatürk", [
    ("Çanakkale", 10, "Çanakkale Cephesi"),
    ("Sakarya", 10),
    ("Dumlupınar", 10, "Büyük Taarruz"),
    ("Anafartalar", 30),
    ("Conkbayırı", 30),
    ("Trablusgarp", 30, "Libya"),
    ("Arıburnu", 60),
    ("Tobruk", 60),
    ("Kafkas Cephesi", 60, "Kafkasya"),
    ("Suriye-Filistin Cephesi", 60, "Suriye", "Filistin", "Suriye Cephesi"),
    ("Muş", 85),
    ("Bitlis", 85),
    ("Halep", 85),
    ("Derne", 100),
])

istek("ww1-devlet", "1. Dünya Savaşı'na katılmış bir devlet söyle", "1. Dünya Savaşı", [
    ("Almanya", 10, "Alman İmparatorluğu"), ("İngiltere", 10, "Birleşik Krallık", "Britanya"),
    ("Fransa", 10), ("Rusya", 10, "Rus İmparatorluğu", "Çarlık Rusyası"), ("Osmanlı Devleti", 10, "Osmanlı"),
    ("Avusturya-Macaristan", 10, "Avusturya Macaristan", "Avusturya"), ("İtalya", 30),
    ("ABD", 30, "Amerika", "Amerika Birleşik Devletleri"), ("Bulgaristan", 30), ("Sırbistan", 30),
    ("Japonya", 60), ("Romanya", 60), ("Yunanistan", 60), ("Belçika", 60),
    ("Portekiz", 85), ("Karadağ", 85), ("Brezilya", 85), ("Çin", 85),
    ("Kanada", 85), ("Avustralya", 85), ("Yeni Zelanda", 85), ("Siyam", 100, "Tayland"),
], [("İspanya", "İspanya 1. Dünya Savaşı'nda tarafsız kaldı."), ("İsviçre", "İsviçre savaşta tarafsız kaldı."),
    ("Türkiye", "Türkiye Cumhuriyeti 1923'te kuruldu; savaşa Osmanlı Devleti katıldı.")])

istek("sadrazam", "Bir Osmanlı sadrazamı (vezir-i azam) söyle", "Osmanlı", [
    ("Sokollu Mehmed Paşa", 10, "Sokollu"),
    ("Pargalı İbrahim Paşa", 10, "Pargalı", "Pargalı İbrahim", "İbrahim Paşa"),
    ("Merzifonlu Kara Mustafa Paşa", 30, "Merzifonlu", "Kara Mustafa Paşa", "Merzifonlu Kara Mustafa"),
    ("Köprülü Mehmed Paşa", 30, "Köprülü", "Köprülü Mehmet Paşa"),
    ("Nevşehirli Damat İbrahim Paşa", 30, "Nevşehirli İbrahim Paşa", "Nevşehirli", "Damat İbrahim Paşa"),
    ("Çandarlı Halil Paşa", 30, "Çandarlı Halil", "Çandarlı"),
    ("Midhat Paşa", 30, "Mithat Paşa"),
    ("Talat Paşa", 30, "Talât Paşa", "Mehmed Talat"),
    ("Köprülüzade Fazıl Ahmed Paşa", 60, "Fazıl Ahmed Paşa", "Fazıl Ahmet Paşa"),
    ("Rüstem Paşa", 60),
    ("Mustafa Reşid Paşa", 60, "Reşid Paşa", "Mustafa Reşit Paşa"),
    ("Said Halim Paşa", 60),
    ("Damat Ferid Paşa", 60, "Damat Ferit Paşa", "Ferid Paşa"),
    ("Alemdar Mustafa Paşa", 60, "Alemdar"),
    ("Baltacı Mehmed Paşa", 60, "Baltacı"),
    ("Âli Paşa", 85, "Mehmed Emin Âli Paşa", "Ali Paşa"),
    ("Fuad Paşa", 85, "Keçecizade Fuad Paşa", "Fuat Paşa"),
    ("Tevfik Paşa", 85, "Ahmed Tevfik Paşa"),
    ("Kuyucu Murad Paşa", 85, "Kuyucu"),
    ("Veli Mahmud Paşa", 85, "Mahmud Paşa", "Mahmut Paşa"),
    ("Gedik Ahmed Paşa", 85, "Gedik Ahmet Paşa"),
    ("Kemankeş Kara Mustafa Paşa", 85, "Kemankeş"),
    ("Koca Ragıp Paşa", 85, "Ragıp Paşa"),
    ("Alaeddin Paşa", 100, "Alaaddin Paşa"),
])

istek("harika", "Antik dünyanın yedi harikasından birini söyle", "Antik Çağ", [
    ("Giza Piramitleri", 10, "Keops Piramidi", "Büyük Piramit", "Mısır Piramitleri", "Piramitler"),
    ("Babil'in Asma Bahçeleri", 10, "Babil Asma Bahçeleri", "Asma Bahçeler"),
    ("Efes Artemis Tapınağı", 30, "Artemis Tapınağı", "Artemis"),
    ("Halikarnas Mozolesi", 30, "Mozole", "Bodrum Mozolesi", "Halikarnassos Mozolesi"),
    ("Rodos Heykeli", 60, "Rodos Kolossos", "Kolossos", "Rodos Devi"),
    ("İskenderiye Feneri", 60, "İskenderiye Deniz Feneri", "Faros"),
    ("Olimpia Zeus Heykeli", 100, "Zeus Heykeli", "Olympia Zeus Heykeli"),
], [("Çin Seddi", "Çin Seddi, antik dünyanın yedi harikası listesinde yer almaz.", "Çin Duvarı"),
    ("Kolezyum", "Roma'daki Kolezyum antik yedi harikadan biri değildir.", "Colosseum"),
    ("Taç Mahal", "Taç Mahal 17. yüzyılda yapıldı; antik harikalardan değildir.", "Tac Mahal")])

istek("unesco", "UNESCO Dünya Mirası Listesi'nde yer alan Türkiye'den bir yer söyle", "Kültürel Miras", [
    ("İstanbul'un Tarihi Alanları", 10, "İstanbul", "Tarihi Yarımada", "Sultanahmet"),
    ("Göreme ve Kapadokya", 10, "Kapadokya", "Göreme"),
    ("Efes", 10, "Efes Antik Kenti"),
    ("Pamukkale-Hierapolis", 10, "Pamukkale", "Hierapolis"),
    ("Göbeklitepe", 10, "Göbekli Tepe"),
    ("Troya", 30, "Truva"),
    ("Safranbolu", 30),
    ("Nemrut Dağı", 30, "Nemrut"),
    ("Hattuşa", 30, "Boğazköy"),
    ("Selimiye Camii", 30, "Selimiye"),
    ("Çatalhöyük", 30),
    ("Bergama", 30, "Pergamon"),
    ("Divriği Ulu Camii ve Darüşşifası", 60, "Divriği", "Divriği Ulu Camii"),
    ("Bursa ve Cumalıkızık", 60, "Bursa", "Cumalıkızık"),
    ("Afrodisias", 60),
    ("Ani", 60, "Ani Ören Yeri", "Ani Harabeleri"),
    ("Diyarbakır Kalesi ve Hevsel Bahçeleri", 60, "Diyarbakır Surları", "Hevsel Bahçeleri", "Diyarbakır"),
    ("Arslantepe", 85, "Aslantepe"),
    ("Anadolu'nun Ahşap Direkli Camileri", 85, "Ahşap Direkli Camiler", "Ahşap Camiler", "Ahşap Hipostil Camiler"),
    ("Gordion", 85),
    ("Xanthos-Letoon", 100, "Ksanthos", "Xanthos", "Letoon"),
], [("Sümela Manastırı", "Sümela Manastırı UNESCO'nun geçici listesinde; asıl listede değil.", "Sümela"),
    ("Ahlat", "Ahlat Selçuklu Mezarlığı UNESCO'nun geçici listesindedir.")])

istek("inkilap", "Atatürk döneminde yapılmış bir inkılap ya da yenilik söyle", "Atatürk İlke ve İnkılapları", [
    ("Harf İnkılabı", 10, "Latin Alfabesi", "Yeni Türk Alfabesi", "Harf Devrimi", "Alfabe"),
    ("Soyadı Kanunu", 10, "Soyadı"),
    ("Şapka Kanunu", 10, "Şapka", "Şapka İnkılabı", "Kılık Kıyafet"),
    ("Saltanatın Kaldırılması", 10, "Saltanat"),
    ("Cumhuriyetin İlanı", 10, "Cumhuriyet"),
    ("Halifeliğin Kaldırılması", 30, "Halifelik", "Hilafetin Kaldırılması", "Hilafet"),
    ("Tevhid-i Tedrisat Kanunu", 30, "Tevhid-i Tedrisat", "Öğretim Birliği"),
    ("Türk Medeni Kanunu", 30, "Medeni Kanun"),
    ("Kadınlara Seçme ve Seçilme Hakkı", 30, "Kadınlara Seçme Hakkı", "Kadın Hakları", "Kadınlara Oy Hakkı"),
    ("Tekke ve Zaviyelerin Kapatılması", 60, "Tekke ve Zaviyeler", "Tekkelerin Kapatılması"),
    ("Ölçü ve Ağırlık Birimlerinin Değiştirilmesi", 60, "Metre", "Ölçü Birimleri", "Ölçüler Kanunu"),
    ("Miladi Takvim", 60, "Takvim"),
    ("Millet Mektepleri", 60, "Millet Mektebi"),
    ("Türk Tarih Kurumu", 60, "Türk Tarih Kurumu'nun Kurulması"),
    ("Türk Dil Kurumu", 60, "Türk Dil Kurumu'nun Kurulması"),
    ("Merkez Bankası", 60, "Merkez Bankası'nın Kurulması"),
    ("Uluslararası Saat", 85, "Saat"),
    ("Hafta Tatilinin Pazara Alınması", 85, "Hafta Sonu Tatili", "Pazar Tatili"),
    ("Lakap ve Unvanların Kaldırılması", 85, "Lakap ve Unvanlar"),
    ("Aşar Vergisinin Kaldırılması", 85, "Aşar"),
    ("Teşvik-i Sanayi Kanunu", 85, "Teşvik-i Sanayi"),
    ("Kabotaj Kanunu", 100, "Kabotaj"),
], [("Tanzimat Fermanı", "Tanzimat Fermanı 1839'da Osmanlı döneminde ilan edildi.", "Tanzimat"),
    ("Kanun-ı Esasi", "Kanun-ı Esasi Osmanlı'nın 1876 anayasasıdır.")])

istek("hacli", "Haçlı seferlerine katılmış bir Avrupalı kral, komutan ya da lider söyle", "Haçlı Seferleri", [
    ("Aslan Yürekli Richard", 10, "Aslan Yürekli", "I. Richard", "Richard"),
    ("Frederick Barbarossa", 10, "Barbarossa", "Friedrich Barbarossa", "I. Frederick"),
    ("Keşiş Pierre", 30, "Pierre l'Ermite", "Peter", "Pierre"),
    ("Hunyadi Yanoş", 30, "Hunyadi", "Yanoş"),
    ("II. Philippe", 30, "Philippe Auguste", "Filip Ogüst", "Philip Augustus"),
    ("IX. Louis", 60, "Saint Louis", "Aziz Louis"),
    ("VII. Louis", 60),
    ("III. Konrad", 60, "Konrad"),
    ("Godfrey de Bouillon", 60, "Godfrey", "Gottfried"),
    ("Baudouin", 60, "Baldwin", "I. Baudouin"),
    ("Ulaslo", 60, "Vladislav", "III. Vladislav"),
    ("Sigismund", 60, "Zigismund", "Sigismund"),
    ("Bohemond", 85, "Bohemund"),
    ("Tankred", 85, "Tancred"),
    ("Toulouse Kontu Raymond", 85, "Raymond", "IV. Raymond"),
    ("II. Frederick", 85, "II. Friedrich"),
    ("Jean de Nevers", 100, "Korkusuz Jean", "Jean sans Peur"),
], [("Selahaddin Eyyubi", "Selahaddin Eyyubi Haçlılara karşı savaştı; Kudüs'ü 1187'de geri aldı.", "Selahaddin")])

istek("denizci", "Bir Türk denizcisi ya da kaptan-ı derya söyle", "Denizcilik", [
    ("Barbaros Hayreddin Paşa", 10, "Barbaros", "Hızır Reis", "Barbaros Hayrettin"),
    ("Piri Reis", 10, "Piri"),
    ("Turgut Reis", 30, "Turgut"),
    ("Oruç Reis", 30, "Oruç"),
    ("Kemal Reis", 60),
    ("Seydi Ali Reis", 60, "Seydi Ali"),
    ("Kılıç Ali Paşa", 60, "Uluç Ali", "Kılıç Ali"),
    ("Piyale Paşa", 60, "Piyale"),
    ("Cezayirli Gazi Hasan Paşa", 60, "Cezayirli Hasan Paşa", "Cezayirli"),
    ("Rauf Orbay", 60, "Hüseyin Rauf"),
    ("Murat Reis", 85),
    ("Salih Reis", 85),
    ("Kurtoğlu Muslihiddin Reis", 85, "Kurtoğlu"),
    ("Çaka Bey", 100, "Çaka"),
], [("Nusret", "Nusret bir kişi değil, 1915'te Çanakkale'ye mayın döken gemidir."),
    ("Yavuz", "Yavuz bir zırhlı gemidir; Yavuz Sultan Selim ise padişahtı.")])

istek("ww2-muharebe", "2. Dünya Savaşı'ndan bir muharebe ya da harekât söyle", "2. Dünya Savaşı", [
    ("Normandiya Çıkarması", 10, "Normandiya", "D-Day", "Overlord"),
    ("Stalingrad Muharebesi", 10, "Stalingrad"),
    ("Pearl Harbor Baskını", 10, "Pearl Harbor"),
    ("Midway Muharebesi", 30, "Midway"),
    ("El Alamein Muharebesi", 30, "El Alamein", "Alamein"),
    ("Kursk Muharebesi", 30, "Kursk"),
    ("Barbarossa Harekâtı", 30, "Barbarossa"),
    ("Dunkirk Tahliyesi", 30, "Dunkirk", "Dunkerque", "Dinamo Harekatı"),
    ("Britanya Muharebesi", 30, "Britanya Hava Muharebesi", "İngiltere Hava Savaşı"),
    ("Berlin Muharebesi", 30, "Berlin"),
    ("Leningrad Kuşatması", 30, "Leningrad"),
    ("Moskova Muharebesi", 60, "Moskova"),
    ("Ardennes Taarruzu", 60, "Ardennes", "Bulge", "Ardenler"),
    ("Iwo Jima Muharebesi", 60, "Iwo Jima"),
    ("Okinawa Muharebesi", 60, "Okinawa"),
    ("Guadalcanal", 60),
    ("Tobruk", 60),
    ("Atlantik Muharebesi", 60, "Atlantik"),
    ("Sicilya Çıkarması", 60, "Sicilya", "Husky Harekatı"),
    ("Market Garden Harekâtı", 85, "Market Garden", "Arnhem"),
    ("Monte Cassino", 85, "Cassino"),
    ("Anzio Çıkarması", 85, "Anzio"),
    ("Harkov Muharebeleri", 85, "Harkov", "Kharkov"),
    ("Mercan Denizi Muharebesi", 85, "Mercan Denizi"),
    ("Leyte Körfezi Muharebesi", 85, "Leyte"),
    ("Girit Çıkarması", 85, "Girit"),
    ("Bagration Harekâtı", 100, "Bagration"),
], [("Verdun", "Verdun Muharebesi 1. Dünya Savaşı'ndaydı (1916)."), ("Somme", "Somme Muharebesi 1. Dünya Savaşı'ndaydı (1916)."),
    ("Çanakkale", "Çanakkale Savaşları 1. Dünya Savaşı'ndaydı (1915).")])

istek("antik-kent", "Türkiye'den bir antik kent söyle", "Kültürel Miras", [
    ("Efes", 10, "Ephesus"), ("Troya", 10, "Truva"), ("Bergama", 10, "Pergamon"),
    ("Afrodisias", 30), ("Hierapolis", 30, "Pamukkale"), ("Perge", 30), ("Aspendos", 30), ("Side", 30),
    ("Halikarnas", 30, "Halikarnassos", "Bodrum"), ("Hattuşa", 30, "Hattuşaş"), ("Milet", 30, "Miletos"), ("Ani", 30),
    ("Sagalassos", 60), ("Zeugma", 60), ("Patara", 60), ("Ksanthos", 60, "Xanthos"), ("Olympos", 60), ("Phaselis", 60),
    ("Knidos", 60), ("Priene", 60), ("Didyma", 60, "Didim"), ("Assos", 60), ("Laodikeia", 60, "Laodikya"),
    ("Termessos", 60), ("Sardes", 60, "Sardis"), ("Gordion", 60), ("Myra", 60, "Demre"), ("Kaunos", 60),
    ("Alabanda", 85), ("Teos", 85), ("Stratonikeia", 85), ("Labranda", 85), ("Herakleia", 85),
    ("Aizanoi", 85), ("Sillyon", 85), ("Andriake", 85), ("Arykanda", 85), ("Olba", 85), ("Anemurium", 85),
    ("Nysa", 85), ("Tlos", 85), ("Pinara", 85), ("Selge", 85), ("Iasos", 85), ("Euromos", 85), ("Klaros", 85),
    ("Kibyra", 100),
], [("Göbeklitepe", "Göbeklitepe bir kent değil, yaklaşık 12 bin yıllık bir tapınak alanıdır.", "Göbekli Tepe"),
    ("Pompei", "Pompei İtalya'dadır.")])

istek("gokturk-kisi", "Göktürk tarihinden bir kişi söyle", "İlk Türk Devletleri", [
    ("Bilge Kağan", 10, "Bilge"), ("Kül Tigin", 10, "Kültigin", "Kül Tegin"), ("Tonyukuk", 10, "Tonyukuk"),
    ("Bumin Kağan", 30, "Bumin"), ("İstemi Yabgu", 30, "İstemi"), ("İlteriş Kutluk Kağan", 60, "İlteriş", "Kutluk Kağan"),
    ("Kapgan Kağan", 60, "Kapgan"), ("Mukan Kağan", 85, "Mukan"), ("Yollug Tigin", 100, "Yollug", "Yolluk Tigin"),
], [("Mete Han", "Mete Han Asya Hun Devleti'nin hükümdarıdır.", "Mete"), ("Attila", "Attila Avrupa Hun Devleti'nin hükümdarıdır.")])

istek("beylik", "Anadolu'da kurulmuş bir Türk beyliği söyle (Osmanlı hariç)", "Beylikler", [
    ("Karamanoğulları", 10, "Karaman", "Karamanoğlu"), ("Danişmendliler", 10, "Danişmend", "Danişmentliler"),
    ("Germiyanoğulları", 30, "Germiyan"), ("Candaroğulları", 30, "Candar", "İsfendiyaroğulları"),
    ("Aydınoğulları", 30, "Aydın"), ("Menteşeoğulları", 30, "Menteşe"), ("Karesioğulları", 30, "Karesi"),
    ("Dulkadiroğulları", 30, "Dulkadir"), ("Saltuklular", 30, "Saltuk"), ("Mengücekliler", 30, "Mengücek"),
    ("Artuklular", 30, "Artuk"), ("Saruhanoğulları", 60, "Saruhan"), ("Hamitoğulları", 60, "Hamit", "Hamid"),
    ("Tekeoğulları", 60, "Teke"), ("Ramazanoğulları", 60, "Ramazan"), ("Eretna Beyliği", 60, "Eretna"),
    ("Çaka Beyliği", 60, "Çaka"), ("Eşrefoğulları", 85, "Eşref"), ("İnançoğulları", 85, "İnanç"),
    ("Sahipataoğulları", 85, "Sahip Ata"), ("Pervaneoğulları", 85, "Pervane"), ("Kadı Burhaneddin Devleti", 85, "Kadı Burhaneddin"),
    ("Taceddinoğulları", 100, "Taceddin"),
])

istek("canakkale-yer", "Çanakkale Savaşları'yla ilgili bir yer söyle", "Çanakkale Cephesi", [
    ("Conkbayırı", 10), ("Anafartalar", 10), ("Arıburnu", 10), ("Seddülbahir", 30), ("Kilitbahir", 30),
    ("Kabatepe", 30), ("Anzak Koyu", 30, "Anzac Koyu"), ("Kirte", 60, "Alçıtepe"), ("Kerevizdere", 60),
    ("Mecidiye Tabyası", 60, "Mecidiye"), ("Hamidiye Tabyası", 60, "Hamidiye"), ("Suvla", 60, "Suvla Koyu"),
    ("Kanlısırt", 60), ("Eceabat", 60, "Maydos"), ("Kumkale", 60), ("Kocaçimen", 85), ("Bomba Sırtı", 85),
    ("Karanlık Liman", 85), ("Morto Koyu", 85), ("Kemalyeri", 85), ("Çimenlik", 85, "Çimenlik Kalesi"),
    ("Nara", 85), ("Erenköy", 85), ("Zığındere", 100, "Zığın Dere"),
])

istek("roma", "Bir Roma imparatoru söyle", "Antik Çağ", [
    ("Augustus", 10, "Oktavyanus", "Octavianus", "Avgustus"), ("Neron", 10, "Nero"), ("Konstantin", 10, "Büyük Konstantin", "Constantinus", "Konstantinos"),
    ("Caligula", 30, "Kaligula"), ("Marcus Aurelius", 30, "Markus Aurelius"), ("Traianus", 30, "Trajan"),
    ("Hadrianus", 30, "Hadrian"), ("Tiberius", 30), ("Commodus", 30, "Kommodus"), ("Diocletianus", 30, "Dioklesyen", "Diokletianus"),
    ("Claudius", 60, "Klaudius"), ("Vespasianus", 60, "Vespasian"), ("Titus", 60), ("Domitianus", 60, "Domitian"),
    ("Septimius Severus", 60), ("Caracalla", 60, "Karakalla"), ("Theodosius", 60, "Theodosios"),
    ("Valerianus", 85, "Valerian"), ("Galerius", 85), ("Aurelianus", 85, "Aurelian"), ("Elagabalus", 85),
    ("Pertinax", 85), ("Nerva", 85), ("Antoninus Pius", 85), ("Otho", 85), ("Galba", 85), ("Vitellius", 85),
    ("Julianus", 85, "Julian"), ("Philippus Arabs", 100, "Arap Philippus", "Philip the Arab"),
], [("Julius Caesar", "Julius Caesar diktatördü; ilk imparator onun evlatlığı Augustus'tur.", "Sezar", "Caesar", "Jül Sezar")])

istek("osmanli-islahat", "Osmanlı'da yapılmış bir ıslahat, ferman ya da yenilik söyle", "Osmanlı", [
    ("Tanzimat Fermanı", 10, "Tanzimat", "Gülhane Hattı Hümayunu"), ("Islahat Fermanı", 10, "Islahat"),
    ("Kanun-ı Esasi", 10, "Kanuni Esasi", "Anayasa"), ("I. Meşrutiyet", 10, "Birinci Meşrutiyet", "Meşrutiyet"),
    ("II. Meşrutiyet", 10, "İkinci Meşrutiyet"), ("Nizam-ı Cedid", 30, "Nizamı Cedid"),
    ("Sened-i İttifak", 30, "Senedi İttifak"), ("Matbaa", 30, "İbrahim Müteferrika", "İlk Matbaa"),
    ("Yeniçeri Ocağı'nın Kaldırılması", 30, "Vaka-i Hayriye", "Yeniçeriliğin Kaldırılması"),
    ("Asakir-i Mansure-i Muhammediye", 60, "Asakir-i Mansure"), ("Mühendishane-i Bahri Hümayun", 60, "Mühendishane"),
    ("Mekteb-i Harbiye", 60, "Harbiye"), ("Darülfünun", 60), ("Takvim-i Vekayi", 60, "İlk Resmi Gazete"),
    ("Posta Teşkilatı", 85, "Posta"), ("Telgraf", 85), ("Tercüme Odası", 100, "Tercüme Odası'nın Kurulması"),
])

istek("cemiyet", "Mondros Ateşkesi döneminde faaliyet gösteren bir cemiyet söyle (yararlı ya da zararlı)", "Kurtuluş Savaşı", [
    ("Anadolu ve Rumeli Müdafaa-i Hukuk Cemiyeti", 10, "Anadolu ve Rumeli Müdafaa-i Hukuk", "Müdafaa-i Hukuk"),
    ("Trakya-Paşaeli Müdafaa-i Hukuk", 30, "Trakya Paşaeli"),
    ("İzmir Müdafaa-i Hukuk-ı Osmaniye", 30, "İzmir Müdafaa-i Hukuk"),
    ("Doğu Anadolu Müdafaa-i Hukuk", 30, "Vilayat-ı Şarkiye Müdafaa-i Hukuk", "Vilayat-ı Şarkiye"),
    ("Redd-i İlhak", 30, "Reddi İlhak"),
    ("Wilson Prensipleri Cemiyeti", 30, "Wilson Prensipleri"),
    ("İngiliz Muhipler Cemiyeti", 30, "İngiliz Muhipleri", "İngiliz Muhipler"),
    ("Mavri Mira", 30), ("Pontus Rum Cemiyeti", 30, "Pontus Rum", "Pontus"),
    ("Kilikyalılar Cemiyeti", 60, "Kilikyalılar"), ("Trabzon Muhafaza-i Hukuk", 60, "Trabzon Muhafaza-i Hukuk-ı Milliye"),
    ("Kürt Teali Cemiyeti", 60, "Kürt Teali"), ("Teali İslam Cemiyeti", 60, "Teali İslam"),
    ("Taşnak ve Hınçak", 60, "Taşnak", "Hınçak", "Taşnaksutyun"),
    ("Sulh ve Selamet-i Osmaniye", 85, "Sulh ve Selamet"), ("Alyans İsrailit", 85, "Alliance Israelite"),
    ("Milli Kongre Cemiyeti", 100, "Milli Kongre"),
], [("Etniki Eterya", "Etniki Eterya 1814'te kuruldu; 1820'lerde dağılmıştı.")])

# ---------- denetim ve yazma ----------
ids = [i["id"] for i in ISTEK]
assert len(ids) == len(set(ids))
for i in ISTEK:
    adlar = [c["a"] for c in i["c"]]
    assert len(adlar) == len(set(adlar)), i["id"]
os.makedirs("data", exist_ok=True)
with open("data/kazi.json", "w", encoding="utf-8") as f:
    json.dump(ISTEK, f, ensure_ascii=False, separators=(",", ":"))
print(len(ISTEK), "istek,", sum(len(i["c"]) for i in ISTEK), "kabul edilen cevap")
