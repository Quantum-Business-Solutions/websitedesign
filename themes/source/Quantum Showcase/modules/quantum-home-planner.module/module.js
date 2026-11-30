(function () {
  function init(panel) {
    var steps = panel.querySelectorAll('[data-step]');
    var back = panel.querySelector('[data-back]');
    var restart = panel.querySelector('[data-restart]');
    var track = panel.parentNode.querySelectorAll('.hm-pl-track li');
    var state = { step: 1, route: null, size: null, note: '', said: [] };

    function show(n, focus) {
      state.step = n;
      steps.forEach(function (s) { s.hidden = String(n) !== s.getAttribute('data-step'); });
      back.hidden = n === 1;
      restart.hidden = n !== 4;
      track.forEach(function (li, i) {
        li.classList.toggle('is-on', n !== 4 && i === n - 1);
        li.classList.toggle('is-done', n === 4 || i < n - 1);
      });
      if (focus) {
        var h = panel.querySelector('[data-step="' + n + '"]:not([hidden]) [data-result]:not([hidden]) .hm-pl-q') ||
                panel.querySelector('[data-step="' + n + '"] .hm-pl-q');
        if (h) h.focus({ preventScroll: true });
      }
    }

    function result() {
      var found = false;
      panel.querySelectorAll('[data-result]').forEach(function (r) {
        var on = r.getAttribute('data-result') === state.route;
        r.hidden = !on;
        if (!on) return;
        found = true;
        var large = r.querySelector('[data-large]');
        if (large) large.hidden = state.size !== 'l';
        var when = r.querySelector('[data-when]');
        if (when) { when.textContent = state.note; when.hidden = !state.note; }
        var sm = r.querySelector('[data-case="sm"]'), lg = r.querySelector('[data-case="l"]');
        if (lg) { lg.hidden = state.size !== 'l'; if (sm) sm.hidden = state.size === 'l'; }
        var said = r.querySelector('[data-said]');
        if (said) {
          said.textContent = '';
          state.said.forEach(function (t) { var li = document.createElement('li'); li.textContent = t; said.appendChild(li); });
        }
      });
      if (!found) { var first = panel.querySelector('[data-result]'); if (first) first.hidden = false; }
      show(4, true);
    }

    function label(el) { var s = el.querySelector('strong'); return (s ? s.textContent : el.textContent).trim(); }

    panel.addEventListener('click', function (e) {
      var opt = e.target.closest('.hm-pl-opt');
      if (opt && panel.contains(opt)) {
        if (opt.hasAttribute('data-route')) {
          e.preventDefault();
          state.route = opt.getAttribute('data-route'); state.said = [label(opt)]; show(2, true);
        } else if (opt.hasAttribute('data-size')) {
          state.size = opt.getAttribute('data-size'); state.said = [state.said[0], label(opt)]; show(3, true);
        } else if (opt.hasAttribute('data-time')) {
          state.note = opt.getAttribute('data-note') || ''; state.said = [state.said[0], state.said[1], label(opt)]; result();
        }
        return;
      }
      if (e.target.closest('[data-back]')) { show(Math.max(1, state.step - 1), true); return; }
      if (e.target.closest('[data-restart]')) { state.route = state.size = null; state.note = ''; state.said = []; show(1, true); return; }
      var pre = e.target.closest('[data-prefill]');
      if (pre) {
        // carry the three answers into the contact form's message box, when that form is on this page
        var id = (pre.getAttribute('href') || '').replace(/^.*#/, '');
        var target = id && document.getElementById(id);
        var box = target && target.querySelector('textarea');
        if (box && !box.value) {
          var team = panel.querySelector('[data-result]:not([hidden]) .hm-pl-team');
          box.value = (team ? team.textContent.trim() + '. ' : '') + state.said.join('. ') + '.';
          box.dispatchEvent(new Event('input', { bubbles: true }));
          box.dispatchEvent(new Event('change', { bubbles: true }));
        }
      }
    });
    show(1, false);
  }
  function boot() { document.querySelectorAll('[data-hm-planner]').forEach(init); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot); else boot();
})();
