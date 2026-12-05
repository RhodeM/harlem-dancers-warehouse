import sys
sys.path[:0]=['/home/claude/brand/v8','/home/claude/brand/v7','/home/claude/brand/v3','/home/claude/brand/v2']
from finals import *
from mockups import name_lines
from composite import render, put_on, rect_quad, QUADS
import composite
OUT='/home/claude/brand/v3/review/img'
TOTE=rect_quad(503,840,300,380)
def wall(s, look, ink, scale, y=95):
    inner=s.split('>',1)[1].rsplit('</svg>',1)[0]; W=float(s.split('viewBox="0 0 ')[1].split(' ')[0])
    body=f'<g transform="translate({(640-W*scale)/2:.1f} {y}) scale({scale})">{inner}</g>'+name_lines(look,ink,320,y+100*scale+52,26)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 430">{body}</svg>'
def tote(s, look, ink):
    inner=s.split('>',1)[1].rsplit('</svg>',1)[0]; W=float(s.split('viewBox="0 0 ')[1].split(' ')[0]); sc=284/W
    body=f'<g transform="translate({(300-W*sc)/2:.1f} 120) scale({sc:.3f})">{inner}</g>'+name_lines(look,ink,150,120+100*sc+40,22)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 380">{body}</svg>'
import sys as _s
which=_s.argv[1:] or ['spot','curtain','stencil','herA','corner']
for k in which:
    name,b,a=FINALS[k]
    W=float(b.split('viewBox="0 0 ')[1].split(' ')[0])
    im=put_on('wall',render(wall(b,'B',B['ink'],min(2.2,560/W)),1280,860),QUADS['wall'],0.8,0.6)
    im.convert('RGB').resize((im.size[0]*3//4,im.size[1]*3//4)).save(f'{OUT}/b7-{k}-wall.jpg',quality=86)
    im=put_on('tote',render(tote(a,'A',A['ink']),600,760),TOTE,0.9,0.8)
    im.convert('RGB').resize((im.size[0]*3//4,im.size[1]*3//4)).save(f'{OUT}/b7-{k}-tote.jpg',quality=86)
composite._pw.b.close(); composite._pw.stop()
print('done')

if 'stencil' in which:
    from mockups import cover
    composite_restart = None
