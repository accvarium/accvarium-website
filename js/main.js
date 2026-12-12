(function () {
  'use strict';
  var html = document.documentElement;
  var lang = html.getAttribute('lang') || 'en';

  /* ---------- Mobile navigation ---------- */
  var navToggle = document.querySelector('.nav-toggle');
  var nav = document.getElementById('site-nav');
  var langToggle = document.querySelector('.lang-toggle');
  var langMenu = document.getElementById('lang-menu');

  function setOpen(btn, panel, open) {
    if (!btn || !panel) return;
    btn.setAttribute('aria-expanded', String(open));
    panel.classList.toggle('is-open', open);
  }
  if (navToggle && nav) {
    navToggle.addEventListener('click', function () {
      var open = navToggle.getAttribute('aria-expanded') !== 'true';
      setOpen(navToggle, nav, open);
      setOpen(langToggle, langMenu, false);
    });
  }

  /* ---------- Language selector ---------- */
  if (langToggle && langMenu) {
    langToggle.addEventListener('click', function (e) {
      e.stopPropagation();
      var open = langToggle.getAttribute('aria-expanded') !== 'true';
      setOpen(langToggle, langMenu, open);
      setOpen(navToggle, nav, false);
    });
    document.addEventListener('click', function (e) {
      if (!langMenu.contains(e.target)) setOpen(langToggle, langMenu, false);
    });
    langMenu.querySelectorAll('a[data-lang]').forEach(function (a) {
      // Keep the visitor on the same section of the same page
      a.addEventListener('click', function () {
        try { localStorage.setItem('accvarium-lang', a.getAttribute('data-lang')); } catch (err) {}
        if (location.hash) a.setAttribute('href', a.getAttribute('href').split('#')[0] + location.hash);
      });
    });
  }
  try { localStorage.setItem('accvarium-lang', lang); } catch (err) {}

  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') return;
    if (langMenu && langMenu.classList.contains('is-open')) { setOpen(langToggle, langMenu, false); langToggle.focus(); }
    if (nav && nav.classList.contains('is-open')) { setOpen(navToggle, nav, false); navToggle.focus(); }
  });

  /* ---------- Footer year ---------- */
  var year = document.getElementById('year');
  if (year) year.textContent = new Date().getFullYear();

  /* ---------- YouTube channel + videos (data in js/youtube.js) ---------- */
  var yt = window.ACCVARIUM_YOUTUBE || { channelUrl: '', videos: [] };
  var channel = (yt.channelUrl || '').trim();

  document.querySelectorAll('[data-yt-channel]').forEach(function (a) {
    if (channel) {
      a.setAttribute('href', channel);
      var li = a.closest('.yt-only');
      if (li) li.hidden = false;
    } else {
      a.removeAttribute('href');
      a.setAttribute('aria-disabled', 'true');
      a.classList.add('is-disabled');
      var soon = a.getAttribute('data-soon');
      var label = a.querySelector('span');
      if (soon && label) label.textContent = soon;
    }
  });

  function pick(field) {
    if (!field) return '';
    if (typeof field === 'string') return field;
    return field[lang] || field.en || '';
  }
  function el(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text) n.textContent = text;
    return n;
  }

  document.querySelectorAll('[data-videos]').forEach(function (grid) {
    var limit = parseInt(grid.getAttribute('data-limit'), 10) || 0;
    var videos = (yt.videos || []).filter(function (v) { return v && v.id; });
    if (limit) videos = videos.slice(0, limit);

    if (!videos.length) {
      var n = limit || 3;
      for (var i = 0; i < n; i++) {
        var card = el('div', 'video-card video-card--soon');
        var thumb = el('div', 'video-thumb');
        thumb.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><rect x="2.5" y="5" width="19" height="14" rx="4"/><path d="M10 9.5v5l4.5-2.5z"/></svg>';
        card.appendChild(thumb);
        var body = el('div', 'video-body');
        body.appendChild(el('h3', null, grid.getAttribute('data-soon-title')));
        body.appendChild(el('p', null, grid.getAttribute('data-soon-text')));
        card.appendChild(body);
        grid.appendChild(card);
      }
      return;
    }

    videos.forEach(function (v) {
      var url = 'https://www.youtube.com/watch?v=' + encodeURIComponent(v.id);
      var card = el('a', 'video-card');
      card.href = url;
      card.target = '_blank';
      card.rel = 'noopener';
      var thumb = el('div', 'video-thumb');
      var img = document.createElement('img');
      img.loading = 'lazy';
      img.alt = '';
      img.src = v.thumbnail || ('https://i.ytimg.com/vi/' + encodeURIComponent(v.id) + '/hqdefault.jpg');
      thumb.appendChild(img);
      thumb.appendChild(el('span', 'video-play'));
      card.appendChild(thumb);
      var body = el('div', 'video-body');
      body.appendChild(el('h3', null, pick(v.title)));
      var d = pick(v.description);
      if (d) body.appendChild(el('p', null, d));
      body.appendChild(el('span', 'arrow-link', grid.getAttribute('data-watch')));
      card.appendChild(body);
      grid.appendChild(card);
    });
  });

  /* ---------- Contact form: validates, then opens the visitor's email app ---------- */
  var form = document.getElementById('contact-form');
  if (!form) return;
  var success = document.getElementById('form-success');
  var emailRe = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;

  function validateField(field) {
    var input = field.querySelector('input, select, textarea');
    if (!input) return true;
    var value = input.value.trim();
    var ok = !(input.required && !value);
    if (ok && input.type === 'email' && value && !emailRe.test(value)) ok = false;
    field.classList.toggle('has-error', !ok);
    input.setAttribute('aria-invalid', String(!ok));
    return ok;
  }
  form.querySelectorAll('.field').forEach(function (field) {
    var input = field.querySelector('input, select, textarea');
    if (input) input.addEventListener('blur', function () { validateField(field); });
  });

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var firstInvalid = null;
    form.querySelectorAll('.field').forEach(function (field) {
      if (!validateField(field) && !firstInvalid) firstInvalid = field.querySelector('input, select, textarea');
    });
    var consent = document.getElementById('consent');
    var consentErr = document.getElementById('consent-error');
    consentErr.hidden = consent.checked;
    if (!consent.checked && !firstInvalid) firstInvalid = consent;
    if (firstInvalid) { firstInvalid.focus(); return; }

    function label(id) { return form.querySelector('label[for="' + id + '"]').childNodes[0].textContent.trim(); }
    function val(id) { return document.getElementById(id).value.trim(); }
    var lines = [
      label('name') + ': ' + val('name'),
      label('email') + ': ' + val('email'),
      label('phone') + ': ' + (val('phone') || '-'),
      label('interest') + ': ' + val('interest'),
      '',
      val('message')
    ];
    var subject = form.getAttribute('data-subject') + ' - ' + val('name');
    var href = 'mailto:' + form.getAttribute('data-email') +
      '?subject=' + encodeURIComponent(subject) +
      '&body=' + encodeURIComponent(lines.join('\n'));
    window.location.href = href;
    success.classList.add('is-visible');
    success.focus();
  });
})();

/* ---------- Logo intro: particles, Skip button, play once per visit ---------- */
(function () {
  var root = document.documentElement;
  var intro = document.getElementById('intro');
  if (!intro) return;
  if (!root.classList.contains('intro-on')) { intro.remove(); return; }
  try { sessionStorage.setItem('accvarium-intro', '1'); } catch (e) {}

  // Slow-drifting motes of light (very light on CPU, stops when the intro ends)
  var canvas = intro.querySelector('.intro-particles');
  var raf = null;
  if (canvas && canvas.getContext) {
    var ctx = canvas.getContext('2d');
    var dpr = Math.min(window.devicePixelRatio || 1, 1.5);
    var W, H, motes = [];
    var count = window.innerWidth < 640 ? 28 : 55;
    function size() {
      W = canvas.clientWidth; H = canvas.clientHeight;
      canvas.width = W * dpr; canvas.height = H * dpr;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    }
    size();
    window.addEventListener('resize', size);
    for (var i = 0; i < count; i++) {
      motes.push({
        x: Math.random() * W, y: Math.random() * H,
        r: 0.6 + Math.random() * 1.8,
        vx: (Math.random() - 0.5) * 0.12, vy: -0.05 - Math.random() * 0.18,
        a: 0.15 + Math.random() * 0.5, p: Math.random() * Math.PI * 2,
        c: Math.random() < 0.55 ? '162, 120, 255' : '120, 210, 255'
      });
    }
    (function draw(t) {
      ctx.clearRect(0, 0, W, H);
      for (var i = 0; i < motes.length; i++) {
        var m = motes[i];
        m.x += m.vx; m.y += m.vy;
        if (m.y < -10) { m.y = H + 10; m.x = Math.random() * W; }
        var tw = 0.55 + 0.45 * Math.sin(t / 1400 + m.p);
        ctx.beginPath();
        ctx.fillStyle = 'rgba(' + m.c + ',' + (m.a * tw).toFixed(3) + ')';
        ctx.shadowColor = 'rgba(' + m.c + ',0.8)';
        ctx.shadowBlur = 8;
        ctx.arc(m.x, m.y, m.r, 0, Math.PI * 2);
        ctx.fill();
      }
      raf = requestAnimationFrame(draw);
    })(0);
  }

  var done = false;
  function finish() {
    if (done) return; done = true;
    if (raf) cancelAnimationFrame(raf);
    root.classList.remove('intro-on');
    intro.remove();
  }
  function skip() {
    if (done) return;
    intro.classList.add('is-leaving');
    setTimeout(finish, 800);
  }
  intro.querySelector('.intro-skip').addEventListener('click', skip);
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') skip(); });
  intro.addEventListener('animationend', function (e) {
    if (e.target === intro && e.animationName === 'intro-dissolve') finish();
  });
  setTimeout(finish, 7500); // safety net
})();
