/* Shared behavior for the three concept prototypes. Nothing here talks to a server. */
(function () {
  'use strict';
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return [].slice.call((r || document).querySelectorAll(s)); };
  var calm = matchMedia('(prefers-reduced-motion: reduce)');
  var site = function () { return $('.site'); };

  /* Menu */
  function menu(open) {
    var s = site(); if (!s) return;
    s.classList.toggle('menu-open', open);
    $$('[data-menu]').forEach(function (b) { b.setAttribute('aria-expanded', open ? 'true' : 'false'); });
    document.documentElement.style.overflow = open ? 'hidden' : '';
    if (open) { var f = $('.menu a'); if (f) f.focus({ preventScroll: true }); }
  }

  /* House picker (concept 3) */
  var KEY = 'kc_concept_picks';
  function load() { try { return JSON.parse(sessionStorage.getItem(KEY)) || []; } catch (e) { return []; } }
  var picks = load();
  function keep() { try { sessionStorage.setItem(KEY, JSON.stringify(picks)); } catch (e) { } }
  var WASH = ['siding', 'roof', 'drive', 'patio', 'deck', 'gutter', 'gclean', 'oxide'];
  function paint() {
    if (!$('[data-pick]')) return;
    $$('.surf').forEach(function (g) {
      var k = g.getAttribute('data-s'), on = picks.indexOf(k) > -1 || (k === 'patio' && picks.indexOf('seal') > -1);
      g.classList.toggle('on', on);
    });
    $$('.house').forEach(function (h) { h.classList.toggle('sealed', picks.indexOf('seal') > -1); });
    $$('[data-pick]').forEach(function (b) { b.setAttribute('aria-pressed', picks.indexOf(b.getAttribute('data-pick')) > -1 ? 'true' : 'false'); });
    var n = picks.filter(function (p) { return WASH.indexOf(p) > -1; }).length;
    $$('[data-deal]').forEach(function (e) {
      e.textContent = picks.length === 0 ? 'Pick a surface to start. Three washing services in one visit takes 10% off.'
        : n >= 3 ? '10% off unlocked for ' + n + ' washing services in one visit.'
        : (3 - n) + ' more washing service' + (3 - n > 1 ? 's' : '') + ' takes 10% off the visit.';
    });
    $$('[data-meter]').forEach(function (e) { e.style.setProperty('--n', Math.min(n, 3) / 3 * 100 + '%'); e.classList.toggle('full', n >= 3); });
    $$('[data-count]').forEach(function (e) { e.textContent = picks.length ? 'Get my price for ' + picks.length + (picks.length > 1 ? ' services' : ' service') : 'Get my free estimate'; });
  }
  function pick(k) { var i = picks.indexOf(k); if (i > -1) picks.splice(i, 1); else picks.push(k); keep(); paint(); }

  /* Before and after: a real range input moves the split, so it works by touch, mouse and keyboard */
  document.addEventListener('input', function (e) {
    var t = e.target;
    if (t.type === 'range' && t.closest('.cmp')) t.closest('.cmp').style.setProperty('--p', t.value + '%');
    if (t.matches('[data-find]')) {
      var v = t.value.trim().toLowerCase(), hit = 0;
      $$('[data-t]').forEach(function (a) { var ok = a.getAttribute('data-t').toLowerCase().indexOf(v) > -1; a.classList.toggle('off', !ok); if (ok) hit++; });
      $$('.tn').forEach(function (g) { g.classList.toggle('lit', !!v && g.getAttribute('data-town').toLowerCase().indexOf(v) > -1); });
      var o = $('[data-found]');
      if (o) o.textContent = !v ? '26 towns in Massachusetts and New Hampshire.' : hit ? 'Yes, we work there.' : 'Not on the list. Ask anyway, we often take jobs just outside it.';
    }
    var f = t.closest && t.closest('.fld'); if (f && $('.err', f)) { $('.err', f).textContent = ''; t.removeAttribute('aria-invalid'); }
  });

  function swap(el) {
    var g = el.closest('[data-swap]'); if (!g) return;
    var k = el.getAttribute('data-show');
    $$('[data-show]', g).forEach(function (x) { x.classList.toggle('on', x === el); if (x.getAttribute('role') === 'tab') x.setAttribute('aria-selected', x === el ? 'true' : 'false'); });
    $$('[data-pane]', g).forEach(function (x) { x.classList.toggle('on', x.getAttribute('data-pane') === k); });
  }
  document.addEventListener('mouseover', function (e) { var t = e.target.closest && e.target.closest('[data-show]:not([role=tab])'); if (t) swap(t); });
  document.addEventListener('focusin', function (e) { var t = e.target.closest && e.target.closest('[data-show]:not([role=tab])'); if (t) swap(t); });

  document.addEventListener('click', function (e) {
    var t = e.target; if (!t.closest) return;
    if (t.closest('[data-menu]')) { menu(!site().classList.contains('menu-open')); return; }
    if (t.closest('.menu a')) menu(false);
    var tab = t.closest('[role=tab][data-show]'); if (tab) { swap(tab); return; }
    var p = t.closest('[data-pick]'); if (p) { pick(p.getAttribute('data-pick')); return; }
    var s = t.closest('.surf'); if (s) { pick(s.getAttribute('data-s')); return; }
    var sl = t.closest('.slot');
    if (sl) { $$('.slot').forEach(function (x) { x.classList.toggle('on', x === sl); }); var o = $('.pick'); if (o) o.textContent = 'You are set for ' + sl.textContent.replace(/(\D)(\d)/, '$1 at $2') + '. You would get a confirmation text now.'; }
    var fl = t.closest('[data-filter]');
    if (fl) {
      $$('[data-filter]').forEach(function (x) { x.setAttribute('aria-pressed', x === fl ? 'true' : 'false'); });
      var v = fl.getAttribute('data-filter');
      $$('[data-cat]').forEach(function (x) { x.classList.toggle('off', v !== 'all' && x.getAttribute('data-cat') !== v); });
    }
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && site() && site().classList.contains('menu-open')) { menu(false); var b = $('[data-menu]'); if (b) b.focus(); } });

  /* Estimate form: checks the fields, shows the next step, sends nothing */
  document.addEventListener('submit', function (e) {
    var f = e.target; e.preventDefault(); if (!f.classList.contains('est')) return;
    var bad = null;
    $$('[required]', f).forEach(function (i) {
      var m = '', v = i.value.trim(), l = (i.closest('.fld').querySelector('label').firstChild.textContent || '').trim();
      if (!v) m = i.tagName === 'SELECT' ? 'Pick the closest one. You can tell us more below.' : 'Please add your ' + l.toLowerCase() + '.';
      else if (i.type === 'tel' && !/^1?[2-9]\d{2}[2-9]\d{6}$/.test(v.replace(/\D/g, ''))) m = 'That number looks short. Please use all 10 digits.';
      $('.err', i.closest('.fld')).textContent = m;
      if (m) { i.setAttribute('aria-invalid', 'true'); bad = bad || i; }
    });
    if (bad) { bad.focus(); return; }
    var w = f.parentNode; w.classList.add('did'); var s = $('.sent', w); if (s) { s.focus({ preventScroll: true }); w.scrollIntoView({ block: 'start' }); }
  });

  /* Scroll driven clean (concept 1): the patio washes as you scroll past it */
  function wipe() {
    $$('[data-wipe]').forEach(function (w) {
      var r = w.getBoundingClientRect(), span = r.height - innerHeight; if (span < 40) return;
      var p = Math.max(0, Math.min(1, -r.top / span)), v = 100 - Math.max(0, Math.min(1, (p - .08) / .8)) * 100, c = $('.cmp', w);
      c.style.setProperty('--p', v + '%'); $('input', c).value = v;
    });
  }
  var tick = false;
  function onScroll() { var s = site(); if (s) s.classList.toggle('scrolled', scrollY > 40); if (!tick && !calm.matches) { tick = true; requestAnimationFrame(function () { tick = false; if (scrollY > 4) wipe(); }); } }
  addEventListener('scroll', onScroll, { passive: true });

  function boot() { paint(); if (location.hash === '#menu') menu(true); onScroll(); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot); else boot();
  if (!$('.site')) { var mo = new MutationObserver(function () { if ($('.site')) { mo.disconnect(); boot(); } }); mo.observe(document.documentElement, { childList: true, subtree: true }); }
  addEventListener('hashchange', function () { menu(location.hash === '#menu'); });
})();
