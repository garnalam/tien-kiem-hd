# Phần đồ 3D của tools/moc_vach.py: thềm đất, vách bắc, vực nam, dây leo, gờ đá và nhà Thanh Nha, bậc gỗ, suối, thác, cổ thụ, cành vắt ngang.
moc('bat dau do')
class _A1: n = 1
uv0 = lambda x, z: ((x - X0) / W0, (z - Z0) / D0); LEN = (0, 1, 0); _ong = ong
def ong(m, ds, *a, **k):                                                                     # ống thẳng đứng thì hàm gốc không biết quay về đâu: cho nghiêng một tí
    D = np.array(ds, float); D[:, 0] += np.linspace(0, .04, len(D)) * (np.ptp(D[:, 0]) + np.ptp(D[:, 2]) < .12); return _ong(m, D, *a, **k)
# ======================== thềm đất: mép bắc luồn dưới vách, mép nam theo mép vực ========================
def tam_(m, q): _quad_dinh(m, [(a, h, b) for a, h, b in q], [uv0(a, b) for a, _, b in q], [LEN] * 4)
def dai_dat(m, xs, zn, zs, y=0.):
    for a, b in zip(xs, xs[1:]): tam_(m, [(a, y, zs(a)), (b, y, zs(b)), (b, y, zn(b)), (a, y, zn(a))])
XS_A, XS_B = 4.6, 15.4; zb_, zn_ = lambda x: mep_b(x) - 1.6, lambda x: mep_n(x) + .06; m = M(_A1())
dai_dat(m, list(np.linspace(X0, XS_A, 120)), zb_, zn_); dai_dat(m, list(np.linspace(XS_B, X1, 88)), zb_, zn_); MH['mat_san'] = m; m = M(_A1()); dai_dat(m, list(np.linspace(XS_A, XS_B, 25)), zb_, zn_); MH['mat_suoi'] = m
# ======================== vân đá tự nhiên: khối đá lớn nứt dọc, gờ ngang, rêu trên gờ ========================
def ve_vach(w=1024, h=320, seed=31):
    g = np.random.default_rng(seed); from scipy.spatial import cKDTree
    n = 118; P0 = np.stack([g.uniform(0, w, n), g.uniform(-20, h + 20, n)], -1); K = np.array((1.0, .52)); P_ = np.vstack([P0, P0 + (w, 0), P0 - (w, 0)]) * K; yy, xx = np.mgrid[0:h, 0:w].astype(float); nz = lambda s, k: (lambda a: a / a.std())(nd.gaussian_filter(np.random.default_rng(seed + k).standard_normal((h, w)), s, mode='wrap'))
    qx, qy = xx + 7 * nz((9, 5), 1) + 2.2 * nz(1.8, 2), yy + 9 * nz((7, 10), 3) + 2.0 * nz(1.8, 4); d, ix = cKDTree(P_).query(np.stack([qx * K[0], qy * K[1]], -1), k=2); vien = d[..., 1] - d[..., 0]; c_ = P_[ix[..., 0]]; ix = ix[..., 0] % n
    go_x, go_y = g.uniform(-1, 1, n), g.uniform(-1, .5, n); rx, ry = (qx - c_[..., 0]) / 40, (qy * K[1] - c_[..., 1]) / 36; mat = g.uniform(-.3, .3, n)[ix] + go_x[ix] * rx * .7 + go_y[ix] * ry * .9                     # mỗi khối một mặt nghiêng riêng
    khac = np.round((qy + 26 * rx * go_x[ix]) / 21 + .7 * nz((3, 14), 5)); lop = np.random.default_rng(3).uniform(-.18, .18, 400)[(khac.astype(int) + ix * 7) % 400]           # thớ đá xếp lớp
    sang = mat + lop + .15 * nz((3.4, 1.2), 6) + .10 * nz(.8, 7); B = np.array([(34, 36, 40), (52, 53, 55), (74, 73, 71), (98, 95, 88), (122, 117, 105), (148, 141, 124)], float); a = B[np.digitize(sang, (-.62, -.32, -.02, .30, .62))]
    nut = np.abs(nz((16, 3), 8)) < .05; a[nut & (vien > 4)] *= .62; s = vien < 3.2 + 1.2 * nz(6, 9); a[s] = (26, 29, 32); s2 = (~s) & (vien < 6) & (nz(3, 10) > -.4) & (rx < 0); a[s2] *= 1.18
    RE = np.array([(40, 58, 26), (60, 84, 32), (86, 114, 42), (118, 144, 54), (150, 172, 70)], float); d_ = np.roll(khac, 3, 0) != khac; go = nd.uniform_filter(d_.astype(float), (7, 3)) > .22; reu = (go & (nz((3, 9), 11) > .1)) | (nz((10, 16), 12) + .4 * nz(2, 13) > 1.45); reu &= vien > 2; a[reu] = RE[np.digitize(sang + .3 * nz(.9, 14) + .15, (-.4, -.05, .3, .6))][reu]
    bong = np.zeros_like(reu); bong[3:] = reu[:-3] & ~reu[3:]; a[bong] *= .66; lom = np.clip(vien / 14, 0, 1) * .8 + g.uniform(-.1, .5, n)[ix]; return Image.fromarray(a.clip(0, 255).astype(np.uint8)).convert('RGBA'), nd.gaussian_filter(lom, 2.4, mode='wrap')
VACH, LOMV = ve_vach(); HV_ = VACH.height
def ve_co_ru(w=1024, h=26):
    g = np.random.default_rng(5); a = np.zeros((h, w, 4), np.uint8); C_ = [(66, 92, 34), (92, 124, 44), (122, 154, 58), (156, 182, 76)]
    n = nd.gaussian_filter1d(g.standard_normal(w), 11, mode='wrap'); n /= n.std(); n2 = nd.gaussian_filter1d(g.standard_normal(w), 34, mode='wrap'); n2 /= n2.std(); D_ = n * .7 + n2 * .8; e = (4 + 3.4 * D_).clip(0, 13).astype(int); C_ = [tuple(int(v * .86) for v in c_) for c_ in C_]       # chỗ dày chỗ thưa, có quãng trống lộ đá
    for x in range(w):
        a[:e[x], x] = (*C_[1], 255)
        if e[x] > 1: a[:2, x] = (*C_[2 + (g.random() < .3)], 255)
    for i in range(int(w * .8)):
        x = int(g.integers(w)); l = int(g.uniform(3, 9) + 2.6 * max(D_[x], 0))
        if D_[x] < -.9: continue
        c_ = C_[int(g.integers(4))]; dx = g.uniform(-.25, .25); y0 = int(g.integers(0, 5)); [a.__setitem__((min(h - 1, y0 + k), int(x + dx * k) % w), (*c_, 255)) for k in range(l)]
    return Image.fromarray(a)
CORU = ve_co_ru(); VACH2 = lat2(VACH, 2048, HV_); CORU2 = lat2(CORU, 2048, 26)
def cat_khuc(m, P, uv, im, W):                                                               # cắt khúc để tọa độ ảnh không vượt tấm hai lần
    a, C = 0, P.shape[1]
    while a < C - 1:
        k0 = uv[0, a, 0] // W * W; b = min(C - 1, max(a + 1, int(np.searchsorted(uv[0, :, 0], k0 + W * 1.95)))); T = uv[:, a:b + 1].copy(); T[..., 0] -= k0; luoi(m, P[:, a:b + 1][::-1], im, T[::-1]); a = b
def vach(m, ds, y1, y0, tr, du, seed, R=18, buoc=.42, nhap=.6, co_=True, khoet=None, bo=None):
    """vách đá theo đường ds (phía thấp bên phải hướng đi), từ y1 xuống y0; tr, du = nhô ra ở đỉnh, ở chân"""
    q = chia(np.array(ds, float), buoc, False); t = np.gradient(q, axis=0); t = np.stack([nd.gaussian_filter1d(t[:, i], 3, mode='nearest') for i in (0, 1)], -1); t /= np.linalg.norm(t, axis=1, keepdims=True) + 1e-9; n = np.stack([-t[:, 1], t[:, 0]], -1); s = np.concatenate(([0], np.cumsum(np.hypot(*np.diff(q, axis=0).T)))); C = len(q); u = seed * 377 % 1024 + s / U; px = min(HV_ - 1, (y1 - y0) / U / DOC); P = np.zeros((R, C, 3)); uv = np.zeros((R, C, 2))
    for i, w in enumerate(np.linspace(0, 1, R)): L = LOMV[int(w * px), u.astype(int) % 1024]; o = tr + (du - tr) * w + nhap * L * min(1, w * 7) * min(1, (1 - w) * 5 + .5); o = o - (khoet(q[:, 0], y1 + (y0 - y1) * w) if khoet else 0); P[i] = np.stack([q[:, 0] + n[:, 0] * o, np.full(C, y1 + (y0 - y1) * w), q[:, 1] + n[:, 1] * o], -1); uv[i] = np.stack([u, np.full(C, w * px)], -1)
    if bo: c_ = (q[:, 0] > bo[0] + .5) & (q[:, 0] < bo[1] - .5); P[:, c_, 1] = np.minimum(P[:, c_, 1], y1 - .4)                 # chỗ suối đổ xuống: mép đá thấp hơn mặt nước
    cat_khuc(m, P, uv, VACH2, 1024)
    if not co_: return
    W = np.zeros((3, C, 3)); w2 = np.zeros((3, C, 2)); L0 = LOMV[8, u.astype(int) % 1024]
    for i, (o, y, r_) in enumerate(((tr - .28, y1 + .03, 0), (tr + .16, y1 + .05, 4), (tr + .34, y1 - .74, 25.5))): o = o + (nhap * .6 * L0 if i else 0); W[i] = np.stack([q[:, 0] + n[:, 0] * o, np.full(C, y), q[:, 1] + n[:, 1] * o], -1); w2[i] = np.stack([s / U, np.full(C, r_)], -1)
    if bo: i, j = np.searchsorted(q[:, 0], bo); cat_khuc(m, W[:, :i], w2[:, :i], CORU2, 1024); cat_khuc(m, W[:, j:], w2[:, j:], CORU2, 1024); return
    cat_khuc(m, W, w2, CORU2, 1024)
XK = 10.0; khoet_ = lambda x, y: 1.1 * np.exp(-((x - XK) / 1.5) ** 2) * np.clip(1.2 - abs(y - 6.4) / 1.6, 0, 1)                              # vách lõm vào ở khe nước
m = M(at); vach(m, [(x, mep_b(x)) for x in np.arange(-64, 64.1, 1.)], HB, -.1, -2.4, .15, 1, 22, .5, .9, False, khoet_); MH['vach_bac'] = m
m = M(at); vach(m, [(x, mep_n(x)) for x in np.arange(-66, 66.1, .7)], 0., -HN, -.04, 1.9, 2, 20, .5, .8, True, None, (7.9, 12.1)); MH['vach_nam'] = m; moc('vach')
# ======================== gờ đá nhà Thanh Nha, bậc gỗ ========================
m = M(at); vach(m, [(-21.8, -14.0)] + GO_NHA[1:-1] + [(-9.9, -14.0)], HG, -.1, 0., .55, 5, 7, .3, .35, True); _g = np.array(co(230, 300)) * (.78, .84, .72); GC = so_ra(_g); Q = [(-21.8, -14.0)] + GO_NHA[1:-1] + [(-9.9, -14.0)]; ax, ay = at.patch(GC)
for p, q in zip(Q, Q[1:]):
    T = [(-15.8, -13.4), p, q]; k_ = (T[1][0] - T[0][0]) * (T[2][1] - T[0][1]) - (T[1][1] - T[0][1]) * (T[2][0] - T[0][0]); T = T if k_ < 0 else [T[0], T[2], T[1]]
    for x, z in T: m.v.append(np.array((x, HG, z))); m.t.append((ax + 2 + (x + 22) / U, ay + 2 + (z + 14.2) / U)); m.n.append(LEN)
MH['go_da'] = m; m = M(at); VAN_B = so_ra(van(96, 256, (164., 114., 76.)))
def bac_go(m, x, z, y1, y0, sau, rong, quay, n):
    """bậc gỗ men vách: thân cây làm cốn, ván ngang, dây leo quấn"""
    h, d = (y1 - y0) / n, sau / n; i0 = len(m.v); w = rong / 2
    for i in range(n): y = y1 - i * h - h * .5; zt = i * d; hop6(m, -w, w, y - .15, y, zt + d + .05, zt, GO_X, VAN_B.crop((i * 17 % 120, i * 13 % 40, i * 17 % 120 + 64, i * 13 % 40 + 14))); hop6(m, -w + .06, w - .06, y - h - .06, y - .15, zt + d - .02, zt + d - .12, GO_T)
    for e in (-1, 1): ong(m, [(e * w, y1 - .06, -.2), (e * w, (y1 + y0) / 2 - .06, sau / 2), (e * w, y0, sau + .2)], [.14, .15, .13], VO_N, 7, 30)
    for zt, yt in ((0., y1), (sau * .5, (y1 + y0) / 2), (sau, y0)): ong(m, [(-w, yt - .3, zt), (-w, yt + .5, zt), (-w, yt + .95, zt)], [.11, .10, .09], VO_N, 6, int(zt * 20))          # tay vịn phía vách
    ong(m, [(-w, y1 + .86, -.1), (-w, (y1 + y0) / 2 + .78, sau / 2), (-w, y0 + .86, sau + .1)], [.07, .07, .07], VO_N, 6, 77); xoay_m(m, quay, x, z, i0)
bac_go(m, THANG[0], THANG[2], HG, 0, THANG[1] - THANG[0], THANG[3], 90, 11); MH['bac_go'] = m
# ======================== nhà Thanh Nha: vách đan dây leo, mái lá, hiên có lan can ========================
XN, ZT_N, ZS_N = -15.7, -10.75, -13.2; NHA = Image.open(AIV + 'nha.png').convert('RGBA'); TN = .68; WN, HNH = NHA.width * U * TN, NHA.height * U * DOC * TN; m = M(at); y0n = HG + .14
hop6(m, XN - 4.7, XN + 5.2, HG - .06, y0n, -8.95, ZS_N, GO_X, so_ra(van(110, 240, (158., 108., 72.))))
_qa(m, NHA, (XN - WN / 2, y0n, ZT_N), (XN + WN / 2, y0n, ZT_N), (XN + WN / 2, y0n + HNH, ZT_N), (XN - WN / 2, y0n + HNH, ZT_N), (0, 0, 1)); hop6(m, XN - WN / 2, XN + WN / 2, y0n, y0n + HNH, ZT_N - .02, ZS_N, VAN_D)
for x in (XN - WN / 2 - .04, XN + WN / 2 + .04): ong(m, [(x, y0n - .1, ZT_N + .08), (x + .04, y0n + HNH * .5, ZT_N + .1), (x, y0n + HNH + .1, ZT_N + .08)], [.2, .17, .19], VO_N, 8, int(abs(x) * 9))
for x in (XN - WN / 2 - .75, XN + WN / 2 + .75): ong(m, [(x, y0n, -9.25), (x - .05, y0n + 1.3, -9.25), (x + .03, y0n + HNH - .1, -9.3)], [.13, .12, .12], VO_N, 7, int(abs(x) * 11))
ong(m, [(XN - WN / 2 - 1.1, y0n + HNH - .12, -9.28), (XN, y0n + HNH - .04, -9.28), (XN + WN / 2 + 1.1, y0n + HNH - .12, -9.28)], [.12] * 3, VO_N, 7, 5)
for x in np.arange(XN - 4.5, XN + 3.4, 1.3): ong(m, [(x, y0n - .1, -9.0), (x + .03, y0n + .45, -9.0), (x, y0n + .85, -9.0)], [.09, .08, .08], VO_N, 6, int(abs(x) * 13))
for y in (.42, .82): ong(m, [(XN - 4.6, y0n + y, -9.0), (XN - .8, y0n + y + .05, -8.98), (XN + 3.3, y0n + y, -9.0)], [.07] * 3, VO_N, 6, int(y * 90))
MH['nha_than'] = m
_m = np.array(Image.open(MOC + 'cho_thao_duoc/ai/mai_la.png').convert('RGB')).astype(int); PL = []              # mái lá: cùng phiến lá với Chợ Thảo Dược
for y0, y1 in ((28, 75), (98, 154), (146, 208)):
    for i in range(6):
        b = _m[y0:y1, round(i * 42.6):round(i * 42.6) + 43]; R_, G_, B_ = b[..., 0], b[..., 1], b[..., 2]; k_ = ((G_ > R_ + 6) & (G_ > 52)) | ((R_ > 150) & (G_ > 140) & (B_ < 110)); lb, n_ = nd.label(k_); k_ = lb == np.bincount(lb.ravel())[1:].argmax() + 1; k_ = nd.binary_fill_holes(nd.binary_closing(np.pad(k_, 3), iterations=2))[3:-3, 3:-3]; im = Image.fromarray(np.dstack([b, k_ * 255]).astype(np.uint8)); PL.append(im.crop(im.getbbox()))
PL = [toi(p, k_) for p in PL for k_ in ((.84, .9, .84), (.64, .82, .86))]
def phien(m, P0, huong, dai, rong, im, vong_=.22, rx=0.):
    P0, d = np.array(P0, float), np.array(huong, float); d /= np.linalg.norm(d); up = np.array((0, 1., 0)); s = np.cross(up, d); s /= np.linalg.norm(s); n = np.cross(d, s); s = s * math.cos(rx) + n * math.sin(rx); n = np.cross(d, s); W, H = im.size; P = np.zeros((5, 4, 3)); uv = np.zeros((5, 4, 2))
    for i, t in enumerate(np.linspace(0, 1, 5)):
        for j, u in enumerate(np.linspace(-1, 1, 4)): P[i, j] = P0 + d * dai * t + s * rong / 2 * u - up * vong_ * dai * t ** 2.2 - n * rong * .16 * u * u; uv[i, j] = ((u + 1) / 2 * W, t * H)
    luoi(m, P[:, ::-1], im, uv[:, ::-1])
def mai_la(m, xa, xb, yn, zn, yt, zt, ys, zs, r_, la=.14):
    i0 = len(m.v)
    for (ye, ze), hang in (((ys, zs), 2), ((yt, zt), 3)):
        d = np.array((0, ye - yn, ze - zn)); L = np.linalg.norm(d); _qa(m, toi(GO_T, (.5, .6, .5)).crop((0, 0, 60, 16)), *((xa + .3, ye - .06, ze), (xb - .3, ye - .06, ze), (xb - .3, yn - .06, zn), (xa + .3, yn - .06, zn))[::1 if ze > zn else 1], (0, 1, 0))
        for h in range(hang - 1, -1, -1):
            t = h / hang; n = max(4, round((xb - xa) / .9))
            for i in range(n + 1): x = xa + (xb - xa) * (i + (.5 if h % 2 else 0) * (i < n)) / n + r_.uniform(-.1, .1); phien(m, (x, yn + d[1] * t + .03 + .03 * (hang - h), zn + d[2] * t), d / L + np.array((r_.uniform(-.2, .2), 0, 0)), r_.uniform(1.2, 1.45), r_.uniform(1.2, 1.4), PL[r_.integers(len(PL))], .2 if h == hang - 1 else .08, r_.uniform(-.14, .14))
    for i in range(round((xb - xa) / .7)): x = xa + (i + .5) * .7; sd = 1 if i % 2 else -1; phien(m, (x, yn + .16, zn - .12 * sd), (r_.uniform(-.25, .25), -.3, sd), 1.1, 1.1, PL[r_.integers(len(PL))], .22)
    for sx, x in ((-1, xa), (1, xb)):
        for t in (.2, .52, .85):
            for (ye, ze) in ((ys, zs), (yt, zt)): phien(m, (x - sx * .45, yn + (ye - yn) * t + .1, zn + (ze - zn) * t), (sx, -.3, (ze - zn) * .12), r_.uniform(.85, 1.05), 1.0, PL[r_.integers(len(PL))], .25)
    vai_rung(m, i0, lambda p: la * max(.15, min(1, (yn - p[1]) / (yn - yt))), 0)
yh = y0n + HNH; m = M(at); mai_la(m, XN - WN / 2 - 1.2, XN + WN / 2 + 1.2, yh + 1.35, -12.0, yh - .02, -9.1, yh + .2, -14.0, np.random.default_rng(6)); den_treo(m, XN - .72, yh - .12, -9.5, .52, .25, .10); den_treo(m, XN + WN / 2 + .2, yh - .14, -9.4, .42, .18, .10); MH['nha_mai'] = m; moc('nha')
# ======================== suối, thác trên, thác dưới, đá ========================
def dai_nuoc(m, ds, y, nua_, v0=0.):
    P = np.array(ds, float); t = np.gradient(P, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True); s = np.stack([-t[:, 1], t[:, 0]], 1); L = v0 + np.concatenate(([0], np.cumsum(np.hypot(*np.diff(P, axis=0).T)))); m.c = getattr(m, 'c', None) or []; K = 6
    for i in range(len(P) - 1):
        for k in range(-K, K):
            q = [(i, k / K), (i, (k + 1) / K), (i + 1, (k + 1) / K), (i + 1, k / K)]; X = [(P[a][0] + s[a][0] * nua_[a] * u, y, P[a][1] + s[a][1] * nua_[a] * u) for a, u in q]
            if np.cross(np.subtract(X[1], X[0]), np.subtract(X[2], X[0]))[1] < 0: q, X = q[::-1], X[::-1]
            for a in (0, 1, 2, 0, 2, 3): k_, u = q[a]; m.v.append(np.array(X[a])); m.t.append((u * nua_[k_], L[k_])); m.n.append(LEN); m.c.append((abs(u), 0))
ZMV = mep_n(10.) + .12; YN_ = -.12; _s = [p for p in SUOI if p[1] < ZMV - .5] + [(10., ZMV)]; m = M(_A1()); dai_nuoc(m, _s, YN_, [nua(z) + (.45 if z < 12.6 else .04) for _, z in _s]); MH['suoi'] = m
def thac(m, x0, z0, ds, n=10):
    m.c = getattr(m, 'c', None) or []; L = np.concatenate(([0], np.cumsum([math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(ds, ds[1:])])))
    for i in range(len(ds) - 1):
        for j in range(n):
            q = [(i + 1, j), (i + 1, j + 1), (i, j + 1), (i, j)]; f = lambda b: 2 * b / n - 1; X = [(x0 + f(b) * ds[a][2], ds[a][0], z0 + ds[a][1] + .22 * (1 - f(b) ** 2) * ds[a][2]) for a, b in q]
            for a in (0, 1, 2, 0, 2, 3): r, b = q[a]; m.v.append(np.array(X[a])); m.t.append((f(b) * ds[0][2], L[r])); m.n.append((0, .5, .86)); m.c.append((abs(f(b)), 0))
ZK = mep_b(XK); m = M(_A1()); thac(m, XK, ZK, [(6.1, -.9, .62), (6.08, .1, .66), (5.86, .55, .72), (5.3, .82, .80), (4.2, 1.02, .92), (2.6, 1.18, 1.06), (YN_, 1.3, 1.25)]); MH['thac_tren'] = m
m = M(_A1()); w_ = nua(ZMV) + .1; thac(m, 10., ZMV - .3, [(YN_, -.2, w_), (YN_ - .02, .3, w_), (-.5, .95, w_), (-1.6, 1.65, w_ * 1.02), (-4.5, 2.4, w_ * 1.08), (-9, 3.1, w_ * 1.16), (-HN + .5, 3.7, w_ * 1.25)], 14); MH['thac_duoi'] = m
RE1, RE2 = REU, ImageOps.mirror(REU); XAM = toi(REU, (.86, .92, .98)); m = M(at)
def tang(m, im, x, y, z, tl, R=16, st=5): i0 = len(m.v); phong_m(m, im, R, st); m.v[i0:] = [np.asarray(p) * tl + np.array((x, y, z)) for p in m.v[i0:]]
TOI = Image.new('RGBA', (32, 32), (16, 22, 24, 255)); hop6(m, XK - 1.0, XK + 1.0, 5.7, 7.9, ZK - .55, ZK - 1.4, TOI)       # khe tối trên vách: nguồn nước
for im, x, y, z, tl in ((RE1, -1.75, 5.2, .1, .78), (RE2, 1.8, 5.1, .15, .82), (XAM, -1.5, 6.7, -.1, .66), (RE2, 1.45, 6.75, -.1, .70), (RE1, .1, 7.45, -.1, .82), (RE2, -2.9, -.1, .9, .86), (RE1, 3.1, -.1, .9, .92), (XAM, -2.5, 1.3, .5, .62), (XAM, 2.7, 1.4, .5, .66), (RE1, -4.0, -.15, 1.7, .62), (RE2, 4.3, -.15, 1.8, .66), (RE2, -4.1, -.15, 3.2, .44), (RE1, 4.0, -.15, 3.5, .46)): tang(m, im, XK + x, y, ZK + z, tl)
for e in (-1, 1): tang(m, (RE1, RE2)[e > 0], 10 + e * 2.25, -.2, ZMV - .35, .62); tang(m, XAM, 10 + e * 2.5, -.2, ZMV - 1.6, .42)
MH['khe_da'] = m; m = M(at); g = np.random.default_rng(9); DP = toi(DA_T, (1.02, 1.04, 1.0))
for i, (x, z) in enumerate(DA_KE):                                                           # đá kê: phiến đá phẳng, mép tròn, mặt bằng mặt đường
    n = 9; r0 = [(.50 + g.uniform(-.05, .07)) * (1 + .0 * a) for a in range(n)]; c_ = [(x + r0[a] * math.cos(a * 2 * math.pi / n) * 1.02, z + r0[a] * math.sin(a * 2 * math.pi / n) * .98) for a in range(n)]; T = DP.crop((i * 13 % 120, i * 7 % 50, i * 13 % 120 + 30, i * 7 % 50 + 30)); ax, ay = at.patch(T); T2 = toi(T, (.66, .7, .72)).crop((0, 0, 24, 8)); y_ = .03
    for a in range(n):
        p, q = c_[a], c_[(a + 1) % n]; tr = [(x, z), q, p]
        for u, v in tr: m.v.append(np.array((u, y_, v))); m.t.append((ax + 15 + (u - x) / .62 * 14, ay + 15 + (v - z) / .62 * 14)); m.n.append(LEN)
        if q[1] + p[1] > 2 * z - .5: _qa(m, T2, (q[0], -.4, q[1]), (p[0], -.4, p[1]), (p[0], y_, p[1]), (q[0], y_, q[1]), (0, 0, 1))
MH['da_ke'] = m; moc('nuoc')
# ======================== cổ thụ, cành vắt ngang ========================
for i, (x, z, tl, gu, s) in enumerate(CO_THU): than(f'ct_{i}', 40 + i * 3, gu, tl); tan(f'tan_{i}', s, tl)
DR = Image.open(AIV + 'day_ru.png').convert('RGBA'); TD_ = av('tu_dang'); RT_ = av('re_treo')
def khoet_dinh(im, seed):                                                                    # mép trên dải dây leo vốn thẳng băng: cắt lởm chởm theo lá
    a = np.array(im); g = np.random.default_rng(seed); n = nd.gaussian_filter1d(g.standard_normal(im.width), 5); n /= n.std(); e = (9 + 6 * n).clip(0, 24); a[np.arange(im.height)[:, None] < e[None]] = 0; c_ = np.abs(np.linspace(-1, 1, im.width)); e2 = (c_ > .90) & (g.random(im.width) < .5); a[:, e2] = 0; return Image.fromarray(a)
MAU_L = ((.60, .72, .74), (.72, .84, .72), (.84, .94, .74)); DRS = [[khoet_dinh(toi(q, k), i * 5 + j) for j, q in enumerate((DR, ImageOps.mirror(DR)))] for i, k in enumerate(MAU_L)]; LEOS = [toi(LEO, (.86, 1.0, .74)), toi(ImageOps.mirror(LEO), (.74, .9, .7))]
def tam_ru(m, im, x, y, z, tl, nga=.25, rung_=.22): i0 = len(m.v); w, h = im.width * U * tl, im.height * U * DOC * tl; _qa(m, im, (x - w / 2, y - h, z + nga), (x + w / 2, y - h, z + nga), (x + w / 2, y, z), (x - w / 2, y, z), (0, 0, 1)); vai_rung(m, i0, lambda p: rung_ * max(0, (y - p[1]) / h))
g = np.random.default_rng(44); lui_v = lambda y: -2.4 + 2.55 * (1 - y / HB); m = M(at); nleo = 0                                      # vách lùi dần theo độ cao
for hang, (yt, lop, tl0) in enumerate(((3.6, 0, .62), (6.0, 1, .72), (8.6, 0, .80), (11.0, 1, .86), (13.8, 2, .92), (15.6, 1, .95))):
    for x in np.arange(-50, 51, 3.7 if hang else 4.6):
        x = float(x + g.uniform(-1.1, 1.1) + 1.8 * (hang % 2)); tl = tl0 * g.uniform(.82, 1.18); y = yt + g.uniform(-.7, .7); day_ = y - 144 * U * DOC * tl
        if abs(x - XK) < 3.9 and day_ < 8.2: continue
        if -21.6 < x < -9.4 and day_ < 6.6: continue
        if hang == 0 and g.random() < .35: continue
        L = int(np.clip(lop + g.integers(-1, 2), 0, 2)); tam_ru(m, DRS[L][int(g.integers(2))], x, y, mep_b(x) + lui_v(y) + .95 + .05 * hang, tl, .35 + .3 * (hang > 1)); nleo += 1
for x, y, tl in ((-31, 9.4, 1.0), (-23.4, 7.6, .9), (-8.2, 8.6, 1.05), (-2.6, 7.8, .9), (5.4, 9.2, .95), (14.8, 8.8, 1.05), (18.4, 7.4, .85), (27.4, 8.8, 1.0), (32, 7.6, .9), (44, 8.8, .9), (-42.6, 8.4, .9), (6.2, 6.6, .7), (13.6, 6.0, .7)): tam_ru(m, TD_ if g.random() < .5 else ImageOps.mirror(TD_), x, y, mep_b(x) + lui_v(y) + 1.6, tl, .3, .34)
MH['day_vach'] = m; m = M(at)
CANH = [([(-36, 10.2, -9.2), (-29, 10.8, -7.6), (-21, 9.6, -7.0), (-13, 10.4, -7.4)], .72), ([(2, 10.6, -13), (7, 11.2, -8.4), (15, 10.4, -7.2), (23, 11.0, -7.8)], .62), ([(38, 10.6, -9.6), (31, 11.2, -7.8), (24, 10.0, -7.2)], .66)]
for i, (ds, r0) in enumerate(CANH): D_ = np.array(ds, float); t = np.linspace(0, 1, 16); k_ = np.linspace(0, 1, len(D_)); from scipy.interpolate import PchipInterpolator as _PC; ong(m, np.stack([_PC(k_, D_[:, j])(t) for j in range(3)], -1), r0 * (1 - .72 * t), VO_N, 9, i * 50)
MH['canh_vat'] = m; m = M(at); g = np.random.default_rng(17)
for ds, _ in CANH:
    for a, b in zip(ds, ds[1:]):
        for t in (.25, .75): x, y, z = [a[i] + (b[i] - a[i]) * t for i in range(3)]; la_cum(m, CL if g.random() < .5 else ImageOps.mirror(CL), x + g.uniform(-.5, .5), y - .5, z - .2, 20, 8, g.uniform(.5, .72), .5); xl, il, tl = x + g.uniform(-1, 1), int(g.integers(2)), g.uniform(.8, 1.15); -21 < xl < -10.6 or tam_ru(m, LEOS[il], xl, y + .1, z + .3, tl, .1, .3)          # trước mặt nhà không thả dây
for x, z, tl, _, s in CO_THU:                                                               # tán phủ kín đầu thân cổ thụ (chỉ thấy khi chụp từ xa)
    for dx, dy, dz in ((-1.8, -.6, 1.6), (1.6, -.3, 1.8), (0, 1.0, .6)): la_cum(m, (TL, CL)[dx > 0], x + dx * tl, 11.2 * tl + dy, z + 2.4 * tl + dz, 22, 8, 1.25 * tl, .4)
MH['la_vat'] = m; moc('cay')
# ======================== vực: dây leo, rễ thò ra vách, ngọn cây dưới sương ========================
m = M(at); g = np.random.default_rng(61)
for hang, (yt, tl0, lop) in enumerate(((.1, .66, 2), (-3.2, .8, 1), (-6.4, .9, 0))):
    for x in np.arange(-52, 53, 5.0 + hang):
        x = float(x + g.uniform(-1.6, 1.6) + 2.4 * (hang % 2)); y = yt + g.uniform(-.9, .15 if hang else 0); tl = tl0 * g.uniform(.7, 1.15)
        if abs(x - 10) < 4.4 or g.random() < .22: continue
        w = -y / HN; tam_ru(m, DRS[lop][int(g.integers(2))], x, y, mep_n(x) + 1.9 * w + .72 + .02 * hang, tl, .45, .2)
for x, tl, f in ((-24, 1.25, 0), (30.4, 1.35, 1), (-7, .9, 1), (40.6, 1.0, 0), (-39, 1.0, 1), (18.4, .85, 0)):
    im = toi(ImageOps.mirror(RT_) if f else RT_, (.72, .70, .72)); i0 = len(m.v); phong_m(m, im, 9, 6); h = im.height * U * DOC * tl; m.v[i0:] = [np.asarray(p) * (tl, tl, tl * 1.3) + np.array((x, .05 - h, mep_n(x) + .75 + .13 * h * .5)) for p in m.v[i0:]]
MH['day_vuc'] = m; m = M(at); TLX = [toi(im, k) for im in (TL, CL) for k in ((.62, .86, .96), (.48, .72, .86))]; g = np.random.default_rng(23)
for hang, (z, y, tl, bc) in enumerate(((20.5, -13.2, 1.25, 5.2), (25, -14.2, 1.5, 6.2), (30.5, -15.2, 1.7, 7.0))):
    for x in np.arange(-58, 59, bc): im = TLX[int(g.integers(4))]; im = im if g.random() < .5 else ImageOps.mirror(im); la_cum(m, im, float(x + g.uniform(-1.6, 1.6)), y + g.uniform(-1.2, .7) - (1.5 if abs(x - 10) < 4 else 0), z + g.uniform(-1, 1), 22, 12, tl * g.uniform(.85, 1.15), .3)
MH['ngon_cay'] = m; moc('vuc')
# ======================== bồ công anh, nấm sáng, đá, bụi, đồ của Bác Bện Dây ========================
khoi('bo_cong_anh', av('bo_cong_anh'), 5, 4, .66, .45); khoi('nam_sang', av('nam_sang'), 9, 4, .72); khoi('nam_sang_to', ImageOps.mirror(av('nam_sang')), 11, 4, 1.05)
khoi('bui_thap', BL, 14, 5, .40, .3); khoi('bui_hoa_thap', toi(anh('bui_hoa'), (1.05, .86, 1.)), 9, 4, .56, .25); khoi('da_0', REU, 16, 5, .92); khoi('da_1', ImageOps.mirror(REU), 14, 5, .72); khoi('da_be', toi(REU, (.94, .98, .92)), 8, 3, .3)
def cuon_day(k, n, R0, tl=1.):                                                               # cuộn dây leo bện: vòng tròn chồng nhau
    m = M(at); g = np.random.default_rng(n); T = Image.new('RGBA', (96, 10)); a = np.zeros((10, 96, 4), np.uint8); a[..., 3] = 255
    for y in range(10):
        for x in range(96): a[y, x, :3] = ((74, 92, 40), (112, 134, 58), (150, 168, 82), (112, 134, 58))[((x + y * 2) // 2) % 4]
    T = Image.fromarray(a)
    for i in range(n): r_ = R0 * g.uniform(.86, 1.02); th = np.linspace(0, 2 * math.pi, 17); y = .10 + i * .13; ox, oz = g.uniform(-.05, .05), g.uniform(-.04, .04); ong(m, [(ox + r_ * math.cos(t), y, oz + r_ * .92 * math.sin(t)) for t in th], [.085] * 17, T.resize((400, 40), 0) if False else lat2(T, 400, 40), 6, i * 7 % 30)
    m.v = [np.asarray(p) * tl for p in m.v]; MH[k] = m
cuon_day('cuon_day', 5, .62); cuon_day('cuon_day_nho', 3, .44); m = M(at); g = np.random.default_rng(2)                   # khung căng dây: hai cọc, sáu sợi đang bện
for x in (-1.1, 1.1): ong(m, [(x, -.1, 0), (x + .03, .9, 0), (x, 1.75, 0)], [.12, .11, .10], VO_N, 7, int(x * 40) + 60)
for y in (.35, 1.55): ong(m, [(-1.35, y, 0), (0, y + .03, 0), (1.35, y, 0)], [.08] * 3, VO_N, 6, int(y * 50))
SOI = [Image.new('RGBA', (3, 30), c_ + (255,)) for c_ in ((96, 120, 50), (134, 156, 72), (74, 96, 42))]
for i, x in enumerate(np.linspace(-.8, .8, 9)): _qa(m, SOI[i % 3], (x - .045, .4, .09), (x + .045, .4, .09), (x + .045, 1.55, .09), (x - .045, 1.55, .09), (0, 0, 1))
MH['khung_day'] = m
DDU = 10.2; _t = Image.new('RGBA', (240, 12)); [_t.putpixel((x, y), (*((86, 104, 46), (128, 148, 66), (164, 180, 92), (118, 136, 60))[((x + y * 2) // 3) % 4], 255)) for x in range(240) for y in range(12)]
def day_treo(k, dai):                                                                        # dây leo bện thẳng, dưới buộc một thanh gỗ ngang để nắm
    m = M(at); ong(m, [(0, -y, 0) for y in np.linspace(0, dai, 9)], [.075] * 9, _t, 6, 3); ong(m, [(-.62, -dai, 0), (0, -dai - .01, 0), (.62, -dai, 0)], [.10, .11, .10], VO_N, 7, 20); ong(m, [(0, -dai + .34, 0), (0, -dai + .1, 0), (0, -dai - .16, 0)], [.12, .16, .13], _t, 7, 90); MH[k] = m
day_treo('day_du', DDU)
i0 = 0; m = M(at); g = np.random.default_rng(71)
for x, z, y in ((-25, -8.6, 2.6), (-30.4, -7.9, 2.9), (26, -8.3, 2.8)): j0 = len(m.v); ong(m, [(x, y + t_, z) for t_ in np.linspace(0, 8, 8)], [.07] * 8, _t, 6, int(abs(x) * 7)); ong(m, [(x - .6, y, z), (x, y - .01, z), (x + .6, y, z)], [.10, .11, .10], VO_N, 7, 33); vai_rung(m, j0, lambda p: .25)
MH['day_trang_tri'] = m
kh = TD_.height * U * DOC; m = M(at); tam_ru(m, TD_, 0, 0, 0, .8, .05, .2)
_b = np.zeros((9, 27, 4), np.uint8)                                                          # hạt bồ công anh: 3 dáng, chùm tơ trắng và cuống
for i, ds in enumerate((((4, 1), (2, 2), (6, 2), (3, 0), (5, 0), (1, 1), (7, 1), (4, 3), (4, 4), (4, 5), (4, 6)), ((2, 1), (1, 2), (3, 0), (4, 0), (0, 3), (5, 1), (2, 3), (3, 3), (4, 4), (5, 5), (6, 6)), ((6, 1), (7, 2), (5, 0), (4, 0), (8, 3), (3, 1), (6, 3), (5, 3), (4, 4), (3, 5), (2, 6)))):
    for j, (x, y) in enumerate(ds): _b[y + 1, i * 9 + x] = (255, 255, 246, 255) if j < 8 else (176, 150, 96, 255)
Image.fromarray(_b).save(OUT + 'hat_bay.png'); moc('do')
