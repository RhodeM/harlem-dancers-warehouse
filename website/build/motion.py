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
    return ('<style>' + CSS + '</style>'
            + '<script>document.documentElement.classList.add("look-' + look + '");window.__imgc=' + json.dumps(c, separators=(',', ':')) + ';</script>'
            + '<script>' + JS + '</script>')
