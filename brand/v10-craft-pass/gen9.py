"""Wave 9 page: craft pass on Rhoden's three picks. Wave 8 kept as wave8.html."""
import sys, re, shutil, os
sys.path[:0] = ['/home/claude/brand/v10', '/home/claude/brand/v7', '/home/claude/brand/v4', '/home/claude/brand/v2']
from finals10 import *
OUT = '/home/claude/brand/v3/review'
if not os.path.exists(f'{OUT}/wave8.html'): shutil.copy(f'{OUT}/index.html', f'{OUT}/wave8.html')
src6 = open('/home/claude/brand/v7/gen6.py').read()
CSS = re.search(r'<style>\n/\* VOICE.*?</style>', src6, re.S).group(0).replace('{{', '{').replace('}}', '}')
def inl(s): return s.replace('<svg ', '<svg role="img" ', 1)
def wm(s, bg, cls=''): return f'<div class="wm {cls}" style="background:{bg}">{inl(s)}</div>'
R = dict(STUDIO_RISK='Low-medium', STUDIO_NOTE='', CMP_SQ='', CMP_SL='', CMP_VERDICT='', SQ_RISK='Low', SL_RISK='Low')
import json
RANK=json.load(open('/home/claude/brand/v10/rank.json'))
def rsvg(n): return inl(open(f'/home/claude/brand/rt/svg/{n}.svg').read())
if os.path.exists('/home/claude/brand/v10/cmp.json'): R.update(json.load(open('/home/claude/brand/v10/cmp.json')))
R.update(eval(open('/home/claude/brand/v10/studio_result.py').read()) if os.path.exists('/home/claude/brand/v10/studio_result.py') else {})
W10 = open('/home/claude/brand/v11/wave10_section.html').read()
RANK_HTML = '<section class="band"><p class="kick">Red team · 8 live designs · 3 blind reviewers</p><h2>The ranking, highest to lowest</h2>\n<p>Three new blind reviewers saw all eight designs side by side, unlabelled: a <b>hostile meme account</b> hunting for the screenshot, a <b>Harlem parent</b> deciding whether to walk in with an 8-year-old, and an <b>agency creative director</b> scoring idea, craft, legibility, ownability and system. The score is a weighted blend: safety 35% (the hostile reader averaged with every earlier blind read), creative director 30%, parent 20%, legibility 15%. These aren’t comparable with the scores from earlier waves.</p>\n<style>.rank{width:100%;border-collapse:collapse;margin-top:18px;font-size:14px}.rank th{text-align:left;font-size:12px;color:var(--mute);font-weight:700;padding:6px 8px;border-bottom:1px solid var(--line)}\n.rank td{padding:12px 8px;border-bottom:1px solid var(--line);vertical-align:top}.rank .rk{font-size:22px;font-weight:800}.rank .th{width:200px}.rank .th svg{background:#fff;border-radius:4px;padding:6px;max-height:80px}\n.rank .sc{font-size:22px;font-weight:800}.vd{margin-top:4px;max-width:52ch}.wr{margin-top:6px;color:var(--mute);font-size:13px;max-width:52ch}\n@media(max-width:760px){.rank .th{width:90px}.rank th:nth-child(n+5),.rank td:nth-child(n+5){display:none}}</style>\n<div style="overflow-x:auto"><table class="rank"><thead><tr><th>#</th><th></th><th>Design</th><th>Score</th><th>Safety</th><th>Creative dir.</th><th>Parent</th><th>Legibility</th></tr></thead><tbody>\n' + ''.join(f'''<tr><td class="rk">{i}</td><td class="th">{rsvg(d['svg'])}</td><td><b>{d['name']}</b><div class="vd">{d['verdict']}</div><div class="wr"><b>Worst reading:</b> {d['worst']}</div></td><td class="sc">{d['score']:.2f}</td><td>{d['safety']:.1f}</td><td>{d['cd']:.1f}</td><td>{d['parent']:.1f}</td><td>{d['legib']}</td></tr>''' for i,d in enumerate(RANK,1)) + '</tbody></table></div>\n<div class="two"><div class="card"><p><b>What the red team agreed on:</b> the danger isn’t the dancer, it’s the <b>lit opening with horizontal slats</b>. Read as venetian blinds over a lit window, it’s the one shot a hostile account would take. It hits the Gate A, Gates Up with Ms. Faye and the square A. Designs with no frame around her (The Stencil, Har·lem) are safe.</p></div>\n<div class="card"><p><b>How to make #1 a clear winner:</b> keep the Gate A, but make the shutter <b>solid</b> (no slats), so the bar and light read only as a spotlight beam, which is the thing you love about it. Then make her about 30% larger, and draw a flat one-colour version for embroidery and vinyl. That removes the blinds attack and fixes its two craft weaknesses.</p></div></div>\n</section>\n\n'
html = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>HDW logo v2</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;700;800&display=swap" rel="stylesheet">
{CSS}
<style>
.wm{{border-radius:4px;padding:clamp(12px,2.4vw,28px)}} .wm svg{{max-height:220px}}
.hero .wm svg{{max-height:300px}}
.stack{{display:grid;gap:14px;margin-top:20px}}
.two{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(14px,2vw,24px);margin-top:20px;align-items:start}}
.three{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(12px,2vw,20px);margin-top:20px;align-items:start}}
.sq svg{{max-height:none}}
.card{{background:var(--card);border-radius:6px;padding:clamp(16px,2vw,24px)}}
.tag{{display:inline-block;font-size:13px;font-weight:700;border-radius:999px;padding:3px 10px;border:1.5px solid currentColor;margin-left:8px;vertical-align:middle}}
.low{{color:var(--ok)}} .mid{{color:var(--gold)}} .hi{{color:var(--warn)}}
.replay{{font:700 14px Archivo,system-ui;background:var(--ink);color:var(--bg);border:0;border-radius:999px;padding:8px 16px;cursor:pointer;margin-top:12px}}
.replay:focus-visible{{outline:2px solid var(--ink);outline-offset:3px}}
.craft{{columns:2 300px;column-gap:32px}} .craft li{{margin-bottom:8px;break-inside:avoid}}
.photos img{{width:100%;height:auto;display:block;border-radius:4px}}
.ask{{border:2px solid var(--ink);border-radius:6px;padding:20px 22px;max-width:780px}}.ask ol{{padding-left:1.2em;margin:0}}.ask li{{margin-bottom:10px}}
.lift{{animation:lift 1.6s cubic-bezier(.22,.8,.25,1) both}}
@keyframes lift{{from{{transform:translateY(var(--d))}}to{{transform:translateY(0)}}}}
.spill{{animation:fade .9s ease both}}@keyframes fade{{from{{opacity:0}}}}
@media (prefers-reduced-motion:reduce){{.lift,.spill{{animation:none}}}}
@media(max-width:760px){{.two,.three{{grid-template-columns:minmax(0,1fr)}}}}
</style></head><body>

<section class="band">
  <span class="private">For Rhoden only. Faye sees only the route you choose.</span>
  <h1>Wave 9: the red team, the ranking, and which A</h1>
  <p class="sub">First the red-team ranking of all eight live designs. Then your sloped-vs-square question, with the square A’s roof thickened. Then the craft pass on the Gate A, Gate Street and Gates Up with Ms. Faye, with the gates rolling up.</p>
</section>

<section class="band"><div class="card" style="max-width:820px"><p class="kick">New</p><h2 style="margin-bottom:8px">Lockups for every design</h2><p>THE, HARLEM and DANCER’S WAREHOUSE together: primary logo, horizontal logo and icon, in both looks and at actual size. <a href="lockups.html"><b>Open the lockup sheets →</b></a></p></div></section>
{W10}
{RANK_HTML}<section class="band"><p class="kick">Your question</p><h2>Sloped A or square A?</h2>
<div class="two anim">
<div><p class="kick">Sloped <span class="tag low">Safety check: {R['SL_RISK']}</span></p>{wm(gate_a('A', anim=.3, uid='c1'), LOOKS['A']['bg'])}<div style="height:10px"></div>{wm(gate_a('B', anim=.5, uid='c2'), '#fff')}
<p class="note" style="margin-top:10px">{R['CMP_SL']}</p></div>
<div><p class="kick">Square (the Gates Up portal) <span class="tag low">Safety check: {R['SQ_RISK']}</span></p>{wm(gate_sq('A', anim=.3, uid='c3'), LOOKS['A']['bg'])}<div style="height:10px"></div>{wm(gate_sq('B', anim=.5, uid='c4'), '#fff')}
<p class="note" style="margin-top:10px">{R['CMP_SQ']}</p></div></div>
<button class="replay" type="button">▶ Roll the gates again</button>
<p class="kick" style="margin-top:22px">Actual size, 40 px</p>
<div class="card" style="display:flex;flex-wrap:wrap;gap:28px;align-items:center"><img src="img/b9-cmp-sl.png" alt="sloped A at 40 pixels" height="40"><img src="img/b9-cmp-sq.png" alt="square A at 40 pixels" height="40"></div>
<div class="two"><figure class="photos"><img src="img/b9-sloped-wall.jpg" alt="Sloped A on a wall"><figcaption>Sloped, Look B</figcaption></figure><figure class="photos"><img src="img/b9-square-wall.jpg" alt="Square A on a wall"><figcaption>Square, Look B</figcaption></figure></div>
<div class="two"><figure class="photos"><img src="img/b9-gatea-tote.jpg" alt="Sloped A on a tote"><figcaption>Sloped, tote</figcaption></figure><figure class="photos"><img src="img/b9-square-tote.jpg" alt="Square A on a tote"><figcaption>Square, tote</figcaption></figure></div>
<div class="ask" style="margin-top:22px"><h4 style="margin:0 0 8px">My verdict</h4><p>{R['CMP_VERDICT']}</p></div>
</section>

<section class="band hero"><p class="kick">1 · The logo <span class="tag low">Safety check: Low</span></p><h2>The Gate A</h2>
<div class="stack anim">{wm(gate_a('A', anim=.3, uid='h1'), LOOKS['A']['bg'])}{wm(gate_a('B', anim=.6, uid='h2'), '#fff')}</div>
<button class="replay" type="button">▶ Roll the gates again</button>
<div class="two"><figure class="photos"><img src="img/b9-gatea-tote.jpg" alt="The Gate A on a tote"><figcaption>Tote, Look A</figcaption></figure>
<div class="card"><p><b>What the polish fixed:</b> this was Low-medium in wave 8 (“a woman in a lit window”). Redrawn, with the gate’s bar as the A’s crossbar and light spilling onto the pavement, the blind reader rated both looks <b>Low</b>: it now reads as a gate lifted and a dancer inside, word first.</p>
<p>It reads at every size, it keeps HARLEM whole, and it carries both of your instincts: Ms. Faye in the A, and the gate.</p>
<p class="note">Reviewer’s one suggestion: give her a bigger movement so she reads as dance even at 40 px. Her pose comes from her photo, so a new photo of her (or her OK on a leap) is the way to do that.</p></div></div></section>

<section class="band"><p class="kick">2 · The headline and the website hero <span class="tag low">No figures in the gates</span></p><h2>Gate Street: the studio is open</h2>
<div class="stack anim">{wm(word('HARLEM', LOOKS['A']['ink'], LOOKS['A']['slat'], LOOKS['A']['bar'], LOOKS['A']['light'], gates={0,1,2,5}, bars={5:38}, spill_col=LOOKS['A']['spill_col'], uid='e1', anim=.3)[0], LOOKS['A']['bg'])}{wm(word('HARLEM', LOOKS['B']['ink'], LOOKS['B']['slat'], LOOKS['B']['bar'], LOOKS['B']['light'], gates={0,1,2,5}, bars={5:38}, spill_col=LOOKS['B']['spill_col'], uid='e2', anim=.6)[0], '#fff')}</div>
<button class="replay" type="button">▶ Roll the gates again</button>
<div class="two"><div class="card"><p><b>Use it as lettering and as motion.</b> On the website’s opening screen the gates roll up, and behind them is real footage of a class in the studio. In a photo, children plainly read as students; in a silhouette inside a lit frame, they don’t.</p>
<p class="note"><b>Why the dancers came out of the gates:</b> I tried your layout polished (Ms. Faye in the H, a student in the A, two in the M), then a fix with Ms. Faye dancing with two students in the M. Both rated <b>Medium</b> in the blind check. The children didn’t read as trapped, but figures posed inside a lit rectangle read as “on display in a window”, and small silhouettes don’t read as children. That can’t be designed away inside the frame, so the people go in the footage, not the letters.</p></div>
<div class="card"><p class="kick">Tested and set aside</p>{wm(street_class2('A'), LOOKS['A']['bg'])}<p class="note" style="margin-top:8px">The studio version, Medium. Lovely as a picture; risky as a screenshot.</p></div></div>
<p class="kick" style="margin-top:22px">Closed, at night</p>
<div class="stack">{wm(word('HARLEM', LOOKS['A']['ink'], LOOKS['A']['slat'], LOOKS['A']['bar'], LOOKS['A']['light'], gates={0,1,2,5}, bars={0:80,1:80,5:80}, spill=False, uid='cl', light_shutter={0}, paper=LOOKS['A']['bg'])[0], LOOKS['A']['bg'])}</div>
<p class="note">Every gate down. A free second state: the site’s closed-hours banner, the end card of a film, the back of a tee.</p></section>

<section class="band"><p class="kick">3 · The icon <span class="tag mid">Safety check: Low-medium</span></p><h2>Gates Up, with Ms. Faye</h2>
<div class="three anim"><div class="wm sq" style="background:{LOOKS['A']['bg']}">{inl(gates_up_faye('A', anim=.3, uid='g1'))}</div><div class="wm sq" style="background:#fff">{inl(gates_up_faye('B', anim=.6, uid='g2'))}</div>
<figure class="photos"><img src="img/b9-gatesup-tee.jpg" alt="Gates Up on a black tee"><figcaption>Chest print</figcaption></figure></div>
<button class="replay" type="button">▶ Roll the gate again</button>
<div class="two"><figure class="photos"><img src="img/b9-gatesup-program.jpg" alt="Gates Up on a recital program"><figcaption>Recital program, Look B</figcaption></figure>
<div class="card"><p>Same gate vocabulary as the wordmarks: ribbed shutter, wood bar, light on the floor. The red bar is gone (with a woman in a lit doorway, red read as a red-light district).</p>
<p class="note">Still Low-medium on its own: “a woman alone in a lit doorway”. Next to the wordmark, on a program or a tee, it reads as the studio. As a standalone avatar I’d use the Gate A’s A instead.</p></div></div></section>

<section class="band" style="border-top:1px solid var(--line)"><p class="kick">The craft pass</p><h2>What changed</h2>
<ul class="craft">
<li><b>One grid.</b> Cap height 80, verticals 16, horizontals 14, flat terminals, hand-kerned pairs.</li>
<li><b>The gate’s bar is the crossbar.</b> In the H and the A, the lifted bar sits exactly where the crossbar belongs, so the letters read as letters first.</li>
<li><b>Real gates, clean light.</b> Ribs bunch tighter near the top, like a rolled coil. Below the bar, nothing but light: the bar, the glow and the spill on the pavement read as one spotlight beam.</li>
<li><b>A true R.</b> A round bowl, with its counter as a closed shutter.</li>
<li><b>A shallower M</b>, so its opening feels like a room, not a wedge.</li>
<li><b>No red anywhere</b> near a figure in a doorway. Bars are wood (Look A) or yellow (Look B).</li>
<li><b>Motion.</b> The gates roll up left to right and the dancers appear as each one opens. It respects reduced-motion settings.</li>
<li><b>Her arm.</b> Every figure of Ms. Faye uses the rounded overhead arm.</li></ul></section>

<section class="band"><div class="ask"><h4 style="margin:0 0 8px">My recommendation</h4>
<p><b>The Gate A is the logo.</b> <b>Gate Street is the headline lettering and the website’s opening screen,</b> rolling up onto real footage of a class. <b>Gates Up</b> is a supporting icon on merch and programs, always with the name nearby.</p>
<h4 style="margin:16px 0 8px">What I need from you</h4><ol>
<li>Lock this system, or swap a piece?</li>
<li>Look A (wood and ink) or Look B (navy and yellow)?</li>
<li>When you’re ready, it goes to Ms. Faye with the consent ask for her silhouette and the redrawn arm.</li></ol>
<h4 style="margin:18px 0 8px">Earlier rounds</h4><p><a href="wave8.html">Wave 8</a> (Gate Street first pass) · <a href="wave7.html">Wave 7</a> (The Stencil) · <a href="wave6.html">Wave 6</a> · <a href="wave5.html">Wave 5</a> · <a href="wave4.html">Wave 4</a> · <a href="wave3.html">Wave 3</a> · <a href="wave2.html">Wave 2</a> (Gates Up)</p></div></section>
<script>
document.querySelectorAll('.replay').forEach(function(b){{b.addEventListener('click',function(){{
  var sec=b.closest('section'); sec.querySelectorAll('.anim svg').forEach(function(s){{var c=s.cloneNode(true); s.replaceWith(c);}});
}});}});
</script>
</body></html>'''
open(f'{OUT}/index.html', 'w').write(html)
print('built')
