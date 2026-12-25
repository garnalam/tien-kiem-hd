"""Kiếm nam, 5 chiêu theo kỹ thuật đại kiếm, bản phác chuyển động trên bản đồ thật. python tools/gif_kiem_nam_moi.py <1..5> [khung,khung ảnh soi]
Người + kiếm: tools/chieu_kiem_nam_moi.py; vị trí lưỡi từng khung: tools/do_kiem_nam.py. Ở đây chỉ xếp khung, uốn vệt theo đường lưỡi, đặt đối thủ."""
import os, sys, json, math; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image, ImageChops, ImageDraw
from scipy.interpolate import PchipInterpolator
from scipy import ndimage as nd
import gif_chieu_riu_nam as rn
from gif_chieu_riu_nam import dan, giua, co, em, F, _bong, _nhuom, _khung_dt, _dau
from phac_riu_nu_map import nen_map
MX, DT = 54.5, .03; X0, Y0 = 596, 556; _P = [None]; CAT = (225, 186, 1025, 590); FX, FY = 110, 196
C1, C2, C3, C4, C4B, C5 = 'c1/east_3', 'c2/east_2', 'c3/east_1', 'c4/east_2', 'c4b/east_2', 'c5/east_3'; SUAG = {(C5, 22): 336, (C5, 8): 330, (C5, 13): 165}
G = 'gen_ai/don_moi/kim_kiem_nam/moi/'; V = 'gen_ai/ket_qua/kim/lam_lai/kiem_nam/vet/'; _m = {}
def anh(p):
    if p not in _m: _m[p] = Image.open(p).convert('RGBA')
    return _m[p]
def nguoi(c, k):
    if (c, k) not in _m:
        a = np.array(anh(f'{G}{c}/{k:02d}.png')); L, n = nd.label(a[..., 3] > 0, np.ones((3, 3))); z = np.bincount(L.ravel(), minlength=n + 1); z[0] = 0; a[z[L] < 60] = 0
        t = nd.binary_opening((a[..., :3].min(-1) > 205) & (a[..., 3] > 0), np.ones((3, 3))); L, n = nd.label(t); z = np.bincount(L.ravel(), minlength=n + 1); z[0] = 0; t = nd.binary_dilation(z[L] > 45, np.ones((3, 3)), 2) & (a[..., :3].min(-1) > 150); a[t] = 0
        a = np.roll(a, ha(c, k), 0)
        if c == C4 and 6 <= k <= 22: a[FY + 1:] = 0
        _m[(c, k)] = Image.fromarray(a)
    return _m[(c, k)]
def ha(c, k):      # dời khung lên xuống cho chân (hoặc kiếm đang đạp / đang cắm) sát mặt đất
    if ('h', c, k) not in _m:
        x, y, g = kiem(c, k, 0); u = math.radians(g); d = 0
        if c == C4B: d = round(FY + 1 - max(y, y - math.cos(u) * 55)) if 6 <= k <= 20 else {23: 8, 24: 5}.get(k, 0)
        elif c == C4 and 6 <= k <= 22: d = 17
        elif c in (C1, C2, C5) or c == C3 and k not in (17, 18, 19, 20):
            a = np.array(anh(f'{G}{c}/{k:02d}.png'))[..., 3] > 0; yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]; dx, dy = math.sin(u), -math.cos(u); s_ = (xx - x) * dx + (yy - y) * dy; t_ = abs((xx - x) * dy - (yy - y) * dx); a &= ~((s_ > -6) & (s_ < 62) & (t_ < 11)); h = np.nonzero(a.sum(1) > 4)[0]; d = FY - 1 - int(h[-1])
        _m[('h', c, k)] = int(d)
    return _m[('h', c, k)]
def kiem(c, k, doi=1):      # (chắn tay x, y, góc) ở khung k
    if ('k', c) not in _m: _m[('k', c)] = json.load(open(f'{G}{c}/kiem.json'))
    q = _m[('k', c)][k]; return q[0], q[1] + (ha(c, k) if doi else 0), SUAG.get((c, k), q[5])
def chat(ten):      # nắn thẳng dải lụa AI vẽ: từng cột dời cho mép trên bằng nhau
    if ('c', ten) not in _m:
        f, x0, x1 = {'bac': ('bac_2_0', 44, 252), 'vang': ('kimbac_2_0', 34, 236)}[ten]; a = np.array(anh(f'{V}{f}.png')); L, n = nd.label(a[..., 3] > 0, np.ones((3, 3))); z = np.bincount(L.ravel(), minlength=n + 1); z[0] = 0; a[L != z.argmax()] = 0; o = []
        for x in range(x0, x1):
            y = np.nonzero(a[:, x, 3])[0]
            if len(y) > 5: c = a[y[0]:y[-1] + 1, x]; c = c[c[:, 3] > 0]; o.append(c[(np.arange(24) * len(c) / 24).astype(int)])
        o = np.stack(o, 1).astype(float); o[..., :3] = nd.gaussian_filter1d(o[..., :3], 7, axis=1, mode='nearest'); _m[('c', ten)] = o.astype(np.uint8)
    return _m[('c', ten)]


def vet(n1, n2, chieu, h, d, ten, det=1., day=.62, dai=1., W=330):      # dải uốn theo lưỡi: n1, n2 = (x, y, góc) đầu và cuối; chieu +1 thuận kim đồng hồ; det: độ dẹt khi quét ngang; đầu ở h, đuôi ở d
    g1, g2 = n1[2], n2[2]; g2 = g1 + ((g2 - g1) % 360 if chieu > 0 else -((g1 - g2) % 360)); T = chat(ten); o = np.zeros((W, W, 4), np.uint8); ox, oy = W // 2 - 110, W // 2 - 110
    n = 520; u = np.linspace(d, h, n); w = (u - d) / max(1e-6, h - d); g = np.radians(g1 + (g2 - g1) * u); sx, sy = np.sin(g), -np.cos(g); R = 56 * dai; m = 60; v = np.linspace(0, 1, m)
    cx, cy = n1[0] + (n2[0] - n1[0]) * u, n1[1] + (n2[1] - n1[1]) * u; be = day * np.minimum(1, (w / .8)) ** .75 * np.minimum(1, (1 - w) / .06 + .55)
    r = R * (1 - v[None] * be[:, None]); xx = cx[:, None] + sx[:, None] * r + ox; yy = cy[:, None] + sy[:, None] * r * det + oy; tu = np.clip((w * (T.shape[1] - 1)).astype(int), 0, T.shape[1] - 1); tv = np.clip((v * 24).astype(int), 0, 23)
    c = T[tv[None], tu[:, None]]; ix, iy = np.round(xx).astype(int), np.round(yy).astype(int); k = (ix >= 0) & (ix < W) & (iy >= 0) & (iy < W) & (be[:, None] > .02)
    o[iy[:, ::-1][k[:, ::-1]], ix[:, ::-1][k[:, ::-1]]] = c[:, ::-1][k[:, ::-1]]; return Image.fromarray(o), (ox, oy)
def mui(n, q, ten='vang', dai=1.):      # nhát đâm: mũi sáng thon dọc lưỡi, vượt khỏi mũi kiếm rồi rút lại; q 0..1
    x, y, g = n; g = math.radians(g); u = np.array((math.sin(g), -math.cos(g))); p = np.array((-u[1], u[0])); T = chat(ten); o = np.zeros((330, 330, 4), np.uint8); L0, L1 = 14 + 40 * em(q * 1.3), 56 + 40 * dai * min(1, q * 4) ; 
    if L1 <= L0 + 4: return None
    for s in np.linspace(L0, L1, 300):
        w = (s - L0) / (L1 - L0); b = 8.5 * (1 - q) ** .7 * min(1, w / .55) ** .8 * min(1, (1 - w) / .42)
        for t in np.linspace(-b, b, max(2, int(b * 5))): X, Y = np.round(np.array((x, y)) + u * s + p * t + 55).astype(int); o[Y, X] = T[min(23, int(abs(t) / 8.5 * 16)), int(w * (T.shape[1] - 1))]
    return Image.fromarray(o), (55, 55)


def L(c, *ks): return [(c, k, g) for k, g in ks]
# mỗi chiêu: khung (đoạn, khung, giây); đi: {thứ tự khung: mét}; nhát chém: (khung trước, khung chạm, chiều, dẹt, chất, dày, dài); đâm: khung chạm; trúng: (khung, kiểu, giây khựng, lớn)
CH = {
 1: dict(ten='Kim Quang Nhất Thiểm: thủ thấp chờ địch, một nhát duy nhất', bai=L(C1, (0, .16), (5, .05), (6, .05), (8, .07), (9, .1), (12, .12), (15, .12), (18, .12), (21, .1), (24, .06), (27, .06), (28, .1), (30, .16), (32, .2), (34, .2), (36, .1), (37, .08), (38, .08), (39, .08), (40, .6)),
      di=[(0, -2.1), (9, -2.1), (10, .9), (13, 1.15), (20, 1.15)], chem=[(9, 10, -1, .42, 'vang', .8, 1.42)], dam=[], trung=[(10, 'cat', .1, 1)]),
 2: dict(ten='Mai Hoa Kiếm Vũ: nắm giữa lưỡi, năm nhát đâm một hơi', bai=L(C2, (0, .12), (1, .05), (2, .05), (7, .05), (4, .09), (6, .05), (8, .05), (10, .04), (13, .1), (11, .045), (9, .045), (5, .09), (15, .05), (16, .05), (18, .06), (19, .06), (20, .05), (21, .05), (22, .07), (23, .16), (24, .06), (25, .08), (26, .14), (28, .16), (29, .1), (30, .08), (31, .08), (32, .6)),
      di=[(0, -2.1), (3, -1.7), (4, -1.3), (7, -1.15), (8, -.85), (10, -.8), (11, -.55), (14, -.35), (19, -.5), (20, .55), (27, .6)], chem=[(12, 14, -1, 1, 'bac', .4, 1.)], dam=[4, 8, 11, 20], trung=[(4, 'nhe', .05, 0), (8, 'nhe', .05, 0), (11, 'nhe', .05, 0), (14, 'nhe', .06, 0), (20, 'nga', .16, 1)]),
 3: dict(ten='Kiếm Khí Trảm: kéo lê kiếm, hất ngược, vác vai chém chốt', bai=L(C3, (0, .12), (3, .05), (4, .06), (6, .06), (8, .06), (9, .06), (11, .06), (12, .06), (14, .06), (15, .06), (16, .07), (18, .09), (19, .07), (20, .07), (21, .06), (22, .06), (24, .1), (25, .12), (26, .07), (28, .06), (29, .1), (30, .18), (31, .1), (32, .08), (33, .08), (34, .6)),
      di=[(0, -4.1), (2, -4.0), (10, -1.1), (11, -.75), (14, -.55), (18, -.4), (19, .3), (25, .35)], chem=[(10, 11, -1, 1, 'bac', .72, 1.15), (18, 19, 1, .8, 'vang', .7, 1.2)], dam=[], trung=[(11, 'hat', .09, 1), (19, 'dap', .16, 1)]),
 4: dict(ten='Ngự Kiếm Phi Tiên: đạp kiếm lướt, cắm kiếm đu người đá đôi', bai=L(C4B, (0, .1), (3, .05), (5, .05), (6, .06), (8, .05), (9, .06), (11, .06), (12, .06), (14, .06), (15, .06), (17, .05), (18, .05), (20, .05), (23, .07), (24, .06), (25, .05)) + L(C4, (3, .05), (5, .05), (6, .07), (8, .05), (9, .05), (10, .05), (11, .06), (13, .07), (15, .07), (18, .06), (20, .05), (21, .05), (22, .05), (23, .05), (25, .12), (26, .06), (28, .06), (29, .1), (30, .18), (32, .08), (33, .08), (34, .08), (36, .6)),
      di=[(0, -4.6), (3, -4.5), (12, -1.35), (13, -1.0), (18, -.75), (30, -.75), (31, -.5), (32, .15), (38, .2)], chem=[(12, 13, -1, 1, 'bac', .6, 1.), (31, 32, 1, .75, 'vang', .68, 1.15)], dam=[], trung=[(10, 'nhe', .04, 0), (13, 'nhe', .07, 0), (22, 'da', .1, 0), (32, 'nga', .16, 1)]),
 5: dict(ten='Vạn Kiếm Quy Tông: bài năm thế, mỗi thế một người thầy cùng ra kiếm', bai=L(C5, (0, .14), (4, .06), (6, .06), (7, .16), (8, .08), (10, .06), (12, .1), (13, .06), (14, .05), (15, .1), (17, .06), (18, .09), (20, .09), (22, .08), (23, .05), (25, .06), (26, .1), (27, .06), (28, .06), (30, .07), (31, .08), (32, .1), (33, .5), (38, .09), (38, .3), (39, .1), (40, .6)),
      di=[(0, -2.0), (3, -1.75), (5, -1.6), (6, -1.1), (9, -.75), (13, -.9), (15, -.2), (16, -.1), (22, -.3), (23, .6), (26, .6)], chem=[(4, 6, -1, .36, 'bac', .5, 1.), (7, 9, -1, 1, 'bac', .55, 1.05), (22, 23, 1, 1, 'vang', .85, 1.45)], dam=[15], trung=[(3, 'chan', .08, 0), (6, 'nhe', .06, 0), (9, 'nhe', .06, 0), (15, 'nhe', .08, 0), (23, 'nga', .22, 1)])}
class Chieu:
    def __init__(z, so):
        q = CH[so]; z.so = so; z.__dict__.update(q); z.S = np.r_[0, np.cumsum([b[2] for b in z.bai])]; z.PA = [(z.S[i], p) for i, _, p, _l in z.trung]; z.DI = PchipInterpolator([z.S[i] for i, _ in z.di] + [99], [x for _, x in z.di] + [z.di[-1][1]]); z.het = z.S[-1] + sum(p for _, p in z.PA)
        T = [z.S[i] for i, *_ in z.trung]; z.T = T; dau = T[0]; k = z.DI; KC = {'nhe': 2.4, 'hat': 2.0, 'da': 1.55, 'nga': 2.35, 'dap': 2.3, 'chan': 2.3, 'cat': 0}; pt = [(0, {2: 3., 3: 4., 4: 4., 5: 3.}.get(so, 5.2))]
        if so == 1: pt = [(0, 4.6), (T[0], .5), (T[0] + .3, -.45), (T[0] + .42, -.5), (T[0] + 1.1, -1.3)]
        else:
            pt += [(max(.05, dau - .02), float(k(dau)) + KC[z.trung[0][1]])]
            for j, (i, kieu, p, l) in enumerate(z.trung):
                x = pt[-1][1]; day_ = {'nhe': .22, 'chan': .3, 'hat': .3, 'da': .75, 'dap': 1.7, 'nga': 2.4, 'cat': 0}[kieu]; t0 = T[j]; t1 = min(T[j + 1] - .03 if j + 1 < len(T) else 99, t0 + {'nga': .55, 'dap': .5}.get(kieu, .16))
                if pt[-1][0] < t0 - .01: x = max(x, float(k(t0)) + KC[kieu]) ; pt += [(t0, x)]
                pt += [(t1, x + day_)]
        pt += [(98, pt[-1][1])]; a = np.array(pt); z.pt = a; z.DOI = PchipInterpolator(a[:, 0], a[:, 1]); c = [(0, 0)]
        for j, (i, kieu, p, l) in enumerate(z.trung):
            if kieu == 'hat': c += [(T[j], 0), (T[j] + .22, 150), (T[j] + .36, 158), (T[j + 1], 96), (T[j + 1] + .14, 0), (T[j + 1] + .24, 22), (T[j + 1] + .34, 0)]
            if kieu == 'nga': c += [(T[j], 0), (T[j] + .12, 62), (T[j] + .36, 0), (T[j] + .45, 12), (T[j] + .54, 0)]
        if so == 1: c += [(T[0] + .42, 0), (T[0] + .54, 26), (T[0] + .72, 0)]
        c += [(98, 0)]; a = np.array(c); z.CAO = PchipInterpolator(a[:, 0], a[:, 1])
    def that(z, u): return u + sum(p for th, p in z.PA if th < u - 1e-6)


def doi_thu(z, tau):      # dáng đối thủ theo đòn gần nhất
    j = max([i for i, t in enumerate(z.T) if tau >= t], default=-1)
    if z.so == 1 and j == 0:      # trúng mà chưa biết: chém nốt đường đao rồi mới khuỵu
        w = tau - z.T[0]
        if w < .42: return _khung_dt('j1', 4 if w < .06 else 12, 'west')
        w -= .42; return _dau('nga2', [3, 4, 5, 6, 7, 8, 9][min(6, int(w / .07))], 'west')
    if j < 0:
        d = z.T[0] - tau
        return _khung_dt('j1', max(0, min(4, int(4 - d / .055))), 'west') if d < .27 else _khung_dt('chay', int(tau * 26), 'west')
    w, k = tau - z.T[j], z.trung[j][1]
    if k == 'chan': return _khung_dt('j1', 5, 'west') if w < .05 else _dau('trung2', rn.TRUNG[min(10, 1 + int(w / .04))], 'west')
    if k == 'hat': return _dau('nga2', 3 if w < .06 else 4 if w < .3 else 5, 'west')
    if k in ('nga', 'dap'): return _dau('nga2', [3, 4, 5, 6, 7, 8, 9][min(6, int(w / .075))], 'west')
    return _dau('trung2', rn.TRUNG[min(10, int(w / .036))], 'west')
def _vang(a, k=.86, mo=.6):      # bóng thầy: nhuộm vàng, trong mờ, chân tan dần
    A = np.array(a).astype(float); l = np.clip(A[..., :3].mean(-1, keepdims=True) / 200, 0, 1); A[..., :3] = A[..., :3] * (1 - k) + k * (np.array([112, 52, 8]) * (1 - l) + np.array([255, 226, 120]) * l); y = np.arange(A.shape[0])[:, None]; A[..., 3] *= mo * np.clip((FY + 6 - y) / 30, .25, 1); return Image.fromarray(A.astype(np.uint8))
def tia(ds, t0, t, x, y, n, sd, v=1., len_=.32, huong=None):      # mạt thép vàng văng ra từ chỗ chạm
    w = t - t0
    if not 0 <= w < len_: return
    rg = np.random.default_rng(sd); mau = [(255, 252, 232), (255, 226, 130), (244, 170, 60), (222, 226, 246)]
    for i in range(n):
        g = rg.uniform(0, 6.283) if huong is None else rg.normal(huong, .42); s = rg.uniform(120, 430) * v; l = rg.uniform(.5, 1) * len_
        if w > l: continue
        q = w / l; px, py = x + math.cos(g) * s * (1 - (1 - q) ** 2) * l * 1.3, y + math.sin(g) * s * (1 - (1 - q) ** 2) * l * 1.3 + 260 * w * w; c = Image.new('RGBA', (max(1, round(7 * (1 - q))), 1), mau[rg.integers(4)] + (255,)); c = c.rotate(-math.degrees(g), expand=True) if c.width > 1 else c; ds.append(lambda c=c, px=px, py=py: giua(_P[0], c, px, py))
def sao(lon):      # tia chạm, bỏ viền đen
    if ('s', lon) not in _m: a = np.array(anh(V + ('cham_2_0.png' if lon else 'cham_1_0.png'))); a[a[..., :3].max(-1) < 105] = 0; _m[('s', lon)] = Image.fromarray(a)
    return _m[('s', lon)]
def canh_mai():      # hoa mai cắt thành năm cánh
    if 'mai' not in _m:
        a = np.array(anh(V + 'mai_2_0.png')); yy, xx = np.nonzero(a[..., 3]); cx, cy = (xx.min() + xx.max()) / 2, (yy.min() + yy.max()) / 2 + 4; y, x = np.mgrid[:128, :128]; g = (np.degrees(np.arctan2(x - cx, cy - y)) + 36) % 360; _m['mai'] = [Image.fromarray(np.where((g // 72 == i)[..., None], a, 0).astype(np.uint8)) for i in range(5)]
    return _m['mai']


def khung(a):
    so, k = a; z = _m.get(('z', so)) or _m.setdefault(('z', so), Chieu(so)); t = k * DT; tau, dung = rn._warp(t, z.PA); i = min(len(z.bai) - 1, int(np.searchsorted(z.S, tau, 'right')) - 1); c, f, _ = z.bai[i]; im = nguoi(c, f); xm = lambda v: X0 + float(z.DI(v)) * MX; x = xm(tau); P = nen_map().copy(); rung = 0; nen, giu, tren = [], [], []; _P[0] = P
    ox, oc = X0 + float(z.DOI(tau)) * MX, float(z.CAO(tau)); d, q = doi_thu(z, tau); d = d.copy()
    lech = lambda c_, f_: 0      # các đoạn cùng gốc chân
    giua(P, _bong(im, .3), x + 2 * (128 - FX), Y0 + 4); giua(P, _bong(d, .3 - .12 * min(1, oc / 90)), ox, Y0 + 5)
    # bóng các người thầy (chiêu 5)
    if so == 5:
        CHO = [(-1.25, -24, 0), (.1, -10, 1), (-.45, -62, 0), (-.5, -60, 1), (.95, -36, 1)]; MO = [3, 6, 9, 11, 15]; hop0, hop1 = z.S[22] + .1, z.S[22] + .46
        for j, (dx, dy, lat) in enumerate(CHO):
            w = tau - z.S[MO[j]] + .1
            if w <= 0 or tau > hop1: continue
            h = em((tau - hop0) / (hop1 - hop0)); g = _vang(im, 1., .88 * em(w / .12) * (1 - .5 * h)); g = g.transpose(Image.FLIP_LEFT_RIGHT) if lat else g; gx, gy = (2 * ox - x + dx * MX if lat else x + dx * MX) * (1 - h) + x * h, Y0 + dy * (1 - h); nen.append((dy, lambda g=g, gx=gx, gy=gy, l_=256 - FX if lat else FX: dan(P, g, gx - 2 * l_, gy - 2 * FY)))
    # vệt chém
    for m, (i0, i1, ch, det, ten, day, dai) in enumerate(z.chem):
        T0 = z.S[i1]; w = t - z.that(T0); h = 0 if tau < T0 else .7 if w < .02 else 1; keo = .3 if z.trung[-1][0] == i1 else .2; dd = 0 if w < .05 else em((w - .05) / keo)
        if h <= 0 or dd >= .96: continue
        n1 = kiem(*z.bai[i0][:2]); n2 = kiem(*z.bai[i1][:2]); xa = xm(T0); n1 = (n1[0] + (xm(z.S[i0]) - xa) / 2 * .4, n1[1], n1[2]); b, (vx, vy) = vet(n1, n2, ch, h, dd, ten, det, day * (1 - .55 * dd), dai); giu.append(lambda b=b, xa=xa, vx=vx, vy=vy: dan(P, b, xa - 2 * (FX + vx), Y0 - 2 * (FY + vy)))
        if so == 5 and i1 != 23 and w < .22:
            for j, (dx, dy, lat) in enumerate(CHO):
                if tau >= z.S[MO[j]]: bb = b.transpose(Image.FLIP_LEFT_RIGHT) if lat else b.copy(); bb.putalpha(bb.split()[3].point(lambda v_: int(v_ * .6))); nen.append((dy + .1, lambda bb=bb, dy=dy, x_=(2 * ox - xa if lat else xa) + dx * MX, l_=b.width - FX - vx if lat else FX + vx, vy=vy: dan(P, bb, x_ - 2 * l_, Y0 + dy - 2 * (FY + vy))))
    for i1 in z.dam:
        w = t - z.that(z.S[i1]); lon = z.trung[-1][0] == i1; e = .3 if lon else .17
        if 0 <= w < e:
            r = mui(kiem(*z.bai[i1][:2]), w / e, 'vang' if lon else 'bac', 1.5 if lon else .7)
            if r: b, (vx, vy) = r; giu.append(lambda b=b, xa=xm(z.S[i1]), vx=vx, vy=vy: dan(P, b, xa - 2 * (FX + vx), Y0 - 2 * (FY + vy)))
    # chiêu 1: ánh thép chạy dọc lưỡi lúc nín thở; đường cắt hiện muộn trên địch
    if so == 1:
        w = tau - z.S[6]
        if 0 <= w < .32: n = kiem(C1, 15); u = math.radians(n[2]); r = 6 + 50 * w / .32; s = co(sao(0), .26 + .22 * math.sin(math.pi * w / .32)); tren.append(lambda: giua(P, s, x + 2 * (n[0] + math.sin(u) * r - FX), Y0 + 2 * (n[1] - math.cos(u) * r - FY)))
        w = tau - z.T[0] - .4
        if 0 <= w < .26:
            r = mui((0, 0, 97), w / .26, 'vang', 2.4); b = r[0]; tren.append(lambda: dan(P, b, ox - 2 * (55 + 55), Y0 - 84 - oc - 2 * 55)); rung = 9 * math.exp(-w / .07)
            if w < .07: d = _nhuom(d, (255, 236, 170), .55)
        tia(tren, z.that(z.T[0] + .4), t, ox, Y0 - 76, 34, 5, 1.15, .42)
    # chiêu 2: mỗi nhát đâm mở một cánh mai sau lưng địch, nhát cuối trọn đóa rồi cánh bay
    if so == 2:
        tk = z.that(z.T[4]); mx, my = (ox if t < tk else X0 + float(z.DOI(z.T[4])) * MX), Y0 - 96
        for j, p in enumerate(canh_mai()):
            w = t - z.that(z.T[j]); r = t - tk
            if w < 0: continue
            g = math.radians(72 * j); n_ = 14 * (1 - em(w / .12)) ; x_, y_, mo = mx + math.sin(g) * n_ * 3, my - math.cos(g) * n_ * 3, em(w / .08) * .95; pp = _nhuom(p, (255, 250, 226), .85 * (1 - em(w / .16)))
            if r > .3: v = (r - .3) / .5; x_ += (60 + 230 * v) * v * (1 + .25 * math.sin(g)); y_ += -math.cos(g) * 90 * v - 26 * v; mo *= 1 - em((v - .3) / .7); pp = pp.rotate(-150 * v * (1 if j % 2 else -1), Image.NEAREST, center=(64 + 34 * math.sin(g), 64 - 34 * math.cos(g)))
            if mo > .02: nen.append((0, lambda pp=pp, x_=x_, y_=y_, mo=mo: giua(P, pp, x_, y_, mo)))
    # chiêu 3: mũi kiếm cày mặt sân tóe lửa
    if so == 3 and 2 <= i <= 10:
        n = kiem(c, f); u = math.radians(n[2]); hx, hy = x + 2 * (n[0] + math.sin(u) * 54 - FX), Y0 + 2 * (n[1] - math.cos(u) * 54 - FY)
        for j in range(5): tia(tren, t - .03 - .045 * j, t, hx - 13 * j, hy, 12, (k - j) * 7, 1.7, .34, math.pi + .55)
    if so == 4 and 3 <= i <= 11:
        for j in range(4): tia(tren, t - .03 - .05 * j, t, x + 70 - 18 * j, Y0 - 6, 8, (k - j) * 5, 1.4, .3, math.pi + .4)
    for j, (i1, kieu, p, lon) in enumerate(z.trung):
        w = t - z.that(z.S[i1]); hx = X0 + float(z.DOI(z.S[i1])) * MX - (10 if kieu != 'cat' else 0); hy = Y0 - (116 if kieu == 'da' else 74) - float(z.CAO(z.S[i1]))
        if so == 1: 
            if 0 <= w < .12: rung = 7
            continue
        if 0 <= w < .06: d = _nhuom(d, (255, 236, 170), .5)
        if 0 <= w < .16: s = co(sao(lon), (.72 if lon else .42) * (.7 + .3 * min(1, w / .05))); tren.append(lambda s=s, hx=hx, hy=hy, w=w: giua(P, s, hx, hy, 1 - em((w - .06) / .1)))
        tia(tren, z.that(z.S[i1]), t, hx, hy, 40 if lon else 14, 11 + j, 1.25 if lon else .8, .45 if lon else .28); rung = max(rung, (16 if lon else 5) * math.exp(-max(0, w) / .08) if w >= 0 else 0)
    for _, g in sorted(nen, key=lambda v_: v_[0]): g()
    r_ = 3 * (-1) ** k if dung else 0
    truoc = so in (4,) and i >= 40
    dan(P, d, ox + r_ - 2 * q[0], Y0 - oc - 2 * q[1])
    for g in giu: g()
    dan(P, im, x - 2 * FX, Y0 - 2 * FY)
    for g in tren: g()
    P = ImageChops.offset(P, round(rung * (-1) ** k), round(rung * .5 * (-1) ** (k // 2))) if rung >= 1 else P
    P = P.crop(CAT).convert('RGB'); D = ImageDraw.Draw(P); D.rectangle((0, 0, 14 + D.textlength(z.ten, font=F) + 10, 32), fill=(24, 22, 30)); D.text((12, 5), z.ten, font=F, fill=(255, 232, 170)); return P
def bang_mau():      # một bảng màu chung cho cả ảnh động, ưu tiên màu nhân vật và vệt kiếm hơn nền sân
    if 'bm' not in _m:
        rg = np.random.default_rng(1); px = lambda im: (lambda q: q[q[:, 3] > 0][:, :3])(np.array(im).reshape(-1, 4)); lay = lambda q, n: q[rg.integers(len(q), size=n)]; h = np.concatenate([px(nguoi(C5, k)) for k in (0, 12, 20, 25)]); dd = np.concatenate([px(_khung_dt('j1', k, 'west')[0]) for k in (0, 3, 5)]); vv = np.concatenate([chat(t).reshape(-1, 4)[:, :3] for t in ('bac', 'vang')])
        q = np.concatenate([lay(np.array(nen_map().crop(CAT)).reshape(-1, 4)[:, :3], 30000), lay(h, 24000), lay(dd, 20000), lay(vv, 12000), lay(px(_vang(nguoi(C5, 20), 1.)), 6000), lay(px(anh(V + 'mai_2_0.png')), 7000), np.repeat(np.array([[24, 22, 30], [255, 232, 170], [255, 255, 255], [0, 0, 0]]), 250, 0)]).astype(np.uint8); _m['bm'] = Image.fromarray(q[None]).quantize(255, method=Image.Quantize.MAXCOVERAGE if 0 else Image.Quantize.MEDIANCUT, kmeans=3)
    return _m['bm']
def khung_gif(a): return khung(a).quantize(palette=bang_mau(), dither=0)


if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    so = int(sys.argv[1]); z = Chieu(so); n = int(z.het / DT); soi = len(sys.argv) > 2; I = [int(x) for x in sys.argv[2].split(',')] if soi else range(n); print(so, n, 'khung', round(z.het, 2), 'giây; trúng ở', [round(z.that(v) / DT) for v in z.T])
    with ProcessPoolExecutor(3) as ex: A = list(ex.map(khung if soi else khung_gif, [(so, min(k, n - 1)) for k in I]))
    if soi:
        w, h = A[0].size; W = Image.new('RGB', (4 * 480, -(-len(I) // 4) * 242))
        for j, a in enumerate(A): W.paste(a.resize((480, 242), Image.LANCZOS), (j % 4 * 480, j // 4 * 242)); ImageDraw.Draw(W).text((j % 4 * 480 + 440, j // 4 * 242 + 4), str(I[j]), fill='red')
        W.save(sys.argv[3])
    else: rn.luu((A, f'gen_ai/tong_hop/kiem_nam_moi{so}.gif', 30))
