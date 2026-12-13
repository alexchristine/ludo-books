(function () {
  var q = document.getElementById('q');
  var chips = Array.prototype.slice.call(document.querySelectorAll('.chip'));
  var rows = Array.prototype.slice.call(document.querySelectorAll('.row'));
  var spines = Array.prototype.slice.call(document.querySelectorAll('.spine'));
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
        (!active.cur || r.dataset.cur === '1');
      r.hidden = !ok;
      if (ok) { shown[r.dataset.slug] = 1; n++; }
    });
    sections.forEach(function (s) {
      s.hidden = !s.querySelector('.row:not([hidden])');
    });
    var filtering = term || active.hosted || active.tr || active.vi || active.cur;
    spines.forEach(function (sp) {
      sp.classList.toggle('dim', !!filtering && !shown[sp.dataset.slug]);
    });
    count.textContent = n + ' cuốn';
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
  apply();
})();
