"""Wave 3 lockups + campaign posters."""
import sys
sys.path.insert(0, '/home/claude/brand/v3'); sys.path.insert(0, '/home/claude/brand/v2')
from marks3 import *
from posters import T, place, foot, poster, r1
from lockups import horizontal, stacked, BR, FG, JB

def street_sign_pair(top, bottom, fill, ink, pole, cap=None):
    return corner(fill, ink, pole, cap, top=top, bottom=bottom)

def r4(look):
    if look == 'A':
        m = place(corner(A['ink'], A['paper'], A['ink'], A['red']), 50, 20, 3.0)
        l1, _ = T('WHERE HARLEM MEETS DANCE.', BS, 54, 200, 382, A['ink'], 6, 'middle')
        l2, _ = T('EVERY SATURDAY, 9:30 A.M.', JB, 10, 200, 410, A['ink'], 40, 'middle')
        return poster(m + l1 + l2 + f'<rect x="28" y="448" width="344" height="2" fill="{A["ink"]}"/>' + foot('A', A['ink']), A['paper'])
    m = place(corner(B['violet'], '#fff', B['ink'], B['yellow'], top='SHY ST', bottom='CENTER STAGE'), 50, 18, 3.0)
    l1, _ = T('It’s only one block.', BR, 46, 200, 380, B['ink'], -14, 'middle')
    l2, _ = T('Saturday dance classes in Harlem. Parents, enroll online.', FG, 12.5, 200, 410, B['ink'], 0, 'middle')
    return poster(m + l1 + l2 + foot('B', B['ink']), B['yellow'])

def r5(look):
    if look == 'A':
        m = place(stoop(A['ink'], A['ink'], A['red']), 60, 24, 2.8)
        l1, _ = T('HARLEM’S FIRST STAGE', BS, 44, 200, 352, A['ink'], 6, 'middle')
        l1b, _ = T('WAS A STOOP.', BS, 44, 200, 400, A['ink'], 6, 'middle')
        l2, _ = T('NOW IT HAS A STUDIO. SATURDAYS, 9:30 A.M.', JB, 9, 200, 430, A['ink'], 30, 'middle')
        return poster(m + l1 + l1b + l2 + foot('A', A['ink'], 470), A['paper'])
    m = place(stoop(B['paper'], B['pink'], B['yellow']), 60, 30, 2.8)
    l1, _ = T('First steps.', BR, 54, 200, 382, B['paper'], -14, 'middle')
    l2, _ = T('From the stoop to the stage, every Saturday in Harlem.', FG, 13, 200, 412, B['paper'], 0, 'middle')
    return poster(m + l1 + l2 + foot('B', B['paper']), B['violet'])

def r6(look):
    if look == 'A':
        board = marquee_board(['NOW ENROLLING', 'SATURDAYS 9:30'], A['ink'], A['paper'], A['ink'], A['red'])
        bg, ink = A['red'], A['paper']
    else:
        board = marquee_board(['BORN TO DANCE', 'SATURDAYS 9:30'], B['violet'], '#fff', B['ink'], B['yellow'])
        bg, ink = B['pink'], B['ink']
    inner = board.split('>', 1)[1].rsplit('</svg>', 1)[0]
    m = f'<g transform="translate(30 70) scale(0.85)">{inner}</g>'
    small = place(marquee(A['ink'] if look == 'A' else B['ink'], A['paper'] if look == 'A' else '#fff',
                          A['ink'] if look == 'A' else B['ink'], A['paper'] if look == 'A' else B['yellow']), 165, 300, 0.7)
    return poster(m + small + foot(look, ink), bg)

LOCK = {
  'corner': lambda L: horizontal(corner(A['ink'], A['paper'], A['ink'], A['red']), 'A', A['ink'], bg=A['paper']) if L == 'A'
            else horizontal(corner(B['violet'], '#fff', B['ink'], B['yellow']), 'B', B['ink'], bg=B['paper']),
  'stoop': lambda L: horizontal(stoop(A['ink'], A['ink'], A['red']), 'A', A['ink'], bg=A['paper']) if L == 'A'
            else horizontal(stoop(B['violet'], B['ink'], B['yellow']), 'B', B['ink'], bg=B['paper']),
  'marquee': lambda L: horizontal(marquee(A['ink'], A['paper'], A['ink'], A['red']), 'A', A['ink'], bg=A['paper']) if L == 'A'
            else horizontal(marquee(B['violet'], '#fff', B['ink'], B['yellow']), 'B', B['ink'], bg=B['paper']),
}
