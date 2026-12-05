import re
OUTD='/home/claude/brand/v3/review'; P='/home/claude/brand/prod/dist/'
src6=open('/home/claude/brand/v7/gen6.py').read()
CSS=re.search(r'<style>\n/\* VOICE.*?</style>', src6, re.S).group(0).replace('{{','{').replace('}}','}')
def uq(s,tag):
    for i in sorted(set(re.findall(r'id="([^"]+)"',s)),key=len,reverse=True):
        s=s.replace(f'id="{i}"',f'id="{i}_{tag}"').replace(f'url(#{i})',f'url(#{i}_{tag})')
    return s.replace('<svg ','<svg role="img" ',1)
def f(key,L,v,tag,style=''):
    s=open(f'{P}{key}/{L}/hdw-{key}-{L.lower()}-{v}.svg').read()
    if style: s=s.replace('<svg ',f'<svg style="{style}" ',1)
    return uq(s,tag)
TOP=[('spotlight','The Spotlight Stage','7.53','wm','Ms. Faye dances in the lit A, under a solid shutter. The idea lives inside HARLEM, so the word reads first and she arrives a beat later. The icon is the stage itself.'),
 ('gatea','The Gate A','6.89','wm','The A is a raised Harlem roll gate with the light under it and Ms. Faye in the doorway. Same structure as the Spotlight, with the shutter ribs showing.'),
 ('stencil','The Stencil','6.85','wm','The barre H and a wood A with Ms. Faye standing in it. Fixed after the safety read: she is now dark in every version, never a pale cut-out.'),
 ('symbol','Wordmark + symbol (Barre H or Gates Up)','6.79 / 6.11','sym','Barre H and Gates Up merged into one option: once the symbol can’t sit beside the name, both use the same header, the name alone. The choice is only which symbol goes in the stacked logo, footer, social icon and favicon. The staging site uses the barre (higher on the rubric).'),
 ('wooda','The Wood A','6.36','wm','Route 3, rebuilt: HARLEM in the gate letters with a solid A in studio-floor wood, and Ms. Faye dancing on it. The original had her as a white cut-out and was dropped for that; she is now dark in every version, the same fix as the Stencil. Next on the rubric after the top four; Har·lem and the original Gates Up were higher but you ruled them out.')]
cards=''
def sym_card(i,name,sc,note):
    row=lambda k,v,t: f'<div class="two"><div class="wm" style="background:#F5F3EE">{f(k,"A",v,t+"a")}</div><div class="wm" style="background:#fff">{f(k,"B",v,t+"b")}</div></div>'
    return f'''<section class="band lk" id="symbol"><p class="kick">#{i} of the top 5 · rubric {sc}</p><h2>{name}</h2>
<p class="note">{note}</p>
<div class="lab"><span>Look A · The Warehouse</span><span>Look B · Every Saturday (ink + stage light)</span></div>
<p class="kick" style="margin-top:12px">Header logo (the same for both symbols)</p>{row("barre","header","syh")}
<p class="kick" style="margin-top:16px">Stacked logo with the barre symbol</p>{row("barre","primary","syb")}
<p class="kick" style="margin-top:16px">Stacked logo with the gate symbol</p>{row("gatesup","primary","syg")}
<p class="kick" style="margin-top:16px">Icons: barre and gate, both looks</p>
<div class="icons"><div class="ic">{f("barre","A","icon","sbia")}</div><div class="ic">{f("barre","B","icon","sbib")}</div><div class="ic">{f("gatesup","A","icon","sgia")}</div><div class="ic">{f("gatesup","B","icon","sgib")}</div></div>
</section>'''
for i,(k,name,sc,kind,note) in enumerate(TOP,1):
    if kind=='sym':
        cards+=sym_card(i,name,sc,note); continue
    warn=('<p class="note" style="margin:6px 0 0">For this symbol design the header carries <b>the name alone</b>: side by side, the letter-shaped symbol reads as part of HARLEM. The symbol lives in the stacked logo, footer, icon and favicon.</p>' if kind=='ic' else '')
    hz='header' if kind=='ic' else 'horizontal'
    cards+=f'''<section class="band lk" id="{k}"><p class="kick">#{i} of the top 5 · rubric {sc}</p><h2>{name}</h2>
<p class="note">{note}</p>
<div class="lab"><span>Look A · The Warehouse</span><span>Look B · Every Saturday (ink + stage light)</span></div>
<p class="kick" style="margin-top:12px">Primary logo</p>
<div class="two"><div class="wm" style="background:#F5F3EE">{f(k,'A','primary',k+'pa')}</div><div class="wm" style="background:#fff">{f(k,'B','primary',k+'pb')}</div></div>
<p class="kick" style="margin-top:16px">Header logo: website header, poster footer, email signature</p>{warn}
<div class="two"><div class="wm" style="background:#F5F3EE">{f(k,'A',hz,k+'ha')}</div><div class="wm" style="background:#fff">{f(k,'B',hz,k+'hb')}</div></div>
<p class="kick" style="margin-top:16px">On dark: Look A header and footer, Look B stage bands</p>
<div class="two"><div class="wm" style="background:#141414">{f(k,'A','primary-reversed',k+'ra')}</div><div class="wm" style="background:#1B1530">{f(k,'B','primary-reversed',k+'rb')}</div></div>
<p class="kick" style="margin-top:16px">Icon (avatar, app, pin, favicon) and one-colour</p>
<div class="icons"><div class="ic">{f(k,'A','icon',k+'ia')}</div><div class="ic">{f(k,'B','icon',k+'ib')}</div>
<div class="oc">{f(k,'A','one-colour',k+'oa')}</div><div class="oc">{f(k,'B','one-colour',k+'ob')}</div>
<div class="act"><span>Actual size</span>{f(k,'A','icon',k+'sa','width:32px;height:32px;border-radius:6px')}{f(k,'B','icon',k+'sb','width:32px;height:32px;border-radius:6px')}{f(k,'B',hz,k+'s36','height:36px;width:auto')}</div></div>
</section>'''
toc=' · '.join(f'<a href="#{k}">{i}. {n}</a>' for i,(k,n,*_) in enumerate(TOP,1))
html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>HDW logo v2 · top 5</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;700;800&display=swap" rel="stylesheet">
{CSS}
<style>.wm{{border-radius:4px;padding:clamp(10px,2vw,22px);display:flex;align-items:center;justify-content:center}}.wm svg{{width:100%;height:auto;max-height:230px}}
.two{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}}
.lab{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;margin-top:14px;font-weight:700;font-size:14px}}
.icons{{display:flex;flex-wrap:wrap;gap:16px;align-items:center}}.ic{{width:130px}}.ic svg{{width:100%;height:auto;border-radius:22%}}
.oc{{width:170px;background:#fff;border-radius:4px;padding:8px}}.oc svg{{width:100%;height:auto}}
.act{{display:flex;gap:14px;align-items:center;background:#fff;border-radius:6px;padding:12px 16px;font-size:13px;color:#555}}
.lk{{border-top:1px solid var(--line)}} .toc a{{color:var(--ink)}}
@media(max-width:760px){{.two,.lab{{grid-template-columns:minmax(0,1fr)}}.lab span+span{{display:none}}}}</style></head><body>
<section class="band"><span class="private">For Rhoden only. Ms. Faye sees only the logo you choose.</span>
<h1>The top 5, production-ready, in both looks</h1>
<p class="sub">Five options. Each in Look A (left) and Look B (right), in the forms you’d actually use: the primary logo, the horizontal logo, on dark, the icon, one-colour, and at actual size. Look B is the new ink + stage light palette (no purple and gold).</p>
<p class="toc">{toc}</p>
<div class="card" style="max-width:860px"><p><b>See them on the real pages:</b> <a href="https://logos.hdw-review.pages.dev/b-home?logo=spotlight">logos.hdw-review.pages.dev</a>. Pick a logo from the menu in the review bar; it carries across every Look A and Look B page.</p>
<p class="note">Barre H and Gates Up are now one option (#4): their header is the same, only the symbol differs. #5 is the next design on the rubric, the Wood A. <a href="index.html">Back to the ranking and review</a>.</p></div></section>
{cards}
</body></html>'''
open(f'{OUTD}/lockups.html','w').write(html); print('ok', len(html))
