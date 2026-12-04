#!/usr/bin/env python3
"""Generate A-Gallery.dc.html and B-Gallery.dc.html from the Recital boards' shell."""
import json, re, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "boards"))

CH = 'https://www.youtube.com/@theharlemdancerswarehouse'
VIDS = [  # id, title, meta, duration
    ('5xpA8q8bAaE', 'Tap, ballet and tumbling', 'AGES 4–5 · T3 CLASS', '0:28'),
    ('gjj-lyCln04', 'Ballet', 'K1 CLASS', '0:41'),
    ('k09IbBE0nS0', 'Tap', 'T3 CLASS', '1:44'),
    ('LJpJwPXovFo', 'Tap and ballet', 'AGES 4–5 · T3 CLASS', '0:45'),
    ('yTqLp73FmMI', 'Creative dance warm-up', 'IN THE STUDIO', '0:53'),
    ('cr4v_TJFEpM', 'Tap', 'T2 CLASS', '1:02'),
    ('cpbv_ARzRX0', 'Pom Pom Party', 'T1 · RECITAL DRESS REHEARSAL', '2:02'),
]
ALT = {
0:'A teacher sitting on the studio floor with young students',1:'Two little ballerinas in matching blue tutus',
2:'A teacher and dancers posing in front of the studio mural',3:'A teacher and a young dancer by the dance studio sign',
5:'A row of young tap dancers in burgundy during class',6:'A dancer with her family and flowers on the red carpet',
7:'Tap dancers in hats performing on stage',8:'Young ballerinas in pink tutus dancing with teddy bears on stage',
9:'A mom and her son at the studio',10:'Dancers performing at the recital',
12:'A toddler in a pink tutu among giant lollipops',13:'Teachers and families at the recital step-and-repeat',
14:'Two ballet dancers posing on the red carpet',15:'A dancer in a black-and-white tutu striking a pose',
16:'A toddler in a pink tutu, smiling',17:'A teacher hugging a young dancer holding roses',
18:'Dancers on stage while a teacher leaps',19:'A young dancer holding a bouquet of pink roses',
20:'A dancer posing on the red carpet',21:'The whole cast on stage after the show',
22:'Hip-hop dancers in blue and white',23:'Dancers in sparkly navy costumes',24:'A class of young dancers in red sequins',
25:'Dancers in burgundy sequins',26:'Young dancers in blue tutus',27:'The littlest ballerinas with their teacher in class',
28:'Hip-hop dancers in tie-dye during class',29:'Dancers in bunny ears during class',30:'A young dancer hugging an Elmo doll',
31:'A young ballerina in a blue tutu, arms overhead',32:'A young ballerina in blue seated on a stool',
33:'Ballerinas performing on stage',34:'Two dancers in red hugging backstage',35:'Two young ballerinas on the red carpet',
37:'A young dancer with flowers, watching the show',38:'Dancers in black-and-white tutus',
39:'Dancers in pink tutus among giant lollipops',40:'A class in black-and-white costumes',
41:'The youngest ballerinas holding teddy bears',42:'Dancers in pink posing with the lollipops',
43:'Young dancers in rainbow colors',44:'Young dancers posing with Elmo',45:'Two ballet dancers, one in black and one in white',
46:'Tap dancers in red and black with top hats',47:'A young dancer in a bow tie, smiling with one arm raised',
48:'A young dancer in a bow tie among giant lollipops',49:'A young ballerina in pink among the lollipops',
50:'A young dancer with a teddy bear among the lollipops',51:'A young dancer in orange sitting beside Elmo',
52:'A young dancer in orange with arms open wide',53:'A tap dancer posing with a top hat',
54:'A ballerina in white seated on the floor',55:'An older dancer and a little one among the lollipops',
56:'Two young dancers posing together',57:'A toddler in pink seated on the floor',58:'A toddler in pink among the lollipops',
59:'A young ballerina on the red carpet',60:'Two young ballerinas on stage',
}
cats = json.load(open('img/gallery/gallery.json'))
LABELS = {'picture': 'Picture day', 'stage': 'On stage', 'backstage': 'Class and backstage'}
photos = []
for c in ['picture', 'stage', 'backstage']:
    for i, (w, h) in cats[c]:
        photos.append({'src': f'img/gallery/g{i:02d}.jpg', 'alt': ALT[i], 'cat': c, 'w': w, 'h': h})
counts = {c: len(cats[c]) for c in cats}

def shell(look):
    src = open(f'{look}-Recital.dc.html').read()
    head = src[:src.index('<section', src.index('</header>'))]
    head = head.replace('— Recital</title>', '— Photos and videos</title>')
    head = head.replace('<a href="A-Gallery.dc.html" style="color:#F5F3EE;text-decoration:none">Gallery</a>', '').replace('<a href="B-Gallery.dc.html" style="text-decoration:none">Gallery</a>', '')
    # nav: Recital no longer current; Gallery added + current
    if look == 'A':
        head = head.replace('<a href="A-Recital.dc.html" aria-current="page" style="color:#F6C445;text-decoration:none">Recital</a>',
            '<a href="A-Recital.dc.html" style="color:#F5F3EE;text-decoration:none">Recital</a><a href="A-Gallery.dc.html" aria-current="page" style="color:#F6C445;text-decoration:none">Gallery</a>')
    else:
        head = head.replace('<a href="B-Recital.dc.html" aria-current="page" style="text-decoration:underline;text-underline-offset:6px;text-decoration-thickness:3px">Recital</a>',
            '<a href="B-Recital.dc.html" style="text-decoration:none">Recital</a><a href="B-Gallery.dc.html" aria-current="page" style="text-decoration:underline;text-underline-offset:6px;text-decoration-thickness:3px">Gallery</a>')
    assert 'Gallery.dc.html' in head, look
    foot = src[src.index('<footer'):src.index('<script type="text/x-dc"')]
    return head, foot

def logic(preview_h, style):
    vids = [{'id': v, 'title': t, 'meta': m, 'dur': d, 'src': f'img/gallery/v-{v}.jpg',
             'href': f'https://www.youtube.com/watch?v={v}'} for v, t, m, d in VIDS]
    return f"""<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1440,"height":{preview_h}}}}}'>
class Component extends DCLogic {{
constructor(p) {{ super(p); this.state = {{ cat: 'all' }}; }}
renderVals() {{
const photos = {json.dumps(photos, ensure_ascii=False)};
const vids = {json.dumps(vids[1:], ensure_ascii=False)};
const cats = [['all', 'All photos', {len(photos)}], ['picture', 'Picture day', {counts['picture']}], ['stage', 'On stage', {counts['stage']}], ['backstage', 'Class and backstage', {counts['backstage']}]];
const c = this.state.cat;
const S = {json.dumps(style)};
return {{
chips: cats.map(([k, label, n]) => ({{ label, n, on: k === c ? 'true' : 'false', bg: k === c ? S.onBg : S.offBg, fg: k === c ? S.onFg : S.offFg, pick: () => this.setState({{ cat: k }}) }})),
shown: photos.filter((p) => c === 'all' || p.cat === c).map((p) => ({{ ...p, ratio: p.w + ' / ' + p.h }})),
vids,
feature: {json.dumps(vids[0], ensure_ascii=False)},
showing: c === 'all' ? '{len(photos)} photos from our classes, picture day and three spring recitals.' : cats.find((x) => x[0] === c)[2] + ' photos'
}};
}}
}}
</script>
</body>
</html>
"""

PLAY = '<span aria-hidden="true" style="position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:{s}px;height:{s}px;border-radius:50%;background:{bg};display:flex;align-items:center;justify-content:center"><span style="display:block;width:0;height:0;border-top:{t}px solid transparent;border-bottom:{t}px solid transparent;border-left:{l}px solid {fg};margin-left:{m}px"></span></span>'

def build_a():
    head, foot = shell('A')
    mono = "font-family:'JetBrains Mono',monospace"
    disp = "font-family:'Big Shoulders Display',sans-serif;font-weight:900;text-transform:uppercase"
    body = f"""<section style="background:#141414;color:#F5F3EE;border-bottom:14px solid #DA2A2F">
<div style="max-width:1320px;margin:0 auto;padding:64px 32px 72px;display:flex;flex-wrap:wrap;gap:48px;align-items:center">
<div style="flex:1 1 440px;min-width:0;display:flex;flex-direction:column;gap:20px">
<span style="{mono};font-size:13px;letter-spacing:.16em;color:#F6C445">PHOTOS AND VIDEOS</span>
<h1 style="margin:0;{disp};font-size:clamp(64px,8.6vw,140px);line-height:.84">See them<br>dance.</h1>
<p style="margin:0;font-size:20px;line-height:1.55;max-width:560px;color:#D8D4CC">Real classes, picture day and three spring recitals. This is what Saturday looks like on the fourth floor of Mott Hall.</p>
<div style="display:flex;gap:10px;flex-wrap:wrap"><a href="#videos" style="background:#DA2A2F;color:#FFFFFF;text-decoration:none;{disp.replace('900','700')};font-size:20px;padding:14px 20px">▶ Watch a class</a><a href="#photos" style="color:#F5F3EE;text-decoration:none;border:2px solid #F5F3EE;{disp.replace('900','700')};font-size:20px;padding:12px 18px">See the photos</a></div>
</div>
<a href="{{{{feature.href}}}}" target="_blank" rel="noopener" style="flex:1.3 1 520px;min-width:0;display:flex;flex-direction:column;gap:0;text-decoration:none;color:#F5F3EE;border:4px solid #F5F3EE">
<span style="position:relative;display:block;aspect-ratio:16/9;overflow:hidden;background:#2A2826"><img src="{{{{feature.src}}}}" alt="" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">{PLAY.format(s=92,bg='#DA2A2F',t=17,l=28,fg='#FFFFFF',m=6)}<span style="position:absolute;right:12px;bottom:12px;background:#141414;color:#F5F3EE;{mono};font-size:13px;padding:4px 8px">{{{{feature.dur}}}}</span></span>
<span style="display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;align-items:baseline;padding:16px 18px;background:#141414"><span style="{disp};font-size:30px;line-height:1">{{{{feature.title}}}}</span><span style="{mono};font-size:12px;letter-spacing:.12em;color:#F6C445">{{{{feature.meta}}}} · WATCH ON YOUTUBE ↗</span></span>
</a>
</div>
</section>

<section id="videos" style="max-width:1320px;margin:0 auto;padding:88px 32px 40px;display:flex;flex-direction:column;gap:28px">
<div style="display:flex;flex-wrap:wrap;gap:20px;justify-content:space-between;align-items:flex-end">
<div style="display:flex;flex-direction:column;gap:10px"><span style="{mono};font-size:13px;letter-spacing:.16em;color:#55524C">IN THE STUDIO</span><h2 style="margin:0;{disp};font-size:clamp(44px,5vw,76px);line-height:.88">Watch a class</h2></div>
<a href="{CH}" target="_blank" rel="noopener" style="border:2px solid #141414;text-decoration:none;{disp.replace('900','700')};font-size:18px;padding:12px 16px">More on our YouTube channel ↗</a>
</div>
<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(min(380px,100%),1fr));gap:24px">
<sc-for list="{{{{vids}}}}" as="v" hint-placeholder-count="5">
<a href="{{{{v.href}}}}" target="_blank" rel="noopener" style="display:flex;flex-direction:column;gap:12px;text-decoration:none">
<span style="position:relative;display:block;aspect-ratio:16/9;overflow:hidden;background:#2A2826;border-bottom:6px solid #DA2A2F"><img src="{{{{v.src}}}}" alt="" loading="lazy" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">{PLAY.format(s=64,bg='rgba(20,20,20,.72)',t=12,l=19,fg='#FFFFFF',m=4)}<span style="position:absolute;right:10px;bottom:10px;background:#141414;color:#F5F3EE;{mono};font-size:12px;padding:3px 7px">{{{{v.dur}}}}</span></span>
<span style="display:flex;flex-direction:column;gap:4px"><span style="{disp};font-size:28px;line-height:.95">{{{{v.title}}}}</span><span style="{mono};font-size:12px;letter-spacing:.12em;color:#55524C">{{{{v.meta}}}}</span></span>
</a>
</sc-for>
</div>
</section>

<section id="photos" style="max-width:1320px;margin:0 auto;padding:56px 32px 88px;display:flex;flex-direction:column;gap:24px">
<div style="display:flex;flex-wrap:wrap;gap:20px;justify-content:space-between;align-items:flex-end">
<div style="display:flex;flex-direction:column;gap:10px"><span style="{mono};font-size:13px;letter-spacing:.16em;color:#55524C">2024 – 2026</span><h2 style="margin:0;{disp};font-size:clamp(44px,5vw,76px);line-height:.88">Photos</h2></div>
<div role="group" aria-label="Show photos from" style="display:flex;flex-wrap:wrap;border:2px solid #141414">
<sc-for list="{{{{chips}}}}" as="k" hint-placeholder-count="4">
<button aria-pressed="{{{{k.on}}}}" onClick="{{{{k.pick}}}}" style="min-height:52px;padding:0 18px;border:0;border-right:2px solid #141414;{disp.replace('900','700')};font-size:20px;background:{{{{k.bg}}}};color:{{{{k.fg}}}}">{{{{k.label}}}} <span style="{mono};font-size:12px;font-weight:500">{{{{k.n}}}}</span></button>
</sc-for>
</div>
</div>
<p role="status" style="margin:0;font-size:16px;color:#55524C">{{{{showing}}}}</p>
<div style="column-width:280px;column-gap:12px">
<sc-for list="{{{{shown}}}}" as="p" hint-placeholder-count="12">
<img src="{{{{p.src}}}}" alt="{{{{p.alt}}}}" loading="lazy" style="display:block;width:100%;height:auto;aspect-ratio:{{{{p.ratio}}}};object-fit:cover;margin:0 0 12px;break-inside:avoid;background:#E6E2DA">
</sc-for>
</div>
<p style="margin:8px 0 0;padding:18px 20px;background:#E6E2DA;font-size:16px;line-height:1.55">See your child here and want a copy, or want a photo taken down? Email <a href="mailto:theharlemdancerswarehouse@gmail.com">theharlemdancerswarehouse@gmail.com</a> and we will take care of it.</p>
</section>

<section style="background:#141414;color:#F5F3EE">
<div style="max-width:1320px;margin:0 auto;padding:56px 32px;display:flex;flex-wrap:wrap;gap:24px;align-items:center;justify-content:space-between">
<div style="display:flex;flex-direction:column;gap:8px"><span style="{mono};font-size:13px;letter-spacing:.16em;color:#F6C445">FOLLOW ALONG</span><span style="{disp};font-size:clamp(36px,4vw,56px);line-height:.9">New photos and clips every week.</span></div>
<div style="display:flex;gap:10px;flex-wrap:wrap"><a href="https://www.instagram.com/theharlemdancerswarehouse/" target="_blank" rel="noopener" style="background:#F5F3EE;color:#141414;text-decoration:none;{disp.replace('900','700')};font-size:20px;padding:14px 18px">Instagram ↗</a><a href="https://www.facebook.com/thedancerswarehouseinc/" target="_blank" rel="noopener" style="color:#F5F3EE;text-decoration:none;border:2px solid #F5F3EE;{disp.replace('900','700')};font-size:20px;padding:12px 16px">Facebook ↗</a><a href="{CH}" target="_blank" rel="noopener" style="color:#F5F3EE;text-decoration:none;border:2px solid #F5F3EE;{disp.replace('900','700')};font-size:20px;padding:12px 16px">YouTube ↗</a></div>
</div>
</section>

<section style="background:#DA2A2F;color:#FFFFFF">
<div style="max-width:1320px;margin:0 auto;padding:56px 32px;display:flex;flex-wrap:wrap;gap:20px;align-items:center;justify-content:space-between">
<span style="{disp};font-size:clamp(40px,5vw,72px);line-height:.88">Next June, it could be your child.</span>
<div style="display:flex;gap:12px;flex-wrap:wrap"><a href="A-Classes.dc.html" style="background:#FFFFFF;color:#141414;text-decoration:none;{disp.replace('900','700')};font-size:22px;padding:16px 24px">Find a class</a></div>
</div>
</section>

"""
    style = {'onBg': '#141414', 'onFg': '#F5F3EE', 'offBg': '#F5F3EE', 'offFg': '#141414'}
    open('A-Gallery.dc.html', 'w').write(head + body + foot + logic(4600, style))

def build_b():
    head, foot = shell('B')
    bri = "font-family:'Bricolage Grotesque',sans-serif;font-weight:800;letter-spacing:-.03em"
    body = f"""<section style="max-width:1320px;margin:0 auto;padding:32px 32px 72px;display:flex;flex-wrap:wrap;gap:40px;align-items:center">
<div style="flex:1 1 440px;min-width:0;display:flex;flex-direction:column;gap:18px">
<span style="align-self:flex-start;background:#A8DE9A;font-weight:700;font-size:14px;padding:8px 14px;border-radius:999px">Photos and videos</span>
<h1 style="margin:0;{bri};letter-spacing:-.045em;font-size:clamp(56px,7.4vw,112px);line-height:.92">See them dance.</h1>
<p style="margin:0;font-size:20px;line-height:1.55;max-width:540px">Real classes, picture day and three spring recitals. This is what a Saturday at Harlem Dancer’s Warehouse looks like.</p>
<div style="display:flex;gap:10px;flex-wrap:wrap"><a href="#videos" style="text-decoration:none;font-weight:700;font-size:17px;padding:16px 22px;border-radius:999px;background:#5A3FB8;color:#FFFFFF">▶ Watch a class</a><a href="#photos" style="text-decoration:none;font-weight:700;font-size:17px;padding:14px 20px;border-radius:999px;border:2px solid #1B1530">See the photos</a></div>
</div>
<a href="{{{{feature.href}}}}" target="_blank" rel="noopener" style="flex:1.3 1 520px;min-width:0;display:flex;flex-direction:column;text-decoration:none;color:#1B1530;background:#FFFFFF;border-radius:32px;overflow:hidden;box-shadow:0 18px 50px rgba(27,21,48,.14)">
<span style="position:relative;display:block;aspect-ratio:16/9;overflow:hidden;background:#E9E4F5"><img src="{{{{feature.src}}}}" alt="" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">{PLAY.format(s=92,bg='#5A3FB8',t=17,l=28,fg='#FFFFFF',m=6)}<span style="position:absolute;right:14px;bottom:14px;background:#FFFFFF;color:#1B1530;font-weight:700;font-size:14px;padding:4px 10px;border-radius:999px">{{{{feature.dur}}}}</span></span>
<span style="display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;align-items:center;padding:18px 22px"><span style="{bri};font-size:28px;line-height:1">{{{{feature.title}}}}</span><span style="font-weight:600;font-size:14px;color:#5B5670">Ages 4–5 · Watch on YouTube ↗</span></span>
</a>
</section>

<section id="videos" style="background:#FFFFFF">
<div style="max-width:1320px;margin:0 auto;padding:80px 32px;display:flex;flex-direction:column;gap:28px">
<div style="display:flex;flex-wrap:wrap;gap:20px;justify-content:space-between;align-items:flex-end">
<h2 style="margin:0;{bri};font-size:clamp(40px,5vw,68px);line-height:.95">Watch a class</h2>
<a href="{CH}" target="_blank" rel="noopener" style="text-decoration:none;font-weight:700;font-size:16px;padding:12px 18px;border-radius:999px;border:2px solid #1B1530">More on our YouTube channel ↗</a>
</div>
<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(min(380px,100%),1fr));gap:24px">
<sc-for list="{{{{vids}}}}" as="v" hint-placeholder-count="5">
<a href="{{{{v.href}}}}" target="_blank" rel="noopener" style="display:flex;flex-direction:column;gap:12px;text-decoration:none">
<span style="position:relative;display:block;aspect-ratio:16/9;overflow:hidden;background:#E9E4F5;border-radius:24px"><img src="{{{{v.src}}}}" alt="" loading="lazy" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">{PLAY.format(s=64,bg='rgba(90,63,184,.88)',t=12,l=19,fg='#FFFFFF',m=4)}<span style="position:absolute;right:12px;bottom:12px;background:#FFFFFF;color:#1B1530;font-weight:700;font-size:13px;padding:3px 9px;border-radius:999px">{{{{v.dur}}}}</span></span>
<span style="display:flex;flex-direction:column;gap:2px;padding:0 4px"><span style="{bri};font-size:24px;line-height:1.05">{{{{v.title}}}}</span><span style="font-weight:600;font-size:14px;color:#5B5670">{{{{v.meta}}}}</span></span>
</a>
</sc-for>
</div>
</div>
</section>

<section id="photos" style="max-width:1320px;margin:0 auto;padding:80px 32px;display:flex;flex-direction:column;gap:22px">
<div style="display:flex;flex-wrap:wrap;gap:20px;justify-content:space-between;align-items:flex-end">
<h2 style="margin:0;{bri};font-size:clamp(40px,5vw,68px);line-height:.95">Photos</h2>
<div role="group" aria-label="Show photos from" style="display:flex;flex-wrap:wrap;gap:8px">
<sc-for list="{{{{chips}}}}" as="k" hint-placeholder-count="4">
<button aria-pressed="{{{{k.on}}}}" onClick="{{{{k.pick}}}}" style="min-height:48px;padding:0 18px;border:2px solid #1B1530;border-radius:999px;font:700 16px 'Figtree',sans-serif;background:{{{{k.bg}}}};color:{{{{k.fg}}}}">{{{{k.label}}}} <span style="font-weight:500;opacity:.75">{{{{k.n}}}}</span></button>
</sc-for>
</div>
</div>
<p role="status" style="margin:0;font-size:16px;color:#5B5670">{{{{showing}}}}</p>
<div style="column-width:280px;column-gap:14px">
<sc-for list="{{{{shown}}}}" as="p" hint-placeholder-count="12">
<img src="{{{{p.src}}}}" alt="{{{{p.alt}}}}" loading="lazy" style="display:block;width:100%;height:auto;aspect-ratio:{{{{p.ratio}}}};object-fit:cover;margin:0 0 14px;break-inside:avoid;border-radius:20px;background:#E9E4F5">
</sc-for>
</div>
<p style="margin:8px 0 0;padding:18px 22px;background:#FFFFFF;border-radius:20px;font-size:16px;line-height:1.55">See your child here and want a copy, or want a photo taken down? Email <a href="mailto:theharlemdancerswarehouse@gmail.com">theharlemdancerswarehouse@gmail.com</a> and we will take care of it.</p>
</section>

<section style="max-width:1320px;margin:0 auto;padding:0 32px 24px">
<div style="background:#FFFFFF;border-radius:40px;padding:36px 40px;display:flex;flex-wrap:wrap;gap:20px;align-items:center;justify-content:space-between">
<span style="{bri};font-size:clamp(28px,3vw,40px);line-height:1.05">New photos and clips every week.</span>
<div style="display:flex;gap:10px;flex-wrap:wrap"><a href="https://www.instagram.com/theharlemdancerswarehouse/" target="_blank" rel="noopener" style="text-decoration:none;font-weight:700;font-size:16px;padding:14px 20px;border-radius:999px;background:#F7B3CF;color:#1B1530">Instagram ↗</a><a href="https://www.facebook.com/thedancerswarehouseinc/" target="_blank" rel="noopener" style="text-decoration:none;font-weight:700;font-size:16px;padding:14px 20px;border-radius:999px;background:#8DB8FF;color:#1B1530">Facebook ↗</a><a href="{CH}" target="_blank" rel="noopener" style="text-decoration:none;font-weight:700;font-size:16px;padding:14px 20px;border-radius:999px;background:#FFD24A;color:#1B1530">YouTube ↗</a></div>
</div>
</section>

<section style="max-width:1320px;margin:0 auto;padding:0 32px 80px">
<div style="background:#5A3FB8;color:#FFFFFF;border-radius:40px;padding:40px;display:flex;flex-wrap:wrap;gap:18px;justify-content:space-between;align-items:center">
<span style="{bri};font-size:clamp(32px,3.6vw,48px);line-height:1">Next June, it could be your child.</span>
<a href="B-Classes.dc.html" style="background:#FFFFFF;color:#1B1530;text-decoration:none;font-weight:700;font-size:17px;padding:16px 22px;border-radius:999px">Find a class</a>
</div>
</section>

"""
    style = {'onBg': '#1B1530', 'onFg': '#FFFFFF', 'offBg': '#FFFFFF', 'offFg': '#1B1530'}
    open('B-Gallery.dc.html', 'w').write(head + body + foot + logic(4400, style))

build_a(); build_b()
print('ok')
