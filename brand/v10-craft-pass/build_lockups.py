import sys; sys.path.insert(0,'/home/claude/brand/v10')
from lockups import *
FIG='Figtree-700'
DESIGNS = [
 # key, name, kind, wordmark-or-icon, icon, fonts per look
 ('gatea','The Gate A','wm','gatea','aicon',{'A':FIG,'B':FIG}),
 ('stencil','The Stencil','wm','stencil','stencil-icon',{'A':'BigShouldersDisplay-900','B':'BricolageGrotesque-800'}),
 ('barre','Barre H','ic',None,'barre',{'A':FIG,'B':FIG}),
 ('harlem','Har·lem','wm','harlem','harlemicon',{'A':'BigShouldersDisplay-900','B':'BricolageGrotesque-800'}),
 ('gatesup','Gates Up','ic',None,'gatesup',{'A':FIG,'B':FIG}),
 ('gufaye','Gates Up with Ms. Faye','ic',None,'gufaye',{'A':FIG,'B':FIG}),
 ('square','The square A','wm','square2','gufaye',{'A':FIG,'B':FIG}),
]
OUT={}
for key,name,kind,wm,icon,fonts in DESIGNS:
    d={}
    for L in 'AB':
        ic = icon if icon=='stencil-icon' else f'{icon}-{L}'
        if kind=='wm':
            d[f'primary-{L}']=stacked_wm(wm,L,fonts[L],f'{key}p{L}')
            d[f'horizontal-{L}']=horizontal_wm(wm,L,fonts[L],f'{key}h{L}')
        else:
            d[f'primary-{L}']=stacked_icon(ic,L,fonts[L],f'{key}p{L}')
            d[f'horizontal-{L}']=horizontal_icon(ic,L,fonts[L],f'{key}h{L}')
        d[f'icon-{L}']=icon_tile(ic,L,f'{key}i{L}')
    OUT[key]=(name,d)
