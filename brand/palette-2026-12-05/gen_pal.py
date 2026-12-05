import json, re, random
R='/home/claude/brand/rt/svg/'
L=json.load(open('/home/claude/brand/v11/lockups11.json'))
VIO,INK,YEL,SPL,LIT='#5A3FB8','#1B1530','#FFD24A','#F2C14E','#FFF4D6'
TAN,TANS,TANL='#FF9A3C','#FFBE7A','#FFF0E0'
OPTS={
 'current':   dict(map={}, cta=VIO, label='violet + yellow'),
 'inklight':  dict(map={VIO:INK,'#F6F1FF':'#F3F1F7','#F1EEF8':'#F3F1F7'}, cta=INK, label='ink + yellow light'),
 'viotan':    dict(map={YEL:TAN,SPL:TANS,LIT:TANL}, cta=VIO, label='violet + tangerine light'),
 'inktan':    dict(map={VIO:INK,'#F6F1FF':'#F3F1F7','#F1EEF8':'#F3F1F7',YEL:TAN,SPL:TANS,LIT:TANL}, cta=INK, label='ink + tangerine light'),
}
def rc(s,m):
    if not m: return s
    pat=re.compile('|'.join(re.escape(k) for k in m), re.I)
    return pat.sub(lambda x: m[x.group(0).upper()], s)
def uq(s,tag):
    for i in sorted(set(re.findall(r'id="([^"]+)"',s)),key=len,reverse=True):
        s=s.replace(f'id="{i}"',f'id="{i}_{tag}"').replace(f'url(#{i})',f'url(#{i}_{tag})')
    return s
def mark(name): return open(R+name+'.svg').read()
CSS='''body{margin:0;font-family:Figtree,Inter,Arial,sans-serif;background:#ECEAE6;color:#1B1530}
.b{width:1400px;padding:36px;box-sizing:border-box}.t{font-size:40px;font-weight:800;margin:0 0 18px}
.g{display:grid;grid-template-columns:1.25fr 1fr;gap:20px;align-items:start}.card{background:#fff;border-radius:14px;padding:22px}
.k{font-size:13px;letter-spacing:.12em;text-transform:uppercase;color:#6b6780;margin:0 0 10px;font-weight:700}
.row{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}.row .card{display:flex;align-items:center;justify-content:center;height:170px}
.row svg{max-height:140px;max-width:100%}.big svg{width:100%;height:auto}
.icons{display:flex;gap:22px;align-items:center}.circ svg{width:190px;height:190px;border-radius:50%;box-shadow:0 0 0 1px #0001}
.ui{margin-top:20px;background:#FBF9F6;border-radius:14px;overflow:hidden}.nav{display:flex;align-items:center;justify-content:space-between;padding:16px 26px;background:#fff;border-bottom:1px solid #eee}
.nav svg{height:64px;width:auto}.links{display:flex;gap:22px;align-items:center;font-weight:600;font-size:16px}
.btn{color:#fff;padding:13px 22px;border-radius:999px;font-weight:700}.hero{padding:30px 26px;display:flex;gap:30px;align-items:center}
.h1{font-size:56px;font-weight:800;letter-spacing:-.03em;line-height:1}.chips{display:flex;gap:10px;margin-top:18px}.chip{padding:8px 14px;border-radius:999px;font-weight:700;font-size:14px}
.band{margin:0 26px 26px;border-radius:26px;padding:30px;color:#fff;display:flex;justify-content:space-between;align-items:center;font-size:30px;font-weight:800}'''
CLS=[('African','#F28B4B'),('Ballet','#F7B3CF'),('Hip-hop','#8DB8FF'),('Tap','#FFD24A'),('Tumbling','#A8DE9A'),('House','#C4A8FF'),('Creative','#FFB59A')]
def board(n,key):
    o=OPTS[key]; m=o['map']; t=f'p{n}'
    big=rc(L['r2-stack-B'],m); hz=rc(L['r2-horiz-B'],m)
    others=[('stencil-B','Stencil'),('barre-B','Barre H'),('gatea-B','Gate A'),('gufaye-B','Gates Up')]
    row=''.join(f'<div class="card">{uq(rc(mark(f),m),t+f)}</div>' for f,_ in others)
    icon=rc(mark('r2p-icon2'),m)
    chips=''.join(f'<span class="chip" style="background:{c}">{x}</span>' for x,c in CLS)
    cta=o['cta']
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="b">
<p class="t">Palette {n}</p>
<div class="g"><div class="card big"><p class="k">Primary logo</p>{uq(big,t+'big')}</div>
<div class="card"><p class="k">Social icon</p><div class="icons"><div class="circ">{uq(icon,t+'ic')}</div></div>
<p class="k" style="margin-top:22px">Other logo candidates, same palette</p><div class="row" style="grid-template-columns:repeat(2,1fr)">{row}</div></div></div>
<div class="ui"><div class="nav">{uq(hz,t+'hz')}<div class="links"><span>Classes</span><span>Teachers</span><span>For parents</span><span>Recital</span><span class="btn" style="background:{cta}">Find a class</span></div></div>
<div class="hero"><div><div class="h1">Every Saturday,<br>Harlem dances.</div><div class="chips">{chips}</div></div></div>
<div class="band" style="background:{cta}">Spring recital, June 2027<span class="btn" style="background:#fff;color:{cta}">Get tickets</span></div></div>
</div></body></html>'''
random.seed(1205); order=list(OPTS); random.shuffle(order)
json.dump({f'Palette {i+1}':k for i,k in enumerate(order)},open('key.json','w'),indent=1)
for i,k in enumerate(order): open(f'board{i+1}.html','w').write(board(i+1,k))
print(order)
