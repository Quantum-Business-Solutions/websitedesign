/* Industries modules runtime. Progressive only: every section is complete without this file.
   Arms the scroll reveals when motion is allowed, and wires the market directory to its photograph. */
(function () {
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  if (!reduce && 'IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (x) {
        if (!x.isIntersecting) return;
        io.unobserve(x.target);
        x.target.classList.add('is-in');
      });
    }, { threshold: 0, rootMargin: '0px 0px -12% 0px' });
    [].slice.call(document.querySelectorAll('[data-ind-rv]')).forEach(function (el) {
      if (el.getBoundingClientRect().top < window.innerHeight * 0.88) return;   // already on screen: leave it drawn
      el.classList.add('ind-armed');
      io.observe(el);
      el.addEventListener('focusin', function () { el.classList.add('is-in'); });
    });
  }

  [].slice.call(document.querySelectorAll('[data-ind-map]')).forEach(function (root) {
    var rows = [].slice.call(root.querySelectorAll('.ind-map-row'));
    var figs = [].slice.call(root.querySelectorAll('.ind-map-fig'));
    function show(i) {
      rows.forEach(function (r, k) { r.classList.toggle('is-on', k === i); });
      figs.forEach(function (f, k) { f.classList.toggle('is-on', k === i); });
    }
    rows.forEach(function (r, i) {
      r.addEventListener('mouseenter', function () { show(i); });
      r.addEventListener('focusin', function () { show(i); });
    });
  });
})();
