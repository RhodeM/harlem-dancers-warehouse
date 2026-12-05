import sys; sys.path[:0]=['/home/claude/brand/v8']
from finals import FINALS, ICONS
W=lambda n,s: open(f'svg/{n}.svg','w').write(s)
n,b,a=FINALS['stencil']; W('stencil-B',b); W('stencil-A',a); W('stencil-icon',ICONS['stencil'][1])
