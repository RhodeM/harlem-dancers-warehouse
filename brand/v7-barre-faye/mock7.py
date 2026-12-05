import sys
sys.path.insert(0,'/home/claude/brand/v7'); sys.path.insert(0,'/home/claude/brand/v3'); sys.path.insert(0,'/home/claude/brand/v2')
from marks7 import *
from mockups import merch, cover, mural, name_lines
from composite import render, put_on, rect_quad, QUADS
import composite
OUT='/home/claude/brand/v3/review/img'
TEE=rect_quad(512,545,290,370); TOTE=rect_quad(503,840,300,380)
d4=v4(A['ink'],WOOD,A['red'],A['ink'])
inner4=d4.split('>',1)[1].rsplit('</svg>',1)[0]; W4=float(d4.split('viewBox="0 0 ')[1].split(' ')[0])
wall4=(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 430"><g transform="translate({(640-W4*2.2)/2:.1f} 90) scale(2.2)">{inner4}</g>'
       + name_lines('A',A['ink'],320,350,30).replace('THE HARLEM','DANCER’S').replace('DANCER’S WAREHOUSE','WAREHOUSE',1) + '</svg>')
J=[('b6-v1-tote','tote',merch(v1(A['ink'],WOOD,A['red']),'A',A['ink']),TOTE,600,760,0.9,0.8),
   ('b6-v2-tee','tee',merch(v2(A['paper'],WOOD,A['red']),'A',A['paper']),TEE,600,760,0.6,0.6),
   ('b6-v3-program','program',cover(v3(B['paper'],B['yellow'],B['pink']),'B',B['violet'],B['paper']),QUADS['program'],900,1380,0.9,0.7),
   ('b6-v4-wall','wall',wall4,QUADS['wall'],1280,860,0.8,0.6),
   ('b6-v5-tote','tote',merch(v5(B['yellow'],'#EDB52C','#EDB52C',B['violet']),'B',B['ink']),TOTE,600,760,0.9,0.8),
   ('b6-v6-program','program',cover(v6(A['ink'],A['paper'],A['red']),'A',A['paper'],A['ink']),QUADS['program'],900,1380,0.9,0.7)]
for name,scene,svg,quad,w,h,sh,tx in J:
    im=put_on(scene,render(svg,w,h),quad,sh,tx)
    im.convert('RGB').resize((im.size[0]*3//4,im.size[1]*3//4)).save(f'{OUT}/{name}.jpg',quality=86)
composite._pw.b.close(); composite._pw.stop()
