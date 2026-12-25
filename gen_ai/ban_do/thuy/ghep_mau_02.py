"""Anh mau map 02 (Dai Tuyen Nguoi): xoa sen tren mat nuoc (nuoc thong ra bien, khong co sen). py -X utf8 ghep_mau_02.py
   mau_02.png = chi bo sen;  mau_02_thoang.png = bo ca nha, cay o hai goc duoi (nuoc + lan can)"""
import numpy as np
from PIL import Image
from scipy import ndimage as nd
a = np.array(Image.open('y_tuong/goc/02_dai_tuyen_nguoi.png').convert('RGB')).astype(float); H, W = a.shape[:2]; g0 = a.copy()
NUOC = g0[748:884, 1052:1160]
def tam(h, w, r):
    t = NUOC; k = np.concatenate([t, t[:, ::-1]], 1); k = np.concatenate([k, k[::-1]], 0); k = np.tile(k, (h // k.shape[0] + 2, w // k.shape[1] + 2, 1)); y, x = r.integers(0, 130), r.integers(0, 100); return k[y:y + h, x:x + w]
def va(o, x0, y0, x1, y1, r, mau=None, mem=9, giu=None):
    h, w = y1 - y0, x1 - x0; t = tam(h, w, r); c = np.array(mau if mau is not None else NUOC.reshape(-1, 3).mean(0)); t = t - NUOC.reshape(-1, 3).mean(0) + c
    yy, xx = np.mgrid[0:h, 0:w]; d = np.full((h, w), 99.); d = np.minimum(d, xx if x0 > 0 else 99); d = np.minimum(d, w - 1 - xx if x1 < W else 99); d = np.minimum(d, yy if y0 > 0 else 99); d = np.minimum(d, h - 1 - yy if y1 < H else 99)
    m = np.clip(d / mem, 0, 1)
    if giu is not None: m = m * ~giu[y0:y1, x0:x1]
    o[y0:y1, x0:x1] = o[y0:y1, x0:x1] * (1 - m[..., None]) + t * m[..., None]
r = np.random.default_rng(3); tb = lambda x0, y0, x1, y1: np.median(g0[y0:y1, x0:x1].reshape(-1, 3), 0)
va(a, 0, 168, 60, 204, r, tb(20, 160, 130, 176)); va(a, 938, 198, 1052, 262, r, tb(935, 262, 1060, 290)); 
va(a, 1420, 236, 1536, 300, r, tb(1230, 190, 1400, 230)); va(a, 1446, 296, 1536, 405, r, tb(1486, 410, 1534, 450)); va(a, 1395, 262, 1440, 302, r, tb(1230, 190, 1400, 230), 6)
va(a, 0, 486, 24, 522, r, tb(2, 530, 60, 560), 5); va(a, 0, 632, 76, 712, r, tb(5, 712, 60, 720)); va(a, 72, 756, 254, 866, r, tb(250, 770, 300, 800)); va(a, 1328, 690, 1536, 800, r, tb(1260, 830, 1330, 850)); va(a, 1298, 808, 1330, 838, r, tb(1260, 830, 1330, 850), 5)
Image.fromarray(a.clip(0, 255).astype(np.uint8)).save('y_tuong/mau_02.png')
b = a.copy(); va(b, 0, 735, 500, 958, r, tb(300, 850, 480, 890), 14); va(b, 1060, 800, 1536, 958, r, tb(1050, 850, 1160, 880), 14)   # bo mai nha, cay o hai goc duoi
for y in range(930, H):                                                           # lan can chay ngang den mep anh: lap lai doan lan can sach
    b[y, 0:480] = np.tile(g0[y, 1150:1230], (6, 1))[:480]; b[y, 1056:1536] = np.tile(g0[y, 1150:1230], (6, 1))[:480]
Image.fromarray(b.clip(0, 255).astype(np.uint8)).save('y_tuong/mau_02_thoang.png')
Image.fromarray(np.concatenate([a, b], 0).clip(0, 255).astype(np.uint8)).resize((1152, 1536)).save('D:/Claude/temp/claude/s/084327994814/scratchpad/xem/mau02.png')
