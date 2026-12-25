# Phần giữa của tools/tho_thach_son.py (chạy từ tệp đó): nhà chính, nhà hang, tảng đá bổ đôi, đồ sân, cây.
# ======================== nhà chính ========================
LN, LC, NX1, ZN0, ZN1, ZC_, ZSL = HT + 1.0, 4.9, 9.4, -18.8, -29.4, -19.5, -21.4; YL = LN + LC; GS2 = gach(460, 26, (170, 156, 130), 13, 34, 11)
m = M(at2); mat_ngang(m, -NX1, NX1, ZN0, ZN1 + 5, LN, lambda X, Z: np.where((Z > ZN0 - .5)[..., None] | (np.abs(X) > NX1 - .5)[..., None], lat_vuong(X, Z, (200., 186, 156), 1.3, 21), lat_vuong(X, Z, (190., 174, 144), 1.15, 31, .05, .80)) * (1 - .30 * np.exp(-np.clip(Z - ZSL, 0, 9) / .8))[..., None]); MH['san_nha'] = m
m = M(at); hop6(m, -NX1, NX1, HT - .3, LN - .02, ZN0, ZN1, GS2, DTB); hop6(m, -NX1 - .12, NX1 + .12, HT - .1, HT + .24, ZN0 + .18, ZN1, DTT, DTB); hop6(m, -NX1 - .08, NX1 + .08, LN - .18, LN + .02, ZN0 + .12, ZN0 - .3, DTN)
for e in (-1, 1): hop6(m, *sorted((e * (NX1 - .3), e * (NX1 + .08))), LN - .18, LN + .02, ZN0 + .12, ZN1, DTN)
i0 = len(m.v); thang(m, 5.6, 1.0, 2.2, HT, -16.6, 0)
for e in (-1, 1):
    a, b = sorted((e * 2.8, e * 3.34)); j0 = len(m.v); xien(m, a, b, .05, 0, -2.2, 1.0, .34, GS2, DTN); hop6(m, a - .05, b + .05, 0, .78, .34, -.32, DTB, DTN); m.v[j0:] = [np.asarray(p) + np.array((0, HT, -16.6)) for p in m.v[j0:]]
    for x0, x1 in ((3.5, NX1 - .1),):                                                      # lan can đá thấp mép hiên
        X = np.linspace(x0, x1, 4)
        for x in X: hop6(m, e * x - .17, e * x + .17, LN, LN + .92, ZN0 - .04, ZN0 - .38, DTB, DTN); hop6(m, e * x - .23, e * x + .23, LN + .92, LN + 1.04, ZN0 + .02, ZN0 - .44, DTN)
        for p, q_ in zip(X, X[1:]): u0, u1 = sorted((e * (p + .17), e * (q_ - .17))); hop6(m, u0, u1, LN + .60, LN + .76, ZN0 - .12, ZN0 - .30, DTN); hop6(m, u0, u1, LN + .10, LN + .44, ZN0 - .14, ZN0 - .28, GS2, DTB)
MN_ = toi(aS('mat_nha'), (1.32, 1.26, 1.2)); CUA_, SO_ = MN_.crop((5, 21, 93, 96)), MN_.crop((113, 21, 157, 96)); COTN = [-8.6, -5.6, -2.5, 2.5, 5.6, 8.6]
hop6(m, -8.9, 8.9, LN, YL + .3, ZSL, ZSL - .3, GNS, GNT)
def o_mat(im, x, tl, z):                                                                    # một ô cửa: ảnh phẳng lùi sau khung gỗ nổi
    w, h = im.width * U * tl / 2, im.height * U * DOC * tl; _qa(m, im, (x - w, LN, z), (x + w, LN, z), (x + w, LN + h, z), (x - w, LN + h, z), (0, 0, 1))
    for e in (-1, 1): hop6(m, *sorted((x + e * w, x + e * (w + .2))), LN, LN + h + .18, z + .16, ZSL, GN, GNT)
    hop6(m, x - w - .2, x + w + .2, LN + h, LN + h + .22, z + .18, ZSL, GNN, GNT); return h
o_mat(CUA_, 0, 1.12, ZSL + .05)
for e in (-1, 1): o_mat(SO_ if e < 0 else ImageOps.mirror(SO_), e * 4.05, 1.12, ZSL + .05); o_mat(ImageOps.mirror(SO_) if e < 0 else SO_, e * 7.1, 1.12, ZSL + .05)
for e in (-1, 1): hop6(m, *sorted((e * 8.62, e * 8.92)), LN, YL + .3, ZSL + .02, ZN1 + .5, GNS, GNT); hop6(m, *sorted((e * 8.6, e * 8.98)), LN, LN + .9, ZSL + .06, ZN1 + .5, GS2, DTB)
for x in COTN: cot_dien(m, x, ZC_, LN, YL, .28); hop6(m, x - .16, x + .16, LN, YL, ZSL + .22, ZSL, GN)
hop6(m, -9.0, 9.0, YL - .50, YL - .06, ZC_ + .2, ZC_ - .2, GNN); hop6(m, -9.3, 9.3, YL - .06, YL + .36, ZC_ + .3, ZC_ - .3, GNT)
for x in COTN: hop6(m, x - .2, x + .2, YL - .1, YL + .34, ZC_ - .3, ZSL, GNT); [thanh(m, (x, YL - 1.15, ZC_), (x + e * .75, YL - .48, ZC_), .14, .16, GN) for e in (-1, 1) if abs(x + e * .75) < 8.8]
for x in np.linspace(-9.0, 9.0, 15): hop6(m, x - .13, x + .13, YL, YL + .32, ZC_ + 1.0, ZC_ + .26, GN)
hop6(m, -1.55, 1.55, YL - 1.62, YL - .50, ZC_ + .36, ZC_ + .20, GNT); hop6(m, -1.40, 1.40, YL - 1.49, YL - .63, ZC_ + .42, ZC_ + .34, GNS); _h = HNUI.resize((22, 22), Image.LANCZOS); _a = np.array(_h); _a[..., 3] = np.where(_a[..., 3] > 128, 255, 0); dun_khoi(m, Image.fromarray(_a), .08, 0, YL - 1.60, ZC_ + .50, .95)      # biển gỗ khắc huy hiệu núi và răng thành
for x in (-4.05, 4.05): den_treo(m, x, YL - .52, ZC_ + .05, .46, .10, .05, DEN)
MH['nha_chinh'] = m; m = M(at); YM = mai_lon(m, -10.8, 10.8, -24.4, 6.2, YL + .62, 4.0, (3.0, 3.0), 1.15, kt=1.3); print('noc nha', YM); MH['mai_nha'] = m; moc('nha chinh')

# ======================== nhà hang: vòm đá nổi, mặt nhà lùi sâu ========================
_m = aS_('mat_hang'); w, h = _m.size; v, u = np.mgrid[0:h, 0:w]; TRG = np.where(v < 82, ((u - 90) / 65.) ** 2 + ((v - 82) / 64.) ** 2 < 1, np.abs(u - 90) < 65); _a = np.array(_m); vong = _a.copy(); vong[TRG] = 0; vong[~nd.binary_erosion(np.pad(_a[..., 3] > 128, ((0, 1), (0, 0)), 'edge'), iterations=1)[:-1]] = 0; ruot = _a.astype(float); ruot[~nd.binary_dilation(TRG, iterations=2)] = 0
_x = np.abs(ruot[..., 0] - ruot[..., 2]) < 26; ruot[_x, :3] = ruot[_x, :3] * np.array((1.16, 1.03, .80)); vong = vong.astype(float); _x = np.abs(vong[..., 0] - vong[..., 2]) < 26; vong[_x, :3] = vong[_x, :3] * np.array((1.12, 1.02, .82)); vong[..., :3] *= 1.08; k_ = [nho_(Image.fromarray(i.clip(0, 255).astype(np.uint8)), .66) for i in (vong, ruot)]; KH = 1.      # đá xám ngả vàng cho hợp vùng Thổ
m = M(at); dun_khoi(m, k_[0], 1.6, 0, 0, 0, KH); dun_khoi(m, k_[1], .12, 0, 0, -.55, KH); hop6(m, -1.05, 1.05, 0, .12, .16, -.55, DTB, DTN); MH['nha_hang'] = m

# ======================== tảng đá bổ đôi ========================
_a = np.array(aS('da_doi2')).astype(float); _a[..., :3] = (_a[..., :3] * np.array((1.10, 1.02, .92)) + 6).clip(0, 255)
def nua_da(m, cot0, cot1, x0, z0, tl, ho, ti=1.18):
    """nửa tảng đá: mỗi cột ảnh dựng thành một cung bầu dục có bề dày thật, vân đá chiếu theo hướng máy quay; ho = phía mặt bổ"""
    b = _a[:, cot0:cot1].copy(); mk_ = b[..., 3] > 128; ix = nd.distance_transform_edt(~mk_, return_distances=False, return_indices=True); b = b[ix[0], ix[1]]; b[..., 3] = 255; tex = Image.fromarray(b.clip(0, 255).astype(np.uint8)); W = cot1 - cot0; cs = [c for c in range(W) if mk_[:, c].sum() > 6]; cs = sorted(set(cs[::4] + [cs[-1]])); B0 = max(np.flatnonzero(mk_[:, c]).max() for c in cs)
    q = .839 * ti; K_ = .545 + math.hypot(q, .545); tm = math.pi - math.atan2(q, .545); TH = list(np.linspace(0, tm, 13)) + [tm + (math.pi - tm) * f for f in (.4, .8, 1.)]; P = np.zeros((len(TH), len(cs), 3)); uv = np.zeros((len(TH), len(cs), 2)); lui = []
    amax = max((np.flatnonzero(mk_[:, c]).max() - np.flatnonzero(mk_[:, c]).min()) * U * tl / K_ for c in cs)
    for j, c in enumerate(cs):
        r = np.flatnonzero(mk_[:, c]); T, B = r.min(), r.max(); a = (B - T + 1) * U * tl / K_; up = (B0 - B) * U * tl; dz = min(amax - a, up / .545); y0 = (up - dz * .545) / .839
        for i, t in enumerate(TH): s = .839 * ti * a * math.sin(min(t, tm)) + .545 * a * (1 - math.cos(min(t, tm))); P[i, j] = (x0 + c * U * tl, y0 * (1 if t <= tm else 1 - (t - tm) / (math.pi - tm)) + ti * a * math.sin(t), z0 - dz - a + a * math.cos(t)); uv[i, j] = (min(W - 1.2, max(1.2, c + .5)), min(b.shape[0] - 1, max(1, B + .5 - s / (U * tl))))
    luoi(m, P, tex, uv); e = P[:, -1]; t = phang((112, 104, 94))
    for p, q_ in zip(e[:-1], e[1:]) if ho > 0 else ():                                      # mặt bổ phẳng
        Q = [(p[0], 0, p[2]), (p[0], 0, q_[2]), tuple(q_), tuple(p)]; Q = Q if ho > 0 else [Q[1], Q[0], Q[3], Q[2]]; _qa(m, lat2(t, max(2, abs(p[2] - q_[2]) / U), max(2, max(p[1], q_[1]) / U)), *Q, (ho, 0, 0))
    return P
TLD = 1.05; m = M(at); PD = nua_da(m, 12, 154, 0, 0, TLD, 1); PP = nua_da(m, 153, 226, 141 * U * TLD + .10, -.10, TLD, -1); print('da', [round(float(v), 2) for q in (PD, PP) for v in (q[..., 0].min(), q[..., 0].max(), q[..., 1].max(), q[..., 2].min())])
KHIA = Image.new('RGBA', (13, 7)); _d = ImageDraw.Draw(KHIA); _d.polygon([(0, 2), (6, 0), (12, 2), (6, 4)], fill=(44, 34, 32, 255)); _d.line([(1, 3), (6, 5), (11, 3)], fill=(92, 78, 66, 255)); _d.line([(2, 4), (6, 6), (10, 4)], fill=(196, 180, 148, 255))      # vết rìu: khía tối, môi đá sáng
g = np.random.default_rng(15); DAT_ = []
for _ in range(400):                                                                        # mỗi ngày một nhát: vết bổ rải khắp nửa trái, không chồng nhau
    i, j = int(g.integers(2, 9)), int(g.integers(4, PD.shape[1] - 4)); p = PD[i, j]; a, b = PD[i, j + 1] - PD[i, j - 1], PD[i + 1, j] - PD[i - 1, j]; n = np.cross(a, b); n /= np.linalg.norm(n) + 1e-9
    if n[2] < .1 or len(DAT_) >= 30 or any(np.linalg.norm(p - q) < .70 for q in DAT_): continue
    DAT_.append(p); t = math.radians(g.uniform(-52, -22) if g.random() < .7 else g.uniform(20, 50)); a /= np.linalg.norm(a); b = np.cross(n, a); u1, v1 = math.cos(t) * a + math.sin(t) * b, -math.sin(t) * a + math.cos(t) * b; k = g.uniform(.75, 1.05); u1, v1, o_ = u1 * .23 * k, v1 * .105 * k, p + n * .035; _qa(m, KHIA, o_ - u1 - v1, o_ + u1 - v1, o_ + u1 + v1, o_ - u1 + v1, tuple(n))
print('vet riu', len(DAT_)); MH['da_bo_doi'] = m
DVUN, DVUN2 = phang((142, 124, 100)), phang((176, 158, 128)); m = M(at); g = np.random.default_rng(6)
for i in range(9): x, z, s = g.uniform(-3.6, 1.2), g.uniform(-.5, 1.0), g.uniform(.07, .18); i0 = len(m.v); hop6(m, -s, s, 0, s * .62, s * .7, -s * .7, DVUN, DVUN2); xoay_m(m, g.uniform(0, 90), x, z, i0)
MH['da_vun'] = m; moc('da')

# ======================== đồ trong sân ========================
cot_co('co_riu', CO_RIU, 5.6, .46); den_doi('den_doi')
_t = aT('riu'); lb, _ = nd.label(np.array(_t)[..., 3] > 0); o = sorted(nd.find_objects(lb), key=lambda q: q[1].start)[0]; RIU = _t.crop((o[1].start, o[0].start, o[1].stop, o[0].stop)); m = M(at)      # giá rìu hai lưỡi: bốn cây dựng nghiêng
for e in (-1, 1): hop6(m, e * 2.35 - .13, e * 2.35 + .13, 0, 2.15, .13, -.13, GN); hop6(m, e * 2.35 - .15, e * 2.35 + .15, 0, .16, .72, -.72, GNT); hop6(m, e * 2.35 - .18, e * 2.35 + .18, 2.15, 2.3, .18, -.18, GNT)
for y in (.60, 1.52): hop6(m, -2.45, 2.45, y, y + .15, .08, -.08, GNN)
hop6(m, -2.3, 2.3, .10, .22, .66, .14, GNN, GNS)
for i in range(4): i0 = len(m.v); dun_khoi(m, RIU, .09, 0, 0, 0, .36, sau=True); x = -1.65 + 1.1 * i; m.v[i0:] = [np.array((p[0] + x, .22 + p[1], .50 - .13 * p[1] + p[2])) for p in m.v[i0:]]
MH['gia_riu'] = m
_n = np.random.default_rng(9); h, w = 60, 200; _v = np.kron(_n.standard_normal((h // 2, w // 2)), np.ones((2, 2))); _w = nd.gaussian_filter(_n.standard_normal((h, w)), 5, mode='wrap'); _w /= _w.std(); DATRON = YS(np.array((156., 145, 126)) * (1 + .05 * _v + .09 * np.round(_w * 1.5) / 1.5)[..., None])
def qua_da(m, x, y, z, r): a = np.linspace(-90, 90, 11); tien(m, [(max(.01, r * math.cos(math.radians(t))), y + r + r * .94 * math.sin(math.radians(t))) for t in a], DATRON, 18, 160, x, z)
m = M(at)                                                                                   # giá đá tập nâng: bốn quả to dần, nằm trên hai xà
for e in (-1, 0, 1): hop6(m, e * 3.1 - .14, e * 3.1 + .14, 0, .95, .52, .26, GN); hop6(m, e * 3.1 - .14, e * 3.1 + .14, 0, 1.5, -.30, -.56, GN); hop6(m, e * 3.1 - .10, e * 3.1 + .10, .52, .68, .5, -.5, GNN)
hop6(m, -3.4, 3.4, .72, .92, .50, .28, GNN); hop6(m, -3.4, 3.4, .72, .92, -.32, -.54, GNN); hop6(m, -3.4, 3.4, 1.28, 1.44, -.34, -.52, GNN)
for x, r in ((-2.42, .42), (-1.05, .54), (.62, .66), (2.32, .80)): qua_da(m, x, .92 - (r - math.sqrt(max(.01, r * r - .39 ** 2))) - .02, 0, r)
MH['gia_da'] = m; m = M(at); qua_da(m, 0, -.06, 0, .58); MH['da_tap'] = m
VOG = mau_lai(moc_chung.VO_N if hasattr(moc_chung, 'VO_N') else GO_T, (112, 78, 54), 80.); _y, _x = np.mgrid[0:60, 0:60]; _r = np.hypot(_x - 29.5, _y - 29.5); VONG = YS(np.array((222., 176, 112)) * np.where((_r + 1.2 * np.sin(np.arctan2(_y - 29.5, _x - 29.5) * 3)) % 5 < 1.3, .80, 1.)[..., None] * (1 + .02 * np.kron(_n.standard_normal((30, 30)), np.ones((2, 2))))[..., None]); _o = np.array(VONG); _o[..., 3] = np.where(_r <= 29.6, 255, 0); VONG = Image.fromarray(_o); VONGN = YS(np.array((222., 176, 112)) * np.where(np.abs(np.hypot(*(np.mgrid[0:10, 0:10] - 4.5)) - 2.4) < .55, .80, np.where(np.hypot(*(np.mgrid[0:10, 0:10] - 4.5)) > 4.3, .72, 1.))[..., None]); _o = np.array(VONGN); _o[..., 3] = np.where(np.hypot(*(np.mgrid[0:10, 0:10] - 4.5)) < 5.1, 255, 0); VONGN = Image.fromarray(_o); LGO = phang((226, 178, 112)); LGO2 = phang((204, 154, 92))
def vong_go(m, r, y, x=0., z=0.): w = 60; ax, ay = m.at.patch(VONG); q = [(math.sin(2 * math.pi * i / 14), math.cos(2 * math.pi * i / 14)) for i in range(14)]; [_quad_dinh(m, [(x + p[0] * r, y, z + p[1] * r) for p in t], [(ax + 30 + p[0] * 29, ay + 30 + p[1] * 29) for p in t], [(0, 1, 0)] * 4) for i in range(0, 12, 2) for t in ([q[0], q[i + 1], q[i + 2], q[(i + 3) % 14]],)]
def thanh_cui(m, x, y, z, goc, L=1.0, r=.15):                                               # thanh củi bổ tư: một mặt vỏ, hai mặt gỗ sáng
    i0 = len(m.v); P = [(-r, 0), (r, 0), (0, r * 1.35)]; ma = [LGO2, LGO, VOG]
    for k, (a, b) in enumerate(zip(P, P[1:] + P[:1])): n = np.array((b[1] - a[1], -(b[0] - a[0]))); n = n / np.linalg.norm(n); _qa(m, lat2(ma[k], L / U, max(2, math.hypot(b[0] - a[0], b[1] - a[1]) / U)), (-L / 2, a[1], a[0]), (L / 2, a[1], a[0]), (L / 2, b[1], b[0]), (-L / 2, b[1], b[0]), (0, n[1], n[0]))
    for s in (1, -1): Q = [(s * L / 2, P[0][1], P[0][0]), (s * L / 2, P[1][1], P[1][0]), (s * L / 2, P[2][1], P[2][0]), (s * L / 2, P[2][1], P[2][0])]; Q = Q if s > 0 else [Q[1], Q[0], Q[3], Q[2]]; _qa(m, LGO.crop((0, 0, 8, 6)), *Q, (s, 0, 0))
    xoay_m(m, goc, x, z, i0); m.v[i0:] = [p + np.array((0, y, 0)) for p in m.v[i0:]]
m = M(at); tien(m, [(.80, 0), (.72, .12), (.69, .62)], VOG, 16, 90); vong_go(m, .69, .62); [thanh_cui(m, *p) for p in ((1.35, 0, .55, 24), (1.7, 0, -.1, -38), (-1.25, 0, .75, 62), (1.1, 0, 1.15, 80), (-1.5, 0, -.1, 12))]; MH['thot'] = m
m = M(at); tien(m, [(.66, 0), (.60, .10), (.57, .52)], VOG, 16, 90); vong_go(m, .57, .52); thanh_cui(m, .05, .52, 0, 74, .8, .17); thanh_cui(m, 1.15, 0, .35, -20); thanh_cui(m, -1.05, 0, .6, 40); MH['thot_n'] = m
m = M(at)                                                                                   # đống củi xếp sẵn: đầu cây quay ra ngoài
for e in (-1, 1): hop6(m, e * 1.75 - .08, e * 1.75 + .08, 0, 1.45, .10, -.10, GN)
hop6(m, -1.8, 1.8, 0, .10, .35, .20, GNT); hop6(m, -1.8, 1.8, 0, .10, -.20, -.35, GNT)
for j in range(5):
    for i in range(8 - j % 2):
        x, y, r = -1.45 + (i + .5 * (j % 2)) * .41, .10 + .20 + j * .345, .20; i0 = len(m.v); tien(m, [(r, -.52), (r, .52)], VOG, 9, 60); m.v[i0:] = [np.array((p[0] + x, y - p[2], p[1])) for p in m.v[i0:]]; m.n[i0:] = [(n[0], -n[2], n[1]) for n in m.n[i0:]]; zz = .56 + .03 * (j % 2); _qa(m, VONGN, (x - r, y - r, zz), (x + r, y - r, zz), (x + r, y + r, zz), (x - r, y + r, zz), (0, 0, 1))
MH['dong_cui'] = m
def ghe_dai(m, x, z, L=3.4): hop6(m, x - L / 2, x + L / 2, .52, .64, z + .26, z - .26, GNN, GNS); [hop6(m, x + e * (L / 2 - .4) - .08, x + e * (L / 2 - .4) + .08, 0, .54, z + f * .16 + .07, z + f * .16 - .07, GN) for e in (-1, 1) for f in (-1, 1)]; hop6(m, x - L / 2 + .4, x + L / 2 - .4, .22, .32, z + .04, z - .04, GNT)
GANG, GANG2 = phang((74, 70, 72)), phang((104, 98, 98)); SAN_CH = phang((236, 206, 128)); SU = phang((206, 178, 132))
m = M(at); hop6(m, -4.3, 4.3, 1.02, 1.18, 1.0, -1.0, GNN, GNS); hop6(m, -4.1, 4.1, .80, 1.02, .82, -.82, GNT)      # bàn ăn chung: hai nồi cháo kê đặt trên đế đất, bát xếp chồng, muôi gỗ
for x in (-3.9, 0, 3.9): [hop6(m, x - .13, x + .13, 0, .84, z + .13, z - .13, GN) for z in (.7, -.7)]; hop6(m, x - .08, x + .08, .24, .38, .7, -.7, GNN)
for x in (-1.9, 1.7):
    tien(m, [(.44, 1.18), (.50, 1.24), (.46, 1.34)], phang((176, 112, 72)), 16, 60, x, -.1); tien(m, [(.34, 1.30), (.60, 1.46), (.70, 1.72), (.66, 1.96), (.72, 2.02), (.72, 2.08), (.62, 2.08), (.60, 1.96)], GANG, 20, 110, x, -.1); dia(m, .61, 1.97, SAN_CH, 18, x, -.1)
    for e in (-1, 1): hop6(m, *sorted((x + e * .66, x + e * .88)), 1.80, 1.90, .02, -.22, GANG2)
def chong_bat(m, x, z, n, r=.20): [tien(m, [(r * .5, 1.18 + i * .09), (r, 1.18 + i * .09 + .14), (r * .86, 1.18 + i * .09 + .14)], SU, 12, 30, x, z) for i in range(n)]; dia(m, r * .86, 1.18 + (n - 1) * .09 + .10, phang((186, 168, 138)), 12, x, z)
chong_bat(m, -3.5, .1, 4); chong_bat(m, -3.05, -.35, 3); chong_bat(m, 3.3, 0, 5)
for x, z in ((-.55, .55), (.3, .62), (-2.9, .62), (2.6, .60)): tien(m, [(.10, 1.18), (.21, 1.32), (.18, 1.32)], SU, 12, 30, x, z); dia(m, .18, 1.29, SAN_CH, 12, x, z)
thanh(m, (-1.75, 2.02, -.1), (-1.05, 2.42, .12), .07, .07, LGO2); MH['ban_an'] = m; m = M(at); ghe_dai(m, -2.2, 0); ghe_dai(m, 2.2, 0); MH['ghe_dai'] = m
m = M(at); tien(m, [(.34, 0), (.56, .22), (.62, .60), (.50, .96), (.34, 1.08), (.40, 1.16), (.36, 1.20)], phang((166, 104, 66)), 18, 110); tien(m, [(.42, 1.18), (.44, 1.24), (.10, 1.30), (0, 1.38)], GNS, 14, 60); MH['chum'] = m      # chum nước trước cửa hang
dun = aS_('bo_ke'); dun = dun.crop((0, 0, dun.width, dun.height - 3)); _d = np.array(dun).astype(float); _d[..., :3] = np.array((74., 52, 22)) + _d[..., :3] / 255 * np.array((172., 176, 128)); dun = nho_(Image.fromarray(_d.astype(np.uint8)), .8); khoi('bo_ke', toi(dun, (1.06, 1.02, .96)), 16, 4, .62, .10)

# ======================== cây, bụi, đá ========================
TR = aS_('thong_rung2'); khoi('thong_r', toi(TR, (.94, .90, .72)), 30, 6, 1.0, .20); khoi('thong_rn', toi(ImageOps.mirror(TR), (.86, .86, .72)), 30, 6, .86, .20); khoi('thong_rl', toi(TR, (.88, .90, .76)), 30, 6, 1.16, .20)
khoi('cay_hong', aT_('cay_hong2'), 26, 5, 1.0, .28); khoi('cay_hong_n', ImageOps.mirror(aT_('cay_hong2')), 26, 5, .92, .28); khoi('trac_bach', aT_('trac_bach'), 22, 5, .86, .22); khoi('trac_bach_n', ImageOps.mirror(aT_('trac_bach')), 22, 5, .72, .22)
_l = toi(aT_('co_lau'), (1.02, .96, .84)); khoi('co_lau', _l, 10, 4, .62, .55); khoi('co_lau_n', ImageOps.mirror(_l), 10, 4, .48, .55); khoi('bui_cam', toi(aT_('bui_cam'), (1.12, 1.0, .72)), 12, 4, .56, .3); khoi('bui_cam_n', toi(ImageOps.mirror(aT_('bui_cam')), (1.12, 1.0, .72)), 12, 4, .44, .3)
_c = aT_('cay_chet'); _b = np.array(_c); _y = round(_c.height * .80); _x = np.arange(_c.width)[None]; _b[_y:] = np.where((np.abs(_x - _c.width * .42) < (14 - (np.arange(_y, _c.height)[:, None] - _y) * .2))[..., None], _b[_y:], 0); _c = Image.fromarray(_b).crop((0, 0, _c.width, _y + 10)); _c = _c.crop(_c.getbbox()); khoi('cay_chet', _c, 8, 4, .80, .06); khoi('cay_chet_n', ImageOps.mirror(_c), 8, 4, .60, .06)
khoi('co_chet', mau_lai(aT_('co_lau'), (112, 92, 116), 150.), 10, 4, .5, 1.6); khoi('co_kho', toi(CAYN[1], (1.1, 1.0, .78)), 10, 4, 1.25, .35); khoi('co_kho_n', toi(CAYN[2], (1.1, 1.0, .78)), 8, 3, 1.15, .35)
khoi_da('da_to', [(0, 0, 1.5, 1.7), (1.7, .5, 1.0, 1.05), (-1.5, .6, .8, .8), (.6, 1.4, .6, .5)], 3); khoi_da('da_to_n', [(0, 0, 1.2, 1.25), (-1.4, .4, .9, .8), (1.0, .9, .6, .5)], 7); khoi_da('da_nho', [(0, 0, .62, .6), (.8, .25, .36, .34)], 4)
m = M(at); cua_hem(m, van_hem(), 47.4, 1.9, 1); MH['cua_hem'] = m; moc('cua hem')      # cửa hẻm sang Cao Nguyên Gió, cùng loại đá với bên ấy
