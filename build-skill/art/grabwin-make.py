"""Cuts the raccoon (body and paws) and the coin stack out of Larry's win picture (Dec 31, 15:11).
usage: python3 grabwin-make.py   -> rac-body.webp, rac-paws.webp, coinwin.webp  (2x)"""
import cv2, numpy as np
from PIL import Image
S = 3; src = cv2.imread('grabwin-design.png')
def cut(box, seeds, out_w, name, post=None, it=8, mirror=0):
    x0, y0, x1, y1 = box; im = cv2.resize(src[y0:y1, x0:x1], None, fx=S, fy=S, interpolation=cv2.INTER_CUBIC); m = np.full(im.shape[:2], cv2.GC_BGD, np.uint8); seeds(m, x0, y0)
    b, f = np.zeros((1, 65)), np.zeros((1, 65)); cv2.grabCut(im, m, None, b, f, it, cv2.GC_INIT_WITH_MASK)
    a = np.where((m == 1) | (m == 3), 255, 0).astype(np.uint8); n, lab, st, _ = cv2.connectedComponentsWithStats(a); k = 1 + np.argmax(st[1:, 4]) if n > 1 else 0
    a = np.isin(lab, [i for i in range(1, n) if st[i, 4] > st[k, 4] * .25]).astype(np.uint8) * 255
    cs, _ = cv2.findContours(a, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); a[:] = 0; cv2.drawContours(a, cs, -1, 255, -1)
    if post is not None: a = post(a, x0, y0)
    a = cv2.GaussianBlur(cv2.erode(a, np.ones((3, 3), np.uint8)), (0, 0), 1.3)
    rgba = np.dstack([im[:, :, ::-1], a])
    if mirror: rgba = np.concatenate([rgba[:, 1:mirror * S + 1][:, ::-1], rgba], 1)
    p = Image.fromarray(rgba); p = p.resize((out_w, round(p.height * out_w / p.width)), Image.LANCZOS); p.save(name, quality=90, method=6); print(name, p.size)
P = lambda pts, x0, y0: np.array([[(x - x0) * S, (y - y0) * S] for x, y in pts], np.int32)
FRAME = lambda x0, y0, shape: cv2.fillPoly(np.zeros(shape, np.uint8), [P([(172, 707), (614, 707), (614, 1120), (612, 1140), (603, 1157), (590, 1168), (172, 1175)], x0, y0)], 255)
def body(m, x0, y0):
    cv2.fillPoly(m, [P([(612, 798), (690, 798), (700, 850), (812, 862), (812, 960), (780, 1010), (705, 1022), (694, 1070), (700, 1085), (700, 1130), (672, 1168), (585, 1168), (612, 1130)], x0, y0)], cv2.GC_PR_FGD)
    cv2.fillPoly(m, [P([(616, 880), (650, 820), (680, 870), (740, 880), (785, 880), (770, 960), (740, 1000), (690, 1000), (680, 1060), (665, 1085), (620, 1130)], x0, y0)], cv2.GC_FGD)
    m[FRAME(x0, y0, m.shape) > 0] = cv2.GC_BGD
def keep(a, x0, y0): a[FRAME(x0, y0, a.shape) > 0] = 0; return a
cut((614, 790, 814, 1172), body, 428, 'rac-body.webp', keep, mirror=14)
def paws(m, x0, y0):
    for y in (951, 1054): cv2.ellipse(m, (int((606 - x0) * S), int((y - y0) * S)), (26 * S, 28 * S), 0, 0, 360, cv2.GC_PR_FGD, -1); cv2.ellipse(m, (int((606 - x0) * S), int((y - y0) * S)), (14 * S, 19 * S), 0, 0, 360, cv2.GC_FGD, -1)
cut((576, 916, 640, 1088), paws, 128, 'rac-paws.webp')
def coins(m, x0, y0):
    cv2.fillPoly(m, [P([(98, 575), (118, 505), (200, 484), (262, 490), (280, 506), (283, 522), (330, 540), (348, 590), (335, 650), (290, 678), (235, 670), (200, 660), (110, 655)], x0, y0)], cv2.GC_PR_FGD)
    cv2.fillPoly(m, [P([(225, 492), (262, 496), (270, 508), (272, 520), (240, 520)], x0, y0)], cv2.GC_FGD); cv2.circle(m, (int((264 - x0) * S), int((594 - y0) * S)), 62 * S, cv2.GC_FGD, -1); cv2.fillPoly(m, [P([(125, 530), (180, 505), (225, 505), (200, 645), (120, 645), (108, 590), (125, 565)], x0, y0)], cv2.GC_FGD)
cut((92, 476, 352, 684), coins, 420, 'coinwin.webp')
