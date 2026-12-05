import sys; sys.path[:0]=['/home/claude/brand/v11','/home/claude/brand/v10']
import marks10
from marks11 import *
V,Y,I=B['violet'],B['yellow'],B['ink']; k,pp=A['ink'],A['paper']
STAGE='#FFF4D6'; SPILLY='#F2C14E'
def stage(ink, bar, light, figc, spill, uid, fh=33):
    marks10.FLAT_SPILL = True
    s = spotlight_gate(ink, bar, light, figc, spill, uid=uid, fh=fh)
    marks10.FLAT_SPILL = False
    return s
def stage_icon(ink, bar, light, figc, spill, tile, uid):
    """Square social icon: the A alone, large, centred on a tile. She's ~2.3x bigger than in the wordmark."""
    marks10.FLAT_SPILL = True; marks10.RIB_PITCH = 999
    s, w = word('A', ink, ink, bar, light, gates={0}, dancers=[(0, 'faye', 33, 35, False, figc, 2)], spill_col=spill, uid=uid)
    marks10.FLAT_SPILL = False; marks10.RIB_PITCH = 5.0
    inner = s.split('>', 1)[1].rsplit('</svg>', 1)[0]
    # crop to the stage: from just above the batten to the light on the pavement, so she is ~2x larger
    y0, y1 = 33, 97; k_ = 100 / (y1 - y0) * 0.92; W = 70 * k_
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect width="100" height="100" fill="{tile}"/>'
            f'<g transform="translate({(100 - W) / 2:.2f} {-(y0) * k_ + 4:.2f}) scale({k_:.4f})">{inner}</g></svg>')
P2 = {  # route 2: violet stage, one colour logic: letters, dancer and type all in brand violet
 'r2p-B': (stage(V, Y, STAGE, V, SPILLY, 'p2b'), '#ffffff'),
 'r2p-A': (stage(V, Y, STAGE, V, SPILLY, 'p2a'), pp),
 'r2p-icon': (stage_icon(V, Y, STAGE, V, SPILLY, '#FFFFFF', 'p2i'), None),
 'r2p-icon2': (stage_icon(V, Y, STAGE, V, SPILLY, '#F6F1FF', 'p2j'), None),
}
P1 = {  # route 1: navy stage
 'r1p-B': (stage(I, Y, STAGE, I, SPILLY, 'p1b'), '#ffffff'),
 'r1p-A': (stage(k, WOOD, '#F2E8D2', k, '#E5C27E', 'p1a'), pp),
 'r1p-icon': (stage_icon(I, Y, STAGE, I, SPILLY, '#FFFFFF', 'p1i'), None),
 'r1p-icon2': (stage_icon(k, WOOD, '#F2E8D2', k, '#E5C27E', '#F5F3EE', 'p1j'), None),
}
