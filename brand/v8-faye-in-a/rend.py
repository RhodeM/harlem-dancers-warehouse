from finals import *
from sheet import png
from PIL import Image
for key,(name,b,a) in FINALS.items():
    for tag,s,bg in (('B',b,'#ffffff'),('A',a,'#F5F3EE')):
        W=float(s.split('viewBox="0 0 ')[1].split(' ')[0])
        big=s.replace('<svg ',f'<svg width="{int(W*5)}" height="500" ',1)
        png(big,f'cold/{key}-{tag}.png',int(W*5)+4,504,bg=bg)
    im=Image.open(f'cold/{key}-B.png'); h=40; im.resize((int(im.width*h/im.height),h),Image.LANCZOS).save(f'cold/{key}-small.png')
print('ok')
