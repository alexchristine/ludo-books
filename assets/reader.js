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
  ['toc', 'findbtn', 'notesbtn', 'aabtn'].concat(window.LUDO_GISCUS ? ['combtn'] : []).forEach(function (id) { $(id).hidden = false; });
  $('rnav').hidden = false; $('rprog').hidden = false;

  var size = parseInt(store('size') || '100', 10);
  var lh = store('lh') || 'm', font = store('font') || 'serif', width = store('width') || 'm';
  var LH = { s: '1.45', m: '1.65', l: '1.9' };
  var WIDTH = { s: [1100, 640], m: [1400, 820], l: [1700, 980] };   // [lật trang hai cột, một cột hoặc cuộn dọc]
  var scrolled = store('mode') === 'scroll';
  var siteDark = (function () { var t = document.documentElement.dataset.theme; return t ? t === 'dark' : !!(window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches); })();
  var theme = store('theme') || (siteDark ? 'dark' : '');
  var epub, rendition, lastCfi = null, lastLoc = null, chars = {}, tocMap = {};
  var hls = []; try { hls = JSON.parse(store('hl:' + slug) || '[]'); } catch (e) {}
  function saveHls() { store('hl:' + slug, JSON.stringify(hls)); }
  var linkFor = function (cfi) { return location.origin + location.pathname + '?b=' + encodeURIComponent(slug) + '&cfi=' + encodeURIComponent(cfi); };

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
  function applyWidth() {
    var w = WIDTH[width] || WIDTH.m;
    viewer.style.maxWidth = (scrolled || window.innerWidth <= 1000 ? w[1] : w[0]) + 'px';
  }
  // Giãn dòng và phông: chèn thẳng một thẻ style vào từng chương, để thắng CSS có sẵn trong sách
  function typoCss() {
    return 'p, li, blockquote, dd, td, th { line-height: ' + (LH[lh] || LH.m) + ' !important; }' +
      (font === 'sans' ? 'body, body *:not(code):not(pre):not(kbd) { font-family: "Be Vietnam Pro", system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif !important; }' : '');
  }
  // Toạ độ trong khung chương (iframe) đổi sang toạ độ của trang
  function toPage(contents, r) {
    var f = contents.window.frameElement.getBoundingClientRect();
    return { left: r.left + f.left, right: r.right + f.left, top: r.top + f.top, bottom: r.bottom + f.top, width: r.width, height: r.height };
  }

  function render(cfi) {
    closeCard();
    if (rendition) rendition.destroy();
    viewer.innerHTML = '';
    viewer.classList.toggle('scrolled', scrolled);
    applyWidth();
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
    rendition.hooks.content.register(function (contents) {
      var doc = contents.document;
      var st = doc.createElement('style'); st.id = 'ludo-typo'; st.textContent = typoCss(); doc.head.appendChild(st);
      chars[contents.sectionIndex] = (doc.body.textContent || '').length;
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
      // Chú thích: bấm số chú thích thì nội dung hiện ngay tại chỗ, không nhảy sang cuối chương
      function noteFor(a) {
        var h = a.getAttribute('href') || ''; if (h.charAt(0) !== '#' || h.length < 2) return null;
        var isRef = /noteref/.test(a.getAttribute('epub:type') || '') || a.getAttribute('role') === 'doc-noteref' || /footnote-ref|fnanchor|noteref/.test(a.className) ||
          /^\[?[\d*†‡]{1,3}\]?$/.test(a.textContent.trim());
        if (!isRef) return null;
        var t = doc.getElementById(h.slice(1)); if (!t) return null;
        if (!/^(li|aside|p|div|section|dd)$/i.test(t.tagName)) t = t.closest('li, aside, p, dd, div') || t;
        if (/^h\d$/i.test(t.tagName) || t === doc.body) return null;
        var c = t.cloneNode(true);
        Array.prototype.forEach.call(c.querySelectorAll('a.footnote-back, [role="doc-backlink"], script, style'), function (x) { x.remove(); });
        Array.prototype.forEach.call(c.querySelectorAll('a[href]'), function (x) { if (/^https?:/.test(x.getAttribute('href'))) { x.target = '_blank'; x.rel = 'noopener'; } else x.removeAttribute('href'); });
        Array.prototype.forEach.call(c.querySelectorAll('[id]'), function (x) { x.removeAttribute('id'); });
        return { html: c.innerHTML.replace(/^(\s*<p[^>]*>)?\s*[.:]\s+/, '$1'), label: a.textContent.trim() };
      }
      doc.addEventListener('click', function (ev) {
        var had = closeCard();
        var a = ev.target.closest('a');
        if (a) {
          var n = noteFor(a);
          if (n) {
            ev.preventDefault(); ev.stopPropagation();
            var box = document.createElement('div'); box.className = 'fnbody';
            box.innerHTML = '<span class="fnlab">Chú thích ' + n.label.replace(/[<>&]/g, '') + '</span>' + n.html;
            openCard(toPage(contents, a.getBoundingClientRect()), box, 'fnpop');
          }
          return;
        }
        if (doc.getSelection() && String(doc.getSelection())) return;
        if (had) return;
        if (scrolled) { quiet(!document.body.classList.contains('quiet')); return; }
        var d = side(ev.clientX);
        if (d < 0) go(-1); else if (d > 0) go(1); else quiet(!document.body.classList.contains('quiet'));
      }, true);
      // Đưa chuột lên sát mép trên thì hiện lại thanh công cụ
      doc.addEventListener('mousemove', function (ev) {
        if (!document.body.classList.contains('quiet')) return;
        var y = ev.clientY + contents.window.frameElement.getBoundingClientRect().top - viewer.getBoundingClientRect().top;
        if (y < 28) quiet(false);
      }, { passive: true });
      // Vuốt ngang để lật trang trên điện thoại
      var tx = null, ty = 0;
      doc.addEventListener('touchstart', function (ev) { if (ev.touches.length === 1) { tx = ev.touches[0].clientX; ty = ev.touches[0].clientY; } }, { passive: true });
      doc.addEventListener('touchend', function (ev) {
        if (scrolled || tx === null) return;
        var dx = ev.changedTouches[0].clientX - tx, dy = ev.changedTouches[0].clientY - ty; tx = null;
        if (doc.getSelection() && String(doc.getSelection())) return;
        if (Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(dy) * 1.5) go(dx < 0 ? 1 : -1);
      }, { passive: true });
    });
    rendition.on('relocated', function (loc) {
      lastLoc = loc; lastCfi = loc.start.cfi;
      store('pos:' + slug, loc.start.cfi);
      showPos();
    });
    // Bôi chọn một đoạn: hiện thanh nhỏ để đánh dấu, ghi chú hoặc chép kèm link
    rendition.on('selected', function (cfiRange, contents) {
      var sel = contents.window.getSelection(), text = String(sel).replace(/\s+/g, ' ').trim();
      if (!text || !sel.rangeCount) return;
      var rect = toPage(contents, sel.getRangeAt(0).getBoundingClientRect());
      var bar = document.createElement('div'); bar.className = 'hlacts';
      function done() { try { contents.window.getSelection().removeAllRanges(); } catch (e) {} }
      bar.appendChild(btn('Đánh dấu', function () { addHl({ cfi: cfiRange, text: text, note: '', t: Date.now() }); done(); closeCard(); }));
      bar.appendChild(btn('Ghi chú', function () { var h = addHl({ cfi: cfiRange, text: text, note: '', t: Date.now() }); done(); editNote(h, rect); }));
      if (window.LUDO_GISCUS) bar.appendChild(btn('Bình luận công khai', function () { done(); closeCard(); openThread({ cfi: cfiRange, q: text.slice(0, 280) }); }));
      bar.appendChild(copyBtn(text, cfiRange));
      openCard(rect, bar, 'hlbar');
    });
    rendition.on('keyup', key);
    hls.forEach(drawHl);
    drawCom();
    var target = cfi || store('pos:' + slug) || undefined;
    // Ở chế độ cuộn dọc, epub.js có khi chỉ mở đầu chương: nhảy lại đúng vị trí sau khi trang dựng xong
    return rendition.display(target).then(function () {
      if (target && scrolled) setTimeout(function () { rendition.display(target); }, 350);
      var box = viewer.querySelector('.epub-container');
      if (box && scrolled) { var lastTop = 0; box.addEventListener('scroll', function () { if (box.scrollTop > lastTop + 24) quiet(true); lastTop = box.scrollTop; }, { passive: true }); }
    });
  }

  /* Vị trí đọc: phần trăm cả cuốn, thanh tiến độ, ước tính thời gian còn lại của chương (khoảng 1.000 ký tự mỗi phút) */
  function showPos() {
    var loc = lastLoc; if (!loc) return;
    var has = epub.locations.length() > 0, p = has ? epub.locations.percentageFromCfi(loc.start.cfi) : null;
    if (loc.atEnd && has) p = 1;
    var bits = [];
    if (p !== null) {
      var pct = Math.round(p * 100);
      bits.push(pct + '%'); store('pct:' + slug, pct);
      $('rprog').firstChild.style.width = (p * 100).toFixed(1) + '%';
    }
    var d = loc.start.displayed, n = chars[loc.start.index];
    if (d && d.total && n > 3000) {
      var left = scrolled ? null : n * (1 - Math.min(1, (loc.end && loc.end.displayed ? loc.end.displayed.page : d.page) / d.total));
      if (scrolled) { var box = viewer.querySelector('.epub-container'); if (box && box.scrollHeight > box.clientHeight) left = n * (1 - Math.min(1, (box.scrollTop + box.clientHeight) / box.scrollHeight)); }
      if (left !== null) { var m = Math.round(left / 1000); bits.push(m < 1 ? 'sắp hết chương' : 'còn khoảng ' + m + ' phút hết chương'); }
    }
    $('pos').textContent = bits.join(' · ');
  }

  /* Lật trang: trang mới trượt nhẹ vào theo hướng lật; thanh công cụ lặng đi để nhường chỗ cho chữ */
  function go(dir) {
    if (!rendition) return;
    closeCard();
    var p = dir > 0 ? rendition.next() : rendition.prev();
    quiet(true);
    if (scrolled || !p || !p.then) return;
    p.then(function () {
      var box = viewer.querySelector('.epub-container'); if (!box) return;
      LM.play(box, [{ opacity: 0.35, transform: 'translateX(' + (dir * 14) + 'px)' }, { opacity: 1, transform: 'none' }], { duration: 220, easing: LM.easeOut });
    });
  }
  // Chế độ tập trung: thanh trên và thanh dưới mờ hẳn đi (vẫn giữ chỗ để chữ không nhảy), chỉ còn vạch tiến độ
  function quiet(on) {
    if (on && (document.querySelector('.rside:not([hidden]), .rpop:not([hidden])') || (sheet && !sheet.hidden))) return;
    document.body.classList.toggle('quiet', !!on);
  }
  ['rbar', 'rnav'].forEach(function (id) {
    $(id).addEventListener('focusin', function () { quiet(false); });
    $(id).addEventListener('mouseenter', function () { quiet(false); });
  });

  /* Thẻ nổi dùng chung (chú thích, thanh đánh dấu, ghi chú): mỗi lúc chỉ một thẻ, bật ra bằng lò xo */
  var cardEl = null;
  function closeCard() {
    if (!cardEl) return false;
    var el = cardEl; cardEl = null;
    var a = LM.play(el, [{ opacity: 1 }, { opacity: 0 }], { duration: 120, easing: LM.easeOut });
    if (a) a.addEventListener('finish', function () { el.remove(); }); else el.remove();
    return true;
  }
  function openCard(rect, node, cls) {
    closeCard();
    var el = document.createElement('div'); el.className = 'rcard ' + (cls || ''); el.appendChild(node);
    document.body.appendChild(el); cardEl = el;
    var w = el.offsetWidth, h = el.offsetHeight, vw = window.innerWidth, vh = window.innerHeight;
    var x = Math.max(8, Math.min(vw - w - 8, rect.left + rect.width / 2 - w / 2));
    var below = rect.bottom + 8 + h < vh - 8, y = below ? rect.bottom + 8 : Math.max(8, rect.top - 8 - h);
    el.style.left = x + 'px'; el.style.top = y + 'px';
    el.style.transformOrigin = Math.round(rect.left + rect.width / 2 - x) + 'px ' + (below ? '0' : '100%');
    var sp = LM.spring(18, 0.7);
    LM.play(el, [{ opacity: 0, transform: 'scale(.92)' }, { opacity: 1, transform: 'none' }], { duration: sp.duration, easing: sp.easing });
    return el;
  }
  document.addEventListener('pointerdown', function (e) { if (cardEl && !cardEl.contains(e.target)) closeCard(); });
  function btn(label, fn, cls) {
    var b = document.createElement('button'); b.type = 'button'; b.textContent = label; if (cls) b.className = cls;
    b.addEventListener('click', fn); return b;
  }
  function copyText(text) {
    if (navigator.clipboard && navigator.clipboard.writeText) return navigator.clipboard.writeText(text);
    return new Promise(function (ok, no) {
      var t = document.createElement('textarea'); t.value = text; t.style.position = 'fixed'; t.style.opacity = '0';
      document.body.appendChild(t); t.select();
      try { document.execCommand('copy') ? ok() : no(); } catch (e) { no(e); } finally { t.remove(); }
    });
  }
  // Chép trích đoạn kèm tên sách và link mở đúng vị trí
  function copyBtn(text, cfi) {
    var b = btn('Chép kèm link', function () {
      copyText('“' + text + '”\n' + book.title + ', Ludo Lab: ' + linkFor(cfi)).then(function () {
        b.textContent = '✓ Đã chép';
        var sp = LM.spring(18, 0.6); LM.play(b, [{ transform: 'scale(.94)' }, { transform: 'none' }], { duration: sp.duration, easing: sp.easing });
        setTimeout(closeCard, 900);
      }, function () { b.textContent = 'Không chép được'; });
    });
    return b;
  }

  /* Đánh dấu và ghi chú: lưu trên máy người đọc (localStorage), theo từng cuốn */
  function drawHl(h) {
    try {
      rendition.annotations.highlight(h.cfi, {}, function () { openHl(h); }, 'ludo-hl', { fill: h.note ? '#ff751f' : '#fdb100', 'fill-opacity': '0.32', 'mix-blend-mode': 'normal' });
    } catch (e) {}
  }
  function addHl(h) {
    var old = hls.filter(function (x) { return x.cfi === h.cfi; })[0]; if (old) return old;
    hls.push(h); saveHls(); drawHl(h); listNotes(); return h;
  }
  function delHl(h) {
    hls = hls.filter(function (x) { return x !== h; }); saveHls();
    try { rendition.annotations.remove(h.cfi, 'highlight'); } catch (e) {}
    listNotes();
  }
  function rectOf(h) {
    try {
      var r = rendition.getRange(h.cfi), c = rendition.getContents()[0];
      if (r && c) return toPage(c, r.getBoundingClientRect());
    } catch (e) {}
    var v = viewer.getBoundingClientRect(); return { left: v.left + v.width / 2 - 1, right: v.left + v.width / 2 + 1, width: 2, top: v.top + 80, bottom: v.top + 82, height: 2 };
  }
  function openHl(h) {
    var box = document.createElement('div'); box.className = 'hlview';
    if (h.note) { var p = document.createElement('p'); p.textContent = h.note; box.appendChild(p); }
    var acts = document.createElement('div'); acts.className = 'hlacts';
    acts.appendChild(btn(h.note ? 'Sửa ghi chú' : 'Ghi chú', function () { editNote(h, rectOf(h)); }));
    acts.appendChild(copyBtn(h.text, h.cfi));
    acts.appendChild(btn('Xoá', function () { delHl(h); closeCard(); }));
    box.appendChild(acts);
    setTimeout(function () { openCard(rectOf(h), box, 'hlbar'); }, 0);
  }
  function editNote(h, rect) {
    var box = document.createElement('form'); box.className = 'hledit';
    var ta = document.createElement('textarea'); ta.rows = 4; ta.placeholder = 'Ghi chú của bạn'; ta.value = h.note || ''; ta.setAttribute('aria-label', 'Ghi chú');
    box.appendChild(ta);
    var acts = document.createElement('div'); acts.className = 'hlacts';
    var ok = btn('Lưu', function () {}, 'pri'); ok.type = 'submit'; acts.appendChild(ok);
    acts.appendChild(btn('Huỷ', closeCard));
    box.appendChild(acts);
    box.addEventListener('submit', function (e) {
      e.preventDefault(); h.note = ta.value.trim(); saveHls();
      try { rendition.annotations.remove(h.cfi, 'highlight'); } catch (er) {}
      drawHl(h); listNotes(); closeCard();
    });
    setTimeout(function () { openCard(rect, box, 'hlbar'); ta.focus(); }, 0);
  }

  /* Ngăn bên phải dùng chung cho Tìm trong sách và Ghi chú */
  var sideEl = null, sideFrom = null;
  function openSide(id, title, fill, from) {
    closeSide(true); quiet(false);
    var el = document.getElementById(id);
    if (!el) {
      el = document.createElement('aside'); el.id = id; el.className = 'rside'; el.setAttribute('role', 'dialog'); el.setAttribute('aria-label', title);
      el.innerHTML = '<div class="rshead"><h2></h2><button type="button" class="rsclose">Đóng</button></div><div class="rsbody"></div>';
      el.querySelector('h2').textContent = title;
      el.querySelector('.rsclose').addEventListener('click', function () { closeSide(); });
      document.body.appendChild(el); fill(el.querySelector('.rsbody'));
    }
    el.hidden = false; sideEl = el; sideFrom = from;
    var sp = LM.spring(15, 0.75);
    LM.play(el, [{ transform: 'translateX(100%)' }, { transform: 'none' }], { duration: sp.duration, easing: sp.easing });
    var f = el.querySelector('input, button'); if (f) f.focus();
    return el;
  }
  function closeSide(now) {
    var el = sideEl; if (!el) return;
    sideEl = null;
    if (now) { el.hidden = true; return; }
    var a = LM.play(el, [{ transform: 'none' }, { transform: 'translateX(100%)' }], { duration: 180, easing: LM.easeIn });
    var end = function () { el.hidden = true; el.style.transform = ''; if (sideFrom) sideFrom.focus(); };
    if (a) a.addEventListener('finish', end); else end();
  }
  function labelOf(href) { return tocMap[(href || '').split('#')[0]] || ''; }
  function jump(cfi) {
    if (window.innerWidth < 900) closeSide();
    rendition.display(cfi).then(function () { if (scrolled) setTimeout(function () { rendition.display(cfi); }, 300); });
  }

  /* Tìm trong sách: duyệt lần lượt từng chương, có thể dừng khi gõ từ khác */
  var findRun = 0, findMark = null;
  function clearMark() { if (findMark) { try { rendition.annotations.remove(findMark, 'highlight'); } catch (e) {} findMark = null; } }
  $('findbtn').addEventListener('click', function () {
    if (sideEl && sideEl.id === 'rfind') return closeSide();
    openSide('rfind', 'Tìm trong sách', function (body) {
      body.innerHTML = '<form class="rfform" role="search"><input type="search" placeholder="Từ hoặc cụm từ" aria-label="Tìm trong sách" autocomplete="off"><button type="submit">Tìm</button></form><p class="rfstat" role="status"></p><ol class="rflist"></ol>';
      var inp = body.querySelector('input'), stat = body.querySelector('.rfstat'), list = body.querySelector('.rflist');
      body.querySelector('form').addEventListener('submit', function (e) {
        e.preventDefault();
        var q = inp.value.trim(), run = ++findRun; list.innerHTML = ''; clearMark();
        if (q.length < 2) { stat.textContent = 'Gõ ít nhất 2 ký tự.'; return; }
        var items = epub.spine.spineItems.filter(function (it) { return it.linear !== false; }), i = 0, n = 0;
        stat.textContent = 'Đang tìm…';
        (function next() {
          if (run !== findRun) return;
          if (i >= items.length || n >= 300) { stat.textContent = n ? (n >= 300 ? 'Hơn 300 kết quả, hiện 300 kết quả đầu.' : n + ' kết quả.') : 'Không thấy “' + q + '” trong sách. Thử từ ngắn hơn hoặc kiểm tra dấu.'; return; }
          var it = items[i++];
          it.load(epub.load.bind(epub)).then(function () {
            var rs = []; try { rs = it.find(q) || []; } catch (er) {}
            try { it.unload(); } catch (er) {}
            if (run !== findRun) return;
            rs.slice(0, 300 - n).forEach(function (r) {
              n++;
              var li = document.createElement('li'), a = document.createElement('a'); a.href = linkFor(r.cfi);
              var ex = (r.excerpt || '').replace(/\s+/g, ' ').trim(), k = ex.toLowerCase().indexOf(q.toLowerCase());
              var lab = labelOf(it.href); if (lab) { var s = document.createElement('span'); s.textContent = lab; a.appendChild(s); }
              if (k >= 0) { a.appendChild(document.createTextNode(ex.slice(0, k))); var m = document.createElement('mark'); m.textContent = ex.slice(k, k + q.length); a.appendChild(m); a.appendChild(document.createTextNode(ex.slice(k + q.length))); }
              else a.appendChild(document.createTextNode(ex));
              a.addEventListener('click', function (e2) {
                e2.preventDefault(); clearMark(); jump(r.cfi);
                try { rendition.annotations.highlight(r.cfi, {}, null, 'ludo-find', { fill: '#2f6650', 'fill-opacity': '0.3', 'mix-blend-mode': 'normal' }); findMark = r.cfi; } catch (er) {}
              });
              li.appendChild(a); list.appendChild(li);
            });
            stat.textContent = 'Đang tìm… ' + n + ' kết quả';
            setTimeout(next, 0);
          }, function () { setTimeout(next, 0); });
        })();
      });
    }, $('findbtn'));
  });

  /* Ghi chú: danh sách các đoạn đã đánh dấu, xuất ra Markdown */
  function listNotes() {
    var el = document.getElementById('rnotes'); if (!el) return;
    var list = el.querySelector('.rnlist'), ex = el.querySelector('.rnexp');
    list.innerHTML = ''; ex.hidden = !hls.length;
    el.querySelector('.rfstat').textContent = hls.length ? hls.length + ' đoạn đã đánh dấu, lưu trên trình duyệt này.' : 'Chưa có gì. Bôi chọn một đoạn trong sách rồi bấm “Đánh dấu” hoặc “Ghi chú”.';
    hls.slice().sort(function (a, b) { try { return epub.locations.length() ? epub.locations.percentageFromCfi(a.cfi) - epub.locations.percentageFromCfi(b.cfi) : a.t - b.t; } catch (e) { return a.t - b.t; } }).forEach(function (h) {
      var li = document.createElement('li'), a = document.createElement('a'); a.href = linkFor(h.cfi);
      var q = document.createElement('q'); q.textContent = h.text.length > 220 ? h.text.slice(0, 220) + '…' : h.text; a.appendChild(q);
      if (h.note) { var p = document.createElement('p'); p.textContent = h.note; a.appendChild(p); }
      a.addEventListener('click', function (e) { e.preventDefault(); jump(h.cfi); });
      li.appendChild(a); li.appendChild(btn('Xoá', function () { delHl(h); }, 'rndel')); list.appendChild(li);
    });
  }
  $('notesbtn').addEventListener('click', function () {
    if (sideEl && sideEl.id === 'rnotes') return closeSide();
    openSide('rnotes', 'Đánh dấu và ghi chú', function (body) {
      body.innerHTML = '<p class="rfstat"></p><ol class="rnlist"></ol><button type="button" class="rnexp">Xuất ra Markdown</button>';
      body.querySelector('.rnexp').addEventListener('click', function () {
        var md = '# Ghi chú: ' + book.title + '\n\nNguồn: ' + location.origin + '/' + (book.page || '') + '\n';
        hls.forEach(function (h) { md += '\n> ' + h.text.replace(/\n/g, ' ') + '\n\n' + (h.note ? h.note + '\n\n' : '') + '[Mở trong sách](' + linkFor(h.cfi) + ')\n'; });
        var a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([md], { type: 'text/markdown' })); a.download = 'ghi-chu-' + slug + '.md';
        document.body.appendChild(a); a.click(); a.remove();
      });
    }, $('notesbtn'));
    listNotes();
  });

  /* Cộng đồng: đánh dấu và bình luận công khai, lưu trong GitHub Discussions của kho Ludo Lab.
     Mỗi đoạn được bình luận là một discussion (giscus tạo khi có bình luận đầu tiên). Danh sách cho mọi người đọc
     nằm ở notes/<slug>.json, do GitHub Actions dựng lại mỗi khi có bình luận mới (chậm khoảng hai phút);
     đoạn mình vừa bình luận được nhớ tạm trên máy để hiện ngay. Bật tắt bằng công tắc trong ngăn Cộng đồng. */
  var GC = window.LUDO_GISCUS, com = [], showCom = store('com') !== 'off', curThread = null, drawn = [];
  function pend() { try { return JSON.parse(store('compend:' + slug) || '[]').filter(function (x) { return Date.now() - x.at < 2 * 864e5; }); } catch (e) { return []; } }
  function mergeCom(list) {
    var seen = {}; list.forEach(function (x) { seen[x.cfi] = 1; });
    var mine = pend().filter(function (x) { return !seen[x.cfi]; });
    store('compend:' + slug, JSON.stringify(mine));
    com = list.concat(mine);
  }
  function clearCom() { drawn.forEach(function (c) { try { rendition.annotations.remove(c, 'underline'); } catch (e) {} }); drawn = []; }
  function drawCom() {
    if (!rendition) return;
    clearCom();
    if (!GC || !showCom) return;
    com.forEach(function (x) {
      try {
        rendition.annotations.underline(x.cfi, {}, function () { openThread(x); }, 'ludo-com', { stroke: '#2c4fa3', 'stroke-opacity': '0.9', 'stroke-width': '2', fill: '#2c4fa3', 'fill-opacity': '0.1' });
        drawn.push(x.cfi);
      } catch (e) {}
    });
  }
  function loadCom() {
    if (!GC) return;
    fetch('notes/' + encodeURIComponent(slug) + '.json?t=' + Math.floor(Date.now() / 60000)).then(function (r) { return r.ok ? r.json() : []; }).catch(function () { return []; })
      .then(function (list) { mergeCom(Array.isArray(list) ? list : []); drawCom(); listCom(); $('combtn').textContent = com.length ? 'Cộng đồng · ' + com.length : 'Cộng đồng'; });
  }
  function hash(t) { var h = 2166136261; for (var i = 0; i < t.length; i++) { h ^= t.charCodeAt(i); h = Math.imul(h, 16777619); } return (h >>> 0).toString(16); }
  function comPanel() {
    return openSide('rcom', 'Cộng đồng', function (body) {
      body.innerHTML = '<div class="rclist"><label class="rcsw"><input type="checkbox" role="switch"> <span>Hiện đánh dấu của cộng đồng trong sách</span></label>' +
        '<p class="rfstat"></p><ol class="rnlist"></ol>' +
        '<p class="rchelp">Để bình luận một đoạn: bôi chọn đoạn đó trong sách rồi bấm “Bình luận công khai”. Bạn cần đăng nhập bằng tài khoản GitHub (<a href="https://github.com/signup" target="_blank" rel="noopener">đăng ký miễn phí</a>). Bình luận lưu công khai trong mục Discussions của kho mã Ludo Lab; nội dung lạc đề, quảng cáo hoặc thiếu tôn trọng sẽ bị gỡ.</p></div>' +
        '<div class="rcthread" hidden><button type="button" class="rcback">Tất cả đánh dấu</button><blockquote></blockquote><p class="rcmeta"></p><div class="giscus"></div></div>';
      var sw = body.querySelector('input'); sw.checked = showCom;
      sw.addEventListener('change', function () { showCom = sw.checked; store('com', showCom ? 'on' : 'off'); drawCom(); });
      body.querySelector('.rcback').addEventListener('click', function () { showThread(null); });
    }, $('combtn'));
  }
  function listCom() {
    var el = document.getElementById('rcom'); if (!el) return;
    var list = el.querySelector('.rnlist'); list.innerHTML = '';
    el.querySelector('.rfstat').textContent = com.length ? com.length + ' đoạn có bình luận trong cuốn này.' : 'Chưa ai bình luận trong cuốn này. Bạn có thể là người đầu tiên.';
    com.forEach(function (x) {
      var li = document.createElement('li'), a = document.createElement('a'); a.href = linkFor(x.cfi);
      var q = document.createElement('q'); q.textContent = x.q || 'Đoạn được đánh dấu'; a.appendChild(q);
      if (x.c) { var p = document.createElement('p'); p.textContent = x.c; a.appendChild(p); }
      var m = document.createElement('span'); m.className = 'rcby'; m.textContent = (x.by ? x.by : 'bạn') + (x.r > 1 ? ' · ' + x.r + ' bình luận' : ''); a.appendChild(m);
      a.addEventListener('click', function (e) { e.preventDefault(); openThread(x, true); });
      li.appendChild(a); list.appendChild(li);
    });
  }
  function showThread(x) {
    var el = document.getElementById('rcom'); if (!el) return;
    el.querySelector('.rclist').hidden = !!x; el.querySelector('.rcthread').hidden = !x;
    if (!x) { curThread = null; try { sessionStorage.removeItem('ludo:thread'); } catch (e) {} }
  }
  function setMeta(name, content) {
    var m = document.querySelector('meta[name="' + name + '"]'); if (!m) { m = document.createElement('meta'); m.name = name; document.head.appendChild(m); }
    m.content = content;
  }
  function openThread(x, go) {
    if (!GC) return;
    var el = comPanel(); listCom(); showThread(x); curThread = x;
    try { sessionStorage.setItem('ludo:thread', JSON.stringify({ slug: slug, cfi: x.cfi, q: x.q, n: x.n || 0 })); } catch (e) {}
    if (go) rendition.display(x.cfi);
    var th = el.querySelector('.rcthread');
    th.querySelector('blockquote').textContent = x.q || '';
    var meta = th.querySelector('.rcmeta'); meta.textContent = '';
    if (x.n) { var g = document.createElement('a'); g.href = 'https://github.com/' + GC.repo + '/discussions/' + x.n; g.target = '_blank'; g.rel = 'noopener'; g.textContent = 'Mở trên GitHub (báo cáo nội dung xấu ở đó)'; meta.appendChild(g); }
    else meta.textContent = 'Chưa có bình luận nào cho đoạn này. Viết bình luận đầu tiên ở dưới.';
    // giscus đọc đoạn trích và link từ thẻ meta lúc nạp, nên mỗi lần mở một đoạn thì nạp lại
    setMeta('giscus:backlink', linkFor(x.cfi) + '&q=' + encodeURIComponent((x.q || '').slice(0, 280)));
    setMeta('description', x.q || '');
    var box = th.querySelector('.giscus'); box.innerHTML = '';
    var old = document.getElementById('giscus-js'); if (old) old.remove();
    var sc = document.createElement('script'); sc.id = 'giscus-js'; sc.src = 'https://giscus.app/client.js'; sc.async = true; sc.crossOrigin = 'anonymous';
    var d = { repo: GC.repo, 'repo-id': GC.repo_id, category: GC.category, 'category-id': GC.category_id,
      mapping: x.n ? 'number' : 'specific', term: x.n ? String(x.n) : 'Ghi chú · ' + book.title + ' · “' + (x.q || '').slice(0, 48) + '” · ' + hash(slug + x.cfi),
      strict: '1', 'reactions-enabled': '1', 'emit-metadata': '1', 'input-position': 'bottom', theme: theme === 'dark' ? 'dark' : 'light', lang: 'vi' };
    Object.keys(d).forEach(function (k) { sc.setAttribute('data-' + k, d[k]); });
    document.body.appendChild(sc);
  }
  // giscus báo về số bình luận của đoạn đang mở: đoạn mới có bình luận đầu tiên thì nhớ tạm và gạch chân ngay
  window.addEventListener('message', function (e) {
    if (e.origin !== 'https://giscus.app' || !curThread || !e.data || !e.data.giscus || !e.data.giscus.discussion) return;
    var d = e.data.giscus.discussion, x = curThread;
    if (!d.number || !(d.totalCommentCount > 0)) return;
    x.r = d.totalCommentCount + (d.totalReplyCount || 0);
    if (!x.n || com.indexOf(x) < 0) {
      x.n = d.number;
      if (!com.some(function (y) { return y.cfi === x.cfi; })) {
        var rec = { n: x.n, cfi: x.cfi, q: x.q, by: '', c: '', r: x.r, at: Date.now() };
        var p = pend(); p.push(rec); store('compend:' + slug, JSON.stringify(p)); com.push(rec);
        drawCom(); $('combtn').textContent = 'Cộng đồng · ' + com.length;
      }
    }
  });
  if (GC) $('combtn').addEventListener('click', function () {
    if (sideEl && sideEl.id === 'rcom') return closeSide();
    comPanel(); showThread(null); listCom();
  });

  /* Bảng chỉnh chữ: cỡ chữ, giãn dòng, độ rộng cột, phông, nền, cách lật */
  var pop = null;
  function seg(label, key, opts, get, set) {
    var row = document.createElement('div'); row.className = 'aarow';
    var l = document.createElement('span'); l.textContent = label; row.appendChild(l);
    var g = document.createElement('div'); g.className = 'aaseg'; g.setAttribute('role', 'group'); g.setAttribute('aria-label', label);
    opts.forEach(function (o) {
      var b = btn(o[1], function () { set(o[0]); Array.prototype.forEach.call(g.children, function (c) { c.setAttribute('aria-pressed', c === b); }); });
      b.setAttribute('aria-pressed', get() === o[0]); if (o[2]) b.className = o[2]; g.appendChild(b);
    });
    row.appendChild(g); return row;
  }
  function here() { var cur = rendition && rendition.currentLocation(); return (cur && cur.start && cur.start.cfi) || lastCfi; }
  function buildPop() {
    pop = document.createElement('div'); pop.className = 'rpop'; pop.id = 'aapop'; pop.hidden = true; pop.setAttribute('role', 'dialog'); pop.setAttribute('aria-label', 'Chỉnh chữ và nền');
    var row = document.createElement('div'); row.className = 'aarow';
    var l = document.createElement('span'); l.textContent = 'Cỡ chữ'; row.appendChild(l);
    var g = document.createElement('div'); g.className = 'aaseg';
    var val = document.createElement('output'); val.textContent = size + '%';
    function setSize(d) { size = Math.max(70, Math.min(180, size + d)); store('size', size); val.textContent = size + '%'; rendition.themes.fontSize(size + '%'); }
    var minus = btn('A−', function () { setSize(-10); }); minus.setAttribute('aria-label', 'Chữ nhỏ hơn');
    var plus = btn('A+', function () { setSize(10); }); plus.setAttribute('aria-label', 'Chữ lớn hơn');
    g.appendChild(minus); g.appendChild(val); g.appendChild(plus); row.appendChild(g); pop.appendChild(row);
    pop.appendChild(seg('Giãn dòng', 'lh', [['s', 'Sát'], ['m', 'Vừa'], ['l', 'Thoáng']], function () { return lh; }, function (v) { lh = v; store('lh', v); render(here()); }));
    pop.appendChild(seg('Độ rộng', 'width', [['s', 'Hẹp'], ['m', 'Vừa'], ['l', 'Rộng']], function () { return width; }, function (v) { width = v; store('width', v); render(here()); }));
    pop.appendChild(seg('Phông chữ', 'font', [['serif', 'Có chân', 'fserif'], ['sans', 'Không chân', 'fsans']], function () { return font; }, function (v) { font = v; store('font', v); render(here()); }));
    pop.appendChild(seg('Nền', 'theme', [['', 'Sáng', 'tl'], ['sepia', 'Giấy', 'ts'], ['dark', 'Tối', 'td']], function () { return theme; }, function (v) { theme = v; store('theme', v); applyTheme(); }));
    pop.appendChild(seg('Cách đọc', 'mode', [['page', 'Lật trang'], ['scroll', 'Cuộn dọc']], function () { return scrolled ? 'scroll' : 'page'; }, function (v) {
      var cfi = here(); scrolled = v === 'scroll'; store('mode', v); setMode(); render(cfi);
    }));
    var off = document.createElement('p'); off.className = 'aaoff'; off.id = 'aaoff'; off.textContent = offNote.t || ''; pop.appendChild(off);
    document.body.appendChild(pop);
  }
  function togglePop(open) {
    if (!pop) buildPop();
    if (open === undefined) open = pop.hidden;
    $('aabtn').setAttribute('aria-expanded', open);
    if (open) {
      quiet(false); pop.hidden = false;
      var r = $('aabtn').getBoundingClientRect();
      pop.style.top = (r.bottom + 8) + 'px'; pop.style.right = Math.max(8, window.innerWidth - r.right) + 'px';
      var sp = LM.spring(18, 0.7);
      LM.play(pop, [{ opacity: 0, transform: 'translateY(-6px) scale(.96)' }, { opacity: 1, transform: 'none' }], { duration: sp.duration, easing: sp.easing });
    } else if (!pop.hidden) {
      var a = LM.play(pop, [{ opacity: 1 }, { opacity: 0 }], { duration: 120, easing: LM.easeOut });
      var end = function () { pop.hidden = true; pop.style.opacity = ''; };
      if (a) a.addEventListener('finish', end); else end();
    }
  }
  $('aabtn').addEventListener('click', function () { togglePop(); });
  document.addEventListener('pointerdown', function (e) { if (pop && !pop.hidden && !pop.contains(e.target) && e.target !== $('aabtn')) togglePop(false); });
  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') return;
    if (closeCard()) return;
    if (pop && !pop.hidden) { togglePop(false); $('aabtn').focus(); return; }
    if (sideEl) { closeSide(); return; }
    quiet(false);
  });

  function key(e) {
    if (e.target && /^(input|textarea|select)$/i.test(e.target.tagName || '')) return;
    if (e.key === 'ArrowRight') go(1);
    if (e.key === 'ArrowLeft') go(-1);
  }
  document.addEventListener('keyup', key);

  var lastWheel = 0;
  function wheel(e) {
    if (scrolled || !rendition) return;
    var now = Date.now();
    if (now - lastWheel < 450 || Math.abs(e.deltaY) < 8) return;
    lastWheel = now;
    go(e.deltaY > 0 ? 1 : -1);
  }
  viewer.addEventListener('wheel', wheel, { passive: true });
  // Bấm vào khoảng trống hai bên ngoài trang sách cũng lật trang
  document.addEventListener('click', function (e) {
    if (scrolled || !rendition || e.target.closest('.rbar, .rnav, .rside, .rpop, .rcard, .tsheet, a, button, select, input, textarea')) return;
    var r = viewer.getBoundingClientRect();
    if (e.clientX < r.left) go(-1);
    else if (e.clientX > r.right) go(1);
  });

  function setMode() {
    $('prev').textContent = scrolled ? 'Chương trước' : 'Trang trước';
    $('next').textContent = scrolled ? 'Chương sau' : 'Trang sau';
  }

  function applyTheme() {
    document.body.classList.remove('dark', 'sepia', 'light');
    document.body.classList.add(theme || 'light');
    paint();
  }

  /* Đọc khi mất mạng: sw.js phục vụ trình đọc và file sách từ bộ nhớ đệm. Sách được lưu sau lần mở đầu tiên;
     khi file sách trên máy chủ đổi (kích thước khác), bản đã lưu bị bỏ để tải lại. */
  var CACHE = 'ludo-lab-reader-v1', canCache = 'caches' in window && 'serviceWorker' in navigator && (location.protocol === 'https:' || location.hostname === 'localhost');
  function offNote(t) { var el = document.getElementById('aaoff'); if (el) el.textContent = t; offNote.t = t; }
  function prep() {
    if (!canCache || !window.caches) return Promise.resolve();
    try { navigator.serviceWorker.register('sw.js').catch(function () {}); } catch (e) {}
    if (store('off:' + slug) === String(book.sz)) return Promise.resolve();
    return caches.open(CACHE).then(function (c) { return c.delete(file.path); }).catch(function () {});
  }
  function keep() {
    if (!canCache || !window.caches) return;
    caches.open(CACHE).then(function (c) {
      return c.match(file.path).then(function (hit) {
        if (hit) return true;
        if (!navigator.onLine) return false;
        return c.add(file.path).then(function () { store('off:' + slug, String(book.sz)); return true; });
      }).then(function (ok) {
        // Lần mở đầu tiên sw.js chưa kịp nắm trang: tự lưu trang trình đọc cùng CSS, JS, phông đã tải
        var list = [location.origin + location.pathname];
        try { performance.getEntriesByType('resource').forEach(function (r) { if (r.name.indexOf(location.origin) === 0 && /\/assets\/.*\.(js|css|woff2|ttf)(\?|$)/.test(r.name)) list.push(r.name); }); } catch (e) {}
        return Promise.all(list.map(function (u) { return c.match(u).then(function (h) { return h || c.add(u); }).catch(function () {}); })).then(function () { return ok; });
      });
    }).then(function (ok) { if (ok) offNote('Cuốn này đã lưu trên máy, đọc được khi mất mạng.'); }).catch(function () {});
  }

  prep().then(function () {
    epub = ePub(file.path, { openAs: 'epub' });
    return epub.ready;
  }).then(function () {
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
        var base = it.href.split('#')[0]; if (!tocMap[base]) tocMap[base] = it.label.trim();
        if (it.subitems && it.subitems.length) add(it.subitems, depth + 1);
      });
    })(nav.toc, 0);
    buildSheet(nav.toc);
    setMode(); applyTheme();
    var deep = params.get('cfi');
    render(deep || undefined).then(function () {
      if (deep) try { rendition.annotations.highlight(deep, {}, null, 'ludo-find', { fill: '#2f6650', 'fill-opacity': '0.3', 'mix-blend-mode': 'normal' }); findMark = deep; } catch (e) {}
    });
    // Bảng vị trí (để tính phần trăm) tốn thời gian với sách dài: lưu lại theo từng bản của file sách
    var lk = 'loc:' + slug + ':' + book.sz, saved = store(lk);
    if (saved) { try { epub.locations.load(saved); showPos(); } catch (e) { saved = null; } }
    if (!saved) epub.locations.generate(1200).then(function () { try { store(lk, epub.locations.save()); } catch (e) {} showPos(); });
    keep(); loadCom();
    // Quay về sau khi đăng nhập GitHub qua giscus: mở lại đúng đoạn đang bình luận dở
    try {
      var back = JSON.parse(sessionStorage.getItem('ludo:thread') || 'null');
      if (GC && back && back.slug === slug && params.get('giscus')) setTimeout(function () { openThread({ cfi: back.cfi, q: back.q, n: back.n || undefined }, true); }, 800);
    } catch (e) {}
  }).catch(function () {
    viewer.innerHTML = '<div class="rmsg"><p>Không mở được file EPUB này trên trình duyệt. Bạn có thể tải file về và đọc bằng ứng dụng đọc sách.</p></div>';
  });

  $('toc').addEventListener('change', function () { if (this.value) rendition.display(this.value); this.value = ''; });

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
        a.addEventListener('click', function (e) { e.preventDefault(); jump(it.href); closeSheet(); });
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
  $('prev').addEventListener('click', function () { go(-1); quiet(false); });
  $('next').addEventListener('click', function () { go(1); quiet(false); });
  var rz; window.addEventListener('resize', function () { clearTimeout(rz); rz = setTimeout(function () { applyWidth(); closeCard(); if (rendition) try { rendition.resize(); } catch (e) {} }, 250); });

})();
