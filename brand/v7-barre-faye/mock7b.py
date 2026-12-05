import sys
sys.path.insert(0,'/home/claude/brand/v7'); sys.path.insert(0,'/home/claude/brand/v3'); sys.path.insert(0,'/home/claude/brand/v2')
from marks7 import *
from mockups import merch, cover, name_lines
from composite import render, put_on, rect_quad, QUADS
import composite
OUT='/home/claude/brand/v3/review/img'
TEE=rect_quad(512,545,290,370); TOTE=rect_quad(503,840,300,380)
def wide_on_wall(svg, scale, y=120, name=True):
    inner=svg.split('>',1)[1].rsplit('</svg>',1)[0]; W=float(svg.split('viewBox="0 0 ')[1].split(' ')[0])
    body=f'<g transform="translate({(640-W*scale)/2:.1f} {y}) scale({scale})">{inner}</g>'
    if name: body+=name_lines('A',A['ink'],320,360,26)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 430">{body}</svg>'
J=[('b6-v1-tote','tote',merch(v1t(WOOD,WOOD,A['ink']),'A',A['ink']),TOTE,600,760,0.9,0.8),
   ('b6-v4-wall','wall',wide_on_wall(v4(WOOD,WOOD,A['ink'],A['ink']),2.2,90),QUADS['wall'],1280,860,0.8,0.6),
   ('b6-v5-tote','tote',merch(v5(B['yellow'],'#EDB52C','#EDB52C',B['violet']),'B',B['ink']),TOTE,600,760,0.9,0.8),
   ('b6-v1-tee','tee',merch(v1t(WOOD,WOOD,A['paper']),'A',A['paper']),TEE,600,760,0.6,0.6),
   ('b6-v10-program','program',cover(v6c(B['violet'],B['yellow'],B['paper'],B['violet']),'B',B['paper'],B['ink']),QUADS['program'],900,1380,0.9,0.7),
   ('b6-v11-wall','wall',wide_on_wall(v8b(WOOD,WOOD,A['ink'],A['ink']),1.55,110,False),QUADS['wall'],1280,860,0.8,0.6)]
for name,scene,svg,quad,w,h,sh,tx in J:
    im=put_on(scene,render(svg,w,h),quad,sh,tx)
    im.convert('RGB').resize((im.size[0]*3//4,im.size[1]*3//4)).save(f'{OUT}/{name}.jpg',quality=86)
composite._pw.b.close(); composite._pw.stop()
