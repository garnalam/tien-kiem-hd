# Phần đồ 3D của tools/moc_thung_lung.py: mặt đất nhiều bậc, kè đá, bậc đá, bậc gỗ, suối, thác, cầu gỗ, nhà chữa bệnh, sân tập, luống thuốc, khoảnh rừng mới mở.
moc('bat dau do')
class _A1: n = 1
uv0 = lambda x, z: ((x - X0) / W0, (z - Z0) / D0); LEN = (0, 1, 0)
# ======================== mặt đất: cùng một ảnh nền, trải lên từng bậc ========================
m = M(_A1())
def tam_(q): _quad_dinh(m, [(a, h, b) for a, h, b in q], [uv0(a, b) for a, _, b in q], [LEN] * 4)
def dai_dat(xs, zn, zs, y):                                                                  # dải đất cao y giữa hai mép zn(x) (bắc) và zs(x) (nam)
    for a, b in zip(xs, xs[1:]):
        if b - a > 1e-4: tam_([(a, y, zs(a)), (b, y, zs(b)), (b, y, zn(b)), (a, y, zn(a))])
for a_, b_ in ((Z0, .4), (12.4, Z1)): tam_([(X0, 0, b_), (X1, 0, b_), (X1, 0, a_), (X0, 0, a_)])                      # dải có suối tách riêng: chỉ dải đó phải khoét, đỡ nặng máy
for k in range(3): xk = TAY[k][0]; dai_dat([X0] + list(np.arange(-63, xk - 2.4, 1.)) + list(xk - 2.4 + 2.4 * np.sin(np.linspace(0, math.pi / 2, 12))), lambda x: ZP - .4, lambda x, k=k: mep_t(k, x) if x < TAY[k][0] - 1e-6 else ZP - .3, (k + 1) * HB + .002 * k)
tam_([(X0, HP + .01, ZP), (-3.6, HP + .01, ZP), (-3.6, HP + .01, Z0), (X0, HP + .01, Z0)]); tam_([(3.6, HP, ZP), (X1, HP, ZP), (X1, HP, Z0), (3.6, HP, Z0)]); tam_([(-3.6, HP, BZ0 - BSB), (3.6, HP, BZ0 - BSB), (3.6, HP, Z0), (-3.6, HP, Z0)])
for f, x0, R, y in ((mep_d, XD_, 1.8, HD_), (mep_e, XE, 2.2, HE), (mep_f, XF, 1.8, HF)): dai_dat([x0 + R * (1 - math.cos(t)) for t in np.linspace(0, math.pi / 2, 10)] + list(np.arange(x0 + R + .8, 64.1, 1.)), lambda x, f=f: f(x)[0], lambda x, f=f: f(x)[1], y)
MH['mat_san'] = m; m = M(_A1()); tam_([(X0, 0, 12.4), (X1, 0, 12.4), (X1, 0, .4), (X0, 0, .4)]); MH['mat_suoi'] = m

# ======================== kè đá xếp khan: hàng đá phẳng, mép trên có cỏ rủ ========================
KD0 = Image.open(AIH + 'ke_da.png').convert('RGBA'); KD0 = toi(KD0, (1.16, 1.14, 1.10)); _t = KD0.resize((round(KD0.width * .62), round(KD0.height * .62)), Image.LANCZOS); KDA = Image.new('RGBA', (_t.width * 2, _t.height)); KDA.paste(_t, (0, 0)); KDA.paste(ImageOps.mirror(_t), (_t.width, 0))
HKD = KDA.height; KTR = toi(KDA.crop((0, 22, KDA.width, 34)), (1.22, 1.2, 1.12))
def ve_co_ru(w=1024, h=22):
    g = np.random.default_rng(5); a = np.zeros((h, w, 4), np.uint8); C_ = [(74, 104, 38), (100, 136, 48), (128, 164, 60), (160, 190, 80)]
    n = nd.gaussian_filter1d(g.standard_normal(w), 14, mode='wrap'); n /= n.std(); e = (5 + 1.8 * n).clip(2, 9).astype(int)
    for x in range(w): a[:e[x], x] = (*C_[1], 255); a[:2, x] = (*C_[2 + (g.random() < .3)], 255)
    for i in range(w): x = int(g.integers(w)); l = int(g.uniform(3, 12)); c_ = C_[int(g.integers(4))]; dx = g.uniform(-.25, .25); y0 = int(g.integers(0, 4)); [a.__setitem__((min(h - 1, y0 + k), int(x + dx * k) % w), (*c_, 255)) for k in range(l)]
    return Image.fromarray(a)
CORU = ve_co_ru()
def dai_doc(m, q, n, s, prof, tex, ru, W):                                                    # dải dọc theo đường mép: prof = [(ra ngoài, cao, hàng ảnh)], ru = độ lệch ảnh, W = bề rộng ảnh lát
    im = lat2(tex, W * 2, tex.height); P = np.zeros((len(prof), len(q), 3)); u = ru + s / U
    for i, (o, y, _) in enumerate(prof): P[i] = np.stack([q[:, 0] + n[:, 0] * o, np.full(len(q), y) if np.isscalar(y) else y, q[:, 1] + n[:, 1] * o], -1)
    a = 0
    while a < len(q) - 1:
        k0 = u[a] // W * W; b = min(len(q) - 1, max(a + 1, int(np.searchsorted(u, k0 + W * 1.95)))); T = np.zeros((len(prof), b - a + 1, 2))
        for i, (_, _, r_) in enumerate(prof): T[i, :, 0] = u[a:b + 1] - k0; T[i, :, 1] = r_
        luoi(m, P[:, a:b + 1][::-1], im, T[::-1]); a = b
def ke(m, ds, y0, y1, seed):
    """kè đá theo đường ds (phía thấp bên phải hướng đi), từ y0 lên y1"""
    q = chia(np.array(ds, float), .45, False); t = np.gradient(q, axis=0); t = np.stack([nd.gaussian_filter1d(t[:, i], 1.2, mode='nearest') for i in (0, 1)], -1); t /= np.linalg.norm(t, axis=1, keepdims=True) + 1e-9; n = np.stack([-t[:, 1], t[:, 0]], -1); s = np.concatenate(([0], np.cumsum(np.hypot(*np.diff(q, axis=0).T))))
    h = y1 - y0; px = min(HKD - 2, h / U / DOC); g = np.random.default_rng(seed); ru = seed * 137 % KDA.width; dh = np.repeat(g.uniform(.03, .13, len(q) // 2 + 1), 2)[:len(q)]
    dai_doc(m, q, n, s, [(.02, y1 + .02, HKD - 1 - px), (.12, y0 + h * .4, HKD - 1 - px * .4), (.2, y0 - .08, HKD - 1)], KDA, ru, KDA.width)                       # mặt kè hơi choãi
    dai_doc(m, q, n, s, [(-.42, y1 + dh, 11), (-.02, y1 + dh, 3), (.08, y1 + dh * .6, 1), (.06, y1 - .10, 0)], KTR, ru + 40, KDA.width)                              # hàng đá nắp
    dai_doc(m, q, n, s, [(-.75, y1 + .06, 0), (-.34, y1 + dh + .03, 3), (-.18, y1 + dh - .02, 9)], CORU, ru * 3, 1024)                                               # cỏ mọc trùm lên nắp
def cat_ke(ds, x, nua):                                                                      # bỏ khúc kè chỗ có bậc gỗ
    a = [p for p in ds if p[0] < x - nua]; b = [p for p in ds if p[0] > x + nua]; z = lambda e: float(np.interp(e, [p[0] for p in ds if p[0] <= max(q[0] for q in ds)], [p[1] for p in ds])); return a + [(x - nua, z(x - nua))], [(x + nua, z(x + nua))] + b
m = M(at)
for k in range(3):
    v = VT[k]; v = [p for p in v if p[0] > -46]; ke(m, v, k * HB, (k + 1) * HB, 3 + k)
for v, h, sd in ((VD, HD_, 7), (VE, HE, 8), (VF, HF, 9)): v = [p for i, p in enumerate(v) if p[0] < 46]; ke(m, v[2:] if v is not None and sd == 7 else v, 0 if sd != 7 else 0, h, sd)
MH['ke_ruong'] = m; m = M(at)
for i, v in enumerate(VB): ke(m, [p for p in chia(np.array(v, float), 1., False).tolist() if p[0] < 46], 0 if i else 0, HP, 11 + i)
# ======================== bậc đá phía bắc ========================
DAT_ = so_ra(da(153, 307, .6) * 1.12); DCO = toi(DAT_, (.80, .80, .80)); i0 = len(m.v)
cau_thang(m, 6.2, HP, BSB, DAT_, DCO, KDA.crop((0, 4, 256, 59)), KTR.resize((KTR.width, 12)), .5, .4, .33)
_n = 10; _h, _d = HP / _n, BSB / _n; DCR = toi(DAT_, (.62, .62, .64)); DVI = toi(DAT_, (1.16, 1.14, 1.08)); _g = np.random.default_rng(4)      # mỗi bậc năm phiến lát lệch nhau, mép trước sáng hơn
for i in range(_n):
    y, z = (i + 1) * _h, -i * _d; ds = np.linspace(-3.1, 3.1, 5 + i % 2); ds[1:-1] += _g.uniform(-.22, .22, len(ds) - 2)
    for a, b in zip(ds, ds[1:]): u, v = int(_g.integers(0, 40)), int(_g.integers(0, 60)); w_ = min(60, round((b - a) / U)); hop6(m, a + .015, b - .015, y - _h, y + .012, z + .03, z - _d, toi(DAT_, (_g.uniform(.92, 1.06),) * 3).crop((u, v, u + w_, v + 18)), DCR.crop((u, v, u + w_, v + 7))); hop6(m, a + .015, b - .015, y - .05, y + .02, z + .05, z - .07, DVI.crop((u, v, u + w_, v + 4)), DVI.crop((u, v, u + w_, v + 2)))
m.v[i0:] = [np.asarray(p) + np.array((0, 0, BZ0)) for p in m.v[i0:]]
for e in (-1, 1):
    for y, z, h in ((0, BZ0 + .15, 1.1), (HP, BZ0 - BSB - .2, .95)): x = e * 3.45; hop6(m, x - .36, x + .36, y - .1, y + h, z + .36, z - .36, KDA.crop((10, 6, 60, 50)), KTR); hop6(m, x - .46, x + .46, y + h, y + h + .18, z + .46, z - .46, DAT_)
MH['vach_bac'] = m; moc('ke')
# ======================== bậc gỗ giữa các tầng ruộng ========================
VAN_B = so_ra(van(96, 256, (182., 126., 84.))); m = M(at)
def bac_go(m, x, z, y1, y0, sau, rong=2.6, quay=0, n=None):
    """bậc gỗ: mép trên (x, z) cao y1, xuống dần về nam tới z + sau cao y0; quay 90: xuống về phía tây"""
    n = n or max(3, round((y1 - y0) / .24)); h, d = (y1 - y0) / n, sau / n; i0 = len(m.v); w = rong / 2
    for i in range(n):
        y = y1 - i * h - h * .5; zt = i * d; hop6(m, -w, w, y - .16, y, zt + d + .06, zt, GO_X, VAN_B.crop((i * 17 % 120, i * 13 % 40, i * 17 % 120 + 64, i * 13 % 40 + 14)))
        hop6(m, -w + .06, w - .06, y - h - .06, y - .16, zt + d - .02, zt + d - .14, GO_T)
    for e in (-1, 1):
        thanh(m, (e * (w + .06), y1 - .12, -.1), (e * (w + .06), y0 - .02, sau + .05), .14, .34, GO_X)
        for zt, yt in ((-.1, y1), (sau + .02, y0)): hop6(m, e * (w + .06) - .12, e * (w + .06) + .12, yt - .1, yt + .62, zt + .12, zt - .12, GO_S); hop6(m, e * (w + .06) - .16, e * (w + .06) + .16, yt + .62, yt + .7, zt + .16, zt - .16, GO_X)
    xoay_m(m, quay, x, z, i0)
for x, z, y1, y0, s in DOAN: bac_go(m, x, z, y1, y0, s)
bac_go(m, THD[1], THD[2], HD_, 0, THD[1] - THD[0], 2.6, -90); MH['bac_go'] = m
# ======================== suối, thác, đá giữa dòng ========================
def dai_nuoc(m, ds, y, nua, v0=0.):
    P = np.array(ds, float); t = np.gradient(P, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True); s = np.stack([-t[:, 1], t[:, 0]], 1); L = v0 + np.concatenate(([0], np.cumsum(np.hypot(*np.diff(P, axis=0).T)))); m.c = getattr(m, 'c', None) or []; K = 6
    for i in range(len(P) - 1):
        for k in range(-K, K):
            q = [(i, k / K), (i, (k + 1) / K), (i + 1, (k + 1) / K), (i + 1, k / K)]; X = [(P[a][0] + s[a][0] * nua[a] * u, y, P[a][1] + s[a][1] * nua[a] * u) for a, u in q]
            if np.cross(np.subtract(X[1], X[0]), np.subtract(X[2], X[0]))[1] < 0: q, X = q[::-1], X[::-1]
            for a in (0, 1, 2, 0, 2, 3): k_, u = q[a]; m.v.append(np.array(X[a])); m.t.append((u * nua[k_], L[k_])); m.n.append(LEN); m.c.append((abs(u), 0))
YN_ = -.12; m = M(_A1()); dai_nuoc(m, [(31.4, 1.2)] + SUOI, YN_, [2.0] + [HWS(x) + .5 for x, _ in SUOI]); MH['suoi'] = m
def thac(m, x0, z0, ds, n=10):                                                               # màn nước: ds = [(y, ra trước, nửa rộng)]
    m.c = getattr(m, 'c', None) or []; L = np.concatenate(([0], np.cumsum([math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(ds, ds[1:])])))
    for i in range(len(ds) - 1):
        for j in range(n):
            q = [(i + 1, j), (i + 1, j + 1), (i, j + 1), (i, j)]; f = lambda b: 2 * b / n - 1; X = [(x0 + f(b) * ds[a][2], ds[a][0], z0 + ds[a][1] + .25 * (1 - f(b) ** 2) * ds[a][2]) for a, b in q]
            for a in (0, 1, 2, 0, 2, 3): r, b = q[a]; m.v.append(np.array(X[a])); m.t.append((f(b) * ds[0][2], L[r])); m.n.append((0, .5, .86)); m.c.append((abs(f(b)), 0))
XT, ZT_ = 31.2, 1.75; m = M(_A1()); thac(m, XT, ZT_, [(1.62, -.25, .42), (1.60, .15, .46), (1.46, .42, .52), (1.05, .66, .62), (.45, .82, .74), (YN_, .94, .86)]); MH['thac'] = m
DR, DD = a3('da_dung'), a3('da_bo'); m = M(at)                                                # khe đá: hốc tối, hai tảng kẹp, đá xếp quanh chân thác
TOI = Image.new('RGBA', (32, 32), (22, 30, 30, 255)); hop6(m, XT - .62, XT + .62, .9, 1.95, 1.92, 1.2, TOI); i0 = len(m.v)
def tang(m, im, x, y, z, tl, R=16, st=5): i0 = len(m.v); phong_m(m, im, R, st); m.v[i0:] = [np.asarray(p) * tl + np.array((x, y, z)) for p in m.v[i0:]]
RE1, RE2 = REU, ImageOps.mirror(REU); XAM = toi(REU, (.92, .96, 1.0))
for im, x, y, z, tl in ((RE1, XT - 1.75, -.15, 2.1, .74), (RE2, XT + 1.85, -.15, 2.15, .80), (XAM, XT - 1.3, 1.25, 1.75, .52), (RE2, XT + 1.35, 1.2, 1.7, .56), (RE1, XT + .1, 1.86, 1.55, .62), (RE2, XT - 3.4, -.1, 2.5, .58), (RE1, XT + 3.6, -.1, 2.6, .66), (XAM, XT - 1.9, -.25, 3.3, .40), (RE1, XT + 2.1, -.25, 3.5, .42)): tang(m, im, x, y, z, tl)
MH['khe_da'] = m; m = M(at)
for i, (x, z, r_) in enumerate(DA_SUOI): tang(m, (RE1, RE2, XAM)[i % 3], x, -.42, z + .2, r_ * .74, 14, 6)
g = np.random.default_rng(6); CUOI = [toi(DD.crop(b), (1.5, 1.42, 1.22)) for b in ((0, 0, DD.width // 4, DD.height), (DD.width // 4, 0, DD.width // 2, DD.height), (DD.width // 2, 0, DD.width * 3 // 4, DD.height))]; CUOI = [c_.crop(c_.getbbox()) for c_ in CUOI]
for e in (-1, 1):                                                                            # cuội hai bên bờ, chừa mặt đường
    for i in range(0, len(SUOI) - 1):
        x, z = SUOI[i]; z_ = z + e * (HWS(x) + .28 + g.uniform(-.1, .2))
        if abs(x) < 4.0 or x > 29 or x < -40 or g.random() < .30: continue
        c_ = CUOI[int(g.integers(3))]; i0 = len(m.v); phong_m(m, c_, 9, 5); tl = g.uniform(.62, 1.02); m.v[i0:] = [np.asarray(p) * tl + np.array((x + g.uniform(-.3, .3), -.06, z_)) for p in m.v[i0:]]
MH['da_suoi'] = m; m = M(at)
LAU_ = [(84, 126, 52), (112, 156, 62), (140, 180, 76)]; LAU_ = [Image.fromarray(np.dstack([np.full((24, 6), c) * np.linspace(1.12, .7, 24)[:, None] for c in q] + [np.full((24, 6), 255)]).clip(0, 255).astype(np.uint8)) for q in LAU_]
def lau(k, seed, n):                                                                         # bụi cỏ nước: lá thon cong
    m = M(at); g = np.random.default_rng(seed)
    for i in range(n):
        a, d = g.uniform(0, 6.28), g.uniform(0, .5); x, z = d * math.cos(a), d * math.sin(a) * .6; h, w, nx = g.uniform(.8, 1.7), g.uniform(.05, .085), g.uniform(-.5, .5); im = LAU_[int(g.integers(3))]
        _qa(m, im.crop((0, 12, 6, 24)), (x - w, -.15, z), (x + w, -.15, z), (x + nx * .4 + w * .8, h * .6, z), (x + nx * .4 - w * .8, h * .6, z), (0, .5, .8)); _qa(m, im.crop((0, 0, 6, 12)), (x + nx * .4 - w * .8, h * .6, z), (x + nx * .4 + w * .8, h * .6, z), (x + nx + .015, h, z), (x + nx - .015, h, z), (0, .5, .8))
    vai_rung(m, 0, lambda p: .8 * max(0, p[1] / 1.6) ** 2, 0); MH[k] = m
lau('lau_a', 1, 17); lau('lau_b', 2, 12); moc('nuoc')
# ======================== cầu gỗ rộng bằng mặt đường ========================
m = M(at); YC = .24; n = 16; za, zb = CAU_Z; d = (zb - za) / n; g = np.random.default_rng(3); MV = [so_ra(van(48, 256, c_)) for c_ in ((172., 118., 76.), (158., 106., 68.), (186., 130., 86.))]
for i in range(n): z = za + i * d; w = 3.28 + g.uniform(-.05, .05); y = YC - g.uniform(0, .025); k = int(g.integers(3)); u = int(g.integers(0, 80)); hop6(m, -w, w, y - .16, y, z + d - .035, z + .015, GO_X, MV[k].crop((u, 2 + 14 * (i % 3), u + 158, 2 + 14 * (i % 3) + 9)))
for x in (-2.6, 0, 2.6): hop6(m, x - .16, x + .16, -.3, YC - .16, zb, za, GO_T)
for e in (-1, 1):
    x = e * 3.42; hop6(m, x - .13, x + .13, YC - .22, YC + .08, zb + .05, za - .05, GO_X); ZC_ = (za - .1, (za + zb) / 2, zb + .1)
    for z in ZC_: hop6(m, x - .2, x + .2, -.4, 1.42, z + .2, z - .2, GO_S); hop6(m, x - .26, x + .26, 1.42, 1.56, z + .26, z - .26, GO_X); hop6(m, x - .14, x + .14, 1.56, 1.68, z + .14, z - .14, DAU); hop6(m, x - .34, x + .34, -.4, -.02, z + .34, z - .34, DA_K, DA_T)
    for a, b in zip(ZC_, ZC_[1:]): hop6(m, x - .08, x + .08, 1.08, 1.24, b - .2, a + .2, GO_X); hop6(m, x - .06, x + .06, .62, .74, b - .2, a + .2, GO_X)
MH['cau'] = m; moc('cau')
# ======================== nhà chữa bệnh ========================
x0h, x1h, z0h, z1h = HALL; XC = np.linspace(7.3, 32.7, 6); ZC, ZB, YE = -13.05, -16.35, 5.15; DG2 = a2('den_go'); m = M(at)
hop6(m, x0h, x1h, 0, CN - .16, z1h, z0h, DA_G, DA_S); hop6(m, x0h - .1, x1h + .1, CN - .16, CN, z1h + .12, z0h, GO_X, so_ra(van(96, 640, (176., 120., 80.))))
for i in range(2): hop6(m, 17.6 - i * .15, 22.4 + i * .15, 0, CN * (.68 - .34 * i), z1h + .45 + .42 * i, z1h, DA_O, DA_S)
_q = np.array(CSN.convert('RGBA')); hop6(m, 7.1, 32.9, CN, YE + .3, ZB, ZB - .16, VAN_N); hop6(m, 7.1, 32.9, CN, CN + .8, ZB + .06, ZB, VAN_D); hop6(m, 7.1, 32.9, CN + .8, CN + .92, ZB + .1, ZB, GO_X)
for x in XC: hop6(m, x - .13, x + .13, CN, YE, ZB + .12, ZB - .05, GO_S)
for x in (7.1, 32.9): hop6(m, x - .1, x + .1, CN, CN + 1.3, -14.4, ZB, VAN_D); hop6(m, x - .13, x + .13, CN + 1.3, CN + 1.42, ZC, ZB, GO_X); hop6(m, x - .1, x + .1, YE - .8, YE + .2, ZC, ZB, VAN_N)
TUT = ah('tu_thuoc')
for x in (18.5, 21.5): dun_khoi(m, TUT, .55, x, CN, ZB + .62, .44)
for i, x in enumerate((9.8, 14.9, 25.1, 30.2)): dun_khoi(m, CSN, .08, x, CN + 1.0, ZB + .08, .62)
RAIL = [(XC[0], XC[1]), (XC[1], XC[2]), (XC[3], XC[4]), (XC[4], XC[5])]                         # lan can thấp, chừa gian giữa
for a, b in RAIL:
    for y, h in ((CN + .62, .12), (CN + .26, .08)): hop6(m, a, b, y, y + h, ZC + .07, ZC - .07, GO_X)
    for x in np.linspace(a + .85, b - .85, 4): hop6(m, x - .05, x + .05, CN, CN + .62, ZC + .05, ZC - .05, GO_S)
_b = a4('bo_thuoc'); _c = (np.array(_b)[..., 3] > 0).any(0).astype(int); _e = np.flatnonzero(np.diff(np.concatenate(([0], _c, [0])))); BOT = [_b.crop((int(a), 0, int(b), _b.height)) for a, b in zip(_e[::2], _e[1::2]) if b - a > 8]; BOT = [b.crop(b.getbbox()) for b in BOT]
CH = tho('nam_1', AIH); CHIEU = lat2(toi(Image.fromarray((np.dstack([np.tile(np.array([[(206, 176, 112), (188, 156, 94)], [(188, 156, 94), (214, 186, 124)]]), (4, 8, 1)), np.full((8, 16), 255)])).astype(np.uint8)), (1, 1, 1)), 60, 30)
NAM = [(9.7, 'nam_1'), (15.0, 'nam_2'), (25.0, 'nam_3'), (30.3, 'nam_4')]
def nam_xuong(m, im, x, z, tl):                                                              # người nằm: tấm hình ngả theo mặt chiếu, đúng góc máy quay
    w, h = im.width * U * tl, im.height * U * tl; a = .30; dy, dz = h * math.cos(math.radians(33)) * a + h * .30, -h * .62; _qa(m, im, (x - w / 2, CN + .05, z), (x + w / 2, CN + .05, z), (x + w / 2, CN + .05 + dy, z + dz), (x - w / 2, CN + .05 + dy, z + dz), (0, .86, .5))
for x, k in NAM: nam_xuong(m, ah(k), x, -14.25, .80)
for x in (12.2, 27.6): dun_khoi(m, anh('chau_hoa'), .5, x + .1, CN, -15.6, .5)                  # chậu cây giữa hai chiếu
MH['nha_nen'] = m; m = M(at)                                                                 # phần trên cao: mờ đi khi người chơi bước vào
for x in XC: cot(m, x, ZC, CN, YE - .1, .19)
hop6(m, 7.0, 33.0, YE - .5, YE - .14, ZC + .17, ZC - .17, GO_X); hop6(m, 7.0, 33.0, YE - .6, YE - .5, ZC + .2, ZC - .08, DONG)
for a, b in zip(XC, XC[1:]):
    for x, s in ((a, 1), (b, -1)): thanh(m, (x + s * .15, YE - 1.35, ZC), (x + s * .95, YE - .5, ZC), .12, .15, GO_X)
for x in XC[1:-1]: den_treo(m, x + .62, YE - .55, ZC + .25, .46, .2, .12, DG2)
i0 = len(m.v); g = np.random.default_rng(9)                                                  # thuốc khô treo dọc xà
for a, b in zip(XC, XC[1:]):
    for x in np.linspace(a + 1.25, b - 1.0, 5): im = BOT[int(g.integers(len(BOT)))]; tl = g.uniform(.52, .68); dun_khoi(m, im, .1, float(x), YE - .52 - im.height * U * DOC * tl, ZC - .3, tl, True)
vai_rung(m, i0, lambda p: .10 * max(0, YE - .5 - p[1])); YNH = mai_lon(m, 5.6, 34.4, -15.25, 3.3, YE, 2.75, (2.6, 2.6), .95); MH['nha_mai'] = m; moc('nha')
# ======================== sân tập: rào, cọc, giá côn ========================
def rao_cong(m, ds, cao_=.95, buoc=1.75, y=0.):
    q = chia(np.array(ds, float), buoc, False); g = np.random.default_rng(int(abs(ds[0][0]) * 10))
    for i, (x, z) in enumerate(q): h = cao_ + g.uniform(-.05, .08); hop6(m, x - .12, x + .12, y - .1, y + h, z + .12, z - .12, GO_S); hop6(m, x - .15, x + .15, y + h, y + h + .08, z + .15, z - .15, DAU)
    for (a, b), (c_, e) in zip(q, q[1:]): [thanh(m, (a, y + h_, b), (c_, y + h_ + g.uniform(-.03, .03), e), .1, .13, GO_X) for h_ in (.38, .74)]
CUNG = lambda a0, a1, n=20: [(SAN[0] + (SAN[2] + .35) * math.cos(math.radians(a)), SAN[1] + (SAN[3] + .45) * math.sin(math.radians(a))) for a in np.linspace(a0, a1, n)]
RAO_S = [CUNG(22, 158), CUNG(196, 252, 12), CUNG(292, 338, 12)]; m = M(at); [rao_cong(m, c_) for c_ in RAO_S]; MH['rao_san'] = m
khoi('coc_tap', ah('coc_tap'), 12, 4, .74); m = M(at); dun_khoi(m, ah('gia_con'), .35, 0, 0, .15, .74, sau=True); MH['gia_con'] = m
# ======================== cột đèn treo cờ xanh ========================
CXL = CX.crop((6, 0, CX.width - 6, CX.height))
for k, s in (('cot_den_t', -1), ('cot_den_p', 1)): cot_den(k, s); co_vai(MH[k], -s * .52, 3.62, .02, .40, .16)
for k, s in (('cot_den_t', -1), ('cot_den_p', 1)): m = MH[k]; hop6(m, min(0, -s * .98), max(0, -s * .98), 3.66, 3.80, .07, -.07, GO_X)
# ======================== luống thuốc: ván quây, đất, ba hàng cây ========================
HOA = {k: ah('luong_' + k) for k in ('trang', 'tim', 'do', 'vang')}
def bo_dat(im):                                                                              # bỏ dải đất vẽ sẵn dưới chân hàng cây: luống đã có đất thật
    a = np.array(im); r_, g_, b_ = (a[..., i].astype(int) for i in range(3)); xanh = (a[..., 3] > 0) & (g_ > r_ + 6); h = xanh.mean(1); y = int(np.flatnonzero(h > .18).max()) + 1; return im.crop((0, 0, im.width, y)).crop(im.crop((0, 0, im.width, y)).getbbox())
HOA = {k: bo_dat(v) for k, v in HOA.items()}; TLH = dict(trang=.56, tim=.66, do=.66, vang=.72); DATL = so_ra(np.array(a5('dat_nau').convert('RGB')).astype(float)[:96, :200] * 1.05); GO_L = toi(GO_X, (.92, .88, .84)); RUONG3 = []
for i, (x0, z0, x1, z1, k) in enumerate(RUONG):
    m = M(at); w, dz = x1 - x0, z1 - z0; hop6(m, -w / 2, w / 2, -.1, .20, dz / 2, -dz / 2, DATL)
    for z in (dz / 2 + .05, -dz / 2 - .05): hop6(m, -w / 2 - .1, w / 2 + .1, -.1, .26, z + .06, z - .06, GO_L)
    for x in (-w / 2 - .05, w / 2 + .05): hop6(m, x - .06, x + .06, -.1, .26, dz / 2 + .1, -dz / 2 - .1, GO_L)
    for ex in (-1, 1):
        for ez in (-1, 1): x, z = ex * (w / 2 + .05), ez * (dz / 2 + .05); hop6(m, x - .1, x + .1, -.1, .46, z + .1, z - .1, GO_S)
    i0 = len(m.v); im, tl = HOA[k], TLH[k]; nh_ = max(2, round(dz / .85)); g = np.random.default_rng(40 + i); wp = (w - .25) / U / tl
    for h in range(nh_):                                                                     # mỗi hàng: nối các khúc hình cho kín bề ngang
        z = -dz / 2 + (h + .55) * dz / nh_; x = -w / 2 + .12; con = wp
        while con > 14: r_ = int(min(im.width, con)); r_ = r_ if con - r_ > 14 or con <= r_ else int(con / 2) + 1; u = int(g.integers(0, im.width - r_ + 1)); b = im.crop((u, 0, u + r_, im.height)); b = ImageOps.mirror(b) if g.random() < .5 else b; j0 = len(m.v); phong_m(m, b, 7, 6); t_ = tl * g.uniform(.95, 1.04); m.v[j0:] = [np.asarray(p) * (tl, t_, tl) + np.array((x + r_ * U * tl / 2, .16, z)) for p in m.v[j0:]]; x += r_ * U * tl; con -= r_
    vai_rung(m, i0, lambda p: .34 * max(0, min(1, (p[1] - .2) / 1.0)), 0); MH[f'luong_{i}'] = m
moc('luong')
for k, t_, tl in (('bon_a', 'tim', .42), ('bon_b', 'trang', .36)):                          # bồn hoa thấp trước hiên nhà, không che người nằm
    m = M(at); hop6(m, -2.0, 2.0, 0, .24, .24, -.24, GO_L); x = -1.9; im = HOA[t_]; im = im.crop((0, 0, im.width, round(im.height * .8))); i0 = len(m.v)
    while x < 1.85: w_ = min(im.width * U * tl, 1.9 - x); b = im.crop((0, 0, max(6, round(w_ / U / tl)), im.height)); j0 = len(m.v); phong_m(m, b, 6, 6); m.v[j0:] = [np.asarray(p) * tl + np.array((x + w_ / 2, .2, .04)) for p in m.v[j0:]]; x += w_
    vai_rung(m, i0, lambda p: .2 * max(0, p[1] - .3), 0); MH[k] = m
# ======================== giàn phơi thuốc có mái vải, nia ========================
_n = tho('nia', MOC + 'cho_thao_duoc/ai/'); NIA = [_n.crop((6, 5, 85, 83)), _n.crop((91, 5, 170, 83))]; NIA = [toi(b.crop(b.getbbox()), (1.0, 1.0, .9)) for b in NIA]
m = M(at); W, D = 4.4, 2.0; y1, y2 = 2.7, 3.2; VK = lat2(toi(VX, (1.0, 1.0, 1.0)), 60, 8)
for x in (-W / 2, W / 2): hop6(m, x - .11, x + .11, 0, y1, D / 2 + .11, D / 2 - .11, GO_S); hop6(m, x - .11, x + .11, 0, y2, -D / 2 + .11, -D / 2 - .11, GO_S)
hop6(m, -W / 2 - .3, W / 2 + .3, y1 - .08, y1 + .06, D / 2 + .09, D / 2 - .09, GO_X); hop6(m, -W / 2 - .3, W / 2 + .3, y2 - .08, y2 + .06, -D / 2 + .09, -D / 2 - .09, GO_X)
KEM = Image.new('RGBA', (120, 56)); _g = np.random.default_rng(3); _k = np.full((56, 120, 3), (232., 218, 184)); _k *= (1 + .05 * nd.gaussian_filter(_g.standard_normal((56, 120)), 2)[..., None] * 6).clip(.86, 1.08); _k[::7] *= .95; KEM = so_ra(_k); C, R_ = 13, 6; xs = np.linspace(-W / 2 - .4, W / 2 + .4, C); t = np.linspace(0, 1, R_); P_ = np.zeros((R_, C, 3)); uv = np.zeros((R_, C, 2)); i0 = len(m.v)
for r in range(R_): P_[r, :, 0] = xs; P_[r, :, 2] = D / 2 + .5 - t[r] * (D + .8); P_[r, :, 1] = y1 - .1 + (y2 - y1 + .25) * t[r] + .24 - .16 * np.sin(math.pi * t[r]) * (.4 + .6 * np.sin(np.linspace(0, math.pi, C))); uv[r, :, 0] = (xs - xs[0]) / U; uv[r, :, 1] = 54 - t[r] * 52
luoi(m, P_, KEM, uv)
for a, b in zip(P_[0], P_[0][1:]): _qa(m, KEM.crop((0, 0, 9, 7)), a - (0, .26, -.02), b - (0, .26, -.02), b + (0, 0, .02), a + (0, 0, .02), (0, 0, 1))
vai_rung(m, i0, lambda p: .08); i0 = len(m.v)
for i, x in enumerate(np.linspace(-W / 2 + .5, W / 2 - .5, 7)): im = BOT[(i * 3) % len(BOT)]; dun_khoi(m, im, .1, float(x), y1 - .1 - im.height * U * DOC * .62, D / 2 - .1, .62, True)
vai_rung(m, i0, lambda p: .1 * max(0, y1 - p[1])); hop6(m, -W / 2 + .1, W / 2 - .1, .62, .74, .5, -.7, GO_X, VAN_S); [hop6(m, x - .08, x + .08, 0, .62, .44, .28, GO_S) for x in (-W / 2 + .3, 0, W / 2 - .3)]
for i, x in enumerate((-1.3, .1, 1.45)): r_ = .66; _qa(m, NIA[i % 2], (x - r_, .77, .52), (x + r_, .77, .52), (x + r_, 1.02, -.66), (x - r_, 1.02, -.66), (0, .95, .3))
MH['gian_phoi'] = m
m = M(at); r_ = .8                                                                           # nia phơi đặt trên khung thấp ngoài nắng
hop6(m, -.7, .7, .34, .42, .5, -.5, GO_T); [hop6(m, x - .06, x + .06, 0, .36, z + .06, z - .06, GO_S) for x in (-.6, .6) for z in (-.4, .4)]; _qa(m, NIA[1], (-r_, .46, .66), (r_, .46, .66), (r_, .62, -.7), (-r_, .62, -.7), (0, .97, .2)); MH['nia'] = m
_g = a4('gio_nam'); _c = (np.array(_g)[..., 3] > 0).any(0).astype(int); _e = np.flatnonzero(np.diff(np.concatenate(([0], _c, [0])))); GIO = _g.crop((int(_e[0]), 0, int(_e[1]), _g.height)); GIO = GIO.crop(GIO.getbbox())
def gio_hoa(k, im):                                                                          # giỏ đầy hoa vừa hái
    m = M(at); g = np.random.default_rng(5); n = 14
    for a in range(n):
        a0, a1 = 2 * math.pi * a / n, 2 * math.pi * (a + 1) / n; f = lambda a, r, y: (r * math.sin(a), y, r * .8 * math.cos(a)); nn = (math.sin((a0 + a1) / 2), .2, math.cos((a0 + a1) / 2)); T_ = CHIEU.crop((a * 3, 0, a * 3 + 10, 14)); _qa(m, toi(T_, (.84, .74, .62)), f(a0, .42, 0), f(a1, .42, 0), f(a1, .56, .52), f(a0, .56, .52), nn); _qa(m, toi(T_, (.62, .5, .4)), f(a0, .58, .50), f(a1, .58, .50), f(a1, .58, .60), f(a0, .58, .60), nn)
    for z in (-.18, .12): j0 = len(m.v); b = im.crop((8, 0, 8 + 44, round(im.height * .62))); phong_m(m, b, 7, 6); m.v[j0:] = [np.asarray(p) * .58 + np.array((0, .42, z)) for p in m.v[j0:]]
    MH[k] = m
gio_hoa('gio_trang', HOA['trang']); gio_hoa('gio_vang', HOA['vang'])
# ======================== khoảnh rừng mới mở ========================
for k, (x0, z0, x1, z1) in enumerate(LUONG_DAT):                                             # luống đất vỡ: bốn sống đất nổi, cọc tre và dây căng ở góc
    if k: continue
    m = M(at); w, dz = x1 - x0, z1 - z0; n = 4; _r = np.random.default_rng(21); _v = nd.gaussian_filter(_r.standard_normal((96, 384)), (.8, 1.1)); _v /= _v.std(); _w = nd.gaussian_filter(_r.standard_normal((96, 384)), (3, 7)); _w /= _w.std(); _s = np.array([(86, 58, 38), (104, 72, 46), (120, 84, 54), (138, 99, 64)], float)[np.digitize(_v * .7 + _w * .5, (-.7, .1, .9))]; SG = np.interp(np.arange(30), [0, 5, 11, 16, 22, 29], [.56, .80, 1.22, 1.16, .90, .52])[:, None, None]     # sống đất: đỉnh hứng nắng, rãnh tối
    for i in range(n):
        zc = -dz / 2 + (i + .5) * dz / n; b = dz / n * .5; C = 20; xs = np.linspace(-w / 2, w / 2, C); pf = ((-b, -.02), (-b * .55, .20), (0, .30), (b * .5, .22), (b * .98, -.02)); P_ = np.zeros((5, C, 3)); uv = np.zeros((5, C, 2)); g = np.random.default_rng(i)
        for r, (o, y) in enumerate(pf): P_[r] = np.stack([xs, y * np.minimum(1, np.minimum(xs + w / 2, w / 2 - xs) / .35 + .1) + g.uniform(-.05, .05, C), np.full(C, zc + o) + g.uniform(-.07, .07, C)], -1); uv[r] = np.stack([(xs - xs[0]) / U, np.full(C, 1 + (4 - r) * 7)], -1)
        luoi(m, P_[::-1], so_ra(_s[i * 9:i * 9 + 30, i * 7:i * 7 + 128] * SG), uv[::-1])
    for ex in (-1, 1):
        for ez in (-1, 1): x, z = ex * (w / 2 + .3), ez * (dz / 2 + .15); hop6(m, x - .08, x + .08, -.1, .95, z + .08, z - .08, GO_S)
    for ez in (-1, 1): thanh(m, (-w / 2 - .3, .7, ez * (dz / 2 + .15)), (w / 2 + .3, .7, ez * (dz / 2 + .15)), .035, .035, VUA2)
    MH['luong_dat'] = m
GN = a5('goc_nho'); khoi('goc_a', GN, 15, 4, .82); khoi('goc_b', ImageOps.mirror(toi(GN, (.92, .94, .96))), 15, 4, 1.02)
m = M(at); g = np.random.default_rng(14)                                                      # đống cành tỉa
for i in range(26): a = g.uniform(-.5, .5); L_ = g.uniform(1.4, 2.5); y = .1 + .5 * (i / 26) * g.uniform(.6, 1); cx, cz = g.uniform(-.45, .45), g.uniform(-.4, .4) * (1 - i / 40); r_ = g.uniform(.05, .10); dx, dz = L_ / 2 * math.cos(a), L_ / 2 * math.sin(a); ong(m, [(cx - dx, y, cz - dz), (cx, y + g.uniform(0, .08), cz), (cx + dx, y + g.uniform(-.05, .12), cz + dz)], [r_, r_, r_ * .5], VO_N, 5, int(g.integers(0, 200)))
MH['dong_canh'] = m
m = M(at)                                                                                    # khúc thân xẻ, xếp hai tầng, đầu gỗ có vân
MGO = a5('mat_goc'); MGO = MGO.resize((22, 22), Image.LANCZOS); _a = np.array(MGO); _a[..., 3] = 255; yy_, xx_ = np.mgrid[:22, :22]; MGO = Image.fromarray(_a)
for x, y, z in ((0, .30, .62), (0, .30, 0), (0, .30, -.62), (.1, .82, .31), (-.08, .82, -.31)):
    t = np.linspace(-1.45, 1.45, 5); ong(m, [(x + a, y, z) for a in t], [.30] * 5, VO_N, 9, int(abs(z) * 100));
    for e in (-1, 1):
        for i in range(9): a0, a1 = 2 * math.pi * i / 9, 2 * math.pi * (i + 1) / 9; ax, ay = m.at.patch(MGO); f = lambda a, r: (x + e * 1.45, y + r * math.cos(a), z + r * math.sin(a)); uvf = lambda a, r: (ax + 11 + 10 * r * math.sin(a), ay + 11 - 10 * r * math.cos(a)); tr = [(f(0, 0), uvf(0, 0)), (f(a0, .30), uvf(a0, 1)), (f(a1, .30), uvf(a1, 1))]; tr = tr if e < 0 else [tr[0], tr[2], tr[1]]; [(m.v.append(np.array(p)), m.t.append(q), m.n.append((e, 0, 0))) for p, q in tr]
MH['dong_go'] = m
_d = a5('dung_cu'); _c = (np.array(_d)[..., 3] > 0).any(0).astype(int); _e = np.flatnonzero(np.diff(np.concatenate(([0], _c, [0])))); DC = [_d.crop((int(a), 0, int(b), _d.height)) for a, b in zip(_e[::2], _e[1::2]) if b - a > 8]; DC = [b.crop(b.getbbox()) for b in DC]; print('dung cu', [b.size for b in DC]); khoi('xo', DC[0], 12, 4, .8); khoi('xeng', DC[1], 5, 4, .8); khoi('binh', DC[2], 9, 4, .7)
# ======================== siêu thuốc, cây ========================
khoi('sieu', ah('sieu'), 14, 4, .78)
khoi('bui_vang', a3('bui_vang'), 12, 4, .9, .3); khoi('hoa_trang', a4('hoa_trang'), 14, 5, .85, .3)
for i, (x, z, tl, gu, s) in enumerate(CO_THU): than(f'ct_{i}', 30 + i * 3, gu, tl); tan(f'tan_{i}', s, tl)
rl = [((-6.6, 1.8), (-3.2, -.6), (.6, -1.0), (4.0, .8), (6.2, .2)), ((-6.2, 2.6), (-2.8, 1.5), (.8, 1.7), (3.6, 2.9)), ((-4.0, -.2), (-2.6, -2.2), (-.4, -3.0), (1.6, -2.4))]
for k, s, sd in (('re_t', 1, 2), ('re_p', -1, 5)):                                             # rễ lớn bò thấp hai góc nam
    m = M(at)
    for ds, r0 in zip(rl, (.62, .48, .36)): D_ = cong_muot([(a * s, b) for a, b in ds], .45); t = np.linspace(0, 1, len(D_)); ong(m, np.stack([D_[:, 0], r0 * .45 + .5 * r0 * np.sin(t * 7 + sd) * (1 - t) + .12 - 2.6 * r0 * np.exp(-t / .07), D_[:, 1]], -1), r0 * (1 - .8 * t ** 1.5), VO_N, 8, sd * 11, .9)
    MH[k] = m
moc('do')
