/* Auto Body Repair: menu, sticky quote button, gallery, reels, quote form. No dependencies. */
(function () {
  'use strict';

  // TODO: replace [PHONE] with the shop's real number (call + text), digits only is fine, e.g. '+17135551234'.
  var CONTACT = { phone: '[PHONE]', email: '026mdc@autobodyr.com' };

  var doc = document, body = doc.body;
  var $ = function (s, c) { return (c || doc).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || doc).querySelectorAll(s)); };

  /* Mobile menu */
  var menuBtn = $('.menu-btn');
  function setMenu(open) {
    body.classList.toggle('menu-open', open);
    menuBtn.setAttribute('aria-expanded', String(open));
    menuBtn.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
  }
  if (menuBtn) {
    menuBtn.addEventListener('click', function () { setMenu(!body.classList.contains('menu-open')); });
    $$('#mnav a').forEach(function (a) { a.addEventListener('click', function () { setMenu(false); }); });
    doc.addEventListener('keydown', function (e) { if (e.key === 'Escape') setMenu(false); });
  }

  /* Floating "Get a free quote" (desktop): visible after the hero, hidden when the form is on screen */
  var fab = $('#fab'), hero = $('.hero'), quote = $('#quote');
  if (fab && 'IntersectionObserver' in window) {
    var pastHero = false, atQuote = false;
    var upd = function () { fab.classList.toggle('show', pastHero && !atQuote); };
    new IntersectionObserver(function (e) { pastHero = !e[0].isIntersecting; upd(); }).observe(hero);
    new IntersectionObserver(function (e) { atQuote = e[0].isIntersecting; upd(); }, { threshold: 0.15 }).observe(quote);
  }

  /* "Start an insurance quote" pre-selects Yes */
  $$('[data-insurance]').forEach(function (a) {
    a.addEventListener('click', function () {
      var r = $('input[name="insurance"][value="Yes"]');
      if (r) r.checked = true;
    });
  });

  /* Gallery: filters, show all, lightbox */
  var gal = $('#gal'), more = $('#gal-more');
  if (gal) {
    var items = $$('.g', gal);
    if (more) more.addEventListener('click', function () {
      gal.classList.remove('collapsed');
      more.parentNode.hidden = true;
    });
    $$('.filters button').forEach(function (b) {
      b.addEventListener('click', function () {
        var f = b.getAttribute('data-f');
        $$('.filters button').forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); });
        if (f !== 'all') { gal.classList.remove('collapsed'); if (more) more.parentNode.hidden = true; }
        items.forEach(function (g) { g.hidden = f !== 'all' && g.getAttribute('data-cat') !== f; });
      });
    });
    var lb = $('#lb');
    if (lb && typeof lb.showModal === 'function') {
      var lbImg = $('img', lb), lbCap = $('p', lb);
      items.forEach(function (g) {
        g.addEventListener('click', function () {
          var img = $('img', g);
          lbImg.src = g.getAttribute('data-full');
          lbImg.alt = img.alt;
          lbCap.textContent = img.alt;
          lb.showModal();
        });
      });
      $('.lb-x', lb).addEventListener('click', function () { lb.close(); });
      lb.addEventListener('click', function (e) { if (e.target === lb) lb.close(); });
      lb.addEventListener('close', function () { lbImg.removeAttribute('src'); });
    }
  }

  /* Click-to-play reels (no download until clicked) */
  $$('.reel').forEach(function (r) {
    r.addEventListener('click', function () {
      if (r.classList.contains('playing')) return;
      var v = doc.createElement('video');
      v.src = r.getAttribute('data-video');
      v.controls = true; v.playsInline = true; v.muted = true; v.autoplay = true; v.loop = true;
      v.setAttribute('playsinline', '');
      var poster = $('img', r);
      if (poster) v.poster = poster.currentSrc || poster.src;
      r.classList.add('playing');
      r.replaceChildren(v);
      var p = v.play(); if (p && p.catch) p.catch(function () {});
    });
  });

  /* Quote form: builds the message, then lets the customer send it by text (with photos) or email */
  var form = $('#quote-form');
  if (form) {
    var smsHref = function (bodyText) {
      return 'sms:' + CONTACT.phone + '?&body=' + encodeURIComponent(bodyText);
    };
    var message = '';
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!form.checkValidity()) {
        var bad = form.querySelector(':invalid');
        form.reportValidity();
        if (bad) bad.focus();
        return;
      }
      var d = new FormData(form);
      var vehicle = [d.get('year'), d.get('make'), d.get('model')].map(function (s) { return String(s || '').trim(); }).join(' ');
      var lines = [
        'Quote request (website)',
        'Name: ' + d.get('name'),
        'Phone: ' + d.get('phone'),
        'Vehicle: ' + vehicle,
        'Damage: ' + d.get('damage'),
        'Insurance claim: ' + d.get('insurance')
      ];
      var desc = String(d.get('desc') || '').trim();
      if (desc) lines.push('Details: ' + desc);
      message = lines.join('\n');
      $('#q-summary').textContent = message;
      $('#send-sms').href = smsHref(message + '\n\nPhotos of the damage attached:');
      $('#send-mail').href = 'mailto:' + CONTACT.email + '?subject=' + encodeURIComponent('Quote request: ' + vehicle) + '&body=' + encodeURIComponent(message + '\n\n(Please attach photos of the damage.)');
      form.classList.add('done');
      form.scrollIntoView({ behavior: 'smooth', block: 'start' });
      $('#send-sms').focus({ preventScroll: true });
    });
    $('#q-edit').addEventListener('click', function () { form.classList.remove('done'); $('#q-name').focus(); });
    $('#q-copy').addEventListener('click', function (e) {
      var btn = e.currentTarget;
      if (navigator.clipboard) navigator.clipboard.writeText(message).then(function () { btn.textContent = 'Copied'; });
    });
  }
})();
