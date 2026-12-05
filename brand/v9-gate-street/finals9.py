import sys; sys.path[:0]=['/home/claude/brand/v9','/home/claude/brand/v7']
from marks9 import *
WOOD='#B9874E'
k,rd,pp=A['ink'],A['red'],A['paper']; LIT='#F1E9D8'
V,Y,I,PK,PA=B['violet'],B['yellow'],B['ink'],B['pink'],B['paper']
DA=[(0,'faye',42,31,False,k),(1,'girl',28,34,False,k),(5,'hips',26,30,False,k),(5,'lunge',20,58,True,k)]
DB=[(a,b,c,d,e,I) for a,b,c,d,e,_ in DA]
CHF=[('lunge',34,0.13,True),('faye',62,0.335,False),('girl',58,0.67,False),('hips',50,0.94,False)]
def CH(look):
    w = chorus(k,k,pp,[],look=look)[1]
    return [(a,b,c*w,d) for a,b,c,d in CHF]
GOLD='#E9A93B'
# Gate Street v2: H and A gates up and empty (doors open). Ms. Faye teaches two students in the M; no child is ever alone in a gate.
RAILS={(0,0):44,(1,0):50,(5,0):40}
def street(ink, slat, rail, light, fig_col, uid):
    D=[(5,'faye',42,29,False,fig_col),(5,'girl',27,49,False,fig_col),(5,'hips',25,64,False,fig_col)]
    return gate_word('HARLEM',ink,slat,rail,light,dancers=D,rails=RAILS,uid=uid)
def gate_a(ink, slat, rail, light, fig_col, uid, students=None):
    """Plain letters; only the A is a roll-up gate, lifted, with Ms. Faye in the doorway.
    students: free-standing students in the HAR|LEM syllable gap (never inside a gate)."""
    extra = None
    if students:
        g = fig('girl', 50, 14, FLOOR, students) + fig('hips', 44, 40, FLOOR, students)
        extra = {2: (52, g)}
    return gate_word('HARLEM', ink, slat, rail, light, dancers=[(1,'faye',32,34,False,fig_col)], rails={(1,0):50},
                     gates={1}, uid=uid, extra=extra)
import marks9
marks9.SPILL = True
marks9.SPILL_COL = '#E7C98A'
marks9.SLAT_H, marks9.SLAT_GAP = 2.2, 4.2
F9 = {
 'gatea-B':   ('The Gate A', gate_a(I,PA,'#F2C14E','#FFF4D6',I,'ga'), '#ffffff'),
 'gatea-A':   ('The Gate A, Look A', gate_a(k,pp,WOOD,LIT,k,'gb'), pp),
 'harlem-B':  ('Har·lem', chorus2(I,V,['H','A','R',('faye',70,False,I),'L','E','M'],look='B'), '#ffffff'),
}

# Step out: she crosses the threshold, her back foot still inside the lit A, her extended leg out over the pavement.
def gate_a_out(ink, slat, rail, light, fig_col, bg, uid, h=50, cx=47, flip=False):
    s = gate_a(ink, slat, rail, light, fig_col, uid)
    s = s.replace(fig('faye', 32, 34, FLOOR, fig_col), '')        # remove the figure inside
    Ls = letters(); x_a = Ls['H'][0] + 8
    d, w, _ = sil_path(SIL['faye'], h, x_a + cx, FLOOR, eps=0.8, flip=flip)
    her = (f'<path d="{d}" fill="{bg}" stroke="{bg}" stroke-width="3.5" stroke-linejoin="round"/>'
           f'<path d="{d}" fill="{fig_col}"/>')
    return s.replace('</svg>', her + '</svg>')
F9['out-A'] = ('The Gate A, stepping out', gate_a_out(k,pp,WOOD,LIT,k,pp,'oa'), pp)
F9['out-B'] = ('The Gate A, stepping out, Look B', gate_a_out(I,PA,'#F2C14E','#FFF4D6',I,'#ffffff','ob'), '#ffffff')
