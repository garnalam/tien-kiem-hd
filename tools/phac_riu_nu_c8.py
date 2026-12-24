"""Phác động chiêu 3 rìu nữ lần 10 (24/12): KHÔNG AI ĐỨNG YÊN, địch luôn đánh trả, cả khung cảnh chạy theo trận. A Vượt Ải (ngang), B Lên Mây (lên), C Mái Ngói (trượt chéo xuống).
   python tools/phac_riu_nu_c8.py [khung,.. ảnh soi]. Hình: rnu7/gen.py; người: kn3/{d_day,d_bay,d_truot} (rnu4/gen.py)"""
import os, sys; sys.path.insert(0, 'tools')
from concurrent.futures import ProcessPoolExecutor
from scipy import ndimage as nd
import phac_riu_nu_c7 as p7
from phac_riu_nu_c7 import *
from phac_riu_nu_c3 import _bong, _nhuom, _dau, _khung_dt
from phac_riu_nu_c6 import _k
R7 = 'gen_ai/ket_qua/tho/rnu7/'; Y = p7.Y; HET8 = 3.4; DOH = (255, 90, 70)


def sach(ten, k):      # chỉ giữ người + rìu, bỏ hạt AI vẽ thừa
    if (ten, k) not in _k: a = np.array(anh(f'{N}{ten}/{k:02d}.png')); L, m = nd.label(a[..., 3] > 0, np.ones((3, 3))); z = np.bincount(L.ravel(), minlength=m + 1); z[0] = 0; a[L != z.argmax()] = 0; _k[(ten, k)] = Image.fromarray(a)
    return _k[(ten, k)]
def quay(a, q, goc, r=170):
    if not goc: return a, q
    w = Image.new('RGBA', (2 * r, 2 * r)); w.paste(a, (r - q[0], r - q[1] + 26), a); return w.rotate(goc, center=(r, r)), (r, r + 26)
def nu(P, ten, k, x, y, lat=0, sang=0, mau=VANG, goc=0, bong=0):
    c = sach(ten, k); q = (104, 208)
    if lat: c = ImageOps.mirror(c); q = (c.width - 104, 208)
    if bong: giua(P, _bong(c, .28), x + 2 * (c.width / 2 - q[0]), y + 4)
    c, q = quay(_nhuom(c, mau, sang) if sang > .02 else c, q, goc); dan(P, c, x - 2 * q[0], y - 2 * q[1])
def dich2(P, e, x, y, lat=0, trang=0, goc=0, bong=0):
    a, q = _khung_dt(*e, 'west') if e[0] in ('chay', 'j1') else _dau(*e, 'west')
    if lat: a = ImageOps.mirror(a); q = (a.width - q[0], q[1])
    if bong: giua(P, _bong(a, .24), x, y + 5)
    a, q = quay(_nhuom(a, (255, 246, 222), trang) if trang > .02 else a, q, goc); dan(P, a, x - 2 * q[0], y - 2 * q[1])
def nen_cuon(ten, w, h, box=None):
    if ten not in _k: a = anh(R7 + ten + '_0.png'); a = a.crop(box) if box else a; _k[ten] = a.resize((w, h), 0)
    return _k[ten]
def bang(L, t): return np.interp(t, *zip(*L))
def tia_lua(P, x, y, z, mo, lat=0):
    if 'tl' not in _k: s = anh('gen_ai/ket_qua/tho/rnu4/toe3_0.png').crop((0, 14, 84, 96)); q = np.array(s); q[..., 3] = (q[..., 3] * np.clip((84 - np.arange(84)) / 26, 0, 1) * np.clip(np.arange(84) / 20, 0, 1)).astype('uint8'); _k['tl'] = Image.fromarray(q)
    s = _k['tl']; s = s.resize((int(84 * z), int(60 * z))); s = ImageOps.mirror(s) if lat else s; dan(P, s, x if lat else x - 2 * s.width, y - 2 * s.height + 14, mo)


_tt = np.arange(0, 3.6, .005); _v = np.interp(_tt, [0, .36, .44, .72, .8, 1.02, 1.12, 1.24, 1.42, 1.5, 1.72, 1.84, 2.02, 2.2, 2.22, 2.34, 2.36, 2.5, 2.9, 3.05], [0, 0, 600, 980, 700, 260, 240, 1050, 1250, 900, 520, 500, 1500, 1750, 60, 60, 1500, 900, 60, 0]); _W = np.cumsum(_v) * .005
def A(P, t):      # VƯỢT ẢI: đẩy địch húc vỡ ba cổng thành, địch vẫn trụ chân đẩy ngược và chém trả
    W = lambda v: float(np.interp(v, _tt, _W)); w = W(t); v = float(np.interp(t, _tt, _v)) / 1700; cg = [(.78, 'cong1_1' if 0 else 'cong11', 1.), (1.46, 'cong22', 1.), (2.35, 'cong31', 1.12)]; tc = .38; vao = em((t - .05) / .3) * (1 - em((t - 3.1) / .25)); toi(P, 0)
    a = nen_cuon('duong1', 560, 332, (0, 26, 512, 304)); dan(P, a, -20 - w * .1 % 400, -64, vao); d_ = nen_cuon('dat', 512, 60) if 'dat' in _k and 0 else None
    if 'duongdat' not in _k: q = anh(R7 + 'duong1_0.png').crop((0, 262, 512, 304)); u = Image.new('RGBA', (2048, 84)); [u.paste(ImageOps.mirror(q.resize((512, 84), 0)) if i % 2 else q.resize((512, 84), 0), (i * 512, 0)) for i in range(4)]; _k['duongdat'] = u
    o = int(w / 2) % 1024; dan(P, _k['duongdat'].crop((o, 0, o + 330, 84)), -10, Y - 28, vao)
    xg = bang([(0, 90), (.3, 150), (tc, 190), (.8, 208), (1.04, 184), (1.24, 214), (1.6, 206), (1.76, 186), (2.0, 224), (2.22, 236), (2.36, 232), (2.6, 262), (3., 262)], t); xd = bang([(0, 560), (.28, 356), (tc, 340), (.8, 356), (1.04, 330), (1.24, 360), (1.6, 352), (1.76, 326), (2.0, 366), (2.22, 372), (2.35, 372), (2.62, 640), (3., 800)], t)
    def cong(i):
        tg, ten, z = cg[i]; f = f'{ten[:-1]}{ten[-1]}_0.png'; im = anh(R7 + f); x = 420 + (W(tg) - w); g = t - tg; top = Y + 30 - 2 * im.height * z
        if z != 1.: im = _k.setdefault(ten, im.resize((int(im.width * z), int(im.height * z)), 0))
        if g < 0 and x < 860: nut = i == 2 and t > 2.2; dan(P, _nhuom(im, (255, 246, 200), .55 * em((t - 2.2) / .14)) if nut else im, x - im.width + (4 * np.sin(t * 160) if nut else 0), top)
        elif 0 <= g < .7:
            for q, cx, cy in vo_manh(ten + '_v', im, (22, 24, 38)[i], 3 + i): k = em(g / .5); dx = cx - im.width / 2; dy = cy - im.height * .66; mo = 1 - em((g - .3) / .35); giua(P, _nhuom(q, (255, 240, 190), .7 * np.exp(-g / .07)).rotate((cx * 17 % 200 - 100) * k, expand=True), x - (W(t) - W(tg)) * -.0 + 2 * dx * (1 + k) + (60 + 90 * (cy * 7 % 10) / 10) * k, top + 2 * cy + 1.5 * dy * k + 520 * g * g, mo) if mo > .02 else 0
    P.alpha_composite(Image.new('RGBA', P.size, (30, 12, 24, int(70 * vao))))
    for i in range(3): cong(i)
    danh = 1.62 <= t < 1.8; tru = .92 < t < 1.16 or 1.7 < t < 1.9; bat = t - 2.35
    e = ('chay', int(t * 26)) if t < .24 else ('j1', (3, 4, 9)[min(2, int((t - .24) / .05))]) if t < tc else ('j1', (3, 9, 10, 11)[min(3, int((t - 1.62) / .045))]) if danh else ('trung2', (2, 3, 4)[int(t * 16) % 3]) if any(0 <= t - g[0] < .16 for g in cg[:2]) else ('trung2', 5 + int(t * 11) % 7) if bat < 0 else ('nga2', 5) if bat < .2 else ('nga2', 7)
    rung = 2 * np.sin(t * 70) * (tc < t < 2.35); dich2(P, e, xd, Y - (70 * np.sin(np.pi * min(1, bat / .4)) if bat > 0 else 0) + rung, trang=.7 if any(0 <= t - g[0] < .05 for g in cg) else 0, goc=-160 * bat if bat > 0 else 0, bong=bat < 0)
    if tc < t < 2.35: tia_lua(P, xd + 46, Y + 6, .4 + .5 * v + .35 * tru, .95, 1)      # chân địch cày trên đường
    k = chon([(0, 0), (.12, 2), (.2, 4)], t) if t < .3 else 6 + int((t - .3) / (.045 - .014 * v)) % 31 if t < 2.5 else chon([(2.5, 36), (2.66, 37), (2.8, 38), (2.94, 39)], t); nu(P, 'd_day/east_1', k, xg, Y + rung, sang=.55 * (1.7 <= t < 1.77), mau=DOH, bong=1)
    tia(P, t, tc, 268, Y - 70, 1); tia(P, t, 1.7, xg + 30, Y - 84); tia(P, t, 1.24, 290, Y - 66); [tia(P, t, g[0], xd + 40, Y - 90, 1) for g in cg]; tia(P, t, 2.42, xd, Y - 150, 1); RUNG[0] = max(RUNG[0], 3 * v * (tc < t < 2.5), *[17 * np.exp(-(t - g[0]) / .1) if t >= g[0] else 0 for g in cg])


HIT = [.46, .82, 1.12, 1.4, 1.68, 1.94]
def B_(P, t):      # LÊN MÂY: mỗi lần chạm lưỡi là cả hai bốc cao hơn, đổi bên liên tục; lên tới trăng thì cô đánh cắm địch xuyên mây về đất
    dap, dat = 2.34, 2.66; toi(P, 0); vao = em((t - .06) / .3) * (1 - em((t - 3.1) / .25)); cao = sum(c * em((t - h) / .3) for h, c in zip(HIT, (.13, .15, .16, .17, .17, .22))) if t < dap else 1 - em(np.clip((t - dap - .03) / (dat - dap - .03), 0, 1) ** 1.4 * 1.0) if t < dat else 0
    im = nen_cuon('troi1', 344, 688); oy = -24 - (688 * 2 - 648) * (1 - cao); dan(P, im, -24, oy, vao); P.alpha_composite(Image.new('RGBA', P.size, (40, 20, 60, int(46 * vao))))
    for i, (x, c, z, h) in enumerate(((90, .22, 1.2, 1), (560, .34, 1.5, 2), (260, .46, 1.7, 1), (620, .55, 1.3, 2), (60, .66, 1.6, 2), (470, .8, 1.3, 1))):      # mây trôi tạt qua, gần hơn nền
        y = 300 + (cao - c) * 2100
        if -200 < y < 760: a = _k.setdefault(('may', i), anh(f'{R7}may{h}_0.png').resize((int(224 * z), int(96 * z)), 0)); giua(P, a, x, y, .92 * vao)
    n = sum(t >= h for h in HIT); g = t - HIT[n - 1] if n else 9; ben = 1 if n % 2 == 0 else -1; chuyen = em(g / .2) if n else 1; b = ben * (2 * chuyen - 1) if n else 1      # +1: cô bên trái
    tam = 330; bay_ = em((t - .4) / .25) if t < dap else 1; yc = (Y + 0) * (1 - bay_) + 372 * bay_ + 10 * np.sin(t * 7) * bay_; kc = 66 + 26 * np.sin(np.pi * np.clip(g / .3, 0, 1)); xg, xd = tam - b * kc, tam + b * kc
    if t < .4: xg, xd = bang([(0, 90), (.4, 256)], t), bang([(0, 560), (.4, 392)], t)
    yg, yd = yc - 14 * b * np.sin(np.pi * chuyen), yc + 22 * np.sin(np.pi * chuyen)
    KH = {0: [(0, 'd_bay/east_1', 19), (.36, 'd_bay/east_1', 22)], 1: [(0, 'd_bay/east_1', 24), (.05, 'd_bay/east_1', 25), (.16, 'd_bay/east_1', 13), (.26, 'd_bay/east_1', 14)], 2: [(0, 'd_bay/east_1', 8), (.06, 'd_bay/east_1', 10), (.15, 'd_bay/east_1', 12), (.21, 'd_bay/east_1', 22)], 3: [(0, 'd_bay/east_1', 31), (.05, 'd_bay/east_1', 32), (.16, 'd_bay/east_2', 9), (.22, 'd_bay/east_2', 8)], 4: [(0, 'd_bay/east_2', 9), (.08, 'd_bay/east_2', 10), (.16, 'd_bay/east_1', 13), (.22, 'd_bay/east_1', 14)], 5: [(0, 'd_bay/east_1', 26), (.06, 'd_bay/east_1', 9), (.14, 'd_bay/east_1', 19), (.2, 'd_bay/east_1', 21)], 6: [(0, 'd_bay/east_2', 33), (.07, 'd_bay/east_2', 34), (.2, 'd_bay/east_2', 35), (.3, 'd_bay/east_1', 30)]}
    q = g if n else t; ten, k = [(c, d) for s, c, d in KH[n] if q >= s - 1e-6][-1]; w = t - dap; tr = .7 * (n > 0 and g < .05 and n != 4)
    if w < 0:
        e = ('chay', int(t * 26)) if t < .3 else ('j1', 4) if t < HIT[0] else ('trung2', 2) if g < .06 else ('trung2', 3) if g < .1 else ('j1', 2) if g < .17 else ('j1', 4) if n < 6 and t < HIT[n] - .05 else ('j1', 9) if n < 6 else ('trung2', 4)
        if n == 4 and g < .16: e = ('j1', (9, 10, 11)[int(g / .055)])
        lat = b < 0; dich2(P, e, xd, yd, lat, tr, goc=0 if not n else (-22 if not lat else 22) * np.sin(np.pi * np.clip(g / .28, 0, 1)), bong=t < .4); nu(P, ten, k, xg, yg, lat, goc=0, sang=.5 * (n == 4 and g < .07), mau=DOH, bong=t < .4)
        for i, h in enumerate(HIT):
            if t >= h: s_ = 1 if i % 2 == 0 else -1; liem(P, t - h, tam + 30 * s_, yc - 80, 64, 170, (20, 200, 10, 180, -30, 190)[i], dai=.24)
            tia(P, t, h, tam, yc - 74, i in (0, 5))
    else:
        yh = bang([(0, yc), (.05, yc + 50), (dat - dap - .06, 430), (dat - dap, Y), (9, Y)], w); g2 = t - dat; xh = bang([(0, 392), (dat - dap, 430), (dat - dap + .3, 490), (9, 490)], w)
        if g2 < 0:      # vệt rơi
            c_ = anh(R6.replace('rnu6', 'rnu4') + 'nhat1_0.png'); [liem(P, .03 + .05 * i, xh - 8, yh - 90 - 60 * i, 40, 150, 90 * 0 - 4, dai=.3) for i in range(3)]
        dich2(P, ('nga2', 5) if g2 < .1 else ('nga2', 7) if g2 < .18 else ('nga2', 9), xh, yh - (40 * np.sin(np.pi * np.clip(g2 / .26, 0, 1)) if g2 > 0 else 0), trang=.8 * (w < .05 or 0 <= g2 < .06), goc=-70 if g2 < 0 else 0, bong=g2 > 0)
        ye = bang([(0, yc), (.1, yc - 10), (dat - dap + .06, 400), (dat - dap + .16, Y), (9, Y)], w); k = chon([(0, 26), (.06, 9), (.16, 10), (dat - dap - .02, 18), (dat - dap + .16, 19), (dat - dap + .36, 36), (dat - dap + .5, 38)], w); nu(P, 'd_bay/east_1', k, bang([(0, 280), (.4, 300), (9, 300)], w), ye, bong=g2 > .1)
        liem(P, w, 356, yc - 60, 90, 250, -30, dai=.3); tia(P, t, dap, 380, yc - 70, 1); tia(P, t, dat, 440, Y - 20, 1); tia(P, t, dat + .05, 480, Y - 50, 1); RUNG[0] = max(RUNG[0], 22 * np.exp(-g2 / .13) if g2 >= 0 else 0)


NG_ = np.radians(17); _w2 = np.cumsum(np.interp(_tt, [0, .3, .6, 2.2, 2.5, 2.85, 3.1], [0, 300, 900, 1250, 900, 60, 0])) * .005
def C(P, t):      # MÁI NGÓI: hai người vừa trượt vừa đánh trên mái hoàng cung dưới trăng; cô cào rìu cho ngói bay, địch né, nhảy, xông lên chém; cuối cùng cả mảng mái bật lên hất địch khỏi mép mái
    toi(P, 0); vao = em((t - .05) / .3) * (1 - em((t - 3.15) / .22)); w = float(np.interp(t, _tt, _w2)); im = nen_cuon('dem2', 380, 361); dan(P, im, -20 - w * .035, -30 - w * .02, vao)
    if 'mai' not in _k: a = anh(R7 + 'ngoi1_0.png'); u = Image.new('RGBA', (1536, 226)); [(u.paste(a, (i * 512, 0)), u.paste(a.crop((0, 24, 512, 128)), (i * 512, 122))) for i in range(3)]; _k['mai'] = u
    dat_ = lambda x: 404 + (x - 320) * np.tan(NG_); het = float(np.interp(2.95, _tt, _w2)); mep = 430 + (het - w) / np.cos(NG_) * .96; o = int(w / 2) % 512; dai = 420; s = _k['mai'].crop((o, 0, o + dai, 226)); q = np.array(s); L_ = (mep - 320) / np.cos(NG_) / 2 + dai / 2
    if L_ < dai: q[:, max(0, int(L_)):, 3] = 0
    big = Image.new('RGBA', (700, 700)); big.paste(Image.fromarray(q), (350 - dai // 2, 350)); big = big.rotate(-17, center=(350, 350)); dan(P, big.crop((190, 150, 510, 500)), 0, 404 - 12 - 400, vao)
    C1, NE, C2, CH, C3 = .52, .98, 1.36, 1.74, 2.2; xg = bang([(0, 110), (.4, 150), (C1, 176), (NE, 214), (1.1, 190), (C2, 196), (CH, 262), (1.9, 200), (C3, 214), (2.6, 262), (3., 330)], t); xd = bang([(0, 520), (.4, 400), (C1, 410), (.8, 430), (NE - .04, 304), (1.12, 330), (C2 + .12, 392), (1.56, 420), (CH, 352), (1.92, 420), (C3 + .1, 420), (2.62, 640), (3., 720)], t); g3 = t - C3 - .1
    nhay = 84 * np.sin(np.pi * np.clip((t - C1 - .04) / .32, 0, 1)); yd = dat_(xd) - nhay + 2 * np.sin(t * 60); yg = dat_(xg) + 2 * np.sin(t * 55 + 1)
    for x, m in ((xg - 26, 1), (xd + 30, nhay < 6 and g3 < 0)): tia_lua(P, x, dat_(x) + 8, .42 + .1 * np.sin(t * 40), .85 * bool(m) * vao * (t < 2.9))
    e = ('chay', int(t * 26)) if t < .4 else ('j1', 2) if t < NE - .1 else ('j1', (4, 9, 10, 11)[min(3, int((t - NE + .1) / .05))]) if t < 1.14 else ('trung2', 5) if t < C2 + .12 else ('trung2', 2 + int((t - C2 - .12) / .06) % 3) if t < 1.62 else ('j1', (3, 4, 9, 10)[min(3, int((t - 1.62) / .05))]) if t < 1.86 else ('trung2', 6) if g3 < 0 else ('nga2', 5)
    dich2(P, e, xd, yd - (150 * np.sin(np.pi * min(1, g3 / .62)) if g3 > 0 else 0), trang=.7 * (0 <= t - C2 - .12 < .06 or 0 <= t - CH < .05 or 0 <= g3 < .07), goc=-300 * g3 if g3 > 0 else -10 * np.sin(np.pi * np.clip((t - C1) / .36, 0, 1)))
    k = chon([(0, 3), (.12, 4), (.24, 18), (.32, 11), (.42, 13), (C1 - .04, 18), (C1, 17), (C1 + .1, 6), (.72, 18), (.8, 27), (NE - .1, 28), (NE, 30), (NE + .1, 31), (C2 - .08, 22), (C2 - .03, 18), (C2, 17), (C2 + .1, 5), (1.56, 6), (CH - .04, 4), (CH, 5), (1.86, 18), (1.94, 19), (2.04, 20), (2.12, 21), (C3 - .03, 26), (C3, 25), (C3 + .1, 37), (C3 + .3, 38), (C3 + .5, 39)], t)
    cui = 20 * np.exp(-((t - NE - .02) / .09) ** 2); nu(P, 'd_truot/east_1', k, xg, yg + cui * .4, goc=-6)
    def ngoi(t0, sl, z, xa, cao_, mo_dai):      # ngói bị cào bật lên, bay về phía địch
        u = t - t0
        if 0 <= u < mo_dai:
            for i in range(sl): p = u / mo_dai; x = xg_ + 92 + (xa + (34 if sl < 4 else 74) * i) * em(p * 1.1); y = dat_(xg_ + 60) - 30 - cao_ * (.45 + .36 * (i * 2 % 3)) * np.sin(np.pi * min(1, p * .9)) + .3 * (x - xg_ - 60) ; hoa_ = anh(f'{R7}vien{1 + i % 2}_0.png'); hoa_ = hoa_ if abs(z - 1) < .02 else co(hoa_, z); giua(P, hoa_.rotate(70 * i + 260 * p), x, y, min(1, 7 * p) * (1 - em((p - .72) / .28)))
    for t0, sl, z, xa, cao_, dai_ in ((C1, 1, .62, 230, 40, .42), (C2, 2, .66, 200, 56, .4), (C3, 5, 1., 90, 190, .7)): xg_ = float(np.interp(t0, [C1, C2, C3], [176, 196, 214])); ngoi(t0, sl, z, xa, cao_, dai_)
    liem(P, t - C1, xg + 80, yg - 70, 60, 150, 16, dai=.24); liem(P, t - C2, xg + 80, yg - 74, 66, 170, 16, dai=.24); liem(P, t - NE, xg + 40, yg - 116, 44, 130, 262, DOH, dai=.2); liem(P, t - C3, xg + 110, yg - 110, 130, 320, 20, dai=.4)
    tia(P, t, C2 + .12, xd - 20, yd - 66, 1); tia(P, t, CH, (xg + xd) / 2, yg - 74, 1); tia(P, t, C3 + .1, xd - 10, yd - 60, 1); RUNG[0] = max(RUNG[0], 2 * (t < 2.7), 18 * np.exp(-(t - C3) / .13) if t >= C3 else 0)


p3.CHU[:] = [(A, 'A. Vượt Ải', 'Ghì rìu đẩy địch húc vỡ ba cổng thành.', 'Địch trụ chân đẩy ngược, chém trả giữa đường.'), (B_, 'B. Lên Mây', 'Mỗi lần chạm lưỡi, cả hai bốc cao hơn, đổi bên.', 'Tới mặt trăng thì đánh cắm địch xuyên mây về đất.'), (C, 'C. Mái Ngói', 'Vừa trượt vừa đánh trên mái cung dưới trăng.', 'Cào rìu cho ngói bay, hất địch khỏi mép mái.')]
def khung_c8(k):      # như khung_c3 nhưng cảnh phủ kín màn: lúc rung thì kéo dài mép, không hở viền
    V = Image.new('RGB', (3 * W_, H_ + 100), (18, 18, 24)); d = ImageDraw.Draw(V)
    for j, (f, ten, a, b) in enumerate(p3.CHU):
        RUNG[0] = 0; TOI[0] = 0; P = Image.new('RGBA', (W_, H_)); f(P, k * DT); r = RUNG[0]; dx, dy = round(r * (-1) ** k), round(r * .6 * (-1) ** (k // 2)); q = np.pad(np.array(P), ((30, 30), (30, 30), (0, 0)), mode='edge')[30 - dy:30 - dy + H_, 30 - dx:30 - dx + W_]; B = Image.new('RGBA', (W_, H_), (64, 78, 60, 255)); B.alpha_composite(Image.fromarray(q)); V.paste(B.convert('RGB').crop((2, 0, W_ - 2, H_)), (j * W_ + 2, 0)); d.text((j * W_ + 14, H_ + 4), ten, font=F1, fill=(255, 214, 110)); d.text((j * W_ + 14, H_ + 38), a, font=F2, fill='white'); d.text((j * W_ + 14, H_ + 64), b, font=F2, fill='white')
    return V
def khung_q8(k): return khung_c8(k).quantize(250, dither=0)


if __name__ == '__main__':
    n = int(HET8 / DT); soi = len(sys.argv) > 2; I = [int(x) for x in sys.argv[1].split(',')] if soi else range(n)
    with ProcessPoolExecutor(5 if soi else 9) as ex: L = list(ex.map(khung_c8 if soi else khung_q8, I))
    if soi:
        w, h = L[0].size; V = Image.new('RGB', (2 * w, -(-len(L) // 2) * (h - 100)))
        for j, a in enumerate(L): V.paste(a.crop((0, 0, w, h - 100)), (j % 2 * w, j // 2 * (h - 100))); ImageDraw.Draw(V).text((j % 2 * w + 8, j // 2 * (h - 100) + 6), str(I[j]), font=F2, fill='yellow')
        V.resize((V.width // 2, V.height // 2)).save(sys.argv[2])
    else:
        with ProcessPoolExecutor(2) as ex: list(ex.map(rn.luu, [(L, f'gen_ai/tong_hop/riu_nu_chieu3_phac6{e}.gif', ms) for e, ms in (('', 30), ('_cham', 90))]))
