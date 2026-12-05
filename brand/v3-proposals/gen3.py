"""Builds the Rhoden-only review page for logo wave 3: /home/claude/brand/v3/review/index.html"""
import sys, os, json, base64
sys.path.insert(0, '/home/claude/brand/v3'); sys.path.insert(0, '/home/claude/brand/v2')
from posters3 import *
from marks import mark_h, amp
sys.path.insert(0, '/home/claude/brand/v4')
from gate_dancer import gate_dancer
DANCER = json.load(open('/home/claude/brand/v4/dancer_notes.json'))

OUT = '/home/claude/brand/v3/review'
COLD = json.load(open('/home/claude/brand/v3/coldreads3.json'))
K = '#17161A'

def inline(s, cls=''):
    return s.replace('<svg ', f'<svg class="{cls}" role="img" ', 1)

def b64(p): return 'data:image/png;base64,' + base64.b64encode(open(p, 'rb').read()).decode()

ROUTES = [
 dict(id='gates', n='1', name='Gates Up', bench=True,
  line='Every morning in Harlem starts the same way: a metal gate rolls up and a business opens for the day. On Saturdays at 9:30, ours opens for Harlem’s kids.',
  how='Its second read: the side tracks and the bar you lift form an H.',
  marks=[(gate_h(A['ink'], A['red'], A['paper'], A['paper']), A['paper'], 'Look A'),
         (gate_h(A['red'], A['paper'], A['paper'], A['ink']), A['ink'], 'Look A, painted gate'),
         (gate_h(B['ink'], B['yellow'], B['paper'], B['violet']), B['paper'], 'Look B'),
         (gate_h(B['ink'], B['yellow'], B['pink'], B['violet']), B['pink'], 'Look B, on pink')],
  photos=[('gates-tee', 'Chest print, Look A'), ('gates-program', 'Recital program, Look B')],
  posters=[r1('A'), r1('B')]),
 dict(id='corner', n='4', name='The Corner',
  line='HDW already says it on its own materials: “Where Harlem meets dance.” In New York, the place where two things meet has a sign on a pole. So the logo is a corner: HARLEM on one blade, DANCE on the other.',
  how='First read: a New York street sign, which everyone in the city knows. Second read: two streets meeting is the school’s promise, and a sign on a corner tells you which way to go, so it points to a path. It also gives the “&” idea you liked a form people will actually get. Every pairing becomes a corner: <b>Shy St & Center Stage.</b>',
  marks=[(corner(A['ink'], A['paper'], A['ink'], A['red']), A['paper'], 'Look A'),
         (corner(A['paper'], A['ink'], A['paper'], A['red']), A['ink'], 'Look A, reverse'),
         (corner(B['violet'], '#fff', B['ink'], B['yellow']), B['paper'], 'Look B'),
         (corner('#00704A', '#fff', '#3b3b3b'), '#fff', 'Real street-sign green (option)')],
  lock=[LOCK['corner']('A'), LOCK['corner']('B')],
  small=lambda: corner(A['ink'], A['paper'], A['ink'], A['red'], small=True),
  photos=[('corner-wall', 'Painted wall sign, Look A'), ('corner-tee', 'Chest print, Look A')],
  posters=[r4('A'), r4('B')],
  becomes=['<b>A headline system with no limit:</b> SHY ST & CENTER STAGE, HOMEWORK & PLIÉS, EDGECOMBE & BROADWAY. Each pair is a corner. It’s the “&” idea made literal, so nobody misses it.',
           '<b>Website:</b> the navigation is street signs, so “Classes,” “Recital” and “Give” sit on blades.',
           '<b>Merch that sells itself:</b> a HARLEM / DANCE street-sign tee is the shirt every parent and alum would wear.'],
  risks=['New York street-sign merch is a souvenir-shop cliché. What makes it ours is the words, so the blades must never say anything generic.',
         'It is the weakest of the four at 16 px and needs its own favicon cut (the blades only, bolder).',
         'It must never be green on white in a way that copies official city signage on anything that could be mistaken for a real sign.']),
 dict(id='stoop', n='5', name='The Stoop',
  line='Before there was a studio, there was a stoop. Ms. Faye started at 12 by teaching the kids on her block. Every Harlem kid’s first stage is the front steps of a brownstone.',
  how='First read: brownstone steps with the iron railing and its curl, rising to a lit door. Second read: <b>steps</b>, as in dance steps, first steps, and steps up in life, which is exactly what the school is. It is the warmest of the four, and the only one that shows the destination: a door at the top that is open and lit.',
  marks=[(stoop(A['ink'], A['ink'], A['red']), A['paper'], 'Look A'),
         (stoop(A['paper'], A['paper'], A['red']), A['ink'], 'Look A, reverse'),
         (stoop(B['violet'], B['ink'], B['yellow']), B['paper'], 'Look B'),
         (stoop(B['paper'], B['pink'], B['yellow']), B['violet'], 'Look B, reverse')],
  lock=[LOCK['stoop']('A'), LOCK['stoop']('B')],
  small=lambda: stoop(A['ink'], A['ink'], A['red'], small=True),
  photos=[('stoop-tote', 'Tote, Look A'), ('stoop-program', 'Recital program, Look B')],
  posters=[r5('A'), r5('B')],
  becomes=['<b>Lines:</b> “Harlem’s first stage was a stoop.” “First steps.” “From the stoop to the stage.” For the youngest classes, “first steps” is literally true.',
           '<b>Recital:</b> the set is a brownstone stoop. Every class takes its bow on the steps.',
           '<b>Website:</b> the steps become the enrollment path, with four steps from “find a class” to “first Saturday.”'],
  risks=['It reads as stairs before it reads as a stoop. The railing curl is what makes it Harlem, so it must never be drawn without it at large sizes.',
         'A stairs symbol on its own is common (wayfinding signs). The lit door and the curl are what make it ownable.',
         'Under 24 px the railing thins out. The small cut drops the pickets, which the test below shows still reads.']),
 dict(id='marquee', n='6', name='The Marquee',
  line='Harlem has two great sign traditions: the theater marquee and the church letterboard out front. Both are signs a person changes by hand, one letter at a time, to tell the neighborhood what is happening this week.',
  how='First read: a lit marquee that says HDW. Second read: <b>the logo can say anything.</b> The website’s top banner is a letterboard Ms. Faye changes from her phone (it connects to the admin portal): NOW ENROLLING, BORN TO DANCE, RECITAL TICKETS ON SALE.',
  marks=[(marquee(A['ink'], A['paper'], A['ink'], A['red']), A['paper'], 'Look A'),
         (marquee(A['red'], A['paper'], A['ink'], A['paper']), A['ink'], 'Look A, red frame'),
         (marquee(B['violet'], '#fff', B['ink'], B['yellow']), B['paper'], 'Look B'),
         (marquee(B['ink'], B['yellow'], B['ink'], B['pink']), B['violet'], 'Look B, reverse')],
  lock=[LOCK['marquee']('A'), LOCK['marquee']('B')],
  small=lambda: marquee(A['ink'], A['paper'], A['ink'], A['red'], small=True),
  photos=[('marquee-wall', 'Wall sign, Look A'), ('marquee-tote', 'Tote, Look B')],
  posters=[r6('A'), r6('B')],
  becomes=['<b>A living identity:</b> a new message each week across the site, Instagram and the posters, all from one admin field.',
           '<b>Recital:</b> a real marquee at the venue door with the show’s title.',
           '<b>Lowest design cost:</b> anyone can make a correct poster, because it is just words on the board.'],
  risks=['The mark itself says “HDW,” and almost nobody knows those initials yet. The idea lives in the system, not the symbol.',
         'Every message is public copy, so each one needs the copy red-team rule. Admin sends a preview before it goes live.',
         'A marquee with lights is close to Apollo territory. It must never use a vertical blade sign or red-and-white Apollo styling.']),
]

def tiles(r): return ''.join(f'<figure class="tile">{inline(wrap(fr, bg, None, 8))}<figcaption>{lab}</figcaption></figure>' for fr, bg, lab in r['marks'])
def photos(r): return ''.join(f'<figure class="ph"><img src="img/{p}.jpg" alt="{cap}"><figcaption>{cap}</figcaption></figure>' for p, cap in r['photos'])
def posters(r): return ''.join(f'<div class="poster">{inline(s)}</div>' for s in r['posters'])

def sizes(r):
    sm = r['small']()
    row = ''.join(f'<figure><div class="px" style="width:{s}px;height:{s}px;background:{A["paper"]}">{inline(wrap(sm, None, None, 3))}</div><figcaption>{s} px</figcaption></figure>' for s in (16, 24, 32, 48))
    tab = f'<div class="tab"><span class="fav">{inline(wrap(sm, A["paper"], None, 3))}</span>The Harlem Dancer’s Warehouse</div>'
    return f'<div class="sizes">{tab}{row}</div>'

def route(r):
    if r.get('bench'):
        return f'''<section class="band route bench" id="{r['id']}"><header class="rh"><p class="kick">The one to beat · your pick from wave 2</p><h2>1 · {r['name']}</h2></header>
<div class="two"><p class="lede">{r['line']}</p><p>{r['how']} It is shown here in the same real-world settings so you can compare fairly.</p></div>
<div class="tiles">{tiles(r)}</div><div class="photos">{photos(r)}</div></section>'''
    return f'''<section class="band route" id="{r['id']}">
<header class="rh"><p class="kick">New route {r['n']}</p><h2>{r['n']} · {r['name']}</h2></header>
<div class="two"><p class="lede">{r['line']}</p><p>{r['how']}</p></div>
<div class="tiles">{tiles(r)}</div>
<h3>In the real world</h3><div class="photos">{photos(r)}</div>
<h3>Lockups, both looks</h3><div class="locks">{''.join(f'<div class="lock">{inline(s)}</div>' for s in r['lock'])}</div>
<h3>Small sizes</h3>{sizes(r)}
<h3>Does it start a campaign?</h3><div class="posters">{posters(r)}</div>
<div class="two lists"><div><h4>What it becomes</h4><ul>{''.join(f'<li>{b}</li>' for b in r['becomes'])}</ul></div>
<div class="risk"><h4>Honest weaknesses</h4><ul>{''.join(f'<li>{b}</li>' for b in r['risks'])}</ul></div></div></section>'''

SCORE = [  # criterion, gates, corner, stoop, marquee  (3 = strong, 2 = good, 1 = weak)
 ('Instant first read (any parent, any age)', 2, 3, 3, 2),
 ('A second read that rewards a second look', 3, 3, 3, 2),
 ('Could only be a Harlem school', 3, 2, 3, 2),
 ('Ownable as a symbol', 3, 2, 2, 1),
 ('Works at 16 px', 3, 1, 3, 1),
 ('Starts a campaign', 2, 3, 2, 3),
 ('Warmth for parents (Look B appeal)', 2, 2, 3, 2),
 ('Safeguarding (red-team result)', 3, 3, 3, 3),
]
def score_table():
    dot = lambda v: f'<span class="sc s{v}">{"●"*v}{"○"*(3-v)}</span>'
    rows = ''.join(f'<tr><th>{c}</th>' + ''.join(f'<td>{dot(v)}</td>' for v in vals) + '</tr>' for c, *vals in SCORE)
    tot = [sum(r[i] for r in SCORE) for i in range(1, 5)]
    rows += '<tr class="tot"><th>Total (out of 24)</th>' + ''.join(f'<td>{t}</td>' for t in tot) + '</tr>'
    return f'<div class="scroll"><table class="score"><thead><tr><th></th><th>1 · Gates Up</th><th>4 · Corner</th><th>5 · Stoop</th><th>6 · Marquee</th></tr></thead><tbody>{rows}</tbody></table></div>'

def dancer_section():
    D = DANCER
    tiles_ = ''.join(f'<figure class="tile">{inline(wrap(fr, bg, None, 8))}<figcaption>{lab}</figcaption></figure>' for fr, bg, lab in [
        (gate_dancer(A['ink'], A['paper'], A['paper'], A['red'], A['ink'], 'faye'), A['paper'], 'Ms. Faye, Look A'),
        (gate_dancer(B['ink'], B['paper'], B['pink'], B['violet'], B['ink'], 'faye'), B['pink'], 'Ms. Faye, Look B (cream light)'),
        (gate_dancer(A['ink'], A['paper'], A['paper'], A['red'], A['ink'], 'girl'), A['paper'], 'Student, Look A'),
        (gate_dancer(B['ink'], B['paper'], B['pink'], B['violet'], B['ink'], 'girl'), B['pink'], 'Student, Look B (cream light)')])
    ph = ''.join(f'<figure class="ph"><img src="img/{p}.jpg" alt="{c}"><figcaption>{c}</figcaption></figure>' for p, c in [
        ('gd-faye-wall', 'Wall sign, Ms. Faye, Look A'), ('gd-girl-program', 'Recital program, student, Look B'),
        ('gd-faye-tee', 'Chest print, Ms. Faye, Look A'), ('gd-girl-tote', 'Tote, student, Look A')])
    src = ''.join(f'<figure class="src"><img src="img/{p}" alt="{c}"><figcaption>{c}</figcaption></figure>' for p, c in [
        ('src-faye.jpg', 'Source 1: Ms. Faye at the barre (her own photo)'), ('src-girl.jpg', 'Source 2: the dancer from our enrollment poster')])
    notes = ''.join(f'<li>{n}</li>' for n in D['notes'])
    return f'''<section class="band route dancer" id="dancer"><header class="rh"><p class="kick">New · your request</p><h2>Gates Up, with a dancer in the doorway</h2></header>
<div class="two"><p class="lede">{D['lede']}</p><p>{D['how']}</p></div>
<div class="srcs">{src}</div>
<div class="tiles">{tiles_}</div>
<h3>In the real world</h3><div class="photos">{ph}</div>
<div class="two lists"><div><h4>What I’d do</h4><ul>{''.join(f'<li>{n}</li>' for n in D['do'])}</ul></div><div class="risk"><h4>What the red-team found</h4><ul>{notes}</ul></div></div></section>'''

def build():
    cover = ''.join(f'<a class="cv" href="#{r["id"]}">{inline(wrap(r["marks"][0][0], r["marks"][0][1], None, 8))}<span><b>{r["n"]}</b> {r["name"]}{" · the one to beat" if r.get("bench") else ""}</span></a>' for r in ROUTES)
    rt = {'corner': corner(K, '#fff', K), 'stoop': stoop(K, K, '#9a9a9a'), 'marquee': marquee(K, '#fff', K, K)}
    cells = [('Upright', ''), ('Turned 90°', 'rotate(90 50 50)'), ('Upside down', 'rotate(180 50 50)'), ('Mirrored', 'translate(100 0) scale(-1 1)')]
    rtrows = ''.join(f'<tr><th>{r["n"]} · {r["name"]}</th><td><div class="rtrow">' + ''.join(f'<figure>{inline(wrap(chr(10).join([f"<g transform={chr(39)}{t}{chr(39)}>{rt[r["id"]]}</g>"]), "#fff", None, 8))}<figcaption>{c}</figcaption></figure>' for c, t in cells) + '</div></td></tr>' for r in ROUTES if r['id'] in rt)
    cold = ''.join(f'<tr><th>{c["route"]}</th><td>{c["gut"]}</td><td>{c["flag"]}</td><td>{c["fix"]}</td><td class="lvl {c["risk"].split()[0].lower()}">{c["risk"]}</td></tr>' for c in COLD)
    html = open('/home/claude/brand/v3/shell3.html').read()
    html = (html.replace('{{COVER}}', cover).replace('{{ROUTES}}', dancer_section() + ''.join(route(r) for r in ROUTES))
                .replace('{{SCORE}}', score_table()).replace('{{RTROWS}}', rtrows).replace('{{COLD}}', cold)
                .replace('{{RETIRED}}', inline(wrap(amp(A['ink'], 13, 'butt', 0.84), A['paper'], None, 8)) + inline(wrap(mark_h(A['paper'], A['paper'], A['red']), A['ink'], None, 8))))
    open(f'{OUT}/index.html', 'w').write(html); print(len(html))

if __name__ == '__main__':
    build()
