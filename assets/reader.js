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
    viewer.innerHTML = '<div class="rmsg"><p>Đường dẫn này không trỏ tới cuốn sách nào đọc được trên Ludo Books.</p><p><a href="index.html">Quay lại kệ sách</a></p></div>';
    $('dl').hidden = true;
    return;
  }

  document.title = book.title + ' · Ludo Books';
  $('rt').textContent = book.title;
  $('back').href = 'sach/' + slug + '.html';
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
  var theme = store('theme') || '';
  var epub = ePub(file.path, { openAs: 'epub' });
  var rendition;

  var themes = {
    '': { body: { color: '#1b2433', background: '#f7f8f5' } },
    sepia: { body: { color: '#3b2f22', background: '#f1e7d3' } },
    dark: { body: { color: '#e3e5e8', background: '#1c1f24' }, a: { color: '#8fb0ff' } }
  };

  function render(cfi) {
    if (rendition) rendition.destroy();
    viewer.innerHTML = '';
    rendition = epub.renderTo(viewer, {
      width: '100%', height: '100%', spread: 'none',
      flow: scrolled ? 'scrolled-doc' : 'paginated', manager: scrolled ? 'continuous' : 'default'
    });
    Object.keys(themes).forEach(function (k) { rendition.themes.register(k || 'light', themes[k]); });
    rendition.themes.default({ body: { 'font-family': 'Literata, Georgia, serif', 'line-height': '1.65', padding: '0 4%' }, img: { 'max-width': '100%' } });
    rendition.themes.select(theme || 'light');
    rendition.themes.fontSize(size + '%');
    rendition.on('relocated', function (loc) {
      store('pos:' + slug, loc.start.cfi);
      var pct = epub.locations.length() ? Math.round(epub.locations.percentageFromCfi(loc.start.cfi) * 100) + '%' : '';
      $('pos').textContent = pct;
    });
    rendition.on('keyup', key);
    rendition.display(cfi || store('pos:' + slug) || undefined);
  }

  function key(e) {
    if (e.key === 'ArrowRight') rendition.next();
    if (e.key === 'ArrowLeft') rendition.prev();
  }
  document.addEventListener('keyup', key);

  function setMode() {
    $('mode').setAttribute('aria-pressed', scrolled);
    $('mode').textContent = scrolled ? 'Lật trang' : 'Cuộn dọc';
    $('prev').textContent = scrolled ? 'Chương trước' : 'Trang trước';
    $('next').textContent = scrolled ? 'Chương sau' : 'Trang sau';
  }

  function applyTheme() {
    document.body.classList.remove('dark', 'sepia');
    if (theme) document.body.classList.add(theme);
    $('theme').value = theme;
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
    epub.locations.generate(1200);
  }).catch(function () {
    viewer.innerHTML = '<div class="rmsg"><p>Không mở được file EPUB này trên trình duyệt. Bạn có thể tải file về và đọc bằng ứng dụng đọc sách.</p></div>';
  });

  $('toc').addEventListener('change', function () { if (this.value) rendition.display(this.value); });
  $('prev').addEventListener('click', function () { rendition.prev(); });
  $('next').addEventListener('click', function () { rendition.next(); });
  $('bigger').addEventListener('click', function () { size = Math.min(size + 10, 180); store('size', size); rendition.themes.fontSize(size + '%'); });
  $('smaller').addEventListener('click', function () { size = Math.max(size - 10, 70); store('size', size); rendition.themes.fontSize(size + '%'); });
  $('mode').addEventListener('click', function () {
    var cfi = rendition.currentLocation() && rendition.currentLocation().start && rendition.currentLocation().start.cfi;
    scrolled = !scrolled; store('mode', scrolled ? 'scroll' : 'page'); setMode(); render(cfi);
  });
  $('theme').addEventListener('change', function () { theme = this.value; store('theme', theme); applyTheme(); rendition.themes.select(theme || 'light'); });

  setMode();
  applyTheme();
  render();
})();
