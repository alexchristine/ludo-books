(function () {
  var q = document.getElementById('q');
  var chips = Array.prototype.slice.call(document.querySelectorAll('.chip[data-f]'));
  var kchips = Array.prototype.slice.call(document.querySelectorAll('.chip[data-k]'));
  var kind = '';
  var rows = Array.prototype.slice.call(document.querySelectorAll('.row'));
  var spines = Array.prototype.slice.call(document.querySelectorAll('.face'));
  var sections = Array.prototype.slice.call(document.querySelectorAll('.section'));
  var count = document.getElementById('count');
  var empty = document.getElementById('empty');
  var active = {};

  function norm(s) {
    return s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/đ/g, 'd');
  }

  function apply() {
    var term = norm(q.value.trim());
    var shown = {};
    var n = 0;
    rows.forEach(function (r) {
      var ok = (!term || norm(r.dataset.q).indexOf(term) !== -1) &&
        (!active.hosted || r.dataset.hosted === '1') &&
        (!active.tr || r.dataset.tr === '1') &&
        (!active.vi || r.dataset.lang === 'vi') &&
        (!active.cur || r.dataset.cur === '1') &&
        (!kind || r.dataset.kind === kind);
      r.hidden = !ok;
      if (ok) { shown[r.dataset.slug] = 1; n++; }
    });
    sections.forEach(function (s) {
      s.hidden = !s.querySelector('.row:not([hidden])');
    });
    var filtering = term || kind || active.hosted || active.tr || active.vi || active.cur;
    spines.forEach(function (sp) {
      sp.classList.toggle('dim', !!filtering && !shown[sp.dataset.slug]);
    });
    count.textContent = n + ' mục';
    empty.hidden = n !== 0;
  }

  q.addEventListener('input', apply);
  chips.forEach(function (c) {
    c.addEventListener('click', function () {
      var on = c.getAttribute('aria-pressed') !== 'true';
      c.setAttribute('aria-pressed', on);
      active[c.dataset.f] = on;
      apply();
    });
  });
  kchips.forEach(function (c) {
    c.addEventListener('click', function () {
      kind = c.dataset.k;
      kchips.forEach(function (o) { o.setAttribute('aria-pressed', o === c); });
      apply();
    });
  });
  apply();
})();

/* Nút trước/sau cho các dải cuộn ngang (thay thanh cuộn của trình duyệt) */
(function () {
  var ico = function (d) { return '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="' + d + '" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'; };
  Array.prototype.forEach.call(document.querySelectorAll('.band'), function (band) {
    var sc = band.querySelector('.strip, .spines'), bh = band.querySelector('.bh');
    if (!sc || !bh) return;
    var box = document.createElement('div'); box.className = 'sx';
    box.innerHTML = '<button type="button" aria-label="Xem phần trước">' + ico('M10 3.5 5.5 8l4.5 4.5') + '</button><button type="button" aria-label="Xem phần sau">' + ico('M6 3.5 10.5 8 6 12.5') + '</button>';
    bh.appendChild(box);
    var b = box.querySelectorAll('button');
    function upd() {
      b[0].disabled = sc.scrollLeft <= 2;
      b[1].disabled = sc.scrollLeft + sc.clientWidth >= sc.scrollWidth - 2;
      box.hidden = sc.scrollWidth <= sc.clientWidth + 2;
    }
    b[0].addEventListener('click', function () { sc.scrollBy({ left: -sc.clientWidth * 0.8 }); });
    b[1].addEventListener('click', function () { sc.scrollBy({ left: sc.clientWidth * 0.8 }); });
    sc.addEventListener('scroll', upd, { passive: true });
    window.addEventListener('resize', upd);
    upd();
  });
})();
