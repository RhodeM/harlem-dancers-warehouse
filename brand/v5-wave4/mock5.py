import sys
sys.path.insert(0,'/home/claude/brand/v5'); sys.path.insert(0,'/home/claude/brand/v3'); sys.path.insert(0,'/home/claude/brand/v2')
from marks4 import *
from mockups import merch, cover, mural
from composite import render, put_on, rect_quad, QUADS
import composite
OUT='/home/claude/brand/v3/review/img'
TEE=rect_quad(512,545,290,370); TOTE=rect_quad(503,840,300,380)
J=[('barre-tee','tee',merch(barre(A['paper'],A['red']),'A',A['paper']),TEE,600,760,0.6,0.6),
   ('barre-wall','wall',mural(barre(A['ink'],A['red']),'EVERY DANCER / STARTS HERE.','A',A['ink']),QUADS['wall'],1280,860,0.8,0.6),
   ('truss-tote','tote',merch(truss(A['ink'],accent=A['red']),'A',A['ink']),TOTE,600,760,0.9,0.8),
   ('truss-tee','tee',merch(truss(A['paper'],accent=A['red']),'A',A['paper']),TEE,600,760,0.6,0.6),
   ('lights-program','program',cover(lights_on(B['ink'],B['yellow'],'#2c2547',B['pink']),'B',B['pink'],B['ink']),QUADS['program'],900,1380,0.9,0.7),
   ('lights-tote','tote',merch(lights_on(B['violet'],B['yellow'],'#3f2b8a',B['ink']),'B',B['ink']),TOTE,600,760,0.9,0.8)]
for name,scene,svg,quad,w,h,sh,tx in J:
    im=put_on(scene,render(svg,w,h),quad,sh,tx)
    im.convert('RGB').resize((im.size[0]*3//4,im.size[1]*3//4)).save(f'{OUT}/{name}.jpg',quality=86)
composite._pw.b.close(); composite._pw.stop()
