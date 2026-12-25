# Phần giữa của tools/tho_cho_gom.py (chạy từ tệp đó): men gốm, chum, vách chum, sáu sạp, nhà hang, cây. Mỗi món dựng quanh gốc, đặt sau.
LGO, LGO2 = phang((226, 178, 112)), phang((204, 154, 92)); GANG = phang((74, 70, 72)); SU, SU2 = phang((222, 204, 168)), phang((186, 168, 138)); DATN = phang((170, 108, 68)); THAN_ = phang((46, 38, 38)); TOI = phang((40, 28, 26))
# ======================== men gốm: lấy vân men chảy của ảnh PixelLab, nhuộm nhiều màu ========================
_m = np.array(aP('men_chay').crop((22, 30, 166, 126))).astype(float); _l = lum(_m); _mn = (_m[..., 0] - _m[..., 2] > 60) & (_m[..., 0] > _m[..., 1] * 1.75) | (nd.gaussian_filter(_l, 1) > 0) & (np.arange(96)[:, None] < 10)      # chỗ có men (đỏ nâu) và chỗ đất mộc
_mn = nd.binary_opening(nd.binary_closing(_mn, iterations=2), iterations=1); _L1 = np.clip(_l / np.median(_l[_mn]), .35, 2.1); _L2 = np.clip(_l / np.median(_l[~_mn]), .45, 1.6)
_h2 = 58; _k = np.array(Image.fromarray((_mn * 255).astype(np.uint8)).resize((144, _h2), Image.LANCZOS)) > 128; _g1 = np.array(Image.fromarray((_L1 * 100).clip(0, 255).astype(np.uint8)).resize((144, _h2), Image.LANCZOS)) / 100.; _dm = np.array(Image.fromarray((np.where(_mn, 1., _L2) * 100).clip(0, 255).astype(np.uint8)).resize((144, 96), Image.LANCZOS)) / 100.
_n5 = np.random.default_rng(5); _dm = 1 + .055 * np.sin(np.arange(96)[:, None] * 2 * math.pi / 7.) + .05 * np.kron(_n5.standard_normal((48, 72)), np.ones((2, 2))) * .6; _mn = np.zeros((96, 144), bool); _mn[:_h2] = _k; _L1 = np.ones((96, 144)); _L1[:_h2] = _g1; _L2 = _dm; _bd = nd.binary_dilation(_mn, iterations=2) & ~_mn; _L2 = np.where(_bd, _L2 * .74, _L2)
def men(mau, dat=(178, 128, 84), ep=.50):                                                    # -> ảnh 288 x 96: men chảy phía trên, đất mộc phía dưới, lật gương cho liền vòng
    a = np.where(_mn[..., None], np.array(mau, float) * (1 + ep * (_L1 - 1))[..., None], np.array(dat, float) * (1 + .7 * (_L2 - 1))[..., None]); a = np.concatenate([a, a[:, ::-1]], 1).clip(0, 255); return Image.fromarray(np.dstack([a, np.full(a.shape[:2], 255.)]).astype(np.uint8))
MEN = dict(nau=men((158, 82, 48)), nau2=men((136, 74, 48), (164, 112, 74)), do=men((178, 74, 48), (190, 134, 88)), vang=men((222, 160, 56), (196, 142, 88)), den=men((74, 58, 56), (120, 84, 62), .8), kem=men((232, 214, 172), (200, 158, 112), .4), xanh=men((122, 144, 98), (178, 134, 92)), cam=men((210, 118, 62), (186, 126, 82)))
_nho_men = {}
def men_(k, h, w=168):                                                                      # thu theo chiều cao thân chum để vệt men chảy vừa thân
    q = (k, max(8, round(h)), w)
    if q not in _nho_men: _nho_men[q] = MEN[k].resize((w, q[1]), Image.LANCZOS)
    return _nho_men[q]
DANG = dict(chum=[(.50, 0), (.66, .18), (.88, .56), (1., .98), (.96, 1.34), (.76, 1.66), (.58, 1.80), (.56, 1.88), (.68, 1.96), (.68, 2.04)],
            vai=[(.62, 0), (.80, .16), (.98, .52), (1., .86), (.88, 1.18), (.74, 1.30), (.84, 1.38), (.84, 1.45)],
            ruou=[(.44, 0), (.62, .24), (.92, .72), (1., 1.12), (.90, 1.44), (.62, 1.68), (.52, 1.76)],
            hu=[(.56, 0), (.82, .20), (1., .58), (.92, .96), (.62, 1.20), (.54, 1.30), (.66, 1.38), (.66, 1.44)],
            lo=[(.46, 0), (.60, .10), (.92, .60), (1., .96), (.80, 1.36), (.44, 1.68), (.34, 1.96), (.36, 2.20), (.56, 2.42), (.56, 2.48)])      # dáng: (bán kính, cao) theo bán kính bụng = 1
TRONG = {k: YS((np.array(MEN[k])[4:10, :60, :3].mean((0, 1)) * .80)[None, None] * np.linspace(1., .30, 24)[:, None, None] * np.ones((1, 60, 1)) + np.array((6., 2, 0))) for k in MEN}      # thành trong lòng chum: sáng ở miệng, tối dần xuống
NAPG = [phang((150, 104, 66)), phang((176, 124, 78))]
def gom(m, x, z, s, dang, mk_, y=0., n=14, nap=False, miet=True):                            # một món gốm xoay: s = bán kính bụng
    p = [(r * s, y + h * s) for r, h in DANG[dang]]; r1, h1 = p[-1]; d = sum(math.hypot(a[0] - b[0], a[1] - b[1]) for a, b in zip(p, p[1:])) * .839 / U; tien(m, p, men_(mk_, d + 1), n, min(138, max(24, round(2 * math.pi * s / U))), x, z)
    if nap: tien(m, [(r1 + .03, h1), (r1 + .05, h1 + .08), (r1 * .5, h1 + .13)], NAPG[0], n, 60, x, z); dia(m, r1 * .96, h1 + .09, NAPG[1], n, x, z); hop6(m, x - .16 * s - .03, x + .16 * s + .03, h1 + .09, h1 + .19, z + .07, z - .07, GNT)      # nắp gỗ có tay cầm
    elif miet: ri = r1 - .12 * s - .02; tien(m, [(r1, h1), (r1 - .06 * s, h1 + .03 * s), (ri, h1)], men_(mk_, 40).crop((0, 0, 60, 8)), n, 40, x, z); tien(m, [(ri * .9, h1 - .75 * s), (ri, h1)], TRONG[mk_], n, 40, x, z); dia(m, ri * .92, h1 - .74 * s, TOI, n, x, z)
    return h1
VDO = phang((176, 48, 40)); VDO2 = phang((206, 74, 54)); DAYT = phang((226, 190, 120))
def nap_vai(m, x, z, s, y, mau=(VDO, VDO2)):                                                 # vải đỏ trùm miệng hũ rượu, buộc dây, mép xòe
    r = .56 * s; tien(m, [(r * 1.42, y - .30 * s), (r * 1.06, y - .10 * s), (r * 1.08, y), (r * .96, y + .10 * s), (r * .5, y + .16 * s), (0, y + .17 * s)], mau[0], 14, 60, x, z); tien(m, [(r * 1.12, y - .13 * s), (r * 1.16, y - .08 * s), (r * 1.12, y - .03 * s)], DAYT, 14, 50, x, z)
    for i in range(7): a = 2 * math.pi * i / 7 + .3; hop6(m, x + r * 1.30 * math.sin(a) - .05 * s, x + r * 1.30 * math.sin(a) + .05 * s, y - .30 * s, y - .16 * s, z + r * 1.30 * math.cos(a) + .04 * s, z + r * 1.30 * math.cos(a) - .04 * s, mau[1])

# ======================== vách giữa xếp bằng chum cũ nằm, miệng quay ra ========================
DTG = [phang(c) for c in ((92, 60, 42), (82, 54, 38))]; g = np.random.default_rng(31); KM = ['nau', 'nau2', 'nau', 'cam', 'do', 'nau2', 'nau', 'vang', 'den']
MNAM = {}
for _k in MEN: _a = np.array(MEN[_k].resize((150, 50), Image.LANCZOS)).astype(float); _a[..., :3] *= np.interp(np.arange(50), [0, 10, 26, 49], [1.22, 1.10, .92, .34])[:, None, None]; MNAM[_k] = Image.fromarray(_a.clip(0, 255).astype(np.uint8))      # chỗ vùi trong vách tối, vai và miệng sáng
def chum_nam(m, x, y, s, k):                                                                # chum nằm: đáy vùi trong vách, bụng và miệng thò ra
    i0 = len(m.v); p = [(.92, .0), (1., .34), (.90, .72), (.68, .98), (.60, 1.06), (.72, 1.14), (.72, 1.24)]; p = [(r * s, h * s) for r, h in p]; tien(m, p, MNAM[k], 12, 120); r1, h1 = p[-1]; tien(m, [(r1, h1), (r1 - .13 * s, h1), (r1 - .15 * s, h1 - .60 * s)], TRONG[k].transpose(Image.FLIP_TOP_BOTTOM), 12, 40); dia(m, r1 - .16 * s, h1 - .56 * s, TOI, 12)
    for i in range(i0, len(m.v)): q, n = m.v[i], m.n[i]; m.v[i] = np.array((q[0] + x, y - q[2], q[1])); m.n[i] = (n[0], -n[2], n[1])
mv, mvd = M(at), M(at); DOAN = [((-38., -3.), (-32., -6.)), ((-32., -6.), (-KH_ - .12, -6.)), ((KH_ + .12, -6.), (32., -6.)), ((32., -6.), (38., -4.6))]; nch = 0; CO_MOC = []
for (a, b), (c, d) in DOAN:
    L = math.hypot(c - a, d - b); goc = math.degrees(math.atan2(-(d - b), c - a)); i0, j0 = len(mv.v), len(mvd.v); s = .70; n = max(2, round((L - .1) / 1.46)); bx = L / n; mx, mz = (a + c) / 2, (b + d) / 2
    hop6(mvd, -L / 2, L / 2, 0, HT - .34, .02, -.5, DTG[0], DTG[1]); hop6(mvd, -L / 2, L / 2, 0, .16, .74, 0, DTT, DTB)
    x = -L / 2
    while x < L / 2 - .05: w = min(L / 2 - x, g.uniform(1.1, 1.9)); hop6(mvd, x + .02, x + w - .02, HT - .36, HT + .10 + g.uniform(0, .05), .46 + g.uniform(-.05, .05), -.72, DAXEP[int(g.integers(4))], DAXEP[int(g.integers(4))]); x += w      # hàng đá mũ giữ mép sân trên
    for h in range(3):
        for i in range(n + (h % 2 == 0) - 1 + (h % 2)):
            x = -L / 2 + bx * (i + (.5 if h % 2 == 0 else 1.)); y = .86 + h * 1.27
            if not (-L / 2 + .55 < x < L / 2 - .55): continue
            chum_nam(mv, x + g.uniform(-.04, .04), y + g.uniform(-.03, .03), s * g.uniform(.94, 1.03), KM[int(g.integers(9))]); nch += 1; rx, rz = math.cos(math.radians(goc)), -math.sin(math.radians(goc)); CO_MOC.append((mx + x * rx, mz + x * rz, y, goc))
        for i in range(n): x = -L / 2 + bx * (i + (1. if h % 2 == 0 else .5)); y = .86 + h * 1.27 + .74; (h < 2 and abs(x) < L / 2 - .3) and hop6(mvd, x - .20, x + .20, y - .16, y + .16, .42, 0, DTG[1])      # đất nêm giữa các chum
    xoay_m(mv, goc, mx, mz, i0); xoay_m(mvd, goc, mx, mz, j0)
MH['vach_chum'] = mv; MH['vach_chum_da'] = mvd; print('chum nam', nch)

# ======================== tường chum thấp mé nam: chum đứng sát nhau ========================
def doc_duong(ds, buoc):                                                                    # điểm cách đều trên đường gãy khúc
    o, du = [], buoc / 2
    for (a, b), (c, d) in zip(ds, ds[1:]):
        L = math.hypot(c - a, d - b)
        while du < L: o.append((a + (c - a) * du / L, b + (d - b) * du / L)); du += buoc
        du -= L
    return o
m = M(at); TC_ = doc_duong([(-41.5, 17.25), (-37., 18.4), (-31., 26.6), (31., 26.6), (37., 21.), (42.5, 18.95)], 1.19); g = np.random.default_rng(8)
_da = []
for i, (x, z) in enumerate(TC_):
    dx, dz = (.45, -.45) if x < -31 else (-.45, -.45) if x > 31 else (0, -.62)
    if any(math.hypot(x + dx - a, z + dz - b) < 1.0 for a, b in _da): continue                 # chỗ gãy góc: hai cái chum không lồng vào nhau
    _da.append((x + dx, z + dz)); gom(m, x + dx, z + dz, .575 * g.uniform(.94, 1.04), ('hu', 'chum', 'hu', 'vai')[int(g.integers(4))] if i % 7 else 'hu', KM[int(g.integers(8))], n=12, nap=i % 6 == 2)
MH['tuong_chum'] = m; print('chum dung', len(TC_)); moc('vach chum')

# ======================== khối chum nước, chum rượu ========================
VANK = [phang((150, 104, 66)), phang((134, 90, 58))]
def vanlot(m, x0, x1, z, y): hop6(m, x0, x1, y, y + .12, z + .42, z + .06, VANK[0], VANK[1]); hop6(m, x0 + .1, x1 - .1, y, y + .12, z - .06, z - .42, VANK[1], VANK[0])
m = M(at); s = .92
for j, (z, x0) in enumerate(((-.9, -2.95), (1.0, -2.35))):
    for i in range(4 - j): gom(m, x0 + i * 1.94, z, s * (1 + .02 * ((i + j) % 2)), 'chum', ('nau', 'cam', 'nau2', 'nau')[(i + j) % 4], n=18)
vanlot(m, -3.4, 3.4, -.9, 2.04 * s); [gom(m, -2.0 + i * 1.94, -.9, s * .94, 'chum', ('cam', 'nau', 'nau2')[i], 2.04 * s + .12, 18) for i in range(3)]; MH['chum_nuoc'] = m
m = M(at); s = .80
for j, (z, x0) in enumerate(((-.8, -3.36), (.85, -2.52))):
    for i in range(5 - j): gom(m, x0 + i * 1.68, z, s, 'ruou', 'den', n=16, miet=False); nap_vai(m, x0 + i * 1.68, z, s, 1.76 * s)
vanlot(m, -3.7, 3.7, -.8, 1.86 * s + .04); [(gom(m, -2.52 + i * 1.68, -.8, s * .95, 'ruou', 'den', 1.86 * s + .16, 16, miet=False), nap_vai(m, -2.52 + i * 1.68, -.8, s * .95, 1.86 * s + .16 + 1.76 * s * .95)) for i in range(4)]; MH['chum_ruou'] = m
for k, (ds) in dict(cum_1=[(0, 0, .60, 'chum', 'nau'), (1.1, .25, .44, 'hu', 'vang'), (.45, .85, .32, 'vai', 'kem')], cum_2=[(0, 0, .56, 'vai', 'cam'), (-1.02, .2, .46, 'chum', 'den'), (-.35, .82, .30, 'hu', 'xanh')], cum_3=[(0, 0, .62, 'ruou', 'nau2'), (1.1, .1, .5, 'hu', 'do')]).items():
    m = M(at)
    for x, z, s, d, c in ds: gom(m, x, z, s, d, c, n=16)
    MH[k] = m

# ======================== bệ đá bảy chum ========================
RB_, HB_ = 3.2, .56; m = M(at); VSB = gach(480, 20, (190, 174, 144), 10, 34, 6); tien(m, [(RB_ + .14, 0), (RB_ + .12, .14), (RB_, .18), (RB_ - .02, HB_ - .16), (RB_ + .10, HB_ - .12), (RB_ + .10, HB_)], VSB, 40, 478)
_q = round((RB_ + .1) / U) + 2; _v, _u = np.mgrid[0:2 * _q, 0:2 * _q]; _X, _Z = ((_u - _q + .5) * U).astype(np.float32), ((_v - _q + .5) * U).astype(np.float32); _R = np.hypot(_X, _Z); _g = np.arctan2(_Z, _X) / (2 * math.pi) % 1; _k = np.array((212., 196, 164)) * (1 + .03 * np.round(on(5, 4, _X.shape) * 1.5) / 1.5)[..., None]
_vg = np.where(_R > 2.5, 0, np.where(_R > 1.25, 1, 2)); _sl = np.array([22, 12, 6])[_vg]; _o = np.floor(_g * _sl).astype(int); _k *= (.95 + .10 * np.random.default_rng(4).random((3, 24)))[_vg, _o % 24][..., None]; _f = _g * _sl % 1; _k[(np.minimum(_f, 1 - _f) * 2 * math.pi * _R / _sl < .03) | (np.abs(_R - 2.5) < .03) | (np.abs(_R - 1.25) < .03)] *= .74; _k[(_R > RB_ - .02)] *= 1.07; MBE = YS(_k)
ax, ay = at.patch(MBE); q = [((RB_ + .10) * math.sin(2 * math.pi * i / 40), (RB_ + .10) * math.cos(2 * math.pi * i / 40)) for i in range(40)]
for i in range(0, 38, 2): t = [q[0], q[i + 1], q[i + 2], q[(i + 3) % 40]]; _quad_dinh(m, [(p[0], HB_, p[1]) for p in t], [(ax + _q + p[0] / U, ay + _q + p[1] / U) for p in t], [(0, 1, 0)] * 4)
MH['be_chum'] = m
CHUM7 = [(.66, 'chum', 'nau'), (.58, 'vai', 'vang'), (.51, 'ruou', 'den'), (.43, None, 'cam'), (.45, 'hu', 'do'), (.39, 'chum', 'kem'), (.33, 'hu', 'xanh'), (.27, 'vai', 'cam')]; g_ = 186.; C7 = []; VO = None      # bảy chum to dần nhỏ, xếp cung theo mép nam của bệ; chỗ thứ tư là cái đã tự vỡ, hai cái bên cạnh không sứt
for s, d, c in CHUM7:
    rc = 2.98 - s; b = math.degrees(s / rc); g_ -= b; px_, pz_ = TC[0] + rc * math.cos(math.radians(g_)), TC[1] + rc * math.sin(math.radians(g_))
    if d is None: VO = (px_, pz_, s)
    else: m = M(at); gom(m, 0, 0, s, d, c, n=20); MH[f'chum7_{len(C7)}'] = m; C7.append((px_, pz_, g_, s, DANG[d][-1][1] * s))
    g_ -= b + 2.7
print('bay chum', [tuple(round(v, 2) for v in p) for p in C7], 'vo', VO); m = M(at); g = np.random.default_rng(77); s = VO[2]; rn = g.uniform(.30, .95, 21); rn[-1] = rn[0]; th = np.linspace(0, 2 * math.pi, 21); TV = men_('cam', 40, 100)      # đáy chum còn lại, miệng vỡ lởm chởm
for ngoai in (1, 0):
    PP = np.zeros((4, 21, 3)); UV_ = np.zeros((4, 21, 2))
    for r in range(4): t = r / 3; h = rn * t * s; rr = np.interp(h, [0, .2 * s, .7 * s, 1.2 * s], [.56 * s, .82 * s, s, .92 * s]) * (1 if ngoai else .90); PP[r] = np.stack([rr * np.sin(th), h + .01, rr * np.cos(th)], -1); UV_[r] = np.stack([np.linspace(0, 98, 21), 39 - h * .839 / U], -1)
    luoi(m, PP, TV if ngoai else TRONG['cam'], UV_ if ngoai else np.clip(UV_ * (.6, .6), 0, 22), dao=not ngoai)
dia(m, .54 * s, .03, TOI, 14)
for a_, r_1, w_ in ((20, .70, .20), (75, .82, .15), (140, .74, .17), (200, .60, .13), (320, .80, .18), (265, .72, .11)): i0 = len(m.v); x, z = r_1 * math.sin(math.radians(a_)), r_1 * math.cos(math.radians(a_)) * .8; thanh(m, (-w_, .05, 0), (w_, .05 + w_ * .5, .04), w_ * 1.3, .05, MEN['cam'].crop((0, 0, 40, 12)) if a_ % 40 else DATN); xoay_m(m, a_ * 1.7, x, z, i0)      # mảnh rơi quanh đáy
MH['chum_da_vo'] = m; moc('chum')

# ======================== vải mái, khung sạp ========================
_v = np.array(Image.open(G + '/gen_ai/ban_do/hoa/pho_da_do/ai/vai_kem.png').convert('RGBA').crop((0, 0, 256, 66))).astype(float); _L = lum(_v); _L = np.clip(_L / np.median(_L), .5, 1.6)
def vai_mau(c, g=.20): a = np.dstack([(np.array(c, float) * ((1 - g) + g * _L)[..., None]).clip(0, 255), np.full(_L.shape, 255.)]).astype(np.uint8); return Image.fromarray(np.concatenate([a, a[::-1]], 0)).crop((0, 0, 256, 118))
def diem_vai(nen_, chi, mep):                                                               # diềm vải răng cưa tròn, một đường chỉ
    d = np.zeros((14, 240, 4), np.uint8); x = np.arange(240); rc = 8 + np.round(4 * np.abs(np.sin(x * math.pi / 20))).astype(int)
    for r in range(14): d[r] = np.where((r < rc)[:, None], np.array((nen_ if r != 3 else chi) + (255,)), 0); d[r][r == rc - 1] = mep + (255,)
    return Image.fromarray(d)
VM_ = {'do': (vai_mau((188, 72, 50), .26), diem_vai((168, 56, 40), (236, 184, 84), (120, 36, 32)), (240, 200, 118)), 'kem': (vai_mau((240, 222, 178)), diem_vai((228, 204, 156), (178, 90, 56), (176, 144, 102)), (170, 72, 48)), 'vang': (vai_mau((226, 164, 62), .24), diem_vai((206, 142, 48), (250, 224, 150), (156, 98, 36)), (150, 62, 42)), 'cam': (vai_mau((208, 112, 66), .24), diem_vai((186, 94, 54), (246, 214, 140), (138, 62, 38)), (248, 222, 160))}
_a = np.array(aP_('huy_gom').resize((64, 64), Image.LANCZOS)); _hd = (_a[..., 3] > 128) & (lum(_a.astype(float)) < 165); _v, _u = np.mgrid[0:64, 0:64]; _r = np.abs(_u - 31.5) + np.abs(_v - 31.5); _kem = lum(_a.astype(float)) > 190; _nua = np.interp(np.arange(64), [14, 15, 16, 21, 22, 23.6, 24, 25, 27, 31, 40, 42, 45, 47, 48], [0, 6.5, 8.5, 8.5, 7.5, 6.5, 7, 9.5, 11.5, 13.6, 13.6, 12, 9.5, 7.5, 0])[:, None]; _than = (np.abs(_u - 31.5) <= _nua) & (_v >= 15) & (_v <= 47); _than[24:26] = False; HGOM = _than | ((_r > 28.9) & (_r < 31.9))      # hình thoi viền đơn, giữa là cái chum bụng tròn có một dải trống
def theu(tex, w, mau): o = lat2(tex, round(w / U) + 2, tex.height); b = np.zeros((*HGOM.shape, 4), np.uint8); b[HGOM] = (*mau, 255); hb = round(84 * tex.height / 97); b = Image.fromarray(b).resize((56, hb), Image.NEAREST); o.alpha_composite(b, (o.width // 2 - 28, max(0, (o.height - hb) // 2))); return o      # kéo dài theo dốc mái, nhìn từ máy quay ra đúng hình thoi
def khung_sap(k, w, mau, y0=4.95, y1=4.62):                                                 # gốc ở tâm: cột sau z = -2.2, cột trước z = 1.5; mái vải để lưới riêng
    m = M(at); v, d, t = VM_[mau]; mai_vai(m, -w - .15, w + .15, -2.35, y0, 1.65, y1, theu(v, 2 * w + .3, t), .24, 2, d, .72, .10); MH['mai_' + k] = m; m = M(at)
    for x in (-w, w):
        for z, y in ((-2.2, y0 - .1), (1.5, y1 - .1)): hop6(m, x - .13, x + .13, 0, y, z + .13, z - .13, GN, GNT); hop6(m, x - .22, x + .22, 0, .26, z + .22, z - .22, DTT, DTB); hop6(m, x - .15, x + .15, y, y + .24, z + .15, z - .15, GNN, GNS)
        hop6(m, x - .08, x + .08, y1 - .42, y1 - .28, 1.5, -2.2, GNT); thanh(m, (x, y1 - 1.1, 1.5), (x - math.copysign(.7, x), y1 - .36, 1.5), .10, .12, GN)
    for z, y in ((-2.2, y0 - .42), (1.5, y1 - .42)): hop6(m, -w - .3, w + .3, y, y + .14, z + .08, z - .08, GNN)
    return m
def ke_bac(m, x0, x1, bacs, khan=None):                                                     # kệ bậc: [(cao, z trước, z sau)] từ thấp tới cao; khăn phủ mặt trước bậc thấp
    for y, za, zb in bacs: hop6(m, x0, x1, y - .12, y, za, zb, GNN, GNS); hop6(m, x0 + .12, x1 - .12, 0 if (y, za, zb) == bacs[0] else bacs[0][0] - .1, y - .12, za - .10, za - .22, GNT); [hop6(m, x - .08, x + .08, 0, y - .1, za - .04, za - .20, GN) for x in np.linspace(x0 + .12, x1 - .12, 4)]
    y, za, _ = bacs[0]; [hop6(m, *sorted((e, e + math.copysign(.10, -e))), .1, y - .12, za - .1, bacs[-1][2] + .05, GNT) for e in (x0 + .12, x1 - .12)]
    if khan: xc = (x0 + x1) / 2; hop6(m, xc - 1.1, xc + 1.1, y - .66, y + .02, za + .04, za - .02, khan[0]); _qa(m, lat2(khan[1], 2.2 / U, 14), (xc - 1.1, y - 1.0, za + .045), (xc + 1.1, y - 1.0, za + .045), (xc + 1.1, y - .64, za + .045), (xc - 1.1, y - .64, za + .045), (0, 0, 1))
SO_LE = [0]
def bay(m, im, x, y, z, tl, day=.12): SO_LE[0] = (SO_LE[0] + 1) % 5; dun_khoi(m, im, day, x, y, z + day / 2 + .04 * SO_LE[0], tl, sau=True)      # so le 4 phân cho hai món chạm mép không nhấp nháy
def chong_bat(m, x, y, z, n, r=.26, t=(SU, SU2)): [tien(m, [(r * .5, y + i * .095), (r, y + i * .095 + .15), (r * .86, y + i * .095 + .15)], t[0], 14, 36, x, z) for i in range(n)]; dia(m, r * .86, y + (n - 1) * .095 + .10, t[1], 14, x, z)
cat_cot = lambda im, cs: [cat_(im.crop((u0, 0, u1, im.height))) for u0, u1 in zip(cs, cs[1:])]; AM, CHIM_ = cat_cot(aP('am_tra'), (0, 26, 58, 90, 132, 156)), cat_cot(aP('coi_chim'), (0, 30, 59, 83, 106, 131, 155)); THO_, BINH = (tach(aP(k)) for k in ('tho_dat', 'binh_vang')); print('am', [t.size for t in AM], 'tho', [t.size for t in THO_], 'chim', [t.size for t in CHIM_], 'binh', [t.size for t in BINH])
KDO, KNAU, KVANG = (VM_['do'][0], VM_['do'][1]), (vai_mau((132, 82, 54), .26), diem_vai((112, 68, 46), (236, 196, 110), (74, 46, 36))), (VM_['vang'][0], VM_['vang'][1])

# ---- sạp bát, ấm ----
w = SAP['bat'][2]; m = khung_sap('sap_bat', w, 'kem'); ke_bac(m, -3.9, 3.9, [(1.0, 1.15, .1), (1.68, .1, -.8), (2.36, -.8, -1.7)], KDO); g = np.random.default_rng(1); MS = [(SU, SU2), (phang((236, 222, 192)), SU2), (phang((206, 182, 140)), phang((170, 146, 108)))]
for i, x in enumerate(np.linspace(-3.4, 3.4, 9)): chong_bat(m, x, 1.68, -.35, int(g.integers(4, 9)), .30, MS[i % 3])
for i, x in enumerate((-3.3, -2.35, -1.5, -.6, .4, 1.4, 2.4, 3.3)): gom(m, x, -1.25, (.36, .30, .34, .28)[i % 4], ('hu', 'lo', 'vai', 'hu')[i % 4], ('kem', 'xanh', 'nau', 'kem', 'vang', 'den')[i % 6], 2.36, 12)
for i, (x, t) in enumerate(zip((-3.1, -1.75, -.4, 1.25, 2.9), [0, 1, 3, 2, 4])): bay(m, AM[t % len(AM)], x, 1.0, .66, .86, .30)
chong_bat(m, 2.08, 1.0, .5, 3, .24, MS[0]); MH['sap_bat'] = m
# ---- sạp thỏ đất, còi chim ----
w = SAP['tho'][2]; m = khung_sap('sap_tho', w, 'vang'); ke_bac(m, -3.9, 3.9, [(1.0, 1.15, .1), (1.68, .1, -.8), (2.36, -.8, -1.7)], KDO)
for i, x in enumerate(np.linspace(-3.3, 3.3, 7)): bay(m, THO_[i % len(THO_)], x, 1.68, -.40, .56, .34)
for i, x in enumerate(np.linspace(-3.4, 3.4, 9)): bay(m, CHIM_[i % len(CHIM_)] if i % 4 else ImageOps.mirror(CHIM_[i % len(CHIM_)]), x, 1.0, .60, .84, .24)
for i, x in enumerate(np.linspace(-3.0, 3.0, 6)): bay(m, ImageOps.mirror(THO_[(i + 1) % len(THO_)]), x, 2.36, -1.25, .64, .36)
MH['sap_tho'] = m
# ---- sạp hạt giống ----
def hat_qua(c0, c1, r0=1.6, r1=2.4, n=900, s=70):                                          # mặt giỏ hạt: hạt tròn chen nhau
    g = np.random.default_rng(5); a = np.zeros((s, s, 3)); a[:] = np.array(c0) * .5; v, u = np.mgrid[0:s, 0:s]
    for _ in range(n): x, y, r = g.uniform(0, s), g.uniform(0, s), g.uniform(r0, r1); d = np.hypot(u - x, v - y); c = np.array(c0) + (np.array(c1) - np.array(c0)) * g.random(); k = d < r; a[k] = c; a[(d >= r - 1) & k] *= .78
    return YS(a)
HAT = [hat_qua(*c) for c in (((226., 180, 78), (244., 206, 112)), ((150., 40, 38), (180., 64, 48)), ((110., 134, 62), (140., 160, 84)), ((54., 44, 48), (84., 70, 68)), ((214., 190, 140), (236., 216, 172)), ((196., 124, 54), (220., 150, 78)))]
_g = np.array((190., 142, 84)) * (1 + .16 * ((np.arange(40)[:, None] // 3 + np.arange(120)[None] // 5) % 2) - .08)[..., None]; DAN_ = YS(_g); BB, BB2 = phang((206, 178, 126)), phang((186, 156, 104))
def gio(m, x, z, s, tex, y=0.): tien(m, [(.36 * s, y), (.48 * s, y + .40 * s), (.54 * s, y + .48 * s), (.54 * s, y + .56 * s), (.46 * s, y + .54 * s)], DAN_, 16, 110, x, z); tien(m, [(.48 * s, y + .50 * s), (.30 * s, y + .64 * s), (0, y + .70 * s)], tex, 14, 60, x, z)
def bao(m, x, z, s, tex, y=0., t=BB): tien(m, [(.40 * s, y), (.56 * s, y + .16 * s), (.58 * s, y + .62 * s), (.50 * s, y + .92 * s), (.60 * s, y + 1.0 * s), (.60 * s, y + 1.08 * s), (.46 * s, y + .96 * s)], t, 16, 80, x, z); tien(m, [(.50 * s, y + .96 * s), (.30 * s, y + 1.10 * s), (0, y + 1.16 * s)], tex, 14, 60, x, z)
w = SAP['hat'][2]; m = khung_sap('sap_hat', w, 'cam'); ke_bac(m, -3.7, 3.7, [(.82, 1.15, .05), (1.42, .05, -1.0)], KNAU)
for i, x in enumerate(np.linspace(-3.0, 3.0, 6)): gio(m, x, .60, .92, HAT[i % 6], .82); gio(m, x + .02, -.48, .92, HAT[(i + 3) % 6], 1.42)
CKE = toi(aB_('chum_ke'), (1.08, 1.02, .92)); CTAO = aB_('chuoi_tao')
for i, x in enumerate((-3.2, -1.9, -.6, .7, 2.0, 3.3)): t = CKE if i % 3 else CTAO; h = t.height * U * DOC * .36; dun_khoi(m, t, .18, x, 4.06 - h, -2.0, .36, sau=True)
MH['sap_hat'] = m; m = M(at); [bao(m, x, z, s, HAT[t], 0, b) for x, z, s, t, b in ((0, 0, .95, 0, BB), (1.15, .15, .88, 4, BB2), (.5, .95, .74, 1, BB))]; MH['bao_hat'] = m
# ---- sạp cháo kê niêu đất ----
w = SAP['chao'][2]; m = khung_sap('sap_chao', w, 'do'); CHAO = phang((242, 214, 132))
for x in (-2.55, -.75):                                                                    # hai bếp lò đất, trên đặt niêu to đang sôi
    tien(m, [(.74, 0), (.78, .10), (.72, .62), (.66, .80), (.52, .82)], DATN, 20, 140, x, .35); hop6(m, x - .27, x + .27, .10, .46, 1.12, .8, THAN_); hop6(m, x - .35, x + .35, .44, .54, 1.15, .8, DTB); tien(m, [(.36, .74), (.62, .92), (.70, 1.22), (.62, 1.44), (.70, 1.50), (.70, 1.58), (.60, 1.58), (.56, 1.44)], men_('nau2', 34), 20, 120, x, .35); dia(m, .60, 1.46, CHAO, 18, x, .35)
    for e in (-1, 1): hop6(m, *sorted((x + e * .68, x + e * .88)), 1.28, 1.38, .45, .25, DATN)
thanh(m, (-2.35, 1.48, .45), (-1.8, 2.15, .15), .07, .07, LGO2); ke_bac(m, .55, 3.75, [(1.02, 1.15, -.1), (1.72, -.1, -.95)], KNAU)
for i, x in enumerate((.95, 1.75, 2.55, 3.35)): gom(m, x, .62, .30, 'vai', ('nau2', 'cam', 'nau', 'nau2')[i], 1.02, 14); (i % 2 == 0) and tien(m, [(.29, 1.42), (.30, 1.47), (.10, 1.54), (.08, 1.62), (0, 1.63)], DATN, 14, 50, x, .62)
for i, x in enumerate((1.0, 1.65, 2.3, 2.95, 3.45)): chong_bat(m, x, 1.72, -.5, (5, 7, 4, 6, 5)[i], .25)
MH['sap_chao'] = m; m = M(at)                                                                # bàn thấp, hai bát cháo
hop6(m, -1.15, 1.15, .92, 1.04, .62, -.62, GNN, GNS); [hop6(m, x - .09, x + .09, 0, .94, z + .09, z - .09, GN) for x in (-.9, .9) for z in (.42, -.42)]; hop6(m, -.9, .9, .30, .40, .05, -.05, GNT)
for x, z in ((-.5, .1), (.55, -.12)): tien(m, [(.14, 1.04), (.29, 1.24), (.25, 1.24)], SU, 14, 40, x, z); dia(m, .25, 1.20, CHAO, 12, x, z)
MH['ban_an'] = m; m = M(at); hop6(m, -1.1, 1.1, .52, .64, .22, -.22, GNN, GNS); [hop6(m, x - .08, x + .08, 0, .54, z + .07, z - .07, GN) for x in (-.85, .85) for z in (.12, -.12)]; hop6(m, -.85, .85, .22, .32, .04, -.04, GNT); MH['ghe_bang'] = m
# ---- sạp vải: cuộn vải trên kệ, vải treo sào sau ----
MV = [(208, 116, 60), (226, 172, 72), (96, 118, 146), (236, 218, 176), (170, 64, 50), (132, 142, 88), (142, 92, 62)]; VC_ = [vai_mau(c, .30) for c in MV]
def cuon(m, x, y, z, k, L=.95, r=.17):                                                      # súc vải cuộn nằm, đầu cuộn thấy vòng
    i0 = len(m.v); tien(m, [(r, -L / 2), (r, L / 2)], VC_[k].crop((0, 0, 120, 24)), 12, 60); dia(m, r, L / 2, YS(np.array(MV[k]) * 1.12 * np.ones((20, 20, 1))), 10); dia(m, r * .4, L / 2 + .01, LGO, 8)
    for i in range(i0, len(m.v)): q, n = m.v[i], m.n[i]; m.v[i] = np.array((q[0] + x, y + r - q[2], q[1] + z)); m.n[i] = (n[0], -n[2], n[1])
w = SAP['vai'][2]; m = khung_sap('sap_vai', w, 'kem'); ke_bac(m, -3.9, 3.9, [(1.0, 1.15, -.05), (1.72, -.05, -1.0)], KNAU); g = np.random.default_rng(3)
for y, z in ((1.0, .52), (1.72, -.55)):
    x = -3.55
    for lop in range(6):
        k0 = int(g.integers(7))
        for t, n in ((0, 3), (1, 2)):
            for i in range(n): cuon(m, x + i * .36 + t * .18, y + t * .30, z + g.uniform(-.04, .04), (k0 + i + 2 * t + lop) % 7)
        x += 1.26
MH['sap_vai'] = m; m = M(at)                                                                 # bốn dải vải treo, lay theo gió
for i, (x, k) in enumerate(((-2.9, 0), (-1.0, 2), (1.0, 1), (2.9, 5))):
    t = lat2(VC_[k], 34, 42).copy(); a = np.array(t).astype(float); a[..., :3] *= (1 + .08 * np.sin(np.arange(34) / 34 * 6 * math.pi))[None, :, None]; a[36:39, :, :3] = np.array(MV[(k + 3) % 7]); a[-1:, :, :3] *= .7; t = Image.fromarray(a.clip(0, 255).astype(np.uint8)); i0 = len(m.v)
    for r in range(4): y1_, y0_ = 4.44 - r * .52, 4.44 - (r + 1) * .52; h = t.height / 4; _qa(m, t.crop((0, round(r * h), 34, round((r + 1) * h))), (x - .72, y0_, -1.9), (x + .72, y0_, -1.9), (x + .72, y1_, -1.9), (x - .72, y1_, -1.9), (0, 0, 1))
    vai_rung(m, i0, lambda p: .16 * (4.44 - p[1]) / 2.1)
MH['vai_treo'] = m
# ---- sạp bình men vàng ----
w = SAP['binh'][2]; m = khung_sap('sap_binh', w, 'vang'); ke_bac(m, -3.9, 3.9, [(.82, 1.15, .1), (1.44, .1, -.85)], KDO)
for i, x in enumerate(np.linspace(-3.3, 3.3, 7)): bay(m, BINH[i % len(BINH)], x, 1.44, -.36, (.58, .50, .60)[i % 3], .40)
for i, x in enumerate((-3.35, -2.4, -1.45, -.5, .5, 1.45, 2.4, 3.35)): gom(m, x, .62, (.36, .32, .38, .30)[i % 4], ('hu', 'lo', 'vai', 'lo')[i % 4], ('vang', 'vang', 'cam', 'vang', 'kem')[i % 5], .82, 16)
MH['sap_binh'] = m; m = M(at); gom(m, 0, 0, .56, 'lo', 'vang', n=18); gom(m, 1.0, .35, .42, 'hu', 'vang', n=16); MH['binh_to'] = m
m = M(at); [hop6(m, x - .55, x + .55, y, y + .72, z + .45, z - .45, GNS, GNN) or hop6(m, x - .58, x + .58, y + .56, y + .66, z + .48, z - .48, GNT) for x, y, z in ((0, 0, 0), (1.25, 0, .1), (.55, .72, 0))]; MH['thung_go'] = m; moc('sap')

# ======================== nhà hang trong vách, đồ treo (dùng lại từ Phố Bậc Thang) ========================
_m = aS_('mat_hang'); w, h = _m.size; v, u = np.mgrid[0:h, 0:w]; TRG = np.where(v < 82, ((u - 90) / 65.) ** 2 + ((v - 82) / 64.) ** 2 < 1, np.abs(u - 90) < 65); _a = np.array(_m); vong = _a.copy(); vong[TRG] = 0; vong[~nd.binary_erosion(np.pad(_a[..., 3] > 128, ((0, 1), (0, 0)), 'edge'), iterations=1)[:-1]] = 0; ruot = _a.astype(float); ruot[~nd.binary_dilation(TRG, iterations=2)] = 0
_x = np.abs(ruot[..., 0] - ruot[..., 2]) < 26; ruot[_x, :3] = ruot[_x, :3] * np.array((1.16, 1.03, .80)); vong = vong.astype(float); _x = np.abs(vong[..., 0] - vong[..., 2]) < 26; vong[_x, :3] = vong[_x, :3] * np.array((1.12, 1.02, .82)); vong[..., :3] *= 1.08; k_ = [nho_(Image.fromarray(i.clip(0, 255).astype(np.uint8)), .72) for i in (vong, ruot)]
m = M(at); dun_khoi(m, k_[0], 1.6, 0, 0, 0, 1.); dun_khoi(m, k_[1], .12, 0, 0, -.55, 1.); hop6(m, -1.05, 1.05, 0, .12, .16, -.55, DTB, DTN); MH['nha_hang'] = m; print('nha hang', round(k_[0].width * U, 2), round(k_[0].height * U * DOC, 2))
VC = toi(van_hem(), (1.0, .96, .90)); VX_ = Vach([VC], (206., 160, 100), 23); m = M(at)
for x, y, ds in [(x, YT, V2) for x in (-42.4, -25.8, -11.6, 0., 11.4, 25.4, 42.6)] + [(x, 0, V1) for x in (-41.2, 41.4, -47.6, 48.)]:      # gờ đá cột nhô khỏi vách đất
    zv = tai_x(ds, x); r = rng.uniform(.75, 1.1); VX_.cot(m, x, zv + .15, r, HT * rng.uniform(.66, .92), y, False); VX_.cot(m, x + rng.choice((-1, 1)) * rng.uniform(1.1, 1.5), zv + .25, r * .72, HT * rng.uniform(.30, .56), y, False)
MH['cot_vach'] = m; m = M(at); hop6(m, -.62, .62, 0, 1.35, .62, -.62, toi(GT1, (.96, .90, .82)), DTB); hop6(m, -.76, .76, 1.35, 1.58, .76, -.76, DTB, DTN); hop6(m, -.40, .40, 1.58, 1.66, .40, -.40, THAN_); MH['ong_khoi'] = m
def day_treo(k, ims, buoc, tl):
    m = M(at); n = len(ims); L = (n - 1) * buoc / 2 + .75; hop6(m, -L, L, 3.52, 3.66, .07, -.07, GNN); [hop6(m, e * (L - .28) - .07, e * (L - .28) + .07, 3.50, 3.64, .06, -.9, GN) for e in (-1, 1)]
    for i, im in enumerate(ims): i0 = len(m.v); h = im.height * U * DOC * tl; dun_khoi(m, im, .22, (i - (n - 1) / 2) * buoc, 3.60 - h, .16, tl, sau=False); vai_rung(m, i0, lambda p: .10 * max(0, 3.6 - p[1]) / h)
    MH[k] = m
day_treo('day_tao', [CTAO, ImageOps.mirror(CTAO)], .92, .50); day_treo('day_ke', [CKE, ImageOps.mirror(CKE), CKE], 1.22, .44)

# ======================== bồn cây, cây, đèn, cờ ========================
_n = np.random.default_rng(9); RT, HT_ = 1.95, .80; m = M(at); tien(m, [(RT + .12, 0), (RT + .10, .16), (RT, .20), (RT - .02, HT_ - .16), (RT + .10, HT_ - .12), (RT + .10, HT_), (RT - .40, HT_), (RT - .42, HT_ - .2)], gach(480, 26, (188, 172, 142), 12, 34, 6), 32, 380); DATB = YS(np.array((158., 112, 68)) * (1 + .07 * np.kron(_n.standard_normal((60, 60)), np.ones((2, 2))))[..., None]); dia(m, RT - .40, HT_ - .16, DATB, 24); g = np.random.default_rng(12)
for _ in range(22): a, r = g.uniform(0, 6.28), g.uniform(.5, 1.4); x, z, s = r * math.sin(a), r * math.cos(a), g.uniform(.06, .10); hop6(m, x - s, x + s, HT_ - .15, HT_ - .11, z + s * .7, z - s * .7, (phang((214, 176, 66)), phang((166, 146, 62)), phang((190, 96, 40)))[int(g.integers(3))])      # lá vàng rụng
MH['bon_cay'] = m; khoi('tao_tau', aT_('tao_tau3'), 26, 5, 1.10, .28); khoi('hong_lon', aT_('cay_hong2'), 26, 5, 1.08, .28)
khoi('cay_hong', aT_('cay_hong2'), 26, 5, 1.0, .28); khoi('cay_hong_n', ImageOps.mirror(aT_('cay_hong2')), 26, 5, .92, .28); khoi('trac_bach', aT_('trac_bach'), 22, 5, .86, .22); khoi('trac_bach_n', ImageOps.mirror(aT_('trac_bach')), 22, 5, .72, .22)
_l = toi(aT_('co_lau'), (1.02, .96, .84)); khoi('co_lau', _l, 10, 4, .62, .55); khoi('co_lau_n', ImageOps.mirror(_l), 10, 4, .48, .55); khoi('bui_cam', toi(aT_('bui_cam'), (1.12, 1.0, .72)), 12, 4, .56, .3); khoi('bui_cam_n', toi(ImageOps.mirror(aT_('bui_cam')), (1.12, 1.0, .72)), 12, 4, .44, .3)
khoi('co_kho', toi(CAYN[1], (.94, .88, .66)), 10, 4, 1.15, .35); khoi('co_kho_n', toi(CAYN[2], (.92, .88, .68)), 8, 3, 1.05, .35); _c = np.array(aP_('chum_vo')); _m = _c[..., :3].astype(int); _c[(np.ptp(_m, axis=2) < 14) & (_m.sum(2) > 300) & (np.arange(len(_c))[:, None] > 70)] = 0; khoi('chum_vo', cat_(Image.fromarray(_c)), 16, 4, .74, .10)      # bỏ bóng xám dính trong ảnh, bóng thật do đèn đổ
khoi_da('da_to_n', [(0, 0, 1.2, 1.25), (-1.4, .4, .9, .8), (1.0, .9, .6, .5)], 7); khoi_da('da_nho', [(0, 0, .62, .6), (.8, .25, .36, .34)], 4)
_l = toi(aB_('day_leo'), (1.10, 1.02, .86)); HL = _l.height * U * DOC
for k, im, tl in (('day_leo', _l, .72), ('day_leo_n', ImageOps.mirror(_l), .56)):            # câu kỷ dại rủ từ mép trên xuống mặt vách
    m = M(at); phong_m(m, im, 9, 4); h = HL * tl; m.v = [np.asarray(p) * tl for p in m.v]; m.v = [p + np.array((0, .42 - h, 0)) for p in m.v]; vai_rung(m, 0, lambda p: .12 * max(0, .1 - p[1]) / h); MH[k] = m
m = M(at); hop6(m, -.42, .42, 0, .26, .42, -.42, DTT, DTB); hop6(m, -.20, .20, .26, .92, .20, -.20, DTB); hop6(m, -.38, .38, .92, 1.06, .38, -.38, DTB, DTN); hop6(m, -.28, .28, 1.06, 1.54, .28, -.28, phang((255, 214, 128)))
for a in (-1, 1): [hop6(m, a * .28 - .05, a * .28 + .05, 1.06, 1.54, b * .28 + .05, b * .28 - .05, DTB) for b in (-1, 1)]
hop6(m, -.50, .50, 1.54, 1.70, .50, -.50, DTT, DTB); hop6(m, -.30, .30, 1.70, 1.86, .30, -.30, DTB, DTN); hop6(m, -.10, .10, 1.86, 2.04, .10, -.10, DTN); MH['den_da'] = m; _h = np.array(aP_('huy_gom')); _h[..., 3] = np.where((_h[..., 3] > 128) & (lum(_h.astype(float)) < 150), 255, 0)
cot_co('co_gom', la_co((240, 214, 142), (166, 84, 48), Image.fromarray(_h)), 5.4, .44); den_doi('den_doi'); moc('cay')
