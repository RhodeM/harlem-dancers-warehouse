#!/usr/bin/env python3
"""Production build: one look, clean URLs, real titles, share tags, sitemap, headers. No review chrome.

  python3 website/build/prod.py a            -> website/dist-prod/a/  (base "/", ready to deploy to the real domain)
  python3 website/build/prod.py a --base /prod-a/ --out <dir>   (a preview copy that lives under a sub-path)
  add --strict to fail if any [bracketed placeholder] is still on a page (the launch gate)

Same boards and motion layer as the review site (build.py); this only changes the wrapper around them.
"""
import html, json, os, re, shutil, sys
import build as BL
import motion as MO
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.join(HERE, '..', '..')
SITE = 'https://www.theharlemdancerswarehouse.org'
NAME = 'The Harlem Dancer’s Warehouse'
AKADA = 'https://app.akadadance.com/customer/classes?schoolId=AK605073J'
EMAIL = 'theharlemdancerswarehouse@gmail.com'

# slug -> (board, url path, nav label)
PAGES = [
    ('home', 'Home', '', 'Home'),
    ('classes', 'Classes', 'classes', 'Classes'),
    ('teachers', 'Teachers', 'teachers', 'Teachers'),
    ('parents', 'Families', 'parents', 'For parents'),
    ('recital', 'Recital', 'recital', 'Recital'),
    ('gallery', 'Gallery', 'gallery', 'Gallery'),
    ('give', 'Give', 'give', 'Give'),
    ('story', 'Story', 'story', 'Our story'),
]
TITLE = {'home': f'{NAME} · Kids’ dance classes in Harlem'}
DESC = {
    'home': 'Dance classes for kids ages 2 to 18 in Central Harlem: ballet, tap, hip-hop, house, African and creative dance. Saturdays at Mott Hall High School.',
    'classes': 'Every Saturday class by age, time and teacher, plus what to wear. Ages 2 to 18 at Mott Hall High School, 6 Edgecombe Ave.',
    'teachers': 'Meet the working artists who teach Saturday classes at The Harlem Dancer’s Warehouse, led by founder Ms. Faye Yvette McQueen.',
    'parents': 'Everything families need before the first Saturday: how to enroll, what it costs, getting here, policies and answers to common questions.',
    'recital': 'Every June our dancers take the stage at Mott Hall High School. Show dates, tickets and what families need for recital day.',
    'gallery': 'Photos and videos from Saturday classes, picture day and three spring recitals in Harlem.',
    'give': 'Support a Harlem nonprofit dance school. Your gift keeps classes affordable and puts Harlem kids on stage.',
    'story': 'How Faye Yvette McQueen built three dance schools, from Atlanta to Harlem, and the mission behind The Harlem Dancer’s Warehouse.',
}
THEME = {'a': '#141414', 'b': '#FBF9F6'}
# old Square Online URLs -> new pages (301), so links and search results keep working after the switch
REDIRECTS = [
    ('/about', '/story'), ('/contact-us', '/parents#here'), ('/daycare-program', '/'),
    ('/master-dance-classes', '/teachers'), ('/product/*', '/teachers'), ('/shop/*', '/'),
    ('/home', '/'), ('/index.html', '/'),
]
HEADERS = """/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  X-Frame-Options: SAMEORIGIN
  Permissions-Policy: camera=(), microphone=(), geolocation=(), interest-cohort=()
  Strict-Transport-Security: max-age=31536000; includeSubDomains
/img/*
  Cache-Control: public, max-age=2592000, immutable
/*.js
  Cache-Control: public, max-age=86400
"""
PLACEHOLDER = re.compile(r'\[([^\]]*[A-Za-z_][^\]]*)\]')
sys.path.insert(0, os.path.join(REPO, 'i18n'))


def placeholders(board_path):
    """[Bracketed] items still in the page's copy (markup and script data), via the copy extractor."""
    from extract import markup_units, script_units
    from bs4 import BeautifulSoup
    soup = BeautifulSoup(open(board_path, encoding='utf-8').read(), 'html.parser')
    out = set()
    for text, kind in markup_units(soup) + script_units(soup):
        for m in PLACEHOLDER.findall(re.sub(r'<[^>]+>', ' ', text)):
            out.add(m.strip())
    return sorted(out)


def og_image(look, out):
    """1200x630 share image: Ms. Faye's class photo + the school name, in the look's style."""
    W, H = 1200, 630
    fonts = os.path.join(REPO, 'brand', 'work', 'fonts')
    im = Image.new('RGB', (W, H), THEME[look])
    ph = Image.open(os.path.join(BL.SRC, 'img', 'faye-class-decal.jpg')).convert('RGB')
    pw = 640; r = max(pw / ph.width, H / ph.height); ph = ph.resize((int(ph.width * r), int(ph.height * r)), Image.LANCZOS)
    x0 = int((ph.width - pw) * .44); ph = ph.crop((x0, 0, x0 + pw, H)); im.paste(ph, (0, 0))
    d = ImageDraw.Draw(im)
    if look == 'a':
        f1 = ImageFont.truetype(os.path.join(fonts, 'BigShouldersDisplay-900.ttf'), 92)
        f2 = ImageFont.truetype(os.path.join(fonts, 'JetBrainsMono-500.ttf'), 24)
        d.rectangle((640, 0, 652, H), fill='#DA2A2F')
        y = 110
        for line in ('THE HARLEM', 'DANCER’S', 'WAREHOUSE'):
            d.text((700, y), line, font=f1, fill='#F5F3EE'); y += 92
        d.text((700, y + 34), 'KIDS 2–18 · SATURDAYS', font=f2, fill='#F6C445')
        d.text((700, y + 70), 'CENTRAL HARLEM', font=f2, fill='#F6C445')
    else:
        f1 = ImageFont.truetype(os.path.join(fonts, 'BricolageGrotesque-800.ttf'), 70)
        f2 = ImageFont.truetype(os.path.join(fonts, 'Figtree-700.ttf'), 30)
        y = 130
        for line in ('harlem', 'dancer’s', 'warehouse'):
            d.text((700, y), line, font=f1, fill='#1B1530'); y += 78
        for i, c in enumerate(['#FFD24A', '#8DB8FF', '#A8DE9A', '#F7B3CF', '#FFB59A', '#C9B8F2']):
            d.ellipse((702 + i * 30, y + 26, 720 + i * 30, y + 44), fill=c)
        d.text((700, y + 76), 'Dance classes for kids 2–18', font=f2, fill='#1B1530')
        d.text((700, y + 116), 'Every Saturday in Harlem', font=f2, fill='#5A3FB8')
    im.save(os.path.join(out, 'og.jpg'), quality=86)


def icons(out):
    cur = os.path.join(REPO, 'brand', 'current-logo')  # the school's logo today; swap when the new one is approved
    shutil.copy(os.path.join(cur, 'icon-32.png'), os.path.join(out, 'favicon.png'))
    shutil.copy(os.path.join(cur, 'icon-180.png'), os.path.join(out, 'apple-touch-icon.png'))
    shutil.copy(os.path.join(cur, 'icon-512.png'), os.path.join(out, 'icon-512.png'))


def jsonld():
    return json.dumps({
        '@context': 'https://schema.org', '@type': 'DanceSchool', 'name': 'The Harlem Dancer’s Warehouse, Inc.',
        'description': DESC['home'], 'url': SITE + '/', 'telephone': '+1-929-358-5330', 'email': EMAIL,
        'image': SITE + '/og.jpg', 'logo': SITE + '/icon-512.png', 'nonprofitStatus': 'Nonprofit501c3',
        'address': {'@type': 'PostalAddress', 'streetAddress': '6 Edgecombe Ave, 4th floor', 'addressLocality': 'New York',
                    'addressRegion': 'NY', 'postalCode': '10030', 'addressCountry': 'US'},
        'openingHoursSpecification': [{'@type': 'OpeningHoursSpecification', 'dayOfWeek': 'https://schema.org/Saturday', 'opens': '09:30', 'closes': '14:00'}],
        'founder': {'@type': 'Person', 'name': 'Faye Yvette McQueen'},
        'sameAs': ['https://www.instagram.com/theharlemdancerswarehouse/', 'https://www.facebook.com/thedancerswarehouseinc/',
                   'https://www.youtube.com/@theharlemdancerswarehouse'],
    }, ensure_ascii=False)


NOSCRIPT = """<noscript><div style="max-width:640px;margin:40px auto;padding:0 20px;font:17px/1.6 system-ui,sans-serif">
<h1 style="font-size:28px;line-height:1.2">The Harlem Dancer’s Warehouse</h1>
<p>Dance classes for kids ages 2 to 18, every Saturday from 9:30 a.m. to 2 p.m. at Mott Hall High School, 6 Edgecombe Ave, 4th floor, New York, NY 10030.</p>
<p><a href="__AKADA__">See classes and enroll on Akada</a> · <a href="tel:+19293585330">(929) 358-5330</a> · <a href="mailto:__EMAIL__">__EMAIL__</a></p>
<p>Please turn on JavaScript to see the full site.</p></div></noscript>""".replace('__AKADA__', AKADA).replace('__EMAIL__', EMAIL)


def page(look, slug, board, path, label, base, img_base=None):
    title, helmet, body, script = BL.split_board(open(f'{BL.SRC}/{look.upper()}-{board}.dc.html').read())
    # staging names (a-classes.html) -> clean production paths
    for s2, b2, p2, _ in PAGES:
        body = re.sub(r'href="%s-%s\.html(#[^"]*)?"' % (look, s2), lambda m: 'href="%s%s%s"' % (base, p2, m.group(1) or ''), body)
    t = TITLE.get(slug, f'{label} · {NAME}')
    url = SITE + '/' + path
    head = f"""<!doctype html>
<html lang="en" data-page="{slug}" data-base="{base}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(t)}</title>
<meta name="description" content="{html.escape(DESC[slug])}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="{html.escape(NAME)}">
<meta property="og:title" content="{html.escape(t)}"><meta property="og:description" content="{html.escape(DESC[slug])}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}/og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="{THEME[look]}">
<link rel="icon" type="image/png" href="{base}favicon.png"><link rel="apple-touch-icon" href="{base}apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>{MO.head(look, body)}
{helmet}
<style>{BL.BAR_CSS}{BL.STICKY_CSS[look]}
.skip{{position:absolute;left:12px;top:-60px;z-index:200;padding:10px 16px;background:#fff;color:#111;font:700 16px system-ui,sans-serif;border-radius:8px}}.skip:focus{{top:12px}}</style>
{'<script type="application/ld+json">' + jsonld() + '</script>' if slug == 'home' else ''}
</head>
<body>
<a class="skip" href="#dc-root">Skip to content</a>
<main id="dc-root" tabindex="-1"></main>
{NOSCRIPT}
<template id="dc-tpl">
{body}
</template>
<script>{BL.NOTE_JS}</script>
<script src="dcrt.js"></script>
<script>
{script}
</script>
{MO.tags(look, body + script, BL.SRC)}
</body>
</html>
"""
    # every asset path from the site root (or the preview's sub-path)
    ib = img_base if img_base is not None else base
    head = head.replace('"img/', f'"{ib}img/').replace("'img/", f"'{ib}img/").replace('src="dcrt.js"', f'src="{base}dcrt.js"')
    return head, body


def build(look, base='/', out=None, strict=False, img_base=None):
    """img_base: serve photos from another folder (the review site's previews share its /img/)."""
    out = out or os.path.join(HERE, '..', 'dist-prod', look)
    if os.path.exists(out):
        shutil.rmtree(out)
    os.makedirs(out)
    shutil.copy(os.path.join(HERE, 'dcrt.js'), out)
    if img_base is None:
        shutil.copytree(os.path.join(BL.SRC, 'img'), os.path.join(out, 'img'))
    gate = {}
    for slug, board, path, label in PAGES:
        doc, body = page(look, slug, board, path, label, base, img_base)
        open(os.path.join(out, (path or 'index') + '.html'), 'w', encoding='utf-8').write(doc)
        found = placeholders(f'{BL.SRC}/{look.upper()}-{board}.dc.html')
        if found:
            gate[path or 'home'] = found
    # 404: a small standalone page in the look's style (no runtime), links from the site root
    st = {'a': ('#141414', '#F5F3EE', '#DA2A2F', "'Big Shoulders Display',sans-serif", 'uppercase', 'https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@900&display=swap', '#F6C445'),
          'b': ('#FBF9F6', '#1B1530', '#5A3FB8', "'Bricolage Grotesque',sans-serif", 'none', 'https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,800&display=swap', '#5A3FB8')}[look]
    nf = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Page not found · {html.escape(NAME)}</title><meta name="robots" content="noindex"><link rel="icon" type="image/png" href="{base}favicon.png">
<link href="{st[5]}" rel="stylesheet"><style>body{{margin:0;min-height:100vh;display:flex;align-items:center;justify-content:center;background:{st[0]};color:{st[1]};font:18px/1.6 system-ui,-apple-system,'Segoe UI',sans-serif;padding:24px;box-sizing:border-box}}
main{{max-width:640px}}h1{{font-family:{st[3]};text-transform:{st[4]};font-size:clamp(44px,9vw,84px);line-height:.95;margin:0 0 18px}}a{{color:inherit}}
nav{{display:flex;flex-wrap:wrap;gap:12px;margin-top:22px}}nav a{{border:2px solid currentColor;padding:10px 18px;text-decoration:none;font-weight:700;{'border-radius:999px;' if look == 'b' else ''}}}nav a:first-child{{background:{st[2]};border-color:{st[2]};color:#fff}}</style></head>
<body><main><p style="margin:0 0 6px;font-weight:700;color:{st[6]}">{html.escape(NAME)}</p><h1>This page has moved.</h1>
<p>Our website has a new home. Everything is still here: classes every Saturday for ages 2 to 18 in Central Harlem.</p>
<nav><a href="{base}classes">Find a class</a><a href="{base}">Home</a><a href="{base}parents">For parents</a></nav></main></body></html>"""
    open(os.path.join(out, '404.html'), 'w', encoding='utf-8').write(nf)
    og_image(look, out); icons(out)
    open(os.path.join(out, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n')
    urls = ''.join(f'<url><loc>{SITE}/{p}</loc></url>' for _, _, p, _ in PAGES)
    open(os.path.join(out, 'sitemap.xml'), 'w').write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    open(os.path.join(out, '_headers'), 'w').write(HEADERS)
    open(os.path.join(out, '_redirects'), 'w').write(''.join(f'{a} {b} 301\n' for a, b in REDIRECTS))
    n = sum(len(v) for v in gate.values())
    print(f'look {look} -> {out}: {len(PAGES)} pages; launch gate: {n} placeholder(s) on {len(gate)} page(s)')
    if strict and n:
        for k, v in gate.items():
            print(' ', k, '|', ' · '.join(v[:6]) + (' …' if len(v) > 6 else ''))
        sys.exit(1)
    return gate


if __name__ == '__main__':
    a = sys.argv[1:]
    look = a[0] if a and a[0] in ('a', 'b') else sys.exit('usage: prod.py a|b [--base /x/] [--out dir] [--strict]')
    base = a[a.index('--base') + 1] if '--base' in a else '/'
    out = a[a.index('--out') + 1] if '--out' in a else None
    build(look, base, out, '--strict' in a)
