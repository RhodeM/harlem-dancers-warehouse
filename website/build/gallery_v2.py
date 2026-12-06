"""Gallery redesign (Dec 5): one structure, styled per look.

- Sticky section bar (Videos · Picture day · On stage · In class) with scroll-spy (motion.py)
- Videos play on the page (motion.py modal, youtube-nocookie); labels say ages, not level codes
- Photos in three sections, each a short preview with 'Show all N'; two across on phones
- On stage names the three recitals; parent card for copies and take-downs; next step to classes
Idempotent: re-running rewrites the same blocks.
"""
import re, os, json

HERE = os.path.dirname(os.path.abspath(__file__))
B = os.path.join(HERE, '..', 'boards')

AGES = {'T1': 'Ages 2–3', 'T2': 'Ages 3–4', 'T3': 'Ages 4–5', 'K1': 'Ages 5–6', 'PW': 'Ages 7–9', 'PT': 'Ages 10–12', 'TN': 'Ages 13–18'}
VIDS = [
    ('5xpA8q8bAaE', 'Tap, ballet and tumbling', 'T3', 'Class', '0:28'),
    ('gjj-lyCln04', 'Ballet', 'K1', 'Class', '0:41'),
    ('k09IbBE0nS0', 'Tap', 'T3', 'Class', '1:44'),
    ('LJpJwPXovFo', 'Tap and ballet', 'T3', 'Class', '0:45'),
    ('yTqLp73FmMI', 'Creative dance warm-up', 'T1', 'In the studio', '0:53'),
    ('cr4v_TJFEpM', 'Tap', 'T2', 'Class', '1:02'),
    ('cpbv_ARzRX0', 'Pom Pom Party', 'T1', 'Recital dress rehearsal', '2:02'),
]
RECITALS = [('2024', 'We’ve Only Just Begun', 'June 22, 2024'), ('2025', 'Dance Guide', 'June 28, 2025'), ('2026', 'Ain’t No Stoppin’ Us Now', 'June 20, 2026')]
SECTIONS = [
    ('picture', 'picture', 'Picture day', 'PORTRAITS', 'Class portraits from picture day, props and all.'),
    ('stage', 'stage', 'On stage', 'SPRING RECITALS', 'Three June recitals at Mott Hall High School.'),
    ('inclass', 'backstage', 'In class and backstage', 'SATURDAYS', 'Saturday classes on the 4th floor, and the moments behind the curtain.'),
]

STY = {
    'a': dict(
        eyebrow="font-family:'JetBrains Mono',monospace;font-size:13px;letter-spacing:.16em;color:#55524C",
        h2="margin:0;font-family:'Big Shoulders Display',sans-serif;font-weight:900;text-transform:uppercase;font-size:clamp(44px,5vw,76px);line-height:.88",
        lede="margin:0;font-size:17px;line-height:1.55;color:#3A3835;max-width:620px",
        btn="display:inline-flex;align-items:center;gap:8px;min-height:52px;padding:0 20px;border:2px solid #141414;background:#F5F3EE;color:#141414;text-decoration:none;font-family:'Big Shoulders Display',sans-serif;font-weight:700;text-transform:uppercase;font-size:20px;cursor:pointer",
        thumb="position:relative;display:block;aspect-ratio:16/9;overflow:hidden;background:#2A2826;border-bottom:6px solid #DA2A2F",
        play="position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:64px;height:64px;border-radius:50%;background:rgba(20,20,20,.78);display:flex;align-items:center;justify-content:center",
        dur="position:absolute;right:10px;bottom:10px;background:#141414;color:#F5F3EE;font-family:'JetBrains Mono',monospace;font-size:12px;padding:3px 7px",
        vtitle="font-family:'Big Shoulders Display',sans-serif;font-weight:900;text-transform:uppercase;font-size:28px;line-height:.95",
        vmeta="font-family:'JetBrains Mono',monospace;font-size:12px;letter-spacing:.1em;color:#55524C;text-transform:uppercase",
        img="display:block;width:100%;height:auto;object-fit:cover;margin:0 0 12px;break-inside:avoid;background:#E6E2DA",
        gap='12px',
        bar="position:sticky;top:64px;z-index:30;background:#141414;border-bottom:1px solid #3A3835",
        barlink="flex:none;display:inline-flex;align-items:center;gap:8px;min-height:48px;padding:0 16px;color:#F5F3EE;text-decoration:none;font-family:'Big Shoulders Display',sans-serif;font-weight:700;text-transform:uppercase;font-size:19px;letter-spacing:.02em",
        barn="font-family:'JetBrains Mono',monospace;font-size:12px;color:#BDB8AE",
        rec="display:flex;flex-direction:column;gap:2px;padding:14px 16px;border:2px solid #141414;background:#F5F3EE;text-decoration:none;color:#141414",
        rectitle="font-family:'Big Shoulders Display',sans-serif;font-weight:900;text-transform:uppercase;font-size:24px;line-height:1",
        recmeta="font-family:'JetBrains Mono',monospace;font-size:12px;letter-spacing:.08em;color:#55524C",
        card="display:flex;flex-wrap:wrap;gap:16px 28px;align-items:center;justify-content:space-between;padding:26px 28px;background:#141414;color:#F5F3EE;border-left:8px solid #DA2A2F",
        cardh="margin:0;font-family:'Big Shoulders Display',sans-serif;font-weight:900;text-transform:uppercase;font-size:clamp(28px,3vw,40px);line-height:.95",
        cardp="margin:6px 0 0;font-size:16px;line-height:1.55;color:#D8D4CC;max-width:560px",
        cardbtn="display:inline-flex;align-items:center;min-height:52px;padding:0 20px;background:#DA2A2F;color:#FFFFFF;text-decoration:none;font-family:'Big Shoulders Display',sans-serif;font-weight:700;text-transform:uppercase;font-size:20px",
        divider="border-top:2px solid #141414;padding-top:26px",
    ),
    'b': dict(
        eyebrow="align-self:flex-start;font-weight:700;font-size:13px;letter-spacing:.08em;text-transform:uppercase;color:#5B5670",
        h2="margin:0;font-family:'Bricolage Grotesque',sans-serif;font-weight:800;letter-spacing:-.03em;font-size:clamp(40px,5vw,68px);line-height:.95",
        lede="margin:0;font-size:17px;line-height:1.55;color:#5B5670;max-width:620px",
        btn="display:inline-flex;align-items:center;gap:8px;min-height:50px;padding:0 20px;border:2px solid #1B1530;border-radius:999px;background:#FFFFFF;color:#1B1530;text-decoration:none;font:700 16px 'Figtree',sans-serif;cursor:pointer",
        thumb="position:relative;display:block;aspect-ratio:16/9;overflow:hidden;background:#E9E4F5;border-radius:24px",
        play="position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:64px;height:64px;border-radius:50%;background:rgba(27,21,48,.86);display:flex;align-items:center;justify-content:center",
        dur="position:absolute;right:12px;bottom:12px;background:#FFFFFF;color:#1B1530;font-weight:700;font-size:13px;padding:3px 9px;border-radius:999px",
        vtitle="font-family:'Bricolage Grotesque',sans-serif;font-weight:800;letter-spacing:-.03em;font-size:24px;line-height:1.05",
        vmeta="font-weight:600;font-size:14px;color:#5B5670",
        img="display:block;width:100%;height:auto;object-fit:cover;margin:0 0 14px;break-inside:avoid;border-radius:20px;background:#E9E4F5",
        gap='14px',
        bar="position:sticky;top:64px;z-index:30;background:rgba(251,249,246,.94);-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px);border-bottom:1px solid #E6E1EE",
        barlink="flex:none;display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:0 16px;border-radius:999px;color:#1B1530;text-decoration:none;font:700 15px 'Figtree',sans-serif",
        barn="font-weight:600;font-size:13px;opacity:.65",
        rec="display:flex;flex-direction:column;gap:2px;padding:14px 18px;border-radius:20px;background:#FFFFFF;text-decoration:none;color:#1B1530",
        rectitle="font-family:'Bricolage Grotesque',sans-serif;font-weight:800;letter-spacing:-.02em;font-size:20px;line-height:1.1",
        recmeta="font-weight:600;font-size:14px;color:#5B5670",
        card="display:flex;flex-wrap:wrap;gap:16px 28px;align-items:center;justify-content:space-between;padding:28px 30px;background:#1B1530;color:#FFFFFF;border-radius:32px",
        cardh="margin:0;font-family:'Bricolage Grotesque',sans-serif;font-weight:800;letter-spacing:-.03em;font-size:clamp(26px,3vw,36px);line-height:1.05",
        cardp="margin:6px 0 0;font-size:16px;line-height:1.55;color:#D9D4E6;max-width:560px",
        cardbtn="display:inline-flex;align-items:center;min-height:50px;padding:0 22px;border-radius:999px;background:#FFFFFF;color:#1B1530;text-decoration:none;font:700 16px 'Figtree',sans-serif",
        divider="padding-top:12px",
    ),
}


def markup(look):
    s = STY[look]
    L = look.upper()
    bar = (f'<nav aria-label="Gallery sections" data-m="spy" style="{s["bar"]}">'
           f'<div style="max-width:1320px;margin:0 auto;padding:6px 24px;display:flex;gap:4px;overflow-x:auto;scrollbar-width:none">'
           f'<a href="#videos" style="{s["barlink"]}">Videos <span style="{s["barn"]}">{len(VIDS)}</span></a>'
           '<sc-for list="{{sections}}" as="s" hint-placeholder-count="3">'
           f'<a href="#{{{{s.key}}}}" style="{s["barlink"]}">{{{{s.short}}}} <span style="{s["barn"]}">{{{{s.count}}}}</span></a>'
           '</sc-for></div></nav>\n')
    vids = (f'<section id="videos" style="max-width:1320px;margin:0 auto;padding:72px 32px 40px;display:flex;flex-direction:column;gap:24px">\n'
            f'<div style="display:flex;flex-wrap:wrap;gap:20px;justify-content:space-between;align-items:flex-end">'
            f'<div style="display:flex;flex-direction:column;gap:10px"><span style="{s["eyebrow"]}">IN THE STUDIO</span><h2 style="{s["h2"]}">Watch a class</h2>'
            f'<p style="{s["lede"]}">Short clips from real Saturday classes. Tap one to watch it right here.</p></div>'
            f'<a href="https://www.youtube.com/@theharlemdancerswarehouse" target="_blank" rel="noopener" style="{s["btn"]}">All videos on YouTube ↗</a></div>\n'
            f'<div data-m="vrow" style="display:grid;grid-template-columns:repeat(auto-fill,minmax(min(360px,100%),1fr));gap:24px">\n'
            '<sc-for list="{{vids}}" as="v" hint-placeholder-count="6">\n'
            '<a href="{{v.href}}" data-yt="{{v.id}}" data-title="{{v.title}}" data-meta="{{v.meta}}" target="_blank" rel="noopener" style="display:flex;flex-direction:column;gap:12px;text-decoration:none;color:inherit">'
            f'<span style="{s["thumb"]}"><img src="{{{{v.src}}}}" alt="" loading="lazy" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover"><span aria-hidden="true" style="{s["play"]}"><span style="display:block;width:0;height:0;border-top:12px solid transparent;border-bottom:12px solid transparent;border-left:19px solid #FFFFFF;margin-left:4px"></span></span><span style="{s["dur"]}">{{{{v.dur}}}}</span></span>'
            f'<span style="display:flex;flex-direction:column;gap:4px;padding:0 2px"><span style="{s["vtitle"]}">{{{{v.title}}}}</span><span style="{s["vmeta"]}">{{{{v.meta}}}}</span></span></a>\n'
            '</sc-for>\n</div>\n</section>\n')
    photos = ('<sc-for list="{{sections}}" as="s" hint-placeholder-count="3">\n'
              f'<section id="{{{{s.key}}}}" style="max-width:1320px;margin:0 auto;padding:48px 32px 32px;display:flex;flex-direction:column;gap:22px">\n'
              f'<div style="display:flex;flex-direction:column;gap:10px;{s["divider"]}"><span style="{s["eyebrow"]}">{{{{s.eyebrow}}}}</span>'
              f'<h2 style="{s["h2"]}">{{{{s.title}}}}</h2><p style="{s["lede"]}">{{{{s.lede}}}}</p></div>\n'
              '<sc-if value="{{s.isStage}}" hint-placeholder-val="{{ false }}">'
              '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(240px,100%),1fr));gap:12px">'
              '<sc-for list="{{recitals}}" as="r" hint-placeholder-count="3">'
              f'<a href="{L}-Recital.dc.html" style="{s["rec"]}"><span style="{s["recmeta"]}">{{{{r.year}}}} RECITAL · {{{{r.date}}}}</span><span style="{s["rectitle"]}">“{{{{r.title}}}}”</span></a>'
              '</sc-for></div></sc-if>\n'
              f'<div data-m="masonry" style="column-width:260px;column-gap:{s["gap"]}">\n'
              '<sc-for list="{{s.shown}}" as="p" hint-placeholder-count="8">'
              f'<img data-key="p-{{{{p.src}}}}" data-sec="{{{{s.title}}}}" src="{{{{p.src}}}}" alt="{{{{p.alt}}}}" loading="lazy" style="{s["img"]};aspect-ratio:{{{{p.ratio}}}}">'
              '</sc-for>\n</div>\n'
              '<sc-if value="{{s.hasMore}}" hint-placeholder-val="{{ true }}">'
              f'<button type="button" onClick="{{{{s.toggle}}}}" aria-expanded="{{{{s.open}}}}" style="{s["btn"]};align-self:center">{{{{s.moreLabel}}}}</button>'
              '</sc-if>\n</section>\n</sc-for>\n'
              f'<section style="max-width:1320px;margin:0 auto;padding:24px 32px 72px">'
              f'<div style="{s["card"]}"><div><h2 style="{s["cardh"]}">Is your child in a photo?</h2>'
              f'<p style="{s["cardp"]}">Want a copy, or want a photo taken down? Email us and we will take care of it.</p></div>'
              f'<a href="mailto:theharlemdancerswarehouse@gmail.com?subject=A%20photo%20on%20the%20website" style="{s["cardbtn"]}">Email about a photo</a></div></section>\n')
    return bar, vids + photos


def render_js(photos_json, look):
    vids = [{'id': i, 'title': t, 'meta': AGES[c] + (' · ' + k if k != 'Class' else ''), 'dur': d,
             'src': 'img/gallery/v-%s.jpg' % i, 'href': 'https://www.youtube.com/watch?v=%s' % i} for i, t, c, k, d in VIDS]
    secs = [{'key': k, 'cat': c, 'title': t, 'eyebrow': e, 'lede': l, 'short': ('In class' if k == 'inclass' else t)} for k, c, t, e, l in SECTIONS]
    rec = [{'year': y, 'title': t, 'date': d.upper() if look == 'a' else d} for y, t, d in RECITALS]
    return ("class Component extends DCLogic {\n"
            "constructor(p) { super(p); this.state = { open: {} }; }\n"
            "renderVals() {\n"
            "const photos = " + photos_json + ";\n"
            "const vids = " + json.dumps(vids, ensure_ascii=False) + ";\n"
            "const secs = " + json.dumps(secs, ensure_ascii=False) + ";\n"
            "const PREVIEW = 8;\n"
            "const sections = secs.map((s) => {\n"
            "  const all = photos.filter((p) => p.cat === s.cat).map((p) => ({ ...p, ratio: p.w + ' / ' + p.h }));\n"
            "  const open = !!this.state.open[s.key];\n"
            "  return { ...s, count: all.length, shown: open ? all : all.slice(0, PREVIEW), hasMore: all.length > PREVIEW, open: open ? 'true' : 'false', isStage: s.key === 'stage',\n"
            "    moreLabel: open ? 'Show fewer' : 'Show all ' + all.length + ' photos',\n"
            "    toggle: () => { const o = { ...this.state.open }; o[s.key] = !open; this.setState({ open: o }); if (open) { const el = document.getElementById(s.key); if (el) el.scrollIntoView({ block: 'start' }); } } };\n"
            "});\n"
            "return { sections, vids: vids.slice(1), feature: vids[0], recitals: " + json.dumps(rec, ensure_ascii=False) + " };\n"
            "}\n}\n")


def apply(look):
    f = os.path.join(B, '%s-Gallery.dc.html' % look.upper())
    s = open(f).read()
    photos_json = re.search(r'const photos = (\[.*?\]);', s, re.S).group(1)
    bar, body = markup(look)
    # sections: replace from the videos section through the photos section (or a previous v2 block)
    start = s.index('<section id="videos"') if '<nav aria-label="Gallery sections"' not in s else s.index('<nav aria-label="Gallery sections"')
    end_marker = 'Email about a photo</a></div></section>\n' if 'Email about a photo' in s else None
    if end_marker:
        end = s.index(end_marker) + len(end_marker)
    else:
        p = s.index('<section id="photos"'); end = s.index('</section>', p) + len('</section>\n')
    s = s[:start] + bar + body + s[end:]
    # hero: feature plays on the page; buttons go to the right places
    s = s.replace('<a href="{{feature.href}}" target="_blank" rel="noopener"', '<a href="{{feature.href}}" data-yt="{{feature.id}}" data-title="{{feature.title}}" data-meta="{{feature.meta}}" target="_blank" rel="noopener"')
    s = s.replace('<a href="#photos"', '<a href="#picture"')
    s = s.replace('<a href="#videos"', '<a href="#videos" data-play="first"', 1) if 'data-play="first"' not in s else s
    s = s.replace('· WATCH ON YOUTUBE ↗', '· TAP TO PLAY').replace('Ages 4–5 · Watch on YouTube ↗', '{{feature.meta}} · Tap to play')
    s = s.replace('{{feature.meta}} · TAP TO PLAY', '{{feature.meta}} · TAP TO PLAY')
    s = s.replace('rgba(90,63,184,.88)', 'rgba(27,21,48,.86)')   # retired violet
    # the component
    a = s.index('class Component extends DCLogic'); b2 = s.index('</script>', a)
    s = s[:a] + render_js(photos_json, look) + s[b2:]
    open(f, 'w').write(s)
    return f


if __name__ == '__main__':
    for look in 'ab':
        print(apply(look))
