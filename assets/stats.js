// Thống kê Ludo Lab bằng GoatCounter (không cookie). Trang đọc sách được tính là /doc/<slug>.
// Ngoài lượt xem trang, đếm các sự kiện: tải file, mở đọc online, bấm sang nguồn, bấm bản dịch máy.
(function () {
  var b = new URLSearchParams(location.search).get('b');
  window.goatcounter = window.goatcounter || {};
  if (b && /\/doc\.html$/.test(location.pathname)) window.goatcounter.path = '/doc/' + b;
  function slug() { var m = location.pathname.match(/([^\/]+)\.html$/); return m ? m[1] : 'trang-chu'; }
  document.addEventListener('click', function (ev) {
    var a = ev.target.closest && ev.target.closest('a[href]'); if (!a || !window.goatcounter.count) return;
    var h = a.getAttribute('href'), ev_ = null;
    if (a.hasAttribute('download')) ev_ = 'tai/' + h.split('/').pop();
    else if (/doc\.html\?b=/.test(h)) ev_ = 'doc-online/' + h.split('b=')[1];
    else if (/translate\.kagi\.com|translate\.goog/.test(h)) ev_ = 'dich-may/' + slug();
    else if (/^https?:/.test(h) && a.host !== location.host) ev_ = 'ra-nguon/' + slug() + '/' + a.host;
    if (ev_) window.goatcounter.count({ path: ev_, title: a.textContent.trim().slice(0, 80), event: true });
  });
})();
