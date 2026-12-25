# Phần đồ của tools/hac_pho_ma.py (chạy từ tệp đó): bốn nhà hai tầng, giếng, đèn tím, bồn cây, chum nước mưa, xương chờ mài, gạch đổ, tường gãy, cửa thành, Tế Đàn xa.
DO, DON = mau_lai(VAN_S, (98, 60, 66), 112.), mau_lai(VAN_S, (120, 78, 80), 112.); DOD = DO.rotate(90, expand=True); TOI_ = phang((22, 17, 28)); TRONG = mau_lai(VAN_S, (92, 64, 58), 112.); SANN = YS(lat_da(*np.meshgrid((np.arange(330) + .5) * U, (np.arange(200) + .5) * U), 51, mau=(120., 106, 128))[0])
HOANG = aP('tang_hoang').crop((0, 13, 256, 88))      # vách tầng trên vẽ bằng o_cua(): hình vẽ sẵn tang_tren nhìn xa giống hàng đầu lâu nên bỏ
KT = aP('ke_thuoc').crop((5, 21, 236, 80)); VX_ = aP('vach_xuong').crop((22, 5, 148, 66)); VB_ = aP('vach_bua'); VB = Image.new('RGBA', (203, 80)); VB.paste(VB_.crop((0, 0, 142, 80)), (0, 0)); VB.paste(VB_.crop((163, 0, 224, 80)), (142, 0))      # bỏ các bóng đèn vẽ lạc thời, chỉ giữ kệ và dụng cụ
def o_cua(seed, w=53, h=53, rach=0):                                                        # một gian vách: hai cánh cửa nan vuông dán giấy cũ xỉn, dưới là ván bưng; rach: số ô giấy thủng (ở góc, không đối xứng)
    g = np.random.default_rng(seed); go = np.array(DO.convert('RGB').resize((160, 160), 0)).astype(float); gx = np.tile(go, (2, 2, 1)); u0, v0 = int(g.integers(60)), int(g.integers(60)); a = gx[v0:v0 + h, u0:u0 + w] * .92; v, u = np.mgrid[0:h, 0:w]; hb = round(h * .30); y0, y1 = 4, h - hb - 3
    loang = nd.gaussian_filter(g.standard_normal((h, w)), 5); loang /= loang.std() + 1e-6
    for c0, c1 in ((3, w // 2 - 1), (w // 2 + 1, w - 3)):
        s_ = (u >= c0) & (u < c1) & (v >= y0) & (v < y1); a[s_] *= .66; t = (u >= c0 + 2) & (u < c1 - 2) & (v >= y0 + 2) & (v < y1 - 2); giay = np.array((168., 150, 150)) * (1 + .05 * np.round(loang * 1.5) / 1.5 - .16 * (v - y0) / (y1 - y0))[..., None]; a[t] = giay[t]
        n, k = 4, max(3, round((y1 - y0 - 4) / 6)); xs = np.linspace(c0 + 2, c1 - 3, n + 1).round(); ys = np.linspace(y0 + 2, y1 - 3, k + 1).round(); a[t & (np.isin(u, xs[1:-1] + 1) | np.isin(v, ys[1:-1] + 1))] *= .80; a[t & (np.isin(u, xs) | np.isin(v, ys))] = (86., 58, 62)
        if rach > 0 and g.random() < .8:                                                    # rách một góc: vài ô liền nhau mất giấy, mép tua
            rach -= 1; i, j = (0 if c0 < 9 else n - 1), int(g.integers(k)); cx, cy = (xs[i] + xs[i + 1]) / 2, (ys[j] + ys[j + 1]) / 2; r = np.abs(u - cx) / g.uniform(3.4, 5.6) + np.abs(v - cy) / g.uniform(3.2, 6.0) + .25 * np.kron(g.standard_normal((h // 2 + 1, w // 2 + 1)), np.ones((2, 2)))[:h, :w]; q = t & (r < 1) & ~(np.isin(u, xs) | np.isin(v, ys)); a[q] = (34., 26, 40)
    a[(v == y0) | (v == y1 - 1)] *= .7; z = v >= h - hb; o_ = (w - 6) // 4; a[z] *= .86; a[z & ((u - 3) % o_ == 0)] *= .55; a[z & ((u - 3) % o_ == 1)] *= 1.22; a[(v == h - hb) | (v == h - 1)] *= .55; a[v == h - hb + 1] *= 1.25; return YS(a)
def dan_gian(w, h, seed):                                                                   # vách cửa: ghép đúng số gian, mỗi gian một chỗ rách khác nhau
    g = np.random.default_rng(seed); n = max(1, round(w / 2.2)); W_, H_ = round(w / U), round(h * .839 / U); o = Image.new('RGBA', (W_, H_)); e = np.linspace(0, W_, n + 1).round().astype(int)
    for i, (a, b) in enumerate(zip(e, e[1:])): o.paste(o_cua(seed * 17 + i, b - a, H_, int(g.integers(0, 3))), (a, 0))
    return o
def loc_mai(m, i0, bo):                                                                    # khoét mái: bỏ các tam giác có tâm thỏa bo(p)
    v_ = np.array(m.v[i0:]).reshape(-1, 3, 3).mean(1); ix = [i0 + 3 * i + j for i in range(len(v_)) if not bo(v_[i]) for j in range(3)]; m.v[i0:], m.t[i0:], m.n[i0:] = [m.v[i] for i in ix], [m.t[i] for i in ix], [m.n[i] for i in ix]
Y1, Y2, Y3, ZTR = 4.4, 5.02, 7.35, 1.4                                                      # trần tầng dưới, chân vách tầng trên, mép mái trên, mặt vách tầng trên
def nha(k, W, mo=0., zs=3.6, seed=1, lung=None, thung=()):
    """nhà gỗ hai tầng quay mặt ra nam. W: rộng thân; mo: bề rộng gian mở (0 = đóng kín); zs: mép nam bậc hiên; lung: ảnh vách trong; thung: lỗ mái [(x, z, r)]"""
    w = W / 2; m = M(at); g = np.random.default_rng(seed); zf, zb = 2.0, -4.9
    hop6(m, -w - .5, w + .5, 0, .14, zs, zb - .3, DTT, SANN); hop6(m, -w - .16, w + .16, .14, .42, zf - .02, zb - .05, DTB, DTN) if not mo else None
    for s in (-1, 1):                                                                      # hông, lưng nhà: ván đứng, nẹp ngang
        x0, x1 = sorted((s * w, s * (w - .2))); hop6(m, x0, x1, .14, Y1, zf - .1, zb, DOD if s > 0 else DOD); [hop6(m, *sorted((s * (w - .25), s * (w + .07))), y, y + .2, zf, zb, DON) for y in (.3, 2.2, Y1 - .3)]; [hop6(m, *sorted((s * (w - .3), s * (w + .10))), .14, Y1, z + .16, z - .16, DOD) for z in (-1.4, zb + .16)]
        x0, x1 = sorted((s * (w - .2), s * (w - .4))); hop6(m, x0, x1, Y1, Y3 + .3, ZTR - .05, zb + .3, DOD); hop6(m, *sorted((s * (w - .45), s * (w - .12))), 6.0, 6.18, ZTR, zb + .3, DON)
    hop6(m, -w, w, .14, Y1, zb + .16, zb, DOD); hop6(m, -w + .2, w - .2, Y1, Y3 + .3, zb + .46, zb + .3, DOD)
    if mo:
        b = mo / 2; zr = zf - 1.35
        for s in (-1, 1):
            x0, x1 = sorted((s * b, s * (w - .1))); t = dan_gian(x1 - x0, Y1 - .5, seed + s); _qa(m, t, (x0, .14, zf - .06), (x1, .14, zf - .06), (x1, Y1 - .36, zf - .06), (x0, Y1 - .36, zf - .06), (0, 0, 1)); xx = s * b; q = (zf, zr) if s < 0 else (zr, zf); _qa(m, lat2(TRONG, 1.4 / U, Y1 * .839 / U), (xx, .14, q[0]), (xx, .14, q[1]), (xx, Y1, q[1]), (xx, Y1, q[0]), (-s, 0, 0))
        hl = min(Y1 - .14, lung.height * U * DOC); hr = lung.width * U; _qa(m, lat2(TRONG.rotate(90, expand=True), mo / U, (Y1 - .1) * .839 / U), (-b, .14, zr - .02), (b, .14, zr - .02), (b, Y1, zr - .02), (-b, Y1, zr - .02), (0, 0, 1)); wl = min(hr, mo - .1); im = lung.crop((round((hr - wl) / 2 / U), 0, round((hr + wl) / 2 / U), lung.height)); _qa(m, im, (-wl / 2, .14, zr), (wl / 2, .14, zr), (wl / 2, .14 + hl, zr), (-wl / 2, .14 + hl, zr), (0, 0, 1)); hop6(m, -b, b, Y1 - .06, Y1, zf, zr, GNT)
        for x in (-w + .1, -b, b, w - .1): cot_go(m, x, zf + .04, .14, Y1, DOD, DTB, .19); hop6(m, x - .25, x + .25, Y1 - .72, Y1 - .60, zf + .29, zf - .2, SAT)
        for s in (-1, 1): thanh(m, (s * b, Y1 - 1.15, zf + .02), (s * (b - .75), Y1 - .40, zf + .02), .14, .15, DO)
    else:
        t = toi(HOANG, (.92, .84, .94)).resize((round((W - .2) / U), HOANG.height), 0); _qa(m, t, (-w + .1, .42, zf - .06), (w - .1, .42, zf - .06), (w - .1, Y1 - .2, zf - .06), (-w + .1, Y1 - .2, zf - .06), (0, 0, 1))
        for u_ in (6, 63.5, 125, 190, 249): x = -w + .1 + u_ / 256 * (W - .2); cot_go(m, x, zf, .14, Y1, DOD, DTB, .17)
    hop6(m, -w - .1, w + .1, Y1 - .36, Y1, zf + .2, zf - .16, DON, DO)
    for x in np.linspace(-w + .3, w - .3, max(4, round(W / 1.5))): hop6(m, x - .08, x + .08, Y1 - .26, Y1 - .08, zf + .36, zf, GNT)
    _qa(m, dan_gian(W - .4, Y3 - Y2 + .25, seed + 9), (-w + .2, Y2 - .15, ZTR), (w - .2, Y2 - .15, ZTR), (w - .2, Y3 + .1, ZTR), (-w + .2, Y3 + .1, ZTR), (0, 0, 1)); hop6(m, -w + .1, w - .1, Y2 - .34, Y2 - .12, ZTR + .16, ZTR - .1, DON, DO); hop6(m, -w + .1, w - .1, Y3 - .06, Y3 + .22, ZTR + .14, ZTR - .1, DON)
    for x in np.linspace(-w + .22, w - .22, max(2, round((W - .4) / 2.2)) + 1): hop6(m, x - .13, x + .13, Y2 - .15, Y3 + .1, ZTR + .13, ZTR - .05, DOD)
    hop6(m, -w + .1, w - .1, Y3 + .1, Y3 + .22, ZTR + .9, zb - .3, GNT); MH['nha_' + k] = m                                     # trần, kê rui
    m = M(at); mai_lon(m, -w - 1.35, w + 1.35, -1.3, 3.72, Y1 + .06, 3.6, (3.3, 3.3), .72, cat_=.29, kt=1.2); i1 = len(m.v); yn = mai_lon(m, -w - 1.15, w + 1.15, -1.3, 3.75, Y3 + .22, 2.55, (2.7, 2.7), .95, kt=1.2)
    if thung:
        loc_mai(m, 0, lambda p: any(math.hypot(p[0] - x, (p[2] - z) * 1.1) < r * (1 + .22 * math.sin(p[0] * 5 + p[2] * 4)) and p[2] > -1.0 and p[1] > Y3 for x, z, r in thung)); f = lambda z: Y3 + .22 + 2.55 * (.58 * (q := 1 - (z + 1.3) / 3.75) + .42 * q * q)
        for x, z, r in thung:                                                               # rui gãy và khoảng tối bên trong lỗ mái
            for dx in np.arange(-r + .1, r, .42): q_ = math.sqrt(max(.05, r * r - dx * dx)) * 1.02; a_, b_ = max(-1.1, z - q_), min(2.1, z + q_); g.random() < .86 and thanh(m, (x + dx, f(a_) - .13, a_), (x + dx + g.uniform(-.06, .06), f(b_) - .13 - g.uniform(0, .2), b_), .13, .15, GNN)
            _qa(m, TOI_, (x - r - .5, f(z + r) - .75, z + r + .3), (x + r + .5, f(z + r) - .75, z + r + .3), (x + r + .5, f(z - r) - .75, z - r - .3), (x - r - .5, f(z - r) - .75, z - r - .3), (0, .8, .6))
    MH['mai_' + k] = m; return yn
nha('hoang', NHA['hoang'][2], 0, 2.5, 3, thung=((1.9, .55, 1.15), (-3.3, -.1, .8)))
nha('thuoc', NHA['thuoc'][2], 7.8, 4.0, 11, KT); nha('mai', NHA['mai'][2], 8.2, 3.9, 21, VX_); yn = nha('bua', NHA['bua'][2], 6.4, 3.9, 31, VB); print('noc nha', round(yn, 2)); moc('bon nha')

# ---- ván đóng chéo cửa nhà bỏ hoang, ván rơi dưới bậc ----
m = MH['nha_hoang']
for A, B in (((-.6, .7, 2.16), (2.5, 3.0, 2.12)), ((2.4, .8, 2.18), (-.4, 2.8, 2.14)), ((-4.9, .16, 2.9), (-3.6, 2.6, 2.1)), ((-3.5, .16, 3.0), (-1.7, .22, 2.4)), ((3.0, .16, 2.9), (4.9, .2, 2.5))): thanh(m, A, B, .32, .10, GNS)
# ---- tiệm mài xương: khung cối, giá lưỡi, bàn thấp để xương ----
m = MH['nha_mai']; CX_, CY_, CZ_ = -2.35, 1.62, 2.55                                           # tâm cối đá (cối là vật riêng, tự quay)
for z in (CZ_ - .48, CZ_ + .48):
    hop6(m, CX_ - 1.5, CX_ + 1.5, .14, .34, z + .13, z - .13, GNN)
    for s in (-1, 1): thanh(m, (CX_ + s * 1.15, .3, z), (CX_ + s * .16, CY_ - .08, z), .20, .20, GN)
    hop6(m, CX_ - .30, CX_ + .30, CY_ - .20, CY_ + .16, z + .12, z - .12, DON, GNS)
for s in (-1, 1): hop6(m, CX_ + s * 1.36 - .12, CX_ + s * 1.36 + .12, .14, .36, CZ_ + .6, CZ_ - .6, GNT)
hop6(m, CX_ + 1.05, CX_ + 1.95, .14, .30, CZ_ + .36, CZ_ - .36, GNN); hop6(m, CX_ + 1.14, CX_ + 1.86, .30, .86, CZ_ + .28, CZ_ - .28, GNS); hop6(m, CX_ + 1.0, CX_ + 1.98, .86, .98, CZ_ + .40, CZ_ - .40, GNN)      # kệ tì tay
GL = aP('gia_luoi'); a = np.array(GL); a[:, :, 3] = np.where((np.arange(80)[:, None] >= 67) & (np.abs(a[..., :3].astype(int).max(-1) - a[..., :3].min(-1)) < 14), 0, a[..., 3]); GL = cat_(Image.fromarray(a)); dun_khoi(m, GL, .16, 2.15, .14, 2.05, 1.0)
hop6(m, 3.9, 6.1, .72, .86, 3.5, 2.7, GNS); [hop6(m, x - .08, x + .08, .14, .72, z + .08, z - .08, GNT) for x in (4.05, 5.95) for z in (2.8, 3.4)]; ong(m, [(4.2, 1.0, 3.2), (4.9, 1.16, 3.05), (5.7, 1.0, 3.0)], [.07, .13, .05], XUONG_V, 7); hop6(m, 5.1, 5.7, .86, .94, 3.40, 3.16, phang((120, 60, 66)))
m = M(at); tien(m, [(0, -.24), (1.14, -.24), (1.22, -.16), (1.22, .16), (1.14, .24), (0, .24)], phang((160, 150, 150)), 30, 200)      # cối đá: tiện quanh trục đứng rồi dựng lên
XC_ = np.array(Image.new('RGBA', (60, 60))); v, u = np.mgrid[0:60, 0:60]; r_ = np.hypot(u - 29.5, v - 29.5); q_ = np.degrees(np.arctan2(v - 29.5, u - 29.5)); tr = np.array((176., 166, 164)) * (1 + .05 * np.kron(np.random.default_rng(4).standard_normal((30, 30)), np.ones((2, 2))) - .10 * (np.abs(r_ - 21) < .8) - .12 * (np.abs(r_ - 13) < .7) - .16 * ((np.abs((q_ + 200) % 72 - 36) < 1.6) & (r_ > 8) & (r_ < 27)) - .16 * (r_ > 27.4))[..., None]; XC_[..., :3] = tr.clip(0, 255); XC_[..., 3] = np.where(r_ < 29.6, 255, 0)
i0 = len(m.v); xoay3(m, 0, 0, 0, 0, 0, 90, 0); MC_ = Image.fromarray(XC_)
for z, n_ in ((.255, 1), (-.255, -1)): s_ = 1.2; q = [(-s_, -s_, z), (s_, -s_, z), (s_, s_, z), (-s_, s_, z)]; q = q if n_ > 0 else [q[1], q[0], q[3], q[2]]; _qa(m, MC_, *q, (0, 0, n_))
i0 = len(m.v); tien(m, [(0, -.62), (.13, -.62), (.13, .62), (0, .62)], SAT, 10, 30); tien(m, [(0, .26), (.27, .26), (.27, .34), (.0, .36)], phang((150, 96, 200)), 12, 30); xoay3(m, i0, 0, 0, 0, 0, 90, 0); [hop6(m, -.05, .05, -.13, .13, .66, .60, SATN)]; MH['coi_da'] = m      # moay-ơ tím: mảnh hồn quỷ nhốt trong trục
# ---- nhà vẽ bùa: bàn thấp có nghiên, ống bút, chồng giấy vàng; dây bùa một nét ----
m = MH['nha_bua']; hop6(m, -1.7, 1.7, 1.0, 1.14, 2.75, 1.75, GNS); hop6(m, -1.6, 1.6, .78, 1.0, 2.68, 1.82, GNN); [hop6(m, x - .1, x + .1, .14, .8, z + .1, z - .1, GNT) for x in (-1.5, 1.5) for z in (1.9, 2.6)]
tien(m, [(.30, 1.14), (.36, 1.18), (.36, 1.28), (.28, 1.28), (.26, 1.22), (0, 1.22)], phang((52, 46, 60)), 14, 40, -.55, 2.3); tien(m, [(.14, 1.14), (.18, 1.2), (.17, 1.5), (.14, 1.5), (0, 1.46)], phang((112, 80, 70)), 10, 30, .35, 2.2); [thanh(m, (.35 + dx * .3, 1.4, 2.2), (.35 + dx, 2.0, 2.2 + dz), .045, .045, GNS) for dx, dz in ((-.16, .04), (.02, -.05), (.15, .06))]; [hop6(m, .85 + .02 * i, 1.42 + .02 * i, 1.14 + i * .035, 1.17 + i * .035, 2.6 - .02 * (i % 2), 2.0, phang((222, 180, 82))) for i in range(4)]
def la_bua(seed):                                                                          # giấy vàng, một nét mực đen kéo dài rồi hất lên: không thành chữ
    g = np.random.default_rng(seed); v, u = np.mgrid[0:34, 0:16]; a = np.array((224., 178, 70)) * (1 + .04 * g.standard_normal((34, 16)))[..., None]; a[(u < 1) | (u > 14) | (v < 1) | (v > 32)] *= .80; k = 7.5 + 2.2 * np.sin(v / 34 * 5.2 + g.uniform(-.5, .5)); d = np.abs(u - k) < np.interp(v, [5, 9, 22, 27], [.9, 1.6, 1.3, .6]); a[d & (v > 5) & (v < 27)] = (58, 40, 52); a[-1, :: 3] = 0; al = np.full((34, 16), 255.); al[33, ::3] = 0; return Image.fromarray(np.dstack([a.clip(0, 255), al]).astype(np.uint8))
m = M(at); BU = [la_bua(s) for s in range(4)]; BB = 3.2; day_ = lambda x: 3.72 + .20 * (x / BB) ** 2
for a_, b_ in zip(np.linspace(-BB, BB, 13), np.linspace(-BB, BB, 13)[1:]): thanh(m, (a_, day_(a_), 2.62), (b_, day_(b_), 2.62), .045, .045, GNT)
for i, x in enumerate(np.linspace(-BB + .55, BB - .55, 6)): co_vai(m, x, day_(x) + .02, 2.62, .92, .16, True, 4, BU[i % 4])
MH['day_bua'] = m
# ---- tiệm thuốc: quầy dài, cối giã, ba lọ đỏ sẫm ----
m = MH['nha_thuoc']; hop6(m, -2.9, 2.9, .14, 1.12, 3.45, 2.75, DO); hop6(m, -3.05, 3.05, 1.12, 1.27, 3.55, 2.65, GNS); [hop6(m, x - .07, x + .07, .2, 1.12, 3.50, 3.44, DON) for x in np.linspace(-2.8, 2.8, 6)]; hop6(m, -2.94, 2.94, .24, .38, 3.54, 3.44, DON)
tien(m, [(.12, 1.27), (.26, 1.33), (.34, 1.62), (.29, 1.62), (.20, 1.42), (0, 1.40)], phang((206, 200, 200)), 14, 40, -2.0, 3.1); thanh(m, (-1.95, 1.44, 3.1), (-1.62, 1.98, 3.0), .10, .10, phang((186, 180, 184)))
for x, z in ((1.35, 3.1), (1.68, 3.2), (2.01, 3.08)): tien(m, [(.12, 1.27), (.15, 1.32), (.15, 1.55), (.06, 1.66), (.06, 1.74), (.09, 1.76)], phang((132, 30, 44)), 9, 30, x, z); tien(m, [(.05, 1.75), (.06, 1.84), (0, 1.85)], GNS, 7, 20, x, z)
hop6(m, -.3, .55, 1.27, 1.33, 3.35, 2.95, phang((160, 146, 160)))                             # tờ sổ ghi phát thuốc
# ---- đèn giấy cam treo dưới hiên ba nhà có người ----
for k_, b in (('mai', 4.1), ('thuoc', 3.9), ('bua', 3.2)):
    m = M(at); [den_treo(m, s * (b + .62), 4.08, 2.58, .52, .10, .07, DEN) for s in (-1, 1)]; MH['den_' + k_] = m
moc('do trong nha')

# ---- giếng đậy nắp ----
m = M(at); GVIEN = tuong(300, 26, 90, 0, 1.12); tien(m, [(1.86, 0), (1.86, .10), (1.70, .16), (1.66, 1.02)], GVIEN, 20, 300); tien(m, [(1.66, 1.0), (1.84, 1.02), (1.84, 1.22), (1.30, 1.22)], DTN, 20, 200)
for i, x in enumerate(np.arange(-1.5, 1.5, .50)): c = math.sqrt(max(.1, 1.62 ** 2 - (x + .25) ** 2)); hop6(m, x + .02, x + .48, 1.22 + .012 * (i % 2), 1.38 + .012 * (i % 2), c, -c, (GNS, GNN)[i % 2].rotate(90, expand=True), (GNS, DON, GNN)[i % 3].rotate(90, expand=True))
for z in (-.75, .75): hop6(m, -1.42, 1.42, 1.38, 1.50, z + .14, z - .14, GNN, GNS)
for x, z, s in ((-.7, -.1, .62), (.62, .12, .54), (.05, -.12, .48)): i0 = len(m.v); hop6(m, -s / 2, s / 2, 0, s * .55, s * .4, -s * .4, DTB, DTN); xoay3(m, i0, x, 1.40, z, 25 * x, 0, 0)      # đá đè nắp
MH['gieng'] = m
# ---- đèn tím: cột sắt, tay cong, đèn treo ----
DTIM = cat_(aP('den_tim')); print('den tim', DTIM.size); m = M(at); hop6(m, -.58, .58, 0, .24, .58, -.58, DTT, DTB); hop6(m, -.40, .40, .24, .74, .40, -.40, DTB, DTN); hop6(m, -.12, .12, .74, 4.5, .12, -.12, SAT); [hop6(m, -.17, .17, y, y + .10, .17, -.17, SATN) for y in (1.0, 2.6, 4.3)]
ong(m, [(0, 4.3, 0), (.12, 4.86, 0), (.55, 5.02, 0), (1.0, 4.86, 0), (1.08, 4.62, 0)], [.09, .09, .08, .07, .05], SATN, 6); thanh(m, (0, 3.7, 0), (.62, 4.92, 0), .07, .07, SAT); den_treo(m, 1.06, 4.66, 0, .78, .02, .06, DTIM); MH['cot_tim'] = m; YDT = 4.66 - DTIM.height * U * DOC * .78 * .58
m = M(at); dun_khoi(m, DTIM.crop((0, 10, DTIM.width, DTIM.height)), .5, 0, 0, .25, .86, sau=True); hop6(m, -.34, .34, -.02, .12, .30, -.30, SAT, SATN); MH['den_tru'] = m; YLUA = gio_lua('gio_lua')
# ---- cờ Ma Cung ----
COMC = co_ma_cung(); m = M(at); h = 5.0; hop6(m, -.5, .5, 0, .28, .5, -.5, DTT, DTB); hop6(m, -.34, .34, .28, .5, .34, -.34, DTB, DTN); hop6(m, -.10, .10, .5, h, .10, -.10, GNT); hop6(m, -1.05, 1.05, h - .40, h - .25, .26, .10, GNN); tien(m, [(.05, h), (.14, h + .14), (.05, h + .3), (0, h + .72)], SATN, 8, 40)
for e in (-1, 1): hop6(m, e * 1.05 - .06, e * 1.05 + .06, h - .46, h - .19, .31, .05, SATN)
co_vai(m, 0, h - .40, .19, .72, .34, True, 7, COMC); MH['co_ma_cung'] = m
# ---- bồn đá có cây chết, cây chết, cỏ ----
m = M(at); BR = 1.75; DAT_ = YS(dat_tro(*np.meshgrid((np.arange(80) + .5) * U, (np.arange(80) + .5) * U), 9, (104., 90, 110))[0]); _qa(m, DAT_, (-BR, .52, BR), (BR, .52, BR), (BR, .52, -BR), (-BR, .52, -BR), (0, 1, 0))
for z0, z1 in ((BR + .3, BR - .06), (-BR + .06, -BR - .3)): hop6(m, -BR - .3, BR + .3, 0, .62, z0, z1, GDEN[0], DTB); da_mu(m, -BR - .38, BR + .38, .62, z0 + .08, z1 - .08, .20, 91, 1.1, 0)
for s in (-1, 1): hop6(m, *sorted((s * (BR + .3), s * (BR - .06))), 0, .62, BR, -BR, GDEN[1], DTB); hop6(m, *sorted((s * (BR + .38), s * (BR - .14))), .62, .82, BR - .12, -BR + .12, DTB, DTN)
MH['bon_cay'] = m; cay_chet('cay_so', 1.0); cay_chet('cay_so_n', .82, True); khoi('co_kho', COK[0], 10, 4, 1.15, .35); khoi('co_kho_n', COK[1], 8, 3, 1.05, .35); khoi('co_lau_n', ImageOps.mirror(LAU), 10, 4, .48, .55)
# ---- chum hứng nước mưa: miệng hở, thấy mặt nước; một chum có gáo gỗ ----
SANH = mau_lai(VAN_S, (92, 70, 78), 112.); NUOC = phang((66, 70, 104))
for i, (r, h) in enumerate(((.78, 1.35), (.62, 1.05), (.70, 1.2))):
    m = M(at); tien(m, [(r * .62, 0), (r * .92, h * .30), (r, h * .58), (r * .84, h * .90), (r * .76, h * .95), (r * .84, h), (r * .74, h), (r * .70, h * .90), (0, h * .90)], SANH, 18, 110); dia(m, r * .72, h * .91, NUOC, 16); [tien(m, [(r * 1.0, h * y), (r * 1.03, h * y + .04), (r * .99, h * y + .09)], phang((116, 92, 98)), 18, 60) for y in (.52,)]
    if i == 0: thanh(m, (-.5, h * .98, .2), (.55, h * 1.02, .05), .07, .07, GNS); tien(m, [(.0, h * .97), (.20, h * .97), (.23, h * 1.12), (.17, h * 1.12), (.0, h * 1.0)], GNN, 10, 30, -.36, .18)
    MH[f'chum_{i}'] = m
# ---- xương quỷ chờ mài: ba xương sườn, hai ống xương xếp gối lên nhau ----
XV0, XUONG_V = XUONG_V, toi(XUONG_V, (.80, .77, .80)); hac_chung.XUONG_V = XUONG_V; m = M(at)
for i, (x, z, h, ra) in enumerate(((-34.9, -9.6, 3.2, 1.8), (-33.2, -9.4, 2.9, 1.7), (-31.6, -9.2, 2.4, 1.5))): suon_quy(m, x, z, h, ra, 0, -.25, .30 - .03 * i)
for A, B, r in (((-29.9, .24, -8.7), (-27.6, .24, -9.3), .22), ((-29.6, .24, -9.6), (-27.5, .24, -8.6), .20), ((-29.4, .60, -9.1), (-27.9, .60, -9.0), .19)): p, q = np.array(A), np.array(B); t = (q - p) / np.linalg.norm(q - p); ong(m, [p, p + t * .22, p + t * .5, (p + q) / 2, q - t * .5, q - t * .22, q], [r * .7, r * 1.25, r * .8, r * .72, r * .8, r * 1.25, r * .7], XUONG_V, 8)
MH['xuong_cho'] = m; XUONG_V = hac_chung.XUONG_V = XV0; moc('gieng, den, chum')

# ---- gạch đổ, tường gãy quanh mép (bảng màu thứ ba) ----
at3 = Atlas(4096)
def h_dong(cx, cz, rx, rz, h): return lambda x, z: max(0., h * (1 - math.hypot((x - cx) / rx, (z - cz) / rz) ** 1.5) + .22 * math.sin(x * 1.9 + z * 1.3) * (math.hypot((x - cx) / rx, (z - cz) / rz) < .8))
HD = [h_dong(*q[:5]) for q in DONG]; m = M(at3)
for i, (q, H) in enumerate(zip(DONG, HD)): dong_gach(m, q[0], q[1], 0, H, q[2] * 1.04, q[3] * 1.04, q[5], 500 + i, (.5, 1.5), 1.1)
MH['gach_do'] = m
def tuong_gay(m, x, z, L, h, yaw, seed, dt=.8, y0=0.):                                      # mảng tường nhà cũ gãy: từng cột gạch đứt ở độ cao khác nhau
    g = np.random.default_rng(seed); w = .74; n = max(2, round(L / w)); w = L / n; nh = nd.gaussian_filter1d(g.standard_normal(n), .9); e = np.sin(np.linspace(.35, math.pi - .5, n)) if g.random() < .5 else np.linspace(1.0, .45, n)[::(1 if g.random() < .5 else -1)]; hs = [max(.6, round(h * (e[i] + .16 * nh[i]) / .3) * .3) for i in range(n)]; im = tuong(round(L / U), round(max(hs) * .839 / U) + 1, seed, 1); i0 = len(m.v)
    for i, k in enumerate(hs): x0 = -L / 2 + i * w; hp = max(4, round(k * .839 / U)); hop6(m, x0, x0 + w, 0, k, dt / 2, -dt / 2, im.crop((round(i * w / U), im.height - hp, round((i + 1) * w / U), im.height)), BVUN[(1, 3, 0)[i % 3]], GTOI); g.random() < .6 and vien_gach(m, x0 + w / 2, k - .02, 0, .62, .24, .5, g.uniform(-40, 40), 0, g.uniform(-8, 8), g)
    xoay3(m, i0, x, y0, z, yaw)
m = M(at3)
for i, (x, z, L, h, q) in enumerate(((-44.2, -25.2, 8.0, 4.2, 4), (-45., -15.6, 6.5, 3.2, -6), (44., -25., 8.0, 4.4, -3), (45., -13.8, 6.4, 3.0, 5), (-46., 9.4, 6.0, 2.6, 6), (-45.6, 19.6, 6.4, 2.8, -4), (-45., 30.4, 7.6, 2.4, 3), (46., 8.8, 6.0, 2.6, -5), (45.8, 19.2, 6.4, 2.6, 5), (45.2, 30.6, 7.6, 2.4, -4), (-31., 36.4, 7.6, 1.9, 2), (31., 36.6, 8.0, 1.9, -3), (-20., 37.0, 5.0, 1.4, -4), (21., 37.2, 5.2, 1.5, 4), (47.6, -5.6, 5.4, 2.8, 2), (47.6, 4.2, 5.0, 1.5, -3))): tuong_gay(m, x, z, L, h, q, 600 + i)
# tường thành phía nam, mặt trong: đoạn đông còn cao, đoạn tây sạt thấp nên thấy cánh cửa ép vào
for s, h in ((1, 2.6), (-1, 1.2)):
    a, b = sorted((s * 6.9, s * 13.4)); mat_tuong(m, a, b, 0, h, 36.2, 36.0, 640 + s, .8); hop6(m, a, b, 0, h - .02, 36.0, 33.2, GDEN[1], MTT_, GTOI); tuong_gay(m, (a + b) / 2, 34.8, b - a - .2, 1.0 if s > 0 else .8, 0, 645 + s, 2.4, h - .05)
    c = s * 6.0; hop6(m, c - 1.1, c + 1.1, 0, .5, 36.4, 33.0, DTT, DTB); hop6(m, c - .9, c + .9, .5, 3.1 if s > 0 else 2.4, 36.1, 33.2, GDEN[2], DTB); hop6(m, c - 1.06, c + 1.06, 3.1 if s > 0 else 2.4, 3.4 if s > 0 else 2.7, 36.3, 33.0, DTB, DTN); y_ = 3.4 if s > 0 else 2.7; da_mu(m, c - .84, c + .84, y_, 36.0, 34.7, .34, 650 + s, .8, .1); da_mu(m, c - .84, c + .3 * (2 + s), y_, 34.6, 33.3, .34, 655 + s, .8, .3)
MH['tuong_gay'] = m; m = M(at3); CD = aH_('cua_dong'); a = np.array(CD); a = np.concatenate([a[:78], a[102:]]); CD = toi(Image.fromarray(a), (.86, .84, 1.0)); dun_khoi(m, CD, .30, 0, 0, .15, 1.32, sau=True); print('cua thanh', round(CD.width * U * 1.32, 2), round(CD.height * U * DOC * 1.32, 2)); MH['cua_thanh'] = m      # cùng cỡ với cánh nằm ngoài Cổng Đổ
moc('gach do')
# ---- nhà sập hai bên và sau nền bắc, Tế Đàn mờ xa, ống khói Luyện Huyết Đường ----
m = M(at3); g = np.random.default_rng(56); _ng, _nn = NGT, NOC
def nhat(im, k): a = np.array(im.convert('RGBA')).astype(float); a[..., :3] = a[..., :3] * (1 - k) + XA_S * .86 * k; return Image.fromarray(a.clip(0, 255).astype(np.uint8))
def nha_sap(x, z, w_, dz, h, k, y=0., q=None):
    moc_mai.NGT, moc_mai.NOC = nhat(_ng, k), nhat(_nn, k); moc_mai.NOC_N = moc_mai.NOC.rotate(90, expand=True); i0 = len(m.v); mai_lon(m, -w_, w_, 0, dz, h, 2.4, (1.7, 1.7), .8, kt=1.3); hx, hr = g.uniform(-w_ * .7, w_ * .7), g.uniform(1.0, 2.0); loc_mai(m, i0, lambda p: math.hypot(p[0] - hx, (p[2] - 1.4) * 1.2) < hr + .4 * math.sin(p[0] * 4)); tw = nhat(GNT.rotate(90, expand=True), k); hop6(m, -w_ + .9, w_ - .9, 0, h, dz - 1.0, -dz + 1, tw, nhat(TOI_, k)); [hop6(m, q_ - .5, q_ + .5, 1.2, 2.6, dz - .96, dz - 1.1, nhat(TOI_, k * .6)) for q_ in np.arange(-w_ + 2.0, w_ - 1.4, 2.4)]; xoay3(m, i0, x, y, z, g.uniform(-7, 7) if q is None else q, 0, g.uniform(-3, 3))
for x, z, w_, dz, h, k in ((-54, -22, 5.6, 3.6, 4.4, .10), (54, -21.5, 5.6, 3.6, 4.6, .10), (-55, 14, 5.4, 3.4, 3.4, .06), (55, 15, 5.4, 3.4, 3.4, .06), (-56, 28, 5.4, 3.4, 3.0, .06), (56, 29, 5.4, 3.4, 3.0, .06)): nha_sap(x, z, w_, dz, h, k)
for x, z, w_, dz, h, k in ((-52, -41, 6.4, 3.6, 4.2, .34), (-37, -42.5, 5.6, 3.4, 4.6, .36), (-24, -40.5, 5.0, 3.4, 4.0, .30), (24, -40.8, 5.2, 3.4, 4.2, .30), (38, -42.5, 6.0, 3.4, 4.8, .36), (53, -41, 6.2, 3.6, 4.4, .34), (-32, -50, 5.4, 3.4, 7.4, .55), (31, -50, 5.2, 3.4, 7.6, .55), (-46, -53, 6, 3.2, 7.4, .62), (46, -53, 6, 3.2, 7.2, .62)): nha_sap(x, z, w_, dz, h, k, HT)
moc_mai.NGT, moc_mai.NOC = _ng, _nn; moc_mai.NOC_N = _nn.rotate(90, expand=True); MH['nha_sau'] = m
def dia3(m, r, y, tex, n):                                                                 # mặt tròn trên bảng màu của chính khối m (dia() chỉ dùng được bảng chung)
    w = round(2 * r / U) + 2; ax, ay = m.at.patch(lat2(tex, w, w)); q = [(r * math.sin(2 * math.pi * i / n), r * math.cos(2 * math.pi * i / n)) for i in range(n)]; uv = lambda p: (ax + w / 2 + p[0] / U, ay + w / 2 + p[1] / U)
    for i in range(0, n - 2, 2): t = [q[0], q[i + 1], q[i + 2], q[(i + 3) % n]]; _quad_dinh(m, [(p[0], y, p[1]) for p in t], [uv(p) for p in t], [(0, 1, 0)] * 4)
# Tế Đàn nhìn từ dưới phố: đúng hình tools/hac_te_dan.py thu lại (đàn tròn một bậc, lan can, năm cột ở năm đầu sao, bậc nam)
KTD, ZTD, RTD, YTD = .40, -53.4, 12.6, 1.15; CTD = [(.733 * RTD * math.sin(2 * math.pi * i / 5), -.733 * RTD * math.cos(2 * math.pi * i / 5)) for i in range(5)]; n_ = round(2 * RTD / U) + 2; X_, Z_ = np.meshgrid((np.arange(n_) - n_ / 2) * U, (np.arange(n_) - n_ / 2) * U); a = lat_da(X_, Z_, 52, mau=(122., 108, 130))[0]
for i in range(5): (ax_, az_), (bx_, bz_) = CTD[i], CTD[(i + 2) % 5]; L_ = math.hypot(bx_ - ax_, bz_ - az_); ux_, uz_ = (bx_ - ax_) / L_, (bz_ - az_) / L_; t_ = (X_ - ax_) * ux_ + (Z_ - az_) * uz_; a[(np.abs((X_ - ax_) * -uz_ + (Z_ - az_) * ux_) < .2) & (t_ > 0) & (t_ < L_)] = (206, 192, 200)
MTX = nhat(YS(a), KTD); m = M(at3); d1, d2, d3 = (nhat(DTB, KTD), nhat(DTN, KTD), nhat(DTT, KTD)); i0 = len(m.v); tien(m, [(RTD, 0), (RTD, YTD)], d1, 36, 300); dia3(m, RTD, YTD, MTX, 36); xoay3(m, i0, 0, HT, ZTD)
for q in np.arange(5, 360, 10):                                                             # lan can, chừa bậc nam và bậc bắc
    if abs(q - 180) < 22 or min(q, 360 - q) < 30: continue
    i0 = len(m.v); hop6(m, -1.12, 1.12, 0, .56, .14, -.14, d1, d2); hop6(m, -.22, .22, 0, .90, .24, -.24, d1, d2); r_ = math.radians(q); xoay3(m, i0, (RTD - .2) * math.sin(r_), HT + YTD, ZTD - (RTD - .2) * math.cos(r_), -q)
for (x, z), h, c_, k_ in zip(CTD, (3.6, 4.3, 3.4, 3.3, 4.4), ((226, 206, 140), (96, 206, 104), (90, 120, 210), (196, 70, 70), (236, 156, 70)), (.5, .12, .5, .5, .12)):
    z += ZTD; y = HT + YTD; tien(m, [(1.35, y), (1.35, y + .22), (.95, y + .30), (.95, y + .5)], d1, 16, 80, x, z); tien(m, [(.80, y + .4), (.76, y + h)], nhat(DTN, KTD), 14, 80, x, z); tien(m, [(.84, y + h * .74), (.84, y + h * .74 + .46)], nhat(phang(c_), k_), 14, 80, x, z)
    if k_ < .3: tien(m, [(.88, y + h), (.88, y + h + .24), (0, y + h + .25)], d2, 14, 80, x, z)
    else: [(hop6(m, -.24, .24, 0, .3 + .25 * (j % 3), .2, -.2, d1, d2), xoay3(m, len(m.v) - 36, x + .5 * math.sin(j * 1.05), y + h - .06, z + .5 * math.cos(j * 1.05), j * 60)) for j in range(6)]
for j in range(4): hop6(m, -4.4, 4.4, HT, HT + YTD * (j + 1) / 5, ZTD + RTD + 1.6 - j * .5, ZTD + RTD - .6, d1, d2)
for e in (-1, 1): hop6(m, *sorted((e * 4.4, e * 5.3)), HT, HT + YTD + .5, ZTD + RTD + 1.7, ZTD + RTD - .8, d1, d2)
MH['te_dan'] = m
m = M(at3); gk = nhat(tuong(80, 90, 77, 1), .16)
for t_ in range(5): r = 1.5 - .16 * t_; hop6(m, 58.5 - r, 58.5 + r, 2.0 * t_, 2.0 * t_ + 2.0, -14.5 + r, -14.5 - r, gk, nhat(DTB, .16))
hop6(m, 58.5 - 1.15, 58.5 + 1.15, 10, 10.4, -13.35, -15.65, nhat(DTB, .16), nhat(DTN, .16)); hop6(m, 58.5 - .6, 58.5 + .6, 10.4, 10.42, -13.9, -15.1, TOI_); MH['ong_khoi'] = m
m = M(at3); PD = Image.open(AIH + 'pho_do.png').convert('RGBA'); PD = PD.crop(PD.getbbox()); a = np.array(PD).astype(float); L = np.clip((lum(a) - 40) / 120, 0, 1)[..., None]; a[..., :3] = XA_S * (.70 + .26 * L); a[-26:, :, 3] = 0; PX = cat_(Image.fromarray(a.clip(0, 255).astype(np.uint8)))
for j, (x, z, tl, lat) in enumerate(((-46, -61, 2.0, 0), (-14.5, -62, 2.0, 1), (17.5, -61.5, 2.0, 0), (49, -62, 2.0, 1))): im = ImageOps.mirror(PX) if lat else PX; w_, h_ = im.width * U * tl, im.height * U * DOC * tl; _qa(m, im, (x - w_ / 2, 1.2, z), (x + w_ / 2, 1.2, z), (x + w_ / 2, 1.2 + h_, z), (x - w_ / 2, 1.2 + h_, z), (0, .6, .8))
MH['pho_xa'] = m; moc('canh xa')
