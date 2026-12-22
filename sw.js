/* Ludo Lab: đọc sách khi mất mạng. Chỉ đụng tới trình đọc (/doc), file sách (/files/) và CSS, JS, phông trong /assets/.
   Mọi yêu cầu khác đi thẳng ra mạng như bình thường. Trình đọc (assets/reader.js) là nơi đăng ký file này. */
var CACHE = 'ludo-lab-reader-v1';
self.addEventListener('install', function () { self.skipWaiting(); });
self.addEventListener('activate', function (e) {
  e.waitUntil(caches.keys().then(function (ks) {
    return Promise.all(ks.filter(function (k) { return k.indexOf('ludo-lab-reader-') === 0 && k !== CACHE; }).map(function (k) { return caches.delete(k); }));
  }).then(function () { return self.clients.claim(); }));
});
function fresh(req, cache, key) {
  return fetch(req).then(function (res) {
    if (res && res.ok && res.status === 200) {
      var copy = res.clone();
      // tài nguyên có ?v=...: bỏ bản cũ cùng đường dẫn để bộ nhớ không phình ra
      cache.keys().then(function (ks) {
        var path = new URL(key.url || key).pathname;
        ks.forEach(function (k) { var u = new URL(k.url); if (u.pathname === path && k.url !== (key.url || key)) cache.delete(k); });
      });
      cache.put(key, copy);
    }
    return res;
  });
}
self.addEventListener('fetch', function (e) {
  var req = e.request; if (req.method !== 'GET') return;
  var u = new URL(req.url); if (u.origin !== location.origin) return;
  var isDoc = req.mode === 'navigate' && /\/doc(\.html)?$/.test(u.pathname);
  var isFile = u.pathname.indexOf('/files/') >= 0 && /\.epub$/.test(u.pathname);
  var isAsset = u.pathname.indexOf('/assets/') >= 0 && /\.(js|css|woff2|ttf)$/.test(u.pathname);
  if (!isDoc && !isFile && !isAsset) return;
  e.respondWith(caches.open(CACHE).then(function (cache) {
    var key = isDoc ? new Request(u.origin + u.pathname) : req;
    return cache.match(key).then(function (hit) {
      if (isFile) return hit || fetch(req);           // sách: lấy bản đã lưu; trình đọc tự lưu sau khi mở
      var net = fresh(req, cache, key);
      if (hit) { net.catch(function () {}); return hit; }   // có sẵn thì trả ngay, cập nhật ngầm cho lần sau
      return net;
    });
  }));
});
