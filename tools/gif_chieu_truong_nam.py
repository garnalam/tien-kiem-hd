"""Ảnh động chiêu trượng nam (Giang Trạm, Thủy), 3 hướng, số đo theo máy quay thật. python tools/gif_chieu_truong_nam.py 1 [khung soi, cách nhau dấu phẩy] [ảnh soi]
Trượng = phái đánh xa: người đứng yên một chỗ, nước làm việc ở xa. Hiệu ứng lấy từ gen_ai/ket_qua/thuy/mua_nguoc/ (PixelLab), ở đây chỉ co giãn, xoay, cắt, đặt chỗ, mờ dần."""
import sys; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image, ImageChops, ImageDraw
from gif_chieu_kiem_nam import doc, dan, F, DT, NG, SA, HU, HG
from gif_chieu_cung_nu import giua
KQ = 'gen_ai/ket_qua/thuy/'; CH = (88, 131); C = 45.7      # chân trong khung 176; điểm ảnh GIF mỗi mét chiều cao
B = {}; RUNG = {}
em = lambda p: (lambda q: q * q * (3 - 2 * q))(min(1, max(0, p)))
_hu = {}


def hu(ten, bo='mua_nguoc'):
    if (bo, ten) not in _hu: _hu[(bo, ten)] = doc(f'{KQ}{bo}/{ten}/*.png')
    return _hu[(bo, ten)]


def co(a, zx, zy=None):      # co giãn giữ điểm ảnh vuông
    return a.resize((max(1, round(a.width * zx)), max(1, round(a.height * (zy or zx)))), Image.NEAREST)


def vong(ten, w, r):      # khung lặp (bỏ khung 0 là ảnh gốc)
    f = hu(ten); return f[1 + int(w * r) % (len(f) - 1)]


def mot_lan(ten, w, r):      # chạy một lượt, hết thì None
    f = hu(ten); k = int(w * r); return f[k] if 0 <= k < len(f) else None


# chiêu 1 Mưa Ngược: 0-9 quỳ áp tay xuống đất (chạm ở 7), 10-19 đứng dậy giơ trượng (giọt nước bay ngược lên, treo trên trời),
# 20-30 hạ trượng chĩa tới (giọt kéo thành kim), 31-47 giữ thế: dòng kim phóng ra trúng địch, 48-57 về thủ: nước rơi lại thành mưa lên đầu địch
CHAM, DUNG, CHI, PHONG, THU = 7, 10, 20, 29, 48
XA = {'east': 6.5, 'south': 8.5, 'north': 8.5}      # m tới chỗ địch
MUI = {'east': (82, -56), 'south': (-10, 8), 'north': (-4, -144)}      # mũi trượng lúc chĩa (điểm ảnh GIF so với chân)
COT = [(-1.2, -.5, .5, 0.), (-.5, .6, .58, .08), (.5, -.7, .46, .16), (1.1, .4, .54, .05), (.1, 1.1, .4, .22)]      # cột giọt bay lên: (m tới, m ngang, cỡ, trễ)


def mua_nguoc(P, h, X, Y, t):
    f, g, s0 = B[h]; cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0); hx, hy = HG[h]; doc_ = hx == 0
    def cho(d, l=0., c=0.):
        return (X + d * NG, Y + l * SA - c * C) if hx else (X + l * NG * (hy or 1), Y + hy * d * SA - c * C)
    sau, tr = [], []; tc, td, tk, tp, tt = s0[CHAM], s0[DUNG], s0[CHI], s0[PHONG], s0[THU]; mx, my = MUI[h]; tip = (X + mx, Y + my)
    xa = XA[h]; dich = cho(xa, 0, 0); trung = (tip[0] + (dich[0] - tip[0]), tip[1]) if hx else (dich[0] + mx, cho(xa, 0, 1.)[1])
    RUNG[h] = 0
    # 1. tay chạm đất: hai vòng sóng loang
    for t0, z in ((tc, .75), (tc + .3, .5)):
        a = mot_lan('gon', t - t0, 20)
        if a is not None:
            mo = min(1, (13 - (t - t0) * 20) / 4); p = cho(.35 if hx else .25, 0)
            sau.append(lambda a=co(a, z), p=p, mo=mo: giua(P, a, p[0], p[1], mo))
    # 2. giọt nước bay ngược lên thành cột quanh người
    for d, l, z, tre in COT:
        w = t - tc - .08 - tre
        if w < 0 or t > s0[17] + .1: continue
        a = vong('len', w, 22); q = em(w / .45); a = a.crop((0, round(a.height * (1 - q)), a.width, a.height)) if q < 1 else a
        mo = min(1, w / .12) * (1 - em((t - s0[13]) / (s0[17] - s0[13]))); p = cho(d, l) if hx else cho(l * .6, d * 1.2)
        (tr if (l if hx else d * hy) > 0 else sau).append(lambda a=co(a, z), p=p, mo=mo: dan(P, a, p[0] - a.width, p[1] - 2 * a.height + 6, mo))
    # 3. màn giọt treo lơ lửng trên trời, rồi kéo thành kim (ngang) / dồn về mũi trượng (dọc)
    if td <= t < tp + .3:
        q = em((t - td) / (s0[19] - td)); z = (.5 + .35 * q) if hx else (.38 + .26 * q); c = 1. + 1.8 * q
        p = cho(1.4, 0, c) if hx else cho(.3, 0, c + .4)
        a = vong('treo', t - td, 14); mo = min(1, (t - td) / .3)
        if t >= tk:      # dồn về mũi trượng; ngang thì giọt hơi kéo dài về phía trước (4 khung đầu của keo)
            w = em((t - tk) / (tp - tk)); z *= 1 - .85 * w; p = (p[0] + (tip[0] - p[0]) * w, p[1] + (tip[1] - p[1]) * w); mo = 1 - .5 * w
            if hx: a = hu('keo')[1 + min(3, int(w * 4))]
        a = co(a, z)
        sau.append(lambda a=a, p=p, mo=mo: giua(P, a, p[0], p[1], mo))
    # 4. dòng kim phóng từ mũi trượng tới địch, chảy suốt lúc giữ thế, rồi đứt ra bay theo
    if tp <= t < tt + .3:
        L = abs(trung[0] - tip[0]) if hx else abs(trung[1] - tip[1]); a = vong('dong', t - tp, 25)
        a = co(a, L / 2 / a.width, .72 if hx else .55); W = a.width
        mo_ = em((t - tp) / .18); cut = em((t - tt) / .3) if t >= tt else 0; mo = 1 - cut * .6
        a = a.crop((round(W * cut), 0, max(round(W * cut) + 1, round(W * mo_)), a.height)); o = 2 * round(W * cut)
        if hx: tr.append(lambda a=a: dan(P, a, tip[0] + o, tip[1] - a.height, mo))
        elif hy > 0: a = a.rotate(-90, expand=True); tr.append(lambda a=a: dan(P, a, tip[0] - a.width, tip[1] + o, mo))
        else: a = a.rotate(90, expand=True); sau.append(lambda a=a: dan(P, a, tip[0] - a.width, tip[1] - 2 * a.height - o, mo))
    # 5. kim trúng địch: nổ bọt nước liên tiếp
    a = mot_lan('trung', t - tp, 26)      # tóe nhỏ ở mũi trượng lúc phóng
    if a is not None and t - tp < .35: tr.append(lambda a=co(a, .35): giua(P, a, tip[0], tip[1]))
    for i, (t0, z, j) in enumerate(((tp + .18, .85, (0, 0)), (tp + .45, .6, (14, -18)), (tp + .7, .65, (-10, 12)), (tp + .95, .55, (8, -6)), (tt + .05, .8, (0, 0)))):
        a = mot_lan('trung', t - t0, 22)
        if a is not None: (tr if hy >= 0 else sau).append(lambda a=co(a, z), j=j: giua(P, a, trung[0] + j[0], trung[1] + j[1]))
        if 0 <= t - t0 < .12: RUNG[h] = 7 if i in (0, 4) else 3
    # 6. nước rơi lại thành mưa trút xuống đầu địch
    tm = tt + .15
    if t >= tm:
        a = vong('mua', t - tm, 22); q = em((t - tm) / .3); a = co(a, .75)
        a = a.crop((0, 0, a.width, max(1, round(a.height * q)))); het = s0[-1] + g[-1]; mo = min(1, (het + .25 - t) / .5)
        (tr if hy >= 0 else sau).append(lambda a=a, mo=mo: dan(P, a, dich[0] - a.width, dich[1] - 2 * round(co(hu('mua')[0], .75).height) + 8, mo))
        if int((t - tm) * 10) % 3 == 0 and t < het: RUNG[h] = max(RUNG[h], 2)
    [q() for q in sau]; x0, y0 = cho(0); dan(P, f[cur], x0 - CH[0] * 2, y0 - CH[1] * 2); [q() for q in tr]



# chiêu 2 Hơi Thở Giá: 0-9 hít hơi lạnh (xoáy sương ở đầu rồng, sương giá dưới chân), 10-19 đẩy trượng hà hơi (luồng sương hình nón bung ra ở 14),
# 20-44 giữ thế: sương phủ băng mặt đất, ai trong nón đông thành tượng băng; 45-54 thu thế: sương tan, tượng băng vỡ (ở 50)
HUT, HA, TAN, VO = 3, 14, 45, 50
MUI2 = {'east': ((78, -38), (82, -56)), 'south': ((-44, 8), (-26, 4)), 'north': ((44, -70), (32, -118))}      # đầu rồng lúc hít / lúc hà
TUONG = [(4.6, -.9, 0.), (5.6, .8, .07), (6.6, -.1, .14)]      # tượng băng: (m tới, m ngang, trễ lúc vỡ)
DAI = 7.      # m nón sương với tới (hướng dọc x1.3 vì chiều sâu bị nén)
DOC = 1.3


def hoi_tho(P, h, X, Y, t):
    f, g, s0 = B[h]; cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0); hx, hy = HG[h]
    def cho(d, l=0., c=0.):
        return (X + d * NG, Y + l * SA - c * C) if hx else (X + l * NG * (hy or 1), Y + hy * d * SA - c * C)
    H = lambda ten: hu(ten, 'hoi_tho'); nen, sau, tr = [], [], []; RUNG[h] = 0
    th, ta, tt, tv = s0[HUT], s0[HA], s0[TAN], s0[VO]; m0, m1 = MUI2[h]; w = em((t - s0[10]) / (s0[13] - s0[10])); mui = (X + m0[0] + (m1[0] - m0[0]) * w, Y + m0[1] + (m1[1] - m0[1]) * w)
    xoay = lambda a, g: a if hx > 0 else a.rotate(g, expand=True)
    # 1. hít hơi: xoáy sương lạnh tụ ở đầu rồng, sương giá loang dưới chân
    if th <= t < ta + .15:
        q = em((t - th) / (s0[9] - th)); k = [1, 2, 3, 4, 5, 4, 3, 2][int((t - th) * 14) % 8]; a = co(H('gom')[k], .14 + .2 * q).rotate(-(t - th) * 420, Image.BICUBIC)
        mo = min(1, (t - th) / .2) * (1 - em((t - ta + .05) / .2)); tr.append(lambda a=a, mo=mo: giua(P, a, mui[0], mui[1], mo))
    if th <= t < tv + .9:
        a = vong_ = H('mat')[1 + int((t - th) * 10) % 12]; a = co(a, .34, .3); mo = min(.8, (t - th) / .4) * (1 - em((t - tv - .2) / .7)); p = cho(0, 0)
        nen.append(lambda a=a, p=p, mo=mo: giua(P, a, p[0], p[1], mo))
    # 2. băng phủ mặt đất trong nón, chạy từ chân tới cuối nón
    if t >= ta + .08:
        q = em((t - ta - .08) / .6); a = H('mat')[1 + int((t - ta) * 10) % 12]; mo = 1 - em((t - tv - .2) / .7)
        if hx: a = co(a, (DAI - 1) * NG / 2 / a.width, 2.6 * SA / 2 / a.height); a = a.crop((0, 0, max(1, round(a.width * q)), a.height)); p = cho(1, 0)
        else:
            a = a.rotate(90, expand=True); a = a.resize((round(3 * NG / 2), round((DAI * DOC - 1) * SA / 2)), Image.NEAREST); n = max(1, round(a.height * q))
            a = a.crop((0, 0, a.width, n)) if hy > 0 else a.crop((0, a.height - n, a.width, a.height)); p = cho(1, 0)
        if mo > 0:
            if hx: nen.append(lambda a=a, p=p, mo=mo: dan(P, a, p[0], p[1] - a.height, mo))
            elif hy > 0: nen.append(lambda a=a, p=p, mo=mo: dan(P, a, p[0] - a.width, p[1], mo))
            else: nen.append(lambda a=a, p=p, mo=mo: dan(P, a, p[0] - a.width, p[1] - 2 * a.height, mo))
    # 3. luồng sương giá hình nón: một luồng lớn giữa, hai luồng nhỏ lệch lên/xuống, bung dần rồi tan
    if ta <= t < tt + .85:
        L = (DAI * NG - m1[0]) if hx else abs(hy * DAI * DOC * SA - .5 * C - m1[1])
        for z, goc, tre, cao in ((1., 0, 0, 0), (.75, 14, .06, -1), (.75, -14, .1, 1)):
            w = t - ta - tre
            if w < 0: continue
            q = em(w / .35)
            if t < tt: a = H('non')[[1, 2, 3, 4, 5, 6, 7, 6, 5, 4, 3, 2][int(w * 16) % 12]]; mo = 1
            else:
                k = int((t - tt) * 20); fs = H('tan')
                if k >= len(fs): continue
                a = fs[k] if z == 1 else H('non')[1]; mo = 1 if z == 1 else 1 - em((t - tt) / .3)
            dx = L / 2 / a.width * z; a = co(a, dx, (.55 if hx else .45) * z * (.55 + .45 * q)); a = a.crop((0, 0, max(1, round(a.width * q)), a.height))
            if hx: a = a.rotate(goc, Image.NEAREST, expand=True); tr.append(lambda a=a, mo=mo, cao=cao: dan(P, a, mui[0] - (a.width - round(a.width * np.cos(np.radians(goc)))) * 0, mui[1] - a.height + cao * 16, mo))
            else:
                a = a.rotate(-90 + goc if hy > 0 else 90 + goc, Image.NEAREST, expand=True)
                (tr if hy > 0 else sau).append(lambda a=a, mo=mo, cao=cao: dan(P, a, mui[0] - a.width + cao * 14, mui[1] if hy > 0 else mui[1] - 2 * a.height, mo))
    # 4. tượng băng: đông dần từ dưới lên khi sương tới, lấp lánh, rồi vỡ tung lúc anh thu thế
    tuong = []
    for d, l, tre in TUONG:
        d = d if hx else d * DOC; t0 = ta + .35 * (d - 1) / (DAI * (1 if hx else DOC) - 1) + .1; p = cho(d, l); tvk = tv + tre
        if t0 <= t < tvk:
            a = co(H('sang')[1 + int((t - t0) * 12) % 8], .36); q = em((t - t0) / .25); n = max(1, round(a.height * q)); a = a.crop((0, a.height - n, a.width, a.height))
            tuong.append((p[1], lambda a=a, p=p: dan(P, a, p[0] - a.width, p[1] - 2 * a.height + 8)))
            if t - t0 < .1: RUNG[h] = max(RUNG[h], 3)
        w = t - tvk      # mảnh băng tung: 3 khung đầu của 'no' (các khung sau có đốm xám), nở to dần rồi mờ đi
        if 0 <= w < .4: a = co(H('no')[min(1, int(w * 12))], .5 + .5 * em(w / .4)); mo = 1 - em((w - .12) / .28); tuong.append((p[1] + 1, lambda a=a, p=p, mo=mo: giua(P, a, p[0], p[1] - .9 * C, mo)))
        if 0 <= t - tvk < .12: RUNG[h] = 7
    nguoi = lambda: dan(P, f[cur], X - CH[0] * 2, Y - CH[1] * 2)
    [q() for q in nen]
    if hy < 0: [q() for _, q in sorted(tuong, key=lambda x: x[0])]; [q() for q in sau]; nguoi(); [q() for q in tr]
    else: [q() for q in sau]; nguoi(); [q() for _, q in sorted(tuong, key=lambda x: x[0])]; [q() for q in tr]



# chiêu 3 Bọt Khí Đáy Hồ: 0-9 đâm trượng một tay (chuỗi bọt bay ra ở 5), 10-26 giữ thế: bọt bám kín địch, nhấc địch nổi bồng bềnh,
# 27-36 hất trượng lên trời: cụm bọt bay cao hơn, 37-45 giữ: mọi bọt vỡ cùng lúc (38), 46-55 về thủ
PHUN, NHAC, VO3 = 5, 27, 38
MUI3 = {'east': ((82, -64), (38, -144)), 'south': ((-24, 0), (10, -148)), 'north': ((32, -134), (-50, -136))}      # đầu rồng lúc đâm / lúc hất lên
DICH3 = [(5.5, -1., 0.), (7.3, .9, .09)]      # cụm bọt: (m tới, m ngang, trễ)


def bot_khi(P, h, X, Y, t):
    f, g, s0 = B[h]; cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0); hx, hy = HG[h]; k_ = 1 if hx else DOC
    def cho(d, l=0., c=0.):
        return (X + d * NG, Y + l * SA - c * C) if hx else (X + l * NG * (hy or 1), Y + hy * d * SA - c * C)
    H = lambda ten: hu(ten, 'bot_khi'); sau, tr, vat = [], [], []; RUNG[h] = 0
    tp, tn, tv = s0[PHUN], s0[NHAC], s0[VO3]; mui = (X + MUI3[h][0][0], Y + MUI3[h][0][1])
    # 1. chuỗi bọt bay từ đầu rồng tới từng địch
    for d, l, tre in DICH3:
        w = t - tp - tre; d *= k_
        if not 0 <= w < .5: continue
        q = em(w / .45); dich = cho(d, l, 1.); a = H('chuoi')[[1, 2, 3, 4, 5, 4, 3, 2][int(w * 16) % 8]]; a = co(a, .5)
        mo = min(1, w / .08) * (1 - em((w - .38) / .12)); px = mui[0] + (dich[0] - mui[0]) * q; py = mui[1] + (dich[1] - mui[1]) * q
        if hx: tr.append(lambda a=a, px=px, py=py, mo=mo: dan(P, a, px - 2 * a.width + 30, py - a.height, mo))
        else:
            a = a.rotate(-90 if hy > 0 else 90, expand=True)
            (tr if hy > 0 else sau).append(lambda a=a, px=px, py=py, mo=mo: dan(P, a, px - a.width, (py - 2 * a.height + 30) if hy > 0 else (py - 30), mo))
    # 2. cụm bọt bám kín địch, nhấc lên bồng bềnh; bọt nhỏ nổi lên từ dưới; 3. hất trượng: vỡ cùng lúc
    for i, (d, l, tre) in enumerate(DICH3):
        d *= k_; t0 = tp + tre + .42
        if t0 <= t < tv:
            w = t - t0; z = .46 * (.4 + .6 * em(w / .3)) * (1 + .08 * np.sin(min(1, w / .3) * np.pi)); cao = .9 + .7 * em(w / .9) + 1. * em((t - tn) / (tv - tn)) + .12 * np.sin(w * 5 + i * 2)
            a = co(H('cum')[1 + int(w * 12) % 12], z); p = cho(d, l, cao)
            vat.append((cho(d, l)[1], lambda a=a, p=p: giua(P, a, p[0], p[1])))
            b = co(H('noi')[1 + int(w * 16) % 16], .32); g0 = cho(d, l); mo = .55 * min(1, w / .3)
            vat.append((g0[1] - .5, lambda b=b, g0=g0, mo=mo: dan(P, b, g0[0] - b.width, g0[1] - 2 * b.height, mo)))
            if w < .1: RUNG[h] = max(RUNG[h], 3)
        w = t - tv - tre * .4
        if 0 <= w < .6:
            p = cho(d, l, 2.6 + .12 * np.sin((tv - t0) * 5 + i * 2)); a = H('vo')[min(12, int(w * 22))]; a = co(a, .8 + .4 * em(w / .5))
            vat.append((cho(d, l)[1] + 1, lambda a=a, p=p: giua(P, a, p[0], p[1])))
            c_ = mot_lan('trung', w, 24)      # nước bắn tung lúc bọt vỡ (hình nổ của chiêu 1)
            if c_ is not None: c_ = co(c_, .6); vat.append((cho(d, l)[1] + 2, lambda a=c_, p=p: giua(P, a, p[0], p[1])))
            b = co(H('noi')[1 + int(w * 16) % 16], .5); mo = 1 - em(w / .6)
            vat.append((cho(d, l)[1], lambda b=b, p=p, mo=mo: dan(P, b, p[0] - b.width, p[1] - 2 * b.height + 40, mo)))
            if w < .12: RUNG[h] = 7
    # bọt nhỏ quanh chân anh suốt lúc giữ thế, như đứng dưới đáy hồ
    if False:      # bọt nhỏ quanh chân: bỏ, nhìn như bụi cỏ
        w = t - s0[10]; mo = min(.8, w / .3) * (1 - em((t - s0[44]) / .3))
        mo *= .6
        for lx, z, lech in ((-.7, .26, 0), (.8, .22, 5)):
            b = co(H('noi')[1 + (int(w * 14) + lech) % 16], z); g0 = cho(0, 0); x0 = g0[0] + lx * NG
            sau.append(lambda b=b, x0=x0, g0=g0, mo=mo: dan(P, b, x0 - b.width, g0[1] - 2 * b.height + 6, mo))
    nguoi = (Y, lambda: dan(P, f[cur], X - CH[0] * 2, Y - CH[1] * 2))
    [q() for q in sau]; [q() for _, q in sorted(vat + [nguoi], key=lambda x: x[0])]; [q() for q in tr]



# chiêu 4 Che Cho Bạn, làm lại theo B "Khiên Xoáy Đáy Hồ": 0-9 gõ/chống trượng xuống đất (6), sóng ngầm chạy dưới đất tới bạn, nước trào lên thành quả cầu nước dày,
# 2 vòng nước quay quanh; 10-26 cóc phun độc (19) vào khiên thì dội ra; 27-36 nắm tay (33); 37-45 khiên vỡ, vòng nước văng ra quật cóc; 46-55 về thủ.
# Bạn = quạt nữ (gen_ai/don_moi/thuy_quat/goc_*), địch = cóc (chien_dau/quai.png hàng 2)
GO4, DANH4, BUNG4 = 6, 19, 37
CHAN4 = {'east': (34, 0), 'south': (-60, 0), 'north': (28, -4)}      # chân trượng chạm đất (so với chân người)
_ban, _coc = {}, []; BAN4 = [6.]      # BAN4: bạn đứng cách bao xa (tools/ghep_truong_nam.py đặt 0: trong game khiên bọc chính người ra chiêu)


def _nap4():
    if not _ban:
        for h in HU: a = Image.open(f'gen_ai/don_moi/thuy_quat/goc_{h}.png').convert('RGBA'); b = a.getbbox(); _ban[h] = (a, (b[0] + b[2]) // 2, b[3])
        q = Image.open('chien_dau/quai.png').convert('RGBA'); _coc.extend(q.crop((i * 96, 144, i * 96 + 96, 216)) for i in range(12))


def day(P, a, x, y, mo=1., bb=None):      # đặt ảnh cho giữa mép dưới phần có hình nằm ở (x, y)
    b = bb or a.getbbox() or (0, 0, a.width, a.height); dan(P, a, x - (b[0] + b[2]), y - 2 * b[3], mo)


def lo(ten, w, r, bo='che_ban'):      # chạy một lượt (bỏ khung 0), hết thì None
    f = hu(ten, bo); k = 1 + int(w * r); return f[k] if 0 <= w and k < len(f) else None


def nua(a, truoc):      # nửa vòng: nửa dưới (phía trước bạn) hoặc nửa trên (sau lưng bạn)
    b = a.copy(); k = b.height // 2; b.paste((0, 0, 0, 0), (0, 0, b.width, k) if truoc else (0, k, b.width, b.height)); return b


def che_ban(P, h, X, Y, t):
    _nap4(); f, g, s0 = B[h]; cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0); hx, hy = HG[h]; k_ = 1 if hx else DOC
    def cho(d, l=0., c=0.):
        return (X + d * NG, Y + l * SA - c * C) if hx else (X + l * NG * (hy or 1), Y + hy * d * SA - c * C)
    H = lambda ten: hu(ten, 'che_ban'); sau, tr, vat = [], [], []; RUNG[h] = 0
    tg, td, tb = s0[GO4], s0[DANH4], s0[BUNG4]; toi = tg + .3; th = td + .3
    ga = cho(BAN4[0] * k_); ge = cho(8.6) if hx else cho(6.4 * k_, 2.2); ac = (ga[0], ga[1] - 62)
    ux, uy = ge[0] - ga[0], ge[1] - ga[1]; n_ = np.hypot(ux, uy); ux, uy = ux / n_, uy / n_
    # 1. gõ trượng: sóng loang dưới chân trượng, rồi từng vòng sóng ngầm chạy dọc mặt đất tới chân bạn
    cg = (X + CHAN4[h][0], Y + CHAN4[h][1])
    for k, (tre, z) in enumerate(((0, .7), (.1, .45), (.2, .45))):
        w = t - tg - tre; a = lo('gon', w, 22, 'mua_nguoc')
        if a is None: continue
        q = k / 3; p = (cg[0] + (ga[0] - cg[0]) * q, cg[1] + (ga[1] - cg[1]) * q); a = co(a, z, z * (.55 if hx else .5))
        sau.append(lambda a=a, p=p, mo=1 - w / .6: giua(P, a, p[0], p[1], mo))
    if 0 <= t - tg < .1: RUNG[h] = 2
    # 2. nước trào lên quanh chân bạn (chỉ khung 0-4, sau đó máy vẽ cong vẹo)
    w = t - toi
    if 0 <= w < .5:
        a = co(H('trao')[min(4, int(w * 16))], .72); q = em(w / .2); a = a.crop((0, round(a.height * (1 - q)), a.width, a.height)) if q < 1 else a
        a2 = Image.new('RGBA', co(H('trao')[0], .72).size); a2.paste(a, (0, a2.height - a.height)); bb = co(H('trao')[0], .72).getbbox()
        vat.append((ga[1] + 5, lambda a=a2, bb=bb, mo=.85 - .5 * em((w - .3) / .17): day(P, a, ga[0], ga[1] + 8, mo, bb)))
    # 3. quả cầu nước dày (2 lớp: sau lưng đậm, trước mỏng để thấy bạn) + 2 vòng nước quay quanh, lên xuống, nghiêng qua lại
    w = t - toi - .15
    if 0 <= w and t < tb:
        q = em(w / .3); sang_ = 1 + .3 * max(0, 1 - abs(t - th) / .2)
        a = co(H('vom4')[1 + int(w * 12) % 12], .56 * (.35 + .65 * q)); cy = ga[1] + 14 - a.height
        vat.append((ga[1] - 6, lambda a=a, cy=cy, mo=min(.9, .78 * sang_): giua(P, a, ga[0], cy, mo)))
        vat.append((ga[1] + 6, lambda a=a, cy=cy, mo=.32 * sang_: giua(P, a, ga[0], cy, mo)))
        for ten, z, pha, nghieng in (('vanh', .8, 0., 16), ('vanh2', .9, 2.4, -20)):
            goc_ = w * (5.5 if t < th else 8.) + pha; dy = 50 * np.sin(goc_) * q; ang = nghieng * np.cos(goc_)
            v = co(H(ten)[1 + int(w * 14) % 12], z * (.4 + .6 * q)); p = (ga[0], cy + dy)
            for truoc in (0, 1):
                b = nua(v, truoc).rotate(ang, expand=True, resample=Image.NEAREST)
                vat.append((ga[1] + (6.5 if truoc else -5.5), lambda b=b, p=p, mo=min(1, q * 1.5): giua(P, b, p[0], p[1], mo)))
    # 4. cóc phun độc vào khiên: gợn sóng trên mặt khiên, nước bắn, khiên rung
    w = t - th; ip = (ac[0] + ux * 78, ac[1] + uy * 50 + 8)
    if 0 <= w < .6:
        a = lo('gon2', w, 24)
        if a is not None: vat.append((ga[1] + 7, lambda a=co(a, .34, .6) if hx else co(a, .6, .38), mo=1 - w / .5: giua(P, a, ip[0], ip[1], mo)))
        a = lo('bung2', w, 26)
        if a is not None: vat.append((ga[1] + 8, lambda a=co(a, .45): giua(P, a, ip[0], ip[1] - 10)))
        if w < .12: RUNG[h] = 4
    # 5. nắm tay: khiên vỡ tung, 2 vòng nước văng rộng ra quật cóc, sóng loang mặt đất
    w = t - tb
    if 0 <= w < 1.:
        a = lo('bung', w, 26)
        if a is not None: tr.append(lambda a=co(a, 1.), mo=1 - em((w - .3) / .2): giua(P, a, ac[0], ac[1], mo))
        a = lo('trung', w * .9, 24, 'mua_nguoc')
        if a is not None: vat.append((ga[1] + 9, lambda a=co(a, .8): giua(P, a, ac[0], ac[1] + 10)))
        for ten, z, cao_ in (('vanh', .8, -20), ('vanh2', .9, -70)):
            if w < .3:
                v = co(H(ten)[1 + int(w * 14) % 12], z * (1 + .8 * em(w / .25))); tr.append(lambda v=v, y=ac[1] + cao_ + 40 * em(w / .35), mo=1 if w < .18 else 0: giua(P, v, ac[0], y, mo))
        a = H('song')[12 - int(w * 20)] if w < .6 else None      # chạy ngược: vòng sóng loang rộng ra
        if a is not None:
            z = .6 + .9 * em(w / .6); a = co(a, z, z * (1 if hx else .8)); sau.append(lambda a=a, mo=1 - em((w - .4) / .3): giua(P, a, ga[0], ga[1], mo))
        if w < .16: RUNG[h] = 8
    # cóc
    if t < td: c, lui, nay = _coc[[0, 1, 2][int(t * 5) % 3]], 0, 0
    elif t < th: c, lui, nay = _coc[[5, 6, 7, 8][min(3, int((t - td) / .08))]], 0, 0
    elif t < tb:
        w = t - th; c = _coc[3] if w < .45 else _coc[[0, 1, 2][int(w * 5) % 3]]; lui = 26 * em(w / .12) * (1 - em((w - .35) / .4)); nay = 0
    else:
        w = t - tb; q = em(w / .4); c = _coc[3] if w < 1.1 else _coc[[0, 1, 2][int(w * 4) % 3]]; lui = 26 * (1 - em(w / .1)) + 175 * q; nay = 40 * np.sin(np.pi * min(1, w / .4))
    if ge[0] > ga[0]: c = c.transpose(Image.FLIP_LEFT_RIGHT)
    cp = (ge[0] + ux * lui, ge[1] + uy * lui)
    vat.append((cp[1], lambda c=c, cp=cp, nay=nay: day(P, c, cp[0], cp[1] - nay, 1., (24, 31, 69, 66) if ge[0] <= ga[0] else (27, 31, 72, 66))))
    ban, bx, by = _ban[h]
    vat.append((ga[1], lambda: dan(P, ban, ga[0] - 2 * bx, ga[1] - 2 * by)))
    nguoi = (Y, lambda: dan(P, f[cur], X - CH[0] * 2, Y - CH[1] * 2))
    [q() for q in sau]; [q() for _, q in sorted(vat + [nguoi], key=lambda x: x[0])]; [q() for q in tr]


# chiêu 5 Đại Hải Triều Âm (làm nhanh lại 19/12): 0-9 đâm trượng (rồng 1 lao ra ở 6, lướt sát đất xuyên bầy), 15-24 hất trượng (rồng 2 ở 21 lượn trời rồi quật ngang),
# 30-39 giơ cao (rồng 3 ở 36 cuộn vòng xiết quanh bầy rồi vút về lặn xuống sau lưng người), 49-59 chĩa tới: chính con rồng ấy trồi lên to gấp rưỡi,
# vươn qua đầu người rồi cúi đầu theo hướng người nhìn, 60-68 giữ: rồng khè sóng nước quét bay cả bầy, 69-78 về thủ.
# Rồng uốn theo đường bay bằng tools/rong_nuoc.py (cùng cách rồng vàng giáo nam), ảnh rồng/tiếng gầm ở gen_ai/ket_qua/thuy/hai_trieu/ (PixelLab)
DICH5 = [(6.2, -1.2), (7.2, .1), (6.4, 1.3)]      # ba con cóc (tới m, ngang m)


def _vong5():
    P = [(.6, 0, 3.3), (2.2, 0, 3.8), (4.2, -.3, 2.6)]; cx, cl = 6.6, .1
    for k in range(1, 18):
        q = k / 17; a = np.pi + q * 1.4 * 2 * np.pi; r = 2.5 - 1.1 * q; P.append((cx + r * np.cos(a), cl + r * np.sin(a), .6 + 1.2 * q))
    return P + [(cx - .8, cl, 3.4), (3.0, -.3, 4.0), (.0, -.5, 2.4), (-.6, -.55, .3), (-.7, -.6, -3.)]      # cuộn xong vút về lặn xuống sau lưng người


RONG5 = [([(1.4, 0, 1.4), (2.6, -.2, .9), (4.2, -.8, .5), (5.6, -1.3, .45), (6.6, -.6, .5), (7.3, .3, .55), (7.0, 1.1, .6), (7.8, 1.9, .9), (10, 2.2, 2), (13, 1.5, 4), (16, 0, 7), (19, 0, 11)], 6, 1000, .85),
         ([(1.2, 0, 3.0), (2.2, 0, 4.6), (4.5, -2.2, 5.6), (7.5, -3.2, 4.6), (8.6, -2.6, 2.2), (7.6, -1.6, .7), (6.9, 0, .5), (6.6, 1.6, .6), (5.6, 3.2, 1.6), (4.6, 4.4, 4), (3.5, 5, 8), (3, 5, 13)], 21, 1000, .85),
         (_vong5(), 36, 1000, .9)]      # (đường bay, khung phóng, điểm ảnh/giây, cỡ)
# rồng lớn cuối (19/12 lần 2, user chê rồng uốn dựng đứng dị tật): ảnh riêng mỗi hướng (tools/rong_lon.py), cùng hướng mặt với người, khè thẳng theo hướng ấy
# (đáy ảnh x, mõm x, mõm y trong ảnh 160), chỗ đặt đáy so với chân người (điểm ảnh GIF), cỡ, lớp trước người hay sau
LON5 = {'east': ((80, 150), (121, 47), (-100, 30), 1.05, 0), 'south': ((80, 150), (80, 62), (0, -40), 1.05, 0), 'north': ((83, 150), (80, 12), (40, -12), .8, 0)}      # lên: rồng trồi ngay trước mặt người (phía xa), lưng quay về máy quay


def _nap5(h, s0):
    import rong_nuoc as R
    if 'r' not in _ht: _ht['r'] = R.khung(); _ht['R'] = R
    if h in _ht: return _ht[h]
    D = []
    for C, k0, v, z in RONG5:
        V, sl, sau, cao = R.duong(h, C); tr = []
        for j, (df, dl) in enumerate(DICH5):
            w = R.the_gioi(h, (df, dl, .6)); p = (w[0] * R.PX, w[1] * R.PS - w[2] * R.PC); e = np.hypot(V[:, 0] - p[0], V[:, 1] - p[1])
            for i in range(1, len(e) - 1):
                if e[i] < 34 and e[i] <= e[i - 1] and e[i] <= e[i + 1]: tr.append((s0[k0] + i / v, j))
        D.append((V, sl, sau, s0[k0], v, z, sorted(tr), cao))
    V3, _, _, t3, v3, z3 = D[2][:6]; te = t3 + (len(V3) + 330 * z3) / v3      # rồng 3 lặn gần hết thì rồng lớn trồi lên
    _ht[h] = (D, te, te + .35); return _ht[h]


def hai_trieu(P, h, X, Y, t):
    _nap4(); f, g, s0 = B[h]; cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0); hx, hy = HG[h]; k_ = 1 if hx else DOC
    def cho(d, l=0., c=0.):
        return (X + d * NG, Y + l * SA - c * C) if hx else (X + l * NG * (hy or 1), Y + hy * d * SA - c * C)
    D, te, ta = _nap5(h, s0); R = _ht['R']; A = _ht['r'][int(t * 14) % 8]; sau, tr, vat = [], [], []; RUNG[h] = 0; H5 = lambda ten: hu(ten, 'hai_trieu'); goc = (550, 800)
    tv = ta + .08
    def rong(V, sl, sd, dau, z, cao, mo=1.):
        a, b = R.ve(A, V, sl, sd, dau, goc=goc, co=z, cao=cao); sau.append(lambda a=a: dan(P, a, X - 2 * goc[0], Y - 2 * goc[1], mo)); tr.append(lambda b=b: dan(P, b, X - 2 * goc[0], Y - 2 * goc[1], mo))
    # 1-3. ba rồng lần lượt: lướt sát đất / lượn trời quật ngang / cuộn vòng xiết
    trung = []
    for V, sl, sd, t0, v, z, hit, cao in D:
        dau = (t - t0) * v
        if 0 <= dau < len(V) + 420 * z:
            rong(V, sl, sd, dau, z, cao)
            b = lo('bung2', t - t0, 30) if dau < 60 else None
            if b is not None: p0 = (X + V[0][0] * 2, Y + V[0][1] * 2); tr.append(lambda b=co(b, .45), p0=p0: giua(P, b, p0[0], p0[1]))
        trung += hit
    # cóc: trúng thì nảy lên, bị rồng 3 cuộn thì bị nhấc lên, sóng nước khè thì văng xa
    V3, _, _, t3, v3 = D[2][:5]; w3 = t - t3 - 300 / v3; k3 = 720 / v3
    for j, (df, dl) in enumerate(DICH5):
        df *= k_; nay = 0; lui = 0; dau_ = False
        for ti, jj in trung:
            w = t - ti
            if jj != j or w < 0: continue
            if w < .28: nay = max(nay, 18 * np.sin(np.pi * w / .28)); dau_ = True
            b = lo('bung2', w, 28); c_ = lo('trung', w, 26, 'mua_nguoc'); p = cho(df, dl, .5)
            if b is not None: vat.append((p[1] + 2, lambda b=co(b, .5), p=p: giua(P, b, p[0], p[1] - 8)))
            if c_ is not None: vat.append((p[1] + 3, lambda c_=co(c_, .45), p=p: giua(P, c_, p[0], p[1] - 14)))
            if w < .08: RUNG[h] = max(RUNG[h], 3)
        if 0 < w3 < 1.1 * k3: nay = max(nay, 40 * em(w3 / .3) * (1 - em((w3 - .6 * k3) / .2))); dau_ = True
        w = t - tv - .12
        if w > 0: lui = 170 * em(w / .4) * (1 + .25 * j); nay = max(nay, 70 * np.sin(np.pi * min(1, w / .45))); dau_ = w < 1.
        p = cho(df, dl); ux, uy = (1, 0) if hx else (0, hy)
        c = _coc[3 if dau_ else [0, 1, 2][int(t * 5 + j) % 3]]
        if hx or p[0] > X: c = c.transpose(Image.FLIP_LEFT_RIGHT)
        cp = (p[0] + ux * lui, p[1] + uy * lui * .6)
        vat.append((p[1], lambda c=c, cp=cp, nay=nay, mo=1 - em((w - .8) / .35) if w > 0 else 1: day(P, c, cp[0], cp[1] - nay, mo, (24, 31, 69, 66))))
    # 4. rồng thứ ba lặn xong thì rồng lớn trồi lên sau lưng người (cùng con rồng, ảnh riêng mỗi hướng, cùng hướng mặt với người)
    # 5. rồng khè sóng nước thẳng theo hướng người nhìn: ngang chếch xuống bầy, xuống thẳng xuống, lên thẳng lên
    w = t - te; ket = tv + .75
    if w >= 0 and t < ket + .3:
        (ox, oy), (mx, my), (dx0, dy0), z, truoc = LON5[h]; k = 0 if t < tv else 1 + int((t - tv) * 16) % 12
        a = co(H5('lon_' + h)[k], z); q = em(w / .35); bx, by = X + dx0, Y + dy0; hh = a.height
        if q < 1: a = a.crop((0, 0, a.width, max(1, round(hh * q))))
        dd = (sau if not truoc else tr)
        dd.append(lambda a=a, x=bx - 2 * ox * z, y=by - 2 * oy * z + 2 * round(hh * (1 - q)), mo=1 - em((t - ket) / .3): dan(P, a, x, y, mo))
        b = lo('bung', w, 30)
        if b is not None: dd.insert(0, lambda b=co(b, .9): giua(P, b, bx, by - 30))
        if w < .1: RUNG[h] = 4
        u = t - tv
        if 0 <= u < .8:
            m0 = (bx + 2 * z * (mx - ox), by + 2 * z * (my - oy))
            gc = {'east': np.degrees(np.arctan2(cho(6.6, 0, .8)[1] - m0[1], cho(6.6, 0, .8)[0] - m0[0])), 'south': 90., 'north': -90.}[h]
            dai = 380 if hx else 330; m = co(H5('gam')[1 + int(u * 16) % 5], dai / 2 / 190 * (.6 + .5 * em(u / .25)), 1.2).rotate(-gc, expand=True, resample=Image.NEAREST)
            (sau if h == 'south' else tr).append(lambda m=m, cx=m0[0] + np.cos(np.radians(gc)) * dai * .5, cy=m0[1] + np.sin(np.radians(gc)) * dai * .5, mo=1 - em((u - .55) / .25): giua(P, m, cx, cy, mo))      # xuống: luồng khè bay qua trên đầu người, người vẫn thấy rõ
            RUNG[h] = 9 if u < .2 else 4 if u < .5 else RUNG[h]
    nguoi = (Y, lambda: dan(P, f[cur], X - CH[0] * 2, Y - CH[1] * 2))
    [q() for q in sau]; [q() for _, q in sorted(vat + [nguoi], key=lambda x: x[0])]; [q() for q in tr]


CHIEU = {'1': ('kn1_mua_nguoc', 'Mưa Ngược', mua_nguoc), '2': ('kn2_hoi_tho', 'Hơi Thở Giá', hoi_tho), '3': ('kn3_bot_khi', 'Bọt Khí Đáy Hồ', bot_khi), '4': ('kn4_che_ban', 'Khiên Xoáy Đáy Hồ', che_ban), '5': ('kn5_hai_trieu', 'Đại Hải Triều Âm', hai_trieu)}
NHIP1 = {h: [.06] * 9 + [.45] + [.06] * 9 + [.5] + [.05] * 10 + [.06] + [.05] * 17 + [.07] * 9 + [1.2] for h in HU}
KH = {'1': ([('east', 820, 190, 470, 'ngang'), ('south', 600, 300, 200, 'xuống'), ('north', 600, 300, 520, 'lên')], 580)}
NHIP2 = {h: [.06] * 9 + [.35] + [.05] * 10 + [.05] * 25 + [.07] * 9 + [1.0] for h in HU}
KH['2'] = ([('east', 880, 170, 420, 'ngang'), ('south', 600, 300, 150, 'xuống'), ('north', 600, 300, 480, 'lên')], 520)
NHIP3 = {h: [.06] * 9 + [.15] + [.06] * 17 + [.06] * 10 + [.06] * 8 + [.2] + [.07] * 9 + [.9] for h in HU}
KH['3'] = ([('east', 880, 170, 420, 'ngang'), ('south', 600, 300, 190, 'xuống'), ('north', 600, 300, 520, 'lên')], 560)
NHIP4 = {h: [.06] * 9 + [.15] + [.07] * 17 + [.06] * 10 + [.08] * 9 + [.07] * 9 + [.9] for h in HU}
KH['4'] = ([('east', 880, 170, 420, 'ngang'), ('south', 600, 300, 190, 'xuống'), ('north', 600, 300, 520, 'lên')], 560)
NHIP5 = {h: [.05] * 60 + [.09] * 9 + [.05] * 9 + [.8] for h in HU}
KH['5'] = ([('east', 1100, 230, 600, 'ngang'), ('south', 700, 380, 340, 'xuống'), ('north', 700, 380, 660, 'lên')], 820)
DUOI = {'1': .3, '2': .3, '3': .3, '4': .3, '5': .3}
_ht = {}


def dung(so):
    don, ten, ve = CHIEU[so]; B.clear(); NH = globals()['NHIP' + so]
    for h in HU: f = doc(f'gen_ai/don_moi/thuy_truong/{don}/lan30/{h}/*.png'); g = NH[h]; assert len(g) == len(f), (h, len(g), len(f)); B[h] = (f, g, [sum(g[:i]) for i in range(len(g))])
    O, cao = KH[so]; A = []
    for k in range(int((max(sum(b[1]) for b in B.values()) + DUOI[so]) / DT)):
        W = Image.new('RGBA', (sum(o[1] for o in O), cao), (64, 78, 60, 255)); ox = 0
        for h, rg, X, Y, chu in O:
            P = Image.new('RGBA', (rg, cao)); ve(P, h, X, Y, k * DT); r = RUNG.get(h, 0); P = ImageChops.offset(P, round(r * (-1) ** k), round(r * .6 * (-1) ** (k // 2))) if r else P; W.alpha_composite(P, (ox, 0)); ImageDraw.Draw(W).text((ox + 12, 8), f'{ten} (trượng nam), {chu}', font=F, fill='white'); ox += rg
        A.append(W.convert('RGB'))
    return A


if __name__ == '__main__':
    so = sys.argv[1]; A = dung(so); P = [a.quantize(230, dither=0) for a in A]; print(len(A))
    for e, ms in (('', 30), ('_cham', 90)): P[0].save(f'gen_ai/tong_hop/truong_nam_chieu{so}{e}.gif', save_all=True, append_images=P[1:], duration=ms, loop=0)
    if len(sys.argv) > 3:
        I = [int(x) for x in sys.argv[2].split(',')]; r = 1200 / A[0].width; hh = round(A[0].height * r); V = Image.new('RGB', (2400, (len(I) + 1) // 2 * hh))
        for j, a in enumerate(I): V.paste(A[min(a, len(A) - 1)].resize((1200, hh)), (j % 2 * 1200, j // 2 * hh))
        V.save(sys.argv[3])
