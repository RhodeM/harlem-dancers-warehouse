"""Wave 5: three marks with Ms. Faye's silhouette as the focal point.
10 · The Painted Gate   Harlem roll-down gate (closed, after hours) with her silhouette painted on it
11 · At the Barre       her photo was taken at the barre: two uprights + the rail behind her = H
12 · Her Stage          she stands on HARLEM: the neighbourhood is her stage
Silhouette: traced from her own barre photo, cleaned by hand, arm raised 14 degrees (cold read 5: salute read)."""
import sys
sys.path.insert(0, '/home/claude/brand/v4'); sys.path.insert(0, '/home/claude/brand/v2'); sys.path.insert(0, '/home/claude/brand/v3')
from sil import sil_path
from marks import A, B, f, wrap
from marks3 import _txt, BS
SIL = '/home/claude/brand/v6/sil_faye3.png'

def faye(h, cx, bottom, color, flip=False):
    d, w, _ = sil_path(SIL, h, cx, bottom, eps=1.3, flip=flip)
    return f'<path d="{d}" fill="{color}"/>', w

def painted_gate(gate, groove, paint, track=None, small=False):
    track = track or gate
    o = [f'<rect x="8" y="8" width="84" height="12" rx="3" fill="{track}"/>',            # housing
         f'<rect x="8" y="20" width="6" height="72" fill="{track}"/><rect x="86" y="20" width="6" height="72" fill="{track}"/>',
         f'<rect x="14" y="20" width="72" height="70" fill="{gate}"/>',
         f'<rect x="12" y="88" width="76" height="5" fill="{track}"/>']
    fig, _ = faye(68 if not small else 70, 50, 88, paint)
    o.append(fig)
    if not small:   # corrugation runs over the paint, so it reads as painted on the metal
        for i in range(7):   # few, fine grooves: dense stripes across a figure read as a prison uniform
            o.append(f'<rect x="14" y="{f(27 + i*9.5)}" width="72" height="0.8" fill="{groove}" opacity=".28"/>')
    return ''.join(o)

def at_barre(post, rail, figure, small=False):
    """Wooden barre stand: broad square posts on wide feet, like the furniture it is.
    (Thin dark poles beside a woman read as a dance-pole joke in cold read 8.)"""
    o = []
    for cx in (15, 85):
        o.append(f'<rect x="{cx-6}" y="16" width="12" height="72" rx="1.5" fill="{post}"/>')
        o.append(f'<rect x="{cx-12}" y="86" width="24" height="6" rx="1.5" fill="{post}"/>')
        o.append(f'<rect x="{cx-7.5}" y="13" width="15" height="4" rx="1" fill="{post}"/>')
    o.append(f'<rect x="10" y="46" width="80" height="{7 if not small else 10}" rx="3.5" fill="{rail}"/>')        # the rail, behind her, at hip height
    if figure and not small:   # under ~48 px the figure turns to scribble: the small mark is the wooden H alone
        fig, _ = faye(78, 52, 91, figure)
        o.append(fig)
    return ''.join(o)

def her_stage(figure, stage, letters, look='A', small=False, edge=None):
    """A stage riser seen from the front (deck + apron), not a box: a red box with a bold word read as Supreme."""
    o = [f'<path d="M14 72 L86 72 L92 92 L8 92 Z" fill="{stage}"/>']
    if edge: o.append(f'<rect x="14" y="72" width="72" height="2.4" fill="{edge}"/>')
    if not small:
        fn = BS if look == 'A' else 'BricolageGrotesque-800'
        o.append(_txt('HARLEM' if look == 'A' else 'Harlem', fn, 9.5, 50, 83, letters, 80 if look == 'A' else 0, maxw=66))
    fig, _ = faye(62, 52, 72.8, figure)
    o.append(fig)
    return ''.join(o)

WOOD = '#B9874E'   # a real barre is wood; a red rail between two posts read as a nightclub velvet rope

def seal(disc, inside, outside, small=False):
    """13 · The Seal: a medallion she will not stay inside. The disc knocks her out in one colour;
    where her hand and foot break the circle, she continues in another."""
    cid = f'sd{abs(hash((disc, inside, outside, small))) % 99999}'
    fig, _ = faye(86, 50, 95, '#000')
    figd = fig.split('d="')[1].split('"')[0]
    return (f'<defs><clipPath id="{cid}"><circle cx="50" cy="54" r="36"/></clipPath></defs>'
            f'<path d="{figd}" fill="{outside}"/>'
            f'<circle cx="50" cy="54" r="36" fill="{disc}"/>'
            f'<g clip-path="url(#{cid})"><path d="{figd}" fill="{inside}"/></g>')
