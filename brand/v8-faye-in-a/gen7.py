"""Wave 7 page: Faye moves into the A. Wave 6 is kept as wave6.html."""
import sys, re, shutil, os
sys.path[:0] = ['/home/claude/brand/v8', '/home/claude/brand/v7', '/home/claude/brand/v4', '/home/claude/brand/v2']
from finals import *
import gate_dancer as gd
from marks7 import wrap
from sil import sil_path
gd.SILS['x']='/home/claude/brand/v8/sil_faye_fifth.png'
def sil_img(src):
    d, w, _ = sil_path(src, 300, 150, 320, eps=0.6)
    return f'<svg role="img" viewBox="0 0 300 340"><rect width="300" height="340" fill="#F5F3EE"/><path d="{d}" fill="#141414"/></svg>'
GATE = inl_ = None
OUT = '/home/claude/brand/v3/review'
if not os.path.exists(f'{OUT}/wave6.html'):
    shutil.copy(f'{OUT}/index.html', f'{OUT}/wave6.html')
src6 = open('/home/claude/brand/v7/gen6.py').read()
CSS = re.search(r'<style>\n/\* VOICE.*?</style>', src6, re.S).group(0)
CSS = CSS.replace('{{', '{').replace('}}', '}')
def inl(s): return s.replace('<svg ', '<svg role="img" ', 1)
GATE = inl(wrap(gd.gate_dancer(A['ink'],'#F1E9D8',A['paper'],A['red'],A['ink'],who='x'), A['paper'], None, 6))
ARMS = ''.join(f'<figure>{sil_img(p)}<figcaption>{c}</figcaption></figure>' for p, c in [('/home/claude/brand/v7/sil_faye_hifi.png', '<b style="color:var(--warn)">Retired.</b> Her straight arm from the photo. Blind read: “a clear salute at every size.”'), ('/home/claude/brand/v8/sil_faye_fifth.png', '<b>New default: arm en haut (high fifth).</b> Read as “unmistakably a ballerina” at every size. Salute risk: none.'), ('/home/claude/brand/v8/sil_faye_soft.png', '<b>Backup: soft port de bras.</b> No salute, graceful large; the hand gets a little hook-like small.')])
def wide(s, bg): return f'<div class="wm" style="background:{bg}">{inl(s)}</div>'

name, b, a = FINALS['stencil']
icons = ''.join(f'<figure>{inl(s)}<figcaption>{c}</figcaption></figure>' for s, c in zip(ICONS['stencil'], ['On white, no tile: can read as a cone or sign (Low-medium). Not used alone.', '<b>The icon.</b> On purple: app icon, avatar, pin (Low). Reads as a performer in a spotlight even at 32 px.', 'Look A, on paper: closest to a hazard label (Low-medium). One-colour print only.']))
KILLED = [
 ('The Spotlight', FINALS['spot'][2], A['paper'], 'A yellow triangle with a figure in it is a road warning sign: “Caution, person falling.” Her body as a hazard pictogram. Medium risk.'),
 ('The Curtain', FINALS['curtain'][1], '#fff', 'The parted drapes with a small figure in the opening read as anatomical. Never for a children’s brand. Medium risk.'),
 ('She is the A', FINALS['herA'][1], '#fff', 'The word broke (“H RLEM”). Worse: a Black woman in motion at a rail between posts read as jumping a subway turnstile. Medium risk.'),
 ('The Studio Corner (L)', FINALS['corner'][1], '#fff', 'Fine large. At small sizes the L stopped reading and the word became “HAR EM”, which reads as HAREM. Killed.'),
]
killed = ''.join(f'<figure><div class="wm" style="background:{bg}">{inl(s)}</div><figcaption><b>{n}</b> {why}</figcaption></figure>' for n, s, bg, why in KILLED)
PHOTOS = [('b7-stencil-wall', 'Wall sign, Look B'), ('b7-stencil-tote', 'Tote, Look A (wood H)'), ('b7-stencil-program', 'Recital program, the A on its own')]
photos = ''.join(f'<figure><img src="img/{p}.jpg" alt="{c}"><figcaption>{c}</figcaption></figure>' for p, c in PHOTOS)

html = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>HDW logo v2</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;700;800&display=swap" rel="stylesheet">
{CSS}
<style>
.wm{{border-radius:4px;padding:clamp(12px,2vw,22px)}} .wm svg{{max-height:170px}}
.hero{{display:grid;gap:14px}} .hero .wm svg{{max-height:240px}}
.icons{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(10px,2vw,22px);max-width:720px}}
.small{{display:flex;flex-wrap:wrap;align-items:center;gap:22px;background:var(--card);border-radius:6px;padding:18px 20px}}
.small img{{image-rendering:auto;display:block}}
.score{{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:12px;margin:18px 0}}
.score div{{background:var(--card);border-radius:6px;padding:14px 16px}} .score b{{display:block;font-size:28px;font-weight:800}}
.score .me{{outline:2px solid var(--ink)}}
.photos{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(10px,1.6vw,18px)}}.photos img{{width:100%;height:auto;display:block;border-radius:4px}}
.killed{{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:18px;margin-top:20px}}.killed .wm{{opacity:.8}}.killed figcaption{{font-size:13px;color:var(--ink)}}.killed b{{display:block;color:var(--warn)}}
.ask{{border:2px solid var(--ink);border-radius:6px;padding:20px 22px;max-width:760px}}.ask ol{{padding-left:1.2em;margin:0}}.ask li{{margin-bottom:10px}}
@media(max-width:760px){{.photos,.icons{{grid-template-columns:repeat(2,minmax(0,1fr))}}}}
</style></head><body>

<section class="band">
  <span class="private">For Rhoden only. Faye sees only the route you choose.</span>
  <h1>Wave 7: the H stays a barre, Ms. Faye moves into the A</h1>
  <p class="sub">You asked to keep the Barre H and find a letter where she sits more naturally. I tried five ways, four in the A and one in the L. One passed the blind safety check, and it’s strong: <b>The Stencil.</b> The other four are at the bottom with the reasons they failed.</p>
</section>

<section class="band"><p class="kick">Your call on the arm · done</p><h2>Her arm is now rounded, overhead</h2>
<p>You were right about the salute. A blind reviewer rated her straight arm from the photo a <b>clear</b> salute at every size, so it’s retired from every design. I redrew only that arm as the classic ballet arm overhead. Her head, body, skirt, legs and feet are still traced from her photo. It now reads as ballet with no salute, in the A and in Gates Up.</p>
<div class="icons" style="margin-top:18px;max-width:900px">{ARMS}</div>
<div class="icons" style="margin-top:18px;max-width:900px"><figure>{GATE}<figcaption>Gates Up with her, new arm (your screenshot, redone)</figcaption></figure><figure><img src="img/b7-gates-fifth-tote.jpg" alt="Gates Up with Ms. Faye on a tote" style="width:100%;border-radius:4px"><figcaption>Gates Up with her, tote</figcaption></figure></div>
<p class="note" style="margin-top:12px">Knock-on effect: in wave 6’s At the Barre, her straight hand rested on the post. With the rounded arm she no longer touches the post, so that design needs redrawing if it stays in contention.</p>
</section>

<section class="band"><p class="kick">The one that passed · Safety check: Low</p><h2>The Stencil</h2>
<div class="hero" style="margin-top:20px">{wide(b, '#fff')}{wide(a, A['paper'])}</div>
<p class="idea" style="margin-top:18px;font-size:19px">The A is a solid shape and Ms. Faye is cut out of it, whole. Read it one way and it’s a letter. Read it again and it’s a beam of stage light with her standing in it.</p>
<p>Why it works: HARLEM reads at once, because the A keeps its outline and only its inside changes. Her body, head, skirt, legs and feet are traced from her photo. Only the arm is redrawn (see above), and the cold reader called the figure “a performer in a spotlight… respected and whole.” And the A lifts out on its own as the icon, which none of the wave 6 routes could do cleanly.</p>
<p class="note">Two changes from wave 6: the H in Look A is now wood, not black and red, because a red rail between black posts read as a subway turnstile or a police barricade. And the yellow version of the A is retired, because a yellow triangle with a figure in it reads as a road sign.</p>
</section>

<section class="band"><p class="kick">The A on its own</p><h2>Icon, avatar, pin</h2>
<div class="icons" style="margin-top:20px">{icons}</div>
<p class="kick" style="margin-top:22px">Actual size: 40 px wordmark, 32 px icons</p>
<div class="small"><img src="img/b7-small-wm.png" alt="wordmark at 40 pixels" height="40"><img src="img/b7-small-i0.png" alt="" width="32" height="32"><img src="img/b7-small-i1.png" alt="" width="32" height="32"><img src="img/b7-small-i2.png" alt="" width="32" height="32"></div>
</section>

<section class="band"><p class="kick">In the real world</p><h2>Out in Harlem</h2><div class="photos" style="margin-top:22px">{photos}</div></section>

<section class="band"><p class="kick">Does it make your top 3?</p><h2>How it scores against the leaders</h2>
<div class="score"><div>Gates Up<b>8.8</b>wave 2</div><div class="me">The Stencil<b>8.6</b>wave 7</div><div>At the Barre, true to her<b>8.3</b>wave 6</div><div>Barre (your pick)<b>7.5</b>wave 4</div></div>
<p><b>My view: yes, it earns a top 3 place, and it’s the strongest Faye route so far.</b> It beats At the Barre because she stands free and whole, the rounded arm ends the salute problem, the word reads faster, and it gives the brand a real icon.</p>
<p><b>The honest risk:</b> it has two ideas in one word, a barre H and a spotlit A. On a wall that’s rich; in a busy poster it can feel like a lot. The fix, if you feel it too, is a family where the full wordmark carries both and the A alone does the small jobs (avatar, pin, favicon, end card).</p>
</section>

<section class="band" style="border-top:1px solid var(--line)"><p class="kick">Killed by the safety check</p><h2>Four that didn’t make it</h2>
<p>Three blind reviewers saw these designs cold, at full size and at 40 px, and read them the way a tabloid or a worried parent would.</p>
<div class="killed">{killed}</div></section>

<section class="band"><div class="ask"><h4 style="margin:0 0 8px">What I need from you</h4><ol>
<li><b>Is The Stencil in your top 3?</b> If so, name the other two and I’ll start the craft pass on all three.</li>
<li><b>Look A or Look B.</b> I lean B: the yellow rail reads as a barre, while the wood H in Look A can read as pipes.</li>
<li><b>The arm:</b> overhead (my pick) or the soft side arm. Either way, Ms. Faye should see and OK the redrawn arm, since it’s her body.</li>
<li>Still open: Ms. Faye’s consent to use her silhouette, and a sharper full-body photo if she has one.</li></ol>
<h4 style="margin:18px 0 8px">Earlier rounds</h4><p><a href="wave6.html">Wave 6</a> (Barre H + Faye) · <a href="wave5.html">Wave 5</a> · <a href="wave4.html">Wave 4</a> (Barre) · <a href="wave3.html">Wave 3</a> · <a href="wave2.html">Wave 2</a> (Gates Up)</p></div></section>
</body></html>'''
open(f'{OUT}/index.html', 'w').write(html)
for s, d in [('cold/stencil-small.png', 'b7-small-wm.png')] + [(f'cold/icon-stencil-{i}-32.png', f'b7-small-i{i}.png') for i in range(3)]:
    shutil.copy(s, f'{OUT}/img/{d}')
print('built')
