from marks8 import *
from sheet import shoot
V,Y,I,P,G=B['violet'],B['yellow'],B['ink'],B['pink'],B['green']
k,rd=A['ink'],A['red']
items=[
 ('curtain ink', a_curtain(k,rd,k,k,k)),
 ('curtain red folds', a_curtain(k,rd,k,rd,k,fold='#fff')),
 ('curtain B violet', a_curtain(V,Y,I,V,I,look='B')),
 ('curtain B pink', a_curtain(V,Y,I,P,V,look='B')),
 ('L tight', l_corner(k,rd,k,k)),
]
shoot(items,'t3.png',cols=2,cell=520)
