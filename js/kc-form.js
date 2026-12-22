/* Kaim Contracting estimate form (v25, 2026-12). Loaded only by /quote.
 *
 * What the visitor wants done is picked in the list beside the form (js/site.js,
 * window.KCPicks), so there can be more than one service. The request sent to
 * /api/lead has the same fields as v24: `service` is the one that matters most
 * (PRIORITY below), every service is written in `message`, and three or more
 * washing services add the same "Package Deal" offer the old package builder did.
 *
 * Gutter work alone is priced without a visit: gutter cleaning goes to
 * /api/instant-quote and opens the real quote, like /gutter-price.
 *
 * Address extras: ?service= ?pick= (list), ?src= (which page), ?offer=, ?instant=1 (preview).
 */
(function () {
  'use strict';

  // House and roof first: those two start the desk estimate in the CRM. Gutters last: no visit is offered for them.
  var PRIORITY = ['siding', 'roof', 'seal', 'patio', 'drive', 'deck', 'oxide', 'water', 'other', 'gclean', 'gutter'];
  var TEL = '<a href="tel:978-351-2195">978-351-2195</a>';
  function esc(s) { return String(s == null ? '' : s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;'); }
  function field(id, label, input, opt, wide) {
    return '<div class="fld' + (wide ? ' wide' : '') + '"><label for="kf-' + id + '">' + label + (opt ? ' <em>Optional</em>' : '') + '</label>' + input + '<p class="err" id="kf-' + id + '-e" aria-live="polite"></p></div>';
  }
  function inp(id, type, attrs) { return '<input id="kf-' + id + '" data-kcf="' + id + '" type="' + type + '" aria-describedby="kf-' + id + '-e" ' + attrs + '>'; }
  function tgl(key, title, sub) { return '<button type="button" class="tgl" data-kcf="' + key + '" aria-pressed="false"><i aria-hidden="true"></i><span>' + title + '<small>' + sub + '</small></span></button>'; }

  var inst = null;

  function mount(slot) {
    var cfg;
    try { cfg = JSON.parse(slot.getAttribute('data-kc') || '{}'); } catch (e) { cfg = {}; }
    cfg.submitLabel = cfg.submitLabel || 'Get my free estimate';
    cfg.source = cfg.source || 'Quote Page';

    var P = window.KCPicks;
    var params = new URLSearchParams(location.search);
    var srcPage = (params.get('src') || '').replace(/[^a-z0-9-]/gi, '').slice(0, 40);

    slot.innerHTML = '<form class="kform" novalidate autocomplete="on">'
      + '<h2 data-kcf="title">' + esc(cfg.title || 'Where do we send your price?') + '</h2>'
      + '<div class="offer" data-kcf="offer"></div>'
      + '<div class="hp" aria-hidden="true"><label>Leave empty<input type="text" name="hf_hpot" tabindex="-1" autocomplete="off" value=""></label></div>'
      + '<div class="pick-sum" data-kcf="sum"></div>'
      + '<div class="ff">'
      + field('name', 'First name', inp('name', 'text', 'autocomplete="given-name" autocapitalize="words"'))
      + field('lname', 'Last name', inp('lname', 'text', 'autocomplete="family-name" autocapitalize="words"'))
      + field('phone', 'Mobile number', inp('phone', 'tel', 'autocomplete="tel" inputmode="tel"'))
      + field('email', 'Email', inp('email', 'email', 'autocomplete="email" inputmode="email" autocapitalize="off" spellcheck="false"'), true)
      + field('address', 'Street address', '<div class="sugw">' + inp('address', 'text', 'autocomplete="off" autocapitalize="words" spellcheck="false"') + '<div class="sug" data-kcf="asug"></div></div>')
      + field('town', 'Town', inp('town', 'text', 'autocomplete="address-level2" autocapitalize="words"'))
      + field('note', 'Anything we should know?', '<textarea id="kf-note" data-kcf="note" rows="3"></textarea>', true, true)
      + (cfg.photos ? '<div class="fld wide"><label class="filebtn"><input type="file" data-kcf="files" accept="image/*" multiple>Add photos of the job <em>Optional</em></label><div class="files" data-kcf="filelist"></div></div>' : '')
      + '<a class="tip wide" data-kcf="iqtip" href="/gutter-price" hidden><span><b>Want your gutter price right now?</b>See it in seconds, no visit needed.</span><em>Instant price</em></a>'
      + '<div class="wide" data-kcf="brbox" hidden>' + tgl('brwant', 'Add gutter brightening', 'Takes the black streaks off the outside. Same visit.') + '</div>'
      + '<div class="wide" data-kcf="gdbox" hidden>' + tgl('gdwant', 'My gutters have gutter guards', 'Good for me to know ahead of time.') + '</div>'
      + '</div>'
      + '<button type="submit" class="btn go" data-kcf="submit">' + esc(cfg.submitLabel) + '</button>'
      + '<p class="fail" data-kcf="fail" role="alert" hidden>That did not send. Please try again, or call ' + TEL + '.</p>'
      + '<p class="fine">Usually a quick reply, often in minutes. Your number is only used for this estimate. Rather talk? Call or text ' + TEL + '.</p>'
      + '</form>';

    var form = slot.querySelector('form');
    function q(sel) { return form.querySelector('[data-kcf="' + sel + '"]'); }
    function err(id, msg) {
      var el = q(id), box = document.getElementById('kf-' + id + '-e');
      if (box) box.textContent = msg || '';
      if (el) { if (msg) el.setAttribute('aria-invalid', 'true'); else el.removeAttribute('aria-invalid'); }
      return !msg;
    }

    /* ---- what they picked ---- */
    function keys() { var p = P ? P.get() : []; return PRIORITY.filter(function (k) { return p.indexOf(k) > -1; }); }
    function names() { return keys().map(function (k) { return P.service(k); }); }
    function has(k) { return keys().indexOf(k) > -1; }
    var pkErr = document.getElementById('pick-err');
    var urlOffer = (params.get('offer') || '').slice(0, 240), dropped = false;
    // An offer in the address wins (the old package and free walkway links); otherwise three washing services make the package.
    function offer() {
      if (dropped) return '';
      if (urlOffer) return urlOffer;
      var w = P ? P.washes() : [];
      return w.length >= 3 ? 'Package Deal (10% off, ' + w.length + ' services): ' + w.join(' + ') : '';
    }
    function paintOffer() {
      var box = q('offer'); if (!box) return;
      var o = urlOffer && !dropped ? urlOffer : '';
      box.classList.toggle('on', !!o);
      box.innerHTML = o ? '<span>You are claiming <b>' + esc(o) + '</b></span><button type="button" aria-label="Remove this offer">&times;</button>' : '';
      if (o) box.querySelector('button').addEventListener('click', function () { dropped = true; paintOffer(); });
    }

    // Open estimate days are fetched early so the booking step is instant.
    var days = null;
    fetch('/api/estimate-visit').then(function (r) { return r.ok ? r.json() : null; })
      .then(function (j) { if (j && j.ok && Array.isArray(j.days) && j.days.length) days = j.days; })
      .catch(function () { });

    /* ---- instant gutter price (Eric's switch in the CRM, Lead Sources page) ----
       iqGroup: '' (off), 'a' (this form as is), 'b' (instant price) or 'preview' (?instant=1). */
    var iqGroup = params.get('instant') === '1' ? 'preview' : '';
    var arrived = params.get('service') === 'Gutter Cleaning';   // an ad or a site button sent them here for gutters
    // The service the lead is filed under. Only gutter picks: gutter cleaning, brightening rides along.
    function service() { var k = keys()[0]; return k ? P.service(k) : ''; }
    function iqOn() { return (iqGroup === 'b' || iqGroup === 'preview') && service() === 'Gutter Cleaning'; }
    function sync() {
      var n = names(), b = q('submit');
      if (!q('sum') || !b || b.disabled) return;
      q('sum').innerHTML = n.length ? '<b>Your list</b><span>' + esc(n.join(', ')) + '</span>' : '<b>Nothing picked yet</b><span>Tap what you need done in the list, even if you are not sure.</span>';
      if (n.length && pkErr) pkErr.textContent = '';
      var on = iqOn(), keep = new URLSearchParams(location.search);
      ['service', 'pick'].forEach(function (x) { keep.delete(x); });
      if (iqGroup !== 'preview') keep.delete('instant');
      var qs = keep.toString(), dest = '/gutter-price' + (qs ? '?' + qs : '');
      if (on && arrived) { location.replace(dest); return; }
      q('iqtip').hidden = !((iqGroup === 'b' || iqGroup === 'preview') && has('gclean')); q('iqtip').setAttribute('href', dest);
      q('brbox').hidden = !has('gclean') || has('gutter') && !brTapped;
      q('brwant').setAttribute('aria-pressed', has('gutter') ? 'true' : 'false');
      q('gdbox').hidden = !(has('gclean') || has('gutter'));
      iqDeal();
    }
    // iqShare: null until the switch is known, then 0 / 50 / 100.
    var iqShare = null, iqAsking = false, brTapped = false, hasGuards = false;
    function iqDeal() {
      if (iqGroup || iqAsking || !(iqShare > 0) || !has('gclean')) return;
      var g = '';
      try { g = localStorage.getItem('kc_iq') || ''; } catch (_) { }
      if (iqShare >= 100) g = 'b';
      if (g === 'a' || g === 'b') { iqGroup = g; sync(); return; }
      iqAsking = true;
      fetch('/api/instant-quote?assign=1').then(function (r) { return r.ok ? r.json() : null; })
        .then(function (j) {
          iqAsking = false;
          if (!j || (j.group !== 'a' && j.group !== 'b') || iqGroup) return;
          iqGroup = j.group;
          try { localStorage.setItem('kc_iq', iqGroup); } catch (_) { }
          sync();
        })
        .catch(function () { iqAsking = false; });
    }
    q('gdwant').addEventListener('click', function () { hasGuards = !hasGuards; q('gdwant').setAttribute('aria-pressed', hasGuards ? 'true' : 'false'); });
    q('brwant').addEventListener('click', function () { brTapped = true; P.toggle('gutter'); });
    if (P) P.on(sync);
    sync(); paintOffer();
    if (!iqGroup) {
      fetch('/api/instant-quote').then(function (r) { return r.ok ? r.json() : null; })
        .then(function (j) { iqShare = j && j.ok ? Number(j.share) || 0 : 0; iqDeal(); })
        .catch(function () { });
    }

    /* ---- phone, address ---- */
    // The 10 digits of a dialable US number, or '' when it is not one. A
    // leading country-code 1 is dropped when 11 digits were typed; area code
    // and exchange must start with 2-9 (so "150-852-3468" is not accepted).
    function usDigits(v) {
      var d = (v || '').replace(/\D/g, '');
      if (d.length === 11 && d.charAt(0) === '1') d = d.slice(1);
      return /^[2-9]\d{2}[2-9]\d{6}$/.test(d) ? d : '';
    }
    var phoneEl = q('phone');
    phoneEl.addEventListener('input', function () {
      var d = phoneEl.value.replace(/\D/g, ''), out;
      if (d.length > 10 && d.charAt(0) === '1') d = d.slice(1);
      d = d.slice(0, 10); out = d;
      if (d.length > 6) out = d.slice(0, 3) + '-' + d.slice(3, 6) + '-' + d.slice(6);
      else if (d.length > 3) out = d.slice(0, 3) + '-' + d.slice(3);
      phoneEl.value = out;
    });
    ['name', 'lname', 'phone', 'email', 'address', 'town'].forEach(function (id) { q(id).addEventListener('input', function () { err(id, ''); }); });

    // Address suggestions (OpenStreetMap/Photon, biased to the Merrimack Valley).
    var aEl = q('address'), sug = q('asug'), aTimer = null;
    function shut() { sug.style.display = 'none'; }
    aEl.addEventListener('input', function () {
      clearTimeout(aTimer);
      var v = aEl.value.trim();
      if (v.length < 4) { shut(); return; }
      aTimer = setTimeout(function () {
        fetch('https://photon.komoot.io/api/?q=' + encodeURIComponent(v) + '&limit=5&lat=42.73&lon=-71.19&lang=en')
          .then(function (r) { return r.json(); })
          .then(function (j) {
            var items = (j.features || []).filter(function (f) {
              var p = (f && f.properties) || {};
              return (p.countrycode === 'US' || p.country === 'United States');
            }).map(function (f) {
              var p = f.properties || {};
              var street = ((p.housenumber ? p.housenumber + ' ' : '') + (p.street || p.name || '')).trim();
              var town = p.city || p.town || p.village || p.district || '';
              return { label: [street, town, p.state, p.postcode].filter(Boolean).join(', '), town: town };
            }).filter(function (x, i, a) {
              return x.label && a.map(function (y) { return y.label; }).indexOf(x.label) === i;
            }).slice(0, 4);
            if (!items.length || document.activeElement !== aEl) { shut(); return; }
            sug.innerHTML = items.map(function (t) { return '<button type="button" data-town="' + esc(t.town) + '">' + esc(t.label) + '</button>'; }).join('');
            sug.style.display = 'block';
            [].slice.call(sug.querySelectorAll('button')).forEach(function (b) {
              b.addEventListener('mousedown', function (ev) { ev.preventDefault(); });
              b.addEventListener('click', function () {
                aEl.value = b.textContent; err('address', ''); shut();
                // Picking a suggestion fills the town too.
                if (b.getAttribute('data-town')) { q('town').value = b.getAttribute('data-town'); err('town', ''); }
                aEl.focus();
              });
            });
          })
          .catch(shut);
      }, 250);
    });
    aEl.parentNode.addEventListener('focusout', function () { setTimeout(function () { if (!sug.contains(document.activeElement) && document.activeElement !== aEl) shut(); }, 150); });
    aEl.parentNode.addEventListener('keydown', function (e) { if (e.key === 'Escape') { shut(); aEl.focus(); } });

    // Photos: shrunk here (1200px wide JPEG), five at most.
    var photos = [];
    if (cfg.photos) {
      var fInp = q('files'), fList = q('filelist');
      var renderFiles = function () {
        fList.innerHTML = photos.map(function (ph, i) {
          return '<span>' + esc(ph.name) + '<button type="button" data-i="' + i + '" aria-label="Remove ' + esc(ph.name) + '">&times;</button></span>';
        }).join('');
        [].slice.call(fList.querySelectorAll('button')).forEach(function (b) {
          b.addEventListener('click', function () { photos.splice(Number(b.getAttribute('data-i')), 1); renderFiles(); });
        });
      };
      fInp.addEventListener('change', function () {
        [].slice.call(fInp.files).slice(0, 5 - photos.length).forEach(function (file) {
          if (!/^image\//.test(file.type)) return;
          var reader = new FileReader();
          reader.onload = function (ev) {
            var img = new Image();
            img.onload = function () {
              var w = img.width, h = img.height, maxW = 1200;
              if (w > maxW) { h = Math.round(h * (maxW / w)); w = maxW; }
              var c = document.createElement('canvas'); c.width = w; c.height = h;
              c.getContext('2d').drawImage(img, 0, 0, w, h);
              if (photos.length < 5) photos.push({ name: file.name, data: c.toDataURL('image/jpeg', 0.6) });
              renderFiles();
            };
            img.src = ev.target.result;
          };
          reader.readAsDataURL(file);
        });
        fInp.value = '';
      });
    }

    var lead = null, extraLines = [];

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var btn = q('submit');
      if (!btn || btn.disabled) return;
      var svc = service(), all = names();
      var val = function (id) { return (q(id).value || '').trim(); };
      var first = val('name'), lastName = val('lname'), phone = phoneEl.value || '', email = val('email'), address = val('address'), town = val('town'), note = val('note');

      var bad = null, need = function (ok, id, msg) { if (!err(id, ok ? '' : msg)) bad = bad || q(id); };
      need(first, 'name', 'Please add your first name.');
      need(usDigits(phone), 'phone', phone.trim() ? 'That number does not look right. Please use all 10 digits.' : 'Please add a number we can text.');
      need(!email || /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email), 'email', 'That email does not look right.');
      need(address, 'address', 'Please add the street address.');
      need(town, 'town', 'Please add the town.');
      if (!svc) {
        if (pkErr) pkErr.textContent = 'Pick at least one. Something else works too.';
        bad = document.querySelector('.pk [data-pick]') || bad;
      }
      if (bad) { bad.focus(); return; }

      // A street typed without tapping a suggestion has no town in it; the
      // town field guarantees the address we save always carries one.
      var afterStreet = address.indexOf(',') > -1 ? address.slice(address.indexOf(',') + 1).toLowerCase() : '';
      if (afterStreet.indexOf(town.toLowerCase()) === -1) address += ', ' + town;

      var gutter = /^Gutter/.test(svc);   // only gutter work was picked
      var wantBright = svc === 'Gutter Cleaning' && has('gutter');
      var off = offer();
      var lines = ['Quote page request:', '- Looking for: ' + (gutter ? svc : all.join(', ')), '- Address: ' + address];
      if (note) lines.push('- Note: ' + note);
      if (off) lines.push('- Offer: ' + off);
      if (wantBright && !iqOn()) lines.push('- Also wants a price for: Gutter Brightening');
      if (hasGuards && !gutter && (has('gclean') || has('gutter'))) lines.push('- Has gutter guards');
      extraLines.forEach(function (l) { lines.push(l); });

      var source = cfg.source + (srcPage ? ' (from ' + srcPage + ')' : '');
      if (off) source += ' | Offer: ' + off;

      var payload = {
        first: first,
        last: lastName || '(not provided)',
        phone: phone, email: email, address: address,
        // One specific service label: the auto-reply text uses it verbatim
        // ("thanks for reaching out about Roof Cleaning!"). The rest is in the message.
        service: svc === 'Something Else' ? 'Pressure Washing' : svc,
        message: lines.join('\n'),
        contactPref: 'Phone Call',
        source: source,
        kc_hpot_xyz: (new FormData(form).get('hf_hpot') || '').toString(),
        attachments: photos,
        // One id per submission: if the instant request is lost after the server
        // saved it and the form falls back to /api/lead, the server sees the
        // same id and does not make a second lead or send a second set of texts.
        sid: Date.now().toString(36) + Math.random().toString(36).slice(2, 12)
      };
      lead = payload;
      // Split test: stamp the normal-form group so the CRM can compare.
      if (iqGroup === 'a' && svc === 'Gutter Cleaning') payload.iq = 'a';
      if (gutter && hasGuards) payload.guards = true;
      if (wantBright) payload.bright = true;

      var origText = btn.textContent, instant = iqOn();
      btn.disabled = true; btn.textContent = instant ? 'Working out your price...' : 'Sending...';
      q('fail').hidden = true;

      var post = function (url, body) {
        return fetch(url, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) })
          .then(function (r) { if (!r.ok) throw new Error('fail'); return r.json(); });
      };
      // The "?via=/api/lead" tail is what makes the page's attribution script
      // (it watches for /api/lead in the address) attach the ad click ids here too.
      // If the instant endpoint fails for any reason the lead still goes in the normal way.
      var send = instant
        ? post('/api/instant-quote?via=/api/lead', Object.assign({ action: 'quote', variant: iqGroup }, payload))
          .catch(function () { return post('/api/lead', payload); })
        : post('/api/lead', payload);

      send
        .then(function (res) {
          try {
            if (window.gtag) {
              var ph = (payload.phone || '').replace(/\D/g, '');
              var worth = (has('seal') || payload.service === 'Water Treatment') ? 400 : 150;
              gtag('event', 'conversion', { send_to: 'AW-18069179134/4aB2CMbQmrUcEP6Vh6hD', value: worth, currency: 'USD', user_data: { email: payload.email || undefined, phone_number: ph.length >= 10 ? '+1' + ph.slice(-10) : undefined, address: { first_name: payload.first || undefined } } });
              gtag('event', 'generate_lead', { lead_source: payload.source || 'Website' });
            }
            if (window.fbq) fbq('track', 'Lead');
          } catch (_) { }
          if (P) P.forget();
          if (res && res.instant && res.url) { location.href = res.url; return; }
          if (gutter) done('Got it, ' + esc(first) + '.', 'I am putting your price together now. Watch for a text from me.');
          else booking();
        })
        .catch(function () {
          btn.disabled = false; btn.textContent = origText;
          q('fail').hidden = false;
        });
    });

    /* ---- after it is sent ---- */
    function panel(html) {
      form.innerHTML = '<div class="done" tabindex="-1">' + html + '</div>';
      var top = slot.getBoundingClientRect().top;
      if (top < 0 || top > innerHeight * .6) slot.scrollIntoView({ block: 'start' });
      form.firstChild.focus({ preventScroll: true });
    }
    function done(h, p) { panel('<h2>' + h + '</h2><p class="lead">' + p + '</p>'); }
    function later() { done('Got it.', 'Keep an eye on your texts. You will hear from us soon.'); }
    function booking(note) {
      if (!days || !days.length) { later(); return; }
      panel('<h2>Request received. Now pick a time.</h2><p class="lead">We come to the house, look at it with you and give you a written price. Free.</p><div class="slots">'
        + days.slice(0, 3).map(function (d, i) {
          var day = new Date(d.date + 'T12:00:00').toLocaleDateString('en-US', { weekday: 'long', month: 'short', day: 'numeric' });
          return '<button type="button" class="slot" data-i="' + i + '"><b>' + esc(day) + '</b><span>' + esc(d.time) + '</span></button>';
        }).join('')
        + '</div>' + (note ? '<p class="err" role="alert">' + note + '</p>' : '')
        + '<button type="button" class="skipb">No thanks, just text me</button>');
      [].slice.call(form.querySelectorAll('.slot')).forEach(function (b) {
        b.addEventListener('click', function () { book(days[Number(b.getAttribute('data-i'))], b); });
      });
      form.querySelector('.skipb').addEventListener('click', later);
    }

    function book(day, btnEl) {
      if (!lead || !day) return;
      [].slice.call(form.querySelectorAll('.slot')).forEach(function (b) { b.disabled = true; });
      btnEl.querySelector('span').textContent = 'Booking...';
      fetch('/api/estimate-visit', {
        method: 'POST', headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ first: lead.first, last: lead.last, phone: lead.phone, address: lead.address, service: lead.service, date: day.date, time: day.time })
      })
        .then(function (r) { return r.json().then(function (j) { return { ok: r.ok, j: j }; }); })
        .then(function (res) {
          if (res.ok && res.j && res.j.ok) {
            try { if (window.gtag) { gtag('event', 'conversion', { send_to: 'AW-18069179134/dCX4CJKEtuscEP6Vh6hD', value: 600.0, currency: 'USD' }); gtag('event', 'book_estimate_visit', { lead_source: cfg.source }); } } catch (_) { }
            done('You are on the schedule.', '<b>' + esc(res.j.label || (day.label + ' at ' + day.time)) + '</b><br>A confirmation text is on its way, and Eric will text when he is on the way over.');
          } else if (res.j && res.j.error === 'slot_taken') {
            days = days.filter(function (d) { return d.date !== day.date; });
            var taken = 'That time was just taken. Pick another one, or we will text you.';
            fetch('/api/estimate-visit').then(function (r) { return r.ok ? r.json() : null; })
              .then(function (j) { if (j && j.ok && j.days) days = j.days; booking(taken); })
              .catch(function () { booking(taken); });
          } else { throw new Error('fail'); }
        })
        .catch(function () {
          done('Got it.', 'We could not lock the day in, but your request went through. We will text you to set the time.');
        });
    }

    inst = {
      armOffer: function (name) { urlOffer = name || ''; dropped = false; paintOffer(); },
      clearOffer: function () { dropped = true; paintOffer(); },
      setExtra: function (lines) { extraLines = Array.isArray(lines) ? lines : []; }
    };
  }

  window.KCForm = {
    armOffer: function (n) { if (inst) inst.armOffer(n); },
    clearOffer: function () { if (inst) inst.clearOffer(); },
    setExtra: function (l) { if (inst) inst.setExtra(l); }
  };

  function init() { [].slice.call(document.querySelectorAll('.kc-form-slot')).forEach(mount); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
