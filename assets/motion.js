/* Chuyển động dùng chung cho Ludo Lab, theo thông số của UI Motion Kit:
   lò xo cho theo tần số góc ω₀ (rad/s) và hệ số tắt dần ζ, chuyển thành easing CSS linear() để dùng với Web Animations.
   Khi hệ điều hành bật giảm chuyển động, mọi hiệu ứng nhảy thẳng tới trạng thái cuối. */
(function () {
  var reduced = function () { return window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches; };
  var cache = {};
  function spring(omega, zeta) {
    var key = omega + '/' + zeta;
    if (cache[key]) return cache[key];
    // nghiệm của x'' + 2ζω x' + ω² x = 0, đi từ 0 tới 1; dừng khi đã nằm trong 0,1% quanh đích
    var x = 0, v = 0, dt = 1 / 240, t = 0, pts = [], settle = 0;
    while (t < 4) {
      var a = omega * omega * (1 - x) - 2 * zeta * omega * v;
      v += a * dt; x += v * dt; t += dt;
      pts.push(x);
      settle = Math.abs(1 - x) < 0.001 && Math.abs(v) < 0.01 ? settle + dt : 0;
      if (settle > 0.05) break;
    }
    var n = 48, out = [];
    for (var i = 0; i <= n; i++) out.push(+pts[Math.min(pts.length - 1, Math.round(i / n * (pts.length - 1)))].toFixed(4));
    out[n] = 1;
    var supports = window.CSS && CSS.supports && CSS.supports('transition-timing-function', 'linear(0, 1)');
    return (cache[key] = { duration: Math.round(t * 1000), easing: supports ? 'linear(' + out.join(', ') + ')' : 'cubic-bezier(.2,.7,.2,1)' });
  }
  function play(el, frames, opts) {
    if (!el.animate || reduced()) {
      var last = frames[frames.length - 1];
      for (var k in last) if (k !== 'offset') el.style[k] = last[k];
      return null;
    }
    var a = el.animate(frames, Object.assign({ fill: 'forwards' }, opts));
    a.onfinish = function () {
      var last = frames[frames.length - 1];
      for (var k in last) if (k !== 'offset') el.style[k] = last[k];
      try { a.cancel(); } catch (e) {}
    };
    return a;
  }
  var easeOut = 'cubic-bezier(.22,1,.36,1)', easeBack = 'cubic-bezier(.34,1.56,.64,1)', easeIn = 'cubic-bezier(.55,0,1,.45)';
  window.LM = { spring: spring, play: play, reduced: reduced, easeOut: easeOut, easeBack: easeBack, easeIn: easeIn };
})();
