from marks8 import *
from sheet import shoot
V,Y,I,P=B['violet'],B['yellow'],B['ink'],B['pink']
k,rd=A['ink'],A['red']
items=[
 ('1 bulk 1.2', a_is_her2(k,rd,k,bulk=1.2)),
 ('1 bulk 2.2', a_is_her2(k,rd,k,bulk=2.2)),
 ('1 rail bulk 2', a_is_her2(k,rd,k,rail_through=True)),
 ('1 B rail', a_is_her2(V,Y,I,fig=V,look='B',rail_through=True,bulk=2.4)),
 ('spot A', a_spot(k,rd,k,'#F2C94C',k)),
 ('spot B', a_spot(V,Y,I,Y,V,look='B')),
 ('cut A', a_cut2(k,rd,k,'#fff')),
 ('cut B', a_cut2(V,Y,I,'#fff',look='B',fill=V)),
]
shoot(items,'t2.png',cols=2,cell=520)
