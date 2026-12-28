(function () {
  var d = document, langs = d.querySelector('.langs');

  // The filter row sticks right under the top bar, whose height depends on the language.
  var top = d.querySelector('.bar');
  function fit() { d.documentElement.style.setProperty('--bar', top.offsetHeight - 1 + 'px'); }
  if (top) { fit(); addEventListener('resize', fit); if (d.fonts) d.fonts.ready.then(fit); }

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
  addEventListener('beforeprint', function () { shut = [].slice.call(d.querySelectorAll('main details:not([open])')); shut.forEach(function (x) { x.open = true; }); });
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

  var calm = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Videos play inside the page. The player is loaded only when a cover is pressed.
  d.addEventListener('click', function (e) {
    var a = e.target.closest('a[data-v]');
    if (!a || e.metaKey || e.ctrlKey || e.shiftKey || !window.HTMLDialogElement) return;
    e.preventDefault();
    var box = d.createElement('dialog'), x = d.createElement('button'), f = d.createElement('iframe');
    box.className = 'player' + (a.closest('.shorts') ? ' tall' : '');
    x.type = 'button'; x.textContent = d.body.dataset.close;
    f.src = 'https://www.youtube-nocookie.com/embed/' + a.dataset.v + '?autoplay=1&playsinline=1&rel=0';
    f.allow = 'autoplay; encrypted-media; fullscreen; picture-in-picture'; f.allowFullscreen = true;
    f.referrerPolicy = 'strict-origin-when-cross-origin';
    f.title = a.textContent || a.querySelector('img').alt;
    x.onclick = function () { box.close(); };
    box.onclick = function (ev) { if (ev.target === box) box.close(); };
    box.onclose = function () { box.remove(); };
    box.append(x, f); d.body.append(box); box.showModal();
  });

  // Reading line at the top.
  var line = d.querySelector('.read'), due = 0;
  function read() { due = 0; var m = d.documentElement.scrollHeight - innerHeight; line.style.transform = 'scaleX(' + (m > 0 ? Math.min(1, scrollY / m) : 0) + ')'; }
  if (line) { addEventListener('scroll', function () { due = due || requestAnimationFrame(read); }, { passive: true }); read(); }

  if (calm || !('IntersectionObserver' in window)) return;

  // Blocks rise into place once, and moving bands rest while they are off screen.
  var up = new IntersectionObserver(function (es) { es.forEach(function (x) { if (x.isIntersecting) { x.target.classList.add('in'); up.unobserve(x.target); } }); }, { rootMargin: '0px 0px -8% 0px' });
  d.querySelectorAll('main h2,.card,.films a,.job,.col article,.skill,.certs li,.degree,.soc a').forEach(function (x) {
    var k = [].indexOf.call(x.parentNode.children, x) % 4;
    x.classList.add('rise'); x.style.transitionDelay = k * 70 + 'ms'; up.observe(x);
  });
  var rest = new IntersectionObserver(function (es) { es.forEach(function (x) { x.target.classList.toggle('off', !x.isIntersecting); }); });
  d.querySelectorAll('.run').forEach(function (x) { rest.observe(x); });

  // Figures count up to their value the first time they are seen.
  var count = new IntersectionObserver(function (es) {
    es.forEach(function (x) {
      if (!x.isIntersecting) return;
      count.unobserve(x.target);
      var b = x.target, full = b.textContent, m = full.match(/\d+(?:([.,])(\d+))?/);
      if (!m) return;
      var to = parseFloat(m[0].replace(',', '.')), dec = m[2] ? m[2].length : 0, t0 = 0;
      requestAnimationFrame(function step(t) {
        t0 = t0 || t;
        var p = Math.min(1, (t - t0) / 1300), v = (to * (1 - Math.pow(1 - p, 4))).toFixed(dec);
        b.textContent = p < 1 ? full.replace(m[0], m[1] ? v.replace('.', m[1]) : v) : full;
        if (p < 1) requestAnimationFrame(step);
      });
    });
  }, { threshold: .6 });
  d.querySelectorAll('.stats b,.nums b,.big b').forEach(function (b) { count.observe(b); });
})();
