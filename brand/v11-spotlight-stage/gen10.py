import sys, json, os, re
sys.path[:0]=['/home/claude/brand/v10']
R='/home/claude/brand/rt/svg/'
L=json.load(open('/home/claude/brand/v11/lockups11.json'))
sys.path.insert(0,'/home/claude/brand/v10')
import importlib.util
_spec=importlib.util.spec_from_file_location('bl10','/home/claude/brand/v10/build_lockups.py'); _bl=importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_bl)
ST=_bl.OUT['stencil'][1]
SC=json.load(open('/home/claude/brand/v11/scores11.json'))
def inl(s): return s.replace('<svg ','<svg role="img" ',1)
def uq(s,tag):
    for i in sorted(set(re.findall(r'id="([^"]+)"',s)),key=len,reverse=True):
        s=s.replace(f'id="{i}"',f'id="{i}_{tag}"').replace(f'url(#{i})',f'url(#{i}_{tag})')
    return s
ic2=open(R+'r2p-icon.svg').read(); ic1=open(R+'r1p-icon.svg').read(); ic1b=open(R+'r1p-icon2.svg').read(); ic2b=open(R+'r2p-icon2.svg').read()
rows=''.join(f"<tr><td><b>{r['name']}</b></td><td>{r['p1']}</td><td>{r['p2']}</td><td class='sc'>{r['avg']:.2f}</td><td>{r['gap']}</td></tr>" for r in SC['rows'])
def route(title, kick, stA, stB, hz, icon, icon2, note, tag):
    return f'''<div class="route"><p class="kick">{kick}</p><h3 style="font-size:28px;margin-bottom:10px">{title}</h3>
<p class="kick" style="margin-top:10px">Full logo</p><div class="two"><div class="wm" style="background:#F5F3EE">{inl(uq(stA,tag+'a'))}</div><div class="wm" style="background:#fff">{inl(uq(stB,tag+'b'))}</div></div>
<p class="kick" style="margin-top:14px">Horizontal logo</p><div class="wm" style="background:#fff">{inl(uq(hz,tag+'h'))}</div>
<p class="kick" style="margin-top:14px">Square icon for socials</p>
<div class="soc"><div class="circ">{inl(uq(icon2,tag+'i1'))}</div><div class="sq">{inl(uq(icon,tag+'i2'))}</div>
<div class="act"><span>Actual size</span><span class="c40">{inl(uq(icon2,tag+'i3'))}</span><span class="h40">{inl(uq(stB,tag+'s'))}</span></div></div>
<p class="note" style="margin-top:10px">{note}</p></div>'''
sec=f'''<section class="band" id="wave10"><p class="kick">Your challenge: 2+ points above 6.89</p><h2>The spotlight stage</h2>
<p class="sub" style="font-size:17px">{SC['lede']}</p>
<style>.route{{background:var(--card);border-radius:8px;padding:clamp(16px,2.4vw,28px);margin-top:20px}}
.soc{{display:flex;flex-wrap:wrap;gap:20px;align-items:center}}.circ{{width:200px;height:200px}}.circ svg{{width:100%;height:100%;border-radius:50%;box-shadow:0 0 0 1px rgba(0,0,0,.06)}}.sq{{width:160px;height:160px}}.sq svg{{width:100%;height:100%;border-radius:12px;box-shadow:0 0 0 1px rgba(0,0,0,.08)}}
.act{{display:flex;gap:16px;align-items:center;background:#fff;border-radius:6px;padding:12px 16px;font-size:13px;color:#555}}.c40{{width:40px;height:40px;display:inline-block}}.c40 svg{{width:100%;height:100%;border-radius:50%}}.h40 svg{{height:44px;width:auto}}
.sc11{{width:100%;border-collapse:collapse;margin-top:14px;font-size:14px}}.sc11 th,.sc11 td{{text-align:left;padding:8px;border-bottom:1px solid var(--line)}}.sc11 .sc{{font-weight:800;font-size:18px}}
.two{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}}@media(max-width:760px){{.two{{grid-template-columns:minmax(0,1fr)}}}}</style>
<table class="sc11"><thead><tr><th>Design</th><th>Panel 1</th><th>Panel 2 (polished, with lockup + icon)</th><th>Average</th><th>vs current #1</th></tr></thead><tbody>{rows}</tbody></table>
<p class="note">{SC['method']}</p>
{route('Route 2 · The violet stage', SC['r2kick'], L['r2-stack-A'], L['r2-stack-B'], L['r2-horiz-B'], ic2, ic2b, SC['r2note'], 'w2')}
{route('Route 1 · The navy stage', SC['r1kick'], L['r1-stack-A'], L['r1-stack-B'], L['r1-horiz-B'], ic1, ic1b, SC['r1note'], 'w1')}
{route('The Stencil · still in contention', SC['stkick'], ST['primary-A'], ST['primary-B'], ST['horizontal-B'], open(R+'stencil-icon.svg').read(), open(R+'stencil-icon.svg').read(), SC['stnote'], 'wst')}
<div class="card" style="margin-top:20px"><p>{SC['verdict']}</p></div>
</section>
'''
open('/home/claude/brand/v11/wave10_section.html','w').write(sec)
print('ok')
