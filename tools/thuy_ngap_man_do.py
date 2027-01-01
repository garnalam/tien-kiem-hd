# Phần đồ 3D của tools/thuy_ngap_man.py: mặt bùn, cây đước rễ chân nơm, cầu ván, cầu đá, trại buôn lậu, nhà sàn, thuyền, cột đèn, cỏ, rễ thở.
moc('bat dau do')
class _A: n = 1.
# ======================== mặt bùn: chỗ phẳng ô to, mép nước ô nhỏ ========================
mb = M(_A()); uv_ = lambda x, z: ((x + W0 / 2) / W0, (z + D0 / 2) / D0); GX, GZ = np.arange(-66, 66.01, .5), np.arange(-56, 56.01, .5); YG = tra(CAO_, *[a.ravel() for a in np.meshgrid(GX, GZ)]).reshape(len(GZ), len(GX)); SG = tra(SDM, *[a.ravel() for a in np.meshgrid(GX, GZ)]).reshape(YG.shape)
def o_dat(i, j, k):
    p = [(GX[a], float(YG[b, a]) - .002, GZ[b]) for a, b in ((j, i + k), (j + k, i + k), (j + k, i), (j, i))]
    for t in ((0, 1, 2), (0, 2, 3)):
        a, b, c_ = [np.array(p[q]) for q in t]; n = np.cross(b - a, c_ - a); n = n / np.linalg.norm(n)
        for q in (a, b, c_): mb.v.append(q); mb.t.append(uv_(q[0], q[2])); mb.n.append(tuple(n))
for i in range(0, len(GZ) - 4, 4):
    for j in range(0, len(GX) - 4, 4):
        S_ = SG[i:i + 5, j:j + 5]
        if S_.max() < -1.3: continue
        if S_.min() > 1.3: o_dat(i, j, 4); continue
        [o_dat(i + a, j + b, 1) for a in range(4) for b in range(4) if SG[i + a:i + a + 2, j + b:j + b + 2].max() > -1.3]
mb.save(OUT + 'mat_bun.obj'); moc(f'mat bun {len(mb.v) // 3} tam giac')

# ======================== cầu ván (mượn Liên Hoa Trạch), cầu đá ========================
muon('thuy_lien_hoa_do.py', "_r = np.random.default_rng(3); VAN_ = []", "for i, q in enumerate(CAU)")
VAN_ = [toi(v, (.86, .84, .84), .12) for v in VAN_]                                             # ván ngâm nước mặn, bạc màu
for i, q in enumerate(CAU): cau_van(f'cau_{i}', *q)
m = M(at); LD = toi(so_ra(da(153, 307, .5)), (1.20, 1.16, 1.08), .25); g = np.random.default_rng(4)
for j, z in enumerate(np.arange(DA_Z[0], DA_Z[1] - .01, 1.02)): k = int(g.integers(0, 8)); hop6(m, -DA_W / 2 + .1, DA_W / 2 - .1, -.42, .02 + .018 * (j % 2), z + 1.0, z, DAB, LD.crop((k * 14, 0, k * 14 + 160, 24)))
for e in (-1, 1): hop6(m, e * (DA_W / 2 - .15) - .28, e * (DA_W / 2 - .15) + .28, -.5, .07, DA_Z[1], DA_Z[0] - .1, DAN_); lan_can(m, (e * (DA_W / 2 - .15), DA_Z[0] + .2), (e * (DA_W / 2 - .15), DA_Z[1]), 'z')
for z in np.arange(DA_Z[0] + 2.4, DA_Z[1], 4.4): [hop6(m, x - .5, x + .5, -3, -.42, z + .5, z - .5, DAM_) for x in (-2.6, 2.6)]; hop6(m, -3.7, 3.7, -.8, -.42, z + .62, z - .62, DAB)
MH['cau_da'] = m; moc('cau')

# ======================== cây đước: rễ chân nơm dựng thật, thân cong, tán lấy từ hình PixelLab ========================
_vm = nd.gaussian_filter(lum(np.array(VO_N).astype(float)), (.6, 5), mode='wrap'); _vm = 1 + .16 * np.clip((_vm - _vm.mean()) / _vm.std(), -1.8, 1.8)                   # thớ chạy dọc rễ, bớt gắt
VD, VD_T = [Image.fromarray(np.dstack([(np.array(q) * _vm[..., None]).clip(0, 255), np.full(_vm.shape, 255.)]).astype(np.uint8)) for q in ((160., 102, 74), (116., 72, 55))]
def tan_la(k):                                                                                   # tách tán lá khỏi thân, rễ
    a = np.array(Image.open(AIN + k + '.png').convert('RGBA')); a[a[..., 3] < 128] = 0; r_, g_, b_ = [a[..., i].astype(int) for i in range(3)]; la = (a[..., 3] > 0) & (g_ > r_ * 1.02) & (g_ > b_ * 1.05); la = nd.binary_closing(np.pad(la, 9), iterations=7)[9:-9, 9:-9] & (a[..., 3] > 0); lb, n = nd.label(la); d = nd.sum(la, lb, range(n + 1)); return a, la & (d[lb] > 260), lb, d
def cat_tan(a, la): a = a.copy(); a[~la] = 0; im = Image.fromarray(a); return im.crop(im.getbbox())
_a1, _l1, *_ = tan_la('duoc_1'); T1 = cat_tan(_a1, _l1 & (np.arange(256)[:, None] < 140)); _a2, _l2, _b2, _d2 = tan_la('duoc_2'); _o = np.argsort(_d2[1:])[::-1][:2] + 1; T2 = [cat_tan(_a2, _b2 == i) for i in sorted(_o, key=lambda i: np.nonzero(_b2 == i)[1].mean())]
TN = [(lambda q: cat_tan(q[0], q[1] & (np.arange(160)[:, None] < 95)))(tan_la(f'duoc_nho_{i}')) for i in (1, 2, 3, 4)]; print('tan', T1.size, [t.size for t in T2], [t.size for t in TN])
def co_anh(im, w, h):                                                                             # đưa tán về đúng cỡ (đơn vị), giữ nét ảnh
    im = im.resize((max(8, round(w / U)), max(8, round(h / U / DOC))), Image.LANCZOS); a = np.array(im); a[..., 3] = np.where(a[..., 3] > 128, 255, 0); return Image.fromarray(a)
TN = [toi(t, (.66, .84, .92), .06) for t in TN]                                                  # cây nhỏ kéo màu về gần cây to
def re_cay(m, g, R, hr, n, n7=7):                                                                  # rễ vòng từ thân xuống bùn, có nhánh
    a0 = g.uniform(0, 6.28)
    for i in range(n):
        a = a0 + i * 2 * math.pi / n + g.uniform(-.18, .18); L = R * g.uniform(.86, 1.16); h0 = hr * g.uniform(.72, 1.0); T = np.linspace(0, 1, n7); q = [(math.cos(a + .10 * math.sin(3 * t)) * L * t ** .92, h0 * (1 - t ** 2.3) - .75 * t ** 5, math.sin(a + .10 * math.sin(3 * t)) * L * t ** .92) for t in T]; r0 = .040 * R + .035; ong(m, q, [r0 * (1.15 - .55 * t) for t in T], VD if i % 3 else VD_T, 6, int(g.integers(0, 200)))
        for s_ in (-1, 1) if R > 1.5 else (int(g.choice((-1, 1))),):
            k = int(g.integers(2, 4)); p0 = np.array(q[k]); a1 = a + s_ * g.uniform(.45, .8); d = L * g.uniform(.34, .55); ong(m, [tuple(p0 + (math.cos(a1) * d * t, -(p0[1] + .6) * t ** 2.1, math.sin(a1) * d * t)) for t in np.linspace(0, 1, 5)], [r0 * .62 * (1.1 - .45 * t) for t in np.linspace(0, 1, 5)], VD_T if s_ > 0 else VD, 5, int(g.integers(0, 200)))
def duoc_to(k, R, r, seed, kieu):                                                                  # R: bán kính tán, r: bán kính rễ
    m, mt, g = M(at), M(at), np.random.default_rng(seed); s = g.choice((-1, 1)); hr = 1.55 + r * .42; y = hr + 1.0; re_cay(m, g, r * 1.28, hr, 11)
    if kieu == 0:
        ong(m, [(0, hr - .5, 0), (.05 * s, hr + .2, 0), (.16 * s, y + .5, -.05)], [.46, .38, .32], VD, 9); [ong(m, [(.1 * s, y + .1, 0), (dx * R * .28, y + .9, dz * .5), (dx * R * .55, y + 1.7, dz)], [.24, .18, .12], VD, 7) for dx, dz in ((-1, .2), (1, .1), (.2, -.8))]
        im = T1 if s > 0 else ImageOps.mirror(T1); la_cum(mt, toi(ImageOps.mirror(co_anh(im, 1.62 * R, 3.0)), (.74, .82, .80)), .14 * R * s, y + 1.3, -1.35, 30, 7, 1., .22); la_cum(mt, co_anh(im, 2 * R, 3.7), 0, y - .1, -.2, 40, 7, 1., .22)
    else:
        a, b = T2 if s > 0 else [ImageOps.mirror(t) for t in T2]
        ong(m, [(0, hr - .5, 0), (-.30 * s, hr + .5, 0), (-.10 * s, y + .9, 0), (-.34 * s * R / 4, y + 1.9, -.1)], [.46, .40, .32, .2], VD, 9); ong(m, [(-.15 * s, y + .3, 0), (.9 * s, y + 1.0, .1), (1.8 * s, y + .4, .2), (.60 * R * s, y + .7, .3)], [.32, .26, .2, .12], VD, 8); ong(m, [(-.2 * s, y + .6, 0), (-1.2 * s, y + 1.0, -.5), (-.5 * R * s, y + 1.6, -.9)], [.24, .18, .1], VD, 7)
        la_cum(mt, toi(co_anh(ImageOps.mirror(a), 1.2 * R, 2.7), (.76, .84, .80)), -.42 * R * s, y + .9, -1.4, 28, 7, 1., .22); la_cum(mt, co_anh(a, 1.36 * R, 3.0), -.24 * R * s, y + .7, -.2, 34, 7, 1., .22); la_cum(mt, co_anh(b, 1.0 * R, 2.2), .56 * R * s, y + .1, .35, 26, 7, 1., .22)
    MH[k], MH['tan_' + k] = m, mt
def duoc_be(k, R, r, seed, kieu):
    m, mt, g = M(at), M(at), np.random.default_rng(seed); hr = 1.15 + r * .3; y = hr + .5; re_cay(m, g, r * 1.2, hr, 8, 6); ong(m, [(0, hr - .4, 0), (.06, hr + .3, 0), (.02, y + .8, 0)], [.26, .2, .16], VD, 7); im = TN[kieu]; im = im if g.random() < .5 else ImageOps.mirror(im)
    la_cum(mt, toi(co_anh(ImageOps.mirror(im), 1.4 * R, 2.0), (.76, .84, .80)), .2, y + .5, -.8, 14, 5, 1., .25); la_cum(mt, co_anh(im, 1.8 * R, 2.7), 0, y - .1, 0, 16, 5, 1., .25); MH[k], MH['tan_' + k] = m, mt
CAY = []; _lo = {}
def trong(x, z, r, R, i):                                                                          # mỗi cỡ có vài mẫu dùng lại cho nhẹ
    R = 4.2 if R > 3.5 else 3.5 if R > 3.1 else 2.8; r = min(1.9, .45 * R); k = f"duoc_{'to' if R > 3.1 else 'be'}{int(R * 10)}_{i % 4}"
    if k not in MH: (duoc_to(k, R, r, i + 40, 0 if i % 4 in (0, 2) else 1) if R > 3.1 else duoc_be(k, R, r, i + 40, i % 4))
    CAY.append((k, x, z, r)); return k
for i, (x, z, r, R) in enumerate(DUOC): trong(x, z, r, R, i)
for i, (x, z, R) in enumerate(DUOC_N): trong(x, z, 0, R, i + 1)
g = np.random.default_rng(23); NEN_ = []
for x0, x1, z0, z1, n in ((-62, -17, -50, -40.5, 13), (17, 62, -50, -40.5, 13), (-62, -48, -36, -19, 5), (48, 62, -36, -19, 5), (-62, -49, 13, 30, 4), (49, 62, 13, 30, 4), (-60, -49, -11, 6, 3), (49, 60, -11, 6, 3)):      # rừng xa, ngoài chỗ người đi
    d_ = 0
    for _ in range(400):
        if d_ >= n: break
        x, z = g.uniform(x0, x1), g.uniform(z0, z1)
        if all(math.hypot(x - a, (z - b) * 1.3) > 5.2 for _, a, b, _ in CAY): trong(x, z, 0, g.choice((4.4, 4.2, 4.0)), int(g.integers(0, 4))); d_ += 1; NEN_.append((x, z))
moc(f'duoc {len(CAY)} cay')

# ======================== trại buôn lậu: lều bạt, hòm, bao, thùng ========================
m = M(at); mt = M(at); x0, z0, x1, z1 = LEU; _r = np.random.default_rng(6); BAT = np.array((198., 192, 176)) * (1 + .05 * np.round(nd.gaussian_filter(_r.standard_normal((150, 260)), 4) * 9) / 2 + .025 * _r.standard_normal((150, 260)))[..., None]; BAT[:, ::52] *= .82; BAT[::50] *= .86
for x, y, w, h, q in ((40, 30, 34, 26, (164, 150, 124)), (150, 84, 40, 30, (150, 158, 160)), (206, 20, 26, 30, (176, 160, 130))): BAT[y:y + h, x:x + w] = np.array(q) * (1 + .03 * _r.standard_normal((h, w, 1))); BAT[y, x:x + w:3] = BAT[y + h - 1, x:x + w:3] = (90, 78, 66); BAT[y:y + h:3, x] = BAT[y:y + h:3, x + w - 1] = (90, 78, 66)      # mảnh vá
BAT = Image.fromarray(np.dstack([BAT.clip(0, 255), np.full((150, 260), 255.)]).astype(np.uint8)); XC = (x0 + .3, (x0 + x1) / 2, x1 - .3); yb = lambda u, v: 3.5 - .8 * v - .34 * abs(math.sin(u * 2 * math.pi)) - .12 * math.sin(v * math.pi)
for x in XC: hop6(m, x - .11, x + .11, 0, 3.52, z1 - .3 + .11, z1 - .3 - .11, GO_S); hop6(m, x - .11, x + .11, 0, 2.72, z0 + .3 + .11, z0 + .3 - .11, GO_S)
for x in (XC[0], XC[2]): thanh(m, (x, .02, z1 + 1.0), (x, 3.4, z1 - .3), .05, .05, DAY); hop6(m, x - .08, x + .08, 0, .3, z1 + 1.1, z1 + .94, GO_S)
P_ = np.array([[(x0 - .2 + (x1 - x0 + .4) * u, yb(u, v), z1 + .2 + (z0 - z1 - .4) * v) for u in np.linspace(0, 1, 17)] for v in np.linspace(0, 1, 7)]); uv = np.array([[(u * 256, 146 - v * 140) for u in np.linspace(0, 1, 17)] for v in np.linspace(0, 1, 7)]); luoi(mt, P_, BAT, uv)
P2 = np.array([[(x0 - .2 + (x1 - x0 + .4) * u, yb(u, 0) - d * (.62 if i % 2 else .24), z1 + .22) for i, u in enumerate(np.linspace(0, 1, 33))] for d in (1, 0)]); i0 = len(mt.v); luoi(mt, P2, toi(BAT, (.86, .84, .84)), np.array([[(u * 256, v) for u in np.linspace(0, 1, 33)] for v in (30, 4)])); vai_rung(mt, i0, lambda p: .5 * max(0, 3.5 - p[1]))
P3 = np.array([[(x0 - .1 + (x1 - x0 + .2) * u, yb(u, 1) * d, z0 - .1) for u in np.linspace(0, 1, 9)] for d in (0, 1)]); luoi(m, P3, toi(BAT, (.62, .60, .60)), np.array([[(u * 256, v) for u in np.linspace(0, 1, 9)] for v in (120, 10)]))      # vách bạt phía sau
for x, z, s, k, q in ((24.6, -29.8, 1.3, 0, 6), (26.1, -30.2, 1.1, 1, -8), (24.9, -28.2, 1.0, 2, 14), (31.2, -30.0, 1.35, 1, -5), (29.7, -30.3, 1.05, 0, 10), (31.6, -28.3, 1.0, 2, -16)): thung(m, x, 0, z, s, k, q)
thung(m, 24.6, 1.22, -29.8, .85, 2, 22); thung(m, 31.1, 1.28, -30.0, .8, 0, -14)
_bao = phang((186, 158, 112)); [tien(m, [(.34, 0), (.46, .14), (.44, .44), (.26, .62), (.12, .68), (.18, .80), (0, .82)], _bao, 12, 60, x, z) for x, z in ((27.4, -29.9), (28.3, -30.2), (27.9, -29.2), (26.4, -28.6))]; den_treo(m, 28, 3.1, -28.4, .62, .3, .12); MH['leu'], MH['bat_leu'] = m, mt
m = M(at)
for i, (x, z) in enumerate(THUNG): thung(m, x + .9, 0, z + .8, 1.42, i, (-1) ** i * 5)
thung(m, 20.8, 1.32, -28.2, .9, 2, 18); MH['hom'] = m; moc('trai')

# ======================== nhà sàn, thuyền, cột đèn cờ sóng ========================
_m0 = moc_mai.NGT; dai_nha('nha_san', -33.0, -26.8, -29.8, 6.0); m = M(at); sx0, sz0, sx1, sz1 = SAN; x = sx0; j = 0
while x < sx1 - .05: hop6(m, x + .02, min(sx1, x + .72), -.14, .02 + .012 * (j % 3), sz1 + .08 * (j % 2), sz0, GO_D, VAN_[j * 3 % 7].resize((18, 264), 0), GO_D); x += .74; j += 1
hop6(m, sx0, sx1, -.5, -.14, sz1 - .1, sz1 - .4, GO_T); hop6(m, sx1 - .4, sx1 - .1, -.5, -.14, sz1, sz0, GO_T)
def day_coc(p, q):
    p, q = np.array(p, float), np.array(q, float); n = max(1, round(np.hypot(*(q - p)) / 2.4)); D_ = [p + (q - p) * i / n for i in range(n + 1)]; [tru_go(m, *c_, 1.0, .15) for c_ in D_]
    for a, b in zip(D_, D_[1:]): day_vong(m, (a[0], .86, a[1]), (b[0], .86, b[1]), .22); day_vong(m, (a[0], .48, a[1]), (b[0], .48, b[1]), .18, .04)
day_coc((sx0 + .1, sz1 - .1), (sx1 - .1, sz1 - .1)); day_coc((sx1 - .1, sz1 - .1), (sx1 - .1, -21.2)); day_coc((sx1 - .1, -24.8), (sx1 - .1, sz0 + .1)); day_coc((sx0 + .1, sz0 + .1), (sx0 + .1, sz1 - .1)); MH['san_nha'] = m
thuyen_nho('thuyen_a', 6.6, 2.0, SON_D, False); thuyen_nho('thuyen_b', 6.2, 1.9, toi(GO_S, (.8, .8, .8)), False)
muon('thuy_lien_hoa_do.py', "def ve_lau(seed", "for k, s, w, h, b, tl in"); CO_S = a7('co_song')
def den_co(k, s):
    m = M(at); hop6(m, -.30, .30, 0, .22, .30, -.30, DAB); hop6(m, -.12, .12, .22, 4.5, .12, -.12, GO_S); hop6(m, -1.15, 1.15, 4.02, 4.18, .09, -.09, GO_X); hop6(m, -.17, .17, 4.5, 4.62, .17, -.17, DONG); [hop6(m, e * 1.15 - .06, e * 1.15 + .06, 3.96, 4.26, .11, -.11, DONG) for e in (-1, 1)]
    den_treo(m, -s * .82, 4.02, 0, .60, .08, .12); i0 = len(m.v); tl = .52; hh, ww = CO_S.height * U * DOC * tl, CO_S.width * U * tl / 2; yt = 4.0; x = s * .70; [_qa(m, CO_S, (x - ww * e, yt - hh, .04 * e), (x + ww * e, yt - hh, .04 * e), (x + ww * e, yt, .04 * e), (x - ww * e, yt, .04 * e), (0, 0, e)) for e in (1, -1)]; vai_rung(m, i0, lambda p: .5 * max(0, yt - p[1]) / hh); MH[k] = m
den_co('den_co', 1); den_co('den_co_t', -1)
# ======================== cỏ mặn, rễ thở, đước con, đá ========================
for i, (w, h) in enumerate(((44, 30), (34, 24), (54, 34))): khoi(f'co_{i}', toi(ve_lau(15 + i, w, h, 0), (1.34, 1.24, .96)), 7, 3, .86, .5)
def re_tho(k, seed, n):
    m, g = M(at), np.random.default_rng(seed)
    for _ in range(n): x, z = g.normal(0, .55), g.normal(0, .4); h = g.uniform(.18, .5); tien(m, [(.055, -.1), (.05, h * .6), (.02, h), (0, h + .02)], VD if g.random() < .5 else VD_T, 5, 8, x, z)
    MH[k] = m
re_tho('re_tho_0', 1, 11); re_tho('re_tho_1', 2, 8); DV = toi(bo_co(a8('da_vuon'), 12), (.90, .86, .82)); khoi('da_be', ImageOps.mirror(DV), 12, 4, .42); khoi('da_vua', DV, 18, 4, .66)
def cay_con(k, seed):                                                                              # đước con: cọng thẳng, vài cặp lá bóng
    g = np.random.default_rng(seed); im = Image.new('RGBA', (30, 40)); D = ImageDraw.Draw(im); D.line([(15, 39), (15, 12)], fill=(126, 72, 50), width=2)
    for y in (12, 20, 27):
        for e in (-1, 1): x = 15 + e * int(g.integers(7, 10)); D.ellipse([min(15, x) - 2, y - 4, max(15, x) + 2, y + 2], fill=(38, 84, 34)); D.ellipse([min(15, x) - 1, y - 4, max(15, x) + 1, y + 1], fill=((120, 172, 48), (160, 204, 66))[int(g.integers(2))])
    D.ellipse([12, 2, 18, 12], fill=(188, 222, 84)); khoi(k, im, 5, 3, .84, .4)
cay_con('duoc_con', 3); cay_con('duoc_con2', 4); moc('do')
