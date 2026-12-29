"""Rìu nữ chiêu 1 bản 2 "Múa Trụ Rìu" (thay bản quay rìu bị chê lặp với đao). python tools/gif_chieu_riu_nu_tru.py [khung,khung,... ảnh soi]
Rìu bổ cắm đứng xuống đất chặn nhát đao, rồi đứng yên làm trụ: cô vịn cán đá đôi, trồng chuối trên cán, giáng gót, lộn vòng đạp, cuối cùng giật cả cây rìu lên khỏi đất hất ngược đối thủ; trâu vàng húc cùng nhát đó.
Người + rìu: tools/chieu_riu_nu_tru.py (pixminimax, 160x160, trục rìu x=76, đất y=140). Ở đây chỉ xếp khung, nhuộm vàng vệt chém AI vẽ, đặt vệt chân và trâu."""
import sys; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image, ImageChops, ImageDraw
from scipy.interpolate import PchipInterpolator, CubicSpline
import gif_chieu_riu_nam as rn
from gif_chieu_riu_nam import dan, giua, co, em, F, DT, NG, _bong, _nhuom, _khung_dt, _dau
from gif_chieu_riu_nu import lua, anh, _tan_trau, K, G
Q = G + 'kn1/'; A1, A3, B2, R3, R1, CAM = Q + 't1/east_1/', Q + 't1/east_3/', Q + 't2/east_2/', Q + 'giat/east_3/', Q + 'giat/east_1/', G + 'st_0dede935/dl/Cam_riu/rotations/east.png'
GX, GY = 76, 140; RUNG = [0]
def _k(d, ks, s): return [(d, k, s) for k in ks]


BAI = [('cam', 0, .12), (R1, 13, .05), (R3, 3, .035), (R3, 2, .05), (R3, 1, .05)] + _k(A1, (4, 5, 6), .045) + [(A1, 7, .04), (A1, 8, .05), (A1, 9, .04), (A1, 11, .045), (A1, 13, .045), (A1, 14, .045), (A1, 15, .045)] \
    + [(A3, 13, .045), (A3, 14, .05), (A3, 16, .075), (A3, 22, .045), (A3, 24, .045), (A3, 25, .04), (A3, 26, .035), (A3, 27, .045), (A3, 28, .045), (A3, 29, .045), (A3, 30, .045)] \
    + [(B2, 24, .04), (B2, 25, .042), (B2, 26, .042), (B2, 27, .04), (B2, 28, .04), (B2, 29, .045), (B2, 30, .045), (B2, 31, .05), (B2, 33, .04)] \
    + [(R3, 0, .05), (R3, 1, .055), (R3, 2, .06), (R3, 3, .04), (R3, 4, .045), (R3, 6, .09), (R3, 7, .09), (R3, 8, .1), (R3, 9, .1), (R1, 13, .06), (R1, 15, .07), (R1, 20, .1), ('cam', 0, .35)]
S0 = np.r_[0, np.cumsum([b[2] for b in BAI])]
def gio(n, k, p=0., lan=0): i = [i for i, b in enumerate(BAI) if b[0] == n and b[1] == k][lan]; return S0[i] + p * BAI[i][2]


T1, T2, T3, T4, TK = gio(R3, 2), gio(A1, 7, .2), gio(A3, 27), gio(B2, 29), gio(R3, 4); PA = [(T1, .07), (T2, .07), (T3, .08), (T4, .06), (TK, .17)]; TS = [T1, T2, T3, T4, TK]
DOI = PchipInterpolator([0, T1 - .04, T1, T1 + .12, T2 - .02, T2 + .16, T3 - .12, T3, T3 + .14, T4, T4 + .15, TK, TK + .55, 99], [4.4, 1.5, 1.45, 1.6, 1.5, 1.95, 1.4, 1.36, 1.5, 1.6, 2.0, 2.0, 5.4, 5.6])      # đối thủ, mét tính từ trục rìu
CAO = PchipInterpolator([0, TK, TK + .2, TK + .32, TK + .6, TK + .7, TK + .8, 99], [0, 0, 150, 160, 0, 14, 0, 0])
# vệt chân: (giờ, x, y trong khung 160)
CHAN = [[(gio(A1, 5, .5), 58, 134), (gio(A1, 6, .5), 86, 124), (T2 + .008, 110, 97), (gio(A1, 8, .4), 128, 71)], [(gio(A3, 24), 84, 14), (gio(A3, 25, .5), 103, 17), (gio(A3, 26, .5), 128, 48), (T3 + .012, 113, 90)],
        [(gio(B2, 26), 36, 84), (gio(B2, 27, .3), 57, 60), (gio(B2, 28, .3), 96, 62), (T4 + .012, 117, 87), (gio(B2, 30, .5), 112, 122)]]


def nguoi(i):      # trả (ảnh, điểm chân)
    n, k = BAI[i][:2]
    if n == 'cam': return anh(CAM), (74, 92)
    key = ('t', n, k)
    from gif_chieu_riu_nu import _a
    if key not in _a:
        a = np.array(anh(f'{n}{k:02d}.png'))
        if n == R3 and k in (4, 5):      # vệt chém màu thép AI vẽ sẵn -> nhuộm sang đồng đỏ, vàng, trắng ngà (bậc sáng giữ nguyên)
            yy, xx = np.mgrid[:160, :160]; v = (xx > 93) | (yy < 22) & (xx > 84) if k == 4 else (xx > 66) & (yy < 30); v &= a[..., 3] > 0; c = a[..., :3].astype(float); L = c.mean(-1); t = np.clip((L - 90) / 140, 0, 1)[..., None]
            mau = np.where(t < .5, np.array((196, 74, 30)) * (1 - 2 * t) + np.array((255, 196, 74)) * 2 * t, np.array((255, 196, 74)) * (2 - 2 * t) + np.array((255, 252, 232)) * (2 * t - 1)); a[v, :3] = mau[v].astype(np.uint8)
        _a[key] = Image.fromarray(a)
    return _a[key], (GX, GY)


def _xoay(b, g):      # đệm lề trên + phải cho sừng khỏi bị cắt khi ngẩng lên
    n = Image.new('RGBA', (b.width, b.height + 70)); n.paste(b, (0, 70)); return n.rotate(g, resample=0, center=(b.width * .3, n.height - b.height * .1))


def mua(P, X, Y, t):
    RUNG[0] = 0; tau, dung = rn._warp(t, PA); that = lambda v: rn._that_gio(v, PA); vat, dat = [], []; i = min(len(BAI) - 1, int(np.searchsorted(S0, tau, 'right')) - 1); c, g = nguoi(i); wK = t - that(TK)
    k_ = em((tau - gio(R3, 1, 0, 1)) / .12) * (1 - em((wK - .4) / .3))
    if k_ > .01: P.alpha_composite(Image.new('RGBA', P.size, (22, 10, 20, int(120 * k_))))
    dat.append(lambda: giua(P, _bong(c, .28), X + 2 * (c.width / 2 - g[0]), Y + 4)); vat.append((Y, lambda: dan(P, c, X - 2 * g[0], Y - 2 * g[1])))
    for ch in CHAN:      # vệt chân đá
        tt = np.array([q[0] for q in ch]); 
        if tt[0] + .02 < tau < tt[-1] + .16:
            fx, fy = (PchipInterpolator(tt, [q[j] for q in ch]) for j in (1, 2)); dau = min(tau, tt[-1]); duoi = max(tt[0], tau - .15); vs = np.arange(duoi, dau, .002)
            if len(vs) > 6:
                b_ = lua(P.size, [(X + 2 * (float(fx(v)) - GX), Y + 2 * (float(fy(v)) - GY)) for v in vs], [0] * len(vs), .62)
                if b_: vat.append((Y - .5, lambda b=b_[1]: dan(P, b, 0, 0)))
    v = t - that(TK - .06)
    if 0 <= v < .8:      # trâu vàng húc ngược lên cùng nhát giật rìu
        f = min(8, int(v / .07)); b = anh(f'{K}trau/{f:02d}.png'); q_ = 1 - (1 - min(1, v / .7)) ** 1.8; x_ = X + NG * (-.6 + 4.2 * q_); z = .85 + .15 * em(v / .15); b = _tan_trau(_nhuom(co(b, z), (255, 226, 140), .16 + .5 * (1 - em(v / .14))), em((v - .36) / .4)); b = ImageChops.offset(b, 0, 0) if v <= .03 else _xoay(b, 14 * em(v / .22))
        vat.append((Y - 1.2, lambda: dan(P, b, x_ - b.width, Y + 22 - 2 * b.height, em(v / .06) * .94)))
    ox = X + float(DOI(tau)) * NG; bay = float(CAO(tau))
    if tau < T1 - .2: a, q = _khung_dt('chay', int(tau * 26), 'west')
    elif tau < T1: a, q = _khung_dt('j1', min(6, max(0, int(round(6 + (tau - T1) / .04)))), 'west')
    elif tau < TK: w_ = tau - max(th for th in TS if th <= tau); a, q = _dau('trung2', rn.TRUNG[min(len(rn.TRUNG) - 1, int(w_ / .036))], 'west')
    else: w_ = tau - TK; a, q = _dau('nga2', 4 if w_ < .06 else 5 if w_ < .14 else 6 if w_ < .5 else 7 if w_ < .6 else 8 if w_ < .7 else 9, 'west')
    cho = {T1: (1.0, 74), T2: (1.2, 88), T3: (1.3, 100), T4: (1.5, 100), TK: (2.1, 90)}
    for th in TS:
        w_ = t - that(th); lon = th == TK
        if 0 <= w_ < .07 and th != T1: a = _nhuom(a, (255, 244, 214), .75)
        if 0 <= w_ < .18: tt = co(rn.hu('tia2' if lon else 'tia', 'tu_dien')[min(2, int(w_ * 17))], 1.9 if lon else 1.0); vat.append((Y + 3, lambda tt=tt, th=th, mo=1 - em((w_ - .1) / .08): giua(P, tt, X + cho[th][0] * NG, Y - cho[th][1], mo))); RUNG[0] = max(RUNG[0], (18 if lon else 6) * np.exp(-w_ / .08))
    r_ = 3 * (-1) ** int(t * 40) if dung else 0; dat.append(lambda: giua(P, _bong(a, .26 - .12 * min(1, bay / 80)), ox, Y + 5)); vat.append((Y - .3, lambda: dan(P, a, ox + r_ - 2 * q[0], Y - bay - 2 * q[1])))
    for x in dat: x()
    for _, x in sorted(vat, key=lambda z: z[0]): x()
    if 0 <= wK < .1: P.alpha_composite(Image.new('RGBA', P.size, (255, 240, 205, int(130 * np.exp(-wK / .035)))))


RONG, CAO_ = 800, 440; HET = S0[-1] + sum(p for _, p in PA)


def khung(k):
    W = Image.new('RGBA', (RONG, CAO_), (64, 78, 60, 255)); P = Image.new('RGBA', W.size); mua(P, 250, 380, k * DT); r = RUNG[0]; P = ImageChops.offset(P, round(r * (-1) ** k), round(r * .6 * (-1) ** (k // 2))) if r >= 1 else P
    W.alpha_composite(P); ImageDraw.Draw(W).text((12, 8), 'Rìu nữ, chiêu 1, bản múa trụ rìu (phác động)', font=F, fill='white'); return W.convert('RGB')


def khung_gif(k): return khung(k).quantize(230, dither=0)


if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    n = int(HET / DT); soi = len(sys.argv) > 2; I = [int(x) for x in sys.argv[1].split(',')] if soi else range(n); print(n, 'khung', round(HET, 2), 'giây; trúng đòn ở khung', [round(rn._that_gio(v, PA) / DT) for v in TS])
    with ProcessPoolExecutor(8) as ex: A = list(ex.map(khung if soi else khung_gif, [min(k, n - 1) for k in I]))
    if soi:
        cot = 6; w, h = RONG // 2, CAO_ // 2; V = Image.new('RGB', (cot * w, -(-len(I) // cot) * h))
        for j, a in enumerate(A): V.paste(a.resize((w, h), Image.LANCZOS), (j % cot * w, j // cot * h)); ImageDraw.Draw(V).text((j % cot * w + 6, j // cot * h + 20), str(I[j]), fill='yellow')
        V.save(sys.argv[2])
    else:
        with ProcessPoolExecutor(2) as ex: list(ex.map(rn.luu, [(A, f'gen_ai/tong_hop/riu_nu_chieu1_tru{e}.gif', ms) for e, ms in (('', 30), ('_cham', 90))]))
