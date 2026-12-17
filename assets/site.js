(function () {
  var lastFocus = null;

  function open(dlg) {
    if (!dlg) return;
    lastFocus = document.activeElement;
    if (typeof dlg.showModal === 'function') dlg.showModal(); else dlg.setAttribute('open', '');
    if (dlg.setAttribute) dlg.setAttribute('tabindex', '-1');
    dlg.focus({ preventScroll: true });
  }
  function close(dlg) {
    if (!dlg) return;
    if (typeof dlg.close === 'function') dlg.close(); else dlg.removeAttribute('open');
    if (lastFocus && lastFocus.focus) lastFocus.focus();
  }

  var openers = { qr: document.getElementById('qr'), social: document.getElementById('social') };

  document.addEventListener('click', function (e) {
    var o = e.target.closest('[data-qr],[data-social]');
    if (o) {
      e.preventDefault();
      open(openers[o.hasAttribute('data-qr') ? 'qr' : 'social']);
      return;
    }
    if (e.target.closest('[data-qr-close],[data-social-close]')) {
      e.preventDefault();
      var d = e.target.closest('dialog');
      close(d);
    }
  });

  Object.keys(openers).forEach(function (k) {
    var dlg = openers[k];
    if (!dlg) return;
    dlg.addEventListener('cancel', function (e) { e.preventDefault(); close(dlg); });
    dlg.addEventListener('click', function (e) { if (e.target === dlg) close(dlg); });
  });

  var bar = document.querySelector('.prog');
  function progress() {
    if (!bar) return;
    var h = document.documentElement.scrollHeight - window.innerHeight;
    bar.style.transform = 'scaleX(' + (h > 0 ? Math.min(1, window.scrollY / h) : 0) + ')';
  }
  window.addEventListener('scroll', progress, { passive: true });
  window.addEventListener('resize', progress);
  progress();




  /* ---- work accordion ---- */
  document.addEventListener('click', function (e) {
    var btn = e.target.closest('.job__btn');
    if (!btn) return;
    var job = btn.closest('.job');
    var open = btn.getAttribute('aria-expanded') === 'true';
    btn.setAttribute('aria-expanded', open ? 'false' : 'true');
    job.classList.toggle('is-open', !open);
    var hint = btn.querySelector('.job__hint');
    if (hint) {
      var more = hint.getAttribute('data-more') || hint.textContent;
      var less = hint.getAttribute('data-less') || hint.textContent;
      hint.textContent = open ? more : less;
    }
  });

  /* ---- the language menu closes when the page moves ---- */
  window.addEventListener('scroll', function () {
    if (pickMenu && !pickMenu.hidden) setMenu(false);
  }, { passive: true });

  /* ---- copy the email ---- */
  document.addEventListener('click', function (e) {
    var b = e.target.closest('[data-copy]');
    if (!b) return;
    var value = b.getAttribute('data-copy');
    var done = b.getAttribute('data-copied') || 'Copied';
    var original = b.textContent;
    var finish = function () {
      b.textContent = done;
      b.classList.add('is-done');
      setTimeout(function () { b.textContent = original; b.classList.remove('is-done'); }, 1800);
    };
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(value).then(finish, finish);
    } else {
      var t = document.createElement('textarea');
      t.value = value; document.body.appendChild(t); t.select();
      try { document.execCommand('copy'); } catch (err) {}
      document.body.removeChild(t);
      finish();
    }
  });

  /* ---- the tool strip answers the scroll direction ---- */
  var track = document.querySelector('.strip__track');
  var lastY = window.scrollY;
  window.addEventListener('scroll', function () {
    if (!track) return;
    var y = window.scrollY;
    if (Math.abs(y - lastY) > 12) {
      track.classList.toggle('rev', y < lastY);
      lastY = y;
    }
  }, { passive: true });

  /* ---- the photo tilts a little under the pointer ---- */
  var portrait = document.querySelector('.hero__photo img');
  var heroBox = document.querySelector('.hero');
  if (portrait && heroBox && !reduce && window.matchMedia('(hover:hover) and (pointer:fine)').matches) {
    heroBox.addEventListener('pointermove', function (e) {
      var r = portrait.getBoundingClientRect();
      var dx = (e.clientX - (r.left + r.width / 2)) / r.width;
      var dy = (e.clientY - (r.top + r.height / 2)) / r.height;
      portrait.style.transform = 'perspective(600px) rotateX(' + (-dy * 6).toFixed(2) + 'deg) rotateY(' + (dx * 6).toFixed(2) + 'deg)';
    });
    heroBox.addEventListener('pointerleave', function () { portrait.style.transform = ''; });
  }

  /* ---- scroll spy ---- */
  var navLinks = [].slice.call(document.querySelectorAll('.nav a'));
  var sections = navLinks.map(function (a) { return document.querySelector(a.getAttribute('href')); }).filter(Boolean);
  if (sections.length && 'IntersectionObserver' in window) {
    var spy = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        navLinks.forEach(function (a) {
          a.classList.toggle('is-active', a.getAttribute('href') === '#' + en.target.id);
        });
      });
    }, { rootMargin: '-45% 0px -50% 0px', threshold: 0 });
    sections.forEach(function (s) { spy.observe(s); });
  }

  /* ---- staggered reveals ---- */
  ['.what', '.jobs', '.skills', '.certs'].forEach(function (sel) {
    var box = document.querySelector(sel);
    if (!box) return;
    [].slice.call(box.children).forEach(function (child, i) {
      child.style.transitionDelay = Math.min(i * 70, 420) + 'ms';
    });
  });

  /* ---- hero parallax + pointer light + back to top ---- */
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var photo = document.querySelector('.hero__photo');
  var nameEl = document.querySelector('.hero__name');
  var hero = document.querySelector('.hero');
  if (hero) {
    var glow = document.createElement('div');
    glow.className = 'hero__glow';
    hero.appendChild(glow);
    hero.addEventListener('pointermove', function (e) {
      var r = hero.getBoundingClientRect();
      hero.style.setProperty('--mx', (e.clientX - r.left) + 'px');
      hero.style.setProperty('--my', (e.clientY - r.top) + 'px');
    });
  }
  var toTop = document.createElement('button');
  toTop.className = 'totop';
  toTop.type = 'button';
  toTop.setAttribute('aria-label', 'Back to top');
  toTop.innerHTML = '<span aria-hidden="true">&#8593;</span>';
  toTop.addEventListener('click', function () { window.scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' }); });
  document.body.appendChild(toTop);

  var ticking = false;
  function onScroll() {
    if (ticking) return;
    ticking = true;
    requestAnimationFrame(function () {
      var y = window.scrollY;
      toTop.classList.toggle('show', y > 700);
      if (!reduce && y < 900) {
        if (photo) photo.style.transform = 'translateY(' + (y * 0.06).toFixed(2) + 'px)';
        if (nameEl) nameEl.style.transform = 'translateY(' + (y * 0.03).toFixed(2) + 'px)';
      }
      ticking = false;
    });
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  /* ---- language switcher ---- */
  var pick = document.querySelector('.langpick');
  var pickBtn = document.querySelector('[data-lang-btn]');
  var pickMenu = document.getElementById('langmenu');
  function setMenu(open) {
    if (!pickMenu || !pickBtn) return;
    pickMenu.hidden = !open;
    pickBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
  }
  if (pickBtn && pickMenu) {
    setMenu(false);
    pickBtn.addEventListener('click', function (e) {
      e.stopPropagation();
      setMenu(pickMenu.hidden);
    });
    pickMenu.addEventListener('click', function (e) {
      var a = e.target.closest('a[data-lang]');
      if (a) { try { localStorage.setItem('mmuthanna.lang', a.getAttribute('data-lang')); } catch (err) {} }
    });
    document.addEventListener('click', function (e) {
      if (!pick || !pick.contains(e.target)) setMenu(false);
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') setMenu(false);
    });
  }

  /* remembered language: the root page reopens the last choice */
  try {
    var curLang = document.documentElement.getAttribute('lang');
    var saved = localStorage.getItem('mmuthanna.lang');
    var paths = { ar: 'ar/', tr: 'tr/', ru: 'ru/', es: 'es/', fr: 'fr/', zh: 'zh/', ja: 'ja/' };
    if (saved && saved !== curLang && curLang === 'en' && paths[saved] && !location.hash) {
      location.replace(paths[saved]);
    }
  } catch (err) {}

  var items = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add('in'); });
  }
})();
