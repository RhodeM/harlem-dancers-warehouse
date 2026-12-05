"""Turn a cleaned silhouette mask into a smooth SVG path, normalised to a target height."""
import numpy as np, cv2
from PIL import Image

def _chaikin(pts, n=2):
    for _ in range(n):
        q = []
        for i in range(len(pts)):
            a, b = pts[i], pts[(i + 1) % len(pts)]
            q += [0.75 * a + 0.25 * b, 0.25 * a + 0.75 * b]
        pts = np.array(q)
    return pts

def sil_path(mask_png, height, x=0, y=0, eps=1.1, anchor='bottom-center', flip=False):
    """Returns (svg path d, width, height). (x, y) is where the anchor lands."""
    m = np.asarray(Image.open(mask_png).convert('L'))
    m = ((m > 127) * 255).astype(np.uint8)
    cs, hier = cv2.findContours(m, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    xs, ys, ws, hs = cv2.boundingRect(np.vstack(cs))
    s = height / hs
    W = ws * s
    if anchor == 'bottom-center':
        ox, oy = x - W / 2, y - height
    else:
        ox, oy = x, y
    d = []
    for c in cs:
        if cv2.contourArea(c) < 30: continue
        a = cv2.approxPolyDP(c, eps, True)[:, 0, :].astype(float)
        a = _chaikin(a, 2)
        px = (a[:, 0] - xs) * s; py = (a[:, 1] - ys) * s
        if flip: px = W - px
        d.append('M' + ' L'.join(f'{ox + u:.2f} {oy + v:.2f}' for u, v in zip(px, py)) + 'Z')
    return ' '.join(d), W, height
