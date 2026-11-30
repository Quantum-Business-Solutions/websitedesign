/* Questions search for quantum-loc-faq. Progressive only: without this file the search box stays hidden
   and every question is a native <details> that opens with the mouse or the keyboard. */
(function () {
  function norm(s) { return (s || '').toLowerCase().replace(/[^a-z0-9 ]+/g, ' ').replace(/\s+/g, ' ').trim(); }

  document.querySelectorAll('.loc-faq.is-accordion').forEach(function (root) {
    var box = root.querySelector('[data-loc-search]');
    var main = root.querySelector('[data-loc-faq]');
    if (!box || !main) return;
    var input = box.querySelector('input');
    var count = box.querySelector('[data-loc-count]');
    var none = main.querySelector('[data-loc-none]');
    var groups = Array.prototype.slice.call(main.querySelectorAll('[data-loc-group]'));
    var items = Array.prototype.slice.call(main.querySelectorAll('details')).map(function (d) {
      return { el: d, text: norm(d.textContent), wasOpen: d.open };
    });
    box.hidden = false;

    function say(n) {
      count.textContent = n + ' ' + (n === 1 ? count.getAttribute('data-one') : count.getAttribute('data-many'));
    }
    function apply() {
      var words = norm(input.value).split(' ').filter(Boolean);
      var shown = 0;
      items.forEach(function (it) {
        var hit = words.every(function (w) { return it.text.indexOf(w) !== -1; });
        it.el.hidden = !hit;
        if (hit) shown++;
        if (words.length) it.el.open = hit && shown <= 3;      // open the first matches so the answer is on screen
        else it.el.open = it.wasOpen;
      });
      groups.forEach(function (g) {
        var visible = Array.prototype.slice.call(g.querySelectorAll('details')).filter(function (d) { return !d.hidden; });
        g.hidden = !visible.length;
        g.querySelectorAll('details').forEach(function (d) { d.classList.remove('is-last'); });
        if (visible.length) visible[visible.length - 1].classList.add('is-last');
      });
      if (none) none.hidden = shown !== 0;
      say(shown);
    }
    input.addEventListener('input', apply);
    input.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && input.value) { input.value = ''; apply(); }
    });
    apply();
  });
})();
