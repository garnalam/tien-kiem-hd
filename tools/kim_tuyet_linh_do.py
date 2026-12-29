# Phần giữa của tools/kim_tuyet_linh.py: mặt đất ba tầng, vách đá phủ tuyết, bậc, vực băng, trạm gác, tù và, lửa hiệu, tổ chim ưng, thông, rào, đèn.
RANH = []; BHD = 'kim_bang_ho_do.py'; muon(BHD, 'def khuc(a, b)', '# ======================== vách bắc hai bên hang'); muon(BHD, 'def bang_anh(', 'RV, YV, ZH, ZS'); muon(BHD, 'NHU = [', 'm = M(at); g_ = np.random.default_rng(5)')
muon(BHD, 'MB_ = [', '# ======================== đá mép map'); muon(BHD, 'def thong_(im)', "moc('da, thong')"); muon(BHD, 'def rao(m, ds', 'for ds in ([(x0 + .2'); muon(BHD, 'CX = toi(', 'RAO = [['); bx_, bz_ = bx, bz; muon('thuy_ngap_man_dat.py', 'def bao_quanh(A, b=2)', 'for q in bao_quanh(DI):')
# ======================== mặt đất ========================
class _A1: n = 1.
mb = M(_A1()); uv_ = lambda x, z: ((x - BX0) / W0, (z - BZ0) / D0); GX, GZ = np.arange(BX0, BX0 + BW + .01, .25), np.arange(BZ0, BZ0 + BD + .01, .25); _g2 = [a.ravel() for a in np.meshgrid(GX, GZ)]; YG = tra(HNHIN, *_g2).reshape(len(GZ), len(GX))
def o_dat(i, j, k):
    p = [(GX[a], float(YG[b, a]), GZ[b]) for a, b in ((j, i + k), (j + k, i + k), (j + k, i), (j, i))]
    for t in ((0, 1, 2), (0, 2, 3)):
        a, b, c_ = [np.array(p[q]) for q in t]; n = np.cross(b - a, c_ - a); n = n / np.linalg.norm(n)
        for q in (a, b, c_): mb.v.append(q); mb.t.append(uv_(q[0], q[2])); mb.n.append(tuple(n))
for i in range(0, len(GZ) - 8, 8):                                                             # chỗ phẳng ô to, mép tầng ô nhỏ, đáy vực ô vừa
    for j in range(0, len(GX) - 8, 8):
        S_ = YG[i:i + 9, j:j + 9]
        if np.ptp(S_) < .01: o_dat(i, j, 8)
        elif S_.max() < YV + 2: [o_dat(i + a, j + b, 4) for a in (0, 4) for b in (0, 4)]
        else: [o_dat(i + a, j + b, 1) for a in range(8) for b in range(8)]
mb.save(OUT + 'mat_dat.obj'); moc(f'mat dat {len(mb.v) // 3} tam giac')

# ======================== vách giữa các tầng: đá khối phủ tuyết men theo mép ========================
MV_ = {}; g_ = np.random.default_rng(41)
def o_v(k, x): k = f'{k}_{int((x + 66) // 22)}'; return MV_.setdefault(k, M(at))              # chia khúc theo chiều ngang cho máy đỡ vẽ chỗ khuất
def men(DT, y1, k, ten, buoc=1.45):
    """đi dọc mép tầng (DT = 0), thả đá khối dưới chân vách; mặt đá ngang mép tầng trên"""
    for q in bao_quanh(DT):
        L = np.concatenate(([0], np.cumsum(np.hypot(*np.diff(q, axis=0).T)))); s = .3
        while s < L[-1]:
            x, z = np.interp(s, L, q[:, 0]), np.interp(s, L, q[:, 1]); e = .3; n = np.array((tr1(DT, x - e, z) - tr1(DT, x + e, z), tr1(DT, x, z - e) - tr1(DT, x, z + e))); n = n / (np.hypot(*n) + 1e-6); r = g_.uniform(.80, 1.18); s += buoc * r * g_.uniform(.9, 1.1)
            X, Z = x + n[0] * r * .52, z + n[1] * r * .46; ngoai = (x + n[0] * 1.4, z + n[1] * 1.4)
            if any(o[0] - .75 < x < o[2] + .75 and o[1] - .4 < z < o[3] + .9 for o in THANG) or abs(x) > 60 or z < -50: continue
            vuc = tr1(DVUC, *ngoai) > 0; y0 = YV - .6 if vuc else tr1(HN, *ngoai)
            if not vuc and tr1(SACH.astype(np.float32), *ngoai) < .5: continue                 # phía ngoài núi: để cho lớp đá sau
            if y0 > y1 - .5: continue
            if n[1] < -.75: _mot_khoi(o_v(ten, x), X, Z, r, r * .8, y1 - y0 - .30, y0, g_, not vuc, False); continue      # mặt quay lên bắc: không thấy, làm một khối
            if vuc:
                _mot_khoi(o_v('vach_vuc', x), X, Z, r * 1.25, r * 1.05, y1 - y0 - g_.uniform(.25, .7), y0, g_, False, True)
                if g_.random() < .75: h = g_.uniform(3.2, 6.8); _mot_khoi(o_v('vach_vuc', x), X + n[0] * 1.5, Z + n[1] * 1.3, r * 1.2, r, h, y0, g_, False, True)
            else:
                _mot_khoi(o_v(ten, x), X, Z, r, r * g_.uniform(.78, .95), y1 - y0 - g_.uniform(.22, .42), y0, g_, True, True)
                if g_.random() < .34: _mot_khoi(o_v(ten, x), X + n[0] * .62 + g_.uniform(-.3, .3), Z + n[1] * .55, r * .52, r * .42, (y1 - y0) * g_.uniform(.26, .60), y0, g_, True, False)
men(D3, YT3, 3, 'vach_dinh'); men(D2, YT2, 2, 'vach_lung'); men(co_dau(chan_m | TREN2), YT1, 1, 'vach_chan'); moc('vach tang')

# ======================== núi đá bao quanh ========================
SK_ = DIM.copy(); dN = np.full((bh, bw), 99., np.float32); _c = np.full(bw, 99., np.float32)
for i in range(bh): _c = np.where(SK_[i], 0, _c + BS); dN[i] = _c                               # đi thẳng lên bắc bao xa thì gặp chỗ đi được: đá không được cao che mất chỗ đó
O_ = {}; CHD = []; g = np.random.default_rng(5)
def thua(x, z, s): k = (int(x // 4), int(z // 4)); return all(math.hypot((x - a), (z - b) * 1.25) > (s + q) * .5 for i in (-1, 0, 1) for j in (-1, 0, 1) for a, b, q in O_.get((k[0] + i, k[1] + j), ()))
XA = []
for _ in range(900):                                                                          # thông mọc giữa đá quanh núi
    if len(XA) > 74: break
    x, z = g.uniform(-58, 58), g.uniform(-49, 50); d = -tr1(SD_S, x, z)
    if not 1.6 < d < 11 or tr1(DVUC, x, z) > -2.4 or not thua(x, z, 3.4) or abs(x) < 5.2 and z > 30: continue
    n = float(dN[int((z - BZ0) / BS), int((x - BX0) / BS)]); j = 3 if n < 3.4 else 2 if n < 5 else int(g.integers(3)); O_.setdefault((int(x // 4), int(z // 4)), []).append((x, z, 2.2)); XA.append((x, z, j))
for lan in range(2):                                                                          # lượt 1: hàng sát mép; lượt 2: đá to phía sau
    for _ in range(7000 if lan == 0 else 5000):
        x, z = g.uniform(-63, 63), g.uniform(-55, 53); d = -tr1(SD_S, x, z)
        if d < .5 or tr1(DVUC, x, z) > -.8 or (lan == 0) != (d < 1.9) or d > 13: continue
        r = float(np.clip(d * .8 + .35, .8, 3.0)) * g.uniform(.86, 1.12); s = r * (1.62 if lan == 0 else 1.9)
        if not thua(x, z, s): continue
        O_.setdefault((int(x // 4), int(z // 4)), []).append((x, z, s)); hn = tr1(HN, x, z); fN = float(np.clip((-z - 32) / 8, 0, 1)); h = 1.2 + d * .55 + fN * (1.6 + d * .7); h *= g.uniform(.74, 1.2); i, j = int((z - BZ0) / BS), int((x - BX0) / BS); n = float(dN[i, j]); hb = hn if n > 40 else float(HD[max(0, i - int(n / BS) - 2), j]); h = min(h, 12.5, 99 if n > 40 else hb - hn + max(.5, (n - r) * .56 + .4))
        if h < .45: continue
        CHD.append((x, z, r, h)); mm = o_v('nui_bac' if z < -30 else 'nui_nam' if z > 26 else 'nui_ben', x)
        if d < 6 and r > 1.3 and h > 1.6: khoi_da_(mm, x, z, r, r * .72, h, hn, int(g.integers(1 << 30)), d < 4)
        else: _mot_khoi(mm, x, z, r, r * .75, h, hn, g, d < 3, h > 1.4 and d < 6)
print('da nui', len(CHD), 'thong ngoai', len(XA)); moc('nui')

# ======================== vực băng: cột đá, cột băng, thác băng đông cứng ========================
BTH = bang_anh(220, 300, (196, 232, 252), (84, 150, 216), 71, .16); g_ = np.random.default_rng(17); COT = []
def thac(m, x, z, w, y0, y1, seed):                                                           # thác băng: tấm uốn lượn bám mặt đá, chân loe
    r = np.random.default_rng(seed); C, R_ = 11, 9; P = np.zeros((R_, C, 3)); lon = r.uniform(-.25, .25, C)
    for i in range(R_):
        t = i / (R_ - 1); wi = w * (1 + .5 * t ** 2 + .10 * math.sin(i * 1.9 + seed)); P[i, :, 0] = x + np.linspace(-wi / 2, wi / 2, C); P[i, :, 1] = y1 + (y0 - y1) * t + (lon * .6 if 0 < i < R_ - 1 else 0); P[i, :, 2] = z + (1 - np.linspace(-1, 1, C) ** 2) * (.45 + .5 * t) + .9 * t ** 2 + lon * .5
    luoi(m, P, BTH, np.stack(np.meshgrid(np.linspace(2, 2 + min(214, w / U), C), np.linspace(2, 296, R_)), -1), dao=True)
    for j in range(max(3, round(w * 1.6))): nhu_bang(m, x + r.uniform(-w / 2, w / 2), y1 + .1, z + .55 + r.uniform(0, .3), r.uniform(1.0, 2.8), r.uniform(.12, .24), int(r.integers(3)))
mt = MV_.setdefault('thac_bang', M(at))
for _ in range(2600):                                                                          # cột đá trong vực: sát đường đông thì thấp, xa dần thì cao
    x, z = g_.uniform(31, 62), g_.uniform(-46, 9); dv = tr1(DVUC, x, z); 
    if dv < 2.6 or any(math.hypot(x - a, z - b) < 5.4 for a, b, *_ in COT): continue
    top = float(np.interp(z, (-40, -20, -4, 4, 9), (7.5, 5.5, 1.0, -2.6, -4.2))) + float(np.interp(x, (34, 46, 60), (-3.4, 0, 3.2))) + g_.uniform(-1.4, 1.4); r = g_.uniform(1.9, 3.0) * (.8 if x < 40 else 1.); COT.append((x, z, r, top))
    khoi_da_(o_v('cot_vuc', x), x, z, r, r * .8, top - YV + .5, YV - .5, int(g_.integers(1 << 30)), False)
    if len(COT) % 2 == 0: thac(mt, x + g_.uniform(-.4, .4), z + r * .74, r * g_.uniform(.8, 1.2), YV, top - .3, len(COT))
for x, z, w, y1 in ((31.6, -13.2, 2.4, 4.4), (29.6, -1.8, 2.2, 2.0), (31.4, 5.6, 1.8, -.4), (37.4, 8.4, 2.4, -.5)): thac(mt, x, z, w, YV, y1, int(x * 7))
for x in np.arange(29, 67, 3.3):                                                              # dãy vách băng khép đáy vực phía bắc, che chân trời
    top = 6.4 + g_.uniform(-1.2, 1.8) + max(0, x - 44) * .08; X = x + g_.uniform(-.5, .5); Z = -43.5 + g_.uniform(-1, 1); khoi_da_(o_v('cot_vuc', X), X, Z, 2.7, 2.0, top - YV + .5, YV - .5, int(g_.integers(1 << 30)), False); COT.append((X, Z, 2.7, top))
    if g_.random() < .6: thac(mt, X, Z + 1.9, 2.3, YV, top - .5, int(x))
mt = MV_.setdefault('cot_bang', M(at)); n_ = 0
for _ in range(900):
    if n_ > 30: break
    x, z = g_.uniform(30, 60), g_.uniform(-36, 9)
    if tr1(DVUC, x, z) < 1.7 or any(math.hypot(x - a, z - b) < r + .5 for a, b, r, _t in COT): continue
    n_ += 1; i0 = len(mt.v); h = g_.uniform(3.4, 7.4) * float(np.interp(z, (-10, 8), (1.15, .82)))
    for dx, dz, k_, ng in ((0, 0, 1, g_.uniform(-6, 6)), (-.8, .3, .62, -17), (.9, .3, .70, 16), (.2, .8, .42, 5)): tinh_the(mt, dx * h * .22, dz, h * .115 * (.6 + .5 * k_), h * k_ * g_.uniform(.85, 1.1), ng, g_.uniform(3, 12), g_)
    doi_m(mt, i0, x, YV, z)
moc(f'vuc {len(COT)} cot da {n_} cum bang')

# ======================== bậc đá, đá hai bên dốc tuyết ========================
BM, BD_ = phien_(300, 60, (206, 190, 200), 34, 12, 1), phien_(300, 24, (132, 122, 148), 34, 8, 2); g_ = np.random.default_rng(3)
for k, (x0, z0, x1, z1), y0, y1 in (('bac_1', B1, YT1, YT2), ('bac_2', B2, YT2, YT3)):
    m = M(at); w, sau, h = x1 - x0, z1 - z0, y1 - y0; cau_thang(m, w - .9, h, sau, BM, BD_, TGS, DAS, .46, .34, .30); n = max(1, round(h / .30)); d = sau / n
    for i in range(n):                                                                        # tuyết đọng hai mép và lác đác trên mặt bậc
        y, z = (i + 1) * h / n, -i * d
        for e in (-1, 1): w_ = g_.uniform(.35, 1.0); a, b = sorted((e * (w / 2 - .45), e * (w / 2 - .45 - w_))); tuyet_phu(m, a, b, z - .02, z - d + .02, y, .10)
        if g_.random() < .5: a = g_.uniform(-1.5, .8); tuyet_phu(m, a, a + g_.uniform(.5, 1.1), z - .02, z - d * .9, y, .06)
    for e in (-1, 1): thanh(m, (e * (w / 2 - .22), .74, .0), (e * (w / 2 - .22), h + .44, -sau), .50, .12, TT64)
    m.v = [np.asarray(p) + np.array(((x0 + x1) / 2, y0, z1)) for p in m.v]
    for e, x in ((-1, x0 - .55), (1, x1 + .55)):                                              # đá chặn hai bên bậc, thấp dần
        for z in np.arange(z1 - .2, z1 - sau * .62, -1.25): _mot_khoi(m, x + g_.uniform(-.12, .12), z, .72, .72, max(.7, h * (z1 + .8 - z) / sau + .15), y0, g_, True, False)
    MH[k] = m
m = M(at); x0, z0, x1, z1 = DOC_T
for x in (x0 - .55, x1 + .55):
    for z in np.arange(z1 - .4, z1 - 4.2, -1.3): _mot_khoi(m, x + g_.uniform(-.12, .12), z, .78, .75, max(.6, YT2 * (z1 + .9 - z) / (z1 - z0) + .1), YT1, g_, True, False)
MH['da_doc'] = m

# ======================== trạm gác: đế đá, sàn gỗ có lan can, buồng gỗ sáng đèn, mái phủ tuyết ========================
def rang_cua_so(m, x, z, y0, y1, w=.42): hop6(m, x - w, x + w, y0, y1, z + .05, z - .04, SANG_, GOT); [thanh(m, (x + d, y0, z + .07), (x + d, y1, z + .07), .06, .06, GOT) for d in (-w * .36, w * .36)]; thanh(m, (x - w, (y0 + y1) / 2, z + .07), (x + w, (y0 + y1) / 2, z + .07), .06, .06, GOT)
SANG_ = phang((255, 204, 112)); m = M(at); r, rz, HB, HS = 2.35, 1.55, 2.1, 2.45; hop6(m, -r - .25, r + .25, -.1, .5, rz + .25, -rz - .25, TGT, DAN); hop6(m, -r, r, .5, HB, rz, -rz, TGS, DAS); tuyet_phu(m, -r - .25, r + .25, rz + .27, rz - .02, .5, .15)
for e in (-1, 1): hop6(m, e * (r - .24) - .32, e * (r - .24) + .32, .5, HB, rz + .1, rz - .5, DAN)
hop6(m, -.72, .72, 0, 1.62, rz + .14, rz - .1, GOT); hop6(m, -.56, .56, 0, 1.5, rz + .17, rz - .1, phang((58, 40, 46))); [thanh(m, (d, .06, rz + .2), (d, 1.46, rz + .2), .20, .05, GOS) for d in (-.4, -.13, .14, .41)]; hop6(m, -.95, .95, -.05, .16, rz + .85, rz, TGS, DAS)      # cửa gỗ, bệ
q, qz = r + .72, rz + .62; hop6(m, -q, q, HB, HS, qz, -qz, GOS, GOV)
for x in np.linspace(-q + .2, q - .2, 6): hop6(m, x - .11, x + .11, HB - .22, HB, qz + .1, rz - .3, GOT)
tuyet_phu(m, -q, q, qz + .03, qz - .42, HS, .15); T_ = np.linspace(-q + .12, q - .12, 6)
for x in T_: thanh(m, (x, HS, qz - .12), (x, HS + .86, qz - .12), .15, .15, GOT)
for z in np.linspace(-qz + .12, qz - .12, 4)[:-1]: [thanh(m, (e * (q - .12), HS, z), (e * (q - .12), HS + .86, z), .15, .15, GOT) for e in (-1, 1)]
for y, r_ in ((.42, .11), (.84, .15)): thanh(m, (-q, HS + y, qz - .12), (q, HS + y, qz - .12), .12, r_, GOS); [thanh(m, (e * (q - .12), HS + y, qz), (e * (q - .12), HS + y, -qz), .12, r_, GOS) for e in (-1, 1)]
tuyet_phu(m, -q, q, qz - .02, qz - .22, HS + .92, .10); w, wz = 1.85, 1.2; HC = 2.3
hop6(m, -w, w, HS, HS + HC, wz, -wz, GOS)
for x in (-w, -.62, .62, w): hop6(m, x - .13, x + .13, HS, HS + HC, wz + .1, wz - .16, GOT)
[rang_cua_so(m, x, wz + .02, HS + .86, HS + 1.66) for x in (-1.22, 0, 1.22)]; hop6(m, -w - .1, w + .1, HS + HC - .22, HS + HC, wz + .14, -wz - .1, GOT); hop6(m, -w - .06, w + .06, HS + .5, HS + .64, wz + .12, wz, GOT)
for x in (-q + .3, q - .3): [thanh(m, (x, HS, z), (x, HS + HC, z), .20, .20, GOT) for z in (qz - .3, -qz + .3)]
Y_ = HS + HC; hop6(m, -q + .1, q - .1, Y_ - .30, Y_ - .10, qz - .2, qz - .4, GOT)
_mv = cat_(aK('vo_duong/ai/mai_vang')); _m = Image.new('RGBA', (224, 78)); _m.paste(_mv.crop((0, 0, 112, 78)), (0, 0)); _m.paste(_mv.crop((208, 0, 320, 78)), (112, 0)); _m = np.array(_m).astype(float); _s = (lum(_m) > 118) & (np.mgrid[0:78, 0:224][0] < 62); _m[_s, :3] = (240, 237, 247); MV2 = Image.fromarray(_m.clip(0, 255).astype(np.uint8)); VIEN_T = [(14, 72), (24, 71), (36, 60), (46, 47), (52, 33), (57, 20), (62, 8), (74, 14)]
NGT = MV2.crop((84, 22, 140, 54)); YN = mai_khoi(m, MV2, 14, 74, VIEN_T, Y_ + .05, 0, qz + .12, NGT, GOS, tl=.93); tuyet_phu(m, -1.55, 1.55, .26, -.26, YN + .04, .16); YK = YN + 1.15
for e in (-1, 1): thanh(m, (e * .95, YN - .5, 0), (e * .55, YK - .1, 0), .17, .17, GOT)          # giá đỡ tù và trên nóc
thanh(m, (-.9, YK - .12, 0), (.9, YK - .12, 0), .2, .16, GOS); MH['tram_gac'] = m; HV['tram_gac'] = [(5.4, 4.2, 0, 0)]; m = M(at)
_tv = cat_(Image.open(KIM + 'tuyet_linh/ai/tu_va_1.png').convert('RGBA')); dun_khoi(m, _tv, .34, .85, YK, .17, .92, sau=True); CX_ = CX
xc_ = .85 + _tv.width * U * .92 / 2 - .85; thanh(m, (xc_ - .5, YK + .52, .30), (xc_ + .75, YK + .52, .30), .09, .09, GOT); co_vai(m, xc_ + .12, YK + .46, .32, .52, .12, True, 8, CX); MH['tu_va'] = m; print('tu va', _tv.size, 'noc', round(YN, 2))

# ======================== đống lửa hiệu, tổ chim ưng, mỏm đá của hạc ========================
m = M(at); hop6(m, -1.5, 1.5, -.1, .26, 1.3, -1.3, TGT, DAS); tien(m, [(1.25, .26), (1.32, .5), (1.05, .66), (.8, .7)], TGS, 14, 60)
for t in np.linspace(0, 6.283, 7)[:-1]: thanh(m, (1.12 * math.sin(t), .3, 1.12 * math.cos(t)), (1.46 * math.sin(t), 1.9, 1.46 * math.cos(t)), .16, .16, GOT)
tien(m, [(.5, .7), (1.0, 1.0), (1.42, 1.5), (1.5, 1.72), (1.36, 1.74), (.9, 1.5)], phang((126, 88, 62)), 16, 50); tien(m, [(1.44, 1.56), (1.56, 1.62), (1.56, 1.76), (1.42, 1.78)], VG, 16, 50); tien(m, [(1.30, 1.60), (.02, 1.66)], phang((150, 62, 36)), 14, 40)
for i in range(7): t = i * 2.4; a, b = .85 * math.sin(t), .85 * math.cos(t); thanh(m, (a, 1.56, b), (-a * .5, 1.92 + .1 * (i % 3), -b * .5), .17, .17, GOS if i % 2 else GOT)
dong_tuyet_(m, 0, .3, 2.3, 1.8, .26, seed=21); MH['lua_hieu'] = m; HV['lua_hieu'] = [(3.0, 2.7, 0, 0)]
def cao_nhat(m, x, z, r=.5): return max(p[1] for p in m.v if math.hypot(p[0] - x, p[2] - z) < r)
g_ = np.random.default_rng(12); YTO = []
for i, (x, z) in enumerate(TO):
    m = M(at); h = (2.6, 1.5)[i]; khoi_da_(m, 0, 0, 1.75, 1.35, h, seed=(88, 91)[i], bang=True); y = cao_nhat(m, 0, .1, .6) - .16
    for j in range(64):                                                                      # cành khô đan thành vành tròn
        t = g_.uniform(0, 6.283); r = g_.uniform(.72, 1.02); L = g_.uniform(.5, 1.0); yy_ = y + g_.uniform(.02, .46); go = t + math.pi / 2 + g_.uniform(-.5, .5); c_ = (r * math.sin(t), r * math.cos(t)); thanh(m, (c_[0] - L / 2 * math.sin(go), yy_, c_[1] - L / 2 * math.cos(go)), (c_[0] + L / 2 * math.sin(go), yy_ + g_.uniform(-.1, .16), c_[1] + L / 2 * math.cos(go)), .075, .075, (GOT, GOS, GOV)[j % 3])
    tien(m, [(.95, y - .05), (1.0, y + .3), (.72, y + .34), (.5, y + .12), (0, y + .08)], phang((104, 78, 60)), 14, 40)
    for a, b in ((-.2, .1), (.22, .0), (.02, -.24)): tien(m, [(.13, y + .12), (.19, y + .24), (.13, y + .38), (0, y + .44)], phang((236, 224, 200)), 8, 20, a, b)
    YTO.append(y + .30); MH[f'to_{i}'] = m; HV[f'to_{i}'] = [(3.4, 2.6, 0, 0)]
DAU_C = [(x, z, YTO[i]) for i, (x, z) in enumerate(TO)]                                          # chỗ chim ưng đậu trên cao: tổ và hai tảng đá riêng
for i, (x, z, a, h, sd) in enumerate(((-23.2, -28.6, 1.05, 1.7, 611), (24.6, -24.6, 1.0, 1.5, 617))):
    m = M(at); khoi_da_(m, 0, 0, a, a * .8, h, seed=sd); khoi_da_(m, a * .95, .35, a * .5, a * .45, h * .45, seed=sd + 1); y = cao_nhat(m, 0, .05, .3); DAU_C.append((x, z, y - (.20, .34)[i])); MH[f'mom_chim_{i}'] = m; HV[f'mom_chim_{i}'] = [(a * 2, a * 1.7, 0, 0)]
print('cho dau', [(x, z, round(y, 2)) for x, z, y in DAU_C]); m = M(at); khoi_da_(m, 0, -.2, 2.9, 1.5, 1.9, seed=321); khoi_da_(m, -2.7, .3, 1.0, .9, 1.1, seed=322); khoi_da_(m, 2.6, .5, .9, .8, .9, seed=323); HX, HZ = .5, .1; YH = cao_nhat(m, HX, HZ, .35); MH['mom_hac'] = m; HV['mom_hac'] = [(7.0, 3.4, 0, 0)]; print('hac', round(YH, 2))
co_khung('co_phai', 4.9, .98, 1.15); m = M(at)
for ds, t in RAO: rao(m, ds, (0, YT1, YT2, YT3)[t]); [RANH.append((math.dist(a, b) + .2, .4, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, -math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])))) for a, b in zip(ds, ds[1:])]
MH['rao_go'] = m
for i, (x, z, a) in enumerate(BC['da']): m = M(at); khoi_da_(m, 0, 0, a * 1.12, a * .82, a * 1.2, seed=1300 + i); MH[f'tang_{i}'] = m; chan_da(x, z, a * 1.05, a * .8)
MH.update(MV_); moc('do'); print({k: len(m.v) // 3 for k, m in MH.items() if len(m.v) > 24000})
