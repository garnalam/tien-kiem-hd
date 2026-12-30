# Phần đồ 3D của tools/tho_doi_bac_thang.py: mặt đất sáu bậc, vách đất, bờ đá, lúa, ruộng nước, chòi rơm, đình, cây, đá.
moc('bat dau do')
lay_ma('tho_cao_nguyen_do.py', 'doi_cho = lambda', '_mb, _cb = gach(300'); lay_ma('tho_cao_nguyen_do.py', '_mb, _cb = gach(300', 'def bac_da(')      # DAS, DAX, TO..., thang_da
lay_ma('thuy_ngap_man_dat.py', 'def bao_quanh(A, b=2)', 'for q in bao_quanh(DI):')
CHAO = phang((222, 198, 150)); GRAO, GRAOT = toi(GN, (1.25, 1.18, 1.10)), toi(GN, (1.5, 1.42, 1.3))
# ======================== mặt đất: chỗ phẳng ô to, mép bậc và đoạn dốc ô nhỏ ========================
mb = M(_A1()); uv_ = lambda x, z: ((x - BX0) / W0, (z - BZ0) / D0); GX, GZ = np.arange(BX0, BX0 + W0 + .01, .25), np.arange(BZ0, BZ0 + D0 + .01, .25); _g = [a.ravel() for a in np.meshgrid(GX, GZ)]; YG = tra(HV, *_g).reshape(len(GZ), len(GX))
def o_dat(i, j, k):
    p = [(GX[a], float(YG[b, a]), GZ[b]) for a, b in ((j, i + k), (j + k, i + k), (j + k, i), (j, i))]
    for t in ((0, 1, 2), (0, 2, 3)):
        a, b, c_ = [np.array(p[q]) for q in t]; n = np.cross(b - a, c_ - a); n = n / np.linalg.norm(n)
        for q in (a, b, c_): mb.v.append(q); mb.t.append(uv_(q[0], q[2])); mb.n.append(tuple(n))
for i in range(0, len(GZ) - 8, 8):
    for j in range(0, len(GX) - 8, 8):
        if np.ptp(YG[i:i + 9, j:j + 9]) < .004: o_dat(i, j, 8); continue
        [o_dat(i + a, j + b, 1) for a in range(8) for b in range(8)]
mb.save(OUT + 'mat_doi.obj'); moc(f'mat doi {len(mb.v) // 3} tam giac')

# ======================== vách đất từng bậc, cỏ rủ mép ========================
_vd = aT('vach_dat').resize((160, 100), Image.LANCZOS); VD = [toi(van_da(_vd, (92, 58, 36), (150, 98, 58), (196, 142, 88), .74), (k, k, k)) for k in (.93, 1., 1.06)]
def co_ru(seed, w=160, h=11):                                                                # dải cỏ rủ xuống mép vách, răng cưa so le
    g = np.random.default_rng(seed); a = np.zeros((h, w, 4)); d = np.kron(g.integers(4, h + 1, w // 2), np.ones(2)); d = np.where(np.kron(g.random(w // 4), np.ones(4)) < .4, d * .62, d); v, u = np.mgrid[0:h, 0:w]; t = v / h; k = np.kron(g.uniform(.86, 1.12, (h, w // 2)), np.ones((1, 2)))
    a[..., :3] = ((1 - t)[..., None] * np.array((170., 164, 74)) + t[..., None] * np.array((104., 112, 46))) * k[..., None]; a[..., 3] = np.where(v < d, 255, 0); a[(v >= d - 1.5) & (v < d), :3] *= .74; return Image.fromarray(a.clip(0, 255).astype(np.uint8))
RU = [co_ru(s) for s in (1, 2, 3)]
def chia(q, buoc=.62):                                                                       # chia lại đường mức thành đoạn đều
    L = np.r_[0, np.cumsum(np.hypot(*(q[1:] - q[:-1]).T))]; n = max(2, round(L[-1] / buoc)); t = np.linspace(0, L[-1], n + 1); return np.c_[np.interp(t, L, q[:, 0]), np.interp(t, L, q[:, 1])]
def doan_lien(ok):                                                                           # các quãng liền nhau có ok
    f = np.flatnonzero(np.diff(np.r_[0, np.asarray(ok, int), 0])); return [(a, b) for a, b in zip(f[::2], f[1::2]) if b - a > 1]
def vach_dat(m, V, NV, Y0, Y1, dau, chan, seed, ru=True):
    """dải vách: V điểm mép, NV hướng ra phía thấp; dau, chan: đầu và chân vách nhô ra bao nhiêu"""
    g = np.random.default_rng(seed); n = len(V); no_ = nd.gaussian_filter1d(g.uniform(-.24, .24, (n, 4)), .7, axis=0); no_[:, 3] = 0; MUC = ((0., chan), (.42, dau + (chan - dau) * .55), (.82, dau + (chan - dau) * .16), (1., dau)); s = float(g.uniform(0, 5)); W = VD[0].width; H = VD[0].height; T = VD[int(g.integers(3))]; d0 = int(g.integers(0, 20))
    for i in range(n - 1):
        L = math.hypot(*(V[i + 1] - V[i])); w_ = L / U
        if (s / U) % W + w_ > W - 3: s = 0.; T = VD[int(g.integers(3))]; d0 = int(g.integers(0, 20))
        uu = (s / U) % W + 1; s += L; tx, ty = m.at.patch(T); a, b = i, i + 1; t_ = V[b] - V[a]
        if t_[0] * NV[a][1] - t_[1] * NV[a][0] < 0: a, b = b, a                              # nhìn từ phía thấp: a bên trái, b bên phải
        if (NV[a] + NV[b])[1] < -1.1: continue
        R = [[(V[k][0] + NV[k][0] * (o + no_[k][r]), Y0[k] + (Y1[k] - Y0[k]) * t - .04 * (r == 0), V[k][1] + NV[k][1] * (o + no_[k][r])) for k in (a, b)] for r, (t, o) in enumerate(MUC)]; ua, ub = (uu, uu + w_) if a < b else (uu + w_, uu)
        for r in range(3):
            v_ = lambda k, t: ty + max(1, H - 2 - d0 - min(70, (Y1[k] - Y0[k]) * t * .839 / U)); up = (.24, .30, .62)[r]; t0, t1 = MUC[r][0], MUC[r + 1][0]; _quad_dinh(m, [R[r][0], R[r][1], R[r + 1][1], R[r + 1][0]], [(tx + ua, v_(a, t0)), (tx + ub, v_(b, t0)), (tx + ub, v_(b, t1)), (tx + ua, v_(a, t1))], [(NV[k][0], up, NV[k][1]) for k in (a, b, b, a)])
        if ru and min(Y1[a] - Y0[a], Y1[b] - Y0[b]) > .45:
            I = RU[int(g.integers(3))]; ix, iy = m.at.patch(I); u0 = int(g.integers(0, max(1, int(I.width - w_ - 2)))); e = g.uniform(.26, .40); p = lambda k, o, y: (V[k][0] + NV[k][0] * o, y, V[k][1] + NV[k][1] * o)
            _quad_dinh(m, [p(a, dau + .30, Y1[a] - e), p(b, dau + .30, Y1[b] - e), p(b, dau - .16, Y1[b] + .035), p(a, dau - .16, Y1[a] + .035)], [(ix + u0, iy + I.height - .1), (ix + u0 + w_, iy + I.height - .1), (ix + u0 + w_, iy + .1), (ix + u0, iy + .1)], [(NV[k][0] * .5, .8, NV[k][1] * .5) for k in (a, b, b, a)])
def huong(V, A):                                                                             # pháp tuyến tại từng điểm, quay về phía A nhỏ hơn
    t = np.gradient(V, axis=0); n = np.c_[t[:, 1], -t[:, 0]]; n /= np.hypot(*n.T)[:, None] + 1e-9; d = tra(A, *(V + n * .4).T) - tra(A, *(V - n * .4).T); s = np.where(d > 0, -1., 1.); s = np.where(np.abs(s.sum()) > len(s) * .5, np.sign(s.sum() or 1), s); return n * s[:, None]
MV = {'vach_duoi': M(at), 'vach_tren': M(at), 'vach_xa': M(at)}; MEPV = []
for k in range(10):
    for q in bao_quanh(SDB[k]):
        V = chia(q); NV = huong(V, SDB[k]); Y1, Y0 = tra(HT, *(V - NV * .5).T), tra(HT, *(V + NV * .7).T); sd = tra(SDR, *V.T); ok = (Y1 - Y0 > .3) & (sd < .30) & (np.abs(V[:, 0]) < 67) & (V[:, 1] > -79)
        for a, b in doan_lien(ok): vach_dat(MV['vach_duoi' if k < 3 else 'vach_tren' if k < 6 else 'vach_xa'], V[a:b], NV[a:b], Y0[a:b], Y1[a:b], .20, .62, 100 + k * 7 + a); MEPV.append((k, V[a:b], NV[a:b], Y0[a:b], Y1[a:b]))
# ---- hai bên đường dốc: vách thấp, tảng đá xếp mép đường ----
DAK = [toi(GT1.crop((x, 8, x + 40, 40)), (k, k, k)) for x, k in ((4, .92), (50, 1.02), (96, .97))]; DAT_ = [phang(c) for c in ((196, 186, 164), (212, 201, 176), (180, 170, 150))]
def tang_da(m, x, y, z, w, h, d, goc, g): i0 = len(m.v); hop6(m, -w / 2, w / 2, -.25, h, d / 2, -d / 2, DAK[int(g.integers(3))], DAT_[int(g.integers(3))]); xoay_m(m, goc, x, z, i0); doi_cho(m, i0, 0, y)
md, g = M(at), np.random.default_rng(12); mk_ = MV['vach_tren']; SO_DA = 0
for q in bao_quanh(SDR):
    V = chia(q, .60); V = V[(np.abs(V[:, 0]) < 60) & (V[:, 1] > -78) & (V[:, 1] < 61)]
    if len(V) < 9: continue
    n = huong(V, SDR); hr, ht = tra(HR, *V.T), tra(HT, *(V + n * .5).T); d = hr - ht
    for dau_ in (1, -1):                                                                    # 1: đường cao hơn ruộng, -1: ruộng cao hơn đường
        for a, b in doan_lien(d * dau_ > .05): vach_dat(mk_, V[a:b], n[a:b] * dau_, np.minimum(hr, ht)[a:b], np.maximum(hr, ht)[a:b], .16, .30, 900 + a, False)
    L_ = np.abs(d); gan_ = nd.maximum_filter1d(L_, 5) > .05; xa_ = nd.maximum_filter1d(L_, 13) > .05; t = np.gradient(V, axis=0)
    for i in range(len(V)):
        x, z = V[i]; e = g.random()
        if tr1(SDO, x, z) > -.5 or tr1(SDE, x, z) > -.4 or not (gan_[i] or (xa_[i] and e < .72) or (z > 29 and e < .55) or (z < -43 and e < .8)): continue
        w, h, dd = g.uniform(.52, .74), g.uniform(.20, .42) if gan_[i] else g.uniform(.14, .28), g.uniform(.42, .58); tang_da(md, x + g.uniform(-.05, .05), max(hr[i], ht[i]), z + g.uniform(-.05, .05), w, h, dd, math.degrees(math.atan2(-t[i][1], t[i][0])) + g.uniform(-9, 9), g); SO_DA += 1
for q in bao_quanh(SDO):                                                                     # đường ven chân đồi: đá thưa hơn, ngắt quãng cho dễ băng qua
    V = chia(q, .62); V = V[(V[:, 0] < 62)]; t = np.gradient(V, axis=0)
    for i in range(len(V)):
        x, z = V[i]
        if tr1(SDR, x, z) > -.5 or (i // 9) % 3 == 2 or g.random() < .16: continue
        tang_da(md, x + g.uniform(-.06, .06), 0, z + g.uniform(-.06, .06), g.uniform(.48, .70), g.uniform(.14, .28), g.uniform(.40, .54), math.degrees(math.atan2(-t[i][1], t[i][0])) + g.uniform(-10, 10), g); SO_DA += 1
MH['da_duong'] = md; MH.update(MV); moc(f'vach, {SO_DA} tang da')
# ---- đá lộ trong vách, đá núi sau đồi ----
m, mx = M(at), M(at); g = np.random.default_rng(33); V2 = Vach(VTD, DINHD, 8); DAV_ = []
for k, V, NV, Y0, Y1 in MEPV:
    i = int(g.integers(2, 9))
    while i < len(V) - 2:
        x, z = V[i] + NV[i] * g.uniform(.25, .5)
        if NV[i][1] > -.3 and tr1(SDR, x, z) < -1.6:
            if k < 6 and Y1[i] - Y0[i] < 1.6:
                for j in range(int(g.integers(1, 4))): r = g.uniform(.34, .62); V2.cot(m, x + j * .72 * g.choice((-1, 1)), z + g.uniform(-.05, .2), r, (Y1[i] - Y0[i]) * g.uniform(.35, .98), Y0[i], False)
                DAV_.append((x, z))
            elif k >= 6: r = g.uniform(.8, 1.7); V2.cot(mx, x, z, r, min(9.5, (Y1[i] - Y0[i]) * g.uniform(.7, 1.12)), Y0[i], False)
        i += int(g.integers(9, 24)) if k < 6 else int(g.integers(3, 8))
for x, z, r, h in ((14, -47.5, 3.4, 5.6), (18.6, -48.4, 2.8, 4.2), (10.6, -48.8, 2.2, 3.4), (-14, -49, 2.6, 3.8), (-38, -50, 3.2, 4.6), (44, -46.4, 3.4, 6.4), (50, -47.2, 3.8, 8.2), (57, -47, 4.0, 7.4), (39.4, -47.6, 3.0, 7.2), (63, -46, 4, 8.), (-20, -62, 4, 6), (22, -63.4, 4.4, 7), (-46, -64, 4.6, 7), (44, -64, 4.6, 6), (-6, -72, 5, 7), (30, -74, 5.6, 9), (-34, -75, 6, 9), (56, -74, 6, 8), (-60, -56, 4, 5)): V2.cot(mx, x, z, r, h, max(0., cao_v(x, z)))
MH['da_vach'] = m; MH['nui_xa'] = mx; moc('da nui')

# ======================== lúa chín, lúa non, mặt nước ========================
def khom_lua(seed, chin, w=54, h=46):                                                        # khóm lúa: lúa chín thân cong ngả theo gió, bông trĩu đầu; lúa non lá mảnh dựng đứng
    g = np.random.default_rng(seed); a = np.zeros((h, w, 4), np.uint8); MAU = ((122, 80, 28), (178, 128, 40), (214, 164, 54), (244, 206, 92), (255, 232, 140)) if chin else ((48, 88, 42), (78, 128, 50), (112, 162, 60), (152, 194, 84), (196, 220, 120)); dat_ = lambda x, y, c: a.__setitem__((y, x), (*c, 255)) if 0 <= x < w and 0 <= y < h else None
    for i in np.argsort(g.random(24 if chin else 15)):
        n = 24 if chin else 15; x = w * .17 + i * w * (.50 if chin else .60) / n + g.uniform(-1, 1); L = h * (g.uniform(.66, .96) if chin else g.uniform(.45, .92)); ng = g.uniform(.20, .46) if chin else g.uniform(-.22, .30); lop = int(g.integers(3)); c = MAU[1 + (lop > 0)]; B = 60
        for q in range(B):
            f = q / B; X = x + ng * L * f ** 2.2; Y = L * (f if f < .74 or not chin else .74 + (f - .74) * (1.5 - 3.4 * (f - .74) / .26) * .5); X += 0 if f < .74 or not chin else (f - .74) * L * .42; X, Y = int(round(X)), int(round(h - 1 - Y))
            if chin and f > .70: dat_(X, Y, MAU[4 if (q + lop) % 5 == 0 else 3 if lop else 2]); dat_(X, Y + 1, MAU[2]); dat_(X + 1, Y, MAU[3]) if q % 3 else None; dat_(X, Y + 2, MAU[1]) if q % 4 < 2 else None
            else: dat_(X, Y, MAU[0] if f < .2 else c if f < .6 else MAU[3 if lop == 2 else 2]); (chin or f < .55) and dat_(X + 1, Y, MAU[1] if f < .5 else c)
        if chin and lop: X0, Y0, d = x + ng * L * .16, h - 1 - L * .42, 1 if g.random() < .7 else -1; [dat_(int(X0 + d * q), int(Y0 - 5 * math.sin(q / 9 * 2.4)), MAU[2 if q < 5 else 3]) for q in range(9)]      # lá lúa cong
    im = Image.fromarray(a); return im.crop(im.getbbox())
LC = [khom_lua(s, True) for s in range(7)]; LN_ = [khom_lua(20 + s, False, 36, 34) for s in range(6)]
def trong_lua(ten, SD, hop, KH_, dx, dz, seed, y_=None, mep=.28, tl=1., la=.55, mat_do=1., luong=0):
    g = np.random.default_rng(seed); m = M(at); n = 0; x0, x1, z0, z1 = hop
    for r, z in enumerate(np.arange(z0, z1, dz)):
        if luong and r % luong == luong - 1: continue                                        # rãnh giữa hai luống
        for x in np.arange(x0 + (r % 2) * dx / 2, x1, dx):
            x_, z_ = x + g.uniform(-.2, .2), z + g.uniform(-.12, .12)
            if tr1(SD, x_, z_) < mep or g.random() > mat_do or (ten == 'lua_non' and g.random() < .42 * (math.sin(x * .9 + z * 1.7) > .35)): continue
            im = KH_[int(g.integers(len(KH_)))]; s = tl * g.uniform(.88, 1.12); w, h = im.width * U / 2 * s, im.height * U * DOC * s; y = tr1(HT, x_, z_) - (0 if y_ is None else y_); i0 = len(m.v); ax, ay = m.at.patch(im); _quad_dinh(m, [(x_ - w, y - .04, z_), (x_ + w, y - .04, z_), (x_ + w, y + h, z_ - .16), (x_ - w, y + h, z_ - .16)], [(ax + .02, ay + im.height - .02), (ax + im.width - .02, ay + im.height - .02), (ax + im.width - .02, ay + .02), (ax + .02, ay + .02)], [(0, .75, .66)] * 4); vai_rung(m, i0, lambda p: la * max(0, p[1] - y) / h, 0); n += 1
    MH[ten] = m; return n
SDLG, SDLX = co_dau(LUA_M & (bz > -40) & (bx > -47.5)), co_dau((LUA_M | XA_M) & ((bz < -40) | (bx < -47.5)))
n1_ = trong_lua('lua_chin', SDLG, (-47, 34, -30, -1), LC, .72, .47, 5, tl=.66, luong=5); n2_ = trong_lua('lua_xa', SDLX, (-62, 60, -70, -12), LC, 1.1, .8, 6, tl=.9); n3_ = trong_lua('lua_non', SDN, (-45, 34, 0, 24), LN_, .98, .92, 7, YSAU, .55, 1.0, .4, .86); moc(f'lua {n1_} {n2_} {n3_}')
m = M(_A1()); q_ = SDN > -.30                                                                 # mặt nước: UV = (z, x) để vệt nước chạy ngang
for i in range(0, bh - 4, 4):
    r = q_[i:i + 4].any(0); r = np.array([r[j:j + 4].any() for j in range(0, bw, 4)])
    for a, b in [(f, e) for f, e in zip(*[iter(np.flatnonzero(np.diff(np.r_[0, r.astype(int), 0])))] * 2)]:
        for a_ in range(a, b, 8):
            b_ = min(b, a_ + 8); x0, x1, z0, z1 = BX0 + a_ * .5, BX0 + b_ * .5, BZ0 + i * BS, BZ0 + (i + 4) * BS; y = tr1(HT, (x0 + x1) / 2, (z0 + z1) / 2) - YMAT
            for x, z in ((x0, z1), (x1, z1), (x1, z0), (x0, z1), (x1, z0), (x0, z0)): m.v.append(np.array((x, y, z))); m.t.append((z, 1 - x)); m.n.append((0, 1, 0))
MH['mat_nuoc'] = m; moc('nuoc')

# ======================== chòi rơm giữa đồng ========================
lay_ma('tho_dong_co_do.py', "ROMV = Image.open(AID + 'rom.png')", 'm2 = M(at); mai_rom(')
m = M(at); W2, D2 = 3.5, 2.3; hop6(m, -W2 - .1, W2 + .1, .26, .46, D2 + .1, -D2 - .1, GNN, lat2(GNS, 170, 110))
for x in np.linspace(-W2 + .5, W2 - .5, 9): hop6(m, x - .02, x + .02, .455, .475, D2 + .08, -D2 - .08, GNT)
for x in (-W2, 0, W2):
    for z in (D2 - .1, -D2 + .1): hop6(m, x - .30, x + .30, 0, .28, z + .28, z - .28, DTT, DTB); (x or z < 0) and hop6(m, x - .15, x + .15, .28, 3.3, z + .15, z - .15, GN)
for z in (D2 - .1, -D2 + .1): hop6(m, -W2 - .5, W2 + .5, 3.16, 3.40, z + .13, z - .13, GNN)
for x in (-W2, W2): hop6(m, x - .13, x + .13, 3.0, 3.18, D2 + .4, -D2 - .4, GNN); thanh(m, (x, 2.5, D2 - .1), (x - math.copysign(.7, x), 3.2, D2 - .1), .1, .12, GN)
for y in (.96, 1.34): hop6(m, -W2, W2, y, y + .11, -D2 + .16, -D2 + .05, GRAO); [hop6(m, x - .05, x + .05, y, y + .11, D2 - .1, -D2 + .1, GRAO) for x in (-W2, W2)]
for y in (.96, 1.34): hop6(m, 1.7, W2, y, y + .11, D2 - .04, D2 - .15, GRAO)
hop6(m, 1.58, 1.76, .46, 1.5, D2, D2 - .18, GN)
i0 = len(m.v); tien(m, [(.34, 0), (.56, .22), (.62, .60), (.50, .96), (.34, 1.08), (.40, 1.16), (.36, 1.20)], phang((160, 106, 68)), 16, 110); tien(m, [(.44, 1.18), (.46, 1.26), (0, 1.28)], GNS, 14, 60); xoay_m(m, 0, -2.2, -1.0, i0); doi_cho(m, i0, 0, .46)      # chum nước chặn nắp
hop6(m, -.9, 1.0, .84, .96, .5, -.5, GNN, GNS); [hop6(m, x - .07, x + .07, .46, .84, z + .07, z - .07, GN) for x in (-.72, .82) for z in (.36, -.36)]; tien(m, [(.16, .96), (.22, 1.10), (.20, 1.24), (.08, 1.28), (0, 1.30)], phang((104, 70, 52)), 10, 40, -.3, 0); [tien(m, [(.06, .96), (.11, 1.08), (.10, 1.08), (0, 1.0)], CHAO, 8, 20, x, z) for x, z in ((.3, .2), (.55, -.12))]
i0 = len(m.v); tien(m, [(.40, 0), (.52, .3), (.40, .62), (.12, .74), (.16, .84), (0, .86)], phang((206, 182, 132)), 12, 60); xoay_m(m, 0, 2.5, -1.2, i0); doi_cho(m, i0, 0, .46)      # bao thóc
hop6(m, -1.0, 1.0, 0, .22, D2 + .75, D2 + .1, DAX[1], DTN); MH['choi'] = m; m = M(at); mai_rom(m, -W2 - .9, W2 + .9, 0, 5.5, D2 + 1.05, 3.12, -D2 - 1.0, 3.2, .34); MH['mai_choi'] = m; moc('choi')

# ======================== đình mái vàng trên đỉnh ========================
_san = Image.new('RGBA', (8, 8)); m = M(at); hop6(m, -DW - .14, DW + .14, 0, .22, DD + .14, -DD - .14, DTT, DTB)
hop6(m, -DW, DW, .20, DH, DD, -DD, GT1, None); _s = SOIV * 0 + 1; ts = np.zeros((round(2 * DD / U), round(2 * DW / U), 3)); v, u = np.mgrid[0:ts.shape[0], 0:ts.shape[1]]; o_ = 28; g = np.random.default_rng(4); kk = g.uniform(.93, 1.05, (40, 40))[v // o_, u // o_]; ts[:] = np.array((206., 192, 162)); ts *= kk[..., None]; ts[(v % o_ < 1.5) | (u % o_ < 1.5)] *= .78; e_ = np.minimum(np.minimum(v, ts.shape[0] - 1 - v), np.minimum(u, ts.shape[1] - 1 - u)); ts[e_ < 9] = (222, 208, 178); ts[(e_ >= 9) & (e_ < 11)] *= .72; ts[(np.hypot(u - ts.shape[1] / 2, v - ts.shape[0] / 2) < 34) & (np.hypot(u - ts.shape[1] / 2, v - ts.shape[0] / 2) > 30)] = (176, 146, 104)
_qa(m, YS(ts), (-DW, DH + .012, DD), (DW, DH + .012, DD), (DW, DH + .012, -DD), (-DW, DH + .012, -DD), (0, 1, 0))
for i in range(3): hop6(m, -1.5, 1.5, 0, DH - .175 * (i + 1), DD + .36 * (i + 1), DD + .36 * i, GT1, DTN)
for e in (-1, 1): hop6(m, *sorted((e * 1.5, e * 1.86)), 0, .5, DD + 1.1, DD, DTB, DTN)
def lan_can_da(m, a, b, truc, c_):                                                           # lan can đá: trụ vuông có mũ, hai thanh ngang
    n = max(1, round((b - a) / 1.5)); H4 = (lambda p, q, y0, y1, w, A, B: hop6(m, p, q, y0, y1, c_ + w, c_ - w, A, B)) if truc == 'x' else (lambda p, q, y0, y1, w, A, B: hop6(m, c_ - w, c_ + w, y0, y1, q, p, A, B))
    for i in range(n + 1): t = a + (b - a) * i / n; H4(t - .15, t + .15, DH, DH + .86, .15, GT1, DTB); H4(t - .19, t + .19, DH + .86, DH + 1.0, .19, DTB, DTN)
    H4(a, b, DH + .58, DH + .72, .09, DTB, DTN); H4(a, b, DH + .10, DH + .46, .06, GT1, DTB)
X_, Z_ = DW - .22, DD - .22; lan_can_da(m, -X_, X_, 'x', -Z_); lan_can_da(m, -Z_, Z_, 'z', -X_); lan_can_da(m, -Z_, Z_, 'z', X_); lan_can_da(m, -X_, -1.66, 'x', Z_); lan_can_da(m, 1.66, X_, 'x', Z_)
CX, CZ, YC4 = 2.35, 1.6, DH + 3.5
for x in (-CX, CX):
    for z in (-CZ, CZ): cot_dien(m, x, z, DH, YC4, .20)
for z in (-CZ, CZ): hop6(m, -CX - .3, CX + .3, YC4 - .46, YC4 - .16, z + .11, z - .11, GNN); hop6(m, -CX - .4, CX + .4, YC4 - .10, YC4 + .22, z + .17, z - .17, GNT); hop6(m, -CX, CX, YC4 - .78, YC4 - .70, z + .06, z - .06, GN); [hop6(m, x - .04, x + .04, YC4 - .72, YC4 - .44, z + .05, z - .05, GN) for x in np.linspace(-CX + .4, CX - .4, 9)]
for x in (-CX, CX): hop6(m, x - .11, x + .11, YC4 - .46, YC4 - .16, CZ + .3, -CZ - .3, GNN); hop6(m, x - .17, x + .17, YC4 - .08, YC4 + .20, CZ + .4, -CZ - .4, GNT)
tien(m, [(.30, DH), (.22, DH + .12), (.20, DH + .5), (.62, DH + .62), (.64, DH + .74)], DTB, 12, 60); dia(m, .63, DH + .745, DTN, 12); [tien(m, [(.26, DH), (.32, DH + .2), (.26, DH + .42)], DTT, 10, 40, x, .3) or dia(m, .27, DH + .425, DTN, 10, x, .3) for x in (-1.25, 1.25)]; tien(m, [(.07, DH + .75), (.12, DH + .86), (.05, DH + .96)], CHAO, 8, 20, .2, .1)
for x in (-1.1, 1.1): den_treo(m, x, YC4 - .5, CZ + .02, .40, .08, .05, DEN)
MH['dinh'] = m; m = M(at); Y3 = mai_lon(m, -CX - 1.55, CX + 1.55, 0, CZ + 1.35, YC4 + .34, 2.1, (3.0, 3.0), .95, kt=1.3); dau_noc(m, Y3 + .1, 0); MH['mai_dinh'] = m; moc('dinh')

# ======================== bó lúa phơi, rào, đèn, cờ ========================
def bo_lua_(m, x, z, s=1., g=np.random.default_rng(9)):                                      # bó lúa buộc eo dựng đứng, ngọn xòe
    ROMN = lat2(ROMV, 120, 60); ROMB = toi(lat2(ROMV, 120, 40), (1.12, 1.06, .92)); tien(m, [(.46 * s, 0), (.36 * s, .45 * s), (.19 * s, .92 * s)], ROMN, 9, 90, x, z); tien(m, [(.21 * s, .88 * s), (.23 * s, .95 * s), (.21 * s, 1.02 * s)], GN, 9, 40, x, z); tien(m, [(.19 * s, .98 * s), (.34 * s, 1.30 * s), (.44 * s, 1.52 * s), (0, 1.40 * s)], ROMB, 9, 80, x, z)
    for i in range(9): t = i * 40 + 8; i0 = len(m.v); hop6(m, -.10 * s, .10 * s, 0, .30 * s, .06, -.06, ROMM, ROMM); xoay_m(m, t, x + .37 * s * math.sin(math.radians(t)), z + .37 * s * math.cos(math.radians(t)), i0); doi_cho(m, i0, 0, 1.30 * s + g.uniform(-.05, .08))
m = M(at); [bo_lua_(m, (i - 1.5) * 1.35, .12 * (-1) ** i, 1. + .06 * (i % 2)) for i in range(4)]; MH['bo_lua'] = m; m = M(at); bo_lua_(m, 0, 0, 1.05); MH['bo_lua_1'] = m
def rao_go(k, L):
    m = M(at); n = max(1, round(L / 2.2)); g = np.random.default_rng(int(L * 10))
    for i in range(n + 1): x = -L / 2 + L * i / n; hop6(m, x - .15, x + .15, -.05, 1.24 + .08 * (i % 2), .15, -.15, GRAO, GRAOT)
    for i in range(n):
        for y in (.42, .88): a, b = -L / 2 + L * i / n, -L / 2 + L * (i + 1) / n; thanh(m, (a, y + g.uniform(-.04, .04), .02), (b, y + g.uniform(-.04, .04), .02), .12, .17, GRAO)
    MH[k] = m
rao_go('rao_go', 8.8); cot_co('co_riu', CO_RIU, 5.0, .42); den_doi('den_doi', 4.6)
# ======================== cây, bụi, cỏ, đá ========================
lay_ma('tho_cao_nguyen_do.py', "TG1 = aC_('thong_gio')", "moc('cay co')"); khoi('cay_hong_n', ImageOps.mirror(aT_('cay_hong2')), 26, 5, .84, .34); moc('cay co')
