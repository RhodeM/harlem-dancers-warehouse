import sys; sys.path[:0]=['/home/claude/brand/v8','/home/claude/brand/v4']
import marks8
from marks8 import *
import gate_dancer as gd
from sheet import png
from PIL import Image
V,Y,I,PA=B['violet'],B['yellow'],B['ink'],B['paper']
k,rd,pp=A['ink'],A['red'],A['paper']
SRCS={'p':HIFI,'q':'sil_faye_soft.png','r':'sil_faye_fifth.png','s':'sil_faye_second.png'}   # neutral letters for blind review
for key,src in SRCS.items():
    marks8.FIG['src']=src; gd.SILS['x']=src
    for tag,s,w in (('icon',a_icon('stencil',PA,V,V),400),('gate',wrap(gd.gate_dancer(k,'#F1E9D8',pp,rd,k,who='x'),pp,None,6),400)):
        png(s.replace('<svg ',f'<svg width="{w}" height="{w}" ',1),f'cold3/{key}-{tag}.png',w+4,w+4)
    s=a_cut2(V,Y,I,'#fff',look='B',fill=V); W=float(s.split('viewBox="0 0 ')[1].split(' ')[0])
    png(s.replace('<svg ',f'<svg width="{int(W*4)}" height="400" ',1),f'cold3/{key}-wordmark.png',int(W*4)+4,404,bg='#ffffff')
print('ok')
