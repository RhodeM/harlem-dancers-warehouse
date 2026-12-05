"""Wave 6 page: the Barre H + Ms. Faye. Republishes the HDW logo v2 artifact; wave 5 kept as wave5.html."""
import sys
sys.path.insert(0, '/home/claude/brand/v7'); sys.path.insert(0, '/home/claude/brand/v4'); sys.path.insert(0, '/home/claude/brand/v2')
from marks7 import *
from sil import sil_path
OUT = '/home/claude/brand/v3/review'

def inl(s): return s.replace('<svg ', '<svg role="img" ', 1)
def sq(frag, bg): return inl(wrap(frag, bg, None, 6))

FINAL = [
 dict(n='1', name='At the Barre, true to her', star=True,
  idea='Her real silhouette from the photo: her arm, her hand and her head. Her reaching hand lands on the post, exactly as a dancer’s does at the barre. The posts and rail are Harlem’s H.',
  why='This one answers your question about the abstracted look. With her hand resting on the barre, the blind reviewer read “a ballet dancer at a barre”, with no salute. The reviewer flagged the salute only when her figure stood alone.',
  a=sq(v1t(WOOD, WOOD, A['ink']), A['paper']), b=sq(v1t(B['violet'], B['yellow'], B['ink']), B['paper']),
  risk='Low', note='Brass posts can look like queue stanchions. The wood tone helps.'),
 dict(n='2', name='HARLEM',
  idea='The barre H, with her at it, is the first letter of HARLEM. The logo says where you are and what happens there in one word.',
  why='It is the strongest wordmark of the set and works on a wall, a shirt or a site header. It needs width, so pair it with #1 or #3 for small sizes.',
  a=inl(v4(WOOD, WOOD, A['ink'], A['ink'])), b=inl(v4(B['violet'], B['yellow'], B['ink'], B['ink'], 'B')), wide=True,
  risk='Low', note='In thin purple the H can read as “I ARLEM”, so keep the posts bold.'),
 dict(n='3', name='The Plate',
  idea='A studio-door plate with the barre H and her figure cut out of it. Her hand rests on the post. It is the app icon, the Instagram avatar and the enamel pin.',
  why='It is the best small-size mark in the set: square, bold, and one shape.',
  a=sq(v6c(WOOD, A['paper'], A['ink'], WOOD), A['paper']), b=sq(v6c(B['violet'], B['yellow'], B['paper'], B['violet']), B['paper']),
  risk='Low', note='A light H on a rounded square echoes hospital signs. Purple and yellow read as Lakers colours.'),
 dict(n='4', name='The Rail',
  idea='Just the rail, carrying the school’s name, with her standing at it. With no posts there is no H, but it is the clearest horizontal logo: dancer + barre + name in one line.',
  why='It is made for the website header and the bottom of posters. It uses the softened logo silhouette, because with no post to rest on, her real straight arm reads as a salute.',
  a=inl(v8b(WOOD, WOOD, A['ink'], A['ink'])), b=inl(v8b(B['violet'], B['yellow'], B['ink'], B['ink'], 'B')), wide=True,
  risk='Low', note='“Dancer’s Warehouse” on a bar invites a weak club joke. The Look B version is safer.'),
 dict(n='5', name='The Sun',
  idea='The barre H sits tone-on-tone inside a sun disc. She stands in front and rises out of the top. Saturday morning, 9:30.',
  why='This is the safest design across both rounds of the safety check, and the warmest one for parents. The H is a quiet second read.',
  a=sq(v5(WOOD, '#a77945', '#a77945', A['ink']), A['paper']), b=sq(v5(B['yellow'], '#EDB52C', '#EDB52C', B['violet']), B['paper']),
  risk='None', note='The red-on-black version read as a propaganda poster. It is not used.'),
]
KILLED = [
 ('The Weave', v2(A['ink'], WOOD, A['red']), A['paper'], 'With the rail in front of her hips, it read as a censor bar on a nude body. High risk.'),
 ('Raise the Barre', v3(A['ink'], WOOD, A['red']), A['paper'], 'A high bar with a figure reaching up read as gallows. Medium-high risk.'),
 ('The Crossbar', None, None, 'Her body stretched between the posts as the crossbar read as falling or flung. I cut it before testing.'),
 ('The Mirror', v7('#E4E0D8', '#C9C3B8', WOOD, WOOD, A['ink']), A['paper'], 'Her reflection read as a ghost or someone watching her. Medium risk.'),
 ('Door Plate', v6b(A['ink'], WOOD, A['paper']), A['paper'], 'The arched slab read as a tombstone, with a ghost in a doorway. High risk.'),
 ('Name on the Barre', None, None, 'Her hand gripping a post, with her body leaning away, read as a pole-dance pose. High risk.'),
 ('The Line', v9(A['ink'], A['ink']), A['paper'], 'In outline, the posts became queue stanchions and dance poles. Medium risk.'),
]

def sil_img(src, eps):
    d, w, _ = sil_path(src, 300, 150, 320, eps=eps)
    return f'<svg role="img" viewBox="0 0 300 340"><rect width="300" height="340" fill="#F5F3EE"/><path d="{d}" fill="#141414"/></svg>'

def card(c):
    cls = 'card wide' if c.get('wide') else 'card'
    star = '<span class="star">My pick</span>' if c.get('star') else ''
    lvl = c['risk'].lower()
    return f'''<article class="{cls}">
  <header><span class="num">{c['n']}</span><h3>{c['name']}</h3>{star}<span class="risk {lvl}">Safety check: {c['risk']}</span></header>
  <div class="pair"><figure>{c['a']}<figcaption>Look A</figcaption></figure><figure>{c['b']}<figcaption>Look B</figcaption></figure></div>
  <p class="idea">{c['idea']}</p><p>{c['why']}</p><p class="note">{c['note']}</p>
</article>'''

PHOTOS = [('b6-v1-tote', '1 · At the Barre, tote'), ('b6-v1-tee', '1 · At the Barre, chest print'), ('b6-v4-wall', '2 · HARLEM, wall sign'),
          ('b6-v10-program', '3 · The Plate, recital program'), ('b6-v11-wall', '4 · The Rail, wall sign'), ('b6-v5-tote', '5 · The Sun, tote')]

def build():
    killed = ''.join(f'<figure>{inl(wrap(fr, bg, None, 6)) if fr else ""}<figcaption><b>{n}</b> {why}</figcaption></figure>' for n, fr, bg, why in KILLED)
    html = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>HDW logo v2</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;700;800&display=swap" rel="stylesheet">
<style>
/* VOICE: a studio pin-up session; one family, five ways, with the kills shown honestly.
   IDEA: a wall of cards, each card one way to put Ms. Faye at Harlem's barre.
   PICTURE: each mark large in both looks, then out in the world.
   COLOUR and TYPE: neutral studio paper and ink; Archivo. LAYOUT: question answered, five cards, photos, kills, decision. */
:root{{color-scheme:light dark;--bg:light-dark(#F1EFEA,#141317);--card:light-dark(#FFFFFF,#1D1C21);--ink:light-dark(#17161A,#EFEDE8);--mute:light-dark(#5F5B55,#A8A39B);--line:light-dark(#DCD8D0,#2E2C33);--warn:light-dark(#A3241F,#F08C86);--ok:light-dark(#2D6B3C,#8FD3A0);--gold:light-dark(#8A5F2B,#D9A766)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Archivo,system-ui,sans-serif;overflow-x:clip}}
.band{{padding:clamp(28px,4vw,64px) max(5vw,16px);max-width:1340px;margin:0 auto}}
h1,h2,h3{{line-height:1.05;text-wrap:balance;margin:0}} h1{{font-size:clamp(34px,5vw,52px);font-weight:800;letter-spacing:-.02em}} h2{{font-size:clamp(28px,3.6vw,40px);font-weight:800;letter-spacing:-.02em}}
p{{margin:0 0 12px;max-width:68ch}} figure{{margin:0}} figcaption{{font-size:13px;color:var(--mute);margin-top:6px}} svg{{display:block;width:100%;height:auto}}
.kick{{font-size:14px;font-weight:700;color:var(--mute);margin:0 0 6px}}
.private{{display:inline-block;font-size:14px;font-weight:700;color:var(--warn);border:1.5px solid currentColor;border-radius:999px;padding:4px 12px;margin-bottom:16px}}
.sub{{font-size:19px;color:var(--mute);max-width:64ch}}
@media (prefers-reduced-motion:reduce){{*,*::before,*::after{{animation:none!important;transition:none!important}}}}
</style></head><body>

<section class="band">
  <span class="private">For Rhoden only. Faye sees only the route you choose.</span>
  <h1>Wave 6: Ms. Faye at Harlem’s barre</h1>
  <p class="sub">You asked for the Barre H and her silhouette together, six ways. I drew twelve. Seven failed the blind safety check and are shown at the bottom with the reason. These five passed, and all of them now use her true outline where her hand meets the barre.</p>
</section>

<style>.q{{background:var(--card);max-width:none}}.q .in{{max-width:1240px;margin:0 auto;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.2fr);gap:clamp(20px,4vw,56px);align-items:center}}
.trio{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}}.trio img,.trio svg{{border-radius:4px;width:100%;height:auto;display:block}}
@media(max-width:760px){{.q .in{{grid-template-columns:minmax(0,1fr)}}}}</style>
<section class="band q"><div class="in">
  <div><p class="kick">Your question</p><h2>Why did her silhouette look abstracted?</h2>
  <p>Two reasons. The photo is small, old and busy, so the automatic trace came out lumpy. Then I smoothed and adjusted it on purpose: I softened her hand and lifted her arm 14°, because her straight arm on its own had drawn a “salute” reading in an earlier check.</p>
  <p><b>I re-tested this round, and I had overcorrected.</b> Her true outline is low risk <i>whenever her hand rests on the barre post</i>, because it then plainly reads as a dancer at the barre. Standing alone, her straight arm still reads as a salute, especially red on black. So the designs where her hand meets a post (#1, #2, #3) use her real silhouette. The two where she stands free (#4, #5) keep the softened one.</p></div>
  <div class="trio"><figure><img src="img/proc-1-photo.jpg" alt="Ms. Faye at the barre"><figcaption>Her photo</figcaption></figure>
  <figure>{sil_img('/home/claude/brand/v7/sil_faye_hifi.png', 0.6)}<figcaption>True to her (new)</figcaption></figure>
  <figure>{sil_img('/home/claude/brand/v6/sil_faye3.png', 1.2)}<figcaption>Softened (free-standing uses only)</figcaption></figure></div>
</div></section>

<style>.cards{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(14px,2vw,26px)}}
.card{{background:var(--card);border-radius:6px;padding:clamp(16px,2vw,26px);display:flex;flex-direction:column;gap:10px}}
.card.wide{{grid-column:1/-1}}
.card header{{display:flex;flex-wrap:wrap;align-items:baseline;gap:10px}}.card h3{{font-size:24px;font-weight:800}}
.num{{font-weight:800;color:var(--mute);font-size:20px}}
.star{{background:var(--ink);color:var(--bg);font-size:12px;font-weight:700;border-radius:999px;padding:3px 10px}}
.risk{{margin-left:auto;font-size:13px;font-weight:700;color:var(--ok)}}
.pair{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}}.pair svg{{border-radius:4px}}
.card.wide .pair svg{{background:#fff;padding:14px;border-radius:4px;max-height:150px}}
.idea{{font-size:18px;line-height:1.45}}.note{{font-size:14px;color:var(--mute)}}
@media(max-width:760px){{.cards{{grid-template-columns:minmax(0,1fr)}}.card.wide .pair{{grid-template-columns:minmax(0,1fr)}}}}</style>
<section class="band"><p class="kick">The five that passed</p><h2>Pick from these</h2><div class="cards" style="margin-top:22px">{''.join(card(c) for c in FINAL)}</div></section>

<style>.photos{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(10px,1.6vw,18px)}}.photos img{{width:100%;height:auto;display:block;border-radius:4px}}
@media(max-width:760px){{.photos{{grid-template-columns:repeat(2,minmax(0,1fr))}}}}</style>
<section class="band"><p class="kick">In the real world</p><h2>Out in Harlem</h2><div class="photos" style="margin-top:22px">{''.join(f'<figure><img src="img/{p}.jpg" alt="{c}"><figcaption>{c}</figcaption></figure>' for p, c in PHOTOS)}</div></section>

<style>.killed{{display:grid;grid-template-columns:repeat(auto-fill,minmax(170px,1fr));gap:16px;margin-top:20px}}.killed svg{{border-radius:4px;opacity:.75}}.killed figcaption{{font-size:13px;color:var(--ink)}}.killed b{{display:block;color:var(--warn)}}</style>
<section class="band" style="border-top:1px solid var(--line)"><p class="kick">Killed by the safety check</p><h2>Seven that didn’t make it</h2>
<p>A separate reviewer saw each design cold, with no brief, and read it the way a cynical teenager, a tabloid or a worried parent would. These are the honest reasons they failed. Each one also becomes a standing rule.</p>
<div class="killed">{killed}</div></section>

<style>.rec{{background:var(--card);max-width:none;border-top:1px solid var(--line)}}.rec .in{{max-width:1240px;margin:0 auto;display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:clamp(24px,4vw,64px)}}
.pick{{font-size:clamp(26px,3.4vw,40px);font-weight:800;line-height:1.08;letter-spacing:-.02em;margin-bottom:16px}}
.ask{{border:2px solid var(--ink);border-radius:6px;padding:20px 22px}}.ask ol{{padding-left:1.2em;margin:0}}.ask li{{margin-bottom:10px}}
@media(max-width:760px){{.rec .in{{grid-template-columns:minmax(0,1fr)}}}}</style>
<section class="band rec"><div class="in"><div><p class="kick">My recommendation</p>
<p class="pick">#1 At the Barre, true to her, used as a family with #2 and #3.</p>
<p><b>One system, not one picture.</b> #1 is the logo. #2 (HARLEM) is the wordmark for walls, shirts and the site header. #3 (The Plate) is the app icon, the avatar and the pin. All three are the same drawing: her real silhouette, with her hand on Harlem’s barre.</p>
<p>It beats Gates Up on the thing you asked for, which is putting Ms. Faye at the center. It keeps what you liked about the Barre H: a bold letter hiding in a real object.</p></div>
<div><div class="ask"><h4 style="margin:0 0 8px">What I need from you</h4><ol>
<li><b>Pick one,</b> or a family as above.</li>
<li><b>A better photo, if Ms. Faye has one:</b> full body, both feet, nothing in front of her. It would make her outline crisper still.</li>
<li><b>Her consent</b> to use her silhouette, before any logo review with her.</li></ol>
<h4 style="margin:18px 0 8px">Earlier rounds</h4><p><a href="wave5.html">Wave 5</a> (Faye-focused) · <a href="wave4.html">Wave 4</a> (Barre, Truss, Lights On) · <a href="wave3.html">Wave 3</a> · <a href="wave2.html">Wave 2</a> (Gates Up)</p></div></div></div></section>
</body></html>'''
    open(f'{OUT}/index.html', 'w').write(html); print(len(html))

if __name__ == '__main__':
    build()
