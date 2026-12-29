# Phần đồ 3D của tools/hoa_bien_lua.py: mặt đất ba tầng, vách đá, khe lửa, ba cầu, bậc thang, cổng, quầy vòng vàng, miếu lửa, cửa động, cây, đá.
class _A: n = 1.
mb = M(_A()); uv_ = lambda x, z: ((x - BX0) / W0, (z - BZ0) / D0); GX, GZ = np.arange(BX0, BX0 + BW + .01, .25), np.arange(BZ0, BZ0 + BD + .01, .25); _g = [a.ravel() for a in np.meshgrid(GX, GZ)]; YG = tra(HV, *_g).reshape(len(GZ), len(GX)); KG = tra(SK, *_g).reshape(YG.shape)
def o_dat(i, j, k):
    p = [(GX[a], float(YG[b, a]), GZ[b]) for a, b in ((j, i + k), (j + k, i + k), (j + k, i), (j, i))]
    for t in ((0, 1, 2), (0, 2, 3)):
        a, b, c_ = [np.array(p[q]) for q in t]; n = np.cross(b - a, c_ - a); n = n / np.linalg.norm(n)
        for q in (a, b, c_): mb.v.append(q); mb.t.append(uv_(q[0], q[2])); mb.n.append(tuple(n))
for i in range(0, len(GZ) - 8, 8):                                                             # chỗ phẳng ô to, mép tầng, mép khe ô nhỏ
    for j in range(0, len(GX) - 8, 8):
        S_, K_ = YG[i:i + 9, j:j + 9], KG[i:i + 9, j:j + 9]
        if K_.max() < -1.2: continue
        if np.ptp(S_) < .01: o_dat(i, j, 8); continue
        [o_dat(i + a, j + b, 1) for a in range(8) for b in range(8) if KG[i + a:i + a + 2, j + b:j + b + 2].max() > -1.2]
mb.save(OUT + 'mat_dat.obj'); moc(f'mat dat {len(mb.v) // 3} tam giac')

# ======================== vách đá ========================
VT = [van_da(ap('vach_2'), (112., 48, 48), (182., 82, 62), (226., 138, 100)), van_da(ap('vach_2').transpose(Image.FLIP_LEFT_RIGHT).crop((40, 0, 256, 160)), (100., 40, 44), (168., 70, 56), (212., 118, 86)), van_da(ap('vach_1').crop((0, 0, 256, 160)), (94., 36, 42), (162., 66, 52), (210., 114, 82), .5)]; DINH = (172., 86, 68); V_ = Vach(VT, DINH, 21); vr = np.random.default_rng(31)
# --- hai bờ khe ---
m = M(at); L_ = 0; dc = [(a, b) for a, b in zip(KHE_D, KHE_D[1:])]; du = 0.
for a, b in dc:
    L = math.dist(a, b); u = ((b[0] - a[0]) / L, (b[1] - a[1]) / L); t = du
    while t < L:
        x, z = a[0] + u[0] * t, a[1] + u[1] * t
        for e in (-1, 1):
            def dat_(lech, r, hon, y0=YKHE - .5):
                q = RK - lech; X, Z = x - u[1] * q * e + vr.uniform(-.12, .12), z + u[0] * q * e + vr.uniform(-.12, .12); y = tr1(HN, x - u[1] * (RK + .8) * e, z + u[0] * (RK + .8) * e); V_.cot(m, X, Z, r * vr.uniform(.88, 1.15), y + hon - y0, y0, False)
            dat_(.42, .66, vr.uniform(-.10, .16))
            if vr.random() < .55: dat_(1.15, .6, -vr.uniform(.9, 2.6))
        t += 1.12
    du = t - L
MH['vach_khe'] = m; moc('bo khe')
# --- vách tầng cao và vách quanh hẻm: thả cột đá vào mọi chỗ không đi được ---
SK_ = SACH.copy(); dN = np.full((bh, bw), 99., np.float32); _c = np.full(bw, 99., np.float32)
for i in range(bh): _c = np.where(SK_[i], 0, _c + BS); dN[i] = _c                               # đi thẳng lên bắc bao xa thì gặp chỗ đi được: vách không được cao che mất chỗ đó
MT = {k: M(at) for k in ('vach_tang', 'vach_bac', 'vach_tay', 'vach_dong', 'vach_nam')}; g = np.random.default_rng(5); DC_ = co_dau(cao_m); CH = []; O_ = {}
def thua(x, z, s):
    k = (int(x // 3), int(z // 3)); return all(math.hypot(x - a, z - b) > min(s, q) for i in (-1, 0, 1) for j in (-1, 0, 1) for a, b, q in O_.get((k[0] + i, k[1] + j), ()))
for lan in range(2):                                                                           # lượt 1: hàng sát mép, đá nhỏ; lượt 2: đá to phía sau
    for _ in range(26000 if lan == 0 else 9000):
        x, z = g.uniform(-65, 65), g.uniform(-56, 52); d = -tr1(SD_S, x, z)
        if d < .55 or tr1(SK, x, z) < .9 or (lan == 0) != (d < 1.5): continue
        r = float(np.clip(d * .92, .6, 1.95)); s = r * 1.28
        if d > 16 or not thua(x, z, s): continue
        O_.setdefault((int(x // 3), int(z // 3)), []).append((x, z, s)); hn = tr1(HN, x, z); mep = -tr1(DC_, x, z)
        if mep < 2.6 and -44 < x < -18 and -31 < z < 9 and not (z < -29.5): h, k = YC_ + g.uniform(-.12, .34), 'vach_tang'                    # vách giữa tầng cao và tầng giữa: ngang mặt tầng cao
        else:
            fN = np.clip((-z - 22) / 8, 0, 1); h = hn + 1.5 + d * .62 + fN * (2.2 + d * .75); h *= g.uniform(.74, 1.16); i, j = int((z - BZ0) / BS), int((x - BX0) / BS); n = float(dN[i, j]); hb = hn if n > 40 else float(HD[max(0, i - int(n / BS) - 2), j]); h = min(h, 13.5, 99 if n > 40 else hb + max(.55, (n - r) * .56 + .5)); k = 'vach_bac' if z < -30 else 'vach_nam' if z > 26 else 'vach_tay' if x < 0 else 'vach_dong'
        y0 = min(hn, YG_ if k == 'vach_tang' else hn) - .6
        if h - y0 > .5: V_.cot(MT[k], x, z, r, h - y0, y0, d > 4 and g.random() < .5); CH.append((x, z, r, h))
for (x0, z0), (x1, z1) in (((-19.45, -30.4), (-19.45, 2.2)), ((-19.45, 2.2), (-23.7, 5.5)), ((-23.7, 5.5), (-43.4, 5.5))):      # gờ đá quanh tầng cao, trừ bậc thang và dốc
    n = round(math.dist((x0, z0), (x1, z1)) / .82)
    for i in range(n):
        t = (i + .5) / n; x, z = x0 + (x1 - x0) * t + g.uniform(-.08, .08), z0 + (z1 - z0) * t + g.uniform(-.08, .08)
        if not (BAC[1] - .5 < z < BAC[3] + .5 and x > -21) and not (DOC_[0] - .55 < x < DOC_[2] + .55 and z > 4): V_.cot(MT['vach_tang'], x, z, g.uniform(.50, .62), YC_ - YG_ + .6 + g.uniform(-.14, .30), YG_ - .6, False)
for x in (DOC_[0] - .3, DOC_[2] + .3):                                                         # đá chặn hai bên dốc nam, thấp dần theo dốc
    for z in np.arange(5.3, 9.1, .66): V_.cot(MT['vach_tang'], x + g.uniform(-.08, .08), z, g.uniform(.38, .5), 1.5 + .95 * (9.4 - z) / 4.2 - .2 + g.uniform(-.1, .15), YG_ - .6, False)
MH.update(MT); print('cot da', len(CH), {k: len(m.v) // 3 for k, m in MT.items()}, 'bo khe', len(MH['vach_khe'].v) // 3); moc('vach')
for k, r, h, sd in (('da_nho', .62, .62, 3), ('da_nho_b', .44, .42, 4), ('da_vua', .95, 1.1, 5), ('da_to', 1.2, 1.7, 6), ('da_to_b', 1.15, 1.5, 9)): m = M(at); V2 = Vach(VT, DINH, sd); V2.cot(m, 0, 0, r, h + .3, -.3, False); V2.cot(m, r * .95, r * .3, r * .55, h * .55 + .3, -.3, False); r > 1 and V2.cot(m, -r * .8, r * .45, r * .5, h * .4 + .3, -.3, False); MH[k] = m

# ======================== ba cầu: dựng dọc trục x rồi xoay ========================
GDO = gach(420, 200, (196., 98, 76), 17, 38, 12); GDO_S = gach(420, 200, (222., 122, 92), 15, 30, 14); LKEM = YS(lat_vuong(*np.meshgrid(np.arange(420) * U, np.arange(160) * U), (238., 210, 168), .9, 6, .05, .8)); _x, _z = np.meshgrid(np.arange(300) * U, np.arange(130) * U); DAO_ = YS(dat_do(_x.astype(np.float32), _z.astype(np.float32), (206., 122, 94), 19, 1.7)[0]); DAO_H = VT[0].crop((0, 0, 256, 90))
def cau_da(k, q, tren, hong, day, vom, duoi, lc):
    """day: bề dày mặt cầu ở đỉnh vòm; vom: vòm khoét từ đâu tới đâu (0..1), chân vòm sâu `duoi`; lc: kiểu mép cầu"""
    m = M(at); a, b, w, v = q; L = math.dist(a, b); goc = -math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])); n = 16; r = np.random.default_rng(4); u = np.linspace(0, 1, n + 1); X = (u - .5) * L; Y = np.array([mat_cau(q, a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t) for t in u]) + .03
    rong = np.full((n + 1, 2), w / 2) + (r.uniform(-.18, .22, (n + 1, 2)) if lc != 'kem' else 0); t_ = np.clip((u - vom[0]) / (vom[1] - vom[0]), 0, 1); hv = np.sqrt(np.clip(1 - (2 * t_ - 1) ** 2, 0, 1)); Yd = Y - day - (1 - hv) * duoi
    ax, ay = m.at.patch(tren); W_t, H_t = tren.size
    for i in range(n):
        x0, x1 = X[i], X[i + 1]; uu = lambda x: ax + 1 + ((x - X[0]) / U) % 1e9 if L / U < W_t else ax + 1 + (x - X[0]) / L * (W_t - 3); vv = lambda z: ay + 1 + min(H_t - 3, (z + w / 2 + .3) / U); no = np.array((-(Y[i + 1] - Y[i]), x1 - x0, 0)); no = tuple(no / np.linalg.norm(no))
        P4 = [(x0, Y[i], rong[i, 0]), (x1, Y[i + 1], rong[i + 1, 0]), (x1, Y[i + 1], -rong[i + 1, 1]), (x0, Y[i], -rong[i, 1])]; _quad_dinh(m, P4, [(uu(p[0]), vv(p[2])) for p in P4], [no] * 4)
        for e in (1, -1):
            z0, z1 = (rong[i, 0], rong[i + 1, 0]) if e > 0 else (-rong[i, 1], -rong[i + 1, 1]); hx, hy = m.at.patch(hong); ux = lambda x: hx + 1 + (x - X[0]) / L * min(hong.width - 3, L / U); uy = lambda y, i_: hy + 1 + min(hong.height - 3, (Y[i_] - y) * .839 / U)
            Q4 = [(x0, Yd[i], z0), (x1, Yd[i + 1], z1), (x1, Y[i + 1], z1), (x0, Y[i], z0)]; T4 = [(ux(x0), uy(Yd[i], i)), (ux(x1), uy(Yd[i + 1], i + 1)), (ux(x1), hy + 1), (ux(x0), hy + 1)]
            if e < 0: Q4, T4 = [Q4[j] for j in (1, 0, 3, 2)], [T4[j] for j in (1, 0, 3, 2)]
            _quad_dinh(m, Q4, T4, [(0, 0, e)] * 4)
    if lc == 'kem':                                                                            # lan can đá kem: trụ vuông, tấm đặc, tay vịn
        for e in (-1, 1):
            z = e * (w / 2 - .18); T_ = np.linspace(.02, .98, 8); yy = lambda t: float(np.interp(t, u, Y)); [tru_da(m, (t - .5) * L, yy(t) - .1, z, 1.15, .2) if i in (0, 7) else hop6(m, (t - .5) * L - .17, (t - .5) * L + .17, yy(t) - .1, yy(t) + 1.1, z + .17, z - .17, DKB, DKN) for i, t in enumerate(T_)]
            for t0, t1 in zip(T_, T_[1:]): x0, x1 = (t0 - .5) * L, (t1 - .5) * L; thanh(m, (x0, yy(t0) + .92, z), (x1, yy(t1) + .92, z), .30, .17, DKN); thanh(m, (x0, yy(t0) + .46, z), (x1, yy(t1) + .46, z), .16, .52, DKB); thanh(m, (x0, yy(t0) + .10, z), (x1, yy(t1) + .10, z), .32, .2, DKT)
    elif lc == 'da':                                                                           # vòm đá tự nhiên: đá hộc xếp lô nhô hai mép
        for e in (-1, 1):
            for t in np.arange(.03, .99, .072): h = r.uniform(.28, .62); V_.cot(m, (t - .5) * L + r.uniform(-.1, .1), e * (w / 2 - .06), r.uniform(.30, .44), h + .5, float(np.interp(t, u, Y)) - .5, False)
    else:                                                                                      # phiến đá đổ: mép vỡ, vài hòn đá chèn hai đầu
        for t, e, r_ in ((.04, 1, .62), (.13, -1, .5), (.95, 1, .56), (.88, -1, .6), (.30, 1, .34), (.72, 1, .36), (.55, -1, .32)): y = float(np.interp(t, u, Y)); V_.cot(m, (t - .5) * L, e * (w / 2 + .12), r_, r_ * .62 + 1., y - 1., False)
    xoay_m(m, goc, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2); MH[k] = m
cau_da('cau_bac', CAU[0], LKEM, toi(GKEM, (1., .96, .92)) if GKEM.height > 60 else gach(420, 200, (214., 184, 144), 15, 34, 9), .62, (.16, .84), 3.4, 'kem'); cau_da('vom_da', CAU[1], GDO_S, GDO, .8, (.14, .86), 3.2, 'da'); cau_da('phien_da', CAU[2], DAO_, DAO_H, .9, (0, 1), .0, 'phien'); moc('cau')

# ======================== bậc thang, cổng tây ========================
muon('hoa_phuong_hoang_son.py', 'def xien(m, x0', 'm = M(at); thang(m, 2 * BW')
m = M(at); xc, zc = BAC[0] + .2, (BAC[1] + BAC[3]) / 2; L = BAC[2] - xc; w = BAC[3] - BAC[1]; thang(m, w - 1., YC_ - YG_, L, 0, L)
for e in (-1, 1): a, b = sorted((e * (w / 2 - .5), e * (w / 2 + .15))); xien(m, a, b, L, 0, 0, YC_ - YG_, .34, GKEM, DKB); [tru_da(m, (a + b) / 2, y, z, .9, .3) for z, y in ((L + .1, 0), (-.1, YC_ - YG_))]
m.v = [p + np.array((0, YG_, 0)) for p in m.v]; xoay_m(m, 90, xc, zc); MH['bac_da'] = m
m = M(at); xg = TRU[0][0]
for x, z in TRU: tru_kem(m, x, z, 4.7, .95); co_vai(m, x, 4.5, z + 1.02, .42, .18, False, 7, CPH); hop6(m, x - 1.0, x + 1.0, 4.5, 4.64, z + 1.12, z + .96, VANG)
z0, z1 = TRU[1][1], TRU[0][1]; hop6(m, xg - .7, xg + .7, 4.4, 5.25, z0 - .9, z1 + .9, GKEM, DKB); hop6(m, xg - .95, xg + .95, 5.25, 5.5, z0 + 1.2, z1 - 1.2, DKN); hop6(m, xg - .55, xg + .55, 5.5, 5.95, z0 - 1.6, z1 + 1.6, GKEM, DKB); hop6(m, xg - .72, xg + .72, 5.95, 6.12, z0 - 1.4, z1 + 1.4, DKN)
for z in np.linspace(z0 - 2, z1 + 2, 4): hop6(m, xg + .68, xg + .82, 4.55, 5.1, z + .5, z - .5, VANG)
m.v = [p + np.array((0, YC_, 0)) for p in m.v]; MH['cong_tay'] = m

# ======================== quầy bày vòng vàng, vò, ghế ========================
KV = ap('ke_vong'); GV = KV.crop((70, 26, 87, 50)); GV = toi(GV.crop(GV.getbbox()), (1.65, 1.5, 1.2)); DO_V = phang((172, 40, 46)); qx, qz = (QUAY[0] + QUAY[2]) / 2, (QUAY[1] + QUAY[3]) / 2; m, mm = M(at), M(at)
hop6(m, -3.1, 3.1, 0, 1.0, 1.05, .05, DO_V, GO_X); hop6(m, -3.2, 3.2, 1.0, 1.14, 1.15, -.05, GO_X, VAN_S); hop6(m, -3.12, 3.12, .78, .9, 1.08, .9, VANG); hop6(m, -3.12, 3.12, .06, .16, 1.08, .9, VANG)
for x in (-3.4, 3.4): hop6(m, x - .13, x + .13, 0, 2.95, 1.3, 1.04, SON); hop6(m, x - .13, x + .13, 0, 3.7, -1.1, -1.36, SON)
hop6(m, -3.5, 3.5, 2.72, 2.86, 1.24, 1.10, SON_N); hop6(m, -3.4, 3.4, 2.3, 2.4, -.5, -.62, SON_N)
for x in (-3.4, 3.4): thanh(m, (x, 2.35, -1.2), (x, 2.35, 1.1), .08, .1, SON_N)
for i, x in enumerate(np.linspace(-2.7, 2.7, 7)): hop6(m, x - .04, x + .04, 2.2, 2.34, -.48, -.62, VANG); i != 5 and dun_khoi(m, GV, .08, x, 2.24 - GV.height * U * DOC * .9, -.5, .9, sau=True)       # một móc còn trống
for i, x in enumerate((-2.3, -1.1, .1, 1.3, 2.4)): hop6(m, x - .42, x + .42, 1.14, 1.2, .9, .2, GO_T); dun_khoi(m, GV, .08, x, 1.2, .5, .72, sau=True)
mai_vai(mm, -3.9, 3.9, -1.5, 3.85, 1.9, 3.05, VAI, .16, 3, DIEM); MH['quay'], MH['mai_quay'] = m, mm
VOR = [toi(q, (1.0, .86, .80)) for q in VO_N_]
for i in range(3): m = M(at); dun_khoi(m, VOR[(0, 2, 3)[i]], 1.1, 0, 0, .55, .62, sau=True); MH[f'vo_{i}'] = m
m = M(at); hop6(m, -2.2, 2.2, .5, .66, .5, -.5, GO_X, VAN_S); [hop6(m, s * 1.7 - .14, s * 1.7 + .14, 0, .5, .4, -.4, GO_S) for s in (-1, 1)]; MH['ghe_dai'] = m

# ======================== miếu lửa ========================
mx0, mz1, mx1, mz0 = MIEU; mxc = (mx0 + mx1) / 2; m = M(at); LM = YS(lat_vuong(*np.meshgrid(np.arange(330) * U, np.arange(166) * U), (222., 176, 142), 1.2, 16, .05, .78)); hop6(m, mx0, mx1, -.2, YMIEU, mz0, mz1, GKEM, LM); hop6(m, mx0 - .08, mx1 + .08, YMIEU - .14, YMIEU + .04, mz0 + .1, mz0 - .22, DKN)
i0 = len(m.v); thang(m, BAC_M[2] - BAC_M[0] - .6, YMIEU, BAC_M[3] - mz0, 0, BAC_M[3], (BAC_M[0] + BAC_M[2]) / 2); [xien(m, *sorted((x, x + e * .42)), BAC_M[3], 0, mz0, YMIEU, .22, GKEM, DKB) for x, e in ((BAC_M[0] + .3, -1), (BAC_M[2] - .3, 1))]
lan_can_da(m, mx0 + .3, BAC_M[0] - .1, YMIEU, mz0 - .3); lan_can_da(m, BAC_M[2] + .1, mx1 - .3, YMIEU, mz0 - .3); hx0, hx1, hz1, hz0 = 25.4, 33.6, -32.6, -29.2; HM = 4.0; y = YMIEU
hop6(m, hx0 - .3, hx1 + .3, y, y + .22, hz0 + .5, hz1, DKT, DKB); y += .22; hop6(m, hx0, hx1, y, y + HM, hz1 + .3, hz1, SON_T); hop6(m, hx0 + 1.2, hx1 - 1.2, y + .6, y + HM - .5, hz1 + .36, hz1 + .2, phang((70, 24, 34)))
for x in (hx0 + .4, mxc - 1.55, mxc + 1.55, hx1 - .4): cot_dien(m, x, hz0, y, y + HM, .24)
[cot_dien(m, x, hz1 + .5, y, y + HM, .22) for x in (hx0 + .4, hx1 - .4)]; hop6(m, hx0 - .3, hx1 + .3, y + HM - .5, y + HM, hz0 + .2, hz0 - .2, SON_N); hop6(m, hx0 - .3, hx1 + .3, y + HM - .56, y + HM - .46, hz0 + .24, hz0 + .1, VANG); [hop6(m, *sorted((x - .2, x + .2)), y + HM - .4, y + HM, hz0, hz1, SON_T) for x in (hx0 + .4, hx1 - .4)]
hop6(m, mxc - 1.5, mxc + 1.5, y, y + .95, -30.4, -31.5, GKEM, DKB); hop6(m, mxc - 1.62, mxc + 1.62, y + .95, y + 1.1, -30.3, -31.6, DKN); tien(m, [(.30, y + 1.1), (.2, y + 1.24), (.52, y + 1.5), (.74, y + 1.84), (.78, y + 1.94), (.62, y + 1.94)], VANG, 16, 46, mxc, -30.95); YLM = y + 1.9      # bàn thờ, chậu lửa thiêng
for e in (-1, 1): co_vai(m, mxc + e * 2.75, y + HM - .5, hz0 + .1, .36, .10, True, 7, CPH); tien(m, [(.16, y + 1.1), (.10, y + 1.2), (.14, y + 1.62), (0, y + 1.7)], VANG, 8, 40, mxc + e * 1.15, -30.9)
MH['mieu'] = m; m = M(at); Y2 = moc_mai.mai_lon(m, hx0 - 1.5, hx1 + 1.5, (hz0 + hz1) / 2 + .1, 3.4, y + HM + .1, 2.5, (2.6, 2.6), .9, kt=1.15); [dau_noc(m, Y2 + .2, (hz0 + hz1) / 2 + .1, mxc + e * 2.6) for e in (-1, 1)] if Y2 else None; MH['mai_mieu'] = m; moc('mieu')

# ======================== cửa Hỏa Diệm Động: khung gỗ, giàn nho đất Hỏa, cờ ========================
m, mn = M(at), M(at); cx, zf = 39.5, 17.1; TOI_ = phang((16, 9, 14)); _qa(m, lat2(TOI_, 130, 100), (cx - 2.9, 0, zf - 2.4), (cx + 2.9, 0, zf - 2.4), (cx + 2.9, 4.6, zf - 2.4), (cx - 2.9, 4.6, zf - 2.4), (0, 0, 1)); hop6(m, cx - 2.7, cx + 2.7, -.02, .02, zf, zf - 2.4, TOI_)
for e in (-1, 1): V_.cot(m, cx + e * 3.1, zf - .7, .95, 4.3, -.3, False); V_.cot(m, cx + e * 2.9, zf - 2.0, .9, 4.6, -.3, False); hop6(m, cx + e * 2.2 - .2, cx + e * 2.2 + .2, 0, 3.7, zf + .2, zf - .2, GO_S); hop6(m, cx + e * 2.2 - .3, cx + e * 2.2 + .3, 0, .3, zf + .3, zf - .3, DKT, DKB)
for x, r in ((cx - 1.9, 1.15), (cx, 1.3), (cx + 1.9, 1.15)): V_.cot(m, x, zf - 1.5, r, 1.7, 3.3, False)
hop6(m, cx - 3.3, cx + 3.3, 3.62, 3.92, zf + .24, zf - .2, GO_X); hop6(m, cx - 3.1, cx + 3.1, 3.3, 3.46, zf + .14, zf - .1, GO_S)
AI_N = G + '/gen_ai/ban_do/hoa/pho_da_do/ai/'; NHO = toi(Image.open(AI_N + 'nho.png').convert('RGBA').crop((2, 0, 254, 80)), (1.02, .98, .92)); _t = Image.open(AI_N + 'tan_nho.png').convert('RGBA').crop((10, 10, 246, 66)); _a = np.array(_t); lx = (_a[..., 1].astype(int) > _a[..., 0].astype(int) * .98); _a[~nd.binary_closing(lx, iterations=2)] = 0; TNHO = toi(Image.fromarray(_a), (1.10, .98, .70)); i0 = len(mn.v)
for x0, w_, z, y, t, tl in ((cx - 3.4, 6.8, zf + .36, 4.0, NHO, .60), (cx - 3.6, 7.2, zf + .22, 4.45, TNHO, .60)):
    q = t.resize((round(t.width * tl), round(t.height * tl)), Image.LANCZOS); _a = np.array(q); _a[..., 3] = np.where(_a[..., 3] > 120, 255, 0); q = lat2(Image.fromarray(_a), w_ / U, q.height); h = q.height * U * DOC; _qa(mn, q, (x0, y - h, z), (x0 + w_, y - h, z), (x0 + w_, y, z), (x0, y, z), (0, 0, 1))
vai_rung(mn, i0, lambda p: .10 * max(0, 4.4 - p[1]), 0); MH['cua_dong'], MH['nho_cua'] = m, mn

# ======================== cờ, chậu lửa, cây, bụi ========================
cot_co('cot_phuong', CPH); chau_lua('chau', 1.25)
def co_anh(im, k): im = im.resize((max(8, round(im.width * k)), max(8, round(im.height * k))), Image.LANCZOS); a = np.array(im); a[..., 3] = np.where(a[..., 3] > 128, 255, 0); return Image.fromarray(a)
HDM = Image.open(AIB + 'ai/ho_duong.png').convert('RGBA'); HDM = HDM.crop(HDM.getbbox())
for i, k in enumerate((.66, .56, .46)): khoi(f'duong_{i}', ImageOps.mirror(co_anh(HDM, k)) if i % 2 else co_anh(HDM, k), 13, 4, 1., .3)
for i in range(1, 5):
    b = np.array(Image.open(AIB + f'ai/bui_{i}.png').convert('RGBA')); rr = np.nonzero((b[..., 3] > 0).any(1))[0]; b[rr[-1] - 1:] = 0; b = Image.fromarray(b); b = b.crop(b.getbbox()); khoi(f'bui_{i}', co_anh(b, .66), 13, 4, 1., .4)
khoi('co_kho', CAYN[1], 10, 4, 1.05, .3); khoi('co_kho_n', CAYN[2], 8, 3, .95, .3); moc('do')
