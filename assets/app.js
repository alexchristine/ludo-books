/* Trang chủ (gợi ý khi gõ, dải "Đang đọc dở") và trang Thư viện (lọc, xếp, mở kệ, giữ trạng thái trên địa chỉ trang). Cần motion.js. */
var LL = {
  norm: function (s) { return s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/đ/g, 'd'); },
  esc: function (t) { return String(t).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
};

/* Ô tìm: nút xoá và gợi ý xoay vòng, dùng chung cho hai trang */
LL.field = function (q, onChange) {
  // ClearField: nút xoá hiện ra khi ô tìm có chữ
  var b = document.createElement('button');
  b.type = 'button'; b.className = 'qclear'; b.setAttribute('aria-label', 'Xoá ô tìm'); b.hidden = true;
  b.innerHTML = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M4.5 4.5l7 7m0-7l-7 7" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>';
  q.parentNode.appendChild(b);
  var on = false;
  function update() {
    var want = !!q.value; vis();
    if (want === on) return; on = want;
    if (want) { b.hidden = false; LM.play(b, [{ opacity: 0, transform: 'scale(.6)' }, { opacity: 1, transform: 'scale(1)' }], { duration: 250, easing: LM.easeBack }); }
    else { var a = LM.play(b, [{ opacity: 1, transform: 'scale(1)' }, { opacity: 0, transform: 'scale(.6)' }], { duration: 160, easing: LM.easeIn }); if (a) a.addEventListener('finish', function () { if (!on) b.hidden = true; }); else b.hidden = true; }
  }
  b.addEventListener('click', function () { q.value = ''; update(); onChange(); q.focus(); });
  q.addEventListener('input', function () { update(); onChange(); });
  // PlaceholderRoll: gợi ý tìm kiếm xoay vòng khi ô trống và chưa được chọn
  var words = ['Huizinga', 'level design', 'game feel', 'Christopher Alexander', 'serious game', 'trò chơi dân gian', 'MDA'];
  var ph = document.createElement('span'); ph.className = 'qph'; ph.setAttribute('aria-hidden', 'true');
  ph.innerHTML = 'Tìm theo tên, tác giả, chủ đề, ví dụ <span class="qw"><span>' + words[0] + '</span></span>';
  q.parentNode.appendChild(ph); q.setAttribute('placeholder', '');
  var w = ph.querySelector('.qw'), i = 0;
  function vis() { ph.hidden = !!q.value || document.activeElement === q; }
  ['focus', 'blur'].forEach(function (ev) { q.addEventListener(ev, vis); });
  vis();
  if (!LM.reduced()) setInterval(function () {
    if (ph.hidden || document.hidden) return;
    var old = w.firstChild; i = (i + 1) % words.length;
    var nw = document.createElement('span'); nw.textContent = words[i]; w.appendChild(nw);
    LM.play(old, [{ transform: 'none', opacity: 1 }, { transform: 'translateY(-100%)', opacity: 0 }], { duration: 280, easing: LM.easeOut });
    LM.play(nw, [{ transform: 'translateY(100%)', opacity: 0 }, { transform: 'none', opacity: 1 }], { duration: 280, easing: LM.easeOut });
    setTimeout(function () { if (old.parentNode) old.remove(); }, 300);
  }, 3200);
  return { update: update };
};

/* ===== Trang chủ ===== */
(function () {
  var lib = document.getElementById('lib'), q = document.getElementById('q');
  if (!lib || !q) return;
  // link cũ kiểu trang-chủ#thiet-ke chuyển sang trang Thư viện, mở đúng kệ
  var h = decodeURIComponent(location.hash.slice(1));
  if (h && document.querySelector('.sc[href$="ke=' + h.replace(/[^\w-]/g, '') + '"]')) { location.replace(lib.getAttribute('href') + '?ke=' + h); return; }

  var data = null, loading = null;
  function load() {
    return loading || (loading = fetch('search.json').then(function (r) { return r.json(); }).then(function (d) {
      d.forEach(function (x) { x.nt = LL.norm(x.t); x.no = LL.norm(x.o); x.na = LL.norm(x.a); x.nq = LL.norm(x.q); });
      return (data = d);
    }).catch(function () { loading = null; }));
  }

  // LiveSuggestions: kết quả thả xuống lần lượt khi bảng mở, vệt nền trượt theo mục đang chọn
  var form = q.form, box = document.createElement('div'), at = -1, opts = [];
  box.className = 'sug'; box.hidden = true;
  box.innerHTML = '<span class="sug-at" aria-hidden="true"></span><div role="listbox" id="suglist" aria-label="Gợi ý"></div>';
  form.appendChild(box);
  var list = box.lastChild, mark = box.firstChild, live = document.createElement('span');
  live.className = 'skip'; live.setAttribute('role', 'status'); form.appendChild(live);
  q.setAttribute('role', 'combobox'); q.setAttribute('aria-autocomplete', 'list'); q.setAttribute('aria-controls', 'suglist'); q.setAttribute('aria-expanded', 'false');

  function rank(x, t) {
    if (x.nt.indexOf(t) === 0) return 0;
    if ((' ' + x.nt).indexOf(' ' + t) !== -1) return 1;
    if (x.no && (' ' + x.no).indexOf(' ' + t) !== -1) return 2;
    if (x.na.indexOf(t) !== -1) return 3;
    if (x.nt.indexOf(t) !== -1 || x.no.indexOf(t) !== -1) return 4;
    return x.nq.indexOf(t) !== -1 ? 5 : 9;
  }
  function bold(text, t) {
    var n = LL.norm(text), k = n.indexOf(t);
    if (k < 0 || n.length !== text.normalize('NFC').length) return LL.esc(text);
    text = text.normalize('NFC');
    return LL.esc(text.slice(0, k)) + '<mark>' + LL.esc(text.slice(k, k + t.length)) + '</mark>' + LL.esc(text.slice(k + t.length));
  }
  function close() { box.hidden = true; at = -1; q.setAttribute('aria-expanded', 'false'); q.removeAttribute('aria-activedescendant'); live.textContent = ''; }
  function select(i) {
    at = i;
    opts.forEach(function (o, k) { o.setAttribute('aria-selected', k === i); });
    if (i < 0) { mark.style.opacity = 0; q.removeAttribute('aria-activedescendant'); return; }
    var first = mark.style.opacity !== '1';
    if (first) mark.style.transition = 'none';
    mark.style.height = opts[i].offsetHeight + 'px'; mark.style.transform = 'translateY(' + opts[i].offsetTop + 'px)'; mark.style.opacity = '1';
    if (first) { void mark.offsetWidth; mark.style.transition = ''; }
    q.setAttribute('aria-activedescendant', opts[i].id);
  }
  function render() {
    var t = LL.norm(q.value.trim());
    if (!t || !data || document.activeElement !== q) return close();
    var hit = data.map(function (x, i) { return [rank(x, t), i, x]; }).filter(function (r) { return r[0] < 9; }).sort(function (a, b) { return a[0] - b[0] || a[1] - b[1]; });
    var was = box.hidden, more = lib.getAttribute('href') + '?q=' + encodeURIComponent(q.value.trim());
    list.innerHTML = hit.slice(0, 6).map(function (r, i) {
      var x = r[2];
      return '<a role="option" tabindex="-1" aria-selected="false" id="sg' + i + '" href="' + LL.esc(x.u) + '"><img class="' + (x.b ? 'bk' : '') + '" src="' + LL.esc(x.i) + '" alt="" referrerpolicy="no-referrer"><span><b>' + bold(x.t, t) + '</b><i>' + LL.esc(x.k) + ', ' + bold(x.a, t) + '</i></span></a>';
    }).join('') + (hit.length ? '<a role="option" tabindex="-1" aria-selected="false" id="sgm" class="sug-all" href="' + LL.esc(more) + '">Xem cả ' + hit.length + ' kết quả</a>'
      : '<p class="sug-no">Không tìm thấy “' + LL.esc(q.value.trim()) + '”. Thử tên tác giả hoặc một từ ngắn hơn.</p>');
    opts = Array.prototype.slice.call(list.querySelectorAll('a'));
    opts.forEach(function (o, i) { o.addEventListener('pointermove', function () { if (at !== i) select(i); }); });
    box.hidden = false; select(-1); q.setAttribute('aria-expanded', 'true'); live.textContent = hit.length + ' kết quả';
    if (was) {
      LM.play(box, [{ opacity: 0, transform: 'translateY(-4px)' }, { opacity: 1, transform: 'none' }], { duration: 180, easing: LM.easeOut });
      opts.forEach(function (o, i) { LM.play(o, [{ opacity: 0, transform: 'translateY(-8px)' }, { opacity: 1, transform: 'none' }], { duration: 240, delay: 30 * i, easing: LM.easeOut, fill: 'both' }); });
    }
  }
  LL.field(q, function () { load().then(render); });
  q.addEventListener('focus', function () { load().then(function () { if (q.value) render(); }); });
  q.addEventListener('keydown', function (ev) {
    if (ev.isComposing || box.hidden) return;
    if (ev.key === 'Escape') { ev.preventDefault(); close(); }
    else if ((ev.key === 'ArrowDown' || ev.key === 'ArrowUp') && opts.length) { ev.preventDefault(); var n = opts.length, d = ev.key === 'ArrowDown' ? 1 : -1; select(at < 0 ? (d > 0 ? 0 : n - 1) : (at + d + n) % n); }
    else if (ev.key === 'Enter' && at >= 0) { ev.preventDefault(); location.href = opts[at].getAttribute('href'); }
  });
  box.addEventListener('pointerdown', function (ev) { ev.preventDefault(); });
  q.addEventListener('blur', close);
  form.addEventListener('submit', function (ev) { ev.preventDefault(); var v = q.value.trim(); location.href = lib.getAttribute('href') + (v ? '?q=' + encodeURIComponent(v) : ''); });

  // Đang đọc dở: trình đọc lưu phần trăm đã đọc trên máy này
  var pct = {};
  try { for (var i = 0; i < localStorage.length; i++) { var m = /^ludo-books:pct:(.+)$/.exec(localStorage.key(i)); if (m) { var p = parseInt(localStorage.getItem(m[0]), 10); if (p > 0 && p < 100) pct[m[1]] = p; } } } catch (e) {}
  if (Object.keys(pct).length) load().then(function (d) {
    var on = (d || []).filter(function (x) { return pct[x.s]; }).slice(0, 3); if (!on.length) return;
    var sec = document.getElementById('resume');
    sec.querySelector('.rlist').innerHTML = on.map(function (x) {
      return '<a href="doc?b=' + encodeURIComponent(x.s) + '"><img src="' + LL.esc(x.i) + '" alt=""><span><b>' + LL.esc(x.t) + '</b><i>Đã đọc ' + pct[x.s] + '%</i><span class="rb"><span style="transform:scaleX(' + pct[x.s] / 100 + ')"></span></span></span></a>';
    }).join('');
    sec.hidden = false;
  });
})();

/* ===== Trang Thư viện ===== */
(function () {
  var sort = document.getElementById('sort'), q = document.getElementById('q');
  if (!sort || !q) return;
  var all = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var rows = all('.row'), sections = all('.section'), chips = all('.chip[data-f]'), kchips = all('.chip[data-k]'), sbtns = all('.sgroup [data-s]');
  var count = document.getElementById('count'), empty = document.getElementById('empty'), flat = document.getElementById('flat'), more = document.getElementById('more'), clear = document.getElementById('clear'), fnum = document.getElementById('fnum');
  var PEEK = 4, PAGE = 30, FL = { vi: 'vi', hosted: 'doc', tr: 'dich', cur: 'gioithieu' };   // tên tham số trên địa chỉ trang
  var st, lim = PAGE;
  rows.forEach(function (r) {
    r._q = LL.norm(r.dataset.q); r._home = r.parentNode; r._shelf = r.closest('.section').dataset.shelf;
    r._t = r.querySelector('h3').textContent; r._on = { vi: r.dataset.lang === 'vi', hosted: r.dataset.hosted === '1', tr: r.dataset.tr === '1', cur: r.dataset.cur === '1' };
  });

  function read() {
    var p = new URLSearchParams(location.search);
    st = { q: p.get('q') || '', ke: p.get('ke') || '', loai: p.get('loai') || '', xep: p.get('xep') || '', f: {} };
    if (!st.ke && location.hash) st.ke = location.hash.slice(1);
    if (!sbtns.some(function (b) { return b.dataset.s === st.ke; })) st.ke = '';
    if (!kchips.some(function (b) { return b.dataset.k === st.loai; })) st.loai = '';
    if (!all('option', sort).some(function (o) { return o.value === st.xep; })) st.xep = '';
    Object.keys(FL).forEach(function (k) { if (p.get(FL[k]) === '1') st.f[k] = true; });
    lim = Math.max(PAGE, parseInt(p.get('n'), 10) || 0);
    q.value = st.q; sort.value = st.xep;
  }
  function write(push) {
    var p = new URLSearchParams();
    if (st.q.trim()) p.set('q', st.q.trim()); if (st.ke) p.set('ke', st.ke); if (st.loai) p.set('loai', st.loai);
    Object.keys(FL).forEach(function (k) { if (st.f[k]) p.set(FL[k], '1'); });
    if (st.xep) p.set('xep', st.xep); if (lim > PAGE) p.set('n', lim);
    var s = p.toString();
    history[push ? 'pushState' : 'replaceState'](null, '', location.pathname + (s ? '?' + s : ''));
  }

  function hit(r, skip) {
    return (!term || r._q.indexOf(term) !== -1) && (!st.loai || r.dataset.kind === st.loai) && (skip || !st.ke || r._shelf === st.ke) &&
      Object.keys(FL).every(function (k) { return !st.f[k] || r._on[k]; });
  }
  var term = '';
  function apply(anim) {
    term = LL.norm(st.q.trim());
    var nf = Object.keys(st.f).filter(function (k) { return st.f[k]; }).length;
    var on = rows.filter(function (r) { return hit(r); });
    var overview = !term && !st.ke && !st.loai && !nf && !st.xep, before = {};
    if (anim) rows.forEach(function (r) { before[r.dataset.slug] = !r.hidden && r.offsetParent; });

    // Xếp khác kệ thì gộp thành một danh sách; xếp theo kệ thì mỗi hàng nằm ở kệ của nó
    flat.hidden = !st.xep;
    if (st.xep) {
      var by = { moi: function (a, b) { return a.dataset.added < b.dataset.added ? 1 : a.dataset.added > b.dataset.added ? -1 : rows.indexOf(b) - rows.indexOf(a); },
        ten: function (a, b) { return a._t.localeCompare(b._t, 'vi'); }, nam: function (a, b) { return b.dataset.year - a.dataset.year; } }[st.xep];
      on.sort(by).forEach(function (r) { flat.appendChild(r); });
    } else if (flat.firstChild) rows.forEach(function (r) { r._home.appendChild(r); });

    var shown = {}, per = {}, total = {};
    on.forEach(function (r) { total[r._shelf] = (total[r._shelf] || 0) + 1; });
    on.forEach(function (r, i) {
      per[r._shelf] = (per[r._shelf] || 0) + 1;
      if (overview ? per[r._shelf] <= PEEK || total[r._shelf] <= PEEK + 2 : i < lim) shown[r.dataset.slug] = 1;   // kệ chỉ dư một, hai mục thì hiện hết
    });
    rows.forEach(function (r) { r.hidden = !shown[r.dataset.slug]; });
    sections.forEach(function (s) {
      var id = s.dataset.shelf, b = s.querySelector('.more-s');
      s.hidden = !!st.xep || !s.querySelector('.row:not([hidden])');
      b.hidden = !(overview && per[id] > PEEK + 2); b.textContent = 'Xem cả ' + per[id] + ' mục trong kệ này';
    });
    more.hidden = overview || on.length <= lim; more.textContent = 'Xem thêm ' + Math.min(PAGE, on.length - lim) + ' mục';

    // số mục bên cạnh từng kệ tính theo các bộ lọc khác đang bật
    sbtns.forEach(function (b) {
      var n = rows.filter(function (r) { return hit(r, true) && (!b.dataset.s || r._shelf === b.dataset.s); }).length;
      b.querySelector('i').textContent = n; b.classList.toggle('none', !n); b.setAttribute('aria-pressed', b.dataset.s === st.ke);
    });
    chips.forEach(function (c) { c.setAttribute('aria-pressed', !!st.f[c.dataset.f]); });
    kchips.forEach(function (c) { c.setAttribute('aria-pressed', c.dataset.k === st.loai); });
    fnum.textContent = nf + (st.ke ? 1 : 0) || '';
    clear.hidden = !(term || st.ke || st.loai || nf);
    countTo(on.length);
    empty.hidden = !!on.length;
    if (!on.length) {
      empty.innerHTML = '<b>' + (term ? 'Không tìm thấy “' + LL.esc(st.q.trim()) + '”' + (st.ke || st.loai || nf ? ' với bộ lọc này' : '') : 'Không có mục nào khớp bộ lọc') + '</b><span>Thử tên tác giả hoặc một từ ngắn hơn, hoặc bỏ bớt bộ lọc.</span><button type="button" class="ereset">Xoá tìm kiếm và bộ lọc</button>';
      empty.querySelector('.ereset').onclick = reset;
    }
    // hàng mới hiện ra: mờ dần vào, lần lượt, tối đa 8 hàng đầu
    if (anim) rows.filter(function (r) { return !r.hidden && !before[r.dataset.slug]; }).sort(function (a, b) { return a.compareDocumentPosition(b) & 4 ? -1 : 1; }).slice(0, 8).forEach(function (r, i) {
      LM.play(r, [{ opacity: 0, transform: 'translateY(6px)' }, { opacity: 1, transform: 'none' }], { duration: 220, delay: 24 * i, easing: LM.easeOut, fill: 'both' });
    });
  }

  // SmoothCount: số mục chạy từ giá trị cũ sang mới
  var shownN = null, raf = 0;
  function countTo(n) {
    cancelAnimationFrame(raf);
    if (shownN === null || LM.reduced()) { shownN = n; count.textContent = n + ' mục'; return; }
    var from = shownN, t0 = performance.now();
    (function step(now) {
      var t = Math.min(1, Math.max(0, (now - t0) / 420)), k = 1 - Math.pow(1 - t, 3);
      shownN = t >= 1 ? n : Math.round(from + (n - from) * k);
      count.textContent = shownN + ' mục';
      if (t < 1) raf = requestAnimationFrame(step);
    })(t0);
  }

  // SlidingPill: một nền chung trượt tới loại đang chọn (lò xo ω₀ 16, ζ 0,6)
  var kbox = kchips[0].parentNode, pill = document.createElement('span');
  pill.className = 'kpill'; pill.setAttribute('aria-hidden', 'true');
  kbox.insertBefore(pill, kbox.firstChild); kbox.classList.add('has-pill');
  function placePill(animate) {
    var c = kchips.filter(function (o) { return o.dataset.k === st.loai; })[0];
    var to = 'translateX(' + c.offsetLeft + 'px) scaleX(' + (c.offsetWidth / 100) + ')', from = pill.style.transform || to;
    pill.style.top = c.offsetTop + 'px'; pill.style.height = c.offsetHeight + 'px';
    if (!animate || from === to) { pill.style.transform = to; return; }
    var sp = LM.spring(16, 0.6);
    LM.play(pill, [{ transform: from }, { transform: to }], { duration: sp.duration, easing: sp.easing });
  }

  function change(push) { lim = PAGE; write(push); apply(true); placePill(true); }
  function toTop() { var y = document.querySelector('.list').getBoundingClientRect().top + window.scrollY - 16; if (window.scrollY > y) window.scrollTo(0, y); }
  function reset() { st = { q: '', ke: '', loai: '', xep: st.xep, f: {} }; q.value = ''; fld.update(); change(true); q.focus({ preventScroll: true }); }

  var fbox = document.getElementById('fbox'), mq = window.matchMedia('(max-width:900px)');
  function sync() { fbox.open = !mq.matches; }
  sync(); if (mq.addEventListener) mq.addEventListener('change', sync);

  var fld = LL.field(q, function () { st.q = q.value; change(false); });
  q.form.addEventListener('submit', function (ev) { ev.preventDefault(); q.blur(); });
  sbtns.forEach(function (b) { b.addEventListener('click', function () { st.ke = b.dataset.s; if (mq.matches) fbox.open = false; change(true); toTop(); }); });
  kchips.forEach(function (c) { c.addEventListener('click', function () { st.loai = c.dataset.k; change(true); }); });
  chips.forEach(function (c) { c.addEventListener('click', function () { st.f[c.dataset.f] = !st.f[c.dataset.f]; change(true); }); });
  sort.addEventListener('change', function () { st.xep = sort.value; change(true); });
  sections.forEach(function (s) { s.querySelector('.more-s').addEventListener('click', function () { st.ke = s.dataset.shelf; change(true); toTop(); var b = sbtns.filter(function (x) { return x.dataset.s === st.ke; })[0]; if (!mq.matches) b.focus({ preventScroll: true }); }); });
  more.addEventListener('click', function () { lim += PAGE; write(false); apply(true); });
  clear.addEventListener('click', reset);
  window.addEventListener('popstate', function () { read(); fld.update(); apply(false); placePill(true); });
  window.addEventListener('resize', function () { placePill(false); });
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { placePill(false); });
  read(); fld.update(); if (location.hash) write(false); apply(false); placePill(false);
})();

/* MagnifierLens (UI Motion Kit): kính lúp đi theo con trỏ trên tranh ở đầu trang chủ.
   Lần đầu mỗi phiên, kính tự lướt một lượt rồi biến mất, để người xem biết là soi được; không lặp lại. */
(function () {
  var box = document.getElementById('lensbox');
  if (!box || !window.matchMedia('(hover:hover) and (pointer:fine) and (min-width:901px)').matches) return;
  var Z = 1.8, R = 84, lens, big, x = 0, y = 0, aim = null, tour = null, raf = 0, last = 0, W = 0;
  function make() {
    if (lens) return;
    lens = document.createElement('span'); lens.className = 'lens'; lens.setAttribute('aria-hidden', 'true');
    big = document.createElement('img'); big.alt = ''; big.src = box.dataset.lens; lens.appendChild(big); box.appendChild(lens);
  }
  function draw() {
    lens.style.transform = 'translate(' + (x - R) + 'px,' + (y - R) + 'px)';
    // điểm p của tranh hiện tại vị trí tâm + Z·(p − tâm); trừ 3px viền kính
    big.style.transform = 'translate(' + (R - 3 - Z * x) + 'px,' + (R - 3 - Z * y) + 'px)';
  }
  function frame(now) {
    var dt = Math.min(now - last, 50) / 1000; last = now;
    var to = aim;
    if (!to && tour) {
      var u = Math.min(1, (now - tour.t0) / 2600), e = u * u * (3 - 2 * u), a = tour.p, q = 1 - e;
      to = { x: W * (q * q * a[0] + 2 * q * e * a[2] + e * e * a[4]), y: W * (q * q * a[1] + 2 * q * e * a[3] + e * e * a[5]) };
      if (u >= 1) { tour = null; lens.classList.remove('on'); }
    }
    if (to) { var k = 1 - Math.exp(-dt * (aim ? 22 : 9)); x += (to.x - x) * k; y += (to.y - y) * k; draw(); }
    raf = aim || tour ? requestAnimationFrame(frame) : 0;
  }
  function start(px, py) {
    W = box.clientWidth; big.style.width = big.style.height = W * Z + 'px';
    if (!lens.classList.contains('on')) { x = px; y = py; draw(); }
    lens.classList.add('on');
    if (!raf) { last = performance.now(); raf = requestAnimationFrame(frame); }
  }
  box.addEventListener('pointermove', function (ev) {
    if (ev.pointerType !== 'mouse') return;
    make(); var r = box.getBoundingClientRect(); aim = { x: ev.clientX - r.left, y: ev.clientY - r.top }; tour = null; start(aim.x, aim.y);
  });
  box.addEventListener('pointerleave', function () { aim = null; tour = null; if (lens) lens.classList.remove('on'); });
  var seen = false; try { seen = sessionStorage.getItem('ludo-lab:lens') === '1'; } catch (e) {}
  if (seen || LM.reduced()) return;
  window.addEventListener('load', function () {
    setTimeout(function () {
      if (aim || window.scrollY > 200) return;
      make();
      big.decode().then(function () {
        if (aim) return;
        try { sessionStorage.setItem('ludo-lab:lens', '1'); } catch (e) {}
        tour = { t0: performance.now(), p: [.3, .34, 1.05, .4, .36, .8] };   // từ đám nhảy cừu, vòng qua thùng gỗ, tới chiếc vòng lăn
        start(.3 * box.clientWidth, .34 * box.clientWidth);
      }).catch(function () {});
    }, 800);
  });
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
