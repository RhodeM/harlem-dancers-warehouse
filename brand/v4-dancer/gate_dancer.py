"""Gates Up + a dancer in the doorway (Rhoden's request, Dec 5)."""
import sys
sys.path.insert(0, '/home/claude/brand/v4'); sys.path.insert(0, '/home/claude/brand/v2'); sys.path.insert(0, '/home/claude/brand/v3')
from marks import A, B, f, wrap
from sil import sil_path

SILS = {'faye': '/home/claude/brand/v4/sil_faye.png', 'girl': '/home/claude/brand/v4/sil_girl.png'}

def gate_dancer(frame, light, groove, rail, dancer, who='faye', raised=0.62, dh=None, flip=False):
    """The gate raised higher than in Gates Up so a dancer fits in the lit entrance.
    raised = share of the 80-unit opening that is uncovered."""
    top, floor = 10, 90
    rail_y = floor - (floor - top) * raised        # top of the bar you lift
    o = [f'<rect x="26" y="{f(rail_y+4)}" width="48" height="{f(floor-rail_y-4)}" fill="{light}"/>',
         f'<path d="M10 10 H90 V90 H72 V{f(rail_y+2)} H28 V90 H10 Z" fill="{frame}"/>']
    n = 3
    for i in range(n):
        gy = top + 8 + i * ((rail_y - top - 8) / n)
        o.append(f'<rect x="28" y="{f(gy)}" width="44" height="2" fill="{groove}"/>')
    o.append(f'<rect x="24" y="{f(rail_y)}" width="52" height="7" fill="{rail}"/>')
    h = dh or (floor - rail_y - 7 - 3)
    d, w, _ = sil_path(SILS[who], h, 50, floor, flip=flip)
    o.append(f'<path d="{d}" fill="{dancer}"/>')
    return ''.join(o)
