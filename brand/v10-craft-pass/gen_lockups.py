import sys, re; sys.path[:0]=['/home/claude/brand/v10','/home/claude/brand/v7','/home/claude/brand/v2']
from build_lockups import OUT, DESIGNS
OUTD='/home/claude/brand/v3/review'
src6=open('/home/claude/brand/v7/gen6.py').read()
CSS=re.search(r'<style>\n/\* VOICE.*?</style>', src6, re.S).group(0).replace('{{','{').replace('}}','}')
def inl(s): return s.replace('<svg ','<svg role="img" ',1)
RANKS={'gatea':(1,'6.89'),'stencil':(2,'6.85'),'barre':(3,'6.79'),'gufaye':(4,'6.11'),'square':(5,'4.95')}
NOTES={
 'gatea':'The wordmark carries HARLEM; THE sits on the H, and DANCER’S WAREHOUSE runs the full width underneath. The icon is the A on its own: the spotlight, Ms. Faye, and the gate.',
 'stencil':'Same structure; the descriptor uses the wordmark’s own typeface. The icon is the spotlit A on a purple tile.',
 'barre':'An icon design: the barre H is the mark, set over the full name in the HARLEM letters. The H appears twice, which is the weakness.',
 'harlem':'The descriptor uses the wordmark’s typeface. The icon is Ms. Faye on a tile, which on its own says “dance school”, not this school.',
 'gatesup':'An icon design: the gate over the full name. Note the red colourway is ruled out for any lit opening.',
 'gufaye':'An icon design: the gate with Ms. Faye over the full name. On its own it carries the window risk; locked up with the name, it reads as the studio.',
 'square':'The square A in the word; its icon is the same drawing as Gates Up with Ms. Faye.'}
cards=''
for key,name,kind,*_ in DESIGNS:
    n,d=OUT[key]; rk,sc=RANKS[key]
    cards+=f'''<section class="band lk" id="{key}"><p class="kick">#{rk} in the red-team ranking · {sc}</p><h2>{name}</h2>
<p class="note">{NOTES[key]}</p>
<p class="kick" style="margin-top:16px">Primary logo</p>
<div class="two"><div class="wm" style="background:#F5F3EE">{inl(d['primary-A'])}</div><div class="wm" style="background:#fff">{inl(d['primary-B'])}</div></div>
<p class="kick" style="margin-top:16px">Horizontal logo: website header, poster footer, email signature</p>
<div class="stack"><div class="wm" style="background:#F5F3EE">{inl(d['horizontal-A'])}</div><div class="wm" style="background:#fff">{inl(d['horizontal-B'])}</div></div>
<p class="kick" style="margin-top:16px">Icon: avatar, app, pin, favicon</p>
<div class="icons"><div class="ic">{inl(d['icon-A'])}</div><div class="ic">{inl(d['icon-B'])}</div>
<div class="act"><span>Actual size</span><img src="img/lk/{key}-icon32-A.png" width="32" height="32" alt=""><img src="img/lk/{key}-icon32-B.png" width="32" height="32" alt=""><img src="img/lk/{key}-h36-B.png" height="36" alt="horizontal logo at 36 pixels"></div></div>
</section>'''
toc=' · '.join(f'<a href="#{k}">{OUT[k][0]}</a>' for k,*_ in DESIGNS)
html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>HDW logo v2 · lockups</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;700;800&display=swap" rel="stylesheet">
{CSS}
<style>.wm{{border-radius:4px;padding:clamp(10px,2vw,22px)}}.wm svg{{max-height:240px}}
.two{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}}.stack{{display:grid;gap:12px}}
.icons{{display:flex;flex-wrap:wrap;gap:16px;align-items:center}}.ic{{width:140px}}.ic svg{{border-radius:22%}}
.act{{display:flex;gap:16px;align-items:center;background:#fff;border-radius:6px;padding:12px 16px;font-size:13px;color:#555}}
.lk{{border-top:1px solid var(--line)}} .toc a{{color:var(--ink)}}
@media(max-width:760px){{.two{{grid-template-columns:minmax(0,1fr)}}}}</style></head><body>
<section class="band"><span class="private">For Rhoden only. Faye sees only the route you choose.</span>
<h1>Lockups: THE · HARLEM · DANCER’S WAREHOUSE</h1>
<p class="sub">Every live design, in the three forms you’d actually use: the primary logo, the horizontal logo, and the icon, in both looks and at actual size. The five still in contention, in order of the red-team ranking.</p>
<p class="toc">{toc}</p>
<div class="card" style="max-width:820px"><p><b>One rule for all of them:</b> HARLEM is the hero, so THE stays small above the H and DANCER’S WAREHOUSE is set in spaced capitals the exact width of the word. The Harlem parent in the red team was right that a bare HARLEM reads as neighbourhood merch, so the full name is always locked up with it. The icon is the only form that appears without the name.</p>
<p class="note">Gate Street isn’t here: it’s headline lettering, not a logo. Har·lem and the original Gates Up (no dancer) are out, per your call. <a href="index.html">Back to the ranking and review</a>.</p></div></section>
{cards}
</body></html>'''
open(f'{OUTD}/lockups.html','w').write(html); print('ok')
