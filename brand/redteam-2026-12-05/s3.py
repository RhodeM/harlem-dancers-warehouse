import sys; sys.path[:0]=['/home/claude/brand/v10']
from finals10 import *
W=lambda n,s: open(f'svg/{n}.svg','w').write(s)
W('gatea-A',gate_a('A')); W('gatea-B',gate_a('B')); W('gatesq-A',gate_sq('A')); W('gatesq-B',gate_sq('B'))
W('gufaye-A',gates_up_faye('A')); W('gufaye-B',gates_up_faye('B'))
for L in 'AB':
    l=LOOKS[L]; W(f'street-{L}', word('HARLEM',l['ink'],l['slat'],l['bar'],l['light'],gates={0,1,2,5},bars={5:38},spill_col=l['spill_col'],uid='st'+L)[0])
