from marks10 import *; from big import big
from PIL import Image
k,pp=A['ink'],A['paper']; LIT='#F2E8D2'; SPILL='#E5C27E'
I,PA,Y=B['ink'],B['paper'],B['yellow']
s,_=word('HARLEM',k,pp,WOOD,LIT,gates={1},dancers=[(1,'faye',29,35,False,k)],spill_col=SPILL,uid='a',bg=pp); big(s,'ga.png',300,pp)
s,_=word('HARLEM',k,pp,WOOD,LIT,gates={0,1,2,5},dancers=[(0,'faye',29,32,False,k),(1,'girl',26,35,False,k),(5,'hips',26,34,False,k),(5,'lunge',20,58,True,k)],spill_col=SPILL,uid='b',bg=pp); big(s,'gs.png',300,pp)
from sheet import png
png(gates_up(k,pp,WOOD,LIT,k).replace('<svg ','<svg width="400" height="400" ',1),'gu.png',404,404,bg=pp)
ims=[Image.open(n).convert('RGB') for n in ['ga.png','gs.png']]
c=Image.new('RGB',(max(i.width for i in ims),sum(i.height+10 for i in ims)),'#888'); y=0
for i in ims: c.paste(i,(0,y)); y+=i.height+10
c.save('/tmp/t1.png')
