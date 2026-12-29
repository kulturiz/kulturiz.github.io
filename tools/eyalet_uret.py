#!/usr/bin/env python3
"""Hâkimiyet oyunu için eyalet haritası: data/eyaletler.json

Kaynaklar (Natural Earth, kamu malı):
  ne_10m_admin_1_states_provinces.geojson   (il/eyalet sınırları ve Türkçe adları)
  ne_10m_populated_places_simple.geojson    (şehir nüfusları ve başkentler)
  data/dunya.json                           (tools/dunya_uret.py: ülke adları, nüfus, GSYİH, ülke çokgenleri)
Kullanım: python3 tools/eyalet_uret.py admin1.geojson yerlesim.geojson   (shapely 2.1+ gerekir)

Her ülkenin illeri, ülkenin büyüklüğüne göre 1-16 eyalette birleştirilir (en küçük grup en küçük komşusuyla birleşir).
Eyalet sınırları, ortak kenarları bozmayan "coverage simplify" ile sadeleştirilir.
"""
import json, math, sys
from collections import defaultdict
import shapely
from shapely.geometry import shape, Point, mapping
from shapely.ops import unary_union, polylabel

A1 = sys.argv[1] if len(sys.argv) > 1 else "ne_10m_admin_1_states_provinces.geojson"
YER = sys.argv[2] if len(sys.argv) > 2 else "ne_10m_populated_places_simple.geojson"
OLC = 10


def miller(lat):
    f = math.radians(max(-84.0, min(84.0, lat)))
    return math.degrees(1.25 * math.log(math.tan(math.pi / 4 + 0.4 * f)))


YUST = miller(84.0)


def izd(lon, lat):
    return (round((lon + 180) * OLC), round((YUST - miller(lat)) * OLC))


dunya = json.load(open("data/dunya.json", encoding="utf-8"))
ULKE = {u["id"]: u for u in dunya["ulkeler"]}


def ters(h):  # dunya.json çokgenini (izdüşümlü tamsayı) boylam/enleme geri çevir
    pts = []
    for i in range(0, len(h), 2):
        lon = h[i] / OLC - 180
        my = YUST - h[i + 1] / OLC
        lat = math.degrees((math.atan(math.exp(math.radians(my) / 1.25)) - math.pi / 4) / 0.4)
        pts.append((lon, lat))
    return pts


ulke_geo = {}
for u in dunya["ulkeler"]:
    ps = [shapely.Polygon(ters(h)).buffer(0) for h in u["p"]]
    ulke_geo[u["id"]] = unary_union(ps)

# ---------- iller ----------
iller = defaultdict(list)
for f in json.load(open(A1, encoding="utf-8"))["features"]:
    p = f["properties"]; ulke = p["adm0_a3"]
    if ulke not in ULKE or not f["geometry"]:
        continue
    g = shape(f["geometry"]).buffer(0).simplify(0.015).buffer(0)
    if g.is_empty:
        continue
    # Ülkeden çok uzak denizaşırı parçalar (ör. Fransız Guyanası 110m'de Fransa'da olsa da) ülke çokgeniyle kesişmiyorsa atılır
    if not g.intersects(ulke_geo[ulke].buffer(0.6)):
        continue
    ad = (p.get("name_tr") or p.get("name") or "").strip() or ULKE[ulke]["ad"]
    iller[ulke].append({"g": g, "ad": ad, "alan": float(p.get("area_sqkm") or 0) or g.area * 10000})

# ---------- şehirler (nüfus ağırlığı, başkent) ----------
sehir = defaultdict(list); baskent = {}; SEHIR_AD = {}
# Şehrin bulunduğu il eyaletin çok küçük bir parçasıysa (ör. Londra'nın bir ilçesi) eyalete şehrin adı verilir
TR_SEHIR = {"London": "Londra", "Paris": "Paris", "Cairo": "Kahire", "Moscow": "Moskova", "Athens": "Atina", "Rome": "Roma", "Vienna": "Viyana",
            "Brussels": "Brüksel", "Warsaw": "Varşova", "Prague": "Prag", "Budapest": "Budapeşte", "Bucharest": "Bükreş", "Belgrade": "Belgrad",
            "Lisbon": "Lizbon", "Copenhagen": "Kopenhag", "Stockholm": "Stockholm", "Helsinki": "Helsinki", "Oslo": "Oslo", "Dublin": "Dublin",
            "Amsterdam": "Amsterdam", "Berlin": "Berlin", "Madrid": "Madrid", "Barcelona": "Barselona", "Milan": "Milano", "Naples": "Napoli",
            "Munich": "Münih", "Cologne": "Köln", "Hamburg": "Hamburg", "Tehran": "Tahran", "Baghdad": "Bağdat", "Damascus": "Şam", "Beirut": "Beyrut",
            "Jerusalem": "Kudüs", "Tel Aviv-Yafo": "Tel Aviv", "Riyadh": "Riyad", "Jeddah": "Cidde", "Mecca": "Mekke", "Kabul": "Kabil", "Tashkent": "Taşkent",
            "Delhi": "Delhi", "New Delhi": "Yeni Delhi", "Mumbai": "Mumbai", "Beijing": "Pekin", "Shanghai": "Şanghay", "Tokyo": "Tokyo", "Seoul": "Seul",
            "Moscow Oblast": "Moskova", "Saint Petersburg": "St. Petersburg", "Kiev": "Kiev", "Kyiv": "Kiev", "Minsk": "Minsk", "Washington, D.C.": "Washington", "Washington D.C.": "Washington",
            "New York": "New York", "Mexico City": "Meksiko", "Buenos Aires": "Buenos Aires", "Sao Paulo": "São Paulo", "Rio de Janeiro": "Rio de Janeiro",
            "Algiers": "Cezayir", "Tunis": "Tunus", "Tripoli": "Trablus", "Khartoum": "Hartum", "Addis Ababa": "Addis Ababa", "Nairobi": "Nairobi",
            "Lagos": "Lagos", "Kinshasa": "Kinşasa", "Johannesburg": "Johannesburg", "Cape Town": "Cape Town", "Baku": "Bakü", "Tbilisi": "Tiflis",
            "Yerevan": "Erivan", "Sofia": "Sofya", "Skopje": "Üsküp", "Tirana": "Tiran", "Sarajevo": "Saraybosna", "Zagreb": "Zagreb", "Ljubljana": "Lubliyana"}
for f in json.load(open(YER, encoding="utf-8"))["features"]:
    p = f["properties"]; u = p["adm0_a3"]
    if u not in ULKE:
        continue
    pt = Point(p["longitude"], p["latitude"]); pop = float(p.get("pop_max") or 0)
    sehir[u].append((pt, pop)); SEHIR_AD[(round(pt.x, 4), round(pt.y, 4))] = " ".join((p.get("name") or "").split())
    if p.get("adm0cap") == 1 and (u not in baskent or pop > baskent[u][1]):
        baskent[u] = (pt, pop)


def hedef_sayi(u):
    km2 = sum(i["alan"] for i in iller[u]) or 1
    k = round(math.sqrt(km2) / 175)
    if ULKE[u]["n"] > 60e6:
        k += 1
    return max(1, min(16, k, len(iller[u]) or 1))


EYALET = []
print("iller yüklendi:", sum(len(v) for v in iller.values()), flush=True)
for uid, u in ULKE.items():
    ils = iller.get(uid) or []
    if not ils:  # il verisi yoksa ülke tek eyalet
        ils = [{"g": ulke_geo[uid], "ad": u["ad"], "alan": ulke_geo[uid].area * 10000}]
    k = hedef_sayi(uid) if iller.get(uid) else 1
    gruplar = [{"uye": [i], "g": i["g"], "alan": i["alan"]} for i in ils]
    while len(gruplar) > k:
        gruplar.sort(key=lambda x: x["alan"])
        a = gruplar[0]
        ab = a["g"].buffer(0.02)
        komsu = [b for b in gruplar[1:] if ab.intersects(b["g"])]
        if not komsu:
            komsu = sorted(gruplar[1:], key=lambda b: a["g"].distance(b["g"]))[:1]
        b = min(komsu, key=lambda x: x["alan"])
        b["uye"] += a["uye"]; b["g"] = unary_union([b["g"], a["g"]]); b["alan"] += a["alan"]
        gruplar.remove(a)
    # nüfus payı: şehir nüfusu (yoksa alan) karışımı
    toplam_alan = sum(gr["alan"] for gr in gruplar) or 1
    for gr in gruplar:
        gr["tg"] = gr["g"].buffer(0.05); shapely.prepare(gr["tg"])
        gr["sh"] = [(pt, pop) for pt, pop in sehir[uid] if gr["tg"].contains(pt)]
    sp = [sum(pop for pt, pop in gr["sh"]) for gr in gruplar]
    toplam_sp = sum(sp)
    for i, gr in enumerate(gruplar):
        pay = 0.35 * gr["alan"] / toplam_alan + 0.65 * (sp[i] / toplam_sp if toplam_sp else gr["alan"] / toplam_alan)
        # ad: içindeki en büyük şehrin bulunduğu il
        en = max(((pop, pt) for pt, pop in gr["sh"]), default=None, key=lambda t: t[0])
        adl = None
        if en:
            for il in gr["uye"]:
                if il["g"].buffer(0.05).contains(en[1]):
                    adl = il["ad"]
                    if len(gr["uye"]) > 1 and il["alan"] < 0.03 * gr["alan"]:
                        sa = SEHIR_AD.get((round(en[1].x, 4), round(en[1].y, 4)), "")
                        if sa:
                            adl = TR_SEHIR.get(sa, sa)
                    break
        if not adl:
            adl = max(gr["uye"], key=lambda x: x["alan"])["ad"]
        EYALET.append({"u": uid, "ad": adl, "g": gr["g"], "pay": pay, "bas": False})
    # Tek başkent: başkent şehrine en yakın eyalet; eyalet başkentin adını alır (ör. Washington, Kahire)
    bunlar = [e for e in EYALET if e["u"] == uid]
    if uid in baskent:
        en = min(bunlar, key=lambda e: e["g"].distance(baskent[uid][0]))
        en["bas"] = True
        sa = SEHIR_AD.get((round(baskent[uid][0].x, 4), round(baskent[uid][0].y, 4)), "")
        if sa and len(bunlar) > 1 and not any(e["ad"] == TR_SEHIR.get(sa, sa) for e in bunlar if e is not en):
            en["ad"] = TR_SEHIR.get(sa, sa)
    else:
        max(bunlar, key=lambda e: e["pay"])["bas"] = True

# Aynı ülkede aynı ada sahip iki eyalet olmasın
sayac = defaultdict(int)
for e in EYALET:
    sayac[(e["u"], e["ad"])] += 1
for e in EYALET:
    if sayac[(e["u"], e["ad"])] > 1:
        c = e["g"].centroid; ce = ulke_geo[e["u"]].centroid
        yon = ("Kuzey " if c.y > ce.y + 1 else "Güney " if c.y < ce.y - 1 else "") + ("Doğu " if c.x > ce.x + 1 else "Batı " if c.x < ce.x - 1 else "")
        e["ad"] = (yon + e["ad"]).strip() if yon else e["ad"] + " " + str(sayac[(e["u"], e["ad"])])
        sayac[(e["u"], e["ad"])] = 0

print("gruplar hazır:", len(EYALET), flush=True)
# ---------- komşuluk (sadeleştirmeden önce) ----------
for i, e in enumerate(EYALET):
    e["id"] = e["u"] + str(sum(1 for x in EYALET[:i] if x["u"] == e["u"]) + 1)
geos = [e["g"] for e in EYALET]
agac = shapely.STRtree(geos)
kom = defaultdict(set); den = defaultdict(set)
for i, e in enumerate(EYALET):
    for j in agac.query(e["g"].buffer(0.03)):
        if j != i and e["g"].buffer(0.03).intersects(geos[j]):
            kom[i].add(int(j)); kom[int(j)].add(i)
    for j in agac.query(e["g"].envelope.buffer(1.7)):
        j = int(j)
        if j != i and j not in kom[i] and e["g"].distance(geos[j]) < 1.6:
            den[i].add(j); den[j].add(i)

# Ülke düzeyindeki elle eklenmiş deniz yolları: iki ülkenin en yakın eyaletleri arasında
idx = defaultdict(list)
for i, e in enumerate(EYALET):
    idx[e["u"]].append(i)
for u in dunya["ulkeler"]:
    for v in u["den"]:
        if u["id"] < v and u["id"] in idx and v in idx:
            if any(j in den[i] or j in kom[i] for i in idx[u["id"]] for j in idx[v]):
                continue
            i, j = min(((i, j) for i in idx[u["id"]] for j in idx[v]), key=lambda t: geos[t[0]].distance(geos[t[1]]))
            den[i].add(j); den[j].add(i)

# Bağlantısız parça kalmasın
def bilesenler():
    gor, out = set(), []
    for s in range(len(EYALET)):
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
    k = bs[0]
    i, j = min(((i, j) for i in k for j in range(len(EYALET)) if j not in k), key=lambda t: geos[t[0]].distance(geos[t[1]]))
    den[i].add(j); den[j].add(i)

print("komşuluklar hazır", flush=True)
# ---------- sadeleştirme (ortak kenarlar korunur) ve izdüşüm ----------
try:
    sade = list(shapely.coverage_simplify(geos, 0.09))
except Exception as hata:  # kaplama geçersizse (çakışan parçalar) tek tek sadeleştir
    print("coverage_simplify olmadı:", hata)
    sade = [g.simplify(0.06) for g in geos]
out = []
for i, e in enumerate(EYALET):
    g = sade[i]
    if g.is_empty:
        g = geos[i].simplify(0.05)
    parcalar = list(g.geoms) if g.geom_type == "MultiPolygon" else [g] if g.geom_type == "Polygon" else [x for x in getattr(g, "geoms", []) if x.geom_type == "Polygon"]
    halkalar = []
    for pc in parcalar:
        if pc.area < 0.02 and len(parcalar) > 1:
            continue
        duz, onceki = [], None
        for lon, lat in pc.exterior.coords:
            xy = izd(lon, lat)
            if xy != onceki:
                duz += list(xy); onceki = xy
        if len(duz) >= 6:
            halkalar.append(duz)
    if not halkalar:
        c = geos[i].representative_point(); x, y = izd(c.x, c.y); halkalar = [[x - 2, y - 2, x + 2, y - 2, x + 2, y + 2, x - 2, y + 2]]
    rp = polylabel(max(parcalar, key=lambda x: x.area), 0.05) if parcalar else geos[i].representative_point()
    out.append({"id": e["id"], "u": e["u"], "ad": e["ad"], "p": halkalar, "m": list(izd(rp.x, rp.y)), "pay": round(e["pay"], 4),
                "bas": 1 if e["bas"] else 0, "kom": sorted(EYALET[j]["id"] for j in kom[i]), "den": sorted(EYALET[j]["id"] for j in den[i] - kom[i]),
                "alan": round(geos[i].area, 2)})

out.sort(key=lambda e: -e["alan"])
# Ülkelerin dış sınırları (sadeleştirilmiş eyaletlerin birleşimi): haritada kalın çizgi olarak
sinir = {}
for uid in ULKE:
    parca = [sade[i] for i, e in enumerate(EYALET) if e["u"] == uid and not sade[i].is_empty]
    if not parca:
        continue
    bir = unary_union([x.buffer(0.004) for x in parca]).buffer(-0.004)
    pl = list(bir.geoms) if bir.geom_type == "MultiPolygon" else [bir] if bir.geom_type == "Polygon" else []
    hs = []
    for pc in pl:
        if pc.area < 0.02 and len(pl) > 1:
            continue
        duz, onceki = [], None
        for lon, lat in pc.exterior.coords:
            xy = izd(lon, lat)
            if xy != onceki:
                duz += list(xy); onceki = xy
        if len(duz) >= 6:
            hs.append(duz)
    sinir[uid] = hs
ulkeler = [{"id": u["id"], "ad": u["ad"], "n": u["n"], "g": u["g"], "s": sinir.get(u["id"], [])} for u in dunya["ulkeler"]]
with open("data/eyaletler.json", "w", encoding="utf-8") as f:
    json.dump({"kaynak": "Natural Earth 1:10m Admin 1 + Populated Places (kamu malı)", "w": 3600, "h": dunya["h"], "ulkeler": ulkeler, "eyaletler": out},
              f, ensure_ascii=False, separators=(",", ":"))
print(len(out), "eyalet;", sum(len(e["kom"]) for e in out) // 2, "kara komşuluğu;", sum(len(e["den"]) for e in out) // 2, "deniz yolu")
