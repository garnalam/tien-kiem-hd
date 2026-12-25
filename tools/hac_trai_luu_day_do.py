# Phần đồ của tools/hac_trai_luu_day.py (chạy từ tệp đó): rào cọc, cổng gỗ, năm nhà kiểu năm vùng, bếp lửa, chum nước mưa, bồn kiều mạch, bảng tin, dây phơi, xe kéo, rừng chết.
_dd = open(os.path.join(here, 'hac_huyet_hoa_do.py'), encoding='utf8').read(); khuc_dd = lambda a, b: exec(_dd[_dd.index(a):_dd.index(b)], globals())
gc_ = lambda k, c, **kw: mau_lai(VAN_S, c, 112.); NAU, NAUT, NAUS = gc_(0, (128, 94, 76)), gc_(0, (88, 64, 60)), gc_(0, (158, 120, 94)); NAUD, NAUTD, NAUSD = [t.rotate(90, expand=True) for t in (NAU, NAUT, NAUS)]
SAT1, SAT2 = phang((66, 60, 72)), phang((104, 98, 110)); BAC, BACT = phang((206, 206, 214)), phang((168, 162, 172)); TRE, TRET = phang((176, 146, 100)), phang((128, 102, 72)); TOI_ = phang((26, 20, 28)); NUOC = phang((76, 92, 126)); DAY, DAYT = phang((206, 186, 152)), phang((150, 128, 100)); THAN_ = phang((48, 40, 44))
khuc_dd("def xich(m, A, B", "CHIEU = np.zeros"); khuc_dd("def lu(m, x, y, z", "def cot_xich(k, dai_"); khuc_dd("def bat(m, x, y, z", "m = M(at); BT ="); khuc_dd("def co_bui(k, im", "co_bui('co_kho', COK[0]")
GOC = mau_lai(aN('go_tron'), (150, 108, 80), 128.); DAI_ = [GOC.crop((0, y, 128, y + 15)) for y in (13, 29, 48, 65, 80)]; DAI_T = [toi(t, (.76, .74, .80)) for t in DAI_]; DAUG = phang((178, 138, 98)); DAUT = phang((120, 88, 66))      # từng khúc gỗ tròn, đầu gỗ
def khuc_go(m, A, B, r, k=0, n=7, sang=True):                                              # khúc gỗ tròn từ A tới B, vân dọc, hai đầu cưa phẳng
    A, B = np.array(A, float), np.array(B, float); d = B - A; L = np.linalg.norm(d); d /= L; s = np.cross(d, (0, 1, 0)); s = np.array((1., 0, 0)) if np.linalg.norm(s) < .05 else s / np.linalg.norm(s); t = np.cross(s, d); tx = lat2((DAI_ if sang else DAI_T)[k % 5], L / U, 15); ax, ay = m.at.patch(tx); th = np.linspace(0, 2 * math.pi, n + 1) + .2; R = [math.cos(a) * s + math.sin(a) * t for a in th]
    for i in range(n): a, b = R[i], R[i + 1]; v0, v1 = ay + .3 + 14.4 * i / n, ay + .3 + 14.4 * (i + 1) / n; _quad_dinh(m, [A + b * r, B + b * r, B + a * r, A + a * r], [(ax + .3, v1), (ax + tx.width - .3, v1), (ax + tx.width - .3, v0), (ax + .3, v0)], [tuple(b), tuple(b), tuple(a), tuple(a)])
    dg = DAUG if sang else DAUT; ex, ey = m.at.patch(dg)
    for P, e in ((A, -1), (B, 1)):
        for i in range(1, n - 1, 2): q = [R[0], R[i], R[i + 1], R[min(i + 2, n - 1)]]; q = q if e < 0 else q[::-1]; _quad_dinh(m, [P + v * r for v in q], [(ex + 20 + v @ s * 16, ey + 20 + v @ t * 16) for v in q], [tuple(d * e)] * 4)
def tam_giac_(m, im, P, n):                                                                 # mặt tam giác hồi nhà: P = trái dưới, phải dưới, đỉnh
    w, h = im.size; ax, ay = m.at.patch(im); a, b, c = [np.array(p, float) for p in P]; _quad_dinh(m, [a, b, c, c], [(ax + .3, ay + h - .3), (ax + w - .3, ay + h - .3), (ax + w / 2, ay + .3), (ax + w / 2, ay + .3)], [n] * 4)
def quay_(x, z, g_): c, s = math.cos(math.radians(g_)), math.sin(math.radians(g_)); return x * c + z * s, -x * s + z * c      # điểm trong hệ của vật -> lệch ngoài map
def ngoai(k, x, z): a, b, g_ = NHA[k]; u, v = quay_(x, z, g_); return a + u, b + v

# ======================== rào cọc nhọn, cổng gỗ ========================
COCT = [toi(NAUTD, (q, q * .98, q * 1.02)) for q in (.84, .96, 1.08)]; COCT = [lat2(t, 48, 120) for t in COCT]; COCN = phang((150, 116, 92))
def rao_coc(k, x0, z0, x1, z1, cao, seed):
    r_ = np.random.default_rng(seed); m = M(at); L = math.hypot(x1 - x0, z1 - z0); n = round(L / .66); d = np.array((x1 - x0, z1 - z0)) / L
    for i in range(n):
        t = (i + .5) * L / n; x, z = x0 + d[0] * t + r_.uniform(-.05, .05), z0 + d[1] * t + r_.uniform(-.05, .05); r = .36 + r_.uniform(-.04, .03); h = cao + r_.uniform(-.34, .30); g0 = r_.uniform(0, 1); g_ = [g0 + j * math.pi / 3 for j in range(7)]; c_ = [(x + r * math.sin(a), z + r * math.cos(a)) for a in g_]; tx = COCT[int(r_.integers(3))]; ax, ay = at.patch(tx); ex, ey = at.patch(COCN); hp = min(118, h * CSV_)
        for j in range(6):
            p, q = c_[j], c_[j + 1]; am = (g_[j] + g_[j + 1]) / 2; nn = (math.sin(am), 0, math.cos(am)); m.quad((p[0], 0, p[1]), (q[0], 0, q[1]), (q[0], h, q[1]), (p[0], h, p[1]), (ax + j * 8 + .1, ay + 119.8 - hp, ax + j * 8 + 7.9, ay + 119.8), nn); m.quad((p[0], h, p[1]), (q[0], h, q[1]), (x, h + .72, z), (x, h + .72, z), (ex + 2, ey + 2, ex + 9, ey + 14), (nn[0] * .8, .55, nn[2] * .8))
    for y in (1.0, 2.7):                                                                   # thanh giằng mặt trong
        for e in (-.44, .44): a = (x0 - d[1] * e, y, z0 + d[0] * e); b = (x1 - d[1] * e, y, z1 + d[0] * e); thanh(m, a, b, .14, .20, NAUT)
    MH[k] = m
CSV_ = .839 / U
rao_coc('rao_bac1', -RX, RZ, -5.2, RZ, 3.7, 1); rao_coc('rao_bac2', 5.2, RZ, RX, RZ, 3.7, 2)
for i, (x, z0, z1) in enumerate(((-RX, RZ, -5.8), (RX, RZ, -5.8), (-RX, 5.8, 24.8), (RX, 5.8, 24.8))): rao_coc(f'rao_doc{i}', x, z0, x, z1, 3.5 if i < 2 else 2.7, 3 + i)      # nửa nam thấp hơn cho khỏi che
def cong_go(k, B):                                                                         # cổng gỗ tròn, hai cánh ván mở ép vào trong
    m = M(at); g = np.random.default_rng(5)
    for e in (-1, 1):
        khuc_go(m, (e * B, 0, 0), (e * B, 5.5, 0), .46, 1 + e, 9, False); hop6(m, e * B - .7, e * B + .7, 0, .34, .7, -.7, DTT, DTB); tien(m, [(.50, 1.2), (.54, 1.26), (.54, 1.52), (.50, 1.58)], DAYT, 10, 60, e * B, 0); tien(m, [(.50, 4.3), (.55, 4.36), (.55, 4.86), (.50, 4.92)], DAYT, 10, 60, e * B, 0)
        thanh(m, (e * (B - 1.5), 4.6, 0), (e * B, 3.3, 0), .22, .22, NAUT)
        x = e * (B - .62); L_ = B - .5                                                     # cánh cổng mở
        for i in range(6): z = .55 + (i + .5) * L_ / 6; h = 3.2 + g.uniform(-.12, .14); hop6(m, x - .08, x + .08, .14, h, z + L_ / 12 - .03, z - L_ / 12 + .03, NAUD if i % 2 else NAUTD)
        for y in (.62, 2.6): hop6(m, x - .17, x + .17, y, y + .26, .5 + L_, .5, NAUT, NAU)
        thanh(m, (x - e * .13, .8, .7), (x - e * .13, 2.6, L_ + .3), .10, .22, NAUT)
    khuc_go(m, (-B - 1.3, 4.72, .1), (B + 1.3, 4.72, .1), .34, 2, 8, False); khuc_go(m, (-B - .9, 5.44, 0), (B + .9, 5.44, 0), .24, 3, 8, False); MH[k] = m
cong_go('cong_go', 4.7); cong_go('cong_go2', 5.1); moc('rao, cong')

# ======================== nhà gỗ tròn kiểu Kim ========================
CV_ = cat_(aN('cua_van')); CSO = aN('cua_so').crop((8, 5, 40, 43)); CSO = toi(CSO, (1.02, 1.05, 1.15))
def cua(m, im, x, y, z, w=None, h=None, day=.10): w = w or im.width * U; h = h or im.height * U * DOC; hop6(m, x - w / 2, x + w / 2, y, y + h, z, z - day, NAUTD); _qa(m, im, (x - w / 2, y, z + .015), (x + w / 2, y, z + .015), (x + w / 2, y + h, z + .015), (x - w / 2, y + h, z + .015), (0, 0, 1)); return h
def mai_van(m, w, yt, RH, z0, z1, ra, g, mat=None, b=.52):                                  # hai mái dốc lợp ván dày, sống mái chạy theo z
    d = RH / w; n = round((z0 - z1) / b)
    for e in (-1, 1):
        for i in range(n):
            z = z1 + (i + .5) * (z0 - z1) / n; q = g.uniform(-.04, .05); le = g.uniform(-.12, .14); thanh(m, (e * -.10, yt + RH + .16 + q, z), (e * (w + ra + le), yt - d * (ra + le) + .16 + q, z), (z0 - z1) / n - .03, .13, (mat or MVAN)[int(g.integers(3))])
        for s in (.34, .74): thanh(m, (e * w * s, yt + RH * (1 - s) + .30, z0 + .02), (e * w * s, yt + RH * (1 - s) + .30, z1 - .02), .13, .12, NAUT)      # cây nẹp giữ ván
    khuc_go(m, (0, yt + RH + .30, z0 + .22), (0, yt + RH + .30, z1 - .2), .21, 1, 7, False)
MVAN = [gc_(0, c) for c in ((104, 82, 82), (120, 94, 90), (92, 72, 76))]
m = M(at); g = np.random.default_rng(7); w, zf, zb, y0, r = 3.7, 4.3, -4.1, .42, .27; hop6(m, -w - .45, w + .45, 0, y0, zf + .45, zb - .45, DTB, DTN); n_ = 7; yt = y0 + n_ * r * 1.9
for i in range(n_):
    y = y0 + r + i * r * 1.9; [khuc_go(m, (e * w, y + .10, zf + .55), (e * w, y + .10, zb - .55), r, i + e, 7) for e in (-1, 1)]; khuc_go(m, (-w - .55, y - .10, zf), (w + .55, y - .10, zf), r, i + 2, 7); khuc_go(m, (-w - .55, y - .10, zb), (w + .55, y - .10, zb), r, i + 3, 7)
RH = 3.5; k_ = 0
while True:
    y = yt + r * .6 + k_ * r * 1.86; b = w * (1 - (y + r * .8 - yt) / RH)
    if b < .35: break
    khuc_go(m, (-b, y, zf), (b, y, zf), r, k_, 7); khuc_go(m, (-b, y, zb), (b, y, zb), r, k_ + 1, 7); k_ += 1
hop6(m, -w + .1, w - .1, y0, yt, zf - .2, zb + .2, TOI_); mai_van(m, w, yt + .1, RH, zf + 1.0, zb - .8, .95, g)
cua(m, CV_, .95, y0, zf + .36, 1.9, 3.0); hop6(m, -.2, 2.1, y0 + 3.0, y0 + 3.2, zf + .46, zf + .1, NAUT, NAU); cua(m, CSO, -1.75, y0 + 1.15, zf + .34); hop6(m, -2.55, -.95, y0 + 1.0, y0 + 1.15, zf + .56, zf + .1, NAUT, NAU); hop6(m, .0, 1.9, 0, .22, zf + 1.35, zf + .3, DTB, DTN)
i0 = len(m.v); cua(m, CSO, 0, y0 + 1.15, 0); xoay3(m, i0, -w - .33, 0, -.4, -90)            # cửa sổ hông tây, sáng đèn
DAKE = tuong(96, 120, 21, 0, 1.55); x, z = 1.55, -2.0; hop6(m, x - .72, x + .72, yt + .6, 8.2, z + .66, z - .66, DAKE); hop6(m, x - .86, x + .86, 8.2, 8.46, z + .8, z - .8, DTB, DTN); hop6(m, x - .46, x + .46, 8.46, 8.5, z + .4, z - .4, TOI_)
for i in range(3):                                                                         # củi xếp dọc vách
    for j in range(4 - i): khuc_go(m, (w + .62 + (j + i * .5) * .46, .26 + i * .42, 1.2), (w + .62 + (j + i * .5) * .46, .26 + i * .42, -1.3), .22, i + j, 7)
MH['nha_go'] = m; KHOI_O = (*ngoai('go', x, z), 8.5)

# ======================== lều lá kiểu Mộc ========================
LAM = cat_(aN('la_mai')); LAM = mau_lai(LAM, (164, 126, 84), 128.); LAC = [LAM.crop((x, 0, x + 34, LAM.height)) for x in (4, 24, 46, 66, 86)]; LAC += [ImageOps.mirror(t) for t in LAC]
_b = Image.new('RGBA', (256, 128), (112, 82, 58, 255))
for i in range(9):
    for j in range(8): _b.alpha_composite(toi(LAM, (.86 + .04 * ((i * 3 + j) % 4),) * 3), (max(0, min(255, j * 40 - 26 + (i % 2) * 20)), max(0, i * 15 - 14)))
LAT = _b; DAN = aN('vach_dan').crop((11, 37, 43, 72)); DAN = mau_lai(DAN, (128, 102, 84), 100.); _d = Image.new('RGBA', (64, 35)); _d.paste(DAN, (0, 0)); _d.paste(ImageOps.mirror(DAN), (32, 0)); DAN = lat2(_d, 64, 70)
m = M(at); g = np.random.default_rng(8); R_, HW = 4.5, 3.8; N_G = 30; dan_ = lat2(DAN, 64, HW * CSV_); tien(m, [(R_ + .4, 0), (R_ + .36, .16), (0, .18)], DTB, 26, 200)
for i in range(N_G):
    a, b = 2 * math.pi * i / N_G, 2 * math.pi * (i + 1) / N_G; c = (a + b) / 2; c = c - 2 * math.pi if c > math.pi else c
    if abs(c) < .24: continue
    p, q = (R_ * math.sin(a), R_ * math.cos(a)), (R_ * math.sin(b), R_ * math.cos(b)); w_ = math.dist(p, q) / U; u = (i % 2) * 22; _qa(m, dan_.crop((u, 0, u + round(w_), dan_.height)), (p[0], .1, p[1]), (q[0], .1, q[1]), (q[0], HW, q[1]), (p[0], HW, p[1]), (math.sin(c), 0, math.cos(c)))
    if i % 2 == 0: khuc_go(m, (p[0] * 1.02, 0, p[1] * 1.02), (p[0] * 1.02, HW + .1, p[1] * 1.02), .12, i, 6, False)
for y in (.5, 1.9, 3.3): P_ = [(R_ * 1.03 * math.sin(a), y, R_ * 1.03 * math.cos(a)) for a in np.linspace(.30, 2 * math.pi - .30, 25)]; [thanh(m, a, b, .10, .12, NAUT) for a, b in zip(P_, P_[1:])]
zc = R_ * math.cos(.25); [khuc_go(m, (e * 1.12, 0, zc + .1), (e * 1.12, HW, zc + .1), .20, 2 + e, 8) for e in (-1, 1)]; khuc_go(m, (-1.5, HW - .22, zc + .16), (1.5, HW - .22, zc + .16), .19, 1, 8)
_v = np.zeros((60, 48, 3)); _yy, _xx = np.mgrid[0:60, 0:48]; _q = np.exp(-(((_xx - 30) / 15.) ** 2 + ((_yy - 24) / 17.) ** 2)); _q = np.round(_q * 5) / 5; _v[:] = (40, 28, 32); _v += _q[..., None] * np.array((190., 112, 40)); TRONG = YS(_v.clip(0, 255)); _qa(m, TRONG, (-1.05, .18, zc - .5), (1.05, .18, zc - .5), (1.05, HW - .2, zc - .5), (-1.05, HW - .2, zc - .5), (0, 0, 1)); hop6(m, -1.0, 1.0, 0, .2, zc + .9, zc - .4, NAUT, NAU)
i0 = len(m.v); VRM = toi(DAN, (1.1, 1.05, 1.)); hop6(m, 0, 1.75, .3, 2.7, .05, -.05, VRM); xoay3(m, i0, 1.22, 0, zc + .30, -62)      # tấm cửa đan gạt sang bên
MH['nha_la'] = m; m = M(at); RM = [(5.25, 3.55), (4.35, 4.4), (3.35, 5.25), (2.3, 6.05), (1.25, 6.8), (.35, 7.4)]; tien(m, [(4.95, 3.60), (.2, 7.35)], LAT, 26, 250)
for j, (r_, y) in enumerate(RM[:-1]):
    n = max(7, round(2 * math.pi * r_ / 1.02)); r2, y2 = RM[j + 1]
    for i in range(n):
        a = 2 * math.pi * (i + .5 * (j % 2)) / n + g.uniform(-.05, .05); im = LAC[int(g.integers(10))]; im = toi(im, (g.uniform(.84, 1.12),) * 3); w_ = .80 + g.uniform(0, .12); s, c = math.sin(a), math.cos(a); ro, yo, ri, yi = r_ + .28 + g.uniform(-.1, .14), y - .42 + g.uniform(-.10, .05), max(.05, r2 - .30), y2 + .16; f = lambda r, t, yy: (r * s + t * c, yy, r * c - t * s); _qa(m, im, f(ro, -w_, yo), f(ro, w_, yo), f(ri, w_ * .82, yi), f(ri, -w_ * .82, yi), (s * .55, .8, c * .55))
tien(m, [(.42, 7.2), (.52, 7.4), (.30, 7.65), (.42, 7.95), (.12, 8.3)], LAT, 10, 60); tien(m, [(.36, 7.56), (.40, 7.60), (.40, 7.74), (.34, 7.78)], DAY, 10, 40); MH['mai_la_'] = m; moc('nha go, leu la')

# ======================== nhà sàn mái sậy kiểu Thủy ========================
SAY = cat_(aN('mai_say')); SAY = SAY.crop((8, 0, SAY.width - 8, SAY.height)); SAY = mau_lai(SAY, (196, 164, 112), 150.); SAYD = mau_lai(SAY, (150, 112, 82), 150.)
_y = np.array(SAY); _r = [i for i in range(SAY.height) if (_y[i, :, 3] > 200).mean() > .93]; SAYK = SAY.crop((0, _r[0], SAY.width, _r[-1] + 1)); SAYT = lambda t: (lambda o: (o.paste(t, (0, 0), t), o)[1])(Image.new('RGBA', t.size, (92, 68, 54, 255)))
def mai_ra(m, xa, xb, zc, hz, ye, RH, im, bac=5, hai=(1, -1), day=.16, thut=0., g=None):    # mái rơm sậy: từng lớp chồng nhau từ diềm lên nóc, dốc trước và dốc sau
    f = lambda s: .75 * s + .25 * s * s; h_ = im.height
    for e in hai:
        for j in range(bac):
            s0, s1 = max(0., j / bac - .05), min(1., (j + 1.35) / bac); y0_, y1_ = ye + RH * f(s0) + .10, ye + RH * f(s1) + .02; z0_, z1_ = hz * (1 - s0), hz * (1 - s1); a, b = xa + thut * s0, xb - thut * s0; L_ = (b - a) / U; t = lat2(ImageOps.mirror(im) if j % 2 else im, L_, h_).crop((0, 0, round(L_), h_)); t = toi(t, (.92 + .04 * (j % 3),) * 3); n = np.array((0, hz, RH)) / math.hypot(hz, RH)
            q = [(a, y0_, zc + e * z0_), (b, y0_, zc + e * z0_), (b - thut * (s1 - s0), y1_, zc + e * z1_), (a + thut * (s1 - s0), y1_, zc + e * z1_)]; q = q if e > 0 else [q[1], q[0], q[3], q[2]]
            t2 = SAYT(t); _qa(m, t2.crop((0, 0, t2.width, h_ - 5)), *[tuple(np.array(p) - (0, .09, 0)) for p in q], (0, n[1], n[2] * e)); _qa(m, t, *q, (0, n[1], n[2] * e))
    for x, s in ((xa, -1), (xb, 1)):                                                       # bề dày mép hồi
        for e in hai: a, b = (x + thut * 0, ye - .06, zc + e * hz), (x - s * thut, ye + RH - .04, zc); thanh(m, a, b, .20, .26, TRET if im is SAY else NAUT)
m = M(at); w, zf, zb, y0 = 5.3, 2.1, -3.2, 1.35; ht = 3.6; yt = y0 + ht; VD = [lat2(gc_(0, c).rotate(90, expand=True), 48, 120) for c in ((134, 106, 88), (120, 94, 82), (146, 116, 94))]
for x in (-5.2, -2.6, 0, 2.6, 5.2):
    for z in (3.3, .4, -3.1): khuc_go(m, (x, 0, z), (x, y0, z), .24, int(x + 9), 7, False)
hop6(m, -w - .4, w + .4, y0 - .2, y0, 3.6, zb - .3, NAUT, NAU); [hop6(m, -w - .4, w + .4, y0, y0 + .03, z + .24, z - .24, NAUS if i % 2 else NAU) for i, z in enumerate(np.arange(2.4, 3.5, .52))]
g = np.random.default_rng(9); [hop6(m, -w + i * .53, -w + i * .53 + .50, y0, yt, zf, zf - .14, VD[int(g.integers(3))]) for i in range(20)]
for e in (-1, 1):
    [hop6(m, *sorted((e * w, e * (w - .14))), y0, yt, zb + (i + 1) * .53 - .03, zb + i * .53, VD[int(g.integers(3))]) for i in range(10)]; tam_giac_(m, lat2(NAUTD, 110, 70), ((e * w, yt, zf + .1), (e * w, yt, zb - .1), (e * w, yt + 2.2, .1)) if e > 0 else ((e * w, yt, zb - .1), (e * w, yt, zf + .1), (e * w, yt + 2.2, .1)), (e, 0, 0))
hop6(m, -w, w, y0, yt, zb + .1, zb, NAUT); cua(m, CV_, 0, y0, zf + .14, 2.0, 3.0); cua(m, CSO, -2.9, y0 + 1.0, zf + .13); hop6(m, -3.75, -2.05, y0 + .86, y0 + 1.0, zf + .34, zf, NAUT, NAU)
for x in (-5.2, -1.6, 1.6, 5.2): khuc_go(m, (x, y0, 3.25), (x, yt + .1, 3.25), .17, int(x + 8), 7)
for a, b in ((-5.2, -1.6), (1.6, 5.2)): khuc_go(m, (a, y0 + .95, 3.25), (b, y0 + .95, 3.25), .10, 1, 6); [khuc_go(m, (x, y0, 3.25), (x, y0 + .95, 3.25), .07, 2, 5) for x in np.linspace(a, b, 6)[1:-1]]
khuc_go(m, (-w - .5, yt + .12, 3.25), (w + .5, yt + .12, 3.25), .18, 3, 7); [hop6(m, -1.15, 1.15, y0 * (i + 1) / 5 - .10, y0 * (i + 1) / 5, 5.05 - i * .34, 4.70 - i * .34, NAUT, NAUS if i % 2 else NAU) for i in range(4)]; [thanh(m, (e * 1.2, -.05, 5.1), (e * 1.2, y0 - .02, 3.62), .14, .24, NAUT) for e in (-1, 1)]
LUOI = cat_(aN('luoi_ca')); LUOI = mau_lai(LUOI, (176, 146, 116), 84.); i0 = len(m.v); h_ = LUOI.height * U * DOC * .86; _w = LUOI.width * U * .43; _qa(m, LUOI, (3.45 - _w, yt - .1 - h_, 3.52), (3.45 + _w, yt - .1 - h_, 3.52), (3.45 + _w, yt - .1, 3.46), (3.45 - _w, yt - .1, 3.46), (0, .3, 1)); vai_rung(m, i0, lambda p: .5 * max(0, min(1, (yt - p[1]) / 2.4)))
for i, x in enumerate((-4.6, -4.0, -3.4)): i0 = len(m.v); ong(m, cong3([(x, yt - .1, 3.4), (x, yt - .5, 3.42), (x + .02, yt - 1.15, 3.42)], 3), [.03, .10, .13, .12, .10, .09, .03, .12, .03, .02][:7], phang((150, 140, 146)), 6); vai_rung(m, i0, lambda p: .3 * max(0, min(1, (yt - p[1]) / 1.2)))      # cá khô treo
MH['nha_san'] = m; m = M(at); mai_ra(m, -w - 1.0, w + 1.0, .1, 4.15, yt + .16, 2.9, SAY); khuc_go(m, (-w - 1.2, yt + 3.12, .1), (w + 1.2, yt + 3.12, .1), .26, 2, 8); [thanh(m, (x, yt + 3.3, .1), (x, yt + 2.5, e * .95), .12, .12, NAUT) for x in (-5, -2.5, 0, 2.5, 5) for e in (-1, 1.1)]; MH['mai_san'] = m

# ======================== nhà đất nện kiểu Thổ ========================
def dat_nen(w, h, seed, mau=(184, 150, 126)):
    g = np.random.default_rng(seed); v, u = np.mgrid[0:h, 0:w]; r = np.kron(g.standard_normal((h // 2 + 1, w // 2 + 1)), np.ones((2, 2)))[:h, :w]; lop = v // 11; k = 1 + g.uniform(-.06, .06, h // 11 + 2)[lop] + .025 * np.round(r) - .10 * (v % 11 == 0) - .16 * np.exp(-(h - v) / 7.); s = nd.gaussian_filter(g.standard_normal((h, w)), 5); k -= .10 * (s / s.std() > 1.3); return YS(np.array(mau, float) * k[..., None])
VOM = aN('cua_vom'); _a = np.array(VOM); _yy, _xx = np.mgrid[0:88, 0:72]; _a[..., 3] = np.where((np.abs(_xx - 35.5) < 26.5) & (_yy < 84) & ((_yy > 40) | ((_xx - 35.5) ** 2 + (_yy - 40.) ** 2 < 26.5 ** 2)), 255, 0); VOM = cat_(Image.fromarray(_a)); VOM = toi(VOM, (1.05, .98, 1.02))
m = M(at); g = np.random.default_rng(10); w, zf, zb, y0, yt, RH = 4.0, 4.2, -4.2, .36, 3.5, 3.0; hop6(m, -w - .35, w + .35, 0, y0, zf + .35, zb - .35, DTB, DTN); hop6(m, -w, w, y0, yt, zf, zb, dat_nen(196, 80, 3), None, dat_nen(204, 80, 4))
for e, z in ((1, zf), (-1, zb)): P_ = ((-w, yt, z), (w, yt, z), (0, yt + RH, z)) if e > 0 else ((w, yt, z), (-w, yt, z), (0, yt + RH, z)); tam_giac_(m, dat_nen(192, 72, 5), P_, (0, 0, e))
dun_khoi(m, VOM, .22, 0, y0, zf + .20, .92); hop6(m, -1.3, 1.3, 0, .2, zf + 1.3, zf + .3, DTB, DTN)
def lo_so(m, x, y, z, r): dia_ = [(x + r * math.sin(a), y + r * math.cos(a), z) for a in np.linspace(0, 2 * math.pi, 13)]; tx = phang((240, 162, 84)); ax, ay = m.at.patch(tx); [_quad_dinh(m, [(x, y, z), dia_[i + 1], dia_[i], (x, y, z)], [(ax + 5, ay + 5)] * 4, [(0, 0, 1)] * 4) for i in range(12)]; [thanh(m, dia_[i], dia_[i + 1], .14, .13, NAUT) for i in range(12)]; [(thanh(m, (x + q * r, y - r * .93, z + .02), (x + q * r, y + r * .93, z + .02), .045, .05, NAUT), thanh(m, (x - r * .93, y + q * r, z + .02), (x + r * .93, y + q * r, z + .02), .045, .05, NAUT)) for q in (-.32, .32)]
lo_so(m, 0, yt + 1.15, zf + .03, .40); lo_so(m, -2.75, y0 + 1.75, zf + .03, .44); lo_so(m, 2.75, y0 + 1.75, zf + .03, .44)
i0 = len(m.v); lo_so(m, 0, y0 + 1.75, 0, .5); xoay3(m, i0, -w - .03, 0, .4, -90)
for s_ in (.35, .72, 1.0): [khuc_go(m, (e * w * s_, yt + RH * (1 - s_) + .02, zf + .7), (e * w * s_, yt + RH * (1 - s_) + .02, zb - .7), .13, int(s_ * 9), 6, False) for e in (-1, 1)]
MH['nha_dat_'] = m; i_ = len(m.v); m = M(at); mai_ra(m, zb - .95, zf + 1.05, 0, w + .85, yt - .50, RH + .72, SAYD, 5); khuc_go(m, (zb - 1.1, yt + RH + .34, 0), (zf + 1.2, yt + RH + .34, 0), .24, 2, 8, False)
c_, s_ = 0., -1.; m.v = [np.array((p[2], p[1], p[0])) for p in m.v]; m.n = [(n[2], n[1], n[0]) for n in m.n]                      # mái dựng theo x rồi đổi trục: nóc chạy theo z
for i in range(0, len(m.v), 3): m.v[i + 1], m.v[i + 2] = m.v[i + 2], m.v[i + 1]; m.t[i + 1], m.t[i + 2] = m.t[i + 2], m.t[i + 1]; m.n[i + 1], m.n[i + 2] = m.n[i + 2], m.n[i + 1]
MH['mai_dat_'] = m; m = MH['nha_dat_']
for x, z, r_, h_, c in ((4.75, 2.2, .52, 1.0, (156, 112, 78)), (4.8, .9, .40, .74, (128, 92, 74)), (5.6, 1.7, .36, .60, (174, 132, 92))): lu(m, x, 0, z, h_, (phang(c), phang(tuple(min(255, q + 30) for q in c))), False)      # hũ gốm quê
moc('nha san, nha dat')

# ======================== lều vải kiểu Hỏa ========================
def vai_bat(w, h, seed, mau=(212, 184, 150)):
    g = np.random.default_rng(seed); v, u = np.mgrid[0:h, 0:w]; k = 1 + .05 * np.round(np.sin(u / w * 2 * math.pi * 3 + .6 * np.sin(v * .05)) * 2) / 2 + .025 * ((u + v) % 2) - .02 * (v % 2); a = np.array(mau, float) * k[..., None]
    for _ in range(max(1, w * h // 5200)): x, y, p, q = int(g.integers(4, max(5, w - 22))), int(g.integers(4, max(5, h - 20))), int(g.integers(11, 18)), int(g.integers(10, 15)); a[y:y + q, x:x + p] *= np.array(((1.08, 1.0, .92), (.90, .86, .88))[int(g.integers(2))]); r = a[y:y + q, x:x + p]; r[[0, -1], ::3] *= .6; r[::3, [0, -1]] *= .6
    return YS(a.clip(0, 255))
_c = aN('vai_leu').crop((26, 22, 100, 88)); CUL = mau_lai(_c, (206, 178, 146), 124.); _k = lum(np.array(_c).astype(float)); _a = np.array(CUL); _a[_k < 40] = (44, 32, 36, 255); CUL = Image.fromarray(_a)
m = M(at); A_, B_, H1_, ap = 4.5, 4.0, 2.2, 5.9; lo = .35; V0 = [(-A_ - lo, 0, B_ + lo), (A_ + lo, 0, B_ + lo), (A_ + lo, 0, -B_ - lo), (-A_ - lo, 0, -B_ - lo)]; V1 = [(-A_, H1_, B_), (A_, H1_, B_), (A_, H1_, -B_), (-A_, H1_, -B_)]
for i in range(4):
    j = (i + 1) % 4; a, b, c, d = V0[i], V0[j], V1[j], V1[i]; no = [(0, .15, 1), (1, .15, 0), (0, .15, -1), (-1, .15, 0)][i]; L_ = math.dist(a, b) / U; _qa(m, vai_bat(round(L_), 48, i), a, b, c, d, no)
    n_ = 6; tex = vai_bat(round(L_), 96, i + 5); ax, ay = m.at.patch(tex)                   # mái võng: từ mép lên đỉnh cong lõm
    e0 = [np.array(p, float) for p in (V1[i], V1[j])]; e0 = [p * np.array((1.07, 1, 1.07)) + (0, -.12, 0) for p in e0]; P = lambda e, t: np.array((e[0] * (1 - t), e[1] + (ap - e[1]) * (t * .72 + .28 * t * t), e[2] * (1 - t)))
    for q in range(n_):
        t0, t1 = q / n_, (q + 1) / n_; _quad_dinh(m, [P(e0[0], t0), P(e0[1], t0), P(e0[1], t1), P(e0[0], t1)], [(ax + .3 + (tex.width - .6) * (.5 + (s - .5) * (1 - t)), ay + 95.6 - 95 * t) for s, t in ((0, t0), (1, t0), (1, t1), (0, t1))], [(no[0] * .8, .7, no[2] * .8)] * 4)
    for q in range(6): t0, t1 = q / 6, (q + 1) / 6; thanh(m, P(e0[0], t0) + (0, .03, 0), P(e0[0], t1) + (0, .03, 0), .09, .09, DAYT)      # đường may bốn sống
khuc_go(m, (0, ap - .5, 0), (0, ap + .75, 0), .11, 1, 7)
_z = lambda y: B_ + lo * (1 - y / H1_) + .05; w_ = 1.62; _qa(m, CUL, (-.1 - w_, .02, _z(0)), (-.1 + w_, .02, _z(0)), (-.1 + w_, H1_ - .02, _z(H1_)), (-.1 - w_, H1_ - .02, _z(H1_)), (0, .2, 1))
SOC = Image.new('RGBA', (240, 60)); _s = ImageDraw.Draw(SOC); [_s.rectangle([x, 0, x + 11, 59], fill=((178, 92, 74, 255) if (x // 12) % 2 else (226, 204, 172, 255))) for x in range(0, 240, 12)]; DIEM = SOC.crop((0, 0, 240, 9)); mai_vai(m, -2.6, 3.2, B_ - .1, H1_ + .42, B_ + 3.0, 2.25, SOC, .16, 2, DIEM, .9, .16)
for x in (-2.5, .3, 3.1): khuc_go(m, (x, 0, B_ + 2.9), (x, 2.32, B_ + 2.9), .10, int(x + 4), 6)
for x, z in ((-A_ - 1.9, B_ + 1.7), (A_ + 1.9, -B_ - 1.4), (-A_ - 1.9, -B_ - 1.4), (A_ + 2.0, B_ + .6)): e, f_ = np.sign(x), np.sign(z); thanh(m, (e * A_, H1_ - .1, f_ * B_), (x, .12, z), .05, .05, DAY); khuc_go(m, (x, -.1, z), (x + e * .12, .5, z + f_ * .05), .08, 1, 6)
hop6(m, 1.3, 2.7, .36, .50, B_ + 2.0, B_ + 1.2, NAU, NAUS); [hop6(m, x - .06, x + .06, 0, .36, B_ + 1.95, B_ + 1.25, NAUT) for x in (1.42, 2.58)]; lu(m, 1.75, .5, B_ + 1.6, .34, (phang((150, 88, 66)), phang((184, 116, 84))), False); bat(m, 2.3, .5, B_ + 1.65, .8, phang((120, 74, 52))); MH['leu_vai'] = m; moc('leu vai')

# ======================== bếp lửa chung, ghế, chum nước mưa ========================
m = M(at); g = np.random.default_rng(11)
for i in range(14): q = 2 * math.pi * i / 14; tang(m, 1.72 * math.cos(q), 1.5 * math.sin(q), g.uniform(.30, .40), g.uniform(.36, .52), g) if False else vien_gach(m, 1.72 * math.cos(q), 0, 1.5 * math.sin(q), .66, .42, .46, -math.degrees(q) + 90 + g.uniform(-8, 8), 0, g.uniform(-4, 4), g)
tien(m, [(1.5, .03), (0, .06)], THAN_, 18, 90)
for i in range(7): q = i * .9 + .3; khuc_go(m, (1.15 * math.cos(q), .12, 1.0 * math.sin(q)), (.12 * math.cos(q), .56, .10 * math.sin(q)), .15, i, 6, i % 2 == 0)
for e in (-1, 1):                                                                          # hai chạc gỗ gác xà treo nồi
    khuc_go(m, (e * 2.35, 0, .75), (e * 1.85, 3.5, -.08), .13, 1, 7); khuc_go(m, (e * 2.35, 0, -.75), (e * 1.85, 3.5, .08), .13, 2, 7); tien(m, [(.19, 3.12), (.24, 3.16), (.24, 3.36), (.19, 3.4)], DAY, 9, 40, e * 1.91, 0)
khuc_go(m, (-2.6, 3.42, 0), (2.6, 3.42, 0), .13, 3, 7); xich(m, (0, 3.3, 0), (0, 2.42, 0), 0, 6, .8)
tien(m, [(0, .98), (.46, 1.03), (.82, 1.30), (.94, 1.66), (.88, 1.94)], phang((58, 52, 60)), 20, 100); tien(m, [(.88, 1.92), (1.0, 1.97), (1.0, 2.07), (.84, 2.09), (.80, 1.94)], SAT2, 20, 100); tien(m, [(.85, 1.97), (0, 1.97)], phang((226, 208, 172)), 20, 70)
for e in (-1, 1): ong(m, cong3([(e * .92, 2.0, 0), (e * .74, 2.3, 0), (e * .22, 2.44, 0), (0, 2.44, 0)], 3), [.045] * 10, SAT1, 5)
thanh(m, (.26, 1.96, .14), (.98, 2.86, .46), .07, .07, NAUS); MH['bep_lua'] = m
m = M(at); khuc_go(m, (-2.35, .52, 0), (2.35, .52, 0), .40, 1, 9); hop6(m, -2.2, 2.2, .80, .905, .27, -.27, NAUS, NAUS); [hop6(m, x - .16, x + .16, 0, .34, .42, -.42, NAUT) for x in (-1.6, 1.6)]; MH['ghe_go'] = m      # thân cây xẻ phẳng mặt trên
m = M(at)                                                                                  # mái hứng mưa: nước chảy theo mái xuống máng tre, máng rót vào chum
for x in (-2.5, 2.5): khuc_go(m, (x, 0, -1.5), (x, 3.9, -1.5), .16, 1, 7); khuc_go(m, (x, 0, .7), (x, 2.95, .7), .16, 2, 7); thanh(m, (x, 3.9, -1.7), (x, 2.8, 1.0), .16, .18, NAUT)
g = np.random.default_rng(12); [thanh(m, (-2.95 + i * .5, 4.08 + g.uniform(-.03, .03), -1.95), (-2.95 + i * .5, 2.98 + g.uniform(-.03, .03), .98 + g.uniform(-.06, .06)), .47, .10, MVAN[int(g.integers(3))]) for i in range(12)]
for e in (-.11, .11): thanh(m, (-3.1, 2.76, 1.12 + e), (3.0, 2.62, 1.12 + e), .06, .16, TRE)
thanh(m, (-3.1, 2.68, 1.12), (3.0, 2.54, 1.12), .20, .05, TRET); [thanh(m, (x, 2.60, 1.12), (x, 2.2 - .06 * i, 1.16), .13, .13, TRE) for i, x in enumerate((-1.55, 0, 1.55))]
for i, (x, k, c) in enumerate(((-1.55, 1.10, (150, 100, 78)), (0, 1.0, (120, 88, 82)), (1.55, 1.14, (162, 116, 84)))): lu(m, x, 0, 1.12, k, (phang(c), phang(tuple(q + 32 for q in c))))
tien(m, [(.30, 0), (.36, .50), (.40, .56), (.34, .52), (0, .44)], NAU, 12, 60, 2.75, 1.5); tien(m, [(.345, .16), (.355, .24)], SAT1, 12, 60, 2.75, 1.5); MH['chum_mua'] = m

# ======================== bồn kiều mạch, bảng tin, dây phơi, xe kéo ========================
KM = [mau_lai(t, (1, 1, 1), 1) if False else t for t in (aN('kieu_1'), aN('kieu_2'))]
def tong_km(im, cat_day, k):                                                               # bỏ lớp lá dày sát gốc, thân lá về lục trầm, hoa giữ trắng
    im = cat_(im); im = im.crop((0, 0, im.width, im.height - cat_day)); a = np.array(im).astype(float); L = lum(a); tr = (a[..., :3].min(-1) > 150); a[~tr, :3] = a[~tr, :3] * np.array((.80, .74, .80)) * k + np.array((14, 14, 16)); a[tr, :3] = a[tr, :3] * np.array((.99, .96, .98)); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); return cat_(Image.fromarray(a.clip(0, 255).astype(np.uint8)))
KM = [tong_km(t, c, k) for t, c in ((KM[0], 7), (KM[1], 5)) for k in (1., .86)]; KM += [ImageOps.mirror(t) for t in KM]
DATQ, DATH = phang((112, 74, 54)), phang((128, 118, 130))
def bon(k, dat, seed):
    g = np.random.default_rng(seed); m = M(at); w, d, h = 3.6, 1.15, .80
    for e in (-1, 1): [hop6(m, -w, w, .06 + i * .37, .40 + i * .37, e * d + .09, e * d - .09, NAU if (i + e) % 2 else NAUS, NAUS) for i in range(2)]; [hop6(m, e * w - .09, e * w + .09, .06 + i * .37, .40 + i * .37, d, -d, NAU, NAUS) for i in range(2)]
    [hop6(m, x - .13, x + .13, 0, h + .14, z + .13, z - .13, NAUTD) for x in (-w, 0, w) for z in (-d, d) if x or z > 0]; nx, nz = 24, 7; xs, zs = np.linspace(-w + .08, w - .08, nx + 1), np.linspace(d - .08, -d + .08, nz + 1); P = np.array([[(x, h - .12 + g.uniform(-.03, .05), z) for x in xs] for z in zs]); uv = np.array([[(4 + 118 * i / nx, 60 - 50 * j / nz) for i in range(nx + 1)] for j in range(nz + 1)]); luoi(m, P, dat, uv)
    if k == 'bon_hoa':
        for j, z in enumerate((-.78, -.28, .26, .78)):
            for i in range(11): x = -3.2 + i * .64 + (.3 if j % 2 else 0) + g.uniform(-.1, .1); im = KM[int(g.integers(8))]; s = g.uniform(.44, .58); w_, h_ = im.width * U * s / 2, im.height * U * DOC * s; i0 = len(m.v); q = lambda e, y, dz: (x + e * w_, h - .10 + y, z + dz); _qa(m, im, q(-1, 0, 0), q(1, 0, 0), q(1, h_, -.16 * h_), q(-1, h_, -.16 * h_), (0, .8, .6)); vai_rung(m, i0, lambda p: .5 * max(0, min(1, (p[1] - h) / 1.1)), 0)
    else:
        for _ in range(9): x, z = g.uniform(-3.2, 3.2), g.uniform(-.8, .8); thanh(m, (x, h - .12, z), (x + g.uniform(-.10, .10), h + g.uniform(.10, .26), z), .035, .035, phang((150, 128, 96)))      # mầm khô
        for i in range(4): thanh(m, (-2.9 + i * 1.9, h - .06, .85), (-2.6 + i * 1.9, h - .04, -.85), .03, .03, phang((86, 78, 92)))      # vết nứt
        khuc_go(m, (3.0, h - .1, -.7), (3.15, h + .75, -.75), .05, 1, 5); hop6(m, 2.7, 3.5, h + .42, h + .74, -.66, -.72, NAUS)      # thẻ gỗ cắm cuối bồn
    MH[k] = m
bon('bon_hoa', DATQ, 13); bon('bon_trong', DATH, 14)
def giay(ve, seed):                                                                        # tờ giấy ngà, vẽ mực nâu một mái nhà quê: không có chữ
    g = np.random.default_rng(seed); t = Image.new('RGBA', (18, 22), (228 + int(g.integers(-8, 9)), 214, 184, 255)); d = ImageDraw.Draw(t); c, e = (96, 62, 50, 255), (166, 84, 62, 255); d.rectangle([0, 0, 17, 21], outline=(196, 178, 148, 255))
    if ve == 0: d.polygon([(3, 10), (9, 4), (15, 10)], outline=c); d.rectangle([5, 10, 13, 16], outline=c); d.rectangle([11, 3, 12, 6], fill=c)
    if ve == 1: d.pieslice([3, 4, 15, 18], 180, 360, outline=c); d.rectangle([5, 11, 13, 16], outline=c); d.line([9, 1, 9, 4], fill=(92, 120, 74, 255))
    if ve == 2: d.polygon([(3, 9), (15, 9), (12, 5), (6, 5)], outline=c); d.rectangle([5, 9, 13, 13], outline=c); [d.line([x, 13, x, 16], fill=c) for x in (5, 9, 13)]; d.line([3, 18, 15, 18], fill=(84, 112, 150, 255))
    if ve == 3: d.polygon([(2, 16), (9, 4), (16, 16)], outline=e); d.line([9, 4, 9, 16], fill=e); d.ellipse([12, 2, 15, 5], outline=e)
    if ve == 4: d.rectangle([4, 8, 14, 16], outline=c); d.pieslice([7, 9, 11, 17], 180, 360, fill=c); d.line([2, 8, 16, 8], fill=c)
    return t
m = M(at)
for e in (-1, 1): khuc_go(m, (e * 2.5, 0, 0), (e * 2.5, 3.8, 0), .17, 1 + e, 7)
[hop6(m, -2.4, 2.4, 1.2 + i * .42, 1.2 + i * .42 + .40, .08, -.08, NAU if i % 2 else NAUS) for i in range(5)]; hop6(m, -2.5, 2.5, 3.28, 3.42, .14, -.14, NAUT, NAU); hop6(m, -2.5, 2.5, 1.06, 1.2, .14, -.14, NAUT, NAU); g = np.random.default_rng(15)
for i, (x, y, v_) in enumerate(((-1.85, 2.24, 0), (-.95, 2.36, 1), (-.02, 2.18, 2), (.95, 2.34, 3), (1.82, 2.20, 4), (-1.35, 1.34, 3), (.45, 1.30, 0), (1.5, 1.36, 2))): t = giay(v_, i); w_, h_ = 18 * U * .5, 22 * U * DOC; i0 = len(m.v); _qa(m, t, (-w_, 0, .12), (w_, 0, .12), (w_, h_, .10), (-w_, h_, .10), (0, .2, 1)); xoay3(m, i0, x, y, 0, 0, 0, g.uniform(-6, 6)); vai_rung(m, i0, lambda p: .10 * max(0, min(1, (y + h_ - p[1]) / h_)))
for e in (-1, 1): [thanh(m, (-2.95 + i * .54, 4.34, e * -.02), (-2.95 + i * .54, 3.76, e * .92), .50, .09, MVAN[(i + e) % 3]) for i in range(12)]
khuc_go(m, (-3.2, 4.42, 0), (3.2, 4.42, 0), .11, 1, 6); MH['bang_tin'] = m
def ao(loai, mau, w=34, h=34):
    t = Image.new('RGBA', (w, h)); d = ImageDraw.Draw(t); c = tuple(mau) + (255,); b = tuple(int(q * .74) for q in mau) + (255,); s = tuple(min(255, int(q * 1.12)) for q in mau) + (255,)
    if loai == 'ao': d.polygon([(8, 0), (26, 0), (33, 12), (28, 15), (25, 10), (25, 33), (9, 33), (9, 10), (6, 15), (1, 12)], fill=c, outline=b); d.line([17, 1, 13, 14], fill=b); d.line([13, 14, 13, 32], fill=b); d.line([20, 6, 20, 31], fill=s)
    if loai == 'quan': d.polygon([(8, 0), (26, 0), (28, 33), (19, 33), (17, 13), (15, 33), (6, 33)], fill=c, outline=b); d.line([11, 4, 10, 31], fill=s)
    if loai == 'chan': d.rectangle([0, 0, 33, 33], fill=c, outline=b); [d.line([x, 1, x + 1, 32], fill=q) for x, q in ((7, s), (14, b), (22, s), (28, b))]; d.rectangle([19, 18, 27, 26], fill=tuple(int(q * .9) for q in mau) + (255,), outline=b)
    return t
m = M(at); PH = 4.3
for e in (-1, 1): khuc_go(m, (e * PH, 0, 0), (e * PH, 3.3, 0), .13, 1, 7); khuc_go(m, (e * PH, 3.1, -.55), (e * PH, 3.1, .55), .08, 2, 6); thanh(m, (e * (PH + 1.1), 0, 0), (e * PH, 2.6, 0), .09, .09, NAUT)
D_ = [(x, 3.1 - .32 * (1 - (x / PH) ** 2), .0) for x in np.linspace(-PH, PH, 13)]; [thanh(m, a, b, .05, .05, DAY) for a, b in zip(D_, D_[1:])]
for i, (x, lo_, c) in enumerate(((-2.9, 'chan', (214, 200, 184)), (-1.0, 'ao', (128, 126, 158)), (.75, 'quan', (150, 116, 96)), (2.35, 'ao', (206, 190, 170)), (3.45, 'chan', (170, 104, 88)))): t = ao(lo_, c); s = .62 if x > 3 else .92; w_ = 34 * U * s / 2; h_ = 34 * U * DOC * s; y = 3.1 - .32 * (1 - (x / PH) ** 2) + .03; i0 = len(m.v); _qa(m, t, (x - w_, y - h_, .04), (x + w_, y - h_, .04), (x + w_, y, .02), (x - w_, y, .02), (0, .2, 1)); _qa(m, ImageOps.mirror(t), (x + w_, y - h_, -.04), (x - w_, y - h_, -.04), (x - w_, y, -.02), (x + w_, y, -.02), (0, .2, -1)); vai_rung(m, i0, lambda p: .7 * max(0, min(1, (y - p[1]) / 1.6)))
MH['day_phoi'] = m
def banh_xe(m, x, y, z, r):                                                                 # bánh gỗ dựng đứng, trục theo z
    P = [(x + r * math.cos(a), y + r * math.sin(a), z) for a in np.linspace(0, 2 * math.pi, 15)]; [thanh(m, a, b, .16, .17, NAUT) for a, b in zip(P, P[1:])]; [thanh(m, (x, y, z), (x + r * math.cos(a), y + r * math.sin(a), z), .09, .10, NAU) for a in np.linspace(0, 2 * math.pi, 9)[:-1]]; hop6(m, x - .17, x + .17, y - .17, y + .17, z + .14, z - .14, NAUS)
m = M(at); [banh_xe(m, 0, .82, e * 1.02, .80) for e in (-1, 1)]; hop6(m, -1.5, 1.6, .92, 1.06, .82, -.82, NAU, NAUS); [hop6(m, -1.5, 1.6, 1.06 + i * .3, 1.33 + i * .3, e * .82 + .05, e * .82 - .05, NAUS if i else NAU) for e in (-1, 1) for i in range(2)]; [hop6(m, 1.52, 1.62, 1.06 + i * .3, 1.33 + i * .3, .8, -.8, NAU) for i in range(2)]; [thanh(m, (-1.3, .98, e * .62), (-3.6, .30, e * .62), .13, .13, NAUT) for e in (-1, 1)]; thanh(m, (-3.4, .36, -.7), (-3.4, .36, .7), .10, .10, NAUS)
for i, (x, z, s) in enumerate(((.75, .3, .95), (.9, -.35, .85), (.1, -.1, .8))): i0 = len(m.v); tien(m, [(0, 0), (.40 * s, .05), (.50 * s, .30), (.42 * s, .62), (.14 * s, .74), (.22 * s, .92), (0, .90)], phang(((176, 150, 116), (150, 126, 104), (190, 166, 130))[i]), 12, 60); xoay3(m, i0, x, 1.06, z, 0, 12 * (i - 1), 8 * (1 - i))      # bao đất chở về
MH['xe_keo'] = m
m = M(at); g = np.random.default_rng(16)                                                   # chậu lửa ba chân
for q in (90, 210, 330): c, s = math.cos(math.radians(q)), math.sin(math.radians(q)); thanh(m, (c * .78, 0, -s * .70), (c * .34, 1.35, -s * .30), .14, .14, SAT1); hop6(m, c * .78 - .14, c * .78 + .14, 0, .1, -s * .7 + .14, -s * .7 - .14, SAT1)
tien(m, [(.20, 1.12), (.58, 1.24), (.80, 1.56), (.86, 1.60), (.86, 1.72), (.74, 1.72), (.70, 1.58), (0, 1.54)], SAT2, 16, 90); tien(m, [(.42, .62), (.46, .66), (.46, .74), (.42, .78)], SAT1, 12, 40); [khuc_go(m, (.52 * math.cos(q), 1.62, .5 * math.sin(q)), (-.2 * math.cos(q), 1.98, -.2 * math.sin(q)), .11, i, 6, False) for i, q in enumerate((.3, 1.6, 2.8, 4.1, 5.2))]; MH['chau_lua_'] = m; moc('do trong trai')

# ======================== cây chết ngoài rào, cỏ, gò tro ========================
cay_chet('cay_so', 1.0); cay_chet('cay_so_n', .84, True)
def cay_xa(k, lat):                                                                         # cây rừng phía sau rào: hai lớp phẳng, nhẹ máy
    im = toi(ImageOps.mirror(CAYSO) if lat else CAYSO, (.80, .78, .85)); m = M(at); w_, h_ = im.width * U / 2, im.height * U * DOC; _qa(m, im, (-w_, -.22, .2), (w_, -.22, .2), (w_, h_ - .22, .2), (-w_, h_ - .22, .2), (0, .3, 1)); s = toi(ImageOps.mirror(im).crop((0, 0, im.width, round(im.height * .70))), (.80, .78, .86)); w_ *= .74; y = im.height * .30 * U * DOC; _qa(m, s, (-w_, y, -.8), (w_, y, -.8), (w_, y + h_ * .52, -.8), (-w_, y + h_ * .52, -.8), (0, .3, 1)); vai_rung(m, 0, lambda p: .10 * max(0, min(1, (p[1] - 2.2) / 4)), 0); MH[k] = m
cay_xa('cay_xa', False); cay_xa('cay_xa_n', True)
def chep(m, k, x, z, s=1., q=0.):                                                          # chép cả hình k vào lưới m, giữ độ rung
    n = MH[k]; c, t = math.cos(math.radians(q)), math.sin(math.radians(q)); m.c = getattr(m, 'c', None) or []; m.c += [(0, 0)] * (len(m.v) - len(m.c)); nc = list(getattr(n, 'c', None) or []); nc += [(0, 0)] * (len(n.v) - len(nc)); m.v += [np.array((p[0] * c + p[2] * t, p[1], -p[0] * t + p[2] * c)) * s + np.array((x, 0, z)) for p in n.v]; m.n += [(a * c + b_ * t, h, -a * t + b_ * c) for a, h, b_ in n.n]; m.t += n.t; m.c += nc
g = np.random.default_rng(17); m = M(at)
for j, (z, b) in enumerate(((-33.8, 7.0), (-38.4, 6.4), (-43.2, 5.8), (-48., 5.6))):
    for x in np.arange(-62 + j * 2.1, 63, b): x_ = x + g.uniform(-1.6, 1.6); (abs(x_) < 6.2 + .6 * j) or chep(m, ('cay_so', 'cay_so_n')[int(g.random() < .5)] if j == 0 and abs(x_) < 13 else ('cay_xa', 'cay_xa_n')[int(g.random() < .5)], x_, z + g.uniform(-1.3, 1.3), g.uniform(.80, 1.2) * (1 + .06 * j), g.uniform(-14, 14))
MH['rung'] = m; co_bui('co_kho', COK[0], 10, 4, 1.0); co_bui('co_kho_n', COK[1], 8, 3, .9); co_bui('co_lau', LAU, 10, 4, .62); co_bui('co_lau_n', ImageOps.mirror(LAU), 10, 4, .46)
TROX = phang((150, 144, 152)); TROX = lat2(TROX, 255, 128); m = M(at)
for x, z, r, h in ((50.5, -15, 4.6, 2.3), (55, -10.6, 3.6, 1.5), (57.5, -21, 6.5, 3.6), (51, 13.4, 4.2, 1.9), (57, 17.5, 5.4, 2.6), (62, 9.8, 4.4, 1.7), (48.6, -27, 4.0, 1.8)): i0 = len(m.v); tien(m, [(r, -.05), (r * .84, h * .16), (r * .56, h * .52), (r * .28, h * .86), (r * .10, h * .98), (0, h)], TROX, 26, 250, x, z); m.v[i0:] = [np.array((p[0], p[1], z + (p[2] - z) * .8)) for p in m.v[i0:]]
MH['go_tro'] = m; moc('cay, co')
