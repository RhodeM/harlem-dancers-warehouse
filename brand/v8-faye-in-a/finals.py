from marks8 import *
V,Y,I,P,PA=B['violet'],B['yellow'],B['ink'],B['pink'],B['paper']
k,rd,pp=A['ink'],A['red'],A['paper']
FINALS = {
 'spot':    ('The Spotlight', a_spot(V,Y,I,Y,I,look='B'), a_spot(k,rd,k,'#F2C94C',k)),
 'curtain': ('The Curtain',   a_curtain(V,Y,I,V,I,look='B'), a_curtain(k,rd,k,k,k)),
 'stencil': ('The Stencil',   a_cut2(V,Y,I,'#fff',look='B',fill=V), a_cut2(WOOD,WOOD,k,pp)),
 'herA':    ('She is the A',  a_is_her2(V,Y,I,fig=V,look='B',rail_through=True,bulk=1.0), a_is_her2(k,rd,k,rail_through=True,bulk=1.0)),
 'corner':  ('The Studio Corner', l_corner(V,Y,I,V,look='B'), l_corner(k,rd,k,k)),
}

ICONS = {
 'spot':    [a_icon('spot', Y, I, '#ffffff'), a_icon('spot', Y, I, I), a_icon('spot', '#F2C94C', k, pp)],
 'curtain': [a_icon('curtain', V, I, '#ffffff'), a_icon('curtain', P, PA, V), a_icon('curtain', k, k, pp)],
 'stencil': [a_icon('stencil', V, None, '#ffffff'), a_icon('stencil', PA, V, V), a_icon('stencil', k, None, pp)],
}
