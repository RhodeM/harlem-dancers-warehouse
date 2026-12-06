"""Motion layer for both looks (see the 'HDW website: motion and delight proposal' doc).

Sprint 1 (shared): class finder answers visibly (FLIP + sliding highlight + rolling count), phone bar that
knows its place, press/hover/focus states, smooth FAQ answers, photos that arrive gracefully, teacher filter
reflow, section entrances. Everything respects prefers-reduced-motion and only animates transform/opacity.

The page runtime (dcrt.js) rebuilds #dc-root on every state change and fires dc:before / dc:after around it,
so this layer snapshots positions before and animates from them after.
"""
import json, os, re
from videos import player_map

HERE = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- CSS
CSS = """
html.m-on{--m-fast:160ms;--m-mid:260ms;--m-ease:cubic-bezier(.2,.7,.2,1)}
html.m-on.look-b{--m-fast:200ms;--m-mid:320ms;--m-ease:cubic-bezier(.34,1.32,.5,1)}
/* press, hover, focus */
html.m-on #dc-root button,html.m-on #dc-root a{transition:transform var(--m-fast) var(--m-ease),background-color var(--m-fast),color var(--m-fast),box-shadow var(--m-fast),outline-offset var(--m-fast)}
html.m-on #dc-root button:active,html.m-on #dc-root a[style*="padding"]:active{transform:scale(.97)}
html.m-on #dc-root :focus-visible{outline-offset:4px}
html.m-on #dc-root .m-arrow{display:inline-block;transition:transform var(--m-fast) var(--m-ease)}
html.m-on #dc-root a:hover .m-arrow,html.m-on #dc-root button:hover .m-arrow,html.m-on #dc-root a:focus-visible .m-arrow{transform:translateX(4px)}
/* photos arrive gracefully: a soft color first, then the photo fades in */
html.m-on #dc-root img.m-img{opacity:0;transition:opacity .45s ease}
html.m-on #dc-root img.m-img.m-in{opacity:1}
/* FAQ: the plus turns to a close mark */
html.m-on #dc-root details summary>span:last-child{display:inline-block;transition:transform var(--m-mid) var(--m-ease)}
html.m-on #dc-root details[open] summary>span:last-child{transform:rotate(45deg)}
/* section entrances (only below the fold, once) */
html.m-on .m-rev{opacity:0;transform:translateY(12px)}
html.m-on .m-rev.m-shown{opacity:1;transform:none;transition:opacity .5s ease,transform .5s var(--m-ease)}
/* phone bar: slides up once the hero's own buttons have scrolled away, hides while scrolling down */
@media (max-width:760px){
html.m-on #dc-root header nav+div{transition:transform .28s var(--m-ease)}
html.m-on.m-bar-off #dc-root header nav+div{transform:translateY(115%)}
}
/* the sliding highlight and leaving items */
.m-ghost{position:absolute;pointer-events:none;z-index:40;margin:0}
@media (prefers-reduced-motion:reduce){
html.m-on .m-rev{opacity:1!important;transform:none!important}
html.m-on #dc-root button:active,html.m-on #dc-root a:active{transform:none}
html.m-on #dc-root a:hover .m-arrow{transform:none}
html.m-on #dc-root details summary>span:last-child{transition:none}
}
"""

# ---------------------------------------------------------------- JS
JS = r"""
(function () {
  var D = document.documentElement, RM = window.matchMedia('(prefers-reduced-motion: reduce)');
  function calm() { return RM.matches; }
  D.classList.add('m-on');
  var root = document.getElementById('dc-root');
  var COLORS = window.__imgc || {};
  var first = true, snap = null, revealed = {};

  function sig(el) { // a stable address for an element across re-renders
    var p = [], n = el;
    while (n && n !== root) { var i = 0, s = n; while ((s = s.previousElementSibling)) i++; p.push(n.tagName + i); n = n.parentElement; }
    return p.reverse().join('/');
  }
  function absRect(el) { var r = el.getBoundingClientRect(); return { x: r.left + scrollX, y: r.top + scrollY, w: r.width, h: r.height }; }
  function anim(el, kf, opt) { try { return el.animate(kf, opt); } catch (e) { return null; } }
  var EASE = 'cubic-bezier(.2,.7,.2,1)', SPRING = 'cubic-bezier(.34,1.32,.5,1)';
  function ease() { return D.classList.contains('look-b') ? SPRING : EASE; }
  function B_LOOK() { return D.classList.contains('look-b'); }

  // ---------- before a re-render: remember where things were
  document.addEventListener('dc:before', function () {
    snap = { keys: {}, clones: {}, pressed: {}, counts: {} };
    root.querySelectorAll('[data-key]').forEach(function (el) {
      var k = el.getAttribute('data-key'), cs = getComputedStyle(el); snap.keys[k] = absRect(el);
      el.style.fontFamily = cs.fontFamily; el.style.color = cs.color; el.style.fontSize = cs.fontSize; el.style.lineHeight = cs.lineHeight;
      snap.clones[k] = el;
    });
    root.querySelectorAll('[aria-pressed="true"]').forEach(function (el) {
      var g = el.parentElement; snap.pressed[sig(g)] = { r: absRect(el), bg: getComputedStyle(el).backgroundColor, rad: getComputedStyle(el).borderRadius };
    });
    root.querySelectorAll('[data-m="count"]').forEach(function (el, i) { snap.counts[i] = el.textContent; });
  });

  // ---------- after every render
  document.addEventListener('dc:after', function () {
    decorate();
    if (first) { first = false; setupReveal(); return; }
    if (!snap || calm() || D.classList.contains('m-quiet')) { snap = null; return; }
    var s = snap; snap = null;
    // 1. items that stay slide to their new place; new ones rise in; leaving ones fade where they were
    var seen = {}, born = 0;
    root.querySelectorAll('[data-key]').forEach(function (el) {
      var k = el.getAttribute('data-key'); seen[k] = 1; var o = s.keys[k], n = absRect(el);
      if (o) {
        var dx = o.x - n.x, dy = o.y - n.y;
        if (Math.abs(dx) > 1 || Math.abs(dy) > 1) anim(el, [{ transform: 'translate(' + dx + 'px,' + dy + 'px)' }, { transform: 'none' }], { duration: 320, easing: ease() });
      } else {
        anim(el, B_LOOK() ? [{ opacity: 0, transform: 'scale(.94)' }, { opacity: 1, transform: 'none' }] : [{ opacity: 0, transform: 'translateY(10px)' }, { opacity: 1, transform: 'none' }], { duration: 300, delay: 90 + 35 * born++, easing: ease(), fill: 'backwards' });
      }
    });
    Object.keys(s.clones).forEach(function (k) {
      if (seen[k]) return;
      var r = s.keys[k], c = s.clones[k];
      if (r.y + r.h < scrollY - 50 || r.y > scrollY + innerHeight + 50) return;
      c.classList.add('m-ghost'); c.removeAttribute('data-key');
      c.style.left = r.x + 'px'; c.style.top = r.y + 'px'; c.style.width = r.w + 'px'; c.style.height = r.h + 'px';
      document.body.appendChild(c);
      var a = anim(c, [{ opacity: 1 }, { opacity: 0 }], { duration: 80, easing: 'ease-out', fill: 'forwards' });
      if (a) a.onfinish = function () { c.remove(); }; else c.remove();
    });
    // 2. the selected chip's highlight slides from the old choice to the new one
    root.querySelectorAll('[aria-pressed="true"]').forEach(function (el) {
      var o = s.pressed[sig(el.parentElement)]; if (!o) return;
      var n = absRect(el); if (Math.abs(o.r.x - n.x) < 2 && Math.abs(o.r.y - n.y) < 2) return;
      var g = document.createElement('div'); g.className = 'm-ghost';
      g.style.cssText += ';left:' + o.r.x + 'px;top:' + o.r.y + 'px;width:' + o.r.w + 'px;height:' + o.r.h + 'px;background:' + o.bg + ';border-radius:' + o.rad;
      document.body.appendChild(g);
      var a = anim(g, [
        { transform: 'translate(0,0)', width: o.r.w + 'px', height: o.r.h + 'px', opacity: 1 },
        { transform: 'translate(' + (n.x - o.r.x) + 'px,' + (n.y - o.r.y) + 'px)', width: n.w + 'px', height: n.h + 'px', opacity: 1, offset: .65 },
        { transform: 'translate(' + (n.x - o.r.x) + 'px,' + (n.y - o.r.y) + 'px)', width: n.w + 'px', height: n.h + 'px', opacity: 0 }
      ], { duration: 300, easing: ease() });
      if (a) a.onfinish = function () { g.remove(); }; else g.remove();
    });
    // 3. the count label rolls to its new value
    root.querySelectorAll('[data-m="count"]').forEach(function (el, i) {
      if (s.counts[i] != null && s.counts[i] !== el.textContent) anim(el, [{ opacity: 0, transform: 'translateY(60%)' }, { opacity: 1, transform: 'none' }], { duration: 260, easing: ease() });
    });
  });

  // ---------- small touches applied after each render
  function decorate() {
    // arrows that nudge forward on hover
    root.querySelectorAll('a,button').forEach(function (b) {
      if (b.querySelector('.m-arrow')) return;
      var w = document.createTreeWalker(b, NodeFilter.SHOW_TEXT), t;
      while ((t = w.nextNode())) {
        var i = t.data.search(/[→↗]\s*$/); if (i < 0) continue;
        var sp = document.createElement('span'); sp.className = 'm-arrow'; sp.textContent = t.data.slice(i).trim();
        t.data = t.data.slice(0, i); t.parentNode.insertBefore(sp, t.nextSibling); break;
      }
    });
    // photos: a soft color while loading, then a fade
    var heroSec = root.querySelector('section');
    root.querySelectorAll('img').forEach(function (im) {
      if (im.complete && im.naturalWidth) return;
      if (heroSec && heroSec.contains(im)) { var hc = COLORS[im.getAttribute('src')]; if (hc) im.style.backgroundColor = hc; return; }
      var c = COLORS[im.getAttribute('src')]; if (c && !im.style.backgroundColor) im.style.backgroundColor = c;
      im.classList.add('m-img');
      im.addEventListener('load', function () { im.classList.add('m-in'); }, { once: true });
      im.addEventListener('error', function () { im.classList.add('m-in'); }, { once: true });
    });
  }

  // ---------- section entrances: below the fold only, once per element
  var io = null, pending = [];
  function targets() {
    return Array.from(root.querySelectorAll('section h2, section h3, section article, section li, section [data-key], section img, section figure, section details, footer > div > *'))
      .filter(function (el) { return !el.closest('header') && !el.closest('.m-rev') && !(innerWidth <= 760 && (el.closest('[data-key^="t-"]') || el.closest('[data-m="vrow"]'))); });
  }
  function setupReveal() {
    if (!('IntersectionObserver' in window) || calm()) return;
    io = new IntersectionObserver(function (es) {
      var t = 0;
      es.forEach(function (e) {
        if (!e.isIntersecting) return;
        var el = e.target; io.unobserve(el); revealed[sig(el)] = 1;
        setTimeout(function () { el.classList.add('m-shown'); }, 40 * t++);
      });
    }, { rootMargin: '0px 0px -8% 0px' });
    var fold = innerHeight;
    targets().forEach(function (el) {
      if (el.getBoundingClientRect().top < fold) { revealed[sig(el)] = 1; return; }
      el.classList.add('m-rev'); io.observe(el);
    });
    document.addEventListener('dc:after', function () { // after a re-render: keep what was shown, watch the rest
      targets().forEach(function (el) {
        if (revealed[sig(el)] || el.getBoundingClientRect().top < innerHeight) { revealed[sig(el)] = 1; return; }
        el.classList.add('m-rev'); io.observe(el);
      });
    });
  }

  // ---------- FAQ answers open and close smoothly
  document.addEventListener('click', function (e) {
    var sm = e.target.closest && e.target.closest('#dc-root details > summary'); if (!sm || calm()) return;
    var d = sm.parentElement, body = d.querySelector(':scope > :not(summary)'); if (!body) return;
    e.preventDefault();
    if (!d.open) {
      d.open = true; var h = body.offsetHeight;
      anim(body, [{ height: '0px', opacity: 0, overflow: 'hidden' }, { height: h + 'px', opacity: 1, overflow: 'hidden' }], { duration: 280, easing: EASE });
    } else {
      var h2 = body.offsetHeight, a = anim(body, [{ height: h2 + 'px', opacity: 1, overflow: 'hidden' }, { height: '0px', opacity: 0, overflow: 'hidden' }], { duration: 220, easing: 'ease-in' });
      if (a) a.onfinish = function () { d.open = false; }; else d.open = false;
    }
  }, true);

  // ---------- phone bar: hidden until the hero's buttons are gone, then hides on the way down
  var lastY = scrollY, heroEnd = 0;
  function measureHero() { var s = root.querySelector('section'); heroEnd = s ? s.offsetTop + s.offsetHeight * .7 : 400; }
  function bar() {
    if (innerWidth > 760) { D.classList.remove('m-bar-off'); return; }
    var y = scrollY, down = y > lastY + 4, up = y < lastY - 4;
    if (y < heroEnd) D.classList.add('m-bar-off');
    else if (down) D.classList.add('m-bar-off');
    else if (up) D.classList.remove('m-bar-off');
    if (Math.abs(y - lastY) > 4) lastY = y;
  }
  addEventListener('scroll', bar, { passive: true });
  addEventListener('resize', function () { measureHero(); bar(); });
  document.addEventListener('dc:after', function () { if (!heroEnd) { measureHero(); D.classList.add('m-bar-off'); bar(); } });
  RM.addEventListener && RM.addEventListener('change', function () { root.querySelectorAll('.m-rev').forEach(function (el) { el.classList.add('m-shown'); }); });
})();
"""


CSS2 = """
/* ---------- sprint 2: Look A stage cues */
html.m-on.look-a #dc-root img[style*="grayscale"]{transition:filter .6s ease}
html.m-on.look-a #dc-root article:hover img[style*="grayscale"],html.m-on.look-a #dc-root .m-color img[style*="grayscale"],html.m-on.look-a #dc-root [data-key]:hover img[style*="grayscale"]{filter:none!important}
html.m-on.look-a .m-tape{position:relative;border-top-color:transparent!important}
html.m-on.look-a .m-tape::before{content:"";position:absolute;left:0;right:0;top:-2px;height:2px;background:#141414;transform:scaleX(0);transform-origin:left}
html.m-on.look-a .m-tape.m-taped::before{transform:none;transition:transform .7s cubic-bezier(.2,.7,.2,1)}
html.m-on.look-a .m-bar{transform:scaleX(0);transform-origin:left}
html.m-on.look-a .m-bar.m-taped{transform:none;transition:transform .6s cubic-bezier(.2,.7,.2,1)}
.m-ticker{overflow:hidden;white-space:nowrap;border-top:1px solid #3A3835;border-bottom:1px solid #3A3835;background:#141414;color:#F5F3EE;font-family:'Big Shoulders Display',sans-serif;font-weight:900;font-size:22px;text-transform:uppercase;letter-spacing:.06em;padding:12px 0}
.m-ticker>div{display:inline-block;animation:m-tick 48s linear infinite;padding-left:0}
.m-ticker:hover>div{animation-play-state:paused}
.m-ticker i{font-style:normal;color:#DA2A2F;padding:0 18px}
@keyframes m-tick{from{transform:translateX(0)}to{transform:translateX(-50%)}}
/* ---------- sprint 2: Look B stage light and rhythm */
html.m-on.look-b .m-stage{filter:brightness(.38) saturate(.8)}
html.m-on.look-b .m-stage.m-lit{filter:none;transition:filter .9s ease-out}
html.m-on.look-b #dc-root button[style*="999px"]:active{transform:scale(.92)}
html.m-on.look-b #dc-root button[style*="999px"]{transition:transform .32s cubic-bezier(.34,1.56,.5,1),background-color .2s,color .2s}
.m-burst{position:absolute;width:10px;height:10px;border-radius:50%;pointer-events:none;z-index:45}
.m-check{display:inline-block;width:20px;height:20px;vertical-align:-4px;margin-right:8px}
.m-check path{stroke-dasharray:24;stroke-dashoffset:24;animation:m-draw .45s .1s ease-out forwards}
@keyframes m-draw{to{stroke-dashoffset:0}}
/* timeline progress line, both looks */
.m-tlwrap{position:relative}
.m-tl{position:absolute;left:-18px;top:0;bottom:0;width:3px;border-radius:2px;background:rgba(0,0,0,.08);pointer-events:none}
.m-tl i{display:block;width:100%;height:100%;border-radius:2px;transform-origin:top;transform:scaleY(0)}
html.look-a .m-tl i{background:#DA2A2F}
html.look-b .m-tl i{background:linear-gradient(#FFB59A,#4FC3C9,#F7B3CF,#A8DE9A,#F28B4B,#8DB8FF,#C4A8FF)}
@media (max-width:760px){.m-tl{left:-10px;width:2px}}
@media (prefers-reduced-motion:reduce){
.m-ticker>div{animation:none}
html.m-on.look-b .m-stage{filter:none}
html.m-on.look-a .m-tape::before,html.m-on.look-a .m-bar{transform:none}
.m-check path{animation:none;stroke-dashoffset:0}
}
"""

JS2 = r"""
(function () {
  var D = document.documentElement, RM = window.matchMedia('(prefers-reduced-motion: reduce)'), root = document.getElementById('dc-root');
  var A = D.classList.contains('look-a'), B = D.classList.contains('look-b');
  function calm() { return RM.matches; }
  function anim(el, kf, o) { try { return el.animate(kf, o); } catch (e) { return null; } }
  function once(k) { try { if (sessionStorage.getItem(k)) return false; sessionStorage.setItem(k, '1'); } catch (e) {} return true; }
  function sig(el) { var p = [], n = el; while (n && n !== root) { var i = 0, s = n; while ((s = s.previousElementSibling)) i++; p.push(n.tagName + i); n = n.parentElement; } return p.reverse().join('/'); }
  var done = {}, io = ('IntersectionObserver' in window) ? new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (!e.isIntersecting) return; io.unobserve(e.target); var f = e.target.__mfn; e.target.__mfn = null; if (f) f(e.target); });
  }, { rootMargin: '0px 0px -10% 0px' }) : null;
  function onReveal(el, key, fn, pre) { // run fn once per page view when el first comes into view
    var k = key + sig(el); if (done[k]) { fn(el, true); return; }
    done[k] = 1; if (pre) pre(el);
    if (!io || calm()) { fn(el, true); return; }
    el.__mfn = function (x) { fn(x, false); }; io.observe(el);
  }
  var path = (document.documentElement.getAttribute('data-page') || location.pathname.replace(/^.*\//, ''));
  var firstRender = true;

  function hero() {
    var sec = root.querySelector('section'); if (!sec) return;
    if (A && /home/.test(path)) {               // stencil headline
      var h1 = sec.querySelector('h1'); if (!h1 || h1.__m) return; h1.__m = 1;
      if (calm() || !once('m-a-hero')) return;
      var lines = [[]], ch = Array.from(h1.childNodes);
      ch.forEach(function (n) { if (n.nodeName === 'BR') lines.push([]); else lines[lines.length - 1].push(n); });
      h1.textContent = '';
      lines.forEach(function (ns, i) {
        var sp = document.createElement('span'); sp.style.display = 'block'; ns.forEach(function (n) { sp.appendChild(n); }); h1.appendChild(sp);
        anim(sp, [{ clipPath: 'inset(0 100% 0 0)' }, { clipPath: 'inset(0 0 0 0)' }], { duration: 260, delay: 80 + i * 170, easing: 'cubic-bezier(.7,0,.3,1)', fill: 'backwards' });
      });
    }
    if (B && /home/.test(path) && !calm() && once('m-b-hero')) {   // collage settles like prints on a table
      var ims = Array.from(sec.querySelectorAll('img')).map(function (im) { return im.parentElement; }).slice(0, 3);
      ims.forEach(function (c, i) {
        anim(c, [{ opacity: 0, transform: 'translateY(-18px) rotate(' + (i % 2 ? 3 : -3) + 'deg)' }, { opacity: 1, transform: 'none' }], { duration: 520, delay: 120 + i * 140, easing: 'cubic-bezier(.34,1.32,.5,1)', fill: 'backwards' });
      });
    }
    if (B && /story/.test(path) && !calm() && once('m-b-then')) {   // "Then" slides in over "Now" (one time only, no parallax)
      var lab = Array.from(sec.querySelectorAll('span')).filter(function (s) { return s.textContent.trim() === 'Then'; })[0];
      var card = lab && lab.parentElement;
      if (card) anim(card, [{ opacity: 0, transform: 'translate(-12px,28px) rotate(-6deg)' }, { opacity: 1, transform: 'none' }], { duration: 620, delay: 350, easing: 'cubic-bezier(.34,1.32,.5,1)', fill: 'backwards' });
    }
  }

  function header() {
    var h = root.querySelector('header'); if (!h) return;
    var home = h.querySelector('a[href$="home.html"]');
    if (A && home && !calm() && firstRender && once('m-a-logo')) {   // logo cue
      anim(home, [{ clipPath: 'inset(0 100% 0 0)', opacity: .2 }, { clipPath: 'inset(0 0 0 0)', opacity: 1 }], { duration: 420, easing: 'cubic-bezier(.7,0,.3,1)' });
    }
    if (B) {   // seven dots keep one beat
      var dots = null;
      h.querySelectorAll('span').forEach(function (s) { if (!dots && s.children.length >= 5 && Array.from(s.children).every(function (c) { return /50%/.test(c.getAttribute('style') || ''); })) dots = s; });
      if (!dots) return;
      var beat = function () { if (calm()) return; Array.from(dots.children).forEach(function (d, i) { anim(d, [{ transform: 'none' }, { transform: 'translateY(-6px)' }, { transform: 'none' }], { duration: 360, delay: i * 70, easing: 'cubic-bezier(.34,1.56,.5,1)' }); }); };
      if (firstRender && once('m-b-dots')) setTimeout(beat, 400);
      var link = dots.closest('a') || dots; if (!link.__beat) { link.__beat = 1; link.addEventListener('mouseenter', beat); }
      window.__mBeat = beat;
    }
  }

  function signature() {
    // Look A: floor tape, black and white to color, mono labels type on, style ticker
    if (A) {
      root.querySelectorAll('[style*="border-top:2px solid #141414"]').forEach(function (el) {
        if (el.closest('header') || el.closest('[data-key^="t-"]')) return;
        onReveal(el, 'tape', function (x) { x.classList.add('m-tape', 'm-taped'); }, function (x) { x.classList.add('m-tape'); });
      });
      root.querySelectorAll('div[style*="height:6px"][style*="#DA2A2F"]').forEach(function (el) {
        if (el.closest('[data-key^="t-"]')) return;
        onReveal(el, 'bar', function (x) { x.classList.add('m-bar', 'm-taped'); }, function (x) { x.classList.add('m-bar'); });
      });
      if (matchMedia('(hover: none)').matches) root.querySelectorAll('img[style*="grayscale"]').forEach(function (im) {
        var card = im.closest('article,[data-key]') || im.parentElement;
        onReveal(card, 'color', function (x, quiet) { if (quiet) return; x.classList.add('m-color'); setTimeout(function () { x.classList.remove('m-color'); }, 1600); });
      });
      root.querySelectorAll('span,div,p').forEach(function (el) {
        var st = el.getAttribute('style') || ''; if (!/JetBrains Mono/.test(st) || el.children.length) return;
        var t = el.textContent.trim(); if (t.length < 3 || t.length > 40 || t !== t.toUpperCase() || /\{\{/.test(t)) return;
        onReveal(el, 'type', function (x, quiet) {
          if (quiet || calm()) return;
          var full = x.textContent, n = 0; x.setAttribute('aria-label', full); x.style.minWidth = x.offsetWidth + 'px'; x.style.minHeight = x.offsetHeight + 'px'; x.style.boxSizing = 'border-box';
          var tm = setInterval(function () { n += 1; x.textContent = full.slice(0, n); if (n >= full.length) { clearInterval(tm); x.removeAttribute('aria-label'); x.style.minWidth = ''; x.style.minHeight = ''; } }, 22);
        });
      });
      var ft = root.querySelector('footer');
      if (ft && !ft.previousElementSibling?.classList?.contains('m-ticker')) {
        var styles = ['Tap', 'Ballet', 'Hip-Hop & House', 'African', 'Creative', 'Tumbling', 'Drum'], row = '';
        for (var k = 0; k < 4; k++) styles.forEach(function (s2) { row += s2 + '<i>•</i>'; });
        var tk = document.createElement('div'); tk.className = 'm-ticker'; tk.setAttribute('aria-hidden', 'true'); tk.innerHTML = '<div>' + row + row + '</div>';
        ft.parentNode.insertBefore(tk, ft);
      }
    }
    // Look B: stages light up as they come into view
    if (B) {
      root.querySelectorAll('[style*="radial-gradient"]').forEach(function (el) {
        if (el.closest('header')) return;
        onReveal(el, 'stage', function (x) { x.classList.add('m-stage', 'm-lit'); }, function (x) { x.classList.add('m-stage'); });
      });
    }
    // both: story timeline line draws with the scroll, years roll forward
    root.querySelectorAll('[data-m="timeline"]').forEach(function (ol) {
      if (!ol.querySelector('.m-tl')) { ol.classList.add('m-tlwrap'); var t = document.createElement('div'); t.className = 'm-tl'; t.setAttribute('aria-hidden', 'true'); t.innerHTML = '<i></i>'; ol.appendChild(t); }
      var prev = null;
      Array.from(ol.children).forEach(function (li) {
        var y = li.querySelector('span'); if (!y) return; var m = /^(\d{4})$/.exec(y.textContent.trim());
        if (!m) return; var to = +m[1], from = prev || to - 5; prev = to;
        onReveal(y, 'year', function (x, quiet) {
          if (quiet || calm()) return; var t0 = performance.now(), dur = 700;
          (function step(t) { var p = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - p, 3); x.textContent = String(Math.round(from + (to - from) * e)); if (p < 1) requestAnimationFrame(step); })(t0);
        });
      });
    });
    // both: "35 years" counts up
    root.querySelectorAll('p').forEach(function (p) {
      if (p.__mnum) return; p.__mnum = 1;
      var w = document.createTreeWalker(p, NodeFilter.SHOW_TEXT), t;
      while ((t = w.nextNode())) {
        var m = /\b(\d{2,3})( years)/.exec(t.data); if (!m) continue;
        var sp = document.createElement('span'); sp.textContent = m[1]; sp.className = 'm-num';
        var after = t.splitText(m.index); after.data = after.data.slice(m[1].length); t.parentNode.insertBefore(sp, after);
        var to = +m[1];
        onReveal(sp, 'num', function (x, quiet) {
          if (quiet || calm()) return; var t0 = performance.now();
          (function step(tt) { var q = Math.min(1, (tt - t0) / 900); x.textContent = String(Math.round(to * (1 - Math.pow(1 - q, 3)))); if (q < 1) requestAnimationFrame(step); })(t0);
        });
        break;
      }
    });
  }

  function timelineScroll() {
    root.querySelectorAll('[data-m="timeline"] .m-tl i').forEach(function (i) {
      var ol = i.parentElement.parentElement, r = ol.getBoundingClientRect();
      var p = calm() ? 1 : Math.max(0, Math.min(1, (innerHeight * .75 - r.top) / r.height));
      i.style.transform = 'scaleY(' + p.toFixed(3) + ')';
    });
  }
  addEventListener('scroll', timelineScroll, { passive: true });

  // a thank-you: a check that draws itself (+ a burst of the seven colors in Look B)
  var statuses = 0;
  document.addEventListener('dc:before', function () { statuses = root.querySelectorAll('[role="status"]').length; });
  function thanks() {
    var st = root.querySelectorAll('[role="status"]');
    if (firstRender || st.length <= statuses) return;
    var el = st[st.length - 1];
    el.insertAdjacentHTML('afterbegin', '<svg class="m-check" viewBox="0 0 20 20" aria-hidden="true"><path d="M3 10.5l4.5 4.5L17 5.5" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>');
    if (!B || calm()) return;
    var r = el.getBoundingClientRect(), cx = r.left + scrollX + 12, cy = r.top + scrollY + r.height / 2;
    ['#FFB59A', '#4FC3C9', '#F7B3CF', '#A8DE9A', '#F28B4B', '#8DB8FF', '#C4A8FF'].forEach(function (c, i) {
      var d = document.createElement('i'); d.className = 'm-burst'; d.style.cssText += ';left:' + cx + 'px;top:' + cy + 'px;background:' + c;
      document.body.appendChild(d); var ang = (i / 7) * Math.PI * 2 - Math.PI / 2, dist = 46;
      var a = anim(d, [{ transform: 'translate(-50%,-50%) scale(.4)', opacity: 1 }, { transform: 'translate(calc(-50% + ' + Math.cos(ang) * dist + 'px),calc(-50% + ' + Math.sin(ang) * dist + 'px)) scale(1)', opacity: 0 }], { duration: 600, easing: 'cubic-bezier(.2,.7,.2,1)', fill: 'forwards' });
      if (a) a.onfinish = function () { d.remove(); }; else d.remove();
    });
  }

  document.addEventListener('dc:after', function () {
    hero(); header(); signature(); thanks(); timelineScroll();
    if (B && !firstRender && window.__mBeat && /classes|home|phone/.test(path)) window.__mBeat();
    firstRender = false;
  });
})();
"""


# The 2027 recital countdown turns on when this is set (ISO date and time, New York time), e.g. '2027-06-19T17:00'.
RECITAL_START = ''

# Saturday schedule, for "Happening now" (same data as the boards' class lists).
SCHEDULE = [
    ['9:30', 'Creative Dance', '2–3'], ['10:00', 'Tap, Ballet & Tumbling', '3–4'], ['10:00', 'African Dance', '5–7'],
    ['11:00', 'Ballet & Tap', '5–6'], ['11:00', 'Haitian & West African', '7–9'],
    ['12:00', 'Tap & Ballet', '7–9'], ['12:00', 'Hip-Hop', '5–6'], ['12:00', 'Tap, all levels', 'all ages'],
    ['1:00', 'Tap, Ballet & Tumbling', '4–5'], ['1:00', 'Hip-Hop & House', '7–18'], ['1:00', 'Tap & Ballet', '10–12'],
]

CSS3 = """
/* ---------- sprint 3: phones, features, transitions */
@view-transition{navigation:auto}
#dc-root header{view-transition-name:site-header}
::view-transition-old(root),::view-transition-new(root){animation-duration:.24s}
@media (prefers-reduced-motion:reduce){@view-transition{navigation:none}}
@media (max-width:760px){
.m-snap{display:flex!important;overflow-x:auto;scroll-snap-type:x mandatory;gap:14px!important;padding-bottom:10px;scrollbar-width:none;align-items:flex-start;grid-template-columns:none!important}
.m-snap::-webkit-scrollbar{display:none}
.m-snap>*{flex:0 0 82%!important;scroll-snap-align:start;max-width:82%}
}
.m-now{display:flex;flex-wrap:wrap;gap:4px 12px;align-items:center;padding:10px max(4vw,16px);font-size:15px;line-height:1.4}
html.look-a .m-now{background:#DA2A2F;color:#fff;font-family:'JetBrains Mono',monospace;font-size:13px;letter-spacing:.06em;text-transform:uppercase}
html.look-b .m-now{background:#1B1530;color:#fff;font-weight:600}
.m-now b{display:inline-flex;align-items:center;gap:8px}
.m-now b::before{content:"";width:9px;height:9px;border-radius:50%;background:#fff;animation:m-pulse 1.6s ease-in-out infinite}
@keyframes m-pulse{50%{opacity:.25}}
.m-cal{display:inline-flex;align-items:center;gap:8px;min-height:44px;margin-top:14px;padding:0 16px;font:600 15px/1 inherit;cursor:pointer;background:transparent}
html.look-a .m-cal{border:2px solid #141414;color:#141414;font-family:'Big Shoulders Display',sans-serif;font-size:19px;text-transform:uppercase}
html.look-b .m-cal{border:2px solid #1B1530;border-radius:999px;color:#1B1530;font-family:'Figtree',sans-serif}
.m-count{display:flex;gap:10px;margin-top:16px}
.m-count div{min-width:64px;padding:8px 10px;text-align:center}
html.look-a .m-count div{background:#141414;color:#F5F3EE;font-family:'Big Shoulders Display',sans-serif}
html.look-b .m-count div{background:#fff;border-radius:16px;color:#1B1530;font-family:'Bricolage Grotesque',sans-serif}
.m-count b{display:block;font-size:34px;line-height:1}
.m-count span{font-size:12px;letter-spacing:.08em;text-transform:uppercase}
.m-lb{position:fixed;inset:0;z-index:100;background:rgba(10,8,12,.92);display:flex;align-items:center;justify-content:center;touch-action:none}
.m-lb img{max-width:94vw;max-height:84vh;object-fit:contain;border-radius:6px;box-shadow:0 20px 60px rgba(0,0,0,.4)}
.m-lb button{position:absolute;width:52px;height:52px;border-radius:50%;border:0;background:rgba(255,255,255,.14);color:#fff;font-size:26px;cursor:pointer}
.m-lb .x{top:14px;right:14px}.m-lb .pv{left:14px;top:50%;transform:translateY(-50%)}.m-lb .nx{right:14px;top:50%;transform:translateY(-50%)}
.m-lb .ct{position:absolute;bottom:18px;left:0;right:0;text-align:center;color:#ddd;font:600 14px system-ui,sans-serif}
#dc-root [data-key^="p-"]{cursor:zoom-in}
@media (max-width:760px){.m-lb .pv,.m-lb .nx{display:none}}
"""

JS3 = r"""
(function () {
  var D = document.documentElement, RM = window.matchMedia('(prefers-reduced-motion: reduce)'), root = document.getElementById('dc-root');
  var B = D.classList.contains('look-b'), path = (document.documentElement.getAttribute('data-page') || location.pathname.replace(/^.*\//, ''));
  function calm() { return RM.matches; }
  function anim(el, kf, o) { try { return el.animate(kf, o); } catch (e) { return null; } }
  function ageGroup() { return root.querySelector('[aria-label="Choose an age"]'); }
  var SCHEDULE = __SCHEDULE__, RECITAL = '__RECITAL__';

  // ---------- the age you picked travels with you, and the link can carry it
  var restoring = false;
  document.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('[aria-label="Choose an age"] button'); if (!b || restoring) return;
    var lab = b.textContent.trim();
    try { localStorage.setItem('hdw-age', lab); } catch (x) {}
    try { var u = new URL(location.href); u.searchParams.set('age', lab); history.replaceState(null, '', u); } catch (x) {}
    if (navigator.vibrate && !calm()) { try { navigator.vibrate(10); } catch (x) {} }   // a small tap of feedback (Android)
  }, true);
  function restoreAge() {
    var g = ageGroup(); if (!g) return;
    var want = new URLSearchParams(location.search).get('age');
    if (!want) { try { want = localStorage.getItem('hdw-age'); } catch (x) {} }
    if (!want) return;
    var btn = Array.from(g.querySelectorAll('button')).filter(function (x) { return x.textContent.trim() === want; })[0];
    if (!btn || btn.getAttribute('aria-pressed') === 'true') return;
    restoring = true; D.classList.add('m-quiet'); btn.click(); D.classList.remove('m-quiet'); restoring = false;
  }

  // ---------- swipe through ages on phones
  var sx = 0, sy = 0, st = 0;
  document.addEventListener('touchstart', function (e) { var t = e.touches[0]; sx = t.clientX; sy = t.clientY; st = Date.now(); }, { passive: true });
  document.addEventListener('touchend', function (e) {
    var g = ageGroup(); if (!g) return; var sec = g.closest('section') || g.parentElement;
    if (!sec.contains(e.target) || g.contains(e.target)) return;
    var t = e.changedTouches[0], dx = t.clientX - sx, dy = t.clientY - sy;
    if (Date.now() - st > 600 || Math.abs(dx) < 60 || Math.abs(dy) > 40) return;
    var bs = Array.from(g.querySelectorAll('button')), i = bs.findIndex(function (b) { return b.getAttribute('aria-pressed') === 'true'; });
    var n = bs[i + (dx < 0 ? 1 : -1)]; if (n) n.click();
  }, { passive: true });

  // ---------- the phone menu opens like a sheet; tap outside or Escape closes it
  document.addEventListener('click', function (e) {
    var m = e.target.closest && e.target.closest('.rv-menu');
    if (m) { setTimeout(function () {
      var nav = root.querySelector('header nav.rv-open'); if (!nav || calm()) return;
      Array.from(nav.children).forEach(function (a, i) { anim(a, [{ opacity: 0, transform: 'translateY(-8px)' }, { opacity: 1, transform: 'none' }], { duration: 260, delay: 30 * i, easing: 'cubic-bezier(.2,.7,.2,1)', fill: 'backwards' }); });
    }, 0); return; }
    var open = root.querySelector('header nav.rv-open'); if (open && !e.target.closest('header')) { var mb = root.querySelector('.rv-menu'); if (mb) mb.click(); }
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && root.querySelector('header nav.rv-open')) { var mb = root.querySelector('.rv-menu'); if (mb) { mb.click(); mb.focus(); } } });

  // ---------- buttons that do the obvious thing
  function linkify() {
    var w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT), t, list = [];
    while ((t = w.nextNode())) { if (/\(929\) 358-5330|6 Edgecombe Ave/.test(t.data) && !t.parentElement.closest('a,button,script,style')) list.push(t); }
    list.forEach(function (t) {
      var m = /\(929\) 358-5330|6 Edgecombe Ave/.exec(t.data); if (!m) return;
      var after = t.splitText(m.index); after.data = after.data.slice(m[0].length);
      var a = document.createElement('a'); a.textContent = m[0]; a.style.color = 'inherit';
      a.href = m[0][0] === '(' ? 'tel:+19293585330' : 'https://maps.google.com/?q=' + encodeURIComponent('6 Edgecombe Ave, New York, NY 10030');
      if (a.href.indexOf('maps') > -1) { a.target = '_blank'; a.rel = 'noopener'; }
      t.parentNode.insertBefore(a, after);
    });
  }
  function nextSaturday() {
    var ny = new Date(new Date().toLocaleString('en-US', { timeZone: 'America/New_York' }));
    var d = new Date(ny); d.setDate(ny.getDate() + ((6 - ny.getDay() + 7) % 7 || (ny.getHours() >= 14 ? 7 : 0)));
    return d.getFullYear() + String(d.getMonth() + 1).padStart(2, '0') + String(d.getDate()).padStart(2, '0');
  }
  function utc(day, t) { return new Date(iso(day, t)).toISOString().replace(/[-:]/g, '').replace(/\.\d+/, ''); } // times in UTC read the same in every calendar app
  function ics(title, day, start, end, desc) {
    var stamp = new Date().toISOString().replace(/[-:]/g, '').replace(/\.\d+/, '');
    return ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//HDW//Site//EN', 'BEGIN:VEVENT', 'UID:' + day + '-' + Math.random().toString(36).slice(2) + '@hdw', 'DTSTAMP:' + stamp,
      'DTSTART:' + utc(day, start), 'DTEND:' + utc(day, end), 'SUMMARY:' + title,
      'LOCATION:Mott Hall High School\\, 6 Edgecombe Ave\\, 4th floor\\, New York\\, NY 10030', 'DESCRIPTION:' + desc, 'END:VEVENT', 'END:VCALENDAR'].join('\r\n');
  }
  // add-to-calendar: one button, a small menu of calendars. Every option adds the same event (next Saturday, New York time).
  function nyOffset(day) { // "-05:00" in winter, "-04:00" in summer, for that date in New York
    var y = +day.slice(0, 4), m = +day.slice(4, 6) - 1, d = +day.slice(6, 8);
    try {
      var p = new Intl.DateTimeFormat('en-US', { timeZone: 'America/New_York', timeZoneName: 'shortOffset' }).formatToParts(new Date(Date.UTC(y, m, d, 16)));
      var z = (p.find(function (x) { return x.type === 'timeZoneName'; }) || {}).value || ''; var h = /GMT([+-]\d+)/.exec(z);
      if (h) { var n = +h[1]; return (n < 0 ? '-' : '+') + String(Math.abs(n)).padStart(2, '0') + ':00'; }
    } catch (e) {}
    var dst = new Date(Date.UTC(y, m, d)) >= (function () { var t = new Date(Date.UTC(y, 2, 8)); t.setUTCDate(8 + (7 - t.getUTCDay()) % 7); return t; })()
      && new Date(Date.UTC(y, m, d)) < (function () { var t = new Date(Date.UTC(y, 10, 1)); t.setUTCDate(1 + (7 - t.getUTCDay()) % 7); return t; })();
    return dst ? '-04:00' : '-05:00';
  }
  var EV = { title: 'Dance classes at The Harlem Dancer’s Warehouse', start: '093000', end: '140000',
    desc: 'Classes run 9:30 a.m. to 2 p.m. Find your child’s class at theharlemdancerswarehouse.org',
    where: 'Mott Hall High School, 6 Edgecombe Ave, 4th floor, New York, NY 10030' };
  function iso(day, t) { return day.slice(0, 4) + '-' + day.slice(4, 6) + '-' + day.slice(6, 8) + 'T' + t.slice(0, 2) + ':' + t.slice(2, 4) + ':00' + nyOffset(day); }
  function calLinks(day) {
    var q = function (o) { return Object.keys(o).map(function (k) { return k + '=' + encodeURIComponent(o[k]); }).join('&'); };
    var ms = function (host) { return 'https://' + host + '/calendar/0/action/compose?' + q({ path: '/calendar/action/compose', rru: 'addevent', subject: EV.title, startdt: iso(day, EV.start), enddt: iso(day, EV.end), body: EV.desc, location: EV.where, allday: 'false' }); };
    return {
      google: 'https://calendar.google.com/calendar/render?' + q({ action: 'TEMPLATE', text: EV.title, dates: day + 'T' + EV.start + '/' + day + 'T' + EV.end, ctz: 'America/New_York', details: EV.desc, location: EV.where }),
      outlook: ms('outlook.live.com'), office: ms('outlook.office.com')
    };
  }
  function download(day) {
    var blob = new Blob([ics(EV.title, day, EV.start, EV.end, EV.desc)], { type: 'text/calendar;charset=utf-8' });
    var a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = 'HDW-Saturday.ics'; document.body.appendChild(a); a.click(); a.remove();
    setTimeout(function () { URL.revokeObjectURL(a.href); }, 4000);
  }
  function calendar() {
    var g = ageGroup(); if (!g || !/home|classes/.test(path)) return;
    var sec = g.closest('section'); if (!sec || sec.querySelector('.m-calw')) return;
    var w = document.createElement('div'); w.className = 'm-calw';
    var b = document.createElement('button'); b.type = 'button'; b.className = 'm-cal'; b.setAttribute('aria-haspopup', 'menu'); b.setAttribute('aria-expanded', 'false');
    b.innerHTML = '<span>+ Add a Saturday to your calendar</span><span class="car" aria-hidden="true">▾</span>';
    var m = document.createElement('div'); m.className = 'm-calm'; m.setAttribute('role', 'menu'); m.setAttribute('aria-label', 'Choose your calendar'); m.hidden = true;
    var opts = [['apple', 'Apple Calendar (iCal)'], ['google', 'Google Calendar'], ['outlook', 'Outlook.com'], ['office', 'Outlook (work or school)'], ['file', 'Download .ics file']];
    opts.forEach(function (o) {
      var it = document.createElement(o[0] === 'apple' || o[0] === 'file' ? 'button' : 'a'); it.setAttribute('role', 'menuitem'); it.setAttribute('data-cal', o[0]); it.tabIndex = -1;
      if (it.tagName === 'BUTTON') it.type = 'button'; else { it.target = '_blank'; it.rel = 'noopener'; }
      it.textContent = o[1]; m.appendChild(it);
    });
    var note = document.createElement('p'); note.className = 'm-caln'; note.textContent = 'Next Saturday, 9:30 a.m.–2 p.m., at Mott Hall'; m.insertBefore(note, m.firstChild);
    function items() { return Array.from(m.querySelectorAll('[role="menuitem"]')); }
    function open() {
      var day = nextSaturday(), L = calLinks(day); items().forEach(function (it) { var k = it.getAttribute('data-cal'); if (L[k]) it.href = L[k]; });
      m.hidden = false; b.setAttribute('aria-expanded', 'true'); w.classList.add('open'); items()[0].focus();
      if (!RM.matches) anim(m, [{ opacity: 0, transform: 'translateY(-6px)' }, { opacity: 1, transform: 'none' }], { duration: 180, easing: 'cubic-bezier(.2,.7,.2,1)' });
    }
    function close(refocus) { if (m.hidden) return; m.hidden = true; b.setAttribute('aria-expanded', 'false'); w.classList.remove('open'); if (refocus) b.focus(); }
    b.addEventListener('click', function () { m.hidden ? open() : close(true); });
    m.addEventListener('click', function (e) {
      var it = e.target.closest('[role="menuitem"]'); if (!it) return; var k = it.getAttribute('data-cal');
      if (k === 'apple' || k === 'file') { e.preventDefault(); download(nextSaturday()); }
      setTimeout(function () { close(false); }, 60);
    });
    w.addEventListener('keydown', function (e) {
      if (m.hidden) { if (e.key === 'ArrowDown' && e.target === b) { e.preventDefault(); open(); } return; }
      var list = items(), i = list.indexOf(document.activeElement);
      if (e.key === 'Escape') { e.preventDefault(); close(true); }
      else if (e.key === 'ArrowDown') { e.preventDefault(); list[(i + 1) % list.length].focus(); }
      else if (e.key === 'ArrowUp') { e.preventDefault(); list[(i - 1 + list.length) % list.length].focus(); }
      else if (e.key === 'Home') { e.preventDefault(); list[0].focus(); }
      else if (e.key === 'End') { e.preventDefault(); list[list.length - 1].focus(); }
      else if (e.key === 'Tab') close(false);
    });
    document.addEventListener('click', function (e) { if (!w.contains(e.target)) close(false); });
    w.appendChild(b); w.appendChild(m);
    var list = sec.querySelector('[data-key]'); var host = list ? list.parentElement.parentElement : sec.firstElementChild;
    (host.closest('section') === sec ? host : sec.firstElementChild).appendChild(w);
  }

  // ---------- happening now (Saturdays, 9:15 a.m. to 2 p.m. New York time)
  function nowNY() {
    var q = new URLSearchParams(location.search).get('now');   // ?now=2026-12-12T13:10 for testing
    if (q) return new Date(q);
    return new Date(new Date().toLocaleString('en-US', { timeZone: 'America/New_York' }));
  }
  function mins(hm) { var p = hm.split(':'), h = +p[0]; if (h < 9) h += 12; return h * 60 + +p[1]; }
  function happening() {
    if (!/home|classes/.test(path) || root.querySelector('.m-now')) return;
    var n = nowNY(), m = n.getHours() * 60 + n.getMinutes(); if (n.getDay() !== 6 || m < 555 || m >= 840) return;
    var slots = SCHEDULE.map(function (r) { return mins(r[0]); }), cur = Math.max.apply(null, slots.filter(function (s) { return s <= m; }).concat([-1]));
    var txt;
    if (cur < 0) txt = 'Classes start at 9:30 this morning';
    else { var rows = SCHEDULE.filter(function (r) { return mins(r[0]) === cur; }); txt = 'Right now, ' + rows[0][0] + ': ' + rows.map(function (r) { return r[1] + ' (ages ' + r[2] + ')'; }).join(' · ').replace(/ages all ages/g, 'all ages'); }
    var d = document.createElement('div'); d.className = 'm-now'; d.setAttribute('role', 'status');
    d.innerHTML = '<b>Happening now</b><span></span>'; d.lastChild.textContent = txt;
    var h = root.querySelector('header'); if (h) h.insertAdjacentElement('afterend', d);
  }

  // ---------- recital countdown (turns on once the date is set)
  function countdown() {
    if (!RECITAL || !/recital|home/.test(path) || root.querySelector('.m-count')) return;
    var target = new Date(RECITAL), now = nowNY(), ms = target - now; if (!(ms > 0)) return;
    var sec = root.querySelector('section'); if (!sec) return;
    var d = Math.floor(ms / 864e5), h = Math.floor(ms % 864e5 / 36e5), mi = Math.floor(ms % 36e5 / 6e4);
    var c = document.createElement('div'); c.className = 'm-count'; c.setAttribute('aria-label', d + ' days until the recital');
    [[d, 'days'], [h, 'hours'], [mi, 'minutes']].forEach(function (p) { var x = document.createElement('div'); x.innerHTML = '<b></b><span></span>'; x.firstChild.textContent = p[0]; x.lastChild.textContent = p[1]; c.appendChild(x); });
    (sec.querySelector('h1') || sec.firstElementChild).insertAdjacentElement('afterend', c);
  }

  // ---------- teacher cards become a swipeable row on phones
  function snapRows() {
    var seen = [];
    root.querySelectorAll('[data-key^="t-"]').forEach(function (c) { var p = c.parentElement; if (seen.indexOf(p) < 0) { seen.push(p); p.classList.add('m-snap'); p.setAttribute('tabindex', '0'); p.setAttribute('role', 'region'); p.setAttribute('aria-label', 'Teachers (scroll sideways)'); } });
  }

  // ---------- recital years crossfade
  var swapText = '';
  document.addEventListener('dc:before', function () { var s = root.querySelector('[data-m="swap"]'); swapText = s ? s.textContent : ''; });
  function swap() {
    var s = root.querySelector('[data-m="swap"]'); if (!s || !swapText || s.textContent === swapText || calm()) return;
    anim(s.parentElement, [{ opacity: 0, transform: 'translateX(10px)' }, { opacity: 1, transform: 'none' }], { duration: 320, easing: 'cubic-bezier(.2,.7,.2,1)' });
  }

  // ---------- gallery lightbox
  var lb = null, items = [], at = 0;
  function show(i, from) {
    at = (i + items.length) % items.length; var im = lb.querySelector('img'), src = items[at];
    im.src = src.getAttribute('src'); im.alt = src.getAttribute('alt') || '';
    var sec = src.getAttribute('data-sec'); lb.querySelector('.ct').textContent = (sec ? sec + ' · ' : '') + (at + 1) + ' of ' + items.length;
    lb.querySelector('.cap').textContent = src.getAttribute('alt') || '';
    if (from && !calm()) {
      var r = from.getBoundingClientRect();
      requestAnimationFrame(function () { var t = im.getBoundingClientRect(); if (!t.width) return;
        anim(im, [{ transform: 'translate(' + (r.left - t.left) + 'px,' + (r.top - t.top) + 'px) scale(' + (r.width / t.width) + ')', transformOrigin: 'top left', opacity: .6 }, { transform: 'none', transformOrigin: 'top left', opacity: 1 }], { duration: 300, easing: 'cubic-bezier(.2,.7,.2,1)' }); });
    }
  }
  function closeLb() { if (!lb) return; var l = lb; lb = null; var a = calm() ? null : anim(l, [{ opacity: 1 }, { opacity: 0 }], { duration: 160 }); if (a) a.onfinish = function () { l.remove(); }; else l.remove(); document.body.style.overflow = ''; if (l.__from) l.__from.focus && l.__from.focus(); }
  document.addEventListener('click', function (e) {
    var t = e.target.closest && e.target.closest('#dc-root [data-key^="p-"]'); if (!t) return;
    var img = t.tagName === 'IMG' ? t : t.querySelector('img'); if (!img) return;
    var scope = t.closest('section') || root;
    items = Array.from(scope.querySelectorAll('[data-key^="p-"]')).map(function (x) { return x.tagName === 'IMG' ? x : x.querySelector('img'); }).filter(Boolean);
    lb = document.createElement('div'); lb.className = 'm-lb'; lb.setAttribute('role', 'dialog'); lb.setAttribute('aria-modal', 'true'); lb.setAttribute('aria-label', 'Photo viewer');
    lb.innerHTML = '<img alt=""><div class="cap"></div><button class="x" type="button" aria-label="Close">×</button><button class="pv" type="button" aria-label="Previous photo">‹</button><button class="nx" type="button" aria-label="Next photo">›</button><div class="ct"></div>';
    lb.__from = t; document.body.appendChild(lb); document.body.style.overflow = 'hidden';
    lb.querySelector('.x').onclick = closeLb; lb.querySelector('.pv').onclick = function (ev) { ev.stopPropagation(); show(at - 1); }; lb.querySelector('.nx').onclick = function (ev) { ev.stopPropagation(); show(at + 1); };
    lb.addEventListener('click', function (ev) { if (ev.target === lb) closeLb(); });
    var x0 = 0, y0 = 0;
    lb.addEventListener('touchstart', function (ev) { x0 = ev.touches[0].clientX; y0 = ev.touches[0].clientY; }, { passive: true });
    lb.addEventListener('touchend', function (ev) { var dx = ev.changedTouches[0].clientX - x0, dy = ev.changedTouches[0].clientY - y0;
      if (dy > 80 && Math.abs(dx) < 60) closeLb(); else if (Math.abs(dx) > 50 && Math.abs(dy) < 60) show(at + (dx < 0 ? 1 : -1)); }, { passive: true });
    show(items.indexOf(img), img); lb.querySelector('.x').focus();
  });
  document.addEventListener('keydown', function (e) { if (!lb) return; if (e.key === 'Escape') closeLb(); if (e.key === 'ArrowRight') show(at + 1); if (e.key === 'ArrowLeft') show(at - 1); });

  var firstPass = true;
  document.addEventListener('dc:after', function () {
    linkify(); calendar(); happening(); countdown(); snapRows(); swap();
    if (firstPass) { firstPass = false; setTimeout(restoreAge, 0); }
  });
})();
"""


# Latin font files each look's first screen needs, preloaded so the headline doesn't reflow when they arrive.
FONT_PRELOAD = {'a': ['https://fonts.gstatic.com/s/bigshouldersdisplay/v24/fC1_PZJEZG-e9gHhdI4-NBbfd2ys3SjJCx1czNDu.woff2', 'https://fonts.gstatic.com/s/intertight/v9/NGSwv5HMAFg6IuGlBNMjxLsH8ag.woff2', 'https://fonts.gstatic.com/s/jetbrainsmono/v24/tDbY2o-flEEny0FZhsfKu5WU4zr3E_BX0PnT8RD8-qxTOlOV.woff2'], 'b': ['https://fonts.gstatic.com/s/bricolagegrotesque/v9/3y9K6as8bTXq_nANBjzKo3IeZx8z6up5BeSl9D4dj_x9PpZBMlGIInE.woff2', 'https://fonts.gstatic.com/s/figtree/v9/_Xms-HUzqDCFdgfMm4S9DQ.woff2']}


CSS4 = """
/* ---------- review sprint: finishing touches */
html.m-on{-webkit-tap-highlight-color:transparent}
@media (prefers-reduced-motion:no-preference){html.m-on{scroll-behavior:smooth}}
/* the menu icon becomes a close mark */
html.m-on .rv-menu span{transition:transform .26s cubic-bezier(.2,.7,.2,1),opacity .18s}
html.m-on.look-a .rv-menu[aria-expanded=true] span:nth-child(1){transform:translateY(9px) rotate(45deg)}
html.m-on.look-a .rv-menu[aria-expanded=true] span:nth-child(3){transform:translateY(-9px) rotate(-45deg)}
html.m-on.look-b .rv-menu[aria-expanded=true] span:nth-child(1){transform:translateY(3px) rotate(45deg)}
html.m-on.look-b .rv-menu[aria-expanded=true] span:nth-child(2){transform:translateY(-3px) rotate(-45deg);opacity:1}
/* cards answer the pointer (desktop only) */
@media (hover:hover) and (pointer:fine){
html.m-on #dc-root [data-key^="t-"],html.m-on #dc-root [data-key^="cls-"],html.m-on #dc-root a[href*="youtu"]{transition:transform .22s cubic-bezier(.2,.7,.2,1),box-shadow .22s}
html.m-on.look-a #dc-root [data-key^="t-"]:hover,html.m-on.look-a #dc-root a[href*="youtu"]:hover{transform:translate(-3px,-3px);box-shadow:6px 6px 0 #141414}
html.m-on.look-b #dc-root [data-key^="t-"]:hover,html.m-on.look-b #dc-root [data-key^="cls-"]:hover,html.m-on.look-b #dc-root a[href*="youtu"]:hover{transform:translateY(-4px);box-shadow:0 16px 34px rgba(27,21,48,.14)}
html.m-on #dc-root img[data-key^="p-"]{transition:outline-color .2s,outline-offset .2s;outline:3px solid transparent;outline-offset:0}
html.m-on.look-a #dc-root img[data-key^="p-"]:hover{outline-color:#DA2A2F;outline-offset:3px}
html.m-on.look-b #dc-root img[data-key^="p-"]:hover{outline-color:#1B1530;outline-offset:3px}
}
/* the header settles once you scroll (no size change) */
html.m-on #dc-root header{transition:box-shadow .25s}
html.m-on.look-a.m-scrolled #dc-root header{box-shadow:0 3px 0 #DA2A2F}
html.m-on.look-b.m-scrolled #dc-root header{box-shadow:0 8px 24px rgba(27,21,48,.10)}
/* fields ease into focus */
html.m-on #dc-root input{transition:border-color .2s,box-shadow .2s}
html.m-on.look-a #dc-root input:focus{box-shadow:4px 4px 0 #DA2A2F;outline:none}
html.m-on.look-b #dc-root input:focus{box-shadow:0 0 0 4px rgba(79,195,201,.35);outline:none}
/* the age picker says "here" after the hero button brings you down */
@keyframes m-here-a{0%,100%{box-shadow:0 0 0 0 rgba(218,42,47,0)}30%{box-shadow:0 0 0 6px rgba(218,42,47,.55)}}
@keyframes m-here-b{0%,100%{box-shadow:0 0 0 0 rgba(79,195,201,0)}30%{box-shadow:0 0 0 8px rgba(79,195,201,.45)}}
html.look-a .m-here{animation:m-here-a 1.1s ease-out 2}
html.look-b .m-here{animation:m-here-b 1.1s ease-out 2;border-radius:28px}
#dc-root footer,#dc-root a[href^="mailto:"]{overflow-wrap:anywhere}
.m-calw{position:relative;align-self:flex-start;max-width:100%;margin-top:14px}
.m-cal{width:auto!important;max-width:100%;margin-top:0!important}
.m-cal .car{font-size:.8em;transition:transform .2s}
.m-calw.open .m-cal .car{transform:rotate(180deg)}
.m-calm{position:absolute;left:0;top:calc(100% + 8px);z-index:40;min-width:260px;display:flex;flex-direction:column;padding:6px;background:#fff;box-shadow:0 18px 40px rgba(20,16,30,.18)}
html.look-a .m-calm{border:2px solid #141414;box-shadow:6px 6px 0 #141414}
html.look-b .m-calm{border-radius:18px;border:1px solid rgba(27,21,48,.12)}
.m-calm[hidden]{display:none}
.m-caln{margin:6px 10px 6px;font-size:13px;color:#6B6577;font-family:'Figtree','Inter Tight',sans-serif;text-transform:none;letter-spacing:0}
html.look-a .m-caln{font-family:'JetBrains Mono',monospace;font-size:12px}
.m-calm [role="menuitem"]{display:flex;align-items:center;min-height:44px;padding:0 12px;border:0;background:none;color:#1B1530;font:600 15px/1.2 'Figtree','Inter Tight',sans-serif;text-align:left;text-decoration:none;cursor:pointer}
html.look-a .m-calm [role="menuitem"]{color:#141414;font-family:'Inter Tight',sans-serif}
html.look-b .m-calm [role="menuitem"]{border-radius:12px}
.m-calm [role="menuitem"]:hover,.m-calm [role="menuitem"]:focus-visible{outline:none;background:#F2EEF9}
html.look-a .m-calm [role="menuitem"]:hover,html.look-a .m-calm [role="menuitem"]:focus-visible{background:#141414;color:#F5F3EE}
.m-calm [data-cal="file"]{border-top:1px solid rgba(0,0,0,.08)!important;margin-top:4px;color:#6B6577}
@media (max-width:600px){.m-calw{align-self:stretch}.m-cal{width:100%!important;justify-content:space-between}.m-calm{left:0;right:0;min-width:0}}
@media (prefers-reduced-motion:reduce){.m-here{animation:none}html.m-on .rv-menu span{transition:none}}
"""

JS4 = r"""
(function () {
  var D = document.documentElement, root = document.getElementById('dc-root'), RM = window.matchMedia('(prefers-reduced-motion: reduce)');
  addEventListener('scroll', function () { D.classList.toggle('m-scrolled', scrollY > 8); }, { passive: true });
  function here() {
    var g = root.querySelector('[aria-label="Choose an age"]'); if (!g) return;
    if (D.classList.contains('look-b')) {   // Look B: the pills do a quick wave
      if (!RM.matches) Array.from(g.querySelectorAll('button')).forEach(function (b, i) {
        try { b.animate([{ transform: 'none' }, { transform: 'translateY(-6px) scale(1.06)' }, { transform: 'none' }], { duration: 420, delay: 60 * i, easing: 'cubic-bezier(.34,1.56,.5,1)' }); } catch (x) {}
      });
    } else {
      g.classList.remove('m-here'); void g.offsetWidth; g.classList.add('m-here');
      setTimeout(function () { g.classList.remove('m-here'); }, 2400);
    }
    var first = g.querySelector('[aria-pressed="true"]') || g.querySelector('button'); if (first) first.focus({ preventScroll: true });
  }
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href="#finder"]'); if (!a) return;
    var t = document.getElementById('finder'); if (!t) return;
    e.preventDefault(); e.stopPropagation();
    t.scrollIntoView({ behavior: RM.matches ? 'auto' : 'smooth', block: 'start' });
    try { history.replaceState(null, '', '#finder'); } catch (x) {}
    var done = false, fin = function () { if (done) return; done = true; here(); };
    if ('onscrollend' in window) addEventListener('scrollend', fin, { once: true });
    setTimeout(fin, 900);
  }, true);
  if (location.hash === '#finder') document.addEventListener('dc:after', function f() { document.removeEventListener('dc:after', f); setTimeout(here, 400); });
})();
"""


CSS5 = """
/* ---------- gallery: section bar, video player, phone layout */
[data-m="spy"] div::-webkit-scrollbar{display:none}
html.look-a [data-m="spy"] a[aria-current="true"]{background:#DA2A2F;color:#fff!important}
html.look-b [data-m="spy"] a[aria-current="true"]{background:#1B1530;color:#fff!important}
[data-m="spy"] a[aria-current="true"] span{color:#fff!important;opacity:1!important}
[data-m="spy"] a{transition:background-color .2s,color .2s}
@media (max-width:760px){
[data-m="vrow"]{display:flex!important;overflow-x:auto;scroll-snap-type:x mandatory;gap:14px!important;margin:0 -16px;padding:0 16px 8px;scrollbar-width:none}
[data-m="vrow"]::-webkit-scrollbar{display:none}
[data-m="vrow"]>*{flex:0 0 78%;scroll-snap-align:start}
[data-m="masonry"]{column-width:auto!important;column-count:2;column-gap:8px!important}
[data-m="masonry"] img{margin-bottom:8px!important}
html.look-b [data-m="masonry"] img{border-radius:14px!important}
}
@media (max-width:600px){[data-m="rmosaic"]{grid-template-columns:1fr 1fr!important;grid-template-rows:240px 150px 150px!important}[data-m="rmosaic"]>:first-child{grid-row:auto!important;grid-column:1/-1}}
.m-vid{position:fixed;inset:0;z-index:110;background:rgba(10,8,12,.92);-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px);display:flex;align-items:center;justify-content:center;padding:16px;overscroll-behavior:contain}
.m-vid .box{width:min(1000px,100%);max-height:100%;display:flex;flex-direction:column;gap:14px}
.m-vid .stage{position:relative}
.m-vid .frame{position:relative;aspect-ratio:16/9;max-height:calc(100vh - 230px);margin:0 auto;width:100%;background:#000;overflow:hidden;box-shadow:0 30px 80px rgba(0,0,0,.5)}
html.look-b .m-vid .frame{border-radius:20px}
.m-vid iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.m-vid .pv,.m-vid .nx{position:absolute;top:50%;transform:translateY(-50%);width:52px;height:52px;border-radius:50%;border:0;background:rgba(255,255,255,.14);color:#fff;font-size:30px;line-height:1;cursor:pointer;transition:background .2s}
.m-vid .pv{left:-70px}.m-vid .nx{right:-70px}
.m-vid .pv:hover,.m-vid .nx:hover,.m-vid .x:hover{background:rgba(255,255,255,.26)}
.m-vid .bar{display:flex;flex-wrap:wrap;gap:8px 20px;align-items:baseline;justify-content:space-between;color:#fff}
.m-vid .t{font-size:20px;font-weight:700}
html.look-a .m-vid .t{font-family:'Big Shoulders Display',sans-serif;font-weight:900;text-transform:uppercase;font-size:26px}
.m-vid .m{font-size:14px;color:#cfc8d8;margin-left:10px;font-weight:500}
.m-vid .ln{display:flex;gap:18px;align-items:baseline;flex-wrap:wrap}
.m-vid .ct{font-size:13px;color:#cfc8d8;font-variant-numeric:tabular-nums}
.m-vid .ln a{color:#fff;font-weight:600;font-size:15px}
.m-vid .x{position:absolute;top:14px;right:14px;z-index:2;width:52px;height:52px;border-radius:50%;border:0;background:rgba(255,255,255,.14);color:#fff;font-size:26px;cursor:pointer}
.m-vid .up{display:flex;gap:10px;overflow-x:auto;scroll-snap-type:x mandatory;padding:2px 2px 6px;scrollbar-width:thin}
.m-vid .up button{flex:0 0 168px;scroll-snap-align:center;display:flex;flex-direction:column;gap:6px;padding:0;border:0;background:none;color:#cfc8d8;text-align:left;font:inherit;font-size:13px;cursor:pointer;opacity:.62;transition:opacity .2s}
.m-vid .up button:hover,.m-vid .up button[aria-current="true"]{opacity:1;color:#fff}
.m-vid .up img{width:100%;aspect-ratio:16/9;object-fit:cover;display:block;background:#222;outline:2px solid transparent;outline-offset:2px;transition:outline-color .2s}
html.look-b .m-vid .up img{border-radius:10px}
html.look-a .m-vid .up button[aria-current="true"] img{outline-color:#DA2A2F}
html.look-b .m-vid .up button[aria-current="true"] img{outline-color:#fff}
.m-vid .up span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
@media (max-width:1180px){.m-vid .pv{left:8px}.m-vid .nx{right:8px}.m-vid .pv,.m-vid .nx{background:rgba(0,0,0,.45);width:44px;height:44px}}
@media (max-width:700px){.m-vid{padding:10px;align-items:center}.m-vid .pv,.m-vid .nx{display:none}.m-vid .x{top:10px;right:10px;width:46px;height:46px}.m-vid .frame{max-height:none}.m-vid .up button{flex-basis:132px}.m-vid .t{font-size:18px}html.look-a .m-vid .t{font-size:22px}.m-vid .m{display:block;margin:2px 0 0}}
[data-m="dur"]:empty{display:none}
#dc-root a[data-yt]{cursor:pointer}
#dc-root a[data-yt]>span[aria-hidden="true"]{transition:transform .25s cubic-bezier(.2,.7,.2,1)}
#dc-root a[data-yt]:hover>span[aria-hidden="true"],#dc-root a[data-yt]:focus-visible>span[aria-hidden="true"]{transform:translate(-50%,-50%) scale(1.1)}
.m-lb .cap{position:absolute;left:0;right:0;bottom:44px;text-align:center;color:#fff;font:500 15px/1.4 system-ui,sans-serif;padding:0 70px}
@media (max-width:760px){.m-lb .cap{padding:0 16px;bottom:48px;font-size:14px}}
"""

JS5 = r"""
(function () {
  var D = document.documentElement, root = document.getElementById('dc-root'), RM = window.matchMedia('(prefers-reduced-motion: reduce)');
  function anim(el, kf, o) { try { return el.animate(kf, o); } catch (e) { return null; } }
  // ---------- one video player for the whole site: plays on the page over a dark underlay (youtube-nocookie)
  // Any link with data-yt, or any youtube.com/watch or youtu.be link, opens here. Prev/next steps through related videos.
  var VIDS = __VIDS__, ov = {}, vm = null, back = null, list = [], idx = 0, pushed = false, warmed = false;
  function ytId(a) {
    var id = a.getAttribute('data-yt'); if (id) return id;
    var m = (a.getAttribute('href') || '').match(/(?:youtube\.com\/(?:watch\?(?:[^#]*&)?v=|shorts\/)|youtu\.be\/)([\w-]{11})/);
    return m ? m[1] : null;
  }
  function info(id) { var o = ov[id], v = VIDS[id] || []; return { t: (o && o.t) || v[0] || 'Class video', m: (o && o.m) || v[1] || '' }; }
  function warm() {
    if (warmed) return; warmed = true;
    ['https://www.youtube-nocookie.com', 'https://i.ytimg.com'].forEach(function (h) { var l = document.createElement('link'); l.rel = 'preconnect'; l.href = h; document.head.appendChild(l); });
  }
  function galleryHref() { var p = location.pathname, pg = D.getAttribute('data-page'), base = D.getAttribute('data-base'); if (/gallery/i.test(pg || p)) return null; if (base != null) return base + 'gallery#videos'; var m = p.match(/\/([ab])-[\w-]+(?:\.html)?$/i); return m ? m[1].toLowerCase() + '-gallery.html#videos' : null; }
  function closeVid(fromPop) {
    if (!vm) return; var v = vm; vm = null; document.body.style.overflow = '';
    v.style.pointerEvents = 'none';
    if (RM.matches) v.remove(); else { var f = anim(v, [{ opacity: 1 }, { opacity: 0 }], { duration: 160, fill: 'forwards' }); if (f) f.onfinish = function () { v.remove(); }; setTimeout(function () { v.remove(); }, 260); }
    v.querySelector('iframe').src = 'about:blank';
    if (pushed && !fromPop) { pushed = false; try { history.back(); } catch (e) {} } pushed = false;
    if (back && back.focus) try { back.focus({ preventScroll: true }); } catch (e) { back.focus(); }
  }
  addEventListener('popstate', function () { if (vm) closeVid(true); });
  function show(i) {
    idx = (i + list.length) % list.length; var id = list[idx], v = info(id), fr = vm.querySelector('iframe');
    fr.title = v.t; fr.src = 'https://www.youtube-nocookie.com/embed/' + encodeURIComponent(id) + '?autoplay=1&rel=0&modestbranding=1&playsinline=1';
    vm.setAttribute('aria-label', 'Video: ' + v.t);
    vm.querySelector('.t').textContent = v.t; vm.querySelector('.m').textContent = v.m;
    vm.querySelector('.yt').href = 'https://www.youtube.com/watch?v=' + encodeURIComponent(id);
    var many = list.length > 1;
    vm.querySelector('.pv').hidden = vm.querySelector('.nx').hidden = !many;
    vm.querySelector('.ct').textContent = many ? (idx + 1) + ' of ' + list.length : '';
    var up = vm.querySelector('.up'); up.hidden = !many;
    Array.from(up.children).forEach(function (b, j) {
      b.setAttribute('aria-current', j === idx ? 'true' : 'false');
      if (j === idx && up.scrollWidth > up.clientWidth) up.scrollTo({ left: b.offsetLeft - up.clientWidth / 2 + b.offsetWidth / 2, behavior: RM.matches ? 'auto' : 'smooth' });
    });
  }
  function openVid(a, ids) {
    var id = ytId(a); if (!id) return; warm();
    Array.from(document.querySelectorAll('#dc-root a[data-yt][data-title]')).forEach(function (x) { ov[x.getAttribute('data-yt')] = { t: x.getAttribute('data-title'), m: x.getAttribute('data-meta') || '' }; });
    var given = a.getAttribute('data-yt-list');
    if (ids) list = ids;
    else if (given) list = given.split(',');
    else if (root.querySelector('[data-m="vrow"]')) list = Array.from(root.querySelectorAll('a[data-yt]')).map(ytId);
    else { var g = (VIDS[id] || [])[2]; list = g ? [id].concat(Object.keys(VIDS).filter(function (k) { return VIDS[k][2] === g && k !== id; })) : [id]; } // the one tapped comes first
    list = list.filter(function (x, i) { return x && list.indexOf(x) === i; }); if (list.indexOf(id) < 0) list.unshift(id);
    back = a; vm = document.createElement('div'); vm.className = 'm-vid'; vm.setAttribute('role', 'dialog'); vm.setAttribute('aria-modal', 'true');
    var all = galleryHref();
    vm.innerHTML = '<button class="x" type="button" aria-label="Close video">×</button><div class="box">'
      + '<div class="stage"><button class="pv" type="button" aria-label="Previous video">‹</button><div class="frame"><iframe allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe></div><button class="nx" type="button" aria-label="Next video">›</button></div>'
      + '<div class="bar"><div class="tx"><span class="t"></span><span class="m"></span></div><div class="ln"><span class="ct"></span>' + (all ? '<a class="all" href="' + all + '">All videos →</a>' : '') + '<a class="yt" target="_blank" rel="noopener">Watch on YouTube ↗</a></div></div>'
      + '<div class="up" aria-label="More videos"></div></div>';
    var up = vm.querySelector('.up');
    list.forEach(function (x, j) {
      var b = document.createElement('button'); b.type = 'button'; b.setAttribute('aria-label', 'Play: ' + info(x).t);
      b.innerHTML = '<img alt="" loading="lazy"><span></span>'; b.firstChild.src = 'https://i.ytimg.com/vi/' + encodeURIComponent(x) + '/mqdefault.jpg'; b.lastChild.textContent = info(x).t;
      b.onclick = function () { switchTo(j); }; up.appendChild(b);
    });
    vm.querySelector('.x').onclick = function () { closeVid(); };
    vm.querySelector('.pv').onclick = function () { switchTo(idx - 1); };
    vm.querySelector('.nx').onclick = function () { switchTo(idx + 1); };
    vm.addEventListener('click', function (e) { if (e.target === vm || e.target.classList.contains('box') || e.target.classList.contains('stage')) closeVid(); });
    vm.style.fontFamily = getComputedStyle(a).fontFamily; document.body.appendChild(vm); document.body.style.overflow = 'hidden';
    show(list.indexOf(id)); vm.querySelector('.x').focus();
    try { history.pushState({ hdwVid: 1 }, ''); pushed = true; } catch (e) { pushed = false; }
    if (!RM.matches) {
      var r = a.getBoundingClientRect(), box = vm.querySelector('.frame').getBoundingClientRect();
      if (r.width > 40) anim(vm.querySelector('.frame'), [{ transform: 'translate(' + (r.left - box.left) + 'px,' + (r.top - box.top) + 'px) scale(' + Math.max(.2, r.width / box.width) + ')', transformOrigin: 'top left' }, { transform: 'none', transformOrigin: 'top left' }], { duration: 320, easing: 'cubic-bezier(.2,.7,.2,1)' });
      anim(vm, [{ backgroundColor: 'rgba(10,8,12,0)' }, { backgroundColor: 'rgba(10,8,12,.92)' }], { duration: 240 });
      anim(vm.querySelector('.bar'), [{ opacity: 0, transform: 'translateY(8px)' }, { opacity: 1, transform: 'none' }], { duration: 260, delay: 140, fill: 'backwards' });
      anim(up, [{ opacity: 0 }, { opacity: 1 }], { duration: 260, delay: 200, fill: 'backwards' });
    }
  }
  function switchTo(i) {
    if (!vm) return; show(i);
    if (!RM.matches) anim(vm.querySelector('.frame'), [{ opacity: .15 }, { opacity: 1 }], { duration: 280, easing: 'ease-out' });
  }
  document.addEventListener('pointerover', function (e) { if (e.target.closest && e.target.closest('#dc-root a[data-yt], #dc-root a[data-play]')) warm(); }, { passive: true });
  document.addEventListener('focusin', function (e) { if (e.target.closest && e.target.closest('#dc-root a[data-yt]')) warm(); });
  document.addEventListener('click', function (e) {
    if (e.metaKey || e.ctrlKey || e.shiftKey || e.button) return;
    var p = e.target.closest && e.target.closest('#dc-root a[data-play="first"]');
    if (p) { var f = root.querySelector('section a[data-yt]'); if (f) { e.preventDefault(); e.stopPropagation(); openVid(f); return; } }
    var a = e.target.closest && e.target.closest('#dc-root a'); if (!a || !ytId(a)) return;
    e.preventDefault(); e.stopPropagation(); openVid(a);
  }, true);
  document.addEventListener('keydown', function (e) {
    if (!vm) return;
    if (e.key === 'Escape') { e.preventDefault(); closeVid(); return; }
    if (e.key === 'ArrowRight' && list.length > 1) { e.preventDefault(); switchTo(idx + 1); return; }
    if (e.key === 'ArrowLeft' && list.length > 1) { e.preventDefault(); switchTo(idx - 1); return; }
    if (e.key === 'Tab') { // keep focus inside the player
      var f = Array.from(vm.querySelectorAll('button:not([hidden]), a[href], iframe')).filter(function (x) { return !x.closest('[hidden]'); });
      if (!f.length) return; var first = f[0], last = f[f.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    }
  });

  // ---------- gallery section bar: sits under the header, shows where you are
  var spy = null, links = [], secs = [];
  function setupSpy() {
    spy = root.querySelector('[data-m="spy"]'); if (!spy) return;
    var h = root.querySelector('header'), hh = h ? h.getBoundingClientRect().height : 64;
    spy.style.top = Math.round(hh) + 'px';
    D.style.scrollPaddingTop = Math.round(hh + spy.offsetHeight + 8) + 'px';
    links = Array.from(spy.querySelectorAll('a[href^="#"]'));
    secs = links.map(function (l) { return document.getElementById(l.getAttribute('href').slice(1)); });
    mark();
  }
  function mark() {
    if (!spy) return; var line = (parseFloat(D.style.scrollPaddingTop) || 140) + 40, cur = 0;
    if (lock && Date.now() < lock.until) cur = lock.i;
    else { lock = null; secs.forEach(function (s, i) { if (s && s.getBoundingClientRect().top <= line) cur = i; });
      if (innerHeight + scrollY >= D.scrollHeight - 4) { var last = secs.length - 1; while (last > 0 && !secs[last]) last--; if (secs[last] && secs[last].getBoundingClientRect().top < innerHeight) cur = last; } }
    links.forEach(function (l, i) {
      var on = i === cur; if ((l.getAttribute('aria-current') === 'true') === on) return;
      l.setAttribute('aria-current', on ? 'true' : 'false');
      if (on) { var row = l.parentElement; if (row.scrollWidth > row.clientWidth) row.scrollTo({ left: l.offsetLeft - row.clientWidth / 2 + l.offsetWidth / 2, behavior: RM.matches ? 'auto' : 'smooth' }); }
    });
  }
  var lock = null; // a tapped link stays current while the page glides to it
  document.addEventListener('click', function (e) {
    var l = spy && e.target.closest && e.target.closest('[data-m="spy"] a[href^="#"]'); if (!l) return;
    var i = links.indexOf(l); if (i < 0) return; lock = { i: i, until: Date.now() + 900 }; mark();
  });
  addEventListener('scroll', mark, { passive: true });
  if ('onscrollend' in window) addEventListener('scrollend', function () { lock = null; mark(); });
  addEventListener('resize', setupSpy);
  document.addEventListener('dc:after', function () { setupSpy(); });
  // ---------- reveal safety net: anything already scrolled to (or past) is shown, and the last strip of the page too.
  // Some browsers (Safari) skip intersection callbacks on fast flings and anchor jumps, which would leave content invisible.
  var netQ = false;
  function net() {
    netQ = false; var vh = innerHeight, bottom = scrollY + vh >= D.scrollHeight - 4;
    root.querySelectorAll('.m-rev:not(.m-shown), .m-tape:not(.m-taped), .m-bar:not(.m-taped), .m-stage:not(.m-lit)').forEach(function (el) {
      if (!bottom && el.getBoundingClientRect().top > vh * .92) return;
      if (el.__mfn) { var f = el.__mfn; el.__mfn = null; f(el); return; }
      if (el.classList.contains('m-rev')) el.classList.add('m-shown');
    });
  }
  function netSoon() { if (!netQ) { netQ = true; setTimeout(net, 120); } }
  addEventListener('scroll', netSoon, { passive: true });
  if ('onscrollend' in window) addEventListener('scrollend', net);
  addEventListener('hashchange', function () { setTimeout(net, 400); });
  addEventListener('load', function () { setTimeout(net, 600); });
})();
"""


def colors(body_html, img_root):
    """Average color of each photo the page uses, so it can show a soft color while it loads."""
    try:
        from PIL import Image
    except Exception:
        return {}
    out = {}
    for src in sorted(set(re.findall(r"(img/[\w./-]+\.(?:jpe?g|png|webp))", body_html))):
        p = os.path.join(img_root, src)
        if not os.path.exists(p):
            continue
        try:
            im = Image.open(p).convert('RGB').resize((1, 1), Image.LANCZOS)
            out[src] = '#%02x%02x%02x' % im.getpixel((0, 0))
        except Exception:
            pass
    return out


def tags(look, body_html, img_root):
    c = colors(body_html, img_root)
    return ('<style>' + CSS + CSS2 + CSS3 + CSS4 + CSS5 + '</style>'
            + '<script>document.documentElement.classList.add("look-' + look + '");window.__imgc=' + json.dumps(c, separators=(',', ':')) + ';</script>'
            + '<script>' + JS + '</script><script>' + JS2 + '</script><script>' + JS3.replace('__SCHEDULE__', json.dumps(SCHEDULE, ensure_ascii=False)).replace('__RECITAL__', RECITAL_START) + '</script><script>' + JS4 + '</script><script>' + JS5.replace('__VIDS__', json.dumps(player_map(), ensure_ascii=False)) + '</script>')


def head(look, body=''):
    """Preload tags for the <head>: hero fonts and the first screen's photos."""
    m = re.search(r'<section[^>]*>(.*?)</section>', body, re.S)
    hero = re.findall(r'src="(img/[^"{}]+)"', m.group(1))[:2] if m else []
    if '{{feature.src}}' in body:  # gallery: the hero video's thumbnail is filled in by script, so name it here
        from videos import VIDS
        hero = ['img/gallery/v-%s.jpg' % VIDS[0][0]] + hero
    return (''.join('<link rel="preload" as="image" href="%s" fetchpriority="high">' % h for h in hero) + '<style>#dc-root:empty{min-height:250vh}</style>'
            + ''.join('<link rel="preload" as="font" type="font/woff2" crossorigin href="%s">' % u for u in FONT_PRELOAD.get(look, [])))
