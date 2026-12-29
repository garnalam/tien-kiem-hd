"""Khối 3D của Doanh Trại (chạy từ kim_doanh_trai.py): tường thành đen, bậc đá, lều, nhà gỗ, chòi canh, nồi lớn, trống, bàn ăn, bia tập."""
# ---- tường thành đen: thân đá, mặt tường phủ tuyết, chấu tường, trụ có phù điêu hoa ----
TDEN = toi(tho('tuong', KIM + 'dong_tuyet/ai/').crop((0, 12, 176, 128)), (.66, .63, .74), .25); TD_S = toi(TDEN, (1.35, 1.35, 1.32)); MATT = toi(D_LON, (.86, .85, .98))
WX = 48.0; m = M(at); z0, z1 = ZT, ZT - DWA
hop6(m, -WX, WX, 0, HW, z0, z1, TDEN, MATT)
hop6(m, -WX, WX, HW - .75, HW - .45, z0 + .16, z0 - .1, TD_S); hop6(m, -WX, WX, 0, .5, z0 + .3, z0 - .1, TD_S, TT2)
for a_, b_ in ((-WX, -4.4), (4.4, WX)):                                              # lan can thấp phía trong, tuyết đọng
    hop6(m, a_, b_, HW, HW + .55, z0 + .05, z0 - .45, TDEN); tuyet_phu(m, a_, b_, z0 + .1, z0 - .5, HW + .55, .22)
hop6(m, -WX, WX, HW, HW + .9, z1 + .5, z1, TDEN)
for i in range(round(2 * WX / 2.4)):
    x = -WX + 1.2 + i * 2.4; hop6(m, x - .7, x + .7, HW + .9, HW + 1.9, z1 + .5, z1, TDEN); tuyet_phu(m, x - .72, x + .72, z1 + .54, z1 - .04, HW + 1.9, .2)
for x in (-43, -27, -11, 11, 27, 43):
    hop6(m, x - 1.45, x + 1.45, 0, HW + 1.0, z0 + .75, z0 - .8, TDEN); hop6(m, x - 1.7, x + 1.7, HW + 1.0, HW + 1.4, z0 + 1.0, z0 - 1.05, TD_S); tuyet_phu(m, x - 1.72, x + 1.72, z0 + 1.04, z0 - 1.09, HW + 1.4, .34); hop6(m, x - 1.7, x + 1.7, 0, .8, z0 + 1.0, z0, TD_S, TT2)
    for r_, tx, d_ in ((1.0, TD_S, .06), (.72, toi(TDEN, (.7, .7, .8)), .1), (.3, TD_S, .14)):                # phù điêu quả trám
        ax, ay = at.patch(lat2(tx, 40, 40)); y = 3.6; zz_ = z0 + .75 + d_; P4 = [(x, y - r_ * 1.35, zz_), (x + r_, y, zz_), (x, y + r_ * 1.35, zz_), (x - r_, y, zz_)]
        _tri(m, [P4[3], P4[0], P4[1]], [(ax + 1, ay + 20), (ax + 20, ay + 39), (ax + 39, ay + 20)], (0, 0, 1)); _tri(m, [P4[3], P4[1], P4[2]], [(ax + 1, ay + 20), (ax + 39, ay + 20), (ax + 20, ay + 1)], (0, 0, 1))
for x in (-19, 19):                                                                 # cờ dài treo mặt tường
    hop6(m, x - 1.35, x + 1.35, HW - .35, HW - .15, z0 + .5, z0 + .3, VANG); dun_khoi(m, CO_X, .07, x, HW - .3 - CO_X.height * U * DOC * .92, z0 + .46, .92); [hop6(m, x + s * 1.4 - .14, x + s * 1.4 + .14, HW - .42, HW - .06, z0 + .56, z0 + .24, VANG) for s in (-1, 1)]
MH['tuong_den'] = m
# ---- bậc đá rộng lên mặt tường ----
SB = 7.2; m = M(at); cau_thang(m, 7.2, HW, SB, toi(D_LON, (1.02, 1.0, 1.08)), toi(D_LON, (.62, .6, .72)), TD_S, TT, w_ma=.8, h_ma=.55, h_bac=.36)
for s in (-1, 1):
    x = s * 4.0
    for z_, y_ in ((.1, 0), (-3.6, 3.2), (-7.0, 6.2)):
        hop6(m, x - .6, x + .6, 0, y_ + 1.75, z_ + .6, z_ - .6, TD_S); hop6(m, x - .72, x + .72, y_ + 1.75, y_ + 2.0, z_ + .72, z_ - .72, TDEN); tuyet_phu(m, x - .74, x + .74, z_ + .76, z_ - .76, y_ + 2.0, .22)
    z_, y_ = -7.0, 6.2; tien(m, [(.3, 0), (.42, .25), (.3, .55), (.12, .7), (.05, 1.0)], VANG, 10, y_ + 2.15, x, z_)
MH['bac_da'] = m
# ---- lều vải: tường vải có cửa, mái chóp bốn phía thêu hoa, diềm vàng, cọc góc ----
VL = Image.open(TR_AI + 'vai_leu.png').convert('RGBA'); VL_T = VL.crop((0, 138, 256, 252)); VL_M = VL.crop((0, 9, 256, 104)); VL_D = VL.crop((2, 103, 254, 119)); V_TRON = VL.crop((8, 20, 66, 100)); V_TUONG = VL.crop((22, 138, 84, 246))
V_CHE = Image.new('RGBA', (192, 60)); [V_CHE.paste(ImageOps.mirror(V_TRON).crop((0, 0, 48, 60)) if i % 2 else V_TRON.crop((0, 0, 48, 60)), (i * 48, 0)) for i in range(4)]
def leu(k, c0, c1, tl, D, RH, vay=.75):
    """c0..c1: phần ảnh mặt trước được dùng; D: sâu; RH: cao mái; vay: diềm chìa ra"""
    m = M(at); F_ = VL_T.crop((c0, 0, c1, VL_T.height)); w = F_.width * U * tl / 2; h = F_.height * U * DOC * tl * .92; ye = h - .1
    _qa(m, F_, (-w, 0, 0), (w, 0, 0), (w, h, 0), (-w, h, 0), (0, 0, 1))
    for q in (((w, 0, 0), (w, 0, -D), (w, h, -D), (w, h, 0), (1, 0, 0)), ((-w, 0, -D), (-w, 0, 0), (-w, h, 0), (-w, h, -D), (-1, 0, 0)), ((w, 0, -D), (-w, 0, -D), (-w, h, -D), (w, h, -D), (0, 0, -1))): _qa(m, lat2(V_TUONG, math.dist(q[0], q[1]) / U, V_TUONG.height), *q)
    X, Z = w + vay, D / 2 + vay; zc = -D / 2; km = .46; yk = ye + RH * .34                 # mái gãy: diềm thoải, chóp dốc
    vong = lambda f, y: [(-X * f, y, zc + Z * f), (X * f, y, zc + Z * f), (X * f, y, zc - Z * f), (-X * f, y, zc - Z * f)]
    A_, B_ = vong(1, ye), vong(1 - km, yk); C_ = vong(.05, ye + RH)
    for i in range(4):
        j = (i + 1) % 4; tr = i == 0; tex = VL_M if tr else lat2(V_CHE, 256, 95) if False else V_CHE; tw, th = tex.size; ax, ay = at.patch(tex); n0 = ((0, 1), (1, 0), (0, -1), (-1, 0))[i]; hw = X if i % 2 == 0 else Z
        f_ = lambda p, v: (ax + min(tw - .1, max(.1, tw / 2 + ((p[0] if i % 2 == 0 else (zc - p[2])) * (1 if i in (0, 1) else -1)) / hw * (tw / 2 - .5))), ay + min(th - .1, max(.1, v * th)))
        for (P, va), (Q_, vb) in (((A_, 1.), (B_, .52)), ((B_, .52), (C_, .0))):
            dy = Q_[i][1] - P[i][1]; dn = (Z if i % 2 == 0 else X) * (km if P is A_ else (1 - km - .05)); n = _nm(n0[0] * dy, dn, n0[1] * dy); q = [P[i], P[j], Q_[j], Q_[i]]; uv = [f_(P[i], va), f_(P[j], va), f_(Q_[j], vb), f_(Q_[i], vb)]
            _tri(m, q[:3], uv[:3], n); _tri(m, [q[0], q[2], q[3]], [uv[0], uv[2], uv[3]], n)
        t = lat2(VL_D, math.dist(A_[i], A_[j]) / U, VL_D.height); hd = VL_D.height * U * DOC; a_, b_ = A_[i], A_[j]
        _qa(m, t, (a_[0], ye - hd, a_[2]), (b_[0], ye - hd, b_[2]), b_, a_, (n0[0], 0, n0[1]))
        _qa(m, lat2(phang((150, 124, 104)), math.dist(a_, b_) / U, hd / U), *[(q_[0] - n0[0] * .05, y_, q_[2] - n0[1] * .05) for q_, y_ in ((b_, ye - hd), (a_, ye - hd), (a_, ye), (b_, ye))], (-n0[0], 0, -n0[1]))
        thanh(m, A_[i], B_[i], .13, .1, VANG); thanh(m, B_[i], C_[i], .13, .1, VANG)      # sống mái viền vàng
        xg, zg = a_[0] * .985, zc + (a_[2] - zc) * .985; hop6(m, xg - .13, xg + .13, 0, ye + .5, zg + .13, zg - .13, GO_S); hop6(m, xg - .19, xg + .19, ye + .5, ye + .72, zg + .19, zg - .19, VANG); tuyet_phu(m, xg - .2, xg + .2, zg + .2, zg - .2, ye + .72, .16)
    r_ = np.random.default_rng(len(MH))                                                 # tuyết đọng lác đác trên mái
    for i in range(4):
        n0 = ((0, 1), (1, 0), (0, -1), (-1, 0))[i]; hw = X if i % 2 == 0 else Z; dd = Z if i % 2 == 0 else X
        for u in np.arange(-.92, .95, .115):
            if i == 0 and abs(u) < .34: continue
            s_ = r_.uniform(.05, .22); f = 1 - s_ * km; y = ye + (yk - ye) * s_; w_ = r_.uniform(.25, .5); p_ = u * hw * f; e = dd * f; yy_ = y + .02
            if i % 2 == 0: tuyet_phu(m, p_ - w_, p_ + w_, zc + n0[1] * e + .26, zc + n0[1] * e - .26, yy_ - .02, .15)
            else: tuyet_phu(m, n0[0] * e - .26, n0[0] * e + .26, zc + p_ + w_, zc + p_ - w_, yy_ - .02, .15)
    yt = ye + RH; tien(m, [(.24, 0), (.3, .16), (.12, .3), (.24, .5), (.2, .72), (.05, 1.0)], VANG, 10, yt - .1, 0, zc); MH[k] = m; return w, h, yt + .9
LW, LH, LY = leu('leu_lon', 0, 256, .80, 6.6, 3.7); leu('leu_linh', 0, 256, .74, 6.0, 2.9); LN, LNH, _ = leu('leu_nho', 44, 212, .80, 5.0, 3.1, .6)
# ---- nhà gỗ dài: ba cửa sổ sáng đèn, cửa lệch phải, ống khói ----
MF = Image.new('RGBA', (166, 43)); MF.paste(MN_.crop((21, 20, 70, 63)), (0, 0)); MF.paste(MN_.crop((36, 20, 153, 63)), (49, 0))
m = M(at); WG, YG, NOCG = nha_go(m, MF, (0, 0, 166, 43), 1.42, 4.8, VAN, 2.6, 31, cao=1.1, xb=2.95, bac=1.0)
for s in (-1, 1): cua_hong(m, s * WG, s, 1.4, -2.4)
OKG = (-2.6, -3.6); ong_khoi(m, *OKG, YG - .4, NOCG + .9, .5); den_treo(m, .95, YG - .4, .5, .8); MH['nha_go'] = m
# ---- chòi canh: bệ đá, bốn cột, sàn gác có lan can, mái chóp vàng phủ tuyết ----
m = M(at); hop6(m, -2.3, 2.3, 0, 2.6, 2.3, -2.3, TD_S, MATT); hop6(m, -2.5, 2.5, 2.4, 2.75, 2.5, -2.5, TDEN, TT2); YS, YM = 7.4, 10.6
for sx in (-1, 1):
    for sz in (-1, 1): thanh(m, (sx * 1.95, 2.7, sz * 1.95), (sx * 1.6, YM, sz * 1.6), .42, .42, GO_S)
    thanh(m, (sx * 1.9, 3.0, 1.95), (sx * -1.7, YS - .4, 1.75), .2, .24, GO_X); thanh(m, (sx * 1.95, 3.0, 1.9), (sx * 1.75, YS - .4, -1.7), .2, .24, GO_X); thanh(m, (sx * 1.95, 3.0, -1.9), (sx * 1.75, YS - .4, 1.7), .2, .24, GO_X)
hop6(m, -2.5, 2.5, YS - .3, YS, 2.5, -2.5, GO_X, VAN)
for s in (-1, 1):
    for y_ in (YS + .5, YS + 1.1): hop6(m, -2.45, 2.45, y_, y_ + .17, s * 2.35 + .09, s * 2.35 - .09, GO_X); hop6(m, s * 2.35 - .09, s * 2.35 + .09, y_, y_ + .17, 2.45, -2.45, GO_X)
    for t_ in (-2.35, -1.2, 0, 1.2, 2.35): hop6(m, t_ - .1, t_ + .1, YS, YS + 1.2, s * 2.35 + .1, s * 2.35 - .1, GO_S); hop6(m, s * 2.35 - .1, s * 2.35 + .1, YS, YS + 1.2, t_ + .1, t_ - .1, GO_S)
    tuyet_phu(m, -2.5, 2.5, s * 2.35 + .14, s * 2.35 - .14, YS + 1.27, .13)
hop6(m, -2.0, 2.0, YM - .25, YM, 2.0, -2.0, GO_X); RM = toi(tho('mai_rom').crop((79, 38, 189, 101)), (1.05, .93, .72))
R3 = [(3.2, YM - .5), (1.9, YM + .7), (.9, YM + 1.9), (.12, YM + 3.2)]
for i, n0 in enumerate(((0, 1), (1, 0), (0, -1), (-1, 0))):
    for (r0, y0_), (r1, y1_) in zip(R3, R3[1:]):
        P = [(-r0, y0_, r0), (r0, y0_, r0), (r1, y1_, r1), (-r1, y1_, r1)]; q = math.radians(90 * i); P = [(p[0] * math.cos(q) + p[2] * math.sin(q), p[1], -p[0] * math.sin(q) + p[2] * math.cos(q)) for p in P]; n = _nm(n0[0] * (y1_ - y0_), r0 - r1, n0[1] * (y1_ - y0_))
        tw, th = 2 * r0 / U, math.hypot(y1_ - y0_, r0 - r1) / U; ax, ay = at.patch(lat2(RM, tw, th)); d_ = (r0 - r1) / U; uv = [(ax + .1, ay + th - .1), (ax + tw - 1, ay + th - .1), (ax + tw - d_ - 1, ay + .1), (ax + d_, ay + .1)]; _tri(m, P[:3], uv[:3], n); _tri(m, [P[0], P[2], P[3]], [uv[0], uv[2], uv[3]], n)
    q = math.radians(90 * i)
    for (r0, y0_), (r1, y1_) in zip(R3, R3[1:]): thanh(m, (r0 * math.cos(q) - r0 * math.sin(q), y0_ + .05, r0 * math.sin(q) + r0 * math.cos(q)), (r1 * math.cos(q) - r1 * math.sin(q), y1_ + .05, r1 * math.sin(q) + r1 * math.cos(q)), .2, .16, VANG)
    for s_ in np.arange(-2.6, 2.7, .75):
        r_, y_ = 2.75, YM - .02; x_, z_ = (s_, n0[1] * r_) if i % 2 == 0 else (n0[0] * r_, s_); tuyet_phu(m, x_ - .42, x_ + .42, z_ + .42, z_ - .42, y_ - .1, .22)
for s in (-1, 1): hop6(m, -3.2, 3.2, YM - .68, YM - .46, s * 3.2 + .06, s * 3.2 - .06, VANG_T); hop6(m, s * 3.2 - .06, s * 3.2 + .06, YM - .68, YM - .46, 3.2, -3.2, VANG_T)
tien(m, [(.3, 0), (.42, .25), (.2, .5), (.3, .8), (.05, 1.3)], VANG, 10, YM + 3.1); dun_khoi(m, CO_X, .07, 0, YS - .35 - CO_X.height * U * DOC * .74, 2.56, .74); MH['choi_canh'] = m
# ---- nồi lớn treo trên giá, bếp đá ----
m = M(at); YN = 1.0; tien(m, [(.5, 0), (1.15, .18), (1.62, .7), (1.75, 1.25), (1.66, 1.55), (1.86, 1.62), (1.86, 1.78), (1.6, 1.78)], SAT, 24, YN); tien(m, [(1.78, 1.2), (1.8, 1.3)], SAT_S, 24, YN)
sup = np.zeros((84, 84, 4), np.uint8); yy_, xx_ = np.mgrid[:84, :84]; rr = np.hypot(xx_ - 41.5, yy_ - 41.5); g = np.random.default_rng(4); n_ = nd.gaussian_filter(g.standard_normal((21, 21)), 1); n_ = np.kron(n_ / n_.std(), np.ones((4, 4)))
sup[...] = (222, 120, 42, 255); sup[n_ > .6] = (248, 176, 74, 255); sup[n_ < -.9] = (186, 84, 34, 255); sup[n_ > 1.5] = (252, 222, 140, 255); sup[rr > 41] = 0; _qa(m, Image.fromarray(sup), (-1.68, YN + 1.62, 1.68), (1.68, YN + 1.62, 1.68), (1.68, YN + 1.62, -1.68), (-1.68, YN + 1.62, -1.68), (0, 1, 0))
for i in range(11): a_ = 2 * math.pi * i / 11; x, z = 1.75 * math.cos(a_), 1.75 * math.sin(a_); r_ = .34 + .06 * (i % 3); hop6(m, x - r_, x + r_, 0, .55 + .12 * (i % 2), z + r_, z - r_, DA_K, MATT)
for i in range(5): a_ = math.pi * i / 5 + .2; thanh(m, (1.3 * math.cos(a_), .15, 1.3 * math.sin(a_)), (-1.1 * math.cos(a_), .42, -1.1 * math.sin(a_)), .3, .3, GO_S, DAU)
for s in (-1, 1):
    x = s * 2.75; hop6(m, x - .24, x + .24, 0, 5.4, .24, -.24, GO_S); [thanh(m, (x, .1, sz * 1.3), (x, 2.3, sz * .1), .24, .24, GO_X) for sz in (-1, 1)]; thanh(m, (x, 4.0, 0), (s * 1.7, 5.1, 0), .22, .24, GO_X); hop6(m, x - .4, x + .4, 5.0, 5.7, .42, -.42, VANG_T); tuyet_phu(m, x - .42, x + .42, .44, -.44, 5.7, .22)
    thanh(m, (s * 1.55, 5.1, 0), (s * 1.72, YN + 1.7, 0), .1, .1, SAT_S)
thanh(m, (-3.5, 5.25, 0), (3.5, 5.25, 0), .34, .38, GO_X, DAU); tuyet_phu(m, -2.3, 2.3, .2, -.2, 5.43, .17); MH['noi_lon'] = m
# ---- trống trận nằm nghiêng trên giá, mặt trống thêu hoa ----
m = M(at); VTR = phang((206, 140, 62), 16, 24); _d = np.array(VTR); _d[:, ::8, :3] = (184, 116, 48); VTR = Image.fromarray(_d); RT = 1.45
tien(m, [(RT * .86, -1.25), (RT * 1.0, -.7), (RT * 1.06, 0), (RT * 1.0, .7), (RT * .86, 1.25)], VTR, 24)
for y_ in (-1.12, .92): tien(m, [(RT * .93, y_), (RT * .97, y_ + .1), (RT * .93, y_ + .2)], VANG, 24)
da = np.zeros((96, 96, 4), np.uint8); yy_, xx_ = np.mgrid[:96, :96]; rr = np.hypot(xx_ - 47.5, yy_ - 47.5); da[rr < 47] = (240, 214, 160, 255); da[(rr < 47) & (rr > 42)] = (190, 124, 56, 255); da[(rr < 42) & (rr > 40)] = (250, 236, 200, 255)
for dx, dy in ((0, -13), (13, 0), (0, 13), (-13, 0)): q = np.abs(xx_ - 47.5 - dx) + np.abs(yy_ - 47.5 - dy); da[q < 12] = (206, 138, 50, 255); da[q < 5] = (240, 214, 160, 255)
r_ = RT * .88; _qa(m, Image.fromarray(da), (-r_, 1.26, r_), (r_, 1.26, r_), (r_, 1.26, -r_), (-r_, 1.26, -r_), (0, 1, 0))
YT = 3.15; m.v = [np.array((p[0], YT - p[2], p[1])) for p in m.v]; m.n = [(n[0], -n[2], n[1]) for n in m.n]
for sz in (-.75, .75): thanh(m, (-1.75, 0, sz), (-1.0, 2.2, sz), .3, .3, GO_S, DAU); thanh(m, (1.75, 0, sz), (1.0, 2.2, sz), .3, .3, GO_S, DAU); thanh(m, (-1.5, 1.7, sz), (1.5, 1.7, sz), .26, .3, GO_X, DAU); thanh(m, (-1.7, .5, sz), (1.7, .5, sz), .22, .24, GO_X, DAU)
for s in (-1, 1): thanh(m, (s * 1.5, .75, -1.0), (s * 1.5, .75, 1.0), .22, .22, GO_X, DAU)
xoay_m(m, -24); MH['trong_tran'] = m
# ---- bàn ăn dài có bát, hai ghế; ghế; giá thương; bia tập; cột cờ (đã mượn) ----
BAT, CANH_ = phang((226, 216, 206)), phang((206, 128, 60)); m = M(at); hop6(m, -1.75, 1.75, .98, 1.16, .62, -.62, GO_X, VAN); [hop6(m, x_ - .11, x_ + .11, 0, .98, z_ + .11, z_ - .11, GO_S) for x_ in (-1.5, 1.5) for z_ in (-.45, .45)]
for x_, z_ in ((-1.2, .25), (-.45, -.3), (.4, .3), (1.2, -.2), (-1.25, -.32), (.95, .32)): tien(m, [(.1, 0), (.2, .16), (.22, .22), (.17, .22)], BAT, 8, 1.16, x_, z_); hop6(m, x_ - .12, x_ + .12, 1.3, 1.34, z_ + .12, z_ - .12, CANH_)
tien(m, [(.2, 0), (.26, .2), (.2, .5), (.12, .58)], SAT_S, 8, 1.16, 0, 0)
hop6(m, -1.5, 1.5, .5, .64, 1.45, 1.0, GO_X, VAN); [hop6(m, x_ - .1, x_ + .1, 0, .5, 1.4, 1.05, GO_S) for x_ in (-1.2, 1.2)]; MH['ban_an'] = m
m = M(at); GG = anh('gia_giao2', PR); dun_khoi(m, GG.crop((0, 0, GG.width, 104)), .42, tl=.9); MH['gia_giao'] = m
BR = (lambda t: t.crop(t.getbbox()))(Image.open(G + '/gen_ai/ban_do/moc/rung_truc_xanh/ai/bia_rom.png').convert('RGBA')); m = M(at); dun_khoi(m, BR, .4, tl=.62); MH['bia_tap'] = m; print('bia', BR.size)
khoi('chau_lua', anh('chau_lua', CH_), 7, 2, 1.25); khoi('nguoi_go', anh('nguoi_go', KIM + 'vo_duong/ai/'), 9, 2, .7); khoi('thung_tron', anh('thung_tron'), 9, 2, .82); khoi('thung', anh('thung', DT_), 10, 2, 1.2); khoi('dong_cui', anh('dong_cui', PR), 12, 2, .9); khoi('thung_nuoc', anh('thung_nuoc', PR), 8, 2, .85); khoi('bui_tuyet', anh('bui_tuyet'), 8, 2, .95)
khoi('da_tuyet', anh('da_tuyet', PR), 14, 3); khoi('da_nho', anh('da_tuyet', PR), 10, 3, .6); khoi('tung', anh('tung3', PR), 22, 4, 1., .4); khoi('tung_nho', anh('tung3', PR), 18, 4, .66, .4); khoi('tung_to', anh('tung3', PR), 24, 4, 1.3, .4); khoi('thong_to', anh('thong_to', KD), 24, 4, 1., .45); khoi('cum_thong', anh('cum_thong', KD), 24, 4, 1., .45)
print('leu', round(LW, 2), round(LH, 2), round(LY, 2), 'nho', round(LN, 2), '| nha', round(WG, 2), round(NOCG, 2))
