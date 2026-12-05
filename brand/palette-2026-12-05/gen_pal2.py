import json, random
from gen_pal import rc, uq, mark, L, CSS, VIO, INK
M={VIO:INK,'#F6F1FF':'#F3F1F7','#F1EEF8':'#F3F1F7'}
TEAL='#7ED6C8'
def chips(tap):
    C=[('African','#F28B4B'),('Ballet','#F7B3CF'),('Hip-hop','#8DB8FF'),('Tap',tap),('Tumbling','#A8DE9A'),('House','#C4A8FF'),('Creative','#FFB59A')]
    return ''.join(f'<span class="chip" style="background:{c}">{x}</span>' for x,c in C)
def steps(cols):
    T=[('1','Pick a class'),('2','Register online'),('3','Come dressed to dance')]
    return '<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin:0 26px 26px">'+''.join(
      f'<div style="background:{c};border-radius:24px;padding:22px"><span style="display:inline-flex;width:40px;height:40px;border-radius:50%;background:#1B1530;color:#fff;align-items:center;justify-content:center;font-weight:800">{n}</span><div style="font-size:24px;font-weight:800;margin-top:10px">{t}</div></div>' for (n,t),c in zip(T,cols))+'</div>'
V={
 'X':dict(cta=VIO,band=VIO,bandtxt='#fff',tap='#FFD24A',steps=['#FFD24A','#8DB8FF','#F28B4B'],tile='#F3F1F7',desc='ink logo, violet actions'),
 'Y':dict(cta=INK,band=INK,bandtxt='#fff',tap=TEAL,steps=['#F7B3CF','#8DB8FF','#FFB59A'],tile='#F3F1F7',desc='ink everywhere, gold only as light'),
 'Z':dict(cta=INK,band='#FFB59A',bandtxt=INK,tap=TEAL,steps=['#F7B3CF','#8DB8FF','#FFB59A'],tile='#FFE3D6',desc='ink + warm class colours, gold only as light'),
}
def board(n,k):
    o=V[k]; t=f'q{n}'
    big=rc(L['r2-stack-B'],M); hz=rc(L['r2-horiz-B'],M)
    icon=rc(mark('r2p-icon2'),M).replace('#F3F1F7',o['tile'])
    row=''.join(f'<div class="card">{uq(rc(mark(f),M),t+f)}</div>' for f in ['stencil-B','barre-B','gatea-B','gufaye-B'])
    bt='#fff' if o['band']!='#FFB59A' else INK
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="b">
<p class="t">Option {n}</p>
<div class="g"><div class="card big"><p class="k">Primary logo</p>{uq(big,t+'big')}</div>
<div class="card"><p class="k">Social icon</p><div class="icons"><div class="circ">{uq(icon,t+'ic')}</div></div>
<p class="k" style="margin-top:22px">Other logo candidates</p><div class="row" style="grid-template-columns:repeat(2,1fr)">{row}</div></div></div>
<div class="ui"><div class="nav">{uq(hz,t+'hz')}<div class="links"><span>Classes</span><span>Teachers</span><span>For parents</span><span>Recital</span><span class="btn" style="background:{o['cta']}">Find a class</span></div></div>
<div class="hero"><div><div class="h1">Every Saturday,<br>Harlem dances.</div><div class="chips">{chips(o['tap'])}</div>
<div style="margin-top:22px"><span class="btn" style="background:{o['cta']};font-size:18px;padding:16px 24px">Find a class for my child</span></div></div></div>
{steps(o['steps'])}
<div class="band" style="background:{o['band']};color:{o['bandtxt']}">Spring recital, June 2027<span class="btn" style="background:{'#fff' if o['band']!='#FFB59A' else INK};color:{o['cta'] if o['band']!='#FFB59A' else '#fff'}">Get tickets</span></div></div>
</div></body></html>'''
random.seed(7); order=list(V); random.shuffle(order)
json.dump({f'Option {i+1}':k+': '+V[k]['desc'] for i,k in enumerate(order)},open('key2.json','w'),indent=1)
for i,k in enumerate(order): open(f'opt{i+1}.html','w').write(board(i+1,k))
print(order)
