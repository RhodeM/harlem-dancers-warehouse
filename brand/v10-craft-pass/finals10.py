import sys; sys.path.insert(0,'/home/claude/brand/v10')
from marks10 import *
k,pp=A['ink'],A['paper']; LIT='#F2E8D2'; SPILL='#E5C27E'
I,PA,Y=B['ink'],B['paper'],B['yellow']; LITB='#FFF4D6'; SPILLB='#F2C14E'
LOOKS = {'A': dict(ink=k, slat=pp, bar=WOOD, light=LIT, spill_col=SPILL, bg=pp, fig=k),
         'B': dict(ink=I, slat=PA, bar=Y, light=LITB, spill_col=SPILLB, bg='#FFFFFF', fig=I)}
def gate_a(look, anim=None, uid='ga'):
    L = LOOKS[look]
    return word('HARLEM', L['ink'], L['slat'], L['bar'], L['light'], gates={1}, dancers=[(1, 'faye', 29, 35, False, L['fig'])],
                spill_col=L['spill_col'], uid=uid + look, anim=anim)[0]
def street_class(look, anim=None, uid='sc'):
    """Rhoden's pick, polished: Ms. Faye in the H, a student in the A, two students dancing in unison in the M.
    Gates rolled high, light spilling out, students' feet on the lit pavement: coming out, not shut in."""
    L = LOOKS[look]; c = L['fig']
    D = [(0, 'faye', 30, 32, False, c), (1, 'girl', 27, 35, False, c, 2.5), (5, 'girl', 27, 34, True, c, 2.5), (5, 'girl', 27, 55, False, c, 2.5)]
    return word('HARLEM', L['ink'], L['slat'], L['bar'], L['light'], gates={0, 1, 2, 5}, bars={5: 38}, dancers=D,
                spill_col=L['spill_col'], uid=uid + look, anim=anim)[0]
def street_open(look, anim=None, uid='so'):
    """Doors open: every gate up, Ms. Faye in the H, the rest lit and waiting."""
    L = LOOKS[look]
    return word('HARLEM', L['ink'], L['slat'], L['bar'], L['light'], gates={0, 1, 2, 5}, bars={5: 38},
                dancers=[(0, 'faye', 30, 32, False, L['fig'])], spill_col=L['spill_col'], uid=uid + look, anim=anim)[0]
def gates_up_faye(look, anim=None, uid='gu'):
    L = LOOKS[look]
    return gates_up(L['ink'], L['slat'], L['bar'], L['light'], L['fig'], uid=uid + look, anim=anim)
FINALS = {
 'gatea-A': (gate_a('A'), LOOKS['A']['bg']), 'gatea-B': (gate_a('B'), LOOKS['B']['bg']),
 'class-A': (street_class('A'), LOOKS['A']['bg']), 'class-B': (street_class('B'), LOOKS['B']['bg']),
 'open-A': (street_open('A'), LOOKS['A']['bg']),
 'gatesup-A': (gates_up_faye('A'), LOOKS['A']['bg']), 'gatesup-B': (gates_up_faye('B'), LOOKS['B']['bg']),
}

def street_class2(look, anim=None, uid='sk', light_h=True):
    """Ms. Faye teaching two students together in the M: one shared studio, no child alone in a gate.
    The H and A gates are up and the doors are open."""
    L = LOOKS[look]; c = L['fig']
    D = [(5, 'faye', 31, 26, False, c, 2), (5, 'girl', 25, 47, True, c, 2.5), (5, 'girl', 25, 63, False, c, 2.5)]
    return word('HARLEM', L['ink'], L['slat'], L['bar'], L['light'], gates={0, 1, 2, 5}, bars={5: 38}, dancers=D,
                spill_col=L['spill_col'], uid=uid + look, anim=anim, light_shutter={0} if light_h else (), paper=L['bg'])[0]
def street_open2(look, anim=None, uid='sp'):
    L = LOOKS[look]
    return word('HARLEM', L['ink'], L['slat'], L['bar'], L['light'], gates={0, 1, 2, 5}, bars={5: 38},
                dancers=[(1, 'faye', 29, 35, False, L['fig'])], spill_col=L['spill_col'], uid=uid + look, anim=anim,
                light_shutter={0}, paper=L['bg'])[0]

def gate_sq(look, anim=None, uid='gq'):
    """HARLEM with the square Gates Up portal as the A, Ms. Faye in the light.
    The first rib sits right under the roof, so the roof reads exactly as thick as the E's top bar."""
    import marks10; marks10.RIB0 = 0.0
    L = LOOKS[look]
    try:
        return _gsq(L, anim, uid + look)
    finally:
        marks10.RIB0 = None
def _gsq(L, anim, uid):
    return word('HQRLEM', L['ink'], L['slat'], L['bar'], L['light'], gates={1}, dancers=[(1, 'faye', 29, 35, False, L['fig'])],
                spill_col=L['spill_col'], uid=uid, anim=anim)[0]
