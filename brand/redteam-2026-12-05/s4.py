import sys; sys.path[:0]=['/home/claude/brand/v9']
from marks9 import chorus2, A, B
W=lambda n,s: open(f'svg/{n}.svg','w').write(s)
W('harlem-B', chorus2(B['ink'],B['violet'],['H','A','R',('faye',70,False,B['ink']),'L','E','M'],look='B'))
W('harlem-A', chorus2(A['ink'],A['ink'],['H','A','R',('faye',70,False,A['ink']),'L','E','M'],look='A'))
