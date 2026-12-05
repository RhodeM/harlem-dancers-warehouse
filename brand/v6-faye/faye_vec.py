"""Ms. Faye's silhouette, redrawn by hand as clean vectors from her barre photo (traced mask as the guide).
Coordinates are in the 540x960 space of the traced mask. The raised arm is drawn as a soft, rounded
ballet arm with an open hand (the straight arm + pointed hand drew a 'salute' read in cold read 5)."""
import math
import numpy as np

def limb(pts, widths, n=18):
    """tapered limb outline from a centre-line (Catmull-Rom) and widths at each control point"""
    P = np.array(pts, float); Wd = np.array(widths, float)
    # catmull-rom sample
    C, Ws = [], []
    PP = np.vstack([P[0], P, P[-1]]); WW = np.concatenate([[Wd[0]], Wd, [Wd[-1]]])
    for i in range(1, len(PP) - 2):
        p0, p1, p2, p3 = PP[i - 1], PP[i], PP[i + 1], PP[i + 2]
        for t in np.linspace(0, 1, n, endpoint=False):
            t2, t3 = t * t, t * t * t
            C.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2 + (-p0 + 3 * p1 - 3 * p2 + p3) * t3))
            Ws.append(WW[i] + (WW[i + 1] - WW[i]) * t)
    C.append(P[-1]); Ws.append(Wd[-1])
    C = np.array(C); Ws = np.array(Ws)
    T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1)[:, None] + 1e-9
    N = np.stack([-T[:, 1], T[:, 0]], 1)
    L = C + N * Ws[:, None] / 2; R = C - N * Ws[:, None] / 2
    # round caps
    def cap(c, w, d, k=8):
        a0 = math.atan2(d[1], d[0])
        return [c + w / 2 * np.array([math.cos(a0 + math.pi / 2 - math.pi * j / k), math.sin(a0 + math.pi / 2 - math.pi * j / k)]) for j in range(k + 1)]
    out = list(L) + cap(C[-1], Ws[-1], T[-1]) + list(R[::-1]) + cap(C[0], Ws[0], -T[0])
    return 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in out) + 'Z'

def faye_paths():
    d = []
    # head (tilted up toward the hand) + bun
    d.append('M 262 205 C 262 178, 284 164, 305 170 C 324 176, 330 198, 322 218 C 315 236, 296 244, 280 240 C 266 236, 261 222, 262 205 Z')
    d.append('M 300 168 C 306 150, 330 148, 336 165 C 341 180, 328 192, 314 190 Z')
    # neck
    d.append('M 274 232 L 300 236 L 300 268 L 268 268 Z')
    # torso: shoulders -> waist -> hips (bodice)
    d.append('M 222 270 C 245 262, 285 260, 306 268 C 312 300, 300 350, 296 398 L 214 404 C 214 360, 208 320, 222 270 Z')
    # skirt: bell from the waist to a slanted hem
    d.append('M 214 392 L 298 388 C 320 430, 345 470, 368 500 C 330 512, 300 520, 262 532 C 232 542, 200 552, 176 556 C 182 500, 196 440, 214 392 Z')
    # raised arm: rounded port de bras, soft open hand
    d.append(limb([(232, 280), (180, 252), (120, 212), (72, 168), (44, 140)], [30, 24, 18, 13, 10]))
    d.append('M 34 128 C 44 122, 60 126, 66 138 C 58 146, 46 150, 38 146 C 32 142, 30 134, 34 128 Z')  # hand
    # supporting leg in plié: thigh down-left, knee, shin down-right to the foot
    d.append(limb([(222, 540), (204, 600), (206, 660), (246, 730), (276, 792)], [52, 40, 32, 28, 22]))
    d.append('M 238 806 C 252 794, 290 790, 318 800 C 328 806, 326 826, 312 830 L 244 830 C 232 828, 230 814, 238 806 Z')  # foot
    # back leg in tendu: long, tapering to a pointed foot
    d.append(limb([(300, 540), (360, 600), (420, 650), (465, 700), (482, 732)], [44, 30, 22, 16, 10]))
    return d

def faye_svg_group(fill, height, cx, bottom, flip=False):
    """place the silhouette: total height (head top 148 -> foot 830 = 682 units), anchored bottom-centre"""
    top, bot, left, right = 120, 830, 30, 490
    s = height / (bot - top)
    w = (right - left) * s
    x0 = cx - w / 2; y0 = bottom - height
    fx = f' translate({right - left} 0) scale(-1 1)' if flip else ''
    paths = ''.join(f'<path d="{p}"/>' for p in faye_paths())
    return f'<g transform="translate({x0:.2f} {y0:.2f}) scale({s:.4f}){fx} translate({-left} {-top})" fill="{fill}">{paths}</g>', w
