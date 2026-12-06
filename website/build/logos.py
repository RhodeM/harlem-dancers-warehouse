"""Logo switcher, built into the one staging site (hdw-review).

Lets Rhoden try the school's current logo and each of the top-5 logos in the real Look A and Look B pages: header,
footer, phone frames and favicon. The choice sticks across pages (localStorage).
Hidden by default: the menu appears only after a ?logo=<key> link has been opened in that browser, so Ms. Faye's
plain link shows no logo menu and no candidate logos (she sees a logo only after Rhoden picks). ?logo=off hides it again.
"""
import os, shutil, json

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, '..', '..', 'brand', 'production', 'dist')
CURRENT = os.path.join(HERE, '..', '..', 'brand', 'current-logo')

LOGOS = [  # key, label (rank by the composite rubric)
    ('current', 'Current logo (two dancers)'),
    ('spotlight', '1 · The Spotlight Stage'),
    ('gatea', '2 · The Gate A'),
    ('stencil', '3 · The Stencil'),
    ('barre', '4 · Wordmark + symbol'),   # Barre H and Gates Up merged (Rhoden, Dec 5): same header
    ('wooda', '5 · The Wood A'),
]
# the merged option uses the barre symbol in the footer and favicon (higher on the rubric); the gate symbol is
# still on the review page. Old links to ?logo=gatesup land on the merged option.
ALIASES = {'gatesup': 'barre'}
DEFAULT = 'spotlight'


def copy_assets(out):
    dst = os.path.join(out, 'logos')
    os.makedirs(os.path.join(dst, 'current'), exist_ok=True)
    for f in os.listdir(CURRENT):
        shutil.copy(os.path.join(CURRENT, f), os.path.join(dst, 'current', f))
    for key, _ in LOGOS:
        if key == 'current':
            continue
        for look in 'AB':
            src = os.path.join(ASSETS, key, look)
            d = os.path.join(dst, key, look.lower())
            os.makedirs(d, exist_ok=True)
            for f in os.listdir(src):
                if f.endswith('.svg') or f.endswith('-32.png') or f.endswith('-180.png'):
                    shutil.copy(os.path.join(src, f), os.path.join(d, f.replace(f'hdw-{key}-{look.lower()}-', '')))


CSS = """
.rv-logo{display:inline-flex;align-items:center;gap:6px;font-weight:700}
.rv-logo[hidden]{display:none}
.rv-logo select{font:600 14px system-ui,-apple-system,'Segoe UI',sans-serif;background:#fff;color:#111;border:0;border-radius:6px;padding:6px 8px;min-height:32px;max-width:260px}
.rv-logo select:focus-visible{outline:3px solid #FFD24A;outline-offset:2px}
img.hdw-logo{display:block;width:auto;max-width:100%}
@media (max-width:760px){#dc-root header img.hdw-logo{height:44px!important}}
"""


def control(look):
    opts = ''.join(f'<option value="{k}">{l}</option>' for k, l in LOGOS)
    return (f'<label class="rv-logo" hidden>Logo <select id="rv-logo" aria-label="Try a logo on this page">'
            f'{opts}<option value="original">Placeholder type (no logo)</option></select></label>')


def js(look):
    return """
(function () {
  var LOOK = '%s', DEF = '%s', KEYS = %s, SYMBOL = ['barre'];
  var ALIAS = %s;
  function ok(k) { return KEYS.indexOf(k) > -1 || k === 'original'; }
  function pick() {             // null = switcher off (anyone who never opened a ?logo= link, e.g. Ms. Faye)
    var q = (location.search.match(/[?&]logo=([a-z]+)/) || [])[1];
    if (q && ALIAS[q]) q = ALIAS[q];
    if (q === 'off') { try { localStorage.removeItem('hdw-logo'); } catch (e) {} return null; }
    if (q && ok(q)) { try { localStorage.setItem('hdw-logo', q); } catch (e) {} return q; }
    try { var s = localStorage.getItem('hdw-logo'); if (s && ALIAS[s]) s = ALIAS[s]; if (s && ok(s)) return s; } catch (e) {}
    return null;
  }
  var cur = pick();
  if (!cur) return;
  function dark(el) {            // is the nearest painted background dark?
    for (var n = el; n && n.nodeType === 1; n = n.parentElement) {
      var c = getComputedStyle(n).backgroundColor.match(/[\\d.]+/g);
      if (c && (c.length < 4 || +c[3] > 0.5)) return (0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]) / 255 < 0.45;
    }
    return false;
  }
  function src(kind, el) {
    if (kind === 'horizontal' && SYMBOL.indexOf(cur) > -1) kind = 'header';   // symbol designs: name only in headers
    return 'logos/' + cur + '/' + LOOK + '/' + kind + (dark(el) ? '-reversed' : '') + '.svg'; }
  function slots() {
    var out = [], root = document.getElementById('dc-root'); if (!root) return out;
    // slots already swapped keep their kind: once a logo replaces the type, the text that found them is gone
    root.querySelectorAll('[data-kind]').forEach(function (el) { out.push([el, el.getAttribute('data-kind')]); });
    function seen(el) { return out.some(function (o) { return o[0] === el || o[0].contains(el) || el.contains(o[0]); }); }
    // header and phone-frame brand links: links home that carry the name
    root.querySelectorAll('a[href$="-home.html"]').forEach(function (a) {
      if (!seen(a) && /dancer|HDW/i.test(a.getAttribute('data-orig') || a.innerHTML)) out.push([a, 'horizontal']);
    });
    // phone frames and any other name lockup set in type (not links): the type logo, plus its colour dots
    root.querySelectorAll('span').forEach(function (sp) {
      if (sp.closest('footer') || sp.closest('a[href$="-home.html"]')) return;
      var t = (sp.getAttribute('data-orig') ? sp.getAttribute('data-txt') : sp.textContent).replace(/\\s+/g, ' ').trim();
      if (!/^(harlem dancer.s ?warehouse|HDW)$/i.test(t)) return;
      var p = sp.parentElement;
      var grp = (p && p.tagName === 'SPAN' && p.children.length === 2) ? p : sp;
      if (seen(grp)) return;
      out.push([grp, 'horizontal']);
    });
    // footer name block
    root.querySelectorAll('footer div').forEach(function (d) {
      if (!seen(d) && d.children.length <= 1 && /^(harlem dancer.s\\s*warehouse|warehouse)$/i.test((d.getAttribute('data-orig') ? d.getAttribute('data-txt') : d.textContent).trim())) out.push([d, 'primary']);
    });
    return out;
  }
  // the placeholder type logo carries a row of class-colour dots (Look B) and an HDW monogram box (Look A);
  // next to a real mark both read as extra logos, so the current-logo option shows the mark and the name only
  function nameOnly(html) {
    var t = document.createElement('div'); t.innerHTML = html;
    t.querySelectorAll('span').forEach(function (sp) {
      var kids = sp.children;
      if (kids.length > 2 && Array.prototype.every.call(kids, function (k) { return /border-radius:\\s*50%%/.test(k.getAttribute('style') || '') && !k.textContent.trim(); })) sp.remove();
    });
    // the placeholder's HDW monogram box is a second logo next to a real mark: drop it too
    t.querySelectorAll('span,div').forEach(function (n) { if (!n.children.length && n.textContent.trim() === 'HDW') n.remove(); });
    if (t.textContent.trim() === 'HDW') return '';
    return t.innerHTML;
  }
  // Look A's phone header carried only the HDW monogram; with it gone, the mark gets the name beside it
  var PHONE_NAME = '<span style="font-family:Big Shoulders Display,sans-serif;font-weight:700;font-size:16px;line-height:1.05;text-transform:uppercase;letter-spacing:.04em;color:#F4EFE6">The Harlem<br>Dancer\u2019s Warehouse</span>';
  // On a phone, a one-line name beside the dark tile pushes the menu button onto a second row: use the two-line name there.
  function curName(el, onDark) {
    var nm = nameOnly(el.getAttribute('data-orig'));
    if (!nm || (onDark && window.innerWidth <= 600 && nm.indexOf('<br') < 0)) return PHONE_NAME;
    return nm;
  }
  var busy = false;
  function apply() {
    if (busy) return; busy = true;
    slots().forEach(function (s) {
      var el = s[0], kind = s[1];
      if (!el.hasAttribute('data-orig')) { el.setAttribute('data-orig', el.innerHTML); el.setAttribute('data-txt', el.textContent); el.setAttribute('data-h', el.getBoundingClientRect().height); el.setAttribute('data-style', el.getAttribute('style') || ''); el.setAttribute('data-kind', kind); }
      if (cur === 'original') { if (el.getAttribute('data-on')) { el.innerHTML = el.getAttribute('data-orig'); el.setAttribute('style', el.getAttribute('data-style')); el.removeAttribute('data-on'); } return; }
      var phone = /phone/.test(location.pathname);
      var want = cur === 'current' ? 'current-' + kind : src(kind, el.parentElement || el);
      if (el.getAttribute('data-on') === want) return;
      var h = kind === 'primary' ? (LOOK === 'a' ? 132 : 104) : (phone ? 40 : 64);
      if (cur === 'current') {      // the school's logo: its black tile on dark grounds; black and red on light grounds
        var onDark = dark(el.parentElement || el);
        el.innerHTML = kind === 'primary'
          ? (onDark ? '<img class="hdw-logo" src="logos/current/full.png" alt="The Harlem Dancer\\u2019s Warehouse, Inc." style="height:' + (h + 40) + 'px;border-radius:8px">'
                    : '<img class="hdw-logo" src="logos/current/full-light.png" alt="The Harlem Dancer\\u2019s Warehouse, Inc." style="height:' + (h + 40) + 'px">')
          : '<span style="display:inline-flex;align-items:center;gap:12px">' + (onDark ? '<img class="hdw-logo" src="logos/current/mark.png" alt="" style="height:' + (phone ? 34 : 48) + 'px;border-radius:6px">' : '<img class="hdw-logo" src="logos/current/mark-light.png" alt="" style="height:' + (phone ? 30 : 42) + 'px">') + '' + curName(el, onDark) + '</span>';
        el.setAttribute('style', el.getAttribute('data-style'));
        if ((el.getAttribute('data-txt') || '').trim() === 'HDW') { el.style.border = '0'; el.style.padding = '0'; el.style.background = 'none'; }
        el.setAttribute('data-on', want);
        return;
      }
      el.innerHTML = '<img class="hdw-logo" src="' + want + '" alt="The Harlem Dancer\\u2019s Warehouse" style="height:' + h + 'px">';
      el.setAttribute('data-on', want);
      el.style.border = '0'; el.style.padding = '0'; el.style.background = 'none';
    });
    var ico = document.querySelector('link[rel=icon]');
    if (cur === 'original') { if (ico) ico.remove(); }
    else {
      if (!ico) { ico = document.createElement('link'); ico.rel = 'icon'; document.head.appendChild(ico); }
      if (cur === 'current') { ico.href = 'logos/current/icon-180.png'; ico.type = 'image/png'; }
      else { ico.href = 'logos/' + cur + '/' + LOOK + '/icon.svg'; ico.type = 'image/svg+xml'; }
    }
    busy = false;
  }
  function start() {
    var sel = document.getElementById('rv-logo');
    if (sel) {
      sel.closest('.rv-logo').hidden = false;
      sel.value = cur;
      sel.addEventListener('change', function () {
        cur = sel.value; try { localStorage.setItem('hdw-logo', cur); } catch (e) {}
        var u = new URL(location.href); u.searchParams.set('logo', cur); history.replaceState(null, '', u);
        apply();
      });
    }
    var root = document.getElementById('dc-root');
    if (root) new MutationObserver(function () { apply(); }).observe(root, { childList: true, subtree: true });
    apply();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
  window.addEventListener('load', apply);
})();
""" % (look, DEFAULT, json.dumps([k for k, _ in LOGOS]), json.dumps(ALIASES))
