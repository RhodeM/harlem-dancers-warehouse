import sys
sys.path.insert(0,'/home/claude/brand/v6'); sys.path.insert(0,'/home/claude/brand/v3'); sys.path.insert(0,'/home/claude/brand/v2')
from marks6 import *
from posters import T, place, foot, poster
from lockups import horizontal, BR, FG, JB

def p_gate(L):
    if L=='A':
        m=place(painted_gate(A['ink'],A['paper'],A['paper'],A['ink']),70,22,2.6)
        a,_=T('WHEN THE GATE GOES UP,',BS,40,200,348,A['ink'],6,'middle'); b,_=T('WE DANCE.',BS,40,200,392,A['ink'],6,'middle')
        c,_=T('SATURDAY DANCE CLASSES FOR HARLEM KIDS, 9:30 A.M.',JB,8.2,200,422,A['ink'],26,'middle')
        return poster(m+a+b+c+f'<rect x="28" y="448" width="344" height="2" fill="{A["ink"]}"/>'+foot('A',A['ink']),A['paper'])
    m=place(painted_gate(B['violet'],B['paper'],B['yellow'],B['ink']),70,26,2.6)
    a,_=T('Gates up, Harlem.',BR,46,200,368,B['ink'],-14,'middle')
    b,_=T('Saturday dance classes for kids. Parents, enroll online.',FG,12.5,200,400,B['ink'],0,'middle')
    return poster(m+a+b+foot('B',B['ink']),B['pink'])

def p_barre(L):
    if L=='A':
        m=place(at_barre(WOOD,WOOD,A['ink']),70,22,2.6)
        a,_=T('WHERE EVERY',BS,46,200,348,A['ink'],6,'middle'); b,_=T('DANCER BEGINS.',BS,46,200,394,A['ink'],6,'middle')
        c,_=T('SATURDAY DANCE CLASSES FOR KIDS IN HARLEM, 9:30 A.M.',JB,7.8,200,422,A['ink'],24,'middle')
        return poster(m+a+b+c+f'<rect x="28" y="448" width="344" height="2" fill="{A["ink"]}"/>'+foot('A',A['ink']),A['paper'])
    m=place(at_barre(B['yellow'],B['yellow'],B['paper']),70,24,2.6)
    a,_=T('Where every',BR,44,200,352,B['paper'],-14,'middle'); b,_=T('dancer begins.',BR,44,200,398,B['paper'],-14,'middle')
    c,_=T('Saturday dance classes for Harlem kids. Parents, enroll online.',FG,11.5,200,426,B['paper'],0,'middle')
    return poster(m+a+b+c+foot('B',B['paper']),B['violet'])

def p_stage(L):
    if L=='A':
        m=place(her_stage(A['ink'],A['ink'],A['paper'],edge=A['red']),70,20,2.6)
        a,_=T('HARLEM IS A STAGE.',BS,48,200,368,A['ink'],6,'middle')
        c,_=T('SATURDAY DANCE CLASSES FOR KIDS, 9:30 A.M.',JB,8.6,200,400,A['ink'],28,'middle')
        return poster(m+a+c+f'<rect x="28" y="448" width="344" height="2" fill="{A["ink"]}"/>'+foot('A',A['ink']),A['paper'])
    m=place(her_stage(B['violet'],B['violet'],'#fff','B',edge=B['yellow']),70,20,2.6)
    a,_=T('Harlem is a stage.',BR,46,200,366,B['ink'],-14,'middle')
    b,_=T('Saturday dance classes for kids. Parents, enroll online.',FG,12.5,200,398,B['ink'],0,'middle')
    return poster(m+a+b+foot('B',B['ink']),B['pink'])

LOCK6={
 'gate':lambda L: horizontal(painted_gate(A['ink'],A['paper'],A['paper'],A['ink']),'A',A['ink'],bg=A['paper']) if L=='A' else horizontal(painted_gate(B['violet'],B['paper'],B['yellow'],B['ink']),'B',B['ink'],bg=B['paper']),
 'barre':lambda L: horizontal(at_barre(WOOD,WOOD,A['ink']),'A',A['ink'],bg=A['paper']) if L=='A' else horizontal(at_barre(B['yellow'],B['yellow'],B['violet']),'B',B['ink'],bg=B['paper']),
 'stage':lambda L: horizontal(her_stage(A['ink'],A['ink'],A['paper'],edge=A['red']),'A',A['ink'],bg=A['paper']) if L=='A' else horizontal(her_stage(B['ink'],B['violet'],'#fff','B',edge=B['yellow']),'B',B['ink'],bg=B['paper']),
}

def p_seal(L):
    if L=='A':
        m=place(seal(A['ink'],A['paper'],A['ink']),70,16,2.6)
        a,_=T('DANCE OUTSIDE',BS,46,200,350,A['ink'],6,'middle'); b,_=T('THE LINES.',BS,46,200,396,A['ink'],6,'middle')
        c,_=T('SATURDAY DANCE CLASSES FOR KIDS IN HARLEM, 9:30 A.M.',JB,8.2,200,424,A['ink'],26,'middle')
        return poster(m+a+b+c+f'<rect x="28" y="448" width="344" height="2" fill="{A["ink"]}"/>'+foot('A',A['ink']),A['paper'])
    m=place(seal(B['pink'],B['ink'],B['ink']),70,18,2.6)
    a,_=T('Reach further.',BR,48,200,370,B['ink'],-14,'middle')
    b,_=T('Saturday dance classes for Harlem kids. Parents, enroll online.',FG,11.5,200,402,B['ink'],0,'middle')
    return poster(m+a+b+foot('B',B['ink']),B['paper'])
LOCK6['seal']=lambda L: horizontal(seal(A['ink'],A['paper'],A['ink']),'A',A['ink'],bg=A['paper']) if L=='A' else horizontal(seal(B['pink'],B['ink'],B['ink']),'B',B['ink'],bg=B['paper'])
