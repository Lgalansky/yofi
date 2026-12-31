"""Cuts the ribbon, coin, notes, shield and ? out of Larry's duel pictures. usage: python3 duel-make.py (in art/)"""
import cv2, numpy as np
from PIL import Image
A = cv2.imread('duel-design.png'); B = cv2.imread('duelin-design.png')
def save(rgb, a, f, w=None):
    im = Image.fromarray(np.dstack([rgb[:, :, ::-1], a]).astype('uint8'), 'RGBA'); bb = im.getchannel('A').point(lambda v: 255 if v > 8 else 0).getbbox(); im = im.crop(bb)
    if w: im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    im.save(f, quality=92, method=6); print(f, im.size)
def cut(I, x0, y0, x1, y1, f, seed=.55, it=6, up=2):
    c = cv2.resize(I[y0:y1, x0:x1], None, fx=up, fy=up, interpolation=cv2.INTER_CUBIC); h, w = c.shape[:2]; m = np.full((h, w), cv2.GC_PR_BGD, 'uint8')
    bg = np.concatenate([c[:3].reshape(-1, 3), c[-3:].reshape(-1, 3)]).mean(0); d = np.linalg.norm(c.astype(float) - bg, axis=2); m[d > 60] = cv2.GC_PR_FGD; m[d > 120] = cv2.GC_FGD; m[:3] = m[-3:] = 0; m[:, :3] = m[:, -3:] = 0
    cv2.grabCut(c, m, None, np.zeros((1, 65)), np.zeros((1, 65)), it, cv2.GC_INIT_WITH_MASK); a = np.where((m == 1) | (m == 3), 255, 0).astype('uint8')
    k, L, S, _ = cv2.connectedComponentsWithStats(a); a = np.where(np.isin(L, [i for i in range(1, k) if S[i, 4] > .02 * h * w]), 255, 0).astype('uint8')
    ff = a.copy(); cv2.floodFill(ff, np.zeros((h + 2, w + 2), 'uint8'), (0, 0), 255); a = a | cv2.bitwise_not(ff) if 'q.' not in f else a
    a = cv2.GaussianBlur(cv2.erode(a, np.ones((3, 3), 'uint8')), (0, 0), 1.1); save(c, a, f)
# coin: a circle
c = cv2.resize(A[346:442, 744:840], None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC); g = cv2.cvtColor(c, cv2.COLOR_BGR2HSV); mk = ((g[:, :, 1] > 105)).astype('uint8') * 255
cs = max(cv2.findContours(mk, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)[0], key=cv2.contourArea); a = np.zeros(c.shape[:2], 'uint8'); cv2.fillPoly(a, [cv2.convexHull(cs)], 255, cv2.LINE_AA); save(c, cv2.GaussianBlur(cv2.erode(a, np.ones((3, 3), 'uint8')), (0, 0), .9), 'du-coin.webp')
cut(A, 538, 1148, 656, 1244, 'du-notes.webp'); cut(B, 128, 1148, 232, 1260, 'du-shield.webp'); cut(B, 618, 520, 742, 690, 'du-q.webp')
# ribbon: his left half without the letters, mirrored
R = A[86:334, 18:471].copy(); hs = cv2.cvtColor(R, cv2.COLOR_BGR2HSV); H, W = R.shape[:2]
blue = (hs[:, :, 0] > 98) & (hs[:, :, 0] < 128) & (hs[:, :, 1] > 150); gold = (hs[:, :, 0] > 12) & (hs[:, :, 0] < 34) & (hs[:, :, 1] > 90)
X = np.arange(105, W); T, Bt = [], []
for x in X:   # inner edges of the two gold lines
    ys = np.where(gold[:, x])[0]; runs = np.split(ys, np.where(np.diff(ys) > 3)[0] + 1); runs = [r for r in runs if len(r) >= 3]
    T.append(runs[0][-1] + 2 if len(runs) and runs[0][0] < 60 else np.nan); lo = [r for r in runs if r[0] > 100 and r[0] < 190]; Bt.append(lo[0][0] - 2 if lo else np.nan)
def fit(v):
    v = np.array(v, float); ok = ~np.isnan(v); q = None
    for _ in range(6): q = np.polyfit(X[ok], v[ok], 2); e = np.abs(np.polyval(q, X) - v); ok = (e < max(2.5, np.nanmedian(e) * 2.5)) & ~np.isnan(v)
    return q
qt, qb = fit(T), fit(Bt); F = R.astype(float); x0 = 150   # letters start after this
src = []
for x in range(128, 148):
    t, b = np.polyval(qt, x), np.polyval(qb, x); src.append([[np.interp(t + (b - t) * v, np.arange(H), F[:, x, c]) for c in range(3)] for v in np.linspace(0, 1, 200)])
prof = np.mean(src, 0); prof = cv2.GaussianBlur(prof, (1, 0), sigmaX=.01, sigmaY=3) if False else np.stack([np.convolve(np.pad(prof[:, c], 6, 'edge'), np.ones(13) / 13, 'valid') for c in range(3)], 1)
for x in range(x0 - 14, W):
    t, b = np.polyval(qt, x), np.polyval(qb, x); k = min(1, (x - x0 + 14) / 14); lift = 1 + .07 * np.clip((x - x0) / (W - x0), 0, 1)
    for y in range(int(np.ceil(t)) + 1, int(b)):
        v = (y - t) / (b - t); n = np.array([np.interp(v, np.linspace(0, 1, 200), prof[:, c]) for c in range(3)]) * lift * (1.03 - .3 * v * min(1, (x - x0 + 14) / 90)); e = min(1, (y - t) / 3, (b - y) / 3) * k; F[y, x] = F[y, x] * (1 - e) + n * e
F = np.concatenate([F, F[:, ::-1]], 1).clip(0, 255).astype('uint8'); F = cv2.resize(F, None, fx=1.35, fy=1.35, interpolation=cv2.INTER_CUBIC)
# cut it out: blue satin and gold only, no stage behind and no card below
h, w = F.shape[:2]; s = 1.35; top = [(x * s, (np.polyval(qt, x) - 8.5) * s) for x in range(452, 118, -6)]; bot = [(x * s, (np.polyval(qb, x) + 9) * s) for x in range(170, 454, 6)]
L = top + [(140, 57), (120, 70), (104, 87), (94, 104), (95, 122), (98, 133), (62, 141), (32, 154), (10, 170), (32, 198), (53, 226), (45, 262), (35, 295), (25, 318), (30, 324), (60, 305), (100, 292), (150, 287), (195, 288), (215, 281), (227, 268), (228, 236)] + bot
a = np.zeros((h, w), 'uint8'); cv2.fillPoly(a, [np.array(L, 'int32')], 255); a = a | a[:, ::-1]; a[:, w // 2 - 4:w // 2 + 4] = a[:, w // 2 - 6:w // 2 - 5]
k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13)); m = np.full((h, w), cv2.GC_PR_FGD, 'uint8'); m[a == 0] = cv2.GC_PR_BGD; m[cv2.erode(a, k) > 0] = cv2.GC_FGD; m[cv2.dilate(a, np.ones((7, 7), 'uint8')) == 0] = cv2.GC_BGD
cv2.grabCut(F, m, None, np.zeros((1, 65)), np.zeros((1, 65)), 4, cv2.GC_INIT_WITH_MASK); a = np.where((m == 1) | (m == 3), 255, 0).astype('uint8'); a = cv2.morphologyEx(cv2.morphologyEx(a, cv2.MORPH_OPEN, k), cv2.MORPH_CLOSE, k); a = np.minimum(a, a[:, ::-1])
save(F, cv2.GaussianBlur(cv2.erode(a, np.ones((3, 3), 'uint8')), (0, 0), 1.2), 'du-ribbon.webp')
