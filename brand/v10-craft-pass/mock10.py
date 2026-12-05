import sys
sys.path[:0]=['/home/claude/brand/v10','/home/claude/brand/v3','/home/claude/brand/v2']
from finals10 import *
from mockups import name_lines, cover, merch
from composite import render, put_on, QUADS, rect_quad
import composite
OUT='/home/claude/brand/v3/review/img'
TOTE=rect_quad(503,840,300,380); TEE=rect_quad(512,545,290,370)
def inner(s):
    vb=s.split('viewBox="')[1].split('"')[0].split(); return s.split('>',1)[1].rsplit('</svg>',1)[0], float(vb[0]), float(vb[2])
def wall(s, look, ink, width=580, y=95):
    i,x0,W=inner(s); sc=width/W
    body=f'<g transform="translate({(640-W*sc)/2 - x0*sc:.1f} {y}) scale({sc:.3f})">{i}</g>'+name_lines(look,ink,320,y+100*sc+46,24)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 430">{body}</svg>'
def tote(s, look, ink):
    i,x0,W=inner(s); sc=280/W
    body=f'<g transform="translate({(300-W*sc)/2 - x0*sc:.1f} 120) scale({sc:.3f})">{i}</g>'+name_lines(look,ink,150,120+100*sc+40,22)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 380">{body}</svg>'
J=[x for x in [('b9-studio-wall','wall',wall(street_class2('A'),'A',A['ink']),QUADS['wall'],1280,860,0.8,0.6),
   ('b9-gatea-tote','tote',tote(gate_a('A'),'A',A['ink']),TOTE,600,760,0.9,0.8),
   ('b9-square-tote','tote',tote(gate_sq('A'),'A',A['ink']),TOTE,600,760,0.9,0.8),
   ('b9-sloped-wall','wall',wall(gate_a('B'),'B',B['ink']),QUADS['wall'],1280,860,0.8,0.6),
   ('b9-square-wall','wall',wall(gate_sq('B'),'B',B['ink']),QUADS['wall'],1280,860,0.8,0.6),
   ('b9-gatesup-program','program',cover(inner(gates_up_faye('B'))[0],'B',B['paper'],B['ink']),QUADS['program'],900,1380,0.9,0.7),
   ('b9-gatesup-tee','tee',merch(inner(gates_up('#EFE9DC','#141414',WOOD,LIT,A['ink'],uid='tee'))[0],'A','#EFE9DC'),TEE,600,760,0.6,0.6)] if x[0] in sys.argv[1:] or not sys.argv[1:]]
for name,scene,svg,quad,w,h,sh,tx in J:
    im=put_on(scene,render(svg,w,h),quad,sh,tx)
    im.convert('RGB').resize((im.size[0]*3//4,im.size[1]*3//4)).save(f'{OUT}/{name}.jpg',quality=86)
composite._pw.b.close(); composite._pw.stop()
print('done')
