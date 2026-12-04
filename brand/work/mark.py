"""The HDW mark: 'This Way Up'.
The packing symbol stamped on every crate in a warehouse (two arrows over a line: THIS WAY UP)
becomes an H for Harlem: two dancers rising from one floor. Same geometry, two dialects."""

# ---- Look A: hard-edged, signage ------------------------------------------------------------
def mark_a(ink='#141414', floor='#DA2A2F', bar=None, with_floor=True):
    # One compound path (no seams): two arrow-headed stems joined by a crossbar. 120-unit grid.
    H = ('M22 102V40H11L32 9L53 40H42V58H78V40H67L88 9L109 40H98V102H78V74H42V102Z')
    out = f'<path d="{H}" fill="{ink}"/>'
    if with_floor:
        out += f'<rect x="11" y="106" width="98" height="8" fill="{floor}"/>'
    return out

# ---- Look B: rounded, joyful ------------------------------------------------------------------
def mark_b(ink='#5A3FB8', c1='#F2994A', c2='#FFD24A', floor=None, v='a'):
    floor = floor or ink
    if v == 'a':   # pill stems, round-capped chevrons in two warm colors, rounded floor
        return (f'<g fill="none" stroke-linecap="round" stroke-linejoin="round">'
                f'<path d="M33 40V96 M87 40V96" stroke="{ink}" stroke-width="20"/>'
                f'<path d="M33 68H87" stroke="{ink}" stroke-width="15"/>'
                f'<path d="M16 34 L33 15 L50 34" stroke="{c1}" stroke-width="13"/>'
                f'<path d="M70 34 L87 15 L104 34" stroke="{c2}" stroke-width="13"/>'
                f'<path d="M14 110H106" stroke="{floor}" stroke-width="8"/></g>')
    if v == 'b':   # solid rounded arrowheads (soft triangles)
        def head(cx, col):
            return f'<path d="M{cx-19} 40 L{cx} 13 L{cx+19} 40 Z" fill="{col}" stroke="{col}" stroke-width="8" stroke-linejoin="round"/>'
        return (f'<g fill="none" stroke-linecap="round">'
                f'<path d="M33 44V96 M87 44V96" stroke="{ink}" stroke-width="20"/>'
                f'<path d="M33 68H87" stroke="{ink}" stroke-width="15"/>'
                f'<path d="M14 110H106" stroke="{floor}" stroke-width="8"/></g>' + head(33, c1) + head(87, c2))
