"""Ảnh động 5 chiêu Kim giáo nam, 3 hướng, số đo theo máy quay thật. python tools/gif_chieu_giao_nam.py 1 [khung soi]"""
import sys; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image, ImageDraw
from gif_chieu_kiem_nam import doc, dan, bong, F, DT, NG, SA, HU, HG
KQ = 'gen_ai/ket_qua/kim/'
# chiêu 1: khung phóng, quãng lướt (m), mũi giáo lúc phóng (điểm ảnh từ chân), tâm ba vòng mây (điểm ảnh từ chỗ đứng đầu), độ cao tâm vòng
XV = {'east': (10, 5.0, (94, -17), [(112, -42), (172, -42), (232, -42)], 42), 'south': (11, 5.0, (-2, 40), [(0, 48), (0, 86), (0, 124)], 40), 'north': (10, 5.0, (-1, -114), [(0, -124), (0, -161), (0, -198)], 40)}
LUOT = .20
_xv = {}


def xuyen_van(P, h, X, Y, t):
    if not _xv:
        nho = lambda a: a.resize((round(a.width * .8), round(a.height * .8)), 0); K = KQ + 'xuyen_van/'
        for n, b in (('ngang', range(5, 14)), ('doc', range(4, 12))): a = doc(K + n + '_tan/*.png'); _xv[n] = ([nho(x) for x in doc(K + n + '_khep/*.png')[:8][::-1]], [nho(a[i]) for i in b])
        _xv['m'] = (doc(K + 'mui_bay/*.png')[:8], doc(K + 'mui_tan/*.png')[1:11])
    f, c, g, s0 = B[h]; hx, hy = HG[h]; G_ = NG if hx else SA; kp, XX, (mx, my), V, H = XV[h]; t0 = s0[kp]; cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0)
    di = lambda v: XX * (1 - (1 - min(1, max(0, v / LUOT))) ** 1.5); u = t - t0; x, y = X + hx * di(u) * G_, Y + hy * di(u) * G_
    mo, vo = _xv['ngang' if hx else 'doc']; ta = lambda i: next((k * .005 for k in range(400) if (mx + di(k * .005) * NG / 2 >= V[i][0] if hx else (my + hy * di(k * .005) * SA / 2 - V[i][1]) * hy >= 0)), LUOT + .03)
    def vong(i):      # vòng mây: nở ra báo đường đâm, mũi giáo tới thì bung thành cuộn mây
        v = t - (t0 - .50 + i * .12); w = u - ta(i); k = int(w * 17); im = vo[k] if w >= 0 and k < len(vo) else mo[min(7, int(v * 28))] if 0 <= v and w < 0 else None
        if im is None: return
        dan(P, im, X + V[i][0] * 2 - im.width, Y + V[i][1] * 2 - im.height)      # luôn ở sau người: không che mặt, che giáo
    def mui():      # gió rít quanh mũi giáo: theo giáo lúc lướt, lướt xong thì phóng tiếp ra trước rồi tan
        if u < .02: return
        w = u - LUOT - .04; n = int(w * 22); d = di(u); im = _xv['m'][0][int(u * 24) % 8] if w < 0 else _xv['m'][1][n] if n < 10 else None
        if im is None: return
        d2 = 0 if w < 0 else 1.6 * (1 - (1 - min(1, w / .4)) ** 2); dai = 60 + d * G_ / 2 + 400 * (w > 0); q = np.array(im); q[np.arange(208)[None] < 200 - dai + (np.arange(96) * 37 % 45)[:, None], 3] = 0; im = Image.fromarray(q)      # đuôi gió so le, không cắt thẳng
        a, b = x + mx * 2 + hx * d2 * G_, y + my * 2 + hy * d2 * G_
        if hx: dan(P, im, a - 400, b - 96)
        else: im = im.rotate(-90 if hy > 0 else 90, expand=True); dan(P, im, a - 96, b - 400 if hy > 0 else b - 16)
    def ma():
        for i in (2, 1):
            v = u - i * .05
            if v > .0 and u < LUOT + .12: dan(P, bong(f[cur]), X + hx * di(v) * G_ - c[0] * 2, Y + hy * di(v) * G_ - c[1] * 2, .42 - i * .12)
    for i in (2, 1, 0): vong(i)
    mui(); ma(); dan(P, f[cur], x - c[0] * 2, y - c[1] * 2)


# chiêu 2: khung dộng cán, chỗ cán chạm đất (điểm ảnh), các chùm giáo (hình, độ cao còn chìm, tới trước m, lệch bên m, đợt)
TL = {'east': (7, (37, 0), [('b', 0, 5.2, -2.0, 2), ('a', 3, 3.8, -1.1, 1), ('c', 0, 7.0, -.1, 2), ('a', 4, 2.5, 0, 0), ('b', 3, 4.3, 1.1, 1), ('a', 0, 5.7, 2.3, 2)]),
      'south': (9, (-17, 1), [('a', 4, 2.9, 0, 0), ('b', 3, 4.6, -1.2, 1), ('a', 3, 4.8, 1.2, 1), ('a', 0, 6.4, -2.2, 2), ('b', 0, 6.5, 2.2, 2), ('c', 0, 7.4, 0, 2)]),
      'north': (8, (-21, -4), [('c', 0, 6.6, 0, 2), ('b', 0, 5.6, -2.2, 2), ('a', 0, 5.5, 2.2, 2), ('a', 3, 4.1, -1.2, 1), ('b', 3, 3.9, 1.2, 1), ('a', 4, 2.4, 0, 0)])}
DOT = (.10, .26, .46)
_tl = {}


def thuong_lam(P, h, X, Y, t):
    K = KQ + 'thuong_lam/'
    if not _tl:
        for n in 'abc': _tl[n] = (doc(K + n + '_thut/*.png'), doc(K + n + '_vo/*.png'))
        a = doc(K + 'nut_tan/*.png'); _tl['n'] = (doc(K + 'nut_mo/*.png'), [a[i] for i in (0, 1, 4, 7, 8)])
    f, c, g, s0 = B[h]; hx, hy = HG[h]; kp, (bx, by), V = TL[h]; cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0); u = t - s0[kp]
    vt = lambda tr, be: (X + (tr * hx + be * abs(hy)) * NG, Y + (tr * hy + be * abs(hx)) * SA)
    def nut(x, y, v, to):      # vết nứt sáng trên đất, đợt sau rộng hơn
        m, tan = _tl['n']; k = int(v * 34); im = None
        if v < 0: return
        if k < 8 - to: im = m[8 - k]
        elif v < .42: im = m[to]
        elif to < 2 and int((v - .42) * 14) < 5: im = tan[int((v - .42) * 14)]
        elif to >= 2 and to + int((v - .42) * 16) < 9: im = m[to + int((v - .42) * 16)]
        if im: dan(P, im, x - 144, y - 76)
    def chum(n, ch, x, y, v):      # chùm bóng giáo vọt từ đất lên; đợt gần thụt lại xuống đất, đợt cuối tan thành bụi vàng
        th, vo = _tl[n]; k = int(v * 42); im = None
        if v < 0: return
        if k < 8 - ch: im = th[8 - k]
        elif ch == 0: j = int((v - .28) * 20) + 1; im = vo[max(0, j)] if j < 17 else None
        elif v < .40: im = th[ch]
        elif ch + int((v - .40) * 24) < 9: im = th[ch + int((v - .40) * 24)]
        if im: dan(P, im, x - 144, y - 288)
    nut(X + bx * 2, Y + by * 2, u, 3)
    for n, ch, tr, be, d in V: nut(*vt(tr, be), u - DOT[d] + .05, 1 if n == 'c' else max(3, ch))
    nguoi = lambda: dan(P, f[cur], X - c[0] * 2, Y - c[1] * 2)
    if hy > 0: nguoi()
    for i, (n, ch, tr, be, d) in enumerate(V):
        chum(n, ch, *vt(tr, be), u - DOT[d] - (be + 2) * .012)
    if hy <= 0: nguoi()


# chiêu 3: khung buông giáo, khung bắt giáo, tâm giáo lúc buông / lúc bắt (điểm ảnh từ chân), điểm xa nhất (m), độ vồng đường về (m ngang, m dọc)
HT = {'east': (7, 19, (66, -36), (17, -58), 7.0, (0, 2.6)), 'south': (8, 20, (16, 30), (-16, -47), 7.2, (-3.2, 0)), 'north': (9, 19, (-10, -84), (8, -68), 6.6, (3.2, 0))}
BAY, XOAY, CAO = .26, .50, 30      # giây bay đi, giây xoay tại chỗ; độ cao giáo (điểm ảnh)
_ht = {}


def hoi_thuong(P, h, X, Y, t):
    if not _ht:
        K = KQ + 'giao_bay/'; _ht.update(g=Image.open(K + 'giao.png').convert('RGBA'), x=doc(K + 'x1/*.png')[1:10], m=doc(K + 'gio_mo/*.png')[:8][::-1], q=doc(K + 'gio_quay/*.png')[:12], t=doc(K + 'gio_tan/*.png')[1:11], r=doc(K + 'vet_bay/*.png')[:8], e=doc(K + 'vet_tan/*.png')[1:11])
    f, c, g, s0 = B[h]; hx, hy = HG[h]; k0, k1, a0, a1, xa, (vx, vy) = HT[h]; cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0); u = t - s0[k0]; Tb = s0[k1] - s0[k0]
    dx, dy = X + hx * xa * NG, Y + hy * xa * SA; px, py = dx, dy - CAO * 2; goc = {'east': 0, 'south': -90, 'north': 90}[h]
    def cho(v):      # tâm cây giáo
        if v < BAY: k = v / BAY; return X + a0[0] * 2 + (px - X - a0[0] * 2) * k, Y + a0[1] * 2 + (py - Y - a0[1] * 2) * k
        if v < BAY + XOAY: return px, py
        k = min(1, (v - BAY - XOAY) / (Tb - BAY - XOAY)); k = k * k * (3 - 2 * k) * .5 + k * .5; qx, qy = X + a1[0] * 2, Y + a1[1] * 2; b = 4 * k * (1 - k); return px + (qx - px) * k + vx * NG * b, py + (qy - py) * k + vy * SA * b
    hinh = lambda v: _ht['x'][(3 + int((v - Tb) * 34)) % 9]      # lúc về tới tay thì giáo dựng đứng, đúng thế cầm
    def gio():      # xoáy gió dẹt trên đất ở cuối đường bay
        v = u - BAY + .10; n = int(v * 26)
        if v < 0: return
        im = _ht['m'][n] if n < 8 else _ht['q'][(n - 8) % 12] if v < XOAY + .14 else None
        if im is None: j = int((v - XOAY - .14) * 22); im = _ht['t'][j] if j < 10 else None
        if im: dan(P, im, dx - im.width, dy - im.height)
    def duoi(im, v):      # vệt gió chỉ dài tới chỗ buông tay, không chạm mặt người
        (x0, y0), (x, y) = cho(0), cho(v); q = np.array(im); q[:, :max(0, int(200 - 46 - (abs(x - x0) if hx else abs(y - y0)) / 2)), 3] = 0; return Image.fromarray(q)
    def giao():
        if u < 0 or t >= s0[k1]: return
        x, y = cho(u)
        if u < BAY:
            r = duoi(_ht['r'][int(u * 30) % 8], u).rotate(goc, expand=True); dan(P, r, x - r.width - hx * 100, y - r.height - hy * 100)
            a = _ht['g'].rotate(goc, expand=True); dan(P, a, x - a.width, y - a.height); return
        for i in (2, 1):
            if u - i * .045 > BAY + XOAY: a = hinh(u - i * .045); bx, by = cho(u - i * .045); dan(P, bong(a), bx - a.width, by - a.height, .42 - i * .12)
        a = hinh(u); dan(P, a, x - a.width, y - a.height)
        n = int((u - BAY) * 30)
        if n < 10: r = duoi(_ht['e'][n], BAY).rotate(goc, expand=True); dan(P, r, x - r.width - hx * 100, y - r.height - hy * 100)
    gio(); sau = hy < 0
    if sau: giao()
    dan(P, f[cur], X - c[0] * 2, Y - c[1] * 2)
    if not sau: giao()


# chiêu 4: chỗ đáp (m), mũi giáo lúc cắm và tâm vòng nổ (điểm ảnh từ chân), góc lao
TT = {'east': (5.0, (38, 2), (17, 0), 20), 'south': (5.6, (0, 25), (0, 8), 0), 'north': (5.6, (-12, -6), (0, -4), 0)}
CAOV, LEN = 760, .17      # độ cao bay khỏi màn hình (điểm ảnh hình lớn), giây vút lên
_tt = {}


def thien_truy(P, h, X, Y, t):
    if not _tt:
        K = KQ + 'thien_truy/'; s = [im.crop((0, 14, 80, 176)) for im in doc(K + 'sao_bay/*.png')[:3]]
        _tt.update(s=s, e=[im.crop((0, 14, 80, 176)) for im in doc(K + 'sao_tan/*.png')[1:10]], m=doc(K + 'vong_mo/*.png')[:8][::-1], q=doc(K + 'vong_quay/*.png')[:12], n=doc(K + 'no_mo/*.png')[:8][::-1], t=doc(K + 'no_tan/*.png')[1:13])
    f, c, g, s0 = B[h]; hx, hy = HG[h]; xa, (mx, my), (tx, ty), goc = TT[h]; cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0); tl, td, tn = s0[7], s0[10], s0[15]
    dx, dy = X + hx * xa * NG, Y + hy * xa * SA; x, y, an = X, Y, False
    if tl <= t < td: k = (t - tl) / LEN; y = Y - CAOV * k ** 1.3; an = k > 1.15
    elif td <= t < tn: k = 1 - (t - td) / (tn - td); x, y = dx - hx * CAOV * .36 * k, dy - CAOV * k
    elif t >= tn: x, y = dx, dy
    u = t - tn; cx, cy = dx + tx * 2, dy + ty * 2
    def sao(im, px, py, g_, mo=1.):      # đuôi sao băng, mũi ở (px, py)
        W = Image.new('RGBA', (400, 400)); W.paste(im, (160, 200 - (im.height - 4))); dan(P, W.rotate(g_, center=(200, 200)), px - 400, py - 400, mo)
    v = t - tl - .10; n = int(v * 34)
    if v > 0 and u < .10: im = _tt['m'][n] if n < 8 else _tt['q'][int(v * 26) % 12]; dan(P, im, cx - im.width, cy - 2 * 58)
    def no(truoc):      # vương miện lưỡi sáng: nửa sau vẽ trước người, nửa trước vẽ sau
        if u < 0: return
        n = int(u * 38); j = int((u - 8 / 38 - .10) * 17); im = _tt['n'][n] if n < 8 else _tt['n'][7] if j < 0 else _tt['t'][j] if j < 12 else None
        if im is None: return
        a = np.array(im); a[(slice(0, 127) if truoc else slice(127, None)), :, 3] = 0; dan(P, Image.fromarray(a), cx - im.width, cy - 2 * 127)
    no(False)
    if tl <= t < td and not an: sao(_tt['s'][int(t * 30) % 3], x, y - 190, 180, .85)
    if td <= t < tn: sao(_tt['s'][int(t * 30) % 3], x + mx * 2 - 6 * hx, y + my * 2 - 30, goc)
    if u >= 0 and int(u * 24) < 9: sao(_tt['e'][int(u * 24)], dx + mx * 2, dy + my * 2, goc)
    if not an: dan(P, f[cur], x - c[0] * 2, y - c[1] * 2)
    no(True)


# chiêu 5: khung giơ giáo, khung chĩa giáo, chỗ nổ (ngang m, sâu m)
KL = {'east': (5, 13, (7.3, 0)), 'south': (5, 15, (1.3, 7.2)), 'north': (5, 12, (.7, -7.0))}
_kl = {}


def kim_long(P, h, X, Y, t):
    import rong_uon as R
    if not _kl:
        K = R.K; _kl.update(r=R.khung(), d={k: R.duong(k) for k in HU}, mo=doc(K + 'may_mo/*.png')[:8][::-1], q=doc(K + 'may_quay/*.png')[:12], tan=doc(K + 'may_tan/*.png')[1:12], bm=doc(K + 'bung_mo/*.png')[:5][::-1], bt=doc(K + 'bung_tan/*.png')[1:9], v=doc(K + 'vay_roi/*.png')[:17])
    f, c, g, s0 = B[h]; kg, kc, (nx, ns) = KL[h]; V, lung, sau, roi = _kl['d'][h]; cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0); tg, tc = s0[kg], s0[kc]
    tr = tg + .14; v0 = roi / (tc + .02 - tr); w = t - tc - .02; d = v0 * (t - tr) if w < 0 else roi + v0 * w + min(w, .28) ** 2 * 1000 + max(0, w - .28) * 560
    if not hasattr(R, '_no'): R._no = {}
    if h not in R._no: e = np.hypot(V[:, 0] - nx * R.PX, V[:, 1] + 22 - ns * R.PS); R._no[h] = int(np.argmin(np.where(np.arange(len(V)) > roi, e, 1e9)))
    w_no = next(k * .005 for k in range(400) if roi + v0 * k * .005 + min(k * .005, .28) ** 2 * 1000 + max(0, k * .005 - .28) * 560 >= R._no[h]); u = t - tc - .02 - w_no
    v = t - tg - .02; k = int(v * 30); e = t - tc - .12; j = int(e * 20)      # vòng mây hai đầu rồng dưới chân
    im = None if v < 0 else _kl['mo'][k] if k < 8 else _kl['q'][int((v - 8 / 30) * 22) % 12] if e < 0 else _kl['tan'][j] if j < 11 else None
    if im: dan(P, im, X - im.width, Y - 2 * 66)
    def no():      # mây cuộn bung ở chỗ rồng húc, vảy vàng rơi sau khi rồng vút lên
        if u < 0: return
        x, y = X + nx * NG, Y + ns * SA; n = int(u * 40); m = int((u - 5 / 40 - .10) * 13); im = _kl['bm'][n] if n < 5 else _kl['bm'][4] if m < 0 else _kl['bt'][m] if m < 8 else None
        if im: dan(P, im, x - 2 * 115, y - 2 * 113)
        z = u - .30; n = int(z * 13)
        if z > 0 and n < 17: a = np.array(_kl['v'][n]); a[np.arange(192)[:, None] > z / .3 * 240 - np.arange(192)[None] * 37 % 48, 3] = 0; dan(P, Image.fromarray(a), x - 192, y - 2 * 168)
    R2 = None
    if t > tr and d < len(V) + 390: R2 = R.ve(_kl['r'][int(t * 16) % 8], V, lung, sau, d)
    if h == 'north': no()
    if R2: dan(P, R2[0], X - 900, Y - 1200)
    dan(P, f[cur], X - c[0] * 2, Y - c[1] * 2)
    if R2: dan(P, R2[1], X - 900, Y - 1200)
    if h != 'north': no()


CHIEU = {'5': ('kn5_kim_long', 'Kim Long Phá Thiên', kim_long),
         '4': ('kn4_thien_truy', 'Thiên Thương Trụy', thien_truy),
         '3': ('kn3_hoi_thuong', 'Phi Long Hồi Thương', hoi_thuong),
         '2': ('kn2_thuong_lam', 'Bách Điểm Thương Ảnh', thuong_lam),
         '1': ('kn1_xuyen_van', 'Long Thương Xuyên Vân', xuyen_van)}
NHIP1 = {'east': [.1, .05, .06, .06, .06, .07, .08, .08, .08, .06] + [.05] * 4 + [.08] * 4 + [.07, .08, .08, .1], 'south': [.1, .05, .05, .05, .05, .06, .07, .07, .07, .07, .06] + [.05] * 4 + [.08] * 4 + [.07, .08, .08, .1], 'north': [.1, .05, .05, .05, .06, .08, .08, .08, .08, .06] + [.05] * 4 + [.07] * 5 + [.07, .08, .08, .1]}
NHIP2 = {'east': [.08, .05] + [.045] * 4 + [.08, .06, .06] + [.08] * 11 + [.07, .07, .07, .1], 'south': [.08, .05] + [.045] * 5 + [.05, .08, .06, .06, .06] + [.08] * 10 + [.07, .07, .07, .1],
         'north': [.08, .05] + [.045] * 5 + [.08, .06, .06, .06] + [.08] * 10 + [.07, .07, .07, .1]}
NHIP3 = {'east': [.08, .06, .06, .07, .08, .08, .06, .07, .07] + [.10] * 10 + [.08, .07, .05, .05, .05, .06, .07, .1], 'south': [.08, .06, .06, .06, .07, .08, .08, .06, .07, .07] + [.10] * 10 + [.08, .06, .06, .06, .07, .1],
         'north': [.08, .06, .06, .06, .06, .08, .08, .06, .05, .07, .07] + [.105] * 8 + [.09, .08, .07, .07, .07, .07, .1]}
_d4 = [.07, .05, .05, .06, .07, .07, .07, .06, .06, .42] + [.045] * 5
NHIP4 = {'east': _d4 + [.05, .06, .06] + [.08] * 7 + [.07, .08], 'south': _d4 + [.06, .06, .07] + [.09] * 7 + [.07] * 3 + [.08], 'north': _d4 + [.05, .06, .07] + [.09] * 6 + [.08, .07, .07, .07, .07, .08]}
_h5 = lambda n: [.07, .05, .05, .06, .06] + [.95 / n] * n
NHIP5 = {'east': _h5(8) + [.06, .08] + [.12] * 7 + [.08, .07, .07, .1], 'south': _h5(10) + [.06, .08] + [.12] * 7 + [.08, .07, .07, .1], 'north': _h5(7) + [.06, .08] + [.105] * 8 + [.07, .07, .07, .07, .1]}
KH = {'5': ([('east', 780, 170, 590, 'ngang'), ('south', 520, 200, 400, 'xuống'), ('north', 460, 220, 650, 'lên')], 720),
      '4': ([('east', 620, 110, 480, 'ngang'), ('south', 420, 210, 330, 'xuống'), ('north', 420, 210, 560, 'lên')], 640),
      '3': ([('east', 780, 160, 400, 'ngang'), ('south', 460, 270, 220, 'xuống'), ('north', 460, 210, 520, 'lên')], 600),
      '2': ([('east', 740, 120, 430, 'ngang'), ('south', 500, 250, 270, 'xuống'), ('north', 500, 250, 540, 'lên')], 640),
      '1': ([('east', 860, 180, 360, 'ngang'), ('south', 360, 180, 230, 'xuống'), ('north', 360, 180, 520, 'lên')], 600)}
B = {}
CHO = lambda f: (120 + (f.width - 240) // 2, 176 + (f.height - 240) // 2)      # chân trong khung ảnh (khung đầu luôn đặt chân ở (120, 176) của ô 240)


def dung(so):
    don, ten, ve = CHIEU[so]; B.clear(); NH = globals()['NHIP' + so]
    for h in HU: f = doc(f'gen_ai/don_moi/kim_giao/{don}/sach/{h}/*.png'); g = NH[h]; assert len(g) == len(f), (h, len(g), len(f)); B[h] = (f, CHO(f[0]), g, [sum(g[:i]) for i in range(len(g))])
    O, CH = KH[so]; A = []
    for k in range(int((max(sum(b[2]) for b in B.values()) + (.9 if so == '5' else .3)) / DT)):
        W = Image.new('RGBA', (sum(o[1] for o in O), CH), (64, 78, 60, 255)); ox = 0
        for h, rg, X, Y, chu in O:
            P = Image.new('RGBA', (rg, CH)); ve(P, h, X, Y, k * DT); W.alpha_composite(P, (ox, 0)); ImageDraw.Draw(W).text((ox + 12, 8), f'{ten}, {chu}', font=F, fill='white'); ox += rg
        A.append(W.convert('RGB'))
    return A


if __name__ == '__main__':
    so = sys.argv[1]; A = dung(so); P = [a.quantize(220, dither=0) for a in A]
    for e, ms in (('', 30), ('_cham', 90)): P[0].save(f'gen_ai/tong_hop/giao_nam_chieu{so}{e}.gif', save_all=True, append_images=P[1:], duration=ms, loop=0)
    I = [int(x) for x in sys.argv[2].split(',')]; r = 1000 / A[0].width; hh = round(A[0].height * r); V = Image.new('RGB', (2000, (len(I) + 1) // 2 * hh))
    for j, a in enumerate(I): V.paste(A[min(a, len(A) - 1)].resize((1000, hh)), (j % 2 * 1000, j // 2 * hh))
    V.save('C:/Users/itadori-tran/AppData/Local/Temp/claude/s/sk/a.png'); print(len(A))
