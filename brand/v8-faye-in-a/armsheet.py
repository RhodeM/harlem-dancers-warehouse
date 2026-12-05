import sys; sys.path[:0]=['/home/claude/brand/v8','/home/claude/brand/v4']
import marks8
from marks8 import *
import gate_dancer as gd
from sheet import shoot
V,Y,I,PA=B['violet'],B['yellow'],B['ink'],B['paper']
k,rd,pp=A['ink'],A['red'],A['paper']
SRCS={'true (now)':HIFI,'soft':'/home/claude/brand/v8/sil_faye_soft.png','fifth':'/home/claude/brand/v8/sil_faye_fifth.png','second':'/home/claude/brand/v8/sil_faye_second.png'}
items=[]
for name,src in SRCS.items():
    marks8.FIG['src']=src; gd.SILS['x']=src
    items.append((f'{name} · stencil', a_cut2(V,Y,I,'#fff',look='B',fill=V)))
    items.append((f'{name} · icon', a_icon('stencil', PA, V, V)))
    items.append((f'{name} · gates up', wrap(gd.gate_dancer(k,'#F1E9D8',pp,rd,k,who='x'),pp,None,6)))
shoot(items,'armsheet.png',cols=3,cell=300)
