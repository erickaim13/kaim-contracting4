/* Kaim Contracting: shared behaviour for every page (2026-12 redesign). Loaded with `defer`.
 * Menu, the service list ("my list"), before and after sliders, town finder, tabs, filters,
 * the referral share, and the phone call conversion tags. No libraries. */
(function () {
  'use strict';
  var d = document, body = d.body;
  var $ = function (s, r) { return (r || d).querySelector(s); };
  var $$ = function (s, r) { return [].slice.call((r || d).querySelectorAll(s)); };

  /* ---- menu (phones and tablets) ---- */
  var opener = $('.nav [data-menu]'), panel = $('.menu');
  function menu(open) {
    if (!panel) return;
    body.classList.toggle('menu-open', open);
    if (opener) opener.setAttribute('aria-expanded', open ? 'true' : 'false');
    d.documentElement.style.overflow = open ? 'hidden' : '';
    $$('body > *').forEach(function (e) { if (e !== panel && !/^(SCRIPT|NOSCRIPT|STYLE)$/.test(e.tagName)) e.inert = open; });
    if (open) { var b = $('[data-menu]', panel); if (b) b.focus({ preventScroll: true }); }
    else if (opener && opener.offsetParent) opener.focus({ preventScroll: true });
  }

  /* ---- the service list: one list, kept while the visitor moves around the site ----
     key -> [service name the CRM accepts (SERVICE_OPTS in api/lead.js), page address, name in the package offer] */
  var SVC = {
    siding: ['House Washing', 'house-washing', 'House Washing'],
    roof: ['Roof Cleaning', 'roof-cleaning', 'Roof Cleaning'],
    drive: ['Driveway or Walkway', 'driveway-cleaning', 'Driveway & Walkway'],
    patio: ['Patio or Pool Deck', 'patio-cleaning', 'Patio & Pool Deck'],
    deck: ['Deck or Fence', 'deck-cleaning', 'Deck & Fence'],
    seal: ['Paver Sealing', 'paver-sealing', 'Paver Sealing'],
    gclean: ['Gutter Cleaning', 'gutter-cleaning', 'Gutter Cleaning'],
    gutter: ['Gutter Brightening', 'gutter-brightening', 'Gutter Brightening'],
    oxide: ['Oxidation Removal', 'oxidation-removal', 'Oxidation Removal'],
    water: ['Water Treatment', 'water-treatment', 'Water Treatment'],
    other: ['Something Else', '', 'Something Else']
  };
  // The 10% off for three in one visit counts these (sealing is not one of them).
  var WASH = ['siding', 'roof', 'drive', 'patio', 'deck', 'oxide', 'gclean', 'gutter'];
  var KEY = 'kc_picks', params = new URLSearchParams(location.search), subs = [];
  function clean(a) { return (a || []).filter(function (k, i, x) { return SVC[k] && x.indexOf(k) === i; }); }
  function keyOf(col, v) { for (var k in SVC) if (SVC[k][col] === v) return k; return ''; }
  var picks = [];
  try { picks = clean(JSON.parse(sessionStorage.getItem(KEY))); } catch (e) { }
  function addPick(k) { if (SVC[k] && picks.indexOf(k) < 0) picks.push(k); }
  clean((params.get('pick') || '').split(',')).forEach(addPick);
  if (params.get('pkg')) addPick(keyOf(1, params.get('pkg')));
  if (params.get('service')) addPick(keyOf(0, params.get('service')));
  function save() { try { sessionStorage.setItem(KEY, JSON.stringify(picks)); } catch (e) { } }
  function washes() { return picks.filter(function (p) { return WASH.indexOf(p) > -1; }); }

  function paint() {
    $$('.surf').forEach(function (g) {
      var k = g.getAttribute('data-s');
      g.classList.toggle('on', picks.indexOf(k) > -1 || (k === 'patio' && picks.indexOf('seal') > -1) || (k === 'siding' && picks.indexOf('oxide') > -1));
    });
    $$('.house').forEach(function (h) { h.classList.toggle('sealed', picks.indexOf('seal') > -1); });
    $$('[data-pick]').forEach(function (b) { b.setAttribute('aria-pressed', picks.indexOf(b.getAttribute('data-pick')) > -1 ? 'true' : 'false'); });
    var n = washes().length;
    $$('[data-deal]').forEach(function (e) {
      e.textContent = !picks.length ? 'Pick a surface to start. Three washing services in one visit takes 10% off.'
        : n >= 3 ? '10% off unlocked for ' + n + ' washing services in one visit.'
        : (3 - n) + ' more washing service' + (3 - n > 1 ? 's' : '') + ' takes 10% off the visit.';
    });
    $$('[data-meter]').forEach(function (e) { e.style.setProperty('--n', Math.min(n, 3) / 3 * 100 + '%'); e.classList.toggle('full', n >= 3); });
    $$('[data-count]').forEach(function (e) { e.textContent = picks.length ? 'Get my price for ' + picks.length + (picks.length > 1 ? ' services' : ' service') : 'Get my free estimate'; });
    subs.forEach(function (f) { f(picks.slice()); });
  }
  function toggle(k) {
    if (!SVC[k]) return;
    var i = picks.indexOf(k); if (i > -1) picks.splice(i, 1); else picks.push(k);
    save(); paint();
  }
  // js/kc-form.js reads the list through this.
  window.KCPicks = {
    get: function () { return picks.slice(); },
    toggle: toggle,
    service: function (k) { return SVC[k] ? SVC[k][0] : ''; },
    washes: function () { return washes().map(function (k) { return SVC[k][2]; }); },
    on: function (f) { subs.push(f); },
    forget: function () { try { sessionStorage.removeItem(KEY); } catch (e) { } }   // sent: the next page starts with an empty list
  };

  // Every link to the estimate form carries the list. Gutter work alone is
  // priced from the address, so that visitor goes straight to the instant price.
  function estimateHref(a) {
    var u = new URL(a.href), s = keyOf(0, u.searchParams.get('service'));
    if (s) addPick(s);
    if (!picks.length) return '';
    save();
    if (picks.indexOf('gclean') > -1 && picks.every(function (k) { return k === 'gclean' || k === 'gutter'; })) return '/gutter-price?src=' + encodeURIComponent(u.searchParams.get('src') || 'list');
    u.searchParams.set('pick', picks.join(','));
    return u.pathname + u.search;
  }

  /* ---- before and after: a real range input moves the split (touch, mouse, keyboard) ---- */
  d.addEventListener('input', function (e) {
    var t = e.target;
    if (t.type === 'range' && t.closest('.cmp')) { t.closest('.cmp').style.setProperty('--p', t.value + '%'); return; }
    if (t.matches('[data-find]')) find(t.value);
  });

  /* ---- town finder ---- */
  function find(raw) {
    var v = raw.trim().toLowerCase().replace(/[,\s]+(ma|nh)$/, ''), hit = 0, exact = '';
    var hits = $$('.tn').filter(function (g) {
      var t = g.getAttribute('data-town'), ok = !!v && t.toLowerCase().indexOf(v) > -1;
      g.classList.toggle('lit', ok); if (ok) { hit++; if (t.toLowerCase() === v || !exact) exact = t; }
      return ok;
    });
    $$('[data-t]').forEach(function (a) { a.classList.toggle('dim', !!v && a.getAttribute('data-t').toLowerCase().indexOf(v) < 0); });
    var o = $('[data-found]');
    if (o) o.textContent = !v ? '26 towns in Massachusetts and New Hampshire.' : hits.length === 1 ? 'Yes, we work in ' + exact + '.' : hit ? 'Yes, we work there.' : 'Not on the list. Ask anyway, we often take jobs just outside it.';
  }

  /* ---- tabs ---- */
  function tab(el) {
    var g = el.closest('[data-swap]'); if (!g) return;
    var k = el.getAttribute('data-show');
    $$('[data-show]', g).forEach(function (x) { var on = x === el; x.classList.toggle('on', on); x.setAttribute('aria-selected', on ? 'true' : 'false'); x.tabIndex = on ? 0 : -1; });
    $$('[data-pane]', g).forEach(function (x) { x.classList.toggle('on', x.getAttribute('data-pane') === k); });
  }

  /* ---- refer a friend ---- */
  function refer(b) {
    var url = 'https://kaimcontracting.com';
    var text = 'I use Kaim Contracting for paver sealing and pressure washing. Mention my name when you book and you get $50 off your first job:';
    var full = text + ' ' + url, sms = function () { location.href = 'sms:?&body=' + encodeURIComponent(full); };
    if (navigator.share) { navigator.share({ title: 'Kaim Contracting', text: text, url: url }).catch(function () { }); return; }
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(full).then(function () { b.textContent = 'Copied. Paste it to your friend.'; }, sms);
    else sms();
  }

  d.addEventListener('click', function (e) {
    var t = e.target; if (!t.closest) return;
    if (t.closest('[data-menu]')) { menu(!body.classList.contains('menu-open')); return; }
    var b = t.closest('[role=tab][data-show]'); if (b) { tab(b); return; }
    var p = t.closest('[data-pick]'); if (p) { toggle(p.getAttribute('data-pick')); return; }
    var s = t.closest('.surf'); if (s) { toggle(s.getAttribute('data-s')); return; }
    var r = t.closest('[data-refer]'); if (r) { refer(r); return; }
    var fl = t.closest('[data-filter]');
    if (fl) {
      var v = fl.getAttribute('data-filter');
      $$('[data-filter]').forEach(function (x) { x.setAttribute('aria-pressed', x === fl ? 'true' : 'false'); });
      $$('[data-cat]').forEach(function (x) { x.classList.toggle('off', v !== 'all' && x.getAttribute('data-cat') !== v); });
      return;
    }
    var a = t.closest('a[href]'); if (!a) return;
    if (t.closest('.menu')) menu(false);
    if (a.origin === location.origin && a.pathname === '/quote') { var h = estimateHref(a); if (h) a.setAttribute('href', h); }
  });
  d.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') {
      if (body.classList.contains('menu-open')) menu(false);
      else if (d.activeElement && d.activeElement.closest('.nl')) d.activeElement.blur();
      return;
    }
    var t = e.target.closest && e.target.closest('[role=tab]');
    if (t && /^Arrow(Up|Down|Left|Right)$/.test(e.key)) {
      var all = $$('[role=tab]', t.closest('[role=tablist]')), n = all[(all.indexOf(t) + (/Up|Left/.test(e.key) ? -1 : 1) + all.length) % all.length];
      e.preventDefault(); tab(n); n.focus();
    }
  });
  // Wider than the phone layout with the menu left open: close it.
  if (window.matchMedia) matchMedia('(min-width:1121px)').addEventListener('change', function (m) { if (m.matches && body.classList.contains('menu-open')) menu(false); });

  /* ---- "price my gutters" box: carries the street over to the instant price page ---- */
  $$('form[data-gutter]').forEach(function (f) {
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      try { sessionStorage.setItem('kc_gp_street', f.querySelector('input').value.trim().slice(0, 120)); } catch (_) { }
      location.href = '/gutter-price?src=' + (f.getAttribute('data-gutter') || 'home');
    });
  });

  save(); paint();
})();

/* ---- phone call taps: Google Ads conversion, GA event and Meta Lead, once per page each ---- */
(function () {
  var ga = false, fb = false;
  document.addEventListener('click', function (e) {
    var a = e.target && e.target.closest && e.target.closest('a[href^="tel:"]');
    if (!a) return;
    if (!ga) {
      ga = true;
      try { if (window.gtag) { gtag('event', 'conversion', { send_to: 'AW-18069179134/RzbeCLOWh7UcEP6Vh6hD', value: 200.0, currency: 'USD' }); gtag('event', 'phone_call_click', { lead_source: 'Call Button' }); } } catch (_) { }
    }
    if (!fb) { fb = true; if (window.fbq) fbq('track', 'Lead', { lead_source: 'Call Button' }); }
  }, true);
})();
