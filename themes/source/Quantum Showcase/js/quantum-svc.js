/* Service page modules runtime. Progressive only: every section is complete without this file.
   Arms the reveal for figures below the fold, lets the services index photograph follow the row,
   and lets a visitor pick one path on the signal diagram. */
(function () {
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  if (!reduce && 'IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (x) {
        if (!x.isIntersecting) return;
        io.unobserve(x.target);
        x.target.classList.add('is-in');
      });
    }, { threshold: 0, rootMargin: '0px 0px -14% 0px' });
    [].slice.call(document.querySelectorAll('[data-svc-anim]')).forEach(function (el) {
      if (el.getBoundingClientRect().top < window.innerHeight * 0.86) return;   // already on screen: leave it drawn
      el.classList.add('svc-armed');
      io.observe(el);
      el.addEventListener('focusin', function () { if (!el.classList.contains('is-in')) { io.unobserve(el); el.classList.add('is-in'); } });
    });
  }

  document.querySelectorAll('[data-svc-index]').forEach(function (root) {
    var rows = root.querySelectorAll('a.svc-ix-row'), imgs = root.querySelectorAll('.svc-ix-frame img');
    var cap = root.querySelector('[data-svc-cap]'), capn = root.querySelector('[data-svc-capn]');
    function show(row) {
      var i = row.getAttribute('data-svc-i');
      imgs.forEach(function (im) { im.classList.toggle('is-on', im.getAttribute('data-svc-i') === i); });
      rows.forEach(function (r) { r.classList.toggle('is-on', r === row); });
      if (cap) cap.textContent = row.getAttribute('data-svc-name');
      if (capn) capn.textContent = ('0' + (parseInt(i, 10) + 1)).slice(-2);
    }
    rows.forEach(function (row) {
      row.addEventListener('mouseenter', function () { show(row); });
      row.addEventListener('focus', function () { show(row); });
    });
    if (rows.length) rows[0].classList.add('is-on');
  });

  document.querySelectorAll('[data-svc-signal]').forEach(function (root) {
    var picks = root.querySelectorAll('.svc-sg-pick');
    function pick(i) {
      picks.forEach(function (b) {
        var on = b.getAttribute('data-svc-o') === i;
        b.setAttribute('aria-pressed', on ? 'true' : 'false');
        b.parentNode.classList.toggle('is-on', on);
      });
      root.querySelectorAll('[data-svc-w]').forEach(function (p) {
        var on = p.getAttribute('data-svc-w') === i;
        p.classList.toggle('is-on', on);
        if (on) p.parentNode.appendChild(p);      // the chosen wire is drawn on top
      });
    }
    picks.forEach(function (b) {
      var i = b.getAttribute('data-svc-o');
      b.addEventListener('click', function () { pick(i); });
      b.addEventListener('mouseenter', function () { pick(i); });
      b.addEventListener('focus', function () { pick(i); });
    });
    if (picks.length) pick('0');
  });
})();
