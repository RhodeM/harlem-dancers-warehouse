import sys; sys.path.insert(0,'/home/claude/brand/v11')
from marks11 import *
from big import big
from PIL import Image
k,pp=A['ink'],A['paper']; V,Y,I=B['violet'],B['yellow'],B['ink']
CREAM='#FFF4D6'
S={
 'light-B': word_with(light_A(V,Y,CREAM,spill_col='#F2C14E'),'HARLEM',V,'l1'),
 'light-Bi': word_with(light_A(I,Y,CREAM,spill_col='#F2C14E'),'HARLEM',I,'l2'),
 'light-A': word_with(light_A(k,WOOD,'#F2E8D2',spill_col='#E5C27E'),'HARLEM',k,'l3'),
 'lightcoil-B': word_with(light_A(V,Y,CREAM,spill_col='#F2C14E',coil=2),'HARLEM',V,'l4'),
 'spot-B': spotlight_gate(I,Y,'#FFF4D6',I,'#F2C14E'),
 'spot-A': spotlight_gate(k,WOOD,'#F2E8D2',k,'#E5C27E',uid='sa'),
}
ims=[]
for n,s in S.items():
    open(f'{n}.svg','w').write(s); big(s,f'{n}.png',260,'#fff' if 'B' in n else pp); ims.append(Image.open(f'{n}.png').convert('RGB'))
W=max(i.width for i in ims); c=Image.new('RGB',(W,sum(i.height+8 for i in ims)),'#888'); y=0
for i in ims: c.paste(i,(0,y)); y+=i.height+8
c.thumbnail((1100,3000)); c.save('/tmp/n.png')
