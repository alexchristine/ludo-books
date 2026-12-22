(function () {
  var params = new URLSearchParams(location.search);
  var slug = params.get('b');
  var book = (window.LUDO_BOOKS || {})[slug];
  var $ = function (id) { return document.getElementById(id); };
  var viewer = $('viewer');

  function store(k, v) {
    try { if (v === undefined) return localStorage.getItem('ludo-books:' + k); localStorage.setItem('ludo-books:' + k, v); } catch (e) { return null; }
  }

  if (!book) {
    $('rt').textContent = 'Không tìm thấy sách';
    viewer.innerHTML = '<div class="rmsg"><p>Đường dẫn này không trỏ tới cuốn sách nào đọc được trên Ludo Lab.</p><p><a href="./">Quay lại thư viện</a></p></div>';
    $('dl').hidden = true;
    return;
  }

  document.title = book.title + ' · Ludo Lab';
  $('rt').textContent = book.title;
  $('back').href = book.page || ('sach/' + slug);
  var file = book.files[0];
  $('dl').href = file.path;
  $('dl').textContent = 'Tải ' + file.type.toUpperCase();

  if (file.type === 'pdf') {
    var f = document.createElement('iframe');
    f.className = 'pdf';
    f.title = book.title;
    f.src = file.path;
    viewer.appendChild(f);
    return;
  }

  viewer.classList.add('epub');
  ['toc', 'mode', 'smaller', 'bigger', 'theme'].forEach(function (id) { $(id).hidden = false; });
  $('rnav').hidden = false;

  var size = parseInt(store('size') || '100', 10);
  var scrolled = store('mode') === 'scroll';
  var siteDark = (function () { var t = document.documentElement.dataset.theme; return t ? t === 'dark' : !!(window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches); })();
  var theme = store('theme') || (siteDark ? 'dark' : '');
  var epub = ePub(file.path, { openAs: 'epub' });
  var rendition, lastCfi = null;

  var themes = {
    '': { color: '#1a1a1a', background: '#fbfaf7', link: '#a64200' },
    sepia: { color: '#3b2f22', background: '#f1e7d3', link: '#8a3a00' },
    dark: { color: '#e3e5e8', background: '#1c1f24', link: '#ffb27a' }
  };
  var wide = function () { return !scrolled && viewer.clientWidth >= 1000; };

  function paint() {
    var t = themes[theme] || themes[''];
    if (!rendition) return;
    rendition.themes.override('color', t.color, true);
    rendition.themes.override('background', t.background, true);
  }

  function render(cfi) {
    if (rendition) rendition.destroy();
    viewer.innerHTML = '';
    viewer.classList.toggle('scrolled', scrolled);
    rendition = epub.renderTo(viewer, {
      width: '100%', height: '100%', spread: scrolled ? 'none' : 'auto', minSpreadWidth: 1000,
      flow: scrolled ? 'scrolled-doc' : 'paginated', manager: 'default'
    });
    rendition.themes.default({ body: { 'font-family': 'Literata, Georgia, serif', 'line-height': '1.65', padding: '0 4% !important' }, img: { 'max-width': '100%' }, a: { color: 'inherit' },
      // Bảng: kẻ đường viền, nền nhẹ cho hàng tiêu đề, dùng màu bán trong suốt để hợp cả nền sáng, sepia và tối
      table: { 'border-collapse': 'collapse', width: '100%', margin: '1em 0', 'font-size': '0.92em', 'line-height': '1.45' },
      'th, td': { border: '1px solid rgba(128,128,128,.55) !important', padding: '0.45em 0.6em !important', 'vertical-align': 'top', 'text-align': 'left' },
      th: { background: 'rgba(128,128,128,.14) !important', 'font-weight': '600' },
      'td p, th p': { margin: '0 0 .4em' } });
    // Chế độ lật trang dùng cột CSS: trình duyệt không chia được một hàng bảng dài qua hai trang (mất chữ).
    // Vì vậy ở chế độ này mỗi ô bảng hiện thành một khối riêng, có nhãn cột ở đầu, để chữ chảy tiếp sang trang sau.
    if (!scrolled) rendition.themes.default({
      'table, thead, tbody, tr, th, td': { display: 'block !important', width: 'auto !important' },
      'thead': { display: 'none !important' },
      'td': { 'border-top-width': '0 !important' }, 'tr': { 'border-top': '1px solid rgba(128,128,128,.55)', margin: '0 0 .8em' },
      '.lbl': { 'font-weight': '600', 'font-size': '.92em', opacity: '.8', margin: '0 0 .25em' }
    });
    rendition.themes.fontSize(size + '%');
    paint();
    // Lăn chuột và bấm hai bên mép trang để lật trang (chế độ lật trang)
    rendition.hooks.content.register(function (contents) {
      var doc = contents.document;
      // Nhãn cột cho từng ô (dùng khi bảng hiện theo khối ở chế độ lật trang)
      Array.prototype.forEach.call(doc.querySelectorAll('table'), function (tb) {
        var hs = Array.prototype.map.call(tb.querySelectorAll('thead th'), function (h) { return h.textContent.trim(); });
        if (!hs.length) return;
        Array.prototype.forEach.call(tb.querySelectorAll('tbody tr'), function (tr) {
          Array.prototype.forEach.call(tr.children, function (td, i) {
            if (!hs[i] || td.querySelector('.lbl')) return;
            var l = doc.createElement('div'); l.className = 'lbl'; l.textContent = hs[i]; td.insertBefore(l, td.firstChild);
          });
        });
      });
      if (scrolled) Array.prototype.forEach.call(doc.querySelectorAll('.lbl'), function (l) { l.style.display = 'none'; });
      doc.addEventListener('wheel', wheel, { passive: true });
      // Vị trí điểm chạm tính theo khung nhìn thật (iframe của epub.js rộng hơn màn hình rất nhiều)
      function side(clientX) {
        var fr = contents.window.frameElement, vr = viewer.getBoundingClientRect();
        var x = (fr ? fr.getBoundingClientRect().left : vr.left) + clientX - vr.left, w = vr.width;
        if (wide()) { var half = w / 2, px = x % half; return x < half ? (px < half * 0.3 ? -1 : 0) : (px > half * 0.7 ? 1 : 0); }
        return x < w * 0.3 ? -1 : (x > w * 0.7 ? 1 : 0);
      }
      doc.addEventListener('click', function (ev) {
        if (scrolled || ev.target.closest('a') || (doc.getSelection() && String(doc.getSelection()))) return;
        var d = side(ev.clientX);
        if (d < 0) rendition.prev(); else if (d > 0) rendition.next();
      });
      // Vuốt ngang để lật trang trên điện thoại
      var tx = null, ty = 0;
      doc.addEventListener('touchstart', function (ev) { if (ev.touches.length === 1) { tx = ev.touches[0].clientX; ty = ev.touches[0].clientY; } }, { passive: true });
      doc.addEventListener('touchend', function (ev) {
        if (scrolled || tx === null) return;
        var dx = ev.changedTouches[0].clientX - tx, dy = ev.changedTouches[0].clientY - ty; tx = null;
        if (Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(dy) * 1.5) { if (dx < 0) rendition.next(); else rendition.prev(); }
      }, { passive: true });
    });
    rendition.on('relocated', function (loc) {
      lastCfi = loc.start.cfi;
      store('pos:' + slug, loc.start.cfi);
      var pct = epub.locations.length() ? Math.round(epub.locations.percentageFromCfi(loc.start.cfi) * 100) + '%' : '';
      $('pos').textContent = pct;
    });
    rendition.on('keyup', key);
    var target = cfi || store('pos:' + slug) || undefined;
    // Ở chế độ cuộn dọc, epub.js có khi chỉ mở đầu chương: nhảy lại đúng vị trí sau khi trang dựng xong
    rendition.display(target).then(function () {
      if (target && scrolled) setTimeout(function () { rendition.display(target); }, 350);
    });
  }

  function key(e) {
    if (e.key === 'ArrowRight') rendition.next();
    if (e.key === 'ArrowLeft') rendition.prev();
  }
  document.addEventListener('keyup', key);

  var lastWheel = 0;
  function wheel(e) {
    if (scrolled || !rendition) return;
    var now = Date.now();
    if (now - lastWheel < 450 || Math.abs(e.deltaY) < 8) return;
    lastWheel = now;
    if (e.deltaY > 0) rendition.next(); else rendition.prev();
  }
  viewer.addEventListener('wheel', wheel, { passive: true });
  // Bấm vào khoảng trống hai bên ngoài trang sách cũng lật trang
  document.addEventListener('click', function (e) {
    if (scrolled || !rendition || e.target.closest('.rbar, .rnav, a, button, select')) return;
    var r = viewer.getBoundingClientRect();
    if (e.clientX < r.left + r.width * 0.15) rendition.prev();
    else if (e.clientX > r.right - r.width * 0.15) rendition.next();
  });

  function setMode() {
    $('mode').setAttribute('aria-pressed', scrolled);
    $('mode').textContent = scrolled ? 'Lật trang' : 'Cuộn dọc';
    $('prev').textContent = scrolled ? 'Chương trước' : 'Trang trước';
    $('next').textContent = scrolled ? 'Chương sau' : 'Trang sau';
  }

  function applyTheme() {
    document.body.classList.remove('dark', 'sepia', 'light');
    document.body.classList.add(theme || 'light');
    $('theme').value = theme;
    paint();
  }

  epub.ready.then(function () {
    return epub.loaded.navigation;
  }).then(function (nav) {
    var sel = $('toc');
    sel.innerHTML = '<option value="">Mục lục</option>';
    (function add(items, depth) {
      items.forEach(function (it) {
        var o = document.createElement('option');
        o.value = it.href;
        o.textContent = new Array(depth + 1).join('  ') + it.label.trim();
        sel.appendChild(o);
        if (it.subitems && it.subitems.length) add(it.subitems, depth + 1);
      });
    })(nav.toc, 0);
    buildSheet(nav.toc);
    epub.locations.generate(1200);
  }).catch(function () {
    viewer.innerHTML = '<div class="rmsg"><p>Không mở được file EPUB này trên trình duyệt. Bạn có thể tải file về và đọc bằng ứng dụng đọc sách.</p></div>';
  });

  $('toc').addEventListener('change', function () { if (this.value) rendition.display(this.value); });

  /* SnapSheet: mục lục dạng tấm kéo từ đáy màn hình trên điện thoại. Hai mức dừng (55% và 90% chiều cao),
     kéo xuống thấp hoặc vuốt nhanh xuống thì đóng. Lò xo ω₀ 15, ζ 0,6 như UI Motion Kit. */
  var sheet, panel, list, snapY = 0;
  function buildSheet(toc) {
    if (sheet) return;
    var btn = document.createElement('button');
    btn.type = 'button'; btn.id = 'tocbtn'; btn.textContent = 'Mục lục';
    $('toc').parentNode.insertBefore(btn, $('toc'));
    sheet = document.createElement('div'); sheet.className = 'tsheet'; sheet.hidden = true;
    sheet.innerHTML = '<div class="tsback"></div><div class="tspanel" role="dialog" aria-modal="true" aria-label="Mục lục"><div class="tsgrab" aria-hidden="true"></div><div class="tshead"><h2>Mục lục</h2><button type="button" class="tsclose" aria-label="Đóng mục lục">Đóng</button></div><ol class="tslist"></ol></div>';
    document.body.appendChild(sheet);
    panel = sheet.querySelector('.tspanel'); list = sheet.querySelector('.tslist');
    (function add(items, depth) {
      items.forEach(function (it) {
        var li = document.createElement('li'), a = document.createElement('a');
        a.href = '#'; a.textContent = it.label.trim(); a.style.paddingLeft = (16 + depth * 16) + 'px';
        a.addEventListener('click', function (e) { e.preventDefault(); rendition.display(it.href); closeSheet(); });
        li.appendChild(a); list.appendChild(li);
        if (it.subitems && it.subitems.length) add(it.subitems, depth + 1);
      });
    })(toc, 0);
    btn.addEventListener('click', openSheet);
    sheet.querySelector('.tsback').addEventListener('click', closeSheet);
    sheet.querySelector('.tsclose').addEventListener('click', closeSheet);
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !sheet.hidden) closeSheet(); });
    drag();
  }
  function H() { return window.innerHeight; }
  function moveTo(y, done) {
    var from = panel.style.transform || 'translateY(' + H() + 'px)', sp = LM.spring(15, 0.6);
    snapY = y;
    var a = LM.play(panel, [{ transform: from }, { transform: 'translateY(' + y + 'px)' }], { duration: sp.duration, easing: sp.easing });
    if (done) { if (a) a.addEventListener('finish', done); else done(); }
  }
  function openSheet() {
    sheet.hidden = false;
    panel.style.transform = 'translateY(' + H() + 'px)';
    LM.play(sheet.querySelector('.tsback'), [{ opacity: 0 }, { opacity: 1 }], { duration: 200, easing: LM.easeOut });
    moveTo(Math.round(H() * 0.45));
    sheet.querySelector('.tsclose').focus();
  }
  function closeSheet() {
    LM.play(sheet.querySelector('.tsback'), [{ opacity: 1 }, { opacity: 0 }], { duration: 200, easing: LM.easeOut });
    moveTo(H(), function () { sheet.hidden = true; $('tocbtn').focus(); });
  }
  function drag() {
    var startY = 0, base = 0, last = 0, lastT = 0, vel = 0, on = false;
    var grip = [panel.querySelector('.tsgrab'), panel.querySelector('.tshead')];
    grip.forEach(function (g) {
      g.addEventListener('pointerdown', function (e) {
        on = true; startY = e.clientY; base = snapY; last = e.clientY; lastT = e.timeStamp; vel = 0;
        g.setPointerCapture(e.pointerId);
      });
      g.addEventListener('pointermove', function (e) {
        if (!on) return;
        var y = Math.max(H() * 0.1 - 40, base + e.clientY - startY);
        if (y < H() * 0.1) y = H() * 0.1 - Math.pow(H() * 0.1 - y, 0.7);   // co giãn nhẹ khi kéo quá mức cao nhất
        panel.style.transform = 'translateY(' + y + 'px)'; snapY = y;
        if (e.timeStamp > lastT) { vel = (e.clientY - last) / (e.timeStamp - lastT); last = e.clientY; lastT = e.timeStamp; }
      });
      g.addEventListener('pointerup', function () {
        if (!on) return; on = false;
        var y = snapY + vel * 180, hi = Math.round(H() * 0.1), mid = Math.round(H() * 0.45);
        if (y > H() * 0.7) closeSheet();
        else moveTo(Math.abs(y - hi) < Math.abs(y - mid) ? hi : mid);
      });
    });
  }
  $('prev').addEventListener('click', function () { rendition.prev(); });
  $('next').addEventListener('click', function () { rendition.next(); });
  $('bigger').addEventListener('click', function () { size = Math.min(size + 10, 180); store('size', size); rendition.themes.fontSize(size + '%'); });
  $('smaller').addEventListener('click', function () { size = Math.max(size - 10, 70); store('size', size); rendition.themes.fontSize(size + '%'); });
  $('mode').addEventListener('click', function () {
    var cur = rendition.currentLocation(), cfi = (cur && cur.start && cur.start.cfi) || lastCfi;
    scrolled = !scrolled; store('mode', scrolled ? 'scroll' : 'page'); setMode(); render(cfi);
  });
  $('theme').addEventListener('change', function () { theme = this.value; store('theme', theme); applyTheme(); });
  var rz; window.addEventListener('resize', function () { clearTimeout(rz); rz = setTimeout(function () { if (rendition) try { rendition.resize(); } catch (e) {} }, 250); });

  setMode();
  applyTheme();
  render();
})();
