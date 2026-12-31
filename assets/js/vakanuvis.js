/* KültürİZ — Vakanüvis: davetle girilen odada canlı blöf ve tahmin oyunu.
   Her turda boşluklu bir tarih bilgisi gelir; herkes inandırıcı bir YALAN yazar. Gerçek cevap yalanların arasına karıştırılır,
   herkes doğru olduğunu düşündüğüne oy verir. Doğruyu bulan +1000; yalanına kanan her oyuncu için yazarına +500.
   Bağlantı: Supabase Realtime yayın (broadcast) ve katılım (presence) kanalları; veritabanına hiçbir şey yazılmaz.
   Odayı oda sahibinin cihazı yönetir: soruları seçer, yalanları denetler, puanları hesaplar ve odanın durumunu yayınlar. */
(function () {
  "use strict";
  var K = window.KulturIz, $ = K.$, esc = K.esc;
  var YAZ_SURE = 60, OY_SURE = 30, SONUC_SURE = 18, EN_UZUN = 40, KOD_HARF = "ABCDEFGHJKLMNPRSTUVYZ23456789";
  var SORULAR = null, kok = null, oda = null, saat = null;

  // ---------- yardımcılar ----------
  function norm(t) { return String(t || "").toLocaleLowerCase("tr").normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/ı/g, "i").replace(/[^a-z0-9]+/g, ""); }
  function karistir(a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  function yeniKod() { var k = ""; for (var i = 0; i < 6; i++) k += KOD_HARF[Math.floor(Math.random() * KOD_HARF.length)]; return k; }
  function soruYukle() { return SORULAR ? Promise.resolve(SORULAR) : K.getJSON("data/vakanuvis.json").then(function (d) { SORULAR = d; return d; }); }
  function bosluk(s) { return esc(s).replace("____", '<span class="vk-bosluk">______</span>'); }
  function avatar(o, k) {
    k = k || 28;
    var harf = esc(String(o.ad || "?").trim().charAt(0).toLocaleUpperCase("tr"));
    return o.foto ? '<img class="vk-av" src="' + esc(o.foto) + '" alt="" width="' + k + '" height="' + k + '" loading="lazy">' : '<span class="vk-av vk-av-h" style="width:' + k + 'px;height:' + k + 'px">' + harf + '</span>';
  }
  function benKim() {
    if (window.KZ_TEST_KIMLIK) return window.KZ_TEST_KIMLIK;
    var u = K.kullanici(); return { uid: u.uid, ad: u.name || "Oyuncu", foto: u.photo || "" };
  }

  // ---------- bağlantı: Supabase Realtime ya da (testte) aynı tarayıcının sekmeleri arası BroadcastChannel ----------
  function Kanal(kod, ben, olay) {
    var sb = window.KZ_ODA_YEREL ? null : K.sb();
    if (sb) {
      var ch = sb.channel("vakanuvis-" + kod, { config: { broadcast: { self: false }, presence: { key: ben.uid } } });
      ch.on("broadcast", { event: "m" }, function (p) { var v = p.payload || {}; olay.mesaj(v.t, v.v); });
      ch.on("presence", { event: "sync" }, function () {
        var st = ch.presenceState(), l = [];
        Object.keys(st).forEach(function (k) { if (st[k] && st[k][0]) l.push(st[k][0]); });
        olay.uyeler(l);
      });
      ch.subscribe(function (durum) {
        if (durum === "SUBSCRIBED") { ch.track(ben); olay.hazir(); }
        else if (durum === "CHANNEL_ERROR" || durum === "TIMED_OUT") olay.hata(durum);
      });
      return {
        gonder: function (t, v) { ch.send({ type: "broadcast", event: "m", payload: { t: t, v: v } }); },
        kapat: function () { try { ch.untrack(); sb.removeChannel(ch); } catch (e) {} }
      };
    }
    if (!window.BroadcastChannel) { setTimeout(function () { olay.hata("yok"); }, 0); return { gonder: function () {}, kapat: function () {} }; }
    var bc = new BroadcastChannel("vakanuvis-" + kod), uyeler = {}, kalp;
    function uyeYay() { var simdi = Date.now(), l = [ben]; for (var k in uyeler) { if (simdi - uyeler[k].t > 5000) delete uyeler[k]; else l.push(uyeler[k].m); } olay.uyeler(l); }
    bc.onmessage = function (e) {
      var v = e.data || {};
      if (v.t === "_kalp") { var yeni = !uyeler[v.v.uid]; uyeler[v.v.uid] = { m: v.v, t: Date.now() }; if (yeni) { uyeYay(); bc.postMessage({ t: "_kalp", v: ben }); } return; }
      if (v.t === "_git") { delete uyeler[v.v]; uyeYay(); return; }
      olay.mesaj(v.t, v.v);
    };
    kalp = setInterval(function () { bc.postMessage({ t: "_kalp", v: ben }); uyeYay(); }, 1500);
    setTimeout(function () { bc.postMessage({ t: "_kalp", v: ben }); uyeYay(); olay.hazir(); }, 50);
    return {
      gonder: function (t, v) { bc.postMessage({ t: t, v: v }); },
      kapat: function () { clearInterval(kalp); try { bc.postMessage({ t: "_git", v: ben.uid }); bc.close(); } catch (e) {} }
    };
  }

  // ---------- oda ----------
  // Bot odası (kod 000000): internet gerekmez; oyuncu oda sahibidir, üç bot onunla oynar.
  var BOTLAR = [{ uid: "bot-naima", ad: "Naima (bot)", foto: "" }, { uid: "bot-pecevi", ad: "Peçevi (bot)", foto: "" }, { uid: "bot-asikpasazade", ad: "Âşıkpaşazade (bot)", foto: "" }];
  var BOT_KOD = "000000";
  function odaAc(kod, kurucu) {
    odaKapat();
    var ben = benKim(), bot = kod === BOT_KOD;
    if (bot) kurucu = true;
    oda = { kod: kod, ben: ben, kurucu: kurucu, bot: bot, D: null, alindi: 0, uyeler: bot ? [ben].concat(BOTLAR) : [ben], benimYalan: "", benimOy: null, red: "", hostYok: 0, ekranAnahtar: "", plan: null };
    if (kurucu) oda.H = { ayar: { tur: 5 }, oyuncular: {}, asama: "lobi", tur: 0, sorular: [], yalanlar: {}, secenekler: [], oylar: {}, bitis: 0, son: 0 };
    oda.kanal = bot ? { gonder: function () {}, kapat: function () {} } : Kanal(kod, ben, {
      hazir: function () { if (oda && oda.kurucu) { hostUyeler(); yayinla(); } },
      hata: function () { if (oda) { K.toast("Canlı bağlantı kurulamadı. İnternetini kontrol edip tekrar dene."); } },
      uyeler: function (l) { if (!oda) return; oda.uyeler = l; if (oda.kurucu) { hostUyeler(); yayinla(); } else ciz(); },
      mesaj: function (t, v) { if (oda) mesajAl(t, v); }
    });
    if (bot) { soruYukle().then(function () { if (oda && oda.bot) { hostUyeler(); yayinla(); } }); }
    clearInterval(saat);
    saat = setInterval(tik, 250);
    K.cikisAyarla(function () { odaKapat(); });
    ciz();
  }
  function odaKapat() { clearInterval(saat); saat = null; if (oda && oda.kanal) oda.kanal.kapat(); oda = null; }

  function mesajAl(t, v) {
    var ben = oda.ben.uid;
    if (t === "durum") {
      if (oda.kurucu) return;
      var eskiTur = oda.D ? oda.D.asama === "lobi" ? -1 : oda.D.tur : null;
      oda.D = v; oda.alindi = Date.now();
      // Yeni turda (ya da yeni oyunda) yalan ve oy sıfırlanır; aynı turun oylamasında kendi yalanını tanımak için saklanır
      if ((v.asama === "lobi" ? -1 : v.tur) !== eskiTur) { oda.benimYalan = ""; oda.benimOy = null; oda.red = ""; oda.taslak = ""; }
      ciz();
      return;
    }
    if (t === "red" && v.uid === ben) { oda.red = v.neden; oda.benimYalan = ""; ciz(); return; }
    if (t === "tamam" && v.uid === ben) { ciz(); return; }
    if (!oda.kurucu) return;
    if (t === "yalan") hostYalan(v.uid, v.tur, v.m);
    else if (t === "oy") hostOy(v.uid, v.tur, v.id);
    else if (t === "iste") yayinla();
  }

  // ---------- oda sahibinin mantığı ----------
  function cevrimici() { var o = {}; oda.uyeler.forEach(function (m) { o[m.uid] = m; }); return o; }
  function hostUyeler() {
    var H = oda.H;
    oda.uyeler.forEach(function (m) { if (!H.oyuncular[m.uid]) H.oyuncular[m.uid] = { ad: String(m.ad || "Oyuncu").slice(0, 40), foto: m.foto || "", puan: 0, artis: 0 }; });
  }
  function yayinla() {
    if (!oda || !oda.kurucu) return;
    var H = oda.H, ci = cevrimici(), soru = H.sorular[H.tur - 1];
    var snap = {
      host: oda.ben.uid, asama: H.asama, tur: H.tur, toplam: H.sorular.length || H.ayar.tur, ayar: H.ayar,
      kalan: H.bitis ? Math.max(0, Math.round((H.bitis - Date.now()) / 1000)) : 0,
      oyuncular: Object.keys(H.oyuncular).map(function (u) { var o = H.oyuncular[u]; return { uid: u, ad: o.ad, foto: o.foto, puan: o.puan, artis: o.artis, on: !!ci[u] }; })
        .sort(function (a, b) { return b.puan - a.puan; })
    };
    if (H.asama === "yaz") { snap.soru = { s: soru.s }; snap.yazanlar = Object.keys(H.yalanlar); }
    if (H.asama === "oy") { snap.soru = { s: soru.s }; snap.secenekler = H.secenekler.map(function (x) { return { id: x.id, m: x.m }; }); snap.oylayanlar = Object.keys(H.oylar); }
    if (H.asama === "sonuc") {
      snap.soru = { s: soru.s, c: soru.c, a: soru.a };
      snap.secenekler = H.secenekler.map(function (x) {
        return { id: x.id, m: x.m, dogru: !!x.dogru, yazarlar: x.yazarlar || [], kananlar: Object.keys(H.oylar).filter(function (u) { return H.oylar[u] === x.id; }) };
      });
    }
    oda.D = snap; oda.alindi = Date.now(); H.son = Date.now();
    oda.kanal.gonder("durum", snap);
    ciz();
  }
  function baslat() {
    var H = oda.H;
    soruYukle().then(function (tum) {
      var anahtar = "tg_vk_gorulen_" + oda.ben.uid, gorulen = K.store.get(anahtar, []);
      var yeni = karistir(tum.filter(function (q) { return gorulen.indexOf(q.id) < 0; }));
      if (yeni.length < H.ayar.tur) { gorulen = []; yeni = karistir(tum); }
      H.sorular = yeni.slice(0, H.ayar.tur);
      K.store.set(anahtar, gorulen.concat(H.sorular.map(function (q) { return q.id; })));
      Object.keys(H.oyuncular).forEach(function (u) { H.oyuncular[u].puan = 0; H.oyuncular[u].artis = 0; });
      H.tur = 1; oda.basliyor = false; yazAsamasi();
    }).catch(function () { K.toast("Sorular yüklenemedi."); });
  }
  function yazAsamasi() { var H = oda.H; H.asama = "yaz"; H.yalanlar = {}; H.oylar = {}; H.secenekler = []; H.bitis = Date.now() + YAZ_SURE * 1000; oda.benimYalan = ""; oda.benimOy = null; oda.red = ""; yayinla(); }
  function dogruMu(q, m) { var n = norm(m); return n && (n === norm(q.c) || q.e.some(function (x) { return norm(x) === n; })); }
  function hostYalan(uid, tur, m) {
    var H = oda.H, q = H.sorular[H.tur - 1];
    if (H.asama !== "yaz" || tur !== H.tur || !H.oyuncular[uid]) return;
    m = String(m || "").replace(/\s+/g, " ").trim().slice(0, EN_UZUN);
    if (!norm(m)) return;
    var neden = dogruMu(q, m) ? "Bu aslında doğru cevap! Başkaları bulsun diye yalan bir cevap yaz." : K.kufurVar(m) ? "Yalanında uygunsuz bir kelime var. Başka bir şey yaz." : "";
    if (neden) { if (uid === oda.ben.uid) { oda.red = neden; oda.benimYalan = ""; ciz(); } else oda.kanal.gonder("red", { uid: uid, tur: tur, neden: neden }); return; }
    H.yalanlar[uid] = m;
    if (uid !== oda.ben.uid) oda.kanal.gonder("tamam", { uid: uid, tur: tur });
    var ci = cevrimici();
    if (Object.keys(ci).every(function (u) { return !H.oyuncular[u] || H.yalanlar[u]; })) oyAsamasi(); else yayinla();
  }
  function oyAsamasi() {
    var H = oda.H, q = H.sorular[H.tur - 1], gruplar = {};
    Object.keys(H.yalanlar).forEach(function (u) { var m = H.yalanlar[u], n = norm(m); (gruplar[n] = gruplar[n] || { m: m, yazarlar: [] }).yazarlar.push(u); });
    var l = Object.keys(gruplar).map(function (n) { return gruplar[n]; });
    if (!l.length) { H.secenekler = [{ m: q.c, dogru: true, id: 1 }]; return sonucAsamasi(); }
    l.push({ m: q.c, dogru: true, yazarlar: [] });
    H.secenekler = karistir(l).map(function (x, i) { x.id = i + 1; return x; });
    H.asama = "oy"; H.oylar = {}; H.bitis = Date.now() + OY_SURE * 1000; oda.benimOy = null;
    yayinla();
  }
  function hostOy(uid, tur, id) {
    var H = oda.H; if (H.asama !== "oy" || tur !== H.tur || !H.oyuncular[uid]) return;
    var s = H.secenekler.filter(function (x) { return x.id === id; })[0];
    if (!s || (s.yazarlar || []).indexOf(uid) >= 0) return;
    H.oylar[uid] = id;
    if (uid !== oda.ben.uid) oda.kanal.gonder("tamam", { uid: uid, tur: tur });
    var ci = cevrimici();
    if (Object.keys(ci).every(function (u) { return !H.oyuncular[u] || H.oylar[u] || oyVeremez(u); })) sonucAsamasi(); else yayinla();
  }
  // Kendi yalanından başka seçenek yoksa (çok küçük odalarda) oy beklenmez
  function oyVeremez(u) { return oda.H.secenekler.every(function (x) { return (x.yazarlar || []).indexOf(u) >= 0; }); }
  function sonucAsamasi() {
    var H = oda.H;
    Object.keys(H.oyuncular).forEach(function (u) { H.oyuncular[u].artis = 0; });
    Object.keys(H.oylar).forEach(function (u) {
      var s = H.secenekler.filter(function (x) { return x.id === H.oylar[u]; })[0]; if (!s) return;
      if (s.dogru) { if (H.oyuncular[u]) H.oyuncular[u].artis += 1000; }
      else (s.yazarlar || []).forEach(function (y) { if (y !== u && H.oyuncular[y]) H.oyuncular[y].artis += 500; });
    });
    Object.keys(H.oyuncular).forEach(function (u) { H.oyuncular[u].puan += H.oyuncular[u].artis; });
    H.asama = "sonuc"; H.bitis = Date.now() + SONUC_SURE * 1000;
    yayinla();
  }
  function sonraki() {
    var H = oda.H;
    if (H.tur < H.sorular.length) { H.tur++; yazAsamasi(); }
    else { H.asama = "bitti"; H.bitis = 0; yayinla(); }
  }
  function tik() {
    if (!oda) return;
    if (oda.bot) botlar();
    if (oda.kurucu) {
      var H = oda.H;
      if (H.bitis && Date.now() >= H.bitis) { if (H.asama === "yaz") oyAsamasi(); else if (H.asama === "oy") sonucAsamasi(); else if (H.asama === "sonuc") sonraki(); }
      else if (Date.now() - H.son > 2500) yayinla();
    } else {
      // Oda sahibi ayrıldıysa uyar; durum hiç gelmediyse iste
      var hostVar = oda.D && oda.uyeler.some(function (m) { return m.uid === oda.D.host; });
      if (oda.D && !hostVar) { if (!oda.hostYok) oda.hostYok = Date.now(); } else oda.hostYok = 0;
      if (!oda.D && Date.now() - (oda.istendi || 0) > 2000) { oda.istendi = Date.now(); oda.kanal.gonder("iste", {}); }
      if (oda.hostYok && Date.now() - oda.hostYok > 7000 && !$("vk-hostyok")) ciz();
    }
    var b = $("vk-sure"), sn = $("vk-sn");
    if (b && oda.D) {
      var toplam = oda.D.asama === "yaz" ? YAZ_SURE : oda.D.asama === "oy" ? OY_SURE : SONUC_SURE;
      var kalan = Math.max(0, oda.D.kalan - (Date.now() - oda.alindi) / 1000);
      b.style.width = Math.min(100, kalan / toplam * 100) + "%"; b.classList.toggle("az", kalan < 8);
      if (sn) sn.textContent = Math.ceil(kalan) + " sn";
    }
  }

  // ---------- botlar ----------
  function botlar() {
    var H = oda.H; if (H.asama !== "yaz" && H.asama !== "oy") return;
    var anahtar = H.asama + H.tur;
    if (!oda.plan || oda.plan.anahtar !== anahtar) {
      // Her bot bu aşamada rastgele bir anda hamle yapar (insan gibi)
      oda.plan = { anahtar: anahtar, zaman: {} };
      BOTLAR.forEach(function (b) { oda.plan.zaman[b.uid] = Date.now() + (H.asama === "yaz" ? 4000 + Math.random() * 18000 : 2500 + Math.random() * 10000); });
    }
    BOTLAR.forEach(function (b) {
      if (Date.now() < oda.plan.zaman[b.uid]) return;
      var q = H.sorular[H.tur - 1];
      if (H.asama === "yaz" && !H.yalanlar[b.uid]) hostYalan(b.uid, H.tur, botYalan(q));
      else if (H.asama === "oy" && !H.oylar[b.uid] && !oyVeremez(b.uid)) { var id = botOy(b.uid); if (id) hostOy(b.uid, H.tur, id); }
    });
  }
  // Yalan: sayı ise gerçeğe yakın bir sayı, değilse bankadaki başka sorulardan biçimce benzeyen bir cevap
  function botYalan(q) {
    var c = String(q.c).trim(), m, alinan = Object.keys(oda.H.yalanlar).map(function (u) { return norm(oda.H.yalanlar[u]); });
    // Önce soruya özel hazırlanmış inandırıcı yalanlardan, kimsenin yazmadığı biri
    var hazir = karistir((q.b || []).filter(function (x) { return alinan.indexOf(norm(x)) < 0 && !dogruMu(q, x); }));
    if (hazir.length) return hazir[0];
    for (var deneme = 0; deneme < 25; deneme++) {
      m = sayiYalan(c) || benzerCevap(q);
      if (m && !dogruMu(q, m) && Object.keys(oda.H.yalanlar).every(function (u) { return norm(oda.H.yalanlar[u]) !== norm(m); })) return m;
    }
    return m;
  }
  function sayiYalan(c) {
    var saat = c.match(/^(\d{1,2})[.:](\d{2})$/);
    if (saat) { var dk = (+saat[1] * 60 + +saat[2] + (Math.random() < 0.5 ? -1 : 1) * (20 + Math.floor(Math.random() * 200)) + 1440) % 1440; return ("0" + Math.floor(dk / 60)).slice(-2) + "." + ("0" + dk % 60).slice(-2); }
    if (!/^[\d.]+$/.test(c)) return null;
    var binlik = /\.\d{3}$/.test(c), n = +c.replace(/\./g, ""); if (!isFinite(n)) return null;
    var y;
    if (n >= 1000 && n <= 2100 && !binlik) y = n + (Math.random() < 0.5 ? -1 : 1) * (3 + Math.floor(Math.random() * 70));
    else if (n < 12) y = Math.max(1, n + (Math.random() < 0.5 ? -1 : 1) * (1 + Math.floor(Math.random() * 4)));
    else y = Math.round(n * (0.55 + Math.random() * 0.95));
    if (y === n) y = n + 1;
    if (binlik || y >= 10000) { y = Math.round(y / 100) * 100; return y.toLocaleString("tr-TR"); }
    return String(y);
  }
  function benzerCevap(q) {
    var c = String(q.c), kelime = c.split(/\s+/).length, buyuk = c.charAt(0) !== c.charAt(0).toLocaleLowerCase("tr");
    var aday = [];
    SORULAR.forEach(function (x) {
      if (x.id === q.id) return;
      [x.c].concat(x.e).forEach(function (a) {
        if (/^[\d.:]+$/.test(a)) return;
        var p = 0, ak = a.split(/\s+/).length, ab = a.charAt(0) !== a.charAt(0).toLocaleLowerCase("tr");
        if (ab === buyuk) p += 3; if (ak === kelime) p += 2; else if (Math.abs(ak - kelime) === 1) p += 1;
        if (Math.abs(a.length - c.length) <= Math.max(3, c.length * 0.4)) p += 1;
        aday.push({ a: a, p: p + Math.random() * 1.5 });
      });
    });
    aday.sort(function (a, b) { return b.p - a.p; });
    var en = aday.slice(0, 12); return en.length ? en[Math.floor(Math.random() * en.length)].a : "bilinmiyor";
  }
  // Oy: bot gerçeği yaklaşık %40 olasılıkla bulur; yanılırsa rastgele bir yalanı seçer (oyuncunun yalanına biraz daha kolay kanar)
  function botOy(uid) {
    var H = oda.H, uygun = H.secenekler.filter(function (x) { return (x.yazarlar || []).indexOf(uid) < 0; });
    if (!uygun.length) return null;
    var dogru = uygun.filter(function (x) { return x.dogru; })[0];
    if (dogru && Math.random() < 0.4) return dogru.id;
    var yalanlar = uygun.filter(function (x) { return !x.dogru; }); if (!yalanlar.length) return dogru ? dogru.id : null;
    var agirlik = yalanlar.map(function (x) { return (x.yazarlar || []).indexOf(oda.ben.uid) >= 0 ? 1.6 : 1; }), top = agirlik.reduce(function (a, b) { return a + b; }, 0), r = Math.random() * top;
    for (var i = 0; i < yalanlar.length; i++) { r -= agirlik[i]; if (r <= 0) return yalanlar[i].id; }
    return yalanlar[0].id;
  }

  // ---------- oyuncu eylemleri (oda sahibi de oyuncudur) ----------
  function yalanGonder(m) {
    m = String(m || "").replace(/\s+/g, " ").trim().slice(0, EN_UZUN); if (!norm(m)) return;
    oda.benimYalan = m; oda.red = "";
    if (oda.kurucu) hostYalan(oda.ben.uid, oda.H.tur, m); else { oda.kanal.gonder("yalan", { uid: oda.ben.uid, tur: oda.D.tur, m: m }); ciz(); }
  }
  function oyVer(id) {
    oda.benimOy = id;
    if (oda.kurucu) hostOy(oda.ben.uid, oda.H.tur, id); else { oda.kanal.gonder("oy", { uid: oda.ben.uid, tur: oda.D.tur, id: id }); ciz(); }
  }

  // ---------- ekranlar ----------
  var CSS = ".vk{display:grid;gap:12px}.vk-kod{font:700 2.1rem/1 ui-monospace,Menlo,monospace;letter-spacing:.18em;text-align:center;padding:14px;border:2px dashed var(--line);border-radius:14px;background:var(--surface)}" +
    ".vk-kart{border:1px solid var(--line);border-radius:14px;background:var(--surface);padding:14px 16px}.vk-kart h3{margin:0 0 6px;font-size:1rem}.vk-kart p{margin:4px 0;color:var(--muted);font-size:.9rem;line-height:1.5}" +
    ".vk-soru{padding:18px;border-radius:16px;background:linear-gradient(160deg,#3b2a1a,#5a3f22);color:#f6ecd8;font-family:var(--font-display);font-size:1.25rem;line-height:1.45}" +
    ".vk-soru small{display:block;font-family:inherit;font-size:.72rem;letter-spacing:.12em;text-transform:uppercase;color:#e2c48a;margin-bottom:6px}.vk-bosluk{color:#ffd37a;font-weight:700}" +
    ".vk-ust{display:flex;justify-content:space-between;align-items:baseline;color:var(--muted);font-size:.86rem}.vk-ust b{color:var(--fg)}" +
    ".vk-sure-k{height:6px;border-radius:9px;background:var(--line);overflow:hidden}.vk-sure-k i{display:block;height:100%;background:#c9971a;transition:width .25s linear}.vk-sure-k i.az{background:#d62839}" +
    ".vk-form{display:flex;gap:8px;align-items:stretch}.vk-form input{flex:1 1 auto;min-width:0;width:100%;padding:13px 14px;border:1.5px solid var(--line);border-radius:12px;background:var(--surface);color:var(--fg);font:inherit;font-size:1.05rem}" +
    ".vk-form input:focus{outline:none;border-color:var(--accent)}.vk-form .btn{flex:none;width:auto;margin:0;padding-inline:20px}" +
    ".vk-oyuncular{display:flex;flex-wrap:wrap;gap:8px}.vk-oyuncu{display:flex;align-items:center;gap:6px;padding:4px 10px 4px 4px;border:1px solid var(--line);border-radius:999px;background:var(--surface);font-size:.86rem}" +
    ".vk-oyuncu.tamam{border-color:#2e8b57;background:rgba(46,139,87,.12)}.vk-oyuncu.yok{opacity:.45}.vk-av{width:28px;height:28px;border-radius:50%;object-fit:cover;flex:none}" +
    ".vk-av-h{display:inline-grid;place-items:center;background:#8a5a2b;color:#fff;font-weight:700;font-size:.8rem}" +
    ".vk-secenekler{display:grid;gap:8px}.vk-sec{text-align:left;padding:14px 16px;border:1.5px solid var(--line);border-radius:12px;background:var(--surface);color:var(--fg);font:inherit;font-size:1rem;cursor:pointer}" +
    ".vk-sec:hover:not([disabled]){border-color:var(--accent)}.vk-sec.secili{border-color:var(--accent);background:rgba(27,94,140,.1);font-weight:600}.vk-sec[disabled]{opacity:.55;cursor:default}" +
    ".vk-sec small{display:block;color:var(--muted);font-size:.78rem;margin-top:2px}.vk-acik{display:grid;gap:8px}.vk-acik>div{padding:12px 14px;border-radius:12px;border:1px solid var(--line);background:var(--surface)}" +
    ".vk-acik .gercek{border:2px solid #2e8b57;background:rgba(46,139,87,.1)}.vk-acik b{font-size:1rem}.vk-acik p{margin:4px 0 0;font-size:.84rem;color:var(--muted)}" +
    ".vk-etiket{display:inline-block;font-size:.7rem;font-weight:800;letter-spacing:.08em;padding:2px 8px;border-radius:999px;background:#2e8b57;color:#fff;margin-right:6px;vertical-align:2px}" +
    ".vk-etiket.yalan{background:#8a5a2b}.vk-skor{list-style:none;margin:0;padding:0;display:grid;gap:6px}.vk-skor li{display:flex;align-items:center;gap:10px;padding:8px 10px;border:1px solid var(--line);border-radius:10px;background:var(--surface)}" +
    ".vk-skor .vk-ad{flex:1}.vk-skor b{font-variant-numeric:tabular-nums}.vk-skor em{font-style:normal;color:#2e8b57;font-weight:700;font-size:.85rem;min-width:4.5em;text-align:right}" +
    ".vk-kursu{display:flex;justify-content:center;align-items:flex-end;gap:10px;margin:8px 0}.vk-kursu div{display:grid;justify-items:center;gap:4px;text-align:center;font-size:.85rem}" +
    ".vk-kursu i{display:block;width:72px;border-radius:10px 10px 0 0;background:linear-gradient(#e2c48a,#b08a4a);color:#3b2a1a;font:800 1.3rem/1 var(--font-display);padding-top:8px;font-style:normal}" +
    ".vk-uyari{padding:10px 12px;border-radius:10px;border:1px solid #c9a227;background:rgba(201,162,39,.12);font-size:.9rem}.vk-satir{display:flex;gap:8px;flex-wrap:wrap}.vk-satir>*{flex:1 1 auto}" +
    ".vk-kurallar{margin:6px 0 0;padding-left:18px;color:var(--muted);font-size:.9rem;line-height:1.55}";
  function stil() { var e = document.getElementById("vk-stil"); if (!e) { e = document.createElement("style"); e.id = "vk-stil"; document.head.appendChild(e); } e.textContent = CSS; }

  function giris() {
    odaKapat();
    var u = K.kullanici(), uye = u && !u.misafir, cevrim = !!K.sb() || !!window.KZ_ODA_YEREL;
    kok.innerHTML = '<div class="page page-pad game-start"><div class="gm-hero"><h2>Vakanüvis</h2><p>Arkadaşlarınla canlı oynanan bir blöf oyunu. Ekrana tarihten gerçek ama az bilinen bir bilgi boşluklu gelir; ' +
      'herkes boşluğa inandırıcı bir <b>yalan</b> yazar. Gerçek cevap yalanların arasına karıştırılır ve herkes doğru olduğunu düşündüğünü seçer.</p>' +
      '<ul class="vk-kurallar"><li>Doğru cevabı bulursan <b>+1000</b></li><li>Senin yalanına kanan her oyuncu için <b>+500</b></li><li>En iyi 3-8 kişiyle oynanır; oda sahibi bir kod alır, arkadaşları davet bağlantısıyla girer.</li></ul></div>' +
      (!uye ? '<div class="vk-uyari">Canlı odalara yalnızca üyeler katılabilir. <button type="button" class="btn-sec" id="vk-giris">Giriş yap ya da kayıt ol</button></div>' :
       !cevrim ? '<div class="vk-uyari">Canlı oyun yalnızca çevrimiçi sitede (kulturiz.github.io) çalışır. Botlarla oynamak için: <button type="button" class="btn-sec" id="vk-botla">Bot odasına gir</button></div>' :
       '<button class="btn btn-primary" type="button" id="vk-kur">Oda kur ve arkadaşlarını davet et</button>' +
       '<div class="vk-kart"><h3>Bir odaya katıl</h3><p>Arkadaşının paylaştığı bağlantıya dokun ya da 6 haneli oda kodunu yaz. Botlarla oynamak için <b>000000</b> yaz.</p>' +
       '<form class="vk-form" id="vk-katil"><label class="sr" for="vk-kod">Oda kodu</label><input id="vk-kod" maxlength="6" autocapitalize="characters" autocomplete="off" placeholder="Oda kodu (ör. K7TR2A)"><button class="btn btn-primary" type="submit">Katıl</button></form></div>') +
      '<p class="hk-bilgi" style="font-size:.82rem;color:var(--muted)">Oyunda yazılanlar hiçbir yerde saklanmaz; yalnızca o anda odadaki oyunculara iletilir.</p></div>';
    if ($("vk-giris")) $("vk-giris").addEventListener("click", function () { K.girisIste(); });
    if ($("vk-botla")) $("vk-botla").addEventListener("click", function () { history.replaceState(null, "", "#vk-" + BOT_KOD); odaAc(BOT_KOD, true); });
    if ($("vk-kur")) $("vk-kur").addEventListener("click", function () { var kod = yeniKod(); history.replaceState(null, "", "#vk-" + kod); odaAc(kod, true); });
    if ($("vk-katil")) $("vk-katil").addEventListener("submit", function (e) {
      e.preventDefault(); var kod = $("vk-kod").value.toUpperCase().replace(/[^A-Z0-9]/g, "");
      if (kod.length !== 6) { K.toast("Oda kodu 6 karakterdir."); return; }
      history.replaceState(null, "", "#vk-" + kod); odaAc(kod, false);
    });
  }

  function davetLinki() { return location.origin + location.pathname + "#vk-" + oda.kod; }
  function oyuncuListesi(isaretli, sadeceOn) {
    var D = oda.D, on = cevrimici();
    return '<div class="vk-oyuncular">' + (D ? D.oyuncular : oda.uyeler.map(function (m) { return { uid: m.uid, ad: m.ad, foto: m.foto, on: true }; })).filter(function (o) { return !sadeceOn || on[o.uid]; }).map(function (o) {
      var t = isaretli && isaretli.indexOf(o.uid) >= 0;
      return '<span class="vk-oyuncu' + (t ? " tamam" : "") + (on[o.uid] ? "" : " yok") + '">' + avatar(o) + esc(o.ad) + (o.uid === (D && D.host) ? " · oda sahibi" : "") + (t ? " ✓" : "") + '</span>';
    }).join("") + '</div>';
  }
  function ustSatir() { var D = oda.D; return '<div class="vk-ust"><span>Tur <b>' + D.tur + '</b>/' + D.toplam + '</span><span id="vk-sn"></span></div><div class="vk-sure-k"><i id="vk-sure"></i></div>'; }

  function ciz() {
    if (!oda || !kok || K.rota() !== "vakanuvis") return;
    var D = oda.D, ben = oda.ben.uid;
    if (!oda.kurucu && oda.hostYok && Date.now() - oda.hostYok > 7000) {
      kok.innerHTML = '<div class="page page-pad vk"><div class="vk-uyari" id="vk-hostyok">Oda sahibi odadan ayrıldı; oyun sona erdi.</div><button class="btn btn-primary" type="button" id="vk-cik">Vakanüvis ana ekranına dön</button></div>';
      $("vk-cik").addEventListener("click", function () { history.replaceState(null, "", "#vakanuvis"); giris(); });
      return;
    }
    if (!D) {
      kok.innerHTML = '<div class="page page-pad vk"><div class="vk-kod">' + esc(oda.kod) + '</div><p class="none">Odaya bağlanılıyor…</p>' + oyuncuListesi() + '</div>';
      return;
    }
    var anahtar = D.asama + "|" + D.tur;
    var yeniEkran = anahtar !== oda.ekranAnahtar;
    // Yazma ekranında yazılan metin kaybolmasın: yalnızca durum kısımları güncellenir
    if (!yeniEkran && D.asama === "yaz" && $("vk-yaz-form")) { yazGuncelle(); return; }
    if (!yeniEkran && D.asama === "oy" && $("vk-secenekler")) { oyGuncelle(); return; }
    if (!yeniEkran && D.asama === "lobi" && $("vk-lobi-oyuncular")) { lobiGuncelle(); return; }
    if (!yeniEkran && (D.asama === "sonuc" || D.asama === "bitti") && kok.querySelector(".vk")) return;
    oda.ekranAnahtar = anahtar;
    var h = "";
    if (D.asama === "lobi") h = lobiHTML();
    else if (D.asama === "yaz") h = ustSatir() + '<div class="vk-soru"><small>Gerçek ne? Sen bir yalan yaz</small>' + bosluk(D.soru.s) + '</div><div id="vk-yaz-form"></div><p style="color:var(--muted);font-size:.85rem;margin:8px 0 4px">Yazanlar</p><div id="vk-yazanlar"></div>';
    else if (D.asama === "oy") h = oyHTML();
    else if (D.asama === "sonuc") h = sonucHTML();
    else if (D.asama === "bitti") h = bittiHTML();
    kok.innerHTML = '<div class="page page-pad vk">' + h + '</div>';
    oda.formDurum = null;
    if (D.asama === "yaz") yazGuncelle();
    if (D.asama === "oy") oyGuncelle();
    if (D.asama === "lobi") lobiGuncelle();
    baglan();
    tik();
  }
  // Yazma ekranı: oyuncu listesi her durumda, form yalnızca kendi durumu değişince yenilenir (yazılan metin kaybolmasın)
  function yazGuncelle() {
    var D = oda.D, gonderdi = D.yazanlar.indexOf(oda.ben.uid) >= 0 && !!oda.benimYalan, durum = (gonderdi ? "g:" + oda.benimYalan : "f") + "|" + oda.red;
    $("vk-yazanlar").innerHTML = oyuncuListesi(D.yazanlar, true);
    if (durum === oda.formDurum) return;
    oda.formDurum = durum;
    $("vk-yaz-form").innerHTML = (oda.red ? '<div class="vk-uyari">' + esc(oda.red) + '</div>' : '') +
      (gonderdi ? '<div class="vk-kart"><p>Yalanın kaydedildi: <b>' + esc(oda.benimYalan) + '</b></p><p>Diğerleri yazarken bekle. Süre dolmadan değiştirebilirsin.</p><button type="button" class="btn-sec" id="vk-degis">Yalanımı değiştir</button></div>' :
        oda.benimYalan ? '<div class="vk-kart"><p>Gönderiliyor: <b>' + esc(oda.benimYalan) + '</b>…</p></div>' :
        '<form class="vk-form" id="vk-yalan"><label class="sr" for="vk-m">Yalanın</label><input id="vk-m" maxlength="' + EN_UZUN + '" autocomplete="off" autocapitalize="sentences" enterkeyhint="send" placeholder="Boşluğa yalan yaz" value="' + esc(oda.taslak || "") + '"><button class="btn btn-primary" type="submit">Gönder</button></form>');
    yazBagla();
  }
  function lobiHTML() {
    var D = oda.D, sahip = D.host === oda.ben.uid, on = Object.keys(cevrimici()).length;
    return (oda.bot ? '<div class="vk-kart"><h3>Bot odası</h3><p>Osmanlı vakanüvislerinin adını taşıyan üç bot seninle oynayacak. İnternet bağlantısı gerekmez; puanlar sıralamaya yazılmaz.</p></div>' :
      '<p style="margin:0;color:var(--muted);text-align:center">Oda kodu</p><div class="vk-kod">' + esc(oda.kod) + '</div>' +
      '<div class="vk-satir"><button type="button" class="btn btn-primary" id="vk-paylas">Davet bağlantısını paylaş</button><button type="button" class="btn-sec" id="vk-kopyala">Bağlantıyı kopyala</button></div>') +
      '<div class="vk-kart"><h3>Oyuncular (<span id="vk-sayi">' + on + '</span>)</h3><div id="vk-lobi-oyuncular"></div></div>' +
      (sahip ? '<div class="vk-kart"><h3>Tur sayısı</h3><div class="chips" id="vk-tur">' + [5, 8, 10].map(function (n) { return '<button type="button" class="chip" data-n="' + n + '" aria-pressed="' + (D.ayar.tur === n) + '">' + n + ' tur</button>'; }).join("") + '</div></div>' +
        '<button type="button" class="btn btn-primary" id="vk-basla">Oyunu başlat</button><p id="vk-az" style="color:var(--muted);font-size:.85rem;margin:0;text-align:center">Başlatmak için en az 2 oyuncu gerekir (en eğlencelisi 3+).</p>'
        : '<div class="vk-kart"><p>Oda sahibinin oyunu başlatması bekleniyor…</p></div>');
  }
  function lobiGuncelle() {
    var D = oda.D, on = Object.keys(cevrimici()).length;
    $("vk-lobi-oyuncular").innerHTML = oyuncuListesi(null, true); $("vk-sayi").textContent = on;
    if ($("vk-basla") && !oda.basliyor) { $("vk-basla").disabled = on < 2; $("vk-az").hidden = on >= 2; }
    if ($("vk-tur")) $("vk-tur").querySelectorAll("[data-n]").forEach(function (c) { c.setAttribute("aria-pressed", String(+c.dataset.n === D.ayar.tur)); });
  }
  // Oylama ekranı: seçenekler yalnızca kendi oyun değişince yeniden çizilir (dokunurken düğme yerinden oynamasın)
  function oyGuncelle() {
    var D = oda.D, benimN = norm(oda.benimYalan || (oda.kurucu ? oda.H.yalanlar[oda.ben.uid] : ""));
    $("vk-oylar").innerHTML = oyuncuListesi(D.oylayanlar, true);
    var durum = String(oda.benimOy); if (durum === oda.formDurum) return; oda.formDurum = durum;
    $("vk-secenekler").innerHTML = D.secenekler.map(function (x) {
      var benim = benimN && norm(x.m) === benimN, secili = oda.benimOy === x.id;
      return '<button type="button" class="vk-sec' + (secili ? " secili" : "") + '" data-id="' + x.id + '" ' + (benim || oda.benimOy ? "disabled" : "") + '>' + esc(x.m) + (benim ? '<small>Senin yalanın</small>' : secili ? '<small>Oyun bu</small>' : '') + '</button>';
    }).join("");
    $("vk-secenekler").querySelectorAll(".vk-sec").forEach(function (b) { b.addEventListener("click", function () { if (!b.disabled) oyVer(+b.dataset.id); }); });
  }
  function oyHTML() {
    var D = oda.D;
    return ustSatir() + '<div class="vk-soru"><small>Hangisi gerçek?</small>' + bosluk(D.soru.s) + '</div>' +
      '<div class="vk-secenekler" id="vk-secenekler"></div><p style="color:var(--muted);font-size:.85rem;margin:4px 0">Oy verenler</p><div id="vk-oylar"></div>';
  }
  function adlar(uids) { var D = oda.D; return uids.map(function (u) { var o = D.oyuncular.filter(function (x) { return x.uid === u; })[0]; return o ? esc(o.ad) : "?"; }).join(", "); }
  function sonucHTML() {
    var D = oda.D, sahip = D.host === oda.ben.uid;
    var l = D.secenekler.slice().sort(function (a, b) { return (b.dogru ? 1 : 0) - (a.dogru ? 1 : 0) || b.kananlar.length - a.kananlar.length; });
    return ustSatir() + '<div class="vk-soru"><small>Gerçek</small>' + esc(D.soru.s).replace("____", '<span class="vk-bosluk">' + esc(D.soru.c) + '</span>') + '</div>' +
      '<div class="vk-kart"><p>' + esc(D.soru.a) + '</p></div>' +
      '<div class="vk-acik">' + l.map(function (x) {
        return '<div class="' + (x.dogru ? "gercek" : "") + '"><span class="vk-etiket' + (x.dogru ? "" : " yalan") + '">' + (x.dogru ? "GERÇEK" : "YALAN") + '</span><b>' + esc(x.m) + '</b>' +
          (!x.dogru ? '<p>Yazan: ' + adlar(x.yazarlar) + '</p>' : '') +
          '<p>' + (x.kananlar.length ? (x.dogru ? "Bulanlar: " : "Kananlar: ") + adlar(x.kananlar) + (x.dogru ? " (+1000)" : " (yazarına +" + (500 * x.kananlar.length) + ")") : (x.dogru ? "Kimse bulamadı." : "Kimse kanmadı.")) + '</p></div>';
      }).join("") + '</div>' + skorHTML() +
      (sahip ? '<button type="button" class="btn btn-primary" id="vk-sonraki">' + (D.tur < D.toplam ? "Sonraki tur" : "Sonuçları göster") + '</button>' : '<p style="color:var(--muted);font-size:.85rem;text-align:center">Sonraki tur birazdan başlayacak…</p>');
  }
  function skorHTML() {
    return '<div class="vk-kart"><h3>Puan durumu</h3><ol class="vk-skor">' + oda.D.oyuncular.map(function (o) {
      return '<li>' + avatar(o) + '<span class="vk-ad">' + esc(o.ad) + '</span>' + (o.artis ? '<em>+' + o.artis + '</em>' : '<em></em>') + '<b>' + o.puan.toLocaleString("tr-TR") + '</b></li>';
    }).join("") + '</ol></div>';
  }
  function bittiHTML() {
    var D = oda.D, o = D.oyuncular, sahip = D.host === oda.ben.uid, sira = [o[1], o[0], o[2]];
    return '<div class="gm-hero" style="text-align:center"><h2>Oyun bitti!</h2><p>' + (o[0] ? esc(o[0].ad) + " bu odanın en iyi vakanüvisi." : "") + '</p></div>' +
      '<div class="vk-kursu">' + sira.map(function (x, i) {
        if (!x) return ""; var yer = i === 1 ? 1 : i === 0 ? 2 : 3, yuk = yer === 1 ? 96 : yer === 2 ? 70 : 52;
        return '<div>' + avatar(x, 40) + '<span>' + esc(x.ad) + '<br><b>' + x.puan.toLocaleString("tr-TR") + '</b></span><i style="height:' + yuk + 'px">' + yer + '</i></div>';
      }).join("") + '</div>' + skorHTML() +
      '<div class="vk-satir">' + (sahip ? '<button type="button" class="btn btn-primary" id="vk-yeniden">Aynı odada yeni oyun</button>' : '') + '<button type="button" class="btn-sec" id="vk-ayril">Odadan çık</button></div>';
  }

  function baglan() {
    var D = oda.D;
    if ($("vk-paylas")) $("vk-paylas").addEventListener("click", function () {
      var url = davetLinki();
      if (navigator.share) navigator.share({ title: "Vakanüvis", text: "KültürİZ'de Vakanüvis oynayalım! Oda kodu: " + oda.kod, url: url }).catch(function () {});
      else kopyala(url);
    });
    if ($("vk-kopyala")) $("vk-kopyala").addEventListener("click", function () { kopyala(davetLinki()); });
    if ($("vk-tur")) $("vk-tur").addEventListener("click", function (e) { var c = e.target.closest("[data-n]"); if (!c) return; oda.H.ayar.tur = +c.dataset.n; yayinla(); });
    if ($("vk-basla")) $("vk-basla").addEventListener("click", function () { this.disabled = true; oda.basliyor = true; baslat(); });
    if ($("vk-sonraki")) $("vk-sonraki").addEventListener("click", function () { this.disabled = true; sonraki(); });
    if ($("vk-yeniden")) $("vk-yeniden").addEventListener("click", function () { oda.H.asama = "lobi"; oda.H.tur = 0; oda.H.sorular = []; oda.H.bitis = 0; Object.keys(oda.H.oyuncular).forEach(function (u) { oda.H.oyuncular[u].puan = 0; oda.H.oyuncular[u].artis = 0; }); yayinla(); });
    if ($("vk-ayril")) $("vk-ayril").addEventListener("click", function () { history.replaceState(null, "", "#vakanuvis"); giris(); });
  }
  function yazBagla() {
    if ($("vk-yalan")) {
      var inp = $("vk-m"); inp.addEventListener("input", function () { oda.taslak = inp.value; });
      setTimeout(function () { if (document.activeElement !== inp) inp.focus(); }, 30);
      $("vk-yalan").addEventListener("submit", function (e) { e.preventDefault(); var m = inp.value; oda.taslak = ""; yalanGonder(m); if ($("vk-yaz-form")) yazGuncelle(); });
    }
    if ($("vk-degis")) $("vk-degis").addEventListener("click", function () { oda.taslak = oda.benimYalan; oda.benimYalan = ""; yazGuncelle(); });
  }
  function kopyala(t) {
    if (navigator.clipboard) navigator.clipboard.writeText(t).then(function () { K.toast("Davet bağlantısı kopyalandı."); }, function () { K.toast(t); });
    else K.toast(t);
  }

  window.KulturIzOyun = window.KulturIzOyun || {};
  window.KulturIzOyun.vakanuvis = function (k) {
    kok = k; stil();
    var h = location.hash.replace("#", ""), u = K.kullanici();
    var kod0 = h.indexOf("vk-") === 0 ? h.slice(3).toUpperCase().replace(/[^A-Z0-9]/g, "").slice(0, 6) : "";
    if (kod0 === BOT_KOD && u && !u.misafir) { if (oda && oda.kod === kod0) { ciz(); return; } return odaAc(kod0, true); }
    if (h.indexOf("vk-") === 0 && u && !u.misafir && (K.sb() || window.KZ_ODA_YEREL)) {
      var kod = kod0;
      if (oda && oda.kod === kod) { ciz(); return; }
      soruYukle().catch(function () {});
      return odaAc(kod, false);
    }
    giris();
  };
  // Testler için
  window.KulturIzOyun._vk = { oda: function () { return oda; } };
})();
