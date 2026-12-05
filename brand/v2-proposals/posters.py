"""Campaign posters (4:5) proving each route can carry a campaign, in both dialects."""
import sys
sys.path.insert(0, '/home/claude/brand/v2')
from lockups import *

def T(text, font, size, x, y, color, tracking=0, anchor='start', maxw=344):
    d, w = text_path(text, font, size, 0, 0, tracking)
    if w > maxw:
        size *= maxw / w; d, w = text_path(text, font, size, 0, 0, tracking)
    if anchor == 'middle': x -= w / 2
    if anchor == 'end': x -= w
    return f'<path d="{text_path(text, font, size, x, y, tracking)[0]}" fill="{color}"/>', w

def place(frag, x, y, s):
    return f'<g transform="translate({f(x)} {f(y)}) scale({s})">{frag}</g>'

def foot(look, ink, y=470):
    if look == 'A':
        a, _ = T('THE HARLEM DANCER’S WAREHOUSE', BS, 15, 28, y, ink, 14, maxw=190)
        b, _ = T('THEHARLEMDANCERSWAREHOUSE.ORG', JB, 7, 372, y, ink, 10, 'end', maxw=140)
    else:
        a, _ = T('The Harlem Dancer’s Warehouse', BR, 15, 28, y, ink, -10, maxw=190)
        b, _ = T('theharlemdancerswarehouse.org', FG, 8.5, 372, y, ink, 0, 'end', maxw=140)
    return a + b

def poster(body, bg):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 500"><rect width="400" height="500" fill="{bg}"/>{body}</svg>'

def r1(look):
    if look == 'A':
        m = place(gate_h(A['ink'], A['red'], A['paper'], A['paper']), 60, 34, 2.8)
        l1, _ = T('GATES UP.', BS, 88, 200, 400, A['ink'], 6, 'middle')
        l2, _ = T('EVERY SATURDAY, 9:30 A.M. HARLEM.', JB, 10, 200, 426, A['ink'], 40, 'middle')
        return poster(m + l1 + l2 + f'<rect x="28" y="448" width="344" height="2" fill="{A["ink"]}"/>' + foot('A', A['ink']), A['paper'])
    m = place(gate_h(B['ink'], B['yellow'], B['pink'], B['violet']), 70, 40, 2.6)
    l1, _ = T('Gates up, Harlem.', BR, 50, 200, 384, B['ink'], -14, 'middle')
    l2, _ = T('Every Saturday at 9:30, a gate goes up for your kid.', FG, 12.5, 200, 414, B['ink'], 0, 'middle')
    return poster(m + l1 + l2 + foot('B', B['ink']), B['pink'])

def r2(look):
    if look == 'A':
        m = place(amp(A["paper"], 12.5, "butt", 0.84), 70, 18, 2.6)
        l1, _ = T('SHY & CENTER STAGE.', BS, 54, 200, 398, A['paper'], 6, 'middle')
        l2, _ = T('FIVE, SIX, SEVEN, EIGHT, AND …', JB, 10, 200, 426, A['paper'], 40, 'middle')
        return poster(m + l1 + l2 + f'<rect x="28" y="448" width="344" height="2" fill="{A["paper"]}"/>' + foot('A', A['paper']), A['red'])
    m = place(amp(B["violet"], 13), 80, 24, 2.4)
    l1, _ = T('Homework & pliés.', BR, 46, 200, 380, B['ink'], -14, 'middle')
    l2, _ = T('Harlem kids don’t have to choose.', FG, 13, 200, 410, B['mute'], 0, 'middle')
    return poster(m + l1 + l2 + foot('B', B['ink']), B['paper'])

def r3(look):
    """Copy note: 'Find your mark' / 'your kid's name on it' was killed after the cold read
    (mark = target; 'name on it' = bullet/predator idiom). Scattered marks: single strips only, never + or T,
    and in Look A never red (red-on-black scatter read as a crime scene)."""
    if look == 'A':
        floor, cols, ink = A['ink'], [A['paper']], A['paper']
        h = mark_h(A['paper'], A['paper'], A['red'])
    else:
        floor, cols, ink = B['ink'], [B['yellow'], B['pink'], B['green']], B['paper']
        h = mark_h(B['yellow'], B['pink'], B['green'])
    marks = ''
    spots = [(58, 66, 78), (150, 48, 96), (304, 70, 70), (92, 200, 100), (330, 204, 84), (60, 300, 92), (326, 312, 98)]
    if look == 'B':   # Look A keeps the floor bare: cream strips on black read as drug lines in the cold read
        for i, (x, y, a) in enumerate(spots):
            marks += tape(x, y, 30, 7.5, a, cols[i % len(cols)], 40 + i)
    m = place(h, 130, 112, 1.4)
    if look == 'A':
        l1, _ = T('BUILT FROM THE FLOOR UP.', BS, 60, 200, 388, ink, 6, 'middle')
        l2, _ = T('EVERY SATURDAY, A SPOT ON THIS FLOOR IS SAVED FOR EVERY DANCER.', JB, 7.6, 200, 416, ink, 30, 'middle')
    else:
        l1, _ = T('Built from the floor up.', BR, 46, 200, 384, ink, -14, 'middle')
        l2, _ = T('Every Saturday, a spot on this floor is saved for every dancer.', FG, 12.5, 200, 414, ink, 0, 'middle')
    return poster(marks + m + l1 + l2 + foot(look, ink), floor)
