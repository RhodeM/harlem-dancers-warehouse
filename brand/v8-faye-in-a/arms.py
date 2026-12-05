"""Ms. Faye's true silhouette with her straight reaching arm redrawn as a rounded ballet arm.
Everything else (head, body, skirt, legs, feet) is untouched from the photo trace."""
import numpy as np, cv2
from PIL import Image
SRC = '/home/claude/brand/v7/sil_faye_hifi.png'

def bez(p, n=200):
    p = np.array(p, float); t = np.linspace(0, 1, n)[:, None]
    if len(p) == 3: return (1-t)**2*p[0] + 2*(1-t)*t*p[1] + t**2*p[2]
    return (1-t)**3*p[0] + 3*(1-t)**2*t*p[1] + 3*(1-t)*t**2*p[2] + t**3*p[3]

def stroke(img, pts, r0, r1):
    for i, (x, y) in enumerate(pts):
        r = r0 + (r1 - r0) * i / (len(pts) - 1)
        cv2.circle(img, (int(round(x*4)), int(round(y*4))), int(round(r*4)), 255, -1, lineType=cv2.LINE_AA, shift=0)

def seg(big, pts, rs):
    """polyline through pts with radius interpolated along rs (one radius per point)"""
    for (a, b), (ra, rb) in zip(zip(pts, pts[1:]), zip(rs, rs[1:])):
        stroke(big, np.linspace(a, b, 60), ra, rb)

ARMS = {
  # shoulder, elbow, wrist, knuckles, fingertip ; radii
  'soft':   ([(222, 312), (230, 288), (168, 222), (104, 196), (84, 200), (66, 216)], [17, 18, 14, 9.5, 8.5, 3.5]),
  'fifth':  ([(222, 312), (232, 286), (210, 204), (240, 136), (262, 124), (286, 132)], [18, 20, 15, 8.5, 9.5, 4]),
  'second': ([(222, 312), (230, 290), (160, 256), (100, 258), (80, 264), (64, 280)], [17, 18, 14, 9.5, 8.5, 3.5]),
}
def make(kind, out):
    m = np.asarray(Image.open(SRC).convert('L')).copy()
    m[:318, :236] = 0                                   # remove the straight arm only
    S = 4; big = cv2.resize(m, None, fx=S, fy=S, interpolation=cv2.INTER_LINEAR)
    pts, rs = ARMS[kind]
    # smooth the joints: a gentle curve through elbow and wrist instead of hard corners
    P = np.array(pts, float)
    curve = np.vstack([bez([P[1], P[2], P[3]], 120)])
    seg(big, [P[0], P[1]], rs[:2])
    stroke(big, bez([P[1], P[2]*1.0, P[3]], 160), rs[1], rs[3])
    seg(big, [P[3], P[4], P[5]], rs[3:])
    big = cv2.GaussianBlur(big, (0, 0), 3)
    m = cv2.resize(big, (m.shape[1], m.shape[0]), interpolation=cv2.INTER_AREA)
    Image.fromarray(((m > 127) * 255).astype(np.uint8)).save(out)

if __name__ == '__main__':
    for k in ARMS:
        make(k, f'/home/claude/brand/v8/sil_faye_{k}.png')
