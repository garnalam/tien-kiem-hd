# Phần đồ của tools/hac_tien_dien.py (chạy từ tệp đó): điện chính, hai nhà phụ, vòm bậc kín, bình phong, cổng nam, chậu lửa ba chân, giá lưỡi hái, cờ, xương, cây, cỏ.
SON_, SOND = mau_lai(VAN_S, (124, 42, 50), 112.), mau_lai(VAN_S, (124, 42, 50), 112.).rotate(90, expand=True); SONT = mau_lai(VAN_S, (78, 32, 42), 112.); TOI_ = phang((22, 17, 28))      # gỗ sơn đỏ sẫm
DG, DGN, DGT = phang((112, 80, 56)), phang((168, 126, 78)), phang((70, 48, 44))           # đồng cũ
OD = toi(aM('o_dien'), (.92, .80, .94)); a = np.array(aM('cua_dong')).astype(float); L = lum(a); s = (a[..., :3].max(-1) - a[..., :3].min(-1) < 24) | (a[..., 1] > a[..., 0]); a[s, :3] = (np.array((138., 98, 66)) * ((L[s] / 62.).clip(.16, 1.9) ** .72)[:, None]); a[..., :3] *= (.94, .88, .92); CUAD = Image.fromarray(a.clip(0, 255).astype(np.uint8)).crop((6, 3, 121, 125))      # cánh cửa: nền xám xanh đổi về màu đồng, đinh và vòng giữ nguyên
a = np.array(aM('xa_dien')).astype(float); s = a[..., 1] > a[..., 0] * .92; L = lum(a); a[s, :3] = np.array((74., 34, 48)) * (.45 + L[s] / 90.)[:, None]; a[..., :3] *= (.86, .76, .84); XAD = Image.fromarray(a.clip(0, 255).astype(np.uint8)); XA1 = XAD.crop((0, 13, 224, 40)); XA2 = XAD.crop((0, 0, 224, 15))      # dầm: bỏ sắc lục, giữ vàng cũ
NGD, NOD = [mau_lai(im, c, float(lum(np.array(im).astype(float)).mean())) for im, c in ((NGT, (112, 34, 48)), (NOC, (94, 30, 43)))]              # ngói đỏ sẫm chỉ dành cho điện
def sung(m, x, y, z, s, co=1., r=.30, dai=1.):                                              # sừng quỷ gắn đầu đao: vươn ra ngoài rồi cong ngược lên; s = hướng ra
    ds = [(-.55, -.10), (.0, .0), (.75, .12), (1.35, .62), (1.62, 1.35), (1.50, 2.05)]; P = cong3([(x + s * u * co * dai, y + v * co, z) for u, v in ds], 4); t = np.linspace(0, 1, len(P)); ong(m, P, list(r * co * (1.12 - 1.04 * t ** 1.2).clip(.06)), XUONG_V, 8); u = 4; ong(m, [P[u] + np.array((0, -.0, 0)), P[u + 2]], [r * co * 1.22, r * co * 1.16], DG, 8)

# ======================== điện chính ========================
ZC = -33.6; y = H2; m = M(at)
hop6(m, -26.2, 26.2, y, y + .22, ZC + 3.3, -42, DTT, DTB); da_mu(m, -26.2, 26.2, y + .04, ZC + 3.42, ZC + 2.9, .20, 201)
_qa(m, CUAD, (-3.2, y + .5, ZC + .02), (3.2, y + .5, ZC + .02), (3.2, y + 6.5, ZC + .02), (-3.2, y + 6.5, ZC + .02), (0, 0, 1)); hop6(m, -3.7, 3.7, y + .22, y + .52, ZC + .42, ZC, GNT, DGN)
for e in (-1, 1): hop6(m, *sorted((e * 3.12, e * 3.72)), y + .2, y + 6.9, ZC + .26, ZC - .2, SOND); hop6(m, *sorted((e * 3.10, e * 3.22)), y + .5, y + 6.5, ZC + .30, ZC + .1, DG)
hop6(m, -3.72, 3.72, y + 6.45, y + 7.0, ZC + .30, ZC - .2, SON_, DGN)
def gian(m, a, b, y0, h, z):                                                               # một gian vách: hai cánh cửa ô vuông + ván bưng (ảnh PixelLab), khung đỏ
    _qa(m, OD, (a, y0, z), (b, y0, z), (b, y0 + h, z), (a, y0 + h, z), (0, 0, 1)); hop6(m, a, b, y0 - .3, y0 + .04, z + .24, z, DTT, DTB); hop6(m, a, b, y0 + h - .04, y0 + h + .3, z + .14, z - .1, SONT, SON_)
for e in (-1, 1):
    for a, b, h, hh in ((3.72, 8.95, 6.2, 9), (8.95, 14.2, 6.2, 9), (14.2, 19.6, 4.9, 6), (19.6, 25., 4.9, 6)): gian(m, *sorted((e * a, e * b)), y + .5, h, ZC)
    for x, h in ((8.95, 7.6), (14.2, 8.4), (19.6, 5.9), (24.9, 5.9)): hop6(m, e * x - .28, e * x + .28, y + .2, y + h, ZC + .2, ZC - .2, SOND)
    x = e * 25.1; hop6(m, *sorted((x, x - e * .3)), y, y + 6, ZC + .1, -41.4, SOND); x = e * 14.3; hop6(m, *sorted((x, x - e * .3)), y + 5.4, y + 8.8, ZC + .1, -41.4, SOND)
hop6(m, -14.3, 14.3, y + 6.9, y + 8.7, ZC + .04, ZC - .3, SONT); hop6(m, -25.1, 25.1, y, y + 6., -41.2, -41.5, SONT)
ZT = ZC + 2.5                                                                              # hàng cột hiên
for x, h, r in [(e * x, 7.7, .43) for e in (-1, 1) for x in (4.6, 9.4, 14.2)] + [(e * x, 5.3, .34) for e in (-1, 1) for x in (19.6, 25.)]:
    cot_go(m, x, ZT, y + .2, y + h, SOND, DTB, r); hop6(m, x - r * 1.5, x + r * 1.5, y + .2, y + .62, ZT + r * 1.5, ZT - r * 1.5, DTB, DTN)
    for q, k in ((y + .62, .16), (y + h - 1.1, .22), (y + h - .3, .30)): tien(m, [(r + .02, q), (r + .09, q + .03), (r + .09, q + k), (r + .02, q + k + .03)], DGN if k > .2 else DG, 14, 40, x, ZT)
def dam(m, x0, x1, y0, cao, z, im, h2=.0): _qa(m, lat2(im, (x1 - x0) / U, im.height), (x0, y0, z), (x1, y0, z), (x1, y0 + cao, z), (x0, y0 + cao, z), (0, 0, 1)); hop6(m, x0, x1, y0 - .04, y0 + cao + .02, z - .02, z - .42, SONT, SON_)
dam(m, -14.7, 14.7, y + 6.7, 1.34, ZT + .24, XA1); dam(m, -15., 15., y + 8.0, .70, ZT + .62, XA2)
for e in (-1, 1): a, b = sorted((e * 14.7, e * 25.5)); dam(m, a, b, y + 4.5, 1.1, ZT + .20, XA1.crop((0, 2, 224, 25))); dam(m, a, b, y + 5.55, .6, ZT + .5, XA2)
hop6(m, -15.4, 15.4, y + 8.62, y + 8.76, ZT + 1.2, -41.6, GNT); [hop6(m, *sorted((e * 14.4, e * 26.4)), y + 6.08, y + 6.2, ZT + 1.0, -41.4, GNT) for e in (-1, 1)]
# cặp sừng trên cửa, đế đồng (không có đầu lâu)
hop6(m, -1.35, 1.35, y + 6.95, y + 7.75, ZT + .40, ZT + .22, DG, DGN); hop6(m, -1.1, 1.1, y + 7.1, y + 7.6, ZT + .46, ZT + .40, DGT, DG)
for e in (-1, 1): ds = [(.35, 7.30), (1.05, 7.16), (1.85, 7.18), (2.45, 7.50), (2.62, 7.95), (2.44, 8.36)]; P = cong3([(e * u, y + v, ZT + .72) for u, v in ds], 4); t = np.linspace(0, 1, len(P)); ong(m, P, list(.34 * (1.1 - 1.03 * t ** 1.15).clip(.06)), XUONG_V, 9); ong(m, [P[2], P[4]], [.42, .40], DGN, 9)
DEN_ = [(-6.9, ZT + .5), (6.9, ZT + .5)]                                                    # hai đèn lồng tím bên cửa
for x, z in DEN_: hop6(m, x - .05, x + .05, y + 5.0, y + 6.8, z + .05, z - .05, SAT); hop6(m, x - .46, x + .46, y + 4.86, y + 5.04, z + .46, z - .46, DG, DGN); hop6(m, x - .34, x + .34, y + 3.86, y + 4.86, z + .34, z - .34, phang((196, 150, 246))); [hop6(m, x + a * .34 - .05, x + a * .34 + .05, y + 3.8, y + 4.9, z + b * .34 + .05, z + b * .34 - .05, SAT) for a in (-1, 1) for b in (-1, 1)]; hop6(m, x - .42, x + .42, y + 3.72, y + 3.88, z + .42, z - .42, DG, DGN); hop6(m, x - .06, x + .06, y + 3.1, y + 3.72, z + .06, z - .06, phang((150, 40, 52)))
MH['dien'] = m; m = M(at); _ng, _nn, _nm = moc_mai.NGT, moc_mai.NOC, moc_mai.NOC_N; moc_mai.NGT, moc_mai.NOC = NGD, NOD; moc_mai.NOC_N = NOD.rotate(90, expand=True); _dg = moc_mai.DONG; moc_mai.DONG = phang((132, 96, 66))
for e in (-1, 1): a, b = sorted((e * 14.3, e * 28.2)); mai_lon(m, a, b, ZC - 1.6, 5.3, y + 6.3, 2.7, (0, 2.8) if e > 0 else (2.8, 0), 1.0, kt=1.2)
mai_lon(m, -17.6, 17.6, ZC - 1.6, 5.9, y + 8.85, 4.3, (3.6, 3.6), 1.4, kt=1.2); moc_mai.NGT, moc_mai.NOC, moc_mai.NOC_N, moc_mai.DONG = _ng, _nn, _nm, _dg
for e in (-1, 1):
    sung(m, e * 17.4, y + 10.45, ZC + 4.1, e, 1.15); sung(m, e * 28.0, y + 7.5, ZC + 3.5, e, 1.0); sung(m, e * 17.4, y + 10.45, ZC - 7.2, e, 1.15); sung(m, e * 13.4, y + 13.4, ZC - 1.6, e, 1.0, .34, .8); sung(m, e * 25.0, y + 9.25, ZC - 1.6, e, .72, .32, .8)
MH['mai_dien'] = m; moc('dien')

# ======================== nhà phụ của cận vệ (dựng dọc theo x rồi xoay 90 độ) ========================
CS_ = toi(aM('cua_so').crop((0, 0, 192, 77)), (.96, .90, .88)); a = np.array(CS_).astype(float); s = (a[..., 1] > a[..., 0] * .95) & (a[..., 0] < 190); a[s, :3] = lum(a)[s][:, None] * np.array((.9, .55, .55)); CS_ = Image.fromarray(a.clip(0, 255).astype(np.uint8))
def nha_phu(yaw):
    m = M(at); LH, DH = 9.6, 3.0; hop6(m, -LH - .9, LH + .9, 0, .5, DH + 1.5, -DH - .5, DTT, DTB); da_mu(m, -LH - .9, LH + .9, .30, DH + 1.62, DH + 1.2, .22, 211)
    for z, n in ((DH, 1), (-DH, -1)): t = lat2(CS_, 2 * LH / U, 77); _qa(m, t, (-n * LH, .5, z), (n * LH, .5, z), (n * LH, 4.5, z), (-n * LH, 4.5, z), (0, 0, n))
    for e in (-1, 1):                                                                      # hồi nhà: vách gỗ, một ô cửa sổ sáng
        x = e * LH; P = lambda a, b: [(x, .5, a), (x, .5, b), (x, 4.5, b), (x, 4.5, a)]; _qa(m, lat2(SOND, 2 * DH / U, 80), *(P(DH, -DH) if e > 0 else P(-DH, DH)), (e, 0, 0)); xs = x + e * .05; w = 1.5; o = CS_.crop((66, 8, 126, 54)); Q = lambda a, b: [(xs, 1.7, a), (xs, 1.7, b), (xs, 3.7, b), (xs, 3.7, a)]; _qa(m, o, *(Q(w, -w) if e > 0 else Q(-w, w)), (e, 0, 0))
        for z in (-DH, DH): hop6(m, x - .22, x + .22, .5, 4.7, z + .22, z - .22, SOND)
    for x in np.linspace(-LH, LH, 5): cot_go(m, x, DH + 1.05, .5, 4.4, SOND, DTB, .24); hop6(m, x - .4, x + .4, .5, .86, DH + 1.45, DH + .65, DTB, DTN); tien(m, [(.26, 3.6), (.31, 3.63), (.31, 3.85), (.26, 3.88)], DG, 12, 40, x, DH + 1.05)
    hop6(m, -LH - .4, LH + .4, 4.2, 4.75, DH + 1.24, DH + .86, SON_, DON_); hop6(m, -LH - .9, LH + .9, 4.62, 4.76, DH + 1.6, -DH - 1., GNT); mai_lon(m, -LH - 1.7, LH + 1.7, 0, DH + 2.1, 4.95, 2.9, (2.4, 2.4), .9, kt=1.2); xoay3(m, 0, 0, 0, 0, yaw); return m
DON_ = mau_lai(VAN_S, (120, 78, 80), 112.); XN = 39.6; MH['nha_t'] = nha_phu(90); MH['nha_d'] = nha_phu(-90); moc('nha phu')

# ======================== vòm bậc kín, bình phong, cổng nam ========================
m = M(at); a = np.array(aM('vom_ham')).astype(float); s = (a[..., 0] - a[..., 2] > 44); a[s, :3] = np.array((92., 78, 84)) * (lum(a)[s] / 130.).clip(.4, 1.5)[:, None]; L = lum(a); a[..., :3] = a[..., :3] * .5 + (L[..., None] / 118. * np.array((101., 88, 112))) * .42; VOM = Image.fromarray(a.clip(0, 255).astype(np.uint8))      # dây leo khô: từ vàng về nâu xám
xm = sum(XV) / 2; hv = 4.75; _qa(m, VOM, (XV[0], 0, ZK + 1.55), (XV[1], 0, ZK + 1.55), (XV[1], hv, ZK + 1.55), (XV[0], hv, ZK + 1.55), (0, 0, 1))
hg = tuong(round(2.4 / U), round(hv * .839 / U), 221); [_qa(m, hg, *(((x, 0, ZK - .9), (x, 0, ZK + 1.55), (x, hv, ZK + 1.55), (x, hv, ZK - .9)) if e < 0 else ((x, 0, ZK + 1.55), (x, 0, ZK - .9), (x, hv, ZK - .9), (x, hv, ZK + 1.55))), (e, 0, 0)) for x, e in ((XV[0], -1), (XV[1], 1))]; hop6(m, XV[0], XV[1], hv - .02, hv, ZK + 1.55, ZK - .9, GT1, GTOI)
da_mu(m, XV[0] - .1, XV[1] + .1, hv - .06, ZK + 1.72, ZK - 1., .42, 222, 1.3, .3); hop6(m, xm - 1.7, xm + 1.7, 0, .16, ZK + 2.3, ZK + 1.5, DTT, DTB)
for i in range(5): vien_gach(m, xm + (-2.6, 2.5, 3.1, -3.0, 2.0)[i], 0, ZK + (2.3, 2.4, 3.1, 3.2, 3.6)[i], .7, .34, .5, 35 * i, 0, 6, g)
xb = -28.9; hop6(m, xb - .75, xb + .75, 0, .44, 25.3, 18.2, DTT, DTB); hop6(m, xb - .42, xb + .42, .44, 2.9, 24.9, 18.6, DTB, DTN, tuong(round(6.3 / U), 50, 224, 0, 1.2)); hop6(m, xb - .62, xb + .62, 2.9, 3.16, 25.1, 18.4, DTB, DTN); hop6(m, xb - .36, xb + .36, 3.16, 3.4, 24.8, 18.7, DTN)      # bình phong đá chắn lối nhìn
w_, h_ = PDN.width * U * .62, 1.5; [_qa(m, PDN, *(((x, .9, 21.75 - e * w_ / -2), (x, .9, 21.75 + e * w_ / -2), (x, .9 + h_, 21.75 + e * w_ / -2), (x, .9 + h_, 21.75 - e * w_ / -2))), (e, 0, 0)) for e, x in ((1, xb + .44), (-1, xb - .44))]
for e in (-1, 1):                                                                          # mặt trong tường cổng: xây thấp để không che người
    a_, b_ = sorted((e * 5.5, e * 47)); mat_tuong(m, a_, b_, 0, 1.0, 37.5, 37.5, 230 + e, 0); hop6(m, a_, b_, 0, 1.0, 37.48, 36.2, GT1, GTOI); da_mu(m, a_, b_, .98, 37.7, 36.0, .26, 232 + e)
    x = e * 4.9; cot_go(m, x, 36.8, 0, 2.5, SOND, DTB, .46); hop6(m, x - .8, x + .8, 0, .5, 37.6, 36.0, DTB, DTN); tien(m, [(.48, 2.2), (.55, 2.23), (.55, 2.5), (.30, 2.56), (0, 2.58)], DG, 14, 40, x, 36.8)
hop6(m, -4.4, 4.4, 0, .15, 37.0, 36.6, GNT, DON_); MH['do_da'] = m; moc('vom, binh phong')

# ======================== chậu lửa ba chân ========================
_dc = DG, DGN; DG, DGN = phang((72, 50, 38)), phang((122, 90, 56)); m = M(at); hop6(m, -.9, .9, 0, .12, .9, -.9, DTT, DTB)
for q in (30, 150, 270):
    c, s = math.cos(math.radians(q)), math.sin(math.radians(q)); ong(m, cong3([(c * .92, .10, s * .92), (c * .80, .30, s * .80), (c * .62, .70, s * .62), (c * .70, 1.12, s * .70), (c * .56, 1.42, s * .56)], 3), [.17, .15, .13, .12, .12, .12, .13, .14, .14, .14, .15, .15, .15][:13], DG, 7); hop6(m, c * .95 - .17, c * .95 + .17, .10, .28, s * .95 + .17, s * .95 - .17, DGN)
tien(m, [(.30, 1.16), (.62, 1.26), (.86, 1.46), (.92, 1.66), (.90, 1.72), (1.06, 1.80), (1.08, 1.92), (.98, 1.96), (.86, 1.90)], DG, 22, 80); tien(m, [(1.04, 1.79), (1.12, 1.83), (1.12, 1.92), (1.0, 1.97)], DGN, 22, 80); tien(m, [(.93, 1.52), (.97, 1.55), (.97, 1.62), (.93, 1.65)], DGN, 22, 80); tien(m, [(.92, 1.93), (.70, 1.80), (0, 1.74)], DGT, 16, 60)
for e in (-1, 1): ong(m, cong3([(e * 1.06, 1.84, .22), (e * 1.34, 2.02, .16), (e * 1.34, 2.02, -.16), (e * 1.06, 1.84, -.22)], 3), [.07] * 10, DGN, 6)
q = np.random.default_rng(8)
for _ in range(12): a, r = q.uniform(0, 6.28), q.uniform(0, .6); i0 = len(m.v); s = q.uniform(.2, .34); hop6(m, -s / 2, s / 2, 0, s * .7, s / 2, -s / 2, phang(((116, 70, 150), (70, 48, 92), (168, 112, 206))[int(q.integers(3))])); xoay3(m, i0, math.sin(a) * r, 1.78, math.cos(a) * r, q.uniform(0, 90), q.uniform(-20, 20), q.uniform(-20, 20))
MH['chau_dong'] = m; YLUA = 1.96; DG, DGN = _dc

# ======================== giá lưỡi hái ========================
def luoi(k, lat, n=18):                                                                     # lưỡi trăng khuyết trong mặt phẳng xy: sống lưng dày ở trên, mép trong mài mỏng, thon dần tới mũi
    t = np.linspace(0, 1, n + 1); P0, P1, P2, P3 = [np.array(p) * k for p in ((-.30, .02), (1.05, .86), (2.60, .52), (3.05, -1.15))]; c = ((1 - t) ** 3)[:, None] * P0 + (3 * (1 - t) ** 2 * t)[:, None] * P1 + (3 * (1 - t) * t ** 2)[:, None] * P2 + (t ** 3)[:, None] * P3
    d = np.gradient(c, axis=0); d /= np.linalg.norm(d, axis=1)[:, None]; nn = np.stack([-d[:, 1], d[:, 0]], 1); w = k * (.36 + .16 * np.sin(np.pi * t.clip(0, .7) / .7)) * (1 - t) ** .55 + .015; tr = c + nn * w[:, None] * .62; du = c - nn * w[:, None]; giua = c + nn * w[:, None] * .18
    if lat: [np.multiply(q, (-1, 1), out=q) for q in (tr, du, giua)]
    return tr, giua, du, t
XL = [toi(XUONG_V, k) for k in ((1.0, .98, .98), (.80, .76, .84))]; XLT = [toi(XUONG_V, k) for k in ((.70, .64, .74), (.55, .48, .64))]
def luoi_hai(m, x0, y0, z0, k, lat, toi_=0, day=.11):
    tr, gi, du, t = luoi(k, lat); s = -1 if lat else 1
    for im, A, B, zA, zB, nz in ((XL[toi_], gi, tr, day, day * .75, .25), (XLT[toi_], du, gi, .015, day, -.35)):
        ax, ay = m.at.patch(im)
        for i in range(len(t) - 1):
            for mat in (1, -1):
                q = [(A[i], zA), (A[i + 1], zA), (B[i + 1], zB), (B[i], zB)]; uv = [(ax + 4 + t[j] * 300, ay + 20 + v) for j, v in ((i, 40), (i + 1, 40), (i + 1, 0), (i, 0))]; p = [(x0 + a[0], y0 + a[1], z0 + mat * z) for a, z in q]
                if s * mat < 0: p, uv = p[::-1], uv[::-1]
                _quad_dinh(m, p, uv, [(0, nz, mat)] * 4)
    ax, ay = m.at.patch(XL[toi_])
    for i in range(len(t) - 1):                                                            # sống lưng
        p = [(x0 + tr[i][0], y0 + tr[i][1], z0 + day * .75), (x0 + tr[i + 1][0], y0 + tr[i + 1][1], z0 + day * .75), (x0 + tr[i + 1][0], y0 + tr[i + 1][1], z0 - day * .75), (x0 + tr[i][0], y0 + tr[i][1], z0 - day * .75)]; p = p[::-1] if s < 0 else p; _quad_dinh(m, p, [(ax + 8, ay + 8)] * 4, [(0, 1, .2)] * 4)
def gia(lat, k=1., toi_=0):
    s = -1 if lat else 1; m = M(at); hop6(m, -1.45, 1.45, 0, .26, .62, -.62, DTT, DTB); hop6(m, -1.32, 1.32, .26, .36, .5, -.5, DTB, DTN)
    for e in (-1, 1): hop6(m, e * 1.05 - .15, e * 1.05 + .15, .36, 1.62, .15, -.15, GN, GNS); hop6(m, e * 1.05 - .21, e * 1.05 + .21, 1.50, 1.74, .21, -.21, DG, DGN); hop6(m, e * 1.05 - .20, e * 1.05 + .20, .36, .54, .30, -.30, GNT)
    hop6(m, -1.05, 1.05, .82, 1.0, .10, -.10, GNN); hop6(m, -1.05, 1.05, 1.28, 1.46, .10, -.10, GNN); h = 3.75 * k ** .5
    x = -s * .3; tien(m, [(.12, .36), (.12, h + .35)], GNT if toi_ else GN, 10, 40, x, .22); hop6(m, x - .22, x + .22, .80, 1.02, .38, .06, DG, DGN); hop6(m, x - .22, x + .22, 1.26, 1.48, .38, .06, DG, DGN)
    for q in (h - .55, h - .18, h + .22): tien(m, [(.13, q), (.21, q + .03), (.21, q + .14), (.13, q + .17)], DGN, 10, 40, x, .22)
    tien(m, [(.12, h + .35), (.20, h + .42), (.12, h + .62), (0, h + .86)], DG, 10, 40, x, .22); luoi_hai(m, x + s * .05, h, .22, k, lat, toi_); xt = x - s * .26
    hop6(m, *sorted((x, xt - s * .06)), h - .12, h - .04, .27, .19, DG); hop6(m, xt - .05, xt + .05, h - .8, h - .08, .27, .17, phang((150, 40, 52))); hop6(m, xt - .11, xt + .11, h - 1.5, h - .8, .32, .12, phang((150, 40, 52)), phang((186, 60, 66)))      # tua đỏ
    return m, (x + s * .05, h, .22)
MH['gia_hai'], CHO_L = gia(False); MH['gia_hai_n'], CHO_LN = gia(True); MH['gia_hai_lon'], CHO_LL = gia(True, 1.42, 1)
class _AL: n = 1.
for ten, k, lat in (('hon', 1., False), ('hon_n', 1., True), ('hon_lon', 1.42, True)):       # tấm sáng ôm đúng hình lưỡi: hồn quỷ nhốt bên trong (canh/hon_hai.gd)
    m = M(_AL); tr, gi, du, t = luoi(k, lat)
    for i in range(len(t) - 1): p = [(du[i][0], du[i][1], .15), (du[i + 1][0], du[i + 1][1], .15), (tr[i + 1][0], tr[i + 1][1], .15), (tr[i][0], tr[i][1], .15)]; uv = [(t[i], .99), (t[i + 1], .99), (t[i + 1], .01), (t[i], .01)]; _quad_dinh(m, p, uv, [(0, 0, 1)] * 4)
    MH[ten] = m
moc('chau lua, gia luoi hai')

# ======================== cờ, xương, cây, cỏ ========================
COMC = co_ma_cung(); m = M(at); h = 5.9; hop6(m, -.62, .62, 0, .34, .62, -.62, DTT, DTB); hop6(m, -.44, .44, .34, .92, .44, -.44, DTB, DTN); hop6(m, -.10, .10, .92, h, .10, -.10, GNT); hop6(m, -1.15, 1.15, h - .42, h - .25, .26, .10, DG); tien(m, [(.05, h), (.14, h + .14), (.05, h + .3), (0, h + .72)], DGN, 8, 40)
for e in (-1, 1): hop6(m, e * 1.15 - .07, e * 1.15 + .07, h - .50, h - .17, .32, .04, DGN)
co_vai(m, 0, h - .42, .19, .78, .34, True, 7, COMC); MH['co_ma_cung'] = m
XV0, XUONG_V = XUONG_V, toi(XUONG_V, (.84, .81, .84)); hac_chung.XUONG_V = XUONG_V; m = M(at); XUONG_ = [(28.6, 23.4, 3.2, 1.9), (31.0, 24.0, 4.3, 2.5), (33.6, 24.8, 4.9, 2.9), (36.2, 25.8, 3.8, 2.3), (32.2, 27.4, 2.2, 1.4)]
for i, (x, z, h, ra) in enumerate(XUONG_): suon_quy(m, x, z, h, ra, 0, -.25, .36 - .03 * (i % 3))
MH['xuong_quy'] = m; XUONG_V = hac_chung.XUONG_V = XV0
cay_chet('cay_so', 1.0); cay_chet('cay_so_n', .84, True); khoi('co_kho', COK[0], 10, 4, 1.15, .35); khoi('co_kho_n', COK[1], 8, 3, 1.05, .35); khoi('co_lau_n', ImageOps.mirror(LAU), 10, 4, .48, .55); moc('do dat')
