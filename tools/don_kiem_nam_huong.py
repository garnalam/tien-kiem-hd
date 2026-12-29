"""Dọn vệt trắng AI vẽ dính trong các đoạn múa hướng xuống / lên của kiếm nam, giữ nguyên nét người và thanh kiếm.
python tools/don_kiem_nam_huong.py south|north [đoạn,..] -> moi/<đoạn>/sach_<hướng>/NN.png + kiem.json;  soi: python ... south soi ảnh [đoạn,..]"""
import sys, os, json, math; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
import do_kiem_huong as dk
G = 'gen_ai/don_moi/kim_kiem_nam/moi/'; O = np.ones((3, 3)); R = range
SEED = {}      # (hướng, đoạn) -> bản khác bản 1
VET = {'south': {'a2': (3, 4, 5), 'a3': (2, 3, 4), 'a4': (2, 3, 4, 5, 6, 7), 'a5': (7, 8, 9, 10, 11), 'a6': (5, 6, 7), 'a7': (4, 5, 6), 'a8': (5, 6), 'a9': (2,), 'a10': (5,), 'a11': (2, 3), 'a15': (1, 2), 'a17': (5,), 'u2': (6,), 'u4': (6, 7, 8), 'u5': (3, 4, 5, 8, 9, 13, 14, 29, 30, 31)},
       'north': {'a1': (1, 2), 'a2': (3, 4, 5, 6), 'a5': tuple(R(7, 16)), 'a7': tuple(R(7, 14)), 'a8': (6, 7), 'a9': (3,), 'a10': (5,), 'a11': tuple(R(2, 8)), 'a13': (6, 7), 'a14': (1, 2, 3), 'a17': (5,), 'a18': (1,), 'u2': (6, 7), 'u4': tuple(R(7, 13))}}      # đoạn -> các khung có vệt
CHOT = {'south': {('a5', 8): (113, 152, 236), ('a7', 4): (113, 153, 238), ('a11', 2): (103, 148, 241), ('a17', 5): (142, 124, 270), ('u5', 5): (155, 146, 108)},
        'north': {('a4', 6): (131, 165, 240), ('a4', 7): (131, 150, 305), ('a4', 8): (143, 150, 346), ('a1', 1): (154, 174, 84), ('a2', 3): (123, 127, 52), ('a5', 9): (111, 173, 244), ('a5', 10): (111, 173, 244), ('a7', 7): (131, 118, 2), ('a7', 9): (111, 173, 244), ('a11', 5): (149, 153, 116)}}      # (đoạn, khung): (chắn tay x, y, góc) khi máy dò nhầm
HOP = {('south', c, k): (110, 66, 190, 170) for c in ('a5', 'a7', 'u4') for k in R(4, 13)} | {('north', c, k): (105, 96, 218, 214) for c in ('a5', 'a7', 'u4') for k in R(8, 16) if (c, k) != ('a5', 8)} | {('north', 'a2', k): (112, 96, 196, 214) for k in R(3, 7)} | {('south', 'u5', k): (84, 60, 176, 172) for k in R(3, 32)} | {('south', 'u4', 6): (95, 95, 190, 175), ('south', 'a4', 6): (100, 66, 162, 180), ('south', 'u2', 6): (90, 40, 180, 180)}      # (hướng, đoạn, khung): (x0, y0, x1, y1) khung chữ nhật chứa thân người
DAN = {('south', c, k): 'Q' for c, K in {'a2': (4, 5), 'a3': (3, 4), 'a4': (2, 5, 6, 7), 'a5': (7, 8, 9), 'a7': (4, 5, 6), 'a8': (6,), 'a10': (5,), 'a15': (2,), 'u2': (6,), 'u4': (7, 8), 'u5': (3, 4, 5, 8, 9, 30, 31)}.items() for k in K} | {('north', c, k): 'Q' for c, K in {'a1': (1, 2), 'a2': (3, 4, 5, 6), 'a5': (7, 9, 10, 11, 12), 'a7': (7, 8, 9, 10, 11), 'a8': (6,), 'a10': (5,), 'a13': (6,), 'a18': (1,), 'u2': (6, 7), 'u4': (7, 8, 9, 10, 11)}.items() for k in K}      # khung -> thế khóa có thanh kiếm lành để dán lại (kiếm gốc bị vệt che hoặc bị cắt ở mép)
LE = 24      # lề thêm quanh khung 256x224 khi lưu
def tep(h, c, k): return f'{G}{c}/{h}_{SEED.get((h, c), 1)}/{k:02d}.png'
def nho(h, c, k):
    p = f'{G}{c}/do_{h}.json'
    if p not in _n: _n[p] = json.load(open(p))
    return _n[p].get(str(k))
_n = {}
def mot(v):
    h, c, k = v; a = np.array(Image.open(tep(h, c, k)).convert('RGBA')); a[a[..., 3] < 128] = 0; a[a[..., 3] > 0, 3] = 255; q = nho(h, c, k) or nho(h, c, 11 if c != 'u5' else 40); x, y, g, sai = q[0], q[1], q[2], q[4]; x, y, g = CHOT[h].get((c, k), (x, y, g)); goc = a.copy()
    yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]; u = math.radians(g); dx, dy = math.sin(u), -math.cos(u); s = (xx - x) * dx + (yy - y) * dy; t = abs((xx - x) * dy - (yy - y) * dx); kg = (s > -12) & (s < 68) & (t < 5.2) | (abs(s) < 4) & (t < 9)
    if k in VET[h].get(c, ()):
        al = a[..., 3] > 0; r = a[..., :3].astype(int); key = (r[..., 0] // 6) * 4096 + (r[..., 1] // 6) * 64 + r[..., 2] // 6; x0, y0, x1, y1 = HOP.get((h, c, k), (90, 66, 170, 180) if h == 'south' else (88, 96, 172, 214)); than = (xx >= x0) & (xx <= x1) & (yy >= y0) & (yy <= y1); lanh = (r[..., 2] >= r[..., 0] - 10); bad = al & ~than & ~kg
        for w in np.unique(key[al & lanh]):
            L, n = nd.label((key == w) & al, O); z = np.bincount(L.ravel(), minlength=n + 1); z[0] = 0
            for j in np.nonzero(z >= 14)[0]:
                m = L == j
                if (m & ~than & ~kg).sum() >= 4: bad |= m
        a[bad & ~kg] = 0; L, n = nd.label(a[..., 3] > 0, O); z = np.bincount(L.ravel(), minlength=n + 1); z[0] = 0; giu = np.zeros(n + 1, bool); giu[z.argmax()] = True; q_ = np.bincount(L[kg & (s > 6) & (s < 50)], minlength=n + 1); giu[q_ > 25] = True; a[~giu[L]] = 0
    else: L, n = nd.label(a[..., 3] > 0, O); z = np.bincount(L.ravel(), minlength=n + 1); z[0] = 0; a[z[L] < 40] = 0
    r = a[..., :3].astype(int); do_ = (r[..., 0] > 60) & (r[..., 1] < r[..., 0] * .45) & (r[..., 2] < r[..., 0] * .62) & (a[..., 3] > 0); a[do_, :3] = np.stack([r[do_].max(-1) * .46, r[do_].max(-1) * .4, r[do_].max(-1) * .72], -1).astype(np.uint8)      # áo choàng AI vẽ lót đỏ: về màu tím sẫm
    B = Image.new('RGBA', (a.shape[1] + 2 * LE, a.shape[0] + 2 * LE)); B.paste(Image.fromarray(a), (LE, LE))
    if (h, c, k) in DAN: b = np.array(B); b[LE:-LE, LE:-LE][kg & (s > 1)] = 0; K_ = dk.xoay(h, DAN[(h, c, k)], g); B = Image.new('RGBA', B.size); B.paste(K_, (round(x) + LE - 90, round(y) + LE - 90)); B.alpha_composite(Image.fromarray(b))
    os.makedirs(f'{G}{c}/sach_{h}', exist_ok=True); B.save(f'{G}{c}/sach_{h}/{k:02d}.png'); return c, k, [float(x), float(y), round(float(sai), 1), int(g)], list(q)
if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    h = sys.argv[1]; soi = len(sys.argv) > 2 and sys.argv[2] == 'soi'; j = 4 if soi else 2; C = sys.argv[j].split(',') if len(sys.argv) > j else sorted((c for c in os.listdir(G) if c[0] in 'au' and os.path.exists(tep(h, c, 20))), key=lambda c: (c[0], int(c[1:]))); T = [(h, c, k) for c in C for k in range(41) if os.path.exists(tep(h, c, k)) and (not soi or k in VET[h].get(c, ()))]
    with ProcessPoolExecutor(int(os.environ.get('NHAN', 10))) as ex: R_ = list(ex.map(mot, T, chunksize=2))
    if not soi:
        D = {}
        for c, k, q, d in R_: D.setdefault(c, []).append((k, q, d))
        for c, q in D.items(): json.dump({v[0]: [v[1][0], v[1][1], v[1][3]] for v in q}, open(f'{G}{c}/sach_{h}/kiem.json', 'w'))
        print(h, len(R_))
    else:
        o = (30, 20, 226, 224); w_, h_ = 196, 204; W = Image.new('RGB', (10 * w_, -(-len(R_) // 10) * 2 * h_), (64, 78, 60)); d = ImageDraw.Draw(W)
        for i, (c, k, q, _) in enumerate(R_):
            for m, f in enumerate((tep(h, c, k), f'{G}{c}/sach_{h}/{k:02d}.png')): a = Image.open(f).convert('RGBA'); a = a.crop(o if a.width == 256 else tuple(v + LE for v in o)); X, Y = i % 10 * w_, (i // 10 * 2 + m) * h_; W.paste(a, (X, Y), a)
            d.text((X + 2, Y - h_ + 2), f'{c}/{k} {q[0]:.0f},{q[1]:.0f},{q[3]} e{q[2]:.0f}', fill='yellow'); u = math.radians(q[3]); X0, Y0 = X + q[0] - 30, Y - h_ + q[1] - 20; d.line((X0, Y0, X0 + 55 * math.sin(u), Y0 - 55 * math.cos(u)), fill='red')
        W.save(sys.argv[3])
