"""Wave 4 review page (republishes the 'HDW logo v2' artifact). Earlier rounds kept as wave3.html / wave2.html."""
import sys, json
sys.path.insert(0, '/home/claude/brand/v5'); sys.path.insert(0, '/home/claude/brand/v3'); sys.path.insert(0, '/home/claude/brand/v2')
from posters4 import *
import gen3
from gen3 import inline, tiles, photos, posters, sizes, route
from posters import r1

OUT = '/home/claude/brand/v3/review'
D = json.load(open('/home/claude/brand/v5/wave4_notes.json'))
K = '#17161A'

ROUTES = [
 dict(id='gates', n='1', name='Gates Up', bench=True, line=gen3.ROUTES[0]['line'], how=gen3.ROUTES[0]['how'],
      marks=gen3.ROUTES[0]['marks'], photos=gen3.ROUTES[0]['photos'], posters=[r1('A'), r1('B')]),
 dict(id='barre', n='7', name='The Barre',
  line='Every dancer’s first lesson happens at the barre, holding the rail with one hand. In a school that rents a high-school floor on Saturdays, the barre is a portable stand: two uprights, a rail and little feet. Seen head-on, that is an H.',
  how='First read: an H, or a ballet barre to anyone who has been inside a studio. Second read: <b>Harlem’s H is the barre</b>, the first thing every dancer holds and the support they build everything on. It is the most direct sibling of Gates Up.',
  marks=[(barre(A['ink'], A['red']), A['paper'], 'Look A'), (barre(A['paper'], A['red']), A['ink'], 'Look A, reverse'),
         (barre(B['violet'], B['yellow'], B['ink']), B['paper'], 'Look B'), (barre(B['paper'], B['yellow'], B['pink']), B['violet'], 'Look B, reverse')],
  lock=[LOCK4['barre']('A'), LOCK4['barre']('B')], small=lambda: barre(A['ink'], A['red'], small=True),
  photos=[('barre-wall', 'Wall sign, Look A'), ('barre-tee', 'Chest print, Look A')],
  posters=[p_barre('A'), p_barre('B')], becomes=D['barre']['becomes'], risks=D['barre']['risks']),
 dict(id='truss', n='8', name='The Truss',
  line='Ms. Faye built her first school by hand, inside a warehouse. The bones of every warehouse roof are steel trusses, and the most common kind (a Warren truss) is a zigzag between two beams. Inside that zigzag sits a W, for Warehouse.',
  how='First read: a bold W on a beam. Second read: <b>the structure that holds the roof up</b>. It is the most literal version of “built from the floor up,” the line already on the Our Story page. The red or yellow bar underneath is the floor where the class happens.',
  marks=[(truss(A['ink'], accent=A['red']), A['paper'], 'Look A'), (truss(A['paper'], accent=A['red']), A['ink'], 'Look A, reverse'),
         (truss(B['violet'], accent=B['yellow']), B['paper'], 'Look B'), (truss(B['yellow'], accent=B['pink']), B['violet'], 'Look B, reverse')],
  lock=[LOCK4['truss']('A'), LOCK4['truss']('B')], small=lambda: truss(A['ink'], small=True),
  photos=[('truss-tote', 'Tote, Look A'), ('truss-tee', 'Chest print, Look A')],
  posters=[p_truss('A'), p_truss('B')], becomes=D['truss']['becomes'], risks=D['truss']['risks']),
 dict(id='lights', n='9', name='Lights On',
  line='HDW lives on the 4th floor. From the street on a dark evening, a Harlem walk-up is a grid of windows, some lit and some not. In this one, the lit windows spell an H, and the crossbar is the 4th floor.',
  how='First read: a Harlem building with its lights on, which is warm and familiar. Second read: <b>the H</b>, and then, for anyone who knows, the 4th floor. It carries the strongest line of the three: “The lights are on in Harlem.”',
  marks=[(lights_on(A['ink'], A['paper'], '#262626', A['red']), A['paper'], 'Look A'), (lights_on(A['red'], A['paper'], '#a71f23', A['ink']), A['ink'], 'Look A, red facade'),
         (lights_on(B['violet'], B['yellow'], '#3f2b8a', B['ink']), B['paper'], 'Look B'), (lights_on(B['ink'], B['yellow'], '#2c2547', B['pink']), B['pink'], 'Look B, on pink')],
  lock=[LOCK4['lights']('A'), LOCK4['lights']('B')], small=lambda: lights_on(A['ink'], A['paper'], '#262626', A['red'], small=True),
  photos=[('lights-program', 'Recital program, Look B'), ('lights-tote', 'Tote, Look B')],
  posters=[p_lights('A'), p_lights('B')], becomes=D['lights']['becomes'], risks=D['lights']['risks']),
]

def leaderboard():
    rows = ''.join(f'<tr{" class=new" if r[4] else ""}><td class="rk">{i+1}</td><th>{r[0]}</th><td>{r[1]}</td><td class="num">{r[2]}</td><td>{r[3]}</td></tr>' for i, r in enumerate(D['leader']))
    return f'<div class="scroll"><table class="leader stack"><thead><tr><th>#</th><th>Route</th><th>Wave</th><th>Score</th><th>Verdict</th></tr></thead><tbody>{rows}</tbody></table></div>'

def build():
    cover = ''.join(f'<a class="cv" href="#{r["id"]}">{inline(wrap(r["marks"][0][0], r["marks"][0][1], None, 8))}<span><b>{r["n"]}</b> {r["name"]}{" · the one to beat" if r.get("bench") else ""}</span></a>' for r in ROUTES)
    rt = {'barre': barre(K, K), 'truss': truss(K), 'lights': lights_on(K, '#fff', K)}
    cells = [('Upright', ''), ('Turned 90°', 'rotate(90 50 50)'), ('Upside down', 'rotate(180 50 50)'), ('Mirrored', 'translate(100 0) scale(-1 1)')]
    rtrows = ''.join(f'<tr><th>{r["n"]} · {r["name"]}</th><td><div class="rtrow">' + ''.join(f'<figure>{inline(wrap(f"<g transform={chr(39)}{t}{chr(39)}>{rt[r[chr(105)+chr(100)]]}</g>", "#fff", None, 8))}<figcaption>{c}</figcaption></figure>' for c, t in cells) + '</div></td></tr>' for r in ROUTES if r['id'] in rt)
    cold = ''.join(f'<tr><th>{c["route"]}</th><td>{c["gut"]}</td><td>{c["flag"]}</td><td>{c["fix"]}</td><td class="lvl {"medium" if "medium" in c["risk"].lower() else c["risk"].split()[0].lower()}">{c["risk"]}</td></tr>' for c in D['cold'])
    gen3.SCORE[:] = D['score']
    html = open('/home/claude/brand/v5/shell4.html').read()
    score = gen3.score_table().replace('4 · Corner', '7 · Barre').replace('5 · Stoop', '8 · Truss').replace('6 · Marquee', '9 · Lights On')
    html = (html.replace('{{COVER}}', cover).replace('{{ROUTES}}', ''.join(route(r) for r in ROUTES))
                .replace('{{SCORE}}', score + '<h3>Every route so far, ranked</h3>' + leaderboard())
                .replace('{{RTROWS}}', rtrows).replace('{{COLD}}', cold).replace('{{RETIRED}}', ''))
    a = html.index('<section class="band rec"'); b = html.index('</section>', a) + 10
    html = html[:a] + D['rec_html'] + html[b:]
    html = html.replace('How the four compare', 'How the new three compare with Gates Up')
    html = html.replace('Gates Up passed this in wave 2.', 'Gates Up passed this in wave 2.')
    html = html.replace('</style>\n</head>', '.leader .rk{font-weight:800;width:2em}.leader .num{font-weight:800;white-space:nowrap}.leader tr.new th::after{content:" new";font-size:12px;color:var(--ok);font-weight:700}\n</style>\n</head>')
    open(f'{OUT}/index.html', 'w').write(html); print(len(html))

if __name__ == '__main__':
    build()
