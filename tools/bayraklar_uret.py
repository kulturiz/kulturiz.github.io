# -*- coding: utf-8 -*-
"""Bayrak Çiz oyunu için bayrak verisini (data/bayraklar.json) üretir.

Her bayrak, site tarafından çizilen basit geometrik şekillerle tanımlanır:
  r: dikdörtgen [x, y, g, y, renk]          p: çokgen {"p": [[x,y],...], "c": renk}
  o: daire [cx, cy, r, renk]                 y: yarım daire/dilim [cx, cy, r, renk, başlangıç°, bitiş°]
  s: yıldız [cx, cy, R, renk, uç, açı°, iç oran]
  l: kalın çizgi {"l": [[x1,y1],[x2,y2]], "w": kalınlık, "c": renk, "k": [kırpma çokgenleri]}
Koordinatlar her bayrağın kendi birimindedir (w x h). Bayraklar kamu malıdır; çizimler sitenin kendi
geometrik yorumudur. Arma, yazı ve çok ayrıntılı çizimler içeren bayraklar ile nefret sembolleri
taşıyan bayraklar bilinçli olarak listeye alınmamıştır.

Çalıştırma: python3 tools/bayraklar_uret.py
"""
import json, math, os

B = []  # bayraklar


def ekle(id_, ad, donem, w, h, bg, sekil=(), not_=""):
    B.append({"id": id_, "ad": ad, "donem": donem, "w": w, "h": h, "bg": bg, "sekil": list(sekil), "not": not_})


# ---------- yardımcılar ----------
def yatay(renkler, w=30, h=20, agirlik=None):
    a = agirlik or [1] * len(renkler)
    t = sum(a); y = 0; out = []
    for c, k in zip(renkler, a):
        hh = h * k / t
        out.append({"r": [0, round(y, 4), w, round(hh, 4) + 0.02, c]}); y += hh
    return out


def dikey(renkler, w=30, h=20, agirlik=None):
    a = agirlik or [1] * len(renkler)
    t = sum(a); x = 0; out = []
    for c, k in zip(renkler, a):
        ww = w * k / t
        out.append({"r": [round(x, 4), 0, round(ww, 4) + 0.02, h, c]}); x += ww
    return out


def haç(c, x0, x1, y0, y1, w, h):
    return [{"r": [x0, 0, x1 - x0, h, c]}, {"r": [0, y0, w, y1 - y0, c]}]


def yildiz(cx, cy, R, c, uc=5, aci=-90, ic=None):
    s = [round(cx, 3), round(cy, 3), round(R, 3), c, uc, round(aci, 2)]
    if ic: s.append(ic)
    return {"s": s}


def bakan_yildiz(cx, cy, R, c, hx, hy):
    return yildiz(cx, cy, R, c, 5, math.degrees(math.atan2(hy - cy, hx - cx)))


def capraz(c, kal, w, h):
    ex, ey = w * 0.1, h * 0.1  # uçlar dışarı uzatılır: köşeler tam dolar (bayrak dışı çizilmez)
    return [{"l": [[-ex, -ey], [w + ex, h + ey]], "w": kal, "c": c, "k": [[[0, 0], [w, 0], [w, h], [0, h]]]},
            {"l": [[w + ex, -ey], [-ex, h + ey]], "w": kal, "c": c, "k": [[[0, 0], [w, 0], [w, h], [0, h]]]}]


def union_jack(x=0, y=0, ww=60, hh=30, kirmizi_capraz=True):
    """Birleşik Krallık bayrağı (1801); kirmizi_capraz=False ise 1707 Büyük Britanya bayrağı."""
    sx, sy = ww / 60, hh / 30
    k = (sx + sy) / 2
    P = lambda a, b: [round(x + a * sx, 3), round(y + b * sy, 3)]
    out = [{"r": [x, y, ww, hh, "#012169"]}]
    kare = [[P(0, 0), P(60, 0), P(60, 30), P(0, 30)]]
    out += [{"l": [P(-6, -3), P(66, 33)], "w": 6 * k, "c": "#ffffff", "k": kare},
            {"l": [P(66, -3), P(-6, 33)], "w": 6 * k, "c": "#ffffff", "k": kare}]
    if kirmizi_capraz:
        klip = [[P(30, 15), P(60, 15), P(60, 30)], [P(30, 15), P(30, 30), P(0, 30)],
                [P(30, 15), P(0, 15), P(0, 0)], [P(30, 15), P(30, 0), P(60, 0)]]
        out += [{"l": [P(-6, -3), P(66, 33)], "w": 4 * k, "c": "#c8102e", "k": klip},
                {"l": [P(66, -3), P(-6, 33)], "w": 4 * k, "c": "#c8102e", "k": klip}]
    out += [{"r": [x + 25 * sx, y, 10 * sx, hh, "#ffffff"]}, {"r": [x, y + 10 * sy, ww, 10 * sy, "#ffffff"]},
            {"r": [x + 27 * sx, y, 6 * sx, hh, "#c8102e"]}, {"r": [x, y + 12 * sy, ww, 6 * sy, "#c8102e"]}]
    return out


def hilal_yildiz(bg, c, W, H, dis=(425, 400, 200), ic=(475, 160), yil=(683.334, 100)):
    """Türk bayrağı ölçüleri (1200x800 birimde) W x H'ye ölçeklenir."""
    k = H / 800
    return [{"o": [dis[0] * k, dis[1] * k, dis[2] * k, c]}, {"o": [ic[0] * k, 400 * k, ic[1] * k, bg]},
            yildiz(yil[0] * k, 400 * k, yil[1] * k, c, 5, 180)]


M, W2, W1, Y19, Y17, Y14 = "modern", "ww2", "ww1", "1900", "1760", "1444"

# ================= TÜRKİYE VE OSMANLI =================
ekle("tr", "Türkiye", [M, W2], 1200, 800, "#e30a17", hilal_yildiz("#e30a17", "#ffffff", 1200, 800),
     "Ölçüleri 1936 tarihli Türk Bayrağı Kanunu ile belirlendi.")
ekle("osmanli", "Osmanlı Devleti", [Y19, W1], 1200, 800, "#e30a17",
     hilal_yildiz("#e30a17", "#ffffff", 1200, 800, dis=(440, 400, 200), ic=(495, 165), yil=(700, 95)),
     "Beş köşeli yıldızlı biçimi 1844'ten itibaren kullanıldı.")

# ================= GÜNÜMÜZ: YATAY ŞERİTLİ =================
ekle("de", "Almanya", [M], 50, 30, "#000000", yatay(["#000000", "#dd0000", "#ffce00"], 50, 30))
ekle("ru", "Rusya", [M], 30, 20, "#ffffff", yatay(["#ffffff", "#0039a6", "#d52b1e"]))
ekle("ua", "Ukrayna", [M], 30, 20, "#0057b7", yatay(["#0057b7", "#ffd700"]))
ekle("pl", "Polonya", [M, W2], 32, 20, "#ffffff", yatay(["#ffffff", "#dc143c"], 32, 20))
ekle("id", "Endonezya", [M], 30, 20, "#ff0000", yatay(["#ff0000", "#ffffff"]))
ekle("mc", "Monako", [M], 25, 20, "#ce1126", yatay(["#ce1126", "#ffffff"], 25, 20))
ekle("at", "Avusturya", [M], 30, 20, "#ed2939", yatay(["#ed2939", "#ffffff", "#ed2939"]))
ekle("hu", "Macaristan", [M], 40, 20, "#ce2939", yatay(["#ce2939", "#ffffff", "#477050"], 40, 20))
ekle("bg", "Bulgaristan", [M, Y19, W1, W2], 50, 30, "#ffffff", yatay(["#ffffff", "#00966e", "#d62612"], 50, 30))
ekle("lt", "Litvanya", [M, W2], 50, 30, "#fdb913", yatay(["#fdb913", "#006a44", "#c1272d"], 50, 30))
ekle("lv", "Letonya", [M, W2], 40, 20, "#9e3039", yatay(["#9e3039", "#ffffff", "#9e3039"], 40, 20, [2, 1, 2]))
ekle("ee", "Estonya", [M, W2], 33, 21, "#0072ce", yatay(["#0072ce", "#000000", "#ffffff"], 33, 21))
ekle("nl", "Hollanda", [M, Y19, W1, W2], 30, 20, "#ae1c28", yatay(["#ae1c28", "#ffffff", "#21468b"]))
ekle("lu", "Lüksemburg", [M, W2], 50, 30, "#ed2939", yatay(["#ed2939", "#ffffff", "#00a1de"], 50, 30))
ekle("am", "Ermenistan", [M], 40, 20, "#d90012", yatay(["#d90012", "#0033a0", "#f2a800"], 40, 20))
ekle("ga", "Gabon", [M], 40, 30, "#009e60", yatay(["#009e60", "#fcd116", "#3a75c4"], 40, 30))
ekle("sl", "Sierra Leone", [M], 30, 20, "#1eb53a", yatay(["#1eb53a", "#ffffff", "#0072c6"]))
ekle("co", "Kolombiya", [M, Y19, W1, W2], 30, 20, "#fcd116", yatay(["#fcd116", "#003893", "#ce1126"], 30, 20, [2, 1, 1]))
ekle("bo", "Bolivya", [M, Y19, W1, W2], 22, 15, "#d52b1e", yatay(["#d52b1e", "#f9e300", "#007934"], 22, 15))
ekle("ye", "Yemen", [M], 30, 20, "#ce1126", yatay(["#ce1126", "#ffffff", "#000000"]))
ekle("mu", "Mauritius", [M], 30, 20, "#ea2839", yatay(["#ea2839", "#1a206d", "#ffd500", "#00a551"]))
ekle("bw", "Botsvana", [M], 36, 24, "#6da9d2", yatay(["#6da9d2", "#ffffff", "#000000", "#ffffff", "#6da9d2"], 36, 24, [9, 1, 4, 1, 9]))
ekle("th", "Tayland", [M, W2], 30, 20, "#a51931", yatay(["#a51931", "#f4f5f8", "#2d2a4a", "#f4f5f8", "#a51931"], 30, 20, [1, 1, 2, 1, 1]))
ekle("cr", "Kosta Rika", [M], 50, 30, "#002b7f", yatay(["#002b7f", "#ffffff", "#ce1126", "#ffffff", "#002b7f"], 50, 30, [1, 1, 2, 1, 1]))
ekle("gm", "Gambiya", [M], 30, 20, "#ce1126", yatay(["#ce1126", "#ffffff", "#0c1c8c", "#ffffff", "#3a7728"], 30, 20, [6, 1, 4, 1, 6]))

# ================= GÜNÜMÜZ: DİKEY ŞERİTLİ =================
ekle("fr", "Fransa", [M], 30, 20, "#0055a4", dikey(["#0055a4", "#ffffff", "#ef4135"]))
ekle("it", "İtalya", [M], 30, 20, "#009246", dikey(["#009246", "#ffffff", "#ce2b37"]))
ekle("ie", "İrlanda", [M, W2], 40, 20, "#169b62", dikey(["#169b62", "#ffffff", "#ff883e"], 40, 20))
ekle("be", "Belçika", [M, Y19, W1, W2], 30, 26, "#000000", dikey(["#000000", "#fae042", "#ed2939"], 30, 26))
ekle("ro", "Romanya", [M, Y19, W1, W2], 30, 20, "#002b7f", dikey(["#002b7f", "#fcd116", "#ce1126"]))
ekle("td", "Çad", [M], 30, 20, "#002664", dikey(["#002664", "#fecb00", "#c60c30"]))
ekle("ml", "Mali", [M], 30, 20, "#14b53a", dikey(["#14b53a", "#fcd116", "#ce1126"]))
ekle("gn", "Gine", [M], 30, 20, "#ce1126", dikey(["#ce1126", "#fcd116", "#009460"]))
ekle("ng", "Nijerya", [M], 40, 20, "#008751", dikey(["#008751", "#ffffff", "#008751"], 40, 20))
ekle("ci", "Fildişi Sahili", [M], 30, 20, "#f77f00", dikey(["#f77f00", "#ffffff", "#009e60"]))
ekle("pe", "Peru", [M], 30, 20, "#d91023", dikey(["#d91023", "#ffffff", "#d91023"]))

# ================= GÜNÜMÜZ: HAÇLI =================
ekle("dk", "Danimarka", [M, Y19, W1, W2, Y17, Y14], 37, 28, "#c8102e", haç("#ffffff", 12, 16, 12, 16, 37, 28),
     "Dannebrog, kesintisiz kullanılan en eski ulusal bayrak olarak bilinir.")
ekle("se", "İsveç", [M, Y19, W1, W2, Y17], 16, 10, "#006aa7", haç("#fecc00", 5, 7, 4, 6, 16, 10))
ekle("no", "Norveç", [M, W2], 22, 16, "#ba0c2f", haç("#ffffff", 6, 10, 6, 10, 22, 16) + haç("#00205b", 7, 9, 7, 9, 22, 16))
ekle("fi", "Finlandiya", [M, W2], 18, 11, "#ffffff", haç("#002f6c", 5, 8, 4, 7, 18, 11))
ekle("is", "İzlanda", [M, W2], 25, 18, "#02529c", haç("#ffffff", 7, 11, 7, 11, 25, 18) + haç("#dc1e35", 8, 10, 8, 10, 25, 18))
ekle("fo", "Faroe Adaları", [M], 22, 16, "#ffffff", haç("#0065bd", 6, 10, 6, 10, 22, 16) + haç("#ef303e", 7, 9, 7, 9, 22, 16))
ekle("ch", "İsviçre", [M, W2], 32, 32, "#da291c", [{"r": [13, 6, 6, 20, "#ffffff"]}, {"r": [6, 13, 20, 6, "#ffffff"]}])
ekle("eng", "İngiltere", [M], 50, 30, "#ffffff", haç("#ce1124", 22, 28, 12, 18, 50, 30))
ekle("sct", "İskoçya", [M], 50, 30, "#005eb8", capraz("#ffffff", 6, 50, 30))
ekle("gb", "Birleşik Krallık", [M, Y19, W1, W2], 60, 30, "#012169", union_jack(),
     "İngiltere, İskoçya ve İrlanda haçlarının birleşimidir (1801).")
ekle("gr", "Yunanistan", [M], 27, 18, "#0d5eaf",
     [{"r": [0, i * 2, 27, 2.02, "#0d5eaf" if i % 2 == 0 else "#ffffff"]} for i in range(9)] +
     [{"r": [0, 0, 10, 10, "#0d5eaf"]}, {"r": [4, 0, 2, 10, "#ffffff"]}, {"r": [0, 4, 10, 2, "#ffffff"]}])

# ================= GÜNÜMÜZ: DAİRE VE YILDIZ =================
ekle("jp", "Japonya", [M], 30, 20, "#ffffff", [{"o": [15, 10, 6, "#bc002d"]}])
ekle("bd", "Bangladeş", [M], 10, 6, "#006a4e", [{"o": [4.5, 3, 2, "#f42a41"]}])
ekle("la", "Laos", [M], 30, 20, "#ce1126", yatay(["#ce1126", "#002868", "#ce1126"], 30, 20, [1, 2, 1]) + [{"o": [15, 10, 4, "#ffffff"]}])
ekle("ne", "Nijer", [M], 35, 30, "#e05206", yatay(["#e05206", "#ffffff", "#0db02b"], 35, 30) + [{"o": [17.5, 15, 4.25, "#e05206"]}])
ekle("vn", "Vietnam", [M], 30, 20, "#da251d", [yildiz(15, 10, 6, "#ffff00")])
ekle("so", "Somali", [M], 30, 20, "#4189dd", [yildiz(15, 10, 4, "#ffffff")])
ekle("cn", "Çin", [M], 30, 20, "#ee1c25", [yildiz(5, 5, 3, "#ffff00")] +
     [bakan_yildiz(x, y, 1, "#ffff00", 5, 5) for x, y in [(10, 2), (12, 4), (12, 7), (10, 9)]])
ekle("bf", "Burkina Faso", [M], 30, 20, "#ef2b2d", yatay(["#ef2b2d", "#009e49"]) + [yildiz(15, 10, 3.3, "#fcd116")])
ekle("gh", "Gana", [M], 30, 20, "#ce1126", yatay(["#ce1126", "#fcd116", "#006b3f"]) + [yildiz(15, 10.4, 3.6, "#000000")])
ekle("sn", "Senegal", [M], 30, 20, "#00853f", dikey(["#00853f", "#fdef42", "#e31b23"]) + [yildiz(15, 10.3, 3.3, "#00853f")])
ekle("cm", "Kamerun", [M], 30, 20, "#007a5e", dikey(["#007a5e", "#ce1126", "#fcd116"]) + [yildiz(15, 10.3, 3, "#fcd116")])
ekle("cl", "Şili", [M, Y19, W1, W2], 30, 20, "#ffffff",
     yatay(["#ffffff", "#d52b1e"]) + [{"r": [0, 0, 10, 10, "#0039a6"]}, yildiz(5, 5.3, 2.2, "#ffffff")])
ekle("pa", "Panama", [M, W1, W2], 30, 20, "#ffffff",
     [{"r": [15, 0, 15, 10, "#da121a"]}, {"r": [0, 10, 15, 10, "#072357"]}, yildiz(7.5, 5.2, 2.2, "#072357"), yildiz(22.5, 15.2, 2.2, "#da121a")])
ekle("lr", "Liberya", [M, Y19, W1, W2], 190, 100, "#bf0a30",
     [{"r": [0, round(i * 100 / 11, 3), 190, round(100 / 11, 3) + 0.05, "#bf0a30" if i % 2 == 0 else "#ffffff"]} for i in range(11)] +
     [{"r": [0, 0, 45.45, 45.45, "#002868"]}, yildiz(22.7, 23.6, 14, "#ffffff")])
ekle("tg", "Togo", [M], 1618, 1000, "#006a4e",
     [{"r": [0, i * 200, 1618, 201, "#006a4e" if i % 2 == 0 else "#ffce00"]} for i in range(5)] +
     [{"r": [0, 0, 600, 600, "#d21034"]}, yildiz(300, 315, 190, "#ffffff")])
ekle("gl", "Grönland", [M], 18, 12, "#ffffff",
     [{"r": [0, 6, 18, 6, "#c8102e"]}, {"y": [7, 6, 4, "#c8102e", 180, 360]}, {"y": [7, 6, 4, "#ffffff", 0, 180]}])
ekle("az", "Azerbaycan", [M], 60, 30, "#00b5e2",
     yatay(["#00b5e2", "#ef3340", "#509e2f"], 60, 30) + [{"o": [28, 15, 4.5, "#ffffff"]}, {"o": [29.3, 15, 3.75, "#ef3340"]}, yildiz(32.6, 15, 2.1, "#ffffff", 8, 0, 0.55)])
ekle("mv", "Maldivler", [M], 30, 20, "#d21034",
     [{"r": [5, 5, 20, 10, "#007e3a"]}, {"o": [16.2, 10, 3.3, "#ffffff"]}, {"o": [17.4, 10, 2.9, "#007e3a"]}])

# ================= GÜNÜMÜZ: ÜÇGEN VE ÇAPRAZ =================
ekle("cz", "Çekya", [M], 30, 20, "#ffffff", yatay(["#ffffff", "#d7141a"]) + [{"p": [[0, 0], [15, 10], [0, 20]], "c": "#11457e"}])
ekle("cu", "Küba", [M, W1, W2], 40, 20, "#002a8f",
     yatay(["#002a8f", "#ffffff", "#002a8f", "#ffffff", "#002a8f"], 40, 20) + [{"p": [[0, 0], [17.32, 10], [0, 20]], "c": "#cf142b"}, yildiz(5.8, 10.3, 3, "#ffffff")])
ekle("ps", "Filistin", [M], 60, 30, "#000000", yatay(["#000000", "#ffffff", "#149954"], 60, 30) + [{"p": [[0, 0], [20, 15], [0, 30]], "c": "#e4312b"}])
ekle("sd", "Sudan", [M], 60, 30, "#d21034", yatay(["#d21034", "#ffffff", "#000000"], 60, 30) + [{"p": [[0, 0], [20, 15], [0, 30]], "c": "#007229"}])
ekle("kw", "Kuveyt", [M], 60, 30, "#007a3d", yatay(["#007a3d", "#ffffff", "#ce1126"], 60, 30) + [{"p": [[0, 0], [15, 10], [15, 20], [0, 30]], "c": "#000000"}])
ekle("ae", "Birleşik Arap Emirlikleri", [M], 60, 30, "#00732f", yatay(["#00732f", "#ffffff", "#000000"], 60, 30) + [{"r": [0, 0, 15, 30, "#ff0000"]}])
ekle("dj", "Cibuti", [M], 30, 20, "#6ab2e7", yatay(["#6ab2e7", "#12ad2b"]) + [{"p": [[0, 0], [13, 10], [0, 20]], "c": "#ffffff"}, yildiz(4.6, 10.2, 2.4, "#d7141a")])
ekle("bj", "Benin", [M], 15, 10, "#008751", [{"r": [6, 0, 9, 5, "#fcd116"]}, {"r": [6, 5, 9, 5, "#e8112d"]}])
ekle("mg", "Madagaskar", [M], 30, 20, "#ffffff", [{"r": [10, 0, 20, 10, "#fc3d32"]}, {"r": [10, 10, 20, 10, "#007e3a"]}])
ekle("gw", "Gine-Bissau", [M], 60, 30, "#ce1126",
     [{"r": [20, 0, 40, 15, "#fcd116"]}, {"r": [20, 15, 40, 15, "#009e49"]}, yildiz(10, 15.6, 5, "#000000")])
ekle("tz", "Tanzanya", [M], 30, 20, "#1eb53a",
     [{"p": [[30, 0], [30, 20], [0, 20]], "c": "#00a3dd"}, {"l": [[-6, 24], [36, -4]], "w": 7, "c": "#fcd116"}, {"l": [[-6, 24], [36, -4]], "w": 5, "c": "#000000"}])
ekle("cg", "Kongo Cumhuriyeti", [M], 30, 20, "#fbde4a",
     [{"p": [[0, 0], [20, 0], [0, 20]], "c": "#009543"}, {"p": [[10, 20], [30, 0], [30, 20]], "c": "#dc241f"}])
ekle("jm", "Jamaika", [M], 60, 30, "#000000",
     [{"p": [[0, 0], [60, 0], [30, 15]], "c": "#009b3a"}, {"p": [[0, 30], [60, 30], [30, 15]], "c": "#009b3a"}] + capraz("#fed100", 4, 60, 30))

# ================= 1444 =================
ekle("osmanli-1444", "Osmanlı Devleti (1444)", [Y14], 850, 552, "#cb1a22",
     [{"o": [442, 278, 163, "#fcde02"]}, {"o": [483.5, 278, 133.5, "#cb1a22"]}],
     "Erken dönem Osmanlı'yı temsil eden, kırmızı zemin üzerinde sarı hilalli bayrak. II. Murad ve Fatih Sultan Mehmed dönemi.")
ekle("ing-1444", "İngiltere Krallığı (Aziz George Haçı)", [Y14, Y17], 30, 20, "#ffffff", haç("#ce1124", 13, 17, 8, 12, 30, 20),
     "Haçlı Seferleri döneminden beri İngiltere'nin simgesidir.")
ekle("isk-1444", "İskoçya Krallığı (Aziz Andreas Haçı)", [Y14], 30, 20, "#005eb8", capraz("#ffffff", 4, 30, 20))
ekle("cenova", "Cenova Cumhuriyeti", [Y14, Y17], 30, 20, "#ffffff", haç("#ce1124", 13, 17, 8, 12, 30, 20),
     "Akdeniz ticaretine hükmeden Cenova'nın bayrağı; Galata Kulesi'ni de Cenevizliler yaptı.")
ekle("savoya", "Savoya Dükalığı", [Y14, Y17], 30, 20, "#d52b1e", haç("#ffffff", 13, 17, 8, 12, 30, 20))
ekle("aragon", "Aragon Krallığı", [Y14], 30, 20, "#fcdd09", yatay(["#fcdd09", "#da121a"] * 4 + ["#fcdd09"]),
     "Dört kırmızı şeritli 'Senyera' Avrupa'nın en eski armalarından biridir.")
ekle("lubeck", "Lübeck (Hansa Birliği)", [Y14, Y17], 30, 20, "#ffffff", yatay(["#ffffff", "#c8102e"]))
ekle("avusturya-1444", "Avusturya Arşidüklüğü", [Y14, Y17], 30, 20, "#ed2939", yatay(["#ed2939", "#ffffff", "#ed2939"]))
ekle("toton", "Töton Şövalyeleri Tarikatı", [Y14], 30, 20, "#ffffff", haç("#000000", 13, 17, 8, 12, 30, 20))
ekle("rodos", "Rodos Şövalyeleri (Hospitalier)", [Y14], 30, 20, "#c8102e", haç("#ffffff", 13, 17, 8, 12, 30, 20),
     "Rodos 1522'de Kanuni Sultan Süleyman tarafından fethedildi.")
ekle("kalmar", "Kalmar Birliği", [Y14], 30, 20, "#fcd116", haç("#c8102e", 10, 13, 8.5, 11.5, 30, 20),
     "Danimarka, Norveç ve İsveç'i birleştiren Kalmar Birliği'ne atfedilen bayrak.")

# ================= 1760 =================
ekle("gb-1707", "Büyük Britanya Krallığı", [Y17], 60, 30, "#012169", union_jack(kirmizi_capraz=False),
     "1707'de İngiltere ve İskoçya birleşince ortaya çıktı; İrlanda haçı henüz yoktu.")
ekle("fr-kralliyet", "Fransa Krallığı (Beyaz Sancak)", [Y17], 30, 20, "#ffffff", [],
     "Kraliyet donanması beyaz sancak kullanırdı.")
ekle("ru-1760", "Rus İmparatorluğu", [Y17, Y19, W1], 30, 20, "#ffffff", yatay(["#000000", "#ffcc00", "#ffffff"]))
ekle("nl-1760", "Birleşik Eyaletler (Hollanda Cumhuriyeti)", [Y17], 30, 20, "#ae1c28", yatay(["#ae1c28", "#ffffff", "#21468b"]))
ekle("habsburg", "Habsburg Monarşisi", [Y17], 30, 20, "#000000", yatay(["#000000", "#fcd116"]),
     "Siyah ve sarı, Habsburg hanedanının renkleriydi.")
ekle("burgonya", "İspanya İmparatorluğu (Burgonya Haçı)", [Y17], 30, 20, "#ffffff", capraz("#c8102e", 2.2, 30, 20),
     "Kızıl çapraz haç, İspanyol İmparatorluğu'nun simgesiydi.")
_eic = [{"r": [0, i * 2, 52, 2.02, "#c8102e" if i % 2 == 0 else "#ffffff"]} for i in range(13)] + union_jack(0, 0, 28, 14, kirmizi_capraz=False)
ekle("dhs", "Britanya Doğu Hindistan Şirketi", [Y17], 52, 26, "#c8102e", _eic,
     "13 şeritli bu bayrağın ABD bayrağına ilham verdiği düşünülür.")
ekle("tokugawa", "Tokugawa Japonyası (Hinomaru)", [Y17], 30, 20, "#ffffff", [{"o": [15, 10, 6, "#bc002d"]}])
ekle("kurland", "Kurland Dükalığı", [Y17], 30, 20, "#c8102e", yatay(["#c8102e", "#ffffff"]))

# ================= 1900 =================
ekle("alman-imp", "Alman İmparatorluğu", [Y19, W1], 30, 20, "#000000", yatay(["#000000", "#ffffff", "#dd0000"]))
ekle("jp-imp", "Japonya İmparatorluğu", [Y19, W1, W2], 10, 7, "#ffffff", [{"o": [4.95, 3.5, 2.1, "#bc002d"]}],
     "1870 tarihli kurala göre güneş, ortanın biraz soluna yerleştirilirdi.")
ekle("fr-3", "Fransa (III. Cumhuriyet)", [Y19, W1], 30, 20, "#002395", dikey(["#002395", "#ffffff", "#ed2939"]))
ekle("it-kr", "İtalya Krallığı", [Y19, W1, W2], 30, 20, "#009246", dikey(["#009246", "#ffffff", "#ce2b37"]) + [
    {"p": [[12, 5.5], [18, 5.5], [18, 11.5], [15, 14.5], [12, 11.5]], "c": "#1e4da8"},
    {"p": [[12.6, 6.1], [17.4, 6.1], [17.4, 11.3], [15, 13.7], [12.6, 11.3]], "c": "#d52b1e"},
    {"r": [14.4, 6.1, 1.2, 7.2, "#ffffff"]}, {"r": [12.6, 8.8, 4.8, 1.2, "#ffffff"]}],
    "Ortadaki kalkan Savoya hanedanının armasıdır.")
ekle("sirbistan", "Sırbistan Krallığı", [Y19, W1], 30, 20, "#c6363c", yatay(["#c6363c", "#0c4076", "#ffffff"]))
ekle("bulgar-prens", "Bulgaristan Prensliği", [Y19], 30, 20, "#ffffff", yatay(["#ffffff", "#00966e", "#d62612"]))
ekle("gr-kara", "Yunanistan Krallığı", [Y19, W1, W2], 30, 20, "#0d5eaf", haç("#ffffff", 13, 17, 8, 12, 30, 20),
     "Karada kullanılan bayrak, ortasında beyaz haç bulunan mavi bayraktı.")
ekle("es-kr", "İspanya Krallığı", [Y19, W1], 30, 20, "#aa151b", yatay(["#aa151b", "#f1bf00", "#aa151b"], 30, 20, [1, 2, 1]))
ekle("kongo-ozgur", "Kongo Özgür Devleti", [Y19], 30, 20, "#0f47af", [yildiz(15, 10.6, 5, "#f7d618")],
     "Belçika Kralı II. Leopold'ün kişisel mülkü olarak yönetildi (1885-1908).")
ekle("transvaal", "Transvaal (Güney Afrika Cumhuriyeti)", [Y19], 30, 20, "#007749",
     [{"r": [10, 0, 20, 6.7, "#e03c31"]}, {"r": [10, 6.66, 20, 6.7, "#ffffff"]}, {"r": [10, 13.33, 20, 6.67, "#002395"]}],
     "'Vierkleur' (dört renk) adıyla bilinir.")

# ================= 1. DÜNYA SAVAŞI =================
ekle("arap-isyani", "Arap İsyanı Bayrağı (Hicaz)", [W1], 60, 30, "#000000",
     yatay(["#000000", "#007a3d", "#ffffff"], 60, 30) + [{"p": [[0, 0], [20, 15], [0, 30]], "c": "#ce1126"}],
     "1916'da Osmanlı'ya karşı başlatılan Arap İsyanı'nda kullanıldı.")
ekle("karadag", "Karadağ Krallığı (sivil)", [W1], 30, 20, "#c6363c", yatay(["#c6363c", "#0c4076", "#ffffff"]))

# ================= 2. DÜNYA SAVAŞI =================
ekle("hur-fransa", "Hür Fransa", [W2], 30, 20, "#002395", dikey(["#002395", "#ffffff", "#ed2939"]) + [
    {"r": [14.4, 5, 1.2, 10, "#ed2939"]}, {"r": [12.6, 7, 4.8, 1, "#ed2939"]}, {"r": [12, 9.4, 6, 1, "#ed2939"]}],
    "De Gaulle'ün direniş hareketi tricolore üzerine Lorraine haçı ekledi.")
ekle("mancukuo", "Mançukuo", [W2], 30, 20, "#ffd600", [
    {"r": [0, 0, 10, 2.52, "#c8102e"]}, {"r": [0, 2.5, 10, 2.52, "#0033a0"]}, {"r": [0, 5, 10, 2.52, "#ffffff"]}, {"r": [0, 7.5, 10, 2.5, "#000000"]}],
    "Japonya'nın Mançurya'da kurduğu kukla devlet (1932-1945).")
ekle("yugoslavya", "Yugoslavya Krallığı", [W2], 30, 20, "#0c4076", yatay(["#0c4076", "#ffffff", "#c6363c"]))
ekle("cekoslovakya", "Çekoslovakya", [W2], 30, 20, "#ffffff", yatay(["#ffffff", "#d7141a"]) + [{"p": [[0, 0], [15, 10], [0, 20]], "c": "#11457e"}],
     "Bugün Çekya aynı bayrağı kullanıyor.")
ekle("bulgar-car", "Bulgaristan Çarlığı", [W1, W2], 30, 20, "#ffffff", yatay(["#ffffff", "#00966e", "#d62612"]))
ekle("macar-kr", "Macaristan Krallığı (sivil)", [W2], 30, 20, "#ce2939", yatay(["#ce2939", "#ffffff", "#477050"]))
# Nazi Almanyası: özgün bayraktaki gamalı haç (nefret sembolü) gösterilmez; yerine siyah bir çarpı konmuştur.
ekle("de-1935", "Nazi Almanyası (1935-1945)", [W2], 50, 30, "#dd0000", [
    {"o": [23, 15, 11.9, "#ffffff"]},
    {"l": [[16.6, 8.6], [29.4, 21.4]], "w": 3.2, "c": "#000000"},
    {"l": [[29.4, 8.6], [16.6, 21.4]], "w": 3.2, "c": "#000000"}],
    "Özgün bayrakta, beyaz dairenin içinde Nazi Partisi'nin gamalı haçı vardı. Nefret sembolü olduğu için burada çarpıyla değiştirildi; bugün Almanya dahil birçok ülkede bu sembolün kullanımı yasaktır.")

# ---------- denetim ----------
ids = [b["id"] for b in B]
assert len(ids) == len(set(ids)), "aynı kimlik iki kez"
for b in B:
    renk = {b["bg"]}
    for s in b["sekil"]:
        for k in ("r", "o", "y", "s"):
            if k in s: renk.add(s[k][4] if k == "r" else s[k][3])
        if "c" in s: renk.add(s["c"])
    b["renkler"] = sorted(renk)
os.makedirs("data", exist_ok=True)
with open("data/bayraklar.json", "w", encoding="utf-8") as f:
    json.dump(B, f, ensure_ascii=False, separators=(",", ":"))
from collections import Counter
print(len(B), "bayrak;", dict(Counter(d for b in B for d in b["donem"])))
