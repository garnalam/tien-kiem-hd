"""Khối 3D vẽ riêng cho Thành Lũy Hắc Biên (chạy từ kim_thanh_luy.py): tường ngoài, tháp cổng, cánh cổng, hào cọc, tường kè, bậc lớn, cổng sau, vách đá, cọc cờ."""
LM = open(os.path.join(here, 'kim_lang_mo.py'), encoding='utf8').read()
def khuc(s, a, b): i = s.index(a); return s[i:s.index(b, i)]
exec(khuc(LM, 'def toi(im', 'BO = bo_o'), globals()); BD = bo_o(G + '/gen_ai/ban_do/trung_chau/o_nen/duong'); D_LON = BD[(0, 0, 0, 0)][0]; TUYET = Image.fromarray(TUY.astype(np.uint8)).convert('RGBA')
exec(khuc(LM, 'def anh(k, d=AI)', '# ---- 1. lo ren lang'), globals())
def den_treo(m, x, y, z, tl=.9): dun_khoi(m, DEN_G, .34, x, y - DEN_G.height * U * DOC * tl, z + .17, tl, sau=True)
TIM = lambda c: Image.new('RGBA', (16, 16), (*c, 255)); VANG, VANG_T, VANG_S = TIM((226, 170, 74)), TIM((164, 108, 46)), TIM((250, 212, 120)); TOI_ = TIM((26, 22, 32)); SANG_ = TIM((255, 226, 146)); SAT_ = TIM((58, 54, 66))
TDEN = toi(tho('tuong', KIM + 'dong_tuyet/ai/').crop((0, 12, 176, 128)), (.70, .67, .76), .25); TD_S = toi(TDEN, (1.30, 1.30, 1.28)); TD_T = toi(TDEN, (.72, .72, .78)); MATT = toi(D_LON, (.80, .78, .90)); TT2 = TT.crop((0, 0, 28, 28))
def tuyet_phu(m, x0, x1, z0, z1, y, day=.16, _f=tuyet_phu): _f(m, x0, x1, z0, z1, y, day)
def rang(m, xs, y, z0, z1, w=.72, h=1.0, tuyet=True):                                # răng tường
    for x in xs: hop6(m, x - w, x + w, y, y + h, z0, z1, TDEN); tuyet and tuyet_phu(m, x - w - .02, x + w + .02, z0 + .04, z1 - .04, y + h, .20)
def co_treo(m, x, ytren, z, tl=.92):                                                 # cờ dài thêu vàng treo mặt tường
    hop6(m, x - 1.45 * tl, x + 1.45 * tl, ytren + .02, ytren + .22, z + .34, z + .12, VANG); dun_khoi(m, CO_X, .07, x, ytren - CO_X.height * U * DOC * tl, z + .28, tl); [hop6(m, x + s * 1.5 * tl - .13, x + s * 1.5 * tl + .13, ytren - .06, ytren + .30, z + .40, z + .06, VANG_S) for s in (-1, 1)]
def cua_sang(m, x, y, z, w=.52, h=.62):                                              # ô cửa nhỏ sáng đèn
    hop6(m, x - w - .12, x + w + .12, y - .12, y + h + .12, z + .06, z - .02, VANG_T); hop6(m, x - w, x + w, y, y + h, z + .09, z, SANG_); [hop6(m, x + s * w / 2.6 - .04, x + s * w / 2.6 + .04, y, y + h, z + .12, z, VANG_T) for s in (-1, 1)]; hop6(m, x - w, x + w, y + h / 2 - .035, y + h / 2 + .035, z + .12, z, VANG_T)

# ---- ngói vàng, mái bốn phía có nóc, góc mái cong lên ----
def _ngoi():
    v, u = np.mgrid[0:96, 0:192]; r = np.random.default_rng(5); c = u % 8; h = v % 12; k = np.array((.74, .92, 1.08, 1.16, 1.10, .98, .84, .66))[c] * np.where(h < 1, .70, np.where(h < 3, 1.10, np.where(h > 10, .82, 1.))); o = np.kron(r.uniform(.90, 1.08, (8, 24)), np.ones((12, 8))); return Image.fromarray(np.dstack([(np.array((222., 158, 62)) * (k * o)[..., None]).clip(0, 255), np.full(k.shape, 255.)]).astype(np.uint8))
NGOI_V = _ngoi()
def mai_vang(m, w, d, y, h, noc=.55, cong=.5, x=0., z=0., tuyet=True, seed=1):
    vong = [(w, d, 0.), (w * .84, d * .70, .24 * h), (w * .70, d * .36, .62 * h), (w * noc, .10, h)]; n = 10; g = np.random.default_rng(seed)
    for i in range(4):
        P = np.zeros((4, n + 1, 3)); uv = np.zeros((4, n + 1, 2)); L = 0
        for r, (a, b, dy) in enumerate(vong):
            t = np.linspace(-1, 1, n + 1); len_ = (cong, .28 * cong, 0, 0)[r] * np.abs(t) ** 4; ru = (.22, .06, 0, 0)[r] * np.abs(t) ** 4
            if i % 2 == 0: s = 1 if i == 0 else -1; P[r, :, 0] = x + s * t * (a + ru); P[r, :, 2] = z + s * (b + ru); uv[r, :, 0] = 96 + t * a / U % 95 if a / U < 95 else 96 + t * 95
            else: s = 1 if i == 1 else -1; P[r, :, 0] = x + s * (a + ru); P[r, :, 2] = z - s * t * (b + ru); uv[r, :, 0] = 96 + t * min(95, b / U)
            if i % 2 == 0: uv[r, :, 0] = 96 + t * min(95, a / U)
            P[r, :, 1] = y + dy + len_; r and (L := L + math.hypot(dy - vong[r - 1][2], (vong[r - 1][1] - b) if i % 2 == 0 else (vong[r - 1][0] - a)) / U); uv[r, :, 1] = max(1, 95 - L)
        luoi(m, P, NGOI_V, uv)
        for j in range(n): a_, b_ = P[0, j], P[0, j + 1]; thanh(m, tuple(a_ + (0, -.10, 0)), tuple(b_ + (0, -.10, 0)), .20, .24, VANG_T)
        for r in range(3): thanh(m, tuple(P[r, -1] + (0, .06, 0)), tuple(P[r + 1, -1] + (0, .06, 0)), .22, .20, VANG)
        thanh(m, tuple(P[0, -1] + (0, .05, 0)), tuple(P[0, -1] + ((P[0, -1] - P[1, -1]) * .16) + (0, .42, 0)), .20, .20, VANG_S)
        if tuyet:
            for r in (0, 1):
                for j in range(n):
                    if g.random() < .62: c = (P[r, j] * .5 + P[r, j + 1] * .5) * .62 + (P[r + 1, j] + P[r + 1, j + 1]) * .19; e = g.uniform(.26, .48); tuyet_phu(m, c[0] - e, c[0] + e, c[2] + .26, c[2] - .26, c[1] - .02, .17)
    hop6(m, x - w * noc - .2, x + w * noc + .2, y + h - .08, y + h + .34, z + .22, z - .22, VANG); tuyet_phu(m, x - w * noc, x + w * noc, z + .24, z - .24, y + h + .34, .16); [hop6(m, x + s * (w * noc + .1) - .22, x + s * (w * noc + .1) + .22, y + h - .1, y + h + .86, z + .28, z - .28, VANG_S) for s in (-1, 1)]

# ---- tường ngoài: dựng một nửa đông rồi soi gương ----
m = M(at); XE = 66.
for s in (-1, 1):
    B = lambda a, b: sorted((s * a, s * b)); DO = np.linspace(XT + RT_ - .6, XE, 5)
    for a, b in zip(DO, DO[1:]):
        x0, x1 = B(a, b); hop6(m, x0, x1, -.05, HW, ZW0, ZW1, TDEN, MATT); hop6(m, x0, x1, HW - .55, HW - .28, ZW0 + .14, ZW0 - .1, TD_S); hop6(m, x0, x1, 0, .5, ZW0 + .22, ZW0 - .1, TD_S)
        hop6(m, x0, x1, HW, HW + .7, ZW0 + .04, ZW0 - .5, TDEN); hop6(m, x0, x1, HW, HW + .7, ZW1 + .5, ZW1, TDEN); tuyet_phu(m, x0, x1, ZW0 - .9, ZW1 + .9, HW - .02, .10)
        rang(m, [x0 + (x1 - x0) * (i + .5) / 6 for i in range(6)], HW + .7, ZW0 + .04, ZW0 - .5); rang(m, [x0 + (x1 - x0) * (i + .5) / 6 for i in range(6)], HW + .7, ZW1 + .5, ZW1, tuyet=False)
    for i, x in enumerate((24, 32, 48, 58)):                                         # trụ tường
        x *= s; hop6(m, x - 1.1, x + 1.1, 0, HW + .3, ZW0 + .62, ZW0 - .3, TD_S); hop6(m, x - 1.3, x + 1.3, HW + .3, HW + .62, ZW0 + .8, ZW0 - .5, TDEN); tuyet_phu(m, x - 1.3, x + 1.3, ZW0 + .82, ZW0 - .5, HW + .62, .26)
    for x in (18, 21.2, 28, 36): (s > 0 and x > 30) or co_treo(m, s * x, HW - .7, ZW0 + .06, .84)
    for x in (24.6, 40): cua_sang(m, s * x + 1.8 * s, 3.0, ZW0 + .02)
    # bệ thấp chân tường, trên đặt đuốc; đông chừa chỗ cổng sau
    for a, b in ([(XT + RT_ + .2, 26), (26, 37.6), (44.0, 56), (56, XE)] if s > 0 else [(XT + RT_ + .2, 26), (26, 38), (38, 50), (50, XE)]):
        x0, x1 = B(a, b); hop6(m, x0, x1, 0, 1.15, ZW0 + 1.8, ZW0, TDEN, MATT); hop6(m, x0, x1, 1.15, 1.32, ZW0 + 1.9, ZW0 + 1.3, TD_S); n = max(1, round((b - a) / 4)); rang(m, [x0 + (x1 - x0) * (i + .5) / n for i in range(n)], 1.32, ZW0 + 1.86, ZW0 + 1.34, .6, .5); tuyet_phu(m, x0 + .1, x1 - .1, ZW0 + 1.1, ZW0 + .1, 1.13, .12)
MH['tuong_ngoai'] = m

# ---- tháp cổng: thân choãi chân, vọng lâu sáng đèn, mái vàng ----
HTH = 8.0; m = M(at); zt, dz = 2.4, 4.0
q = [(RT_, dz, 0.), (RT_ * .93, dz * .93, 1.5), (RT_ * .80, dz * .82, HTH)]
for (a0, b0, y0), (a1, b1, y1) in zip(q, q[1:]):
    F = lambda x0, x1, w: lat2(TDEN, w / U, (y1 - y0) * .839 / U); mat_ = TD_S if y0 == 0 else TDEN
    _qa(m, lat2(mat_, 2 * a0 / U, (y1 - y0) * .839 / U), (-a0, y0, zt + b0), (a0, y0, zt + b0), (a1, y1, zt + b1), (-a1, y1, zt + b1), _nm(0, b0 - b1, y1 - y0))
    _qa(m, lat2(mat_, 2 * a0 / U, (y1 - y0) * .839 / U), (a0, y0, zt - b0), (-a0, y0, zt - b0), (-a1, y1, zt - b1), (a1, y1, zt - b1), _nm(0, b0 - b1, y0 - y1))
    for s in (-1, 1): P = [(s * a0, y0, zt + s * b0), (s * a0, y0, zt - s * b0), (s * a1, y1, zt - s * b1), (s * a1, y1, zt + s * b1)]; _qa(m, lat2(mat_, 2 * b0 / U, (y1 - y0) * .839 / U), *P, _nm(s * (y1 - y0), a0 - a1, 0))
hop6(m, -RT_ - .12, RT_ + .12, 0, .42, zt + dz + .12, zt - dz - .12, TD_S)
for sx in (-1, 1): thanh(m, (sx * (RT_ * .93 - .05), 1.5, zt + dz * .93), (sx * (RT_ * .80 - .05), HTH, zt + dz * .82), .46, .3, TD_S)
for x_, w_ in ((-2.6, .8), (.3, 1.1), (2.6, .7)): tuyet_phu(m, x_ - w_, x_ + w_, zt + dz * .96, zt + dz * .90, 1.5, .24)
a, b = RT_ * .80 + .35, dz * .82 + .35; hop6(m, -a, a, HTH, HTH + .4, zt + b, zt - b, TD_S, MATT)
for s in (-1, 1): hop6(m, -a, a, HTH + .4, HTH + .9, zt + s * (b - .22) + .22, zt + s * (b - .22) - .22, TDEN); hop6(m, s * (a - .22) - .22, s * (a - .22) + .22, HTH + .4, HTH + .9, zt + b, zt - b, TDEN)
rang(m, np.linspace(-a + .6, a - .6, 4), HTH + .9, zt + b, zt + b - .44, .5, .6); [rang(m, (s * (a - .22),), HTH + .9, zt + e + .5, zt + e - .5, .22, .6) for s in (-1, 1) for e in (-1.6, .8)]
[hop6(m, s * (a - .3) - .42, s * (a - .3) + .42, HTH + .5, HTH + 1.75, zt + b + .1, zt + b - .74, VANG_T) for s in (-1, 1)]; [tuyet_phu(m, s * (a - .3) - .44, s * (a - .3) + .44, zt + b + .12, zt + b - .76, HTH + 1.75, .22) for s in (-1, 1)]
y0 = HTH + .4; h = 2.5; hop6(m, -2.35, 2.35, y0, y0 + h, zt + 1.7, zt - 1.7, GO_X); [hop6(m, x - .17, x + .17, y0, y0 + h, zt + 1.82, zt + 1.5, GO_S) for x in (-2.3, -.8, .8, 2.3)]; hop6(m, -2.5, 2.5, y0 + h - .25, y0 + h, zt + 1.86, zt - 1.86, GO_X)
[cua_sang(m, x, y0 + .85, zt + 1.72, .5, .95) for x in (-1.55, 0, 1.55)]; mai_vang(m, 3.9, 3.2, y0 + h + .05, 2.1, .52, .62, 0, zt, seed=3)
co_treo(m, 0, 6.7, zt + dz * .90 + .02, 1.0); MH['thap_cong'] = m; YTHAP = y0 + h + 2.1
# ---- cánh cổng: gỗ đinh đồng nẹp vàng, đầu sư tử ngậm vòng; mở chếch ra phía sân ----
def _su_tu():
    n = 27; v, u = np.mgrid[0:n + 13, 0:n]; r = np.hypot(u - 13, v - 13); t = np.arctan2(v - 13, u - 13); o = np.zeros((n + 13, n, 4), np.uint8); bom = 11.2 + 1.5 * np.sin(t * 9)
    o[r < bom] = (176, 116, 44, 255); o[r < bom - 1.6] = (222, 164, 68, 255); o[(r < bom - 1.6) & (np.sin(t * 9) < -.5) & (r > 7)] = (188, 128, 50, 255); o[r < 7.4] = (244, 200, 104, 255); o[(np.abs(np.abs(u - 13) - 3.2) < 1.3) & (np.abs(v - 11.2) < 1.2)] = (70, 34, 24, 255); o[(np.abs(u - 13) < 2.6) & (np.abs(v - 14.6) < 1.4)] = (178, 112, 42, 255); o[(np.abs(u - 13) < 4) & (np.abs(v - 17.6) < 1.1)] = (74, 36, 24, 255)
    k = np.hypot((u - 13) / 1.0, (v - 28)); o[(k < 9.2) & (k > 6.0) & (v > 18)] = (246, 206, 112, 255); o[(k < 7.0) & (k > 6.0) & (v > 18)] = (160, 104, 40, 255); return Image.fromarray(o)
def _canh():
    t = aH_('cua_dong'); a = np.array(t.convert('RGBA')); a = np.array(toi(Image.fromarray(a), (.86, .80, .80))); a = a[8:-8, 5:-5]; H, W = a.shape[:2]; a[a[..., 3] < 128] = (60, 34, 30, 255); a[..., 3] = 255; e = 4; v = np.array((226, 170, 74, 255)); v2 = np.array((150, 98, 42, 255))
    a[:e], a[-e:], a[:, :e], a[:, -e:] = v, v, v, v; a[e:e + 1, e:-e] = a[-e - 1:-e, e:-e] = v2; a[e:-e, e:e + 1] = a[e:-e, -e - 1:-e] = v2; return Image.fromarray(a.astype(np.uint8))
CANH_, SU = _canh(), _su_tu(); WC, HC = 4.3, 6.6; m = M(at); im = CANH_.resize((round(WC / U), round(HC * .839 / U)), 0)
for z_, n_ in ((.17, 1), (-.17, -1)): p = [(0, .05, z_), (WC, .05, z_), (WC, HC, z_), (0, HC, z_)]; _qa(m, im, *(p if n_ > 0 else (p[1], p[0], p[3], p[2])), (0, 0, n_))
hop6(m, 0, WC, HC, HC + .16, .24, -.24, VANG); hop6(m, WC - .02, WC + .12, .05, HC, .22, -.22, VANG); hop6(m, -.1, .06, 0, HC + .1, .22, -.22, VANG_T); tuyet_phu(m, .1, WC, .24, -.24, HC + .16, .14)
[(hop6(m, .1, WC, y_, y_ + .26, .23, -.23, VANG_T)) for y_ in (1.0, 5.3)]; tl = 1.12
for z_ in (.40, -.20): dun_khoi(m, SU, .18, WC * .56, 3.1, z_, tl, sau=True)
MH['canh_t'] = m; m2 = M(at); m2.v = [np.array((-p[0], p[1], p[2])) for p in m.v]; m2.n = [(-n_[0], n_[1], n_[2]) for n_ in m.n]; m2.t = list(m.t)
for i in range(0, len(m2.v), 3): m2.v[i + 1], m2.v[i + 2] = m2.v[i + 2], m2.v[i + 1]; m2.n[i + 1], m2.n[i + 2] = m2.n[i + 2], m2.n[i + 1]; m2.t[i + 1], m2.t[i + 2] = m2.t[i + 2], m2.t[i + 1]
MH['canh_d'] = m2
m = M(at); hop6(m, -.42, .42, 0, 7.2, .42, -.42, TD_S); [hop6(m, -.50, .50, y_, y_ + .3, .50, -.50, VANG) for y_ in (.1, 2.4, 4.8, 6.9)]; hop6(m, -.56, .56, 7.2, 7.5, .56, -.56, TDEN); tuyet_phu(m, -.58, .58, .58, -.58, 7.5, .3); thanh(m, (0, 5.7, .4), (0, 5.7, 1.05), .14, .14, VANG_T); den_treo(m, 0, 5.62, .95, 1.0); MH['tru_cong'] = m
# ---- hào cọc nhọn ----
for j in range(3):
    m = M(at); g = np.random.default_rng(70 + j)
    for i in range(7):
        x = -3 + i + g.uniform(-.25, .25); z = g.uniform(-1.6, 1.4); L = g.uniform(2.2, 2.9); A = (x, -.2, z); e = (g.uniform(-.35, .35), L * .72, -L * .62); B = tuple(np.add(A, e)); mid = tuple(np.add(A, np.array(e) * .78)); thanh(m, A, mid, .30, .30, GO_S, DAU)
        for k in range(4):
            t0, t1 = k * math.pi / 2, (k + 1) * math.pi / 2; r = .17; f = lambda t: (mid[0] + r * math.cos(t), mid[1] + r * .5 * math.sin(t), mid[2] + r * math.sin(t)); a_, b_ = f(t0), f(t1); n_ = _nm(math.cos((t0 + t1) / 2), .4, math.sin((t0 + t1) / 2)); ax, ay = at.patch(TIM((196, 160, 118))); m.v += [np.array(a_), np.array(B), np.array(b_)]; m.t += [(ax + 1, ay + 1), (ax + 8, ay + 14), (ax + 14, ay + 1)]; m.n += [n_] * 3
    thanh(m, (-3.4, .5, .3), (3.4, .62, .1), .20, .20, GO_X, DAU); MH[f'coc_nhon_{j}'] = m
# ---- tường kè nam của sân, có đuốc ----
m = M(at)
for s in (-1, 1):
    B = lambda a, b: sorted((s * a, s * b)); DO = [BX + .95, 14, 24, 34, 44, 55, 66]
    for a, b in zip(DO, DO[1:]):
        x0, x1 = B(a, b); hop6(m, x0, x1, -HT - .05, .85, ZK0, ZK1, TDEN, TD_S); hop6(m, x0, x1, -.42, -.12, ZK0 + .16, ZK0 - .1, TD_S); hop6(m, x0, x1, -HT, -HT + .7, ZK0 + .26, ZK0 - .1, TD_S); n = max(2, round((b - a) / 3.2)); rang(m, [x0 + (x1 - x0) * (i + .5) / n for i in range(n)], .85, ZK0 + .06, ZK1 - .02, .82, .62); tuyet_phu(m, x0 + .05, x1 - .05, ZK0 - .1, ZK1 + .1, .84, .10)
    for x in (15.5, 25, 35.5, 46): x *= s; hop6(m, x - 1.0, x + 1.0, -HT, .4, ZK0 + .7, ZK0 - .2, TD_S); hop6(m, x - 1.15, x + 1.15, .4, .7, ZK0 + .86, ZK0 - .2, TDEN); tuyet_phu(m, x - 1.15, x + 1.15, ZK0 + .88, ZK0 + .1, .7, .24)
    for x in (12.2, 20, 30): co_treo(m, s * x, -.55, ZK0 + .06, .74)
MH['tuong_ke_nam'] = m
# ---- bậc lớn, hai lan can thẳng có trụ vàng treo đèn ----
m = M(at); cau_thang(m, 2 * BX - .2, HT, ZB0 - ZB1, toi(D_LON, (.92, .90, 1.0)), toi(D_LON, (.52, .50, .62)), TDEN, TD_S, w_ma=1.0, h_ma=.55, h_bac=.36)
for s in (-1, 1):
    x = s * (BX + .4); L = ZB0 - ZB1
    for f in (0., .36, .72, 1.0):
        z_, y_ = -L * f + (.1 if f == 0 else 0), HT * f; hop6(m, x - .55, x + .55, max(0, y_ - 1), y_ + 1.7, z_ + .55, z_ - .55, TD_S); [hop6(m, x - .62, x + .62, y_ + a_, y_ + a_ + .22, z_ + .62, z_ - .62, VANG) for a_ in (.55, 1.48)]; hop6(m, x - .72, x + .72, y_ + 1.7, y_ + 1.95, z_ + .72, z_ - .72, VANG_T); f and tuyet_phu(m, x - .74, x + .74, z_ + .74, z_ - .74, y_ + 1.95, .28)
    thanh(m, (x, .95, 0), (x, HT + .95, -L), .34, .24, VANG)
    hop6(m, x - .46, x + .46, 2.1, 2.3, .46, -.46, VANG_T); hop6(m, x - .36, x + .36, 2.3, 3.25, .36, -.36, SANG_); [hop6(m, x + a_ * .38 - .07, x + a_ * .38 + .07, 2.3, 3.25, b_ * .38 + .07, b_ * .38 - .07, VANG_T) for a_ in (-1, 1) for b_ in (-1, 1)]; hop6(m, x - .54, x + .54, 3.25, 3.42, .54, -.54, VANG); hop6(m, x - .3, x + .3, 3.42, 3.66, .3, -.3, VANG_T); tuyet_phu(m, x - .5, x + .5, .5, -.5, 3.42, .16)
MH['bac_lon'] = m
# ---- cổng sau ra Hẻm Băng Lăng: khối đá nhỏ, vòm viền vàng ----
m = M(at); [hop6(m, *sorted((s * 1.45, s * 3.2)), 0, 4.3, 1.9, -1.6, TDEN, MATT) for s in (-1, 1)]; hop6(m, -1.6, 1.6, 3.1, 4.3, 1.9, -1.6, TDEN, MATT); hop6(m, -1.5, 1.5, 0, 3.4, -.6, -1.6, TOI_); hop6(m, -3.35, 3.35, 4.0, 4.3, 2.05, -1.7, TD_S)
rang(m, (-2.6, -.9, .9, 2.6), 4.3, 2.0, 1.4, .55, .75); [hop6(m, s * 3.0 - .4, s * 3.0 + .4, 4.4, 5.3, 2.1, 1.3, VANG_T) for s in (-1, 1)]
for s in (-1, 1): _qa(m, lat2(TDEN, 40, 60), *[((s * 1.45), y_, z_) for y_, z_ in ((0, 1.9 if s > 0 else -.6), (0, -.6 if s > 0 else 1.9), (3.1, -.6 if s > 0 else 1.9), (3.1, 1.9 if s > 0 else -.6))], (-s, 0, 0))
ts = np.linspace(0, math.pi, 13); PV = [(1.55, 0, 1.96)] + [(1.55 * math.cos(t), 1.75 + 1.45 * math.sin(t), 1.96) for t in ts] + [(-1.55, 0, 1.96)]
for A_, B_ in zip(PV, PV[1:]): thanh(m, A_, B_, .34, .30, VANG)
for a_, b_ in zip(PV[1:-1], PV[2:-1]): hop6(m, *sorted((a_[0], b_[0])), min(a_[1], b_[1]), 3.3, 1.92, 1.6, TDEN)
[den_treo(m, s * 2.3, 2.6, 2.15, .85) for s in (-1, 1)]; MH['cong_sau'] = m
# ---- đuốc vàng, chậu lửa lớn, cọc cờ ----
def bat(m, y, r, x=0., z=0.): tien(m, [(r * .35, y), (r * .62, y + .10), (r, y + .46), (r * 1.06, y + .60), (r * .9, y + .62)], VANG, 14, 40, x, z); tien(m, [(.02, y + .52), (r * .9, y + .56)], TIM((60, 34, 28)), 14, 40, x, z)
m = M(at); hop6(m, -.30, .30, 0, .22, .30, -.30, VANG_T); hop6(m, -.13, .13, .2, .7, .13, -.13, VANG); bat(m, .62, .50); MH['duoc'] = m; YD = 1.2
m = M(at); hop6(m, -1.05, 1.05, 0, .55, 1.05, -1.05, TD_S); hop6(m, -.72, .72, .55, 1.25, .72, -.72, TDEN); hop6(m, -.86, .86, 1.25, 1.42, .86, -.86, VANG_T); tuyet_phu(m, -1.05, -.5, 1.0, .2, .55, .2); y_ = 1.40; tien(m, [(.5, y_), (.9, y_ + .16), (1.38, y_ + .72), (1.5, y_ + .95), (1.3, y_ + 1.0)], VANG, 18, 40); tien(m, [(.02, y_ + .80), (1.3, y_ + .88)], TIM((64, 34, 26)), 18, 40)
for i in range(6): t = i * math.pi / 3; hop6(m, 1.30 * math.sin(t) - .13, 1.30 * math.sin(t) + .13, y_ + .25, y_ + .95, 1.30 * math.cos(t) + .13, 1.30 * math.cos(t) - .13, VANG_S)
MH['chau_vang'] = m; YCV = y_ + .95
m = M(at); hop6(m, -.62, .62, 0, .4, .62, -.62, TD_S); hop6(m, -.42, .42, .4, .75, .42, -.42, VANG_T); hop6(m, -.13, .13, .7, 6.9, .13, -.13, GO_S); hop6(m, -1.35, 1.35, 6.2, 6.42, .16, -.16, VANG); dun_khoi(m, CO_X, .07, 0, 6.2 - CO_X.height * U * DOC * .90, .26, .90); tien(m, [(.12, 6.9), (.26, 7.05), (.18, 7.3), (.04, 7.6)], VANG_S, 10, 40); [hop6(m, s * 1.35 - .14, s * 1.35 + .14, 6.1, 6.55, .2, -.2, VANG_S) for s in (-1, 1)]; tuyet_phu(m, -.6, .6, .6, .2, .4, .16); MH['coc_co'] = m
# ---- bia đá nhỏ chôn mũi thương gãy, lao cắm, xác bờ rào gỗ ngoài chiến trường ----
for j in range(4):
    m = M(at); g = np.random.default_rng(90 + j); a_, b_ = g.uniform(-.8, .8), g.uniform(-.5, .3); L = g.uniform(1.7, 2.6); thanh(m, (0, -.2, 0), (a_, L, b_), .13, .13, (GO_S, SAT_)[j % 2])
    if j < 3: thanh(m, (a_, L, b_), (a_ * 1.22, L + .5, b_ * 1.2), .20, .07, TIM((150, 146, 164)))
    if j == 0: thanh(m, (.5, -.1, .3), (-.3, 1.5, -.2), .13, .13, GO_S)
    MH[f'lao_{j}'] = m
m = M(at); g = np.random.default_rng(5)
for i in range(4): x = -1.8 + i * 1.2; thanh(m, (x - .5, -.1, .5), (x + .5, 1.7 + g.uniform(-.3, .3), -.5), .2, .2, GO_S, DAU); thanh(m, (x + .5, -.1, .5), (x - .5, 1.6 + g.uniform(-.3, .3), -.5), .2, .2, GO_S, DAU)
thanh(m, (-2.6, .85, 0), (2.6, .75, 0), .22, .22, GO_X, DAU); MH['cu_ma'] = m
# ---- vách: đá đen tím viền chiến trường; đá đen phủ tuyết hai bên sân và trại, đông có thác băng ----
_ct = open(os.path.join(here, 'kim_chien_truong_co_do.py'), encoding='utf8').read(); aK = lambda k: Image.open(KIM + k + '.png').convert('RGBA')
if 'lum' not in globals(): lum = lambda a: a[..., :3] @ np.array([.3, .59, .11])
CS = .839; _tt0 = TT; TT = lat2(TUYET, 640, 200)
exec(_ct[_ct.index("_v = aK('lang_tho_mo/ai/vach_da')"):_ct.index('def chan_da(')], globals())
def dan_tuyet(k, ds, y0=0., chan=True):                                               # đá khối đội tuyết, băng rủ quanh mép
    m = M(at); DA_MEP.setdefault(k, []); [(khoi_da_(m, x, z, r * 1.12, r * .82, h, y0, seed=int(g.integers(1 << 30)), chan=chan and i < 40), DA_MEP[k].append((x, z, r * 1.06))) for i, (x, z, r, h) in enumerate(ds)]; MH[k] = m
def dan_da(k, VC, ds, y0=0., phu=True):
    m = M(at); DA_MEP.setdefault(k, []); [(VC.cot(m, x, z, r, h, y0 - .1, phu and h < 6), DA_MEP[k].append((x, z, r))) for x, z, r, h in ds]; MH[k] = m
DA_MEP = {}; g = np.random.default_rng(22); VD = Vach(VTD, DINHD, 21); VTR_ = [van_da(Image.open(G + '/gen_ai/ban_do/hoa/phuong_hoang_son/ai/vach_2.png').convert('RGBA'), (38, 36, 52), (74, 72, 96), (122, 122, 150), .9)]; VS = Vach(VTR_, (206., 212, 234), 33); J = lambda a: g.uniform(-a, a)
ds = [];
for s in (-1, 1):
    for z in np.arange(-50, -9.6, 2.9): ds += [(s * (47.4 + J(.8)), z + J(.5), g.uniform(1.4, 2.1), g.uniform(1.4, 3.2)), (s * (51 + J(.8)), z + J(.6), g.uniform(2, 2.8), g.uniform(3, 5.2))]
MH_ = [d for d in ds if d[0] < 0]; dan_da('da_tay', VD, MH_); dan_da('da_dong', VD, [d for d in ds if d[0] > 0])
ds = [(s * x, -52.4 - .05 * x + J(.5), g.uniform(1.4, 2.2), g.uniform(1.2, 2.6)) for s in (-1, 1) for x in np.arange(6.6, 49, 3.1)] + [(s * (x + 1), -56.6 + J(.8), g.uniform(2, 3), g.uniform(2.4, 5)) for s in (-1, 1) for x in np.arange(8, 58, 4.4)] + [(s * x, -66 + J(3), g.uniform(2.6, 4.4), g.uniform(4, 9)) for s in (-1, 1) for x in np.arange(15, 66, 8)]
dan_da('da_bac', VD, ds)
for k, s in (('vach_tay', -1), ('vach_dong', 1)):                                      # vách tuyết: từ mặt trại vượt lên quá sân tường
    ds = [(s * (46.9 + J(.6) + (1.6 if z < 34 else 0) - (.09 * (z - 34) if z > 34 else 0)), z, g.uniform(1.6, 2.3), g.uniform(2.6, 4.6) if z > 30 else g.uniform(5.2, 7.4)) for z in np.arange(23.4, 53, 3.4)] + [(s * (51 + J(.6)), z, g.uniform(2.2, 3), g.uniform(7.4, 10) - .10 * max(0, z - 26)) for z in np.arange(22.6, 56, 4.0)] + [(s * (56.4 + J(.8)), z, g.uniform(2.8, 3.8), g.uniform(10, 13.4) - .12 * max(0, z - 26)) for z in np.arange(21, 58, 5.2)]
    dan_tuyet(k, ds, -HT)
ds = [(-(48.2 + J(.5)), z, g.uniform(1.5, 2.1), g.uniform(1.8, 3.6)) for z in np.arange(7.6, 20, 2.7)] + [(-(52.4 + J(.6)), z, g.uniform(2, 2.8), g.uniform(4, 6.4)) for z in np.arange(6.4, 21, 3)] + [(-(58 + J(.6)), z, 3.2, g.uniform(7, 9)) for z in np.arange(6, 22, 4)]
dan_tuyet('vach_san_tay', ds); ds = [(x + J(.4), z + J(.3), g.uniform(1.4, 2.1), h) for x, z, h in ((47.4, 9.0, 2.2), (50.6, 8.6, 3.8), (54.6, 9.0, 5.0), (59.4, 9.4, 6), (64, 9.6, 7), (48.4, 19.0, 1.5), (52, 19.2, 2.2), (56.6, 19.8, 3.0), (62, 19.6, 4))]
dan_tuyet('vach_san_dong', ds)
ds = [(s * x, 53.8 + J(.5), g.uniform(1.2, 1.8), g.uniform(.8, 1.7)) for s in (-1, 1) for x in np.arange(6.8, 46, 4.6)]; dan_tuyet('da_nam', ds, -HT)
def bang_anh(w, h, c0, c1, seed, k=.07): g_ = np.random.default_rng(seed); t = np.linspace(0, 1, h)[:, None]; q = nd.gaussian_filter(g_.standard_normal((h, w)), (6, .8)); q = q / q.std(); a = (np.array(c0, float) * (1 - t[..., None]) + np.array(c1, float) * t[..., None]) * (1 + k * np.round(q * 1.4))[..., None]; return Image.fromarray(np.dstack([a.clip(0, 255), np.full((h, w), 255.)]).astype(np.uint8))
NHU = [bang_anh(24, 60, c1, c0, 30 + i) for i, (c0, c1) in enumerate((((120, 176, 226), (226, 244, 254)), ((92, 152, 212), (206, 234, 252)), ((150, 200, 238), (240, 250, 255))))]
m = M(at); g_ = np.random.default_rng(5)                                               # thác băng: nhiều nhũ băng dài chúc xuống dọc vách đông
for z0, x0, yt, n in ((25.0, 45.2, .6, 26), (32.0, 44.8, -1.2, 22), (38.6, 44.4, -2.2, 18)):
    for i in range(n): z = z0 + g_.uniform(-1.9, 1.9); L = g_.uniform(1.8, 4.6); r = g_.uniform(.10, .24); x = x0 + g_.uniform(-.7, .5); y = yt + g_.uniform(-.9, .5); tien(m, [(.012, y - L), (r * .34, y - L * .66), (r * .72, y - L * .30), (r, y + .06), (.02, y + .3)], NHU[i % 3], 7, 24, x, z)
MH['thac_bang'] = m
m = M(at); duong_ray(m, RAY, GO_S, SAT_); MH['ray'] = m
TT = _tt0
m = M(at); mai_vang(m, 3.55, 3.55, 10.02, 4.3, .10, .5, seed=9); hop6(m, -.12, .12, 14.2, 15.9, .12, -.12, GO_S); tien(m, [(.05, 15.8), (.2, 15.95), (.05, 16.3)], VANG_S, 8, 40); MH['mai_choi'] = m
moc('do'); print('thap cao', round(YTHAP, 2))
