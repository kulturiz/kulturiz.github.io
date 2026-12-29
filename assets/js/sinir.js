/* KültürİZ — Sınır Çiz: haritadan silinen bir ülkenin sınırlarını parmakla çiz; çizim gerçek sınırla örtüşme oranına göre puanlanır. */
(function () {
  "use strict";
  var K = window.KulturIz, W = window.KulturIzDunya, $ = K.$, esc = K.esc;
  var KITA = [["tum", "Tümü"], ["Europe", "Avrupa"], ["Asia", "Asya"], ["Africa", "Afrika"], ["North America", "Kuzey Amerika"], ["South America", "Güney Amerika"], ["Oceania", "Okyanusya"]];
  var kita = "tum", temizle = function () {};

  var CSS = ".sn-ust{display:flex;justify-content:space-between;align-items:baseline;gap:10px;margin:2px 0 8px}.sn-ust h2{margin:0;font-family:var(--font-display);font-weight:400;font-size:1.3rem}" +
    ".sn-ust span{color:var(--muted);font-size:.85rem}.sn-tuval{position:relative;width:100%;aspect-ratio:4/3;max-height:62vh;border-radius:14px;overflow:hidden;border:1px solid var(--line);background:#a9cbe3}" +
    ".sn-tuval canvas{position:absolute;inset:0;width:100%;height:100%;touch-action:none;cursor:crosshair}.sn-araclar{display:flex;gap:8px;flex-wrap:wrap;margin:10px 0}" +
    ".sn-araclar .btn-primary{flex:1 1 140px}.sn-sonuc{padding:14px;border-radius:14px;border:1px solid var(--line);background:var(--surface);margin:10px 0}" +
    ".sn-sonuc b{font-size:1.8rem;font-variant-numeric:tabular-nums}.sn-sonuc p{margin:4px 0 0;color:var(--muted)}.sn-lejant{display:flex;gap:14px;font-size:.82rem;color:var(--muted);margin-top:6px}" +
    ".sn-lejant i{display:inline-block;width:14px;height:4px;border-radius:2px;vertical-align:middle;margin-right:5px}.sn-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:8px;margin:8px 0 24px}" +
    ".sn-kart{display:flex;justify-content:space-between;gap:6px;padding:10px 12px;border:1px solid var(--line);border-radius:12px;background:var(--surface);color:var(--fg);font:inherit;text-align:left;cursor:pointer}" +
    ".sn-kart:hover{border-color:var(--accent)}.sn-kart small{color:var(--muted);font-variant-numeric:tabular-nums}.sn-kart small.iyi{color:#2e8b57;font-weight:700}" +
    ".sn-ipucu{color:var(--muted);font-size:.86rem;margin:6px 0 0}";
  function stil() { if (!document.getElementById("sn-stil")) { var e = document.createElement("style"); e.id = "sn-stil"; e.textContent = CSS; document.head.appendChild(e); } }

  function rekorlar() { var u = K.kullanici(); return K.store.get("tg_sinir_" + (u ? u.uid : "x"), {}); }
  function rekorYaz(id, p) { var u = K.kullanici(), r = rekorlar(); if (r[id] == null || p > r[id]) { r[id] = p; K.store.set("tg_sinir_" + (u ? u.uid : "x"), r); return true; } return false; }

  // Çizilebilecek ülkeler: çok küçük ya da tartışmalı küçük bölgeler hariç
  function uygunlar(d) {
    return d.ulkeler.filter(function (u) { return u.alan >= 60 && ["CYN", "SOL", "PSX", "SAH", "FLK", "KOS"].indexOf(u.id) < 0; })
      .filter(function (u) { return kita === "tum" || u.k === kita; })
      .sort(function (a, b) { return a.ad.localeCompare(b.ad, "tr"); });
  }

  function liste(kok, d) {
    var r = rekorlar(), l = uygunlar(d);
    kok.innerHTML = '<div class="page page-pad game-start"><div class="gm-hero"><h2>Sınır Çiz</h2><p>Haritadan bir ülkenin sınırları silinir; kıyılar ve komşular yerinde kalır. ' +
      'Ülkeyi parmağınla (ya da fareyle) haritaya çiz. Çizdiğin alan gerçek ülkeyle ne kadar örtüşürse puanın o kadar yüksek olur. Adası olan ülkelerde birden çok parça çizebilirsin.</p></div>' +
      '<div class="chips" id="sn-kita" role="group" aria-label="Kıta">' + KITA.map(function (k) { return '<button type="button" class="chip" data-k="' + k[0] + '" aria-pressed="' + (k[0] === kita) + '">' + k[1] + '</button>'; }).join("") + '</div>' +
      '<button class="btn btn-primary" type="button" id="sn-rastgele">Rastgele ülke çiz</button>' +
      '<div class="sub-head"><h2>Ülkeler</h2><span>' + l.length + ' ülke · ' + l.filter(function (u) { return r[u.id] >= 70; }).length + ' tanesi 70+ puanla çizildi</span></div>' +
      '<div class="sn-grid" id="sn-grid">' + l.map(function (u) {
        return '<button type="button" class="sn-kart" data-id="' + u.id + '"><span>' + esc(u.ad) + '</span>' + (r[u.id] != null ? '<small class="' + (r[u.id] >= 70 ? "iyi" : "") + '">' + r[u.id] + '</small>' : '') + '</button>';
      }).join("") + '</div></div>';
    $("sn-kita").addEventListener("click", function (e) { var c = e.target.closest("[data-k]"); if (!c) return; kita = c.dataset.k; liste(kok, d); });
    $("sn-grid").addEventListener("click", function (e) { var c = e.target.closest("[data-id]"); if (c) oyna(kok, d, d.byId[c.dataset.id]); });
    $("sn-rastgele").addEventListener("click", function () { var l2 = uygunlar(d); oyna(kok, d, l2[Math.floor(Math.random() * l2.length)]); });
  }

  function oyna(kok, d, hedef) {
    window.scrollTo(0, 0);
    var r = rekorlar();
    kok.innerHTML = '<div class="page page-pad"><div class="sn-ust"><h2>' + esc(hedef.ad) + '</h2><span>' + (r[hedef.id] != null ? "En iyi: " + r[hedef.id] : "İlk deneme") + '</span></div>' +
      '<div class="sn-tuval"><canvas id="sn-c" aria-label="' + esc(hedef.ad) + ' sınırlarını çizeceğin harita"></canvas></div>' +
      '<p class="sn-ipucu" id="sn-ipucu">' + esc(hedef.ad) + ' haritada nerede? Sınırlarını çiz; parmağını kaldırınca şekil kendiliğinden kapanır.</p>' +
      '<div class="sn-araclar" id="sn-araclar"><button type="button" class="btn btn-primary" id="sn-bitir" disabled>Bitir ve karşılaştır</button>' +
      '<button type="button" class="btn-sec" id="sn-geri" disabled>Geri al</button><button type="button" class="btn-sec" id="sn-sil" disabled>Temizle</button>' +
      '<button type="button" class="btn-sec" id="sn-liste">Ülke listesi</button></div><div id="sn-sonuc"></div></div>';
    var tuval = $("sn-c"), ctx = tuval.getContext("2d"), cizimler = [], aktif = null, bitti = false;
    var g = W.Gorunum(tuval, { etkilesim: false, ciz: ciz });
    // Görünüm: hedef ülke ve çevresi (adalardan biri çok uzaksa en büyük parçaya göre)
    var k = hedef.kutu, gen = k[2] - k[0], yuk = k[3] - k[1];
    if (gen > 1500) { var en = hedef.p.reduce(function (a, b) { return b.length > a.length ? b : a; }); var xs = en.filter(function (v, i) { return i % 2 === 0; }), ys = en.filter(function (v, i) { return i % 2; }); k = [Math.min.apply(0, xs), Math.min.apply(0, ys), Math.max.apply(0, xs), Math.max.apply(0, ys)]; gen = k[2] - k[0]; yuk = k[3] - k[1]; }
    var pay = Math.max(gen, yuk) * 0.55 + 25, cx = (k[0] + k[2]) / 2, cy = (k[1] + k[3]) / 2, yari = Math.max(gen, yuk) / 2 + pay;
    var gorKutu = [cx - yari * 1.15, cy - yari * 0.86, cx + yari * 1.15, cy + yari * 0.86];
    // Konum ipucu vermesin diye görünüm biraz kaydırılır (hedef her zaman tam ortada olmasın)
    var kayx = (Math.random() - 0.5) * yari * 0.35, kayy = (Math.random() - 0.5) * yari * 0.3;
    gorKutu = [gorKutu[0] + kayx, gorKutu[1] + kayy, gorKutu[2] + kayx, gorKutu[3] + kayy];
    function boyut() { g.boyutla(); g.sigdir(gorKutu, 0); ciz(); }

    function koyu() { return matchMedia("(prefers-color-scheme: dark)").matches && document.documentElement.dataset.theme !== "light" || document.documentElement.dataset.theme === "dark"; }
    function ciz() {
      var dk = koyu(), deniz = dk ? "#1d3446" : "#a9cbe3", kara = dk ? "#4a4436" : "#efe6cf", sinir = dk ? "#9c8f72" : "#8a7a5a";
      ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = deniz; ctx.fillRect(0, 0, tuval.width, tuval.height);
      g.uygula(ctx);
      d.ulkeler.forEach(function (u) { ctx.fillStyle = kara; ctx.fill(u.yol); });
      ctx.lineJoin = "round"; ctx.strokeStyle = sinir; ctx.lineWidth = 1.1 / g.s;
      d.ulkeler.forEach(function (u) { if (u !== hedef || bitti) ctx.stroke(u.yol); });
      if (!bitti) {
        // Hedefin sınırları silinir: içi yeniden boyanır ve kenarı kara rengiyle örtülür (kıyılar kara/deniz farkıyla görünür kalır)
        ctx.fillStyle = kara; ctx.fill(hedef.yol); ctx.strokeStyle = kara; ctx.lineWidth = 3 / g.s; ctx.stroke(hedef.yol);
        // Kıyı çizgisi: deniz rengiyle çevrelenmiş olduğu için ayrıca gerekmez
      } else {
        ctx.fillStyle = "rgba(46,139,87,.38)"; ctx.fill(hedef.yol); ctx.strokeStyle = "#1f7a47"; ctx.lineWidth = 2.2 / g.s; ctx.stroke(hedef.yol);
      }
      // Komşu adları (yön bulmak için)
      ctx.setTransform(g.dpr, 0, 0, g.dpr, 0, 0);
      ctx.font = "600 11px system-ui, sans-serif"; ctx.textAlign = "center"; ctx.textBaseline = "middle";
      var konan = [];
      (bitti ? [hedef.id] : []).concat(hedef.bag.slice().sort(function (x, y) { return (d.byId[y] ? d.byId[y].alan : 0) - (d.byId[x] ? d.byId[x].alan : 0); })).forEach(function (id) {
        var u = d.byId[id]; if (!u) return; var e = g.ekrana(u.m[0], u.m[1]);
        if (e[0] < 20 || e[1] < 10 || e[0] > g.w - 20 || e[1] > g.h - 10) return;
        var yw = ctx.measureText(u.ad).width / 2 + 3, kk = [e[0] - yw, e[1] - 8, e[0] + yw, e[1] + 8];
        if (konan.some(function (q) { return kk[0] < q[2] && q[0] < kk[2] && kk[1] < q[3] && q[1] < kk[3]; })) return;
        konan.push(kk);
        ctx.lineWidth = 3; ctx.strokeStyle = dk ? "rgba(0,0,0,.6)" : "rgba(255,255,255,.85)"; ctx.strokeText(u.ad, e[0], e[1]);
        ctx.fillStyle = dk ? "#e8e2d2" : "#4a4030"; ctx.fillText(u.ad, e[0], e[1]);
      });
      // Oyuncunun çizimi
      g.uygula(ctx);
      cizimler.concat(aktif ? [aktif] : []).forEach(function (c) {
        if (c.length < 4) return;
        ctx.beginPath(); ctx.moveTo(c[0], c[1]); for (var i = 2; i < c.length; i += 2) ctx.lineTo(c[i], c[i + 1]);
        if (c !== aktif) { ctx.closePath(); ctx.fillStyle = "rgba(214,40,57,.18)"; ctx.fill(); }
        ctx.strokeStyle = "#d62839"; ctx.lineWidth = 2.4 / g.s; ctx.stroke();
      });
    }

    function nokta(e) { var rr = tuval.getBoundingClientRect(); return g.dunyaya(e.clientX - rr.left, e.clientY - rr.top); }
    tuval.addEventListener("pointerdown", function (e) { if (bitti) return; tuval.setPointerCapture && tuval.setPointerCapture(e.pointerId); var p = nokta(e); aktif = [p[0], p[1]]; ciz(); });
    tuval.addEventListener("pointermove", function (e) {
      if (!aktif) return; var p = nokta(e), n = aktif.length;
      if (Math.hypot(p[0] - aktif[n - 2], p[1] - aktif[n - 1]) * g.s < 3) return;
      aktif.push(p[0], p[1]); g.yenile();
    });
    function birak() {
      if (!aktif) return;
      if (aktif.length >= 8) cizimler.push(aktif);
      aktif = null; dugmeler(); ciz();
    }
    tuval.addEventListener("pointerup", birak); tuval.addEventListener("pointercancel", birak);
    function dugmeler() { var v = !cizimler.length || bitti; $("sn-bitir").disabled = v; $("sn-geri").disabled = v; $("sn-sil").disabled = v; }
    $("sn-geri").addEventListener("click", function () { cizimler.pop(); dugmeler(); ciz(); });
    $("sn-sil").addEventListener("click", function () { cizimler = []; dugmeler(); ciz(); });
    $("sn-liste").addEventListener("click", function () { temizle(); liste(kok, d); window.scrollTo(0, 0); });
    $("sn-bitir").addEventListener("click", function () {
      var p = puanla(); bitti = true; dugmeler(); ciz();
      var yeni = rekorYaz(hedef.id, p);
      var yorum = p >= 85 ? "Harita ustası!" : p >= 70 ? "Çok iyi, sınırlar neredeyse yerinde." : p >= 50 ? "Fena değil; şekil tanınıyor." : p >= 25 ? "Yer doğru sayılır ama şekil epey farklı." : "Ülke başka bir yerde ya da çok farklı.";
      $("sn-ipucu").hidden = true;
      $("sn-sonuc").innerHTML = '<div class="sn-sonuc" role="status"><b>' + p + '</b> / 100 <p>' + yorum + (yeni ? " Yeni rekor!" : "") + '</p>' +
        '<div class="sn-lejant"><span><i style="background:#1f7a47"></i>Gerçek sınır</span><span><i style="background:#d62839"></i>Senin çizimin</span></div></div>' +
        '<div class="sn-araclar"><button type="button" class="btn btn-primary" id="sn-tekrar">Tekrar dene</button><button type="button" class="btn-sec" id="sn-baska">Başka ülke</button></div>';
      $("sn-tekrar").addEventListener("click", function () { oyna(kok, d, hedef); });
      $("sn-baska").addEventListener("click", function () { var l2 = uygunlar(d).filter(function (u) { return u !== hedef; }); oyna(kok, d, l2[Math.floor(Math.random() * l2.length)]); });
      $("sn-tekrar").focus();
    });

    // Puan: gerçek ülke alanı ile çizilen alanın kesişimi / birleşimi (görünür alanda, 360 px'lik ızgarada)
    function puanla() {
      var S = 360, oran = S / g.w, Hh = Math.round(g.h * oran), c1 = document.createElement("canvas"), c2 = document.createElement("canvas");
      c1.width = c2.width = S; c1.height = c2.height = Hh;
      var a = c1.getContext("2d"), b = c2.getContext("2d");
      [a, b].forEach(function (x) { x.setTransform(g.s * oran, 0, 0, g.s * oran, g.ox * oran, g.oy * oran); x.fillStyle = "#000"; });
      a.fill(hedef.yol);
      cizimler.forEach(function (c) { b.beginPath(); b.moveTo(c[0], c[1]); for (var i = 2; i < c.length; i += 2) b.lineTo(c[i], c[i + 1]); b.closePath(); b.fill("nonzero"); });
      var A = a.getImageData(0, 0, S, Hh).data, B = b.getImageData(0, 0, S, Hh).data, ks = 0, bs = 0;
      for (var i = 3; i < A.length; i += 4) { var x = A[i] > 127, y = B[i] > 127; if (x && y) ks++; if (x || y) bs++; }
      return bs ? Math.round(100 * ks / bs) : 0;
    }

    boyut();
    temizle();
    var mm = matchMedia("(prefers-color-scheme: dark)");
    window.addEventListener("resize", boyut); mm.addEventListener && mm.addEventListener("change", ciz);
    temizle = function () { window.removeEventListener("resize", boyut); mm.removeEventListener && mm.removeEventListener("change", ciz); temizle = function () {}; };
    K.cikisAyarla(function () { temizle(); });
  }

  window.KulturIzOyun.sinir = function (kok) {
    stil();
    kok.innerHTML = '<div class="page page-pad"><p class="none">Harita yükleniyor…</p></div>';
    W.yukle().then(function (d) { if (K.rota() === "sinir") liste(kok, d); })
      .catch(function (e) { kok.innerHTML = '<div class="page page-pad"><p class="none">' + esc(K.errText(e)) + '</p></div>'; });
  };
})();
