/* KültürİZ — Hâkimiyet: bugünün dünyasında sıra tabanlı strateji.
   Her ülke haritada bir bölgedir. Gelir GSYİH'den, insan gücü nüfustan gelir (Natural Earth verisi).
   Ekonomi, asker toplama, savaş, barış, ittifak, saldırmazlık paktı ve hediye; yapay zekâ ülkeler kendi aralarında da savaşır. */
(function () {
  "use strict";
  var K = window.KulturIz, W = window.KulturIzDunya, $ = K.$, esc = K.esc;
  var AYLAR = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"];
  var ASKER_FIYAT = 4, BAKIM = 0.2, HEDIYE = 25, PAKT_SURE = 10, ZAFER_ORAN = 0.5;
  var NATO = ["USA", "CAN", "GBR", "FRA", "DEU", "ITA", "ESP", "PRT", "NLD", "BEL", "LUX", "DNK", "NOR", "ISL", "POL", "CZE", "SVK", "HUN", "ROU", "BGR",
    "GRC", "TUR", "HRV", "SVN", "ALB", "MNE", "MKD", "EST", "LVA", "LTU", "FIN", "SWE"];
  var KGAO = ["RUS", "BLR", "ARM", "KAZ", "KGZ", "TJK"];
  // Hassas/tartışmalı bölgeler: yapay zekâ bunlara ve bunlar arasında kendiliğinden savaş açmaz (yalnızca oyuncu başlatabilir).
  var HASSAS = ["PSX", "ISR", "CYN", "CYP", "TWN", "KOS", "SAH", "SOL", "MAR", "SRB", "SOM", "CHN"];
  var HASSAS_CIFT = [["ISR", "PSX"], ["CYN", "CYP"], ["CHN", "TWN"], ["KOS", "SRB"], ["MAR", "SAH"], ["SOL", "SOM"], ["RUS", "UKR"]];
  function hassas(a, b) {
    if (HASSAS_CIFT.some(function (c) { return (c[0] === a && c[1] === b) || (c[0] === b && c[1] === a); })) return true;
    return ["PSX", "ISR", "CYN", "CYP", "TWN", "KOS", "SAH", "SOL"].indexOf(a) >= 0 || ["PSX", "ISR", "CYN", "CYP", "TWN", "KOS", "SAH", "SOL"].indexOf(b) >= 0;
  }

  var D = null, S = null, g = null, tuval = null, ctx = null, kok = null, sec = null, hedefMod = null, temizle = function () {};

  // ---------- yardımcılar ----------
  function anahtar(a, b) { return a < b ? a + "|" + b : b + "|" + a; }
  function savasta(a, b) { return !!S.savas[anahtar(a, b)]; }
  function muttefik(a, b) { return !!S.ittifak[anahtar(a, b)]; }
  function paktli(a, b) { var t = S.pakt[anahtar(a, b)]; return t != null && t >= S.tur; }
  function ad(id) { return D.byId[id] ? D.byId[id].ad : id; }
  function log10(x) { return Math.log(x) / Math.LN10; }
  function gelirTaban(u) { return 2 + Math.round(5 * log10(Math.max(0, u.g) / 1000 + 1)); }
  function insanTaban(u) { return 1 + Math.round(3 * log10(Math.max(0, u.n) / 1e5 + 1)); }
  function bolgeGelir(id) { var b = S.b[id]; return Math.round(gelirTaban(D.byId[id]) * (b[0] === id ? 1 : 0.7)); }
  function bolgeInsan(id) { var b = S.b[id]; return Math.max(1, Math.round(insanTaban(D.byId[id]) * (b[0] === id ? 1 : 0.5))); }
  function bolgeler(ulke) { var o = []; for (var id in S.b) if (S.b[id][0] === ulke) o.push(id); return o; }
  function varMi(ulke) { for (var id in S.b) if (S.b[id][0] === ulke) return true; return false; }
  function ordu(ulke) { var t = 0; for (var id in S.b) if (S.b[id][0] === ulke) t += S.b[id][1]; return t; }
  function gelir(ulke) { var t = 0; bolgeler(ulke).forEach(function (id) { t += bolgeGelir(id); }); return t; }
  function gider(ulke) { return Math.round(ordu(ulke) * BAKIM); }
  function insan(ulke) { var t = 0; bolgeler(ulke).forEach(function (id) { t += bolgeInsan(id); }); return t; }
  function guc(ulke) { return ordu(ulke) + (S.u[ulke] ? S.u[ulke].para / ASKER_FIYAT : 0); }
  function muttefikleri(ulke) { var o = []; for (var k in S.ittifak) { var p = k.split("|"); if (p[0] === ulke && varMi(p[1])) o.push(p[1]); else if (p[1] === ulke && varMi(p[0])) o.push(p[0]); } return o; }
  function koalisyon(ulke) { var t = guc(ulke); muttefikleri(ulke).forEach(function (m) { t += guc(m) * 0.5; }); return t; }
  function komsuUlkeler(ulke) {
    var o = {}; bolgeler(ulke).forEach(function (id) { D.byId[id].bag.forEach(function (n) { var s = S.b[n] && S.b[n][0]; if (s && s !== ulke) o[s] = 1; }); });
    return Object.keys(o);
  }
  function tarih() { var a = (S.tur - 1) % 12, y = 2025 + Math.floor((S.tur - 1) / 12); return AYLAR[a] + " " + y; }
  function yaz(m, onemli) { S.gunluk.unshift({ t: S.tur, m: m, o: !!onemli }); if (S.gunluk.length > 60) S.gunluk.length = 60; }
  function rnd(a, b) { return a + Math.random() * (b - a); }
  function iliski(id) { return S.il[id] == null ? 0 : S.il[id]; }
  function iliskiEkle(id, d) { S.il[id] = Math.max(-100, Math.min(100, iliski(id) + d)); }
  function kayitAnahtari() { var u = K.kullanici(); return "tg_hakimiyet_" + (u ? u.uid : "x"); }
  function kaydet() { try { K.store.set(kayitAnahtari(), S); } catch (e) {} }

  // ---------- yeni oyun ----------
  function yeniOyun(oyuncu) {
    S = { v: 1, tur: 1, oyuncu: oyuncu, b: {}, u: {}, savas: {}, ittifak: {}, pakt: {}, il: {}, gunluk: [], ag: {}, bitti: null, son: {} };
    D.ulkeler.forEach(function (u) {
      var asker = Math.round(3 + insanTaban(u) * 1.2 + gelirTaban(u) * 0.8);
      S.b[u.id] = [u.id, asker, 0];
      S.u[u.id] = { para: gelirTaban(u) * 3, ih: 0 };
      var h = 0; for (var i = 0; i < u.id.length; i++) h = (h * 31 + u.id.charCodeAt(i)) % 1000;
      S.ag[u.id] = 0.5 + (h % 100) / 100; // saldırganlık 0,5–1,5
    });
    [NATO, KGAO].forEach(function (blok) { blok.forEach(function (a) { blok.forEach(function (b) { if (a < b && D.byId[a] && D.byId[b]) S.ittifak[anahtar(a, b)] = 1; }); }); });
    // Başlangıç ilişkileri: müttefiklerle iyi, komşularla hafif gergin
    D.ulkeler.forEach(function (u) { if (u.id !== oyuncu) S.il[u.id] = muttefik(oyuncu, u.id) ? 60 : 0; });
    D.byId[oyuncu].bag.forEach(function (n) { if (!muttefik(oyuncu, n)) S.il[n] = -10; });
    S.u[oyuncu].ih = insan(oyuncu);
    yaz(ad(oyuncu) + " yönetimini devraldın. Hedef: dünyadaki bölgelerin yarısını ele geçirmek.", true);
    yaz("Dünya barış içinde başlıyor. NATO ve KGAÖ üyeleri kendi aralarında müttefik.");
    kaydet();
  }

  // ---------- savaş ve diplomasi ----------
  function savasIlan(a, b, sessiz) {
    if (a === b || savasta(a, b)) return;
    if (paktli(a, b)) { delete S.pakt[anahtar(a, b)]; if (a === S.oyuncu) { yaz("Saldırmazlık paktını bozdun; dünya sana güvenmiyor.", true); for (var id in S.il) iliskiEkle(id, -15); } }
    if (muttefik(a, b)) delete S.ittifak[anahtar(a, b)];
    S.savas[anahtar(a, b)] = S.tur;
    if (a === S.oyuncu) { S.il[b] = -100; for (var x in S.il) if (x !== b) iliskiEkle(x, D.byId[b].bag.indexOf(x) >= 0 ? -10 : -3); }
    if (b === S.oyuncu) S.il[a] = -100;
    if (!sessiz || a === S.oyuncu || b === S.oyuncu) yaz(ad(a) + ", " + ad(b) + " ülkesine savaş ilan etti.", a === S.oyuncu || b === S.oyuncu);
    // Savunan tarafın müttefikleri (saldıranla müttefik değillerse) savaşa girer
    muttefikleri(b).forEach(function (m) {
      if (m === a || muttefik(m, a) || savasta(m, a) || (m !== S.oyuncu && a !== S.oyuncu && hassas(m, a))) return;
      if (m === S.oyuncu) { yaz("Müttefikin " + ad(b) + " saldırıya uğradı. Ona yardım etmek için " + ad(a) + " ülkesine savaş ilan edebilirsin.", true); return; }
      S.savas[anahtar(m, a)] = S.tur;
      if (a === S.oyuncu) { S.il[m] = -100; }
      if (a === S.oyuncu || b === S.oyuncu) yaz(ad(m) + ", müttefiki " + ad(b) + " için " + ad(a) + " ülkesine savaş ilan etti.", true);
    });
  }
  function baris(a, b) {
    delete S.savas[anahtar(a, b)]; S.pakt[anahtar(a, b)] = S.tur + 5;
    if (a === S.oyuncu) S.il[b] = -20; if (b === S.oyuncu) S.il[a] = -20;
    yaz(ad(a) + " ile " + ad(b) + " barış imzaladı.", a === S.oyuncu || b === S.oyuncu);
  }
  function yokEt(ulke, kim) {
    Object.keys(S.savas).forEach(function (k) { if (k.split("|").indexOf(ulke) >= 0) delete S.savas[k]; });
    Object.keys(S.ittifak).forEach(function (k) { if (k.split("|").indexOf(ulke) >= 0) delete S.ittifak[k]; });
    yaz(ad(ulke) + " bütün topraklarını kaybetti; son bölgesi " + ad(kim) + " yönetimine geçti.", true);
  }

  // Muharebe: savunan 1,2 kat (kendi anavatanında 1,4) avantajlı; iki tarafa ±%15 şans.
  function saldir(kaynak, hedef, n) {
    var A = S.b[kaynak], B = S.b[hedef], sald = A[0], sav = B[0];
    n = Math.min(n, A[1] - A[2]); if (n < 1) return null;
    var d = B[1], bonus = B[0] === hedef ? 1.4 : 1.2;
    var r = d ? (n * rnd(0.85, 1.15)) / (d * bonus * rnd(0.85, 1.15)) : 99;
    A[1] -= n;
    if (r > 1) {
      var kayip = Math.min(n - 1, Math.round(n * 0.5 / r)), kalan = n - kayip;
      B[0] = sald; B[1] = kalan; B[2] = kalan;
      if (!varMi(sav)) yokEt(sav, sald);
      return { kazandi: true, kayip: kayip, dusmanKayip: d, kalan: kalan, eski: sav };
    }
    var dk = Math.min(d, Math.round(d * 0.5 * r)), donen = Math.round(n * 0.2);
    B[1] -= dk; A[1] += donen; A[2] += donen;
    return { kazandi: false, kayip: n - donen, dusmanKayip: dk, eski: sav };
  }

  // ---------- yapay zekâ ----------
  function aiTur(ulke) {
    var U = S.u[ulke], bs = bolgeler(ulke); if (!bs.length) return;
    // asker al: paranın %70'i, insan gücü kadar
    var al = Math.min(Math.floor(U.para * 0.7 / ASKER_FIYAT), insan(ulke));
    if (al > 0) {
      var tehdit = bs.filter(function (id) { return D.byId[id].bag.some(function (n) { var s = S.b[n] && S.b[n][0]; return s && s !== ulke && savasta(s, ulke); }); });
      var yer = tehdit.length ? tehdit : bs.filter(function (id) { return D.byId[id].bag.some(function (n) { return S.b[n] && S.b[n][0] !== ulke; }); });
      if (!yer.length) yer = bs;
      for (var i = 0; i < al; i++) S.b[yer[i % yer.length]][1]++;
      U.para -= al * ASKER_FIYAT;
    }
    // içerideki askerleri sınıra kaydır
    bs.forEach(function (id) {
      var b = S.b[id], komsu = D.byId[id].bag.filter(function (n) { return S.b[n]; });
      if (komsu.every(function (n) { return S.b[n][0] === ulke; }) && b[1] > 1) {
        var hedef = komsu.filter(function (n) { return D.byId[n].bag.some(function (m) { return S.b[m] && S.b[m][0] !== ulke; }); })[0];
        if (hedef) { var t = b[1] - 1; b[1] -= t; S.b[hedef][1] += t; S.b[hedef][2] += t; }
      }
    });
    // saldırılar
    bs.forEach(function (id) {
      if (S.b[id][0] !== ulke) return;
      D.byId[id].bag.forEach(function (n) {
        var B = S.b[n], A = S.b[id]; if (!B || B[0] === ulke || !savasta(ulke, B[0])) return;
        var hazir = A[1] - A[2] - 1; if (hazir < 1) return;
        var bonus = B[0] === n ? 1.4 : 1.2;
        if (hazir > B[1] * bonus * 1.3) {
          var eski = B[0], s = saldir(id, n, hazir);
          if (s && s.kazandi && eski === S.oyuncu) yaz(ad(ulke) + ", senden " + ad(n) + " topraklarını aldı" + (s.dusmanKayip ? " (" + s.dusmanKayip + " askerini kaybettin)." : "; bölge savunmasızdı."), true);
          else if (s && !s.kazandi && eski === S.oyuncu) yaz(ad(ulke) + " " + ad(n) + " topraklarına saldırdı ama püskürtüldü.", false);
          else if (s && s.kazandi && D.byId[n] && n === eski) yaz(ad(ulke) + ", " + ad(n) + " topraklarını ele geçirdi.");
        }
      });
    });
    // savaş ilanı: komşudan biri çok zayıfsa (müttefikleriyle birlikte)
    if (Math.random() < 0.012 * S.ag[ulke] && S.tur > 2) {
      var ben = koalisyon(ulke);
      komsuUlkeler(ulke).some(function (k) {
        if (savasta(ulke, k) || muttefik(ulke, k) || paktli(ulke, k) || (k !== S.oyuncu && hassas(ulke, k))) return false;
        var esik = k === S.oyuncu ? (iliski(ulke) < -30 ? 1.5 : 2.2) : 1.8;
        if (ben > koalisyon(k) * esik) { savasIlan(ulke, k, true); return true; }
        return false;
      });
    }
    // oyuncuya kızgın ve güçlüyse
    if (S.oyuncu !== ulke && !hassas(ulke, S.oyuncu) && !savasta(ulke, S.oyuncu) && !paktli(ulke, S.oyuncu) && !muttefik(ulke, S.oyuncu) && iliski(ulke) < -60 &&
        komsuUlkeler(ulke).indexOf(S.oyuncu) >= 0 && koalisyon(ulke) > koalisyon(S.oyuncu) * 1.2 && Math.random() < 0.15) savasIlan(ulke, S.oyuncu);
  }
  function aiBarislar() {
    Object.keys(S.savas).forEach(function (k) {
      var p = k.split("|"), a = p[0], b = p[1];
      if (a === S.oyuncu || b === S.oyuncu) {
        var dus = a === S.oyuncu ? b : a;
        if (S.tur - S.savas[k] >= 4 && guc(dus) < guc(S.oyuncu) * 0.45 && Math.random() < 0.25 && !S.teklif) {
          S.teklif = { tur: "baris", kim: dus }; yaz(ad(dus) + " barış istiyor.", true);
        }
        return;
      }
      if (S.tur - S.savas[k] >= 6 && Math.random() < 0.08) baris(a, b);
    });
  }
  function turuBitir() {
    var o = S.oyuncu;
    S.teklif = null;
    // yapay zekâ ülkeler (rastgele sırayla)
    var ulkeler = Object.keys(S.u).filter(function (u) { return u !== o && varMi(u); });
    for (var i = ulkeler.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = ulkeler[i]; ulkeler[i] = ulkeler[j]; ulkeler[j] = t; }
    ulkeler.forEach(function (u) { S.u[u].para += gelir(u) - gider(u); if (S.u[u].para < 0) { S.u[u].para = 0; } aiTur(u); });
    aiBarislar();
    // oyuncunun ekonomisi
    var net = gelir(o) - gider(o); S.u[o].para += net;
    if (S.u[o].para < 0) {
      // borç: ordu dağılır
      var kacan = Math.ceil(-S.u[o].para / 2); S.u[o].para = 0;
      bolgeler(o).forEach(function (id) { var x = Math.min(kacan, Math.max(0, S.b[id][1] - 1)); S.b[id][1] -= x; kacan -= x; });
      yaz("Hazine boşaldı; maaş alamayan askerlerin bir kısmı ordudan ayrıldı.", true);
    }
    // tur sonu: yorgunluk biter, ilişkiler yavaşça yumuşar
    for (var id in S.b) S.b[id][2] = 0;
    var oyuncuGuc = guc(o);
    for (var x in S.il) {
      if (!varMi(x) || savasta(o, x)) continue;
      var v = iliski(x); if (v > 0) v -= 1; else if (v < 0) v += 1;
      if (D.byId[o] && komsuUlkeler(o).indexOf(x) >= 0 && oyuncuGuc > guc(x) * 2.5 && !muttefik(o, x)) v -= 1;
      S.il[x] = v;
    }
    Object.keys(S.pakt).forEach(function (k) { if (S.pakt[k] < S.tur) delete S.pakt[k]; });
    S.tur++;
    S.u[o].ih = insan(o);
    // zafer / yenilgi
    var top = Object.keys(S.b).length, benim = bolgeler(o).length;
    if (!benim) S.bitti = "yenilgi";
    else if (benim >= Math.ceil(top * ZAFER_ORAN)) S.bitti = "zafer";
    kaydet();
  }

  // AI'ın oyuncu tekliflerine cevabı
  function teklifCevap(tur, k) {
    var o = S.oyuncu, il = iliski(k), oran = koalisyon(o) / Math.max(1, koalisyon(k));
    if (tur === "baris") {
      var kayip = bolgeler(o).filter(function (id) { return id === k; }).length;
      var sure = S.tur - (S.savas[anahtar(o, k)] || S.tur);
      return oran > 1.6 || kayip > 0 || (sure >= 6 && Math.random() < 0.5) || (oran > 1 && Math.random() < 0.35);
    }
    if (tur === "ittifak") return !savasta(o, k) && il >= 40 && (il >= 70 || ortakDusman(o, k) || oran > 1.5);
    if (tur === "pakt") return !savasta(o, k) && (il >= 0 || oran > 1.4);
    return false;
  }
  function ortakDusman(a, b) { return Object.keys(S.savas).some(function (k) { var p = k.split("|"), d = p[0] === a ? p[1] : p[1] === a ? p[0] : null; return d && d !== b && savasta(b, d); }); }

  // ---------- çizim ----------
  function koyu() { var t = document.documentElement.dataset.theme; return t === "dark" || (t !== "light" && matchMedia("(prefers-color-scheme: dark)").matches); }
  function ciz() {
    if (!ctx) return;
    var dk = koyu(), o = S.oyuncu;
    ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = dk ? "#14283a" : "#9cc3dd"; ctx.fillRect(0, 0, tuval.width, tuval.height);
    g.uygula(ctx);
    var hedefler = hedefMod ? hedefMod.liste : {};
    D.ulkeler.forEach(function (u) {
      var s = S.b[u.id][0];
      ctx.fillStyle = s === o ? (dk ? "#d4a017" : "#f2c230") : W.renk(s, !dk);
      ctx.fill(u.yol);
    });
    ctx.lineJoin = "round";
    ctx.strokeStyle = dk ? "rgba(0,0,0,.55)" : "rgba(60,50,40,.55)"; ctx.lineWidth = 0.8 / g.s;
    D.ulkeler.forEach(function (u) { ctx.stroke(u.yol); });
    // savaştaki düşman toprakları kırmızı kenarlı, oyuncunun toprakları kalın kenarlı
    D.ulkeler.forEach(function (u) {
      var s = S.b[u.id][0];
      if (s !== o && savasta(o, s)) { ctx.strokeStyle = "#d62839"; ctx.lineWidth = 2 / g.s; ctx.stroke(u.yol); }
      else if (s === o) { ctx.strokeStyle = dk ? "#fff3c4" : "#5a4300"; ctx.lineWidth = 1.6 / g.s; ctx.stroke(u.yol); }
    });
    Object.keys(hedefler).forEach(function (id) {
      ctx.setLineDash([6 / g.s, 4 / g.s]); ctx.strokeStyle = hedefler[id] === "saldir" ? "#ff2d2d" : hedefler[id] === "tasi" ? "#1b8a4a" : "#7a7a7a";
      ctx.lineWidth = 2.6 / g.s; ctx.stroke(D.byId[id].yol); ctx.setLineDash([]);
    });
    if (sec) { ctx.strokeStyle = "#ffffff"; ctx.lineWidth = 3.4 / g.s; ctx.stroke(D.byId[sec].yol); ctx.strokeStyle = "#111"; ctx.lineWidth = 1.4 / g.s; ctx.stroke(D.byId[sec].yol); }
    // ülke adları (yakınlaştırınca) ve asker sayıları
    ctx.setTransform(g.dpr, 0, 0, g.dpr, 0, 0);
    ctx.font = "600 10px system-ui, sans-serif"; ctx.textAlign = "center"; ctx.textBaseline = "middle";
    D.ulkeler.forEach(function (u) {
      var gen = (u.kutu[2] - u.kutu[0]) * g.s; if (gen < 70) return;
      var e = g.ekrana(u.m[0], u.m[1]); if (e[0] < -40 || e[1] < -20 || e[0] > g.w + 40 || e[1] > g.h + 20) return;
      ctx.lineWidth = 3; ctx.strokeStyle = dk ? "rgba(0,0,0,.65)" : "rgba(255,255,255,.8)"; ctx.strokeText(u.ad, e[0], e[1] - 15);
      ctx.fillStyle = dk ? "#f0ece2" : "#2a2418"; ctx.fillText(u.ad, e[0], e[1] - 15);
    });
    ctx.font = "700 11px system-ui, sans-serif"; ctx.textAlign = "center"; ctx.textBaseline = "middle";
    D.ulkeler.forEach(function (u) {
      var gen = (u.kutu[2] - u.kutu[0]) * g.s, onemli = u.id === sec || hedefler[u.id] || S.b[u.id][0] === o;
      if (gen < (onemli ? 14 : 34)) return;
      var e = g.ekrana(u.m[0], u.m[1]); if (e[0] < -20 || e[1] < -10 || e[0] > g.w + 20 || e[1] > g.h + 10) return;
      var t = String(S.b[u.id][1]), w = ctx.measureText(t).width + 8;
      ctx.fillStyle = S.b[u.id][0] === o ? "rgba(60,40,0,.85)" : "rgba(20,20,20,.72)";
      ctx.beginPath(); if (ctx.roundRect) ctx.roundRect(e[0] - w / 2, e[1] - 8, w, 16, 5); else ctx.rect(e[0] - w / 2, e[1] - 8, w, 16); ctx.fill();
      ctx.fillStyle = "#fff"; ctx.fillText(t, e[0], e[1] + 0.5);
    });
  }

  // ---------- arayüz ----------
  var CSS = ".hk{display:flex;flex-direction:column;gap:8px}.hk-durum{display:flex;flex-wrap:wrap;gap:6px 14px;align-items:center;font-size:.84rem;color:var(--muted)}" +
    ".hk-durum b{color:var(--fg);font-variant-numeric:tabular-nums}.hk-harita{position:relative;height:56vh;min-height:300px;border-radius:14px;overflow:hidden;border:1px solid var(--line)}" +
    ".hk-harita canvas{position:absolute;inset:0;width:100%;height:100%}.hk-zoom{position:absolute;right:8px;top:8px;display:grid;gap:6px}" +
    ".hk-zoom button{width:38px;height:38px;border-radius:10px;border:1px solid var(--line);background:var(--surface);color:var(--fg);font-size:1.2rem;font-weight:700}" +
    ".hk-panel{border:1px solid var(--line);border-radius:14px;background:var(--surface);padding:12px 14px}.hk-panel h3{margin:0 0 4px;font-size:1.05rem}" +
    ".hk-panel p{margin:2px 0;color:var(--muted);font-size:.86rem}.hk-panel .ok{color:#2e8b57}.hk-panel .kotu{color:#d62839}" +
    ".hk-dugmeler{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}.hk-dugmeler button{flex:1 1 auto}" +
    ".hk-alt{display:flex;gap:8px}.hk-alt .btn-primary{flex:2}.hk-alt .btn-sec{flex:1}" +
    ".hk-kaydir{display:flex;align-items:center;gap:10px;margin:8px 0}.hk-kaydir input{flex:1}.hk-kaydir b{min-width:3ch;text-align:right;font-variant-numeric:tabular-nums}" +
    ".hk-gunluk{list-style:none;margin:0;padding:0;max-height:46vh;overflow:auto}.hk-gunluk li{padding:6px 0;border-bottom:1px solid var(--line);font-size:.86rem}" +
    ".hk-gunluk li.o{font-weight:600}.hk-gunluk small{color:var(--muted);margin-right:6px}" +
    ".hk-liste{display:grid;gap:6px;max-height:46vh;overflow:auto;margin-top:8px}.hk-sat{display:flex;justify-content:space-between;align-items:center;gap:8px;padding:8px 10px;border:1px solid var(--line);border-radius:10px;background:var(--surface);color:var(--fg);font:inherit;text-align:left}" +
    ".hk-sat small{color:var(--muted)}.hk-ara{width:100%;padding:10px 12px;border:1px solid var(--line);border-radius:10px;background:var(--surface);color:var(--fg);font:inherit}" +
    ".hk-bilgi{font-size:.84rem;color:var(--muted);line-height:1.5}.hk-sonuc{text-align:center;padding:18px}.hk-sonuc h2{font-family:var(--font-display);font-weight:400}";
  function stil() { if (!document.getElementById("hk-stil")) { var e = document.createElement("style"); e.id = "hk-stil"; e.textContent = CSS; document.head.appendChild(e); } }

  function baslangic() {
    var kayit = K.store.get(kayitAnahtari(), null), d = D;
    kok.innerHTML = '<div class="page page-pad game-start"><div class="gm-hero"><h2>Hâkimiyet</h2><p>Bugünün dünyasında bir ülkenin yönetimini al. Her tur (bir ay) vergi toplarsın, asker alırsın, ordunu sınırlara kaydırırsın; ' +
      'savaş ilan eder, barış, ittifak ve saldırmazlık paktı önerirsin. Ülkelerin gücü gerçek nüfus ve ekonomi verisinden gelir. Dünyadaki bölgelerin yarısını ele geçiren kazanır.</p></div>' +
      (kayit && !kayit.bitti && d.byId[kayit.oyuncu] ? '<button class="btn btn-primary" type="button" id="hk-devam">Devam et: ' + esc(ad(kayit.oyuncu)) + ' · ' + (function () { var a = (kayit.tur - 1) % 12; return AYLAR[a] + " " + (2025 + Math.floor((kayit.tur - 1) / 12)); })() + '</button>' : '') +
      '<div class="sub-head"><h2>Yeni oyun: ülkeni seç</h2><span>' + d.ulkeler.length + ' ülke</span></div>' +
      '<input class="hk-ara" id="hk-ara" type="search" placeholder="Ülke ara…" aria-label="Ülke ara">' +
      '<div class="hk-liste" id="hk-liste"></div>' +
      '<p class="hk-bilgi">Harita: Natural Earth (kamu malı). Ülke sınırları sadeleştirilmiştir; tartışmalı bölgeler için resmî bir görüş içermez.</p></div>';
    var siralı = d.ulkeler.slice().sort(function (a, b) { return (gelirTaban(b) * 2 + insanTaban(b) * 3) - (gelirTaban(a) * 2 + insanTaban(a) * 3); });
    function listele(q) {
      q = (q || "").toLocaleLowerCase("tr");
      $("hk-liste").innerHTML = siralı.filter(function (u) { return !q || u.ad.toLocaleLowerCase("tr").indexOf(q) >= 0; }).map(function (u) {
        var puan = gelirTaban(u) * 2 + insanTaban(u) * 3, zor = puan >= 70 ? "Büyük güç" : puan >= 50 ? "Güçlü" : puan >= 32 ? "Orta" : "Zor başlangıç";
        return '<button type="button" class="hk-sat" data-id="' + u.id + '"><span>' + esc(u.ad) + '<br><small>Gelir ' + gelirTaban(u) + ' · İnsan gücü ' + insanTaban(u) + ' · ' + u.bag.length + ' komşu</small></span><small>' + zor + '</small></button>';
      }).join("");
    }
    listele();
    $("hk-ara").addEventListener("input", function () { listele(this.value); });
    $("hk-liste").addEventListener("click", function (e) {
      var b = e.target.closest("[data-id]"); if (!b) return;
      if (kayit && !kayit.bitti && !confirm("Kayıtlı oyunun silinecek. " + ad(b.dataset.id) + " ile yeni oyuna başlansın mı?")) return;
      yeniOyun(b.dataset.id); oyunEkrani();
    });
    if ($("hk-devam")) $("hk-devam").addEventListener("click", function () { S = kayit; oyunEkrani(); });
  }

  function oyunEkrani() {
    window.scrollTo(0, 0);
    sec = null; hedefMod = null;
    kok.innerHTML = '<div class="page page-pad hk"><div class="hk-durum" id="hk-durum"></div>' +
      '<div class="hk-harita"><canvas id="hk-c" aria-label="Dünya haritası; bölge seçmek için dokun"></canvas><div class="hk-zoom"><button type="button" id="hk-z1" aria-label="Yakınlaştır">+</button><button type="button" id="hk-z2" aria-label="Uzaklaştır">−</button><button type="button" id="hk-z3" aria-label="Ülkeme git">◎</button></div></div>' +
      '<div class="hk-panel" id="hk-panel"></div>' +
      '<div class="hk-alt"><button type="button" class="btn btn-primary" id="hk-tur">Turu bitir</button><button type="button" class="btn-sec" id="hk-dip">Diplomasi</button><button type="button" class="btn-sec" id="hk-log">Olaylar</button></div></div>';
    tuval = $("hk-c"); ctx = tuval.getContext("2d");
    g = W.Gorunum(tuval, { ciz: ciz, dokun: dokun });
    g.dunyaH = D.h;
    function boyut() { g.boyutla(); g.sMin = Math.min(g.w / 3600, g.h / D.h) * 0.95; g.sinirla(); ciz(); }
    g.boyutla(); g.sMin = Math.min(g.w / 3600, g.h / D.h) * 0.95;
    ulkeyeGit();
    temizle();
    var mm = matchMedia("(prefers-color-scheme: dark)");
    window.addEventListener("resize", boyut); mm.addEventListener && mm.addEventListener("change", ciz);
    temizle = function () { window.removeEventListener("resize", boyut); mm.removeEventListener && mm.removeEventListener("change", ciz); temizle = function () {}; };
    K.cikisAyarla(function () { temizle(); ctx = null; });
    $("hk-z1").addEventListener("click", function () { g.yakinlas(1.5, g.w / 2, g.h / 2); });
    $("hk-z2").addEventListener("click", function () { g.yakinlas(1 / 1.5, g.w / 2, g.h / 2); });
    $("hk-z3").addEventListener("click", ulkeyeGit);
    $("hk-tur").addEventListener("click", function () {
      var b = this; b.disabled = true; b.textContent = "Dünya hareket ediyor…";
      setTimeout(function () {
        var onceki = S.gunluk.length ? S.gunluk[0] : null;
        turuBitir(); sec = null; hedefMod = null; durum(); ciz();
        b.disabled = false; b.textContent = "Turu bitir";
        if (S.bitti) return sonEkran();
        var yeni = []; for (var i = 0; i < S.gunluk.length && S.gunluk[i] !== onceki; i++) if (S.gunluk[i].o) yeni.push(S.gunluk[i]);
        if (S.teklif) teklifPanel(); else if (yeni.length) panelHTML('<h3>' + tarih() + '</h3>' + yeni.slice(0, 5).map(function (x) { return '<p>' + esc(x.m) + '</p>'; }).join("")); else bosPanel();
      }, 30);
    });
    $("hk-dip").addEventListener("click", diplomasiPanel);
    $("hk-log").addEventListener("click", gunlukPanel);
    durum(); bosPanel(); ciz();
  }
  function ulkeyeGit() {
    var bs = bolgeler(S.oyuncu), k = [1e9, 1e9, -1e9, -1e9];
    bs.forEach(function (id) { var q = D.byId[id].kutu; if (q[2] - q[0] > 1500) q = [D.byId[id].m[0] - 150, D.byId[id].m[1] - 100, D.byId[id].m[0] + 150, D.byId[id].m[1] + 100]; k = [Math.min(k[0], q[0]), Math.min(k[1], q[1]), Math.max(k[2], q[2]), Math.max(k[3], q[3])]; });
    if (!bs.length) k = [0, 0, 3600, D.h];
    var gen = Math.max(k[2] - k[0], 380), yuk = Math.max(k[3] - k[1], 260), cx = (k[0] + k[2]) / 2, cy = (k[1] + k[3]) / 2;
    g.sigdir([cx - gen, cy - yuk, cx + gen, cy + yuk], 0); g.sinirla(); ciz();
  }
  function durum() {
    var o = S.oyuncu, net = gelir(o) - gider(o), top = Object.keys(S.b).length, b = bolgeler(o).length;
    $("hk-durum").innerHTML = '<span><b>' + tarih() + '</b></span><span>' + esc(ad(o)) + '</span><span>Hazine <b>' + Math.floor(S.u[o].para) + '</b> (' + (net >= 0 ? "+" : "") + net + ')</span>' +
      '<span>Ordu <b>' + ordu(o) + '</b></span><span>İnsan gücü <b>' + S.u[o].ih + '</b></span><span>Bölge <b>' + b + '</b>/' + Math.ceil(top * ZAFER_ORAN) + '</span>';
  }
  function panelHTML(h) { $("hk-panel").innerHTML = h; }
  function bosPanel() { panelHTML('<p>Bir bölgeye dokun. Kendi bölgende asker alır, taşır ya da saldırırsın; başka bir ülkeye dokununca onunla diplomasi yaparsın. Haritayı iki parmakla yakınlaştır, sürükleyerek kaydır.</p>'); }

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
    for (var i = D.ulkeler.length - 1; i >= 0; i--) { if (ctx.isPointInPath(D.ulkeler[i].yol, wx, wy)) { bul = D.ulkeler[i].id; break; } }
    if (hedefMod) {
      if (bul && hedefMod.liste[bul]) return hedefSecildi(bul);
      hedefMod = null;
    }
    sec = bul; ciz();
    if (!bul) return bosPanel();
    bolgePanel(bul);
  }

  function bolgePanel(id) {
    var o = S.oyuncu, b = S.b[id], u = D.byId[id], sahip = b[0];
    var baslik = '<h3>' + esc(u.ad) + (sahip !== id ? ' <small style="font-weight:400;color:var(--muted)">(' + esc(ad(sahip)) + ' yönetiminde)</small>' : '') + '</h3>';
    var bilgi = '<p>Asker <b>' + b[1] + '</b>' + (b[2] ? ' (' + b[2] + ' tanesi bu tur hareket etti)' : '') + ' · Gelir ' + bolgeGelir(id) + ' · İnsan gücü ' + bolgeInsan(id) + '</p>';
    if (sahip === o) {
      var hazir = b[1] - b[2], maxAl = Math.max(0, Math.min(Math.floor(S.u[o].para / ASKER_FIYAT), S.u[o].ih));
      panelHTML(baslik + bilgi +
        '<p>Asker almak: tanesi ' + ASKER_FIYAT + ' altın; bu tur en çok ' + maxAl + ' (hazine ve insan gücü sınırı). Bakım: asker başına ' + String(BAKIM).replace('.', ',') + ' altın/tur.</p>' +
        '<div class="hk-dugmeler"><button type="button" class="btn-sec" data-al="1" ' + (maxAl < 1 ? "disabled" : "") + '>+1 asker</button><button type="button" class="btn-sec" data-al="5" ' + (maxAl < 5 ? "disabled" : "") + '>+5</button>' +
        '<button type="button" class="btn-sec" data-al="' + maxAl + '" ' + (maxAl < 1 ? "disabled" : "") + '>En çok (' + maxAl + ')</button></div>' +
        '<div class="hk-dugmeler"><button type="button" class="btn btn-primary" id="hk-hareket" ' + (hazir < 1 ? "disabled" : "") + '>Asker gönder (taşı ya da saldır) · hazır ' + hazir + '</button></div>');
      $("hk-panel").querySelectorAll("[data-al]").forEach(function (x) {
        x.addEventListener("click", function () {
          var n = +x.dataset.al; if (n < 1) return;
          S.u[o].para -= n * ASKER_FIYAT; S.u[o].ih -= n; b[1] += n; b[2] += n; kaydet(); durum(); ciz(); bolgePanel(id);
        });
      });
      $("hk-hareket").addEventListener("click", function () {
        var liste = {};
        u.bag.forEach(function (n) {
          var s = S.b[n] && S.b[n][0]; if (!s) return;
          liste[n] = s === o ? "tasi" : savasta(o, s) ? "saldir" : "diger";
        });
        hedefMod = { kaynak: id, liste: liste }; ciz();
        panelHTML(baslik + '<p>Hedef bölgeye dokun: <span class="ok">yeşil</span> kendi bölgen (taşı), <span class="kotu">kırmızı</span> savaştığın ülke (saldır), gri diğer komşular (önce savaş ilan etmelisin). Deniz yolları da sayılır.</p>' +
          '<div class="hk-dugmeler"><button type="button" class="btn-sec" id="hk-iptal">Vazgeç</button></div>');
        $("hk-iptal").addEventListener("click", function () { hedefMod = null; ciz(); bolgePanel(id); });
      });
      return;
    }
    var dip = '<p>' + esc(ad(sahip)) + ': ' + iliskiYazi(sahip) + ' · Ordu ' + ordu(sahip) + ' · ' + bolgeler(sahip).length + ' bölge</p>';
    panelHTML(baslik + bilgi + dip + diplomasiDugmeleri(sahip));
    dipBagla(sahip, function () { bolgePanel(id); });
  }

  function hedefSecildi(hid) {
    var kaynak = hedefMod.kaynak, tip = hedefMod.liste[hid], o = S.oyuncu, A = S.b[kaynak], B = S.b[hid], hazir = A[1] - A[2];
    sec = hid; ciz();
    if (tip === "diger") {
      var sahip = B[0];
      panelHTML('<h3>' + esc(D.byId[hid].ad) + '</h3><p>' + esc(ad(sahip)) + ' ile savaşta değilsin. Saldırmak için önce savaş ilan etmelisin.</p><p>' + iliskiYazi(sahip) + '</p>' +
        '<div class="hk-dugmeler"><button type="button" class="btn-sec" id="hk-ilan">Savaş ilan et</button><button type="button" class="btn-sec" id="hk-iptal">Vazgeç</button></div>');
      $("hk-ilan").addEventListener("click", function () { if (!ilanOnay(sahip)) return; savasIlan(o, sahip); kaydet(); hedefMod.liste[hid] = "saldir"; durum(); hedefSecildi(hid); });
      $("hk-iptal").addEventListener("click", function () { hedefMod = null; sec = kaynak; ciz(); bolgePanel(kaynak); });
      return;
    }
    var saldiri = tip === "saldir";
    var bonus = B[0] === hid ? 1.4 : 1.2;
    // Kaynak bölge boş kalmasın: en az 1 asker geride bırakılır
    var enCok = A[1] - hazir >= 1 ? hazir : Math.max(1, hazir - 1);
    var varsayilan = saldiri ? Math.min(enCok, Math.ceil(B[1] * bonus * 1.35) + 1) : enCok;
    panelHTML('<h3>' + (saldiri ? "Saldırı: " : "Taşı: ") + esc(D.byId[kaynak].ad) + ' → ' + esc(D.byId[hid].ad) + '</h3>' +
      (saldiri ? '<p>Savunan: ' + B[1] + ' asker × ' + String(bonus).replace('.', ',') + ' savunma avantajı' + (B[0] === hid ? ' (anavatan)' : '') + '. Kazanmak için yaklaşık ' + Math.ceil(B[1] * bonus) + '+ asker gerekir.</p>' : '<p>Taşınan askerler bu tur bir daha hareket edemez.</p>') +
      '<div class="hk-kaydir"><label for="hk-n">Asker</label><input type="range" id="hk-n" min="1" max="' + enCok + '" value="' + varsayilan + '"><b id="hk-nb">' + varsayilan + '</b></div>' +
      '<p id="hk-kalan">' + esc(D.byId[kaynak].ad) + ' bölgesinde ' + (A[1] - varsayilan) + ' asker kalacak.</p>' +
      '<div class="hk-dugmeler"><button type="button" class="btn btn-primary" id="hk-git">' + (saldiri ? "Saldır" : "Taşı") + '</button><button type="button" class="btn-sec" id="hk-iptal">Vazgeç</button></div>');
    $("hk-n").addEventListener("input", function () { $("hk-nb").textContent = this.value; $("hk-kalan").textContent = D.byId[kaynak].ad + " bölgesinde " + (A[1] - this.value) + " asker kalacak."; });
    $("hk-iptal").addEventListener("click", function () { hedefMod = null; sec = kaynak; ciz(); bolgePanel(kaynak); });
    $("hk-git").addEventListener("click", function () {
      var n = +$("hk-n").value; hedefMod = null;
      if (!saldiri) { A[1] -= n; B[1] += n; B[2] += n; kaydet(); sec = hid; ciz(); durum(); bolgePanel(hid); return; }
      var eski = B[0], s = saldir(kaynak, hid, n);
      if (!s) return;
      if (s.kazandi) {
        yaz(D.byId[hid].ad + " ele geçirildi! (" + s.kayip + " kayıp, düşman " + s.dusmanKayip + " asker kaybetti)", true);
        iliskiEkle(eski, -10);
      } else yaz(D.byId[hid].ad + " saldırısı püskürtüldü (" + s.kayip + " kayıp, düşman " + s.dusmanKayip + " asker kaybetti).", true);
      kaydet(); durum(); sec = s.kazandi ? hid : kaynak; ciz();
      var benim = bolgeler(o).length, top = Object.keys(S.b).length;
      if (benim >= Math.ceil(top * ZAFER_ORAN)) { S.bitti = "zafer"; kaydet(); return sonEkran(); }
      panelHTML('<h3>' + (s.kazandi ? "Zafer: " + esc(D.byId[hid].ad) + " senin" : "Saldırı başarısız") + '</h3><p>' + esc(S.gunluk[0].m) + '</p>' +
        '<div class="hk-dugmeler"><button type="button" class="btn-sec" id="hk-tamam">Tamam</button></div>');
      $("hk-tamam").addEventListener("click", function () { bolgePanel(sec); });
    });
  }

  function ilanOnay(k) {
    var m = muttefikleri(k).filter(function (x) { return !muttefik(x, S.oyuncu) && x !== S.oyuncu; });
    var uyari = (paktli(S.oyuncu, k) ? "Aranızda saldırmazlık paktı var; bozarsan bütün ülkelerle ilişkin kötüleşir.\n" : "") + (muttefik(S.oyuncu, k) ? "Bu ülke müttefikin; ittifak bozulacak.\n" : "") +
      (m.length ? "Müttefikleri de sana savaş ilan edecek: " + m.slice(0, 6).map(ad).join(", ") + (m.length > 6 ? " ve " + (m.length - 6) + " ülke daha" : "") + ".\n" : "");
    return confirm(ad(k) + " ülkesine savaş ilan edilsin mi?\n" + uyari);
  }

  function diplomasiDugmeleri(k) {
    var o = S.oyuncu;
    if (k === o) return "";
    var d = [];
    if (savasta(o, k)) d.push('<button type="button" class="btn-sec" data-dip="baris">Barış teklif et</button>');
    else {
      d.push('<button type="button" class="btn-sec" data-dip="savas">Savaş ilan et</button>');
      if (!muttefik(o, k)) d.push('<button type="button" class="btn-sec" data-dip="ittifak">İttifak öner</button>');
      else d.push('<button type="button" class="btn-sec" data-dip="boz">İttifakı boz</button>');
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
        else if (t === "baris") { if (teklifCevap("baris", k)) { baris(o, k); mesaj = ad(k) + " barışı kabul etti. 5 tur birbirinize saldıramazsınız."; } else { mesaj = ad(k) + " barışı reddetti. Biraz daha toprak almalı ya da beklemelisin."; iliskiEkle(k, 0); } }
        else if (t === "ittifak") { if (teklifCevap("ittifak", k)) { S.ittifak[anahtar(o, k)] = 1; iliskiEkle(k, 10); mesaj = ad(k) + " ittifakı kabul etti. Biri size saldırırsa birbirinizi savunursunuz."; yaz(ad(k) + " ile ittifak kuruldu.", true); } else { iliskiEkle(k, -3); mesaj = ad(k) + " ittifakı reddetti (ilişki en az 40 olmalı; ortak bir düşman ya da güçlü bir ordu ikna eder)."; } }
        else if (t === "boz") { if (!confirm(ad(k) + " ile ittifak bozulsun mu?")) return; delete S.ittifak[anahtar(o, k)]; iliskiEkle(k, -40); mesaj = "İttifak bozuldu."; yaz(ad(k) + " ile ittifak bozuldu.", true); }
        else if (t === "pakt") { if (teklifCevap("pakt", k)) { S.pakt[anahtar(o, k)] = S.tur + PAKT_SURE - 1; iliskiEkle(k, 5); mesaj = ad(k) + " ile " + PAKT_SURE + " turluk saldırmazlık paktı imzalandı."; yaz(mesaj, true); } else { mesaj = ad(k) + " paktı reddetti (ilişkiniz kötü)."; } }
        else if (t === "hediye") { S.u[o].para -= HEDIYE; var once = iliski(k); iliskiEkle(k, savasta(o, k) ? 0 : 12); mesaj = savasta(o, k) ? "Savaştayken hediye işe yaramaz." : ad(k) + " hediyeni aldı. İlişki " + once + " → " + iliski(k) + "."; }
        kaydet(); durum(); ciz(); sonra();
        var p = document.createElement("p"); p.innerHTML = "<b>" + esc(mesaj) + "</b>"; $("hk-panel").insertBefore(p, $("hk-panel").children[1] || null);
      });
    });
  }

  function diplomasiPanel() {
    var o = S.oyuncu, l = komsuUlkeler(o).concat(muttefikleri(o)).concat(Object.keys(S.savas).map(function (k) { var p = k.split("|"); return p[0] === o ? p[1] : p[1] === o ? p[0] : null; }).filter(Boolean));
    var tek = {}; l = l.filter(function (k) { if (tek[k] || !varMi(k)) return false; tek[k] = 1; return true; });
    var tum = D.ulkeler.map(function (u) { return u.id; }).filter(function (k) { return k !== o && varMi(k) && !tek[k]; });
    panelHTML('<h3>Diplomasi</h3><p>Komşuların, müttefiklerin ve savaştığın ülkeler. Bir ülkeye dokunarak işlem yap.</p>' +
      '<div class="hk-liste" id="hk-dl">' + l.concat(tum).map(function (k) {
        return '<button type="button" class="hk-sat" data-k="' + k + '"><span>' + esc(ad(k)) + '<br><small>' + iliskiYazi(k).replace(/<[^>]+>/g, "") + ' · Ordu ' + ordu(k) + '</small></span><small>' + (tek[k] ? (komsuUlkeler(o).indexOf(k) >= 0 ? "Komşu" : "") : "") + '</small></button>';
      }).join("") + '</div>');
    $("hk-dl").addEventListener("click", function (e) {
      var b = e.target.closest("[data-k]"); if (!b) return; var k = b.dataset.k;
      panelHTML('<h3>' + esc(ad(k)) + '</h3><p>' + iliskiYazi(k) + ' · Ordu ' + ordu(k) + ' · ' + bolgeler(k).length + ' bölge · Gelir ' + gelir(k) + '</p>' + diplomasiDugmeleri(k) +
        '<div class="hk-dugmeler"><button type="button" class="btn-sec" id="hk-geri">Listeye dön</button></div>');
      dipBagla(k, function () { b.click(); });
      $("hk-geri").addEventListener("click", diplomasiPanel);
    });
  }
  function gunlukPanel() {
    panelHTML('<h3>Olaylar</h3><ul class="hk-gunluk">' + S.gunluk.map(function (x) {
      var a = (x.t - 1) % 12; return '<li class="' + (x.o ? "o" : "") + '"><small>' + AYLAR[a].slice(0, 3) + " " + (2025 + Math.floor((x.t - 1) / 12)) + '</small>' + esc(x.m) + '</li>';
    }).join("") + '</ul>');
  }
  function teklifPanel() {
    var t = S.teklif; if (!t) return bosPanel();
    panelHTML('<h3>' + esc(ad(t.kim)) + ' barış istiyor</h3><p>Kabul edersen savaş biter ve 5 tur birbirinize saldıramazsınız.</p>' +
      '<div class="hk-dugmeler"><button type="button" class="btn btn-primary" id="hk-kabul">Kabul et</button><button type="button" class="btn-sec" id="hk-ret">Reddet</button></div>');
    $("hk-kabul").addEventListener("click", function () { baris(S.oyuncu, t.kim); S.teklif = null; kaydet(); ciz(); durum(); bosPanel(); });
    $("hk-ret").addEventListener("click", function () { S.teklif = null; yaz(ad(t.kim) + " ülkesinin barış teklifini reddettin.", true); kaydet(); bosPanel(); });
  }
  function sonEkran() {
    var z = S.bitti === "zafer";
    temizle(); ctx = null;
    kok.innerHTML = '<div class="page page-pad"><div class="hk-panel hk-sonuc"><h2>' + (z ? "Dünya hâkimiyeti!" : "Yenildin") + '</h2><p>' +
      (z ? esc(ad(S.oyuncu)) + ", " + tarih() + " itibarıyla dünyadaki bölgelerin yarısını yönetiyor." : esc(ad(S.oyuncu)) + " son topraklarını da kaybetti (" + tarih() + ").") + '</p>' +
      '<p>' + bolgeler(S.oyuncu).length + ' bölge · ' + (S.tur - 1) + ' tur</p><div class="hk-dugmeler"><button type="button" class="btn btn-primary" id="hk-yeni">Yeni oyun</button></div></div></div>';
    K.store.del(kayitAnahtari());
    $("hk-yeni").addEventListener("click", baslangic);
  }

  window.KulturIzOyun.hakimiyet = function (k) {
    kok = k; stil();
    kok.innerHTML = '<div class="page page-pad"><p class="none">Harita yükleniyor…</p></div>';
    W.yukle().then(function (d) { D = d; if (K.rota() === "hakimiyet") baslangic(); })
      .catch(function (e) { kok.innerHTML = '<div class="page page-pad"><p class="none">' + esc(K.errText(e)) + '</p></div>'; });
  };
  // Testler için (oyun mantığına konsoldan erişim)
  window.KulturIzOyun._hk = { durum: function () { return S; }, turuBitir: function () { turuBitir(); }, ekran: function (id) { return g ? g.ekrana(D.byId[id].m[0], D.byId[id].m[1]) : null; } };
})();
