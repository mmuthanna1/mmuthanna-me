(function () {
  var lastFocus = null;

  function open(dlg) {
    if (!dlg) return;
    lastFocus = document.activeElement;
    if (typeof dlg.showModal === 'function') dlg.showModal(); else dlg.setAttribute('open', '');
    var btn = dlg.querySelector('button');
    if (btn) btn.focus();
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
