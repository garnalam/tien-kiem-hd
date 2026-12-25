# Phần đồ 3D của tools/tho_dong_co.py: mặt cỏ nhấp nhô, vách nam, hẻm, suối, thác, ruộng bậc thang, nhà mái rơm, chuồng, cầu đá, đồ vật, cây cỏ.
moc('bat dau do')
lay_ma('tho_cao_nguyen_do.py', 'doi_cho = lambda', '_mb, _cb = gach(300'); lay_ma('tho_cao_nguyen_do.py', '_mb, _cb = gach(300', 'def bac_da(')      # DAS, DAX, TO..., thang_da
_t = van_da(aC('vach_cao'), (98., 88, 74), (178., 164, 138), (222., 208, 178), .80).resize((116, 116), Image.LANCZOS); VT = lat2(_t, 812, 116); CHAO = phang((222, 198, 150))
# ======================== mặt cỏ: ô phẳng gộp to, chỗ gò và bờ suối chia nhỏ 0.5 ========================
mb = M(_A1()); bu = .5; K8 = 8; nx_, nz_ = round(W0 / bu), round(D0 / bu); gx, gz = BX0 + np.arange(nx_ + 1) * bu, BZ0 + np.arange(nz_ + 1) * bu; GX, GZ = np.meshgrid(gx, gz); uv_ = lambda x, z: ((x - BX0) / W0, (z - BZ0) / D0)
k = GZ > 28; GZ = np.where(k, 28 + (GZ - 28) / (BZ0 + D0 - 28) * (mep_nam(GX) - 28), GZ)                                                         # kéo hàng cuối về đúng mép vách
ty = lambda A: nd.map_coordinates(A, [np.clip((GZ - BZ0) / BS - .5, 0, bh - 1), np.clip((GX - BX0) / BS - .5, 0, bw - 1)], order=1); YC = ty(CAO_); YC[np.abs(YC) < .012] = 0
def phap(x, z): e = .35; g_ = lambda a, b: tra(CAO_, a, b); n = np.stack([-(g_(x + e, z) - g_(x - e, z)) / (2 * e), np.ones(x.size), -(g_(x, z + e) - g_(x, z - e)) / (2 * e)], -1); return n / np.linalg.norm(n, axis=1, keepdims=True)
NN_ = phap(GX.ravel(), GZ.ravel()).reshape(*GX.shape, 3)
def dinh(c): i, j = c; mb.v.append(np.array((GX[c], YC[c], GZ[c]))); mb.t.append(uv_(GX[c], GZ[c])); mb.n.append(tuple(NN_[c]))
TI, TJ = nz_ // K8, nx_ // K8; phang_ = np.array([[not YC[i * K8:(i + 1) * K8 + 1, j * K8:(j + 1) * K8 + 1].any() and (i + 1) * K8 * bu + BZ0 <= 28 for j in range(TJ)] for i in range(TI)])
for i in range(TI):
    for j in range(TJ):
        a, b = i * K8, j * K8
        if not phang_[i, j]:
            for p in range(a, a + K8):
                for q in range(b, b + K8):
                    c = [(p + 1, q), (p + 1, q + 1), (p, q + 1), (p, q)]; ch = (0, 1, 2, 0, 2, 3) if abs(YC[c[0]] - YC[c[2]]) <= abs(YC[c[1]] - YC[c[3]]) else (0, 1, 3, 1, 2, 3); [dinh(c[t]) for t in ch]
            continue
        nho = lambda di, dj: 0 <= i + di < TI and 0 <= j + dj < TJ and not phang_[i + di, j + dj]; V = []                                            # ô to: rẻ quạt từ tâm, cạnh giáp ô nhỏ thì đủ đỉnh cho khít
        V += [(a + K8, b + t) for t in range(0, K8, 1 if nho(1, 0) else K8)] + [(a + K8 - t, b + K8) for t in range(0, K8, 1 if nho(0, 1) else K8)] + [(a, b + K8 - t) for t in range(0, K8, 1 if nho(-1, 0) else K8)] + [(a + t, b) for t in range(0, K8, 1 if nho(0, -1) else K8)]
        for p, q in zip(V, V[1:] + V[:1]): dinh((a + K8 // 2, b + K8 // 2)); dinh(p); dinh(q)
MH['mat_co'] = mb; moc(f'mat co {len(mb.v) // 3} tam giac')

# ======================== đất dưới bậc nam, núi bàn phía bắc, vách ========================
mt = M(at2); _bo = M(at)
D_HEM = ke_bo([(20.4, 30.6), (21.8, 36), (20., 43), (22., 52), (20.6, 68)], 8, 1.8, .4)
def ve_duoi(X, Z):
    a = co_cn(X, Z, 61, 1.3) * np.array((.95, .95, .90)); LAT = (np.abs(X) < 3.3) & (Z > ZS0 - 1.2); a = lat_duong(a, X, Z, LAT, 37); return bong_(bong_(a, X, Z, -78, -4.2, 26, 31.6, .36, .9), X, Z, 4.2, 22, 26, 31.6, .36, .9)
doi(mt, _bo, o0([(-84., 29.)] + D_HEM + [(-84., 68.)]), YH - 1, YH, ve_duoi, 61)
N1 = ke_bo([(-78, -61.4), (-60, -60.2), (-42, -62), (-31, -60.6), (-27, -66)], 11, 2.2, .5); N2 = ke_bo([(-17, -74), (-14, -66.4), (0, -65.4), (12, -67), (15, -76)], 12, 2.2, .5); N3 = ke_bo([(22, -72), (25, -62), (44, -60.4), (62, -61.6), (84, -60)], 13, 2.2, .5)
for i, (ds, y, z1) in enumerate(((N1, -2.4, -82), (N2, -3.6, -84), (N3, -1.2, -84))): doi(mt, _bo, o0([(ds[0][0], z1)] + ds + [(ds[-1][0], z1)]), y - 1, y, lambda X, Z: co_cn(X, Z, 81 + i, 1.2) * .97, 81 + i)
# núi nguồn: khối núi đá cao liền sau đầu suối; suối chảy trên lưng núi từ phía bắc về rồi đổ xuống thành thác
NG = ke_bo([(7., -80.), (9., -66.), (11.6, -52.6), (16.6, -47.6), (21., -46.)], 15, 2.2, .5) + [(22.2, -45.6), (25.8, -45.6)] + ke_bo([(27., -46.), (33., -47.), (42., -47.4), (54., -46.8), (66., -47.5), (77., -47.), (86., -48.4), (88., -80.)], 16, 2.2, .5)
def ve_nguon(X, Z):
    a = co_cn(X, Z, 85, 1.2) * .97; d = gan_d(X, Z, NGS); k = sm((3.0 - d) / 1.0)[..., None]; s = a.mean(-1, keepdims=True) / max(1., float(a.mean())); return a * (1 - k) + np.array((158., 148, 126)) * s * k      # bờ sỏi hai bên suối
doi(mt, _bo, o0(NG), YNG - 1, YNG, ve_nguon, 85)
MH['mat_duoi'] = mt
E0 = [tuple(p) for p in _e]; doan = lambda a, b: [(a, float(mep_nam(a)))] + [p for p in E0 if a < p[0] < b] + [(b, float(mep_nam(b)))]; DAO = lambda ds: ds[::-1]
mv = M(at); mh = M(at); NAM_T, NAM_G, NAM_L, NAM_D = doan(-76, -3.9), doan(3.9, 21.4), doan(27.2, 35.2), doan(35.2, 76)
for m, ds, y0, y1, sd in ((mv, NAM_T, YH - .05, 0, 21), (mv, NAM_G, YH - .05, 0, 22), (mh, doan(21., 27.6), YD, 0, 23), (mh, NAM_L, YD, -1.30, 24), (mh, NAM_D, YD, 0, 25)): vach(m, DAO(ds), y0, y1, sd, 1, 1.9 if m is mv else 2.6, 1. if m is mv else 1.12)
vach(mh, DAO(D_HEM), YD, YH, 26, 1, 2.5, 1.1, -2); [vach(mh, DAO(ds), YD, y, 27 + i, 1, 2.7, 1.2, -.2) for i, (ds, y) in enumerate(((N1, -2.4), (N2, -3.6), (N3, -1.2)))]; vach(mh, DAO(NG), YD, YNG, 31, 1, 2.7, 1.2, -.2)
chan_vach(mv, DAO(NAM_T), YH, 43, 26, (1., 2.4)); chan_vach(mv, DAO(NAM_G), YH, 44, 9, (1., 2.4)); MH['vach_nam'] = mv; MH['vach_hem'] = mh; print('tam giac vach', len(mv.v) // 3, len(mh.v) // 3)
_x0, _z0, _w, _d, _q = -110., -120., 220., 200., 5; g = np.random.default_rng(77); _n = [nd.gaussian_filter(g.standard_normal((int(_d * _q), int(_w * _q))), s) for s in (14, 4, 1.2)]; _n = [n / n.std() for n in _n]; t = np.array((138., 126, 88)) * (1 + .10 * np.round(_n[0] * 1.5) / 1.5 + .07 * np.round(_n[1] * 1.5) / 1.5 + .04 * _n[2])[..., None]
m = M(at2); ax, ay = at2.patch(YS(t)); hh, ww = t.shape[:2]; m.quad((_x0, YD, _z0 + _d), (_x0 + _w, YD, _z0 + _d), (_x0 + _w, YD, _z0), (_x0, YD, _z0), (ax + .5, ay + .5, ax + ww - .5, ay + hh - .5), (0, 1, 0)); MH['day_hem'] = m; moc('vach')
# bậc đá nam
m = M(at); thang_da(m, 6.2, -YH, ZS0 - ZS1, 0, 0, 0.)
for e in (-1, 1):
    a, b = sorted((e * 3.1, e * 3.9)); xien(m, a, b, .1, 0, -(ZS0 - ZS1), -YH, .62, GT1, DTN); c_ = e * 3.5
    for y, z in ((0, .22), (-YH, -(ZS0 - ZS1) - .1)): hop6(m, c_ - .58, c_ + .58, y - .3, y + 1.4, z + .58, z - .58, GT1, DTB); hop6(m, c_ - .70, c_ + .70, y + 1.4, y + 1.62, z + .70, z - .70, DTN); tien(m, [(.44, y + 1.62), (.34, y + 1.80), (.40, y + 2.0), (.22, y + 2.28), (0, y + 2.34)], DTN, 10, 60, c_, z)
doi_cho(m, 0, 0, YH, ZS0); MH['bac_nam'] = m

# ======================== suối, thác ========================
def dai_nuoc(m, ds, y, nua, v0=0.):                                                          # dải nước theo tim ds: UV = (lệch tim, dọc dòng) tính bằng đơn vị đất; COLOR.r = |lệch| / nửa rộng
    P = np.array(ds, float); t = np.gradient(P, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True); s = np.stack([-t[:, 1], t[:, 0]], 1); L = v0 + np.concatenate(([0], np.cumsum(np.hypot(*np.diff(P, axis=0).T)))); m.c = getattr(m, 'c', None) or []
    for i in range(len(P) - 1):
        for u0, u1 in ((-1, 0), (0, 1)):
            q = [(i, u0), (i, u1), (i + 1, u1), (i + 1, u0)]; nu = lambda a: nua[a] if isinstance(nua, list) else nua; X = [(P[a][0] + s[a][0] * nu(a) * u, y, P[a][1] + s[a][1] * nu(a) * u) for a, u in q]
            if np.cross(np.subtract(X[1], X[0]), np.subtract(X[2], X[0]))[1] < 0: q, X = q[::-1], X[::-1]
            for a in (0, 1, 2, 0, 2, 3): k_, u = q[a]; m.v.append(np.array(X[a])); m.t.append((u * nu(k_), L[k_])); m.n.append((0, 1, 0)); m.c.append((abs(u), 0))
    return L[-1]
m = M(_A1()); iz = [i for i, p in enumerate(SU) if p[1] <= float(mep_nam(p[0])) + .1]; SUC = [SU[i] for i in iz]; XT, ZT = SUC[-1]; DAI_SU = dai_nuoc(m, SUC, YN, [HW + .9 + 2.6 * math.exp(-((z - BAI[1]) / 5.) ** 2) for _, z in SUC]); MH['suoi'] = m; m = M(_A1()); dai_nuoc(m, RANHN, .045, .46); MH['ranh_nuoc'] = m
def thac(k, x0, z0, ds, n=12):                                                               # màn nước: ds = [(y, ra trước, nửa rộng)]; UV = (lệch tim, mét rơi)
    m = M(_A1()); m.c = []; L = np.concatenate(([0], np.cumsum([math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(ds, ds[1:])])))
    for i in range(len(ds) - 1):
        for j in range(n):
            q = [(i + 1, j), (i + 1, j + 1), (i, j + 1), (i, j)]; f = lambda a, b: (2 * b / n - 1); X = [(x0 + f(a, b) * ds[a][2], ds[a][0], z0 + ds[a][1] + .34 * (1 - f(a, b) ** 2)) for a, b in q]
            for a in (0, 1, 2, 0, 2, 3): r, b = q[a]; m.v.append(np.array(X[a])); m.t.append((f(r, b) * ds[0][2], L[r])); m.n.append((0, .5, .86)); m.c.append((abs(f(r, b)), 0))
    MH[k] = m
thac('thac', XT, ZT - .15, [(YN + .01, -.5, 2.5), (YN + .0, .9, 2.65), (YN - .16, 1.55, 2.75), (YN - .7, 2.2, 2.85), (YN - 1.8, 2.75, 2.95), (-5, 3.2, 3.1), (-9, 3.5, 3.3), (YD, 3.8, 3.5)]); m = M(_A1()); dai_nuoc(m, NGS, YNG + .05, 1.5); MH['suoi_nguon'] = m
thac('thac_nguon', 24., -45.6, [(YNG + .06, -1.3, 1.5), (YNG + .03, .05, 1.55), (YNG - .3, .5, 1.6), (YNG - 1.4, .85, 1.7), (6., 1.1, 1.85), (4.2, 1.25, 2.0), (2.72, 1.38, 2.2)])
thac('thac_nho', 24., -39.9, [(2.74, -4.4, 1.9), (2.72, -2.4, 1.35), (2.5, -.9, 1.0), (2.45, -.2, 1.05), (2.1, .15, 1.1), (1.2, .35, 1.25), (.2, .5, 1.45), (YN, .62, 1.7)], 6)
V_D = Vach(VTD, DINHD, 5); m = M(at); g = np.random.default_rng(14)                          # khe đá đầu nguồn: tảng to tựa vào gò, chừa khe cho nước
for x, z, r, h in ((21.2, -40.6, 1.9, 4.4), (26.9, -40.8, 2.0, 4.8), (24.1, -43.0, 2.7, 3.36), (20.4, -44.5, 1.7, 6.4), (27.8, -44.4, 1.8, 7.0), (19.2, -43.2, 1.2, 3.6), (29.2, -43.0, 1.2, 3.9), (18.4, -40.6, 1.6, 3.0), (29.8, -40.2, 1.7, 3.3), (20.9, -38.2, 1.0, 1.7), (27.4, -38.2, 1.1, 1.9), (17.0, -38.9, 1.0, 1.4), (31.8, -38.6, 1.1, 1.6), (24., -41.2, 1.1, 2.36)): V_D.cot(m, x, z, r, h, -.7 if abs(x - 24) < 4 else max(-.2, cao_d(x, z) - .5), False)
for x, z, r, h in ((21.5, -46.9, 1.3, 1.5), (26.6, -47.0, 1.4, 1.9), (21.0, -50.4, .8, .8), (25.6, -53.6, .7, .7), (20.4, -58.4, .9, .9), (26.4, -63.4, 1.0, 1.0)): V_D.cot(m, x, z, r, h + 1.5, YNG - 1.5, False)      # đá trên lưng núi, hai tảng kẹp miệng thác
MH['khe_da'] = m; m = M(at)
DASU = [(16.2, -14.6, .7), (18.9, -27.0, .8), (20.6, 7.6, .75), (22.4, 15.4, .85), (26.2, 18.0, .7), (28.9, 25.2, .95), (31.6, 27.4, .6), (17.2, -5.8, .5)]                       # đá nhô giữa dòng: nước sủi quanh
for x, z, r in DASU: V_D.cot(m, x, z, r, .75 + r * .55, -1.1, False)
for x, z, r, h in ((XT - 3.7, 30.6, 1.15, 2.3), (XT - 3.9, 32.0, 1.2, 1.4), (XT + 3.8, 30.7, 1.2, 2.5), (XT + 4.0, 32.2, 1.25, 1.5), (XT - 3.5, 28.6, .7, 1.5), (XT + 3.6, 28.8, .75, 1.6)): V_D.cot(m, x, z, r, h + .6, -1.2, False)
for x, z, r in ((14.4, -29.0, .5), (24.0, -26.0, .55), (13.2, -18.8, .45), (21.0, -14.4, .5), (15.0, 5.6, .5), (24.8, 6.0, .55), (18.0, 12.6, .45), (28.8, 13.4, .5), (22.6, 22.4, .5), (34.0, 21.6, .55), (14.0, -5.6, .4), (12.2, -7.4, .34), (13.9, -14.8, .4)): V_D.cot(m, x, z, r, r * 1.3, max(-.4, cao_d(x, z) - .15), False)
MH['da_suoi'] = m; moc('suoi')

# ======================== cầu đá phiến: ba phiến dài gác hai nhịp ========================
CX0, CX1 = 14.0, 24.2
def van_phien(w, d, seed):
    X, Z = np.meshgrid(np.arange(round(w / U)) * U, np.arange(round(d / U)) * U); moc_chung.rng = np.random.default_rng(seed); n0, n1 = on(9 if min(X.shape) > 60 else 4, 4, X.shape), on(2, 4, X.shape); n0, n1 = np.nan_to_num(n0), np.nan_to_num(n1); r = np.kron(np.random.default_rng(seed).random((X.shape[0] // 2 + 1, X.shape[1] // 2 + 1)), np.ones((2, 2)))[:X.shape[0], :X.shape[1]]
    a = np.array((198., 188, 164)) * (1 + .05 * np.round(n0 * 1.5) / 1.5 + .03 * np.round(n1))[..., None]; a[r < .02] *= .88; a[r > .985] *= 1.07; k = np.abs(n0 * .8 + n1 * .3 - .9) < .035; a[k] *= .74; e = np.minimum(np.minimum(X, w - X), np.minimum(Z, d - Z)); a[e < .10] *= 1.10; a[e < .04] *= .80; return YS(a)      # mặt đá xám sáng, mép mòn
m = M(at); PHD = lat2(DTB, 120, 14)
for i, z in enumerate((-2.2, .1, 2.4)):
    for x0, x1 in ((CX0, 19.15), (19.2, CX1)): hop6(m, x0, x1, -.42, .05, z + 1.12, z - 1.12, GT[i % 3], van_phien(x1 - x0, 2.24, 5 + i * 2 + int(x0 > 15)))
for z in (-3.32, 3.52): [hop6(m, x, x + 1.62, .05, .42 + .04 * (j % 2), z + .17, z - .17, DAX[(j + int(z > 0)) % 3], DTN) for j, x in enumerate(np.arange(CX0 + .1, CX1 - 1.6, 1.68))]
hop6(m, 18.5, 19.9, -1.4, -.40, 3.5, -3.3, GT1, DTB); hop6(m, CX0 - .1, CX0 + 1.0, -1.3, -.40, 3.4, -3.2, GT1, DTB); hop6(m, CX1 - 1.0, CX1 + .1, -1.3, -.40, 3.4, -3.2, GT1, DTB)
for e in (-1, 1): [tien(m, [(.34, .0), (.36, .3), (.30, .95), (.36, 1.02), (.22, 1.22), (0, 1.28)], DTN, 8, 60, x, .1 + e * 3.42) for x in (CX0 - .1, CX1 + .1)]
MH['cau_da'] = m
m = M(at)                                                                                    # hai phiến đá nhỏ bắc qua rãnh: trước nhà, trước chuồng
for i, x in enumerate((-32.9, -7.0)): z = float(np.interp(x, [p[0] for p in RANHN[::-1]], [p[1] for p in RANHN[::-1]])); [hop6(m, x - 1.45 + j * 1.46, x + j * 1.46 - .03, .02, .16, z + 1.15, z - 1.15, DAX[j], van_phien(1.44, 2.3, 21 + i * 2 + j)) for j in (0, 1)]
g = np.random.default_rng(31); P = np.array(RANHN); t_ = np.gradient(P, axis=0); t_ /= np.linalg.norm(t_, axis=1, keepdims=True); S = np.concatenate(([0], np.cumsum(np.hypot(*np.diff(P, axis=0).T))))      # đá kè hai bên rãnh nước
for e in (-1, 1):
    s = .6
    while s < S[-1] - .1:
        r = g.uniform(.42, .85); x, z, tx, tz = [float(np.interp(s + r / 2, S, v)) for v in (P[:, 0], P[:, 1], t_[:, 0], t_[:, 1])]; s += r + .03; x += -tz * e * .62; z += tx * e * .62
        if x > 14.6 or min(abs(x + 32.9), abs(x + 7.0)) < 1.75 or (-16.3 < x < -9.7): continue
        i0 = len(m.v); h = g.uniform(.12, .24); hop6(m, -r / 2, r / 2, -.05, h, g.uniform(.15, .22), -.18, DAXEP[int(g.integers(4))], DAXEP[int(g.integers(4))]); xoay_m(m, math.degrees(math.atan2(-tz, tx)) + g.uniform(-6, 6), x, z, i0)
MH['ke_ranh'] = m; m = M(at); NUOCM = phang((104, 168, 186))                                  # máng đá: rãnh chảy vào đầu này, tràn ra đầu kia
hop6(m, -3.2, 3.2, 0, .56, 1.25, .92, GT1, DAS2); hop6(m, -3.2, 3.2, 0, .56, -.92, -1.25, GT1, DAS2); [hop6(m, *sorted((e * 2.86, e * 3.2)), 0, .56, z0, z1, GT1, DAS2) for e in (-1, 1) for z0, z1 in ((.94, .40), (-.40, -.94))]; [hop6(m, *sorted((e * 2.86, e * 3.2)), 0, .30, .41, -.41, GT1, DTB) for e in (-1, 1)]; MH['mang_da'] = m
m = M(_A1()); dai_nuoc(m, [(2.9, 0), (0, 0), (-2.9, 0)], .40, .95); MH['nuoc_mang'] = m; moc('cau')

# ======================== ruộng kê bậc thang phía tây ========================
mr, mbr, mk = M(at2), M(at), M(at); nk = 0; RUONG = []
for i, (ds, y0, y) in enumerate((([(-78, -5.6), (-60, -5.2), (-49, -5.8), (-44.8, -8.0), (-43.6, -13), (-44.6, -18.6), (-43.6, -25), (-45.2, -32), (-47, -38)], 0, .85), ([(-78, -9.6), (-62, -9.4), (-53.4, -10.6), (-50, -14), (-50.6, -20), (-49.8, -26), (-51.6, -33), (-53, -38.6)], .85, 1.7), ([(-78, -14), (-64, -14.2), (-57.6, -16.4), (-56, -21), (-56.6, -27), (-58.4, -34), (-59, -39)], 1.7, 2.55),
                                 ([(-78, 24.8), (-62, 25.2), (-51, 24.4), (-46.2, 21.4), (-45.2, 16), (-46.4, 10.6), (-50, 7.8)], 0, .85), ([(-78, 21), (-64, 21.2), (-55.4, 20), (-52.2, 16), (-53.4, 11.4), (-57, 9.4)], .85, 1.7))):
    ks = ke_bo(ds, 20 + i, 1.35, .13); bo_da_xep(mbr, ks, y0, y, 50 + i); P = ks + [(-78., ds[-1][1])]; RUONG.append(P)
    def fr(X, Z, P=P, s=60 + i): a = co_dat(X, Z, s, .5); r = ruong_dat(X, Z, s + 3); q = che(P, X[0, 0] - U / 2, Z[0, 0] - U / 2, X.shape[1], X.shape[0]); k = q > .5 + .16 * on(2, 4, X.shape); a[k] = r[k]; return a
    doi(mr, _bo, o0(P), y - 1, y, fr, 60 + i)
def ruong2(P, y, trong_=None, seed=1):                                                       # chỉ trồng phần chưa bị bậc trên đè
    g = np.random.default_rng(seed); n = 0
    for r, z in enumerate(np.arange(min(p[1] for p in P) + .5, max(p[1] for p in P), .92)):
        for x in np.arange(-76 + (r % 2) * .55, max(p[0] for p in P), 1.1):
            x_, z_ = x + g.uniform(-.2, .2), z + g.uniform(-.14, .14)
            if x_ < -73 or not trong(P, x_, z_) or cach(P, x_, z_) < .62 or (trong_ and (trong(trong_, x_, z_) or cach(trong_, x_, z_) < .7)): continue
            im = KE_[g.integers(len(KE_))]; w, h = im.width * U / 2, im.height * U * DOC; i0 = len(mk.v); ax, ay = mk.at.patch(im); _quad_dinh(mk, [(x_ - w, y - .04, z_), (x_ + w, y - .04, z_), (x_ + w, y + h, z_ - .16), (x_ - w, y + h, z_ - .16)], [(ax + .02, ay + im.height - .02), (ax + im.width - .02, ay + im.height - .02), (ax + im.width - .02, ay + .02), (ax + .02, ay + .02)], [(0, .75, .66)] * 4); vai_rung(mk, i0, lambda p: .7 * max(0, p[1] - y) / h, 0); n += 1
    return n
for i, y, t in ((0, .85, 1), (1, 1.7, 2), (2, 2.55, None), (3, .85, 4), (4, 1.7, None)): nk += ruong2(RUONG[i], y, RUONG[t] if t else None, 90 + i)
MH.update(mat_ruong=mr, bo_ruong=mbr, ruong_ke=mk); print('khom ke', nk); moc('ruong')

# ======================== tường đá xếp hai mặt, chuồng bò ========================
def tuong_xep(m, ds, h, seed, day=.36, y=0.):                                                # tường đá khô: hai mặt đá xếp, hàng đá mũ gồ ghề
    g = np.random.default_rng(seed); n = len(ds); N = []
    for i in range(n): (a, b), (c, d) = ds[max(0, i - 1)], ds[min(n - 1, i + 1)]; L = math.hypot(c - a, d - b); N.append((-(d - b) / L, (c - a) / L))
    u = 0
    for i in range(n - 1):
        (a, b), (c, d) = ds[i], ds[i + 1]; L = math.hypot(c - a, d - b); w = L / U; u = u if u + w + 1 < 400 else 0; T = GBO[int(g.integers(2))].crop((round(u), 0, round(u + w), min(26, max(3, round(h * .839 / U))))); u += w; na, nb = N[i], N[i + 1]
        for s in (1, -1):
            p, q = ((a, b, na), (c, d, nb)) if s > 0 else ((c, d, nb), (a, b, na)); f = lambda p, y_, o: (p[0] + p[2][0] * s * o, y + y_, p[1] + p[2][1] * s * o); _qa(m, T, f(p, -.04, day * 1.12), f(q, -.04, day * 1.12), f(q, h, day * .86), f(p, h, day * .86), (na[0] * s, .15, na[1] * s))
        tx, tz = (c - a) / L, (d - b) / L; goc_ = math.degrees(math.atan2(-tz, tx)); t = 0.
        while t < L - .12:
            r = min(L - t, g.uniform(.5, 1.05)); i0 = len(m.v); hop6(m, -r / 2 + .02, r / 2 - .02, h - .10, h + g.uniform(.10, .28), day * g.uniform(.9, 1.08), -day * g.uniform(.9, 1.08), DAXEP[int(g.integers(4))], DAXEP[int(g.integers(4))]); xoay_m(m, goc_ + g.uniform(-4, 4), a + tx * (t + r / 2), b + tz * (t + r / 2), i0); doi_cho(m, i0, 0, y); t += r
        for e, (px_, pz_) in (((-1, (a, b)),) if i == 0 else ()) + (((1, (c, d)),) if i == n - 2 else ()): i0 = len(m.v); hop6(m, -.34, .34, -.02, h + .34, day * 1.25, -day * 1.25, GT1, DAXEP[1]); xoay_m(m, goc_, px_, pz_, i0); doi_cho(m, i0, 0, y)
TN_T = ke_bo([(-43.6, 27.2), (-34, 27.8), (-22, 28.6), (-10, 27.4), (-4.6, 27.6)], 5, 1.7, .22); TN_D = ke_bo([(4.6, 27.6), (12, 28.4), (20, 28.6), (26.4, 27.4)], 6, 1.7, .22); m = M(at); tuong_xep(m, TN_T, .80, 71); tuong_xep(m, TN_D, .80, 72); MH['tuong_nam'] = m
CW, CZ0, CZ1 = 9.5, -5.4, 5.6; m = M(at); [tuong_xep(m, ke_bo(ds, 40 + i, 1.7, .10), 1.05, 73 + i, .40) for i, ds in enumerate(([(-CW, CZ1), (-CW, CZ0)], [(-CW, CZ0), (CW, CZ0)], [(CW, CZ0), (CW, CZ1)], [(-CW, CZ1), (-2.6, CZ1)], [(2.6, CZ1), (CW, CZ1)]))]
GRAO, GRAOT = toi(GN, (1.25, 1.18, 1.10)), toi(GN, (1.5, 1.42, 1.3))
def rao(m, ds, h=2.1, y0=.9):                                                                # cọc gỗ và hai thanh ngang gác trên tường đá cho bò khỏi nhảy
    for i, (x, z) in enumerate(ds): hop6(m, x - .13, x + .13, .2, h + .1 * (i % 2), z + .13, z - .13, GRAO, GRAOT)
    for a, b in zip(ds, ds[1:]): [thanh(m, (a[0], y, a[1]), (b[0], y + d_, b[1]), .13, .16, GRAO) for y, d_ in ((h - .24, .05), (h - .72, -.05))]
lx = lambda a, b, z, n: [(a + (b - a) * i / n, z) for i in range(n + 1)]; lz = lambda x, a, b, n: [(x, a + (b - a) * i / n) for i in range(n + 1)]; rao(m, lx(-CW, CW, CZ0, 6)); rao(m, lz(-CW, CZ0, CZ1, 4)); rao(m, lz(CW, CZ0, CZ1, 4)); rao(m, lx(-CW, -2.9, CZ1, 2)); rao(m, lx(2.9, CW, CZ1, 2))
for y in (.45, 1.0, 1.55): thanh(m, (-2.7, y, CZ1 + .1), (2.7, y, CZ1 + .1), .12, .20, GRAO)      # thanh chắn cửa chuồng
thanh(m, (-2.5, .4, CZ1 + .2), (2.5, 1.6, CZ1 + .2), .10, .16, GRAO)
ROMV = Image.open(AID + 'rom.png').convert('RGBA'); _r = np.array(ROMV).astype(float); _r[..., :3] = np.array((74., 50, 26)) + _r[..., :3] * np.array((.80, .86, .92)) * .86; _r[..., :3] *= np.array((1.02, 1.02, .90)); ROMV = Image.fromarray(_r.clip(0, 255).astype(np.uint8)); ROM2 = lat2(ROMV, 384, 256); ROMM = toi(ROMV.crop((0, 2, 192, 16)), (1.10, 1.08, 1.0)); ROMD = phang((96, 66, 38))
def mai_rom(m, x0, x1, zc, yn, zt, yt, zs, ys, day=.34):                                     # mái rơm hai dốc: nóc ở zc cao yn, mép trước (zt, yt), mép sau (zs, ys); rơm dày, mép cắt lộ cọng, nóc bó cuộn
    w = (x1 - x0) / U; g = np.random.default_rng(3); n = max(3, round((x1 - x0) / 1.1)); X = np.linspace(x0, x1, n + 1); vo = [0.] + list(g.uniform(-.10, .06, n - 1)) + [0.]
    for (z, y), s in (((zt, yt), 1), ((zs, ys), -1)):
        L = math.hypot(z - zc, yn - y); no = np.array((0, abs(z - zc), s * (yn - y))) / L; T = lat2(ROM2, w, L * (.90 if s > 0 else .6) / U)
        for i in range(n):
            a, b = (i, i + 1) if s > 0 else (i + 1, i); ya, yb = y + vo[a], y + vo[b]; c0, c1 = round(i * T.width / n), round((i + 1) * T.width / n); Ti = T.crop((c0, 0, c1, T.height))
            _qa(m, Ti, (X[a], ya, z), (X[b], yb, z), (X[b], yn, zc), (X[a], yn, zc), tuple(no)); _qa(m, lat2(ROMM, (X[1] - X[0]) / U, day * .839 / U), (X[a], ya - day, z - s * .12), (X[b], yb - day, z - s * .12), (X[b], yb, z), (X[a], ya, z), (0, -.1, s)); _qa(m, ROMD, (X[b], yb - day, z - s * .12), (X[a], ya - day, z - s * .12), (X[a], yn - day, zc), (X[b], yn - day, zc), (0, -1, 0))
    for e, x in ((-1, x0), (1, x1)):                                                        # đầu hồi: bề dày lớp rơm
        for (z, y), s in (((zt, yt), 1), ((zs, ys), -1)): q = [(x, y - day, z - s * .12), (x, yn - day, zc), (x, yn, zc), (x, y, z)]; q = q if (s > 0) == (e > 0) else [q[1], q[0], q[3], q[2]]; _qa(m, lat2(ROMM, math.hypot(z - zc, yn - y) / U, 9), *q, (e, 0, 0))
    k = round((x1 - x0) / .9)
    for i in range(k): xa = x0 - .1 + (x1 - x0 + .2) * i / k; xb = x0 - .1 + (x1 - x0 + .2) * (i + 1) / k; h = .30 + .05 * (i % 2); hop6(m, xa + .01, xb - .01, yn - .16, yn + h, zc + .34, zc - .34, lat2(ROMM, 30, 10), toi(ROMM, (1.08, 1.08, 1.04)))
    for z_ in (.42, -.42): thanh(m, (x0 - .1, yn + .12, zc + z_), (x1 + .1, yn + .12, zc + z_), .10, .10, GN)
m2 = M(at); mai_rom(m2, -CW + .3, -.6, CZ0 + 1.9, 3.6, CZ0 + 4.5, 2.5, CZ0 - .4, 2.7, .26); MH['mai_chuong'] = m2; [hop6(m, x - .14, x + .14, 0, 2.6 if z > CZ0 + 3 else 2.9, z + .14, z - .14, GN) for x in (-CW + .9, -5.1, -1.2) for z in (CZ0 + .5, CZ0 + 4.0)]; thanh(m, (-CW + .5, 2.36, CZ0 + 4.0), (-.8, 2.36, CZ0 + 4.0), .16, .2, GNN)
hop6(m, 3.6, 7.6, .32, .82, CZ0 + 1.9, CZ0 + .9, GNN, GNS); hop6(m, 3.75, 7.45, .70, .96, CZ0 + 1.75, CZ0 + 1.05, lat2(ROMM, 90, 8), lat2(ROMV, 90, 18)); [hop6(m, x - .1, x + .1, 0, .4, z + .1, z - .1, GN) for x in (3.9, 7.3) for z in (CZ0 + 1.1, CZ0 + 1.7)]; MH['chuong'] = m      # máng rơm
m = M(at); tien(m, [(2.05, 0), (2.35, .5), (2.40, 1.3), (2.15, 2.4), (1.55, 3.5), (.75, 4.35), (.22, 4.75)], lat2(ROMV, 400, 150), 18, 360); tien(m, [(.10, 4.6), (.08, 5.7), (0, 5.72)], GN, 6, 30); [tien(m, [(r + .02, y - .05), (r + .06, y), (r + .02, y + .05)], CHAO, 18, 200) for r, y in ((2.36, 1.75), (1.72, 3.2))]
for i in range(9): a = i * 40 + 12; i0 = len(m.v); hop6(m, -.45, .45, 0, .26, .3, -.3, ROMM, toi(ROMM, (1.05, 1.05, 1.))); xoay_m(m, a + 14, 2.35 * math.sin(math.radians(a)), 2.35 * math.cos(math.radians(a)), i0)
MH['dong_rom'] = m; moc('chuong')

# ======================== nhà đá mái rơm ========================
CG, KV = aT_('cua_thap') if False else None, phang((255, 214, 130)); m = M(at); W2, D2, HT_ = 5.8, 3.5, 3.1
hop6(m, -W2 - .3, W2 + .3, 0, .30, D2 + .3, -D2 - .3, GT1, DTN); hop6(m, -W2, W2, .28, HT_, D2, -D2, VT); g = np.random.default_rng(8)
for e in (-1, 1):                                                                           # góc nhà xếp đá tảng so le; đầu hồi tam giác
    for j in range(5): a = .62 if j % 2 else .44; hop6(m, *sorted((e * (W2 + .06), e * (W2 - a))), .28 + j * .56, .28 + j * .56 + .54, D2 + .07, D2 - .5, DAX[j % 3], DTN)
    q = [(e * W2, HT_ - .02, D2), (e * W2, HT_ - .02, -D2), (e * W2, 6.0, 0), (e * W2, 6.0, .01)]; q = q if e > 0 else [q[1], q[0], q[3], q[2]]; ax, ay = at.patch(VT); _quad_dinh(m, q, [(ax + 4, ay + 100), (ax + 166, ay + 100), (ax + 85, ay + 40), (ax + 85.2, ay + 40)], [(e, 0, 0)] * 4)
hop6(m, -1.05, 1.05, .28, 2.72, D2 + .10, D2 - .1, GNT); hop6(m, -.88, .88, .32, 2.52, D2 + .13, D2, GN)                                              # cửa gỗ ghép ván
for i in range(1, 5): hop6(m, -.88 + i * .352 - .02, -.88 + i * .352 + .02, .34, 2.5, D2 + .145, D2, GNT)
for y in (.8, 1.95): hop6(m, -.88, .88, y, y + .16, D2 + .17, D2, GNT)
tien(m, [(.05, 1.36), (.09, 1.42), (.05, 1.48)], DTN, 6, 10, .62, D2 + .2); hop6(m, -1.5, 1.5, 2.70, 3.02, D2 + .22, D2 - .1, DAX[1], DTN); hop6(m, -1.5, 1.5, 0, .16, D2 + 1.05, D2 + .3, DAX[0], DTN)
for x in (-3.6, 3.4):                                                                       # cửa sổ song gỗ, có đèn trong nhà
    hop6(m, x - .82, x + .82, 1.18, 2.44, D2 + .08, D2 - .1, GNT); hop6(m, x - .66, x + .66, 1.32, 2.30, D2 + .10, D2, KV); [hop6(m, x - .66 + i * .33 - .03, x - .66 + i * .33 + .03, 1.32, 2.30, D2 + .14, D2, GN) for i in range(1, 4)]; hop6(m, x - .66, x + .66, 1.78, 1.85, D2 + .14, D2, GN); hop6(m, x - .95, x + .95, 1.02, 1.18, D2 + .26, D2 - .1, DAX[2], DTN)
hop6(m, 2.2, 3.5, 4.0, 6.9, -.9, -2.0, VT); hop6(m, 2.05, 3.65, 6.85, 7.10, -.75, -2.15, DTN); hop6(m, 2.45, 3.25, 7.08, 7.14, -1.1, -1.8, phang((40, 32, 32)))      # ống khói
# hiên đông: chỗ vắt sữa, để đồ
for z in (D2 - .3, -.6): hop6(m, 9.0, 9.26, 0, 2.5, z + .13, z - .13, GN)
thanh(m, (W2, 2.52, D2 - .3), (9.3, 2.40, D2 - .3), .16, .18, GNN); thanh(m, (9.13, 2.42, D2 + .1), (9.13, 2.42, -1.0), .16, .18, GNN)
hop6(m, 6.5, 7.6, 0, .72, 2.0, 1.2, GNN, GNS); hop6(m, 6.62, 7.48, .70, .76, 1.9, 1.3, GNT); hop6(m, 7.9, 8.7, 0, .56, 1.3, .6, GNN, GNS)
for x, z, r in ((6.9, 2.8, .30), (7.7, 2.6, .26)): tien(m, [(r * .8, 0), (r, .55), (r * 1.05, .58), (r * .92, .58), (r * .9, .46), (0, .46)], GN, 10, 60, x, z); dia(m, r * .88, .48, TO, 10, x, z); tien(m, [(r * .93, .16), (r * .96, .22)], GNT, 10, 60, x, z)      # xô sữa
MH['nha_rom'] = m; m = M(at); mai_rom(m, -W2 - .9, W2 + .9, 0, 6.5, D2 + 1.15, 2.95, -D2 - 1.0, 3.05, .38); ROMH = lat2(ROM2, 86, 104)
_qa(m, ROMH, (W2 + .5, 2.42, D2 + .3), (9.7, 2.30, D2 + .3), (9.7, 3.12, -1.3), (W2 + .5, 3.24, -1.3), (0, .97, .2)); _qa(m, lat2(ROMM, 86, 6), (W2 + .5, 2.18, D2 + .22), (9.7, 2.06, D2 + .22), (9.7, 2.30, D2 + .3), (W2 + .5, 2.42, D2 + .3), (0, 0, 1)); _qa(m, lat2(ROMM, 110, 6), (9.7, 2.06, D2 + .22), (9.7, 2.88, -1.3), (9.7, 3.12, -1.3), (9.7, 2.30, D2 + .3), (1, 0, 0)); MH['nha_rom_mai'] = m; moc('nha')

# ======================== khúc gỗ ngồi xem, bờ sào lùa bò, bó cỏ ========================
VONGG = np.zeros((28, 28, 3)); _y, _x = np.mgrid[0:28, 0:28]; _rr = np.hypot(_x - 13.5, _y - 13.5); VONGG = YS(np.array((222., 176, 112)) * np.where(_rr % 3.4 < 1.1, .80, 1.)[..., None] * np.where(_rr > 11.6, .55, 1.)[..., None])
def khuc_go(k, L, r):
    m = M(at); tien(m, [(r, 0), (r * 1.04, L * .3), (r * .97, L * .7), (r, L)], lat2(GN, 90, round(L / U)), 10, 86); ax, ay = at.patch(VONGG)
    for y, s in ((L, 1), (0, -1)):
        q = [(math.sin(2 * math.pi * i / 10) * s, math.cos(2 * math.pi * i / 10)) for i in range(10)]
        for i in range(1, 9, 2): t = [q[0], q[i], q[i + 1], q[(i + 2) % 10]]; _quad_dinh(m, [(p[0] * r, y, p[1] * r) for p in t], [(ax + 14 + p[0] * 13, ay + 14 + p[1] * 13) for p in t], [(0, s, 0)] * 4)
    m.v = [np.array((p[1] - L / 2, r * .92 - p[0], p[2])) for p in m.v]; m.n = [(n[1], -n[0], n[2]) for n in m.n]
    for e in (-1, 1): hop6(m, e * L * .3 - .14, e * L * .3 + .14, 0, r * .5, r + .18, -r - .18, DAX[1], DTN)
    MH[k] = m
khuc_go('khuc_go', 3.4, .40); khuc_go('khuc_go_n', 2.7, .36)
m = M(at); tien(m, [(.34, 0), (.56, .22), (.62, .60), (.50, .96), (.34, 1.08), (.40, 1.16), (.36, 1.20)], phang((160, 106, 68)), 18, 110); tien(m, [(.44, 1.18), (.46, 1.26), (0, 1.28)], GNS, 14, 60); hop6(m, -.24, .24, 1.26, 1.44, .18, -.16, DAX[1], DTN); MH['chum'] = m      # chum nước chặn nắp bằng đá
m = M(at); [thanh(m, (x, .02, .3), (x + .5, 3.0, -.35), .09, .09, GN) for x in (-.5, -.2, .15)]; hop6(m, -.9, .9, 0, .14, .2, -.6, DAX[0], DTN); MH['bo_sao'] = m

# ======================== cây, bụi, cỏ, đá ========================
lay_ma('tho_cao_nguyen_do.py', "TG1 = aC_('thong_gio')", "moc('cay co')"); khoi('cay_hong_n', ImageOps.mirror(aT_('cay_hong2')), 26, 5, .84, .34); moc('cay co')
