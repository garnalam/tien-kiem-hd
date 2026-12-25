# Phần giữa của tools/tho_hoang_cung.py (chạy từ tệp đó): điện chính, hai gian bên, đỉnh kê, khánh đá, đá dựng, bồn cây, cờ.
GS2 = gach(460, 34, (174, 159, 130), 13, 34, 11); TOI = phang((52, 36, 28)); DAY_ = phang((150, 116, 74))
_g = np.random.default_rng(6); _n = _g.random((44, 130)); HKE = YS(np.where(_n[..., None] < .20, np.array((196., 138, 48)), np.where(_n[..., None] < .62, np.array((234., 184, 78)), np.array((250., 214, 116))))); HKE = HKE.resize((260, 88), Image.NEAREST)      # hạt kê
_c = cat_(aP('cua_dien')); CUAD = toi(_c, (1.95, 1.72, 1.38)); print('cua', CUAD.size); HKEH = cat_(Image.open(G + '/gen_ai/ban_do/tho/pho_bac_thang/ai/huy_ke.png').convert('RGBA'))
def cot_(m, x, z, y0, y1, r=.34):                                                          # cột gỗ tròn, đế đá trống
    hop6(m, x - r - .26, x + r + .26, y0, y0 + .18, z + r + .26, z - r - .26, DTT, DTB); tien(m, [(r + .20, y0 + .18), (r + .28, y0 + .36), (r + .20, y0 + .54), (r, y0 + .56)], DTN, 14, 60, x, z); tien(m, [(r, y0 + .54), (r, y1)], hoa_dien.SON_C, 14, 60, x, z); tien(m, [(r + .02, y1 - .72), (r + .06, y1 - .68), (r + .06, y1 - .52), (r + .02, y1 - .48)], GNT, 14, 46, x, z)
def ma_bac(m, nua, cao, sau, z, y=0.):                                                     # bậc đá có hai má dốc, trụ thấp ở chân; chân ở z, lên về bắc
    i0 = len(m.v); thang(m, nua * 2, cao, sau, 0, 0)
    for e in (-1, 1): a, b = sorted((e * nua, e * (nua + .62))); xien(m, a, b, .08, 0, -sau, cao, .40, GS2, DTN); c_ = e * (nua + .31); hop6(m, c_ - .44, c_ + .44, 0, 1.02, .62, -.30, GS2, DTB); hop6(m, c_ - .54, c_ + .54, 1.02, 1.20, .72, -.40, DTN)
    m.v[i0:] = [np.asarray(p) + np.array((0, y, z)) for p in m.v[i0:]]

# ======================== điện chính: nền ========================
ZT, ZSL, YC = -11.6, -16.8, HN + 6.0; GHX, GHZ = 4.9, -14.4                                 # hàng cột trước, vách sau, đỉnh cột; chỗ hai ghế
def san_dien(X, Z):                                                                         # nền điện: đá mòn; giữa nền còn dấu hai ghế từng kê sát và vết kéo sang hai bên
    a = np.where(((Z > NZ0 - .55) | (np.abs(X) > NX - .55))[..., None], lat_vuong(X, Z, (208., 193, 162), 1.35, 21), lat_vuong(X, Z, (188., 171, 138), 1.2, 31, .05, .82)); g = np.kron(np.random.default_rng(4).random((X.shape[0] // 2 + 1, X.shape[1] // 2 + 1)), np.ones((2, 2)))[:X.shape[0], :X.shape[1]]
    a *= (1 - .34 * np.exp(-np.clip(Z - ZSL, 0, 9) / .8))[..., None]
    for e in (-1, 1):
        x, z = np.abs(X - e * 1.30), np.abs(Z - GHZ); d = np.minimum(1.14 - x, .88 - z); k = (d > 0) & (g < np.clip(d / .26, 0, 1)); a[k] *= 1.17      # chỗ ghế che bao năm nên đá còn sáng, mạch gạch vẫn thấy
        for dz in (-.62, .62):                                                              # dấu bốn chân ghế, từ đó hai vệt kéo lê ra chỗ ghế bây giờ
            for dx in (-.90, .90): k = (np.abs(X - e * 1.30 - dx) < .17) & (np.abs(Z - GHZ - dz) < .13); a[k] *= .56
            t = (X * e - 2.40) / (GHX - .95 - 2.40); w = np.abs(Z - GHZ - dz - .07 * np.sin(t * 4 + dz)); k = (t > 0) & (t < 1.1) & (w < .13) & (g > .10); a[k & (w > .065)] *= .64; a[k & (w <= .065)] *= 1.16
    return a
m = M(at2); mat_ngang(m, -NX, NX, NZ0, ZSL - .4, HN, san_dien); MH['san_dien'] = m
m = M(at); hop6(m, -NX, NX, 0, HN - .02, NZ0, NZ1, GS2, DTB); hop6(m, -NX - .16, NX + .16, 0, .40, NZ0 + .22, NZ1, DTT, DTB); hop6(m, -NX - .10, NX + .10, HN - .24, HN + .02, NZ0 + .14, NZ0 - .3, DTN)
for e in (-1, 1): hop6(m, *sorted((e * (NX - .3), e * (NX + .10))), HN - .24, HN + .02, NZ0 + .14, NZ1, DTN)
for x in [e * (4.9 + 1.94 * i) for e in (-1, 1) for i in range(6)]: hop6(m, x - .74, x + .74, .62, HN - .42, NZ0 + .06, NZ0 - .1, DTB, DTN)      # ô đá nổi mặt nền
ma_bac(m, 3.6, HN, 3.7, NZ0 + 3.7)
for e in (-1, 1):                                                                          # lan can đá thấp mép hiên
    X_ = np.linspace(4.7, NX - .2, 6)
    for x in X_: hop6(m, e * x - .17, e * x + .17, HN, HN + .80, NZ0 - .04, NZ0 - .38, DTB, DTN); hop6(m, e * x - .23, e * x + .23, HN + .80, HN + .92, NZ0 + .02, NZ0 - .44, DTN)
    for p, q_ in zip(X_, X_[1:]): u0, u1 = sorted((e * (p + .17), e * (q_ - .17))); hop6(m, u0, u1, HN + .50, HN + .64, NZ0 - .12, NZ0 - .30, DTN); hop6(m, u0, u1, HN + .08, HN + .36, NZ0 - .14, NZ0 - .28, GS2, DTB)
MH['nen_dien'] = m

# ======================== điện chính: thân ========================
m = M(at); CO_ = [-13., -7.9, 7.9, 13.]; w = 13.5; h = CUAD.height * U * DOC * (w / (CUAD.width * U)); k_ = min(1., (YC - HN + .2) / h)
for i in (0, 1): a = -13.5 + w * i; t = CUAD if i == 0 else ImageOps.mirror(CUAD); _qa(m, t, (a, HN, ZSL), (a + w, HN, ZSL), (a + w, HN + h, ZSL), (a, HN + h, ZSL), (0, 0, 1))
print('vach dien cao', round(h, 2)); hop6(m, -13.7, 13.7, HN, YC + .3, ZSL - .02, NZ1 + .8, TRAT, DTB); hop6(m, -13.6, 13.6, HN + h - .02, YC + .3, ZSL + .05, ZSL - .3, GNT); hop6(m, -13.6, 13.6, HN, HN + .24, ZSL + .16, ZSL, DTB, DTN)
for e in (-1, 1):                                                                          # hai vách bên
    i0 = len(m.v); L = ZT - ZSL; hop6(m, -L / 2, L / 2, HN, YC, .16, -.16, TRAT, DTB); hop6(m, -L / 2, L / 2, HN, HN + .7, .24, -.24, CDA, DTB); hop6(m, -L / 2, L / 2, HN + 3.2, HN + 3.42, .22, -.22, GNN); xoay_m(m, -90 * e, e * 13.2, (ZT + ZSL) / 2, i0)
for x in CO_: cot_(m, x, ZT, HN, YC)
for x in (-7.9, 7.9): cot_(m, x, ZSL + .55, HN, YC, .26); hop6(m, x - .15, x + .15, YC - .55, YC - .2, ZT - .2, ZSL, GN)
hop6(m, -13.6, 13.6, YC - .60, YC - .08, ZT + .24, ZT - .24, GNN); hop6(m, -13.9, 13.9, YC - .08, YC + .42, ZT + .34, ZT - .34, GNT)
for x in np.arange(-13.2, 13.3, 1.65): hop6(m, x - .14, x + .14, YC + .02, YC + .36, ZT + 1.3, ZT + .3, GN)
for x in CO_:                                                                              # tay đỡ xà
    for e in (-1, 1): abs(x + e * .9) < 13.4 and thanh(m, (x, YC - 1.35, ZT), (x + e * .9, YC - .56, ZT), .15, .17, GN)
hop6(m, -1.55, 1.55, YC - 1.50, YC - .30, ZT + .36, ZT + .20, GNT); hop6(m, -1.40, 1.40, YC - 1.38, YC - .42, ZT + .42, ZT + .34, GNS); _h = toi(HKEH, (1.7, 1.55, 1.2)).resize((26, 26), Image.LANCZOS); _a = np.array(_h); _a[..., 3] = np.where(_a[..., 3] > 128, 255, 0); dun_khoi(m, Image.fromarray(_a), .08, 0, YC - 1.44, ZT + .50, .82)      # biển gỗ khắc bông kê, chung cho hai phái
for x in (-10.4, 10.4): den_treo(m, x, YC - .58, ZT + .05, .50, .14, .05, DEN)
for e in (-1, 1): den_treo(m, e * 3.1, YC - .58, ZT + .05, .42, .14, .05, DEN)
MH['than_dien'] = m
m = M(at); ZM = -15.6; ye = YC + .72; mai_lon(m, -17.0, 17.0, ZM, 6.2, ye, 4.6, (4.0, 4.0), 1.25, cat_=.52, kt=1.35); fy = ye + 4.6 * (.58 * .52 + .42 * .52 ** 2)      # mái dưới
hop6(m, -10.6, 10.6, fy - .5, fy + 1.4, ZM + 2.9, ZM - 2.9, GNT); hop6(m, -10.9, 10.9, fy + 1.12, fy + 1.52, ZM + 3.05, ZM - 3.05, GNN)
for x in np.arange(-10, 10.1, 2.0):
    hop6(m, x - .13, x + .13, fy - .2, fy + 1.24, ZM + 3.02, ZM + 2.88, GN)
    if x < 9.9: hop6(m, x + .2, x + 1.8, fy + .20, fy + 1.0, ZM + 2.96, ZM + 2.86, phang((226, 196, 140))); [hop6(m, x + .2 + .4 * j - .04, x + .2 + .4 * j + .04, fy + .20, fy + 1.0, ZM + 3.0, ZM + 2.9, GN) for j in range(1, 4)]      # cửa gió giữa hai tầng mái
Y2 = mai_lon(m, -12.8, 12.8, ZM, 4.7, fy + 1.8, 3.0, (3.4, 3.4), 1.15, kt=1.35); print('noc dien', round(Y2, 2)); [dau_noc(m, Y2 + .4, ZM, e * 5.6) for e in (-1, 1)]; MH['mai_dien'] = m; moc('dien')

# ======================== hai ghế đá ========================
GHE = cat_(aP('ghe_da')); gw, gh = GHE.size; print('ghe', GHE.size); _a = np.array(GHE).astype(float); _a[..., :3] = nd.uniform_filter(_a[..., :3], (2, 2, 0)) * .55 + _a[..., :3] * .45; GHE = Image.fromarray(_a.clip(0, 255).astype(np.uint8))
m = M(at); tl = .52; r = lambda y: (gh - y) * U * DOC * tl; X_ = lambda c: (c - gw / 2) * U * tl
dun_khoi(m, GHE.crop((0, 0, gw, 66)), .42, 0, r(66), -.42, tl, sau=True); dun_khoi(m, GHE.crop((0, 62, gw, gh)), 1.35, 0, 0, .55, tl)
for c0, c1 in ((0, 20), (gw - 20, gw)): dun_khoi(m, GHE.crop((c0, 35, c1, 77)), 1.12, X_((c0 + c1) / 2), r(77), .62, tl)
MH['ghe_da'] = m

# ======================== hai gian bên: dựng quanh gốc, mặt nhìn ra nam; e = -1 gian Rìu, 1 gian Đàn ========================
GCX, YB = (GX0 + GX1) / 2, HB + 5.0; NG2, SG = (GX1 - GX0) / 2, 5.2                          # tim gian, đỉnh cột; nửa rộng nền
for e, ten in ((-1, 'riu'), (1, 'dan')):
    m = M(at2); mat_ngang(m, -NG2, NG2, GZ0, .2, HB, lambda X, Z: lat_vuong(X, Z, (198., 182, 150), 1.3, 24 + e, .05, .80) * (1 - .30 * np.exp(-np.clip(Z - .5, 0, 9) / .8))[..., None]); MH['san_' + ten] = m
    m = M(at); hop6(m, -NG2, NG2, 0, HB - .02, GZ0, GZ1, GS2, DTB); hop6(m, -NG2 - .08, NG2 + .08, HB - .20, HB + .02, GZ0 + .12, GZ0 - .3, DTN); hop6(m, -NG2 - .12, NG2 + .12, 0, .26, GZ0 + .18, GZ1, DTT, DTB)
    for s in (-1, 1): hop6(m, *sorted((s * (NG2 - .3), s * (NG2 + .08))), HB - .20, HB + .02, GZ0 + .12, GZ1, DTN)
    i0 = len(m.v); thang(m, 2.8, HB, 1.7, 0, 0); [hop6(m, *sorted((s * 1.4, s * 1.72)), 0, HB + .04, -.55, -1.7, GS2, DTN) for s in (-1, 1)]; xoay_m(m, -90 * e, -e * (NG2 + 1.7), 4.4, i0)      # bậc nhỏ quay vào sân
    hop6(m, -5.6, 5.6, HB, YB + .3, .40, GZ1 + .4, toi(TRAT, (1.06, 1.05, 1.02)), DTB); hop6(m, -5.55, 5.55, HB + .2, HB + .86, .48, .38, CDA, DTB); hop6(m, -5.55, 5.55, HB + 3.55, HB + 3.75, .50, .38, GNN); [hop6(m, x - .13, x + .13, HB + .86, YB, .52, .38, GNN) for x in (-5.3, -2.75, 0, 2.75, 5.3)]      # vách trát sáng để giá rìu, giá đàn nổi lên; hop6(m, -5.55, 5.55, HB, HB + .2, .56, .42, DTB, DTN)
    i0 = len(m.v); hop6(m, -2.55, 2.55, HB, YB, .15, -.15, TRAT, DTB); hop6(m, -2.55, 2.55, HB, HB + .66, .23, -.23, CDA, DTB); hop6(m, -2.55, 2.55, HB + 2.8, HB + 3.0, .21, -.21, GNN); xoay_m(m, -90 * e, e * 5.4, 3.0, i0)      # vách phía ngoài, phía sân để ngỏ
    for x in (-SG, SG): cot_(m, x, 5.6, HB, YB, .26)
    cot_(m, -e * SG, .9, HB, YB, .22); hop6(m, -5.5, 5.5, YB - .5, YB - .06, 5.6 + .2, 5.6 - .2, GNN); hop6(m, -5.8, 5.8, YB - .06, YB + .36, 5.6 + .28, 5.6 - .28, GNT); hop6(m, *sorted((-e * SG - .18, -e * SG + .18)), YB - .5, YB + .36, 5.6, .4, GNT)
    for x in np.linspace(-5.2, 5.2, 9): hop6(m, x - .12, x + .12, YB, YB + .30, 6.7, 5.8, GN)
    for x in (-SG, SG): s = 1 if x < 0 else -1; thanh(m, (x, YB - 1.1, 5.6), (x + s * .75, YB - .46, 5.6), .13, .15, GN)
    den_treo(m, -e * 4.0, YB - .50, 5.62, .44, .10, .05, DEN); MH['gian_' + ten] = m
    m = M(at); Y3 = mai_lon(m, -7.4, 7.4, 2.0, 5.4, YB + .60, 2.7, (2.6, 2.6), .95, kt=1.25); MH['mai_' + ten] = m
print('noc gian', round(Y3, 2)); moc('hai gian')
exec(open(os.path.join(here, 'tho_dai_tuyen_do.py'), encoding='utf8').read().split('# giá rìu hai lưỡi')[1].split('# cây, bụi, đá')[0].join(('# ', '')), globals())      # giá rìu, giá đàn bảy dây: đúng mẫu ở Đài Tuyển Người

# ======================== đỉnh đồng vuông đựng kê ========================
_d = np.array(aP('dinh_mat')).astype(float)[2:78, :, :3]; _l = lum(_d); _l = np.clip((_l - 18) / 150, 0, 1)[..., None]; DM = YS((np.array((74., 50, 30)) * (1 - _l) + np.array((236., 172, 86)) * _l) * .78 + _d * .30); DMN = DM.crop((0, 0, 176, 19)); DTR = phang((150, 104, 54)); DSG = phang((196, 146, 78)); DTI = phang((96, 64, 38))
HBD = .92; m = M(at); BD_ = gach(300, 40, (190, 175, 146), 13, 32, 4)
tien(m, [(3.30, 0), (3.30, .38), (3.22, .42), (2.80, .43)], BD_, 8, 260); dia(m, 3.24, .42, DTN, 8); tien(m, [(2.76, .42), (2.76, .80), (2.84, .84), (2.84, HBD), (2.4, HBD + .01)], gach(300, 40, (202, 187, 158), 13, 32, 7), 8, 230); dia(m, 2.80, HBD, DTB, 8); xoay_m(m, 22.5)
for x in (-1.42, 1.42):
    for z in (-.92, .92): tien(m, [(.34, HBD), (.36, HBD + .10), (.25, HBD + .22), (.24, HBD + .60), (.33, HBD + .86)], DTR, 10, 50, x, z); tien(m, [(.38, HBD + .30), (.38, HBD + .36), (.26, HBD + .40)], DSG, 10, 40, x, z)
YD0, YD1 = HBD + .78, HBD + 2.42; a0, a1, b0, b1 = 1.78, 2.02, 1.24, 1.46                      # thân: đáy hẹp, miệng rộng
_qa(m, DM, (-a0, YD0, b0), (a0, YD0, b0), (a1, YD1, b1), (-a1, YD1, b1), (0, -.1, 1)); _qa(m, DM, (a0, YD0, -b0), (-a0, YD0, -b0), (-a1, YD1, -b1), (a1, YD1, -b1), (0, -.1, -1))
for s in (-1, 1): p, q = (b0, -b0) if s > 0 else (-b0, b0); _qa(m, DM.crop((26, 0, 150, 76)), (s * a0, YD0, p), (s * a0, YD0, q), (s * a1, YD1, math.copysign(b1, q)), (s * a1, YD1, math.copysign(b1, p)), (s, -.1, 0))
for x in (-1, 1):
    for z in (-1, 1): thanh(m, (x * a0, YD0, z * b0), (x * a1, YD1, z * b1), .16, .16, DSG)      # gờ đồng bốn góc
hop6(m, -a1 - .12, a1 + .12, YD1 - .04, YD1 + .20, b1 + .12, b1 - .16, DTR, DSG); hop6(m, -a1 - .12, a1 + .12, YD1 - .04, YD1 + .20, -b1 + .16, -b1 - .12, DTR, DSG)
for s in (-1, 1):
    hop6(m, *sorted((s * (a1 - .16), s * (a1 + .12))), YD1 - .04, YD1 + .20, b1 - .16, -b1 + .16, DTR, DSG)
    for z in (-.62, .62): hop6(m, *sorted((s * (a1 - .14), s * (a1 + .12))), YD1 + .18, YD1 + .98, z + .14, z - .14, DTR, DSG)
    hop6(m, *sorted((s * (a1 - .16), s * (a1 + .14))), YD1 + .86, YD1 + 1.12, .78, -.78, DTR, DSG)      # hai quai đứng
C_, R_ = 23, 13; P_ = np.zeros((R_, C_, 3)); uv = np.zeros((R_, C_, 2)); g = np.random.default_rng(3)
for i in range(R_):
    for j in range(C_): u, v = 2 * j / (C_ - 1) - 1, 1 - 2 * i / (R_ - 1); k = min(1., 5 * min(1 - abs(u), 1 - abs(v))); P_[i, j] = (u * (a1 - .12), YD1 + .08 + .09 * k, v * (b1 - .12)); uv[i, j] = (j * 190 / (C_ - 1), 80 - i * 74 / (R_ - 1))
luoi(m, P_, HKE, uv); MH['dinh_ke'] = m; print('mieng dinh', round(YD1, 2)); moc('dinh ke')
BB, BB2 = [YS(np.array(c_) * (1 + .07 * ((np.arange(48)[:, None] // 2 + np.arange(96)[None] // 2) % 2) - .05 * ((np.arange(48)[:, None] // 6) % 2))[..., None]) for c_ in ((204., 170, 116), (190., 152, 98))]; g = np.random.default_rng(12); _s = open(os.path.join(here, 'tho_pho_bac_do.py'), encoding='utf8').read(); exec(_s[_s.index('def bao(m'):_s.index('for x, z, s, mo in ((-1.9, -.35')], globals())      # bao gai: đúng mẫu ở Phố Bậc Thang
m = M(at)
for x, z, s, mo in ((-.72, -.42, 1.0, 0), (.62, -.50, 1.04, 0), (-.06, .56, .94, 1)): bao(m, x, z, s, mo)
hop6(m, 1.20, 2.10, .0, .10, .92, .10, GNN, GNS)                                           # đấu gỗ đong kê, còn hạt trong lòng
for x0, x1, z0, z1 in ((1.20, 2.10, .92, .82), (1.20, 2.10, .20, .10), (1.20, 1.30, .82, .20), (2.00, 2.10, .82, .20)): hop6(m, x0, x1, .1, .62, z0, z1, GNN, GNS)
_qa(m, HKE.crop((0, 0, 30, 24)), (1.3, .46, .82), (2.0, .46, .82), (2.0, .46, .20), (1.3, .46, .20), (0, 1, 0)); MH['ke_gop'] = m

# ======================== khánh đá: giá gỗ và năm phiến, mỗi phiến một khối riêng để rung ========================
m = M(at); KXN = 3.95; YK = 3.30
for e in (-1, 1): hop6(m, e * KXN - .16, e * KXN + .16, 0, YK + .30, .16, -.16, GN); hop6(m, e * KXN - .22, e * KXN + .22, 0, .30, .86, -.86, GNT); hop6(m, e * KXN - .30, e * KXN + .30, .0, .12, .98, -.98, DTT, DTB); hop6(m, e * KXN - .24, e * KXN + .24, YK + .30, YK + .46, .24, -.24, GNT); [thanh(m, (e * KXN, .24, s * .74), (e * KXN, 1.05, s * .10), .11, .12, GN) for s in (-1, 1)]
hop6(m, -KXN - .52, KXN + .52, YK, YK + .24, .15, -.15, GNN, GNT); hop6(m, -KXN, KXN, .46, .60, .09, -.09, GNN); [hop6(m, *sorted((e * (KXN + .50), e * (KXN + .66))), YK - .06, YK + .34, .19, -.19, GNT) for e in (-1, 1)]
KHANH = []; c0 = (3., 0.); x = -KXN + .26; DKH = np.array(cat_(aP('khanh2')).crop((8, 26, 24, 38)).convert('RGB')).astype(float).mean((0, 1)); print('mau khanh', DKH.round())
for i in range(5):                                                                         # phiến đá gãy góc: cánh dài buông trái, cánh ngắn buông phải, lỗ treo ở đỉnh
    s = 1.50 - .16 * i; W_ = 96; HK_ = 70; s_ = 4; o = Image.new('L', (W_ * s_, HK_ * s_)); q = ImageDraw.Draw(o); A = (53, 5); p = [(A[0] - 2, A[1]), (3, 43), (13, 66), (36, 47), (54, 40), (66, 45), (82, 62), (94, 40), (A[0] + 7, A[1])]; q.polygon([(a * s_, b * s_) for a, b in p], fill=255); q.ellipse([(A[0] - 1) * s_, (A[1] + 6) * s_, (A[0] + 6) * s_, (A[1] + 13) * s_], fill=0)
    k_ = s * .30; w_, h_ = round(W_ * k_ * 1.0), round(HK_ * k_ * .839 * 1.0); a_ = np.array(o.resize((w_ * 2, h_ * 2), Image.LANCZOS)) > 128; gg = np.random.default_rng(40 + i); v, u = np.mgrid[0:h_ * 2, 0:w_ * 2]; d = nd.distance_transform_edt(np.pad(a_, 1))[1:-1, 1:-1]
    c = np.array((146., 166, 156)) * (1 + .05 * np.kron(gg.standard_normal((h_ + 1, w_ + 1)), np.ones((2, 2)))[:h_ * 2, :w_ * 2] + .10 * (.5 - v / (h_ * 2)) + .05 * np.round(np.sin(u * .5 + v * .8 + i)))[..., None]; c[(d <= 1.5)] *= .52; sang = a_ & (d > 1.5) & (d <= 2.8) & (np.roll(~a_, 3, 0) | np.roll(~a_, 3, 1)); c[sang] *= 1.26
    im = Image.fromarray(np.dstack([c.clip(0, 255), np.where(a_, 255., 0)]).astype(np.uint8)); h = im.height * U * DOC * .5; mm = M(at); ax_ = (A[0] + 2.5) / W_ - .5; dun_khoi(mm, im, .13, -ax_ * im.width * U * .5, -.30 - h, .065, .5, sau=True); hop6(mm, -.03, .03, -.42 * 1., 0, .03, -.03, DAY_); MH[f'khanh_{i}'] = mm; rong = im.width * U * .5; KHANH.append((x + rong * (.5 + ax_), rong, h)); x += rong + .05
print('khanh', [tuple(round(v, 2) for v in q) for q in KHANH], 'het o x', round(x, 2), '<', KXN - .16); _d = (KXN - .2 - x) / 2; KHANH = [(a + _d, b, c) for a, b, c in KHANH]; MH['gia_khanh'] = m

# ======================== đá dựng, bồn cây, cây cỏ, cờ, đèn ========================
DADG = tach(aP('da_dung2'), 40); print('da dung', [t.size for t in DADG])
for i, t in enumerate(DADG): khoi(f'da_dung_{i}', toi(t, (1.04, .99, .88)), 30, 6, (.92, .98, .78)[i])
khoi('da_dung_3', toi(ImageOps.mirror(DADG[2]), (1.0, .95, .86)), 26, 6, .54); exec(_s[_s.index("m = M(at); hop6(m, -.42, .42, 0, .26, .42, -.42, DTT, DTB)"):_s.index("MH['den_da'] = m") + len("MH['den_da'] = m")], globals())      # đèn đá thấp: đúng mẫu ở Phố Bậc Thang
m = M(at); hop6(m, -1.7, 1.7, 0, .22, 1.45, -1.45, DTT, DTB); hop6(m, -1.58, 1.58, .22, .78, 1.33, -1.33, GS2, DTB)      # bồn đá vuông
for a in ((-1.7, 1.7, 1.45, 1.13), (-1.7, 1.7, -1.13, -1.45), (-1.7, -1.38, 1.13, -1.13), (1.38, 1.7, 1.13, -1.13)): hop6(m, a[0], a[1], .74, .94, a[2], a[3], DTN)
hop6(m, -1.4, 1.4, .70, .82, 1.15, -1.15, phang((122, 86, 56))); [hop6(m, x - .62, x + .62, .32, .68, 1.38, 1.28, DTB, DTN) for x in (-.78, .78)]; MH['bon_da'] = m
cot_co('co_riu', CO_RIU, 5.6, .46); cot_co('co_dan', CO_DAN, 5.6, .46)
khoi('trac_bach', aT_('trac_bach'), 22, 5, .86, .22); khoi('trac_bach_n', ImageOps.mirror(aT_('trac_bach')), 22, 5, .72, .22); khoi('cay_hong', aT_('cay_hong2'), 26, 5, 1.0, .28); khoi('cay_hong_n', ImageOps.mirror(aT_('cay_hong2')), 26, 5, .92, .28)
_l = toi(aT_('co_lau'), (1.02, .96, .84)); khoi('co_lau', _l, 10, 4, .62, .55); khoi('co_lau_n', ImageOps.mirror(_l), 10, 4, .48, .55); khoi('co_kho', toi(CAYN[1], (.94, .88, .66)), 10, 4, 1.15, .35); khoi('co_kho_n', toi(CAYN[2], (.92, .88, .68)), 8, 3, 1.05, .35); khoi_da('da_nho', [(0, 0, .46, .5), (.62, .22, .3, .3)], 71); moc('do')
