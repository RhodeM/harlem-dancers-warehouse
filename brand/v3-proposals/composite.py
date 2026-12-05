"""Place artwork onto the generated photo scenes, keeping the surface's light and texture."""
import sys, io
sys.path.insert(0, '/home/claude/brand/v3'); sys.path.insert(0, '/home/claude/brand/v2')
import numpy as np
from PIL import Image, ImageFilter
from playwright.sync_api import sync_playwright
CHROME = '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'
SC = '/home/claude/brand/v3/scenes'

_pw = None
def render(svg, w, h):
    global _pw
    if _pw is None:
        _pw = sync_playwright().start(); _pw.b = _pw.chromium.launch(executable_path=CHROME)
    p = _pw.b.new_page(viewport={'width': w, 'height': h})
    svg = svg.replace('<svg ', f'<svg width="{w}" height="{h}" preserveAspectRatio="xMidYMid meet" ', 1)
    p.set_content(f'<html><body style="margin:0;background:transparent">{svg}</body></html>')
    png = p.screenshot(omit_background=True, clip={'x': 0, 'y': 0, 'width': w, 'height': h}); p.close()
    return Image.open(io.BytesIO(png)).convert('RGBA')

def coeffs(src, dst):
    """perspective coefficients mapping dst quad -> src quad (PIL wants output->input)"""
    A_, B_ = [], []
    for (x, y), (u, v) in zip(dst, src):
        A_.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); B_.append(u)
        A_.append([0, 0, 0, x, y, 1, -v * x, -v * y]); B_.append(v)
    return np.linalg.solve(np.array(A_, float), np.array(B_, float)).tolist()

def put_on(scene, art, quad, shade_strength=1.0, texture=0.5):
    base = Image.open(f'{SC}/{scene}.png').convert('RGB')
    W, H = base.size; w, h = art.size
    warped = art.transform((W, H), Image.PERSPECTIVE, coeffs([(0, 0), (w, 0), (w, h), (0, h)], quad), Image.BICUBIC)
    b = np.asarray(base).astype(float) / 255
    a = np.asarray(warped).astype(float) / 255
    alpha = a[..., 3:4]; rgb = a[..., :3]
    L = b.mean(axis=2, keepdims=True)
    mask = alpha[..., 0] > 0.5
    ref = np.median(L[mask]) if mask.any() else L.mean()
    # broad light (blurred) + fine texture of the surface
    Lb = np.asarray(Image.fromarray((L[..., 0] * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(18))).astype(float)[..., None] / 255
    shade = (Lb / max(ref, 1e-3)) ** shade_strength
    tex = 1 + texture * (L - Lb) / max(ref, 1e-3)
    ink = np.clip(rgb * np.clip(shade, 0.35, 1.6) * tex, 0, 1)
    out = b * (1 - alpha) + ink * alpha
    return Image.fromarray((out * 255).astype('uint8'))

def rect_quad(cx, cy, w, h):
    return [(cx - w / 2, cy - h / 2), (cx + w / 2, cy - h / 2), (cx + w / 2, cy + h / 2), (cx - w / 2, cy + h / 2)]

QUADS = {
    'wall': [(330, 99), (965, 98), (976, 536), (319, 536)],
    'program': [(300, 302), (708, 244), (798, 938), (354, 981)],
}
