/* KültürİZ — Sınır Çiz ve Hâkimiyet oyunlarının ortak dünya haritası.
   Veri: data/dunya.json (Natural Earth 1:110m, kamu malı; tools/dunya_uret.py ile üretilir). */
(function () {
  "use strict";
  var K = window.KulturIz;
  var D = null, yuk = null;

  function yukle() {
    if (D) return Promise.resolve(D);
    return yuk || (yuk = K.getJSON("data/dunya.json").then(function (d) {
      d.byId = {};
      d.ulkeler.forEach(function (u) {
        var yol = new Path2D(), x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
        u.p.forEach(function (h) {
          yol.moveTo(h[0], h[1]);
          for (var i = 0; i < h.length; i += 2) {
            if (i) yol.lineTo(h[i], h[i + 1]);
            if (h[i] < x0) x0 = h[i]; if (h[i] > x1) x1 = h[i];
            if (h[i + 1] < y0) y0 = h[i + 1]; if (h[i + 1] > y1) y1 = h[i + 1];
          }
          yol.closePath();
        });
        u.yol = yol; u.kutu = [x0, y0, x1, y1];
        u.bag = u.kom.concat(u.den);
        d.byId[u.id] = u;
      });
      D = d; return d;
    }, function (e) { yuk = null; throw e; }));
  }

  // Görünüm: dünya koordinatları (0..3600 x 0..h) → ekran. Kaydırma (tek parmak), iki parmakla ve tekerlekle yakınlaştırma.
  // secenek: { etkilesim: true|false, dokun: function(wx, wy), ciz: function() }
  function Gorunum(tuval, secenek) {
    var g = { s: 1, ox: 0, oy: 0, dpr: Math.min(window.devicePixelRatio || 1, 2), sMin: 0.05, sMax: 60, dunyaW: 3600, dunyaH: 1780 };
    var parmak = {}, ilk = null, surukle = false, pinch = null, ciziliyor = false;

    g.boyutla = function () {
      var r = tuval.getBoundingClientRect();
      g.w = r.width; g.h = r.height;
      tuval.width = Math.round(r.width * g.dpr); tuval.height = Math.round(r.height * g.dpr);
    };
    g.uygula = function (ctx) { ctx.setTransform(g.s * g.dpr, 0, 0, g.s * g.dpr, g.ox * g.dpr, g.oy * g.dpr); };
    g.dunyaya = function (sx, sy) { return [(sx - g.ox) / g.s, (sy - g.oy) / g.s]; };
    g.ekrana = function (wx, wy) { return [wx * g.s + g.ox, wy * g.s + g.oy]; };
    g.sigdir = function (kutu, pay) {
      pay = pay == null ? 0.1 : pay;
      var w = kutu[2] - kutu[0], h = kutu[3] - kutu[1], px = w * pay + 4, py = h * pay + 4;
      g.s = Math.min(g.w / (w + 2 * px), g.h / (h + 2 * py));
      g.ox = g.w / 2 - (kutu[0] + w / 2) * g.s; g.oy = g.h / 2 - (kutu[1] + h / 2) * g.s;
    };
    g.sinirla = function () {
      g.s = Math.max(g.sMin, Math.min(g.sMax, g.s));
      var W = g.dunyaW * g.s, H = g.dunyaH * g.s;
      if (W <= g.w) g.ox = (g.w - W) / 2; else g.ox = Math.min(0, Math.max(g.w - W, g.ox));
      if (H <= g.h) g.oy = (g.h - H) / 2; else g.oy = Math.min(0, Math.max(g.h - H, g.oy));
    };
    g.yakinlas = function (k, sx, sy) {
      var once = g.s; g.s = Math.max(g.sMin, Math.min(g.sMax, g.s * k)); k = g.s / once;
      g.ox = sx - (sx - g.ox) * k; g.oy = sy - (sy - g.oy) * k; g.sinirla(); iste();
    };
    var bekleyen = false;
    function iste() { if (bekleyen) return; bekleyen = true; requestAnimationFrame(function () { bekleyen = false; if (secenek.ciz) secenek.ciz(); }); }
    g.yenile = iste;

    function nokta(e) { var r = tuval.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; }
    if (secenek.etkilesim !== false) {
      tuval.style.touchAction = "none";
      tuval.addEventListener("pointerdown", function (e) {
        tuval.setPointerCapture && tuval.setPointerCapture(e.pointerId);
        parmak[e.pointerId] = nokta(e);
        var ids = Object.keys(parmak);
        if (ids.length === 1) { ilk = nokta(e); surukle = false; }
        if (ids.length === 2) { var a = parmak[ids[0]], b = parmak[ids[1]]; pinch = { d: Math.hypot(a[0] - b[0], a[1] - b[1]), s: g.s }; surukle = true; }
      });
      tuval.addEventListener("pointermove", function (e) {
        if (!parmak[e.pointerId]) return;
        var p = nokta(e), once = parmak[e.pointerId]; parmak[e.pointerId] = p;
        var ids = Object.keys(parmak);
        if (ids.length >= 2 && pinch) {
          var a = parmak[ids[0]], b = parmak[ids[1]], d = Math.hypot(a[0] - b[0], a[1] - b[1]);
          var orta = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2];
          g.yakinlas((pinch.s * d / pinch.d) / g.s, orta[0], orta[1]);
          return;
        }
        if (!surukle && ilk && Math.hypot(p[0] - ilk[0], p[1] - ilk[1]) > 8) surukle = true;
        if (surukle) { g.ox += p[0] - once[0]; g.oy += p[1] - once[1]; g.sinirla(); iste(); }
      });
      function birak(e) {
        if (!parmak[e.pointerId]) return;
        var p = parmak[e.pointerId]; delete parmak[e.pointerId];
        var kalan = Object.keys(parmak).length;
        if (kalan < 2) pinch = null;
        if (!kalan) {
          if (!surukle && e.type === "pointerup" && secenek.dokun) { var w = g.dunyaya(p[0], p[1]); secenek.dokun(w[0], w[1]); }
          ilk = null;
        }
      }
      tuval.addEventListener("pointerup", birak);
      tuval.addEventListener("pointercancel", birak);
      tuval.addEventListener("wheel", function (e) { e.preventDefault(); var p = nokta(e); g.yakinlas(e.deltaY < 0 ? 1.2 : 1 / 1.2, p[0], p[1]); }, { passive: false });
    }
    return g;
  }

  // Ülkeye sabit, birbirinden ayırt edilebilir bir renk (kimliğe göre)
  function renk(id, acik) {
    var h = 0; for (var i = 0; i < id.length; i++) h = (h * 131 + id.charCodeAt(i)) % 3600;
    var ton = (h * 0.6180339887 * 360) % 360;
    return "hsl(" + Math.round(ton) + "," + (acik ? 45 : 50) + "%," + (acik ? 72 : 52) + "%)";
  }

  window.KulturIzDunya = { yukle: yukle, Gorunum: Gorunum, renk: renk };
  window.KulturIzOyun = window.KulturIzOyun || {};
})();
