"""Ảnh động chiêu quạt nam (Tạ Lãng, Thủy), 3 hướng, số đo theo máy quay thật. python tools/gif_chieu_quat_nam.py 1 [khung soi, cách nhau dấu phẩy] [ảnh soi]
Quạt = phái CẬN CHIẾN: anh đứng giữa bầy, tự tay đánh bằng quạt. Dùng chung máy dựng với trượng nam (tools/gif_chieu_truong_nam.py).
Hiệu ứng từ gen_ai/ket_qua/thuy/<bộ>/ (PixelLab, tools/vfx_lan_vai.py), ở đây chỉ co giãn, lật, cắt, đặt chỗ, mờ dần."""
import sys; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image, ImageChops, ImageDraw
import gif_chieu_truong_nam as g
from gif_chieu_truong_nam import doc, dan, giua, co, em, hu, lo, day, F, DT, NG, SA, HU, HG, C, CH, _coc, _nap4
B = {}; RUNG = {}

# chiêu 1 Quạt Lăn Vai (duyệt phác 19/12): 0-6 hất quạt lên đầu ngón tay, 7-15 quạt xoay trên ngón tay, 16-22 quạt lăn dọc tay qua vai, 23-29 sang tay kia, quét một nhịp,
# 30-38 xoay thấp trọn vòng, mép quạt lướt qua cả vòng (vành nước vẽ theo đúng chỗ mép quạt), 39-44 đứng lên, gập quạt ở 42 (vành nước bung nhẹ, cả vòng ngã ra), 45-48 giữ, 49-54 về thủ
QUET, XOAY, GAP = 23, 30, 42
DICH1 = [(30, 1.95), (148, 2.0), (212, 2.0), (328, 1.95)]      # bốn con cóc quanh người (góc trên màn: 0 = phải, 90 = về phía người xem; xa m)
# góc mép quạt trên màn ở từng khung 23-29 và 30-38 (đọc từ khung thật)
GOC = {'east': ([200, 190, 180, 170, 30, 5, 0], [90, 160, 195, 230, 305, 350, 362, 364, 365]),
       'south': ([-10, 115, 195, 240, 315, 390, 490], [155, 185, 205, 250, 320, 370, 385, 410, 500]),
       'north': ([170, 175, 180, 200, 350, 358, 360], [15, 20, 90, 160, 195, 230, 305, 360, 372])}
CAO = .5      # vành nước cao ngang hông (m)
_goc = {}


def cung(a, dau, duoi, xuoi):
    """Chỉ hiện phần vành nước quạt đã đi qua: từ góc duoi tới góc dau (độ, dọc chiều quay), mờ dần về đuôi."""
    k = a.size
    if k not in _goc: yy, xx = np.mgrid[:a.height, :a.width]; _goc[k] = np.degrees(np.arctan2((yy - a.height / 2) / .587, xx - a.width / 2))
    tre = (dau - _goc[k]) % 360 if xuoi else (_goc[k] - dau) % 360; dai = abs(dau - duoi)
    m = np.where(tre <= dai, np.clip(1.25 * (1 - tre / max(90., min(dai, 360.))), 0, 1) * np.clip((tre + 2) / 14, 0, 1) * np.clip((dai - tre) / 25, 0, 1), 0); x = np.array(a); x[..., 3] = (x[..., 3] * m).astype(np.uint8); return Image.fromarray(x)


def nua(a, truoc):      # nửa vành phía người xem / phía xa
    x = np.array(a); h = a.height // 2
    if truoc: x[:h, :, 3] = 0
    else: x[h:, :, 3] = 0
    return Image.fromarray(x)


def lan_vai(P, h, X, Y, t):
    _nap4(); f, gg, s0 = B[h]; cur = max([i for i in range(len(gg)) if s0[i] <= t + 1e-6], default=0); RUNG[h] = 0
    H = lambda ten: hu(ten, 'lan_vai'); sau, tr, vat = [], [], []; V = H('vanhm')[1:]
    g1, g2 = GOC[h]; tgap = s0[GAP]
    goc = lambda ds, k0, u: float(np.interp(u, [s0[k0 + i] for i in range(len(ds))], ds))
    tam = (X, Y - CAO * C)
    # 1. vành nước theo mép quạt: nhịp quét (nhỏ), vòng xoay thấp (lớn), gập quạt thì bung nhẹ ra ngoài
    for ds, k0, z0, het in ((g1, QUET, .62, s0[XOAY] + .12), (g2, XOAY, .78, tgap)):
        if s0[k0] <= t < het:
            xuoi = ds[-1] > ds[0]; a = cung(co(V[int(t * 14) % len(V)], z0), goc(ds, k0, t), ds[0], xuoi); mo = .8 if k0 == QUET else 1; mo *= 1 - em((t - s0[XOAY]) / .12) if k0 == QUET else 1
            sau.append(lambda a=a, mo=mo: giua(P, nua(a, 0), *tam, mo)); tr.append(lambda a=a, mo=mo: giua(P, nua(a, 1), *tam, mo))
    w = t - tgap
    if 0 <= w < .32:
        a = co(V[int(t * 14) % len(V)], .78 + .42 * em(w / .3)); mo = 1 - em(w / .32)
        sau.append(lambda a=a, mo=mo: giua(P, nua(a, 0), *tam, mo)); tr.append(lambda a=a, mo=mo: giua(P, nua(a, 1), *tam, mo))
        if w < .1: RUNG[h] = 4
    # 2. cóc: xúm lại gần, mép quạt lướt tới thì một nét sóng cứa ngang, gập quạt thì ngã ra
    for j, (goc_, r) in enumerate(DICH1):
        ra = np.radians(goc_); r += .7 * (1 - em(t / s0[16])); p = (X + np.cos(ra) * r * NG, Y + np.sin(ra) * r * SA); dau_ = False; lui = 0; nay = 0; lac = 0
        for ds, k0 in ((g1, QUET), (g2, XOAY)):
            T = np.arange(s0[k0], s0[k0 + len(ds) - 1], .01); G_ = np.array([goc(ds, k0, u) for u in T]); d_ = (G_ - goc_) / 360; qua = np.nonzero(np.floor(d_[1:]) != np.floor(d_[:-1]))[0]
            if not len(qua): continue
            u = t - T[qua[0]]
            if u < 0: continue
            b = lo('net', u, 28, 'lan_vai'); xuoi = ds[-1] > ds[0]
            if u < .3: dau_ = True; lac = 4 * np.sin(u * 70) * (1 - u / .3)
            if b is not None and u < .34:
                if (np.sin(ra) > 0) == xuoi: b = b.transpose(Image.FLIP_LEFT_RIGHT)      # phía trước: quạt đi từ phải sang trái nếu quay xuôi
                (tr if np.sin(ra) > 0 else vat).append((lambda b=co(b, .55), p=p, mo=1 - em((u - .14) / .14): giua(P, b, p[0], p[1] - 26, mo)) if np.sin(ra) > 0 else (p[1] + 1, lambda b=co(b, .55), p=p, mo=1 - em((u - .14) / .14): giua(P, b, p[0], p[1] - 26, mo)))
        v = w - .03 * j
        if v > 0:
            lui = 78 * em(v / .4); nay = 34 * np.sin(np.pi * min(1, v / .42)); dau_ = v < .95
            b = lo('gon', v, 20, 'lan_vai') if v < .28 else None
            if b is not None: vat.append((p[1] + 2, lambda b=co(b, .9), p=p, mo=1 - em((v - .15) / .13): day(P, b, p[0], p[1] + 4, mo)))
        c = _coc[3 if dau_ else [0, 1, 2][int(t * 5 + j) % 3]]
        if np.cos(ra) > 0: c = c.transpose(Image.FLIP_LEFT_RIGHT)
        cp = (p[0] + np.cos(ra) * lui + lac, p[1] + np.sin(ra) * lui * .55 - nay)
        vat.append((p[1], lambda c=c, cp=cp, mo=1 - em((v - .85) / .35) if v > 0 else 1: day(P, c, *cp, mo, (24, 31, 69, 66))))
    nguoi = (Y, lambda: dan(P, f[cur], X - CH[0] * 2, Y - CH[1] * 2))
    [q() for q in sau]; [q() for _, q in sorted(vat + [nguoi], key=lambda x: x[0])]; [q() for q in tr]



# chiêu 2 Quạt Của Bà Lão (user chọn A Gió sợi mảnh 19/12; bản sóng nước bị chê): phẩy 1 múc gió kéo quái từ xa về nửa đường (múc ở 3), phẩy 2 kéo tiếp, bay chéo lên chụm giữa trời trước mặt (10),
# 15-24 lấy đà, cười, chỉ tay, phẩy 3 thổi cả bầy bay tít (27, xuống 28), 31-39 giữ, 40-45 về thủ.
# Gió = nhiều sợi nhỏ (tools/vfx_gio_quat.py) bay nối nhau theo đúng đường quái bị kéo, xoay theo hướng bay.
KEO1, KEO2, DA = 3, 10, {'east': 27, 'south': 28, 'north': 27}
XA2 = [(6.2, -.5), (7.2, .6), (8.0, -.3), (8.9, .35)]      # chỗ đứng lúc đầu (m tới, m ngang)
GIUA2 = {1: [(2.0, .95, 0), (3.15, 1.1, 0), (2.2, 2.1, 0), (3.3, 2.25, 0)], 0: [(3.9, .8, -.75), (4.4, .9, .72), (4.0, 1.9, -.66), (4.5, 2.0, .82)]}      # chụm giữa trời (m tới, m cao, m ngang); 1 = hướng ngang
MEP = {'east': (62, -46), 'south': (-10, -18), 'north': (14, -66)}      # mép quạt lúc phẩy 3, so với chân
_R = np.random.RandomState(4)
KEO_SOI = [(_R.uniform(0, .34), _R.uniform(-1, 1), _R.uniform(.5, .95), _R.randint(3), _R.uniform(.34, .46), _R.uniform(0, 1)) for _ in range(28)]      # trễ, lệch, cỡ, hình, thời gian bay, pha
BUNG_SOI = [(_R.uniform(0, .3), _R.uniform(-1, 1), _R.uniform(.6, 1.1), _R.randint(3), _R.uniform(.3, .42), _R.uniform(0, 1)) for _ in range(44)]
_SOI = {0: ('soi1', [8, 1, 2, 1]), 1: ('soi2', [8, 0]), 2: ('soi4', [1, 2, 3, 4, 5, 6, 7, 8])}      # khung dùng được (soi1, soi2 có khung tắt hẳn giữa vòng)


def soi(k, q): ten, ks = _SOI[k]; return hu(ten, 'gio_quat')[ks[int(q) % len(ks)]]
def vao_ra(u): return float(np.clip(u / .18, 0, 1) * np.clip((1 - u) / .35, 0, 1))


def dat_o(a, y): a.info['dat'] = y; return a      # ghi chỗ đứng trên đất (cho tools/ghep_quat_nam.py, không đổi hình)


def huong_bay(a, dx, dy):      # hình vẽ đầu ở bên phải: xoay theo hướng bay trên màn, bay sang trái thì lật để không lộn ngược
    goc = np.degrees(np.arctan2(-dy, dx))
    if dx < -1e-6: a = a.transpose(Image.FLIP_LEFT_RIGHT); goc -= 180
    return a.rotate(goc, resample=Image.NEAREST, expand=True)


def ba_lao(P, h, X, Y, t):
    _nap4(); f, gg, s0 = B[h]; cur = max([i for i in range(len(gg)) if s0[i] <= t + 1e-6], default=0); RUNG[h] = 0; hx, hy = HG[h]; T1, T2, T3 = s0[KEO1], s0[KEO2], s0[DA[h]]; k_ = 1.25
    def cho(d, c=0., l=0.): return (X + d * NG, Y + l * SA - c * C) if hx else (X + l * NG * 1.25, Y + hy * d * k_ * SA - c * C)
    sau, tr = [], []
    # 1. gió kéo: từ xa dưới đất chạy chéo lên cao gần người, mỗi cái phẩy một đợt
    for T, (d0, c0), (d1, c1), n in ((T1, (8.8, .2), (3.2, 1.2), 20), (T2, (6.4, .7), (1.5, 2.3) if hx else (2.9, 1.5), 28)):
        for tre, lech, z, k, dai, pha in KEO_SOI[:n]:
            u = (t - T + .05 - tre) / dai
            if not 0 < u < 1: continue
            def o(u):
                q = 1 - (1 - u) ** 1.6; d = d0 + (d1 - d0) * q; c = c0 + (c1 - c0) * q ** 1.4
                return cho(d, max(.1, c + lech * (.95 - .5 * q))) if hx else cho(d, c, lech * (1.7 - 1.1 * q))
            p, p2 = o(u), o(min(1, u + .03)); a = huong_bay(co(soi(k, t * 18 + pha * 8), z if hx else z * .85), p2[0] - p[0], p2[1] - p[1]); dat_o(a, cho(d0 + (d1 - d0) * (1 - (1 - u) ** 1.6))[1])
            (tr if (lech < -.3 if hx else pha < .35 and hy > 0) else sau).append(lambda a=a, p=p, mo=vao_ra(u): giua(P, a, *p, mo))
    # 2. phẩy 3: gió xòe từ mép quạt thổi thẳng qua bầy đang lơ lửng
    w = t - T3; mx, my = X + MEP[h][0], Y + MEP[h][1]; goc0 = 7 if hx else -90 * hy
    if w >= 0:
        RUNG[h] = 5 * (1 - w / .2) if w < .2 else 0
        if w < .4:
            z = (.6 if hx else .45) + (.7 if hx else .5) * em(w / .2); a = co(hu('phong_mu', 'gio_quat')[0], z); yy, xx = np.mgrid[:a.height, :a.width]; x = np.array(a); r = np.hypot(xx, yy - a.height / 2) / a.width
            x[..., 3] = (x[..., 3] * np.clip((r - 1.1 * max(0, w - .1) / .3) / .25 + (1 if w < .1 else 0), 0, 1)).astype(np.uint8); L = a.width + 120 * w / .4; a = Image.fromarray(x)
            a = a if hx else a.rotate(goc0, expand=True); g0 = np.radians(goc0 if not hx else 5); sau.append(lambda a=a, L=L: giua(P, a, mx + L * np.cos(g0), my - L * np.sin(g0), .6 * (1 - em((w - .2) / .2))))
        for tre, lech, z, k, dai, pha in BUNG_SOI:
            u = (w - tre) / dai
            if not 0 < u < 1: continue
            g1 = np.radians(goc0 + lech * (15 if hx else 23)); r = (60 + 560 * (1 - (1 - u) ** 1.5)) * (1 if hx else .72); p = (mx + r * np.cos(g1), my - r * np.sin(g1)); a = huong_bay(co(soi(k, t * 22 + pha * 8), z if hx else z * .85), np.cos(g1), -np.sin(g1)); dat_o(a, Y if hx else Y + hy * max(8, hy * (p[1] + 1.2 * C - Y)))
            (tr if (lech < 0 if hx else pha < .4 and hy > 0) else sau).append(lambda a=a, p=p, mo=vao_ra(u): giua(P, a, *p, mo))
    # 3. bầy quái
    vat = []
    for j, ((dx, l), (gd, gc, gl)) in enumerate(zip(XA2, GIUA2[abs(hx)])):
        tre = .05 * j; dau_ = t > T1 + tre; q1 = em((t - T1 - tre) / .62); q2 = em((t - T2 - tre * .6) / .55); dx = dx if hx else dx * .95; md, mc = dx * .5 + gd * .5, gc * .42      # sau phẩy 1: nửa đường, lơ lửng thấp
        d = dx + (md - dx) * q1 + (gd - md) * q2; c = mc * q1 + (gc - mc) * q2; goc = (12 - 34 * (j % 2)) * q1 + (16 + 18 * (j % 2)) * q2; l_ = l + (gl - l) * q2; mo = 1.
        if t > T1 + .3: c += .07 * np.sin(t * 7 + j * 1.9); goc += 5 * np.sin(t * 5 + j)
        v = w - .02 * j
        if v > 0:
            T = .75; u = min(1, v / T); d += (7.6 + .5 * j) * (1 - (1 - u) ** 1.8) * (1 if hx else .85); c = gc * (1 - u ** 2) + (1.3 if hy <= 0 else .7) * np.sin(np.pi * u) * (1 + .2 * (j % 2)); goc -= 540 * u; l_ = gl + (l * (1 if hx else 2.4) - gl) * u
            if u >= 1: c = .35 * np.sin(np.pi * min(1, (v - T) / .2)); goc = 0; mo = 1 - em((v - T - .2) / .35)
        a = _coc[3 if dau_ else [0, 1, 2][int(t * 5 + j) % 3]]; a = a if hx or l < 0 else a.transpose(Image.FLIP_LEFT_RIGHT); a = a.crop(a.getbbox()); r = a.height; a = a.rotate(goc if hx or l < 0 else -goc, resample=Image.NEAREST, expand=True) if abs(goc) > 1 else a; p = cho(d, c, l_)
        vat.append((cho(d, 0, l_)[1], lambda a=a, p=p, r=r, mo=mo: giua(P, a, p[0], p[1] - r, mo)))
    nguoi = [lambda: dan(P, f[cur], X - CH[0] * 2, Y - CH[1] * 2)]; vat = [q for _, q in sorted(vat, key=lambda x: x[0])]
    for q in (sau + vat + tr + nguoi if h == 'north' else sau + nguoi + vat + tr if hx else nguoi + sau + vat + tr): q()


# chiêu 3 Say Sóng (user chọn 19/12, bản CHỦ ĐỘNG: anh tự lao vào, không chờ quái đánh): chạy loạng choạng (0-11), chúi tới vả quạt (trúng ở 13), hích hông cuốn cả bầy đi (18), ngả ra sau đá hất cả đám (23),
# nhảy theo xoay vả một vòng (29-34) văng hết, kể cả con đánh lén sau lưng; 37-45 lảo đảo giữ, 46-51 về thủ. Cả chiêu đi chừng 9 m (user chê bản đầu 3 m gần như đứng yên). Nét vả mảnh da2, chớp trúng no (tools/vfx_say_song.py) + sợi gió soi của chiêu 2.
VA, HICH, DA3, XOAY3 = 13, 18, 23, 30
DI = [(0, .1), (1, .35), (12, 3.7), (13, 4.6), (15, 4.95), (16, 5.05), (18, 6.3), (20, 6.75), (22, 6.85), (23, 7.05), (27, 7.2), (28, 7.3), (31, 8.6), (33, 9.0), (51, 9.0)]      # (khung, đã đi tới mấy m)
LAC = [(0, 0), (3, .34), (7, -.36), (10, .3), (13, 0), (17, -.12), (20, 0), (51, 0)]      # đi ngoằn ngoèo: (khung, lệch ngang m)
BAY3 = [(5.7, -.42), (6.35, .5), (7.0, -.45), (7.5, .42)]      # chỗ đứng lúc đầu (m tới, m ngang)
DON3 = [(8.1, -.3), (8.3, .42), (8.75, -.35), (9.0, .35)]      # sau cú hích: bị cuốn đi, dồn một chỗ
_R3 = np.random.RandomState(9)
SOI3 = [(_R3.uniform(0, 1), _R3.uniform(-1, 1), _R3.uniform(.45, .85), _R3.randint(3), _R3.uniform(.26, .38), _R3.uniform(0, 1)) for _ in range(46)]


def net_va(w, dai, goc, z, lat=False):      # nét vả: hiện dần từ đuôi tới đầu rồi tắt dần từ đuôi; goc = hướng đầu nét (0 = phải, 90 = lên)
    if not 0 <= w < dai: return None
    a = hu('da2', 'say_song')[0]; x = np.array(a); k = 1 - np.mgrid[:a.height, :a.width][0] / a.height; u = w / dai      # k: 0 đuôi (dưới) -> 1 đầu (trên)
    x[..., 3] = (x[..., 3] * np.clip((u / .35 - k) * 5 + 1, 0, 1) * np.clip((k - (u - .4) / .6 * 1.1) * 4 + (1 if u < .4 else 0), 0, 1)).astype(np.uint8); a = co(Image.fromarray(x), z)
    if lat: a = a.transpose(Image.FLIP_LEFT_RIGHT)
    return a.rotate(goc - 90, resample=Image.NEAREST, expand=True)


def chop(w, z):
    f = hu('no', 'say_song'); k = int(w * 26); return co(f[[0, 1, 2, 3, 4][k]], z) if 0 <= w and k < 5 else None


def say_song(P, h, X, Y, t):
    _nap4(); f, gg, s0 = B[h]; cur = max([i for i in range(len(gg)) if s0[i] <= t + 1e-6], default=0); RUNG[h] = 0; hx, hy = HG[h]
    T1, T2, T3, T4 = s0[VA], s0[HICH], s0[DA3], s0[XOAY3]; s = float(np.interp(t, [s0[k] for k, _ in DI], [v for _, v in DI])); k_ = 1. if hx else 1.2
    def cho(d, l=0., c=0.): return (X + d * NG, Y + l * SA - c * C) if hx else (X + l * NG * 1.1, Y + hy * d * k_ * SA - c * C)
    lac_ = float(np.interp(t, [s0[k] for k, _ in LAC], [v for _, v in LAC])); chan = cho(s, lac_ * (1 if hx else 1.2)); sau, tr, vat = [], [], []; _ = tr if hy >= 0 else sau; them = .12 if hx else (1.15 if hy > 0 else .75); rong = 1 if hx else 1.35      # nhìn dọc: bầy đứng xa và thưa hơn để không che người
    for T, r in ((T1, 3), (T2, 4), (T3, 5), (T4 + .05, 6)):
        if 0 <= t - T < .14: RUNG[h] = r * (1 - (t - T) / .14)
    # 1. nét vả quạt ngang, nét đá hất lên
    def dat(o, a, p, mo=1.):
        if a is not None: o.append(lambda: giua(P, a, *p, mo))
    w = t - T1 + .03; dat(sau, net_va(w, .24, -4 if hx else (-10 if hy > 0 else 8), .62 if hx else .7, hx == 0 and hy > 0), (chan[0] + 92, chan[1] - 34) if hx else (chan[0] + 4, chan[1] + (16 if hy > 0 else -92)))
    w = t - T3 + .02; q = cho(s + (1.75 if hx else 2.1), 0, 1.15 if hx else .9); dat(sau, net_va(w, .28, 80 if hx else 90, .85 if hx else .75, hy < 0), q)
    # 2. sợi gió theo từng đòn: vả = lướt tới, hích = đẩy tới, đá = hất lên, xoay = văng xoắn ra quanh người
    def bay(T, n, duong, z0=1., i0=0, tre0=.1):
        for tre, lech, z, k, dai, pha in SOI3[i0:i0 + n]:
            u = (t - T - tre * tre0) / dai
            if not 0 < u < 1: continue
            p, p2 = duong(u, lech, pha), duong(min(1, u + .04), lech, pha); a = huong_bay(co(soi(k, t * 22 + pha * 8), z * z0), p2[0] - p[0], p2[1] - p[1]); o = tr if p[1] > chan[1] - 34 else sau
            o.append(lambda a=a, p=p, mo=vao_ra(u): giua(P, a, *p, mo))
    e_ = lambda u: 1 - (1 - u) ** 1.7
    bay(T1, 10, lambda u, l, q: cho(5.1 + them + 2.6 * e_(u), l * .55, .55 + .35 * np.sin(q * 6)), .8)
    bay(T2, 12, lambda u, l, q: cho(6.6 + them + 2.5 * e_(u), l * (.35 + .5 * u), .5 + .4 * np.sin(q * 6)), .8, 8)
    bay(T3, 14, lambda u, l, q: cho(7.6 + them + 1.0 * q + .3 * u, l * .7, .2 + (2.5 if hy <= 0 else 1.3) * e_(u)), .8, 20)
    for k in range(2, 13):      # gió cuốn sau lưng theo từng bước chạy
        s1 = float(np.interp(k, [a for a, _ in DI], [v for _, v in DI])); bay(s0[k], 1, lambda u, l, q: cho(s1 - 1.5 + .9 * u, l * .4, .2 + .6 * q), .65, 30 + k, 0)
    def xoan(u, l, q):
        g = np.radians((q * 360 + 200 * e_(u)) % 360); r = 30 + 175 * e_(u); return chan[0] + np.cos(g) * r, chan[1] - 30 + np.sin(g) * r * .56 + l * 10
    bay(T4 - .06, 46, xoan, .95, 0, .24)
    # 3. bầy quái: 4 con trước mặt + 1 con đánh lén sau lưng
    for j in range(5):
        mo = 1.; goc = 0.; c = 0.; lac = 0
        if j < 4:
            (d0, l0), (d1, l1) = BAY3[j], DON3[j]; d0 += them; d1 += them; l0 *= rong; l1 *= rong; d0 -= .25 * em(t / T1); w1 = t - T1 - .02 * j; w2 = t - T2 - .03 * j; w3 = t - T3 - .025 * j; d, l = d0, l0; dau_ = False
            if w1 > 0 and j < 2: d += .6 * em(w1 / .18); dau_ = True; goc = -14 * np.sin(np.pi * min(1, w1 / .22)); lac = 4 * np.sin(w1 * 70) * max(0, 1 - w1 / .25)
            if w2 > 0: e = em(w2 / .3); d += (d1 - d) * e; l += (l1 - l) * e; c = .32 * np.sin(np.pi * min(1, w2 / .22)); dau_ = True; goc = -18 * np.sin(np.pi * min(1, w2 / .22))
            if w1 > 0 and w3 <= 0: d = max(d, s + them + [.8, 1.05, 1.5, 1.8][j])      # anh đi tới đâu, bầy bị cuốn tới đó, không chồng lên người
            if w3 > 0: e = 1 - (1 - min(1, w3 / .34)) ** 2; c = (1.45 + .3 * (j % 2)) * (.62 if hy > 0 else 1) * e + .05 * np.sin(t * 9 + j); d += .9 * e; goc = (28 + 14 * j) * (1 if j % 2 else -1) * e
            dd, dl = d - 8.3, l; xa = 3.4 if hx else 2.6
            no_ = [(T1, j == 0), (T2, j == 1), (T3, j == 0), (T3 + .05, j == 3)]
        else:
            d0, l0 = (-1.5, .75) if hx else (-1.7, 1.15); d = d0 + (s - (.95 if hx else 1.25) - d0) * em(t / s0[27]) if t < T4 else float(np.interp(T4, [s0[k] for k, _ in DI], [v for _, v in DI])) - (.95 if hx else 1.25); l = l0 * (1 - .35 * em(t / s0[27])); dau_ = False; c = .1 * abs(np.sin(t * 9)) if t < s0[27] else 0; dd, dl = -1.0, l; xa = 2.4; no_ = []
        w4 = t - T4 - [.02, .05, .03, .06, .1][j]
        if w4 > 0:
            T = .62; u = min(1, w4 / T); e = 1 - (1 - u) ** 1.8; n = np.hypot(dd, dl) or 1; d += dd / n * xa * e; l += (dl / n * 1.2 + (dl > 0) * .5 - (dl < 0) * .5) * e * 1.2; c = c * (1 - u ** 2) + .9 * np.sin(np.pi * u); goc += 430 * u * (1 if dd < 0 else -1); dau_ = True
            if u >= 1: c = .28 * np.sin(np.pi * min(1, (w4 - T) / .18)); goc = 0; mo = 1 - em((w4 - T - .25) / .35)
        no_.append((T4 + [.02, .05, .03, .06, .1][j], j in (0, 3, 4)))
        a = _coc[3 if dau_ else [0, 1, 2][int(t * 5 + j) % 3]]; lat = (j == 4) if hx else l > 0; a = a.transpose(Image.FLIP_LEFT_RIGHT) if lat else a; a = a.crop(a.getbbox()); r = a.height; a = a.rotate(goc, resample=Image.NEAREST, expand=True) if abs(goc) > 1 else a; p = cho(d, l, c); p = (p[0] + lac, p[1])
        vat.append((cho(d, l)[1] + .5, lambda a=a, p=p, r=r, mo=mo: giua(P, a, p[0], p[1] - r, mo)))
        for T, co_ in no_:
            b = chop(t - T, .42 if T < T4 else .5) if co_ else None
            if b is not None: vat.append((cho(d, l)[1] + 2, lambda b=b, p=p, r=r: giua(P, b, p[0], p[1] - r)))
    vat.append((chan[1], lambda: dan(P, f[cur], chan[0] - CH[0] * 2, chan[1] - CH[1] * 2)))
    for q in sau + [q for _, q in sorted(vat, key=lambda x: x[0])] + tr: q()


# chiêu 4 Cầu Gió (user chọn 19/12): cuộn gió thành cầu tâng trên mặt quạt (0-7), đập cú 1 (12), cầu trúng bầy bật lại, anh chạy theo (15-24), cúi đỡ hất cú 2 (25), cầu trúng bầy bật vọt lên trời,
# anh nhảy theo (27-33), đập cú 3 (33) nổ tung giữa bầy; 37-45 giữ, 46-51 về thủ. Cầu to dần sau mỗi cú. Cả chiêu đi chừng 7 m, cầu chỉ là vật anh đập: lúc nào anh cũng chạy theo tới sát bầy.
CUON, DAP1, DAP2, BAT4, DAP3, XUONG4 = 2, 12, 25, 27, 33, 35
DI4 = [(0, 0), (8, 0), (12, .6), (15, .9), (24, 4.5), (26, 4.8), (33, 6.6), (35, 6.95), (51, 6.95)]
BAY4 = [(6.1, -.4), (6.8, .48), (7.6, -.45), (8.2, .4)]
TAY4 = {'east': [(54, -78), (74, -56), (64, -36), (66, -84)], 'south': [(-50, -80), (-12, -14), (-20, 16), (-4, 14)], 'north': [(48, -96), (34, -78), (54, -62), (10, -116)]}      # chỗ cầu chạm quạt lúc tâng / đập 1 / đập 2 / đập 3 (điểm ảnh từ chân)
CO4 = [.24, .4, .58, .82]      # cỡ cầu: tâng, sau cú 1, sau cú 2, sau cú 3
_R4 = np.random.RandomState(13)
SOI4 = [(_R4.uniform(0, 1), _R4.uniform(-1, 1), _R4.uniform(.5, .95), _R4.randint(3), _R4.uniform(.28, .42), _R4.uniform(0, 1)) for _ in range(54)]


def cau_gio(P, h, X, Y, t):
    _nap4(); f, gg, s0 = B[h]; cur = max([i for i in range(len(gg)) if s0[i] <= t + 1e-6], default=0); RUNG[h] = 0; hx, hy = HG[h]; H = lambda ten: hu(ten, 'cau_gio')
    T0, T1, T2, T3 = s0[CUON], s0[DAP1], s0[DAP2], s0[DAP3]; k_ = 1. if hx else 1.2; them = .75 if hx else (1.9 if hy > 0 else 2.5); rong = 1 if hx else 1.35
    di = lambda u: float(np.interp(u, [s0[k] for k, _ in DI4], [v for _, v in DI4]))
    def nhay(u): v = (u - s0[BAT4]) / (s0[XUONG4] - s0[BAT4]); return 1.35 * 4 * v * (1 - v) if 0 < v < 1 else 0.
    def cho(d, l=0., c=0.): return (X + d * NG, Y + l * SA - c * C) if hx else (X + l * NG * 1.1, Y + hy * d * k_ * SA - c * C)
    def tay(i, u): q = cho(di(u), 0, nhay(u)); return q[0] + TAY4[h][i][0], q[1] + TAY4[h][i][1]
    chan = cho(di(t)); than = cho(di(t), 0, nhay(t)); vat = []
    tam = (7.9 + them, 0)      # chỗ nổ (m tới, m ngang)
    G1, G2 = T1 + .2, T2 + .15; TN = T3 + .11      # lúc cầu trúng bầy: cú 1, cú 2, nổ
    dich1 = cho(BAY4[0][0] + them - .2, -.1, .65); dich2 = cho(BAY4[1][0] + them + .35, 0, .6); dichn = cho(*tam, .35)
    def cau(u):      # chỗ quả cầu trên màn (x, y), cỡ, mặt đất ngay dưới (để xếp lớp)
        tron = lambda a, b, q, cao: (a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q - cao * 4 * q * (1 - q))
        if u < T0: return None
        if u < T1:
            q = (u - T0) / (T1 - T0); a = tay(0, u); z = CO4[0] * em((u - T0) / .3); nay = 26 * abs(np.sin(np.pi * q * 2.5)) if q < .8 else 26 * (1 - (q - .8) / .2) * .6; b = tay(1, T1); e = em((q - .8) / .2)
            return (a[0] + (b[0] - a[0]) * e, a[1] - nay + (b[1] - a[1]) * e), z
        if u < G1: q = (u - T1) / (G1 - T1); return tron(tay(1, T1), dich1, q, 10), CO4[0] + (CO4[1] - CO4[0]) * em(q * 2)
        if u < T2: q = (u - G1) / (T2 - G1); return tron(dich1, tay(2, T2), q, 74), CO4[1]
        if u < G2: q = (u - T2) / (G2 - T2); return tron(tay(2, T2), dich2, q, 6), CO4[1] + (CO4[2] - CO4[1]) * em(q * 2)
        if u < T3: q = (u - G2) / (T3 - G2); return tron(dich2, tay(3, T3), 1 - (1 - q) ** 1.5, 60), CO4[2]
        if u < TN: q = (u - T3) / (TN - T3); return tron(tay(3, T3), dichn, q, 0), CO4[2] + (CO4[3] - CO4[2]) * em(q * 2)
        return None
    for T, r in ((T1, 3), (G1, 4), (T2, 3), (G2, 5), (T3, 4), (TN, 9)):
        if 0 <= t - T < .16: RUNG[h] = max(RUNG[h], r * (1 - (t - T) / .16))
    lop_cau = chan[1] + (3 if hy > 0 else -3 if hy < 0 else 12)
    # 1. quả cầu + bóng mờ kéo theo lúc bay nhanh + sợi gió tách ra sau
    c = cau(t)
    if c:
        fc = H('cau3')[1:]
        if t >= T1:
            for i in (4, 3, 2, 1):
                b = cau(t - .022 * i)
                if b and t - .022 * i >= T1: vat.append((lop_cau - .5, lambda b=b, i=i: giua(P, co(fc[(int(t * 24) - i) % len(fc)], b[1] * (1 - .1 * i)), *b[0], .34 - .07 * i)))
        vat.append((lop_cau, lambda: giua(P, co(fc[int(t * 24) % len(fc)], c[1]), *c[0])))
    def soi_bay(T, n, duong, z0, i0=0, tre0=.1, lop=None):
        for tre, lech, z, k, dai, pha in SOI4[i0:i0 + n]:
            u = (t - T - tre * tre0) / dai
            if not 0 < u < 1: continue
            p, p2 = duong(u, lech, pha), duong(min(1, u + .04), lech, pha); a = huong_bay(co(soi(k, t * 22 + pha * 8), z * z0), p2[0] - p[0], p2[1] - p[1])
            vat.append((lop if lop is not None else p[1] + 34, lambda a=a, p=p, mo=vao_ra(u): giua(P, a, *p, mo)))
    e_ = lambda u: 1 - (1 - u) ** 1.7
    def cuon(u, l, q): g = np.radians(q * 360 + 300 * u); r = 78 * (1 - e_(u)) + 8; b = tay(0, T0 + .2); return b[0] + np.cos(g) * r, b[1] + np.sin(g) * r * .6      # gió bốn phía cuộn về mặt quạt thành cầu
    soi_bay(T0 - .12, 12, cuon, .55, 0, .3, lop_cau - 1)
    for T, i, b in ((T1, 1, dich1), (T2, 2, dich2)):
        a = tay(i, T); soi_bay(T - .02, 7, lambda u, l, q, a=a, b=b: (a[0] + (b[0] - a[0]) * e_(u) * 1.05 + (l * 22 if not hx else 0), a[1] + (b[1] - a[1]) * e_(u) + (l * 22 if hx else 0)), .7, 12 * i, .1, lop_cau - 1)
    def no_(u, l, q): g = np.radians(q * 360 + 70 * e_(u)); r = 30 + (165 + 32 * l) * e_(u); b = cho(*tam, .4); return b[0] + np.cos(g) * r, b[1] + np.sin(g) * r * .56
    soi_bay(TN, 54, no_, .95, 0, .1)
    w = t - TN
    if 0 <= w < .26:
        a = H('no')[min(2, int(w * 20))]; b = cho(*tam, .3); z = .85 + .42 * em(w / .2); vat.append((cho(*tam)[1] - 30, lambda a=co(a, z, z * .66), b=b, mo=1 - em((w - .1) / .16): giua(P, a, *b, mo)))
    # 2. nét vả theo cú đập, chớp ở chỗ quạt chạm cầu và chỗ cầu trúng quái
    for T, i, goc, z in ((T1, 1, 0 if hx else -90 * hy, .5), (T2, 2, 35 if hx else 60 if hy < 0 else -60, .5), (T3, 3, -50 if hx else -90 * hy, .6)):
        a = net_va(t - T + .03, .2, goc, z); p = tay(i, T)
        if a is not None: vat.append((chan[1] - 1, lambda a=a, p=p: giua(P, a, *p)))
        a = chop(t - T, .4)
        if a is not None: vat.append((lop_cau + 1, lambda a=a, p=p: giua(P, a, *p)))
    for T, p, z in ((G1, dich1, .45), (G2, dich2, .5), (TN, dichn, .6)):
        a = chop(t - T, z)
        if a is not None: vat.append((lop_cau + 60, lambda a=a, p=p: giua(P, a, *p)))
    # 3. bầy quái: cú 1 con đầu bật lùi, cú 2 cả đám dạt, nổ thì văng bốn phía
    for j, (d0, l0) in enumerate(BAY4):
        d, l = d0 + them, l0 * rong; goc = cao = lac = 0.; mo = 1.; dau_ = False; w1, w2, w3 = t - G1 - .03 * j, t - G2 - .02 * abs(j - 1), t - TN - .02 * j
        if w1 > 0 and j < 2: d += (.55 - .25 * j) * em(w1 / .18); cao = .35 * np.sin(np.pi * min(1, w1 / .26)); goc = -20 * np.sin(np.pi * min(1, w1 / .26)); dau_ = w1 < .5; lac = 4 * np.sin(w1 * 70) * max(0, 1 - w1 / .25)
        if w2 > 0: d += .35 * em(w2 / .2); cao = .55 * np.sin(np.pi * min(1, w2 / .3)); goc = -26 * np.sin(np.pi * min(1, w2 / .3)); dau_ = True; lac = 4 * np.sin(w2 * 70) * max(0, 1 - w2 / .25)
        if w3 > 0:
            dd, dl = d - tam[0] + (.9 if j else -.2), l - 0; n = np.hypot(dd, dl) or 1; T = .7; u = min(1, w3 / T); e = 1 - (1 - u) ** 1.8; xa = (3.6 if hx else 3.4 if hy > 0 else 2.6); d += max(.55, dd / n) * xa * e; l += dl / n * (1.5 if hx else 1.7) * e; cao = (1.9 if hx else .9 if hy > 0 else 1.5) * np.sin(np.pi * u) * (1 + .2 * (j % 2)); goc = -500 * u; dau_ = True
            if u >= 1: cao = .3 * np.sin(np.pi * min(1, (w3 - T) / .18)); goc = 0; mo = 1 - em((w3 - T - .25) / .35)
        a = _coc[3 if dau_ else [0, 1, 2][int(t * 5 + j) % 3]]; a = a if hx or l < 0 else a.transpose(Image.FLIP_LEFT_RIGHT); a = a.crop(a.getbbox()); r = a.height; a = a.rotate(goc, resample=Image.NEAREST, expand=True) if abs(goc) > 1 else a; p = cho(d, l, cao); p = (p[0] + lac, p[1])
        vat.append((cho(d, l)[1] + .5, lambda a=a, p=p, r=r, mo=mo: giua(P, a, p[0], p[1] - r, mo)))
    vat.append((chan[1], lambda: dan(P, f[cur], than[0] - CH[0] * 2, than[1] - CH[1] * 2)))
    for _, q in sorted(vat, key=lambda x: x[0]): q()


# chiêu 5 Trận Trên Boong (duyệt ý 19/12): 0-8 phẩy quạt, thuyền nước trồi lên nhấc anh và bầy (gọi ở 3); thuyền chạy tới suốt lúc đánh; 13/16/19 ba nhát đâm quạt khép; 25 quét chân, cả đám bật khỏi boong;
# 32 đá bay dồn bầy về mũi thuyền; 35-43 thu quạt lấy đà; 44-52 xoay trọn vòng, 48 quạt nước quét sạch boong, thuyền tan thành nước, anh đáp xuống đất.
GOI, DAM5, CHAN5, DA5, QUET5 = 3, (13, 16, 19), 25, 32, 48
DI5 = [(0, 0), (8, 0), (12, .25), (13, 1.1), (15, 1.2), (16, 1.85), (18, 1.95), (19, 2.5), (21, 2.55), (25, 3.0), (28, 3.1), (32, 4.9), (35, 5.1), (44, 5.1), (48, 5.5), (67, 5.5)]
THUYEN = {'east': ('ngang', 'ngang_12', (118, 90), 'ngang_tan2'), 'south': ('xuong', 'xuong_12', (104, 152), 'xuong_tan'), 'north': ('len', 'len_11', (91, 205), 'len_tan')}      # chỗ anh đứng trên ảnh thuyền (điểm ảnh gốc)
CAO5, XA5 = 64, 3.6      # boong cao hơn đất (điểm ảnh GIF); thuyền chạy tới bao xa (m)
NGANG5 = [-.34, .42, -.4, .34]
_R5 = np.random.RandomState(21)
SOI5 = [(_R5.uniform(0, 1), _R5.uniform(-1, 1), _R5.uniform(.5, .95), _R5.randint(3), _R5.uniform(.3, .45), _R5.uniform(0, 1)) for _ in range(60)]
_mat5 = {}; GHI5 = {}      # GHI5: boong đang ở đâu, cao, nghiêng bao nhiêu (cho tools/ghep_quat_nam.py)


def _thuyen(h):      # thuyền gốc: đáy từng cột (mực nước ôm theo thân), khoảng cách tới chỗ anh đứng, hạt nhiễu để hiện/tan
    if h not in _mat5:
        ten, goc, (px, py), _ = THUYEN[h]; a = np.array(Image.open(f'gen_ai/ket_qua/thuy/thuyen/{goc}.png').convert('RGBA'))[..., 3] > 0; H_, W_ = a.shape; yy, xx = np.mgrid[:H_, :W_]
        from scipy import ndimage; r = ndimage.gaussian_filter(np.random.RandomState(5).uniform(0, 1, (H_, W_)), 5); r = r.argsort(None).argsort().reshape(H_, W_) / r.size      # loang từng vũng tròn như nước, không vỡ ô vuông
        _mat5[h] = (np.where(a, yy, -1).max(0), np.hypot((xx - px) * (1 if h == 'east' else 1.6), (yy - py) * (2 if h == 'east' else 1)), r, yy)
    return _mat5[h]


def _quat_nuoc(k, goc, z):      # quạt nước lớn, xoay quanh chốt quạt; goc = hướng giữa lá quạt
    a = hu('quat2', 'thuyen')[k]; W = Image.new('RGBA', (400, 400)); W.paste(a, (200 - 85, 200 - 145)); return co(W.rotate(goc - 58, resample=Image.NEAREST), z)


def boong(P, h, X, Y, t):
    _nap4(); f, gg, s0 = B[h]; cur = max([i for i in range(len(gg)) if s0[i] <= t + 1e-6], default=0); RUNG[h] = 0; hx, hy = HG[h]; H = lambda ten: hu(ten, 'thuyen')
    T0 = s0[GOI]; D = [s0[k] for k in DAM5]; TC, TD, TQ = s0[CHAN5], s0[DA5], s0[QUET5]; TT = TQ + .1      # gọi thuyền, đâm, quét chân, đá, quạt nước quét, thuyền tan
    ten, goc_, (px, py), tan = THUYEN[h]; day_, xa, nhieu, yy = _thuyen(h)
    di = float(np.interp(t, [s0[k] for k, _ in DI5], [v for _, v in DI5]))
    u = np.clip((t - T0 - .14) / .34, 0, 1); nang = CAO5 * (1 + 2.2 * (u - 1) ** 3 + 1.2 * (u - 1) ** 2) if u > 0 else 0.      # trồi lên, vọt quá một chút rồi lắng
    v = np.clip((t - T0 - .4) / (TQ - T0 - .4), 0, 1); troi = XA5 * (v * v * (3 - 2 * v) * .5 + v * .5); song = np.clip((t - T0 - .4) / .3, 0, 1) * (t < TT)
    nhap = 5 * np.sin(t * 7) * song; goc = (np.interp(t, [T0, T0 + .3, D[0], D[2], TC, TD, TD + .12, TQ - .25, TQ, TT], [0, 3.5, 2.5, 3., 0, 2., -3.5, 1.5, -4, -4]) + 1. * np.sin(t * 9) * song) if hx and t > T0 else 0.
    roi = max(0., t - TT); dat = CAO5 * (1 - min(1, roi / .3) ** 2)      # thuyền tan: mọi thứ rơi về đất
    boong_cao = nang + nhap if t < TT else dat; nghieng = np.tan(np.radians(goc)) if t < TT else np.tan(np.radians(goc)) * max(0, 1 - roi / .15)
    neo = (X + troi * NG, Y) if hx else (X, Y + hy * troi * 29)      # chỗ anh đứng lúc đầu, trôi theo thuyền
    GHI5[h] = (neo[0] - X, neo[1] - Y, boong_cao, nghieng, neo[1] + (0 if hx else hy * di * 18))
    def cho(d, l=0., c=0., quai=False):
        if hx: return neo[0] + d * NG, neo[1] + l * SA - boong_cao - d * NG * nghieng - c * C
        return neo[0] + l * NG * 1.25, neo[1] + hy * (d * 18 + ((58 if hy > 0 else 86) if quai else 0)) - boong_cao - c * C
    nhay = 0.; w = (t - s0[30]) / (s0[35] - s0[30]); nhay = .55 * 4 * w * (1 - w) if 0 < w < 1 else 0.
    chan = cho(di); than = cho(di, 0, nhay); vat = []
    for T, r in ((T0 + .14, 6), (D[0], 2), (D[1], 2), (D[2], 3), (TC, 5), (TD, 7), (TQ, 10), (TT + .3, 4)):
        if 0 <= t - T < .18: RUNG[h] = max(RUNG[h], r * (1 - (t - T) / .18))
    # 1. thuyền: nước loang ra quanh chân anh thành boong, rồi cả thân trồi lên khỏi mặt đất; cuối chiêu tan thành nước
    goc_anh = (neo[0] - px * 2, neo[1] - py * 2)
    def tung(T, dx, dy, z, mo=1., lop=-1e6, n=26):      # cột nước tung, chân cột mờ dần để không lộ mép cắt
        w = t - T; k = int(w * n)
        if not 0 <= w or k > 5: return
        a = np.array(H('toe')[k]); g = np.clip((a.shape[0] - np.mgrid[:a.shape[0], :a.shape[1]][0]) / 46, 0, 1); a[..., 3] = (a[..., 3] * (g > np.random.RandomState(2).uniform(0, 1, g.shape))).astype(np.uint8); a = co(Image.fromarray(a), z); mo *= 1 - em((w - .12) / .11)
        vat.append((lop, lambda: giua(P, a, neo[0] + dx, neo[1] + dy - a.height, mo)))
    if T0 <= t < TT:
        a = np.array(H(ten)[int(t * 11) % 8]); q = (t - T0) / .2
        if q < 1.15: a[xa > (q * 1.1 + .05) * xa.max() * (.75 + .5 * nhieu)] = 0
        chim = max(0, (CAO5 - nang) / 2); a[yy > day_[None, :] - chim] = 0; a = Image.fromarray(a)
        if abs(goc) > .2: b = Image.new('RGBA', (a.width + 60, a.height + 60)); b.paste(a, (30, 30)); a = b.rotate(goc, resample=Image.NEAREST, center=(px + 30, py + 30)); goc_anh = (goc_anh[0] - 60, goc_anh[1] - 60)
        vat.append((-1e5, lambda a=a, y=boong_cao: dan(P, a, goc_anh[0], goc_anh[1] - y)))
    elif TT <= t < TT + .5:
        ks = [1, 2, 3, 4, 6, 6, 7] if hy > 0 else [1, 2, 3, 3, 5, 6, 7] if hy < 0 else [1, 2, 3, 4, 5, 5, 5]; k = int(roi * 15)
        if k < len(ks):
            a = np.array(H(tan)[ks[k]])
            if h == 'east': a[nhieu < (roi - .04) / .26] = 0
            vat.append((-1e5, lambda a=Image.fromarray(a), y=dat: dan(P, a, goc_anh[0], goc_anh[1] - y)))
    if T0 <= t < TT + .6:      # mặt nước rẽ quanh thân, đuôi loang mờ
        a = np.array(H('vung')[int(t * 13) % 8]); H_, W_ = a.shape[:2]; yv, xv = np.mgrid[:H_, :W_]; nh = np.resize(nhieu if hx else nhieu.T, (H_, W_)); q = (t - T0) / .34
        min_ = nh * .45 + np.random.RandomState(8).uniform(0, .55, (H_, W_)); a[(min_ > xv / 150) | (np.hypot(xv - 130, (yv - 84) * 2) > q * 330 * (.8 + .4 * nh)) | (nh < (t - TT) / .55)] = 0; a = Image.fromarray(a)
        if hx: a = co(a, 1.12, .84); p = (neo[0] + 150, neo[1] + 22)
        else: a = co(co(a, .86, 1.28).rotate(-90 * hy, expand=True, resample=Image.NEAREST), 1); p = (neo[0], neo[1] + (20 if hy > 0 else -80))
        vat.append((-2e5 + 1, lambda a=a, p=p: giua(P, a, *p, .95)))
    cot = [(-70, -30, .6), (60, -44, .8), (270, -34, .7), (420, -20, .5)] if hx else [(-95, hy * 40 - 30, .5), (95, hy * 40 - 30, .5), (-60, hy * 190 - 30, .55), (60, hy * 190 - 30, .55)]
    for i, (dx, dy, z) in enumerate(cot):      # trồi lên: cột nước ở mạn xa, chân cột khuất sau thân thuyền
        tung(T0 + .08 + .04 * i, dx, dy, z, .95, -1.5e5); tung(TT + .02 + .05 * i, dx, dy + 40, z * 1.05, 1., -9e4)
    for i in range(3 if hx else 2):      # giọt nước bắn quanh thân lúc trồi lên và lúc tan
        for T, z in ((T0 + .2, .9), (TT + .12, 1.15)):
            w = t - T - .05 * i; k = int(w * 14)
            if w >= 0 and k < 2: a = co(hu('xuong_tan', 'thuyen')[6 + k], z * (1.1 if hx else .6), z * (.45 if hx else .8)); p = (neo[0] + (i * 230 - 60 if hx else (i * 2 - 1) * 150), neo[1] + (60 if hx else hy * 90) - 40 * k); vat.append((9e4, lambda a=a, p=p, k=k: giua(P, a, *p, .95 - .2 * k)))
    # 2. thuyền chạy: sợi gió và bọt lùi dọc hai mạn
    if song > 0 and t < TT:
        for i, (tre, lech, z, k, dai, pha) in enumerate(SOI5[:16]):
            u_ = ((t / dai * .55 + tre) % 1); m_ = vao_ra(u_) * song * .75; ben = 1 if i % 2 else -1
            if hx: p = (neo[0] + 520 - 760 * u_, neo[1] + (70 + 14 * lech if ben > 0 else -196 + 18 * lech)); a = co(soi(k, t * 20 + pha * 8), z * .8).transpose(Image.FLIP_LEFT_RIGHT)
            else: p = (neo[0] + ben * (148 + 12 * lech), neo[1] + hy * (300 - 520 * u_) - 60); a = co(soi(k, t * 20 + pha * 8), z * .7).rotate(90 if hy > 0 else -90, expand=True)
            vat.append((8e4 if ben > 0 or not hx else -2e5, lambda a=a, p=p, m_=m_: giua(P, a, *p, m_)))
    # 3. nét đâm, nét quét chân, nét đá, chớp trúng
    mui = {'east': (80, -54), 'south': (-14, 4), 'north': (40, -92)}[h]
    for i, T in enumerate(D):
        q = cho(float(np.interp(T, [s0[k] for k, _ in DI5], [v_ for _, v_ in DI5]))); w = t - T; a = chop(w, .42 + .08 * i)
        if a is not None: vat.append((chan[1] + 90, lambda a=a, q=(q[0] + mui[0] + 8 * hx, q[1] + mui[1] + 8 * hy): giua(P, a, *q)))
        if 0 <= w < .16:
            for lech in (-9, 0, 9):      # ba sợi gió mảnh theo mũi quạt
                e = 1 - (1 - w / .16) ** 2; a = co(soi(0, 3 + i), .42); a = huong_bay(a, hx, hy); p = (q[0] + mui[0] + hx * (70 * e - 40) + (lech if not hx else 0), q[1] + mui[1] + hy * (50 * e - 30) + (lech if hx else 0)); vat.append((chan[1] + 89, lambda a=a, p=p, w=w: giua(P, a, *p, .9 * (1 - w / .16))))
    for T, goc5, z, dx, dy in ((TC, 10 if hx else -90 * hy + 35, .62, 40 * hx, -14 + 26 * hy), (TD, 8 if hx else -90 * hy, .6, 60 * hx, -40 + 30 * hy)):
        a = net_va(t - T + .04, .2, goc5, z)
        if a is not None: vat.append((chan[1] - 1, lambda a=a, p=(than[0] + dx, than[1] + dy): giua(P, a, *p)))
    for T, dd, z in ((TC, 1.5, .6), (TD, 1.5, .85)):
        a = chop(t - T, z)
        if a is not None: vat.append((chan[1] + 95, lambda a=a, p=cho(di + dd, 0, .7, True): giua(P, a, *p)))
    # 4. quạt nước lớn vung ra rồi vỡ thành bọt
    w = t - TQ + .07
    if 0 <= w < .46:
        e = em(w / .16); dich = 28 if hx else -90 * hy; dau = dich + (115 if hx else 100); k = 0 if w < .17 else min(7, 1 + int((w - .17) * 24)); a = _quat_nuoc(k, dau + (dich - dau) * e, (.62 + .6 * e) if hx else (.5 + .3 * e))
        vat.append((chan[1] + (60 if hy >= 0 else -1), lambda a=a, p=(than[0] + 22 * hx, than[1] - 46), mo=min(1, w / .04) * (1 - em((w - .32) / .14)): giua(P, a, *p, mo)))
    for tre, lech, z, k, dai, pha in SOI5[16:]:      # gió quét theo quạt
        u_ = (t - TQ - tre * .12) / dai
        if not 0 < u_ < 1: continue
        def duong(q): e = 1 - (1 - q) ** 1.7; r = 40 + ((260 if hx else 165) + 40 * lech) * e; g = np.radians((pha - .5) * 110 + (0 if hx else 90 * hy)); b = cho(5.6, 0, .4); return b[0] + np.cos(g) * r, b[1] + np.sin(g) * r * .6
        p, p2 = duong(u_), duong(min(1, u_ + .04)); vat.append((p[1] + 40, lambda a=huong_bay(co(soi(k, t * 22 + pha * 8), z), p2[0] - p[0], p2[1] - p[1]), p=p, mo=vao_ra(u_): giua(P, a, *p, mo)))
    # 5. bầy quái: bị nhấc lên, thuyền nghiêng thì trượt về phía anh, trúng đòn, dồn về mũi, rồi văng khỏi thuyền
    DT5 = [[(0, 3.2), (D[0], 3.1), (D[0] + .08, 3.6), (D[1], 3.55), (D[1] + .08, 4.0), (D[2], 3.95), (D[2] + .1, 4.5), (TC, 4.4), (TD, 6.0), (TD + .2, 6.9)],
           [(0, 4.2), (T0 + .5, 4.2), (D[1], 3.8), (D[1] + .08, 4.25), (D[2], 4.15), (D[2] + .1, 4.8), (TC, 4.7), (TD, 6.2), (TD + .2, 7.3)],
           [(0, 5.2), (T0 + .5, 5.2), (D[2], 4.6), (D[2] + .1, 5.1), (TC, 4.9), (TD, 6.2), (TD + .22, 7.2)], [(0, 6.2), (T0 + .5, 6.2), (TC, 5.3), (TD, 6.5), (TD + .2, 7.7)]]
    for j, ks in enumerate(DT5):
        d = float(np.interp(t, [a for a, _ in ks], [b for _, b in ks])); l = NGANG5[j] * (1 if hx else 1.35); cao = goc2 = lac = 0.; mo = 1.; dau_ = False
        if t < T0 + .14 and not hx: pass
        w = t - T0 - .2 - .03 * j
        if 0 < w < .34: cao = .5 * np.sin(np.pi * w / .34); dau_ = True      # giật mình khi boong trồi lên
        for i, T in enumerate(D):
            if j <= i and 0 <= t - T < .2: dau_ = True; lac = 5 * np.sin((t - T) * 75) * (1 - (t - T) / .2); goc2 = -14 * np.sin(np.pi * (t - T) / .2)
        if t > TC:
            q = min(1, (t - TC) / (TD - TC)); cao = 1.15 * np.sin(np.pi * .62 * q) * (1 - .12 * j); goc2 = -70 * q; dau_ = True
            if t > TD: q = min(1, (t - TD) / .2); cao = 1.15 * np.sin(np.pi * .62) * (1 - .12 * j) * (1 - q * q); goc2 = -70 - 290 * q
            if t > TD + .2: q = min(1, (t - TD - .2) / .16); cao = .22 * np.sin(np.pi * q); goc2 = 0
        w = t - TQ - .03 * j
        if w > 0:
            q = min(1, w / .72); e = 1 - (1 - q) ** 1.7; d += (2.9 if hx else 5.) * e * ([.7, 1.1, 1.3, 1.45][j] if hx else 1 - .1 * j); l += (.9 if hx else 1.25) * (1 if l > 0 else -1) * e * (1 if j < 2 else .45); cao = (2. if hx else 1.2 if hy > 0 else 1.7) * np.sin(np.pi * q) * (1 + .15 * (j % 2)); goc2 = -540 * q; dau_ = True
            if q >= 1: cao = .25 * np.sin(np.pi * min(1, (w - .72) / .16)); goc2 = 0; mo = 1 - em((w - .95) / .35)
        a = _coc[3 if dau_ else [0, 1, 2][int(t * 5 + j) % 3]]; a = a if hx or l < 0 else a.transpose(Image.FLIP_LEFT_RIGHT); a = a.crop(a.getbbox()); r = a.height; a = a.rotate(goc2, resample=Image.NEAREST, expand=True) if abs(goc2) > 1 else a; p = cho(d, l, cao, True)
        vat.append((cho(d, l, 0, True)[1] + .5, lambda a=a, p=(p[0] + lac, p[1]), r=r, mo=mo: giua(P, a, p[0], p[1] - r, mo)))
    vat.append((chan[1], lambda: dan(P, f[cur], than[0] - CH[0] * 2, than[1] - CH[1] * 2)))
    for _, q in sorted(vat, key=lambda x: x[0]): q()


CHIEU = {'1': ('kn1_lan_vai', 'Quạt Lăn Vai', lan_vai), '2': ('kn2_ba_lao', 'Quạt Của Bà Lão', ba_lao), '3': ('kn3_say_song', 'Say Sóng', say_song), '4': ('kn4_cau_gio', 'Cầu Gió', cau_gio), '5': ('kn5_boong', 'Trận Trên Boong', boong)}
NHIP1 = {h: [.05] * 7 + [.045] * 9 + [.05] * 7 + [.05] * 7 + [.055] * 9 + [.05] * 3 + [.06] * 3 + [.09] * 4 + [.06] * 6 + [.4] for h in HU}
NHIP2 = {h: [.06, .07, .08, .06, .05, .06, .08] + [.06, .06, .07, .06, .05, .05, .06, .07] + [.05] * 4 + [.055] * 6 + [.05, .05, .045, .08, .06, .06] + [.07] * 9 + [.06] * 6 + [.4] for h in HU}
NHIP3 = {h: [.05] + [.048] * 11 + [.045, .05, .06, .05] + [.05, .05, .06, .06, .06, .05] + [.05, .055, .07, .07, .07, .06] + [.05, .045, .045, .05, .05, .045, .05, .06, .07] + [.07] * 9 + [.06] * 6 + [.4] for h in HU}
NHIP4 = {h: [.06] * 8 + [.055, .055, .055, .04, .05, .05, .05] + [.045] * 9 + [.05] + [.05, .045, .045, .05, .05, .05] + [.06, .045, .045, .05, .06, .07] + [.07] * 9 + [.06] * 6 + [.4] for h in HU}
NHIP5 = {h: [.07, .06, .07, .06, .07, .08, .08, .08, .08] + [.05, .05, .05, .07, .04, .05] + [.05, .04, .05, .05, .04, .07] + [.05] * 7 + [.05, .05, .05, .045, .07, .06, .06] + [.05] * 5 + [.06, .08, .1, .08] + [.05] + [.045] * 6 + [.06, .07] + [.07] * 9 + [.06] * 6 + [.4] for h in HU}
KH = {'1': ([(h, 460, 230, 300, c) for h, c in (('east', 'ngang'), ('south', 'xuống'), ('north', 'lên'))], 430),
      '2': ([('east', 860, 120, 400, 'ngang'), ('south', 460, 230, 170, 'xuống'), ('north', 460, 230, 620, 'lên')], 650),
      '3': ([('east', 860, 110, 400, 'ngang'), ('south', 480, 240, 175, 'xuống'), ('north', 480, 240, 660, 'lên')], 730),
      '4': ([('east', 880, 110, 440, 'ngang'), ('south', 540, 270, 170, 'xuống'), ('north', 540, 270, 680, 'lên')], 750),
      '5': ([('east', 1170, 262, 430, 'ngang'), ('south', 500, 250, 375, 'xuống'), ('north', 500, 250, 655, 'lên')], 830)}
DUOI = {'1': .2, '2': .2, '3': .2, '4': .2, '5': .3}


def dung(so):
    don, ten, ve = CHIEU[so]; B.clear(); NH = globals()['NHIP' + so]
    for h in HU: f = doc(f'gen_ai/don_moi/thuy_quat_nam/{don}/lan30/{h}/*.png'); f = f + [f[-1]]; gg = NH[h]; assert len(gg) == len(f), (h, len(gg), len(f)); B[h] = (f, gg, [sum(gg[:i]) for i in range(len(gg))])
    O, cao = KH[so]; A = []
    for k in range(int((max(sum(b[1]) for b in B.values()) + DUOI[so]) / DT)):
        W = Image.new('RGBA', (sum(o[1] for o in O), cao), (64, 78, 60, 255)); ox = 0
        for h, rg, X, Y, chu in O:
            P = Image.new('RGBA', (rg, cao)); ve(P, h, X, Y, k * DT); r = RUNG.get(h, 0); P = ImageChops.offset(P, round(r * (-1) ** k), round(r * .6 * (-1) ** (k // 2))) if r else P; W.alpha_composite(P, (ox, 0)); ImageDraw.Draw(W).text((ox + 12, 8), f'{ten} (quạt nam), {chu}', font=F, fill='white'); ox += rg
        A.append(W.convert('RGB'))
    return A


if __name__ == '__main__':
    so = sys.argv[1]; A = dung(so); P = [a.quantize(128 if so == '5' else 230, dither=0) for a in A]; print(len(A), len(A) * DT)
    for e, ms in (('', 30), ('_cham', 90)): P[0].save(f'gen_ai/tong_hop/quat_nam_chieu{so}{e}.gif', save_all=True, append_images=P[1:], duration=ms, loop=0)
    if len(sys.argv) > 3:
        I = [int(x) for x in sys.argv[2].split(',')]; r = 1200 / A[0].width; hh = round(A[0].height * r); V = Image.new('RGB', (2400, (len(I) + 1) // 2 * hh))
        for j, a in enumerate(I): V.paste(A[min(a, len(A) - 1)].resize((1200, hh)), (j % 2 * 1200, j // 2 * hh))
        V.save(sys.argv[3])
