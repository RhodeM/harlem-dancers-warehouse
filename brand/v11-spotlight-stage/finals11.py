import sys; sys.path.insert(0,'/home/claude/brand/v11')
from marks11 import *
k,pp=A['ink'],A['paper']; V,Y,I=B['violet'],B['yellow'],B['ink']
R = {
 'r1-A': (spotlight_gate(k,WOOD,'#F2E8D2',k,'#E5C27E',uid='r1a'), pp),
 'r1-B': (spotlight_gate(I,Y,'#FFF4D6',I,'#F2C14E',uid='r1b'), '#ffffff'),
 'r2-A': (spotlight_gate('#3A2A6E',WOOD,'#F2E8D2','#3A2A6E','#E5C27E',uid='r2a'), pp),
 'r2-B': (spotlight_gate(V,Y,'#FFF4D6',I,'#F2C14E',uid='r2b'), '#ffffff'),
 'r3-A': (word_with(stencil_A(k,pp),'HARLEM',k,'r3a'), pp),
 'r3-B': (word_with(stencil_A(V,'#FFFFFF'),'HARLEM',V,'r3b'), '#ffffff'),
}
