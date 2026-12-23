// Kültürİz: ana ekrana eklenebilmesi, hızlı açılış ve internet yokken açılış sayfasının görünmesi için.
// Sunucudaki veriler (Supabase) önbelleğe alınmaz; her zaman canlı gelir.
var SURUM = "kulturiz-v4";
var KABUK = ["./", "index.html", "manifest.webmanifest", "assets/logo-isaret.png", "assets/simge-192.png", "assets/giris-arka.jpg", "assets/giris-bulanik.jpg",
  "assets/lib/leaflet-1.9.4.js", "assets/lib/supabase-js-2.57.4.js", "assets/fonts/yazitipleri.css"];
// Harita kareleri tarayıcının kendi önbelleğinde kalır (sunucuların önbellek kurallarına göre).

self.addEventListener("install", function (e) {
  e.waitUntil(caches.open(SURUM).then(function (c) { return c.addAll(KABUK); }).then(function () { return self.skipWaiting(); }));
});
self.addEventListener("activate", function (e) {
  e.waitUntil(caches.keys().then(function (ks) {
    return Promise.all(ks.filter(function (k) { return k !== SURUM; }).map(function (k) { return caches.delete(k); }));
  }).then(function () { return self.clients.claim(); }));
});
self.addEventListener("fetch", function (e) {
  var r = e.request, u = new URL(r.url);
  if (r.method !== "GET") return;
  if (u.origin !== location.origin) return;
  // Kütüphaneler, yazı tipleri ve oyun fotoğrafları değişmez: önce cihaz.
  if (/\/assets\/(lib|fonts|oyun)\//.test(u.pathname)) {
    e.respondWith(caches.match(r).then(function (m) {
      return m || fetch(r).then(function (y) { if (y.ok) { var k = y.clone(); caches.open(SURUM).then(function (c) { c.put(r, k); }); } return y; });
    }));
    return;
  }
  // Sayfa ve veriler: önce ağ (güncelleme hemen gelsin), ağ yoksa cihaz.
  e.respondWith(fetch(r).then(function (y) {
    if (y.ok && (r.mode === "navigate" || /\.(html|png|webmanifest|json)$/.test(u.pathname))) {
      var k = y.clone(); caches.open(SURUM).then(function (c) { c.put(r, k); });
    }
    return y;
  }).catch(function () {
    return caches.match(r).then(function (m) { return m || (r.mode === "navigate" ? caches.match("index.html") : undefined); });
  }));
});
