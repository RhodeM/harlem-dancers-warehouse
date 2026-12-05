import sys; sys.path[:0]=['/home/claude/brand/v10','/home/claude/brand/v2']
from finals10 import *
from marks10 import glyphs, gates_up
from big import big
from PIL import Image, ImageDraw
import numpy as np
G=glyphs()
def e_only(ink):
    w,sol,_,_=G['E']; return ''.join(f'<path d="{d}" fill="{ink}"/>' for d in sol), w
def icon_with_E(icon_svg, ink, bg):
    # icon frame 10..86 scaled onto cap height 10..90, then an E from the wordmark beside it
    inner=icon_svg.split('>',1)[1].rsplit('</svg>',1)[0]
    k=80/76; e,ew=e_only(ink)
    body=f'<rect x="-10" width="{100*k+ew+30}" height="100" fill="{bg}"/><g transform="translate(-{12*k:.2f} {10-10*k:.2f}) scale({k:.4f})">{inner}</g><g transform="translate({76*k+10:.2f} 0)">{e}</g>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-6 0 {76*k+ew+20:.1f} 100">{body}</svg>'
rows=[('Sloped A, Look A',gate_a('A'),LOOKS['A']['bg']),('Sloped A, Look B',gate_a('B'),'#fff'),
      ('Square A, Look A',gate_sq('A'),LOOKS['A']['bg']),('Square A, Look B',gate_sq('B'),'#fff'),
      ('Gate Street A',word('HARLEM',LOOKS['A']['ink'],LOOKS['A']['slat'],LOOKS['A']['bar'],LOOKS['A']['light'],gates={0,1,2,5},bars={5:38},spill_col=LOOKS['A']['spill_col'],uid='vs')[0],LOOKS['A']['bg']),
      ('Gates Up + Ms. Faye, Look B',icon_with_E(gates_up_faye('B'),B['ink'],'#fff'),'#fff'),
      ('Gates Up (original), Look B',icon_with_E(gates_up(B['ink'],B['paper'],B['violet'],B['yellow'],None,uid='v9',who=None,spill=False),B['ink'],B['paper']),B['paper'])]
ims=[]
for i,(lab,s,bg) in enumerate(rows):
    big(s,f'/tmp/v{i}.png',300,bg); im=Image.open(f'/tmp/v{i}.png').convert('RGB')
    d=ImageDraw.Draw(im); H=im.height
    for y in (43,57): yy=round(2+y*3); d.line([(0,yy),(im.width,yy)],fill=(220,40,40),width=1)
    ims.append((lab,im))
W=max(i.width for _,i in ims); Ht=sum(i.height+40 for _,i in ims)
c=Image.new('RGB',(W,Ht),'#fff'); d=ImageDraw.Draw(c); y=0
for lab,i in ims: d.text((6,y+8),lab+'  (red lines = the E\'s middle bar)',fill=(60,60,60)); c.paste(i,(0,y+30)); y+=i.height+40
c.save('/home/claude/brand/v10/every-A-bar-check.png'); print(c.size)
