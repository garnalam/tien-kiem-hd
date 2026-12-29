# Phần đồ 3D của tools/hoa_luc_chau.py: mặt cát lõm hồ, vách đá đỏ, đình ngói đỏ, giếng đậy nắp, ụ giếng ngầm, lều vải, giàn nho, máng nước, rãnh đá, cây, lau.
moc('bat dau do')
class _A: n = 1.
# ======================== mặt cát (cách dựng của Hoàng Sa), chừa khe cho rãnh nước ========================
SC_ = SC; SC = SC[:NGO]                                                                       # gò trong bãi thoải, không cần kéo đỉnh lưới
RZ_, RX_ = np.array([p[1] for p in RANH_D]), np.array([p[0] for p in RANH_D]); xr = lambda z: float(np.interp(z, RZ_, RX_)); Z_R = 1.7      # từ đây xuống nam là rãnh đá
muon('hoa_hoang_sa_do.py', 'mb = M(_A()); bu = .75', 'for i in range(0, PH.shape[0] - K4 + 1, K4):'); SC = SC_
O_R = {}                                                                                      # hàng lưới -> khoảng cột chừa cho rãnh
for i in range(len(gz) - 1):
    if gz[i] >= Z_R: q = (xr(gz[i]), xr(gz[i + 1])); O_R[i] = (int((min(q) - .75 - BX0) // bu), int(-((BX0 - max(q) - .75) // bu)))
for i in range(0, PH.shape[0] - K4 + 1, K4):
    for j in range(0, PH.shape[1] - K4 + 1, K4):
        if PH[i:i + K4, j:j + K4].all() and not any(k in O_R and O_R[k][0] < j + K4 and O_R[k][1] > j for k in range(i, i + K4)): xong_[i:i + K4, j:j + K4] = True; tam([(i + K4, j), (i + K4, j + K4), (i, j + K4), (i, j)])
for i in range(PH.shape[0]):
    a, b = O_R.get(i, (0, 0))
    for j in range(PH.shape[1]):
        if not xong_[i, j] and not a <= j < b: tam([(i + 1, j), (i + 1, j + 1), (i, j + 1), (i, j)])
    if b:                                                                                     # hai dải cát áp sát thành rãnh
        for k in range(3):
            z0, z1 = gz[i] + bu * k / 3, gz[i] + bu * (k + 1) / 3
            for x0, x1, x2, x3 in ((gx[a], xr(z1) - .60, xr(z0) - .60, gx[a]), (xr(z1) + .60, gx[b], gx[b], xr(z0) + .60)):
                q = [(x0, z1), (x1, z1), (x2, z0), (x3, z0)]
                for t in (0, 1, 2, 0, 2, 3): x, z = q[t]; mb.v.append(np.array((x, max(0., cao_d(x, z)), z))); mb.t.append(uv_(x, z)); mb.n.append((0, 1, 0))
for g_x, cot in ((gx[0], range(0, 20)), (gx[-1], range(len(gx) - 21, len(gx) - 1))):          # mép đông tây soi gương ra ngoài tầm nhìn
    for i in range(0, len(gz) - 1):
        for j in cot: tam([(i + 1, j), (i + 1, j + 1), (i, j + 1), (i, j)], g_x)
mb.save(OUT + 'mat_cat.obj'); moc(f'mat cat {len(mb.v) // 3} tam giac')

# ======================== vách đá đỏ ========================
VT = [van_da(ap('vach_2'), (112., 54, 48), (190., 92, 62), (234., 148, 100)), van_da(ap('vach_2').transpose(Image.FLIP_LEFT_RIGHT).crop((40, 0, 256, 160)), (104., 50, 48), (178., 84, 60), (222., 138, 96)), van_da(ap('vach_1').crop((0, 0, 256, 160)), (98., 46, 46), (172., 80, 58), (216., 130, 90), .5)]; DINH = (204., 128, 90); V_ = Vach(VT, DINH, 41)
NUI_M = na(NUI) & (SDD < 0); SDN = co_dau(NUI_M); MT = {k: M(at) for k in ('vach_tb', 'vach_db', 'vach_t', 'vach_d')}; g = np.random.default_rng(5); CH = []; O_ = {}
def thua(x, z, s):
    k = (int(x // 3), int(z // 3)); return all(math.hypot(x - a, z - b) > min(s, q) for i in (-1, 0, 1) for j in (-1, 0, 1) for a, b, q in O_.get((k[0] + i, k[1] + j), ()))
for lan in range(2):                                                                          # lượt 1: hàng sát mép, đá thấp; lượt 2: đá to phía sau
    q = np.argwhere(NUI_M & ((-SDD > .75) & (-SDD < 1.7) if lan == 0 else (-SDD >= 1.7) & (-SDD < 7.6)) & (np.abs(bx) < 62)); q = q[g.permutation(len(q))[:9000 if lan == 0 else 7000]]
    for i, j in q:
        x, z = float(bx[i, j]), float(bz[i, j]); d = -float(SDD[i, j]); r = float(np.clip(d * .80, .62, 2.1)); s = r * 1.24
        if SDN[i, j] < r * .35 or not thua(x, z, s): continue
        O_.setdefault((int(x // 3), int(z // 3)), []).append((x, z, s)); ben = abs(x) > 41 and z > 0; h = (.9 + d * .72) * (.70 + .52 * abs(math.sin(x * .23 + z * .19 + 1.1))) * g.uniform(.82, 1.14); h = min(h, 3.6 if ben else 5.6); y = max(0., tr1(CAO_, x, z)) * .7
        V_.cot(MT['vach_t' if ben and x < 0 else 'vach_d' if ben else 'vach_tb' if x < -8 else 'vach_db'], x, z, r, h + y + .2, -.2, d > 3 and g.random() < .5); CH.append((x, z, r, h))
MH.update(MT); print('cot da', len(CH), {k: len(m.v) // 3 for k, m in MT.items()})
for k, r, h, sd in (('da_nho', .52, .5, 3), ('da_nho_b', .38, .34, 4), ('da_vua', .82, .95, 5), ('da_to', 1.12, 1.45, 9), ('da_to_b', 1.05, 1.25, 12)): m = M(at); V2 = Vach(VT, DINH, sd); V2.cot(m, 0, 0, r, h + .2, -.2, False); V2.cot(m, r * .95, r * .3, r * .55, h * .55 + .2, -.2, False); r > 1 and V2.cot(m, -r * .8, r * .45, r * .5, h * .4 + .2, -.2, False); MH[k] = m
moc('vach')

# ======================== đình bốn cột, mái chóp ngói đỏ nâu ========================
YD, KZ = .40, .86; G4 = [math.pi / 4 + i * math.pi / 2 for i in range(5)]; d4 = lambda R, i: (R * math.sqrt(2) * math.sin(G4[i % 4]), R * math.sqrt(2) * math.cos(G4[i % 4]) * KZ); m = M(at); DAX, DAX_S = phang((186, 164, 142)), phang((208, 186, 160))
LD_ = YS(lat_vuong(*np.meshgrid(np.arange(210) * U, np.arange(180) * U), (206., 184, 158), .8, 9, .05, .78)); hop6(m, -4.0, 4.0, -.1, .20, 3.44, -3.44, DAX, DAX_S); hop6(m, -3.62, 3.62, .20, YD, 3.06, -3.06, DAX, LD_); hop6(m, -1.3, 1.3, -.1, .2, 3.86, 3.4, DAX, DAX_S)
GTOI = toi(GO_S, (1.02, .74, .68)); GTOI_X = toi(GO_X, (.92, .70, .64)); XC, ZC_ = 2.9, 2.3
for ex in (-1, 1):
    for ez in (-1, 1): x, z = ex * XC, ez * ZC_; hop6(m, x - .27, x + .27, YD, YD + .26, z + .27, z - .27, DAX, DAX_S); tien(m, [(.17, YD + .2), (.17, 3.75)], GTOI, 10, 40, x, z); [thanh(m, (x, 3.1, z), (x - ex * a, 3.62, z - ez * b), .12, .14, GTOI_X) for a, b in ((.62, 0), (0, .62))]
for z in (-ZC_, ZC_): hop6(m, -XC - .3, XC + .3, 3.56, 3.80, z + .11, z - .11, GTOI_X); hop6(m, -XC, XC, 3.18, 3.30, z + .07, z - .07, GTOI_X)
for x in (-XC, XC): thanh(m, (x, 3.68, -ZC_ - .3), (x, 3.68, ZC_ + .3), .22, .24, GTOI_X); thanh(m, (x, 3.24, -ZC_), (x, 3.24, ZC_), .14, .12, GTOI_X)
for a, b, z in ((-XC, XC, -ZC_),): hop6(m, a, b, YD + .78, YD + .90, z + .09, z - .09, GTOI_X); hop6(m, a, b, YD + .14, YD + .24, z + .07, z - .07, GTOI_X); [hop6(m, x - .05, x + .05, YD + .2, YD + .8, z + .05, z - .05, GTOI) for x in np.linspace(a + .4, b - .4, 9)]
i0 = len(m.v); tien(m, [(.26, 0), (.20, .1), (.14, .5), (.62, .58), (.64, .68), (0, .68)], DAX_S, 14, 60); tien(m, [(.10, .68), (.16, .74), (.15, .86), (.05, .92), (0, .96)], phang((196, 92, 70)), 10, 20, -.12, -.05); [tien(m, [(.22, 0), (.26, .16), (.24, .36), (0, .38)], DAX, 10, 40, 1.1 * math.cos(a), 1.0 * math.sin(a)) for a in (.3, 1.6, 2.9)]; m.v[i0:] = [np.asarray(v) + (0, YD, -.5) for v in m.v[i0:]]
for e in (-1, 1): den_treo(m, e * 1.9, 3.5, ZC_ + .12, .46, .08, .12)
MH['dinh'] = m
MD = Image.open(G + '/gen_ai/ban_do/thuy/lien_hoa_trach/ai/mai_dinh.png').convert('RGBA').resize((256, 256), Image.LANCZOS); a = np.array(MD).astype(float); L = lum(a) / 92.; a[..., :3] = np.dstack([L * 142, L * 62, L * 54]) + np.clip(L - 1.25, 0, 1)[..., None] * (60, 44, 34); a[..., 3] = np.where(a[..., 3] > 90, 255, 0); MD = Image.fromarray(a.clip(0, 255).astype(np.uint8))
m = M(at); YE, RH_, RM = 3.66, 2.75, 4.15; R_, C = 13, 13
for i in range(4):
    P = np.zeros((R_, C, 3)); uv = np.zeros((R_, C, 2)); A, B = np.array(d4(1, i)), np.array(d4(1, i + 1))
    for r in range(R_):
        v = r / (R_ - 1); py = 250 - v * 249; hw = np.interp(py, [0, 208], [15.5, 123]) if py < 208 else 125
        for c_ in range(C): u = 2 * c_ / (C - 1) - 1; R = RM * (1 - v) + .10 * v + .42 * abs(u) ** 4 * (1 - v) ** 2.2; q = A + (B - A) * (u + 1) / 2; P[r, c_] = (q[0] * R, YE + RH_ * (.40 * v + .60 * v * v) + .74 * abs(u) ** 3.4 * (1 - v) ** 2.6, q[1] * R); uv[r, c_] = (128 + u * hw, py)
    luoi(m, P, MD, uv); P2 = np.stack([P[0] - (0, .18, 0), P[0]]); luoi(m, P2, lat2(GTOI_X, 230, 9), np.stack([np.stack([np.linspace(0, 228, C), np.full(C, 7.)], -1), np.stack([np.linspace(0, 228, C), np.zeros(C)], -1)]))
NOCD = phang((122, 58, 50)); tien(m, [(.34, YE + RH_ - .22), (.42, YE + RH_), (.28, YE + RH_ + .14), (.16, YE + RH_ + .22), (.30, YE + RH_ + .44), (.30, YE + RH_ + .62), (.12, YE + RH_ + .86), (.04, YE + RH_ + 1.2), (0, YE + RH_ + 1.24)], NOCD, 12, 60); MH['mai_dinh'] = m

# ======================== giếng đậy nắp gỗ, ụ giếng ngầm ========================
GDA = gach(260, 40, (188, 166, 146), 13, 26, 5); m = M(at); tien(m, [(2.34, -.1), (2.34, .12), (2.24, .16), (1.86, .16)], DAX, 20, 60); tien(m, [(1.84, .10), (1.78, .80), (1.88, .82), (1.88, .98), (1.42, .98), (1.42, .62)], GDA, 20, 200)
NAP = np.array(lat2(VAN_S, 76, 76)).astype(float); _y, _x = np.mgrid[0:76, 0:76] - 37.5; NAP[..., :3] *= np.where(np.abs(((_x + 38) % 11) - 5.5) > 4.6, .58, 1)[..., None] * (1 + .10 * np.sin(np.floor((_x + 38) / 11) * 2.3))[..., None]; NAP[..., :3] *= (1.06, .86, .74); NAP = Image.fromarray(NAP.clip(0, 255).astype(np.uint8))
tien(m, [(1.52, .98), (1.52, 1.10)], GTOI_X, 20, 200); dia(m, 1.52, 1.10, NAP, 20)
for z in (-.62, .62): hop6(m, -1.30, 1.30, 1.10, 1.22, z + .12, z - .12, GTOI_X)
for a0, a1 in zip(np.linspace(0, 2 * math.pi, 9), np.linspace(0, 2 * math.pi, 9)[1:]): thanh(m, (.24 * math.cos(a0), 1.17, .24 * math.sin(a0)), (.24 * math.cos(a1), 1.17, .24 * math.sin(a1)), .07, .07, CHI)
for a, r in ((.4, .5), (2.2, .42), (3.9, .36), (5.4, .3)): V2 = Vach(VT, (196., 168, 144), int(a * 9)); V2.cot(m, 2.5 * math.cos(a), 2.4 * math.sin(a), r, r * .9 + .1, -.1, False)
MH['gieng'] = m; DUN = phang((222, 164, 108)); DUN_T = phang((188, 128, 84)); LO_T = phang((58, 34, 30))
for k, s, sd in (('u_gieng', 1., 1), ('u_gieng_b', .82, 2)):
    m = M(at); g_u = np.random.default_rng(sd); tien(m, [(1.60 * s, -.06), (1.30 * s, .20 * s), (1.0 * s, .50 * s), (.80 * s, .62 * s)], DUN, 14, 160); tien(m, [(.80 * s, .62 * s), (.62 * s, .60 * s), (.50 * s, .40 * s)], DUN_T, 14, 90); dia(m, .56 * s, .44 * s, LO_T, 12)
    V2 = Vach(VT, DINH, 20 + sd); [V2.cot(m, .76 * s * math.cos(a), .76 * s * math.sin(a), g_u.uniform(.17, .26), g_u.uniform(.26, .40), .42 * s, False) for a in np.arange(0, 6.2, .74)]; MH[k] = m

# ======================== lều vải đỏ của bọn cướp ========================
m, mm = M(at), M(at); THAM = tham_dai(5.4, 3.0); hop6(m, -2.5, 2.9, 0, .04, 2.5, -.5, phang((112, 22, 34)), THAM); GKHO = toi(GO_X, (.86, .90, .80)); DAY_ = phang((150, 112, 74))
for x, z, h in ((-3.8, -2.6, 3.7), (3.8, -2.6, 3.6), (-3.8, 1.0, 2.95), (3.8, 1.0, 2.9), (0, -2.6, 3.75)):
    ong(m, [(x, -.2, z), (x + .04, h * .5, z), (x, h + .12, z)], [.12, .11, .09], GKHO, 7, 9)
    ong(m, [(x, h - .1, z), (x + (.9 if x > 0 else -.9 if x < 0 else 0), .02, z + (.9 if z > 0 else -.9))], [.03, .03], DAY_, 5) if x else None
VAID = mau_lai(VAI, (196, 46, 44), 128., 1.2, 50); DIEMD = mau_lai(DIEM, (182, 40, 40), 118., 1.2, 60); mai_vai(mm, -4.1, 4.1, -2.75, 3.72, 1.15, 2.92, VAID, .26, 2, DIEMD, .5); MH['leu'], MH['mai_leu'] = m, mm
KN = tach(Image.open(HOA + 'cho_sa_mac/ai/kien.png').convert('RGBA')); print('kien', [t.size for t in KN])
for i, t in enumerate(KN[:4]): khoi_do(f'kien_{i}', t, .2, .74)
m = M(at); SA_ = phang((74, 46, 34))                                                          # thùng gỗ chồng
for x, z, s, y in ((-.62, 0, 1.04, 0), (.56, .1, 1.0, 0), (-.1, -.1, .92, 1.02)):
    hop6(m, x - s / 2, x + s / 2, y, y + s * .94, z + s / 2, z - s / 2, lat2(VAN_S, 26, 24), lat2(VAN_S, 26, 26))
    for e in (-1, 1): hop6(m, x + e * (s / 2 - .06) - .07, x + e * (s / 2 - .06) + .07, y, y + s * .96, z + s / 2 + .03, z - s / 2 - .03, GTOI_X); hop6(m, x - s / 2 - .02, x + s / 2 + .02, y + (s * .82 if e > 0 else .02), y + (s * .96 if e > 0 else .16), z + s / 2 + .03, z - s / 2 - .03, GTOI_X)
MH['thung_go'] = m; VOR = [toi(q, (1.0, .86, .80)) for q in VO_N_]
for i in range(3): m = M(at); dun_khoi(m, VOR[(0, 2, 3)[i]], 1.1, 0, 0, .55, .56, sau=True); MH[f'vo_{i}'] = m

# ======================== giàn nho (cách dựng của Phố Đá Đỏ) ========================
AI_N = HOA + 'pho_da_do/ai/'; a9_ = lambda k: Image.open(AI_N + k + '.png').convert('RGBA'); VO_N = toi(GO_S, (.82, .80, .72)); PX0, PX1, PZ0, PZ1, PY = -3.8, 3.8, -2.8, 2.8, 3.1; m = M(at)
muon('hoa_pho_da_do.py', 'for x in np.linspace(PX0, PX1, 3):', 'def tan_(im, y'); muon('hoa_pho_da_do.py', 'def tan_(im, y', "MH['tan_nho'] = m"); MH['tan_nho'] = m

# ======================== máng nước, rãnh đá, tường thấp ========================
m = M(at); hop6(m, -2.4, 2.4, -.05, .14, 1.2, -1.2, DAX); [hop6(m, *a, GDA, DAX_S) for a in ((-2.3, 2.3, .1, .82, 1.1, .74), (-2.3, 2.3, .1, .82, -.74, -1.1), (-2.3, -1.94, .1, .818, .76, -.76), (1.94, 2.3, .1, .818, .76, -.76))]; hop6(m, -1.96, 1.96, .12, .2, .76, -.76, phang((92, 84, 78))); MH['mang'] = m
m = M(at); RD_ = [(xr(z), z) for z in np.arange(Z_R - .4, 56.5, 1.04)]; g = np.random.default_rng(3); DR3 = [toi(DAX, (k, k, k)) for k in (.90, 1., 1.08)]; DS3 = [toi(DAX_S, (k, k, k)) for k in (.92, 1., 1.05)]; LONG = phang((150, 128, 104))
for (x0, z0), (x1, z1) in zip(RD_, RD_[1:]):
    L = math.dist((x0, z0), (x1, z1)); goc = -math.degrees(math.atan2(z1 - z0, x1 - x0)); i0 = len(m.v); hop6(m, -L / 2 - .02, L / 2 + .02, -.62, -.56, .48, -.48, LONG)
    for e in (-1, 1): k = int(g.integers(3)); a, b = sorted((e * .42, e * (.98 + g.uniform(-.06, .08)))); hop6(m, -L / 2 + .02, L / 2 - .02, -.62, .055 + g.uniform(0, .05), b, a, DR3[k], DS3[k])
    xoay_m(m, goc, (x0 + x1) / 2, (z0 + z1) / 2, i0)
MH['ranh_da'] = m
m = M(at); GT = gach(300, 40, (206, 176, 146), 14, 30, 11)
for e, x in ((-1, -3.4), (1, 3.2)): hop6(m, x - .40, x + .40, -.1, .86, 38.2, 30.9, GT, DAX_S); hop6(m, x - .48, x + .48, .84, .98, 38.2, 30.86, DAX_S); hop6(m, x - .56, x + .56, -.1, 1.34, 31.7, 30.6, GT, DAX_S); hop6(m, x - .64, x + .64, 1.32, 1.48, 31.78, 30.52, DAX_S); hop6(m, x - .40, x + .40, -.1, .86, 56, 38.2, GT, DAX_S)
MH['tuong_nam'] = m; cot_co('cot_phuong', CPH, 5.0, .42); chau_lua('chau', 1.05); moc('nha')

# ======================== cây, bụi, lau ========================
def co_anh(im, k): im = im.resize((max(8, round(im.width * k)), max(8, round(im.height * k))), Image.LANCZOS); a = np.array(im); a[..., 3] = np.where(a[..., 3] > 128, 255, 0); return Image.fromarray(a)
HDM = Image.open(AIB + 'ai/ho_duong.png').convert('RGBA'); HDM = HDM.crop(HDM.getbbox()); _a = np.array(HDM).astype(float); _v = (_a[..., 0] > 90) & (_a[..., 1] > _a[..., 0] * .52) & (_a[..., 2] < _a[..., 1] * .72); _a[_v, :3] *= (.66, .96, .86); HDX = Image.fromarray(_a.clip(0, 255).astype(np.uint8))
for i, k in enumerate((.70, .58, .46)): khoi(f'duong_{i}', ImageOps.mirror(co_anh(HDM, k)) if i % 2 else co_anh(HDM, k), 13, 4, 1., .3); khoi(f'duong_x{i}', co_anh(HDX, k) if i % 2 else ImageOps.mirror(co_anh(HDX, k)), 13, 4, 1., .3)
for i in range(1, 5):
    b = np.array(Image.open(AIB + f'ai/bui_{i}.png').convert('RGBA')); rr = np.nonzero((b[..., 3] > 0).any(1))[0]; b[rr[-1] - 1:] = 0; b = Image.fromarray(b); b = b.crop(b.getbbox()); khoi(f'bui_{i}', co_anh(b, .66), 13, 4, 1., .4)
LAU = toi(hs('lau'), (1.02, .90, .66)); khoi('lau', LAU, 14, 4, .94, .5); khoi('lau_b', ImageOps.mirror(LAU), 14, 4, .78, .5); khoi('lau_n', LAU, 12, 4, .62, .45); khoi('lau_n2', ImageOps.mirror(LAU), 12, 4, .50, .45); khoi('co_kho', CAYN[1], 10, 4, 1.05, .3); khoi('co_kho_n', CAYN[2], 8, 3, .95, .3); moc('do')
