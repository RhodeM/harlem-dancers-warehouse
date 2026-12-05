from marks8 import *
from sheet import shoot
V,Y,I=B['violet'],B['yellow'],B['ink']
k,rd=A['ink'],A['red']
items=[
 ('1 A is her, ink', a_is_her(k,rd,k)),
 ('1b A is her, rail through', a_is_her(k,rd,k,rail_through=True)),
 ('1c look B violet', a_is_her(V,Y,I,fig=V,look='B')),
 ('1d look B rail', a_is_her(V,Y,I,fig=V,look='B',rail_through=True)),
 ('2 L corner', l_corner(k,rd,k,k)),
 ('2b L corner B', l_corner(V,Y,I,V,look='B')),
 ('3 doorway', a_doorway(k,rd,k,k)),
 ('4 cutout', a_cutout(k,rd,k)),
]
shoot(items,'t1.png',cols=2,cell=520)
