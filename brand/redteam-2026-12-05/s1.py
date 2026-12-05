import sys; sys.path[:0]=['/home/claude/brand/v2','/home/claude/brand/v5']
from marks import A,B,wrap,gate_h
from marks4 import barre
def sv(frag,bg): return wrap(frag,bg,None,6)
W=lambda n,s: open(f'svg/{n}.svg','w').write(s)
W('gatesup-A', sv(gate_h(A['ink'],A['red'],A['paper'],A['paper']),A['paper']))
W('gatesup-B', sv(gate_h(B['ink'],B['yellow'],B['paper'],B['violet']),B['paper']))
W('barre-A', sv(barre(A['ink'],A['red']),A['paper']))
W('barre-B', sv(barre(B['violet'],B['yellow'],B['ink']),B['paper']))
