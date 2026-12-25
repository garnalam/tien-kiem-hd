# Phần đồ 3D của tools/hac_dam_doc.py (chạy từ tệp đó): vách núi phía Kim, thác tuyết tan, cầu ván trên cọc, nhà sàn mái sậy, giàn phơi sậy, sào đo nước, thuyền nan chìm, liễu chết, sậy.
moc('bat dau do')
lay_ma('hac_trai_luu_day_do.py', '_dd = open(', '# ======================== rào cọc')            # gỗ nâu, khuc_go, tam_giac_, co_bui ...
lay_ma('hac_trai_luu_day_do.py', "CV_ = cat_(aN('cua_van'))", 'def mai_van(')                   # cửa ván, cửa sổ
lay_ma('hac_trai_luu_day_do.py', "SAY = cat_(aN('mai_say'))", '# ======================== nhà đất nện')      # mai_ra, MH['nha_san'], MH['mai_san']
lay_ma('tho_dong_co_do.py', 'def dai_nuoc(m, ds, y, nua, v0=0.)', 'm = M(_A1()); iz = [i for i, p in enumerate(SU)')
lay_ma('tho_dong_co_do.py', 'def thac(k, x0, z0, ds, n=12)', "thac('thac', XT")
muot = lambda ds: [tuple(p) for p in cong_muot(ds, .8)]

# ======================== vách núi phía Kim, rìa bắc, hai góc nam ========================
V_D = Vach(VTD, DINHD, 5); V_T = Vach(VTD, (212., 216, 232), 6); g = np.random.default_rng(14); m = M(at3)
SUOI_A = [(-30, -56), (-31.6, -46), (-33.6, -38), (-33, -31.4)]; SUOI_C = [(-20, -56), (-21, -44), (-22.5, -31.2)]
MEPV = DA_['vach'][1:]                                                                       # mép vách quay ra đầm
def cot_(x, z, r, h, y0=-1.3): (V_T if h > 7.7 else V_D).cot(m, x, z, r, h - y0, y0, False)
kc = lambda x, z, ds: float(gan_d(np.array([float(x)]), np.array([float(z)]), ds)[0])
for i, z in enumerate(np.arange(-55, -22, 2.25)):
    for x in np.arange(-71, -6, 2.25):
        x_, z_ = x + g.uniform(-.55, .55) + (1.1 if i % 2 else 0), z + g.uniform(-.45, .45)
        if not trong(DA_['vach'], x_, z_) or kc(x_, z_, MEPV) < .9: continue
        if abs(x_ - THAC_A[0]) < 3.1 and z_ > -32.8 or abs(x_ - THAC_C[0]) < 1.8 and z_ > -31.8: continue
        d = kc(x_, z_, MEPV); da, dc = kc(x_, z_, SUOI_A), kc(x_, z_, SUOI_C); h = 2.4 + 6.0 * float(sm(d / 6.5)) + 1.6 * float(sm((d - 10) / 14)) + g.uniform(-.5, .9)
        if da < 2.2: h = YA - .30
        elif dc < 1.7: h = YC2 - .30
        elif da < 3.7 or dc < 3.0: h = max(h, (YA if da < 3.7 else YC2) + .7)
        cot_(x_, z_, g.uniform(1.5, 1.95), h)
for x, z, r, h in ((-33., -27.7, 2.5, YL - .1), (-36.3, -27.0, 1.6, 5.7), (-29.7, -27.3, 1.6, 6.0), (-33., -31.9, 2.5, YA - .1), (-36.5, -30.7, 1.7, 8.7), (-29.5, -30.9, 1.7, 8.9), (-35.6, -24.9, 1.1, 1.5), (-30.4, -25.1, 1.2, 1.8),
                   (-22.5, -31.5, 1.8, YC2 - .1), (-24.6, -30.2, 1.2, 7.0), (-20.5, -30.6, 1.2, 7.3), (-24.2, -28.2, .9, 1.4), (-20.9, -28.6, .9, 1.7)): cot_(x, z, r, h)
for i, z in enumerate(np.arange(-55, -43, 2.5)):                                             # rìa bắc: càng xa càng cao
    for x in np.arange(-8, 72, 2.5):
        x_, z_ = x + g.uniform(-.6, .6) + (1.2 if i % 2 else 0), z + g.uniform(-.5, .5)
        if trong(DA_['bac'], x_, z_): cot_(x_, z_, g.uniform(1.6, 2.1), 2.2 + (-44.5 - z_) * .75 + g.uniform(-.6, 1.2))
for k in ('tn', 'dn'):                                                                       # hai góc nam: đá thấp, không che người
    for i, z in enumerate(np.arange(28, 56, 2.6)):
        for x in np.arange(34, 72, 2.6):
            x_, z_ = (x + g.uniform(-.6, .6) + (1.2 if i % 2 else 0)) * (-1 if k == 'tn' else 1), z + g.uniform(-.5, .5)
            if trong(DA_[k], x_, z_) and cach(DA_[k], x_, z_) > .8: cot_(x_, z_, g.uniform(1.4, 2.0), .7 + 1.5 * float(sm(cach(DA_[k], x_, z_) / 6)) + g.uniform(-.2, .6))
MH['vach'] = m; moc(f'vach {len(m.v) // 3} tam giac')
m = M(_A1()); dai_nuoc(m, muot(SUOI_A), YA + .02, 1.15); dai_nuoc(m, muot(SUOI_C), YC2 + .02, .72); MH['suoi_nui'] = m
thac('thac_a', THAC_A[0], THAC_A[1], [(YA + .02, -1.6, 1.2), (YA, .0, 1.25), (YA - .3, .42, 1.3), (6., .72, 1.4), (4.6, .92, 1.5), (YL, 1.08, 1.65)], 8)
thac('thac_b', THAC_A[0], -25.3, [(YL + .02, -2.9, 1.7), (YL, .0, 1.4), (YL - .3, .4, 1.45), (2., .7, 1.6), (.8, .9, 1.8), (YN, 1.05, 2.0)], 8)
thac('thac_c', THAC_C[0], THAC_C[1], [(YC2 + .02, -1.6, .7), (YC2, .0, .74), (YC2 - .3, .36, .78), (4.2, .62, .84), (2., .84, .92), (YN, 1.0, 1.08)], 6)
ROI = [(THAC_A[0], -23.9, 2.6), (THAC_C[0], -28.1, 1.7)]                                     # chân thác: nước động

# ======================== cầu ván trên cọc ========================
GNV = [GNN, GNS, GNT]; GNX = [t.rotate(90, expand=True) for t in GNV]; COC = []                 # COC: mọi cọc đứng trong nước (để vẽ vòng gợn)
def day_vong(m, A, B, vong=.22, r=.05):
    A, B = np.array(A, float), np.array(B, float); ong(m, [A + (B - A) * t - np.array((0, vong * 4 * t * (1 - t), 0)) for t in np.linspace(0, 1, 6)], [r] * 6, DAY, 5)
def coc_(m, x, z, y1=1.25, r=.2, y0=-1.5, k=0): khuc_go(m, (x, y0, z), (x, y1, z), r, k, 7, False); sd_(x, z) < .2 and COC.append((x, z))
def cau_van(m, x0, z0, x1, z1, tr, seed):
    g = np.random.default_rng(seed); L = (x1 - x0) if tr == 'x' else (z1 - z0); R = (z1 - z0) if tr == 'x' else (x1 - x0); n = round(L / .52); Q = (lambda s, r: (x0 + s, z0 + r)) if tr == 'x' else (lambda s, r: (x0 + r, z0 + s))
    for i in range(n):
        s0, s1 = i * L / n + .02, (i + 1) * L / n - .02; e = g.uniform(-.12, .12); j = int(g.integers(3)); y1 = YC_ + g.uniform(-.015, .02)
        if tr == 'x': hop6(m, x0 + s0, x0 + s1, YC_ - .13, y1, z1 + .22 + e, z0 - .22 + e, GNT, GNX[j])
        else: hop6(m, x0 - .22 + e, x1 + .22 + e, YC_ - .13, y1, z0 + s1, z0 + s0, GNT, GNV[j])
    for r in (.5, R / 2, R - .5): a, b = Q(.1, r), Q(L - .1, r); thanh(m, (a[0], YC_ - .26, a[1]), (b[0], YC_ - .26, b[1]), .26, .26, GNT)
    ns = max(2, round(L / 3.0)); S_ = np.linspace(.55, L - .55, ns + 1)
    for r in (-.34, R + .34):
        ds = [Q(s, r) for s in S_]
        for i, (x, z) in enumerate(ds): coc_(m, x, z, 1.28 + .06 * ((i + seed) % 2), .2, -1.5, i + seed)
        for a, b in zip(ds, ds[1:]): day_vong(m, (a[0], 1.05, a[1]), (b[0], 1.05, b[1])); day_vong(m, (a[0], .62, a[1]), (b[0], .62, b[1]), .16, .04)
    for s in S_[1:-1]: a, b = Q(s, -.34), Q(s, R + .34); thanh(m, (a[0], YC_ - .5, a[1]), (b[0], YC_ - .5, b[1]), .2, .22, GNT)      # xà ngang đỡ ván, gác trên cọc
m = M(at)
for i, c in enumerate(CAU): cau_van(m, *c, 3 + i)
MH['cau_van'] = m; moc('cau van')

# ======================== sào đo nước: thân gỗ sẫm khắc vạch, không vải, không chữ ========================
def van_sao(seed):
    g = np.random.default_rng(seed); a = np.array(lat2(GNT.rotate(90, expand=True), 40, 150).convert('RGB')).astype(float) * .82
    for y in range(8, 150, 11): k = (y // 11) % 5 == 0; a[y:y + (3 if k else 1)] = np.array((206., 196, 190)) * (1 if k else .84); a[y + (3 if k else 1):y + (4 if k else 2)] *= .7
    a[112:] = a[112:] * np.array((.62, .70, .66))                                              # phần hay ngập nước: rêu mốc sẫm
    return YS(a)
m = M(at)
for i, (x, z) in enumerate(SAO): tien(m, [(.25, -1.5), (.24, 3.6 + .3 * (i % 2)), (.28, 3.66 + .3 * (i % 2)), (.28, 3.86 + .3 * (i % 2)), (.12, 4.0 + .3 * (i % 2)), (0, 4.02 + .3 * (i % 2))], van_sao(i), 8, 38, x, z); COC.append((x, z))
MH['sao_do'] = m

# ======================== thuyền nan đáy bằng, chìm nửa, buộc vào cọc ========================
m = M(at); L_, R_ = 2.7, .78
hop6(m, -L_, L_, 0, .10, R_, -R_, GNT, GNN)
for e in (-1, 1): a, b = sorted((e * R_, e * (R_ - .1))); hop6(m, -L_, L_, .10, .62, b, a, GNT, GNS, GNT)
for e in (-1, 1): a, b = sorted((e * L_, e * (L_ + .34))); hop6(m, a, b, .16, .74, R_, -R_, GNT, GNS)
for x in (-1.5, .9): hop6(m, x - .2, x + .2, .46, .52, R_ - .1, -R_ + .1, GNT, GNX[1])
thanh(m, (-2.4, .56, .2), (1.9, .78, -.4), .08, .08, GNS)                                      # cây sào chống bỏ lại trong thuyền
xoay3(m, 0, THUYEN[0], YN - .30, THUYEN[1], 24., 3., -9.)
coc_(m, THUYEN[0] + 4.3, THUYEN[1] - 1.4, 1.1, .19, -1.5, 3); day_vong(m, (THUYEN[0] + 4.3, .8, THUYEN[1] - 1.4), (THUYEN[0] + 2.6, YN + .2, THUYEN[1] - .9), .3, .04)
MH['thuyen'] = m

# ======================== giàn phơi sậy, cọc lối nam, đèn treo ========================
SAYD_ = lat2(SAYK.rotate(0), 60, SAYK.height); BO_T = YS(np.tile(np.array(SAYK.convert('RGB').resize((40, 60), Image.NEAREST)).astype(float), (1, 1, 1)))
m = M(at)
for e in (-1, 1): khuc_go(m, (e * 3.3, -.1, 0), (e * 3.3, 2.9, 0), .17, 2 + e, 7); khuc_go(m, (e * 3.3, -.1, 1.5), (e * 3.3, 2.5, .1), .11, 1, 6); khuc_go(m, (e * 3.3, -.1, -1.2), (e * 3.3, 2.5, -.1), .11, 3, 6)
khuc_go(m, (-3.7, 2.7, 0), (3.7, 2.7, 0), .13, 4, 7)
gg = np.random.default_rng(8)
for i, x in enumerate(np.linspace(-2.6, 2.6, 6)):                                             # bó sậy dựng tựa xà: thắt giữa, xòe ngọn
    i0 = len(m.v); h = gg.uniform(2.7, 3.1); tien(m, [(.30, 0), (.27, h * .42), (.17, h * .46), (.19, h * .50), (.34, h * .92), (.30, h), (0, h + .02)], BO_T, 7, 38); xoay3(m, i0, x + gg.uniform(-.1, .1), 0, 1.25 + gg.uniform(-.1, .1), gg.uniform(-20, 20), -24. + gg.uniform(-3, 3), gg.uniform(-4, 4))
for x, z, q in ((-1.2, 2.7, 8.), (1.6, 3.0, -14.)):                                           # hai bó mới cắt đặt nằm chờ phơi
    i0 = len(m.v); tien(m, [(.26, 0), (.25, 1.1), (.15, 1.2), (.26, 2.5), (0, 2.52)], BO_T, 7, 38); xoay3(m, i0, x, .26, z, q, 0., 90.)
MH['gian_phoi'] = m
m = M(at); khuc_go(m, (0, -.1, 0), (0, 2.5, 0), .21, 1, 7, False); hop6(m, -.26, .26, 2.5, 2.6, .26, -.26, GNT, GNS); MH['coc_cong'] = m
m = M(at); DEN_ = phang((255, 178, 92)); tien(m, [(.04, .62), (.20, .56), (.24, .30), (.20, .04), (.06, 0)], DEN_, 8, 30); thanh(m, (0, .62, 0), (0, .98, 0), .04, .04, NAUT); hop6(m, -.24, .24, .58, .64, .24, -.24, NAUT); MH['den_say'] = m
moc('do vat')

# ======================== liễu chết, sậy, cỏ khô ========================
def lieu(k, im, tl=1., lat=False):
    im = ImageOps.mirror(im) if lat else im; m = M(at); dun_khoi(m, im, .16 * tl, 0, -.2 * tl, .3 * tl, tl); s = toi(ImageOps.mirror(im).crop((0, 0, im.width, round(im.height * .72))), (.80, .78, .88)); dun_khoi(m, s, .07 * tl, .15, im.height * .28 * U * DOC * tl, -.8 * tl, tl * .8)
    H = im.height * U * DOC * tl; vai_rung(m, 0, lambda p: .22 * max(0, min(1, abs(p[0]) / (2.2 * tl))) * max(0, min(1, (p[1] - .2 * H) / (.3 * H))), 0); MH[k] = m
LI = [cat_(aD('lieu_1')), cat_(aD('lieu_2'))]
lieu('lieu', LI[0], .95); lieu('lieu2', LI[0], .82, True); lieu('lieu_n', LI[1], .9); lieu('lieu_n2', LI[1], .78, True)
SAYL = mau_lai(aT_('co_lau'), (198, 186, 166), 200., 9.)
co_bui('say', SAYL, 10, 4, .66); co_bui('say_n', ImageOps.mirror(SAYL), 10, 4, .50); co_bui('co_kho', COK[0], 10, 4, 1.0); co_bui('co_kho_n', COK[1], 8, 3, .9); moc('cay, say')

# ======================== cửa đông: chính là rào cọc, cổng gỗ, chậu lửa của Trại Lưu Đày (cùng mã dựng, nhìn từ phía ngoài) ========================
lay_ma('hac_trai_luu_day_do.py', 'COCT = [toi(NAUTD', "rao_coc('rao_bac1'"); lay_ma('hac_trai_luu_day_do.py', 'def cong_go(k, B):', "cong_go('cong_go', 4.7)")
lay_ma('hac_trai_luu_day_do.py', 'm = M(at); g = np.random.default_rng(16)', '# ======================== cây chết ngoài rào')
rao_coc('dd_rao_bac', RAOX, -25.6, RAOX, CZ - 5.8, 3.5, 3); rao_coc('dd_rao_nam', RAOX, CZ + 5.8, RAOX, 6.2, 2.7, 5); cong_go('dd_cong', 5.1); moc('rao trai')
