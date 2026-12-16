"""Ảnh động 5 chiêu Kim kiếm nam, 3 hướng, số đo theo máy quay thật. python tools/gif_chieu_kiem_nam.py 1 [khung soi]"""
import sys, glob; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from don_ghep import chan
F = ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf', 18); DT = .03; NG, SA = 54.5, 29.7; HU = ('east', 'south', 'north')
doc = lambda p: [Image.open(q).convert('RGBA') for q in sorted(glob.glob(p))]
KQ = 'gen_ai/ket_qua/kim/kim_quang/'; HG = {'east': (1, 0), 'south': (0, 1), 'north': (0, -1)}


def dan(W, im, x, y, mo=1.):
    im = im.resize((im.width * 2, im.height * 2), 0)
    if mo < 1: im.putalpha(im.split()[3].point(lambda v: int(v * mo)))
    t = Image.new('RGBA', W.size); t.paste(im, (round(x), round(y))); W.alpha_composite(t)


def bong(im):      # bóng lướt vàng (trong game: _de_bong)
    a = np.array(im); m = a[..., :3].mean(2, keepdims=True) / 255; a[..., :3] = (np.array((255, 205, 96)) * (.45 + .55 * m)).clip(0, 255); return Image.fromarray(a)


def nhat_thiem(P, h, X, Y, t):
    f, c, g, s0, L = B[h]; hx, hy = HG[h]; G_ = NG if hx else SA
    cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0); t0 = s0[8]; u = t - t0
    di = lambda v: 0 if v <= 0 else min(1, v / .13) * XA[h] + (min(1, max(0, v - .13) / .25) ** .5) * .35
    at = lambda v: (X + hx * di(v) * G_, Y + hy * di(v) * G_)
    x, y = at(u); K = L[0][0].size; dai = h == 'east'; tx = (K[0] - 16) if dai else 124       # chiều dài tia (điểm ảnh)
    dau = 8 if dai else 10
    def tia():
        if u < .02: return
        T = u - .30
        im = L[1][4 + int(T * 24)] if T >= 0 and 4 + int(T * 24) < len(L[1]) else L[0][int(u * 24) % 8] if T < 0 else None
        if im is None: return
        goc = -34 if dai else -30       # tia bắt đầu sau lưng chỗ đứng cũ một chút
        hien = di(u) * G_ / 2 - goc + (6 if dai else 0)
        if hien < tx: im = im.copy(); im.paste((0, 0, 0, 0), (round(dau + hien), 0, im.width, im.height))
        if dai: dan(P, im, X + goc * 2 - dau * 2, Y - 27 * 2 - im.height)
        else:
            im = im.rotate(-90 if hy > 0 else 90, expand=True); cao = 24 * 2
            dan(P, im, X - im.width, (Y - cao + goc * 2 - dau * 2) if hy > 0 else (Y - cao - goc * 2 + dau * 2 - im.height * 2))
    def ma():
        for i in range(3):
            v = u - i * .045
            if 0 < u < .42 and v > .05: gx, gy = at(i * .045); dan(P, bong(f[10]), gx - c[0] * 2, gy - c[1] * 2, max(0, .55 - v * 1.6))
    if h == 'north': ma(); dan(P, f[cur], x - c[0] * 2, y - c[1] * 2); tia()
    else: tia(); ma(); dan(P, f[cur], x - c[0] * 2, y - c[1] * 2)


# chiêu 2: (khung đâm, chỗ nở hoa tính từ chân: ngang, cao âm) ; cuối = mũi đâm dài
MH = {'east': ([(3, 98, -24), (6, 80, -62), (9, 138, -42), (12, 112, -88), (15, 130, 2)], (21, 150, -30)),
      'south': ([(2, -62, 12), (5, 58, 12), (8, -28, 46), (11, 42, 52), (14, -70, 54)], (20, 0, 66)),
      'north': ([(2, -58, -114), (5, 56, -114), (8, 0, -132), (10, -70, -72), (13, 70, -72)], (16, 0, -150))}
_mh = {}


def mai_hoa(P, h, X, Y, t):
    if not _mh: _mh.update(nr=doc('gen_ai/ket_qua/kim/mai_hoa/nho_rung/*.png'), nk=doc('gen_ai/ket_qua/kim/mai_hoa/nho_khep/*.png'), lr=doc('gen_ai/ket_qua/kim/mai_hoa/lon_rung/*.png'), lk=doc('gen_ai/ket_qua/kim/mai_hoa/lon_khep/*.png'))
    f, c, g, s0, _ = B[h]; hx, hy = HG[h]; G_ = NG if hx else SA; nho, (kc, lx, ly) = MH[h]; tc = s0[kc]
    cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0); t1 = s0[nho[0][0]]
    di = lambda v: min(1, max(0, (v - t1 + .10) / .12)) * 1.3 + min(1, max(0, (v - tc + .02) / .08)) * 1.0       # áp sát, rồi chồm mũi cuối
    at = lambda v: (X + hx * di(v) * G_, Y + hy * di(v) * G_); x, y = at(t)
    def hoa():
        for i, (k, px, py) in enumerate(nho):
            v = t - s0[k]; r = t - tc - .05 - i * .035
            if v < 0: continue
            im = _mh['nk'][(6, 5, 1, 0)[int(v / .025)]] if v < .1 else _mh['nr'][0] if r < 0 else _mh['nr'][1 + int(r * 18)] if 1 + int(r * 18) < 11 else None
            if im is None: continue
            im = im.rotate((0, 14, -20, 30, -9)[i], Image.NEAREST); a, b = at(s0[k]); dan(P, im, a + px * 2 - im.width, b + py * 2 - im.height)
        v = t - tc
        if v >= 0:
            im = _mh['lk'][(7, 6, 5, 5, 2, 1)[int(v / .025)]] if v < .15 else _mh['lr'][int((v - .15) * 18)] if int((v - .15) * 18) < 13 else None
            if im: a, b = at(tc + .1); dan(P, im, a + lx * 2 - im.width, b + ly * 2 - im.height)
    if h == 'north': hoa()
    if 0 < t - tc < .22: dan(P, bong(f[kc]), at(tc - .02)[0] - c[0] * 2, at(tc - .02)[1] - c[1] * 2, .4 - (t - tc) * 1.6)
    dan(P, f[cur], x - c[0] * 2, y - c[1] * 2)
    if h != 'north': hoa()


# chiêu 3: khung bổ, chỗ lưỡi khí hiện (tâm, từ chân), hướng lệch của 3 lưỡi
KK = {'east': (11, (78, -34)), 'south': (10, (-6, 34)), 'north': (11, (-6, -74))}
_kk = {}


def kiem_khi(P, h, X, Y, t):
    if not _kk: _kk.update(b=doc('gen_ai/ket_qua/kim/kiem_khi/manh_bay/*.png')[:12], t=doc('gen_ai/ket_qua/kim/kiem_khi/manh_tan/*.png')[1:9], s=doc('gen_ai/ket_qua/kim/mai_hoa/nho_khep/*.png'))
    f, c, g, s0, _ = B[h]; hx, hy = HG[h]; kc, (px, py) = KK[h]; tc = s0[kc]; cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0)
    def luoi():      # lưỡi giữa đi trước, hai lưỡi bên tách góc, mỗi lưỡi xoay theo hướng chạy của nó
        for i, (goc, tre) in enumerate(((-26, .07), (26, .07), (0, 0))):
            u = t - tc - .02 - tre; xa = 7.2 if goc == 0 else 6.2
            if u < 0: continue
            d = min(u * 15, xa); con = u * 15 < xa; k = int((u - xa / 15) * 20)
            im = _kk['b'][int(u * 24 + i * 4) % 12] if con else _kk['t'][k] if k < len(_kk['t']) else None
            if im is None: continue
            if con and d < 1.6: im = im.copy(); im.paste((0, 0, 0, 0), (0, 0, int(72 - d * 34), 112))      # đuôi sét dài dần ra
            r = np.radians(goc); tien, ben = (d + .6) * np.cos(r), (d + .6) * np.sin(r)
            lx, ly = (hx * tien * NG, ben * SA * 1.5) if hx else (ben * NG * .62, hy * tien * SA)
            xoay = -goc * .62 if hx else (-90 - goc * -.6 if hy > 0 else 90 - goc * .6)
            im = im.rotate(xoay, Image.NEAREST, expand=True); dan(P, im, X + (px - 14 * hx) * 2 + lx - im.width, Y + (py - 10 * hy) * 2 + ly - im.height)
    def chop():      # lóe sáng chạy dọc lưỡi kiếm lúc gồng
        v = t - (tc - .20)
        if 0 <= v < .15:
            im = _kk['s'][(7, 6, 5, 5, 6, 7)[int(v / .025)]]; qx, qy = {'east': (-38, -110), 'south': (44, -78), 'north': (54, -104)}[h]; dan(P, im, X + qx * 2 - im.width, Y + qy * 2 - im.height)
    if h == 'north': luoi()
    dan(P, f[cur], X - c[0] * 2, Y - c[1] * 2); chop()
    if h != 'north': luoi()


# chiêu 4: khung cắm, khung bắt đầu cưỡi, chỗ đuôi kiếm (vệt sét), chỗ cắm
NK = {'east': (17, 4, (-12, -49), (50, 6)), 'south': (17, 5, (0, -84), (0, 14)), 'north': (17, 3, (0, -30), (0, -4))}
_nk = {}


def ngu_kiem(P, h, X, Y, t):
    if not _nk: _nk.update(n=doc('gen_ai/ket_qua/kim/ngu_kiem/no/*.png')[:14], v=doc('gen_ai/ket_qua/kim/ngu_kiem/vet/*.png')[:8])
    f, c, g, s0, _ = B[h]; hx, hy = HG[h]; G_ = NG if hx else SA; kc, kb, (ux, uy), (nx, ny) = NK[h]; tc, tb = s0[kc], s0[kb]
    cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0); XX = 6.2
    e = lambda v: min(1, max(0, (v - tb) / (tc - tb))); di = lambda v: XX * (e(v) ** 1.35)
    at = lambda v: (X + hx * di(v) * G_, Y + hy * di(v) * G_); x, y = at(t)
    if t >= tc:
        k = int((t - tc) * 20)
        if k < 14: dan(P, _nk['n'][k], x + nx * 2 - 208, y + ny * 2 - 98 * 2)
    def vet():
        if tb + .05 < t < tc - .01:
            im = _nk['v'][int(t * 24) % 8]; w = min(1, (t - tb - .05) / .2)
            if w < 1: im = im.copy(); im.paste((0, 0, 0, 0), (0, 0, int(26 + 91 * (1 - w)), 48))
            im = im.rotate({0: 0, 1: -90, -1: 90}[hy], expand=True); ax, ay = {0: (117, 24), 1: (24, 117), -1: (24, 11)}[hy]; dan(P, im, x + (ux - ax) * 2, y + (uy - ay) * 2)
    vet()
    for i in (1, 2):      # bóng lướt
        v = t - i * .07
        if tb + .12 < v and t < tc + .03: a, b = at(v); dan(P, bong(f[cur]), a - c[0] * 2, b - c[1] * 2, .34 - i * .1)
    dan(P, f[cur], x - c[0] * 2, y - c[1] * 2)


# chiêu 5: khung chém xuống, chỗ kiếm trời cắm (m trước mặt)
VK = {'east': (14, 5.8), 'south': (14, 8.3), 'north': (13, 5.6)}
CAM = 34      # mũi kiếm ngập đất bao nhiêu điểm ảnh
_vk = {}


def van_kiem(P, h, X, Y, t):
    K_ = 'gen_ai/ket_qua/kim/kiem_troi/'
    if not _vk: _vk.update(d=doc(K_ + 'dung/*.png')[:8], v=doc(K_ + 'vo/*.png'), s=doc(K_ + 'song/*.png')[:13], h=doc(K_ + 'ho_0.png'))
    f, c, g, s0, _ = B[h]; hx, hy = HG[h]; G_ = NG if hx else SA; kc, xa = VK[h]; tc = s0[kc]; ti = tc + .10
    cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0); gx, gy = X + hx * xa * G_, Y + hy * xa * G_; lac = (-1) ** int(t / DT) * 3 * max(0, 1 - (t - ti) / .22) if t >= ti else 0
    X, Y, gx, gy = X, Y + lac, gx, gy + lac
    def vong(nua):      # vòng sét: co lại báo chỗ kiếm rơi, rồi bung ra lúc chạm đất
        u = t - (tc - .72); im = None
        if 0 <= u < .72: im = _vk['s'][max(3, 12 - int(u / .07))]
        elif t >= ti and int((t - ti) * 20) < 13: im = _vk['s'][int((t - ti) * 20)]
        if im is None: return
        im = im.copy(); im.paste((0, 0, 0, 0), (0, 72, 224, 144) if nua == 0 else (0, 0, 224, 72)); dan(P, im, gx - 224, gy - 144)
    def kiem():
        cao = None; im = None; mo = 1
        if t < tc:
            if h == 'south': return      # đánh xuống: kiếm rơi thẳng từ ngoài màn hình, không treo sau lưng người
            u = t - (tc - .62)
            if u < 0: return
            im = _vk['v'][(14, 13, 12, 11, 11)[int(u / .05)]] if u < .25 else _vk['d'][(7, 0, 1, 2, 3, 4, 5, 6, 7)[min(8, int((u - .25) / .045))]]; cao = 62
        elif t < ti: im = _vk['d'][0]; w = ((t - tc) / .10) ** 1.6; cao = (62 if h != 'south' else 330) * (1 - w) - CAM * w
        else:
            u = t - ti; cao = -CAM; k = int((u - .52) * 15)
            im = _vk['d'][(4, 5, 6, 7, 0, 1, 2, 4)[int(u / .065) % 8]] if u < .52 else _vk['v'][(7, 8, 11, 12, 13, 14)[k]] if k < 6 else None
        if im is None: return
        im = im.copy()
        if cao < 0: im.paste((0, 0, 0, 0), (0, 176 + int(cao), 144, 184))
        if tc <= t < ti:
            for i in (2, 1): dan(P, bong(im), gx - 144, gy - (176 + cao + i * 34) * 2, .4 - i * .12)
        dan(P, im, gx - 144, gy - (176 + cao) * 2)
    def ho(nua):      # hố đất nứt ở chân kiếm, mép trước đè lên lưỡi kiếm
        if t < ti or t > ti + 1.15: return
        im = _vk['h'][0].copy(); w, hh = im.size; im.paste((0, 0, 0, 0), (0, 37, w, hh) if nua == 0 else (0, 0, w, 37)); dan(P, im, gx - 58 * 2, gy - 35 * 2, min(1, (ti + 1.15 - t) / .3))
    def nguoi(): dan(P, f[cur], X - c[0] * 2, Y - c[1] * 2)
    if h == 'south': nguoi()
    vong(0); ho(0); kiem(); ho(1); vong(1)
    if h != 'south': nguoi()


XA = {'east': 6.5, 'south': 6., 'north': 6.}
CHIEU = {'1': ('kn1_nhat_thiem', 'Kim Quang Nhất Thiểm', nhat_thiem, lambda n: [.12, .05, .05, .05, .05, .06, .24, .045, .045, .05, .06, .09, .09, .09, .09] + [.08] * (n - 15)),
         '2': ('kn2_mai_hoa', 'Mai Hoa Kiếm Vũ', mai_hoa, None),
         '3': ('kn3_kiem_khi', 'Kiếm Khí Trảm', kiem_khi, None),
         '4': ('kn4_ngu_kiem', 'Ngự Kiếm Phi Tiên', ngu_kiem, None),
         '5': ('kn5_van_kiem', 'Vạn Kiếm Quy Tông', van_kiem, None)}
NHIP2 = {'east': [.12, .04, .05] + [.045] * 14 + [.04, .05, .05, .13, .06, .09, .1, .1, .1, .1], 'south': [.12, .07] + [.045] * 14 + [.05, .05, .05, .13, .06, .07, .09, .1, .1, .1, .09, .09], 'north': [.12, .07] + [.05] * 13 + [.16, .06, .07, .09, .1, .1, .1, .09, .09, .09]}
NHIP3 = {'east': [.12, .05, .05, .05, .06] + [.06] * 4 + [.05, .05, .04, .05, .07, .08] + [.09] * 7, 'south': [.12] + [.05] * 3 + [.06] * 5 + [.06, .04, .05, .07, .08] + [.09] * 8, 'north': [.12] + [.05] * 3 + [.06] * 5 + [.06, .04, .04, .06, .08] + [.085] * 9}
NHIP4 = {'east': [.1, .05, .06, .06] + [.05] * 13 + [.05, .08, .09, .1, .11, .11, .1, .09, .08, .08], 'south': [.1, .05, .05, .06, .06] + [.05] * 12 + [.06, .08, .09, .1, .11, .1, .1, .1, .1], 'north': [.1, .06, .06] + [.05] * 14 + [.06, .08, .09, .1, .1, .1, .1, .09, .09, .08, .08]}
NHIP5 = {'east': [.1, .06] + [.07] * 11 + [.05, .10, .10, .11, .11, .12, .12, .1, .1, .1], 'south': [.1] + [.07] * 12 + [.05, .10, .10, .11, .11, .12, .12, .1, .1, .1], 'north': [.1, .06] + [.072] * 11 + [.10, .10, .11, .11, .12, .12, .11, .1, .1, .1]}

if __name__ == '__main__':
    so = sys.argv[1]; don, ten, ve, nhip = CHIEU[so]; B = {}
    for h in HU:
        NH = {'2': NHIP2, '3': NHIP3, '4': NHIP4, '5': NHIP5}.get(so); f = doc(f'gen_ai/don_moi/kim_kiem_nam/{don}/sach/{h}/*.png'); g = nhip(len(f)) if nhip else NH[h]; assert len(g) == len(f), (h, len(g), len(f)); t_ = 'dai' if h == 'east' else 'ngan'
        B[h] = (f, chan(f[0]), g, [sum(g[:i]) for i in range(len(g))], (doc(KQ + t_ + '_ngan/*.png')[:8], doc(KQ + t_ + '_vo/*.png')))
    O = [('east', 860, 260, 330, 'ngang'), ('south', 380, 190, 200, 'xuống'), ('north', 380, 190, 500, 'lên')] if so == '1' else [('east', 860, 130, 520, 'ngang'), ('south', 380, 190, 330, 'xuống'), ('north', 380, 190, 660, 'lên')] if so == '4' else [('east', 620, 120, 560, 'ngang'), ('south', 380, 190, 260, 'xuống'), ('north', 380, 190, 690, 'lên')] if so == '5' else [('east', 860, 180, 400, 'ngang'), ('south', 380, 190, 230, 'xuống'), ('north', 380, 190, 600, 'lên')]; CH = 560 if so == '1' else 700 if so == '4' else 740 if so == '5' else 640; A = []
    for k in range(int((max(sum(b[2]) for b in B.values()) + .25) / DT)):
        W = Image.new('RGBA', (sum(o[1] for o in O), CH), (64, 78, 60, 255)); ox = 0
        for h, rg, X, Y, chu in O:
            P = Image.new('RGBA', (rg, CH)); ve(P, h, X, Y, k * DT); W.alpha_composite(P, (ox, 0)); ImageDraw.Draw(W).text((ox + 12, 8), f'{ten}, {chu}', font=F, fill='white'); ox += rg
        A.append(W.convert('RGB'))
    P = [a.quantize(220, dither=0) for a in A]
    for e, ms in (('', 30), ('_cham', 90)): P[0].save(f'gen_ai/tong_hop/kiem_nam_chieu{so}{e}.gif', save_all=True, append_images=P[1:], duration=ms, loop=0)
    I = [int(x) for x in sys.argv[2].split(',')]; r = 1000 / A[0].width; hh = round(CH * r); V = Image.new('RGB', (2000, (len(I) + 1) // 2 * hh))
    for j, a in enumerate(I): V.paste(A[min(a, len(A) - 1)].resize((1000, hh)), (j % 2 * 1000, j // 2 * hh))
    V.save('C:/Users/itadori-tran/AppData/Local/Temp/claude/s/sk/a.png'); print(len(A), B['east'][3][8] / DT)
