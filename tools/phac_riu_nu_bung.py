"""Phác chiêu 4 rìu nữ, ý "Búng Rìu" (24/12; user: giữ năm viên đá, thử ý búng tay vô cực; dáng người bản trước đơ): mỗi nhát đánh một viên đá khảm vào rìu, nhát sau mang màu viên đó.
   Đủ năm viên: cô dựng rìu, búng ngón tay vào lưỡi, "keng", một nửa của địch tan thành bụi sáng năm màu. python tools/phac_riu_nu_bung.py [khung,.. ảnh soi]"""
import sys; sys.path.insert(0, 'tools')
import phac_riu_nu_map3 as m3
from phac_riu_nu_va import *
from phac_riu_nu_va import _k, _bong, _nhuom, _khung_dt, _ma
for _t in ('vong', 'keng'): _k[('h8', _t)] = [Image.open(f'{R9}d_{_t}/{f}').convert('RGBA') for f in sorted(os.listdir(f'{R9}d_{_t}'))]
L1, L2, KB, ET = (f'../kn4/{q}' for q in ('k_lien/east_1', 'k_lien2/east_2', 'k_bung/east_2', 'e_tan/east_1')); T5 = 5.2; MAU5 = ['do', 'lam', 'trang', 'luc', 'vang']
NU5 = lich([('d_keo/east_1', 4 + i, .04) for i in range(8)] + [(L1, 6, .04), (L1, 7, .045), (L1, 9, .05), (L1, 10, .045), (L1, 11, .035), (L1, 12, .05), (L1, 13, .05), (L1, 14, .07), (L1, 15, .03), (L1, 16, .045), (L1, 17, .05), (L1, 18, .05), (L1, 19, .045), (L1, 20, .045), (L1, 21, .045), (L1, 22, .05), (L1, 23, .05), (L1, 24, .03), (L1, 25, .045), (L1, 26, .06)]
           + [(L1, 27, .04), (L1, 28, .05), (L1, 29, .045), (L1, 30, .045), (L1, 31, .045), (L1, 32, .04), (L2, 9, .045), (L2, 10, .045), (L2, 11, .045), (L2, 12, .05), (L2, 13, .05), (L2, 14, .05), (L2, 16, .045)] + [(L2, k, .055) for k in range(17, 23)] + [(L2, 27, .13), (L2, 28, .08), (L2, 29, .08), (L2, 30, .05)]
           + [(KB, k, g) for k, g in ((1, .05), (2, .05), (3, .06), (5, .06), (7, .06), (8, .07), (9, .08), (10, .08), (11, .06), (12, .05), (13, .06), (14, .07), (15, .07), (16, .07), (17, .07), (18, .07), (19, .07), (20, .07), (21, .07), (22, .07), (23, .07), (24, .07), (25, .07), (26, .5), (2, .06), (1, .06), (0, 1))])
def luc_(b, k): return [s for s, q, i in NU5 if (q, i) == (b, k)][0]
MO = luc_(L1, 11); H5 = [luc_(L1, 16), luc_(L1, 25), luc_(L1, 27), luc_(L2, 11), luc_(L2, 27)]; KHAM = [luc_(L1, 14) + .02, luc_(L1, 23), luc_(L1, 26) + .02, luc_(L2, 10), luc_(L2, 21)]; KENG = luc_(KB, 12) + .02
VET5 = [(MO, L1, 11, None), (H5[0] - .03, L1, 15, 'do'), (H5[0], L1, 16, 'do'), (H5[1] - .03, L1, 24, 'lam'), (H5[1], L1, 25, 'lam'), (H5[2], L1, 27, 'trang'), (H5[3], L2, 11, 'luc'), (H5[4], L2, 23, 'vang'), (H5[4] + .05, L2, 24, 'vang')]
XN5 = PC([0, .32, MO, H5[0], H5[1], H5[2], H5[3] - .1, H5[3] + .06, H5[4] - .3, H5[4], H5[4] + .4, 9], [404, 500, 524, 556, 574, 574, 580, 624, 634, 664, 664, 664])
XD5 = PC([0, .42, MO + .06, H5[0], H5[0] + .2, H5[1], H5[2] + .02, H5[2] + .2, H5[3] - .06, H5[3] + .02, H5[3] + .24, H5[4], H5[4] + .5, 2.78, KENG - .02, KENG + .2, 9], [872, 770, 776, 750, 782, 764, 766, 798, 776, 778, 816, 806, 956, 956, 866, 862, 862])
DI5 = [(0, 'chay', 0)] + _ma([(EN, 1, .05), (EN, 2, .05), (EN, 4, .05)], MO - .02) + _ma([(DA, k, .055) for k in range(5, 11)], H5[0] - .05) + _ma([(DA, k, .042) for k in range(11, 18)], H5[1] - .13) + _ma([(ED, 5, .06), (ED, 6, .06), (EN, 19, .05), (EN, 21, .05), (EN, 22, .04), (EN, 23, .06)], H5[2] + .03) \
    + _ma([(ED, k, .055) for k in (5, 6, 7, 8, 9, 16, 17, 19, 21, 22)], H5[3] + .02) + _ma([(ED, k, .042) for k in range(24, 36)], H5[4] + .01) + [(H5[4] + .54, 'chay', 0)] + _ma([(ET, 1, .05), (ET, 2, .06), (ET, 5, .09), (ET, 6, .07)] + [(ET, k, .055) for k in range(7, 16)] + [(ET, 16, .07)] + [(ET, k, .07) for k in range(17, 36)], KENG - .1) + [(9, ET, 35)]


def dau_riu(b, k):      # tâm miếng vàng trên đầu rìu (điểm ảnh gốc), để khảm đá: tìm mảng thép lớn nhất rồi lấy phần vàng sát bên
    if ('dr', b, k) not in _k:
        a = np.array(tach(b, k)[0]).astype(int); c = a[..., :3]; mx, mn, L = c.max(-1), c.min(-1), c.mean(-1); co = a[..., 3] > 0; I, m = nd.label(co & (mx - mn < 60) & (L > 60) & ~((c[..., 0] > 225) & (L > 205))); z = np.bincount(I.ravel(), minlength=m + 1); z[0] = 0; thep = np.argwhere(I == z.argmax()).mean(0); Y, X = np.nonzero(co & (c[..., 0] > 190) & (c[..., 1] > 130) & (c[..., 2] < 110)); g = np.hypot(Y - thep[0], X - thep[1]) < 21
        _k[('dr', b, k)] = np.array((np.median(Y[g]), np.median(X[g]))) if g.sum() > 12 else thep
    return _k[('dr', b, k)]
def cho(b, k, x, y): q = dau_riu(b, k); return x + 2 * (q[1] - 104), y + 2 * (q[0] - 208)
def dau_t(t): b, k = tai(NU5, t); return cho(b, k, XN5(t), GY)
GOC5 = [(np.cos(a) * 15, np.sin(a) * 15) for a in np.deg2rad([-90, -18, 54, 126, 198])]
def kham(P, t, dx=0):      # các viên đã khảm: năm chấm đá quanh miếng vàng, thở sáng
    x, y = dau_t(t); x += dx; n = [i for i in range(5) if t >= KHAM[i]]
    if not n or t > KENG + 1.4: return
    for i in n:
        a = _k.setdefault(('nho', i), NG[MAU5[i]].crop(NG[MAU5[i]].getbbox()).resize((9, 9), Image.LANCZOS)); b = Image.new('RGBA', (30, 30)); b.paste(a, (10, 10)); m = 1 - tron(t, KENG + .9, KENG + 1.4); w = t - KHAM[i]; quang(P, _nhuom(b, MAU4[MAU5[i]], .8), x + GOC5[i][0], y + GOC5[i][1], (.75 + 1.2 * np.exp(-w / .1) + .15 * np.sin(6 * t + i)) * m, 4); giua(P, b, round(x + GOC5[i][0]), round(y + GOC5[i][1]), m)
def to(v, mau):      # nhuộm vệt chém vàng sang màu viên đá, mép vẫn trắng sáng
    if mau is None: return v
    q = np.array(v).astype(float); s = q[..., 3:] / 255; c = np.array(MAU4[mau], float); q[..., :3] = np.where(s < .6, c * (.55 + .75 * s), c + (np.array([255, 255, 255]) - c) * (s - .6) / .4 * .9); q[..., 3] = np.clip(q[..., 3] * 1.25, 0, 255); return Image.fromarray(q.clip(0, 255).astype('uint8'))
def vet5(P, t, dx=0):
    for i, (s, b, k, mau) in enumerate(VET5):
        if 0 <= t - s < .3 and tach(b, k)[1] is not None: v = _k.setdefault(('to', i), to(tach(b, k)[1], mau)); m = 1 - tron(t - s, .05, .3); x, y = round(XN5(s) + dx) - 208, GY - 416; quang(P, v, x + v.width, y + v.height, .8 * m, 7); dan(P, v, x, y, m)
ROI = [.56, .82, 1.0, 1.26, 1.62]
def da5(P, t, dx=0):      # đá rơi từ vết nứt, bay vòng rồi khảm vào rìu
    for i, c in enumerate(MAU5):
        a, b = min(ROI[i], KHAM[i] - .2) if i else MO + .06, KHAM[i]; p = (CX + (-60, 70, -20, 96, 10)[i], CY + (22, 20, 26, 14, 30)[i]); q = dau_t(b); q = (q[0] + dx, q[1]); f = lambda w: bez(p, (p[0] + (q[0] - p[0]) * .1, q[1] - 40), q, float(np.clip((w - a) / (b - a), 0, 1)) ** 1.5)
        duong(P, c, f, t, a, b, .14)
        if a <= t < b: vien(P, c, *f(t), sang=.7 * (1 - tron(t, a, a + .12)), mo=tron(t, a, a + .06))
        lua3(P, 'no', t - b, *q, .2, .55, 3)
def troi5(P, t):      # vết nứt khép ngay khi viên cuối rơi xong
    a = MO + .02; z = KHAM[4] - .05
    if not a <= t < z + .56: return
    mo_ = 1 - tron(t, a, a + .24); dong_ = tron(t, z, z + .5); im = noi('nut3', 15 * mo_) if mo_ > 0 else noi('nut3', 15.4 * dong_) if dong_ > 0 else Image.blend(noi('nut3', 0), noi('nut3q', ((t - a - .24) * 7) % 12), .55); m = tron(t, a, a + .06) * (1 - tron(t, z + .42, z + .56)); y = CY + 3 * np.sin(2.2 * t); quang(P, im, CX, y, .5 * m, 9); giua(P, im, CX, round(y), m)
def tan_bui(P, a, x, y, w, dai=1.25, lech=58, huong=1):      # nửa kia tách ra khỏi người rồi tan thành bụi sáng năm màu, từ mép xa về mép gần
    if not 0 <= w < dai + .8: return
    q = np.array(a); Y, X = np.nonzero(q[..., 3] > 60)
    if not len(X): return
    Y, X = Y, X; r = np.random.default_rng(7); n, n2, n3 = (r.random(len(X)) for _ in range(3)); u = (X - X.min()) / max(1, np.ptp(X)); u = u if huong > 0 else 1 - u; song_ = .5 + .5 * np.sin(Y * .27 + X * .06); n2 = .72 * song_ + .28 * n2; n = .6 * (.5 + .5 * np.sin(Y * .19 + 1.3)) + .4 * n; di = .26 + (dai - .5) * (.82 * (1 - u) + .18 * n); tr = np.clip(w - di, 0, None); L_ = q[Y, X, :3].mean(-1) / 255
    mau = np.array([MAU4[c] for c in MAU5], float)[np.clip(((Y - Y.min()) / max(1, np.ptp(Y)) * 5 + 1.1 * (n3 - .5)).astype(int), 0, 4)]; s = tron(w, 0, .16); g = np.clip(.5 + 4 * tr, 0, 1)[:, None]; C = (q[Y, X, :3] * .55 + mau * .6) * (1 - g) + np.where(n3[:, None] > .86, 255, mau * (.72 + .5 * L_[:, None])) * g; al = s * np.where(tr > 0, (1 - np.clip(tr / (.5 + .4 * n3), 0, 1)) ** 1.1, .8)
    di_ = lech * tron(w, 0, .34); gio = tr * (70 + 170 * n2) + 90 * tr ** 2; px = x + 2 * X + huong * (di_ + gio) + 9 * np.sin(5 * tr + 6 * n3) * (tr > 0); py = y + 2 * Y - tr * (40 + 130 * n) + 12 * np.sin(4.5 * tr + 5 * n) * (tr > 0); B = np.zeros((P.height, P.width, 4), 'float32'); lon = np.where(tr <= 0, 2, np.where(n3 > .75, 4, np.where(tr < .5, 3, 2)))
    for dx in range(4):
        for dy in range(4): i, j = np.round(py).astype(int) + dy, np.round(px).astype(int) + dx; ok = (i >= 0) & (i < P.height) & (j >= 0) & (j < P.width) & (lon > max(dx, dy)); B[i[ok], j[ok], :3] = C[ok]; B[i[ok], j[ok], 3] = np.maximum(B[i[ok], j[ok], 3], al[ok] * 255)
    yy, xx = np.nonzero(B[..., 3] > 0)
    if not len(yy): return
    b = (max(0, xx.min() - 30), max(0, yy.min() - 30), min(P.width, xx.max() + 30), min(P.height, yy.max() + 30)); c = B[b[1]:b[3], b[0]:b[2]]; A_ = c[..., 3] / 255; m = nd.gaussian_filter(A_, 7); rgb = np.dstack([nd.gaussian_filter(c[..., i] * A_, 7) for i in range(3)]) / np.maximum(m[..., None], 1e-3); mo = min(1, 5 * max(0, w - .1)); P.alpha_composite(Image.fromarray(np.dstack([rgb, np.clip(m * 1.5 * mo, 0, .8) * 255]).clip(0, 255).astype('uint8')), b[:2]); P.alpha_composite(Image.fromarray(c.clip(0, 255).astype('uint8')), b[:2])
def mau_(P, x, y, d, ma=1., rong=66):      # thanh máu trên đầu; ma = phần vừa mất còn mờ
    D = ImageDraw.Draw(P); x = round(x - rong / 2); y = round(y); D.rectangle((x - 2, y - 2, x + rong + 1, y + 7), fill=(28, 18, 16, 255)); D.rectangle((x, y, x + rong - 1, y + 5), fill=(74, 40, 34, 255))
    if ma > d: D.rectangle((x, y, x + round(rong * ma) - 1, y + 5), fill=(255, 236, 190, 255))
    if d > .01: D.rectangle((x, y, x + round(rong * d) - 1, y + 5), fill=(214, 58, 42, 255)); D.rectangle((x, y, x + round(rong * d) - 1, y + 1), fill=(255, 128, 96, 255))
def keng(P, t, dx=0):      # tiếng búng: tia sáng gọn trên lưỡi rìu, năm vòng âm năm màu lan trên đất
    w = t - KENG; x, y = dau_t(max(t, KENG)); x += dx + 30; y += 26
    if w < 0: return
    for i, c in enumerate(MAU5):
        v = w - .02 - .075 * i
        if 0 <= v < .72: a = _nhuom(noi('vong', 9 * (v / .72) ** .8), MAU4[c], .62); m = tron(v, 0, .05) * (1 - tron(v, .4, .72)); quang(P, a, XN5(t) + dx + 34, GY - 4, 1.1 * m, 6); giua(P, a, round(XN5(t) + dx + 34), GY - 4, m)
    lua3(P, 'no', w, x, y, .34, 1., 5); lua3(P, 'v_trang', w, x, y, .34, .45, 6)


def chung5(P, t, dx=0):
    x = XN5(t) + dx; bong_dat(P, x, 40 if L2 == tai(NU5, t)[0] and 17 <= tai(NU5, t)[1] <= 22 else 0)
def pvp5(P, t):
    xn, xd = XN5(t), XD5(t); bong_dat(P, xd, 0); chung5(P, t); b, k = tai(DI5, t); n_, mau = (.4 * np.exp(-(t - KENG - .08) / .12), (255, 240, 214)) if t > KENG + .08 else (0, VANG)
    for i in (0, 1, 2, 3, 4):
        if 0 <= t - H5[i] - .02 < .3: n_, mau = (.3 if i < 2 else .6) * np.exp(-(t - H5[i] - .02) / .07), MAU4[MAU5[i]]
    for s, b_, k_ in DI5:
        if b_ == DA and 0 <= t - s < .2 and k_ not in (13, 18) and tach(b_, k_)[1] is not None: v = ImageOps.mirror(tach(b_, k_)[1]); dan(P, v, round(XD5(s)) - 2 * (v.width - 105), GY - 416, .85 * (1 - tron(t - s, .03, .2)))
    xe(P, t - MO + .44, XN5(MO) + 66)
    if t >= KENG + .06: b2, k2 = tai(DI5, KENG + .12); a = ImageOps.mirror(tach(b2, k2)[0]); tan_bui(P, a, round(xd) - 2 * (a.width - 105), GY - 416, t - KENG - .08)
    if b == 'chay': a, q = _khung_dt('chay', int(t * 24), 'west'); dan(P, a, round(xd) - 2 * q[0], GY - 2 * q[1])
    else: ve_ng(P, b, k, xd, GY, 1, n_, mau)
    b, k = tai(NU5, t); ve_ng(P, b, k, xn, GY); vet5(P, t); kham(P, t); da5(P, t)
    for i, (hx, hy, r_) in enumerate(((-34, 84, .2), (-46, 70, .2), (0, 62, .34), (-8, 40, .34), (-6, 60, .36))): (no4(P, MAU5[i], t - H5[i] - .02, XD5(H5[i]) + hx, GY - hy, .95 if i > 1 else .7)); lua3(P, 'no', t - H5[i], XD5(H5[i]) + hx, GY - hy, .24, .8, 4)
    lua3(P, 'nol', t - H5[4] - .02, XD5(H5[4]), GY - 92, .5, .8); keng(P, t); con = 1 - .05 * sum(t >= h for h in H5[:2]) - .07 * sum(t >= h for h in H5[2:]); d = con * (1 - .5 * tron(t, KENG + .1, KENG + .16)); mau_(P, xd, GY - 172, d, con * (1 - .5 * tron(t, KENG + .55, KENG + 1.05)) if t > KENG else con)


Q5 = [(0, 742, .42), (1, 806, 1.), (2, 872, .46), (1, 930, 1.)]      # bốn con: hai con yếu tan hẳn, hai con khỏe còn một nửa
def pve5(P, t):
    dx = -8; chung5(P, t, dx); xe(P, t - MO + .44, XN5(MO) + dx + 66); D = []
    for j, (loai, x0, hp) in enumerate(Q5):
        x = x0 + (1 - tron(t, 0, .62)) * (90 + 26 * j) + 5 * np.sin(3 * t + j); z = 0; pu = None; n_ = 0; mau = VANG; mat = 0
        for i, h in enumerate(H5):
            s = h + .03 * j; w = t - s
            if j > 2 and i < 3 or j == 2 and i == 0: continue
            if w >= 0: x += (10, 14, 10, 22, 34)[i] * tron(w, 0, .2) * (1 if i == 4 else 1 - tron(w, .24, .5)); z += (0, 0, 14, 0, 40)[i] * np.sin(np.pi * np.clip(w / .32, 0, 1)); pu = 2 + min(2, int(w / .09)) if w < .28 else None; n_ = .6 * np.exp(-w / .08); mau = MAU4[MAU5[i]]; mat += .025
        x -= 40 * tron(t, H5[4] + .5, KENG); w = t - KENG - .1 - .05 * j; yeu = hp < .5; hien = 1 - tron(w, .02, .2) if yeu else 1; hien > .15 and bong_dat(P, x, z, .9 * hien)
        if w > 0 and not yeu: pu = 2 + min(2, int(w / .1)) if w < 1.1 else None
        a = quai(loai, int(t * 9 + j) % 4 if pu is None else pu, pu is not None); a = _nhuom(a, mau, n_) if n_ > .03 else a; X0, Y0 = round(x) - 96, round(GY - z) - 130
        if hien > .02: dan(P, a, X0, Y0, hien)
        if w > 0: tan_bui(P, quai(loai, 2, True), X0, Y0, w, lech=0 if yeu else 30)
        h_ = hp * 1 - mat * hp; d = h_ if w < 0 else 0 if yeu else h_ * .5; D.append((x, GY - z - 104, d, h_ if w < .45 else d if w > .9 else h_ - (h_ - d) * tron(w, .45, .9), hien if yeu else 1))
    b, k = tai(NU5, t); ve_ng(P, b, k, XN5(t) + dx, GY); vet5(P, t, dx); kham(P, t, dx); da5(P, t, dx)
    for i, (x, y) in enumerate(((742, 60), (752, 50), (780, 54), (796, 34), (812, 50))): no4(P, MAU5[i], t - H5[i] - .02, x, GY - y, .85); lua3(P, 'no', t - H5[i], x, GY - y, .24, .7, 4)
    lua3(P, 'nol', t - H5[4] - .02, 812, GY - 92, .5, .8); keng(P, t, dx)
    for x, y, d, m_, h_ in D:
        if h_ > .5: mau_(P, x, y, d, m_, 48)


def rung5(t): w = t - H5[4]; return (0, 0) if w < 0 else (4 * np.sin(w * 46) * np.exp(-w / .12), 4 * np.sin(w * 52 + .6) * np.exp(-w / .12))
def khung5(k):
    t = k * D3; hai = t >= T5; u = t - T5 if hai else t; m = nen_map(); P = m.copy(); a, b = 386 + 32 * u, 862 + 40 * u; khach(P, 'moc_gay_nam', 5, int(t * 12), round(a), 430, 1); khach(P, 'tho_dan_nu', 5, int(t * 12), round(b), 470, 1)
    troi5(P, u); (pve5 if hai else pvp5)(P, u); khach(P, 'thuy_truong_nu', 2, int(t * 8), 1118, 600); dx, dy = (round(q) for q in rung5(u))
    if dx or dy: P = Image.fromarray(np.pad(np.array(P), ((12, 12), (12, 12), (0, 0)), mode='edge')[12 - dy:732 - dy, 12 - dx:1292 - dx])
    for q in HUD: P.paste(m.crop(q), q[:2])
    P = P.convert('RGB'); ImageDraw.Draw(P).text((400, 18), 'Đánh quái' if hai else 'Đánh người', font=F1, fill=(255, 224, 130), stroke_width=3, stroke_fill=(20, 12, 10)); return P
BM5 = R9 + 'bang_mau_bung.png'
def khung5q(k): return khung5(k).quantize(palette=_k.setdefault('bm5', Image.open(BM5)) if 'bm5' not in _k else _k['bm5'], dither=0)


if __name__ == '__main__':
    n = int(round(2 * T5 / D3)); soi = len(sys.argv) > 2; I = [int(x) for x in sys.argv[1].split(',')] if soi else list(range(n))
    with ProcessPoolExecutor(6 if soi else 12) as ex:
        if not soi: m3.BM3 = BM5; M = list(ex.map(khung5, [30, 36, 40, 50, 59, 64, 82, 98, 111, 128, 150, 165, 172, 182, 296, 320, 345, 372, 426, 440])); V = Image.new('RGB', (1280, 720 * len(M))); [V.paste(a if j % 2 else a.crop((420, 60, 1060, 600)).resize((1280, 720), 0), (0, 720 * j)) for j, a in enumerate(M)]; m3.luu_bang(V)
        L = list(ex.map(khung5 if soi else khung5q, I, chunksize=1 if soi else 4))
    if soi:
        V = Image.new('RGB', (4 * 480, -(-len(L) // 4) * 400))
        for j, a in enumerate(L): V.paste(a.crop((400, 40, 1072, 600)).resize((480, 400), Image.LANCZOS), (j % 4 * 480, j // 4 * 400)); ImageDraw.Draw(V).text((j % 4 * 480 + 4, j // 4 * 400 + 374), str(I[j]), font=F2, fill='red')
        V.save(sys.argv[2])
    else:
        with ProcessPoolExecutor(2) as ex: list(ex.map(rn.luu, [(L, f'gen_ai/tong_hop/riu_nu_chieu4_bung{e}.gif', ms) for e, ms in (('', 20), ('_cham', 60))]))
