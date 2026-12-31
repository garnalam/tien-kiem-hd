# Phần hai của tools/hoa_oc_dao_tran.py (chạy từ tệp đó): năm ngôi nhà đất, giàn nho, ruộng dưa, đồ đạc, cây.
CS_ = .839; _n = a8_('nha_dat'); CUA_, SO_ = _n.crop((154, 30, 202, 109)), _n.crop((94, 41, 123, 73)); GTH = _n.crop((0, 85, 150, 108)); GTH = Image.fromarray(np.concatenate([np.array(GTH), np.array(ImageOps.mirror(GTH))], 1))

def trat(w, h, seed=1, gach_=False, mai=False):                                                         # tường đất trát: loang, nứt chân chim, chân tường lộ gạch
    g = np.random.default_rng(seed); nz = lambda s: (lambda t: t / t.std())(nd.gaussian_filter(g.standard_normal((h // 2 + 1, w // 2 + 1)), s, mode='wrap')); to = lambda t: np.kron(t, np.ones((2, 2)))[:h, :w]; n1, n2 = to(nz(7)), to(nz(1.6)); v, u = np.mgrid[0:h, 0:w]
    a = np.array((212., 158, 100)) * (1 + .055 * np.round(n1 * 1.3) / 1.3 + .035 * np.round(n2 * 1.2) / 1.2)[..., None]; P = np.stack([g.uniform(0, w, max(4, w * h // 620)), g.uniform(0, h, max(4, w * h // 620))], 1); d = np.sort(np.hypot(u[..., None] - P[:, 0], v[..., None] - P[:, 1]), -1); s = (d[..., 1] - d[..., 0] < 1.5) & (n1 > -.2); a[s] *= .80; a[np.roll(s, 1, 0) & ~s] *= 1.07
    G_ = np.array(lat2(GTH, w, 24)).astype(float)[..., :3]; G2 = np.concatenate([G_[:24]] * (h // 24 + 2), 0)[:h]
    if gach_: a = np.array((214., 164, 108)) * (.62 + .42 * (lum(G2) / np.percentile(lum(G2), 70)).clip(0, 1.15))[..., None]
    elif not mai:
        lo = (n1 + .5 * n2 > 1.35) & (v > h * .2); a[lo] = G2[lo] * 1.02; vi = nd.binary_dilation(lo, iterations=1) & ~lo; a[vi] *= .72
        ch = v > h - 22 - 2.4 * n1; a[ch] = np.array(G2)[ch]; a[(v > h - 24 - 2.4 * n1) & ~ch] *= .84
    if not mai: s = v < 7 + 2 * n1; a[s] *= .74
    return YS(a)

def mat_nha(w, h, ds, seed, gach_=False):
    W, H = round(w / U), round(h * CS_ / U); im = trat(W, H, seed, gach_); X = lambda x: round((x + w / 2) / U)
    for q in ds:
        if q[0] == 'cua': im.paste(CUA_, (X(q[1]) - 24, H - 79), CUA_)
        elif q[0] == 'so': im.paste(SO_, (X(q[1]) - 14, H - 79 + 11), SO_)
        elif q[0] == 'lo':                                                                     # tường lỗ vuông so le cho gió lùa vào hong nho
            d = ImageDraw.Draw(im); _, a, b, y0, y1 = q
            for j, y in enumerate(range(y0, H - y1, 14)):
                for x in range(X(a) + (j % 2) * 8, X(b) - 8, 16): d.rectangle([x - 1, y - 1, x + 8, y + 8], fill=(232, 184, 126, 255)); d.rectangle([x, y, x + 7, y + 7], fill=(58, 34, 34, 255)); d.line([(x, y), (x + 7, y)], fill=(34, 20, 26, 255)); d.line([(x, y + 7), (x + 7, y + 7)], fill=(110, 66, 50, 255))
    return im

MAI_D = trat(160, 96, 77, mai=True); _a = np.array(MAI_D).astype(float); MAI_D = Image.fromarray(np.dstack([(np.array((228., 184, 126)) * (.35 + .65 * lum(_a[:96]) / np.median(lum(_a[:96])))[..., None]).clip(0, 255), np.full((96, 160), 255.)]).astype(np.uint8))
def khoi_nha(m, x, w, d, y0, y1, zt, im, ben, mau):                                            # một khối tường, mái bằng có gờ, đầu dầm gỗ
    D1, D2 = toi(DAT, mau), toi(DAT_S, mau); _qa(m, toi(im, mau), (x - w / 2, y0, zt), (x + w / 2, y0, zt), (x + w / 2, y1, zt), (x - w / 2, y1, zt), (0, 0, 1)); hop6(m, x - w / 2, x + w / 2, y0, y1, zt - .02, zt - d, toi(ben, mau), toi(MAI_D, mau)); e = .28
    for a in ((x - w / 2 - .07, x + w / 2 + .07, zt + .07, zt - e), (x - w / 2 - .07, x + w / 2 + .07, zt - d + e, zt - d - .07), (x - w / 2 - .07, x - w / 2 + e, zt - e, zt - d + e), (x + w / 2 - e, x + w / 2 + .07, zt - e, zt - d + e)): hop6(m, a[0], a[1], y1 - .06, y1 + .36, a[2], a[3], D1, D2)
    n = max(2, round(w / 1.5))
    for j in range(n): c = x - w / 2 + w * (j + .5) / n; hop6(m, c - .11, c + .11, y1 - .62, y1 - .4, zt + .32, zt, GO_S, GO_X)

def hien_go(m, a, b, y=3.35, sau=1.35):                                                        # hiên gỗ thưa: cột, dầm, thanh ngang, vài tấm chiếu cói
    for x in (a + .15, b - .15): hop6(m, x - .13, x + .13, 0, y - .28, sau + .13, sau - .13, GO_S); hop6(m, x - .22, x + .22, 0, .22, sau + .22, sau - .22, DKB, DKN); thanh(m, (x, y - 1.0, sau), (x + (.62 if x < (a + b) / 2 else -.62), y - .3, sau), .11, .12, GO_X)
    hop6(m, a - .2, b + .2, y - .30, y - .10, sau + .12, sau - .12, GO_X); hop6(m, a - .1, b + .1, y + .02, y + .18, .16, .02, GO_X)
    for x in np.arange(a + .1, b, .62): thanh(m, (x, y + .16, .05), (x, y - .04, sau + .34), .13, .11, GO_S)
    hop6(m, a, b, .0, .07, sau, .0, VAN_N, VAN_S)

def nong_nho(m, x, y, z, w=1.5, d=1.0, mau=(96, 44, 74)):                                      # chiếu phơi nho khô
    W, H = round(w / U), round(d / U); g = np.random.default_rng(int(x * 7 + z * 13) % 997); a = np.zeros((H, W, 3)); a[:] = (206, 168, 96); a[::3] *= .88; v, u = np.mgrid[0:H, 0:W]; s = (np.minimum(np.minimum(u, W - 1 - u), np.minimum(v, H - 1 - v)) > 2) & (np.kron(g.random((H // 2 + 1, W // 2 + 1)), np.ones((2, 2)))[:H, :W] < .72)
    a[s] = (np.array(mau) * g.uniform(.7, 1.45, (H, W, 1)))[s]; hop6(m, x - w / 2, x + w / 2, y, y + .07, z + d / 2, z - d / 2, GO_X, YS(a))

def nha_tran(k, h, ds, seed, mau=(1., 1., 1.), tang=None, hien=None, gach_=False, them=None):
    x0, z0, x1, z1 = NHA[k]; W, D = x1 - x0, z1 - HIEN - z0; m = M(at); ben = mat_nha(6, h, [('lo', -2.8, 2.8, 16, 34)] if gach_ else [], seed + 50, gach_); khoi_nha(m, 0, W, D, 0, h, 0, mat_nha(W, h, ds, seed, gach_), ben, mau)
    if tang: x, w, d, ht = tang; khoi_nha(m, x, w, d, h, h + ht, -D + d + .1, mat_nha(w, ht + 1.1, [('so', -w / 4), ('so', w / 4)], seed + 9).crop((0, 0, round(w / U), round(ht * CS_ / U))), ben.crop((0, 0, 140, 60)), mau)
    if hien: hien_go(m, *hien)
    if them: them(m, W, D, h)
    MH['nha_' + k] = m
def thang_go(m, x, h, z=.5):                                                                  # thang gỗ dựa tường
    for e in (-.32, .32): thanh(m, (x + e, 0, z), (x + e, h + .7, .06), .10, .10, GO_X)
    for t in np.linspace(.08, .92, 9): thanh(m, (x - .32, (h + .7) * t, z + (.06 - z) * t), (x + .32, (h + .7) * t, z + (.06 - z) * t), .07, .07, GO_S)
def mai_tb(m, W, D, h):
    for x, z in ((2.2, -1.7), (4.2, -1.8), (3.2, -3.5)): nong_nho(m, x, h + .02, z)
def mai_t(m, W, D, h): thang_go(m, 4.2, h); [nong_nho(m, x, h + .02, z, 1.7, 1.2, c) for x, z, c in ((-3.0, -2.0, (96, 44, 74)), (-.8, -2.0, (172, 104, 62)), (-3.0, -4.0, (172, 104, 62)))]
def mai_p(m, W, D, h):
    for i, x in enumerate(np.linspace(-5.2, 5.2, 6)):
        for z in (-1.8, -3.5): nong_nho(m, x, h + .02, z, 1.6, 1.2, ((96, 44, 74), (120, 60, 70), (84, 70, 46))[(i + int(z)) % 3])
def mai_dn(m, W, D, h): thang_go(m, 5.1, h); nong_nho(m, -3.4, h + .02, -2.4, 2.2, 1.4); nong_nho(m, -.6, h + .02, -2.4, 2.2, 1.4, (172, 104, 62))
nha_tran('tay_bac', 4.7, [('cua', -2.5), ('so', -4.9), ('so', 1.6), ('so', 4.4)], 11, tang=(-2.9, 5.2, 3.6, 3.0), hien=(.2, 5.8), them=mai_tb)
nha_tran('tay', 4.4, [('cua', 1.5), ('so', -1.4), ('so', -3.7)], 23, (1.06, 1.03, .98), hien=(-4.9, -.2), them=mai_t)
nha_tran('dong', 4.8, [('cua', 0), ('so', 2.9), ('so', 5.1), ('so', -3.6)], 34, (1.0, .94, .88), tang=(3.2, 5.0, 4.0, 3.1), hien=(-6.1, -1.5))
nha_tran('dong_nam', 4.4, [('cua', 2.6), ('so', -.6), ('so', -3.8)], 42, (1.04, .98, .92), them=mai_dn)
nha_tran('phoi', 5.2, [('lo', -6.4, -1.4, 16, 30), ('lo', 1.4, 6.4, 16, 30), ('lo', -1.2, 1.2, 16, 84), ('cua', 0)], 57, (1.08, 1.02, .94), gach_=True, them=mai_p)

# ======================== giàn nho ========================
VO_N = toi(GO_S, (.82, .80, .72)); PY = 3.7
for i, (x0, z0, x1, z1) in enumerate(GIAN):
    PX1, PZ1 = (x1 - x0) / 2 - .3, (z1 - z0) / 2 - .3; PX0, PZ0 = -PX1, -PZ1; m = M(at)
    muon('hoa_pho_da_do.py', 'for x in np.linspace(PX0, PX1, 3):', 'def tan_(im, y', (('np.linspace(PX0, PX1, 3)', 'np.linspace(PX0, PX1, 2)'), ('TAN = Image.fromarray(_a); NHO', 'TAN = Image.fromarray(_a); TAN = TAN.crop((0, 0, min(TAN.width, round((PX1 - PX0 + 1.5) / U)), min(TAN.height, round((PZ1 - PZ0 + 1.5) / U)))); NHO')))
    muon('hoa_pho_da_do.py', 'def tan_(im, y', "MH['tan_nho'] = m"); MH[f'gian_{i}'] = MH.pop('gian_go'); MH[f'tan_{i}'] = m

# ======================== ruộng dưa ========================
def anh_la(w, h, n, seed):                                                                   # dây dưa bò: lá xẻ thùy, vài bông vàng
    g = np.random.default_rng(seed); im = Image.new('RGBA', (w, h)); d = ImageDraw.Draw(im); X = 6
    for x in range(0, w - 8, 9): d.line([(x, h // 2 + 3 * math.sin(x * .1)), (x + 9, h // 2 + 3 * math.sin(x * .1 + .9))], fill=(92, 110, 44, 255), width=2)
    for _ in range(n):
        x, y, r, q = g.uniform(8, w - 8), g.uniform(7, h - 7), g.uniform(4.2, 6.8), g.uniform(0, 6.3); c = ((86, 132, 52), (112, 160, 62), (140, 186, 74), (72, 114, 52))[g.integers(4)]; P = [(x + r * (1 if j % 2 == 0 else .62) * math.cos(q + j * math.pi / 5), y + r * .9 * (1 if j % 2 == 0 else .62) * math.sin(q + j * math.pi / 5)) for j in range(10)]
        d.polygon(P, fill=c + (255,), outline=(44, 76, 38, 255)); d.line([(x, y), P[0]], fill=(176, 208, 106, 255)); d.line([(x, y), P[4]], fill=(176, 208, 106, 255))
    for _ in range(n // 9): x, y = g.integers(8, w - 8), g.integers(6, h - 6); d.rectangle([x, y, x + 3, y + 3], fill=(250, 206, 66, 255)); d.point((x + 1, y + 1), fill=(214, 140, 30, 255))
    return im
v, u = np.mgrid[0:44, 0:96]; s_ = np.abs(((u + 2.2 * np.sin(v * .5)) % 12) - 6) / 6; _a = np.where((s_ < .42)[..., None], np.array((44., 92, 46)), np.array((112., 164, 72))) * (1.12 - .40 * (v / 43.))[..., None]; VDUA = YS(_a); VDV = YS(np.array((226., 178, 84)) * (1.10 - .34 * (v / 43.))[..., None] * np.where(((u + v) % 7 < 1) | ((u - v) % 7 < 1), .86, 1)[..., None])
def qua(m, x, z, r, tex, y=.0): tien(m, [(0.02, y), (r * .72, y + r * .10), (r, y + r * .62), (r * .92, y + r * 1.02), (r * .58, y + r * 1.42), (.02, y + r * 1.54)], tex, 14, 92, x, z); hop6(m, x - .03, x + .03, y + r * 1.5, y + r * 1.5 + .14, z + .03, z - .03, CAYL)
CAYL = phang((86, 110, 50)); m = M(at); m2 = M(at); cx, cz = (RUONG[0] + RUONG[2]) / 2, (RUONG[1] + RUONG[3]) / 2; L = 12.8
for j, z in enumerate((-2.05, 0, 2.05)):
    im = anh_la(round(L / U), 40, 150, 60 + j); C_, R_ = 40, 5; P_ = np.zeros((R_, C_, 3)); uv = np.zeros((R_, C_, 2)); i0 = len(m.v)
    for a in range(R_):
        for b in range(C_): t, s = a / (R_ - 1), b / (C_ - 1); P_[a, b] = ((s - .5) * L, .06 + .34 * math.sin(math.pi * t) * (.75 + .25 * math.sin(b * 1.3 + j)), z + .92 - 1.84 * t); uv[a, b] = (.5 + s * (im.width - 1), im.height - .5 - t * (im.height - 1))
    luoi(m, P_, im, uv); vai_rung(m, i0, lambda p: .05)
for x, z, r, t in ((-36.6, 6.2, .50, 0), (-32.4, 8.6, .54, 0), (-28.6, 6.4, .46, 1), (-35.4, 9.6, .46, 1), (-29, 9.6, .52, 0), (-38.2, 7.9, .44, 0), (-33.6, 6.0, .40, 1), (-30.4, 7.4, .42, 0), (-37.6, 10.1, .46, 0), (-31.6, 10.2, .40, 1), (-26.9, 8.1, .48, 0), (-34.6, 7.6, .38, 0), (-27.2, 5.6, .40, 0), (-26.8, 10.2, .40, 1)): qua(m2, x - cx, z - cz + .25, r, (VDUA, VDV)[t], .10)
MH['la_dua'] = m; MH['qua_dua'] = m2; m = M(at); a, b = (RUONG[2] - RUONG[0]) / 2 - .15, (RUONG[3] - RUONG[1]) / 2 - .15; r_ = np.random.default_rng(8)
def coc(x, z): h = r_.uniform(1.0, 1.24); hop6(m, x - .10, x + .10, 0, h, z + .10, z - .10, GO_S, GO_X)
for e in (-1, 1):
    for x in np.linspace(-a, a, 10): coc(x, e * b)
    for z in np.linspace(-b, b, 6)[1:-1]: coc(e * a, z)
    for y in (.42, .82):
        for i in range(3): p, q = -a + 2 * a * i / 3, -a + 2 * a * (i + 1) / 3; thanh(m, (p - .1, y + r_.uniform(-.05, .05), e * b), (q + .1, y + r_.uniform(-.05, .05), e * b), .09, .11, GO_X)
        for i in range(2): p, q = -b + b * i, -b + b * (i + 1); thanh(m, (e * a, y + r_.uniform(-.05, .05), p - .1), (e * a, y + r_.uniform(-.05, .05), q + .1), .09, .11, GO_X)
MH['rao_dua'] = m

# ======================== đồ đạc ========================
m = M(at); hop6(m, -1.5, 1.5, .48, .62, .42, -.42, VAN_S); [hop6(m, x - .10, x + .10, 0, .48, .34, -.34, GO_S) for x in (-1.2, 1.2)]; hop6(m, -1.2, 1.2, .20, .30, .06, -.06, GO_X); MH['ghe'] = m
KN, DN = tach(ac('kien')), tach(ac('dua_nho')); khoi('vo_to', VO_N_[0], 16, 4, .78); khoi('vo_chong', VO_N_[1], 14, 4, .72); khoi('xo', VO_N_[2], 14, 4, .60)
for i, t in enumerate(KN): khoi_do(f'kien_{i}', t, .2, .74)
m = M(at)                                                                                     # giá phơi nho khô: ba tầng nong
for x in (-1.7, 1.7):
    for z in (-.42, .42): hop6(m, x - .07, x + .07, 0, 2.1, z + .07, z - .07, GO_S)
for y, z, c in ((.55, .16, (96, 44, 74)), (1.15, 0, (122, 62, 66)), (1.75, -.12, (92, 76, 48))): nong_nho(m, 0, y, z, 3.6, 1.0, c)
MH['gia_nho'] = m; m = M(at)                                                                  # quầy bán nho trước nhà đông nam, mái vải đỏ
hop6(m, -2.2, 2.2, 0, .86, .46, -.42, VAN_N, VAN_S); hop6(m, -2.32, 2.32, .86, .98, .56, -.5, GO_X, VAN_S)
def bay_(im, x, y, z, tl): dun_khoi(m, im, .14, x, y, z, tl)
for im, x, tl in ((DN[0], -1.45, .62), (DN[1], -.1, .62), (DN[2], 1.35, .62)): bay_(im, x, .98, .3, tl)
for x in (-2.5, 2.5): hop6(m, x - .10, x + .10, 0, 4.75, .72, .52, SON); hop6(m, x - .14, x + .14, 4.75, 4.87, .76, .48, VANG)
MH['quay_nho'] = m; m = M(at); mai_vai(m, -2.75, 2.75, -2.0, 5.2, .86, 4.72, VAI, .16, 2, DIEM, .5); MH['mai_quay'] = m
TH = ac('tham'); TH = [t for t in tach(TH, 60)]; m = M(at); t = TH[0].rotate(90, expand=True); _qa(m, t, (-1.75, .03, 1.05), (1.75, .03, 1.05), (1.75, .03, -1.05), (-1.75, .03, -1.05), (0, 1, 0)); MH['tham_cho'] = m
chau_lua('chau_lua', .95); cot_co_lua('cot_co', 5.6, .40); cot_den('cot_den', 1); cot_den('cot_den_t', -1)
m = M(at)                                                                                     # gàu, gáo trên thành bể
for x, z, r in ((0, 0, .26), (.62, .1, .2)): tien(m, [(r * .8, 0), (r, .16), (r * 1.05, .36), (r * .9, .38), (r * .82, .2), (0, .18)], VAN_N, 12, 80, x, z)
MH['gau'] = m
LAU = toi(Image.open(HOA + 'hoang_sa/ai/lau.png').convert('RGBA'), (1.02, .90, .66)); LAU = LAU.crop(LAU.getbbox()); khoi('lau', LAU, 14, 4, .94, .5); khoi('lau_b', ImageOps.mirror(LAU), 14, 4, .74, .5); khoi('lau_n', LAU, 12, 4, .52, .45)
khoi('co_kho', CAYN[1], 10, 4, 1.1, .3); khoi('co_kho_n', CAYN[2], 8, 3, 1.0, .3)
muon('hoa_cho_sa_mac.py', 'def con_cat', "con_cat('con_cat_1'"); con_cat('con_cat_1', 34, 15, 6.4, 1); con_cat('con_cat_2', 26, 12, 4.6, 5); con_cat('con_cat_3', 42, 17, 8.4, 9)
# ---- lạc đà chở nước: thêm hai bầu nước da lên hình lạc đà nằm của Chợ Sa Mạc ----
_l = Image.open(G + '/canh/hoa/cho_sa_mac/lac_da_nam.png').convert('RGBA'); w_ = _l.width // 8; b0 = None; tui = Image.new('RGBA', (22, 28)); d = ImageDraw.Draw(tui)
d.polygon([(8, 5), (14, 5), (19, 13), (19, 22), (15, 27), (6, 27), (2, 22), (2, 13)], fill=(196, 138, 84, 255), outline=(48, 26, 26, 255)); d.polygon([(8, 7), (11, 7), (8, 15), (6, 23), (4, 20), (4, 14)], fill=(236, 188, 126, 255)); d.rectangle([8, 1, 14, 5], fill=(196, 150, 92, 255), outline=(58, 32, 28, 255)); d.line([(3, 17), (18, 17)], fill=(150, 44, 44, 255)); d.line([(15, 10), (16, 23)], fill=(150, 96, 60, 255))
for i in range(8):
    k_ = _l.crop((i * w_, 0, (i + 1) * w_, _l.height)); bb = k_.getbbox(); b0 = b0 or bb; [_l.paste(tui, (i * w_ + b0[0] + round((b0[2] - b0[0]) * u_), b0[1] + round((b0[3] - b0[1]) * .46)), tui) for u_ in (.36, .53)]
_l.save(OUT + 'lac_da_tui.png')
print('do dac xong; bang mau', at.cur)
