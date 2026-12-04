from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
_cache={}
def font(name):
    if name not in _cache: _cache[name]=TTFont(f'' + __import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'fonts') + '/{name}.ttf')
    return _cache[name]
def text_path(text, fontname, size, x=0, y=0, tracking=0, kern=True):
    """Return (svg path d, width) for text with baseline at y. tracking in em/1000."""
    f=font(fontname); gs=f.getGlyphSet(); cmap=f.getBestCmap(); upm=f['head'].unitsPerEm
    s=size/upm; pen=SVGPathPen(gs); cx=0
    for ch in text:
        g=cmap.get(ord(ch))
        if g is None: g=cmap.get(ord(' '))
        tp=TransformPen(pen,(s,0,0,-s,x+cx*s,y))
        gs[g].draw(tp)
        cx+=gs[g].width+tracking*upm/1000
    return pen.getCommands(), (cx-tracking*upm/1000)*s
def cap_height(fontname,size):
    f=font(fontname); upm=f['head'].unitsPerEm
    ch=getattr(f['OS/2'],'sCapHeight',0) or 700
    return ch*size/upm
def xheight(fontname,size):
    f=font(fontname); upm=f['head'].unitsPerEm
    return getattr(f['OS/2'],'sxHeight',500)*size/upm
