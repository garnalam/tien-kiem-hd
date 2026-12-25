# Phần giữa của tools/kim_dong_tuyet.py: dựng tường thành, cổng, phố sau tường, vách đá phủ tuyết, cây, bụi, cọc.
def tuyet_anh(w, h, seed=3):                                                                # mặt tuyết: sáng, loang xanh nhạt
    g = np.random.default_rng(seed); n = nd.gaussian_filter(g.standard_normal((h // 2, w // 2)), (2.2, 6), mode='wrap'); n = np.kron(n / n.std(), np.ones((2, 2))) + (np.kron(g.random((h // 2, w // 2)), np.ones((2, 2))) - .5) * .5; T_ = np.array([(204, 207, 234), (220, 219, 237), (233, 229, 240), (243, 238, 243)], float); return YS(T_[np.digitize(n, (-1.1, -.3, .7))])
TT = tuyet_anh(400, 160); TT64 = TT.crop((0, 0, 64, 64)); TTO = toi(TT, (.86, .87, .95))
def tuyet_phu(m, x0, x1, z0, z1, y, day=.16):
    n = max(3, round((x1 - x0) / .35) + 1); xs = np.linspace(x0, x1, n); o_ = nd.gaussian_filter(rng.standard_normal(n), .8); o_ = o_ / (np.abs(o_).max() + 1e-6) * .3; P = np.zeros((4, n, 3)); ce = np.where((np.arange(n) == 0) | (np.arange(n) == n - 1), .35, 1.)
    for r, (zz, k) in enumerate(((z0 + .05, -.25), (z0 - .04, .8), (z1 + .04, .8), (z1 - .05, -.25))): P[r, :, 0] = xs; P[r, :, 1] = y + day * k * (1 + o_) * (ce if k > 0 else 1); P[r, :, 2] = zz
    luoi(m, P, TT64, np.stack(np.meshgrid(np.clip((xs - x0) / U % 62, 1, 62), (1, 8, 20, 28)), -1))
    for x_, s in ((x0, -1), (x1, 1)): f, b = (z0, z1) if s > 0 else (z1, z0); _qa(m, TT64.crop((0, 0, 8, 4)), (x_, y - .03, f), (x_, y - .03, b), (x_, y + day * .35, b), (x_, y + day * .35, f), (s, 0, 0))
# ======================== đá xây ========================
_t = aD('tuong').crop((0, 13, 176, 109)); _a = np.array(_t).astype(float); _L = lum(_a); _L = (_L - _L.mean()) / _L.std()
def da_xay(mau, ep=.15): a = _a.copy(); a[..., :3] = np.array(mau, float) * (1 + ep * _L.clip(-2.2, 1.8))[..., None]; return Image.fromarray(a.clip(0, 255).astype(np.uint8))
TG, TGS, TGT = da_xay((116, 118, 154)), da_xay((134, 136, 172)), da_xay((92, 93, 130)); DAN, DAS, DAT_ = phang((150, 150, 184)), phang((176, 175, 205)), phang((88, 88, 122)); VG, VGS, VGT = phang((214, 162, 78)), phang((240, 200, 112)), phang((160, 112, 58)); GOT, GOS = mau_lai(GO_T, (74, 56, 66), 74.), mau_lai(GO_S, (92, 68, 72), 100.)
H = 4.6; ZT, ZS = -30.6, -34.6; COL = cat_(aD('co_lam')); DENC = cat_(aD('den_cong'))
def rang(m, x0, x1, y, z, buoc=1.5):                                                        # răng tường: khối vuông đội tuyết
    n = max(1, round((x1 - x0) / buoc)); b = (x1 - x0) / n
    for i in range(n): x = x0 + b * (i + .5); hop6(m, x - .46, x + .46, y, y + .74, z, z - .5, TGS, DAS); tuyet_phu(m, x - .5, x + .5, z + .05, z - .55, y + .74, .24)
def co_treo(m, x, yt, z, k): thanh(m, (x - COL.width * U * k / 2 - .12, yt + .06, z), (x + COL.width * U * k / 2 + .12, yt + .06, z), .1, .1, GOT); co_vai(m, x, yt, z + .02, k, .34, True, 6, COL)
HV, RANH = {}, []
m = M(at)
for e in (-1, 1):
    xs = np.linspace(9.0, 72, 10)
    for a, b in zip(xs, xs[1:]):
        a, b = sorted((e * a, e * b)); hop6(m, a, b, 0, H, ZT, ZS, TG, TT64); hop6(m, a, b, 0, .7, ZT + .22, ZT - .1, TGT, DAN); hop6(m, a, b, H - .34, H - .1, ZT + .16, ZT - .1, DAN, DAS); tuyet_phu(m, a, b, ZT - .7, ZS + .1, H, .16)
    for a, b in ((9.7, 14.2), (17.8, 28.2), (31.8, 44.2), (47.8, 70)): a, b = sorted((e * a, e * b)); rang(m, a, b, H, ZT + .06)
    for x in (16, 30, 46, 62):                                                              # trụ tường nhô ra
        x *= e; hop6(m, x - 1.7, x + 1.7, 0, H + .9, ZT + .85, ZS - .1, TGS, TT64); hop6(m, x - 1.95, x + 1.95, 0, .85, ZT + 1.1, ZT, TGT, DAN); hop6(m, x - 1.9, x + 1.9, H + .62, H + .92, ZT + 1.05, ZS - .2, DAN, DAS); tuyet_phu(m, x - 1.4, x + 1.4, ZT + .3, ZS + .3, H + .92, .3)
        for dx in (-1.35, 0, 1.35): hop6(m, x + dx - .4, x + dx + .4, H + .92, H + 1.6, ZT + 1.02, ZT + .5, TGS, DAS); tuyet_phu(m, x + dx - .44, x + dx + .44, ZT + 1.06, ZT + .46, H + 1.6, .24)
    for x in (23, 38, 54): co_treo(m, e * x, H - .5, ZT + .30, .50)
MH['tuong_thanh'] = m; moc('tuong')
# ======================== cổng: vòm đá, viền vàng, hai tháp mái vàng ========================
RV, YV = 2.75, 2.35; m = M(at); HC = 6.3; ZC = ZT + .5
def mat_cong(z, n):                                                                         # mặt tường có khoét vòm
    w, h = round(9.4 / U), round(HC * .839 / U); im = lat2(TG, w, h); a = np.array(im); v, u = np.mgrid[0:h, 0:w]; x, y = (u + .5) * U - 4.7, (h - v - .5) * U * DOC; a[((np.abs(x) < RV) & (y < YV)) | (np.hypot(x, y - YV) < RV), 3] = 0; t = Image.fromarray(a); q = [(-4.7, 0, z), (4.7, 0, z), (4.7, HC, z), (-4.7, HC, z)]; q = q if n > 0 else [q[1], q[0], q[3], q[2]]; _qa(m, t if n > 0 else ImageOps.mirror(t), *q, (0, 0, n))
mat_cong(ZC, 1); mat_cong(ZS - .2, -1); _qa(m, TT64, (-4.7, HC, ZC), (4.7, HC, ZC), (4.7, HC, ZS - .2), (-4.7, HC, ZS - .2), (0, 1, 0))
VO = [(-RV, 0), (-RV, YV / 2), (-RV, YV)] + [(-RV * math.cos(t), YV + RV * math.sin(t)) for t in np.linspace(0, math.pi, 15)[1:-1]] + [(RV, YV), (RV, YV / 2), (RV, 0)]
for (a, b), (c, d) in zip(VO, VO[1:]): L_ = math.hypot(c - a, d - b); n = ((d - b) / L_, -(c - a) / L_, 0); _qa(m, lat2(TGT.rotate(90, expand=True), L_ / U, (ZC - ZS) / U), (a, b, ZC), (c, d, ZC), (c, d, ZS - .2), (a, b, ZS - .2), n)
def vien_cung(a, b, c, d, z, w, h, mat): thanh(m, (a, b, z), (c, d, z), h, w, mat)
R2_ = RV + .27; Q = [(-R2_, .0), (-R2_, .8), (-R2_, 1.6), (-R2_, YV)] + [(-R2_ * math.cos(t), YV + R2_ * math.sin(t)) for t in np.linspace(0, math.pi, 14)[1:-1]] + [(R2_, YV), (R2_, 1.6), (R2_, .8), (R2_, 0)]
for i, ((a, b), (c, d)) in enumerate(zip(Q, Q[1:])): f = .985; mx, my = (a + c) / 2, (b + d) / 2; vien_cung(mx + (a - mx) * f, my + (b - my) * f, mx + (c - mx) * f, my + (d - my) * f, ZC + .12, .56, .42, DAS if i % 2 else DAN)
VC = cong3([(-3.55, 1.7, 0), (-3.5, 3.0, 0), (-3.1, 4.25, 0), (-2.2, 5.25, 0), (-1.1, 5.78, 0), (-.35, 6.15, 0), (0, 6.75, 0)], 5)
for e in (-1, 1): P_ = [(p[0] * e, p[1], ZC + .22) for p in VC]; ong(m, P_, [.12] * len(P_), VG, 6); hop6(m, e * 3.55 - .2, e * 3.55 + .2, 1.35, 1.7, ZC + .42, ZC, VGT, VGS)
tien(m, [(.0, 6.6), (.16, 6.68), (.26, 6.92), (.16, 7.16), (.06, 7.24), (.10, 7.4), (.0, 7.7)], VGS, 8, 20, 0, ZC + .22)
rang(m, -4.6, -.7, HC, ZC + .02, 1.3); rang(m, .7, 4.6, HC, ZC + .02, 1.3)
MV = cat_(Image.open(KIM + 'vo_duong/ai/mai_vang.png').convert('RGBA')); _m = Image.new('RGBA', (224, 78)); _m.paste(MV.crop((0, 0, 112, 78)), (0, 0)); _m.paste(MV.crop((208, 0, 320, 78)), (112, 0)); MV = toi(_m, (1.0, .95, 1.08)); NGV = MV.crop((80, 26, 144, 48)); VIEN_T = [(14, 72), (24, 71), (36, 60), (46, 47), (52, 33), (57, 20), (62, 8), (74, 14)]
for e in (-1, 1):
    x = e * 7.2; w = 2.45; zf, zs = ZT + 1.6, ZS - .5; YT = 6.7
    hop6(m, x - w - .35, x + w + .35, 0, 1.1, zf + .35, zs - .3, TGT, DAN); tuyet_phu(m, x - w - .36, x + w + .36, zf + .36, zf - .02, 1.1, .16); hop6(m, x - w, x + w, 1.1, YT, zf, zs, TGS, TT64)
    for s in (-1, 1): hop6(m, x + s * (w - .22) - .3, x + s * (w - .22) + .3, 1.1, YT, zf + .12, zf - .5, DAN)
    hop6(m, x - w - .25, x + w + .25, YT - .3, YT, zf + .3, zs - .2, DAN, DAS); hop6(m, x - w - .1, x + w + .1, YT - .75, YT - .5, zf + .16, zf, VGT, VGS)
    zp = zf - .55; zq = zp - 2.9; zc = (zp + zq) / 2; hop6(m, x - 1.9, x + 1.9, YT, YT + 1.25, zp, zq, GOS)                         # vọng lâu gỗ, cửa sổ sáng đèn
    for dx in (-1.1, 0, 1.1): hop6(m, x + dx - .36, x + dx + .36, YT + .28, YT + 1.02, zp + .05, zp - .02, phang((252, 206, 118)), GOT); thanh(m, (x + dx, YT + .28, zp + .07), (x + dx, YT + 1.02, zp + .07), .06, .06, GOT)
    for dx in (-1.9, -.55, .55, 1.9): hop6(m, x + dx - .13, x + dx + .13, YT, YT + 1.25, zp + .12, zp - .14, GOT)
    tuyet_phu(m, x - w - .2, x + w + .2, zf + .26, zf - .4, YT, .16); mai_khoi(m, MV, 14, 74, VIEN_T, YT + 1.2, zc, 1.95, NGV, GOS, x=x, tl=.72)
    co_treo(m, x, YT - .95, zf + .16, .70); xd = e * 4.05; thanh(m, (e * 4.75, 4.0, ZC + .75), (xd - e * .2, 4.0, ZC + .75), .12, .14, VGT); den_treo(m, xd, 3.96, ZC + .75, .62, .14, .10, DENC)
MH['cong_thanh'] = m; moc('cong')
# ======================== tuyết dồn chân tường ========================
m = M(at)
for e in (-1, 1):
    xs = np.linspace(9.9, 70, 100); o_ = nd.gaussian_filter1d(np.random.default_rng(5 + e).standard_normal(100), 3); o_ = .6 + .4 * o_ / np.abs(o_).max(); nh = np.array([max([0] + [1 - abs(x - t) / 2.3 for t in (16, 30, 46, 62)]) for x in xs]); P = np.zeros((5, 100, 3))
    for r, (dz, y) in enumerate(((2.3, -.05), (1.5, .28), (.8, .62), (.2, .86), (-.2, .9))): P[r, :, 0] = xs * e; P[r, :, 1] = y * o_ + (0 if r else 0); P[r, :, 2] = ZT + dz * (.7 + .5 * o_) + nh * 1.0
    P = P if e > 0 else P[:, ::-1]; luoi(m, P, TT, np.stack(np.meshgrid((np.abs(P[0, :, 0]) / U) % 398, np.array((150, 120, 90, 60, 40.))), -1) if False else np.stack(np.meshgrid(np.linspace(1, 398, 100), np.array((150, 120, 90, 60, 40.))), -1))
MH['tuyet_chan'] = m
# ======================== phố trong thành ========================
m = M(at)
def pho(k, x, y, z, tl, mo=0., lat=False):
    im = aD(k); im = im.crop((0, 0, im.width, round(im.height * (.80 if k == 'pho_1' else .93)))); im = ImageOps.mirror(im) if lat else im
    a = np.array(im).astype(float); a[..., :3] = a[..., :3] * .92 * np.array((1.12, 1.10, 1.12)) + np.array((10, 8, 16)); a[..., :3] = a[..., :3] * (1 - mo) + np.array((176, 178, 214)) * mo; im = Image.fromarray(a.clip(0, 255).astype(np.uint8)); w = im.width * U * tl / 2; h = im.height * U * DOC * tl; _qa(m, im, (x - w, y, z), (x + w, y, z), (x + w, y + h, z), (x - w, y + h, z), (0, .25, 1)); return w
for e in (-1, 1):
    x = 4.6
    for i in range(5): k = ('pho_1', 'pho_2')[(i + (e > 0)) % 2]; w = 384 * U * .92 / 2; pho(k, e * (x + w), 0, -38.2 - .25 * (i % 2), .92, .04, i % 2 > 0); x += 2 * w - .9
    x = 5.2
    for i in range(4): k = ('pho_2', 'pho_1')[(i + (e > 0)) % 2]; w = 384 * U * 1.1 / 2; pho(k, e * (x + w), 1.6, -43.0 - .25 * (i % 2), 1.1, .26, i % 2 < 1); x += 2 * w - 1.2
MH['pho_thanh'] = m; moc('pho')
# ======================== vách đá phủ tuyết ========================
_v = Image.open(KIM + 'lang_tho_mo/ai/vach_da.png').convert('RGBA'); _va = np.array(_v).astype(float); _vl = lum(_va); print('vach', _v.size)
_nau = np.kron(nd.gaussian_filter(np.random.default_rng(4).standard_normal((_v.height // 4 + 1, _v.width // 4 + 1)), (5, 1.6)), np.ones((4, 4)))[:_v.height, :_v.width]; _nau = np.clip(_nau / _nau.std() - .5, 0, 1)[..., None]; _vk = ((_vl - _vl.mean()) / _vl.std()).clip(-1.8, 1.7)
VDT = Image.fromarray((np.array((92., 90, 122)) * (1 - _nau) + np.array((132., 110, 112)) * _nau) .__mul__((1 + .34 * _vk)[..., None]).clip(0, 255).astype(np.uint8)).convert('RGBA')
DAI = lat2(VDT, 1500, VDT.height)
def vach(m, ds, h, sau=3.0, seed=1, goc=0, tuyet=1.):
    """dải vách thấp: mặt đá lởm chởm quay về nam, tuyết dày phủ đỉnh rồi thoải xuống phía sau; hai đầu thấp dần"""
    g = np.random.default_rng(seed); D = cong_muot(ds, .42); C = len(D); q = np.linspace(0, 1, C); t = np.gradient(D, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True); nx, nz = -t[:, 1], t[:, 0]; ff = nd.gaussian_filter1d(g.standard_normal(C), 1.5); ff /= np.abs(ff).max(); f2 = nd.gaussian_filter1d(g.standard_normal(C), .5); f2 /= np.abs(f2).max()
    vat_ = np.clip(np.minimum(q, 1 - q) * C * .42 / (3.0 if h < 2.2 else 5.6), 0, 1) ** (.72 if h < 2.2 else 1.1); hc = h * vat_ * (1 + .30 * ff + .12 * f2); u = (np.linspace(0, (C - 1) * .42 / U, C) + g.integers(0, 300)) % 1498; v0 = g.integers(0, max(1, VDT.height - 90)); R = 6; P = np.zeros((R, C, 3)); uv = np.zeros((R, C, 2)); nh = g.uniform(-.17, .17, (R, C)) + .34 * f2 + .2 * ff
    if np.any(np.diff(u) < 0): u = np.linspace(0, (C - 1) * .42 / U, C)
    for r in range(R): k = r / (R - 1); ra = .55 * (1 - k) + nh[r] * (.4 + .6 * k); P[r, :, 0] = D[:, 0] + nx * ra; P[r, :, 2] = D[:, 1] + nz * ra; P[r, :, 1] = -.12 + (hc + .12) * k; uv[r, :, 0] = u; uv[r, :, 1] = v0 + 88 * (1 - k)
    luoi(m, P, DAI, uv); Qs = []; o1 = nd.gaussian_filter1d(g.standard_normal(C), 1.); o1 /= np.abs(o1).max(); top = P[-1]
    for lui, y in ((-.30, -.16 * tuyet), (-.36, .10 * tuyet), (-.1, .36 * tuyet), (.6, .52 * tuyet), (1.5, .30), (2.4, -.6), (3.4, -9)):
        k = lui / 3.4 * sau if lui > 0 else lui; e_ = np.where(y > -9, hc + y * (.05 + .95 * vat_) * (1 + .35 * o1), -.1); e_ = np.where((lui > .5), np.maximum(-.1, hc * (1 - max(0, lui - .6) / 2.8) ** 1.15 + max(0, y) * vat_ - .1 * (lui > 3)), e_) - .16 * (1 - vat_); Qs.append(np.stack([top[:, 0] - nx * k, np.maximum(-.22, e_), top[:, 2] - nz * k], -1))
    Qs = np.array(Qs); luoi(m, Qs, TT, np.stack(np.meshgrid(np.linspace(2, 396, C) if C * .42 / U > 396 else np.arange(C) * .42 / U + 2, np.linspace(150, 60, len(Qs))), -1)); a, b = np.array(ds[0]), np.array(ds[-1])
    for (x0, z0), (x1, z1) in zip(ds, ds[1:]): RANH.append((math.hypot(x1 - x0, z1 - z0) + .3, 1.5 + (sau * .3 if h > 1.2 else 0), (x0 + x1) / 2, (z0 + z1) / 2 - (.2 + (sau * .15 if h > 1.2 else 0)), -math.degrees(math.atan2(z1 - z0, x1 - x0))))
VACH = [([(-54, -24.6), (-49, -24.0), (-44.4, -24.8)], 1.6, 3), ([(44.6, -23.4), (49, -22.4), (54, -23.2)], 1.7, 3), ([(-54, 1.6), (-50.6, .8), (-48, 1.8)], 1.5, 2.6), ([(-47.2, 6.4), (-42.6, 5.0), (-37.4, 5.6)], 2.0, 3.2), ([(-37.0, 3.8), (-32.8, 3.0), (-29.0, 3.8)], 1.7, 2.8),      # 1-5
        ([(-51.6, 14.2), (-48.0, 13.2), (-44.8, 13.8)], 1.7, 2.6), ([(-52.4, 22.2), (-48.6, 21.2), (-45.2, 22.0)], 1.8, 2.8), ([(-47.0, 29.6), (-42.4, 28.6), (-37.2, 29.4)], 1.5, 2.6), ([(-37.4, 32.6), (-31.4, 31.6), (-25.2, 32.4)], 1.4, 2.6), ([(-24.2, 31.4), (-20.0, 30.6), (-16.2, 31.2)], 1.3, 2.4),      # quanh ổ sói
        ([(-54, 36.0), (-46, 35.0), (-39, 36.0)], 1.5, 3), ([(-29.0, 38.6), (-20, 37.4), (-12.4, 38.4), (-8.2, 39.8)], 1.3, 2.8), ([(8.2, 39.8), (13, 38.2), (20.6, 38.4)], 1.3, 2.8), ([(19.8, 36.6), (27, 35.4), (35.6, 36.4)], 1.4, 2.8), ([(35.0, 33.6), (41.4, 32.4), (48.8, 33.4)], 1.6, 3.),
        ([(47.4, -9.4), (50.6, -10.2), (54, -9.4)], 1.6, 2.6), ([(48.2, 4.8), (51, 4.0), (54, 4.8)], 1.6, 2.6), ([(47.2, 22.8), (50.4, 21.8), (54, 22.6)], 1.7, 2.8)]
for i, (ds, h, s) in enumerate(VACH): m = M(at); vach(m, ds, h, s, 60 + i); MH[f'vach_{i}'] = m
m = M(at)                                                                                   # đồi tuyết và vách xa ngoài mép map
for i, (ds, h, s) in enumerate((([(-78, -27), (-68, -26), (-57, -27)], 3.4, 7), ([(-80, -8), (-70, -10.5), (-60.5, -9.6)], 2.8, 6), ([(-80, 4), (-68, 3), (-56.5, 4)], 3.0, 6), ([(-80, 16), (-68, 14.6), (-56.5, 16)], 2.8, 6), ([(-80, 29), (-68, 27.6), (-56, 29)], 2.6, 6), ([(-80, 43.6), (-66, 42.4), (-52, 43.2), (-36, 44.0), (-22, 43.4), (-8.6, 44.2)], 1.8, 2.6), ([(8.6, 44.2), (24, 43.2), (40, 43.8), (54, 42.6), (80, 43.6)], 1.8, 2.6),
                                 ([(57, -26), (68, -25), (80, -26)], 3.4, 7), ([(56.5, -13), (68, -14.4), (80, -13)], 3.0, 6), ([(56.5, 0), (68, -1.4), (80, 0)], 3.0, 6), ([(56.5, 13), (68, 11.6), (80, 13)], 2.8, 6), ([(56, 28), (68, 26.6), (80, 28)], 2.6, 6))): n_ = len(RANH); vach(m, ds, h, s, 90 + i, 0, 1.3); del RANH[n_:]
MH['doi_xa'] = m; moc('vach')
# ======================== cây, bụi, cỏ, cọc, đá con ========================
def nhat_do(im, k=(1., 1., 1.), xam=.4):                                                    # cành đỏ -> nâu vàng khô như ảnh chốt
    a = np.array(im).astype(float); r, g_, b = a[..., 0], a[..., 1], a[..., 2]; do = np.clip((r - np.maximum(g_, b)) / 60, 0, 1) * (g_ < r * .82); L_ = .5 * r + .35 * g_ + .15 * b
    for i, c in enumerate((1.42, 1.08, .74)): a[..., i] = a[..., i] * (1 - do) + np.clip(L_ * c + 14, 0, 255) * do
    xanh = (b > r + 26)[..., None]; a[..., :3] = np.where(xanh, np.clip(L_[..., None] * .55 + np.array((104., 104, 122)), 0, 250), a[..., :3])      # chân bụi: tuyết ngả xanh lơ -> tuyết cùng màu nền
    return toi(Image.fromarray(a.clip(0, 255).astype(np.uint8)), k, xam * .3)
BD = [nhat_do(cat_(aD('bd_1')), (1.03, 1.0, 1.02), .25), nhat_do(cat_(aD('bd_2')), (1.04, 1.02, .98), .45)]
def bach_duong(k, im, tl=1., lat=False):
    im = ImageOps.mirror(im) if lat else im; m = M(at); dun_khoi(m, im, .16 * tl, 0, -.12, .1, tl); s = ImageOps.mirror(im).crop((0, 0, im.width, round(im.height * .72))); s = toi(s, (.84, .84, .93)); dun_khoi(m, s, .07 * tl, .12, im.height * .28 * U * DOC * tl - .1, -.95 * tl, tl * .8); rung(m, .55, 0, 1.6 * tl, 7 * tl); i0 = len(m.v)
    P = np.zeros((4, 9, 3)); th = np.linspace(0, 2 * math.pi, 9)
    for r, (q, y) in enumerate(((1.15, -.04), (.85, .14), (.45, .26), (.02, .30))): P[r, :, 0] = np.cos(th) * q; P[r, :, 2] = -np.sin(th) * q * .7 + .1; P[r, :, 1] = y
    luoi(m, P, TT64, np.stack(np.meshgrid(np.linspace(2, 60, 9), (50, 36, 20, 8.)), -1)); m.c = list(m.c) + [(0, 0)] * (len(m.v) - i0); MH[k] = m
bach_duong('cay_0', BD[0], 1.0); bach_duong('cay_1', BD[1], .95); bach_duong('cay_2', BD[0], .82, True); bach_duong('cay_3', BD[1], .8, True)
def nho(k, im, tl, la=.3, day=.12): m = M(at); dun_khoi(m, im, day, 0, -.04, 0, tl); s = toi(ImageOps.mirror(im), (.86, .87, .95)); dun_khoi(m, s, .05, .1, 0, -.4 * tl, tl * .85); rung(m, la, 0, .25, 1.6); MH[k] = m
nho('bui_0', nhat_do(cat_(aD('bui')), (1.04, 1.04, 1.0), .5), 1.0); nho('bui_1', nhat_do(ImageOps.mirror(cat_(aD('bui'))), (1.1, 1.06, .98), .55), .8); nho('co_0', nhat_do(cat_(aD('co')), (1.02, 1.0, 1.0), .15), .95, .5, .06); nho('co_1', nhat_do(ImageOps.mirror(cat_(aD('co'))), (.98, .98, .98), .2), .75, .5, .06)
DT_ = nhat_do(cat_(Image.open(KIM + 'pho_ren_kiem/ai/da_tuyet.png').convert('RGBA')), (1.12, 1.08, 1.04), .15)
for k, tl in (('da_0', .62), ('da_1', .42)): m = M(at); phong_m(m, DT_, 10, 3); m.v = [np.asarray(p) * tl for p in m.v]; MH[k] = m
GOC = mau_lai(GO_S, (170, 122, 84), 100.)
for k, (n1_, n2_) in enumerate(((5, -3), (-4, 2), (2, 5))):                                    # cọc mốc đường: gỗ đẽo, nghiêng chút, đội tuyết
    m = M(at); a, b = math.radians(n1_), math.radians(n2_); D_ = np.array((math.sin(a), 1, math.sin(b))) * (1.35 + .1 * k); thanh(m, (0, -.1, 0), tuple(D_), .25, .25, GOC, GOC); tien(m, [(.19, D_[1] - .04), (.22, D_[1] + .06), (.14, D_[1] + .17), (0, D_[1] + .2)], TT64, 8, 30, D_[0], D_[2]); tien(m, [(.44, -.03), (.34, .08), (.12, .15)], TT64, 8, 30, 0, 0); MH[f'coc_{k}'] = m
XT = cat_(Image.open(KIM + 'cho_tuyet/ai/xe_truot2.png').convert('RGBA')); m = M(at); phong_m(m, XT, 12, 3); MH['xe_truot'] = m
CL = cat_(Image.open(KIM + 'cho_tuyet/ai/chau_lua.png').convert('RGBA')); m = M(at); phong_m(m, CL, 7, 2); MH['chau_lua'] = m; moc('do')
