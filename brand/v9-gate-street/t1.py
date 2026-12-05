import sys; sys.path.insert(0,'/home/claude/brand/v2')
from marks9 import *
from sheet import shoot
k,rd,pp=A['ink'],A['red'],A['paper']; LIT='#F1E9D8'
V,Y,I,PK,PA=B['violet'],B['yellow'],B['ink'],B['pink'],B['paper']
D=[(0,'faye',42,31,False,k),(1,'girl',28,34,False,k),(5,'hips',26,30,False,k),(5,'lunge',20,58,True,k)]
items=[
 ('dark shutter, empty', gate_word('HARLEM',k,pp,rd,LIT,uid='a')),
 ('light shutter, empty', gate_word('HARLEM',k,k,rd,LIT,dark_shutter=False,uid='b')),
 ('dark shutter, dancers', gate_word('HARLEM',k,pp,rd,LIT,dancers=D,uid='c')),
 ('B pink slats', gate_word('HARLEM',I,PK,V,PA,dancers=[(a,b,c,d,e,I) for a,b,c,d,e,_ in D],uid='d')),
]
shoot(items,'t1.png',cols=1,cell=900)
