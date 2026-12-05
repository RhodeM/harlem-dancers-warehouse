"""Builds the Rhoden-only logo v2 review page: /home/claude/brand/v2/review/index.html"""
import sys, os, base64, json
sys.path.insert(0, '/home/claude/brand/v2')
from posters import *

OUT = '/home/claude/brand/v2/review'; os.makedirs(OUT, exist_ok=True)
COLD = json.load(open('/home/claude/brand/v2/coldreads.json'))

def inline(s, cls=''):
    return s.replace('<svg ', f'<svg class="{cls}" role="img" ', 1)

def m(frag, bg=None, pad=8, label=''):
    return inline(wrap(frag, bg, None, pad), 'mk') + (f'<span>{label}</span>' if label else '')

def b64png(path):
    return 'data:image/png;base64,' + base64.b64encode(open(path, 'rb').read()).decode()

ROUTES = [
  dict(id='gates', n='1', name='Gates Up', truth='Place',
   line='Every morning in Harlem starts the same way: a metal gate rolls up and a business opens for the day. On Saturdays at 9:30, ours opens for Harlem’s kids.',
   how='The mark is the gate itself, half raised and seen head-on. The two side tracks and the bar you lift form an H for Harlem. The slats fill the top half; light fills the bottom.',
   marks=[(gate_h(A['ink'], A['red'], A['paper'], A['paper']), A['paper'], 'Look A'),
          (gate_h(A['red'], A['paper'], A['paper'], A['ink']), A['ink'], 'Look A, painted gate'),
          (gate_h(B['ink'], B['yellow'], B['paper'], B['violet']), B['paper'], 'Look B'),
          (gate_h(B['ink'], B['yellow'], B['pink'], B['violet']), B['pink'], 'Look B, on pink')],
   small=lambda: gate_h_small(A['ink'], A['red'], A['paper']),
   avatar=(gate_h(A['red'], A['paper'], A['paper'], A['ink']), A['ink']),
   lock=[horizontal(gate_h(A['ink'], A['red'], A['paper'], A['paper']), 'A', A['ink'], bg=A['paper']),
         horizontal(gate_h(B['ink'], B['yellow'], B['paper'], B['violet']), 'B', B['ink'], bg=B['paper'])],
   posters=[r1('A'), r1('B')],
   becomes=['<b>Website:</b> on first load the gate rolls up over the hero photo, in under a second, and only once per visit.',
            '<b>Recital:</b> the curtain call is “Gates up.” The backdrop is a painted Harlem gate that rises.',
            '<b>Lines:</b> “Gates up, Harlem.” “Every gate in Harlem goes up for something. Ours goes up for your kid.”'],
   risks=['Outside New York, the shape can read as a garage door or window blinds. Inside Harlem it reads as the gate it is.',
          'With no light in the lower half, the bare shape reads as an arch, “pi”, or a pair of shorts. Rotated, it looks like a floppy-disk Save icon or a cage. A light-on-dark version also looks like a floppy disk. <b>Rules:</b> the light is always filled, the gate is always the darker shape, and the mark is never rotated.',
          'The cold read’s biggest note was that it feels like a generic UI icon. That is a craft problem we can fix, but it is real.']),
  dict(id='and', n='2', name='The And', truth='Craft',
   line='Every dance class in the world starts with the same count: five, six, seven, eight, <i>and</i>. The “and” is the breath where a kid decides to go. It is also the whole proposition: Harlem <i>and</i> dance, shy <i>and</i> center stage, homework <i>and</i> pliés.',
   how='The mark is a custom ampersand drawn as one continuous line, the path of the count. Look A cuts it condensed and square-ended to sit with Big Shoulders. Look B cuts it round and open.',
   marks=[(amp(A['ink'], 13, 'butt', 0.84), A['paper'], 'Look A'),
          (amp(A['paper'], 13, 'butt', 0.84), A['red'], 'Look A, on red'),
          (amp(B['violet'], 14), B['paper'], 'Look B'),
          (amp(B['yellow'], 14), B['violet'], 'Look B, reverse')],
   small=lambda: amp(A['ink'], 16, 'butt', 0.9),
   avatar=(amp(A['paper'], 13, 'butt', 0.84), A['red']),
   lock=[horizontal(amp(A['red'], 13, 'butt', 0.84), 'A', A['ink'], gap=6, bg=A['paper']),
         horizontal(amp(B['violet'], 14), 'B', B['ink'], gap=8, bg=B['paper'])],
   posters=[r2('A'), r2('B')],
   becomes=['<b>Campaign:</b> the strongest of the three. Every line is “this & that”: “Shy & center stage.” “Homework & pliés.” “Harlem & the world.”',
            '<b>Website:</b> section titles are pairs, and the class finder becomes “Your kid & …”.',
            '<b>Recital:</b> the program opens on the count: “5, 6, 7, 8, &”.'],
   risks=['<b>The least ownable mark.</b> Many brands use an ampersand. Here the idea lives in the words, not the shape.',
          'It is the weakest at 16 px. It needs its own heavier favicon cut, and the counters close up if it is drawn too bold.',
          'When rotated, the cold read saw an awareness ribbon or a pretzel. Upright it reads as a plain ampersand. Low risk.']),
  dict(id='floor', n='3', name='Floor Up', truth='Belonging',
   line='Before every show, the teacher kneels on the floor and lays down tape: one piece for every kid, so each of them knows exactly where they belong. For a Harlem kid, a spot that is held for you every Saturday is the whole point.',
   how='The mark is an H laid in spike tape: two strips and a crossbar, put down by hand, slightly off-true. It is H for Harlem, and the first mark on an empty floor, which is how Ms. Faye has started all three of her schools.',
   marks=[(mark_h(A['paper'], A['paper'], A['red']), A['ink'], 'Look A, on a black floor'),
          (mark_h(A['ink'], A['ink'], A['red']), A['paper'], 'Look A, light'),
          (mark_h(B['yellow'], B['pink'], B['green']), B['ink'], 'Look B'),
          (mark_h(B['yellow'], B['pink'], B['paper']), B['violet'], 'Look B, on violet')],
   small=lambda: f'<rect x="-2" y="-2" width="104" height="104" fill="{A["ink"]}"/>' + mark_h(A['paper'], A['paper'], A['red']),
   avatar=(mark_h(A['paper'], A['paper'], A['red']), A['ink']),
   lock=[horizontal(mark_h(A['paper'], A['paper'], A['red']), 'A', A['paper'], bg=A['ink']),
         horizontal(mark_h(B['yellow'], B['pink'], B['green']), 'B', B['paper'], bg=B['ink'])],
   extra=[tape_label('THE HARLEM DANCER’S WAREHOUSE', BS, 30, A['red'], A['paper'], tracking=12),
          tape_label('The Harlem Dancer’s Warehouse', BR, 30, B['yellow'], B['ink'], tracking=-10)],
   posters=[r3('A'), r3('B')],
   becomes=['<b>A ritual:</b> after the recital, each dancer takes home their strip of tape as a keepsake. HDW never posts children’s names; what families do with it is their call.',
            '<b>Website:</b> section labels are strips of tape. The “Tell a family” button says “Save them a spot.” The story page already opens with “Built from the floor up.”',
            '<b>Lines:</b> “Built from the floor up.” “Save them a spot.” “Every Saturday, a spot on this floor is saved for every dancer.”'],
   risks=['<b>The first cold read flagged it as medium risk.</b> The torn tape edges read as duct tape, which brings restraint and taped-mouth imagery. That is unacceptable next to children. <b>Fix:</b> clean, scissor-cut strips in bright colours. The torn version is dead.',
          'A bold H is the hospital and helipad symbol. <b>Rule:</b> never a white H on blue or red, and always keep the layered, off-true strips.',
          'The second cold read caught the original line, “Find your mark. There’s a spot with your kid’s name on it.” Next to children, “mark” can mean a target, and “with your name on it” is the bullet idiom. <b>Both lines are dead.</b> Red marks scattered on black read as a crime scene, and cream ones as lines of cocaine. Look A now keeps the floor bare. Look B’s coloured strips read as confetti, but never as “+” or T shapes.']),
]

# ------------------------------------------------------------------ red-team evidence (small multiples)
def rt_row(frag_ink):
    K = '#17161A'
    cells = [('Upright', ''), ('Turned 90°', 'rotate(90 50 50)'), ('Upside down', 'rotate(180 50 50)'), ('Mirrored', 'translate(100 0) scale(-1 1)')]
    out = ''.join(f'<figure>{inline(wrap(f"<g transform=\'{t}\'>{frag_ink}</g>", "#fff", None, 8), "rt")}<figcaption>{c}</figcaption></figure>' for c, t in cells)
    return out

K = '#17161A'
RT = {'gates': gate_h(K, '#fff', '#fff', K), 'and': amp(K, 13, 'butt', 0.84), 'floor': mark_h(K, K, K)}

def size_row(r):
    sm = r['small']()
    tab = f'''<div class="tab"><span class="fav">{inline(wrap(sm, None, None, 2), 'f16')}</span>The Harlem Dancer’s Warehouse</div>'''
    sizes = ''.join(f'<figure><div class="px" style="width:{s}px;height:{s}px">{inline(wrap(sm, None, None, 2))}</div><figcaption>{s} px</figcaption></figure>' for s in (16, 24, 32, 48))
    av_frag, av_bg = r['avatar']
    avatar = f'<figure><div class="av" style="background:{av_bg}">{inline(wrap(av_frag, None, None, 14))}</div><figcaption>Instagram avatar</figcaption></figure>'
    return f'<div class="sizes">{tab}{sizes}{avatar}</div>'

def route_html(r):
    marks = ''.join(f'<figure class="tile">{inline(wrap(fr, bg, None, 10))}<figcaption>{lab}</figcaption></figure>' for fr, bg, lab in r['marks'])
    locks = ''.join(f'<div class="lock">{inline(s)}</div>' for s in r['lock'])
    extra = ''.join(f'<div class="lock lab">{inline(s)}</div>' for s in r.get('extra', []))
    posters = ''.join(f'<div class="poster">{inline(s)}</div>' for s in r['posters'])
    becomes = ''.join(f'<li>{b}</li>' for b in r['becomes'])
    risks = ''.join(f'<li>{b}</li>' for b in r['risks'])
    return f'''
<section class="band route" id="{r['id']}">
  <header class="rh"><p class="kick">Route {r['n']} · {r['truth']} truth</p><h2>{r['name']}</h2></header>
  <div class="two"><p class="lede">{r['line']}</p><p>{r['how']}</p></div>
  <div class="tiles">{marks}</div>
  <h3>Lockups, both looks</h3><div class="locks">{locks}{extra}</div>
  <h3>Small sizes and in use</h3>{size_row(r)}
  <h3>Does it start a campaign?</h3><div class="posters">{posters}</div>
  <div class="two lists"><div><h4>What it becomes</h4><ul>{becomes}</ul></div><div class="risk"><h4>What the red-team found</h4><ul>{risks}</ul></div></div>
</section>'''

def build():
    cover = ''.join(f'<a class="cv" href="#{r["id"]}">{inline(wrap(fr, bg, None, 10))}<span><b>{r["n"]}</b> {r["name"]}</span></a>'
                    for r, (fr, bg, _) in zip(ROUTES, [ROUTES[0]['marks'][0], ROUTES[1]['marks'][1], ROUTES[2]['marks'][0]]))
    rt_rows = ''.join(f'<tr><th>{r["n"]} · {r["name"]}</th><td><div class="rtrow">{rt_row(RT[r["id"]])}</div></td></tr>' for r in ROUTES)
    cold = ''.join(f'<tr><th>{c["route"]}</th><td>{c["round"]}</td><td>{c["gut"]}</td><td>{c["flag"]}</td><td>{c["fix"]}</td><td class="lvl {c["risk"].split()[0].lower()}">{c["risk"]}</td></tr>' for c in COLD)
    routes = ''.join(route_html(r) for r in ROUTES)
    html = open('/home/claude/brand/v2/page_shell.html').read()
    html = html.replace('{{COVER}}', cover).replace('{{ROUTES}}', routes).replace('{{RTROWS}}', rt_rows).replace('{{COLD}}', cold)
    open(f'{OUT}/index.html', 'w').write(html)
    print(len(html))

if __name__ == '__main__':
    build()
