#!/usr/bin/env python3
"""One-time migration of Look B to palette v2, "ink + stage light" (decision Dec 5, 2026, docs/DECISIONS.md).
- Violet retires as the brand/action colour: buttons and bands become Ink; big bands become a lit stage.
- Yellow means stage light only: Tap moves to Aqua; other yellow fills become the pale beam colour.
- Neutral step cards (the rainbow only means a class); no pink beside green.
Idempotent: running it twice changes nothing."""
import re, glob, os
HERE = os.path.dirname(os.path.abspath(__file__))
INK, AQUA, BEAM = '#1B1530', '#4FC3C9', '#FFF4D6'
STAGE = f'radial-gradient(ellipse 55% 140% at 88% -10%,rgba(255,210,74,.34),rgba(255,244,214,.10) 45%,rgba(27,21,48,0) 70%),{INK}'
STEP = 'background:#FFFFFF;box-shadow:inset 0 0 0 1.5px #E4E0EA'
for f in sorted(glob.glob(os.path.join(HERE, '..', 'boards', 'B-*.dc.html'))):
    t = o = open(f).read()
    # stage bands: big violet panels with white type
    t = re.sub(r'background:#5A3FB8;color:#FFFFFF;border-radius:(40|28)px', lambda m: f'background:{STAGE};color:#FFFFFF;border-radius:{m.group(1)}px', t)
    t = t.replace('a:hover{color:#5A3FB8}', 'a:hover{color:#5E5872}')
    t = t.replace('Action Violet #5A3FB8', 'Action Ink #1B1530 · Stage light #FFD24A (logo and lit stages only)')
    t = re.sub('#5A3FB8', INK, t, flags=re.I)
    # Tap: class colour moves to Aqua (class maps, teacher colours, header dots, identity swatch)
    t = t.replace("tap: '#FFD24A'", f"tap: '{AQUA}'").replace("style: 'Tap', color: '#FFD24A'", f"style: 'Tap', color: '{AQUA}'")
    t = re.sub(r'(border-radius:50%;background:)#FFD24A', rf'\g<1>{AQUA}', t)
    t = t.replace('<div style="height:70px;border-radius:14px;background:#FFD24A"></div><div style="font-size:13px;font-weight:700">Tap</div><div style="font-size:11px;color:#5E5872">#FFD24A</div>',
                  f'<div style="height:70px;border-radius:14px;background:{AQUA}"></div><div style="font-size:13px;font-weight:700">Tap</div><div style="font-size:11px;color:#5E5872">{AQUA}</div>')
    # numbered step cards go neutral (Home, Families)
    t = re.sub(r'(<(?:div|li) style=")background:#(?:FFD24A|F7B3CF|A8DE9A);(border-radius:(?:28|32)px;padding:28px;display:flex;flex-direction:column;gap:10px"><span style="width:48px;height:48px;border-radius:50%;background:#1B1530)',
               rf'\1{STEP};\2', t)
    # no pink beside green
    t = t.replace("'#A8DE9A', '#F7B3CF', '#8DB8FF'", "'#A8DE9A', '#8DB8FF', '#F7B3CF'")
    t = t.replace("{ k: 'Tickets', dot: '#F7B3CF'", "{ k: 'Tickets', dot: '#FFB59A'")
    t = t.replace('<a href="#" style="text-decoration:none;background:#F7B3CF;border-radius:28px;padding:24px', '<a href="#" style="text-decoration:none;background:#8DB8FF;border-radius:28px;padding:24px')
    # any other yellow fill becomes the pale beam (yellow is light, not a fill)
    t = re.sub('#FFD24A', BEAM, t, flags=re.I) if 'Identity' not in f else re.sub(r'background:#FFD24A', f'background:{BEAM}', t)
    if t != o:
        open(f, 'w').write(t); print('updated', os.path.basename(f))
