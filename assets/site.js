(function () {
  var d = document, langs = d.querySelector('.langs');

  // Language menu: keeps the page, the chosen line of work and the choice itself.
  d.addEventListener('click', function (e) {
    var a = e.target.closest('a[data-lang]');
    if (a) {
      try { localStorage.lang = a.dataset.lang; } catch (x) {}
      a.href = a.getAttribute('href').split('#')[0] + location.hash;
    }
    if (langs && langs.open && !e.target.closest('.langs')) langs.open = false;
  });
  d.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && langs && langs.open) { langs.open = false; langs.firstChild.focus(); }
  });

  // Two lines of work: #marketing or #systems shows one line, so each link can be sent on its own.
  var tabs = [].slice.call(d.querySelectorAll('[data-track]')), items = d.querySelectorAll('[data-t]');
  function track() {
    var on = tabs.filter(function (t) { return t.hash === location.hash; })[0] || tabs[0], t = on.dataset.track;
    tabs.forEach(function (x) { x.setAttribute('role', 'button'); x.setAttribute('aria-pressed', x === on); });
    items.forEach(function (x) { x.hidden = !!t && x.dataset.t.indexOf(t) < 0; });
  }
  if (tabs.length) {
    tabs.forEach(function (t) {
      t.addEventListener('click', function (e) {
        e.preventDefault();
        history.replaceState(null, '', t.hash);
        var bar = d.querySelector('.track'), keep = bar.getBoundingClientRect().top;
        track();
        var next = bar.nextElementSibling, stuck = next.getBoundingClientRect().top < keep;
        if (stuck) scrollTo({ top: next.getBoundingClientRect().top + scrollY - bar.offsetHeight - d.querySelector('.bar').offsetHeight, behavior: 'instant' });
      });
      t.addEventListener('keydown', function (e) { if (e.key === ' ') { e.preventDefault(); t.click(); } });
    });
    addEventListener('hashchange', track);
    track();
  }

  var copy = d.querySelector('[data-copy]');
  if (copy) copy.addEventListener('click', function () {
    var was = copy.textContent;
    navigator.clipboard.writeText(copy.dataset.copy).then(function () {
      copy.textContent = copy.dataset.done;
      setTimeout(function () { copy.textContent = was; }, 1800);
    }, function () { location.href = 'mailto:' + copy.dataset.copy; });
  });

  // Saving as PDF prints every job in full, then puts the page back.
  var shut = [];
  addEventListener('beforeprint', function () { shut = [].slice.call(d.querySelectorAll('.job:not([open])')); shut.forEach(function (x) { x.open = true; }); });
  addEventListener('afterprint', function () { shut.forEach(function (x) { x.open = false; }); });
  var print = d.querySelector('[data-print]');
  if (print) print.addEventListener('click', function () { window.print(); });

  // The round WhatsApp button hides while a full WhatsApp button is on screen.
  var f = d.querySelector('.float'), seen = new Set();
  if (f && 'IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (x) { seen[x.isIntersecting ? 'add' : 'delete'](x.target); });
      f.classList.toggle('off', seen.size > 0);
    });
    d.querySelectorAll('a.btn').forEach(function (b) { io.observe(b); });
  }
})();
