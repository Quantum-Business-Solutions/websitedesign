/* Graphics modules runtime. Progressive only: every graphic is complete without this file.
   Arms the draw-on for graphics below the fold, settles the numbers, and links map pins to the office list. */
(function () {
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var canWatch = 'IntersectionObserver' in window;

  function measure(root) {
    root.querySelectorAll('.gfx-w,.gfx-d,.gfx-mp-land,.gfx-mp-leader').forEach(function (el) {
      var len = 0;
      try {
        // percent-length lines report an unreliable getTotalLength, so a horizontal line takes its svg's width
        if (el.tagName.toLowerCase() === 'line') len = el.ownerSVGElement.getBoundingClientRect().width;
        else len = el.getTotalLength();
      } catch (e) {}
      if (len) el.style.setProperty('--len', Math.ceil(len) + 8);
    });
  }
  function settle(el) {
    var m = /^(\D*)(\d+)(.*)$/.exec(el.getAttribute('data-gfx-count') || '');
    if (!m) return;
    var target = parseInt(m[2], 10), digits = m[2].length;
    var from = target > 999 ? target - 24 : 0, t0 = null, dur = 1100;
    var num = el.firstChild;
    function frame(t) {
      if (t0 === null) t0 = t;
      var p = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - p, 4);
      var v = String(Math.round(from + (target - from) * e));
      while (v.length < digits) v = '0' + v;
      num.nodeValue = m[1] + v;
      if (p < 1) requestAnimationFrame(frame); else num.nodeValue = m[1] + m[2];
    }
    requestAnimationFrame(frame);
  }

  if (!reduce && canWatch) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (x) {
        if (!x.isIntersecting) return;
        var el = x.target; io.unobserve(el);
        el.classList.add('is-in');
        el.querySelectorAll('[data-gfx-count]').forEach(settle);
        setTimeout(function () { el.classList.add('gfx-done'); }, 5000);
      });
    }, { threshold: 0, rootMargin: '0px 0px -18% 0px' });
    var armed = [].slice.call(document.querySelectorAll('[data-gfx-anim]'));
    armed.forEach(function (el) {
      measure(el);
      el.classList.add('gfx-armed');
      io.observe(el);
      // keyboard focus landing inside a graphic that has not drawn yet shows it at once
      el.addEventListener('focusin', function () { if (!el.classList.contains('is-in')) { io.unobserve(el); el.classList.remove('gfx-armed'); el.classList.add('is-in'); } });
    });
    window.addEventListener('resize', function () {
      armed.forEach(function (el) { if (!el.classList.contains('is-in')) measure(el); });
    });
  }

  document.querySelectorAll('.gfx-mp').forEach(function (root) {
    function hot(i, on) {
      root.querySelectorAll('[data-gfx-office="' + i + '"]').forEach(function (n) { n.classList.toggle('is-hot', on); });
    }
    root.querySelectorAll('.gfx-mp-rail a[data-gfx-office]').forEach(function (a) {
      var i = a.getAttribute('data-gfx-office');
      a.addEventListener('mouseenter', function () { hot(i, true); });
      a.addEventListener('mouseleave', function () { hot(i, false); });
      a.addEventListener('focus', function () { hot(i, true); });
      a.addEventListener('blur', function () { hot(i, false); });
    });
    root.querySelectorAll('a.gfx-mp-pin[data-gfx-office]').forEach(function (a) {
      var i = a.getAttribute('data-gfx-office');
      function rail(on) { root.querySelectorAll('.gfx-mp-rail a[data-gfx-office="' + i + '"]').forEach(function (n) { n.classList.toggle('is-hot', on); }); }
      a.addEventListener('mouseenter', function () { rail(true); });
      a.addEventListener('mouseleave', function () { rail(false); });
    });
  });
})();
