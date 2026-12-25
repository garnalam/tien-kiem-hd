# Phần đồ của tools/hac_huyet_hoa.py (chạy từ tệp đó): ba nhà, cột xích, cờ trăng khuyết, bếp cháo, bàn thuốc, chum nước mưa, biển hoa, cây, cỏ.
gc_ = lambda k, c, **kw: mau_lai(VAN_S, c, 112.); NAU, NAUT, NAUS = gc_(0, (104, 78, 80)), gc_(0, (74, 56, 66)), gc_(0, (130, 100, 98)); NAUD, NAUTD = NAU.rotate(90, expand=True), NAUT.rotate(90, expand=True)
SAT1, SAT2 = phang((66, 62, 78)), phang((104, 100, 118)); BAC, BACT = phang((206, 214, 232)), phang((150, 156, 182)); DAY, DAYT = phang((222, 216, 206)), phang((176, 168, 168)); TRE, TRET = phang((150, 124, 92)), phang((112, 90, 72)); TOI_ = phang((24, 19, 32)); NUOC = phang((70, 84, 120))
CN, CS1 = [toi(aN(k).crop((0, 8, 72, 88)), t) for k, t in (('cua_nha', (.98, .92, 1.0)), ('cua_so', (1.02, .98, 1.10)))]; DB = cat_(aN('den_bac'))
_a = np.array(CS1); _a[:12] = np.array(CN)[:12]; CS1 = Image.fromarray(_a)                 # hàng trên ô cửa sổ là đuôi ngói: lấy xà ngang của ô cửa đi

# ======================== nhà ván một tầng ========================
def day_that(m, x, y, z, n, g):                                                            # dây thắt nút: mỗi ngày một nút
    i0 = len(m.v); h = n * .20 + .16; hop6(m, x - .025, x + .025, y - h, y, z + .025, z - .025, DAYT)
    for i in range(n): b = .075 + .012 * (i % 3); q = y - .14 - i * .20; hop6(m, x - b, x + b, q - .06, q + .06, z + b, z - b, DAY)
    hop6(m, x - .06, x + .06, y - h - .22, y - h + .02, z + .04, z - .04, DAYT); vai_rung(m, i0, lambda p: .55 * max(0, min(1, (y - p[1]) / h)))
def nha_van(k, n, gian, seed, RH=3.1):
    g = np.random.default_rng(seed); w = n * RONG / 2; m = M(at); zf, zb, zh, y = 1.9, -3.2, 3.35, .46; ht = 80 * U * DOC; yt = y + ht
    hop6(m, -w - .55, w + .55, 0, y, zh + .15, zb - .3, DTB, DTN); hop6(m, -w - .62, w + .62, y - .12, y + .02, zh + .24, zh - .1, DTN, DTN); hop6(m, -w - .3, w + .3, y, y + .03, zh - .1, zf, NAUT, NAU)
    for i in range(n):
        x0 = -w + i * RONG; im = CN if gian[i] else CS1; a = x0 + (RONG - 3) / 2; _qa(m, im, (a, y, zf), (a + 3, y, zf), (a + 3, yt, zf), (a, yt, zf), (0, 0, 1))
    for i in range(n + 1): x = -w + i * RONG; hop6(m, x - .29, x + .29, y, yt, zf + .10, zf - .1, NAUD)
    hop6(m, -w - .3, w + .3, yt - .04, yt + .42, zf + .16, zf - .2, NAUT, NAU)
    for e in (-1, 1):                                                                      # hồi nhà
        x = e * (w + .22); P_ = lambda a, b: [(x, y, a), (x, y, b), (x, yt + .4, b), (x, yt + .4, a)]; _qa(m, lat2(NAUD, (zf - zb) / U, (ht + .4) * .839 / U), *(P_(zf, zb) if e > 0 else P_(zb, zf)), (e, 0, 0)); [hop6(m, *sorted((x - e * .1, x + e * .08)), q, q + .2, zf, zb, NAUT) for q in (.6, 2.4, yt)]; hop6(m, x - .16, x + .16, y, yt + .4, zb + .2, zb - .1, NAUTD)
    hop6(m, -w, w, y, yt + .3, zb + .1, zb - .05, NAUT)
    for i in range(n + 1):                                                                 # cột hiên, đấu, xà nối
        if i in (0, n) or n > 3 or True:
            x = -w + i * RONG; cot_go(m, x, zh - .28, y, yt + .1, NAUD, DTB, .17); hop6(m, x - .13, x + .13, yt - .30, yt - .06, zh - .2, zf, NAUT); hop6(m, x - .42, x + .42, yt - .16, yt + .04, zh - .12, zh - .44, NAU)
    hop6(m, -w - .35, w + .35, yt + .02, yt + .40, zh - .12, zh - .44, NAU, NAUS); hop6(m, -w - .5, w + .5, yt + .36, yt + .44, zh + .5, zb - .6, NAUT)
    for x in np.arange(-w - .2, w + .3, .62): hop6(m, x - .07, x + .07, yt + .24, yt + .38, zh + .34, zh - .2, NAUTD)
    xd = RONG / 2 + (RONG if n > 3 else 0)
    for e in (-1, 1): DEN_.append((k, e * (xd + .62), yt - 1.0, zh + .12)); den_treo(m, e * (xd + .62), yt + .02, zh + .12, .50, .10, .10, DB)      # đèn bạc
    c0 = [RONG / 2 + .72, RONG / 2 + 1.12, RONG / 2 + 1.52] + ([RONG * 1.5 + 1.25 + .4 * i for i in range(3)] if n > 3 else [])
    for e in (-1, 1):
        for x in c0: day_that(m, e * (x + (.55 if n == 3 else 0)), yt - .02, zh - .30, int(g.integers(4, 13)), g)
    i0 = len(m.v); thang(m, RONG - .3, y, .75, 0, zh + .86); MH['nha_' + k] = m
    m = M(at); mai_lon(m, -w - 1.55, w + 1.55, .1, 4.25, yt + .52, RH, (2.7, 2.7), .85, kt=1.2); MH['mai_' + k] = m
CDEN = (37.6, 4.9); DEN_ = []; nha_van('chung', 5, (0, 1, 1, 1, 0), 3, 3.7); nha_van('thuoc', 3, (0, 1, 0), 4); nha_van('nghi', 3, (0, 1, 0), 5); moc('nha')

# ======================== cột xích trên gò ========================
def xich(m, A, B, vong, n, co=1.):                                                         # dây xích võng từ A tới B, mắt đan xen ngang dọc
    A, B = np.array(A, float), np.array(B, float); t = np.linspace(0, 1, n + 1); Q = A + (B - A) * t[:, None]; Q[:, 1] -= vong * 4 * t * (1 - t); Q[:, 1] = np.maximum(Q[:, 1], .06)
    for i in range(n): d = (Q[i + 1] - Q[i]) * .16; thanh(m, Q[i] - d, Q[i + 1] + d, *((.15 * co, .055 * co) if i % 2 else (.055 * co, .15 * co)), SAT2 if i % 2 else SAT1)
CHIEU = np.zeros((26, 46, 3)); _q = np.random.default_rng(2); CHIEU[:] = (176, 156, 128); CHIEU *= (1 + .07 * ((np.arange(26)[:, None] % 3) == 0) - .10 * ((np.arange(46)[None] % 6) == 0) + .04 * _q.standard_normal((26, 46)))[..., None]; CHIEU[:2] = CHIEU[-2:] = (112, 78, 92); CHIEU = YS(CHIEU)
def lu(m, x, y, z, k=1., mau=None, nuoc=True):                                             # chum gốm mở miệng, có nước
    a, b = mau or (phang((104, 84, 92)), phang((138, 114, 118))); tien(m, [(r * k, y + h * k) for r, h in ((.34, 0), (.50, .22), (.58, .52), (.54, .80), (.42, .98))], a, 16, 60, x, z); tien(m, [(r * k, y + h * k) for r, h in ((.42, .97), (.50, 1.0), (.50, 1.08), (.40, 1.09), (.38, .98))], b, 16, 60, x, z); tien(m, [(.40 * k, y + 1.0 * k), (0, y + 1.0 * k)], NUOC if nuoc else TOI_, 16, 40, x, z)
def cot_xich(k, dai_, co, seed):
    g = np.random.default_rng(seed); m = M(at); hop6(m, -.78, .78, 0, .24, .78, -.78, DTT, DTB); hop6(m, -.60, .60, .24, .46, .60, -.60, DTB, DTN)
    hop6(m, -.36, .36, .46, 3.0, .36, -.36, DTN, DTN, DTB); [hop6(m, -.41, .41, q, q + .14, .41, -.41, SAT1, SAT2) for q in (1.02, 2.06)]; hop6(m, -.52, .52, 2.96, 3.14, .52, -.52, DTB, DTN); hop6(m, -.66, .66, 3.14, 3.26, .66, -.66, NAUT, NAU)
    for i in range(int(g.integers(4, 8))): q = 1.25 + g.uniform(0, .7); z = g.uniform(-.26, .26); hop6(m, .355, .372, q, q + .05, z + .12, z - .12, DTT)      # vết xích cọ mòn mặt đá
    i0 = len(m.v); mai_lon(m, -2.9, 2.9, 0, 2.6, 0, 2.0, (2.0, 2.0), .62, kt=3.0, sung=False); s = .36; m.v[i0:] = [np.asarray(p) * s + np.array((0, 3.34, 0)) for p in m.v[i0:]]; tien(m, [(.10, 3.98), (.17, 4.10), (.14, 4.26), (0, 4.44)], DTN, 10, 40)
    hop6(m, .36, .50, 1.64, 1.88, .10, -.10, SAT1, SAT2)
    for e in (-1, 1): xich(m, (.50, 1.72, e * .06), (1.25 + dai_ * .2, .30, e * .34), .34, 13, co); xich(m, (1.25 + dai_ * .2, .30, e * .34), (1.25 + dai_, .30, e * (.30 + .1 * dai_)), .0, round(4 + 5 * dai_), co); x, z = 1.32 + dai_, e * (.30 + .1 * dai_); tien(m, [(.12, .27), (.17, .28), (.17, .36), (.12, .37)], SAT2, 10, 40, x, z)
    hop6(m, 1.0, 2.95, .04, .20, .66, -.66, NAUT, NAU); [hop6(m, x - .08, x + .08, 0, .10, .6, -.6, NAUT) for x in (1.15, 2.8)]; _qa(m, CHIEU, (1.04, .235, .56), (2.91, .235, .56), (2.91, .235, -.56), (1.04, .235, -.56), (0, 1, 0)); hop6(m, 1.04, 2.91, .20, .23, .56, -.56, TRET)      # sạp thấp có chiếu cói
    lu(m, .35, 0, 1.12, .62); lu(m, .95, 0, 1.18, .26, (BACT, BAC)); MH[k] = m
cot_xich('cot_xich', .75, .92, 1); cot_xich('cot_xich2', .45, .92, 2); cot_xich('cot_xich_lon', 1.25, 1.35, 3); moc('cot xich')

# ======================== cờ, bếp cháo, bàn thuốc, chum nước mưa ========================
def co_trang(w=62, h=112, seed=6):                                                         # vải tím than viền bạc, trăng khuyết bạc
    g = np.random.default_rng(seed); v, u = np.mgrid[0:h, 0:w]; k = 1 + .08 * np.round(np.sin(u / w * 4.2 * math.pi + v * .03) * 2) / 2 + .03 * np.kron(g.standard_normal((h // 2, w // 2)), np.ones((2, 2))); d = np.minimum(np.minimum(u, w - 1 - u), np.minimum(v, h - 1 - v)); a = np.array((60., 54, 98)) * k[..., None]; s = (d >= 2) & (d < 4); a[s] = (np.array((168., 172, 200)) * k[..., None])[s]; a[d < 1] *= .7
    cx, cy = w / 2 - .5, 44; t = (np.hypot(u - cx, v - cy) < 19) & (np.hypot(u - cx - 8.5, v - cy + 4.5) > 16.5); a[t] = (np.array((214., 220, 240)) * k[..., None])[t]; t2 = nd.binary_dilation(t) & ~t; a[t2] *= .7
    for y in (80, 88, 96): r = (np.abs(v - y) < 2) & (np.abs(u - cx) < 2.5); a[r] = (190, 194, 216)                     # ba nút bạc dưới trăng
    return Image.fromarray(np.dstack([a.clip(0, 255), np.full((h, w), 255.)]).astype(np.uint8))
m = M(at); h = 5.7; hop6(m, -.62, .62, 0, .32, .62, -.62, DTT, DTB); hop6(m, -.42, .42, .32, .84, .42, -.42, DTB, DTN); hop6(m, -.10, .10, .84, h, .10, -.10, NAUTD); hop6(m, -1.15, 1.15, h - .42, h - .26, .26, .10, NAU); tien(m, [(.05, h), (.15, h + .14), (.05, h + .3), (0, h + .7)], BAC, 8, 40); [hop6(m, e * 1.15 - .07, e * 1.15 + .07, h - .5, h - .18, .32, .04, BACT) for e in (-1, 1)]
co_vai(m, 0, h - .42, .19, .74, .30, True, 7, co_trang()); MH['co_trang'] = m
m = M(at)                                                                                  # bếp cháo: ba chân sắt treo nồi trên vòng đá
for i in range(9): q = 2 * math.pi * i / 9; vien_gach(m, .86 * math.cos(q), 0, .74 * math.sin(q), .42, .30, .34, -math.degrees(q) + 90, 0, 0, np.random.default_rng(i))
for i in range(5): q = i * 1.26; thanh(m, (.62 * math.cos(q), .10, .5 * math.sin(q)), (.08 * math.cos(q), .30, .08 * math.sin(q)), .15, .15, gc_(0, (70, 50, 52)))
for q in (90, 210, 330): c, s = math.cos(math.radians(q)), math.sin(math.radians(q)); thanh(m, (c * 1.12, 0, -s * .92), (c * .06, 2.75, -s * .06), .11, .11, SAT1)
tien(m, [(.10, 2.62), (.16, 2.68), (.16, 2.84), (0, 2.90)], SAT2, 8, 40); xich(m, (0, 2.6, 0), (0, 1.75, 0), 0, 6, .7)
tien(m, [(0, .62), (.34, .66), (.60, .86), (.70, 1.12), (.66, 1.34)], phang((58, 52, 64)), 18, 80); tien(m, [(.66, 1.32), (.76, 1.36), (.76, 1.44), (.62, 1.45), (.60, 1.34)], SAT2, 18, 80); tien(m, [(.63, 1.36), (0, 1.36)], phang((222, 208, 184)), 18, 60)      # cháo trắng
for e in (-1, 1): ong(m, cong3([(e * .70, 1.38, 0), (e * .56, 1.66, 0), (e * .18, 1.80, 0), (0, 1.80, 0)], 3), [.035] * 10, SAT1, 5)
thanh(m, (.18, 1.36, .1), (.72, 2.06, .34), .06, .06, NAUS); MH['bep_chao'] = m
m = M(at); hop6(m, -.95, .95, .40, .56, .30, -.30, NAU, NAUS); [hop6(m, x - .10, x + .10, 0, .42, .24, -.24, NAUT) for x in (-.72, .72)]; MH['ghe'] = m
def bat(m, x, y, z, k=1., trong=None): tien(m, [(.10 * k, y), (.20 * k, y + .08 * k), (.25 * k, y + .20 * k)], BACT, 12, 30, x, z); tien(m, [(.24 * k, y + .17 * k), (0, y + .17 * k)], trong or phang((222, 208, 184)), 12, 30, x, z)
m = M(at); BT = cat_(aN('bo_thuoc')); BT = toi(BT, (.94, .92, 1.0)); hop6(m, -2.1, 2.1, .96, 1.12, .70, -.70, NAU, NAUS); hop6(m, -1.95, 1.95, .78, .96, .58, -.58, NAUT); [hop6(m, x - .11, x + .11, 0, .96, z + .11, z - .11, NAUTD) for x in (-1.85, 1.85) for z in (-.5, .5)]; hop6(m, -1.85, 1.85, .28, .38, .46, -.46, NAUT, NAU)
for e in (-1, 1): hop6(m, e * 2.35 - .09, e * 2.35 + .09, 0, 3.75, -1.0, -1.18, NAUTD); thanh(m, (e * 2.35, .1, -.5), (e * 2.35, 1.5, -1.09), .09, .09, NAUT)
thanh(m, (-2.6, 3.62, -1.09), (2.6, 3.62, -1.09), .11, .11, TRE); i0 = len(m.v); dun_khoi(m, BT, .10, 0, 3.72 - BT.height * U * DOC * .95, -.95, .95); vai_rung(m, i0, lambda p: .28 * max(0, min(1, (3.45 - p[1]) / 2)))      # giá phơi thuốc
tien(m, [(.16, 1.12), (.18, 1.18), (.30, 1.44), (.34, 1.52), (.26, 1.52), (.20, 1.36), (0, 1.34)], DTN, 14, 40, -1.5, .1); thanh(m, (-1.46, 1.36, .1), (-1.2, 1.92, .02), .10, .10, NAUS)      # cối giã
hop6(m, -.95, .15, 1.12, 1.20, .42, -.42, TRE, TRET); g = np.random.default_rng(12)
for _ in range(26): x, z = g.uniform(-.88, .08), g.uniform(-.36, .36); hop6(m, x - .06, x + .06, 1.20, 1.25, z + .035, z - .035, phang(((122, 132, 108), (164, 150, 118), (96, 104, 96))[int(g.integers(3))]))      # nia lá khô
for x, z, k, c in ((.55, -.25, .42, (92, 76, 92)), (.98, -.28, .34, (124, 104, 104)), (1.36, -.2, .46, (84, 84, 112))): lu(m, x, 1.12, z, k, (phang(c), phang(tuple(min(255, q + 34) for q in c))), False)
for x in (.55, 1.0, 1.45): bat(m, x, 1.12, .34, .8, phang((92, 66, 60)))
MH['ban_thuoc'] = m; moc('co, bep, ban')
m = M(at); lu(m, 0, 0, 0, 1.18); hop6(m, -.75, .75, 0, .02, .6, -.6, DTT); MH['chum'] = m; m = M(at); lu(m, 0, 0, 0, 1.0, (phang((86, 80, 104)), phang((122, 116, 140)))); hop6(m, -.02, .62, 1.10, 1.15, .06, -.06, NAUS); tien(m, [(.12, 1.06), (.19, 1.12), (.19, 1.24)], NAU, 10, 30, -.08, 0); MH['chum2'] = m      # chum có gáo
m = M(at); a, b = (-1.1, 4.86, -1.05), (0., 1.95, -.12); [thanh(m, *q) for q in (((-6.0, 4.98, -1.0), (-.9, 4.84, -1.0), .17, .16, TRE), (a, b, .16, .16, TRE), ((.0, 1.95, -.12), (0, 1.60, 0), .14, .14, TRET))]; [thanh(m, (x, 4.98, -1.0), (x, 5.18, -1.5), .08, .08, TRET) for x in (-5.4, -3.6, -1.6)]; [tien(m, [(.10, q), (.115, q + .02), (.10, q + .05)], TRET, 8, 30, a[0] + (b[0] - a[0]) * t, a[2] + (b[2] - a[2]) * t) for q, t in ((3.9, .33), (2.9, .67))]; MH['mang_tre'] = m      # máng tre hứng nước mái

# ======================== biển hoa ========================
def tong_hoa(im, do, than):                                                                # hoa về đỏ thắm hơi ngả tím, thân về lục xám tối
    a = np.array(im).astype(float); L = lum(a); r = (a[..., 0] > a[..., 1] * 1.35); th = ~r & (a[..., 3] > 0); a[r, :3] *= do; a[th, :3] = (np.array(than) * (L[th] / 80.).clip(.35, 1.5)[:, None]); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); return Image.fromarray(a.clip(0, 255).astype(np.uint8))
at4 = Atlas(1024); HO = []
for k, o in (('hoa_1', (7, 2, 103, 80)), ('hoa_2', (10, 2, 103, 71)), ('hoa_3', (9, 2, 65, 62))):
    for do, than in (((.92, .86, 1.25), (62, 68, 62)), ((.76, .74, 1.12), (50, 54, 56))): im = tong_hoa(aN(k).crop(o), do, than); HO += [im, ImageOps.mirror(im)]
g = np.random.default_rng(77); UV_ = np.array([(x0 + (.7 if j % 2 else 0), z0) for j, z0 in enumerate(np.arange(-36, 39.6, .92)) for x0 in np.arange(-44, 44.4, 1.42)]); UV_ += g.uniform((-.34, -.26), (.34, .26), UV_.shape)
XA_ = np.minimum(-di(UV_[:, 0], UV_[:, 1]) - .55, -go_(UV_[:, 0], UV_[:, 1]) - .95)          # khoảng cách từ khóm hoa tới lối đi hoặc gò
def trong_duoc(x, z): return not (abs(x) < 4.7 and 10 < z < 16.2 or abs(x) > 40 and 3.6 < z < 13.4 or trong_nha(x, z, .2) or any(abs(x - a) < 1.3 and abs(z - b) < 1.1 for a, b in CO_ + CHUM + [CDEN]) or any(math.hypot(x - a, z - b) < 1.1 for _, a, b in CAY) or vao_doi(x, z) > .9 or (z > 34 or abs(x) > 42 or z < -33) and vao_doi(x, z) > 0)
HOA_ = [(x, z, min(1, c / 3.2)) for (x, z), c in zip(UV_, XA_) if c > 0 and trong_duoc(x, z)]
KHOI_ = {}
for x, z, c in HOA_: KHOI_.setdefault((int((x + 44.5) // 22.3), int((z + 37) // 19.3)), []).append((x, z, c))
for (a, b), ds in KHOI_.items():
    m = M(at4); m.c = []
    for x, z, c in ds:
        im = HO[int(g.choice((0, 1, 2, 3, 4, 5, 6, 7, 8, 9)))] if g.random() < .8 else HO[int(g.integers(12))]; k = (.31 + .15 * c) * g.uniform(.88, 1.14); w_, h_ = im.width * U * k / 2, im.height * U * DOC * k; ng = .22 * h_; ax, ay = at4.patch(im); m.quad((x - w_, -.03, z), (x + w_, -.03, z), (x + w_, h_, z - ng), (x - w_, h_, z - ng), (ax + .02, ay + .02, ax + im.width - .02, ay + im.height - .02), (0, .8, .6)); m.c += [(0, 0) if p[1] < .1 else (min(1., h_ * .55), 0) for p in m.v[-6:]]
    MH[f'bh_{a}{b}'] = m
print('khom hoa', len(HOA_), 'mang', len(KHOI_)); moc('hoa')
m = M(at); hop6(m, -.42, .42, 0, .26, .42, -.42, DTT, DTB); hop6(m, -.12, .12, .2, 4.0, .12, -.12, NAUD); hop6(m, -.2, 1.35, 3.66, 3.80, .08, -.08, NAU); thanh(m, (0, 2.9, 0), (.8, 3.68, 0), .10, .10, NAU); den_treo(m, 1.05, 3.64, 0, .56, .10, .08, DB); MH['cot_den'] = m      # cột đèn bạc đầu đường
cay_chet('cay_so', 1.0); cay_chet('cay_so_n', .84, True)
def co_bui(k, im, r, st, tl): m = M(at); phong_m(m, im, r, st); m.v = [np.asarray(p) * tl for p in m.v]; vai_rung(m, 0, lambda p: .5 * min(1, max(0, p[1] / 1.2)), 0); MH[k] = m
co_bui('co_kho', COK[0], 10, 4, 1.0); co_bui('co_kho_n', COK[1], 8, 3, .9); co_bui('co_lau_n', ImageOps.mirror(LAU), 10, 4, .46); moc('do dat')
