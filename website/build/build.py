#!/usr/bin/env python3
"""Build the standalone review site from the design-canvas boards."""
import re, os, shutil, html, json, sys
import logos as LG
import motion as MO
LOGOS = True  # logo switcher is part of the one staging site; hidden unless a ?logo= link is opened

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '..', 'boards')
OUT = os.path.join(HERE, '..', 'dist')

LOOKS = {
    'a': {'name': 'A · The Warehouse', 'short': 'Look A', 'prefix': 'A'},
    'b': {'name': 'B · Every Saturday', 'short': 'Look B', 'prefix': 'B'},
}
# (slug, label, source file per look, viewport width)
PAGES = [
    ('home', 'Home', {'a': 'A-Home', 'b': 'B-Home'}, 1440),
    ('phone', 'On a phone', {'a': 'A-Mobile', 'b': 'B-Mobile'}, 440),
    ('classes', 'Classes', {'a': 'A-Classes', 'b': 'B-Classes'}, 1440),
    ('teachers', 'Teachers', {'a': 'A-Teachers', 'b': 'B-Teachers'}, 1440),
    ('parents', 'For parents', {'a': 'A-Families', 'b': 'B-Families'}, 1440),
    ('recital', 'Recital', {'a': 'A-Recital', 'b': 'B-Recital'}, 1440),
    ('gallery', 'Gallery', {'a': 'A-Gallery', 'b': 'B-Gallery'}, 1440),
    ('give', 'Give', {'a': 'A-Give', 'b': 'B-Give'}, 1440),
    ('story', 'Our story', {'a': 'A-Story', 'b': 'B-Story'}, 1440),
    ('look', 'Colors and type', {'a': 'Main', 'b': 'B-Identity'}, 1440),
]
LINKMAP = {}
for slug, _, src, _ in PAGES:
    for k, f in src.items():
        LINKMAP[f + '.dc.html'] = f'{k}-{slug}.html'

BAR_CSS = """
html.rv-embed .rv-bar,html.rv-embed .rv-foot,html.rv-embed .rv-note,html.rv-embed .rv-notebtn{display:none!important}
.rv-bar{font:500 14px/1.3 system-ui,-apple-system,'Segoe UI',sans-serif;background:#111;color:#fff;padding:10px 20px;display:flex;flex-wrap:wrap;gap:6px 6px;align-items:center}
.rv-bar a{color:#fff;text-decoration:none;padding:6px 8px;border-radius:6px;min-height:20px}
.rv-bar a:hover{background:#333;color:#fff}
.rv-bar a[aria-current=page]{background:#fff;color:#111}
.rv-bar .rv-tag{background:#FFD24A;color:#111;font-weight:700;padding:4px 8px;border-radius:4px;letter-spacing:.04em;font-size:12px}
.rv-bar .rv-look{font-weight:700}
.rv-bar .rv-home{margin-left:auto}
.rv-bar a:focus-visible{outline:3px solid #FFD24A;outline-offset:2px}
.rv-foot{font:500 16px/1.4 system-ui,-apple-system,'Segoe UI',sans-serif;background:#111;color:#fff;padding:22px 24px;display:flex;flex-wrap:wrap;gap:12px;justify-content:space-between;align-items:center}
.rv-foot a{color:#fff;font-weight:700;text-decoration:none;border:2px solid #fff;border-radius:8px;padding:10px 16px}
.rv-foot a:hover{background:#fff;color:#111}
.rv-notebtn{font:700 14px system-ui,-apple-system,'Segoe UI',sans-serif;background:#FFD24A;color:#111;border:0;border-radius:6px;padding:7px 10px;cursor:pointer;min-height:32px}
.rv-bar a.rv-notebtn,.rv-bar a.rv-notebtn:visited{color:#111}
.rv-bar a.rv-notebtn:hover{background:#FFE07A;color:#111}
.rv-notebtn:focus-visible,.rv-note button:focus-visible{outline:3px solid #fff;outline-offset:2px}
.rv-note{position:fixed;right:20px;bottom:20px;z-index:90;width:min(380px,calc(100vw - 24px));background:#fff;color:#111;border-radius:14px;box-shadow:0 12px 40px rgba(0,0,0,.28);padding:16px;display:flex;flex-direction:column;gap:10px;font:16px/1.45 system-ui,-apple-system,'Segoe UI',sans-serif}
.rv-note[hidden]{display:none}
.rv-note label{font-weight:700}
.rv-note textarea{min-height:120px;font:16px/1.45 system-ui,sans-serif;padding:10px 12px;border:1.5px solid #8a8794;border-radius:10px;resize:vertical}
.rv-note textarea:focus-visible{outline:3px solid #1A56DB;outline-offset:1px}
.rv-note-actions{display:flex;justify-content:space-between;align-items:center;gap:10px}
.rv-note-actions span{color:#5b5866;font-size:14px}
.rv-note button{font:700 15px system-ui,sans-serif;background:#111;color:#fff;border:0;border-radius:10px;padding:10px 18px;min-height:44px;cursor:pointer}
.rv-menu{display:none}
@media (max-width:760px){
.rv-bar{padding:8px 12px}
.rv-bar .rv-page{display:none}
.rv-bar .rv-tag{font-size:11px}
.rv-bar .rv-wide{display:none}
.rv-bar .rv-look{font-size:13px}
.rv-note{right:12px;bottom:96px}
/* phone QA (Dec 5): timelines stack, tiny labels grow to 12px, footer links get room to tap */
#dc-root li[style*="grid-template-columns:180px 1fr"],#dc-root li[style*="grid-template-columns:150px 1fr"]{grid-template-columns:1fr!important;gap:8px!important}
#dc-root [style*="font-size:10px"],#dc-root [style*="font-size:11px"]{font-size:12px!important}
#dc-root footer a{display:inline-block;padding-top:6px;padding-bottom:6px}
  #dc-root .age-grid{grid-template-columns:repeat(4,1fr)!important;align-self:stretch!important;width:100%}
  #dc-root .age-grid button{min-width:0!important;padding:0 4px!important;white-space:nowrap}
}
"""


# Colors-and-type pages are fixed-width brand canvases: on a phone, scale them to fit instead of scrolling sideways.
FIT_JS = """<script>(function () {
  function fit() {
    var r = document.getElementById('dc-root'); if (!r) return;
    r.style.zoom = '';
    var w = Math.max(r.scrollWidth, document.documentElement.scrollWidth);
    if (w > innerWidth + 4) r.style.zoom = (innerWidth / w).toFixed(4);
  }
  addEventListener('load', function () { setTimeout(fit, 300); });
  addEventListener('resize', fit);
})();</script>"""


# Phone boards: let the two phone frames sit side by side on a computer and stack on a phone.
PHONE_CSS = """
#dc-root>div{width:auto!important;height:auto!important;min-height:calc(100vh - 120px);flex-wrap:wrap;justify-content:center;padding:40px 16px 56px!important}
"""


# Desktop pages: the review bar scrolls away with the page; the site's own header sticks to the top.
STICKY_CSS = {
    'a': """
html{scroll-padding-top:96px}
@media (max-width:440px){#dc-root h1[style*="clamp(64px"]{font-size:min(64px,15vw)!important}}
#dc-root header{position:sticky;top:0;z-index:50}
@media (max-width:760px){
body{padding-bottom:86px}
#dc-root header>div{padding:10px 16px!important;gap:10px!important}
#dc-root header nav{display:none!important}
#dc-root header nav.rv-open{display:flex!important;flex-direction:column;flex-basis:100%;order:5;margin:0!important;gap:0!important;padding:2px 0 10px}
#dc-root header nav.rv-open a{padding:14px 2px;font-size:22px!important;border-top:1px solid #3A3835}
#dc-root header a[href$="home.html"]:first-child>span+span{display:none}
.rv-menu{display:inline-flex;margin-left:auto;width:48px;height:48px;align-items:center;justify-content:center;flex-direction:column;gap:6px;background:transparent;border:0;cursor:pointer}
.rv-menu span{display:block;width:26px;height:3px;background:#F5F3EE}
.rv-menu[aria-expanded=true] span:nth-child(2){opacity:0}
.rv-menu:focus-visible{outline:3px solid #F6C445;outline-offset:2px}
#dc-root header nav+div{position:fixed;left:0;right:0;bottom:0;z-index:60;display:flex!important;gap:10px;padding:10px 12px 16px;background:#141414;border-top:1px solid #3A3835}
#dc-root header nav+div a{text-align:center}
#dc-root header nav+div a:first-child{order:2;flex:0 0 96px}
#dc-root header nav+div a:last-child{order:1;flex:1}
.tbl-wrap{overflow:visible!important}
.tbl-wrap>div{min-width:0!important}
.tbl-head{display:none!important}
.tbl-row{grid-template-columns:auto minmax(0,1fr) auto!important;grid-template-areas:"t t e" "n n e" "a r e" "l l e";gap:4px 8px!important;align-items:start!important}
.tbl-row>:nth-child(1){grid-area:t}
.tbl-row>:nth-child(2){grid-area:n}
.tbl-row>:nth-child(3){grid-area:a}
.tbl-row>:nth-child(3)::after{content:" ·"}
.tbl-row>:nth-child(4){grid-area:r}
.tbl-row>:nth-child(5):not(a){grid-area:l}
.tbl-row>:nth-child(5):not(a)::before{content:"Level "}
.tbl-row>a{grid-area:e;align-self:center}
}
""",
    'b': """
html{scroll-padding-top:96px}
#dc-root header{position:sticky;top:0;z-index:50;border-image:conic-gradient(#FBF9F6 0 0) fill 0//0 100vmax}
#dc-root header::after{content:"";position:absolute;left:50%;bottom:0;width:100vw;height:1px;transform:translateX(-50%);background:#E4E0EA}
@media (max-width:760px){
body{padding-bottom:92px}
#dc-root header{padding:10px 16px!important;gap:10px!important}
#dc-root header nav{display:none!important}
#dc-root header nav.rv-open{display:flex!important;flex-direction:column;flex-basis:100%;order:5;margin:0!important;gap:8px!important;padding:4px 0 12px}
#dc-root header nav.rv-open a{padding:14px 18px;font-size:20px!important;background:#FFFFFF;border-radius:18px;text-decoration:none!important}
.rv-menu{display:inline-flex;margin-left:auto;width:48px;height:48px;align-items:center;justify-content:center;flex-direction:column;gap:4px;background:#FFFFFF;border:2px solid #1B1530;border-radius:50%;cursor:pointer}
.rv-menu span{display:block;width:18px;height:2px;background:#1B1530}
.rv-menu span:nth-child(3){display:none}
.rv-menu[aria-expanded=true]{background:#1B1530}
.rv-menu[aria-expanded=true] span{background:#FFFFFF}
.rv-menu:focus-visible{outline:3px solid #1A56DB;outline-offset:2px}
#dc-root header nav+div{position:fixed;left:12px;right:12px;bottom:16px;z-index:60;display:flex!important;gap:8px;padding:8px;background:#1B1530;border-radius:999px}
#dc-root header nav+div a{text-align:center}
#dc-root header nav+div a:first-child{order:2;flex:0 0 88px;background:#FFFFFF;border-color:#FFFFFF!important;color:#1B1530}
#dc-root header nav+div a:last-child{order:1;flex:1}
}
""",
}


NOTE_JS = """
(function () {
  document.addEventListener('click', function (e) {
    var m = e.target.closest && e.target.closest('.rv-menu'); if (!m) return;
    var nav = m.parentElement.querySelector('nav'); if (!nav) return;
    var o = nav.classList.toggle('rv-open');
    m.setAttribute('aria-expanded', String(o)); m.setAttribute('aria-label', o ? 'Close menu' : 'Open menu');
  });
})();
"""


def split_board(text):
    helmet = re.search(r'<helmet>(.*?)</helmet>', text, re.S)
    helmet = helmet.group(1) if helmet else ''
    script = re.search(r'<script type="text/x-dc"[^>]*>(.*?)</script>', text, re.S)
    script = script.group(1) if script else ''
    body = re.search(r'<x-dc>(.*?)</x-dc>', text, re.S).group(1)
    body = re.sub(r'<helmet>.*?</helmet>', '', body, flags=re.S)
    body = re.sub(r'<script type="text/x-dc".*?</script>', '', body, flags=re.S)
    title = re.search(r'<title>(.*?)</title>', text, re.S).group(1)
    body = re.sub(r'href="([A-Za-z]+-[A-Za-z]+\.dc\.html)(#[^"]*)?"',
                  lambda m: f'href="{LINKMAP.get(m.group(1), m.group(1))}{m.group(2) or ""}"', body)
    # review site only: mock forms must not read as real signups
    body = body.replace('You’re on the list. We’ll email you the day tickets open.',
                        'Demo only: on the real site this adds you to the ticket alert list. Nothing was sent.')
    if '<header' in body and '<nav' in body:
        body = body.replace('<nav', '<button class="rv-menu" type="button" aria-label="Open menu" aria-expanded="false"><span></span><span></span><span></span></button>\n<nav', 1)
    return title, helmet, body.strip(), script.strip()


def bar(look, slug):
    items = []
    for s, label, src, _ in PAGES:
        cur = ' aria-current="page"' if s == slug else ''
        items.append(f'<a class="rv-page" href="{look}-{s}.html"{cur}>{label}</a>')
    other = 'b' if look == 'a' else 'a'
    return (f'<nav class="rv-bar" aria-label="Review navigation"><span class="rv-tag">DRAFT FOR REVIEW</span>'
            f'<span class="rv-look">{LOOKS[look]["name"]}</span>{"".join(items)}'
            f'<a class="rv-notebtn" href="https://hdw-promo.pages.dev/#website" style="text-decoration:none">✎ Give feedback ↗</a>'
            f'<a href="{other}-{slug}.html">View in {LOOKS[other]["short"]} →</a>'
            f'{LG.control(look) if LOGOS else ""}'
            f'<a class="rv-home" href="index.html">← Overview</a></nav>')


def foot(look, i):
    prev = PAGES[i - 1] if i > 0 else None
    nxt = PAGES[i + 1] if i + 1 < len(PAGES) else None
    left = f'<a href="{look}-{prev[0]}.html">← {prev[1]}</a>' if prev else '<a href="index.html">← Overview</a>'
    right = f'<a href="{look}-{nxt[0]}.html">Next: {nxt[1]} →</a>' if nxt else '<a href="https://hdw-promo.pages.dev/#website">Give feedback ↗</a>'
    return (f'<footer class="rv-foot"><span>Draft for review. Anything in [brackets] is a placeholder we still need to confirm.</span>'
            f'<span style="display:flex;gap:12px;flex-wrap:wrap">{left}{right}</span></footer>')


def build():
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    shutil.copy(os.path.join(HERE, 'dcrt.js'), OUT)
    shutil.copytree(os.path.join(SRC, 'img'), f'{OUT}/img')
    for look in LOOKS:
        for i, (slug, label, src, width) in enumerate(PAGES):
            title, helmet, body, script = split_board(open(f'{SRC}/{src[look]}.dc.html').read())
            page = f"""<!doctype html>
<html lang="en" data-page="{slug}">
<head>
<meta charset="utf-8">
<script>try{{if(/[?&]embed=1/.test(location.search))sessionStorage.setItem("rv-embed","1");if(sessionStorage.getItem("rv-embed"))document.documentElement.className+=" rv-embed";}}catch(e){{}}</script>
<meta name="viewport" content="{'width=device-width, initial-scale=1' if width == 1440 and slug != 'look' else 'width=' + str(width)}">
<meta name="robots" content="noindex,nofollow">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>{MO.head(look, body)}
<title>{html.escape(LOOKS[look]['name'])} · {label} · HDW website draft</title>
{helmet}
<style>{BAR_CSS}{LG.CSS if LOGOS else ''}{PHONE_CSS if slug == 'phone' else ''}{STICKY_CSS[look] if slug not in ('phone', 'look') else ''}</style>
</head>
<body>
{bar(look, slug)}
<main id="dc-root"></main>
<template id="dc-tpl">
{body}
</template>
{foot(look, i)}
<script>{NOTE_JS.replace('__ID__', look + '-' + slug).replace('__LABEL__', LOOKS[look]['short'] + ' · ' + label)}</script>
<script src="dcrt.js"></script>
<script>
{script}
</script>
{MO.tags(look, body + script, SRC)}
{'<script>' + LG.js(look) + '</script>' if LOGOS else ''}
{FIT_JS if slug == 'look' else ''}
</body>
</html>
"""
            open(f'{OUT}/{look}-{slug}.html', 'w').write(page)
    shutil.copy(os.path.join(HERE, 'overview.html'), f'{OUT}/index.html')
    # production previews (exactly what would launch, per look) under /prod-a/ and /prod-b/; the whole review site stays out of search
    import prod
    for lk in LOOKS:
        prod.build(lk, base=f'/prod-{lk}/', out=f'{OUT}/prod-{lk}', img_base='/')
        for cfg in ('_headers', '_redirects'):  # only work at a site's root; the uploader rejects them in sub-folders
            os.remove(f'{OUT}/prod-{lk}/{cfg}')
    open(f'{OUT}/_headers', 'w').write('/*\n  X-Robots-Tag: noindex, nofollow\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n')
    if LOGOS:
        LG.copy_assets(OUT)
    print(sorted(os.listdir(OUT)))


if __name__ == '__main__':
    build()
