/* Hiệu ứng dùng trên mọi trang. Cần assets/motion.js nạp trước. */
(function () {
  /* CopyFeedback: nút "Sao chép trích dẫn" đổi biểu tượng thành dấu tích và hiện "Đã chép" trong khoảng 1,5 giây */
  Array.prototype.forEach.call(document.querySelectorAll('.cite'), function (b) {
    var i1 = b.querySelector('.i1'), i2 = b.querySelector('.i2'), tip = b.querySelector('.tip'), busy = 0;
    function copy(text) {
      if (navigator.clipboard && navigator.clipboard.writeText) return navigator.clipboard.writeText(text);
      return new Promise(function (ok, no) {
        var t = document.createElement('textarea'); t.value = text; t.style.position = 'fixed'; t.style.opacity = '0';
        document.body.appendChild(t); t.select();
        try { document.execCommand('copy') ? ok() : no(); } catch (e) { no(e); } finally { t.remove(); }
      });
    }
    b.addEventListener('click', function () {
      copy(b.dataset.cite).then(function () {
        clearTimeout(busy);
        tip.textContent = 'Đã chép';
        var sp = LM.spring(18, 0.6);
        LM.play(b, [{ transform: 'scale(.96)' }, { transform: 'scale(1)' }], { duration: sp.duration, easing: sp.easing });
        LM.play(i1, [{ opacity: 1, transform: 'scale(1)' }, { opacity: 0, transform: 'scale(.6)' }], { duration: 150, easing: LM.easeIn });
        LM.play(i2, [{ opacity: 0, transform: 'scale(.3)' }, { opacity: 1, transform: 'scale(1)' }], { duration: 260, delay: 40, easing: LM.easeBack });
        tip.hidden = false;
        LM.play(tip, [{ opacity: 0, transform: 'translate(-50%, 4px) scale(.9)' }, { opacity: 1, transform: 'translate(-50%, 0) scale(1)' }], { duration: 280, delay: 60, easing: LM.easeBack });
        busy = setTimeout(function () {
          LM.play(tip, [{ opacity: 1 }, { opacity: 0 }], { duration: 200, easing: LM.easeOut });
          LM.play(i2, [{ opacity: 1 }, { opacity: 0 }], { duration: 150 });
          LM.play(i1, [{ opacity: 0, transform: 'scale(.6)' }, { opacity: 1, transform: 'scale(1)' }], { duration: 220, easing: LM.easeOut });
          setTimeout(function () { tip.textContent = ''; }, 220);
        }, 1500);
      }, function () {
        tip.textContent = 'Không chép được, hãy chọn chữ để chép';
      });
    });
  });

  /* PressDown: nhấn nút thì lún nhẹ, thả ra thì bật lại theo lò xo */
  var press = '.btn, .acts a, .snav a, .ereset';
  document.addEventListener('pointerdown', function (ev) {
    var el = ev.target.closest && ev.target.closest(press); if (!el) return;
    LM.play(el, [{ transform: 'scale(1)' }, { transform: 'scale(.96)' }], { duration: 90, easing: LM.easeOut });
    function up() {
      el.removeEventListener('pointerup', up); el.removeEventListener('pointerleave', up); el.removeEventListener('pointercancel', up);
      var sp = LM.spring(20, 0.55);
      LM.play(el, [{ transform: 'scale(.96)' }, { transform: 'scale(1)' }], { duration: sp.duration, easing: sp.easing });
    }
    el.addEventListener('pointerup', up); el.addEventListener('pointerleave', up); el.addEventListener('pointercancel', up);
  });
  /* LoadSuccess: bấm tải thì mũi tên tải xuống đổi thành dấu tích trong khoảng 1,5 giây */
  document.addEventListener('click', function (ev) {
    var a = ev.target.closest && ev.target.closest('a.dl'); if (!a) return;
    var i1 = a.querySelector('.i1'), i2 = a.querySelector('.i2'); if (!i1 || !i2 || a.dataset.busy) return;
    a.dataset.busy = '1';
    LM.play(i1, [{ opacity: 1, transform: 'translateY(0)' }, { opacity: 0, transform: 'translateY(5px)' }], { duration: 160, easing: LM.easeIn });
    LM.play(i2, [{ opacity: 0, transform: 'scale(.3)' }, { opacity: 1, transform: 'scale(1)' }], { duration: 260, delay: 80, easing: LM.easeBack });
    setTimeout(function () {
      LM.play(i2, [{ opacity: 1 }, { opacity: 0 }], { duration: 150 });
      LM.play(i1, [{ opacity: 0, transform: 'translateY(-5px)' }, { opacity: 1, transform: 'translateY(0)' }], { duration: 240, easing: LM.easeOut });
      delete a.dataset.busy;
    }, 1500);
  });

  /* Đọc tiếp: trình đọc lưu phần trăm đã đọc của từng cuốn trên máy; nút "Đọc ngay" đổi thành "Đọc tiếp" kèm vạch tiến độ */
  Array.prototype.forEach.call(document.querySelectorAll('a[href*="doc?b="], a[href*="doc.html?b="]'), function (a) {
    var m = /[?&]b=([^&#]+)/.exec(a.getAttribute('href')); if (!m) return;
    var pct = 0; try { pct = parseInt(localStorage.getItem('ludo-books:pct:' + decodeURIComponent(m[1])) || '0', 10); } catch (e) {}
    if (!(pct > 0 && pct < 100)) return;
    if (!/Đọc ngay/.test(a.textContent)) return;
    a.textContent = a.classList.contains('btn') ? 'Đọc tiếp từ ' + pct + '%' : 'Đọc tiếp · ' + pct + '%';
    a.classList.add('resume');
    var bar = document.createElement('i'); bar.className = 'rp'; bar.setAttribute('aria-hidden', 'true'); a.appendChild(bar);
    requestAnimationFrame(function () { bar.style.transform = 'scaleX(' + pct / 100 + ')'; });
  });

  /* Ảnh của game: bấm để xem lớn ngay trên trang; bấm lần nữa hoặc Esc để đóng */
  document.addEventListener('click', function (ev) {
    var a = ev.target.closest && ev.target.closest('a.gs'); if (!a || ev.metaKey || ev.ctrlKey) return;
    ev.preventDefault();
    var box = document.createElement('div'); box.className = 'glb'; box.setAttribute('role', 'dialog'); box.setAttribute('aria-label', 'Ảnh phóng to');
    var img = document.createElement('img'); img.referrerPolicy = 'no-referrer'; img.alt = ''; img.src = a.dataset.img || a.href;
    var x = document.createElement('button'); x.type = 'button'; x.textContent = 'Đóng';
    box.appendChild(img); box.appendChild(x); document.body.appendChild(box); x.focus();
    var sp = LM.spring(16, 0.75);
    LM.play(box, [{ opacity: 0 }, { opacity: 1 }], { duration: 160, easing: LM.easeOut });
    LM.play(img, [{ transform: 'scale(.94)' }, { transform: 'none' }], { duration: sp.duration, easing: sp.easing });
    function close() { document.removeEventListener('keydown', key); box.remove(); a.focus(); }
    function key(e) { if (e.key === 'Escape') close(); }
    box.addEventListener('click', close); document.addEventListener('keydown', key);
  });
})();
