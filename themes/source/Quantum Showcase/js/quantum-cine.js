/* Cinematic home page (quantum-cine-* modules). No libraries. Everything here is an enhancement:
   the page reads completely without it, and with reduced motion nothing moves. */
(function () {
  if (window.__ciInit) return; window.__ciInit = true;
  var doc = document, root = doc.documentElement;
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var hasIO = 'IntersectionObserver' in window;
  function all(sel, ctx) { return Array.prototype.slice.call((ctx || doc).querySelectorAll(sel)); }
  function clamp(v, a, b) { return v < a ? a : v > b ? b : v; }
  function pad(n) { return (n < 10 ? '0' : '') + n; }

  function start() {
    if (!doc.querySelector('.ci')) return;
    root.classList.add('ci-js');
    measureHeader();
    all('[data-ci-words]').forEach(splitWords);
    reveal();
    all('.ci-hero').forEach(hero);
    all('.ci-un').forEach(units);
    var reels = all('.ci-reel').map(reel);
    var drifts = reduce ? [] : all('.ci-frame[data-ci-drift]').map(drift);
    var ticking = false;
    function frame() { ticking = false; reels.forEach(function (r) { r.scroll(); }); drifts.forEach(function (d) { d(); }); }
    function onScroll() { if (!ticking) { ticking = true; window.requestAnimationFrame(frame); } }
    window.addEventListener('scroll', onScroll, { passive: true });
    var rt;
    function relayout() { measureHeader(); all('[data-ci-words].is-split').forEach(lines); reels.forEach(function (r) { r.layout(); }); frame(); }
    window.addEventListener('resize', function () { clearTimeout(rt); rt = setTimeout(relayout, 150); });
    window.addEventListener('load', relayout);
    if (doc.fonts && doc.fonts.ready) doc.fonts.ready.then(relayout);
    relayout();
  }

  /* the hero fills the screen under the site header; pinned pieces sit under it only if it really stays on screen */
  function measureHeader() {
    var h = doc.querySelector('.q-header') || doc.querySelector('header');
    var flow = 0, stick = 0;
    if (h) {
      var pos = window.getComputedStyle(h).position, hh = Math.round(h.getBoundingClientRect().height);
      if (pos === 'fixed') stick = hh;
      else { flow = hh; if (pos === 'sticky' && h.parentElement && h.parentElement.offsetHeight > hh + 1) stick = hh; }
    }
    root.style.setProperty('--ci-header', flow + 'px');
    root.style.setProperty('--ci-stick', stick + 'px');
  }

  /* headline words, each in a mask, so a heading can rise line by line */
  function splitWords(el) {
    if (reduce) { el.classList.add('is-split'); return; }
    (function walk(node) {
      Array.prototype.slice.call(node.childNodes).forEach(function (n) {
        if (n.nodeType === 3) {
          var parts = n.nodeValue.split(/(\s+)/), frag = doc.createDocumentFragment();
          parts.forEach(function (p) {
            if (!p) return;
            if (/^\s+$/.test(p)) { frag.appendChild(doc.createTextNode(' ')); return; }
            var w = doc.createElement('span'); w.className = 'ci-w';
            var i = doc.createElement('span'); i.textContent = p; w.appendChild(i); frag.appendChild(w);
          });
          node.replaceChild(frag, n);
        } else if (n.nodeType === 1 && !n.classList.contains('ci-w')) walk(n);
      });
    })(el);
    lines(el);
    el.classList.add('is-split');
  }
  function lines(el) {
    var top = null, line = -1;
    all('.ci-w', el).forEach(function (w) {
      var t = w.offsetTop;
      if (top === null || Math.abs(t - top) > 4) { line++; top = t; }
      w.firstChild.style.setProperty('--ci-l', line);
    });
  }

  function reveal() {
    var els = all('[data-ci],[data-ci-words],[data-ci-count]');
    function show(el) {
      el.classList.add('is-in');
      if (el.hasAttribute('data-ci-count')) count(el);
    }
    if (!hasIO || reduce) { els.forEach(function (el) { el.classList.add('is-in'); if (el.hasAttribute('data-ci-count')) dress(el); }); return; }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { if (e.isIntersecting) { io.unobserve(e.target); show(e.target); } });
    }, { rootMargin: '0px 0px -12% 0px', threshold: 0.05 });
    els.forEach(function (el) { io.observe(el); });
  }

  /* numbers that settle: each run of digits counts up to its value, once */
  function tokens(el) {
    var raw = el.getAttribute('data-ci-count') || el.textContent;
    return raw.trim().split(/(\d+)/).filter(function (s) { return s !== ''; });
  }
  function dress(el, values) {
    var t = tokens(el), k = 0, html = '';
    t.forEach(function (s) {
      if (/^\d+$/.test(s)) { html += values ? values[k] : s; k++; }
      else if (s === '/') html += '<span class="is-sep">/</span>';
      else html += '<small>' + s.replace(/</g, '&lt;') + '</small>';
    });
    el.innerHTML = html;
  }
  function count(el) {
    if (!el.getAttribute('data-ci-count')) el.setAttribute('data-ci-count', el.textContent.trim());
    el.setAttribute('aria-label', el.getAttribute('data-ci-count'));
    var nums = tokens(el).filter(function (s) { return /^\d+$/.test(s); });
    var from = nums.map(function (s) { var n = +s; return n > 1000 ? n - 31 : 0; });
    var t0 = null, dur = 1700;
    function step(ts) {
      if (t0 === null) t0 = ts;
      var p = clamp((ts - t0) / dur, 0, 1), e = 1 - Math.pow(1 - p, 4);
      dress(el, nums.map(function (s, i) { return Math.round(from[i] + (+s - from[i]) * e); }));
      if (p < 1) window.requestAnimationFrame(step);
    }
    window.requestAnimationFrame(step);
  }

  /* hero: a slow cross-dissolve between photographs, each drifting slightly larger while it holds */
  function hero(el) {
    var slides = all('.ci-hero-slide', el), cap = el.querySelector('.ci-hero-cap'), now = el.querySelector('.ci-hero-count b'), prog = el.querySelector('.ci-hero-prog');
    if (slides.length < 2 || reduce) return;
    var i = 0, hold = 6500, timer = null, seen = true;
    el.style.setProperty('--ci-hold', hold + 'ms');
    function run() { if (prog) { prog.classList.remove('is-run'); void prog.offsetWidth; prog.classList.add('is-run'); } }
    function go() {
      var next = (i + 1) % slides.length, old = slides[i];
      var img = slides[next].querySelector('img');
      if (img && !img.complete) { timer = setTimeout(go, 600); return; }      /* never dissolve to a photograph that has not arrived */
      slides[next].classList.add('is-on');
      old.classList.remove('is-on');
      i = next;
      if (now) now.textContent = pad(i + 1);
      if (cap) { cap.classList.add('is-out'); setTimeout(function () { cap.textContent = slides[i].getAttribute('data-cap') || ''; cap.classList.remove('is-out'); }, 600); }
      run(); warm();
      timer = setTimeout(go, hold);
    }
    function play() { if (!timer && seen && !doc.hidden) { run(); warm(); timer = setTimeout(go, hold); } }
    function stop() { clearTimeout(timer); timer = null; }
    function warm() { var im = slides[(i + 1) % slides.length].querySelector('img'); if (im) im.loading = 'eager'; }   /* fetch the next photograph while this one holds */
    if (hasIO) new IntersectionObserver(function (es) { seen = es[0].isIntersecting; if (seen) play(); else stop(); }, { threshold: 0.1 }).observe(el);
    doc.addEventListener('visibilitychange', function () { if (doc.hidden) stop(); else play(); });
    play();
  }

  /* the three business units: one frame holds, its photograph changes with the chapter in view */
  function units(el) {
    var shots = all('.ci-un-shot', el), items = all('.ci-un-item', el), tick = el.querySelector('.ci-un-tick b');
    if (!hasIO || !shots.length) return;
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (!e.isIntersecting) return;
        var n = items.indexOf(e.target);
        shots.forEach(function (s, k) { s.classList.toggle('is-on', k === n); });
        if (tick) tick.textContent = pad(n + 1);
      });
    }, { rootMargin: '-48% 0px -48% 0px', threshold: 0 });
    items.forEach(function (it) { io.observe(it); });
  }

  /* the project reel: on a wide screen the section pins and the page's own scroll moves the reel sideways */
  function reel(el) {
    var pin = el.querySelector('.ci-reel-pin'), view = el.querySelector('.ci-reel-view'), track = el.querySelector('.ci-reel-track');
    var items = all('.ci-reel-item', el), now = el.querySelector('.ci-reel-count b'), bar = el.querySelector('.ci-reel-prog i');
    var mq = window.matchMedia('(min-width: 1101px) and (min-height: 600px) and (hover: hover) and (pointer: fine)');
    var pinned = false, max = 0, last = -1;
    function mark(p, idx) {
      if (bar) bar.style.transform = 'scaleX(' + (1 / items.length + p * (1 - 1 / items.length)).toFixed(4) + ')';
      if (now && idx !== last) { last = idx; now.textContent = pad(idx + 1); }
    }
    function layout() {
      var want = mq.matches && !reduce && items.length > 1;
      if (want) {
        el.classList.add('is-pinned');
        max = Math.max(0, track.scrollWidth - doc.documentElement.clientWidth);
        el.style.height = Math.round(pin.offsetHeight + max) + 'px';
        view.scrollLeft = 0;
      } else {
        el.classList.remove('is-pinned'); el.style.height = ''; track.style.transform = '';
      }
      pinned = want;
    }
    function scroll() {
      if (!pinned) return;
      var top = parseFloat(window.getComputedStyle(pin).top) || 0;
      var p = max ? clamp((top - el.getBoundingClientRect().top) / max, 0, 1) : 0;
      track.style.transform = 'translate3d(' + (-p * max).toFixed(1) + 'px,0,0)';
      mark(p, Math.round(p * (items.length - 1)));
    }
    view.addEventListener('scroll', function () {
      if (pinned) return;
      var m = view.scrollWidth - view.clientWidth, p = m ? clamp(view.scrollLeft / m, 0, 1) : 0;
      mark(p, Math.round(p * (items.length - 1)));
    }, { passive: true });
    /* keyboard: a focused card is brought into view */
    items.forEach(function (it, k) {
      it.addEventListener('focusin', function () {
        if (!pinned || !max) return;
        var y = el.getBoundingClientRect().top + window.pageYOffset - (parseFloat(window.getComputedStyle(pin).top) || 0) + max * k / (items.length - 1);
        window.scrollTo(0, y);
      });
    });
    if (mq.addEventListener) mq.addEventListener('change', function () { layout(); scroll(); });
    mark(0, 0);
    return { layout: layout, scroll: scroll };
  }

  /* a large photograph drifts a few percent inside its frame as it crosses the screen */
  function drift(frame) {
    var img = frame.querySelector('img'), on = !hasIO;
    if (hasIO) new IntersectionObserver(function (es) { on = es[0].isIntersecting; }, { rootMargin: '10% 0px 10% 0px' }).observe(frame);
    return function () {
      if (!on || !img) return;
      var r = frame.getBoundingClientRect(), vh = window.innerHeight;
      var p = clamp((r.top + r.height / 2 - vh / 2) / (vh / 2 + r.height / 2), -1, 1);
      img.style.transform = 'translate3d(0,' + (p * -5.5).toFixed(2) + '%,0)';
    };
  }

  if (doc.readyState === 'loading') doc.addEventListener('DOMContentLoaded', start); else start();
})();
