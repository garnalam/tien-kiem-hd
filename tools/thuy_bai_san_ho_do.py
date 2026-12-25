# Phần đồ 3D của tools/thuy_bai_san_ho.py: mặt cát dốc, vách đá bắc, san hô, đước, chòi gác, vỏ ốc, củi, cá chết.
moc('bat dau do')
class _A: n = 1.
# ======================== mặt cát: phẳng ở giữa, dốc xuống nước (chỗ chìm hẳn thì bỏ, nước đục che kín) ========================
mb = M(_A()); uv_ = lambda x, z: ((x + W0 / 2) / W0, (z + D0 / 2) / D0); bu = .75; K4 = 4
gx, gz = np.arange(-W0 / 2, W0 / 2 + .01, bu), np.arange(-39, D0 / 2 + .01, bu); GZ, GX = np.meshgrid(gz, gx, indexing='ij'); YC = nd.map_coordinates(CAO_, [np.clip((GZ - BZ0) / BS - .5, 0, bh - 1), np.clip((GX - BX0) / BS - .5, 0, bw - 1)], order=1); YC[YC > -.004] = 0
_ny, _nx = np.gradient(YC, bu); _n = np.dstack([-_nx, np.ones_like(YC), -_ny]); _n /= np.linalg.norm(_n, axis=2, keepdims=True); PH = np.zeros((len(gz) - 1, len(gx) - 1), bool)
for i in range(len(gz) - 1):
    for j in range(len(gx) - 1): PH[i, j] = not YC[i:i + 2, j:j + 2].any()
def o4(x0, z0, x1, z1, ys, ns):
    q = [(x0, z1), (x1, z1), (x1, z0), (x0, z0)]
    for k in (0, 1, 2, 0, 2, 3): mb.v.append(np.array((q[k][0], ys[k], q[k][1]))); mb.t.append(uv_(*q[k])); mb.n.append(tuple(ns[k]))
xong_ = np.zeros_like(PH)
for i in range(0, PH.shape[0] - K4 + 1, K4):
    for j in range(0, PH.shape[1] - K4 + 1, K4):
        if PH[i:i + K4, j:j + K4].all(): xong_[i:i + K4, j:j + K4] = True; o4(gx[j] - .03, gz[i] - .03, gx[j + K4] + .03, gz[i + K4] + .03, [-.003] * 4, [(0, 1, 0)] * 4)
for i in range(PH.shape[0]):
    for j in range(PH.shape[1]):
        if xong_[i, j] or YC[i:i + 2, j:j + 2].max() < -.60: continue
        c4 = [(i + 1, j), (i + 1, j + 1), (i, j + 1), (i, j)]; o4(gx[j], gz[i], gx[j + 1], gz[i + 1], [YC[c] for c in c4], [_n[c] for c in c4])
for e in (-1, 1):                                                                             # nối cát ra khỏi tầm nhìn: soi gương ảnh nền qua mép
    for i in range(len(gz) - 1):
        for k in range(0, 24, 4):
            j = (lambda t: t if e < 0 else len(gx) - 1 - t); xa, xb = gx[j(k)], gx[j(k + 4)]; ya = [YC[i, j(k)], YC[i, j(k + 4)], YC[i + 1, j(k)], YC[i + 1, j(k + 4)]]
            if max(ya) < -.60: continue
            q = [((xa, gz[i + 1]), ya[2]), ((xb, gz[i + 1]), ya[3]), ((xb, gz[i]), ya[1]), ((xa, gz[i]), ya[0])]; q = [((2 * (gx[0] if e < 0 else gx[-1]) - x, z), y, uv_(x, z)) for (x, z), y in q]
            if e < 0: q = [q[1], q[0], q[3], q[2]]
            for c4 in (0, 1, 2, 0, 2, 3): mb.v.append(np.array((q[c4][0][0], q[c4][1], q[c4][0][1]))); mb.t.append(q[c4][2]); mb.n.append((0, 1, 0))
for j in range(len(gx) - 1):                                                                # lối nam cũng nối dài như thế
    for k in range(0, 28, 4):
        ia, ib = len(gz) - 1 - k, len(gz) - 5 - k; ya = [YC[ia, j], YC[ia, j + 1], YC[ib, j], YC[ib, j + 1]]
        if max(ya) < -.60: continue
        za, zb = 2 * gz[-1] - gz[ia], 2 * gz[-1] - gz[ib]; q = [((gx[j], zb), ya[2], uv_(gx[j], gz[ib])), ((gx[j + 1], zb), ya[3], uv_(gx[j + 1], gz[ib])), ((gx[j + 1], za), ya[1], uv_(gx[j + 1], gz[ia])), ((gx[j], za), ya[0], uv_(gx[j], gz[ia]))]
        for c4 in (0, 1, 2, 0, 2, 3): mb.v.append(np.array((q[c4][0][0], q[c4][1], q[c4][0][1]))); mb.t.append(q[c4][2]); mb.n.append((0, 1, 0))
mb.save(OUT + 'bai_cat.obj'); moc(f'mat cat {len(mb.v) // 3} tam giac')

# ======================== vách đá bắc: cột đá bazan, mép cỏ, chân loe ========================
_v = np.array(Image.open(AIS + 'vach_da.png').convert('RGB')).astype(float); _v = np.concatenate([_v, _v[:, ::-1]], 1); _t = (np.arange(192) / 191.)[:, None]; _x = (_v[..., 1] > _v[..., 0] * 1.06) & (_v[..., 1] > _v[..., 2] * 1.3)
_L = lum(_v)[..., None]; _m = _v * .62 + _L * np.array((1.06, 1.0, 1.02)) * .38; _m = (_m / 255) ** .88 * 255 * np.array((.98, .95, .98)); _m = np.where(_x[..., None], _v * np.array((1.12, 1.04, .9)), _m); _m *= (1.06 - .30 * np.clip((_t - .5) / .5, 0, 1))[..., None]
VACH = _m; _cg = co(20, 512) * np.array([.98, 1.0, .86]); _r = np.random.default_rng(8); _mep = np.repeat(np.clip(7 + 3 * np.sin(np.arange(256) * .43) + _r.integers(-2, 5, 256), 3, 15), 2).astype(int)
for j in range(18): s_ = _mep > j; VACH[j, s_] = _cg[j, s_] * (1. if j < 3 else .88); s_ = _mep == j; VACH[j, s_] *= .5
VL_ = nd.gaussian_filter(lum(VACH), 2.4, mode=('nearest', 'wrap')) / 100.; VACH = Image.fromarray(np.dstack([VACH.clip(0, 255), np.full(VACH.shape[:2], 255.)]).astype(np.uint8))
def vach_bac(m, V, yt, buoc=.42):
    Q = chia(np.array(V), buoc, False); T = nd.gaussian_filter1d(np.gradient(Q, axis=0), 2., axis=0, mode='nearest'); T /= np.hypot(T[:, 0], T[:, 1])[:, None]; NN = np.stack([-T[:, 1], T[:, 0]], -1); NN *= np.sign(NN[:, 1:2])      # ra phía nam
    s = np.concatenate(([0], np.cumsum(np.hypot(*np.diff(Q, axis=0).T)))) / U; HG = [(-.5, .02, 0), (-.04, .03, 1), (.22, -.03, 2), (.24, -.26, 6), (.06, -.50, 12)]; K = len(HG) + 15; g = np.random.default_rng(4); lon = nd.gaussian_filter1d(g.standard_normal(len(Q)), 5.); lon /= lon.std()
    def diem(i, h):
        if h < len(HG): o, dy, v = HG[h]; y = yt + dy
        else: k = (h - len(HG) + 1) / 15; y = yt - .5 - (yt - .42) * k; v = min(191, 12 + 179 * k); b = VL_[int(v), int(s[i]) % 512]; o = .10 + 1.0 * k ** 1.5 + (b - .72) * 1.15 * min(1, k * 5) * (1 - .4 * k) + .42 * lon[i] * math.sin(math.pi * min(1, k * 1.2)) ** .5
        return (Q[i, 0] + NN[i, 0] * o, y, Q[i, 1] + NN[i, 1] * o), v
    c0, g0 = 0, 0
    while c0 < len(Q) - 1:
        s[c0:] += g0 - s[c0]; c1 = c0 + 1
        while c1 < len(Q) - 1 and s[c1 + 1] - g0 < 511: c1 += 1
        cs = range(c0, c1 + 1); P_ = np.zeros((K, len(cs), 3)); uv = np.zeros((K, len(cs), 2))
        for r in range(K):
            for j, i in enumerate(cs): p, v = diem(i, K - 1 - r); P_[r, j] = p; uv[r, j] = (min(511, max(0, s[i] - g0)), v)
        luoi(m, P_, VACH, uv); c0 = c1; g0 += 512
    return Q
m = M(at); QV = vach_bac(m, VAC, HV_); MH['vach_da'] = m; md = M(_A()); LAP = 16.                       # đỉnh vách: thảm cỏ lùi về bắc
for a, b in zip(QV, QV[1:]):
    zs = [None, -30, -40, -56, -80]
    for z0, z1 in zip(zs, zs[1:]):
        A = [(a[0], (a[1] - .42) if z0 is None else min(z0, a[1] - .42)), (b[0], (b[1] - .42) if z0 is None else min(z0, b[1] - .42)), (b[0], min(z1, b[1] - .42)), (a[0], min(z1, a[1] - .42))]
        for k in (0, 1, 2, 0, 2, 3): md.v.append(np.array((A[k][0], HV_, A[k][1]))); md.t.append((A[k][0] / LAP, 1 - A[k][1] / LAP)); md.n.append((0, 1, 0))
md.save(OUT + 'dinh_vach.obj'); moc('vach')

# ======================== san hô, đá, cây ========================
SDO, SVA, SHO = sh('san_do'), sh('san_vang'), sh('san_hong'); SCU = a6('san_ho')
khoi('san_do', SDO, 16, 4, .88); khoi('san_do_to', ImageOps.mirror(SDO), 18, 4, 1.12); khoi('san_vang', SVA, 14, 4, 1.15); khoi('san_vang_b', ImageOps.mirror(SVA), 14, 4, 1.0); khoi('san_hong', SHO, 16, 4, 1.15); khoi('san_hong_nho', ImageOps.mirror(SHO), 14, 4, .8); khoi('san_cam_nho', toi(SCU, (1.1, 1.12, .62)), 12, 4, .78)
DD = toi(a3('da_dung'), (.98, .95, 1.0)); khoi('da_dung', DD, 16, 4, 1.4); khoi('da_dung_nho', ImageOps.mirror(DD), 14, 4, .85); RX_ = toi(REU, (.94, .94, .98), .2); khoi('da_to', RX_, 18, 4, 1.75); khoi('da_vua', ImageOps.mirror(RX_), 16, 4, 1.1); khoi('da_reu_nho', RX_, 12, 4, .56)
BX_ = toi(bo_co(anh('bui_la'), 8), (.90, 1.0, .82), .06); khoi('bui', BX_, 18, 5, 1.0, .4); khoi('bui_nho', ImageOps.mirror(BX_), 16, 5, .66, .4); khoi('bui_to', BX_, 20, 5, 1.4, .4); khoi('hoa_trang', toi(a4('hoa_trang'), (1.06, 1.0, .96)), 12, 4, .9, .3); CHG = a3('cay_hong2'); khoi('cay_hong', CHG, 24, 5, 1.4, .3)
CS_ = toi(Image.open(G + '/canh/cay_to.png').convert('RGBA'), (1.10, 1.08, .88)); CS_ = CS_.crop(CS_.getbbox()); khoi('cay_la', CS_, 20, 5, 1.35, .35); khoi('cay_la_b', ImageOps.mirror(CS_), 20, 5, 1.15, .35)
khoi('oc_xoan', sh('oc_xoan'), 16, 4, 1.0); khoi('oc_xoan_nho', ImageOps.mirror(sh('oc_xoan')), 14, 4, .62); khoi('so_to', sh('so_to'), 14, 4, .85); CUI = sh('cui'); khoi('cui_a', CUI, 12, 4, 1.0); khoi('cui_b', ImageOps.mirror(CUI), 12, 4, .86)
GCA = toi(LDA[0], (1.06, 1.06, 1.06)); khoi('gio_ca', GCA, 16, 4, .66)
def nam_dat(k, im, tl, day=.5):                                                              # thổi phồng rồi đặt nằm úp xuống cát
    m = M(at); phong_m(m, im, 10, 3); h = im.height * U * DOC / 2; m.v = [np.array((p[0] * tl, .02 + max(0, p[2]) * tl * day, (h - p[1]) / DOC * tl)) for p in map(np.asarray, m.v)]; m.n = [(n[0] * .6, 1., -n[1] * .6) for n in m.n]; MH[k] = m
CCH = toi(sh('ca_chet'), (1.06, 1.03, 1.0)); nam_dat('ca_chet_a', CCH, .74); nam_dat('ca_chet_b', ImageOps.mirror(CCH), .62); nam_dat('ca_chet_c', ImageOps.flip(CCH), .86)
# ---- cây đước: rễ chống 3D cong xòe xuống nước, tán nhiều cụm ----
DU = sh('duoc'); TAN = DU.crop((0, 0, DU.width, 104)); _a = np.array(TAN); _g = (_a[..., 1].astype(int) > _a[..., 0].astype(int) + 8); _lx = nd.binary_dilation(_g, iterations=2); _a[~_lx, 3] = 0; TAN = Image.fromarray(_a); TAN = toi(TAN.crop(TAN.getbbox()), (1.62, 1.30, .84))
VDU = toi(VO_N, (1.10, .88, .82)); VDU2 = toi(VO_N, (1.32, 1.0, .90))
def duoc(k, seed, tl=1.):
    g = np.random.default_rng(seed); m = M(at); mt = M(at); n = 11
    for i in range(n):
        th = (i + g.uniform(-.3, .3)) / n * 2 * math.pi; R = g.uniform(1.75, 2.5); y0 = g.uniform(1.3, 2.3); d = np.array((math.sin(th), 0, math.cos(th) * .85)); P_ = [d * R * a + np.array((0, y0 * b, 0)) for a, b in ((.04, 1.0), (.28, 1.02), (.58, .86), (.84, .50), (.97, .1), (1.0, -.45))]; ong(m, P_, np.linspace(.13, .075, 6) * g.uniform(.85, 1.15), (VDU, VDU2)[i % 2], 6, i * 13)
        if i % 3 == 0: d2 = np.array((math.sin(th + .5), 0, math.cos(th + .5) * .85)); a_ = P_[2]; ong(m, [a_, a_ + d2 * .5 + (0, -.1, 0), a_ + d2 * .8 + (0, -a_[1] * .55, 0), a_ + d2 * .85 + (0, -a_[1] - .5, 0)], [.08, .075, .065, .05], VDU, 5)
    ong(m, [(0, 1.0, 0), (.05, 1.9, 0), (-.06, 2.9, .05), (.05, 3.8, 0)], [.24, .27, .24, .18], VDU, 9)
    for s, y, x, z in ((1, 2.6, 1.7, .5), (-1, 2.4, -1.8, .4), (1, 3.1, .6, -1.0), (-1, 3.0, -.7, 1.0)): ong(m, [(0, y - .3, 0), (x * .5, y + .25, z * .5), (x, y + .9, z)], [.14, .11, .07], VDU, 6)
    for x, y, z, t, l in ((0, 2.7, -.9, .92, 0), (-1.45, 2.25, .3, .66, 1), (1.5, 2.35, .4, .64, 0), (.1, 2.3, 1.3, .60, 1), (-.2, 3.9, .2, .62, 1)): la_cum(mt, ImageOps.mirror(TAN) if l else TAN, x + g.uniform(-.2, .2), y + g.uniform(-.15, .15), z, 22, 6, t, .30)
    for q in (m, mt): q.v = [np.asarray(p) * tl for p in q.v]
    MH['re_' + k], MH['tan_' + k] = m, mt
for i in range(3): duoc(f'duoc_{i}', 60 + i, 1.28)
# ---- chòi gác bờ biển, cờ, giá giáo ----
CO_S = a7('co_song'); CO_S = CO_S.crop((0, 8, CO_S.width, CO_S.height)); CO_S = CO_S.crop(CO_S.getbbox()); xc, zf, zb, wc = CHOI; dai_nha('choi', xc, zf, zb, wc, 'mai_')
m = M(at); hop6(m, -.46, .46, 0, .3, .46, -.46, DAB); hop6(m, -.32, .32, .3, .48, .32, -.32, DAN_); hop6(m, -.11, .11, .48, 5.2, .11, -.11, GO_S); hop6(m, -.86, .86, 4.7, 4.86, .09, -.09, GO_X); hop6(m, -.17, .17, 5.2, 5.34, .17, -.17, DONG); hop6(m, -.08, .08, 5.34, 5.58, .08, -.08, DONG)
tl = .66; w, h, H = CO_S.width * U * tl / 2, CO_S.height * U * DOC * tl, CO_S.height; i0 = len(m.v)
for i in range(7): r0, r1 = H * i // 7, H * (i + 1) // 7; _qa(m, CO_S.crop((0, r0, CO_S.width, r1)), (-w, 4.7 - r1 * U * DOC * tl, .16), (w, 4.7 - r1 * U * DOC * tl, .16), (w, 4.7 - r0 * U * DOC * tl, .16), (-w, 4.7 - r0 * U * DOC * tl, .16), (0, 0, 1))
vai_rung(m, i0, lambda p: .5 * max(0, 4.7 - p[1]) / h); MH['cot_co'] = m
m = M(at); THEP = phang((176, 186, 198))                                                       # giá dựng giáo của lính gác
for e in (-1, 1): hop6(m, e * 1.0 - .1, e * 1.0 + .1, 0, 1.7, .1, -.1, GO_S); hop6(m, e * 1.0 - .13, e * 1.0 + .13, 0, .14, .5, -.5, GO_X)
for y in (.5, 1.5): hop6(m, -1.1, 1.1, y, y + .12, .08, -.08, GO_X)
for x in (-.66, 0, .62): thanh(m, (x, .05, .22), (x + .05, 2.7, .06), .07, .07, GO_D); thanh(m, (x + .05, 2.68, .06), (x + .062, 3.22, .03), .15, .05, THEP); hop6(m, x - .01, x + .11, 2.6, 2.72, .14, -.02, SON_L)
MH['gia_giao'] = m; moc('do')
