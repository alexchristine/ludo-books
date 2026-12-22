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
    countTo(n);
    if (n === 0) {
      var qv = q.value.trim();
      empty.innerHTML = '<b>' + (qv ? 'Không tìm thấy “' + esc(qv) + '”' : 'Không có mục nào khớp bộ lọc') + '</b>' +
        '<span>Thử tên tác giả hoặc một từ ngắn hơn, hoặc bỏ bớt bộ lọc.</span>' +
        '<button type="button" class="ereset">Xoá tìm kiếm và bộ lọc</button>';
      if (empty.hidden) { empty.hidden = false; LM.play(empty, [{ opacity: 0, transform: 'translateY(4px)' }, { opacity: 1, transform: 'none' }], { duration: 200, easing: LM.easeOut }); }
      empty.querySelector('.ereset').onclick = reset;
    } else empty.hidden = true;
  }

  function esc(t) { return t.replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }

  // SmoothCount: số mục chạy từ giá trị cũ sang mới trong 0,62 giây
  var shownN = null, raf = 0;
  function countTo(n) {
    cancelAnimationFrame(raf);
    if (shownN === null || LM.reduced()) { shownN = n; count.textContent = n + ' mục'; return; }
    var from = shownN, t0 = performance.now();
    (function step(now) {
      var t = Math.min(1, (now - t0) / 620), k = 1 - Math.pow(1 - t, 3);
      shownN = t >= 1 ? n : Math.round(from + (n - from) * k);
      count.textContent = shownN + ' mục';
      if (t < 1) raf = requestAnimationFrame(step);
    })(t0);
  }

  function reset() {
    q.value = ''; clearBtn.update();
    Object.keys(active).forEach(function (k) { active[k] = false; });
    chips.forEach(function (c) { c.setAttribute('aria-pressed', 'false'); });
    kchips[0].click();
    apply(); q.focus();
  }

  // ClearField: nút xoá hiện ra khi ô tìm có chữ
  var clearBtn = (function () {
    var b = document.createElement('button');
    b.type = 'button'; b.className = 'qclear'; b.setAttribute('aria-label', 'Xoá ô tìm');
    b.innerHTML = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M4.5 4.5l7 7m0-7l-7 7" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>';
    q.parentNode.appendChild(b);
    var on = false;
    b.update = function () {
      var want = !!q.value;
      if (want === on) return; on = want;
      if (want) { b.hidden = false; LM.play(b, [{ opacity: 0, transform: 'scale(.6)' }, { opacity: 1, transform: 'scale(1)' }], { duration: 250, easing: LM.easeBack }); }
      else { var a = LM.play(b, [{ opacity: 1, transform: 'scale(1)' }, { opacity: 0, transform: 'scale(.6)' }], { duration: 230, easing: LM.easeIn }); if (a) a.addEventListener('finish', function () { if (!on) b.hidden = true; }); else b.hidden = true; }
    };
    b.hidden = true;
    b.addEventListener('click', function () { q.value = ''; b.update(); apply(); q.focus(); });
    q.addEventListener('input', b.update);
    return b;
  })();

  // PlaceholderRoll: gợi ý tìm kiếm xoay vòng khi ô trống và chưa được chọn
  (function () {
    var words = ['Huizinga', 'level design', 'game feel', 'Christopher Alexander', 'serious game', 'trò chơi dân gian', 'MDA'];
    var ph = document.createElement('span'); ph.className = 'qph'; ph.setAttribute('aria-hidden', 'true');
    ph.innerHTML = 'Tìm theo tên, tác giả, chủ đề, ví dụ <span class="qw"><span>' + words[0] + '</span></span>';
    q.parentNode.appendChild(ph);
    q.dataset.ph = q.getAttribute('placeholder'); q.setAttribute('placeholder', '');
    var w = ph.querySelector('.qw'), i = 0;
    function vis() { ph.hidden = !!q.value || document.activeElement === q; }
    ['input', 'focus', 'blur'].forEach(function (ev) { q.addEventListener(ev, vis); });
    vis();
    if (LM.reduced()) return;
    setInterval(function () {
      if (ph.hidden || document.hidden) return;
      var old = w.firstChild; i = (i + 1) % words.length;
      var nw = document.createElement('span'); nw.textContent = words[i]; w.appendChild(nw);
      LM.play(old, [{ transform: 'none', opacity: 1 }, { transform: 'translateY(-100%)', opacity: 0 }], { duration: 280, easing: LM.easeOut });
      var a = LM.play(nw, [{ transform: 'translateY(100%)', opacity: 0 }, { transform: 'none', opacity: 1 }], { duration: 280, easing: LM.easeOut });
      setTimeout(function () { if (old.parentNode) old.remove(); }, 300);
    }, 3200);
  })();

  q.addEventListener('input', apply);
  chips.forEach(function (c) {
    c.addEventListener('click', function () {
      var on = c.getAttribute('aria-pressed') !== 'true';
      c.setAttribute('aria-pressed', on);
      active[c.dataset.f] = on;
      apply();
    });
  });
  // SlidingPill: một nền chung trượt tới loại đang chọn (lò xo ω₀ 16, ζ 0,6)
  var kbox = kchips[0] && kchips[0].parentNode, pill = document.createElement('span');
  pill.className = 'kpill'; pill.setAttribute('aria-hidden', 'true');
  if (kbox) { kbox.insertBefore(pill, kbox.firstChild); kbox.classList.add('has-pill'); }
  function placePill(c, animate) {
    if (!kbox) return;
    // chỉ dùng transform (dịch và co giãn một nền rộng 100px), không animate width/left
    var to = { transform: 'translateX(' + c.offsetLeft + 'px) scaleX(' + (c.offsetWidth / 100) + ')' };
    var from = { transform: pill.style.transform || to.transform };
    pill.style.top = c.offsetTop + 'px'; pill.style.height = c.offsetHeight + 'px';
    if (!animate) { pill.style.transform = to.transform; return; }
    var sp = LM.spring(16, 0.6);
    LM.play(pill, [from, to], { duration: sp.duration, easing: sp.easing });
  }
  kchips.forEach(function (c) {
    c.addEventListener('click', function () {
      kind = c.dataset.k;
      kchips.forEach(function (o) { o.setAttribute('aria-pressed', o === c); });
      placePill(c, true);
      apply();
    });
  });
  function syncPill() { var c = kchips.filter(function (o) { return o.getAttribute('aria-pressed') === 'true'; })[0]; if (c) placePill(c, false); }
  syncPill(); window.addEventListener('resize', syncPill);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(syncPill);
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
