import sys
sys.path.insert(0,'/home/claude/brand/v5'); sys.path.insert(0,'/home/claude/brand/v3'); sys.path.insert(0,'/home/claude/brand/v2')
from marks4 import *
from posters import T, place, foot, poster
from lockups import horizontal, BS, BR, FG, JB

def p_barre(L):
    if L=='A':
        m=place(barre(A['ink'],A['red']),70,26,2.6)
        a,_=T('EVERY DANCER STARTS',BS,44,200,346,A['ink'],6,'middle'); b,_=T('AT THE BARRE.',BS,44,200,394,A['ink'],6,'middle')
        c,_=T('SATURDAYS, 9:30 A.M. HARLEM.',JB,9.5,200,422,A['ink'],34,'middle')
        return poster(m+a+b+c+f'<rect x="28" y="448" width="344" height="2" fill="{A["ink"]}"/>'+foot('A',A['ink']),A['paper'])
    m=place(barre(B['paper'],B['yellow'],B['pink']),70,30,2.6)
    a,_=T('First, the barre.',BR,44,200,350,B['paper'],-14,'middle'); b,_=T('Then, the world.',BR,44,200,398,B['paper'],-14,'middle')
    c,_=T('Saturday dance classes in Harlem. Parents, enroll online.',FG,12,200,426,B['paper'],0,'middle')
    return poster(m+a+b+c+foot('B',B['paper']),B['violet'])

def p_truss(L):
    if L=='A':
        m=place(truss(A['paper'],accent=A['red']),50,30,3.0)
        a,_=T('BUILT BY HAND.',BS,52,200,350,A['paper'],6,'middle'); b,_=T('BUILT FOR DANCERS.',BS,52,200,404,A['paper'],6,'middle')
        c,_=T('SATURDAY DANCE CLASSES FOR HARLEM KIDS, 9:30 A.M.',JB,8.2,200,428,A['paper'],26,'middle')
        return poster(m+a+b+c+f'<rect x="28" y="448" width="344" height="2" fill="{A["paper"]}"/>'+foot('A',A['paper']),A['ink'])
    m=place(truss(B['violet'],accent=B['pink']),50,34,3.0)
    a,_=T('Built for Harlem’s',BR,44,200,352,B['ink'],-14,'middle'); b,_=T('dancers.',BR,44,200,398,B['ink'],-14,'middle')
    c,_=T('Saturday dance classes. Parents, enroll online.',FG,12.5,200,426,B['ink'],0,'middle')
    return poster(m+a+b+c+foot('B',B['ink']),B['yellow'])

def p_lights(L):
    if L=='A':
        m=place(lights_on(A['ink'],A['paper'],'#262626',A['red']),70,18,2.6)
        a,_=T('EVERY SATURDAY,',BS,46,200,348,A['ink'],6,'middle'); b,_=T('THE 4TH FLOOR DANCES.',BS,46,200,396,A['ink'],6,'middle')
        c,_=T('DANCE CLASSES FOR HARLEM KIDS, 9:30 A.M.',JB,8.6,200,424,A['ink'],28,'middle')
        return poster(m+a+b+c+f'<rect x="28" y="448" width="344" height="2" fill="{A["ink"]}"/>'+foot('A',A['ink']),A['paper'])
    m=place(lights_on(B['ink'],B['yellow'],'#2c2547',B['pink']),70,22,2.6)
    a,_=T('The 4th floor',BR,44,200,350,B['ink'],-14,'middle'); b,_=T('dances.',BR,44,200,396,B['ink'],-14,'middle')
    c,_=T('Saturday dance classes in Harlem. Parents, enroll online.',FG,12.5,200,424,B['ink'],0,'middle')
    return poster(m+a+b+c+foot('B',B['ink']),B['pink'])

LOCK4={
 'barre':lambda L: horizontal(barre(A['ink'],A['red']),'A',A['ink'],bg=A['paper']) if L=='A' else horizontal(barre(B['violet'],B['yellow'],B['ink']),'B',B['ink'],bg=B['paper']),
 'truss':lambda L: horizontal(truss(A['ink'],accent=A['red']),'A',A['ink'],bg=A['paper']) if L=='A' else horizontal(truss(B['violet'],accent=B['yellow']),'B',B['ink'],bg=B['paper']),
 'lights':lambda L: horizontal(lights_on(A['ink'],A['paper'],'#262626',A['red']),'A',A['ink'],bg=A['paper']) if L=='A' else horizontal(lights_on(B['violet'],B['yellow'],'#3f2b8a',B['ink']),'B',B['ink'],bg=B['paper']),
}
