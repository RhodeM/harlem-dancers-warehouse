import sys; sys.path.insert(0,'/home/claude/brand/v2')
from sheet import png
def big(svg,out,h=300,bg='#ffffff'):
    vb=svg.split('viewBox="')[1].split('"')[0].split(); W=float(vb[2])/float(vb[3])*h
    png(svg.replace('<svg ',f'<svg width="{int(W)}" height="{h}" ',1),out,int(W)+4,h+4,bg=bg)
