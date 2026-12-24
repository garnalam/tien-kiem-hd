"""Chiêu 5 rìu nữ "Khai Thiên" bản 2 (user 24/12 chê bản 1 "nhạt nhòa, không lực; art nhân vật từ chiêu 3 cứ lạ lạ"). Người vẽ lại đúng trang phục gốc (rnu12/gen.py SU), bỏ viền trắng.
   Mỗi lần hai lưỡi chạm nhau thì khối hỗn độn sau lưng phình thêm một nấc; cô vặn người lấy đà, chỗ đánh tối sầm lại; MỘT nhát ngang: khựng khung, cảnh lệch đôi theo đường chém, hỗn độn vỡ làm hai,
   bình minh bùng ra từ khe, luồng lực vàng thổi địch bay xa. python tools/phac_riu_nu_khai2.py [khung,.. ảnh soi]"""
import sys; sys.path.insert(0, 'tools')
import phac_riu_nu_khai as k1
from phac_riu_nu_khai import *
from phac_riu_nu_khai import _k, _bong, _nhuom, _khung_dt, _ma
R12 = 'gen_ai/ket_qua/tho/rnu12/'; CX2, CY2 = 660, GY - 132
for _t in ('quet', 'thoi', 'canhq', 'honq'): _k[('h8', _t)] = [Image.open(f'{R12}d_{_t}/{f}').convert('RGBA') for f in sorted(os.listdir(f'{R12}d_{_t}'))]
GC, GD, GK = (f'../kn5/{q}/east_1' for q in ('g_chay', 'g_dau', 'g_khai'))
NU2 = lich([(GC, 4 + i, .036) for i in range(9)] + [(GD, k, g) for k, g in ((4, .05), (5, .05), (6, .05), (7, .05), (10, .055), (14, .06), (15, .09), (16, .06), (18, .07), (19, .05), (20, .055), (21, .05), (22, .05), (23, .05), (24, .05), (27, .05), (28, .05), (29, .05), (30, .06), (31, .05), (32, .05), (33, .05), (34, .05))]
           + [(GK, 3, .05), (GK, 4, .05)] + [(GK, k, .05) for k in range(5, 15)] + [(GK, 16, .06), (GK, 17, .06), (GK, 18, .06), (GK, 19, .06)] + [(GK, k, .085) for k in range(20, 26)] + [(GK, 26, .05), (GK, 27, .05)] + [(GK, k, .07) for k in range(28, 41)] + [(GK, 40, 9)])
def l2(b, k): return [s for s, q, i in NU2 if (q, i) == (b, k)][0]
C2_ = [l2(GD, 5), l2(GD, 16), l2(GD, 21), l2(GD, 31)]; DA_ = l2(GK, 4); CD2 = DA_ + .12; CAT2 = l2(GK, 16); DG = .1; TK2 = 4.5; CS2 = C2_ + [CD2]
def bai2(u): return u if u < CAT2 + .04 else CAT2 + .04 if u < CAT2 + .04 + DG else u - DG
DI2 = [(0, 'chay', 0)] + _ma([(FD, 1, .06), (FD, 2, .06), (FD, 3, .05), (FD, 4, .06), (FD, 5, .06), (FD, 7, .06)], C2_[0] - .125) + _ma([(FD, 8, .05), (FD, 9, .04), (FD, 10, .05), (FD, 11, .06), (FD, 12, .06)], C2_[1] - .06) + _ma([(FD, 13, .045), (FD, 14, .045), (FD, 16, .045), (FD, 17, .06), (FD, 19, .06), (FD, 20, .06), (FD, 22, .05)], C2_[2] - .09) \
    + _ma([(FD, 23, .06), (FD, 24, .045), (FD, 25, .045), (FD, 26, .07), (FD, 28, .05), (FD, 29, .05), (FD, 30, .05), (FD, 31, .05)], C2_[3] - .15) + _ma([(FD, 33, .11), (FD, 34, .05), (FB, 1, .05), (FB, 2, .06), (FB, 3, .06), (FB, 4, .1)], CD2) + _ma([(FB, 7, .1), (FB, 8, .1), (FB, 9, .09), (FB, 10, .06), (FB, 11, .06)] + [(FB, k, .06) for k in range(12, 32)] + [(FB, 33, .06), (FB, 34, .06), (FB, 35, .06), (FB, 36, 9)], CAT2 + .02)
XN2 = PC([0, .3, C2_[0], C2_[1] - .1, C2_[1], C2_[2] - .1, C2_[2], C2_[3] - .1, C2_[3], DA_, CAT2 - .05, CAT2 + .04, CAT2 + .3, 9], [396, 516, 548, 542, 562, 554, 578, 566, 590, 560, 548, 612, 624, 624])
XD2 = PC([0, C2_[0] - .1, C2_[0], C2_[0] + .16, C2_[1] - .04, C2_[1] + .14, C2_[2] - .04, C2_[2] + .16, C2_[3] - .05, C2_[3] + .15, CD2, CAT2 - .16, CAT2 + .04, CAT2 + .14, CAT2 + .36, CAT2 + .75, 9], [886, 752, 744, 776, 752, 784, 762, 796, 770, 806, 742, 758, 768, 850, 952, 996, 996])
ZD2 = PC([0, CAT2 + .04, CAT2 + .18, CAT2 + .36, 9], [0, 0, 56, 0, 0]); VET2 = [(C2_[1], GD, 16), (C2_[2] - .01, GD, 21), (C2_[3] - .01, GD, 31)]
DVO2 = [(q, tai(DI2, q + .001)) for q in (C2_[0] - .02, C2_[1] - .01, C2_[2] + .01, C2_[3] + .01)] + [(CD2, (FD, 32))]
THAY = {(GD, 5): (8, 140), (GD, 6): (8, 140), (GD, 21): (24, 126), (GD, 22): (24, 126), (GD, 23): (24, 126), (GD, 31): (34, 126), (GD, 32): (34, 126), (GD, 33): (34, 126), (GK, 16): (22, 166), (GK, 17): (22, 166), (GK, 18): (22, 166), (GK, 19): (22, 166), (GK, 20): (22, 166), (GK, 21): (22, 166)}


def _vg(a, x0): q = a.astype(int); g = (q[..., 3] > 0) & (q[..., 0] > 190) & (q[..., 1] > 130) & (q[..., 2] < 110); g[:, :x0] = False; return np.median(np.argwhere(g), 0)
def dang(b, k):      # dáng sạch: bỏ bụi và vệt AI vẽ quanh lưỡi rìu bằng đầu rìu của khung sạch cùng thế
    if ('dg', b, k) in _k: return _k[('dg', b, k)]
    if (b, k) == (GD, 16): im = dang(GD, 10)
    elif (b, k) in THAY:
        s, x0 = THAY[(b, k)]; a, c = np.array(anh(f'{N}{b}/{k:02d}.png')), np.array(anh(f'{N}{b}/{s:02d}.png')); dy, dx = np.round(_vg(a, x0 + 6) - _vg(c, x0 + 6)).astype(int); can = lambda q, x: np.median(np.nonzero((q[150:205, x - 5:x, 3] > 0) & (q[150:205, x - 5:x, 2] < 90))[0]); dy = int(round(can(a, x0) - can(c, x0 - dx))); c = np.roll(c, (dy, dx), (0, 1)); a[:, x0:] = c[:, x0:]; q = a.astype(int); Y, X = np.mgrid[:256, :256]; a[(X < x0) & (Y > 203) & (q[..., 0] > 200) & (q[..., 1] > 145) & (q[..., 2] > 105) & (q[..., 0] - q[..., 2] > 26)] = 0
        I, m = nd.label(a[..., 3] > 0, np.ones((3, 3))); z = np.bincount(I.ravel(), minlength=m + 1); z[0] = 0; a[I != z.argmax()] = 0; im = Image.fromarray(a)
    else: im = tach(b, k)[0]
    _k[('dg', b, k)] = im; return im
def nu(P, t, dx=0): b, k = tai(NU2, t); a = dang(b, k); m = .14 * np.exp(-max(0, t - CAT2) / .12) if t >= CAT2 else 0; dan(P, _nhuom(a, (255, 236, 170), m) if m > .03 else a, round(XN2(t) + dx) - 208, GY - 416)
_g = np.random.default_rng(11).normal(size=(3, 9))
def co_hon(t):      # khối hỗn độn phình thêm một nấc sau mỗi lần chạm, vọt quá một chút rồi lắng lại; lấy đà thì co rúm
    r = 0
    for c, d in zip(CS2, (.44, .2, .18, .18, .08)): w = t - c; r += d * (tron(w, 0, .11) * (1 + .5 * np.exp(-max(0, w - .1) / .07) * tron(w, .02, .1)))
    return r * (1 - .1 * tron(t, CAT2 - .26, CAT2 - .02))
def mat_na(sz, r, t):      # mép rách cuộn, không phải hình tròn dán
    h, w = sz; yy, xx = np.mgrid[:h, :w]; x, y = (xx - w / 2) / 122, (yy - h / 2 + 2) / 86; a = np.arctan2(y, x); d = np.hypot(x, y); n = sum(_g[0, i] * np.sin((i + 2) * a + _g[1, i] * 3 + (1.6 + .5 * i) * t) for i in range(7)) * .022; return np.clip((r - d + n) * 9, 0, 1)
def hon2(P, t):
    if not C2_[0] <= t < CAT2 + .5: return
    r = co_hon(min(t, CAT2)); im = noi2('honq', (t * (13 + 0 * t)) % 16); q = np.array(im).astype(float); m = mat_na(q.shape[:2], r, t); q[..., 3] *= m; c = np.clip((.16 - np.abs(m - .5)) * 5, 0, 1)[..., None] * (q[..., 3:] > 40); q[..., :3] = q[..., :3] * (1 - .75 * c) + np.array([226, 168, 62]) * .75 * c; im = Image.fromarray(q.clip(0, 255).astype('uint8'))
    if t < CAT2 + .02: quang(P, _nhuom(im, (30, 40, 90), .7), CX2, CY2, .8, 9); giua(P, im, CX2, CY2); return
    w = t - CAT2 - .02; d = 210 * tron(w, -.05, .42) ** .7; m = 1 - tron(w, .1, .46); giua(P, cat_ngang(im, True), CX2, round(CY2 - d), m); giua(P, cat_ngang(im, False), CX2, round(CY2 + d * .55), m)
def toi_cho(P, t):      # chỗ đánh tối sầm lúc lấy đà, sáng bừng lại ngay khi chém; chỉ quanh hai người
    m = .62 * tron(t, C2_[3], CAT2 - .12) * (1 - tron(t, CAT2, CAT2 + .1))
    if m < .02: return
    if 'toi' not in _k: yy, xx = np.mgrid[:720, :1280]; _k['toi'] = np.clip(1.15 - np.hypot((xx - CX2) / 400, (yy - CY2 - 20) / 270), 0, 1) ** .8
    P.alpha_composite(Image.fromarray(np.dstack([np.full((720, 1280), 6), np.full((720, 1280), 8), np.full((720, 1280), 26), 255 * m * np.minimum(1, _k['toi'])]).astype('uint8')))
def binh_minh(P, t):      # trời đất đầu tiên bùng ra từ khe chém, rồi khép lại
    w = t - CAT2 - .02
    if not 0 <= w < 1.02: return
    h = tron(w, -.04, .3); z = tron(w, .56, .98); q = np.array(noi2('canhq', 1 + (w * 10) % 14)).astype(float); H_, W_ = q.shape[:2]; yy, xx = np.mgrid[:H_, :W_]; y = (yy - 160) / (6 + 92 * h * (1 - z)); x = (xx - 128) / (125 - 30 * z); a = np.arctan2(y, x); n = sum(_g[2, i] * np.sin((i + 3) * a + 2 * i) for i in range(8)) * .016
    m = np.clip((1 - np.hypot(np.abs(x) ** 1.35, y) + n) * 6.5, 0, 1); q[..., 3] *= m * (1 - .6 * z) * np.clip((yy - 55) / 12, 0, 1) * np.clip((201 - yy) / 42, 0, 1) ** .8; s = .85 * np.exp(-w / .16) + .35 * z; q[..., :3] = q[..., :3] * (1 - s) + np.array([255, 246, 205]) * s; im = Image.fromarray(q.clip(0, 255).astype('uint8')); y0 = CY2 + 256 - 320; quang(P, _nhuom(im, (255, 206, 96), .6), CX2, y0, 1.1 * h * (1 - z), 12); giua(P, im, CX2, y0)
def duong_(P, t):      # đường chém sáng trắng dài khắp chỗ đánh
    w = t - CAT2
    if not 0 <= w < .5: return
    if 'dc' not in _k: yy, xx = np.mgrid[:40, :360]; u = np.abs(xx - 179.5) / 179.5; L = np.zeros((40, 360, 4)); L[..., :3] = (255, 252, 232); L[..., 3] = 255 * np.clip(3.4 * (1 - u ** 2.2) - np.abs(yy - 19.5) + .5, 0, 1); _k['dc'] = L
    q = _k['dc'].copy(); u = np.mgrid[:40, :360][1] / 360; q[..., 3] *= np.clip((tron(w, -.02, .05) * 1.3 - u) * 8, 0, 1); im = Image.fromarray(q.clip(0, 255).astype('uint8')); m = 1 - tron(w, .12, .5); quang(P, _nhuom(im, (255, 200, 70), .8), CX2 + 30, CY2, 1.5 * m, 7); giua(P, im, CX2 + 30, CY2, m)
def quet2(P, t, dx=0):      # vệt rìu khổng lồ quét từ sau lưng ra trước
    w = t - CAT2 + .035
    if not 0 <= w < .5: return
    a = noi2('quet', 5.5 * tron(w, .14, .5)); q = np.array(a).astype(float); u = np.mgrid[:256, :256][1] / 256; q[..., 3] *= np.clip((tron(w, -.02, .075) * 1.3 - u) * 6, 0, 1); q[..., 3] *= 1 - tron(w, .32, .5); im = Image.fromarray(q.clip(0, 255).astype('uint8')); x, y = XN2(CAT2 + .1) + dx + 40, GY - 78; quang(P, im, x, y, .8 * (1 - tron(w, .2, .5)), 9); giua(P, im, round(x), round(y))
def thoi2(P, t, dx=0):      # luồng lực thổi ngang về phía địch
    w = t - CAT2 - .02
    if not 0 <= w < .62: return
    a = noi2('thoi', 9.5 * tron(w, .08, .62)); q = np.array(a).astype(float); xx = np.mgrid[:256, :256][1]; u = xx / 256; q[..., 3] *= np.clip((tron(w, -.02, .12) * 1.35 - u) * 5, 0, 1) * np.clip((254 - xx) / 34, 0, 1) * (1 - tron(w, .36, .62)); im = Image.fromarray(q.clip(0, 255).astype('uint8')); x, y = 612 + 100 + 256 + dx, GY - 70; quang(P, im, x, y, .7 * (1 - tron(w, .2, .6)), 9); giua(P, im, round(x), y)
def cat_canh(P, t):      # cả khoảng sân quanh chỗ chém lệch đôi theo đường chém rồi khép lại
    w = t - CAT2
    if not 0 <= w < .5: return P
    m = 20 * tron(w, -.02, .04) * (1 - tron(w, .14, .5)); a = np.array(P); y0, y1, x0, x1 = 170, 640, 250, 1070; B = a[y0:y1, x0:x1]; h, l = B.shape[:2]; yy, xx = np.mgrid[:h, :l]; f = np.clip(1 - np.abs(yy + y0 - CY2) / np.where(yy + y0 < CY2, CY2 - y0, y1 - CY2), 0, 1) ** .6 * np.clip(np.minimum(xx, l - 1 - xx) / 150, 0, 1); d = np.where(yy + y0 < CY2, 1, -1) * m * f; a[y0:y1, x0:x1] = B[yy, np.clip(np.round(xx - d).astype(int), 0, l - 1)]; return Image.fromarray(a)
def cham2(j): return (XN2(CS2[j]) + XD2(CS2[j])) / 2 + (18 if j < 4 else -36), GY - (72, 60, 50, 50, 64)[j]
def vetx(P, t, dx=0):
    for i, (s, b, k) in enumerate(VET2):
        if 0 <= t - s < .3 and tach(b, k)[1] is not None: v = tach(b, k)[1]; m = 1 - tron(t - s, .08, .3); x, y = round(XN2(s) + dx) - 208, GY - 416; quang(P, v, x + v.width, y + v.height, m, 6); dan(P, v, x, y, m)
def nen2(P, t): toi_cho(P, t); hon2(P, t); binh_minh(P, t); duong_(P, t)


def pvp2(P, t):
    xn, xd = XN2(t), XD2(t); nen2(P, t); bong_dat(P, xn, 0); bong_dat(P, xd, ZD2(t)); thoi2(P, t); b, k = tai(DI2, t); n_ = .16 * np.exp(-(t - CAT2 - .03) / .07) if t > CAT2 + .03 else 0
    for i, (s, (b_, k_)) in enumerate(DVO2):
        if 0 <= t - s < .24 and b_ != 'chay' and tach(b_, k_)[1] is not None: v = _k.setdefault(('dv2', i), do_(ImageOps.mirror(tach(b_, k_)[1]))); dan(P, v, round(XD2(s)) - 2 * (v.width - 105), GY - 416, .85 * (1 - tron(t - s, .04, .24)))
    quet2(P, t)
    if b == 'chay': a, q = _khung_dt('chay', int(t * 24), 'west'); dan(P, a, round(xd) - 2 * q[0], GY - 2 * q[1])
    else: a = ImageOps.mirror(tach(b, k)[0]); a = _nhuom(a, (255, 248, 226), n_) if n_ > .02 else a; dan(P, a, round(xd) - 2 * (a.width - 105), round(GY - ZD2(t)) - 416)
    vetx(P, t); nu(P, t)
    for j, c in enumerate(CS2): x, y = cham2(j); lua3(P, 'no', t - c, x, y, .26, .9, 4)
    d = 1 - .5 * tron(t, CAT2 + .03, CAT2 + .08); mau_(P, xd, GY - ZD2(t) - 140, d, 1 - .5 * tron(t, CAT2 + .6, CAT2 + 1.1))


Q2 = [(0, 752), (1, 812), (2, 874), (1, 936)]
def pve2(P, t):
    dx = -8; nen2(P, t); bong_dat(P, XN2(t) + dx, 0); thoi2(P, t, dx); quet2(P, t, dx); D = []
    for j, (loai, x0) in enumerate(Q2):
        x = x0 + (1 - tron(t, 0, C2_[0] - .04)) * (120 + 24 * j) + 10 * np.sin(4.2 * t + 1.7 * j); z = 5 * abs(np.sin(6 * t + j)) if C2_[0] < t < CAT2 else 0.; pu = None; n_ = 0
        for i, c in enumerate(CS2):
            if (0, 1, 2, 3, 0)[i] == j or (i == 3 and j == 0): w = t - c; lao = tron(t, c - .22, c - .02) * (1 - tron(w, 0, .26)); x -= max(0, x0 - 748) * lao; z += 18 * np.sin(np.pi * np.clip((t - c + .22) / .22, 0, 1)) if j else 0; n_ = max(n_, .4 * np.exp(-w / .07) if w >= 0 else 0); x += 16 * tron(w, 0, .08) * (1 - tron(w, .1, .3)); pu = 2 + min(2, int(w / .08)) if 0 <= w < .24 else pu
        w = t - CAT2 - .03 - .025 * j
        if w > 0: n_ = .16 * np.exp(-w / .07); x += (104, 112, 116, 118)[j] * tron(w, 0, .5) ** .8; z = (74, 40, 92, 54)[j] * np.sin(np.pi * np.clip(w / (.42 + .04 * j), 0, 1)); pu = 2 + min(2, int(w / .12)) if w < .36 else 6 + min(3, int((w - .36) / .08))
        z = max(0, z); bong_dat(P, x, z, .9); a = quai(loai, int(t * 9 + j) % 4 if pu is None else pu, pu is not None); a = _nhuom(a, (255, 246, 214), n_) if n_ > .03 else a; dan(P, a, round(x) - 96, round(GY - z) - 130); D.append((x, GY - z - 104))
    vetx(P, t, dx); nu(P, t, dx)
    for j, c in enumerate(CS2): x, y = cham2(j); lua3(P, 'no', t - c, x + dx, y, .26, .9, 4)
    d = 1 - .66 * tron(t, CAT2 + .03, CAT2 + .08); e = 1 - .66 * tron(t, CAT2 + .6, CAT2 + 1.1)
    for x, y in D: mau_(P, x, y, d, e, 48)


def rung2(t):      # mỗi lần chạm nện nhẹ một nhịp, nhát chốt nện mạnh
    y = sum(2.2 * tron(t - c, 0, .05) * (1 - tron(t - c, .05, .2)) for c in C2_); w = t - CAT2; y += 7 * tron(w, 0, .06) * (1 - tron(w, .08, .5)); return 0, y
def khung2(k):
    ut = k * D3; hai = ut >= TK2; t = bai2(ut - TK2 if hai else ut); u = ut - TK2 if hai else ut; m = nen_map(); P = m.copy(); khach(P, 'moc_gay_nam', 5, int(ut * 12), round(332 - 26 * u), 430); khach(P, 'tho_dan_nu', 5, int(ut * 12), round(962 + 34 * u), 470, 1)
    (pve2 if hai else pvp2)(P, t); P = cat_canh(P, t); khach(P, 'thuy_truong_nu', 2, int(ut * 8), 1118, 600); dx, dy = (round(q) for q in rung2(t))
    if dx or dy: P = Image.fromarray(np.pad(np.array(P), ((12, 12), (12, 12), (0, 0)), mode='edge')[12 - dy:732 - dy, 12 - dx:1292 - dx])
    for q in HUD: P.paste(m.crop(q), q[:2])
    P = P.convert('RGB'); ImageDraw.Draw(P).text((400, 18), 'Đánh quái' if hai else 'Đánh người', font=F1, fill=(255, 224, 130), stroke_width=3, stroke_fill=(20, 12, 10)); return P
BM2 = R12 + 'bang_mau.png'
def bang2(V):      # 150 màu cảnh + 30 màu quái + 76 màu riêng của vàng, bình minh, hỗn độn
    q = V.quantize(150, method=0, dither=0).getpalette()[:450]
    for ds, n in ([(quai(j, 0, False), 10) for j in range(3)] + [(_k[('h8', 'canhq')][3], 34), (_k[('h8', 'thoi')][0], 26), (_k[('h8', 'honq')][0], 16)]): a = np.array(ds.convert('RGBA')); q += Image.fromarray(a[a[..., 3] > 200][:, :3][None]).quantize(n, method=0, dither=0).getpalette()[:3 * n]
    b = Image.new('P', (8, 8)); b.putpalette((q + [0] * 768)[:768]); b.save(BM2)
def khung2q(k): return khung2(k).quantize(palette=_k['bm2'] if 'bm2' in _k else _k.setdefault('bm2', Image.open(BM2)), dither=0)


if __name__ == '__main__':
    n = int(round(2 * TK2 / D3)); soi = len(sys.argv) > 2; I = [int(x) for x in sys.argv[1].split(',')] if soi else list(range(n))
    with ProcessPoolExecutor(6 if soi else 12) as ex:
        if not soi: V = Image.new('RGB', (1280, 720 * 20)); [V.paste(a, (0, 720 * j)) for j, a in enumerate(ex.map(khung2, np.linspace(10, n - 12, 20).astype(int).tolist()))]; bang2(V)
        L = list(ex.map(khung2 if soi else khung2q, I, chunksize=1 if soi else 4))
    if soi:
        print('cham', [round(c / D3) for c in C2_], 'da', round(DA_ / D3), 'cat', round(CAT2 / D3)); V = Image.new('RGB', (4 * 480, -(-len(L) // 4) * 380))
        for j, a in enumerate(L): V.paste(a.crop((300, 90, 1060, 690)).resize((480, 379), Image.LANCZOS), (j % 4 * 480, j // 4 * 380)); ImageDraw.Draw(V).text((j % 4 * 480 + 4, j // 4 * 380 + 354), str(I[j]), font=F2, fill='red')
        V.save(sys.argv[2])
    else:
        with ProcessPoolExecutor(2) as ex: list(ex.map(rn.luu, [(L, f'gen_ai/tong_hop/riu_nu_chieu5_phac2{e}.gif', ms) for e, ms in (('', 20), ('_cham', 60))]))
