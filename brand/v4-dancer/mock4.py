import sys
sys.path.insert(0,'/home/claude/brand/v4'); sys.path.insert(0,'/home/claude/brand/v3'); sys.path.insert(0,'/home/claude/brand/v2')
from gate_dancer import *
from mockups import merch, cover, mural
from composite import render, put_on, rect_quad, QUADS
import composite, os
OUT='/home/claude/brand/v3/review/img'
TEE = rect_quad(512, 545, 290, 370); TOTE = rect_quad(503, 840, 300, 380)
J=[('gd-faye-tee','tee',merch('<rect x="6" y="6" width="88" height="88" rx="3" fill="#F5F3EE"/>'+gate_dancer(A['ink'],A['paper'],A['paper'],A['red'],A['ink'],'faye'),'A',A['paper']),TEE,600,760,0.6,0.6),
   ('gd-girl-program','program',cover(gate_dancer(B['ink'],B['paper'],B['pink'],B['violet'],B['ink'],'girl'),'B',B['pink'],B['ink']),QUADS['program'],900,1380,0.9,0.7),
   ('gd-girl-tote','tote',merch(gate_dancer(A['ink'],A['paper'],A['paper'],A['red'],A['ink'],'girl'),'A',A['ink']),TOTE,600,760,0.9,0.8),
   ('gd-faye-wall','wall',mural(gate_dancer(A['ink'],A['paper'],A['paper'],A['red'],A['ink'],'faye'),'GATES UP, / HARLEM.','A',A['ink']),QUADS['wall'],1280,860,0.8,0.6)]
for name,scene,svg,quad,w,h,sh,tx in J:
    im=put_on(scene,render(svg,w,h),quad,sh,tx)
    im.convert('RGB').resize((im.size[0]*3//4,im.size[1]*3//4)).save(f'{OUT}/{name}.jpg',quality=86)
composite._pw.b.close(); composite._pw.stop()
