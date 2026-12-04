"""Build final logo masters (SVG with outlined type) and PNG exports for both looks."""
import os, json
from textpath import text_path, cap_height, xheight
from mark import mark_a, mark_b

OUT = '/home/claude/brand'
A = dict(ink='#141414', paper='#F5F3EE', red='#DA2A2F', gold='#F6C445', stone='#E6E2DA', grey='#55524C')
B = dict(ink='#1B1530', paper='#FBF9F6', purple='#5A3FB8', orange='#F2994A', yellow='#FFD24A', peach='#FFB59A', muted='#5E5872')
os.makedirs(f'{OUT}/look-a', exist_ok=True); os.makedirs(f'{OUT}/look-b', exist_ok=True)

def svgdoc(w, h, body, bg=None, title='The Harlem Dancer’s Warehouse'):
    bgr = f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.2f} {h:.2f}" width="{w:.0f}" height="{h:.0f}" role="img" aria-label="{title}">'
            f'<title>{title}</title>{bgr}{body}</svg>')

FILES = {}
def save(path, s):
    open(f'{OUT}/{path}', 'w').write(s); FILES[path] = s

# ================= LOOK A =================
BS = 'BigShouldersDisplay-900'; MONO = 'JetBrainsMono-500'
def a_mark_svg(ink, floor, bg=None, pad=0):
    w = 120 + 2 * pad
    return svgdoc(w, w, f'<g transform="translate({pad} {pad})">{mark_a(ink, floor)}</g>', bg)

save('look-a/hdw-a-mark.svg', a_mark_svg(A['ink'], A['red']))
save('look-a/hdw-a-mark-reverse.svg', a_mark_svg(A['paper'], A['red'], A['ink'], 14))
save('look-a/hdw-a-mark-on-red.svg', a_mark_svg(A['paper'], A['gold'], A['red'], 14))
save('look-a/hdw-a-mark-1c.svg', a_mark_svg('#000000', '#000000'))
save('look-a/favicon.svg', a_mark_svg(A['ink'], A['red'], A['paper'], 10))

def a_stacked(ink, red, grey, tagline=True):
    # mark height (9..114 = 105 units) matches the 3-line stack: cap top line1 -> baseline line3
    size = 52; ch = cap_height(BS, size); lead = ch + 9
    base1 = 9 + ch; base2 = base1 + lead; base3 = base2 + lead
    x0 = 120 * (base3 - 9) / 105.0 + 4
    l1, w1 = text_path('HARLEM', BS, size, x0, base1, tracking=4)
    l2, w2 = text_path('DANCER’S', BS, size, x0, base2, tracking=4)
    l3, w3 = text_path('WAREHOUSE', BS, size, x0, base3, tracking=4)
    W = x0 + max(w1, w2, w3)
    scale = (base3 - 9) / 105.0
    body = f'<g transform="translate(0 9) scale({scale:.4f}) translate(0 -9)">{mark_a(ink, red, with_floor=False)}</g>'
    floor_y = base3 + 7
    body += f'<g fill="{ink}"><path d="{l1}"/><path d="{l2}"/><path d="{l3}"/></g>'
    body += f'<rect x="{11*scale:.2f}" y="{floor_y:.2f}" width="{W - 11*scale:.2f}" height="{8*scale:.2f}" fill="{red}"/>'
    H = floor_y + 8 * scale
    if tagline:
        t, wt = text_path('WHERE HARLEM MEETS DANCE', MONO, 10.5, x0, floor_y + 8 * scale + 17, tracking=140)
        body += f'<path d="{t}" fill="{grey}"/>'
        H = floor_y + 8 * scale + 21
    return W, H, body

def a_horizontal(ink, red):
    size = 40; ch = cap_height(BS, size)
    x0 = 70
    t, w = text_path('HARLEM DANCER’S WAREHOUSE', BS, size, x0, 10 + ch, tracking=6)
    s = ch / (102 - 9) * 1.18
    x0 = 120 * s + 10
    t, w = text_path('HARLEM DANCER\u2019S WAREHOUSE', BS, size, x0, 102 * s, tracking=6)
    body = f'<g transform="scale({s:.4f})">{mark_a(ink, red, with_floor=False)}</g>'
    body += f'<path d="{t}" fill="{ink}"/>'
    W = x0 + w
    body += f'<rect x="{11*s:.2f}" y="{106*s:.2f}" width="{W - 11*s:.2f}" height="{8*s:.2f}" fill="{red}"/>'
    return W, 114 * s, body

W, H, body = a_stacked(A['ink'], A['red'], A['grey'])
save('look-a/hdw-a-lockup-stacked.svg', svgdoc(W, H, body))
W2, H2, body2 = a_stacked(A['paper'], A['red'], '#BDB8AE')
save('look-a/hdw-a-lockup-stacked-reverse.svg', svgdoc(W2 + 28, H2 + 28, f'<g transform="translate(14 14)">{body2}</g>', A['ink']))
W3, H3, body3 = a_horizontal(A['ink'], A['red'])
save('look-a/hdw-a-lockup-horizontal.svg', svgdoc(W3, H3, body3))
W4, H4, body4 = a_horizontal(A['paper'], A['red'])
save('look-a/hdw-a-lockup-horizontal-reverse.svg', svgdoc(W4 + 24, H4 + 24, f'<g transform="translate(12 12)">{body4}</g>', A['ink']))

# ================= LOOK B =================
BG = 'BricolageGrotesque-800'; FIG = 'Figtree-700'
def b_mark_svg(ink, c1, c2, floor, bg=None, pad=0, r=0):
    w = 120 + 2 * pad
    bgr = f'<rect width="{w}" height="{w}" rx="{r}" fill="{bg}"/>' if bg else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {w}" width="{w}" height="{w}" role="img" aria-label="The Harlem Dancer’s Warehouse">'
            f'<title>The Harlem Dancer’s Warehouse</title>{bgr}<g transform="translate({pad} {pad})">{mark_b(ink, c1, c2, floor)}</g></svg>')

save('look-b/hdw-b-mark.svg', b_mark_svg(B['purple'], B['orange'], B['yellow'], B['purple']))
save('look-b/hdw-b-mark-reverse.svg', b_mark_svg('#FFFFFF', B['peach'], B['yellow'], '#FFFFFF', B['purple'], 14, 34))
save('look-b/hdw-b-mark-1c.svg', b_mark_svg(B['ink'], B['ink'], B['ink'], B['ink']))
save('look-b/favicon.svg', b_mark_svg(B['purple'], B['orange'], B['yellow'], B['purple'], B['paper'], 10, 30))

def b_lockup(ink, mark_cols, tagline_col, tagline=True, oneline=False):
    size = 46
    xh = xheight(BG, size)
    x0 = 138
    if oneline:
        t, w = text_path('harlem dancer’s warehouse', BG, size, x0, 74, tracking=-22)
        body = f'<g transform="translate(0 0)">{mark_b(*mark_cols)}</g><path d="{t}" fill="{ink}"/>'
        return x0 + w, 120, body
    l1, w1 = text_path('harlem dancer’s', BG, size, x0, 58, tracking=-22)
    l2, w2 = text_path('warehouse', BG, size, x0, 104, tracking=-22)
    body = f'<g>{mark_b(*mark_cols)}</g><g fill="{ink}"><path d="{l1}"/><path d="{l2}"/></g>'
    W = x0 + max(w1, w2); H = 120
    if tagline:
        t, wt = text_path('Where Harlem meets dance', FIG, 15, x0 + 2, 136, tracking=10)
        body += f'<path d="{t}" fill="{tagline_col}"/>'; H = 142
    return W, H, body

W, H, body = b_lockup(B['ink'], (B['purple'], B['orange'], B['yellow'], B['purple']), B['muted'])
save('look-b/hdw-b-lockup-stacked.svg', svgdoc(W, H, body))
W, H, body = b_lockup('#FFFFFF', ('#FFFFFF', B['peach'], B['yellow'], '#FFFFFF'), '#D9D4E6')
save('look-b/hdw-b-lockup-stacked-reverse.svg', svgdoc(W + 40, H + 40, f'<g transform="translate(20 20)">{body}</g>', B['purple']))
W, H, body = b_lockup(B['ink'], (B['purple'], B['orange'], B['yellow'], B['purple']), B['muted'], tagline=False, oneline=True)
save('look-b/hdw-b-lockup-horizontal.svg', svgdoc(W, H, body))
json.dump(sorted(FILES), open(f'{OUT}/files.json', 'w'), indent=1)
print('\n'.join(sorted(FILES)))
