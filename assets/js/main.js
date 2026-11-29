/* BZ Chemical — main.js (vanilla, no dependencies)
   The site works without this file; it only adds enhancements. */
(function () {
  'use strict';

  /* ---------- Settings ---------- */
  // WhatsApp: the current site has none. To switch the floating button on,
  // set enabled to true and put the number in international format without
  // "+" or spaces, e.g. "60123456789".
  var WHATSAPP = {
    enabled: false,
    number: '',
    message: 'Hello BZ Chemical, I would like to enquire about your products.'
  };

  var doc = document.documentElement;
  doc.classList.add('bz-js');
  var reduceMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  function $(sel, ctx) { return (ctx || document).querySelector(sel); }
  function $$(sel, ctx) { return Array.prototype.slice.call((ctx || document).querySelectorAll(sel)); }

  /* ---------- Image fallbacks (if an image file is missing) ---------- */
  function markMissing(img) {
    var box = img.closest('[data-img-box]');
    if (box) box.classList.add(box.getAttribute('data-img-box') || 'bz-img-missing');
  }
  $$('img').forEach(function (img) {
    if (img.complete && img.naturalWidth === 0) markMissing(img);
    img.addEventListener('error', function () { markMissing(img); });
  });

  /* ---------- Sticky header state ---------- */
  var header = $('.bz-header');
  var toTop = $('.bz-totop');
  function onScroll() {
    var y = window.pageYOffset || doc.scrollTop;
    if (header) header.classList.toggle('is-scrolled', y > 10);
    if (toTop) toTop.classList.toggle('is-visible', y > 600);
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();
  if (toTop) toTop.addEventListener('click', function () {
    window.scrollTo({ top: 0, behavior: reduceMotion ? 'auto' : 'smooth' });
  });

  /* ---------- Mega menu (desktop) ---------- */
  $$('.bz-nav__item--mega').forEach(function (item) {
    var btn = $('.bz-nav__toggle', item);
    var panel = $('.bz-mega', item);
    if (!btn || !panel) return;
    function open() { item.classList.add('is-open'); btn.setAttribute('aria-expanded', 'true'); }
    function close() { item.classList.remove('is-open'); btn.setAttribute('aria-expanded', 'false'); }
    btn.addEventListener('click', function (e) {
      e.preventDefault();
      item.classList.contains('is-open') ? close() : open();
    });
    item.addEventListener('mouseleave', close);
    document.addEventListener('click', function (e) { if (!item.contains(e.target)) close(); });
    item.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') { close(); btn.focus(); }
    });
    item.addEventListener('focusout', function (e) {
      if (!item.contains(e.relatedTarget)) close();
    });
  });

  /* ---------- Mobile drawer ---------- */
  var drawer = $('#bz-drawer');
  var burger = $('.bz-burger');
  if (drawer && burger) {
    var lastFocus = null;
    var openDrawer = function () {
      lastFocus = document.activeElement;
      drawer.classList.add('is-open');
      drawer.setAttribute('aria-hidden', 'false');
      burger.setAttribute('aria-expanded', 'true');
      document.body.classList.add('bz-lock');
      var first = $('.bz-drawer__close', drawer);
      if (first) setTimeout(function () { first.focus(); }, 50);
    };
    var closeDrawer = function () {
      drawer.classList.remove('is-open');
      drawer.setAttribute('aria-hidden', 'true');
      burger.setAttribute('aria-expanded', 'false');
      document.body.classList.remove('bz-lock');
      if (lastFocus) lastFocus.focus();
    };
    burger.addEventListener('click', openDrawer);
    $$('[data-drawer-close]', drawer).forEach(function (el) { el.addEventListener('click', closeDrawer); });
    drawer.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') closeDrawer();
      if (e.key === 'Tab') { // keep focus inside the drawer
        var f = $$('a, button, summary', drawer).filter(function (el) { return el.offsetParent !== null; });
        if (!f.length) return;
        if (e.shiftKey && document.activeElement === f[0]) { e.preventDefault(); f[f.length - 1].focus(); }
        else if (!e.shiftKey && document.activeElement === f[f.length - 1]) { e.preventDefault(); f[0].focus(); }
      }
    });
    window.addEventListener('resize', function () { if (window.innerWidth >= 1024 && drawer.classList.contains('is-open')) closeDrawer(); });
  }

  /* ---------- Reveal on scroll ---------- */
  var reveals = $$('.bz-reveal');
  if ('IntersectionObserver' in window && !reduceMotion) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('is-visible'); io.unobserve(en.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.05 });
    reveals.forEach(function (el) { io.observe(el); });
  } else {
    reveals.forEach(function (el) { el.classList.add('is-visible'); });
  }

  /* ---------- Hero crossfade (only if more than one slide loads) ---------- */
  var slides = $$('.bz-hero__slide');
  if (slides.length > 1 && !reduceMotion) {
    var ok = slides.filter(function (s) { var i = $('img', s); return !i || !(i.complete && i.naturalWidth === 0); });
    var idx = 0, paused = false, hero = $('.bz-hero');
    if (hero) {
      hero.addEventListener('mouseenter', function () { paused = true; });
      hero.addEventListener('mouseleave', function () { paused = false; });
    }
    if (ok.length > 1) setInterval(function () {
      if (paused || document.hidden) return;
      ok[idx].classList.remove('is-active');
      idx = (idx + 1) % ok.length;
      ok[idx].classList.add('is-active');
    }, 7000);
  }

  /* ---------- Product search (Our Product page) ---------- */
  var search = $('#bz-product-search');
  if (search) {
    var cards = $$('[data-search]');
    var empty = $('#bz-search-empty');
    search.addEventListener('input', function () {
      var q = search.value.trim().toLowerCase();
      var shown = 0;
      cards.forEach(function (c) {
        var hit = !q || c.getAttribute('data-search').indexOf(q) !== -1;
        c.hidden = !hit;
        if (hit) shown++;
      });
      if (empty) empty.classList.toggle('is-visible', shown === 0);
    });
  }

  /* ---------- Jump chips: highlight the product in view ---------- */
  var jumpLinks = $$('.bz-jump a[href^="#"]');
  if (jumpLinks.length && 'IntersectionObserver' in window) {
    var map = {};
    jumpLinks.forEach(function (a) { map[a.getAttribute('href').slice(1)] = a; });
    var jio = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting && map[en.target.id]) {
          jumpLinks.forEach(function (a) { a.classList.remove('is-active'); });
          map[en.target.id].classList.add('is-active');
        }
      });
    }, { rootMargin: '-35% 0px -55% 0px' });
    Object.keys(map).forEach(function (id) { var el = document.getElementById(id); if (el) jio.observe(el); });
  }

  /* ---------- Enquiry form: pre-fill, validation, anti-bot time ---------- */
  var form = $('#bz-enquiry-form');
  if (form) {
    var params = new URLSearchParams(window.location.search);
    var typeMap = { catalogue: 'Request Catalogue', quotation: 'Request Quotation', specification: 'Specification' };
    (params.get('type') || '').split(',').forEach(function (t) {
      var v = typeMap[t.trim().toLowerCase()];
      if (!v) return;
      var box = form.querySelector('input[name="type[]"][value="' + v + '"]');
      if (box) box.checked = true;
    });
    var product = params.get('product');
    var subject = form.querySelector('[name="subject"]');
    if (product && subject && !subject.value) subject.value = 'Enquiry: ' + product.slice(0, 120);
    if (params.get('error')) { var al = $('#bz-form-alert'); if (al) al.hidden = false; }
    var ts = form.querySelector('[name="ts"]');
    if (ts) ts.value = Math.floor(Date.now() / 1000);

    var emailRe = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
    var validate = function (field) {
      var wrap = field.closest('.bz-field');
      if (!wrap) return true;
      var val = field.value.trim();
      var valid = true;
      if (field.required && !val) valid = false;
      else if (field.type === 'email' && val && !emailRe.test(val)) valid = false;
      wrap.classList.toggle('is-invalid', !valid);
      field.setAttribute('aria-invalid', valid ? 'false' : 'true');
      return valid;
    };
    var fields = $$('input[required], textarea[required]', form);
    fields.forEach(function (f) {
      f.addEventListener('blur', function () { validate(f); });
      f.addEventListener('input', function () { if (f.closest('.bz-field.is-invalid')) validate(f); });
    });
    form.addEventListener('submit', function (e) {
      var firstBad = null;
      fields.forEach(function (f) { if (!validate(f) && !firstBad) firstBad = f; });
      if (firstBad) { e.preventDefault(); firstBad.focus(); return; }
      var btn = form.querySelector('[type="submit"]');
      if (btn) { btn.disabled = true; btn.setAttribute('aria-busy', 'true'); btn.firstChild && (btn.firstChild.textContent = 'Sending… '); }
    });
  }

  /* ---------- Footer year ---------- */
  $$('[data-year]').forEach(function (el) { el.textContent = new Date().getFullYear(); });

  /* ---------- Optional WhatsApp button ---------- */
  var wa = $('.bz-wa');
  if (wa && WHATSAPP.enabled && WHATSAPP.number) {
    wa.href = 'https://wa.me/' + WHATSAPP.number + '?text=' + encodeURIComponent(WHATSAPP.message);
    wa.classList.add('is-enabled');
  }
})();
