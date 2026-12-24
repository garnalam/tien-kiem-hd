"""Phác động chiêu 2 rìu nữ, ba ý A/B/C cạnh nhau (23/12). python tools/phac_riu_nu_c2.py [khung,.. ảnh soi]. Hình: gen_ai/ket_qua/tho/rnu2 (gen.py, dong.py); người: kn1/d_cong, d_dat, d_quan"""
import os, sys; sys.path.insert(0, 'tools')
from concurrent.futures import ProcessPoolExecutor
import gif_chieu_riu_nu_bai as g
from gif_chieu_riu_nu_bai import *
from gif_chieu_riu_nam import _bong, _nhuom, _khung_dt, _dau
R = 'gen_ai/ket_qua/tho/rnu2/'; W_, H_ = 600, 470; HET2 = 2.7; Y = 400
def ng(P, ten, k, x, y=Y): c, _ = khung_nguoi(f'{Q}{ten}/', k); giua(P, _bong(c, .28), x + 2 * (c.width / 2 - 88), y + 4); dan(P, c, x - 176, y - 320)
def chon(L, t): return [k for v, k in L if t >= v][-1]
def dich(P, kieu, k, x, bay=0, trang=0, nghieng=0, bong=1):
    a, q = _khung_dt(kieu, k, 'west') if kieu in ('chay', 'j1', 'j2') else _dau(kieu, k, 'west')
    if trang: a = _nhuom(a, (255, 246, 222), trang)
    if bong: giua(P, _bong(a, .24), x, Y + 5)
    if nghieng: w = Image.new('RGBA', (240, 240)); w.paste(a, (120 - q[0], 120 - q[1]), a); a = w.rotate(nghieng, center=(120, 120)); q = (120, 120)
    dan(P, a, x - 2 * q[0], Y - bay - 2 * q[1])
def tia(P, t, t0, x, y, lon=0):
    w = t - t0
    if 0 <= w < .2: giua(P, co(rn.hu('tia2' if lon else 'tia', 'tu_dien')[min(2, int(w * 15))], 1.9 if lon else 1.15), x, y, 1 - em((w - .1) / .1)); RUNG[0] = max(RUNG[0], (15 if lon else 7) * np.exp(-w / .08))
def vet(P, t, t0, x, kieu='A'):
    w = t - t0
    if -.03 < w < .34: CHON[0] = kieu; HH[0] = 'east'; dan(P, vet_riu(4, min(1, (w + .03) / .035), 0 if w < .02 else em((w - .02) / .32)), x - 2 * 112, Y - 2 * 184)
def toi(P, m): P.alpha_composite(Image.new('RGBA', P.size, (10, 14, 26, int(130 * m)))) if m > .01 else 0


def A(P, t):      # GIỮ CỔNG: đỡ hai nhát, cổng đồng sập xuống giữa hai người; nhát trả mở tung cổng
    X = 170; b1, b2, tr = .5, 1.05, 1.62; toi(P, em((t - b1) / .1) * (1 - em((t - 2.35) / .25)))
    if t > b1 - .05 and t < 2.6:
        w = min(abs(t - b1), abs(t - b2)); k = 0 if t < tr else 5 if t < tr + .05 else 6; c = anh(f'{R}mo_1/{k:02d}.png'); z = 1.75 + .35 * (1 - em((t - b1 + .05) / .07)); s = .75 * np.exp(-max(0, min([t - v for v in (b1, b2, tr) if t >= v] or [9])) / .07); c = _nhuom(co(c, z / 2), (255, 236, 170), s); dan(P, c, X + 112 - c.width, Y + 44 - 2 * c.height, em((t - b1 + .05) / .05) * (1 - em((t - 2.35) / .25)))
    x = np.interp(t, [0, b1, b1 + .12, b2 - .2, b2, b2 + .14, tr, tr + .5], [560, 312, 352, 352, 312, 362, 345, 540])
    if t < b1 - .22: e = ('chay', int(t * 26))
    elif t < b1: e = ('j1', max(0, int(6 - (b1 - t) / .04)))
    elif t < b2 - .22: e = ('trung2', rn.TRUNG[min(10, int((t - b1) / .036))])
    elif t < b2: e = ('j1', max(0, int(6 - (b2 - t) / .04)))
    elif t < tr: e = ('trung2', rn.TRUNG[min(6, int((t - b2) / .05))])
    else: e = ('nga2', 5 if t < tr + .1 else 6 if t < tr + .3 else 7 if t < tr + .36 else 8 if t < tr + .45 else 9)
    dich(P, *e, x, bay=np.interp(t, [tr, tr + .15, tr + .36], [0, 52, 0]), trang=.7 if 0 < t - tr < .07 else 0)
    n = 'd_cong/east_1'; k = chon([(0, 0), (.2, 1), (.28, 2), (.36, 6), (b1, 4), (b1 + .1, 5), (b1 + .2, 7), (b2, 15), (b2 + .1, 16), (b2 + .2, 18), (tr - .28, 20), (tr - .2, 21), (tr - .12, 23), (tr - .03, 20), (tr, 25), (tr + .1, 26), (tr + .3, 28), (tr + .6, 31), (tr + .68, 32), (tr + .76, 34)], t); xg = X + np.interp(t, [tr - .06, tr + .03], [0, 60]); ng(P, n, k, xg)
    vet(P, t, tr, xg); tia(P, t, b1, X + 80, Y - 95); tia(P, t, b2, X + 80, Y - 85); tia(P, t, tr, X + 190, Y - 80, 1)


def B_(P, t):      # CƯỚP ĐẤT: móc rìu bẩy cả mảng sân nghiêng lên, đối thủ trượt dốc về đúng lưỡi rìu
    X = 120; be, tr = .62, 1.55; n_ = em((t - be) / .3) * (1 - em((t - 2.1) / .25)); toi(P, n_ * .8)
    gx, gy = X + 92, Y + 24
    if n_ > .02: c = anh(R + 'dat_3_0.png').crop((40, 20, 256, 180)); c = c.crop(c.getbbox()); c = _nhuom(c, (255, 232, 150), .6 * np.exp(-max(0, t - be) / .12)); c = c.resize((int(c.width * 1.12), max(4, int(c.height * 1.12 * (.12 + .88 * n_))))); dan(P, c, gx, gy - 2 * c.height)
    d = np.interp(t, [0, be, be + .3, tr, tr + .5], [1.25, .84, .7, .16, .95]); x = gx + 60 + d * 300; doc = n_ * 185 * d * (t < tr + .02) * 1.; bay = doc + np.interp(t, [be, be + .12, be + .3], [0, 26, 0]) + np.interp(t, [tr, tr + .2, tr + .4], [0, 90, 0])
    e = ('chay', int(t * 26)) if t < be else ('nga2', 3) if t < be + .12 else ('nga2', 5) if t < be + .4 else ('nga2', 6) if t < tr + .38 else ('nga2', 8) if t < tr + .46 else ('nga2', 9)
    dich(P, *e, x, bay=bay, trang=.7 if 0 < t - tr < .07 else 0, nghieng=26 * n_ if be + .12 < t < tr else 0, bong=n_ < .1)
    k = chon([(0, 0), (.1, 1), (.17, 2), (.24, 4), (.34, 8), (.45, 12), (.55, 14), (be, 17), (be + .1, 18), (be + .2, 19), (be + .3, 20), (tr - .2, 21), (tr - .1, 22), (tr, 26), (tr + .3, 28), (tr + .6, 32), (tr + .68, 34), (tr + .76, 36)], t); ng(P, 'd_dat/east_2', k, X)
    vet(P, t, tr, X); tia(P, t, .24, X + 105, Y - 20); tia(P, t, be, X + 125, Y - 30); tia(P, t, tr, X + 135, Y - 70, 1)


def C(P, t):      # TRĂM RÌU: dộng cán ba nhịp gọi hàng quân; mỗi nhát của cô, cả hàng quân bổ theo
    X = 250; g_ = (.14, .38, .62); a, b = 1.12, 1.8; hien = [em((t - v) / .12) for v in g_]; tat = 1 - em((t - 2.3) / .25); toi(P, hien[0] * tat)
    f = 0
    for v in (a + .1, b + .1):
        if t >= v - .1: f = min(8, int((t - v + .1) / .024)) if t < v + .32 else max(0, 8 - int((t - v - .32) / .03))
    if t > b + .4: f = 8
    c = co(anh(f'{R}bo5_1/{f:02d}.png'), .6); s = max(.0, .7 * np.exp(-min([t - v for v in (*g_, a + .1, b + .1) if t >= v] or [9]) / .08)); c = _nhuom(c, (255, 240, 190), s * .7)
    for (dx, dy), h in zip(((-118, -104), (-172, -56), (-226, -8)), (hien[2], hien[1], hien[0])):
        if h > .02: dan(P, c, X + dx, Y + dy - 2 * c.height + 14, h * tat)
    D_ = [a, a + .1, a + .16, b, b + .1, b + .16]; x = np.interp(t, [0, .75, a, a + .1, a + .3, b, b + .12, b + .55], [610, 440, 385, 392, 410, 400, 415, 545])
    if t < a - .2: e = ('chay', int(t * 26))
    elif t < a: e = ('j1', max(0, int(6 - (a - t) / .04)))
    elif t < b: e = ('trung2', 4 if any(0 <= t - v < .05 for v in D_) else rn.TRUNG[min(7, int((t - a) / .05))])
    else: e = ('nga2', 5 if t < b + .12 else 6 if t < b + .36 else 7 if t < b + .42 else 9)
    dich(P, *e, x, bay=np.interp(t, [b + .1, b + .25, b + .42], [0, 60, 0]), trang=.7 if any(0 <= t - v < .04 for v in D_) else 0)
    k = chon([(0, 0), (.05, 2), (.14, 3), (.22, 5), (.3, 7), (.38, 8), (.46, 10), (.54, 12), (.62, 13), (.75, 15), (a - .22, 17), (a - .14, 18), (a - .06, 22), (a, 24), (a + .08, 25), (a + .3, 28), (b - .2, 29), (b - .1, 30), (b, 33), (b + .1, 34), (b + .4, 35), (b + .5, 36)], t); xg = X + np.interp(t, [a - .05, a + .03, b - .05, b + .03], [0, 40, 40, 62]); ng(P, 'd_quan/east_2', k, xg)
    vet(P, t, a, xg); vet(P, t, b, xg); tia(P, t, a, X + 150, Y - 70); tia(P, t, a + .1, X + 175, Y - 95); tia(P, t, b, X + 165, Y - 70); tia(P, t, b + .1, X + 180, Y - 90, 1)


CHU = [(A, 'A. Giữ Cổng', 'Đỡ đòn: chém vào cô là chém vào cổng.', 'Nhát trả: cổng mở tung, hất văng.'), (B_, 'B. Cướp Đất', 'Móc rìu, bẩy cả mảng sân dựng dốc.', 'Kẻ địch trượt xuống đúng lưỡi rìu.'), (C, 'C. Trăm Rìu', 'Dộng cán ba nhịp, hàng quân hiện ra.', 'Cô bổ một nhát, cả hàng bổ theo.')]
from PIL import ImageFont
F1, F2 = ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf', 24), ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf', 18)
def khung_c2(k):
    V = Image.new('RGB', (3 * W_, H_ + 100), (18, 18, 24)); d = ImageDraw.Draw(V)
    for j, (f, ten, a, b) in enumerate(CHU):
        RUNG[0] = 0; B = Image.new('RGBA', (W_, H_), (64, 78, 60, 255)); P = Image.new('RGBA', B.size); f(P, k * DT); r = RUNG[0]; P = ImageChops.offset(P, round(r * (-1) ** k), round(r * .6 * (-1) ** (k // 2))) if r >= 1 else P; B.alpha_composite(P); V.paste(B.convert('RGB').crop((2, 0, W_ - 2, H_)), (j * W_ + 2, 0)); d.text((j * W_ + 14, H_ + 4), ten, font=F1, fill=(255, 214, 110)); d.text((j * W_ + 14, H_ + 38), a, font=F2, fill='white'); d.text((j * W_ + 14, H_ + 64), b, font=F2, fill='white')
    return V
def khung_q(k): return khung_c2(k).quantize(250, dither=0)


if __name__ == '__main__':
    n = int(HET2 / DT); soi = len(sys.argv) > 2; I = [int(x) for x in sys.argv[1].split(',')] if soi else range(n)
    with ProcessPoolExecutor(8) as ex: L = list(ex.map(khung_c2 if soi else khung_q, I))
    if soi:
        w, h = L[0].size; V = Image.new('RGB', (w, len(L) * (h - 100)))
        for j, a in enumerate(L): V.paste(a.crop((0, 0, w, h - 100)), (0, j * (h - 100))); ImageDraw.Draw(V).text((8, j * (h - 100) + 6), str(I[j]), fill='yellow')
        V.resize((w // 3 * 2, V.height // 3 * 2)).save(sys.argv[2])
    else:
        with ProcessPoolExecutor(2) as ex: list(ex.map(rn.luu, [(L, f'gen_ai/tong_hop/riu_nu_chieu2_phac{e}.gif', ms) for e, ms in (('', 30), ('_cham', 90))]))
