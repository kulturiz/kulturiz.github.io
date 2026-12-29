/* KültürİZ — Hâkimiyet: bugünün dünyasında sıra tabanlı strateji (eyaletli sürüm).
   Harita: data/eyaletler.json (Natural Earth il/eyalet sınırları ve şehir nüfusları, kamu malı; tools/eyalet_uret.py).
   Her ülke 1-16 eyaletten oluşur. Gelir GSYİH'den, insan gücü nüfustan; eyaletler şehir nüfusuna göre pay alır.
   Ekonomi, asker toplama, eyalet eyalet ilerleyen ordular, başkentler, sanayi ve kale yatırımı, işgal altındaki eyaletlerde isyan,
   savaş, barış, ittifak, saldırmazlık paktı ve hediye. Yapay zekâ ülkeler kendi aralarında da savaşır. */
(function () {
  "use strict";
  var K = window.KulturIz, W = window.KulturIzDunya, $ = K.$, esc = K.esc;
  var AYLAR = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"];
  var ASKER_FIYAT = 4, BAKIM = 0.2, HEDIYE = 25, PAKT_SURE = 10, ZAFER_ORAN = 0.4, GARNIZON = 3;
  var NATO = ["USA", "CAN", "GBR", "FRA", "DEU", "ITA", "ESP", "PRT", "NLD", "BEL", "LUX", "DNK", "NOR", "ISL", "POL", "CZE", "SVK", "HUN", "ROU", "BGR",
    "GRC", "TUR", "HRV", "SVN", "ALB", "MNE", "MKD", "EST", "LVA", "LTU", "FIN", "SWE"];
  var KGAO = ["RUS", "BLR", "ARM", "KAZ", "KGZ", "TJK"];
  // Hassas/tartışmalı bölgeler: yapay zekâ bunlara ve bunlar arasında kendiliğinden savaş açmaz (yalnızca oyuncu başlatabilir).
  var HASSAS_TEK = ["PSX", "ISR", "CYN", "CYP", "TWN", "KOS", "SAH", "SOL"];
  var HASSAS_CIFT = [["ISR", "PSX"], ["CYN", "CYP"], ["CHN", "TWN"], ["KOS", "SRB"], ["MAR", "SAH"], ["SOL", "SOM"], ["RUS", "UKR"]];
  function hassas(a, b) {
    if (HASSAS_CIFT.some(function (c) { return (c[0] === a && c[1] === b) || (c[0] === b && c[1] === a); })) return true;
    return HASSAS_TEK.indexOf(a) >= 0 || HASSAS_TEK.indexOf(b) >= 0;
  }

  var E = null, yuk = null, S = null, g = null, tuval = null, ctx = null, kok = null, sec = null, hedefMod = null, temizle = function () {};

  // ---------- veri ----------
  function yukle() {
    if (E) return Promise.resolve(E);
    return yuk || (yuk = K.getJSON("data/eyaletler.json").then(function (d) {
      function yol(halkalar) {
        var p = new Path2D(), k = [1e9, 1e9, -1e9, -1e9];
        halkalar.forEach(function (h) {
          p.moveTo(h[0], h[1]);
          for (var i = 0; i < h.length; i += 2) {
            if (i) p.lineTo(h[i], h[i + 1]);
            if (h[i] < k[0]) k[0] = h[i]; if (h[i] > k[2]) k[2] = h[i]; if (h[i + 1] < k[1]) k[1] = h[i + 1]; if (h[i + 1] > k[3]) k[3] = h[i + 1];
          }
          p.closePath();
        });
        return [p, k];
      }
      d.byId = {}; d.ulke = {};
      d.ulkeler.forEach(function (u) { var y = yol(u.s); u.sinir = y[0]; u.kutu = y[1]; u.eyaletler = []; d.ulke[u.id] = u; });
      d.eyaletler.forEach(function (e) {
        var y = yol(e.p); e.yol = y[0]; e.kutu = y[1]; e.bag = e.kom.concat(e.den); d.byId[e.id] = e;
        if (d.ulke[e.u]) d.ulke[e.u].eyaletler.push(e.id);
      });
      E = d; return d;
    }, function (e) { yuk = null; throw e; }));
  }

  // ---------- yardımcılar ----------
  function anahtar(a, b) { return a < b ? a + "|" + b : b + "|" + a; }
  function savasta(a, b) { return !!S.savas[anahtar(a, b)]; }
  function muttefik(a, b) { return !!S.ittifak[anahtar(a, b)]; }
  function paktli(a, b) { var t = S.pakt[anahtar(a, b)]; return t != null && t >= S.tur; }
  function ad(uid) { return E.ulke[uid] ? E.ulke[uid].ad : uid; }
  function ead(pid) { return E.byId[pid].ad; }
  function log10(x) { return Math.log(x) / Math.LN10; }
  function gelirTaban(u) { return 2 + Math.round(5 * log10(Math.max(0, u.g) / 1000 + 1)); }
  function insanTaban(u) { return 1 + Math.round(3 * log10(Math.max(0, u.n) / 1e5 + 1)); }
  function asil(pid) { return E.byId[pid].u; }                       // eyaletin asıl ülkesi
  function cekirdek(pid) { return S.b[pid][0] === asil(pid); }
  function baskentDustu(uid) { var b = E.ulke[uid].eyaletler.filter(function (p) { return E.byId[p].bas; })[0]; return b && S.b[b][0] !== uid; }
  function eGelir(pid) {
    var e = E.byId[pid], b = S.b[pid], taban = Math.max(0.3, gelirTaban(E.ulke[e.u]) * e.pay);
    return taban * (cekirdek(pid) ? 1 : 0.6) * (1 + 0.25 * b[3]) * (baskentDustu(b[0]) ? 0.75 : 1);
  }
  function eInsan(pid) { var e = E.byId[pid]; return Math.max(0.3, insanTaban(E.ulke[e.u]) * e.pay) * (cekirdek(pid) ? 1 : 0.5); }
  function savunma(pid) { var e = E.byId[pid], b = S.b[pid]; return (b[0] === e.u ? (e.bas ? 1.6 : 1.3) : 1.15) + 0.25 * b[4]; }
  function bolgeler(uid) { return S.e[uid] ? Object.keys(S.e[uid]) : []; }
  function varMi(uid) { return !!(S.e[uid] && Object.keys(S.e[uid]).length); }
  function sahipYap(pid, uid) { var eski = S.b[pid][0]; if (S.e[eski]) delete S.e[eski][pid]; (S.e[uid] = S.e[uid] || {})[pid] = 1; S.b[pid][0] = uid; }
  function ordu(uid) { var t = 0; bolgeler(uid).forEach(function (p) { t += S.b[p][1]; }); return t; }
  function gelir(uid) { var t = 0; bolgeler(uid).forEach(function (p) { t += eGelir(p); }); return Math.round(t); }
  function gider(uid) { return Math.round(ordu(uid) * BAKIM); }
  function insan(uid) { var t = 0; bolgeler(uid).forEach(function (p) { t += eInsan(p); }); return Math.max(1, Math.floor(t)); }
  function guc(uid) { return ordu(uid) + (S.u[uid] ? S.u[uid].para / ASKER_FIYAT : 0); }
  function muttefikleri(uid) { var o = []; for (var k in S.ittifak) { var p = k.split("|"); if (p[0] === uid && varMi(p[1])) o.push(p[1]); else if (p[1] === uid && varMi(p[0])) o.push(p[0]); } return o; }
  function koalisyon(uid) { var t = guc(uid); muttefikleri(uid).forEach(function (m) { t += guc(m) * 0.5; }); return t; }
  function komsuUlkeler(uid) {
    var o = {}; bolgeler(uid).forEach(function (p) { E.byId[p].bag.forEach(function (n) { var s = S.b[n] && S.b[n][0]; if (s && s !== uid) o[s] = 1; }); });
    return Object.keys(o);
  }
  function tarih(t) { t = t || S.tur; return AYLAR[(t - 1) % 12] + " " + (2025 + Math.floor((t - 1) / 12)); }
  function yaz(m, onemli) { S.gunluk.unshift({ t: S.tur, m: m, o: !!onemli }); if (S.gunluk.length > 80) S.gunluk.length = 80; }
  function rnd(a, b) { return a + Math.random() * (b - a); }
  function iliski(uid) { return S.il[uid] == null ? 0 : S.il[uid]; }
  function iliskiEkle(uid, d) { S.il[uid] = Math.max(-100, Math.min(100, iliski(uid) + d)); }
  function kayitAnahtari() { var u = K.kullanici(); return "tg_hakimiyet2_" + (u ? u.uid : "x"); }
  function kaydet() { try { var k = {}; for (var x in S) if (x !== "e") k[x] = S[x]; K.store.set(kayitAnahtari(), k); } catch (e) {} }
  function sahiplikKur() { S.e = {}; for (var p in S.b) (S.e[S.b[p][0]] = S.e[S.b[p][0]] || {})[p] = 1; }
  function bir(x) { return (Math.round(x * 10) / 10).toString().replace(".", ","); }

  // ---------- yeni oyun ----------
  function yeniOyun(oyuncu) {
    S = { v: 2, tur: 1, oyuncu: oyuncu, b: {}, u: {}, savas: {}, ittifak: {}, pakt: {}, il: {}, gunluk: [], ag: {}, bitti: null, harita: "siyasi" };
    E.ulkeler.forEach(function (u) {
      var es = u.eyaletler, k = es.length;
      var toplam = Math.round((3 + insanTaban(u) * 1.3 + gelirTaban(u) * 0.9) * (1 + 0.12 * (k - 1)));
      var kalan = toplam;
      es.forEach(function (pid) { S.b[pid] = [u.id, 1, 0, 0, 0]; kalan--; });
      es.forEach(function (pid) { var e = E.byId[pid], n = Math.max(0, Math.round(kalan * (0.7 * e.pay + (e.bas ? 0.3 : 0)))); S.b[pid][1] += n; });
      S.u[u.id] = { para: gelirTaban(u) * 3, ih: 0 };
      var h = 0; for (var i = 0; i < u.id.length; i++) h = (h * 31 + u.id.charCodeAt(i)) % 1000;
      S.ag[u.id] = 0.5 + (h % 100) / 100; // saldırganlık 0,5–1,5
    });
    sahiplikKur();
    [NATO, KGAO].forEach(function (blok) { blok.forEach(function (a) { blok.forEach(function (b) { if (a < b && E.ulke[a] && E.ulke[b]) S.ittifak[anahtar(a, b)] = 1; }); }); });
    E.ulkeler.forEach(function (u) { if (u.id !== oyuncu) S.il[u.id] = muttefik(oyuncu, u.id) ? 60 : 0; });
    komsuUlkeler(oyuncu).forEach(function (n) { if (!muttefik(oyuncu, n)) S.il[n] = -10; });
    S.u[oyuncu].ih = insan(oyuncu);
    yaz(ad(oyuncu) + " yönetimini devraldın. Hedef: dünyadaki eyaletlerin %" + Math.round(ZAFER_ORAN * 100) + "'ini ele geçirmek.", true);
    yaz("Dünya barış içinde başlıyor. NATO ve KGAÖ üyeleri kendi aralarında müttefik.");
    kaydet();
  }

  // ---------- savaş ve diplomasi ----------
  function savasIlan(a, b, sessiz) {
    if (a === b || savasta(a, b)) return;
    if (paktli(a, b)) { delete S.pakt[anahtar(a, b)]; if (a === S.oyuncu) { yaz("Saldırmazlık paktını bozdun; dünya sana güvenmiyor.", true); for (var id in S.il) iliskiEkle(id, -15); } }
    if (muttefik(a, b)) delete S.ittifak[anahtar(a, b)];
    S.savas[anahtar(a, b)] = S.tur;
    if (a === S.oyuncu) { S.il[b] = -100; var kom = komsuUlkeler(b); for (var x in S.il) if (x !== b) iliskiEkle(x, kom.indexOf(x) >= 0 ? -10 : -3); }
    if (b === S.oyuncu) S.il[a] = -100;
    if (!sessiz || a === S.oyuncu || b === S.oyuncu) yaz(ad(a) + ", " + ad(b) + " ülkesine savaş ilan etti.", a === S.oyuncu || b === S.oyuncu);
    // Savunan tarafın müttefikleri (saldıranla müttefik değillerse) savaşa girer
    muttefikleri(b).forEach(function (m) {
      if (m === a || muttefik(m, a) || savasta(m, a) || (m !== S.oyuncu && a !== S.oyuncu && hassas(m, a))) return;
      if (m === S.oyuncu) { yaz("Müttefikin " + ad(b) + " saldırıya uğradı. Ona yardım etmek için " + ad(a) + " ülkesine savaş ilan edebilirsin.", true); return; }
      S.savas[anahtar(m, a)] = S.tur;
      if (a === S.oyuncu) S.il[m] = -100;
      if (a === S.oyuncu || b === S.oyuncu) yaz(ad(m) + ", müttefiki " + ad(b) + " için " + ad(a) + " ülkesine savaş ilan etti.", true);
    });
  }
  function baris(a, b) {
    delete S.savas[anahtar(a, b)]; S.pakt[anahtar(a, b)] = S.tur + 5;
    if (a === S.oyuncu) S.il[b] = -20; if (b === S.oyuncu) S.il[a] = -20;
    yaz(ad(a) + " ile " + ad(b) + " barış imzaladı. İşgal edilen eyaletler işgalcide kaldı.", a === S.oyuncu || b === S.oyuncu);
  }
  function yokEt(uid, kim) {
    Object.keys(S.savas).forEach(function (k) { if (k.split("|").indexOf(uid) >= 0) delete S.savas[k]; });
    Object.keys(S.ittifak).forEach(function (k) { if (k.split("|").indexOf(uid) >= 0) delete S.ittifak[k]; });
    yaz(ad(uid) + " bütün topraklarını kaybetti; son eyaleti " + ad(kim) + " yönetimine geçti.", uid === S.oyuncu || kim === S.oyuncu || Math.random() < 0.3);
  }

  // Muharebe: savunan avantajlı (işgal altı 1,15 · anavatan 1,3 · başkent 1,6 · kale başına +0,25); iki tarafa ±%15 şans.
  function saldir(kaynak, hedef, n) {
    var A = S.b[kaynak], B = S.b[hedef], sald = A[0], sav = B[0];
    n = Math.min(n, A[1] - A[2]); if (n < 1) return null;
    var d = B[1], bonus = savunma(hedef), basMi = E.byId[hedef].bas && asil(hedef) === sav;
    var r = d ? (n * rnd(0.85, 1.15)) / (d * bonus * rnd(0.85, 1.15)) : 99;
    A[1] -= n;
    if (r > 1) {
      var kayip = Math.min(n - 1, Math.round(n * 0.5 / r)), kalan = n - kayip;
      sahipYap(hedef, sald); B[1] = kalan; B[2] = kalan; B[4] = Math.max(0, B[4] - 1);
      if (basMi && varMi(sav)) yaz(ad(sav) + " başkenti " + ead(hedef) + " düştü! (" + ad(sald) + ")", sald === S.oyuncu || sav === S.oyuncu || Math.random() < 0.4);
      if (!varMi(sav)) yokEt(sav, sald);
      return { kazandi: true, kayip: kayip, dusmanKayip: d, kalan: kalan, eski: sav };
    }
    var dk = Math.min(d, Math.round(d * 0.5 * r)), donen = Math.round(n * 0.2);
    B[1] -= dk; A[1] += donen; A[2] += donen;
    return { kazandi: false, kayip: n - donen, dusmanKayip: dk, eski: sav };
  }

  // İşgal altındaki eyalet: garnizon 3'ten azsa ayaklanabilir; asıl ülkesine döner (yok olmuşsa yeniden kurulur).
  function isyanRiski(pid) { var b = S.b[pid]; if (cekirdek(pid) || b[1] >= GARNIZON) return 0; return 0.08 - 0.025 * b[1]; }
  function isyanlar() {
    Object.keys(S.b).forEach(function (pid) {
      var r = isyanRiski(pid); if (!r || Math.random() >= r) return;
      var isgalci = S.b[pid][0], u = asil(pid), yeniden = !varMi(u);
      sahipYap(pid, u); S.b[pid][1] = 2 + Math.round(insanTaban(E.ulke[u]) / 3); S.b[pid][2] = 0;
      if (yeniden) { S.u[u].para = 15; yaz(ead(pid) + " halkı ayaklandı: " + ad(u) + " yeniden kuruldu!", isgalci === S.oyuncu || Math.random() < 0.5); }
      else yaz(ead(pid) + " halkı " + ad(isgalci) + " yönetimine karşı ayaklandı ve " + ad(u) + " ülkesine döndü.", isgalci === S.oyuncu || u === S.oyuncu);
      if (!savasta(u, isgalci)) S.savas[anahtar(u, isgalci)] = S.tur;
      if (isgalci === S.oyuncu) S.il[u] = -100;
      if (!varMi(isgalci)) yokEt(isgalci, u);
    });
  }

  // ---------- yapay zekâ ----------
  function dusmanKomsu(pid, uid) { return E.byId[pid].bag.some(function (n) { var s = S.b[n] && S.b[n][0]; return s && s !== uid && savasta(s, uid); }); }
  function yabanciKomsu(pid, uid) { return E.byId[pid].bag.some(function (n) { return S.b[n] && S.b[n][0] !== uid; }); }
  function aiTur(uid) {
    var U = S.u[uid], bs = bolgeler(uid); if (!bs.length) return;
    var savasVar = Object.keys(S.savas).some(function (k) { return k.split("|").indexOf(uid) >= 0; });
    var cephe = bs.filter(function (p) { return savasVar ? dusmanKomsu(p, uid) : yabanciKomsu(p, uid); });
    if (!cephe.length) cephe = bs.filter(function (p) { return yabanciKomsu(p, uid); });
    // 1) asker al: paranın %70'i, insan gücü kadar; önce garnizonu eksik işgal eyaletleri, sonra en tehlikeli cephe
    var al = Math.min(Math.floor(U.para * 0.7 / ASKER_FIYAT), insan(uid));
    if (al > 0) {
      U.para -= al * ASKER_FIYAT;
      bs.forEach(function (p) { if (al > 0 && !cekirdek(p) && S.b[p][1] < GARNIZON) { var x = Math.min(al, GARNIZON - S.b[p][1]); S.b[p][1] += x; S.b[p][2] += x; al -= x; } });
      var yer = cephe.length ? cephe.slice().sort(function (a, b) { return tehdit(b, uid) - tehdit(a, uid); }).slice(0, 3) : bs.filter(function (p) { return E.byId[p].bas; });
      if (!yer.length) yer = bs;
      for (var i = 0; i < al; i++) { S.b[yer[i % yer.length]][1]++; S.b[yer[i % yer.length]][2]++; }
    }
    // 2) iç eyaletlerdeki askerler cepheye doğru bir adım yürür
    if (cephe.length) {
      var mesafe = {}, kuyruk = cephe.slice(); cephe.forEach(function (p) { mesafe[p] = 0; });
      while (kuyruk.length) {
        var x = kuyruk.shift();
        E.byId[x].bag.forEach(function (n) { if (S.b[n] && S.b[n][0] === uid && mesafe[n] == null) { mesafe[n] = mesafe[x] + 1; kuyruk.push(n); } });
      }
      bs.forEach(function (p) {
        if (!mesafe[p]) return;
        var b = S.b[p], kalsin = cekirdek(p) ? 1 : GARNIZON, git = b[1] - b[2] - kalsin; if (git < 1) return;
        var hedef = E.byId[p].bag.filter(function (n) { return mesafe[n] === mesafe[p] - 1; })[0];
        if (hedef) { b[1] -= git; S.b[hedef][1] += git; S.b[hedef][2] += git; }
      });
    }
    // 3) saldırılar: kazanabileceği yerlere
    bolgeler(uid).forEach(function (p) {
      E.byId[p].bag.forEach(function (n) {
        var B = S.b[n], A = S.b[p]; if (!B || B[0] === uid || !savasta(uid, B[0])) return;
        var hazir = A[1] - A[2] - (cekirdek(p) ? 1 : GARNIZON); if (hazir < 1) return;
        var gerek = B[1] * savunma(n);
        if (hazir > gerek * 1.3) {
          var eski = B[0], s = saldir(p, n, Math.min(hazir, Math.ceil(gerek * 1.7) + 2));
          if (!s) return;
          if (s.kazandi && eski === S.oyuncu) yaz(ad(uid) + ", senden " + ead(n) + " eyaletini aldı" + (s.dusmanKayip ? " (" + s.dusmanKayip + " askerini kaybettin)." : "; eyalet savunmasızdı."), true);
          else if (!s.kazandi && eski === S.oyuncu) yaz(ad(uid) + " " + ead(n) + " eyaletine saldırdı ama püskürtüldü (" + s.kayip + " düşman askeri öldü).");
        }
      });
    });
    // 4) savaş ilanı: komşulardan biri (müttefikleriyle birlikte) çok zayıfsa
    if (Math.random() < 0.008 * S.ag[uid] && S.tur > 2) {
      var ben = koalisyon(uid);
      komsuUlkeler(uid).some(function (k) {
        if (savasta(uid, k) || muttefik(uid, k) || paktli(uid, k) || (k !== S.oyuncu && hassas(uid, k))) return false;
        var esik = k === S.oyuncu ? (iliski(uid) < -30 ? 1.5 : 2.2) : 1.8;
        if (ben > koalisyon(k) * esik) { savasIlan(uid, k, true); return true; }
        return false;
      });
    }
    // 5) oyuncuya kızgın ve güçlüyse
    if (!hassas(uid, S.oyuncu) && !savasta(uid, S.oyuncu) && !paktli(uid, S.oyuncu) && !muttefik(uid, S.oyuncu) && iliski(uid) < -60 &&
        komsuUlkeler(uid).indexOf(S.oyuncu) >= 0 && koalisyon(uid) > koalisyon(S.oyuncu) * 1.2 && Math.random() < 0.15) savasIlan(uid, S.oyuncu);
  }
  function tehdit(pid, uid) { var t = 0; E.byId[pid].bag.forEach(function (n) { var B = S.b[n]; if (B && B[0] !== uid && savasta(B[0], uid)) t += B[1]; }); return t; }
  function aiBarislar() {
    Object.keys(S.savas).forEach(function (k) {
      var p = k.split("|"), a = p[0], b = p[1];
      if (a === S.oyuncu || b === S.oyuncu) {
        var dus = a === S.oyuncu ? b : a;
        var zayif = guc(dus) < guc(S.oyuncu) * 0.45 || (baskentDustu(dus) && S.b[E.ulke[dus].eyaletler.filter(function (x) { return E.byId[x].bas; })[0]][0] === S.oyuncu);
        if (S.tur - S.savas[k] >= 3 && zayif && Math.random() < 0.3 && !S.teklif) { S.teklif = { tur: "baris", kim: dus }; yaz(ad(dus) + " barış istiyor.", true); }
        return;
      }
      if (S.tur - S.savas[k] >= 6 && Math.random() < (baskentDustu(a) || baskentDustu(b) ? 0.15 : 0.06)) baris(a, b);
    });
  }
  function turuBitir() {
    var o = S.oyuncu;
    S.teklif = null;
    var ulkeler = Object.keys(S.u).filter(function (u) { return u !== o && varMi(u); });
    for (var i = ulkeler.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = ulkeler[i]; ulkeler[i] = ulkeler[j]; ulkeler[j] = t; }
    ulkeler.forEach(function (u) { S.u[u].para = Math.max(0, S.u[u].para + gelir(u) - gider(u)); aiTur(u); });
    aiBarislar();
    isyanlar();
    var net = gelir(o) - gider(o); S.u[o].para += net;
    if (S.u[o].para < 0) {
      var kacan = Math.ceil(-S.u[o].para / 2); S.u[o].para = 0;
      bolgeler(o).forEach(function (p) { var x = Math.min(kacan, Math.max(0, S.b[p][1] - 1)); S.b[p][1] -= x; kacan -= x; });
      yaz("Hazine boşaldı; maaş alamayan askerlerin bir kısmı ordudan ayrıldı.", true);
    }
    for (var p in S.b) S.b[p][2] = 0;
    var og = guc(o), komsular = komsuUlkeler(o);
    for (var x in S.il) {
      if (!varMi(x) || savasta(o, x)) continue;
      var v = iliski(x); if (v > 0) v -= 1; else if (v < 0) v += 1;
      if (komsular.indexOf(x) >= 0 && og > guc(x) * 2.5 && !muttefik(o, x)) v -= 1;
      S.il[x] = v;
    }
    Object.keys(S.pakt).forEach(function (k) { if (S.pakt[k] < S.tur) delete S.pakt[k]; });
    S.tur++;
    S.u[o].ih = varMi(o) ? insan(o) : 0;
    zaferKontrol();
    kaydet();
  }
  function zaferKontrol() {
    var top = Object.keys(S.b).length, benim = bolgeler(S.oyuncu).length;
    if (!benim) S.bitti = "yenilgi"; else if (benim >= Math.ceil(top * ZAFER_ORAN)) S.bitti = "zafer";
  }

  function teklifCevap(tur, k) {
    var o = S.oyuncu, il = iliski(k), oran = koalisyon(o) / Math.max(1, koalisyon(k));
    if (tur === "baris") {
      var isgal = bolgeler(o).filter(function (p) { return asil(p) === k; }).length, sure = S.tur - (S.savas[anahtar(o, k)] || S.tur);
      return oran > 1.6 || isgal >= Math.max(1, E.ulke[k].eyaletler.length / 3) || baskentDustu(k) || (sure >= 6 && Math.random() < 0.5) || (oran > 1 && Math.random() < 0.35);
    }
    if (tur === "ittifak") return !savasta(o, k) && il >= 40 && (il >= 70 || ortakDusman(o, k) || oran > 1.5);
    if (tur === "pakt") return !savasta(o, k) && (il >= 0 || oran > 1.4);
    return false;
  }
  function ortakDusman(a, b) { return Object.keys(S.savas).some(function (k) { var p = k.split("|"), d = p[0] === a ? p[1] : p[1] === a ? p[0] : null; return d && d !== b && savasta(b, d); }); }

  // ---------- çizim ----------
  function koyu() { var t = document.documentElement.dataset.theme; return t === "dark" || (t !== "light" && matchMedia("(prefers-color-scheme: dark)").matches); }
  function dipRenk(uid, dk) {
    var o = S.oyuncu;
    if (uid === o) return dk ? "#d4a017" : "#f2c230";
    if (savasta(o, uid)) return dk ? "#a3262f" : "#e0505b";
    if (muttefik(o, uid)) return dk ? "#2e7d4f" : "#5fbf85";
    if (paktli(o, uid)) return dk ? "#2d5f8a" : "#7fb1dc";
    var v = iliski(uid), a = dk ? 60 + v * 0.25 : 200 + v * 0.35;
    return "rgb(" + Math.round(a) + "," + Math.round(a) + "," + Math.round(a - (dk ? 0 : 6)) + ")";
  }
  function ciz() {
    if (!ctx) return;
    var dk = koyu(), o = S.oyuncu, dip = S.harita === "diplomasi";
    ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = dk ? "#14283a" : "#9cc3dd"; ctx.fillRect(0, 0, tuval.width, tuval.height);
    g.uygula(ctx);
    var hedefler = hedefMod ? hedefMod.liste : {}, gorunur = [g.dunyaya(0, 0), g.dunyaya(g.w, g.h)];
    var vk = [gorunur[0][0], gorunur[0][1], gorunur[1][0], gorunur[1][1]];
    function icinde(k) { return !(k[2] < vk[0] || k[0] > vk[2] || k[3] < vk[1] || k[1] > vk[3]); }
    var ciz2 = E.eyaletler.filter(function (e) { return icinde(e.kutu); });
    ciz2.forEach(function (e) {
      var s = S.b[e.id][0];
      ctx.fillStyle = dip ? dipRenk(s, dk) : s === o ? (dk ? "#d4a017" : "#f2c230") : W.renk(s, !dk);
      ctx.fill(e.yol);
    });
    ctx.lineJoin = "round";
    if (g.s > 0.45) { ctx.strokeStyle = dk ? "rgba(0,0,0,.35)" : "rgba(60,50,40,.28)"; ctx.lineWidth = 0.6 / g.s; ciz2.forEach(function (e) { ctx.stroke(e.yol); }); }
    ctx.strokeStyle = dk ? "rgba(10,10,10,.85)" : "rgba(55,45,35,.8)"; ctx.lineWidth = 1.1 / g.s;
    E.ulkeler.forEach(function (u) { if (icinde(u.kutu)) ctx.stroke(u.sinir); });
    // cephe: oyuncuya komşu düşman eyaletleri kırmızı kenarlı
    ciz2.forEach(function (e) {
      var s = S.b[e.id][0];
      if (s !== o && savasta(o, s) && e.bag.some(function (n) { return S.b[n] && S.b[n][0] === o; })) { ctx.strokeStyle = "#d62839"; ctx.lineWidth = 2 / g.s; ctx.stroke(e.yol); }
    });
    Object.keys(hedefler).forEach(function (id) {
      ctx.setLineDash([6 / g.s, 4 / g.s]); ctx.strokeStyle = hedefler[id] === "saldir" ? "#ff2d2d" : hedefler[id] === "tasi" ? "#1b8a4a" : "#7a7a7a";
      ctx.lineWidth = 2.6 / g.s; ctx.stroke(E.byId[id].yol); ctx.setLineDash([]);
    });
    if (sec) { ctx.strokeStyle = "#ffffff"; ctx.lineWidth = 3.4 / g.s; ctx.stroke(E.byId[sec].yol); ctx.strokeStyle = "#111"; ctx.lineWidth = 1.4 / g.s; ctx.stroke(E.byId[sec].yol); }
    // başkentler, eyalet adları ve asker sayıları
    ctx.setTransform(g.dpr, 0, 0, g.dpr, 0, 0);
    ctx.textAlign = "center"; ctx.textBaseline = "middle";
    var konan = [];
    function bos(k) { for (var i = 0; i < konan.length; i++) { var q = konan[i]; if (k[0] < q[2] && q[0] < k[2] && k[1] < q[3] && q[1] < k[3]) return false; } konan.push(k); return true; }
    function oncelik(e) { return (e.id === sec ? 4 : 0) + (hedefler[e.id] ? 3 : 0) + (S.b[e.id][0] === o ? 2 : 0) + (e.bas ? 1 : 0); }
    ciz2.slice().sort(function (a, b) { return oncelik(b) - oncelik(a) || b.alan - a.alan; }).forEach(function (e) {
      var gen = (e.kutu[2] - e.kutu[0]) * g.s, onemli = e.id === sec || hedefler[e.id] || S.b[e.id][0] === o, p = g.ekrana(e.m[0], e.m[1]);
      if (e.bas && gen > 10) { ctx.fillStyle = "#fff"; ctx.beginPath(); ctx.arc(p[0], p[1] + 12, 3.2, 0, 7); ctx.fill(); ctx.fillStyle = "#111"; ctx.beginPath(); ctx.arc(p[0], p[1] + 12, 1.7, 0, 7); ctx.fill(); }
      if (gen > 90) {
        ctx.font = "600 10px system-ui, sans-serif";
        var aw = ctx.measureText(e.ad).width / 2 + 2;
        if (bos([p[0] - aw, p[1] - 21, p[0] + aw, p[1] - 7])) ctx.lineWidth = 3; ctx.strokeStyle = dk ? "rgba(0,0,0,.65)" : "rgba(255,255,255,.8)";
        { ctx.strokeText(e.ad, p[0], p[1] - 14); ctx.fillStyle = dk ? "#f0ece2" : "#2a2418"; ctx.fillText(e.ad, p[0], p[1] - 14); }
      }
      if (gen < (onemli ? 12 : 30)) return;
      var t = String(S.b[e.id][1]); ctx.font = "700 11px system-ui, sans-serif"; var w = ctx.measureText(t).width + 8;
      if (!bos([p[0] - w / 2 - 1, p[1] - 9, p[0] + w / 2 + 1, p[1] + 9]) && !onemli) return;
      ctx.fillStyle = S.b[e.id][0] === o ? "rgba(60,40,0,.85)" : "rgba(20,20,20,.72)";
      ctx.beginPath(); if (ctx.roundRect) ctx.roundRect(p[0] - w / 2, p[1] - 8, w, 16, 5); else ctx.rect(p[0] - w / 2, p[1] - 8, w, 16); ctx.fill();
      ctx.fillStyle = "#fff"; ctx.fillText(t, p[0], p[1] + 0.5);
    });
    var lj = $("hk-lejant"); if (lj) lj.hidden = !dip;
  }

  // ---------- arayüz ----------
  var CSS = ".hk{display:flex;flex-direction:column;gap:8px}.hk-durum{display:flex;flex-wrap:wrap;gap:6px 14px;align-items:center;font-size:.84rem;color:var(--muted)}" +
    ".hk-durum b{color:var(--fg);font-variant-numeric:tabular-nums}.hk-harita{position:relative;height:56vh;min-height:300px;border-radius:14px;overflow:hidden;border:1px solid var(--line)}" +
    ".hk-harita canvas{position:absolute;inset:0;width:100%;height:100%}.hk-zoom{position:absolute;right:8px;top:8px;display:grid;gap:6px}" +
    ".hk-zoom button{width:38px;height:38px;border-radius:10px;border:1px solid var(--line);background:var(--surface);color:var(--fg);font-size:1.1rem;font-weight:700}" +
    ".hk-lejant{position:absolute;left:8px;bottom:8px;display:flex;flex-wrap:wrap;gap:4px 10px;max-width:70%;padding:6px 8px;border-radius:10px;background:var(--surface);font-size:.74rem;color:var(--fg);border:1px solid var(--line)}" +
    ".hk-lejant i{display:inline-block;width:10px;height:10px;border-radius:3px;margin-right:4px;vertical-align:-1px}" +
    ".hk-panel{border:1px solid var(--line);border-radius:14px;background:var(--surface);padding:12px 14px}.hk-panel h3{margin:0 0 4px;font-size:1.05rem}" +
    ".hk-panel p{margin:2px 0;color:var(--muted);font-size:.86rem}.hk-panel .ok{color:#2e8b57}.hk-panel .kotu{color:#d62839}.hk-rozet{display:inline-block;font-size:.72rem;font-weight:700;padding:1px 7px;border-radius:999px;background:#1b1b1b;color:#fff;margin-left:6px;vertical-align:2px}" +
    ".hk-dugmeler{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}.hk-dugmeler button{flex:1 1 auto}" +
    ".hk-alt{display:flex;gap:8px}.hk-alt .btn-primary{flex:2}.hk-alt .btn-sec{flex:1}" +
    ".hk-kaydir{display:flex;align-items:center;gap:10px;margin:8px 0}.hk-kaydir input{flex:1}.hk-kaydir b{min-width:3ch;text-align:right;font-variant-numeric:tabular-nums}" +
    ".hk-gunluk{list-style:none;margin:0;padding:0;max-height:46vh;overflow:auto}.hk-gunluk li{padding:6px 0;border-bottom:1px solid var(--line);font-size:.86rem}" +
    ".hk-gunluk li.o{font-weight:600}.hk-gunluk small{color:var(--muted);margin-right:6px}" +
    ".hk-liste{display:grid;gap:6px;max-height:46vh;overflow:auto;margin-top:8px}.hk-sat{display:flex;justify-content:space-between;align-items:center;gap:8px;padding:8px 10px;border:1px solid var(--line);border-radius:10px;background:var(--surface);color:var(--fg);font:inherit;text-align:left}" +
    ".hk-sat small{color:var(--muted)}.hk-ara{width:100%;padding:10px 12px;border:1px solid var(--line);border-radius:10px;background:var(--surface);color:var(--fg);font:inherit}" +
    ".hk-bilgi{font-size:.84rem;color:var(--muted);line-height:1.5}.hk-sonuc{text-align:center;padding:18px}.hk-sonuc h2{font-family:var(--font-display);font-weight:400}" +
    ".hk-yatirim{display:grid;grid-template-columns:1fr 1fr;gap:6px;margin-top:8px}.hk-yatirim button{text-align:left;padding:8px 10px}.hk-yatirim small{display:block;color:var(--muted);font-weight:400}";
  function stil() { var e = document.getElementById("hk-stil"); if (!e) { e = document.createElement("style"); e.id = "hk-stil"; document.head.appendChild(e); } e.textContent = CSS; }

  function baslangic() {
    var kayit = K.store.get(kayitAnahtari(), null), d = E;
    K.store.del("tg_hakimiyet_" + ((K.kullanici() || {}).uid || "x")); // eski (eyaletsiz) sürümün kaydı
    if (kayit && (kayit.v !== 2 || !d.ulke[kayit.oyuncu] || Object.keys(kayit.b || {}).some(function (p) { return !d.byId[p]; }))) kayit = null;
    kok.innerHTML = '<div class="page page-pad game-start"><div class="gm-hero"><h2>Hâkimiyet</h2><p>Bugünün dünyasında bir ülkenin yönetimini al. Ülkeler gerçek il sınırlarından oluşan eyaletlere bölünmüştür; ordular her tur bir eyalet ilerler. ' +
      'Her tur (bir ay) vergi toplar, asker alır, sanayi ve kale kurar, savaş ilan eder, barış, ittifak ve saldırmazlık paktı önerirsin. İşgal ettiğin eyaletlerde garnizon tutmazsan halk ayaklanır. ' +
      'Ülkelerin gücü gerçek nüfus ve ekonomi verisinden gelir. Dünyadaki eyaletlerin %' + Math.round(ZAFER_ORAN * 100) + "'ini ele geçiren kazanır.</p></div>" +
      (kayit && !kayit.bitti ? '<button class="btn btn-primary" type="button" id="hk-devam">Devam et: ' + esc(ad(kayit.oyuncu)) + ' · ' + tarih(kayit.tur) + '</button>' : '') +
      '<div class="sub-head"><h2>Yeni oyun: ülkeni seç</h2><span>' + d.ulkeler.length + ' ülke · ' + d.eyaletler.length + ' eyalet</span></div>' +
      '<input class="hk-ara" id="hk-ara" type="search" placeholder="Ülke ara…" aria-label="Ülke ara">' +
      '<div class="hk-liste" id="hk-liste"></div>' +
      '<p class="hk-bilgi">Harita: Natural Earth il/eyalet sınırları ve şehir nüfusları (kamu malı). Eyaletler birkaç ilin birleşimidir; sınırlar sadeleştirilmiştir ve tartışmalı bölgeler için resmî bir görüş içermez. Oyundaki savaşlar ve ittifaklar kurgudur.</p></div>';
    var sirali = d.ulkeler.slice().sort(function (a, b) { return (gelirTaban(b) * 2 + insanTaban(b) * 3) - (gelirTaban(a) * 2 + insanTaban(a) * 3); });
    function listele(q) {
      q = (q || "").toLocaleLowerCase("tr");
      $("hk-liste").innerHTML = sirali.filter(function (u) { return !q || u.ad.toLocaleLowerCase("tr").indexOf(q) >= 0; }).map(function (u) {
        var puan = gelirTaban(u) * 2 + insanTaban(u) * 3, zor = puan >= 70 ? "Büyük güç" : puan >= 50 ? "Güçlü" : puan >= 32 ? "Orta" : "Zor başlangıç";
        return '<button type="button" class="hk-sat" data-id="' + u.id + '"><span>' + esc(u.ad) + '<br><small>Gelir ' + gelirTaban(u) + ' · İnsan gücü ' + insanTaban(u) + ' · ' + u.eyaletler.length + ' eyalet</small></span><small>' + zor + '</small></button>';
      }).join("");
    }
    listele();
    $("hk-ara").addEventListener("input", function () { listele(this.value); });
    $("hk-liste").addEventListener("click", function (e) {
      var b = e.target.closest("[data-id]"); if (!b) return;
      if (kayit && !kayit.bitti && !confirm("Kayıtlı oyunun silinecek. " + ad(b.dataset.id) + " ile yeni oyuna başlansın mı?")) return;
      yeniOyun(b.dataset.id); oyunEkrani();
    });
    if ($("hk-devam")) $("hk-devam").addEventListener("click", function () { S = kayit; S.harita = S.harita || "siyasi"; sahiplikKur(); oyunEkrani(); });
  }

  function oyunEkrani() {
    window.scrollTo(0, 0);
    sec = null; hedefMod = null;
    kok.innerHTML = '<div class="page page-pad hk"><div class="hk-durum" id="hk-durum"></div>' +
      '<div class="hk-harita"><canvas id="hk-c" aria-label="Dünya haritası; eyalet seçmek için dokun"></canvas>' +
      '<div class="hk-zoom"><button type="button" id="hk-z1" aria-label="Yakınlaştır">+</button><button type="button" id="hk-z2" aria-label="Uzaklaştır">−</button>' +
      '<button type="button" id="hk-z3" aria-label="Ülkeme git">◎</button><button type="button" id="hk-mod" aria-label="Harita görünümü: siyasi / diplomasi">◐</button></div>' +
      '<div class="hk-lejant" id="hk-lejant" hidden><span><i style="background:#f2c230"></i>Sen</span><span><i style="background:#5fbf85"></i>Müttefik</span><span><i style="background:#7fb1dc"></i>Pakt</span><span><i style="background:#e0505b"></i>Savaş</span><span><i style="background:linear-gradient(90deg,#aaa,#eee)"></i>İlişki</span></div></div>' +
      '<div class="hk-panel" id="hk-panel"></div>' +
      '<div class="hk-alt"><button type="button" class="btn btn-primary" id="hk-tur">Turu bitir</button><button type="button" class="btn-sec" id="hk-dip">Diplomasi</button><button type="button" class="btn-sec" id="hk-log">Olaylar</button></div></div>';
    tuval = $("hk-c"); ctx = tuval.getContext("2d");
    g = W.Gorunum(tuval, { ciz: ciz, dokun: dokun });
    g.dunyaH = E.h; g.sMax = 80;
    function boyut() { g.boyutla(); g.sMin = Math.min(g.w / 3600, g.h / E.h) * 0.95; g.sinirla(); ciz(); }
    g.boyutla(); g.sMin = Math.min(g.w / 3600, g.h / E.h) * 0.95;
    ulkeyeGit();
    temizle();
    var mm = matchMedia("(prefers-color-scheme: dark)");
    window.addEventListener("resize", boyut); mm.addEventListener && mm.addEventListener("change", ciz);
    temizle = function () { window.removeEventListener("resize", boyut); mm.removeEventListener && mm.removeEventListener("change", ciz); temizle = function () {}; };
    K.cikisAyarla(function () { temizle(); ctx = null; });
    $("hk-z1").addEventListener("click", function () { g.yakinlas(1.5, g.w / 2, g.h / 2); });
    $("hk-z2").addEventListener("click", function () { g.yakinlas(1 / 1.5, g.w / 2, g.h / 2); });
    $("hk-z3").addEventListener("click", ulkeyeGit);
    $("hk-mod").addEventListener("click", function () { S.harita = S.harita === "diplomasi" ? "siyasi" : "diplomasi"; K.toast(S.harita === "diplomasi" ? "Diplomasi haritası" : "Siyasi harita"); ciz(); });
    $("hk-tur").addEventListener("click", function () {
      var b = this; b.disabled = true; b.textContent = "Dünya hareket ediyor…";
      setTimeout(function () {
        var onceki = S.gunluk.length ? S.gunluk[0] : null;
        turuBitir(); sec = null; hedefMod = null; durum(); ciz();
        b.disabled = false; b.textContent = "Turu bitir";
        if (S.bitti) return sonEkran();
        var yeni = []; for (var i = 0; i < S.gunluk.length && S.gunluk[i] !== onceki; i++) if (S.gunluk[i].o) yeni.push(S.gunluk[i]);
        if (S.teklif) teklifPanel(); else if (yeni.length) panelHTML('<h3>' + tarih() + '</h3>' + yeni.slice(0, 6).map(function (x) { return '<p>' + esc(x.m) + '</p>'; }).join("")); else bosPanel();
      }, 30);
    });
    $("hk-dip").addEventListener("click", diplomasiPanel);
    $("hk-log").addEventListener("click", gunlukPanel);
    durum(); bosPanel(); ciz();
  }
  function ulkeyeGit() {
    var bs = bolgeler(S.oyuncu), k = [1e9, 1e9, -1e9, -1e9];
    bs.forEach(function (p) { var q = E.byId[p].kutu; if (q[2] - q[0] > 1500) q = [E.byId[p].m[0] - 150, E.byId[p].m[1] - 100, E.byId[p].m[0] + 150, E.byId[p].m[1] + 100]; k = [Math.min(k[0], q[0]), Math.min(k[1], q[1]), Math.max(k[2], q[2]), Math.max(k[3], q[3])]; });
    if (!bs.length) k = [0, 0, 3600, E.h];
    var gen = Math.max((k[2] - k[0]) * 0.8, 200), yuk = Math.max((k[3] - k[1]) * 0.8, 140), cx = (k[0] + k[2]) / 2, cy = (k[1] + k[3]) / 2;
    g.sigdir([cx - gen, cy - yuk, cx + gen, cy + yuk], 0); g.sinirla(); ciz();
  }
  function durum() {
    var o = S.oyuncu, net = gelir(o) - gider(o), top = Object.keys(S.b).length, b = bolgeler(o).length;
    $("hk-durum").innerHTML = '<span><b>' + tarih() + '</b></span><span>' + esc(ad(o)) + '</span><span>Hazine <b>' + Math.floor(S.u[o].para) + '</b> (' + (net >= 0 ? "+" : "") + net + ')</span>' +
      '<span>Ordu <b>' + ordu(o) + '</b></span><span>İnsan gücü <b>' + S.u[o].ih + '</b></span><span>Eyalet <b>' + b + '</b>/' + Math.ceil(top * ZAFER_ORAN) + '</span>';
  }
  function panelHTML(h) { $("hk-panel").innerHTML = h; }
  function bosPanel() { panelHTML('<p>Bir eyalete dokun. Kendi eyaletinde asker alır, sanayi ya da kale kurar, askerlerini komşu eyalete taşır ya da saldırırsın; başka bir ülkenin eyaletine dokununca onunla diplomasi yaparsın. Haritayı iki parmakla yakınlaştır, sürükleyerek kaydır; ◐ diplomasi haritasını açar.</p>'); }

  function iliskiYazi(k) {
    var o = S.oyuncu, v = iliski(k);
    if (savasta(o, k)) return '<span class="kotu">Savaştasınız</span>';
    if (muttefik(o, k)) return '<span class="ok">Müttefik</span> · ilişki ' + v;
    if (paktli(o, k)) return 'Saldırmazlık paktı (' + (S.pakt[anahtar(o, k)] - S.tur + 1) + ' tur) · ilişki ' + v;
    return 'İlişki ' + '<span class="' + (v >= 30 ? "ok" : v <= -30 ? "kotu" : "") + '">' + v + '</span>';
  }

  function dokun(wx, wy) {
    var bul = null;
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    for (var i = E.eyaletler.length - 1; i >= 0; i--) {
      var e = E.eyaletler[i], k = e.kutu; if (wx < k[0] - 2 || wx > k[2] + 2 || wy < k[1] - 2 || wy > k[3] + 2) continue;
      if (ctx.isPointInPath(e.yol, wx, wy)) { bul = e.id; break; }
    }
    if (hedefMod) { if (bul && hedefMod.liste[bul]) return hedefSecildi(bul); hedefMod = null; }
    sec = bul; ciz();
    if (!bul) return bosPanel();
    eyaletPanel(bul);
  }

  function yatirimFiyat(tur, seviye) { return tur === "sanayi" ? 30 + 30 * seviye : 25 + 25 * seviye; }
  function eyaletPanel(pid) {
    var o = S.oyuncu, b = S.b[pid], e = E.byId[pid], sahip = b[0];
    var baslik = '<h3>' + esc(e.ad) + (e.bas ? '<span class="hk-rozet">Başkent</span>' : '') + ' <small style="font-weight:400;color:var(--muted)">' + esc(ad(e.u)) +
      (sahip !== e.u ? ' · ' + esc(ad(sahip)) + ' işgalinde' : '') + '</small></h3>';
    var risk = isyanRiski(pid);
    var bilgi = '<p>Asker <b>' + b[1] + '</b>' + (b[2] ? ' (' + b[2] + ' tanesi bu tur hareket etti)' : '') + ' · Gelir ' + bir(eGelir(pid)) + ' · İnsan gücü ' + bir(eInsan(pid)) +
      ' · Savunma ×' + bir(savunma(pid)) + (b[3] ? ' · Sanayi ' + b[3] : '') + (b[4] ? ' · Kale ' + b[4] : '') + '</p>' +
      (!cekirdek(pid) ? '<p class="' + (risk ? "kotu" : "") + '">İşgal altında: ' + (risk ? 'isyan riski her tur %' + Math.round(risk * 100) + ' (en az ' + GARNIZON + ' asker isyanı önler).' : 'garnizon yeterli, isyan riski yok.') + '</p>' : '');
    if (sahip === o) {
      var hazir = b[1] - b[2], maxAl = Math.max(0, Math.min(Math.floor(S.u[o].para / ASKER_FIYAT), S.u[o].ih));
      var sf = yatirimFiyat("sanayi", b[3]), kf = yatirimFiyat("kale", b[4]);
      var toplanabilir = e.bag.filter(function (n) { return S.b[n] && S.b[n][0] === o && S.b[n][1] - S.b[n][2] - (cekirdek(n) ? 1 : GARNIZON) > 0; }).length;
      panelHTML(baslik + bilgi +
        '<p>Asker: tanesi ' + ASKER_FIYAT + ' altın; bu tur en çok ' + maxAl + ' (hazine ve insan gücü sınırı). Bakım asker başına ' + bir(BAKIM) + ' altın/tur.</p>' +
        '<div class="hk-dugmeler"><button type="button" class="btn-sec" data-al="1" ' + (maxAl < 1 ? "disabled" : "") + '>+1 asker</button><button type="button" class="btn-sec" data-al="5" ' + (maxAl < 5 ? "disabled" : "") + '>+5</button>' +
        '<button type="button" class="btn-sec" data-al="' + maxAl + '" ' + (maxAl < 1 ? "disabled" : "") + '>En çok (' + maxAl + ')</button></div>' +
        '<div class="hk-yatirim"><button type="button" class="btn-sec" data-yat="sanayi" ' + (b[3] >= 3 || S.u[o].para < sf ? "disabled" : "") + '>Sanayi ' + (b[3] >= 3 ? "(en üst)" : (b[3] + 1) + ' kur · ' + sf + ' altın') + '<small>Eyalet geliri +%25</small></button>' +
        '<button type="button" class="btn-sec" data-yat="kale" ' + (b[4] >= 2 || S.u[o].para < kf ? "disabled" : "") + '>Kale ' + (b[4] >= 2 ? "(en üst)" : (b[4] + 1) + ' kur · ' + kf + ' altın') + '<small>Savunma +0,25</small></button></div>' +
        '<div class="hk-dugmeler"><button type="button" class="btn btn-primary" id="hk-hareket" ' + (hazir < 1 ? "disabled" : "") + '>Asker gönder (taşı ya da saldır) · hazır ' + hazir + '</button>' +
        '<button type="button" class="btn-sec" id="hk-topla" ' + (toplanabilir ? "" : "disabled") + '>Komşu eyaletlerden asker topla</button></div>');
      $("hk-panel").querySelectorAll("[data-al]").forEach(function (x) {
        x.addEventListener("click", function () { var n = +x.dataset.al; if (n < 1) return; S.u[o].para -= n * ASKER_FIYAT; S.u[o].ih -= n; b[1] += n; b[2] += n; kaydet(); durum(); ciz(); eyaletPanel(pid); });
      });
      $("hk-panel").querySelectorAll("[data-yat]").forEach(function (x) {
        x.addEventListener("click", function () {
          var t = x.dataset.yat, f = yatirimFiyat(t, t === "sanayi" ? b[3] : b[4]); if (S.u[o].para < f) return;
          S.u[o].para -= f; if (t === "sanayi") b[3]++; else b[4]++;
          yaz(e.ad + ": " + (t === "sanayi" ? "sanayi " + b[3] + ". seviyeye çıktı." : "kale " + b[4] + ". seviyeye çıktı."));
          kaydet(); durum(); eyaletPanel(pid);
        });
      });
      $("hk-topla").addEventListener("click", function () {
        var toplam = 0;
        e.bag.forEach(function (n) {
          var B = S.b[n]; if (!B || B[0] !== o) return; var git = B[1] - B[2] - (cekirdek(n) ? 1 : GARNIZON); if (git < 1) return;
          B[1] -= git; b[1] += git; b[2] += git; toplam += git;
        });
        kaydet(); ciz(); eyaletPanel(pid);
        var p = document.createElement("p"); p.innerHTML = "<b>" + toplam + " asker " + esc(e.ad) + " eyaletine geldi.</b>"; $("hk-panel").insertBefore(p, $("hk-panel").children[1] || null);
      });
      $("hk-hareket").addEventListener("click", function () {
        var liste = {};
        e.bag.forEach(function (n) { var s = S.b[n] && S.b[n][0]; if (!s) return; liste[n] = s === o ? "tasi" : savasta(o, s) ? "saldir" : "diger"; });
        hedefMod = { kaynak: pid, liste: liste }; ciz();
        panelHTML(baslik + '<p>Hedef eyalete dokun: <span class="ok">yeşil</span> kendi eyaletin (taşı), <span class="kotu">kırmızı</span> savaştığın ülke (saldır), gri diğer komşular (önce savaş ilan etmelisin). Deniz yolları da sayılır.</p>' +
          '<div class="hk-dugmeler"><button type="button" class="btn-sec" id="hk-iptal">Vazgeç</button></div>');
        $("hk-iptal").addEventListener("click", function () { hedefMod = null; ciz(); eyaletPanel(pid); });
      });
      return;
    }
    var dip = '<p>' + esc(ad(sahip)) + ': ' + iliskiYazi(sahip) + ' · Ordu ' + ordu(sahip) + ' · ' + bolgeler(sahip).length + ' eyalet' + (baskentDustu(sahip) ? ' · <span class="kotu">başkenti işgal altında</span>' : '') + '</p>';
    panelHTML(baslik + bilgi + dip + diplomasiDugmeleri(sahip));
    dipBagla(sahip, function () { eyaletPanel(pid); });
  }

  function hedefSecildi(hid) {
    var kaynak = hedefMod.kaynak, tip = hedefMod.liste[hid], o = S.oyuncu, A = S.b[kaynak], B = S.b[hid], hazir = A[1] - A[2];
    sec = hid; ciz();
    if (tip === "diger") {
      var sahip = B[0];
      panelHTML('<h3>' + esc(ead(hid)) + '</h3><p>' + esc(ad(sahip)) + ' ile savaşta değilsin. Saldırmak için önce savaş ilan etmelisin.</p><p>' + iliskiYazi(sahip) + '</p>' +
        '<div class="hk-dugmeler"><button type="button" class="btn-sec" id="hk-ilan">Savaş ilan et</button><button type="button" class="btn-sec" id="hk-iptal">Vazgeç</button></div>');
      $("hk-ilan").addEventListener("click", function () { if (!ilanOnay(sahip)) return; savasIlan(o, sahip); kaydet(); hedefMod.liste[hid] = "saldir"; durum(); hedefSecildi(hid); });
      $("hk-iptal").addEventListener("click", function () { hedefMod = null; sec = kaynak; ciz(); eyaletPanel(kaynak); });
      return;
    }
    var saldiri = tip === "saldir", bonus = savunma(hid);
    var kalsin = cekirdek(kaynak) ? 1 : 0;
    var enCok = Math.max(1, Math.min(hazir, A[1] - kalsin));
    var varsayilan = saldiri ? Math.min(enCok, Math.ceil(B[1] * bonus * 1.35) + 1) : enCok;
    panelHTML('<h3>' + (saldiri ? "Saldırı: " : "Taşı: ") + esc(ead(kaynak)) + ' → ' + esc(ead(hid)) + '</h3>' +
      (saldiri ? '<p>Savunan: ' + B[1] + ' asker × ' + bir(bonus) + ' savunma' + (E.byId[hid].bas && asil(hid) === B[0] ? ' (başkent)' : B[0] === asil(hid) ? ' (anavatan)' : ' (işgal altı)') + (B[4] ? ', kale ' + B[4] : '') + '. Kazanmak için yaklaşık ' + Math.ceil(B[1] * bonus) + '+ asker gerekir.</p>' : '<p>Taşınan askerler bu tur bir daha hareket edemez.</p>') +
      '<div class="hk-kaydir"><label for="hk-n">Asker</label><input type="range" id="hk-n" min="1" max="' + enCok + '" value="' + varsayilan + '"><b id="hk-nb">' + varsayilan + '</b></div>' +
      '<p id="hk-kalan"></p>' +
      '<div class="hk-dugmeler"><button type="button" class="btn btn-primary" id="hk-git">' + (saldiri ? "Saldır" : "Taşı") + '</button><button type="button" class="btn-sec" id="hk-iptal">Vazgeç</button></div>');
    function kalanYaz() {
      var n = +$("hk-n").value, k = A[1] - n; $("hk-nb").textContent = n;
      $("hk-kalan").innerHTML = esc(ead(kaynak)) + ' eyaletinde ' + k + ' asker kalacak.' + (!cekirdek(kaynak) && k < GARNIZON ? ' <span class="kotu">İşgal altındaki eyalette ' + GARNIZON + ' askerden az kalırsa halk ayaklanabilir.</span>' : '');
    }
    kalanYaz();
    $("hk-n").addEventListener("input", kalanYaz);
    $("hk-iptal").addEventListener("click", function () { hedefMod = null; sec = kaynak; ciz(); eyaletPanel(kaynak); });
    $("hk-git").addEventListener("click", function () {
      var n = +$("hk-n").value; hedefMod = null;
      if (!saldiri) { A[1] -= n; B[1] += n; B[2] += n; kaydet(); sec = hid; ciz(); durum(); eyaletPanel(hid); return; }
      var eski = B[0], s = saldir(kaynak, hid, n);
      if (!s) return;
      if (s.kazandi) { yaz(ead(hid) + " ele geçirildi! (" + s.kayip + " kayıp, düşman " + s.dusmanKayip + " asker kaybetti)", true); iliskiEkle(eski, -10); }
      else yaz(ead(hid) + " saldırısı püskürtüldü (" + s.kayip + " kayıp, düşman " + s.dusmanKayip + " asker kaybetti).", true);
      zaferKontrol(); kaydet(); durum(); sec = s.kazandi ? hid : kaynak; ciz();
      if (S.bitti) return sonEkran();
      panelHTML('<h3>' + (s.kazandi ? "Zafer: " + esc(ead(hid)) + " senin" : "Saldırı başarısız") + '</h3><p>' + esc(S.gunluk[0].m) + '</p>' +
        (s.kazandi ? '<p>İşgal ettiğin eyalette en az ' + GARNIZON + ' asker tutmazsan halk ayaklanabilir.</p>' : '') +
        '<div class="hk-dugmeler"><button type="button" class="btn-sec" id="hk-tamam">Tamam</button></div>');
      $("hk-tamam").addEventListener("click", function () { eyaletPanel(sec); });
    });
  }

  function ilanOnay(k) {
    var m = muttefikleri(k).filter(function (x) { return !muttefik(x, S.oyuncu) && x !== S.oyuncu; });
    var uyari = (paktli(S.oyuncu, k) ? "Aranızda saldırmazlık paktı var; bozarsan bütün ülkelerle ilişkin kötüleşir.\n" : "") + (muttefik(S.oyuncu, k) ? "Bu ülke müttefikin; ittifak bozulacak.\n" : "") +
      (m.length ? "Müttefikleri de sana savaş ilan edecek: " + m.slice(0, 6).map(ad).join(", ") + (m.length > 6 ? " ve " + (m.length - 6) + " ülke daha" : "") + ".\n" : "");
    return confirm(ad(k) + " ülkesine savaş ilan edilsin mi?\n" + uyari);
  }
  function diplomasiDugmeleri(k) {
    var o = S.oyuncu; if (k === o) return "";
    var d = [];
    if (savasta(o, k)) d.push('<button type="button" class="btn-sec" data-dip="baris">Barış teklif et</button>');
    else {
      d.push('<button type="button" class="btn-sec" data-dip="savas">Savaş ilan et</button>');
      d.push(!muttefik(o, k) ? '<button type="button" class="btn-sec" data-dip="ittifak">İttifak öner</button>' : '<button type="button" class="btn-sec" data-dip="boz">İttifakı boz</button>');
      if (!paktli(o, k) && !muttefik(o, k)) d.push('<button type="button" class="btn-sec" data-dip="pakt">Saldırmazlık paktı öner</button>');
    }
    d.push('<button type="button" class="btn-sec" data-dip="hediye" ' + (S.u[o].para < HEDIYE ? "disabled" : "") + '>Hediye gönder (' + HEDIYE + ' altın)</button>');
    return '<div class="hk-dugmeler">' + d.join("") + '</div>';
  }
  function dipBagla(k, sonra) {
    var o = S.oyuncu;
    $("hk-panel").querySelectorAll("[data-dip]").forEach(function (x) {
      x.addEventListener("click", function () {
        var t = x.dataset.dip, mesaj = "";
        if (t === "savas") { if (!ilanOnay(k)) return; savasIlan(o, k); mesaj = ad(k) + " ile savaştasın."; }
        else if (t === "baris") { if (teklifCevap("baris", k)) { baris(o, k); mesaj = ad(k) + " barışı kabul etti. İşgal ettiğin eyaletler sende kalır; 5 tur birbirinize saldıramazsınız."; } else mesaj = ad(k) + " barışı reddetti. Daha fazla eyaletini ya da başkentini almalı veya beklemelisin."; }
        else if (t === "ittifak") { if (teklifCevap("ittifak", k)) { S.ittifak[anahtar(o, k)] = 1; iliskiEkle(k, 10); mesaj = ad(k) + " ittifakı kabul etti. Biri size saldırırsa birbirinizi savunursunuz."; yaz(ad(k) + " ile ittifak kuruldu.", true); } else { iliskiEkle(k, -3); mesaj = ad(k) + " ittifakı reddetti (ilişki en az 40 olmalı; ortak bir düşman ya da güçlü bir ordu ikna eder)."; } }
        else if (t === "boz") { if (!confirm(ad(k) + " ile ittifak bozulsun mu?")) return; delete S.ittifak[anahtar(o, k)]; iliskiEkle(k, -40); mesaj = "İttifak bozuldu."; yaz(ad(k) + " ile ittifak bozuldu.", true); }
        else if (t === "pakt") { if (teklifCevap("pakt", k)) { S.pakt[anahtar(o, k)] = S.tur + PAKT_SURE - 1; iliskiEkle(k, 5); mesaj = ad(k) + " ile " + PAKT_SURE + " turluk saldırmazlık paktı imzalandı."; yaz(mesaj, true); } else mesaj = ad(k) + " paktı reddetti (ilişkiniz kötü)."; }
        else if (t === "hediye") { S.u[o].para -= HEDIYE; var once = iliski(k); iliskiEkle(k, savasta(o, k) ? 0 : 12); mesaj = savasta(o, k) ? "Savaştayken hediye işe yaramaz." : ad(k) + " hediyeni aldı. İlişki " + once + " → " + iliski(k) + "."; }
        kaydet(); durum(); ciz(); sonra();
        var p = document.createElement("p"); p.innerHTML = "<b>" + esc(mesaj) + "</b>"; $("hk-panel").insertBefore(p, $("hk-panel").children[1] || null);
      });
    });
  }
  function diplomasiPanel() {
    var o = S.oyuncu, l = komsuUlkeler(o).concat(muttefikleri(o)).concat(Object.keys(S.savas).map(function (k) { var p = k.split("|"); return p[0] === o ? p[1] : p[1] === o ? p[0] : null; }).filter(Boolean));
    var tek = {}; l = l.filter(function (k) { if (tek[k] || !varMi(k)) return false; tek[k] = 1; return true; });
    var tum = E.ulkeler.map(function (u) { return u.id; }).filter(function (k) { return k !== o && varMi(k) && !tek[k]; }).sort(function (a, b) { return ad(a).localeCompare(ad(b), "tr"); });
    var kom = komsuUlkeler(o);
    panelHTML('<h3>Diplomasi</h3><p>Önce komşuların, müttefiklerin ve savaştığın ülkeler; sonra bütün ülkeler.</p>' +
      '<div class="hk-liste" id="hk-dl">' + l.concat(tum).map(function (k) {
        return '<button type="button" class="hk-sat" data-k="' + k + '"><span>' + esc(ad(k)) + '<br><small>' + iliskiYazi(k).replace(/<[^>]+>/g, "") + ' · Ordu ' + ordu(k) + ' · ' + bolgeler(k).length + ' eyalet</small></span><small>' + (kom.indexOf(k) >= 0 ? "Komşu" : "") + '</small></button>';
      }).join("") + '</div>');
    $("hk-dl").addEventListener("click", function (e) {
      var b = e.target.closest("[data-k]"); if (!b) return; var k = b.dataset.k;
      panelHTML('<h3>' + esc(ad(k)) + '</h3><p>' + iliskiYazi(k) + ' · Ordu ' + ordu(k) + ' · ' + bolgeler(k).length + ' eyalet · Gelir ' + gelir(k) + (baskentDustu(k) ? ' · <span class="kotu">başkenti işgal altında</span>' : '') + '</p>' + diplomasiDugmeleri(k) +
        '<div class="hk-dugmeler"><button type="button" class="btn-sec" id="hk-geri">Listeye dön</button></div>');
      dipBagla(k, function () { b.click(); });
      $("hk-geri").addEventListener("click", diplomasiPanel);
    });
  }
  function gunlukPanel() {
    panelHTML('<h3>Olaylar</h3><ul class="hk-gunluk">' + S.gunluk.map(function (x) {
      return '<li class="' + (x.o ? "o" : "") + '"><small>' + tarih(x.t) + '</small>' + esc(x.m) + '</li>';
    }).join("") + '</ul>');
  }
  function teklifPanel() {
    var t = S.teklif; if (!t) return bosPanel();
    panelHTML('<h3>' + esc(ad(t.kim)) + ' barış istiyor</h3><p>Kabul edersen savaş biter, işgal ettiğin eyaletler sende kalır ve 5 tur birbirinize saldıramazsınız.</p>' +
      '<div class="hk-dugmeler"><button type="button" class="btn btn-primary" id="hk-kabul">Kabul et</button><button type="button" class="btn-sec" id="hk-ret">Reddet</button></div>');
    $("hk-kabul").addEventListener("click", function () { baris(S.oyuncu, t.kim); S.teklif = null; kaydet(); ciz(); durum(); bosPanel(); });
    $("hk-ret").addEventListener("click", function () { S.teklif = null; yaz(ad(t.kim) + " ülkesinin barış teklifini reddettin.", true); kaydet(); bosPanel(); });
  }
  function sonEkran() {
    var z = S.bitti === "zafer";
    temizle(); ctx = null;
    kok.innerHTML = '<div class="page page-pad"><div class="hk-panel hk-sonuc"><h2>' + (z ? "Dünya hâkimiyeti!" : "Yenildin") + '</h2><p>' +
      (z ? esc(ad(S.oyuncu)) + ", " + tarih() + " itibarıyla dünyadaki eyaletlerin %" + Math.round(ZAFER_ORAN * 100) + "'inden fazlasını yönetiyor." : esc(ad(S.oyuncu)) + " son eyaletini de kaybetti (" + tarih() + ").") + '</p>' +
      '<p>' + bolgeler(S.oyuncu).length + ' eyalet · ' + (S.tur - 1) + ' tur</p><div class="hk-dugmeler"><button type="button" class="btn btn-primary" id="hk-yeni">Yeni oyun</button></div></div></div>';
    K.store.del(kayitAnahtari());
    $("hk-yeni").addEventListener("click", baslangic);
  }

  window.KulturIzOyun.hakimiyet = function (k) {
    kok = k; stil();
    kok.innerHTML = '<div class="page page-pad"><p class="none">Harita yükleniyor…</p></div>';
    yukle().then(function () { if (K.rota() === "hakimiyet") baslangic(); })
      .catch(function (e) { kok.innerHTML = '<div class="page page-pad"><p class="none">' + esc(K.errText(e)) + '</p></div>'; });
  };
  // Testler için (oyun mantığına konsoldan erişim)
  window.KulturIzOyun._hk = {
    durum: function () { return S; }, turuBitir: function () { turuBitir(); }, veri: function () { return E; },
    ekran: function (pid) { return g ? g.ekrana(E.byId[pid].m[0], E.byId[pid].m[1]) : null; }
  };
})();
