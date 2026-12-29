#!/usr/bin/env python3
"""Sınır Çiz ve Hâkimiyet oyunları için dünya haritası verisi: data/dunya.json

Kaynak: Natural Earth 1:110m Admin 0 – Countries (kamu malı, https://www.naturalearthdata.com/)
  https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_110m_admin_0_countries.geojson
Kullanım: python3 tools/dunya_uret.py ne_110m_admin_0_countries.geojson

Çıktı (her ülke):
  id   ADM0_A3 kodu        ad   Türkçe ad          k  kıta
  n    nüfus (POP_EST)     g    GSYİH, milyon $ (GDP_MD)
  p    çokgenler: her biri düz tamsayı listesi [x0,y0,x1,y1,...] (Miller izdüşümü, 1 birim = 0,1 derece boylam)
  m    ad/asker etiketi noktası [x,y]
  kom  kara komşuları (id)  den  deniz/boğaz bağlantıları (id)
"""
import json, math, sys
from collections import defaultdict

KAYNAK = sys.argv[1] if len(sys.argv) > 1 else "ne_110m_admin_0_countries.geojson"
OLC = 10  # 1 derece = 10 birim


def miller(lat):
    f = math.radians(max(-84.0, min(84.0, lat)))
    return math.degrees(1.25 * math.log(math.tan(math.pi / 4 + 0.4 * f)))


YUST = miller(84.0)


def izd(lon, lat):
    return (round((lon + 180) * OLC), round((YUST - miller(lat)) * OLC))


# Ayrı tutulan ama Türkçe adı eksik ya da tartışmalı olanlar için düzeltmeler
AD = {"N. Cyprus": "Kuzey Kıbrıs Türk Cumhuriyeti", "Somaliland": "Somaliland", "Kosovo": "Kosova", "W. Sahara": "Batı Sahra",
      "Palestine": "Filistin", "Taiwan": "Tayvan", "S. Sudan": "Güney Sudan", "Falkland Is.": "Falkland Adaları",
      "eSwatini": "Esvatini", "Timor-Leste": "Doğu Timor", "Greenland": "Grönland", "Puerto Rico": "Porto Riko",
      "New Caledonia": "Yeni Kaledonya", "Dem. Rep. Congo": "Demokratik Kongo Cumhuriyeti", "Congo": "Kongo Cumhuriyeti",
      "Central African Rep.": "Orta Afrika Cumhuriyeti", "Dominican Rep.": "Dominik Cumhuriyeti", "Bosnia and Herz.": "Bosna-Hersek",
      "Solomon Is.": "Solomon Adaları", "Eq. Guinea": "Ekvator Ginesi", "Côte d'Ivoire": "Fildişi Sahili", "United States of America": "ABD",
      "United Kingdom": "Birleşik Krallık", "Russia": "Rusya", "Czechia": "Çekya", "North Macedonia": "Kuzey Makedonya",
      "Turkey": "Türkiye", "Türkiye": "Türkiye"}
ATLA = {"Antarctica", "Fr. S. Antarctic Lands"}

d = json.load(open(KAYNAK, encoding="utf-8"))
ULKE, ham_nokta = [], {}
for f in d["features"]:
    pr = f["properties"]
    if pr["NAME"] in ATLA:
        continue
    g = f["geometry"]
    cokler = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
    halkalar, noktalar = [], set()
    for c in cokler:
        dis = c[0]  # yalnızca dış halka (iç delikler küçük ülkelerle zaten örtülür)
        for halka in c:  # komşuluk için iç halkalar da (Lesotho, Güney Afrika'nın içindedir)
            noktalar |= {(round(x, 5), round(y, 5)) for x, y in halka}
        duz, onceki = [], None
        for lon, lat in dis:
            x, y = izd(lon, lat)
            if (x, y) != onceki:
                duz += [x, y]; onceki = (x, y)
        if len(duz) >= 6:
            halkalar.append(duz)
    ad = AD.get(pr["NAME"]) or pr.get("NAME_TR") or pr["NAME"]
    ULKE.append({"id": pr["ADM0_A3"], "ad": ad, "k": pr["CONTINENT"], "n": int(pr["POP_EST"] or 0), "g": int(pr["GDP_MD"] or 0),
                 "p": halkalar})
    ham_nokta[pr["ADM0_A3"]] = noktalar


def alan(h):
    a = 0
    for i in range(0, len(h), 2):
        x1, y1 = h[i], h[i + 1]; x2, y2 = h[(i + 2) % len(h)], h[(i + 3) % len(h)]
        a += x1 * y2 - x2 * y1
    return abs(a) / 2


def merkez(h):
    a = cx = cy = 0
    for i in range(0, len(h), 2):
        x1, y1 = h[i], h[i + 1]; x2, y2 = h[(i + 2) % len(h)], h[(i + 3) % len(h)]
        k = x1 * y2 - x2 * y1; a += k; cx += (x1 + x2) * k; cy += (y1 + y2) * k
    if abs(a) < 1e-9:
        return [h[0], h[1]]
    return [round(cx / (3 * a)), round(cy / (3 * a))]


def icinde(x, y, h):
    ic = False; n = len(h) // 2
    for i in range(n):
        x1, y1 = h[2 * i], h[2 * i + 1]; x2, y2 = h[2 * ((i + 1) % n)], h[2 * ((i + 1) % n) + 1]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            ic = not ic
    return ic


for u in ULKE:
    en = max(u["p"], key=alan)
    m = merkez(en)
    if not icinde(m[0], m[1], en):  # hilal biçimli ülkeler: halkanın içinde, merkeze en yakın köşe orta noktası
        xs, ys = en[0::2], en[1::2]
        ady = [((xs[i] + xs[j]) / 2, (ys[i] + ys[j]) / 2) for i in range(len(xs)) for j in range(i + 2, len(xs), 3)]
        ady = [p for p in ady if icinde(p[0], p[1], en)] or [(xs[0], ys[0])]
        m = list(map(round, min(ady, key=lambda p: (p[0] - m[0]) ** 2 + (p[1] - m[1]) ** 2)))
    u["m"] = m
    u["alan"] = round(sum(alan(h) for h in u["p"]))

# ---------- kara komşulukları: Natural Earth'te ortak sınırlar aynı köşeleri paylaşır ----------
nokta_ulke = defaultdict(set)
for k, ns in ham_nokta.items():
    for p in ns:
        nokta_ulke[p].add(k)
kom = defaultdict(set)
for p, us in nokta_ulke.items():
    for a in us:
        kom[a] |= us - {a}

# ---------- deniz/boğaz bağlantıları: kıyıları birbirine çok yakın ülkeler ----------
def km(a, b):
    (x1, y1), (x2, y2) = a, b
    dx = (x1 - x2) * math.cos(math.radians((y1 + y2) / 2))
    return math.hypot(dx, y1 - y2) * 111


ornek = {k: [p for i, p in enumerate(sorted(ns)) if i % 2 == 0 or len(ns) < 60] for k, ns in ham_nokta.items()}
den = defaultdict(set)
ids = list(ornek)
kutu = {k: (min(p[0] for p in ns), min(p[1] for p in ns), max(p[0] for p in ns), max(p[1] for p in ns)) for k, ns in ham_nokta.items()}
for i, a in enumerate(ids):
    for b in ids[i + 1:]:
        if b in kom[a]:
            continue
        (ax0, ay0, ax1, ay1), (bx0, by0, bx1, by1) = kutu[a], kutu[b]
        if bx0 > ax1 + 3.5 or ax0 > bx1 + 3.5 or by0 > ay1 + 3 or ay0 > by1 + 3:
            continue
        en_yakin = min(km(p, q) for p in ornek[a] for q in ornek[b]) if len(ornek[a]) * len(ornek[b]) < 400000 else 9e9
        if en_yakin < 200:
            den[a].add(b); den[b].add(a)

# Elle eklenen tarihî/stratejik deniz yolları
for a, b in [("GBR", "FRA"), ("GBR", "NLD"), ("GBR", "NOR"), ("GBR", "ISL"), ("ISL", "GRL"), ("GRL", "CAN"), ("ISL", "NOR"),
             ("USA", "RUS"), ("AUS", "NZL"), ("AUS", "IDN"), ("AUS", "PNG"), ("JPN", "KOR"), ("JPN", "RUS"), ("JPN", "TWN"),
             ("MDG", "MOZ"), ("LKA", "IND"), ("CUB", "USA"), ("CUB", "MEX"), ("ESP", "MAR"), ("ITA", "TUN"), ("ITA", "LBY"),
             ("TUR", "CYP"), ("TUR", "CYN"), ("GRC", "CYP"), ("EGY", "SAU"), ("YEM", "DJI"), ("YEM", "SOM"), ("PHL", "TWN"),
             ("PHL", "MYS"), ("PHL", "IDN"), ("NZL", "FJI"), ("FJI", "VUT"), ("VUT", "NCL"), ("NCL", "AUS"), ("SLB", "PNG"),
             ("SLB", "VUT"), ("TTO", "VEN"), ("JAM", "CUB"), ("JAM", "HTI"), ("BHS", "USA"), ("BHS", "CUB"), ("PRI", "DOM"),
             ("FLK", "ARG"), ("DNK", "SWE"), ("DNK", "NOR"), ("EST", "FIN"), ("SWE", "FIN"), ("SWE", "EST"), ("SWE", "LVA"),
             ("BRA", "SEN")]:
    if a in ham_nokta and b in ham_nokta and b not in kom[a]:
        den[a].add(b); den[b].add(a)

# Bağlantısız kalan parça olmasın: her bileşen en yakın ülkeyle bağlanır
def bilesenler():
    gor, out = set(), []
    for s in ids:
        if s in gor:
            continue
        yig, bil = [s], set()
        while yig:
            x = yig.pop()
            if x in bil:
                continue
            bil.add(x); yig += list(kom[x] | den[x])
        gor |= bil; out.append(bil)
    return out


while True:
    bs = sorted(bilesenler(), key=len)
    if len(bs) == 1:
        break
    kucuk, digerleri = bs[0], set(ids) - bs[0]
    en = min(((km(p, q), a, b) for a in kucuk for b in digerleri for p in ornek[a][::4] for q in ornek[b][::8]), key=lambda t: t[0])
    den[en[1]].add(en[2]); den[en[2]].add(en[1])

for u in ULKE:
    u["kom"] = sorted(kom[u["id"]]); u["den"] = sorted(den[u["id"]] - kom[u["id"]])

# Büyükten küçüğe çizilsin (Lesotho gibi iç ülkeler üste gelsin)
ULKE.sort(key=lambda u: -u["alan"])
gen = max(max(h[0::2]) for u in ULKE for h in u["p"]); yuk = max(max(h[1::2]) for u in ULKE for h in u["p"])
cikti = {"kaynak": "Natural Earth 1:110m Admin 0 (kamu malı)", "w": 3600, "h": yuk + 10, "ulkeler": ULKE}
with open("data/dunya.json", "w", encoding="utf-8") as f:
    json.dump(cikti, f, ensure_ascii=False, separators=(",", ":"))
print(len(ULKE), "ülke;", sum(len(u["kom"]) for u in ULKE) // 2, "kara sınırı;", sum(len(u["den"]) for u in ULKE) // 2, "deniz bağlantısı; yükseklik", yuk)
