"""Motion layer for both looks (see the 'HDW website: motion and delight proposal' doc).

Sprint 1 (shared): class finder answers visibly (FLIP + sliding highlight + rolling count), phone bar that
knows its place, press/hover/focus states, smooth FAQ answers, photos that arrive gracefully, teacher filter
reflow, section entrances. Everything respects prefers-reduced-motion and only animates transform/opacity.

The page runtime (dcrt.js) rebuilds #dc-root on every state change and fires dc:before / dc:after around it,
so this layer snapshots positions before and animates from them after.
"""
import json, os, re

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
    if (!snap || calm()) { snap = null; return; }
    var s = snap; snap = null;
    // 1. items that stay slide to their new place; new ones rise in; leaving ones fade where they were
    var seen = {}, born = 0;
    root.querySelectorAll('[data-key]').forEach(function (el) {
      var k = el.getAttribute('data-key'); seen[k] = 1; var o = s.keys[k], n = absRect(el);
      if (o) {
        var dx = o.x - n.x, dy = o.y - n.y;
        if (Math.abs(dx) > 1 || Math.abs(dy) > 1) anim(el, [{ transform: 'translate(' + dx + 'px,' + dy + 'px)' }, { transform: 'none' }], { duration: 320, easing: ease() });
      } else {
        anim(el, [{ opacity: 0, transform: 'translateY(10px)' }, { opacity: 1, transform: 'none' }], { duration: 300, delay: 40 * born++, easing: ease(), fill: 'backwards' });
      }
    });
    Object.keys(s.clones).forEach(function (k) {
      if (seen[k]) return;
      var r = s.keys[k], c = s.clones[k];
      if (r.y + r.h < scrollY - 50 || r.y > scrollY + innerHeight + 50) return;
      c.classList.add('m-ghost'); c.removeAttribute('data-key');
      c.style.left = r.x + 'px'; c.style.top = r.y + 'px'; c.style.width = r.w + 'px'; c.style.height = r.h + 'px';
      document.body.appendChild(c);
      var a = anim(c, [{ opacity: 1 }, { opacity: 0, transform: 'scale(.98)' }], { duration: 120, easing: 'ease-out', fill: 'forwards' });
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
        { transform: 'translate(' + (n.x - o.r.x) + 'px,' + (n.y - o.r.y) + 'px)', width: n.w + 'px', height: n.h + 'px', opacity: 1, offset: .8 },
        { transform: 'translate(' + (n.x - o.r.x) + 'px,' + (n.y - o.r.y) + 'px)', width: n.w + 'px', height: n.h + 'px', opacity: 0 }
      ], { duration: 300, easing: ease() });
      if (a) a.onfinish = function () { g.remove(); }; else g.remove();
      anim(el, [{ opacity: .4 }, { opacity: .4, offset: .6 }, { opacity: 1 }], { duration: 300 });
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
    root.querySelectorAll('img').forEach(function (im) {
      if (im.complete && im.naturalWidth) return;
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
      .filter(function (el) { return !el.closest('header') && !el.closest('.m-rev'); });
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
  var path = location.pathname.replace(/^.*\//, '');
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
        if (el.closest('header')) return;
        onReveal(el, 'tape', function (x) { x.classList.add('m-tape', 'm-taped'); }, function (x) { x.classList.add('m-tape'); });
      });
      root.querySelectorAll('div[style*="height:6px"][style*="#DA2A2F"]').forEach(function (el) {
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
          var full = x.textContent, n = 0; x.setAttribute('aria-label', full); x.style.minWidth = x.offsetWidth + 'px';
          var tm = setInterval(function () { n += 1; x.textContent = full.slice(0, n); if (n >= full.length) { clearInterval(tm); x.removeAttribute('aria-label'); x.style.minWidth = ''; } }, 22);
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
    return ('<style>' + CSS + CSS2 + '</style>'
            + '<script>document.documentElement.classList.add("look-' + look + '");window.__imgc=' + json.dumps(c, separators=(',', ':')) + ';</script>'
            + '<script>' + JS + '</script><script>' + JS2 + '</script>')
