import sys
sys.path.insert(0,'/home/claude/brand/v6'); sys.path.insert(0,'/home/claude/brand/v3'); sys.path.insert(0,'/home/claude/brand/v2')
from marks6 import *
from mockups import merch, cover, mural
from composite import render, put_on, rect_quad, QUADS
import composite
OUT='/home/claude/brand/v3/review/img'
TEE=rect_quad(512,545,290,370); TOTE=rect_quad(503,840,300,380)
J0=[('fg-gate-wall','wall',mural(painted_gate(A['ink'],A['paper'],A['paper'],A['ink']),'WHEN THE GATE / GOES UP, WE DANCE.','A',A['ink']),QUADS['wall'],1280,860,0.8,0.6),
   ('fg-gate-tote','tote',merch(painted_gate(B['violet'],B['paper'],B['yellow'],B['ink']),'B',B['ink']),TOTE,600,760,0.9,0.8),
   ('fg-barre-tee','tee',merch(at_barre(A['paper'],A['red'],A['paper']),'A',A['paper']),TEE,600,760,0.6,0.6),
   ('fg-barre-program','program',cover(at_barre(B['violet'],B['yellow'],B['ink']),'B',B['pink'],B['ink']),QUADS['program'],900,1380,0.9,0.7),
   ('fg-stage-wall','wall',mural(her_stage(A['ink'],A['red'],A['paper']),'HARLEM IS / A STAGE.','A',A['ink']),QUADS['wall'],1280,860,0.8,0.6),
   ('fg-stage-tee','tee',merch(her_stage(A['paper'],A['red'],A['paper']),'A',A['paper']),TEE,600,760,0.6,0.6)]
J=[('fg-barre-tee','tee',merch(at_barre(WOOD,WOOD,A['paper']),'A',A['paper']),TEE,600,760,0.6,0.6),
   ('fg-barre-wall','wall',mural(at_barre(WOOD,WOOD,A['ink']),'WHERE EVERY / DANCER BEGINS.','A',A['ink']),QUADS['wall'],1280,860,0.8,0.6),
   ('fg-barre-program','program',cover(at_barre(B['yellow'],B['yellow'],B['violet']),'B',B['paper'],B['ink']),QUADS['program'],900,1380,0.9,0.7),
   ('fg-stage-wall','wall',mural(her_stage(A['ink'],A['ink'],A['paper'],edge=A['red']),'HARLEM IS / A STAGE.','A',A['ink']),QUADS['wall'],1280,860,0.8,0.6),
   ('fg-stage-tote','tote',merch(her_stage(B['violet'],B['violet'],'#fff','B',edge=B['yellow']),'B',B['ink']),TOTE,600,760,0.9,0.8),
   ('fg-seal-tee','tee',merch(seal(A['paper'],A['ink'],A['paper']),'A',A['paper']),TEE,600,760,0.6,0.6),
   ('fg-seal-program','program',cover(seal(B['pink'],B['ink'],B['ink']),'B',B['paper'],B['ink']),QUADS['program'],900,1380,0.9,0.7)]
for name,scene,svg,quad,w,h,sh,tx in J:
    im=put_on(scene,render(svg,w,h),quad,sh,tx)
    im.convert('RGB').resize((im.size[0]*3//4,im.size[1]*3//4)).save(f'{OUT}/{name}.jpg',quality=86)
composite._pw.b.close(); composite._pw.stop()
