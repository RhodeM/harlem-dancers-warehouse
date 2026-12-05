"""Wave 8 page: Gate Street + multiple dancers. Wave 7 kept as wave7.html."""
import sys, re
sys.path[:0] = ['/home/claude/brand/v9', '/home/claude/brand/v8', '/home/claude/brand/v7', '/home/claude/brand/v4', '/home/claude/brand/v2']
from finals9 import *
import marks9
OUT = '/home/claude/brand/v3/review'
src6 = open('/home/claude/brand/v7/gen6.py').read()
CSS = re.search(r'<style>\n/\* VOICE.*?</style>', src6, re.S).group(0).replace('{{', '{').replace('}}', '}')
def inl(s): return s.replace('<svg ', '<svg role="img" ', 1)
def wm(s, bg): return f'<div class="wm" style="background:{bg}">{inl(s)}</div>'
marks9.SPILL = False
alpha = gate_word('HARLEM', k, pp, WOOD, LIT, rails={(0,0):44,(1,0):50,(5,0):46}, uid='al')
alphaB = gate_word('HARLEM', I, PA, '#F2C14E', '#FFF4D6', rails={(0,0):44,(1,0):50,(5,0):46}, uid='alb')
marks9.SPILL = True
EXPL = [('b8-x-street-A', 'Every letter a gate, dancers inside', 'Your literal brief. Two problems. With no crossbar the H reads as a doorway (“ΠARLEM”). And children inside gates read as caged or “in a shop window”: Medium risk in the first round, when kids stood in the H, A and M, and still Low-medium here with Ms. Faye teaching two students in the M.'),
        ('b8-x-street-B', 'The same, in pink and navy', 'Pink slats over lit openings read as red-light signage, and the kids looked “boxed under a looming wedge”. Medium. Red rails were worse still.'),
        ('b8-x-chorus-B2', 'Har·lem with students', 'Students at both ends and Ms. Faye in the middle. Reads at full size, but at 40 px it becomes “iHARiLEMi”, and the hands-on-hips silhouette drew a stereotype reading. Killed.'),
        ('b8-x-gatea-cls', 'Students in the gap, Ms. Faye in the gate', 'Children standing outside a lit window with an adult inside it was the worst combination of the round. Killed.')]
expl = ''.join(f'<figure><img src="img/{p}.png" alt="{n}" style="width:100%;border-radius:4px;background:#fff"><figcaption><b>{n}</b> {why}</figcaption></figure>' for p, n, why in EXPL)
html = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>HDW logo v2</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;700;800&display=swap" rel="stylesheet">
{CSS}
<style>
.wm{{border-radius:4px;padding:clamp(12px,2vw,22px)}} .wm svg{{max-height:200px}}
.stack{{display:grid;gap:14px;margin-top:20px}}
.two{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(14px,2vw,24px);margin-top:20px}}
.card{{background:var(--card);border-radius:6px;padding:clamp(16px,2vw,24px)}}
.risk{{font-size:13px;font-weight:700}} .ok{{color:var(--ok)}} .warn{{color:var(--warn)}}
.expl{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px;margin-top:20px}} .expl figcaption{{font-size:13px;color:var(--ink)}} .expl b{{display:block;color:var(--warn)}}
.ask{{border:2px solid var(--ink);border-radius:6px;padding:20px 22px;max-width:760px}}.ask ol{{padding-left:1.2em;margin:0}}.ask li{{margin-bottom:10px}}
@media(max-width:760px){{.two,.expl{{grid-template-columns:minmax(0,1fr)}}}}
</style></head><body>

<section class="band">
  <span class="private">For Rhoden only. Faye sees only the route you choose.</span>
  <h1>Wave 8: Gate Street, and more than one dancer</h1>
  <p class="sub">You asked for HARLEM spelled in the gate motif, plus designs with several dancers placed naturally around the letters. I built the gate alphabet and ran four rounds of blind safety checks on it. The alphabet works. Putting people inside the gates is where it gets hard, and I’ll show you exactly why.</p>
</section>

<section class="band"><p class="kick">1 · The alphabet</p><h2>Gate Street: HARLEM built from roll-up gates</h2>
<div class="stack">{wm(alpha, A['paper'])}{wm(alphaB, '#fff')}</div>
<p style="margin-top:16px">Every letter is a storefront: dark frame, rolled shutter, the bar you lift, and light underneath. The H, A and M are open; the R’s bowl is a closed shutter. It is unmistakably Harlem at street level.</p>
<p class="note">Where it’s strongest: as a <b>headline typeface</b> for posters, the recital backdrop, banners and the website hero, where it can be big. As the logo it has one flaw: the H loses its crossbar and can read as a doorway (“ΠARLEM”).</p></section>

<section class="band"><p class="kick">2 · The best logo version · Safety check: Low-medium</p><h2>The Gate A: plain letters, one gate lifted, Ms. Faye in the doorway</h2>
<div class="stack">{wm(F9['gatea-A'][1], A['paper'])}{wm(F9['gatea-B'][1], '#fff')}</div>
<div class="two"><figure><img src="img/b8-gatea-wall.jpg" alt="The Gate A on a Harlem wall" style="width:100%;border-radius:4px"><figcaption>Wall sign, Look A</figcaption></figure>
<div class="card"><p><b>Why it’s the strongest gate route:</b> HARLEM reads instantly at every size, even at 40 px. The gate lives in one letter, so the word stays clean. It joins up with The Stencil (Ms. Faye in the A) and Gates Up (your favourite motif).</p>
<p><b>The honest ceiling:</b> four separate blind reads kept finding the same thing. A lone woman framed in a lit opening can read as “a woman displayed in a lit window”. The warm Look A palette keeps it at Low-medium; navy and yellow reads more like night. I tried having her step out of the gate, but leaning on the A’s leg read worse, so I dropped it.</p>
<p class="note">This is the same risk your Gates Up + Faye screenshot carries. It isn’t fatal, but it’s a real line of attack for a children’s school, and The Stencil (Low) doesn’t have it.</p></div></div></section>

<section class="band"><p class="kick">3 · More than one dancer · Safety check: Low</p><h2>Har·lem: she stands where the word breaks</h2>
<div class="stack">{wm(F9['harlem-B'][1], '#fff')}</div>
<p style="margin-top:16px">The most natural place for a dancer is the syllable break, HAR·LEM, the way you say it. It’s clean and safe, but it’s the least ownable of the set, and at 40 px she turns into a letter (“HARILEM”). That makes it a good poster layout rather than a logo.</p></section>

<section class="band" style="border-top:1px solid var(--line)"><p class="kick">What I tried and why it failed</p><h2>Several dancers inside the letters</h2>
<p>The pattern across every round: <b>children inside gates read as caged or on display</b>, and <b>children standing outside an adult in a lit window</b> was the worst reading of all. So the rule I’d keep: in the logo, the gates hold Ms. Faye or nobody. Students belong in the photos and films, where the gate rolls up and the whole class is there.</p>
<div class="expl">{expl}</div></section>

<section class="band"><div class="ask"><h4 style="margin:0 0 8px">My recommendation</h4>
<p><b>Keep The Stencil as the Faye logo</b> (wave 7, Low risk). <b>Use Gate Street as the brand’s headline typeface</b> for posters, banners, the recital backdrop and the site hero. That gives you your gate motif everywhere without the window problem in the logo. Then let real students fill the gates in photos and video, which is where a whole class looks natural.</p>
<h4 style="margin:16px 0 8px">What I need from you</h4><ol>
<li>Your top 3. Candidates now: Gates Up, The Stencil, The Gate A, At the Barre (needs redrawing for the new arm).</li>
<li>OK to adopt Gate Street as the headline typeface? If yes, I’ll draw the full alphabet A–Z and 0–9.</li></ol>
<h4 style="margin:18px 0 8px">Earlier rounds</h4><p><a href="wave7.html">Wave 7</a> (The Stencil, new arm) · <a href="wave6.html">Wave 6</a> · <a href="wave5.html">Wave 5</a> · <a href="wave4.html">Wave 4</a> · <a href="wave3.html">Wave 3</a> · <a href="wave2.html">Wave 2</a> (Gates Up)</p></div></section>
</body></html>'''
open(f'{OUT}/index.html', 'w').write(html)
print('built')
