import sys, json
sys.path.insert(0,'/home/claude/brand/v6'); sys.path.insert(0,'/home/claude/brand/v5'); sys.path.insert(0,'/home/claude/brand/v3'); sys.path.insert(0,'/home/claude/brand/v2')
from posters6 import *
import gen3
from gen3 import inline, route
from gen4 import ROUTES as R4
OUT='/home/claude/brand/v3/review'
D=json.load(open('/home/claude/brand/v6/wave5_notes.json'))
K='#17161A'
ROUTES=[R4[0],
 dict(id='barre', n='10', name='At the Barre',
  line='The photo Ms. Faye shared of herself was taken at the barre. So the logo puts her there: two uprights, a wooden rail behind her at hip height, and her silhouette in front. The barre and its uprights make an H.',
  how='First read: <b>a dancer at the barre.</b> The blind reviewer got that on the first try, and the dancer fixes the “plumbing pipes” problem the barre had on its own. Second read: the H for Harlem. Third, for anyone who knows: it is literally her, at the barre where she trained.',
  marks=[(at_barre(WOOD,WOOD,A['ink']),A['paper'],'Look A'),(at_barre(WOOD,WOOD,A['paper']),A['ink'],'Look A, reverse'),(at_barre(B['yellow'],B['yellow'],B['violet']),B['paper'],'Look B'),(at_barre(B['yellow'],B['yellow'],B['paper']),B['violet'],'Look B, reverse')],
  lock=[LOCK6['barre']('A'),LOCK6['barre']('B')], small=lambda: at_barre(WOOD,WOOD,None,small=True),
  photos=[('fg-barre-wall','Wall sign, Look A'),('fg-barre-program','Recital program, Look B'),('fg-barre-tee','Chest print, Look A')][:2],
  posters=[p_barre('A'),p_barre('B')], becomes=D['barre']['becomes'], risks=D['barre']['risks']),
 dict(id='stage', n='11', name='Her Stage',
  line='She stands on a block that says HARLEM. The neighborhood is the stage, and she is the first one on it.',
  how='First read: <b>a dancer on a Harlem stage</b>, the simplest of the three. It works as a statue, a trophy or a nameplate. Its second read is the line “Harlem is a stage,” which turns every flyer into a casting call.',
  marks=[(her_stage(A['ink'],A['ink'],A['paper'],edge=A['red']),A['paper'],'Look A'),(her_stage(A['paper'],A['paper'],A['ink'],edge=A['red']),A['ink'],'Look A, reverse'),(her_stage(B['ink'],B['violet'],'#fff','B',edge=B['yellow']),B['paper'],'Look B'),(her_stage(B['violet'],B['violet'],'#fff','B',edge=B['yellow']),B['pink'],'Look B, on pink')],
  lock=[LOCK6['stage']('A'),LOCK6['stage']('B')], small=lambda: her_stage(A['ink'],A['ink'],A['paper'],small=True,edge=A['red']),
  photos=[('fg-stage-wall','Wall sign, Look A'),('fg-stage-tote','Tote, Look B')],
  posters=[p_stage('A'),p_stage('B')], becomes=D['stage']['becomes'], risks=D['stage']['risks']),
 dict(id='seal', n='12', name='The Seal',
  line='A medallion she won’t stay inside. Inside the circle she is knocked out in one colour; where her hand and foot break past the edge, she carries on in another.',
  how='First read: <b>a dancer breaking out of a circle</b>, a badge or seal. Second read: the promise to parents that their kid won’t be kept inside the lines. It makes the strongest Instagram avatar and merch mark of the three.',
  marks=[(seal(A['ink'],A['paper'],A['ink']),A['paper'],'Look A'),(seal(A['paper'],A['ink'],A['paper']),A['ink'],'Look A, reverse'),(seal(B['pink'],B['ink'],B['ink']),B['paper'],'Look B'),(seal(B['yellow'],B['violet'],B['violet']),B['paper'],'Look B, yellow (reads as Lakers colours)')],
  lock=[LOCK6['seal']('A'),LOCK6['seal']('B')], small=lambda: seal(A['ink'],A['paper'],A['ink']),
  photos=[('fg-seal-tee','Chest print, Look A'),('fg-seal-program','Recital program, Look B')],
  posters=[p_seal('A'),p_seal('B')], becomes=D['seal']['becomes'], risks=D['seal']['risks']),
]
def build():
    cover=''.join(f'<a class="cv" href="#{r["id"]}">{inline(wrap(r["marks"][0][0],r["marks"][0][1],None,8))}<span><b>{r["n"]}</b> {r["name"]}{" · the one to beat" if r.get("bench") else ""}</span></a>' for r in ROUTES)
    rt={'barre':at_barre(K,K,K),'stage':her_stage(K,K,'#fff'),'seal':seal(K,'#fff',K)}
    cells=[('Upright',''),('Turned 90°','rotate(90 50 50)'),('Upside down','rotate(180 50 50)'),('Mirrored','translate(100 0) scale(-1 1)')]
    rtrows=''.join(f'<tr><th>{r["n"]} · {r["name"]}</th><td><div class="rtrow">'+''.join(f'<figure>{inline(wrap(f"<g transform={chr(39)}{t}{chr(39)}>{rt[r[chr(105)+chr(100)]]}</g>","#fff",None,8))}<figcaption>{c}</figcaption></figure>' for c,t in cells)+'</div></td></tr>' for r in ROUTES if r['id'] in rt)
    cold=''.join(f'<tr><th>{c["route"]}</th><td>{c["gut"]}</td><td>{c["flag"]}</td><td>{c["fix"]}</td><td class="lvl {"high" if "high" in c["risk"].lower() and "→" not in c["risk"] else ("medium" if "medium" in c["risk"].lower() else c["risk"].split()[0].lower())}">{c["risk"]}</td></tr>' for c in D['cold'])
    gen3.SCORE[:]=D['score']
    score=gen3.score_table().replace('4 · Corner','10 · At the Barre').replace('5 · Stoop','11 · Her Stage').replace('6 · Marquee','12 · The Seal')
    proc=('<section class="band"><p class="kick">The silhouette</p><h2>From her photo to the mark</h2><p>'+D['proc']+'</p><div class="proc">'
          '<figure><img src="img/proc-1-photo.jpg" alt="Ms. Faye at the barre"><figcaption>1 · Her own barre photo</figcaption></figure>'
          '<figure><img src="img/proc-2-trace.jpg" alt="Traced"><figcaption>2 · Traced</figcaption></figure>'
          '<figure><img src="img/proc-3-final.jpg" alt="Refined"><figcaption>3 · Refined: head and hand redrawn, arm lifted 14°</figcaption></figure></div>'
          '<div class="dropped">'+inline(wrap(painted_gate(A['ink'],A['paper'],A['paper'],A['ink']),A['paper'],None,6))+D['dropped']+'</div></section>')
    html=open('/home/claude/brand/v6/shell5.html').read()
    html=(html.replace('{{COVER}}',cover).replace('{{ROUTES}}',proc+''.join(route(r) for r in ROUTES))
          .replace('{{SCORE}}',score+'<h3>Every route so far, ranked</h3>'+__import__('gen4').leaderboard.__globals__['leaderboard'].__call__() if False else score+'<h3>Every route so far, ranked</h3>'+leader())
          .replace('{{RTROWS}}',rtrows).replace('{{COLD}}',cold).replace('{{RETIRED}}',''))
    a=html.index('<section class="band rec"'); b=html.index('</section>',a)+10
    html=html[:a]+D['rec_html']+html[b:]
    html=html.replace('How the new three compare with Gates Up','How the three compare with Gates Up')
    html=html.replace('Gates Up passed this in wave 2.','Gates Up passed this in wave 2. This round had two passes: the first killed one design and changed two others.')
    open(f'{OUT}/index.html','w').write(html); print(len(html))
def leader():
    rows=''.join(f'<tr{" class=new" if r[4] else ""}><td class="rk">{i+1}</td><th>{r[0]}</th><td>{r[1]}</td><td class="num">{r[2]}</td><td>{r[3]}</td></tr>' for i,r in enumerate(D['leader']))
    return f'<div class="scroll"><table class="leader stack"><thead><tr><th>#</th><th>Route</th><th>Wave</th><th>Score</th><th>Verdict</th></tr></thead><tbody>{rows}</tbody></table></div>'
if __name__=='__main__': build()
