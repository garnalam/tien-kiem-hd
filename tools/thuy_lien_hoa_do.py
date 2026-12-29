# Phần đồ 3D của tools/thuy_lien_hoa.py: mặt đảo, bờ đất, cầu ván, đình tám mái, sen, tú cầu, lau sậy, cột đèn, nhà sàn, thuyền nan.
moc('bat dau do')
class _A: n = 1.
# ======================== mặt đảo phẳng, bãi bùn thoải xuống nước ========================
mb = M(_A()); uv_ = lambda x, z: ((x + W0 / 2) / W0, (z + D0 / 2) / D0)
def tam3(*q):                                                                                # tam giác nằm ngang, tự quay mặt lên trên
    (a, b, c_) = q
    if (b[0] - a[0]) * (c_[2] - a[2]) - (b[2] - a[2]) * (c_[0] - a[0]) > 0: b, c_ = c_, b
    for p in (a, b, c_): mb.v.append(np.array(p, float)); mb.t.append(uv_(p[0], p[2])); mb.n.append((0, 1, 0))
def vanh(R):                                                                                  # các vòng lồng nhau: [(điểm (x, z), cao)]
    for (A, ya), (B, yb) in zip(R, R[1:]):
        for i in range(len(A)):
            j = (i + 1) % len(A); a, b, c_, d = (A[i][0], ya, A[i][1]), (A[j][0], ya, A[j][1]), (B[j][0], yb, B[j][1]), (B[i][0], yb, B[i][1]); tam3(a, b, c_); tam3(a, c_, d)
for v in DAO + [TAM]: O_ = bau(*v, n=160); vanh([([(v[0] + (x - v[0]) * k, v[1] + (z - v[1]) * k) for x, z in O_], -.002) for k in (0.001, .5, 1)])
for v in BAI: vanh([([(v[0], v[1])] * 120, -.002)] + [(bau(*v, t=t, le=.08, n=120), y) for t, y in ((-3, -.002), (-1.6, -.01), (-1.05, -.09), (-.5, -.21), (0, -.34), (.7, -.52))])
for q, e in zip(BUN_CANH, (-1, 1)):
    C_ = (e * 56, -23.); vanh([([C_] * len(q), .0)] + [([(C_[0] + (x - C_[0]) * k, C_[1] + (z - C_[1]) * k) for x, z in q], y) for k, y in ((.86, .0), (.94, -.14), (1., -.34), (1.05, -.6))])
XB = np.arange(-72, 72.1, 1.5)
for a, b in zip(XB, XB[1:]):
    za, zb = float(bac_z(a)), float(bac_z(b))
    for s0, s1 in ((0, .3), (.3, 1)): p = [(a, 0, za + (-64 - za) * s0), (b, 0, zb + (-64 - zb) * s0), (b, 0, zb + (-64 - zb) * s1), (a, 0, za + (-64 - za) * s1)]; tam3(*p[:3]); tam3(p[0], p[2], p[3])
mb.save(OUT + 'bai_cat.obj'); moc(f'mat dat {len(mb.v) // 3} tam giac')
# ---- bờ đất quanh đảo: cỏ rủ, đất cam nâu lẫn đá, chân sẫm ----
_r = np.random.default_rng(14); _w = 512; BO = np.zeros((26, _w, 4)); BO[..., 3] = 255; _k = 1 + .05 * np.round(nd.gaussian_filter1d(_r.standard_normal((26, _w)), 3, axis=1, mode='wrap') * 6) / 2
BO[..., :3] = np.array([(228, 170, 104), (206, 146, 86), (176, 116, 70), (128, 82, 56)])[np.digitize(np.arange(26), (9, 14, 19))][:, None] * _k[..., None]
BO = Image.fromarray(BO.clip(0, 255).astype(np.uint8)); _d = ImageDraw.Draw(BO)
for x in range(0, _w - 12, 13): w = int(_r.integers(7, 12)); y = int(_r.integers(7, 15)); _d.ellipse([x, y, x + w, y + w * .6], fill=(120, 78, 54)); _d.ellipse([x, y, x + w - 1, y + w * .6 - 2], fill=((240, 190, 128), (216, 196, 168), (222, 162, 100))[int(_r.integers(3))])
_a = np.array(BO); _m = 3 + (2.4 + 2.2 * np.sin(np.arange(_w) * 2 * math.pi / 32) + _r.integers(-1, 3, _w)).astype(int); _cg = co(26, _w) * np.array((1.38, 1.36, 1.06))
for x in range(_w): _a[:_m[x], x, :3] = _cg[:_m[x], x].clip(0, 255); _a[_m[x], x, :3] = _a[_m[x], x, :3] * .55
BO = Image.fromarray(_a); m = M(at)
def bo_dat(ds, kin=True):
    Q = np.array(ds + ds[:1] if kin else ds, float); T = np.gradient(Q, axis=0)
    if kin: T[0] = T[-1] = Q[1] - Q[-2]
    T /= np.hypot(T[:, 0], T[:, 1])[:, None]; N_ = np.stack([T[:, 1], -T[:, 0]], -1); s = np.concatenate(([0], np.cumsum(np.hypot(*np.diff(Q, axis=0).T)))) / U; c0 = 0
    while c0 < len(Q) - 1:
        c1 = c0 + 1
        while c1 < len(Q) - 1 and s[c1 + 1] - s[c0] < 510: c1 += 1
        P_ = np.zeros((4, c1 - c0 + 1, 3)); uv = np.zeros((4, c1 - c0 + 1, 2))
        for r, (o, y, v) in enumerate(((.20, -.95, 25), (.12, -.42, 17), (.10, -.10, 5), (-.05, .004, 0))):
            for j, i in enumerate(range(c0, c1 + 1)): P_[r, j] = (Q[i, 0] + N_[i, 0] * o, y, Q[i, 1] + N_[i, 1] * o); uv[r, j] = (s[i] - s[c0], v)
        luoi(m, P_[:, ::-1], BO, uv[:, ::-1]); c0 = c1
for v in DAO + [TAM]: bo_dat(bau(*v, n=160))
bo_dat([(x, float(bac_z(x))) for x in np.arange(72, -72.1, -.75)], False); MH['bo_dat'] = m

# ======================== cầu ván ========================
_r = np.random.default_rng(3); VAN_ = []
for i in range(7): g0 = np.repeat(nd.gaussian_filter1d(_r.standard_normal((8, 150)), 9, axis=1), 2, 0)[:18].T if False else None; k = 1 + _r.uniform(-.09, .08) + .05 * np.sign(nd.gaussian_filter(_r.standard_normal((150, 18)), (14, .7))) ; a = np.array((224., 168, 112)) * k[..., None]; a[:, 0] *= .55; a[:, 1] *= 1.10; a[:, -1] *= .72; a[4:6, 8:10] *= .45; a[-7:-5, 8:10] *= .45; VAN_.append(Image.fromarray(np.dstack([a.clip(0, 255), np.full((150, 18), 255.)]).astype(np.uint8)))
def cau_van(k, a, b, w):
    m = M(at); L = math.dist(a, b); goc = -math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])); x = -L / 2; j = 0
    while x < L / 2 - .05: x1 = min(L / 2, x + .74); ra = _r.uniform(.0, .10); t = VAN_[(j * 3 + j // 5) % 7].resize((18, round((w + .1) / U)), 0); hop6(m, x + .02, x1 - .02, -.12, .045 + _r.uniform(0, .02), w / 2 + ra, -w / 2 - _r.uniform(0, .1), GO_D, t, GO_D); x = x1; j += 1
    for e in (-1, 1):
        z = e * (w / 2 - .12); hop6(m, -L / 2, L / 2, -.40, -.12, z + .12, z - .12, GO_T); X = np.linspace(-L / 2 + .15, L / 2 - .15, max(2, round(L / 2.7) + 1))
        for x in X: tru_go(m, x, e * (w / 2 + .06), 1.02, .15)
        for p, q in zip(X, X[1:]): day_vong(m, (p, .88, e * (w / 2 + .06)), (q, .88, e * (w / 2 + .06)), .22); day_vong(m, (p, .50, e * (w / 2 + .06)), (q, .50, e * (w / 2 + .06)), .18, .04)
    xoay_m(m, goc, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, 0); MH[k] = m
for i, q in enumerate(CAU): cau_van(f'cau_{i}', *q)
moc('cau')

# ======================== đình tám cạnh ========================
YD = .42; KZ = DINH[3] / DINH[2]; G8 = [math.pi / 8 + i * math.pi / 4 for i in range(9)]; d8 = lambda R, i: (R * math.sin(G8[i % 8]), R * math.cos(G8[i % 8]) * KZ)
def tien8(m, prof, tex, phang_=False):
    prof = np.array(prof, float); s = np.concatenate(([0], np.cumsum(np.hypot(*np.diff(prof, axis=0).T)))) / U
    for i in range(8):                                                                       # từng mặt một để cạnh sắc
        P = np.zeros((len(prof), 2, 3)); uv = np.zeros((len(prof), 2, 2))
        for r, (R, y) in enumerate(prof):
            for c_ in (0, 1): x, z = d8(R, i + c_); P[r, c_] = (x, y, z); uv[r, c_] = ((x / U + tex.width / 2, z / U + tex.height / 2) if phang_ else (min(tex.width - 1, c_ * 2 * R * math.sin(math.pi / 8) / U), max(0, tex.height - 1 - s[r])))
        luoi(m, P, tex, uv)
_g = 172; _y, _x = np.mgrid[0:_g, 0:_g] - _g / 2; _d = np.max([np.abs(_x * math.cos(a) + _y / KZ * math.sin(a)) for a in np.arange(4) * math.pi / 4], 0); _th = np.floor((np.arctan2(_y, _x) + math.pi) / (math.pi / 8)).astype(int); _vg = np.floor(_d / 15).astype(int); SD8 = np.array((214., 208, 196)) * (1 + np.random.default_rng(6).uniform(-.06, .05, (20, 40))[_vg % 20, _th % 40])[..., None]
SD8[(_d % 15) < 1] *= .72; _t2 = (np.arctan2(_y, _x) + math.pi) / (math.pi / 8); SD8[(np.abs(_t2 - np.round(_t2)) * _d * .39 < .8) & (_d > 15)] *= .78; SD8[np.abs(_d - 32) < 1.6] = (112, 138, 190); SD8 = Image.fromarray(np.dstack([SD8.clip(0, 255), np.full((_g, _g), 255.)]).astype(np.uint8))
_hs = Image.open(AI9 + 'huy_sen.png').convert('RGBA').resize((60, 60), Image.LANCZOS); _b = np.array(_hs); _b[..., 3] = np.where(_b[..., 3] > 120, 255, 0); _hs = Image.fromarray(_b); SD8.paste(_hs, (56, 56), _hs)
m = M(at); tien8(m, [(3.62, -.05), (3.62, .14), (3.5, .16), (3.5, YD - .10), (3.58, YD - .08), (3.58, YD)], lat2(DAB, 128, 64)); tien8(m, [(3.58, YD), (.02, YD)], SD8, True)
_zn = d8(3.58, 0)[1]; hop6(m, -1.25, 1.25, 0, .28, _zn + .42, _zn - .1, DAN_); hop6(m, -1.35, 1.35, 0, .14, _zn + .84, _zn + .3, DAN_)
for i in range(8):
    p, q = np.array(d8(3.28, i)), np.array(d8(3.28, i + 1)); c_ = (p + q) / 2; L = float(np.hypot(*(q - p)))
    if abs(c_[0]) < .3 and c_[1] > 0: continue                                              # chừa bậc phía nam
    i0 = len(m.v); K_ = .66; lan_can(m, (-L / 2 / K_, 0), (L / 2 / K_, 0), 'x'); m.v[i0:] = [np.asarray(v) * K_ + (0, YD, 0) for v in m.v[i0:]]; xoay_m(m, -math.degrees(math.atan2(q[1] - p[1], q[0] - p[0])), *c_, i0)
COT_D = toi(GO_S, (1.30, .96, .86))
for i in range(8):
    x, z = d8(2.86, i); hop6(m, x - .24, x + .24, YD, YD + .22, z + .24, z - .24, DAN_); hop6(m, x - .13, x + .13, YD + .22, 4.0, z + .13, z - .13, COT_D); [hop6(m, x - .17, x + .17, y, y + .1, z + .17, z - .17, DONG) for y in (YD + .5, 3.3)]
    p, q = np.array(d8(2.86, i)), np.array(d8(2.86, i + 1))
    for y, d in ((3.86, .2), (3.42, .12)): thanh(m, (p[0], y, p[1]), (q[0], y, q[1]), .13, d, GO_X)
for i in (0, 7, 1, 6): x, z = d8(3.9, i); den_treo(m, x, 3.72, z, .52, .1, .12)
i0 = len(m.v); tien(m, [(.26, 0), (.20, .1), (.14, .5), (.62, .58), (.64, .68), (0, .68)], VG2, 14, 60); tien(m, [(.10, .68), (.16, .74), (.15, .86), (.05, .92), (0, .96)], phang((240, 240, 236)), 10, 20, -.12, -.05); [tien(m, [(.05, .68), (.07, .76), (0, .76)], phang((150, 176, 214)), 8, 10, x, z) for x, z in ((.22, .16), (.3, -.14), (-.32, .26))]
for a in (.2, 1.5, 2.9, 4.4): tien(m, [(.22, 0), (.26, .16), (.24, .36), (0, .38)], DAB, 10, 40, 1.15 * math.cos(a), 1.05 * math.sin(a))
m.v[i0:] = [np.asarray(v) + (0, YD, -.2) for v in m.v[i0:]]; MH['dinh'] = m                    # bàn trà, bốn ghế đá
MD = Image.open(AIL + 'mai_dinh.png').convert('RGBA').resize((128, 128), Image.LANCZOS); _a = np.array(MD); _a[..., 3] = np.where(_a[..., 3] > 90, 255, 0); MD = Image.fromarray(_a); m = M(at); YE, RH_, RM = 3.92, 3.15, 4.75; R_, C = 12, 9
for i in range(8):
    P = np.zeros((R_, C, 3)); uv = np.zeros((R_, C, 2)); A, B = np.array(d8(1, i)), np.array(d8(1, i + 1))
    for r in range(R_):
        v = r / (R_ - 1); py = 250 - v * 249; hw = np.interp(py, [0, 208], [15.5, 123]) if py < 208 else 125
        for c_ in range(C): u = 2 * c_ / (C - 1) - 1; R = RM * (1 - v) + .10 * v + .22 * abs(u) ** 3 * (1 - v) ** 2; q = A + (B - A) * (u + 1) / 2; P[r, c_] = (q[0] * R, YE + RH_ * (.42 * v + .58 * v * v) + .42 * abs(u) ** 3 * (1 - v) ** 2.4, q[1] * R); uv[r, c_] = ((128 + u * hw) / 2, py / 2)
    luoi(m, P, MD, uv); P2 = np.stack([P[0] - (0, .16, 0), P[0]]); luoi(m, P2, lat2(GO_X, 128, 8), np.stack([np.stack([np.linspace(0, 90, C), np.full(C, 6.)], -1), np.stack([np.linspace(0, 90, C), np.zeros(C)], -1)]))
tien(m, [(.36, YE + RH_ - .22), (.42, YE + RH_), (.30, YE + RH_ + .12), (.16, YE + RH_ + .2), (.30, YE + RH_ + .42), (.32, YE + RH_ + .6), (.14, YE + RH_ + .84), (.05, YE + RH_ + 1.3), (0, YE + RH_ + 1.34)], phang((232, 228, 214)), 12, 60); MH['mai_dinh'] = m; moc('dinh')

# ======================== sen: lá khổng lồ nổi, lá vươn, hoa ========================
LA4 = [Image.open(AIL + f'la_sen_{i}.png').convert('RGBA') for i in (1, 2, 3, 4)]; LAT = {}
def la_(k, d):
    if (k, d) not in LAT: im = LA4[k].crop((8, 8, 124, 124)).resize((d, d), Image.LANCZOS); a = np.array(im); a[..., 3] = np.where(a[..., 3] > 128, 255, 0); LAT[k, d] = Image.fromarray(a)
    return LAT[k, d]
SN = a9('sen_cat'); SN = SN.crop((0, 0, 64, 96)); SN = SN.crop(SN.getbbox()); SN = np.array(SN.resize((30, round(30 * SN.height / SN.width)), Image.LANCZOS)); SN[..., 3] = np.where(SN[..., 3] > 120, 255, 0); SN = Image.fromarray(SN); SNT = toi(SN, (1.04, 1.28, 1.16))
def la_noi(m, k, d, x, z, q, y): im = la_(k, d); w = d * U / 2; i0 = len(m.v); _qa(m, im, (-w, y, w), (w, y, w), (w, y, -w), (-w, y, -w), (0, 1, 0)); xoay_m(m, q * 90, x, z, i0)
def la_vuon(m, k, d, x, z, q, h, g):                                                              # lá đứng trên cọng, trũng ở giữa
    im = la_(k, d); w = d * U / 2; n = 12; P = np.zeros((3, n + 1, 3)); uv = np.zeros((3, n + 1, 2)); ngh = g.uniform(-.18, .18, 2); i0 = len(m.v)
    for r, f in enumerate((1.4, .62, .02)):
        for j, a in enumerate(np.linspace(0, 2 * math.pi, n + 1)): f_ = min(f, 1 / max(abs(math.sin(a)), abs(math.cos(a)))) if r == 0 else f; px_, pz_ = f_ * w * math.sin(a), f_ * w * math.cos(a); P[r, j] = (px_, h + .20 * min(1, f_) ** 2 * w + ngh[0] * px_ + ngh[1] * pz_ + (.05 * math.sin(a * 5) if r == 0 else 0), pz_); uv[r, j] = (d / 2 + px_ / U * .99, d / 2 + pz_ / U * .99)
    luoi(m, P, im, uv); ong(m, [(0, -.3, 0), (.05, h * .5, .02), (0, h - .01, 0)], [.05, .045, .04], COT, 5); xoay_m(m, q * 90, x, z, i0)
def dan_sen(k, vung, so, seed, sat=.0):
    m = M(at); g = np.random.default_rng(seed); dat = []; hoa = 0
    for _ in range(so * 14):
        if len(dat) >= so: break
        x, z = vung(g); t = g.random(); d = 78 if t < .22 else 60 if t < .60 else 44; R = d * U / 2 * .97
        if tr1(np.maximum(SDL, np.maximum(DI, SDQ)), x, z) > -(R + .12) or any(math.hypot(x - a, z - b) < R + 1.5 for a, b in QUAI['yeu_ngu']) or any(math.hypot(x - a, z - b) < (R + c_) * .90 for a, b, c_ in dat) or abs(z + 31) < 2.6 and -20 < x < -11: continue
        k_ = int(g.choice(4, p=(.36, .32, .05, .27))); q = int(g.integers(0, 4)); dat.append((x, z, R))
        if d == 44 and g.random() < .55: la_vuon(m, k_, d, x, z, q, g.uniform(.45, .95), g)
        else: la_noi(m, k_, d, x, z, q, g.uniform(0, .03))
        if g.random() < .30:
            tl = g.uniform(.95, 1.45); hoa += 1; i1 = len(m.v)
            for q_ in (0, 90): i0 = len(m.v); dun_khoi(m, SN if g.random() < .8 else SNT, .05, 0, 0, 0, tl, sau=True); xoay_m(m, q_ * .999 + 20, x + R * .5, z + R * .5, i0)
            vai_rung(m, i1, lambda p: .22 * max(0, p[1]))
    MH[k] = m; print(k, len(dat), 'la', hoa, 'hoa', len(m.v) // 3); return dat
def quanh(g): a, r = g.uniform(0, 6.283), 5.6 + 9.5 * g.random() ** .9; return r * math.cos(a), -.6 + r * math.sin(a)
o4 = lambda x0, x1, z0, z1: lambda g: (g.uniform(x0, x1), g.uniform(z0, z1))
LASEN = dan_sen('sen_giua', quanh, 118, 9) + dan_sen('sen_tb', o4(-45, -17, -31, -10), 34, 10) + dan_sen('sen_db', o4(17, 45, -31, -10), 34, 11) + dan_sen('sen_tn', o4(-50, -10, 6, 40), 40, 12) + dan_sen('sen_dn', o4(10, 50, 6, 40), 40, 13) + dan_sen('sen_t', o4(-58, -39, -14, 16), 22, 14) + dan_sen('sen_d', o4(39, 58, -14, 16), 22, 15) + dan_sen('sen_n', o4(-12, 12, 31, 42), 16, 16)
moc('sen')

# ======================== cây, đá, lau sậy ========================
LIEU = toi(a8('lieu'), (1.08, 1.16, .80)); khoi('lieu', LIEU, 26, 5, 1.25, .4); khoi('lieu_to', ImageOps.mirror(LIEU), 26, 5, 1.45, .4)
DQ = np.array(a8('do_quyen')).astype(float); _s = (DQ[..., 0] > DQ[..., 1] * 1.25) & (DQ[..., 3] > 100); _l = lum(DQ); DQ[_s, :3] = np.array([(40, 50, 116), (64, 88, 176), (96, 130, 222), (150, 180, 250), (214, 228, 255)], float)[np.digitize(_l, (50, 84, 120, 165))][_s]; DQ[~_s, :3] *= (1.0, 1.10, .84); TUC = Image.fromarray(DQ.clip(0, 255).astype(np.uint8))      # đỗ quyên đổi sang tú cầu xanh lam
khoi('tu_cau', TUC, 18, 5, 1.30, .25); khoi('tu_cau_nho', ImageOps.mirror(TUC), 16, 5, 1.0, .25); DV = bo_co(a8('da_vuon'), 12); khoi('da_vuon', DV, 18, 4, .72); khoi('da_be', ImageOps.mirror(DV), 12, 4, .42); BXI = toi(bo_co(anh('bui_la'), 8), (1.04, 1.10, .74)); khoi('bui', BXI, 18, 5, 1.0, .4); khoi('bui_nho', ImageOps.mirror(BXI), 14, 5, .5, .4)
def ve_lau(seed, w, h, bong):
    g = np.random.default_rng(seed); im = Image.new('RGBA', (w, h)); D = ImageDraw.Draw(im); X_ = ((58, 92, 40), (86, 128, 48), (120, 164, 62), (160, 192, 88))
    for i in range(int(w * .62)):
        x0 = w / 2 + g.normal(0, w * .16); x1 = x0 + (x0 - w / 2) * g.uniform(.5, 1.5) + g.normal(0, 3); y1 = h * g.uniform(.12, .62); P = [(x0 + (x1 - x0) * t * t, h - 1 + (y1 - h) * t) for t in np.linspace(0, 1, 9)]; D.line(P, fill=X_[min(3, int(i / (w * .62) * 4))], width=2 if i % 3 else 1)
    for i in range(bong):
        x0 = w / 2 + g.normal(0, w * .12); x1 = x0 + (x0 - w / 2) * .9 + g.normal(0, 4); y1 = g.uniform(3, h * .22); D.line([(x0, h - 1), ((x0 + x1) / 2, h * .5), (x1, y1)], fill=(150, 124, 72), width=1)
        for t in np.linspace(0, 1, 12): y = y1 + t * 17; r = 2.6 * math.sin(math.pi * min(1, .15 + t)) + .6; D.ellipse([x1 - r + t * 1.5, y - 1, x1 + r + t * 1.5, y + 2], fill=((246, 222, 176), (226, 188, 134), (200, 156, 104))[int(g.integers(3))])
    a = np.array(im); a[..., 3] = np.where(a[..., 3] > 100, 255, 0); im = Image.fromarray(a); return im.crop(im.getbbox())
for k, s, w, h, b, tl in (('lau', 1, 58, 84, 6, 1.0), ('lau_b', 2, 64, 76, 4, 1.0), ('lau_thap', 3, 46, 48, 0, .9)): khoi(k, ve_lau(s, w, h, b), 8, 4, tl, .7)
khoi('co_bui', ve_lau(5, 34, 24, 0), 6, 3, .72, .5); khoi('hoa_trang', toi(a4('hoa_trang'), (1.06, 1.0, .96)), 12, 4, .7, .3)
# ---- cột đèn treo cờ hoa sen ----
CO_S = a7('co_song'); CO_S = CS6 if CS6.height > CS6.width else CO_S
def den_co(k, s):
    m = M(at); hop6(m, -.30, .30, 0, .22, .30, -.30, DAB); hop6(m, -.12, .12, .22, 4.5, .12, -.12, GO_S); hop6(m, -1.05, 1.05, 4.02, 4.18, .09, -.09, GO_X); hop6(m, -.17, .17, 4.5, 4.62, .17, -.17, DONG); [hop6(m, e * 1.05 - .06, e * 1.05 + .06, 3.96, 4.26, .11, -.11, DONG) for e in (-1, 1)]
    den_treo(m, -s * .78, 4.02, 0, .56, .08, .12); i0 = len(m.v); tl = .46; hh, ww = CS6.height * U * DOC * tl, CS6.width * U * tl / 2; yt = 3.98; x = s * .66; [_qa(m, CS6, (x - ww * e, yt - hh, .04 * e), (x + ww * e, yt - hh, .04 * e), (x + ww * e, yt, .04 * e), (x - ww * e, yt, .04 * e), (0, 0, e)) for e in (1, -1)]; vai_rung(m, i0, lambda p: .5 * max(0, yt - p[1]) / hh); MH[k] = m
den_co('den_co', 1); den_co('den_co_t', -1)
# ---- nhà sàn, thuyền nan (cảnh nền phía bắc) ----
dai_nha('nha_san', -25.5, -31.4, -34.8, 7.4); m = M(at); x = -31.6; j = 0
while x < -19.4: hop6(m, x + .02, x + .72, -.14, .02 + .02 * (j % 3), -27.9 + .08 * (j % 2), -35.4, GO_D, VAN_[j * 3 % 7].resize((18, 180), 0), GO_D); x += .74; j += 1
hop6(m, -31.6, -19.4, -.5, -.14, -28.1, -28.4, GO_T)
for x in np.linspace(-31.3, -19.7, 6): tru_go(m, x, -28.0, 1.0, .16)
for p, q in zip(np.linspace(-31.3, -19.7, 6), np.linspace(-31.3, -19.7, 6)[1:]): day_vong(m, (p, .86, -28.0), (q, .86, -28.0), .22)
MH['san_nha'] = m; thuyen_nho('thuyen_nan', 5.8, 1.9, SON_L, False); moc('do')
