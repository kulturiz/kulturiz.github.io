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
# İlk 24 isteğin Vikipedi doğrulama kuralları (kategori adlarında aranan düzenli ifadeler; büyük/küçük harf duyarsız).
DOGRULA = {
    "selcuklu": [["selçuklu (sultan|hükümdar)", "selçuklu sultanları", "anadolu selçuklu"]],
    "anadolu-uygarlik": [["anadolu", "antik", "tunç çağı", "demir çağı"], ["uygarlık", "medeniyet", "krallık", "halk", "devlet", "kavim", "beylik"]],
    "kurtulus-muharebe": [["kurtuluş savaşı", "türk-yunan savaşı", "türk-ermeni savaşı", "türk-fransız savaşı"]],
    "sinan": [["mimar sinan"]],
    "turk-islam": [["türk", "türkmen", "oğuz"], ["devlet", "hanedan", "hanlık", "sultanlık", "imparatorluk", "atabeylik"]],
    "islam-oncesi": [["türk", "hun", "oğuz", "kıpçak"], ["devlet", "kağanlık", "hanlık", "halk", "kavim", "boy"]],
    "kongre": [["kurtuluş savaşı", "kongre"], ["kongre"]],
    "ataturk-yer": [["dünya savaşı", "trablusgarp", "kurtuluş savaşı", "çanakkale", "muharebe", "cephe"]],
    "sadrazam": [["sadrazam", "vezir-i azam", "vezirazam"]],
    "unesco": [["dünya mirası"]],
    "inkilap": [["atatürk", "devrim", "inkılap", "türk hukuku", "erken cumhuriyet"]],
    "hacli": [["haçlı"]],
    "denizci": [["denizci", "amiral", "kaptan-ı derya", "kaptanıderya", "korsan", "donanma"], ["osmanlı", "türk"]],
    "ww2-muharebe": [["ii\\. dünya savaşı", "ikinci dünya savaşı"], ["muharebe", "harekât", "harekat", "çıkarma", "kuşatma", "savaş", "operasyon"]],
    "antik-kent": [["antik kent", "antik yerleşim", "arkeolojik", "antik şehir", "ören yeri"], ["türkiye", "anadolu", " ili", "ilçesi", "likya", "karya", "pamfilya", "iyonya", "lidya", "kilikya"]],
    "gokturk-kisi": [["göktürk", "kök türk"]],
    "beylik": [["beylik", "beylikler"], ["anadolu", "türk"]],
    "canakkale-yer": [["çanakkale", "gelibolu"]],
    "roma": [["roma imparator"]],
    "osmanli-islahat": [["osmanlı"], ["reform", "ıslahat", "ferman", "tanzimat", "meşrutiyet", "kurum", "eğitim", "anayasa", "yasa"]],
    "cemiyet": [["cemiyet", "örgüt", "dernek", "parti", "teşkilat"]],
}


def istek(id_, soru, konu, cevaplar, yanlis=(), v=None):
    """v: Vikipedi doğrulama kuralı. Listede olmayan bir cevap için Türkçe Vikipedi'de madde aranır;
    maddenin kategorilerinden her gruptaki düzenli ifadelerden en az birine uyan bir kategori varsa cevap doğru sayılır.
    v verilmeyen isteklerin cevap listesi tamdır (ör. 36 padişah, yedi harika)."""
    hazine = [c for c in cevaplar if c[1] == 100]
    assert len(hazine) == 1, (id_, "tam bir hazine olmalı")
    ISTEK.append({"id": id_, "s": soru, "k": konu, "v": v or DOGRULA.get(id_),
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
    ("Hicaz Krallığı", 85, "Hicaz"), ("Küba", 85), ("Liberya", 85), ("Panama", 85), ("Guatemala", 85),
    ("Haiti", 85), ("Honduras", 85), ("Nikaragua", 85), ("Kosta Rika", 85), ("San Marino", 85), ("Hindistan", 85, "Britanya Hindistanı"),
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


# ================= EK İSTEKLER (v: Vikipedi doğrulama kuralı) =================
istek("bizans", "Bir Bizans imparatoru söyle", "Bizans", [
    ("XI. Konstantinos", 10, "Konstantinos Palaiologos", "XI. Konstantin", "Son Bizans İmparatoru"),
    ("I. Justinianus", 10, "Jüstinyen", "Justinianus", "Justinyen"),
    ("IV. Romanos Diogenes", 30, "Romen Diyojen", "Romanos Diogenes"),
    ("Herakleios", 30, "Heraklius", "Herakleios"),
    ("I. Konstantinos", 30, "Büyük Konstantin", "Konstantin"),
    ("II. Theodosius", 60, "II. Theodosios"),
    ("I. Aleksios Komnenos", 60, "Aleksios Komnenos", "Aleksios"),
    ("I. Manuel Komnenos", 60, "Manuel Komnenos", "Manuel"),
    ("II. Basileios", 60, "Bulgar Kıran Basileios", "Basileios"),
    ("VIII. Mihail Palaiologos", 85, "Mihail Palaiologos"),
    ("II. Nikephoros Phokas", 85, "Nikephoros Phokas"),
    ("I. Ioannis Tzimiskes", 85, "Ioannis Tzimiskes"),
    ("III. Leon", 85, "Isaurialı Leon"),
    ("Irini", 100, "İrini", "İmparatoriçe İrini", "Atinalı İrini"),
], v=[["bizans imparator"]])

istek("halife", "Bir İslam halifesi söyle", "İslam Tarihi", [
    ("Hz. Ebubekir", 10, "Ebubekir", "Ebu Bekir"), ("Hz. Ömer", 10, "Ömer"), ("Hz. Osman", 10, "Osman bin Affan"),
    ("Hz. Ali", 10, "Ali"), ("Muaviye", 30, "Muaviye bin Ebu Süfyan"), ("Harun Reşid", 30, "Harun er-Reşid", "Harunreşit"),
    ("Yezid", 30, "I. Yezid"), ("Ömer bin Abdülaziz", 60, "II. Ömer"), ("Me'mun", 60, "Memun"), ("Ebu Cafer Mansur", 60, "Mansur"),
    ("Ebu'l-Abbas es-Seffah", 60, "Seffah"), ("Abdülmelik bin Mervan", 60, "Abdülmelik"), ("Mu'tasım", 85, "Mutasım"),
    ("Mütevekkil", 85), ("I. Velid", 85, "Velid"), ("Müsta'sım", 100, "Mustasım", "Müstasım"),
], v=[["halife", "emevi", "abbasi", "raşid"]])

istek("fransa-kral", "Bir Fransa kralı ya da imparatoru söyle", "Avrupa Tarihi", [
    ("XIV. Louis", 10, "Güneş Kral", "XIV. Lui"), ("XVI. Louis", 10, "XVI. Lui"), ("Napolyon Bonapart", 10, "Napolyon", "I. Napolyon"),
    ("I. François", 30, "I. Fransuva", "Fransuva"), ("Şarlman", 30, "Charlemagne", "Büyük Karl"), ("IV. Henri", 30),
    ("XV. Louis", 30), ("III. Napolyon", 30, "Louis Napolyon"), ("XIII. Louis", 60), ("XVIII. Louis", 60), ("Louis-Philippe", 60, "Lui Filip"),
    ("IX. Louis", 60, "Aziz Louis"), ("II. Philippe", 60, "Philippe Auguste"), ("IV. Philippe", 85, "Yakışıklı Philippe"),
    ("VII. Charles", 85), ("XI. Louis", 85), ("X. Charles", 85), ("Hugues Capet", 100, "Hugh Capet"),
], v=[["fransa kral", "fransız hükümdar", "fransız imparator", "fransa hükümdar", "fransa imparator", "frank kral"]])

istek("ingiliz-hukumdar", "Bir İngiliz ya da Birleşik Krallık hükümdarı söyle", "Avrupa Tarihi", [
    ("Kraliçe Victoria", 10, "Victoria"), ("II. Elizabeth", 10), ("VIII. Henry", 10, "VIII. Henri"), ("III. Charles", 10),
    ("I. Elizabeth", 30), ("Aslan Yürekli Richard", 30, "I. Richard"), ("Fatih William", 30, "I. William"),
    ("I. Charles", 60), ("II. Charles", 60), ("III. George", 60), ("I. James", 60), ("VI. George", 60), ("V. George", 60),
    ("VIII. Edward", 60), ("Yurtsuz John", 60, "John"), ("VII. Edward", 85), ("II. Richard", 85), ("Büyük Alfred", 85, "Alfred"),
    ("Kanut", 100, "Knut", "Cnut", "Büyük Kanut"),
], v=[["ingiltere kral", "ingiliz hükümdar", "birleşik krallık hükümdar", "ingiltere hükümdar", "ingiltere kraliçe", "britanya hükümdar", "iskoçya hükümdar"]])

istek("rus-car", "Bir Rus çarı ya da imparatoru söyle", "Avrupa Tarihi", [
    ("I. Petro", 10, "Deli Petro", "Büyük Petro", "Petro"), ("II. Katerina", 10, "Büyük Katerina", "Katerina"), ("II. Nikolay", 10),
    ("Korkunç İvan", 10, "IV. İvan"), ("I. Aleksandr", 30), ("II. Aleksandr", 30), ("III. Aleksandr", 60), ("I. Nikolay", 60),
    ("Boris Godunov", 60), ("I. Pavel", 85), ("Yelizaveta", 85, "Elizabeth Petrovna"), ("Anna İvanovna", 85, "Anna"),
    ("Mihail Romanov", 85, "I. Mihail"), ("III. Petro", 85), ("III. İvan", 85, "Büyük İvan"), ("I. Fyodor", 100, "Fyodor"),
], v=[["rus çar", "rusya imparator", "rus imparator", "rusya çar", "moskova büyük knez"]])

istek("abd-baskan", "Bir ABD başkanı söyle", "Dünya Tarihi", [
    ("Abraham Lincoln", 10, "Lincoln"), ("George Washington", 10, "Washington"), ("Barack Obama", 10, "Obama"),
    ("Donald Trump", 10, "Trump"), ("John F. Kennedy", 10, "Kennedy", "JFK"), ("Franklin D. Roosevelt", 10, "Franklin Roosevelt"),
    ("Joe Biden", 10, "Biden"), ("Ronald Reagan", 30, "Reagan"), ("Richard Nixon", 30, "Nixon"), ("Thomas Jefferson", 30, "Jefferson"),
    ("Dwight D. Eisenhower", 30, "Eisenhower"), ("Harry S. Truman", 30, "Truman"), ("Theodore Roosevelt", 30), ("Woodrow Wilson", 30, "Wilson"),
    ("Jimmy Carter", 30, "Carter"), ("Bill Clinton", 30, "Clinton"), ("George W. Bush", 30, "Bush"), ("Ulysses S. Grant", 60, "Grant"),
    ("Andrew Jackson", 60, "Jackson"), ("James Monroe", 60, "Monroe"), ("John Adams", 60), ("Herbert Hoover", 60, "Hoover"),
    ("Gerald Ford", 60), ("Calvin Coolidge", 85, "Coolidge"), ("William McKinley", 85, "McKinley"), ("James K. Polk", 85, "Polk"),
    ("Millard Fillmore", 85, "Fillmore"), ("William Henry Harrison", 100),
], v=[["amerika birleşik devletleri başkan", "abd başkan"]])

istek("tr-cumhurbaskani", "Bir Türkiye cumhurbaşkanı söyle", "Cumhuriyet Tarihi", [
    ("Mustafa Kemal Atatürk", 10, "Atatürk", "Mustafa Kemal"), ("İsmet İnönü", 10, "İnönü"), ("Recep Tayyip Erdoğan", 10, "Erdoğan"),
    ("Celal Bayar", 30, "Bayar"), ("Turgut Özal", 30, "Özal"), ("Süleyman Demirel", 30, "Demirel"), ("Kenan Evren", 30, "Evren"),
    ("Ahmet Necdet Sezer", 30, "Necdet Sezer", "Sezer"), ("Abdullah Gül", 30, "Gül"), ("Cemal Gürsel", 60, "Gürsel"),
    ("Fahri Korutürk", 85, "Korutürk"), ("Cevdet Sunay", 100, "Sunay"),
])

istek("tr-basbakan", "Bir Türkiye başbakanı söyle (1923-2018)", "Cumhuriyet Tarihi", [
    ("İsmet İnönü", 10, "İnönü"), ("Adnan Menderes", 10, "Menderes"), ("Bülent Ecevit", 10, "Ecevit"), ("Turgut Özal", 10, "Özal"),
    ("Süleyman Demirel", 10, "Demirel"), ("Recep Tayyip Erdoğan", 10, "Erdoğan"), ("Tansu Çiller", 30, "Çiller"),
    ("Necmettin Erbakan", 30, "Erbakan"), ("Mesut Yılmaz", 30), ("Binali Yıldırım", 30), ("Ahmet Davutoğlu", 30, "Davutoğlu"),
    ("Abdullah Gül", 30), ("Celal Bayar", 30), ("Fethi Okyar", 60, "Ali Fethi Okyar"), ("Refik Saydam", 60, "Saydam"),
    ("Şükrü Saracoğlu", 60, "Saracoğlu"), ("Recep Peker", 60, "Peker"), ("Yıldırım Akbulut", 60, "Akbulut"),
    ("Şemsettin Günaltay", 85, "Günaltay"), ("Nihat Erim", 85), ("Ferit Melen", 85), ("Naim Talu", 85), ("Sadi Irmak", 85),
    ("Bülend Ulusu", 85), ("Suat Hayri Ürgüplü", 85, "Ürgüplü"), ("Hasan Saka", 100),
], v=[["türkiye başbakan"]])

istek("osmanli-antlasma", "Osmanlı'nın imzaladığı bir antlaşma söyle", "Osmanlı", [
    ("Karlofça Antlaşması", 10, "Karlofça"), ("Küçük Kaynarca Antlaşması", 10, "Küçük Kaynarca"), ("Sevr Antlaşması", 10, "Sevr"),
    ("Mondros Ateşkes Antlaşması", 10, "Mondros"), ("Pasarofça Antlaşması", 30, "Pasarofça"), ("Zitvatorok Antlaşması", 30, "Zitvatorok"),
    ("Kasr-ı Şirin Antlaşması", 30, "Kasr-ı Şirin", "Kasrışirin"), ("Prut Antlaşması", 30, "Prut"), ("Bükreş Antlaşması", 30, "Bükreş"),
    ("Berlin Antlaşması", 30, "Berlin"), ("Edirne Antlaşması", 30, "Edirne"), ("Hünkâr İskelesi Antlaşması", 30, "Hünkar İskelesi"),
    ("Balta Limanı Antlaşması", 30, "Balta Limanı"), ("Paris Antlaşması", 30, "Paris"), ("Ayastefanos Antlaşması", 30, "Ayastefanos"),
    ("Uşi Antlaşması", 30, "Uşi", "Ouchy"), ("Amasya Antlaşması", 30, "Amasya"), ("Belgrad Antlaşması", 30, "Belgrad"),
    ("Londra Antlaşması", 30, "Londra"), ("Yaş Antlaşması", 60, "Yaş"), ("Ziştovi Antlaşması", 60, "Ziştovi"),
    ("Ferhat Paşa Antlaşması", 60, "Ferhat Paşa"), ("Nasuh Paşa Antlaşması", 60, "Nasuh Paşa"), ("Vasvar Antlaşması", 60, "Vasvar"),
    ("Bucaş Antlaşması", 60, "Bucaş"), ("Atina Antlaşması", 60, "Atina"), ("Kerden Antlaşması", 85, "Kerden"),
    ("Bahçesaray Antlaşması", 85, "Bahçesaray"), ("Serav Antlaşması", 100, "Serav"),
], v=[["antlaşma", "anlaşma", "ateşkes"], ["osmanlı"]])

istek("osmanli-muharebe", "Osmanlı'nın yaptığı bir muharebe ya da kuşatma söyle", "Osmanlı", [
    ("Mohaç Meydan Muharebesi", 10, "Mohaç"), ("Çaldıran Savaşı", 10, "Çaldıran"), ("Kosova Savaşı", 10, "Kosova"),
    ("Niğbolu Savaşı", 10, "Niğbolu"), ("Varna Savaşı", 10, "Varna"), ("Ankara Savaşı", 10, "Ankara"),
    ("İstanbul'un Fethi", 10, "İstanbul Kuşatması", "Konstantinopolis'in Fethi"), ("Viyana Kuşatması", 10, "Viyana"),
    ("Otlukbeli Savaşı", 30, "Otlukbeli"), ("Mercidabık Savaşı", 30, "Mercidabık"), ("Ridaniye Savaşı", 30, "Ridaniye"),
    ("Preveze Deniz Savaşı", 30, "Preveze"), ("İnebahtı Deniz Savaşı", 30, "İnebahtı"), ("Haçova Meydan Muharebesi", 30, "Haçova"),
    ("Sırpsındığı Savaşı", 30, "Sırpsındığı"), ("Navarin Deniz Muharebesi", 30, "Navarin"), ("Plevne Kuşatması", 30, "Plevne"),
    ("Çirmen Savaşı", 60, "Çirmen"), ("Zenta Muharebesi", 60, "Zenta"), ("Sinop Baskını", 60, "Sinop"), ("Silistre Kuşatması", 60, "Silistre"),
    ("Çeşme Baskını", 60, "Çeşme"), ("Rodos Kuşatması", 60, "Rodos"), ("Malta Kuşatması", 60, "Malta"),
    ("Pelekanon Muharebesi", 85, "Pelekanon", "Maltepe Savaşı"), ("Sisak Muharebesi", 85, "Sisak"), ("Kartal Muharebesi", 85, "Kartal"),
    ("Koyunhisar Muharebesi", 100, "Koyunhisar", "Bafeus", "Koyunhisarı"),
], v=[["muharebe", "savaş", "kuşatma", "baskın", "fetih"], ["osmanlı"]])

istek("kale", "Türkiye'den bir kale ya da hisar söyle", "Kültürel Miras", [
    ("Rumeli Hisarı", 10), ("Anadolu Hisarı", 10), ("Bodrum Kalesi", 10, "Bodrum"), ("Alanya Kalesi", 10, "Alanya"),
    ("Ankara Kalesi", 10), ("Kız Kalesi", 30, "Kızkalesi"), ("Uçhisar Kalesi", 30, "Uçhisar"), ("Van Kalesi", 30), ("Harput Kalesi", 30, "Harput"),
    ("Diyarbakır Surları", 30), ("Yedikule Hisarı", 30, "Yedikule Zindanları", "Yedikule"), ("Kilitbahir Kalesi", 30, "Kilitbahir"),
    ("Mardin Kalesi", 30), ("Gaziantep Kalesi", 30), ("Urfa Kalesi", 30), ("Afyonkarahisar Kalesi", 30), ("Kars Kalesi", 30),
    ("Mamure Kalesi", 60, "Mamure"), ("Bayburt Kalesi", 60), ("Harşena Kalesi", 60, "Amasya Kalesi"), ("Silifke Kalesi", 60),
    ("Tokat Kalesi", 60), ("Sinop Kalesi", 60), ("Kozan Kalesi", 85, "Kozan"), ("Yılankale", 85, "Yılan Kale"), ("Korikos Kalesi", 85, "Korykos"),
    ("Hoşap Kalesi", 100, "Hoşap"),
], v=[["kale", "hisar", "surlar", "kaleler"]])

istek("istanbul-cami", "İstanbul'da tarihi bir cami söyle", "Kültürel Miras", [
    ("Süleymaniye Camii", 10, "Süleymaniye"), ("Sultanahmet Camii", 10, "Sultanahmet", "Mavi Cami"), ("Ayasofya", 10, "Ayasofya Camii"),
    ("Fatih Camii", 30, "Fatih"), ("Yeni Cami", 30), ("Eyüp Sultan Camii", 30, "Eyüp Sultan", "Eyüp"), ("Şehzade Camii", 30, "Şehzade"),
    ("Ortaköy Camii", 30, "Ortaköy", "Büyük Mecidiye Camii"), ("Beyazıt Camii", 30, "Bayezid Camii", "Beyazıt"),
    ("Mihrimah Sultan Camii", 60, "Mihrimah"), ("Rüstem Paşa Camii", 60, "Rüstem Paşa"), ("Nuruosmaniye Camii", 60, "Nuruosmaniye"),
    ("Laleli Camii", 60, "Laleli"), ("Dolmabahçe Camii", 60), ("Kariye Camii", 60, "Kariye", "Khora"), ("Küçük Ayasofya Camii", 60, "Küçük Ayasofya"),
    ("Sokollu Mehmed Paşa Camii", 85, "Sokollu"), ("Kılıç Ali Paşa Camii", 85, "Kılıç Ali Paşa"), ("Atik Valide Camii", 85, "Atik Valide"),
    ("Zal Mahmud Paşa Camii", 85, "Zal Mahmut Paşa"), ("Nusretiye Camii", 85, "Nusretiye"), ("Zeyrek Camii", 85, "Zeyrek", "Pantokrator"),
    ("Arap Camii", 85), ("Hırka-i Şerif Camii", 85, "Hırka-i Şerif"), ("Pertevniyal Valide Sultan Camii", 100, "Pertevniyal", "Aksaray Valide Camii"),
], v=[["cami"], ["istanbul", "fatih", "üsküdar", "beyoğlu", "eyüp", "beşiktaş"]])

istek("istanbul-baskent", "Osmanlı Devleti'ne başkentlik yapmış bir şehir söyle", "Osmanlı", [
    ("Bursa", 10), ("Edirne", 10), ("İstanbul", 10, "Konstantinopolis", "Dersaadet"), ("Söğüt", 30), ("Yenişehir", 85),
    ("Dimetoka", 100, "Didymoteicho"),
], [("Ankara", "Ankara, 1923'te Türkiye Cumhuriyeti'nin başkenti oldu; Osmanlı başkenti olmadı."),
    ("Konya", "Konya, Anadolu Selçuklu Devleti'nin başkentiydi.")])

istek("selcuklu-eser", "Bir Selçuklu dönemi yapısı söyle (cami, medrese, han, kümbet…)", "Mimarlık", [
    ("Sultanhanı Kervansarayı", 10, "Sultanhanı"), ("Divriği Ulu Camii ve Darüşşifası", 30, "Divriği", "Divriği Ulu Camii"),
    ("İnce Minareli Medrese", 30, "İnce Minareli"), ("Karatay Medresesi", 30, "Karatay"), ("Alaeddin Camii", 30, "Alaaddin Camii"),
    ("Çifte Minareli Medrese", 30, "Çifte Minareli"), ("Gök Medrese", 30), ("Ahlat Selçuklu Mezarlığı", 30, "Ahlat Mezarlığı", "Ahlat"),
    ("Kızıl Kule", 60, "Alanya Kızılkule", "Kızılkule"), ("Sırçalı Medrese", 60, "Sırçalı"), ("Hunat Hatun Külliyesi", 60, "Hunat Hatun"),
    ("Döner Kümbet", 60), ("Gevher Nesibe Darüşşifası", 60, "Gevher Nesibe"), ("Karatay Hanı", 60),
    ("Ağzıkara Han", 85, "Ağzıkarahan"), ("Mama Hatun Kümbeti", 85, "Mama Hatun"), ("Kubadabad Sarayı", 85, "Kubadabad"),
    ("Alara Han", 85, "Alarahan"), ("Ertokuş Medresesi", 100, "Ertokuş"),
], v=[["selçuklu"]])

istek("filozof", "Antik Yunan'dan bir filozof söyle", "Antik Çağ", [
    ("Sokrates", 10, "Sokrat"), ("Platon", 10, "Eflatun"), ("Aristoteles", 10, "Aristo"), ("Pisagor", 30, "Pythagoras"),
    ("Tales", 30, "Milet'li Tales", "Thales"), ("Herakleitos", 30, "Heraklit"), ("Demokritos", 30, "Demokrit"),
    ("Epikuros", 30, "Epikür"), ("Diogenes", 30, "Sinoplu Diogenes"), ("Zenon", 60, "Kıbrıslı Zenon", "Elealı Zenon"),
    ("Anaksimandros", 60), ("Anaksimenes", 60), ("Parmenides", 60), ("Empedokles", 60), ("Protagoras", 60), ("Hypatia", 60),
    ("Anaksagoras", 85), ("Ksenofanes", 85), ("Gorgias", 85), ("Antisthenes", 85), ("Theophrastos", 85),
    ("Prieneli Bias", 100, "Bias"),
], v=[["filozof", "felsefe"], ["antik yunan", "yunan", "presokratik", "stoacı", "milet okulu", "elea okulu"]])

istek("mesopotamya", "Mezopotamya'da kurulmuş bir uygarlık ya da devlet söyle", "Antik Çağ", [
    ("Sümerler", 10, "Sümer"), ("Babil", 10, "Babilliler"), ("Asurlular", 10, "Asur"), ("Akadlar", 30, "Akad", "Akad İmparatorluğu"),
    ("Elamlılar", 60, "Elam"), ("Mitanni", 60, "Mitanniler"), ("Kassitler", 60, "Kassit"), ("Kaldeliler", 60, "Keldaniler", "Yeni Babil"),
    ("Amoritler", 85, "Amurrular"), ("Gutiler", 100, "Guti"),
], v=[["mezopotamya", "sümer", "babil", "asur"]])

istek("misir-firavun", "Bir Mısır firavunu söyle", "Antik Çağ", [
    ("II. Ramses", 10, "Ramses", "Büyük Ramses"), ("Tutankamon", 10, "Tutankhamun"), ("Kleopatra", 10, "VII. Kleopatra"), ("Keops", 10, "Hufu"),
    ("Hatşepsut", 30, "Hatshepsut"), ("Akhenaton", 30, "IV. Amenhotep"), ("Kefren", 30, "Khafre"),
    ("III. Thutmose", 60, "Thutmose"), ("Menes", 60, "Narmer"), ("Mikerinos", 60, "Menkaure"), ("Joser", 60, "Djoser", "Zoser"),
    ("I. Seti", 85, "Seti"), ("III. Amenhotep", 85), ("III. Ramses", 85), ("I. Ptolemaios", 85, "Ptolemaios"),
    ("Snefru", 100),
], [("Nefertiti", "Nefertiti, firavun Akhenaton'un eşi olan kraliçedir.")], v=[["firavun", "mısır hanedan", "antik mısır"]])

istek("ww1-muharebe", "1. Dünya Savaşı'ndan bir muharebe söyle", "1. Dünya Savaşı", [
    ("Çanakkale Savaşları", 10, "Çanakkale", "Gelibolu"), ("Verdun Muharebesi", 10, "Verdun"), ("Somme Muharebesi", 10, "Somme"),
    ("Sarıkamış Harekâtı", 10, "Sarıkamış"), ("Kut'ül-Amare Kuşatması", 30, "Kutülamare", "Kut"), ("Marne Muharebesi", 30, "Marne"),
    ("Tannenberg Muharebesi", 30, "Tannenberg"), ("Jutland Deniz Muharebesi", 30, "Jutland"), ("Ypres Muharebeleri", 30, "Ypres"),
    ("Brusilov Taarruzu", 60, "Brusilov"), ("Isonzo Muharebeleri", 60, "Isonzo"), ("Kanal Harekâtı", 60, "Kanal", "Süveyş"),
    ("Caporetto Muharebesi", 60, "Caporetto"), ("Gazze Muharebeleri", 60, "Gazze"), ("Megiddo Muharebesi", 60, "Megiddo"),
    ("Passchendaele Muharebesi", 85, "Passchendaele"), ("Galiçya Cephesi", 85, "Galiçya"), ("Ktesifon Muharebesi", 85, "Selman-ı Pak"),
    ("Medine Müdafaası", 85, "Medine Savunması"), ("Vittorio Veneto Muharebesi", 85, "Vittorio Veneto"),
    ("Şuayyibe Muharebesi", 100, "Şuayyibe"),
], v=[["i\\. dünya savaşı", "birinci dünya savaşı"], ["muharebe", "harekât", "harekat", "kuşatma", "savaş", "taarruz", "cephe", "müdafaa"]])

istek("napolyon-savas", "Napolyon'un katıldığı bir savaş ya da sefer söyle", "Avrupa Tarihi", [
    ("Waterloo Muharebesi", 10, "Waterloo"), ("Austerlitz Muharebesi", 10, "Austerlitz"), ("Rusya Seferi", 10, "Moskova Seferi"),
    ("Mısır Seferi", 10, "Mısır"), ("Trafalgar Muharebesi", 30, "Trafalgar"), ("Leipzig Muharebesi", 30, "Leipzig", "Milletler Muharebesi"),
    ("Borodino Muharebesi", 30, "Borodino"), ("Jena Muharebesi", 60, "Jena", "Jena-Auerstedt"), ("Marengo Muharebesi", 60, "Marengo"),
    ("Akka Kuşatması", 60, "Akka"), ("Piramitler Muharebesi", 60, "Piramitler"), ("Wagram Muharebesi", 60, "Wagram"),
    ("Friedland Muharebesi", 85, "Friedland"), ("Eylau Muharebesi", 85, "Eylau"), ("Arcole Muharebesi", 85, "Arcole"),
    ("Lodi Muharebesi", 100, "Lodi"),
], v=[["napolyon", "napolyon savaşları", "fransız devrim savaşları"]])

istek("kesif", "Ünlü bir kâşif ya da denizci söyle", "Dünya Tarihi", [
    ("Kristof Kolomb", 10, "Kolomb", "Christopher Columbus"), ("Macellan", 10, "Ferdinand Macellan", "Magellan"), ("Vasco da Gama", 10),
    ("Marco Polo", 10), ("Evliya Çelebi", 10), ("Piri Reis", 10), ("İbn Battuta", 30, "İbni Battuta"), ("James Cook", 30, "Kaptan Cook"),
    ("Amerigo Vespucci", 30, "Vespucci"), ("Bartolomeu Dias", 30, "Dias"), ("Roald Amundsen", 60, "Amundsen"), ("Hernán Cortés", 60, "Cortes"),
    ("Francisco Pizarro", 60, "Pizarro"), ("Abel Tasman", 60, "Tasman"), ("Seydi Ali Reis", 60), ("Zheng He", 85, "Çeng Ho"),
    ("Leif Erikson", 85, "Leif Eriksson"), ("David Livingstone", 85, "Livingstone"), ("Ernest Shackleton", 85, "Shackleton"),
    ("Robert Falcon Scott", 85), ("Ahmed ibn Fadlan", 100, "İbn Fadlan", "İbni Fadlan"),
], v=[["kâşif", "kaşif", "seyyah", "gezgin", "denizci", "keşif"]])

istek("muzik-osmanli", "Bir Osmanlı ya da Türk klasik müzik bestecisi söyle", "Kültür Tarihi", [
    ("Itri", 10, "Buhurizade Mustafa Itri"), ("Dede Efendi", 10, "Hammamizade İsmail Dede Efendi"), ("Hacı Arif Bey", 30),
    ("Tanburi Cemil Bey", 30, "Tamburi Cemil Bey"), ("III. Selim", 30, "Sultan III. Selim"), ("Zekai Dede", 60), ("Şakir Ağa", 60),
    ("Kantemiroğlu", 60, "Dimitri Kantemir"), ("Tatyos Efendi", 60, "Kemani Tatyos"), ("Lavtacı Andon", 85),
    ("Hafız Post", 85), ("Zaharya", 100, "Zaharya Efendi"),
], v=[["besteci", "bestekâr", "bestekar"], ["türk", "osmanlı", "makam"]])

istek("divan-sair", "Bir divan şairi söyle", "Edebiyat Tarihi", [
    ("Fuzuli", 10, "Fuzûlî"), ("Baki", 10, "Bâkî"), ("Nedim", 10), ("Nefi", 10, "Nef'i"), ("Şeyh Galip", 30, "Şeyh Galib"),
    ("Necati", 60, "Necati Bey"), ("Nabi", 30), ("Ahmet Paşa", 60), ("Şeyhi", 60), ("Hayali", 60, "Hayali Bey"), ("Zati", 85),
    ("Mihri Hatun", 85), ("Taşlıcalı Yahya", 85, "Yahya Bey"), ("Ahmedi", 60), ("Kadı Burhaneddin", 60), ("Nesimi", 60), ("Ali Şir Nevai", 30, "Nevai"),
    ("Şeyhülislam Yahya", 85), ("Nailî", 85, "Naili"), ("Fıtnat Hanım", 100, "Fitnat Hanım"),
], v=[["divan şair", "divan edebiyatı", "osmanlı şair", "türk şair", "klasik türk edebiyatı"]])

istek("tanzimat-yazar", "Tanzimat, Servet-i Fünun ya da Milli Edebiyat döneminden bir yazar söyle", "Edebiyat Tarihi", [
    ("Namık Kemal", 10), ("Şinasi", 10, "İbrahim Şinasi"), ("Ziya Paşa", 10), ("Ömer Seyfettin", 10), ("Tevfik Fikret", 10),
    ("Halit Ziya Uşaklıgil", 30, "Halit Ziya"), ("Ahmet Mithat Efendi", 30, "Ahmet Mithat"), ("Recaizade Mahmut Ekrem", 30, "Recaizade"),
    ("Mehmet Akif Ersoy", 10, "Mehmet Akif"), ("Ziya Gökalp", 30), ("Abdülhak Hamit Tarhan", 30, "Abdülhak Hamit"),
    ("Cenap Şahabettin", 60), ("Mehmet Rauf", 60), ("Hüseyin Rahmi Gürpınar", 60, "Hüseyin Rahmi"), ("Halide Edib Adıvar", 30, "Halide Edip"),
    ("Samipaşazade Sezai", 60, "Sami Paşazade Sezai"), ("Nabizade Nazım", 85), ("Ahmet Vefik Paşa", 85), ("Şemsettin Sami", 60),
    ("Fatma Aliye", 60), ("Hüseyin Cahit Yalçın", 85), ("Ali Canip Yöntem", 85), ("Emin Bülend Serdaroğlu", 100),
], v=[["yazar", "şair", "romancı", "gazeteci", "edebiyat"], ["türk", "osmanlı"]])

istek("ataturk-arkadas", "Kurtuluş Savaşı'nda görev almış bir komutan ya da devlet adamı söyle", "Kurtuluş Savaşı", [
    ("İsmet İnönü", 10, "İsmet Paşa"), ("Kazım Karabekir", 10, "Karabekir"), ("Fevzi Çakmak", 10, "Fevzi Paşa"),
    ("Ali Fuat Cebesoy", 30, "Ali Fuat Paşa"), ("Rauf Orbay", 30, "Rauf Bey"), ("Refet Bele", 30, "Refet Paşa"),
    ("Fahrettin Altay", 30, "Fahrettin Paşa"), ("Kâzım Özalp", 60), ("Mustafa Fevzi", 60), ("Halide Edib Adıvar", 30, "Halide Edip"),
    ("Yörük Ali Efe", 60), ("Demirci Mehmet Efe", 60), ("Çerkez Ethem", 60, "Ethem Bey"), ("Nurettin Paşa", 60, "Sakallı Nurettin"),
    ("Selahattin Adil", 85), ("Kara Vasıf", 85), ("Şahin Bey", 60), ("Sütçü İmam", 60), ("Nene Hatun", 60), ("Kara Fatma", 60),
    ("Hasan Tahsin", 60), ("Şerife Bacı", 85), ("Hüseyin Avni Bey", 85), ("Ali Saip Ursavaş", 85), ("Topal Osman", 85),
    ("Fuat Bulca", 100),
], v=[["kurtuluş savaşı", "türk kurtuluş savaşı", "kuva-yi milliye", "türk-yunan savaşı"]])

istek("ittihat", "II. Meşrutiyet döneminden bir devlet adamı ya da asker söyle", "Osmanlı", [
    ("Enver Paşa", 10, "Enver"), ("Talat Paşa", 10, "Talat"), ("Cemal Paşa", 10, "Cemal"), ("Mahmud Şevket Paşa", 30),
    ("Said Halim Paşa", 30), ("Niyazi Bey", 30, "Resneli Niyazi"), ("Kâzım Karabekir", 30), ("Mehmed Cavid Bey", 60, "Cavid Bey"),
    ("Hüseyin Hilmi Paşa", 60), ("Prens Sabahattin", 60), ("Dr. Nazım", 85), ("Bahaeddin Şakir", 85), ("Eyüp Sabri", 85),
    ("Kâmil Paşa", 60, "Kıbrıslı Kâmil Paşa"), ("Halil Kut", 60, "Halil Paşa"), ("Ahmed Rıza", 85), ("Ziya Gökalp", 60),
    ("Yakup Cemil", 100),
], v=[["ittihat ve terakki", "meşrutiyet", "osmanlı (asker|paşa|politika|devlet adam|nazır|sadrazam)"]])

istek("misir-hazine", "Bir antik Mısır yapısı ya da antik kenti söyle", "Antik Çağ", [
    ("Giza Piramitleri", 10, "Keops Piramidi", "Piramitler"), ("Büyük Sfenks", 10, "Sfenks"), ("Krallar Vadisi", 30),
    ("Karnak Tapınağı", 30, "Karnak"), ("Luksor Tapınağı", 30, "Luksor"), ("Ebu Simbel", 30, "Abu Simbel"), ("İskenderiye", 30),
    ("Memfis", 60, "Memphis"), ("Teb", 60, "Thebes"), ("Sakkara", 60, "Basamaklı Piramit"), ("Hatşepsut Tapınağı", 60, "Deir el-Bahari"),
    ("Philae Tapınağı", 85, "Philae"), ("Dendera", 85), ("Amarna", 85, "Tell el-Amarna", "Ahetaton"), ("Edfu Tapınağı", 85, "Edfu"),
    ("Dahşur", 85, "Kırık Piramit"), ("Abidos", 100, "Abydos"),
], v=[["antik mısır", "mısır'daki", "mısır piramit", "firavun"]])

istek("antik-yunan-kent", "Bir antik Yunan şehir devleti (polis) söyle", "Antik Çağ", [
    ("Atina", 10), ("Sparta", 10), ("Korint", 30, "Korintos"), ("Teb", 30, "Thebai"), ("Milet", 30, "Miletos"),
    ("Efes", 30), ("Argos", 60), ("Megara", 60), ("Siraküza", 60, "Syrakusai"), ("Rodos", 60),
    ("Eretria", 85), ("Khalkis", 85, "Halkis"), ("Aigina", 85, "Egina"),
    ("Samos", 85), ("Sikyon", 100),
], v=[["antik yunan", "antik kent", "polis", "yunanistan'daki antik"]])

istek("haclilar-devlet", "Haçlıların Doğu'da kurduğu bir devlet ya da bir Haçlı tarikatı söyle", "Haçlı Seferleri", [
    ("Kudüs Krallığı", 10, "Kudüs"), ("Urfa Kontluğu", 10, "Edessa Kontluğu", "Urfa"), ("Antakya Prinkepsliği", 30, "Antakya Prensliği", "Antakya"),
    ("Trablus Kontluğu", 30, "Trablus"), ("Tapınak Şövalyeleri", 10, "Templier", "Templar"), ("Hospitalier Şövalyeleri", 30, "Hastane Şövalyeleri", "Rodos Şövalyeleri", "Malta Şövalyeleri"),
    ("Töton Şövalyeleri", 30, "Cermen Şövalyeleri"), ("Kıbrıs Krallığı", 60, "Lüzinyan Kıbrıs"), ("Latin İmparatorluğu", 60, "Latin Konstantinopolis"),
    ("Aziz Lazarus Şövalyeleri", 100, "Lazarus Şövalyeleri"),
], v=[["haçlı", "şövalye", "tarikat"]])

istek("ilk-cag-kral", "Antik Anadolu'dan bir kral ya da hükümdar söyle", "Antik Çağ", [
    ("Midas", 10, "Kral Midas"), ("Krezüs", 10, "Kroisos", "Karun"), ("I. Hattuşili", 30, "Hattuşili"), ("Mausolos", 30, "Mausolus"),
    ("Gordias", 30), ("III. Hattuşili", 30), ("II. Murşili", 60, "Murşili"), ("I. Şuppiluliuma", 60, "Şuppiluliuma"),
    ("Antiokhos", 60, "I. Antiokhos"), ("VI. Mithridates", 60, "Mithridates", "Pontuslu Mithridates"), ("Attalos", 60, "I. Attalos"),
    ("Menua", 85), ("Sarduri", 85, "I. Sarduri"), ("Gyges", 85, "Giges"), ("Alyattes", 85), ("Artemisia", 85, "Halikarnaslı Artemisia"),
    ("Argişti", 100, "I. Argişti"),
], v=[["hitit", "frig", "lidya", "urartu", "karya", "pontus", "bergama", "kommagene", "anadolu"], ["kral", "hükümdar"]])

istek("cografi-kesif-yer", "Kurtuluş Savaşı'nda düşman işgaline uğramış bir şehir söyle", "Kurtuluş Savaşı", [
    ("İzmir", 10), ("İstanbul", 10), ("Adana", 30), ("Antep", 30, "Gaziantep"), ("Maraş", 30, "Kahramanmaraş"), ("Urfa", 30, "Şanlıurfa"),
    ("Bursa", 30), ("Eskişehir", 30), ("Afyonkarahisar", 30, "Afyon"), ("Kars", 60), ("Antalya", 60), ("Konya", 60), ("Manisa", 60),
    ("Aydın", 60), ("Uşak", 60), ("Kütahya", 60), ("Edirne", 60), ("Mersin", 60), ("Musul", 85), ("Zonguldak", 85), ("Batum", 85),
    ("Bilecik", 85), ("Ödemiş", 100), ("Balıkesir", 60), ("Bandırma", 85), ("Tekirdağ", 60), ("Çanakkale", 60), ("Samsun", 60),
    ("Merzifon", 85), ("İzmit", 60, "Kocaeli"), ("Bozüyük", 85), ("Söke", 85), ("Simav", 85), ("Salihli", 85), ("Turgutlu", 85),
    ("Akhisar", 85), ("Bergama", 85), ("Ayvalık", 85), ("Muğla", 85), ("Fethiye", 85), ("Bodrum", 85), ("Kuşadası", 85),
    ("Osmaniye", 85), ("Tarsus", 85), ("Kilis", 85), ("Pozantı", 85), ("Gemlik", 85), ("Mudanya", 85),
], [("Ankara", "Ankara hiç işgal edilmedi; Kurtuluş Savaşı'nın merkezi oldu.")])

istek("mimarlar", "Bir Osmanlı mimarı söyle", "Mimarlık", [
    ("Mimar Sinan", 10, "Sinan"), ("Sedefkâr Mehmed Ağa", 30, "Mehmed Ağa", "Sedefkar Mehmet Ağa"), ("Mimar Kemaleddin", 30, "Kemalettin Bey"),
    ("Mimar Hayreddin", 60, "Hayreddin"), ("Atik Sinan", 60, "Sinaneddin Yusuf"), ("Davud Ağa", 60, "Davut Ağa"),
    ("Vedat Tek", 60, "Mimar Vedat"), ("Garabet Balyan", 60), ("Nigoğos Balyan", 85), ("Kasım Ağa", 85), ("Mimar Mehmed Tahir Ağa", 85, "Tahir Ağa"),
    ("Hacı Ivaz Paşa", 85, "Hacı İvaz Paşa"), ("Mimar Yakubşah", 100, "Yakubşah bin Sultanşah"),
], v=[["mimar"], ["osmanlı", "türk"]])

istek("tarihci", "Bir Türk ya da Osmanlı tarihçisi söyle", "Kültür Tarihi", [
    ("Evliya Çelebi", 10), ("Naima", 30, "Mustafa Naima"), ("Aşıkpaşazade", 30, "Aşıkpaşaoğlu"), ("Kâtip Çelebi", 30, "Katip Çelebi"),
    ("Ahmet Cevdet Paşa", 30, "Cevdet Paşa"), ("Halil İnalcık", 30, "İnalcık"), ("Mehmed Fuad Köprülü", 60, "Fuad Köprülü"),
    ("Peçevi", 60, "İbrahim Peçevi"), ("Tursun Bey", 60), ("İdris-i Bitlisi", 60), ("Selaniki", 85, "Selaniki Mustafa Efendi"),
    ("Hoca Sadeddin", 60, "Hoca Sadeddin Efendi"), ("Neşri", 85, "Mehmed Neşri"), ("Kemalpaşazade", 60, "İbn Kemal"),
    ("Mustafa Ali", 85, "Gelibolulu Mustafa Ali"), ("Ömer Lütfi Barkan", 85), ("Zeki Velidi Togan", 60), ("Enverî", 100, "Enveri"),
], v=[["tarihçi", "vakanüvis", "tarih yazar"]])

istek("bilim-insani", "İslam dünyasından bir bilim insanı söyle (Orta Çağ)", "Bilim Tarihi", [
    ("İbn-i Sina", 10, "İbni Sina", "Avicenna"), ("Farabi", 10), ("Harezmi", 10, "El-Harezmi"), ("Biruni", 10, "El-Biruni"),
    ("Uluğ Bey", 30), ("Ali Kuşçu", 30), ("İbn-i Rüşd", 30, "İbni Rüşd", "Averroes"), ("Cezeri", 30, "El-Cezeri"),
    ("Takiyüddin", 60, "Takiyüddin Mehmed"), ("İbn Heysem", 60, "İbn-i Heysem", "Alhazen"), ("Razi", 60, "Ebubekir er-Razi"),
    ("Kindi", 60, "El-Kindi"), ("Battani", 60, "El-Battani"), ("Ömer Hayyam", 60, "Hayyam"), ("İbn Haldun", 30, "İbni Haldun"),
    ("Akşemseddin", 60), ("Nasreddin Tusi", 85, "Tusi"), ("Cabir bin Hayyan", 85, "Cabir"), ("Sabuncuoğlu Şerefeddin", 85),
    ("Kâşgarlı Mahmud", 30, "Kaşgarlı Mahmut", "Kaşgarlı"), ("Yusuf Has Hacib", 60, "Yusuf Has Hacip"), ("Fergani", 85, "El-Fergani"),
    ("Zehravi", 85, "Ebu'l-Kasım ez-Zehravi"), ("İbnü'n-Nefis", 85, "İbn Nefis"), ("Sabit bin Kurra", 85), ("Ebu'l-Vefa", 85, "Ebu'l Vefa Buzcani"),
    ("Kadızade-i Rumi", 100, "Kadızade Rumi"),
], v=[["bilim insan", "bilim adam", "matematik", "astronom", "hekim", "tıp", "filozof", "kimya", "fizik", "mühendis", "bilgin", "âlim", "alim",
       "dilbilim", "dil bilim", "sözlük", "coğrafya", "tarihçi", "botanik", "eczacı", "optik", "simya", "mucit", "düşünür"],
      ["islam", "müslüman", "arap", "fars", "türk", "iran", "endülüs", "abbasi", "karahanlı", "selçuklu", "horasan", "semerkant", "bağdat",
       "harezm", "timurlu", "osmanlı", "orta çağ", "(8|9|10|11|12|13|14|15)\\. yüzyıl"]])

istek("yunan-tanri", "Bir Yunan mitolojisi tanrısı ya da tanrıçası söyle", "Antik Çağ", [
    ("Zeus", 10), ("Poseidon", 10), ("Hades", 10), ("Athena", 10), ("Apollon", 10), ("Afrodit", 10, "Aphrodite"),
    ("Ares", 30), ("Hermes", 30), ("Artemis", 30), ("Hera", 30), ("Dionysos", 30), ("Demeter", 60), ("Hephaistos", 60),
    ("Hestia", 85), ("Persephone", 60), ("Eros", 30), ("Nike", 60), ("Hekate", 85), ("Tyche", 85), ("Eos", 85), ("Selene", 85),
    ("Helios", 60), ("Pan", 60), ("Nemesis", 85), ("Mnemosyne", 100),
], v=[["yunan mitoloji", "yunan tanrı", "olimpos"]])

istek("cin-hanedan", "Bir Çin hanedanı söyle", "Dünya Tarihi", [
    ("Ming Hanedanı", 10, "Ming"), ("Qing Hanedanı", 10, "Qing", "Çing", "Mançu"), ("Han Hanedanı", 10, "Han"), ("Tang Hanedanı", 10, "Tang"),
    ("Qin Hanedanı", 30, "Qin", "Çin Hanedanı"), ("Song Hanedanı", 30, "Song", "Sung"), ("Yuan Hanedanı", 30, "Yuan"), ("Zhou Hanedanı", 60, "Zhou", "Çu"),
    ("Shang Hanedanı", 60, "Shang"), ("Sui Hanedanı", 60, "Sui"), ("Jin Hanedanı", 85, "Jin"), ("Xia Hanedanı", 85, "Xia"),
    ("Kuzey Wei Hanedanı", 100, "Wei", "Tabgaç", "Tuoba Wei"),
], v=[["hanedan", "çin"]])

istek("ww2-lider", "2. Dünya Savaşı'ndan bir devlet adamı ya da komutan söyle", "2. Dünya Savaşı", [
    ("Winston Churchill", 10, "Churchill"), ("Franklin D. Roosevelt", 10, "Roosevelt"), ("Josef Stalin", 10, "Stalin"),
    ("Charles de Gaulle", 10, "de Gaulle"), ("Benito Mussolini", 10, "Mussolini"), ("Dwight D. Eisenhower", 30, "Eisenhower"),
    ("İsmet İnönü", 30, "İnönü"), ("Bernard Montgomery", 30, "Montgomery"), ("Erwin Rommel", 30, "Rommel"), ("Georgi Jukov", 30, "Jukov", "Zhukov"),
    ("Hirohito", 30), ("Harry S. Truman", 30, "Truman"), ("Douglas MacArthur", 30, "MacArthur"), ("George S. Patton", 60, "Patton"),
    ("Hideki Tojo", 60, "Tojo"), ("Isoroku Yamamoto", 60, "Yamamoto"), ("Chester Nimitz", 60, "Nimitz"), ("Çan Kay-şek", 60, "Chiang Kai-shek"),
    ("Josip Broz Tito", 60, "Tito"), ("Vyaçeslav Molotov", 60, "Molotov"), ("Konstantin Rokossovski", 85, "Rokossovski"),
    ("Philippe Pétain", 60, "Petain"), ("Erich von Manstein", 85, "Manstein"), ("Ivan Konev", 85, "Konev"), ("Claude Auchinleck", 100, "Auchinleck"),
], [("Atatürk", "Atatürk 1938'de vefat etti; 2. Dünya Savaşı 1939'da başladı.", "Mustafa Kemal Atatürk")],
    v=[["ii\\. dünya savaşı", "ikinci dünya savaşı"]])

istek("ww2-ulke", "2. Dünya Savaşı'nda tarafsız kalmış bir ülke söyle", "2. Dünya Savaşı", [
    ("Türkiye", 10), ("İsviçre", 10), ("İsveç", 10), ("İspanya", 30), ("Portekiz", 30), ("İrlanda", 30), ("Vatikan", 60),
    ("Lihtenştayn", 100, "Liechtenstein"), ("Andorra", 85), ("Afganistan", 85), ("Yemen", 85), ("İzlanda", 85),
], [("Almanya", "Almanya savaşın başlatıcısı olan Mihver devletiydi."), ("İtalya", "İtalya Mihver devletleri arasındaydı."),
    ("Polonya", "Polonya, 1 Eylül 1939'da Almanya'nın saldırısına uğradı ve savaşa girdi.")])

istek("roma-yapi", "Antik Roma'dan bir yapı ya da yer söyle", "Antik Çağ", [
    ("Kolezyum", 10, "Colosseum"), ("Pantheon", 10, "Panteon"), ("Forum Romanum", 30, "Roma Forumu"), ("Circus Maximus", 30),
    ("Hadrian Duvarı", 30, "Hadrian Suru"), ("Pont du Gard", 60), ("Caracalla Hamamları", 60, "Caracalla"), ("Titus Kemeri", 60),
    ("Konstantin Kemeri", 60), ("Appia Yolu", 60, "Via Appia"), ("Pompei", 30), ("Herculaneum", 85), ("Ostia Antica", 85, "Ostia"),
    ("Trajan Sütunu", 85), ("Ara Pacis", 85), ("Domus Aurea", 100, "Altın Ev"),
], v=[["antik roma", "roma imparatorluğu", "roma'daki", "roma mimari"]])

istek("bizans-yapi", "Bizans döneminden kalan bir yapı söyle", "Bizans", [
    ("Ayasofya", 10), ("Yerebatan Sarnıcı", 10, "Yerebatan"), ("Kariye", 30, "Khora Kilisesi", "Kariye Camii"),
    ("Theodosius Surları", 30, "İstanbul Surları", "Kara Surları"), ("Küçük Ayasofya", 30), ("Aya İrini", 30, "Hagia Eirene"),
    ("Binbirdirek Sarnıcı", 60, "Binbirdirek"), ("Valens Su Kemeri", 30, "Bozdoğan Kemeri"), ("Tekfur Sarayı", 60),
    ("Sümela Manastırı", 30, "Sümela"), ("Zeyrek Camii", 85, "Pantokrator"), ("Fethiye Camii", 85, "Pammakaristos"),
    ("Boukoleon Sarayı", 85, "Bukoleon"), ("Ravenna San Vitale", 85, "San Vitale"), ("Hipodrom", 30, "At Meydanı", "Sultanahmet Meydanı"),
    ("Mese Yolu", 100, "Mese"),
], [("Galata Kulesi", "Galata Kulesi'ni 1348'de Cenevizliler yaptı; Bizans yapısı değildir.", "Galata")], v=[["bizans"]])

istek("ipekyolu", "Tarihî İpek Yolu üzerindeki bir şehir söyle", "Kültürel Miras", [
    ("Semerkant", 10), ("Buhara", 10), ("İstanbul", 10), ("Hive", 30, "Hiva"), ("Merv", 60), ("Kaşgar", 30), ("Taşkent", 30),
    ("Herat", 60), ("Belh", 85), ("Otrar", 85), ("Tebriz", 60), ("Bağdat", 30), ("Konya", 30), ("Bursa", 30), ("Halep", 60),
    ("Şiyan", 60, "Xi'an", "Çang-an"), ("Turfan", 85), ("Dunhuang", 85), ("Kokand", 85), ("Ani", 60), ("Nişabur", 85),
    ("Urgenç", 100, "Köhne Urgenç", "Gürgenç"),
], v=[["ipek yolu", "şehir", "kent", "yerleşim"]])

istek("antik-tiyatro", "Türkiye'den bir antik tiyatro söyle (bulunduğu antik kentin adıyla)", "Kültürel Miras", [
    ("Aspendos", 10), ("Efes", 10), ("Bergama", 30, "Pergamon"), ("Hierapolis", 30, "Pamukkale"), ("Side", 30), ("Afrodisias", 30),
    ("Perge", 60), ("Milet", 60), ("Priene", 60), ("Termessos", 60), ("Patara", 60), ("Myra", 60), ("Kaş", 60, "Antiphellos"),
    ("Kibyra", 85), ("Laodikeia", 85), ("Nysa", 85), ("Sagalassos", 85), ("Letoon", 85), ("Arykanda", 85), ("Aizanoi", 85),
    ("Metropolis", 100),
], v=[["antik kent", "antik tiyatro", "arkeolojik", "ören yeri"], ["türkiye", "anadolu", " ili", "ilçesi"]])

istek("muze", "Türkiye'den bir müze söyle", "Kültürel Miras", [
    ("Topkapı Sarayı Müzesi", 10, "Topkapı Sarayı", "Topkapı"), ("Anadolu Medeniyetleri Müzesi", 10, "Anadolu Medeniyetleri"),
    ("İstanbul Arkeoloji Müzeleri", 10, "Arkeoloji Müzesi"), ("Anıtkabir", 30), ("Dolmabahçe Sarayı", 30, "Dolmabahçe"),
    ("Efes Müzesi", 30), ("Zeugma Mozaik Müzesi", 30, "Zeugma"), ("Antalya Müzesi", 30), ("Mevlana Müzesi", 30, "Mevlana"),
    ("Panorama 1453", 30), ("Rahmi Koç Müzesi", 60, "Rahmi M. Koç"), ("Bodrum Sualtı Arkeoloji Müzesi", 60, "Sualtı Arkeoloji"),
    ("Türk ve İslam Eserleri Müzesi", 60, "Türk İslam Eserleri"), ("Hatay Arkeoloji Müzesi", 60), ("Troya Müzesi", 60),
    ("Göbeklitepe Ören Yeri", 60, "Göbeklitepe"), ("Kariye Müzesi", 60), ("Masumiyet Müzesi", 85), ("Kahramanmaraş Müzesi", 85),
    ("Şanlıurfa Arkeoloji Müzesi", 60, "Şanlıurfa Müzesi"), ("Erimtan Arkeoloji Müzesi", 85, "Erimtan"), ("Sadberk Hanım Müzesi", 100, "Sadberk Hanım"),
], v=[["müze"]])

istek("tarihi-hamam-han", "Türkiye'den tarihî bir han ya da kervansaray söyle", "Kültürel Miras", [
    ("Sultanhanı Kervansarayı", 10, "Sultanhanı"), ("Koza Han", 10, "Koza Hanı"), ("Büyük Valide Han", 30),
    ("Rüstem Paşa Kervansarayı", 30, "Edirne Rüstem Paşa"), ("Ağzıkara Han", 30, "Ağzıkarahan"), ("Karatay Han", 30),
    ("Kızlarağası Hanı", 60, "Kızlarağası"), ("Kurşunlu Han", 60), ("Alara Han", 60), ("Hekimhan", 85),
    ("Emir Han", 60, "Bursa Emir Hanı"), ("Ekmekçioğlu Ahmet Paşa Kervansarayı", 85), ("Sarıhan", 60, "Sarı Han"),
    ("Öresin Han", 85), ("Kesik Köprü Hanı", 85), ("Taşhan", 60, "Taş Han"), ("Zazadin Hanı", 100, "Zazadin"),
], v=[["han", "kervansaray"]])

istek("osmanli-saray", "Osmanlı'dan kalma bir saray ya da köşk söyle", "Kültürel Miras", [
    ("Topkapı Sarayı", 10, "Topkapı"), ("Dolmabahçe Sarayı", 10, "Dolmabahçe"), ("Beylerbeyi Sarayı", 30, "Beylerbeyi"),
    ("Çırağan Sarayı", 30, "Çırağan"), ("Yıldız Sarayı", 30, "Yıldız"), ("Küçüksu Kasrı", 60, "Küçüksu"), ("Aynalıkavak Kasrı", 60, "Aynalıkavak"),
    ("Edirne Sarayı", 60, "Saray-ı Cedid-i Amire"), ("İshak Paşa Sarayı", 30, "İshak Paşa"), ("Ihlamur Kasrı", 60, "Ihlamur"),
    ("Maslak Kasırları", 85, "Maslak"), ("Feriye Sarayları", 85, "Feriye"), ("Adile Sultan Sarayı", 85, "Adile Sultan"),
    ("Sait Halim Paşa Yalısı", 85), ("Çinili Köşk", 60), ("Mecidiye Köşkü", 85), ("Sepetçiler Kasrı", 85),
    ("Hidiv Kasrı", 60, "Hıdiv Kasrı"), ("Kandilli Kasrı", 100, "Kandilli"),
], [("Tekfur Sarayı", "Tekfur Sarayı Bizans döneminden kalmadır (13. yüzyıl).")], v=[["saray", "köşk", "kasır", "kasr", "yalı"]])

istek("roma-tanri", "Bir Roma mitolojisi tanrısı söyle", "Antik Çağ", [
    ("Jüpiter", 10, "Jupiter"), ("Mars", 10), ("Venüs", 10, "Venus"), ("Neptün", 10, "Neptune"), ("Merkür", 30, "Mercurius"),
    ("Juno", 30), ("Minerva", 30), ("Diana", 30), ("Plüton", 30, "Pluto"), ("Satürn", 30, "Saturnus"), ("Vulcan", 60, "Vulcanus"),
    ("Janus", 60), ("Vesta", 60), ("Bacchus", 60, "Baküs"), ("Ceres", 60), ("Cupid", 30, "Cupido", "Kupid"), ("Fortuna", 85),
    ("Aurora", 85), ("Faunus", 85), ("Quirinus", 100),
], v=[["roma mitoloji", "roma tanrı"]])

istek("ww1-komutan", "1. Dünya Savaşı'ndan bir komutan ya da devlet adamı söyle", "1. Dünya Savaşı", [
    ("Mustafa Kemal", 10, "Atatürk"), ("Enver Paşa", 10, "Enver"), ("Kaiser II. Wilhelm", 10, "II. Wilhelm", "Wilhelm"),
    ("II. Nikolay", 30), ("Winston Churchill", 30, "Churchill"), ("Woodrow Wilson", 30, "Wilson"), ("Paul von Hindenburg", 30, "Hindenburg"),
    ("Liman von Sanders", 30, "Liman Paşa"), ("Cevat Paşa", 30, "Cevat Çobanlı"), ("Esat Paşa", 30, "Esat Bülkat"), ("Talat Paşa", 30),
    ("Cemal Paşa", 30), ("Fahrettin Paşa", 60, "Ömer Fahrettin Türkkan"), ("Ferdinand Foch", 60, "Foch"), ("Erich Ludendorff", 60, "Ludendorff"),
    ("Georges Clemenceau", 60, "Clemenceau"), ("David Lloyd George", 60, "Lloyd George"), ("Franz Joseph", 60, "I. Franz Joseph"),
    ("Douglas Haig", 85, "Haig"), ("Edmund Allenby", 60, "Allenby"), ("Charles Townshend", 85, "Townshend"), ("Halil Kut", 60, "Halil Paşa"),
    ("Colmar von der Goltz", 85, "Goltz Paşa"), ("Mehmet Şefik Aker", 85, "Şefik Aker"), ("Vehip Paşa", 100, "Vehip Kaçı"),
], v=[["i\\. dünya savaşı", "birinci dünya savaşı"]])

istek("ilk-musluman-turk", "Türklerin Müslüman olmasında ya da İslam'ın yayılmasında rol oynayan bir Türk hükümdarı söyle", "Türk-İslam Devletleri", [
    ("Satuk Buğra Han", 10, "Satuk Buğra"), ("Alparslan", 10), ("Tuğrul Bey", 10), ("Gazneli Mahmud", 10, "Sultan Mahmud"),
    ("Selçuk Bey", 30), ("Melikşah", 30), ("Sencer", 30), ("Alp Tegin", 60), ("Sebük Tegin", 60, "Sebüktegin"),
    ("Baytaş Musa", 100, "Musa bin Satuk", "Musa Han"),
], v=[["karahanlı", "gazneli", "selçuklu", "altın orda", "ilhanlı", "çağatay"], ["hükümdar", "han", "sultan", "kağan", "bey"]])

istek("cumhuriyet-olay", "Türkiye Cumhuriyeti tarihinden önemli bir olay söyle (1923-1960)", "Cumhuriyet Tarihi", [
    ("Cumhuriyetin İlanı", 10, "Cumhuriyet"), ("Lozan Antlaşması", 10, "Lozan"), ("Harf İnkılabı", 10), ("Soyadı Kanunu", 10),
    ("Hatay'ın Anavatana Katılması", 30, "Hatay", "Hatay Meselesi"), ("Montrö Boğazlar Sözleşmesi", 30, "Montrö"),
    ("Menemen Olayı", 30, "Menemen"), ("Şeyh Said İsyanı", 30, "Şeyh Said"), ("Takrir-i Sükun Kanunu", 60, "Takrir-i Sükun"),
    ("Serbest Cumhuriyet Fırkası", 60, "Serbest Fırka"), ("Terakkiperver Cumhuriyet Fırkası", 60, "Terakkiperver"),
    ("Balkan Antantı", 60, "Balkan Paktı"), ("Sadabat Paktı", 60, "Sadabat"), ("Varlık Vergisi", 60), ("Köy Enstitüleri", 30),
    ("Çok Partili Hayata Geçiş", 30, "Demokrat Parti'nin Kuruluşu", "1950 Seçimleri"), ("NATO'ya Giriş", 30, "NATO"),
    ("Kore Savaşı", 30, "Kore"), ("Musul Meselesi", 60, "Musul"), ("İzmir Suikastı Girişimi", 100, "İzmir Suikastı"),
    ("Ağrı İsyanları", 85, "Ağrı İsyanı"),
], v=[["türkiye", "türk"], ["192", "193", "194", "195", "cumhuriyet", "kanun", "antlaşma", "isyan", "olay", "parti", "fırka", "seçim"]])


# ================= EK İSTEKLER 2 =================
istek("oguz-boy", "24 Oğuz boyundan birini söyle", "İlk Türk Devletleri", [
    ("Kayı", 10), ("Kınık", 10), ("Bayındır", 30), ("Avşar", 30, "Afşar"), ("Salur", 30, "Salgur"), ("Çepni", 30), ("Bayat", 60),
    ("Eymür", 60), ("Yazır", 60), ("Döğer", 60), ("Peçenek", 60), ("Kızık", 85), ("Karkın", 85), ("Alayuntlu", 85, "Ala-yuntlu"),
    ("Yüreğir", 85), ("İğdir", 85), ("Büğdüz", 85), ("Yıva", 85), ("Alkaevli", 85, "Alka-evli"), ("Karaevli", 85, "Kara-evli"),
    ("Begdili", 85, "Beğdili"), ("Çavuldur", 85), ("Dodurga", 85), ("Yaparlı", 100),
])

istek("hanedan-kadin", "Osmanlı hanedanından bir sultan hanım ya da şehzade söyle", "Osmanlı", [
    ("Hürrem Sultan", 10, "Hürrem", "Roksolana"), ("Kösem Sultan", 10, "Kösem"), ("Cem Sultan", 10, "Cem"), ("Şehzade Mustafa", 10),
    ("Mihrimah Sultan", 30, "Mihrimah"), ("Şehzade Bayezid", 30), ("Hafsa Sultan", 30, "Ayşe Hafsa Sultan"), ("Mahidevran Sultan", 30, "Mahidevran"),
    ("Nilüfer Hatun", 30, "Nilüfer"), ("Şehzade Cihangir", 60, "Cihangir"), ("Turhan Hatice Sultan", 60, "Turhan Sultan"),
    ("Nurbanu Sultan", 60, "Nurbanu"), ("Safiye Sultan", 60), ("Bezmiâlem Valide Sultan", 60, "Bezmialem"), ("Mara Hatun", 60),
    ("Pertevniyal Valide Sultan", 85, "Pertevniyal"), ("Gülbahar Hatun", 85), ("Şehzade Korkut", 100, "Korkut"),
], v=[["şehzade", "valide sultan", "haseki", "osmanlı hanedanı", "osmanlı padişahlarının eşleri", "osmanlı prenses", "osmanlı sultan"]])

istek("tbmm-antlasma", "TBMM Hükümeti'nin Kurtuluş Savaşı yıllarında imzaladığı bir antlaşma söyle", "Kurtuluş Savaşı", [
    ("Mudanya Ateşkes Antlaşması", 10, "Mudanya"), ("Lozan Barış Antlaşması", 10, "Lozan"), ("Gümrü Antlaşması", 30, "Gümrü"),
    ("Moskova Antlaşması", 30, "Moskova"), ("Kars Antlaşması", 30, "Kars"), ("Ankara Antlaşması", 30, "Ankara"),
    ("Ukrayna Antlaşması", 100, "Ukrayna"),
], [("Sevr Antlaşması", "Sevr'i 1920'de İstanbul Hükümeti imzaladı; TBMM tanımadı ve hiç yürürlüğe girmedi.", "Sevr"),
    ("Mondros Ateşkes Antlaşması", "Mondros'u 1918'de Osmanlı Devleti imzaladı; TBMM o zaman henüz açılmamıştı.", "Mondros")])

istek("destan", "Bir Türk destanı söyle", "Kültür Tarihi", [
    ("Oğuz Kağan Destanı", 10, "Oğuz Kağan"), ("Ergenekon Destanı", 10, "Ergenekon"), ("Manas Destanı", 10, "Manas"),
    ("Dede Korkut Hikâyeleri", 10, "Dede Korkut"), ("Bozkurt Destanı", 30, "Bozkurt"), ("Türeyiş Destanı", 30, "Türeyiş"),
    ("Göç Destanı", 30, "Göç"), ("Alp Er Tunga Destanı", 30, "Alp Er Tunga"), ("Köroğlu Destanı", 30, "Köroğlu"),
    ("Battal Gazi Destanı", 30, "Battal Gazi", "Battalname"), ("Yaratılış Destanı", 60, "Yaratılış"), ("Satuk Buğra Han Destanı", 60),
    ("Danişmendname", 60), ("Saltukname", 60), ("Şu Destanı", 100, "Şu"),
], v=[["destan"]])

istek("eser-kitap", "Türk-İslam ya da Osmanlı tarihinden ünlü bir eser (kitap) söyle", "Kültür Tarihi", [
    ("Kutadgu Bilig", 10), ("Divanü Lügati't-Türk", 10, "Divan-ı Lügatit Türk", "Divanü Lügatit Türk"), ("Seyahatname", 10),
    ("Atabetü'l-Hakayık", 30, "Atabetül Hakayık"), ("Divan-ı Hikmet", 30), ("Siyasetname", 30), ("Mukaddime", 30),
    ("Kitab-ı Bahriye", 30), ("Cihannüma", 30), ("El-Kanun fi't-Tıb", 30, "Kanun", "Tıp Kanunu"), ("Muhakemetü'l-Lügateyn", 60),
    ("Kabusname", 60), ("Mesnevi", 30), ("Leyla ile Mecnun", 30), ("Hüsn ü Aşk", 60), ("Tevarih-i Al-i Osman", 60),
    ("Keşfü'z-Zünun", 85, "Keşfüzzünun"), ("Cerrahiyetü'l-Haniyye", 85), ("Cami'üt-Tevarih", 100, "Camiüttevarih"),
], v=[["eser", "kitap", "yapıt", "sözlük", "seyahatname", "divan", "mesnevi"]])

istek("osmanli-ordu", "Osmanlı ordusundan bir birlik ya da asker sınıfı söyle", "Osmanlı", [
    ("Yeniçeri", 10, "Yeniçeri Ocağı"), ("Sipahi", 10, "Tımarlı Sipahi"), ("Akıncı", 10, "Akıncılar"), ("Kapıkulu", 30, "Kapıkulu Askerleri"),
    ("Topçu Ocağı", 30, "Topçu"), ("Nizam-ı Cedid", 30), ("Cebeci", 60, "Cebeci Ocağı"), ("Humbaracı", 60, "Humbaracı Ocağı"),
    ("Lağımcı", 60), ("Azap", 60, "Azaplar"), ("Asakir-i Mansure-i Muhammediye", 60, "Asakir-i Mansure"), ("Hamidiye Alayları", 60),
    ("Yaya", 60, "Yaya ve Müsellem"), ("Müsellem", 85), ("Sekban", 85, "Seğmen"), ("Deli", 85, "Deliler"), ("Beşli", 85),
    ("Sakka", 85, "Sakalar"), ("Garipler", 100, "Garip Bölüğü"),
], v=[["osmanlı"], ["ordu", "asker", "ocak", "birlik"]])

istek("tarihi-kadin", "Türk tarihinden ünlü bir kadın söyle", "Kültür Tarihi", [
    ("Halide Edib Adıvar", 10, "Halide Edip"), ("Nene Hatun", 10), ("Kara Fatma", 10, "Fatma Seher Erden"), ("Sabiha Gökçen", 10),
    ("Zübeyde Hanım", 10), ("Hürrem Sultan", 10, "Hürrem"), ("Kösem Sultan", 30, "Kösem"), ("Fatma Aliye", 30), ("Afet İnan", 30),
    ("Latife Uşaklıgil", 30, "Latife Hanım"), ("Tomris Hatun", 30, "Tomris"), ("Şerife Bacı", 30), ("Müfide İlhan", 60),
    ("Mihri Hatun", 60), ("Nilüfer Hatun", 60), ("Bilge Hatun", 85), ("Gevher Nesibe", 60), ("Halime Çavuş", 60),
    ("Nezihe Muhiddin", 100),
], v=[["kadın"], ["türk", "osmanlı"]])

istek("ressam", "Bir Türk ya da Osmanlı ressamı (veya nakkaşı) söyle", "Kültür Tarihi", [
    ("Osman Hamdi Bey", 10, "Osman Hamdi"), ("Şeker Ahmet Paşa", 30), ("İbrahim Çallı", 30, "Çallı"), ("Abidin Dino", 30),
    ("Bedri Rahmi Eyüboğlu", 30, "Bedri Rahmi"), ("Fikret Mualla", 30), ("Hoca Ali Rıza", 30), ("Matrakçı Nasuh", 30, "Matrakçı"),
    ("Levni", 30), ("Fahrelnissa Zeid", 60), ("Nurullah Berk", 60), ("Hale Asaf", 60), ("Nakkaş Osman", 60),
    ("Hüseyin Avni Lifij", 60), ("Nuri İyem", 60), ("Feyhaman Duran", 85), ("Halil Paşa", 85), ("Ali Avni Çelebi", 85),
    ("Mihri Müşfik", 85), ("Avni Arbaş", 85), ("Cemal Tollu", 85), ("Turgut Zaim", 85), ("Neşet Günal", 85), ("Süleyman Seyyid", 100),
], v=[["ressam", "nakkaş", "minyatür"]])

istek("osmanli-oncesi-savas", "Osmanlı öncesi Türk tarihinden bir savaş söyle (1300'den önce)", "Türk Tarihi", [
    ("Malazgirt Meydan Muharebesi", 10, "Malazgirt"), ("Talas Savaşı", 10, "Talas"), ("Dandanakan Savaşı", 10, "Dandanakan"),
    ("Miryokefalon Savaşı", 10, "Miryokefalon"), ("Kösedağ Savaşı", 10, "Kösedağ"), ("Pasinler Savaşı", 30, "Pasinler"),
    ("Katvan Savaşı", 30, "Katvan"), ("Ayn Calut Savaşı", 60, "Ayn Calut"), ("Dorylaion Muharebesi", 60, "Dorylaion"),
    ("Hıttin Savaşı", 60, "Hıttin"), ("Ereğli Muharebesi", 85, "Ereğli"), ("Yassıçemen Savaşı", 100, "Yassıçemen"),
], v=[["muharebe", "savaş"], ["selçuklu", "türk", "göktürk", "harzemşah", "karahanlı", "gazneli", "memlük", "hun", "abbasi", "zengi", "eyyubi"]])

istek("avrupa-olay", "Avrupa tarihinden önemli bir olay ya da dönem söyle", "Avrupa Tarihi", [
    ("Fransız İhtilali", 10, "Fransız Devrimi"), ("Rönesans", 10), ("Reform", 10, "Reform Hareketleri"), ("Sanayi İnkılabı", 10, "Sanayi Devrimi"),
    ("Coğrafi Keşifler", 10), ("Amerikan Bağımsızlık Savaşı", 30), ("Ekim Devrimi", 30, "Bolşevik İhtilali", "Rus Devrimi"),
    ("Magna Carta", 30), ("Kırım Savaşı", 30), ("Aydınlanma Çağı", 30, "Aydınlanma"), ("Matbaanın İcadı", 30, "Matbaa"),
    ("1848 Devrimleri", 60, "Milletler Baharı"), ("Otuz Yıl Savaşları", 60), ("Yüzyıl Savaşları", 60), ("Westfalya Barışı", 60, "Vestfalya"),
    ("Viyana Kongresi", 60), ("İtalyan Birliği", 60), ("Alman Birliği", 60), ("Yedi Yıl Savaşları", 85), ("Şanlı Devrim", 85),
    ("Paris Komünü", 85), ("Güller Savaşı", 85), ("Hus Savaşları", 100, "Hussit Savaşları"),
], v=[["avrupa", "devrim", "savaş", "dönem", "fransa", "ingiltere", "almanya", "italya", "rusya", "antlaşma", "kongre"]])

istek("antik-yazar", "Antik Yunan ya da Roma'dan bir tarihçi, şair ya da yazar söyle", "Antik Çağ", [
    ("Herodot", 10, "Herodotos"), ("Homeros", 10, "Homer"), ("Thukydides", 30, "Tukidides"), ("Ksenophon", 30, "Ksenofon"),
    ("Strabon", 30), ("Vergilius", 30, "Virgil"), ("Ovidius", 60, "Ovid"), ("Plutarkhos", 60, "Plutark"), ("Polybios", 60),
    ("Tacitus", 60), ("Livius", 60, "Titus Livius"), ("Aiskhylos", 60, "Eshilos"), ("Sofokles", 60), ("Euripides", 60),
    ("Aristofanes", 60), ("Sappho", 60, "Safo"), ("Suetonius", 85), ("Pausanias", 85), ("Arrianos", 85), ("Diodoros", 85),
    ("Iosephus", 85, "Josephus"), ("Ammianus Marcellinus", 100),
], v=[["tarihçi", "yazar", "şair", "coğrafyacı", "oyun yazarı"], ["antik", "yunan", "roma", "latin"]])

istek("kurtulus-belge", "Kurtuluş Savaşı yıllarında yayımlanan bir genelge, bildiri ya da kanun söyle", "Kurtuluş Savaşı", [
    ("Amasya Genelgesi", 10, "Amasya Tamimi"), ("Misak-ı Milli", 10, "Misakımilli"), ("Havza Genelgesi", 30, "Havza"),
    ("Teşkilat-ı Esasiye Kanunu", 30, "1921 Anayasası", "Teşkilatı Esasiye"), ("Tekâlif-i Milliye Emirleri", 30, "Tekalif-i Milliye"),
    ("Saltanatın Kaldırılması", 30), ("Erzurum Kongresi Beyannamesi", 60), ("Sivas Kongresi Beyannamesi", 60),
    ("Başkomutanlık Kanunu", 60), ("Hıyanet-i Vataniye Kanunu", 60), ("İstiklal Mahkemeleri Kanunu", 60, "İstiklal Mahkemeleri"),
    ("Firariler Hakkında Kanun", 100, "Firari Asker Kanunu"),
], v=[["kurtuluş savaşı", "genelge", "kanun", "bildiri", "tbmm", "anayasa"]])

istek("osmanli-sehir-bugun", "Bir zamanlar Osmanlı'ya ait olup bugün başka ülkede kalan bir şehir söyle", "Osmanlı", [
    ("Selanik", 10), ("Bağdat", 10), ("Şam", 10), ("Kudüs", 10), ("Mekke", 10), ("Medine", 10), ("Saraybosna", 30), ("Üsküp", 30),
    ("Belgrad", 30), ("Budin", 30, "Budapeşte"), ("Kahire", 30), ("Halep", 30), ("Musul", 30), ("Kerkük", 30), ("Beyrut", 30),
    ("Trablusgarp", 30, "Trablus"), ("Cezayir", 30), ("Tunus", 30), ("Lefkoşa", 30), ("Atina", 60), ("Sofya", 60), ("Rodos", 60),
    ("Batum", 60), ("Manastır", 60, "Bitola"), ("Priştine", 60), ("Prizren", 60), ("Filibe", 60, "Plovdiv"), ("Varna", 60),
    ("Mostar", 60), ("Basra", 60), ("Cidde", 60), ("Sana", 85), ("Aden", 85), ("Ohri", 85), ("Yanya", 85), ("İşkodra", 85),
    ("Kandiye", 100, "Heraklion"),
], v=[["şehir", "kent", "yerleşim", "başkent"]])

istek("hakan", "İslamiyet öncesi Türk tarihinden bir hükümdar (kağan, han) söyle", "İlk Türk Devletleri", [
    ("Mete Han", 10, "Mete", "Motun"), ("Attila", 10, "Atilla"), ("Bumin Kağan", 10, "Bumin"), ("Bilge Kağan", 10),
    ("İstemi Yabgu", 30, "İstemi"), ("İlteriş Kutluk Kağan", 30, "Kutluk Kağan"), ("Kapgan Kağan", 60, "Kapgan"),
    ("Teoman", 60, "Tuman"), ("Balamir", 60, "Balamber"), ("Bayan Çor", 60, "Moyunçur"), ("Mukan Kağan", 60, "Mukan"),
    ("Bayan Kağan", 60, "Bayan"), ("Bögü Kağan", 85), ("Uldız", 85, "Uldin"), ("Dengizik", 85), ("İrnek", 85),
    ("Kubrat Han", 85, "Kubrat"), ("Asparuh", 85), ("Tardu", 100, "Tardu Kağan"),
], v=[["hükümdar", "kağan", "han"], ["türk", "hun", "göktürk", "uygur", "avar", "bulgar", "hazar"]])

istek("anadolu-tanri", "Antik Anadolu'da tapılan bir tanrı ya da tanrıça söyle", "Antik Çağ", [
    ("Kibele", 10, "Kybele", "Kubaba"), ("Artemis", 30, "Efes Artemisi"), ("Teşup", 30, "Teşub"), ("Haldi", 60), ("Hepat", 60),
    ("Men", 60), ("Attis", 60), ("Apollon", 30), ("Leto", 85), ("Sabazios", 85), ("Telipinu", 85),
    ("Arinna Güneş Tanrıçası", 85, "Arinna"), ("Şarruma", 85), ("Tarhunt", 100, "Tarhunta"),
], v=[["tanrı", "mitoloji", "din"], ["hitit", "frig", "urartu", "anadolu", "luvi", "hurri", "yunan"]])

istek("ataturk-eser", "Atatürk'ün yazdığı bir eser söyle", "Atatürk", [
    ("Nutuk", 10, "Söylev"), ("Geometri", 30), ("Medeni Bilgiler", 60), ("Zabit ve Kumandan ile Hasbıhal", 60, "Zabit ve Kumandan"),
    ("Takımın Muharebe Talimi", 85), ("Bölüğün Muharebe Talimi", 85), ("Cumalı Ordugâhı", 85, "Cumalı Ordugahı"),
    ("Arıburnu Muharebeleri Raporu", 85, "Arıburnu Muharebeleri"), ("Tâbiye Meselesinin Halli", 100, "Taktik Problemi"),
])

istek("ronesans", "Rönesans döneminden bir sanatçı söyle", "Avrupa Tarihi", [
    ("Leonardo da Vinci", 10, "Leonardo"), ("Michelangelo", 10), ("Rafael", 10, "Raffaello"), ("Donatello", 30), ("Botticelli", 30, "Sandro Botticelli"),
    ("Tiziano", 60, "Titian"), ("Albrecht Dürer", 60, "Dürer"), ("Brunelleschi", 60), ("Giotto", 60), ("Jan van Eyck", 60, "Van Eyck"),
    ("Hieronymus Bosch", 85, "Bosch"), ("Pieter Bruegel", 85, "Bruegel"), ("Masaccio", 85), ("Piero della Francesca", 85), ("Ghiberti", 85),
    ("Gentile Bellini", 100, "Bellini"),
], v=[["ressam", "heykeltıraş", "rönesans", "mimar", "sanatçı"]])

istek("ataturk-sehir", "Mustafa Kemal'in 1919-1922 arasında bulunduğu bir şehir söyle", "Atatürk", [
    ("Samsun", 10), ("Havza", 10), ("Amasya", 10), ("Erzurum", 10), ("Sivas", 10), ("Ankara", 10), ("İzmir", 10),
    ("Afyonkarahisar", 30, "Afyon", "Kocatepe"), ("Kayseri", 30), ("Bursa", 30), ("Eskişehir", 60), ("Polatlı", 60), ("Konya", 60),
    ("Kütahya", 60), ("Mudanya", 60), ("Tokat", 60), ("Kırşehir", 85), ("Mucur", 85), ("Uşak", 85), ("Hacıbektaş", 100),
])

istek("alfabe", "Türklerin tarih boyunca kullandığı bir alfabe söyle", "Kültür Tarihi", [
    ("Göktürk Alfabesi", 10, "Göktürk", "Orhun", "Kök Türk"), ("Arap Alfabesi", 10, "Arap"), ("Latin Alfabesi", 10, "Latin"),
    ("Uygur Alfabesi", 10, "Uygur"), ("Kiril Alfabesi", 30, "Kiril"), ("Soğd Alfabesi", 60, "Soğd"), ("Brahmi Alfabesi", 85, "Brahmi"),
    ("Grek Harfli Türkçe", 85, "Karamanlıca", "Yunan"), ("Ermeni Harfli Türkçe", 85, "Ermeni"), ("Süryani Alfabesi", 85, "Süryani"),
    ("İbrani Alfabesi", 85, "İbrani"), ("Mani Alfabesi", 100, "Mani"),
])

istek("osmanli-unvan", "Osmanlı'da bir devlet görevi ya da unvan söyle", "Osmanlı", [
    ("Sadrazam", 10, "Vezir-i Azam"), ("Vezir", 10), ("Şeyhülislam", 10), ("Kadı", 10), ("Kaptan-ı Derya", 30), ("Kazasker", 30),
    ("Defterdar", 30), ("Nişancı", 30), ("Beylerbeyi", 30), ("Sancakbeyi", 30), ("Yeniçeri Ağası", 30), ("Reisülküttap", 60),
    ("Subaşı", 60), ("Muhtesip", 60), ("Lala", 60), ("Kethüda", 85), ("Çavuşbaşı", 85), ("Kapı Ağası", 85),
    ("Darüssaade Ağası", 85, "Kızlar Ağası"), ("Mirahur", 100),
], v=[["osmanlı"], ["unvan", "rütbe", "makam", "görev", "yönetim", "memur", "sınıf", "devlet"]])

istek("cumhuriyet-yapi", "Cumhuriyet'in ilk yıllarından (1923-1950) bir yapı söyle", "Cumhuriyet Tarihi", [
    ("Anıtkabir", 10), ("I. TBMM Binası", 30, "Birinci Meclis", "Kurtuluş Savaşı Müzesi"), ("II. TBMM Binası", 60, "Cumhuriyet Müzesi"),
    ("Ankara Garı", 30), ("Çankaya Köşkü", 30), ("Ankara Palas", 60), ("Etnografya Müzesi", 60), ("Gazi Eğitim Enstitüsü", 85),
    ("Ankara Opera Binası", 60, "Opera Binası"), ("Ankara Sergievi", 100, "Sergievi"),
], [("Haydarpaşa Garı", "Haydarpaşa Garı 1908'de, Osmanlı döneminde açıldı.")], v=[["ankara", "cumhuriyet", "türkiye", "1920", "1930"], ["yapı", "bina", "köşk", "gar", "müze", "anıt", "sarayı"]])

istek("antik-imparatorluk", "Antik dünyadan bir imparatorluk ya da büyük devlet söyle", "Antik Çağ", [
    ("Roma İmparatorluğu", 10, "Roma"), ("Pers İmparatorluğu", 10, "Pers", "Persler"), ("Makedonya Krallığı", 10, "Makedonya", "Büyük İskender İmparatorluğu"),
    ("Antik Mısır", 10, "Mısır"), ("Asur İmparatorluğu", 30, "Asur"), ("Babil", 30), ("Hitit İmparatorluğu", 30, "Hititler"),
    ("Sasani İmparatorluğu", 30, "Sasaniler"), ("Ahameniş İmparatorluğu", 30, "Ahamenişler"), ("Akad İmparatorluğu", 60, "Akad"),
    ("Part İmparatorluğu", 60, "Partlar"), ("Selevkos İmparatorluğu", 60, "Selevkoslar"), ("Kartaca", 60), ("Han Hanedanı", 60),
    ("Ptolemaios Krallığı", 85, "Ptolemaioslar"), ("Maurya İmparatorluğu", 85, "Maurya"), ("Kuşan İmparatorluğu", 85, "Kuşanlar"),
    ("Aksum Krallığı", 85, "Aksum"), ("Palmira İmparatorluğu", 100, "Palmira"),
], v=[["imparatorluk", "krallık", "devlet", "hanedan", "uygarlık"]])

istek("hacli-musluman", "Haçlılara karşı savaşmış bir Müslüman/Türk hükümdar ya da komutan söyle", "Haçlı Seferleri", [
    ("Selahaddin Eyyubi", 10, "Selahaddin"), ("I. Kılıç Arslan", 10, "Kılıç Arslan"), ("Nureddin Zengi", 30, "Nureddin"),
    ("İmadeddin Zengi", 30, "Zengi"), ("Baybars", 30, "Sultan Baybars"), ("Yıldırım Bayezid", 30), ("II. Murad", 30),
    ("Kutuz", 60), ("Kalavun", 60), ("I. Mesud", 60), ("Danişmend Gazi", 60, "Melik Danişmend"), ("Kürboğa", 60, "Kerboğa"),
    ("Yağısıyan", 85), ("Eşref Halil", 85, "Halil"), ("İlgazi", 85), ("Belek Gazi", 85, "Belek"), ("Tuğtekin", 85),
    ("Mevdud", 100),
], v=[["haçlı"]])

istek("padisah-lakap", "Bir Osmanlı padişahının lakabını söyle", "Osmanlı", [
    ("Fatih", 10), ("Yavuz", 10), ("Kanuni", 10), ("Yıldırım", 10), ("Çelebi", 30), ("Hüdavendigar", 30), ("Deli", 30, "Deli İbrahim"),
    ("Avcı", 30, "Avcı Mehmed"), ("Genç", 30, "Genç Osman"), ("Sarı", 60, "Sarı Selim"), ("Bağdat Fatihi", 60), ("Veli", 60),
    ("Ulu Hakan", 60), ("Adli", 85), ("Kambur", 100, "Kambur Mahmud"),
])

istek("sufi", "Türk-İslam tarihinden bir mutasavvıf (tasavvuf önderi) söyle", "Kültür Tarihi", [
    ("Mevlana", 10, "Mevlana Celaleddin Rumi", "Rumi"), ("Yunus Emre", 10), ("Hacı Bektaş-ı Veli", 10, "Hacı Bektaş"),
    ("Ahmed Yesevi", 10, "Hoca Ahmet Yesevi"), ("Şems-i Tebrizi", 30, "Şems"), ("Hacı Bayram-ı Veli", 30, "Hacı Bayram"),
    ("Şeyh Edebali", 30, "Edebali"), ("Ahi Evran", 30), ("Akşemseddin", 30), ("Sultan Veled", 60), ("Sarı Saltuk", 60),
    ("Somuncu Baba", 60), ("Aziz Mahmud Hüdayi", 60), ("Taptuk Emre", 85), ("Abdal Musa", 85), ("Şeyh Şaban-ı Veli", 85),
    ("Niyazi-i Mısri", 85), ("Kaygusuz Abdal", 85), ("Geyikli Baba", 100),
], v=[["sufi", "mutasavvıf", "tasavvuf", "şeyh", "derviş", "evliya", "tarikat"]])

istek("mezhep-kutsal-yer", "Türkiye'de tarihî bir kilise ya da manastır söyle", "Kültürel Miras", [
    ("Sümela Manastırı", 10, "Sümela"), ("Ayasofya", 10), ("Akdamar Kilisesi", 10, "Akdamar"), ("Kariye", 30, "Khora"),
    ("Aya İrini", 30), ("Meryem Ana Evi", 30), ("Aziz Nikolaos Kilisesi", 30, "Noel Baba Kilisesi", "Aziz Nikola"),
    ("Saint Pierre Kilisesi", 30, "Senpiyer Kilisesi"), ("Göreme Açık Hava Müzesi", 30, "Göreme Kiliseleri"),
    ("Mor Gabriel Manastırı", 60, "Mor Gabriel"), ("Deyrulzafaran Manastırı", 60, "Deyrulzafaran"), ("Aya Yorgi", 60),
    ("Bulgar Demir Kilisesi", 60, "Sveti Stefan"), ("Aziz Antuan Kilisesi", 60, "Sent Antuan"), ("Ani Katedrali", 60),
    ("Alahan Manastırı", 85, "Alahan"), ("Ihlara Vadisi Kiliseleri", 60, "Ihlara"), ("Tokalı Kilise", 85), ("Karanlık Kilise", 85),
    ("Aziz Yuhanna Bazilikası", 60, "St. Jean"), ("Vazelon Manastırı", 100, "Vazelon"),
], v=[["kilise", "manastır", "bazilika", "katedral"]])


istek("kurucu", "Bir Türk devletinin kurucusunu söyle", "Türk Tarihi", [
    ("Osman Gazi", 10, "Osman Bey"), ("Tuğrul Bey", 10, "Tuğrul"), ("Mete Han", 10, "Mete"), ("Bumin Kağan", 10, "Bumin"),
    ("Timur", 10, "Aksak Timur"), ("Mustafa Kemal Atatürk", 10, "Atatürk"), ("Babür Şah", 30, "Babür"),
    ("Kutalmışoğlu Süleyman Şah", 30, "Süleyman Şah"), ("Bilge Kül Kadır Han", 60), ("Alp Tegin", 60, "Alptegin"),
    ("Ahmed bin Tolun", 60, "İbn Tolun"), ("Danişmend Gazi", 60), ("Artuk Bey", 60, "Artuk"), ("Kutlu Bilge Kül Kağan", 85),
    ("Kara Yusuf", 85), ("Kara Yülük Osman", 85, "Kara Osman"), ("Aybek", 85, "İzzeddin Aybek"), ("Anuştegin", 100, "Anuş Tegin"),
], v=[["kurucu", "hükümdar", "kağan", "sultan", "han", "bey", "hanedan"]])

istek("hattat", "Bir Osmanlı hattatı söyle", "Kültür Tarihi", [
    ("Hafız Osman", 10), ("Şeyh Hamdullah", 30, "Şeyh Hamdullah Efendi"), ("Mustafa Rakım", 60, "Mustafa Râkım"),
    ("Hattat Hamid Aytaç", 60, "Hamid Aytaç"), ("Kazasker Mustafa İzzet", 85, "Mustafa İzzet Efendi"), ("Mehmed Şevki", 85, "Mehmed Şevki Efendi"),
    ("Yesarizade Mustafa İzzet", 85, "Yesarizade"), ("Sami Efendi", 85), ("Ahmed Karahisari", 100, "Karahisari"),
], v=[["hattat", "hat sanat", "hat sanatçı"]])

istek("calgi", "Geleneksel bir Türk çalgısı söyle", "Kültür Tarihi", [
    ("Bağlama", 10, "Saz"), ("Ney", 10), ("Kanun", 10), ("Ud", 10), ("Davul", 10), ("Zurna", 10), ("Darbuka", 10),
    ("Kemençe", 30), ("Def", 30), ("Kaval", 30), ("Kopuz", 30), ("Tulum", 60), ("Cura", 60), ("Mey", 60), ("Tanbur", 60),
    ("Santur", 60), ("Rebap", 85), ("Çeng", 85), ("Sipsi", 85), ("Kabak Kemane", 85), ("Çöğür", 85), ("Iklığ", 100, "Iklığ"),
], v=[["çalgı", "müzik aleti", "enstrüman", "telli", "nefesli", "vurmalı"]])

# ---------- ek istekler (tools/kazi_ek.py) ----------
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "kazi_ek.py"), encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "kazi_ek2.py"), encoding="utf-8").read())

# ---------- sık karıştırılan ama yanlış cevaplar (açıklamalı) ----------
BB = "Başbakandı; hükümdar değildi."
EK_TUZAK = {
    "ingiliz-hukumdar": [
        ("Winston Churchill", "Churchill Birleşik Krallık başbakanıydı; hükümdar (kral ya da kraliçe) değildi.", "Churchill"),
        ("Margaret Thatcher", "Thatcher " + BB, "Thatcher"), ("Tony Blair", "Blair " + BB, "Blair"),
        ("Boris Johnson", "Johnson " + BB), ("David Lloyd George", "Lloyd George " + BB, "Lloyd George"),
        ("Neville Chamberlain", "Chamberlain " + BB, "Chamberlain"), ("Benjamin Disraeli", "Disraeli " + BB, "Disraeli"),
        ("William Gladstone", "Gladstone " + BB, "Gladstone"), ("Rishi Sunak", "Sunak " + BB, "Sunak"),
        ("Prenses Diana", "Diana Galler Prensesiydi; hiç hükümdar olmadı.", "Diana", "Lady Diana"),
        ("Oliver Cromwell", "Cromwell krallığı kaldırıp Lord Koruyucu oldu; kral olmadı.", "Cromwell"),
    ],
    "abd-baskan": [
        ("Benjamin Franklin", "Franklin kurucu babalardandı ama hiç başkan olmadı.", "Franklin"),
        ("Alexander Hamilton", "Hamilton Hazine Bakanıydı; başkan olmadı.", "Hamilton"),
        ("Martin Luther King", "Martin Luther King sivil haklar önderiydi; başkan olmadı.", "Martin Luther King Jr."),
        ("Kamala Harris", "Harris başkan yardımcısıydı; başkan olmadı.", "Harris"),
        ("Hillary Clinton", "Hillary Clinton dışişleri bakanıydı; başkan seçilemedi.", "Hillary"),
    ],
    "fransa-kral": [
        ("Charles de Gaulle", "De Gaulle cumhurbaşkanıydı; kral ya da imparator değildi.", "De Gaulle", "Şarl dö Gol"),
        ("Emmanuel Macron", "Macron cumhurbaşkanı; kral değil.", "Macron"),
        ("Marie Antoinette", "Marie Antoinette XVI. Louis'nin eşiydi; ülkeyi kendisi yönetmedi.", "Marie Antoinette"),
        ("Maximilien Robespierre", "Robespierre devrimin önderlerindendi; kral değildi.", "Robespierre"),
        ("Jeanne d'Arc", "Jeanne d'Arc bir halk kahramanıydı; hükümdar değildi.", "Jan Dark", "Joan of Arc"),
    ],
    "makam": [(c, c + " bir çalgıdır; makam değildir. Makam, ezginin dizisi ve seyridir (ör. Rast, Hicaz, Uşşak).") for c in
              ["Kanun", "Ney", "Ud", "Tanbur", "Kemençe", "Bağlama", "Kudüm", "Rebab", "Santur", "Def", "Klarnet", "Keman"]] +
             [("Gazel", "Gazel bir şiir/okuma biçimidir; makam değildir."), ("Şarkı", "Şarkı bir form adıdır; makam değildir."),
              ("Peşrev", "Peşrev bir saz eseri formudur; makam değildir."), ("Usul", "Usul ritim kalıbıdır; makam değildir.")],
    "rus-car": [
        ("Vladimir Lenin", "Lenin Sovyet önderiydi; çarlığı yıkanlardandı.", "Lenin"),
        ("Josef Stalin", "Stalin Sovyet önderiydi; çar değildi.", "Stalin"),
        ("Vladimir Putin", "Putin devlet başkanı; çar değil.", "Putin"),
        ("Grigori Rasputin", "Rasputin saraydaki bir mistikti; çar değildi.", "Rasputin"),
    ],
}
for i in ISTEK:
    for y in EK_TUZAK.pop(i["id"], []):
        i["y"].append({"a": y[0], "n": y[1], "e": list(y[2:])})
assert not EK_TUZAK, EK_TUZAK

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
