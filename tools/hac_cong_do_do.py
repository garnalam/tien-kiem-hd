# Phần đồ của tools/hac_cong_do.py (chạy từ tệp đó): trạm gác, giá thương, giỏ lửa, cờ, cánh cửa, tháp đổ, xương quỷ, cây chết, đá đen, phố đổ sau tường.
# ---- trạm gác: bốn cột, lửng gỗ thưa phía trước, trong có ghế dài và ấm nước ----
m = M(at); TX_, TZ_ = (XTG[0] + XTG[1]) / 2, (ZTG[0] + ZTG[1]) / 2; w, d = 3.3, 1.9
for x in (-w, w):
    for z in (-d, d): hop6(m, x - .32, x + .32, 0, .3, z + .32, z - .32, DTT, DTB); hop6(m, x - .17, x + .17, .3, 3.3, z + .17, z - .17, GN)
for z in (-d, d): hop6(m, -w - .5, w + .5, 3.05, 3.32, z + .14, z - .14, GNN)
for x in (-w, w): hop6(m, x - .12, x + .12, 3.05, 3.3, d + .5, -d - .5, GNN)
for a, b in ((-w, -1.15), (1.15, w)):                                                      # lửng gỗ hai bên lối vào
    for y in (.5, 1.25): hop6(m, a + .17, b - .17, y, y + .13, d + .08, d - .08, GNN)
    for x in np.arange(a + .45, b - .2, .42): hop6(m, x - .06, x + .06, .12, 1.5, d + .05, d - .05, GN)
hop6(m, -w, w, .3, 2.7, -d + .1, -d - .05, GNS); [hop6(m, x - .05, x + .05, .3, 2.7, -d + .16, -d, GNT) for x in np.arange(-w + .5, w, .66)]
hop6(m, -2.6, .4, .55, .70, -d + 1.05, -d + .35, GNS); [hop6(m, x - .08, x + .08, 0, .55, -d + .9, -d + .5, GNT) for x in (-2.3, .1)]; hop6(m, 1.3, 2.7, .75, .88, -d + 1.2, -d + .3, GNS); [hop6(m, x - .07, x + .07, 0, .75, z + .07, z - .07, GNT) for x in (1.45, 2.55) for z in (-d + .42, -d + 1.05)]
tien(m, [(.05, .88), (.26, .96), (.28, 1.14), (.16, 1.28), (.05, 1.34)], phang((96, 74, 84)), 10, 40, 1.8, -d + .75); [tien(m, [(.07, .88), (.11, .96), (.10, 1.02)], phang((160, 146, 160)), 8, 40, x, -d + .8) for x in (2.2, 2.45)]
MH['tram_gac'] = m; m = M(at); ytg = mai_lon(m, -w - .95, w + .95, 0, d + .95, 3.42, 1.55, (1.5, 1.5), .55, kt=1.2); MH['mai_tram'] = m
# ---- giá thương ----
m = M(at)
for x in (-1.6, 1.6): hop6(m, x - .13, x + .13, 0, 2.0, .13, -.13, GN); hop6(m, x - .2, x + .2, 0, .16, .62, -.62, GNT)
for y in (.55, 1.72): hop6(m, -1.85, 1.85, y, y + .16, .1, -.1, GNN)
for x in (-1.15, -.42, .34, 1.1): lx = .10 * math.sin(x * 9); thanh(m, (x, .05, .34), (x + lx, 3.1, -.02), .10, .10, GN); q = (x + lx, 3.1, -.02); tien(m, [(.09, 3.0), (.12, 3.06), (.10, 3.16)], SAT, 8, 30, q[0], q[2]); i0 = len(m.v); hop6(m, -.13, .13, 0, .30, .04, -.04, XUONG); hop6(m, -.08, .08, .30, .52, .03, -.03, XUONG); hop6(m, -.035, .035, .52, .68, .02, -.02, XUONG); xoay3(m, i0, q[0], 3.14, q[2])
MH['gia_thuong'] = m; YLUA = gio_lua('gio_lua')
# ---- cờ Ma Cung ----
COMC = co_ma_cung(); m = M(at); h = 5.2; hop6(m, -.5, .5, 0, .28, .5, -.5, DTT, DTB); hop6(m, -.34, .34, .28, .5, .34, -.34, DTB, DTN); hop6(m, -.10, .10, .5, h, .10, -.10, GNT); hop6(m, -1.05, 1.05, h - .40, h - .25, .26, .10, GNN); tien(m, [(.05, h), (.14, h + .14), (.05, h + .3), (0, h + .72)], SATN, 8, 40)
for e in (-1, 1): hop6(m, e * 1.05 - .06, e * 1.05 + .06, h - .46, h - .19, .31, .05, SATN)
co_vai(m, 0, h - .40, .19, .72, .34, True, 7, COMC); MH['co_ma_cung'] = m
# ---- cánh cửa đinh đồng bị húc văng, dựa vào khối cổng (cắt bớt một khoảng giữa hai hàng đinh cho đúng cỡ vòm) ----
CD = aH_('cua_dong'); print('canh cua', CD.size); a = np.array(CD); a = np.concatenate([a[:78], a[102:]]); CD = toi(Image.fromarray(a), (.86, .84, 1.0)); TLC = 1.32; m = M(at); dun_khoi(m, CD, .30, 0, 0, .15, TLC); HC_ = CD.height * U * DOC * TLC; WC_ = CD.width * U * TLC; NGUA = 19.
xoay3(m, 0, 0, .02, 0, 0, -NGUA, -7.); print('canh cua', round(WC_, 2), 'x', round(HC_, 2), 'dinh toi z', round(-math.sin(math.radians(NGUA)) * HC_, 2)); g = np.random.default_rng(8)
for i in range(16): vien_gach(m, g.uniform(-2.6, 2.6), .012 * i - .05, g.uniform(.2, 1.1), g.uniform(.3, .75), .2, .35, g.uniform(-60, 60), 0, 0, g)
for A, B in (((-2.4, .1, .7), (-.6, .12, 1.3)), ((1.2, .1, 1.0), (2.9, .14, .6))): thanh(m, A, B, .18, .16, GNN)
MH['cua_do'] = m
# ---- đống tháp gác đổ: gạch, mái lật nghiêng còn khung gỗ ----
H_T = lambda x, z: max(0., 2.5 * (1 - math.hypot((x - THAP[0]) / 8.4, (z - THAP[1]) / 6.2) ** 1.6)) + (.9 * max(0, 1 - math.hypot((x - 26.5) / 3.4, (z - 7.0) / 3.0)))
m = M(at); print('gach thap', dong_gach(m, THAP[0], THAP[1], 0, H_T, 9.4, 7.0, 260, 410, (.5, 1.7), .9)); MH['gach_thap'] = m
m = M(at); mai_lon(m, -4.6, 4.6, 0, 3.7, 0, 2.3, (2.0, 2.0), .85, kt=1.2); v_ = np.array(m.v).reshape(-1, 3, 3).mean(1); giu = [i for i, p in enumerate(v_) if not (p[0] > 2.0 + .5 * math.sin(p[2] * 2.7) and p[2] > -1.2 + .6 * math.sin(p[0] * 3)) and not math.hypot(p[0] + 1.6, p[2] - 2.0) < .75]; ix = [3 * i + j for i in giu for j in range(3)]; m.v, m.t, m.n = [m.v[i] for i in ix], [m.t[i] for i in ix], [m.n[i] for i in ix]
for x in np.arange(-3.9, 4.6, .78): xa = max(-2.7, min(2.7, x)); thanh(m, (x, .02, 3.5), (xa, 2.05, .1), .16, .18, GNN); thanh(m, (x, .02, -3.5), (xa, 2.05, -.1), .16, .18, GNT)      # rui lộ ra chỗ thủng
for z in (-2.9, 2.9): hop6(m, -4.0, 4.0, -.42, -.16, z + .14, z - .14, GNN)
for x in (-3.7, 0, 3.7): hop6(m, x - .13, x + .13, -.42, -.16, 3.0, -3.0, GNN)
for x, z, h in ((-3.7, 2.9, 1.9), (3.7, 2.9, 3.6), (3.7, -2.9, 3.0), (0, 2.9, 2.6), (-3.7, -2.9, 1.6)): hop6(m, x - .19, x + .19, -h, -.16, z + .19, z - .19, GN)
hop6(m, .2, 3.6, -2.0, -1.8, 3.02, 2.80, GNN); thanh(m, (.1, -2.3, 2.9), (3.6, -.5, 2.9), .16, .18, GNN); xoay3(m, 0, 20.9, 2.35, 6.0, 9., 7., 21.); MH['mai_thap'] = m
m = M(at); g = np.random.default_rng(19)
for A, B, r in (((23.6, 2.6, 9.4), (31.0, .25, 4.6), .20), ((22.4, .5, 12.6), (30.2, 1.5, 10.6), .18), ((18.0, 1.0, 13.6), (24.4, .22, 15.4), .17), ((26.0, 3.4, 5.0), (28.6, .3, 12.0), .17), ((14.6, .2, 12.8), (19.8, 1.7, 9.8), .16), ((27.4, 2.6, 9.6), (31.6, .2, 11.6), .15), ((23.8, 3.1, 8.8), (27.4, 4.4, 6.0), .15)): xa_go(m, A, B, r, (GNN, GNS)[int(g.integers(2))])
MH['xa_thap'] = m; moc('thap do')
# ---- xương sườn quỷ nửa chìm trong đất, cái sau thấp hơn cái trước ----
m = M(at); SUON = [(-34.0, 20.4, 4.7, 2.5), (-31.0, 21.0, 4.3, 2.35), (-28.0, 21.6, 3.8, 2.15), (-25.1, 22.0, 3.1, 1.85), (-22.5, 22.3, 2.3, 1.45)]
for i, (x, z, h, ra) in enumerate(SUON): suon_quy(m, x, z, h, ra, 0, -.25, .40 - .035 * i)
ds_ = [(x, -.08 + .10 * math.sin(x * .55), 19.3 + (x + 36) * .13) for x in np.arange(-36.6, -20.0, .30)]; ong(m, ds_, [(.46 - .012 * i * .3) * (1.16 if i % 5 in (0, 1) else .84) * min(1, .35 + i * .16) for i in range(len(ds_))], XUONG_V, 8)      # sống lưng nửa chìm, gồ lên từng đốt
for i, (x, y, z) in enumerate(ds_[::5]): ong(m, [(x, y + .2, z), (x + .12, y + .62 - .015 * i, z - .05), (x + .42, y + .95 - .03 * i, z - .12)], [.17, .11, .03], XUONG_V, 6)      # gai sống lưng
MH['suon_quy'] = m
# ---- cây chết, cỏ khô, lau ----
cay_chet('cay_so', 1.0); cay_chet('cay_so_n', .86, True); khoi('co_kho', COK[0], 10, 4, 1.15, .35); khoi('co_kho_n', COK[1], 8, 3, 1.05, .35); khoi('co_lau', LAU, 10, 4, .60, .55); khoi('co_lau_n', ImageOps.mirror(LAU), 10, 4, .48, .55)
# ---- cọc mốc đá bên đường, cột đèn giấy đầu đường Trại Bệnh ----
for i, (ng, h) in enumerate(((3, 1.25), (-5, 1.1), (2, .8))): m = M(at); hop6(m, -.27, .27, -.3, h, .24, -.24, DTB, DTN); hop6(m, -.33, .33, h * .72, h * .72 + .12, .30, -.30, DTT, DTB); xoay3(m, 0, 0, 0, 0, 12 * i - 10, 0, ng); hop6(m, -.5, .5, 0, .10, .44, -.44, DTT, DTB); MH[f'coc_{i}'] = m
m = M(at); hop6(m, -.42, .42, 0, .26, .42, -.42, DTT, DTB); hop6(m, -.12, .12, .2, 4.0, .12, -.12, GN); hop6(m, -.2, 1.35, 3.66, 3.80, .08, -.08, GNN); thanh(m, (0, 2.9, 0), (.8, 3.68, 0), .10, .10, GNN); den_treo(m, 1.05, 3.64, 0, .62, .10, .08, DEN); MH['den_giay'] = m
# ---- gạch Lão Xếp Gạch xếp: đoạn tường mới ngay ngắn và chồng gạch lành nhặt ra ----
m = M(at); g = np.random.default_rng(3)
for j in range(3):
    for i in range(5 - (j > 1) * 2): x = -1.9 + i * .78 + (.38 if j % 2 else 0); hop6(m, x, x + .74, j * .30, j * .30 + .27, .26, -.26, BVUN[(i + j * 2) % 4], BVUN[3])
for j in range(3):
    for i in range(2):
        for k in range(2): hop6(m, 2.75 + i * .80, 2.75 + i * .80 + .74, j * .28, j * .28 + .25, .9 - k * .46, .9 - k * .46 - .42, BVUN[(i + j + k) % 4], BVUN[(1, 3)[k]])
MH['gach_moi'] = m
# ---- tay nải của Kẻ Mới Tới ----
m = M(at); VN_X = phang((112, 122, 150)); tien(m, [(.34, 0), (.46, .16), (.40, .38), (.18, .52), (.08, .58)], VN_X, 10, 40, .95, .1); thanh(m, (.75, .52, .1), (1.15, .66, .1), .12, .10, VN_X); MH['do_ke_moi'] = m
# ---- đá đen bịt mép map ----
m = M(at); VC = Vach(VTD, DINHD, 21); g = np.random.default_rng(22)
DA_MEP = []
def cum_da(ds, h0, h1, r0=1.3, r1=2.4):
    for x, z in ds: r = g.uniform(r0, r1); VC.cot(m, x, z, r, g.uniform(h0, h1), -.1, False); DA_MEP.append((x, z, r))
for z in np.arange(-6.2, 33, 2.7): i_ = (z + 6) / 39; cum_da([(43.8 + .9 * math.sin(z * .8) - 2.6 * max(0, i_ - .7), z)], 1.6, 3.4 - 1.4 * i_); cum_da([(47.6 + math.sin(z), z - .6)], 3.4, 5.6 - 2.2 * i_, 1.9, 2.8); cum_da([(52.5, z)], 3.6, 7.2 - 3.0 * i_, 2.3, 3.2)      # mép đông
for z in list(np.arange(-6.2, 3.4, 2.4)): cum_da([(-44.2 + .7 * math.sin(z), z)], 1.6, 3.2); cum_da([(-48.2, z - .5)], 3.2, 5.4, 1.9, 2.7); cum_da([(-53, z)], 4.4, 7.0, 2.2, 3.0)
for z in np.arange(16.4, 33, 2.7): cum_da([(-44.0 + .8 * math.sin(z * .9), z)], 1.1, 2.2); cum_da([(-48.0, z - .4)], 2.0, 3.6, 1.8, 2.6); cum_da([(-52.6, z)], 2.6, 4.4, 2.2, 3.0)
for x in np.arange(6.6, 46, 2.5): zz = 36.4 - .16 * max(0, x - 8); cum_da([(x, zz + .5 * math.sin(x * 1.1))], .7, 1.5, 1.2, 1.9); cum_da([(x + 1, zz + 3.0)], .9, 1.9, 1.6, 2.3); cum_da([(-x, zz + .5 * math.sin(x * 1.3))], .7, 1.5, 1.2, 1.9); cum_da([(-x - 1, zz + 3.0)], .9, 1.9, 1.6, 2.3)
MH['da_den'] = m; moc('da den')
# ---- phố đổ sau tường: nhà sập mái còn mái mất, chỉ để nhìn ----
m = M(at); g = np.random.default_rng(55); _ng, _nn = NGT, NOC
def nhat(im, k): a = np.array(im.convert('RGBA')).astype(float); a[..., :3] = a[..., :3] * (1 - k) + XA_S * .86 * k; return Image.fromarray(a.clip(0, 255).astype(np.uint8))
for x, z, w_, dz, h, k in ((-52, -41, 6.5, 3.6, 4.2, .34), (-37.5, -39.5, 5.6, 3.4, 4.0, .30), (-21, -42, 6.6, 3.8, 5.2, .38), (-9.8, -38.8, 3.4, 2.8, 3.6, .28), (10.4, -39.4, 3.8, 2.8, 4.0, .28), (22.5, -42, 6.4, 3.8, 5.0, .38), (38, -40, 6.0, 3.4, 4.2, .30), (53, -41.4, 6.2, 3.6, 4.6, .34), (-31, -48.5, 5.4, 3.4, 7.6, .55), (30.5, -49, 5.2, 3.4, 7.8, .55), (-14, -50, 4.6, 3.0, 7.0, .58), (14.8, -51, 4.8, 3.0, 6.6, .60), (-45, -52, 6, 3.2, 7.4, .62), (46, -52, 6, 3.2, 7.2, .62)):
    moc_mai.NGT, moc_mai.NOC = nhat(_ng, k), nhat(_nn, k); moc_mai.NOC_N = moc_mai.NOC.rotate(90, expand=True); i0 = len(m.v); mai_lon(m, -w_, w_, 0, dz, h, 2.5, (1.7, 1.7), .8, kt=1.3); nt = (len(m.v) - i0) // 3; v_ = np.array(m.v[i0:]).reshape(-1, 3, 3).mean(1); hx, hr = g.uniform(-w_ * .7, w_ * .7), g.uniform(1.0, 2.2); keep = [i for i in range(nt) if math.hypot(v_[i][0] - hx, (v_[i][2] - 1.4) * 1.2) > hr + .4 * math.sin(v_[i][0] * 4) and not (v_[i][0] > w_ - 2.2 + math.sin(v_[i][2] * 2) and k < .5 and x > 0)]; ix = [i0 + 3 * i + j for i in keep for j in range(3)]
    m.v[i0:], m.t[i0:], m.n[i0:] = [m.v[i] for i in ix], [m.t[i] for i in ix], [m.n[i] for i in ix]; tw = nhat(GDEN[0], k); hop6(m, -w_ + .9, w_ - .9, 0, h, dz - 1.0, -dz + 1, tw, tw); [hop6(m, q - .5, q + .5, 1.2, 2.6, dz - .96, dz - 1.1, nhat(phang((28, 22, 36)), k * .6)) for q in np.arange(-w_ + 2.2, w_ - 1.4, 2.4)]; xoay3(m, i0, x, 0, z, g.uniform(-7, 7), 0, g.uniform(-3.4, 3.4))
moc_mai.NGT, moc_mai.NOC = _ng, _nn; moc_mai.NOC_N = _nn.rotate(90, expand=True)
for x, z, h in ((-7.4, -34.6, 1.6), (7.2, -35.4, 2.6), (-17, -34.4, 2.2), (18.6, -34.8, 1.4), (-44, -34.6, 2.4), (44.6, -34.2, 2.0)): i0 = len(m.v); tk = nhat(GDEN[1], .2); hop6(m, -1.6, .1, 0, h, .5, -.5, tk, DTB); hop6(m, .1, 1.1, 0, h * .55, .5, -.5, tk, DTB); xoay3(m, i0, x, 0, z, g.uniform(-10, 10))
MH['nha_sau'] = m; m = M(at); PD = aH_('pho_do'); a = np.array(PD).astype(float); L = np.clip((lum(a) - 40) / 120, 0, 1)[..., None]; a[..., :3] = XA_S * (.70 + .26 * L); a[-26:, :, 3] = 0; PX = cat_(Image.fromarray(a.clip(0, 255).astype(np.uint8)))
for j, (x, z, tl, lat) in enumerate(((-46, -60, 2.0, 0), (-14.5, -61, 2.0, 1), (17.5, -60.5, 2.0, 0), (49, -61, 2.0, 1))): im = ImageOps.mirror(PX) if lat else PX; w_, h_ = im.width * U * tl, im.height * U * DOC * tl; _qa(m, im, (x - w_ / 2, 2.0, z), (x + w_ / 2, 2.0, z), (x + w_ / 2, 2.0 + h_, z), (x - w_ / 2, 2.0 + h_, z), (0, .6, .8))
MH['pho_xa'] = m; moc('pho do sau tuong')
