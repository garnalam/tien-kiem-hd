"""Phác chiêu 5 rìu nữ "Khai Thiên" trên map thật (24/12, tích Bàn Cổ): khối hỗn độn tối cuộn lên sau lưng hai người. Luật lạ: trong hỗn độn chưa ai mất máu, mỗi lần hai lưỡi chạm nhau
   đòn đó hóa thành sao; địch đánh càng hăng sao càng nhiều. Sao xếp thành đường chân trời, cô chém MỘT nhát ngang theo đường đó: phần nhẹ bay lên thành trời, phần nặng lắng xuống thành núi sông.
   Hình + dáng: gen_ai/ket_qua/tho/rnu11/gen.py. python tools/phac_riu_nu_khai.py [khung,.. ảnh soi]"""
import sys; sys.path.insert(0, 'tools')
import phac_riu_nu_map3 as m3, phac_riu_nu_bung as pb
from phac_riu_nu_bung import *
from phac_riu_nu_bung import _k, _bong, _nhuom, _khung_dt, _ma
from gif_chieu_riu_nu_bung import noi2, ria
R11 = 'gen_ai/ket_qua/tho/rnu11/'; TK = 4.3; CXK, CYK = 650, GY - 158; DAYK = GY - 34
for _t in ('trungq', 'trungh', 'troiq', 'troit', 'datq', 'datm'): _k[('h8', _t)] = [Image.open(f'{R11}d_{_t}/{f}').convert('RGBA') for f in sorted(os.listdir(f'{R11}d_{_t}'))]
HD, HK, FD, FB = (f'../kn5/{q}' for q in ('h_dau/east_1', 'h_khai/east_1', 'f_danh/east_2', 'f_bay/east_1'))
NUK = lich([('d_keo/east_1', 4 + i, .04) for i in range(8)] + [(HD, k, g) for k, g in ((3, .04), (4, .05), (5, .04), (6, .05), (7, .05), (8, .05), (9, .05), (10, .04), (11, .045), (12, .05), (13, .05), (14, .05), (15, .04), (16, .06), (17, .05), (18, .045), (19, .045), (20, .045), (21, .045), (22, .04), (23, .04), (24, .06), (25, .05))]
           + [(HK, 2, .05)] + [(HK, k, .046) for k in range(3, 15)] + [(HK, 16, .05), (HK, 17, .05)] + [(HK, k, .06) for k in range(18, 31)] + [(HK, k, .06) for k in range(31, 41)] + [(HK, 40, 9)])
def lucn(b, k): return [s for s, q, i in NUK if (q, i) == (b, k)][0]
CK = [lucn(HD, 5), lucn(HD, 10), lucn(HD, 15), lucn(HD, 23)]; CAT = lucn(HK, 16); GOM = lucn(HK, 3); CD = GOM + .12; CS = CK + [CD]      # CD: cô đang lấy đà thì trúng đao, đòn đó cũng hóa sao
DIK = [(0, 'chay', 0)] + _ma([(FD, 1, .06), (FD, 2, .06), (FD, 3, .045), (FD, 4, .05), (FD, 5, .05), (FD, 7, .05)], CK[0] - .125) + _ma([(FD, 8, .05), (FD, 9, .04), (FD, 10, .05), (FD, 11, .05), (FD, 12, .05)], CK[1] - .06) + _ma([(FD, 13, .045), (FD, 14, .045), (FD, 16, .045), (FD, 17, .06), (FD, 19, .05), (FD, 20, .05), (FD, 22, .05)], CK[2] - .08) \
    + _ma([(FD, 23, .06), (FD, 24, .045), (FD, 25, .045), (FD, 26, .06), (FD, 28, .045), (FD, 29, .045), (FD, 30, .045), (FD, 31, .05)], CK[3] - .14) + _ma([(FD, 33, .11), (FD, 34, .05), (FB, 1, .05), (FB, 2, .06), (FB, 3, .06), (FB, 4, .1)], CD) + _ma([(FB, 7, .05), (FB, 8, .055), (FB, 9, .05), (FB, 10, .05), (FB, 11, .055)] + [(FB, k, .06) for k in range(12, 32)] + [(FB, 33, .06), (FB, 34, .06), (FB, 35, .06), (FB, 36, 9)], CAT + .03)
XNK = PC([0, .32, CK[0], CK[1], CK[2], CK[3] - .1, CK[3], GOM, GOM + .4, CAT - .03, CAT + .05, CAT + .3, 9], [404, 508, 540, 548, 566, 560, 580, 570, 560, 562, 604, 616, 616])
XDK = PC([0, CK[0] - .1, CK[0], CK[0] + .14, CK[1], CK[1] + .12, CK[2], CK[2] + .14, CK[3], CK[3] + .14, CD, CAT - .16, CAT + .02, CAT + .1, CAT + .34, CAT + .6, 9], [878, 744, 736, 750, 742, 754, 752, 768, 762, 776, 746, 764, 760, 800, 892, 904, 904])
ZDK = PC([0, CAT + .03, CAT + .14, CAT + .27, 9], [0, 0, 22, 0, 0]); VETN = [(CK[0] - .02, HD, 5), (CK[1], HD, 10), (CK[2] - .01, HD, 15), (CK[3] - .02, HD, 23)]
DVO = [(q, tai(DIK, q + .001)) for q in (CK[0] - .005, CK[1] - .01, CK[2] + .01, CK[3] + .01)] + [(CD, (FD, 32))]


def mep(a, r=16):      # mép khung hình mờ dần
    if ('mk', a.size) not in _k: yy, xx = np.mgrid[:a.height, :a.width]; _k[('mk', a.size)] = Image.fromarray((255 * np.clip(np.minimum(xx, a.width - 1 - xx) / r, 0, 1)).astype('uint8'))
    a = a.copy(); a.putalpha(ImageChops.multiply(a.split()[3], _k[('mk', a.size)])); return a
def cat_ngang(a, tren):      # nửa trên / nửa dưới của khối hỗn độn
    q = np.array(a); h = q.shape[0] // 2
    kc = (h - 1 - np.mgrid[:q.shape[0], :q.shape[1]][0]) if tren else (np.mgrid[:q.shape[0], :q.shape[1]][0] - h); g = np.exp(-np.clip(kc, 0, None) / 3.2)[..., None] * .92; f = q.astype(float); f[..., :3] = f[..., :3] * (1 - g) + np.array([255, 238, 186]) * g; f[kc < 0] = 0; f[..., 3] *= np.clip((kc + 1) / 3, 0, 1)
    return Image.fromarray(f.clip(0, 255).astype('uint8'))
def khed(t): w = t - CAT - .02; return .5 * khe(t) + 110 * tron(w, .2, .6)
def khe(t): w = t - CAT - .02; return 176 * tron(w, 0, .52) ** .8
def hon_don(P, t):      # khối hỗn độn: tụ lại từ sợi mây ở lần chạm đầu, xoáy chậm, bị nhát chém tách làm đôi
    a0 = CK[0] - .04
    if not a0 <= t < CAT + .62: return
    h = tron(t, a0, a0 + .42); im = noi2('trungh', 9.5 * (1 - h)) if h < 1 else noi2('trungq', ((t - a0 - .42) * 11) % 16); y = CYK + 3 * np.sin(2 * t); im = mep(im); m = .97 * tron(t, a0, a0 + .22)
    if t < CAT + .02: quang(P, _nhuom(im, (70, 96, 170), .5), CXK, y, .5 * m, 8); giua(P, im, CXK, round(y), m); return
    w = t - CAT - .02; d = khe(t); m = (1 - tron(w, .24, .6)); im = noi2('trungh', 7 * tron(w, .12, .66)) if w > .12 else _k[('h8', 'trungh')][0]; im = mep(im); giua(P, cat_ngang(im, True), CXK, round(y - d), m); giua(P, cat_ngang(im, False), CXK, round(y + d * .5), m)
def troi_dat(P, t):      # trời dâng lên từ đường chân trời, núi sông hiện ra dưới chân trời
    w = t - CAT - .03
    if not 0 <= w < 1.98: return
    h = tron(w, 0, .5); z = tron(w, 1.36, 1.92); im = noi2('troiq', (w * 9) % 16) if w < 1.36 else noi2('troit', 3 + 7 * (w - 1.36) / .56); q = np.array(im).astype(float); bb = _k.setdefault('dct', max(np.nonzero(np.array(_k[('h8', 'troiq')][0])[..., 3].any(1))[0])); yy, xx = np.mgrid[:q.shape[0], :q.shape[1]]; a_h = q.shape[0]
    y = DAYK - 40 - 26 * h - 10 * z; y0 = y - 2 * bb + a_h; sy = y0 - a_h + 2 * yy; q[..., 3] *= (np.clip((sy - CYK + khe(t) + 4) / 10, 0, 1) if w < .7 else 1) * (np.clip((CYK + khed(t) + 6 - sy) / 10, 0, 1) if w < .7 else 1) * (1 - .9 * tron(w, 1.7, 1.95)) * .97; am_ = np.clip(1 - w / .4, 0, 1) * .8; q[..., :3] = q[..., :3] * (1 - am_) + np.array([255, 250, 226]) * am_; a = Image.fromarray(q.clip(0, 255).astype('uint8'))
    quang(P, a, CXK, y0, .5 * h * (1 - z), 9); giua(P, a, CXK, round(y0))
    e = noi2('datq', (w * 8) % 12) if w < 1.36 else noi2('datm', 3 + 8 * (w - 1.36) / .56); q = np.array(e).astype(float); bd = _k.setdefault('dcd', max(np.nonzero(np.array(_k[('h8', 'datq')][0])[..., 3].any(1))[0])); yy = np.mgrid[:q.shape[0], :q.shape[1]][0]; hd = tron(w, .06, .56)
    sy = DAYK + 8 - 16 * (1 - hd) - 2 * bd + 2 * yy; q[..., 3] *= (np.clip((CYK + khed(t) + 6 - sy) / 10, 0, 1) * np.clip((sy - CYK + khe(t)) / 10, 0, 1) if w < .7 else 1) * np.clip((bd + 1 - yy) / 7, 0, 1) * (1 - tron(w, 1.74, 1.96)); am_ = np.clip(1 - (w - .06) / .42, 0, 1) * .75; q[..., :3] = q[..., :3] * (1 - am_) + np.array([255, 240, 190]) * am_; a = mep(Image.fromarray(q.clip(0, 255).astype('uint8')), 8); giua(P, a, CXK, round(DAYK + 8 - 16 * (1 - hd) - 2 * bd + a.height))
def _sao(co):      # ngôi sao nhỏ thu từ hình AI, ấm lại
    if ('sao', co) not in _k: a = Image.open(R11 + 'saon1_0.png').convert('RGBA'); a = _nhuom(a.crop(a.getbbox()), (255, 250, 220), .55).resize((co, co), Image.LANCZOS); b = Image.new('RGBA', (co + 20, co + 20)); b.paste(a, (10, 10)); _k[('sao', co)] = b
    return _k[('sao', co)]
_r = np.random.default_rng(5); SAO = []      # (lúc sinh, chỗ sinh, góc, bán kính, cỡ, chỗ trên chân trời)
_n = [4, 4, 5, 5, 5]; _x = np.linspace(-226, 226, sum(_n)); _o = _r.permutation(sum(_n)); _i = 0
for _j, _c in enumerate(CS):
    for _q in range(_n[_j]): SAO.append((_c + .012 * _q, _j, _r.uniform(0, 6.28), _r.uniform(.42, .95), 15 if _q == 0 else int(_r.choice([7, 9, 11])), _x[_o[_i]])); _i += 1
CHOP = [(0, 74), (0, 46), (0, 60), (0, 58), (0, 66)]
def cham_o(j): return (XNK(CS[j]) + XDK(CS[j])) / 2 + (16 if j < 4 else -40), GY - CHOP[j][1]
def sao(P, t, dx=0):      # đòn hóa sao: bật ra khỏi chỗ chạm lưỡi, cuốn theo vòng xoáy, rồi xếp thành đường chân trời
    if t > CAT + .3: return
    for s, j, g, r, c, x1 in SAO:
        w = t - s
        if w < 0: continue
        cx, cy = cham_o(j); cx += dx; th = g + 1.5 * w; ox, oy = CXK + 205 * r * np.cos(th), CYK + 112 * r * np.sin(th); k = tron(w, 0, .4); x, y = cx + (ox - cx) * k, cy + (oy - cy) * k; k = tron(t, max(GOM + .02, s + .06), CAT - .08); x, y = x + (CXK + x1 - x) * k, y + (CYK - y) * k
        m = tron(w, 0, .05) * (1 - tron(t, CAT + .02, CAT + .2)); im = _sao(c); quang(P, im, x, y, (.85 + .25 * np.sin(5 * t + g)) * m, 4); giua(P, im, round(x), round(y), m)
def chan_troi(P, t):      # đường chân trời: sợi sáng nối các sao, rồi lóe theo nhát chém
    a = tron(t, GOM + .3, CAT - .04); w = t - CAT
    if a <= 0 or w > .5: return
    b = _k.setdefault('nga', Image.open(R11 + 'ngang3_0.png').convert('RGBA').crop((28, 0, 252, 40)))
    if 'nga2' not in _k: L = np.zeros((60, 252, 4)); yy, xx = np.mgrid[:60, :252]; u = np.abs(xx - 125.5) / 125.5; day = 2.6 * (1 - u ** 2.4); mau = np.array(b).astype(float); c = mau[mau[..., 3] > 200][:, :3].max(0); L[..., :3] = c; L[..., 3] = 255 * np.clip(day - np.abs(yy - 29.5) + .5, 0, 1); _k['nga2'] = L
    q = _k['nga2'].copy(); u = np.abs(np.mgrid[:60, :252][1] - 125.5) / 125.5; q[..., 3] *= np.clip((a * 1.2 - u) * 6, 0, 1); im = Image.fromarray(q.clip(0, 255).astype('uint8')); m = (.4 * a if w < 0 else 1) * (1 - tron(w, .1, .5)); quang(P, _nhuom(im, (255, 214, 120), .6), CXK, CYK, 1.3 * m, 6); giua(P, im, CXK, CYK, m)
def nhat(P, t, dx=0):      # vệt nhát ngang, nằm trước người, mỏng, quét từ trái sang phải
    w = t - CAT + .03
    if not 0 <= w < .46: return
    a = _k.setdefault('vn', Image.open(R11 + 'vetn1_0.png').convert('RGBA')); q = np.array(a).astype(float); u = np.mgrid[:q.shape[0], :q.shape[1]][1] / q.shape[1]; q[..., 3] *= np.clip((tron(w, 0, .1) * 1.4 - u) * 5, 0, 1) * np.clip((u + 1.15 - 1.6 * tron(w, .12, .46)) * 3, 0, 1); q[..., 3] = np.clip(q[..., 3] * 1.1, 0, 255); im = Image.fromarray(q.clip(0, 255).astype('uint8')); x = XNK(CAT + .1) + dx + 74; m = 1 - tron(w, .26, .46); quang(P, _nhuom(im, (170, 214, 255), .4), x, GY - 54, 1.1 * m, 7); giua(P, im, round(x), GY - 54, m)
def do_(v):      # vệt đao của địch: đỏ lửa
    q = np.array(v).astype(float); s = q[..., 3:] / 255; q[..., :3] = np.where(s < .6, np.array([224, 62, 34]) * (.6 + .6 * s), np.array([224, 90, 50]) + (np.array([255, 236, 200]) - np.array([224, 90, 50])) * (s - .6) / .4); return Image.fromarray(q.clip(0, 255).astype('uint8'))
def vien_ng(t): return max(tron(t, CK[0], CK[0] + .3) * (1 - tron(t, CAT + 1.4, CAT + 1.8)) * .75, 0)
def nguoi_(P, b, k, x, y, lat, n_, mau, ri): a = tach(b, k)[0]; ax = 105 if lat else 104; a, ax = (ImageOps.mirror(a), a.width - ax) if lat else (a, ax); a = _nhuom(a, mau, n_) if n_ > .02 else a; ria(P, a, round(x) - 2 * ax, round(y) - 416, ri); dan(P, a, round(x) - 2 * ax, round(y) - 416)
def vetk(P, t, dx=0):
    for i, (s, b, k) in enumerate(VETN):
        if 0 <= t - s < .28 and tach(b, k)[1] is not None: v = tach(b, k)[1]; m = 1 - tron(t - s, .05, .28); x, y = round(XNK(s) + dx) - 208, GY - 416; quang(P, v, x + v.width, y + v.height, .7 * m, 6); dan(P, v, x, y, m)


def pvpk(P, t):
    xn, xd = XNK(t), XDK(t); hon_don(P, t); troi_dat(P, t); chan_troi(P, t); sao(P, t); bong_dat(P, xn, 0); bong_dat(P, xd, ZDK(t)); ri = vien_ng(t); b, k = tai(DIK, t); n_ = .3 * np.exp(-(t - CAT - .04) / .07) if t > CAT + .04 else 0
    for i, (s, (b_, k_)) in enumerate(DVO):
        if 0 <= t - s < .24 and b_ != 'chay' and tach(b_, k_)[1] is not None: v = _k.setdefault(('dv', i), do_(ImageOps.mirror(tach(b_, k_)[1]))); dan(P, v, round(XDK(s)) - 2 * (v.width - 105), GY - 416, .85 * (1 - tron(t - s, .04, .24)))
    if b == 'chay': a, q = _khung_dt('chay', int(t * 24), 'west'); dan(P, a, round(xd) - 2 * q[0], GY - 2 * q[1])
    else: nguoi_(P, b, k, xd, GY - ZDK(t), 1, n_, (255, 248, 226), ri)
    b, k = tai(NUK, t); vetk(P, t); nguoi_(P, b, k, xn, GY, 0, 0, VANG, ri); nhat(P, t)
    for j, c in enumerate(CS): x, y = cham_o(j); lua3(P, 'no', t - c, x, y, .26, .85, 4)
    lua3(P, 'no', t - CAT - .03, XDK(CAT) - 6, GY - 58, .34, 1., 5); d = 1 - .46 * tron(t, CAT + .05, CAT + .11); mau_(P, xd, GY - ZDK(t) - 140, d, 1 - .46 * tron(t, CAT + .6, CAT + 1.1))


QK = [(0, 742), (1, 800), (2, 862), (1, 926)]      # bốn con thay nhau xông vào; nhát cuối: hai con bay theo trời, hai con bị đất đè
def pvek(P, t):
    dx = -8; hon_don(P, t); troi_dat(P, t); chan_troi(P, t); sao(P, t, dx); ri = vien_ng(t); bong_dat(P, XNK(t) + dx, 0); D = []; VE = []
    for j, (loai, x0) in enumerate(QK):
        x = x0 + (1 - tron(t, 0, CK[0] - .06)) * (120 + 24 * j) + 11 * np.sin(4.2 * t + 1.7 * j); z = 5 * abs(np.sin(6 * t + j)) if CK[0] < t < CAT else 0.; pu = None; n_ = 0
        for i, c in enumerate(CS):
            if (0, 1, 2, 3, 0)[i] == j or (i == 3 and j == 0): w = t - c; lao = tron(t, c - .2, c - .02) * (1 - tron(w, 0, .22)); dich = max(0, x0 - 742); x -= dich * lao; z += 16 * np.sin(np.pi * np.clip((t - c + .2) / .2, 0, 1)) if j else 0; n_ = max(n_, .5 * np.exp(-w / .08) if w >= 0 else 0); pu = 2 + min(2, int(w / .08)) if 0 <= w < .2 else pu
        w = t - CAT - .04 - .03 * j; bay = j in (0, 2)
        if w > 0:
            n_ = .3 * np.exp(-w / .08); x += (46 if bay else 74) * tron(w, 0, .4)
            if bay: z += 168 * tron(w, 0, .55) + 6 * np.sin(4 * w) * tron(w, .4, .6) - (168 + 6 * np.sin(4 * w)) * float(np.clip((w - 1.3) / .34, 0, 1)) ** 2; pu = 2 + min(2, int(w / .12)) if w < 1.3 else 6 + min(3, int((w - 1.3) / .1))
            else: pu = 2 + min(1, int(w / .1)) if w < .2 else 6 + min(3, int((w - .2) / .09))
        z = max(0, z); bong_dat(P, x, z, .9); a = quai(loai, int(t * 9 + j) % 4 if pu is None else pu, pu is not None); a = _nhuom(a, (255, 246, 214), n_) if n_ > .03 else a; X0, Y0 = round(x) - 96, round(GY - z) - 130; ria(P, a, X0, Y0, ri * .8); dan(P, a, X0, Y0); D.append((x, GY - z - 104))
    b, k = tai(NUK, t); vetk(P, t, dx); nguoi_(P, b, k, XNK(t) + dx, GY, 0, 0, VANG, ri); nhat(P, t, dx)
    for j, c in enumerate(CS): x, y = cham_o(j); lua3(P, 'no', t - c, x + dx, y, .26, .85, 4)
    lua3(P, 'no', t - CAT - .03, 764, GY - 52, .34, 1., 5); d = 1 - .62 * tron(t, CAT + .05, CAT + .11); e = 1 - .62 * tron(t, CAT + .6, CAT + 1.1)
    for x, y in D: mau_(P, x, y, d, e, 48)


def rungk(t): w = t - CAT - .02; return (0, 0) if w < 0 else (0, 4 * tron(w, 0, .08) * (1 - tron(w, .08, .4)))
def khungk(k):
    t = k * D3; hai = t >= TK; u = t - TK if hai else t; m = nen_map(); P = m.copy(); khach(P, 'moc_gay_nam', 5, int(t * 12), round(352 - 26 * u), 430); khach(P, 'tho_dan_nu', 5, int(t * 12), round(946 + 34 * u), 470, 1)
    (pvek if hai else pvpk)(P, u); khach(P, 'thuy_truong_nu', 2, int(t * 8), 1118, 600); dx, dy = (round(q) for q in rungk(u))
    if dx or dy: P = Image.fromarray(np.pad(np.array(P), ((12, 12), (12, 12), (0, 0)), mode='edge')[12 - dy:732 - dy, 12 - dx:1292 - dx])
    for q in HUD: P.paste(m.crop(q), q[:2])
    P = P.convert('RGB'); ImageDraw.Draw(P).text((400, 18), 'Đánh quái' if hai else 'Đánh người', font=F1, fill=(255, 224, 130), stroke_width=3, stroke_fill=(20, 12, 10)); return P
BMK = R11 + 'bang_mau.png'
def bangk(V):      # 150 màu cảnh + 36 màu quái + 70 màu riêng của trời, núi sông, hỗn độn
    q = V.quantize(150, method=0, dither=0).getpalette()[:450]
    for ds, n in ([(quai(j, 0, False), 12) for j in range(3)] + [(_k[('h8', 'troiq')][0], 30), (_k[('h8', 'datq')][0], 24), (_k[('h8', 'trungq')][0], 16)]): a = np.array(ds.convert('RGBA')); q += Image.fromarray(a[a[..., 3] > 200][:, :3][None]).quantize(n, method=0, dither=0).getpalette()[:3 * n]
    b = Image.new('P', (8, 8)); b.putpalette((q + [0] * 768)[:768]); b.save(BMK)
def khungkq(k): return khungk(k).quantize(palette=_k['bmk'] if 'bmk' in _k else _k.setdefault('bmk', Image.open(BMK)), dither=0)


if __name__ == '__main__':
    n = int(round(2 * TK / D3)); soi = len(sys.argv) > 2; I = [int(x) for x in sys.argv[1].split(',')] if soi else list(range(n))
    with ProcessPoolExecutor(6 if soi else 12) as ex:
        if not soi: V = Image.new('RGB', (1280, 720 * 20)); [V.paste(a, (0, 720 * j)) for j, a in enumerate(ex.map(khungk, np.linspace(10, n - 12, 20).astype(int).tolist()))]; bangk(V)
        L = list(ex.map(khungk if soi else khungkq, I, chunksize=1 if soi else 4))
    if soi:
        print('cham', [round(c / D3) for c in CK], 'gom', round(GOM / D3), 'cat', round(CAT / D3)); V = Image.new('RGB', (4 * 480, -(-len(L) // 4) * 400))
        for j, a in enumerate(L): V.paste(a.crop((330, 90, 1002, 650)).resize((480, 400), Image.LANCZOS), (j % 4 * 480, j // 4 * 400)); ImageDraw.Draw(V).text((j % 4 * 480 + 4, j // 4 * 400 + 374), str(I[j]), font=F2, fill='red')
        V.save(sys.argv[2])
    else:
        with ProcessPoolExecutor(2) as ex: list(ex.map(rn.luu, [(L, f'gen_ai/tong_hop/riu_nu_chieu5_phac{e}.gif', ms) for e, ms in (('', 20), ('_cham', 60))]))
