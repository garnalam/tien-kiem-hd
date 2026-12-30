# Phần đồ 3D của tools/thuy_lien_hoa_tran.py: bốn căn nhà, miếu, xưởng thuyền, giàn phơi sen, thuyền, cột đèn, giỏ, sen, cây.
# ======================== chất liệu ========================
LAM_G = toi(moc_mai.NGT, (1.34, 1.20, 1.02), .30); moc_mai.NGT = LAM_G; moc_mai.NOC = toi(moc_mai.NOC, (1.5, 1.36, 1.14), .35); moc_mai.NOC_N = moc_mai.NOC.rotate(90, expand=True); NOC, NOC_N = moc_mai.NOC, moc_mai.NOC_N
XAM_G = toi(LAM_G, (1.10, 1.06, .92), .75); NOC_X = toi(NOC_N, (.95, .95, .86), .7)
def reu_(im, seed, day=.30):
    a = np.array(im).astype(float); h, w = a.shape[:2]; r_ = np.random.default_rng(seed); n = nd.gaussian_filter(r_.standard_normal((h, w)), 9); n /= n.std(); n2_ = nd.gaussian_filter(r_.standard_normal((h, w)), 1.6); n2_ /= n2_.std(); s = n + .5 * n2_ + 1.1 * (np.arange(h) / h)[:, None] > 1.5 + day; L = lum(a) / 90.
    a[s, :3] = (np.array((112., 138, 58)) * (.55 + .55 * L[..., None]))[s]; return Image.fromarray(a.clip(0, 255).astype(np.uint8))
def vua(seed, w=256, h=96):                                                                    # tường vôi trắng ngà, loang nhẹ
    r_ = np.random.default_rng(seed); n = np.kron(r_.standard_normal((h // 4 + 1, w // 4 + 1)), np.ones((4, 4)))[:h, :w] * .014 + nd.gaussian_filter(r_.standard_normal((h, w)), 8) * .35; a = np.array((236., 226, 212)) * (1 + n)[..., None]; a[-26:] *= np.linspace(1, .90, 26)[:, None, None]
    for _ in range(12): x, y = r_.integers(4, w - 12), r_.integers(4, h - 6); a[y, x:x + r_.integers(3, 9)] *= .84
    return Image.fromarray(np.dstack([a.clip(0, 255), np.full((h, w), 255)]).astype(np.uint8))
VUA = vua(1); VAN_X = toi(VAN_S, (.98, .94, .90), .42); GO_N = toi(GO_X, (.92, .86, .84)); TOI_N = phang((46, 34, 34)); KEM = phang((240, 230, 208)); XANH = phang((104, 140, 200))
def lat3(im, w, h): return lat2(im, max(1, w), max(1, h))
def ve_cua(w, h, kin=False, mau=(126, 82, 54)):
    im = Image.new('RGBA', (w, h), (44, 32, 32, 255)); D = ImageDraw.Draw(im); t = tuple(int(v * .62) for v in mau); s_ = tuple(int(min(255, v * 1.25)) for v in mau)
    if not kin: D.rectangle([w * .3, h * .55, w * .7, h * .62], fill=(84, 56, 42, 255)); D.rectangle([w * .34, h * .62, w * .39, h - 1], fill=(70, 46, 36, 255)); D.rectangle([w * .61, h * .62, w * .66, h - 1], fill=(70, 46, 36, 255)); D.rectangle([0, h - 6, w, h], fill=(96, 66, 48, 255)); D.ellipse([w * .44, h * .46, w * .56, h * .55], fill=(224, 190, 120, 255))
    for x0, x1 in (((0, w // 2 - 1), (w // 2, w - 1)) if kin else ((0, round(w * .22)), (w - 1 - round(w * .22), w - 1))):
        D.rectangle([x0, 0, x1, h - 1], fill=(*mau, 255), outline=(*t, 255)); k = x1 - x0
        for x in range(x0 + 4, x1 - 2, 5): D.line([(x, 4), (x, h * .52)], fill=(*t, 255))
        for y in range(6, int(h * .52), 7): D.line([(x0 + 2, y), (x1 - 2, y)], fill=(*t, 255))
        D.rectangle([x0 + 2, h * .56, x1 - 2, h * .92], outline=(*t, 255), fill=(*s_, 255)); D.line([(x0 + 4, h * .58), (x1 - 4, h * .58)], fill=(255, 220, 170, 90))
    return im
def ve_so(w, h, tron=False, chop=False):
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); D = ImageDraw.Draw(im); K, T_, S_ = (122, 80, 52, 255), (74, 48, 36, 255), (166, 116, 78, 255)
    if tron:
        D.ellipse([0, 0, w - 1, h - 1], fill=T_); D.ellipse([1, 1, w - 2, h - 2], fill=K); D.ellipse([5, 5, w - 6, h - 6], fill=(255, 226, 168, 255), outline=T_); mk_ = Image.new('L', (w, h)); ImageDraw.Draw(mk_).ellipse([6, 6, w - 7, h - 7], fill=255); g = Image.new('RGBA', (w, h)); d2 = ImageDraw.Draw(g)
        for x in range(w // 2 - 27, w, 9): d2.rectangle([x, 0, x + 1, h], fill=K); d2.rectangle([0, x, w, x + 1], fill=K)
        im.paste(g, (0, 0), Image.fromarray(np.minimum(np.array(mk_), np.array(g)[..., 3]))); return im
    D.rectangle([0, 0, w - 1, h - 1], fill=K, outline=T_); D.rectangle([4, 4, w - 5, h - 5], fill=(70, 50, 44, 255) if chop else (250, 214, 150, 255))
    if chop: [D.rectangle([5, y, w - 6, y + 2], fill=(118, 96, 82, 255)) for y in range(6, h - 6, 5)]; D.rectangle([w // 2 - 2, 4, w // 2 + 1, h - 5], fill=K); return im
    for x in range(4, w - 4, 8): D.rectangle([x, 4, x + 1, h - 5], fill=T_)
    for y in range(4, h - 4, 9): D.rectangle([4, y, w - 5, y + 1], fill=T_)
    D.line([(0, 0), (w - 1, 0)], fill=S_); return im
def bong_sen(w):                                                                               # hoa sen in trắng trên vải: vẽ cánh, không có chữ
    k = 6; im = Image.new('L', (w * k, w * k)); D = ImageDraw.Draw(im); c_, by_ = w * k / 2, w * k * .74
    for g_, l, b in ((-74, .44, .10), (74, .44, .10), (-50, .52, .12), (50, .52, .12), (-25, .60, .13), (25, .60, .13), (0, .66, .14)):
        t = np.linspace(0, 1, 24); a = math.radians(g_); hx = b * w * k * np.sin(math.pi * t ** .8); X = np.concatenate([-hx, hx[::-1]]); Y = np.concatenate([t, t[::-1]]) * l * w * k; Q = [(c_ + x * math.cos(a) + y * math.sin(a), by_ + x * math.sin(a) - y * math.cos(a)) for x, y in zip(X, Y)]; D.polygon(Q, fill=255); D.line(Q + Q[:1], fill=0, width=k)
    D.line([(c_ - w * k * .4, by_ + k * 2), (c_ + w * k * .4, by_ + k * 2)], fill=255, width=k); return im.resize((w, w), Image.LANCZOS)
def rem(w, h, nen_=(104, 142, 204), vien=(232, 238, 248), hoa=34):
    a = np.zeros((h, w, 4)); a[...] = (*nen_, 255); x = np.arange(w); a[..., :3] *= (1 + .07 * np.sin(x * .32) + .04 * np.sin(x * .11 + 1))[None, :, None]; a[2:5, 3:-3, :3] = vien; a[h - 9:h - 7, 3:-3, :3] = vien; a[3:h - 7, 3:5, :3] = vien; a[3:h - 7, w - 5:w - 3, :3] = vien
    b = np.array(bong_sen(hoa)).astype(float)[..., None] / 255; X, Y = (w - hoa) // 2, max(4, (h - 6 - hoa) // 2); a[Y:Y + hoa, X:X + hoa, :3] = a[Y:Y + hoa, X:X + hoa, :3] * (1 - b) + np.array((246, 248, 252)) * b; a[h - 3:, (x % 14) < 3] = 0; a[:, [0, -1], :3] *= .7
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))
def treo_vai(m, im, x, yt, z, w, g=.3):                                                        # tấm vải treo, đung đưa theo gió, thấy cả hai mặt
    hh = im.height / im.width * w * DOC; i0 = len(m.v); C = 5; P = np.zeros((4, C, 3)); uv = np.zeros((4, C, 2))
    for i, v in enumerate(np.linspace(1, 0, 4)):
        for j, u in enumerate(np.linspace(0, 1, C)): P[i, j] = (x + (u - .5) * w, yt - v * hh, z + .05 * math.sin(u * 9) * v); uv[i, j] = (.5 + u * (im.width - 1), v * (im.height - .5))
    luoi(m, P, im, uv); luoi(m, P[:, ::-1] - np.array((0, 0, .03)), im, uv[:, ::-1]); vai_rung(m, i0, lambda p: g * max(0, yt - p[1]) / hh)
def soc_vai(w, h, gap): a = np.zeros((h, w, 4)); a[...] = (242, 234, 214, 255); x = np.arange(w); a[..., :3] *= (1 + .03 * np.sin(x * .5))[None, :, None]; [a.__setitem__((slice(None), slice(g, g + d)), (104, 138, 200, 255)) for g, d in gap]; return Image.fromarray(a.astype(np.uint8))

# ======================== mái đầu hồi quay ra trước: sống mái chạy từ trước ra sau ========================
def mai_doc(m, xc, W, zb, zf, ye, RH, NG=None, NO=None, seed=0, reu=False):
    NG, NO = NG or LAM_G, NO or NOC_N; hw = W / 2; n = 9; T = np.linspace(0, 1, n); vuot = lambda z: .34 * max(0, (z - zf + 2.) / 2.) ** 2; cao = lambda t: ye + RH * (.60 * (1 - t) + .40 * (1 - t) ** 2) + .30 * max(0, (t - .7) / .3) ** 2; nz = max(4, round((zf - zb) / .8)); Z = np.linspace(zb, zf, nz + 1); kt = 1.25
    D_ = np.concatenate(([0], np.cumsum([math.hypot(hw / (n - 1), cao(a) - cao(b)) for a, b in zip(T, T[1:])]))) / U / kt; tex = lat2(NG, (zf - zb) / U / kt + 2, D_[-1] + 2); tex = reu_(tex, seed) if reu else tex
    for s in (1, -1):
        P = np.zeros((n, nz + 1, 3)); uv = np.zeros((n, nz + 1, 2))
        for i, t in enumerate(T[::-1]):
            for j, z in enumerate(Z): P[i, j] = (xc + s * hw * t, cao(t) + vuot(z) * (.4 + .6 * t), z); uv[i, j] = ((z - zb) / U / kt, D_[n - 1 - i])
        luoi(m, P if s < 0 else P[:, ::-1], tex, uv if s < 0 else uv[:, ::-1])
        E = [(xc + s * hw * t, cao(t) + vuot(zf) * (.4 + .6 * t), zf) for t in T]; ong(m, [(x, y + .07, z + .04) for x, y, z in E] + [(E[-1][0] + s * .22, E[-1][1] + .24, zf + .08)], [.17] * n + [.10], NO, 6); ong(m, [(xc + s * hw, cao(1) + vuot(z) + .02, z) for z in Z], [.11] * (nz + 1), NO, 5)
        for a, b in zip(E, E[1:]): A, B = (a, b) if s > 0 else (b, a); _qa(m, GO_X.crop((0, 0, 40, 10)), (A[0], A[1] - .42, zf - .02), (B[0], B[1] - .42, zf - .02), (B[0], B[1] - .02, zf - .02), (A[0], A[1] - .02, zf - .02), (0, 0, 1))
    y = cao(0); ong(m, [(xc, y + .12 + vuot(z) * .4, z) for z in Z] + [(xc, y + .40, zf + .18), (xc, y + .86, zf + .26)], [.24] * (nz + 1) + [.22, .07], NO, 7); tien(m, [(0, -.26), (.26, -.12), (.30, .06), (.2, .22), (0, .28)], phang((150, 156, 168)), 10, 40, xc, zf + .1); k = 10 * 4 * 6; m.v[-k:] = [np.asarray(p) + (0, y + .06, 0) for p in m.v[-k:]]
    return cao
def nha(ten, x0, x1, zb, zt, zm, cua, so, RH, ra=1.15, hw=3.3, y0=.26, cu=False, seed=0):
    """nhà mặt vôi khung gỗ. x0 x1: hai vách; zb zt: lưng, mặt tiền; zm: mép mái trước; cua: [(tâm x, rộng, kín, rèm)]; so: [(tâm x, rộng, kiểu)]"""
    m = M(at); G_, D2 = (toi(GC, (.86, .84, .84), .45), VAN_X) if cu else (GC, toi(VAN_S, (.92, .84, .78))); TT = VAN_X if cu else VUA; w = x1 - x0; xc = (x0 + x1) / 2; yt = y0 + hw
    hop6(m, x0 - .35, x1 + .35, 0, y0, zt + .5, zb - .2, GO_T, D2)
    def tuong(a, b, ya, yb, z, t=None): _qa(m, lat3(t or TT, (b - a) / U, (yb - ya) * .839 / U), (a, ya, z), (b, ya, z), (b, yb, z), (a, yb, z), (0, 0, 1))
    tuong(x0, x1, y0, yt, zt)
    for x, n in ((x0, -1), (x1, 1)):
        A, B = (zb, zt) if n < 0 else (zt, zb); _qa(m, lat3(TT, (zt - zb) / U, hw * .839 / U), (x, y0, A), (x, y0, B), (x, yt, B), (x, yt, A), (n, 0, 0)); hop6(m, *sorted((x, x + n * .06)), y0, y0 + 1.0, zt, zb, D2); [hop6(m, x + n * .06 - .09, x + n * .06 + .09, y0, yt, z + .14, z - .14, G_) for z in (zb + .1, (zb + zt) / 2)]
    c0 = x0                                                                                    # chân tường ốp ván, chừa cửa
    for xk, wk, *_ in sorted(cua) + [(x1, 0)]: hop6(m, c0, xk - wk / 2, y0, y0 + .95, zt + .07, zt, D2); hop6(m, c0, xk - wk / 2, y0 + .92, y0 + 1.06, zt + .13, zt, G_); c0 = xk + wk / 2
    for xk, wk, kin, rm in cua:
        h = 2.45; _qa(m, ve_cua(round(wk / U), round(h * .839 / U), kin, (112, 92, 78) if cu else (126, 82, 54)), (xk - wk / 2, y0, zt + .03), (xk + wk / 2, y0, zt + .03), (xk + wk / 2, y0 + h, zt + .03), (xk - wk / 2, y0 + h, zt + .03), (0, 0, 1)); [hop6(m, xk + e * wk / 2 - .11, xk + e * wk / 2 + .11, y0, yt, zt + .20, zt, G_) for e in (-1, 1)]; hop6(m, xk - wk / 2 - .25, xk + wk / 2 + .25, y0 + h, y0 + h + .18, zt + .24, zt, G_); hop6(m, xk - wk / 2 - .1, xk + wk / 2 + .1, 0, y0 * .55, zt + .9, zt + .4, GV[1], GV[2])
        if rm: treo_vai(m, rm[0], xk, y0 + h + .02, zt + .34, rm[1], .16)
    for xk, wk, kieu in so:
        im = ve_so(round(wk / U), round((wk if kieu == 'tron' else 1.25) * .839 / U), kieu == 'tron', kieu == 'chop'); hh = im.height * U * DOC; y = y0 + 1.12; _qa(m, im, (xk - wk / 2, y, zt + .06), (xk + wk / 2, y, zt + .06), (xk + wk / 2, y + hh, zt + .06), (xk - wk / 2, y + hh, zt + .06), (0, 0, 1))
        if kieu != 'tron': hop6(m, xk - wk / 2 - .18, xk + wk / 2 + .18, y + hh, y + hh + .16, zt + .22, zt, G_); hop6(m, xk - wk / 2 - .1, xk + wk / 2 + .1, y - .1, y, zt + .18, zt, G_)
    for x in (x0, x1): hop6(m, x - .19, x + .19, y0 + .3, yt, zt + .22, zt - .16, G_); hop6(m, x - .28, x + .28, 0, y0 + .32, zt + .32, zt - .24, DAN_)
    hop6(m, x0 - .3, x1 + .3, yt - .16, yt + .10, zt + .24, zt - .1, G_); MH[ten] = m; m2 = M(at)
    if RH > 0:                                                                                 # đầu hồi quay ra trước
        W = w + 2 * ra; f = lambda t: .60 * (1 - t) + .40 * (1 - t) ** 2; ye = yt + .02 - RH * f(w / W); cao = mai_doc(m2, xc, W, zb - .5, zm, ye, RH, *((XAM_G, NOC_X) if cu else (None, None)), seed, cu); X = np.linspace(x0, x1, 17); yh = lambda x: cao(abs(x - xc) / (W / 2)) - .06
        for a, b in zip(X, X[1:]):
            t = lat3(TT, (b - a) / U, 8); _qa(m, t, (a, yt, zt), (b, yt, zt), (b, yh(b), zt), (a, yh(a), zt), (0, 0, 1))
        y2 = yt + RH * .30; xa = [x for x in np.linspace(xc, x1, 60) if yh(x) > y2 + .1][-1] - xc; hop6(m, xc - xa, xc + xa, y2, y2 + .18, zt + .18, zt, G_); hop6(m, xc - .13, xc + .13, yt, yh(xc), zt + .22, zt, G_)
        for e in (-1, 1): hop6(m, xc + e * xa * .52 - .1, xc + e * xa * .52 + .1, yt, y2, zt + .16, zt, G_); hop6(m, xc + e * (w / 2 - .25) - .1, xc + e * (w / 2 - .25) + .1, yt - .02, yt + .12, zm - .1, zt, G_)
    else:                                                                                      # sống mái ngang, thêm một đầu hồi nhỏ trên cửa
        mai_lon(m2, x0 - ra, x1 + ra, (zm + zb - .5) / 2, (zm - zb + .5) / 2, yt - .22, -RH, (1.0, 1.0), .6, kt=1.25)
        xk = cua[0][0]; c_ = mai_doc(m2, xk, 5.4, zb + 1.2, zm + .5, yt + .05, 1.75, seed=seed); X = np.linspace(xk - 1.9, xk + 1.9, 9); [_qa(m2, lat3(VUA, 12, 8), (a, yt - .1, zm - .2), (b, yt - .1, zm - .2), (b, c_(abs(b - xk) / 2.7) - .06, zm - .2), (a, c_(abs(a - xk) / 2.7) - .06, zm - .2), (0, 0, 1)) for a, b in zip(X, X[1:])]; hop6(m2, xk - 2.2, xk + 2.2, yt - .2, yt + .04, zm - .02, zm - .3, G_); hop6(m2, xk - .1, xk + .1, yt, c_(0), zm - .06, zm - .22, G_); [hop6(m, xk + e * 2.0 - .13, xk + e * 2.0 + .13, .0, yt - .1, zm - .05, zm - .33, G_) for e in (-1, 1)]
    MH['mai_' + ten] = m2; return m
REM1, REM2 = rem(74, 46), rem(56, 52, hoa=32); REM3 = soc_vai(110, 22, ((0, 8), (102, 8)))
m = nha('nha_tro', -26.6, -12.6, -18.2, -13.8, -12.6, [(-21.4, 2.5, False, (REM1, 2.9))], [(-24.9, 1.5, 'o'), (-17.6, 2.3, 'o'), (-14.4, 1.7, 'o')], -2.9, seed=1)
for x in (-26.9, -12.3): den_treo(m, x, 3.2, -12.9, .66, .3, .1)
m = nha('nha_sen', -31.6, -18.2, 10.3, 14.2, 15.5, [(-23.4, 2.3, False, None)], [(-27.4, 2.6, 'o'), (-20.2, 1.7, 'o')], 2.9, seed=2)
treo_vai(m, REM3, -25.2, 3.2, 14.75, 5.2, .22)
for x in (-31.9, -17.9): den_treo(m, x, 3.05, 15.0, .66, .3, .1)
m = nha('nha_dan', 19.4, 29.4, -3.5, -.9, .3, [(22.0, 1.9, True, (REM2, 2.2))], [(26.4, 2.1, 'tron')], 2.7, seed=3); den_treo(m, 19.0, 3.0, -.2, .66, .3, .1)
m = nha('nha_lao', 24.4, 33.4, 11.6, 14.2, 15.4, [(30.4, 1.8, True, None)], [(27.2, 2.3, 'chop')], 2.6, cu=True, seed=4); den_treo(m, 32.6, 3.0, 14.9, .62, .3, .1); treo_vai(m, toi(soc_vai(26, 30, ()), (.84, .84, .86)), 25.2, 2.9, 14.6, 1.1, .2)

# ======================== miếu trên đảo ========================
MX, MZ = 35.2, -22.; m = M(at)
for i, (r, y0_, y1_) in enumerate(((2.75, 0, .34), (2.4, .34, .70))): hop6(m, MX - r, MX + r, y0_, y1_ - .05, MZ + r * .82, MZ - r * .82, DAB, DAM_); hop6(m, MX - r - .06, MX + r + .06, y1_ - .09, y1_, MZ + r * .82 + .06, MZ - r * .82 - .06, DAN_)
for i in range(3): hop6(m, MX - 1.1, MX + 1.1, 0, .70 - .22 * i, MZ + 2.0 + .34 * (i + 1), MZ + 2.03, DAN_)
for a in (-1, 1):
    for b in (-1, 1): hop6(m, MX + a * 1.75 - .16, MX + a * 1.75 + .16, .70, 3.3, MZ + b * 1.3 + .16, MZ + b * 1.3 - .16, GC); hop6(m, MX + a * 1.75 - .24, MX + a * 1.75 + .24, .70, .92, MZ + b * 1.3 + .24, MZ + b * 1.3 - .24, DAN_)
_qa(m, lat3(toi(VAN_S, (.72, .60, .54)), 84, 52), (MX - 1.7, .7, MZ - 1.2), (MX + 1.7, .7, MZ - 1.2), (MX + 1.7, 3.2, MZ - 1.2), (MX - 1.7, 3.2, MZ - 1.2), (0, 0, 1)); hop6(m, MX - 1.95, MX + 1.95, 3.05, 3.3, MZ + 1.5, MZ + 1.2, GO_X); hop6(m, MX - 1.95, MX + 1.95, 3.05, 3.3, MZ - 1.2, MZ - 1.5, GO_X)
VANG = phang((250, 196, 84)); hop6(m, MX - .85, MX + .85, .7, 1.12, MZ + .2, MZ - .9, GO_X, GO_D); tien_ = len(m.v); tien(m, [(.40, 0), (.62, .16), (.50, .30), (.34, .34)], VANG, 12, 60, MX, MZ - .3)      # đóa sen đồng trên bệ thờ
for g_ in range(8): a = g_ * math.pi / 4; ong(m, [(MX + .30 * math.cos(a), .30, MZ - .3 + .30 * math.sin(a)), (MX + .55 * math.cos(a), .62, MZ - .3 + .55 * math.sin(a)), (MX + .42 * math.cos(a), 1.0, MZ - .3 + .42 * math.sin(a))], [.13, .17, .03], VANG, 5)
tien(m, [(.24, .3), (.30, .7), (.16, 1.12), (0, 1.22)], phang((255, 224, 130)), 10, 40, MX, MZ - .3); m.v[tien_:] = [np.asarray(p) + (0, 1.12, 0) for p in m.v[tien_:]]
[den_treo(m, MX + e * 1.2, 3.1, MZ + 1.5, .40, .1, .1) for e in (-1, 1)]; MH['mieu'] = m; m = M(at); mai_lon(m, MX - 2.9, MX + 2.9, MZ, 2.5, 3.42, 2.0, (1.7, 1.7), .75, kt=1.2); MH['mai_mieu'] = m
m = M(at); hop6(m, -.36, .36, 0, .22, .36, -.36, DAN_); hop6(m, -.17, .17, .22, 1.1, .17, -.17, DAB); hop6(m, -.40, .40, 1.1, 1.26, .40, -.40, DAN_); hop6(m, -.24, .24, 1.26, 1.74, .24, -.24, phang((255, 214, 120))); [hop6(m, a * .25 - .06, a * .25 + .06, 1.26, 1.76, b * .25 + .06, b * .25 - .06, DAB) for a in (-1, 1) for b in (-1, 1)]; hop6(m, -.52, .52, 1.74, 1.88, .52, -.52, DAB); hop6(m, -.34, .34, 1.88, 2.06, .34, -.34, DAN_); hop6(m, -.12, .12, 2.06, 2.28, .12, -.12, DAN_); MH['den_da'] = m

# ======================== xưởng thuyền ========================
m = M(at); XT = (9.8, 14.6, 19.2, 24.0); BAT_ = soc_vai(330, 64, ((292, 10), (308, 4)))
for x in XT:
    for z, y in ((-17.2, 3.5), (-19.5, 4.1)): hop6(m, x - .15, x + .15, 0, y, z + .15, z - .15, GC); hop6(m, x - .2, x + .2, y, y + .12, z + .2, z - .2, GL)
for z, y in ((-17.2, 3.3), (-19.5, 3.9)): hop6(m, XT[0] - .4, XT[-1] + .4, y, y + .14, z + .09, z - .09, GO_X)
C, R_ = 25, 7; P = np.zeros((R_, C, 3)); uv = np.zeros((R_, C, 2)); i0 = len(m.v)
for r in range(R_):
    t = r / (R_ - 1)
    for j in range(C): u = j / (C - 1); P[r, j] = (9.1 + 15.6 * u, 3.74 + .72 * t - .26 * abs(math.sin(math.pi * u * 3)) ** .8 * (.4 + .6 * math.sin(math.pi * t)), -16.7 - 3.2 * t); uv[r, j] = (.5 + u * 328, 62 - t * 60)
luoi(m, P, BAT_, uv); luoi(m, P[:, ::-1] - np.array((0, .05, 0)), toi(BAT_, (.66, .66, .72)), uv[:, ::-1]); Q = np.stack([P[0] - np.array([(0, .30 + .08 * (j % 2), 0) for j in range(C)]), P[0]]); luoi(m, Q, BAT_, np.stack([uv[0] * (1, 0) + (0, 63), uv[0] * (1, 0) + (0, 55)])); vai_rung(m, i0, lambda p: .06)
hop6(m, 11.6, 15.8, .82, .98, -18.2, -19.2, GV[2], GV[2]); [hop6(m, x - .1, x + .1, 0, .82, z + .1, z - .1, GO_X) for x in (11.8, 15.6) for z in (-18.35, -19.05)]; thanh(m, (12.4, 1.06, -18.7), (13.6, 1.06, -18.5), .10, .16, GO_T); hop6(m, 14.4, 14.9, .98, 1.2, -18.5, -18.9, GO_X); [hop6(m, 17.2 + .05 * i, 21.6 - .08 * i, .02 + .17 * i, .17 + .17 * i, -18.2, -19.1, GV[i % 3], GV[(i + 1) % 3]) for i in range(4)]; MH['xuong'] = m
m = M(at)                                                                                      # chồng ván mới xẻ
for i in range(5):
    for j in range(4): x = -1.25 + .64 * j + .05 * ((i * 3 + j) % 3); z = .10 * ((i * 2 + j * 3) % 4); hop6(m, x, x + .58, .16 + .18 * i, .32 + .18 * i, 2.1 - z, -2.1 - z, VT[(i + j) % 3], VT[(i + j) % 3])
[hop6(m, -1.4, 1.4, 0, .16, z + .14, z - .14, GO_X) for z in (-1.4, 1.2)]; MH['chong_van'] = m
m = M(at); L, B = 9.2, 3.1; be = lambda t: B / 2 * (.42 + .58 * math.sin(min(1, t / .42) * math.pi / 2) if t < .42 else max(.05, 1 - ((t - .42) / .58) ** 2.2)); cao = lambda t: .92 + .55 * max(0, (.35 - t) / .35) ** 1.6 + 1.0 * max(0, (t - .60) / .40) ** 1.9
GO_M_ = toi(VAN_S, (1.26, 1.14, .98)); vo_thuyen(m, L, B, be, cao, GO_M_, GL, -.45, 26, 1.0); zt_ = lambda t: L / 2 - L * t
for t in np.linspace(.10, .86, 9): b, h = be(t), cao(t); ong(m, [(b * .93 * math.cos(a) * 1., -.36 + (h + .42) * (1 - math.sin(a)) ** .9, zt_(t)) for a in np.linspace(0, math.pi, 9)], [.085] * 9, GO_X, 5)      # sườn thuyền còn để lộ
for t in (.34, .60): b = be(t); hop6(m, -b, b, cao(t) - .26, cao(t) - .14, zt_(t) + .22, zt_(t) - .22, GV[2], GV[2])
m.v = [np.asarray(p) + (0, .92, 0) for p in m.v]; [(hop6(m, -1.5, 1.5, .34, .52, z + .12, z - .12, GO_X), [hop6(m, e * 1.15 - .12, e * 1.15 + .12, 0, .9, z + .12, z - .12, GO_X) for e in (-1, 1)]) for z in (-2.4, 0.2, 2.6)]; xoay_m(m, -90, 0, 0, 0); MH['thuyen_do'] = m
# ---- cột treo vải ở góc xưởng ----
m = M(at); hop6(m, -.16, .16, 0, 4.9, .16, -.16, GC); hop6(m, -.9, 1.3, 4.3, 4.46, .09, -.09, GO_X); hop6(m, -.2, .2, 4.9, 5.02, .2, -.2, GL); treo_vai(m, CS6, .72, 4.28, .02, 1.0, .5); MH['cot_vai'] = m

# ======================== giàn phơi lá sen, giỏ, chậu ========================
def dan_(w=48, h=24, a_=(206, 164, 104), b_=(162, 118, 70)):
    a = np.zeros((h, w, 4)); a[...] = (*a_, 255); y, x = np.mgrid[0:h, 0:w]; o = ((x // 4 + y // 3) % 2) == 0; a[o, :3] = b_; a[(y % 3) == 2, :3] *= .72; a[(x % 4) == 3, :3] *= .86; return Image.fromarray(a.astype(np.uint8))
DAN = dan_(); DANS = dan_(64, 32, (226, 192, 128), (190, 150, 92)); LA4 = [Image.open(AIL + f'la_sen_{i}.png').convert('RGBA') for i in (1, 2, 3, 4)]; LAT = {}
def la_(k, d):
    if (k, d) not in LAT: im = LA4[k].crop((8, 8, 124, 124)).resize((d, d), Image.LANCZOS); a = np.array(im); a[..., 3] = np.where(a[..., 3] > 128, 255, 0); LAT[k, d] = Image.fromarray(a)
    return LAT[k, d]
SN = a9('sen_cat'); SN = SN.crop((0, 0, 64, 96)); SN = SN.crop(SN.getbbox()); SN = np.array(SN.resize((34, round(34 * SN.height / SN.width)), Image.LANCZOS)); SN[..., 3] = np.where(SN[..., 3] > 120, 255, 0); SN = Image.fromarray(SN); SNT = toi(SN, (1.04, 1.28, 1.16))
# giàn tre hai bậc: khung có chân, phên nan võng giữa các xà, lá quăn mép và ngả màu theo độ khô, đài sen treo dưới xà trước
m = M(at); GX0, GX1 = -34.9, -25.5; r_ = np.random.default_rng(31); TRE = phang((212, 178, 108)); TRE_D = phang((168, 132, 80)); DAY_ = phang((206, 184, 132))
def nan_(w, h, mau, seed):                                                                     # phên đan nong mốt: nan rộng 4 px, đè lên xuống so le
    g = np.random.default_rng(seed); y, x = np.mgrid[0:h, 0:w]; o = (x // 5 + y // 4) % 2 == 0; L = np.where(o, np.where(y % 4 == 3, .74, np.where(y % 4 == 0, 1.08, 1.)), np.where(x % 5 == 4, .70, np.where(x % 5 == 0, 1.0, .92))); L = L * (1 + g.normal(0, .05, (h // 4 + 1, w // 5 + 1))[y // 4, x // 5])
    return Image.fromarray(np.dstack([np.clip(np.array(mau) * L[..., None], 0, 255), np.full((h, w), 255)]).astype(np.uint8))
def tru_tre(x, z, y, r=.10):
    tien(m, [(r, -.02), (r * .96, y), (0, y + .01)], TRE_D, 8, 40, x, z)
    for k in np.arange(.55, y - .1, .78): tien(m, [(r * .9, k - .05), (r * 1.22, k), (r * .9, k + .05)], TRE, 8, 40, x, z)      # mắt tre
def xa_tre(a, b, r=.08, tex=None):
    a, b = np.array(a, float), np.array(b, float); L = np.linalg.norm(b - a); ong(m, [a, (a + b) / 2, b], [r] * 3, tex or TRE, 7)
    for k in np.arange(.5, L, .95): c = a + (b - a) * k / L; d = (b - a) / L * .05; ong(m, [c - d, c, c + d], [r * .92, r * 1.24, r * .92], TRE_D, 7)
def nut_day(x, y, z): tien(m, [(.10, y - .13), (.165, y - .09), (.165, y + .09), (.10, y + .13)], DAY_, 8, 30, x, z)      # dây buộc chỗ xà gác lên cột
MAU_LA = [f(LA4[k]) for k in (0, 1, 3) for f in (lambda i: toi(i, (.92, .94, .86), .05), lambda i: nhuom(i, (128., 146, 66), .5), lambda i: nhuom(i, (158., 142, 78), .75), lambda i: nhuom(i, (160., 122, 74), .85))]; NHO = {}      # tươi, héo, vàng, khô nâu
def la_nho(i, d):
    if (i, d) not in NHO: a = np.array(MAU_LA[i].crop((8, 8, 124, 124)).resize((d, d), Image.LANCZOS)); a[..., 3] = np.where(a[..., 3] > 128, 255, 0); b = a.copy(); b[..., :3] = (112, 84, 48); NHO[i, d] = Image.fromarray(a), Image.fromarray(b)
    return NHO[i, d]
COTX = (GX0, (GX0 * 2 + GX1) / 3, (GX0 + GX1 * 2) / 3, GX1)
for bac, (z0_, y0_, z1_, y1_) in enumerate(((.38, 1.22, -1.32, 1.80), (-1.78, 2.42, -3.34, 2.98))):
    for x in COTX:
        tru_tre(x, z0_, y0_ + .24); tru_tre(x, z1_, y1_ + .30); xa_tre((x, y0_ - .02, z0_ + .22), (x, y1_ + .06, z1_ - .22), .06, TRE_D); nut_day(x, y0_, z0_); nut_day(x, y1_, z1_)
    xa_tre((GX0 - .42, y0_ + .02, z0_ + .10), (GX1 + .42, y0_ + .02, z0_ + .10), .085); xa_tre((GX0 - .42, y1_ + .02, z1_ - .06), (GX1 + .42, y1_ + .02, z1_ - .06), .085); xa_tre((GX0, .52, z1_), (GX1, .60, z1_), .06, TRE_D)
    for x in (GX0, GX1): xa_tre((x, .25, z0_), (x, y1_ - .15, z1_), .05, TRE_D)
    N = np.array((0, z0_ - z1_, y1_ - y0_)); N = N / np.linalg.norm(N)
    for q in range(3):                                                                         # mỗi khoang một tấm phên riêng, đặt hơi lệch nhau
        xa_, xb_ = COTX[q] + .16, COTX[q + 1] - .16; lz = r_.uniform(-.06, .06); ng = r_.uniform(-.05, .05); W_, D_ = xb_ - xa_, math.hypot(z1_ - z0_, y1_ - y0_)
        def tam(u, v, h=0., lz=lz, ng=ng, xa_=xa_, xb_=xb_, z0_=z0_, y0_=y0_, z1_=z1_, y1_=y1_, N=N): return np.stack([xa_ + (xb_ - xa_) * u + ng * (v - .5), y0_ + .10 + (y1_ - y0_) * v - .13 * np.sin(np.pi * np.clip(u, 0, 1)) * (.55 + .45 * np.sin(np.pi * np.clip(v, 0, 1))) + h * N[1], z0_ + lz + (z1_ - z0_) * v + h * N[2]], -1)
        t_ = nan_(round(W_ / U), round(D_ / U), ((214, 184, 126), (204, 172, 112), (220, 194, 140))[(q + bac) % 3], q + 5 * bac); v_, u_ = np.meshgrid(np.linspace(0, 1, 5), np.linspace(0, 1, 11), indexing='ij'); uv = np.stack([1 + u_ * (t_.width - 2), (1 - v_) * (t_.height - 2) + 1], -1); luoi(m, tam(u_, v_), t_, uv); luoi(m, tam(u_, v_, -.05)[:, ::-1], toi(t_, (.55, .55, .6)), uv[:, ::-1])
        for v in (.0, 1.): ong(m, tam(np.linspace(-.01, 1.01, 9), np.full(9, v), .02), [.045] * 9, TRE, 5)      # nẹp viền phên
        for u in (.0, 1.): ong(m, tam(np.full(4, u), np.linspace(0, 1, 4), .02), [.04] * 4, TRE, 5)
        DA = []; kho = (.15, .5, .85)[(q + bac) % 3]
        for _ in range(400):                                                                   # lá trải từng đám, chồng mép lên nhau
            if len(DA) >= 13: break
            d = int(r_.choice((17, 21, 25, 28), p=(.2, .35, .3, .15))); R_ = d * U / 2; u, v = r_.uniform(R_ / W_, 1 - R_ / W_), r_.uniform(R_ * .92 / D_, 1 - R_ * .92 / D_)
            if any(math.hypot((u - a) * W_, (v - b) * D_) < (R_ + c) * .70 for a, b, c in DA): continue
            DA.append((u, v, R_)); i = 4 * int(r_.integers(3)) + int(np.clip(round(kho * 3 + r_.normal(0, .55)), 0, 3)); a_ = r_.uniform(0, 2 * math.pi); cong = (.05, .10, .20, .30)[i % 4] * r_.uniform(.7, 1.3); pha = r_.uniform(0, 6.28); la, bong = la_nho(i, d); g_ = np.linspace(-1, 1, 6); gy, gx = np.meshgrid(g_, g_, indexing='ij')
            rr = np.hypot(gx, gy).clip(0, 1.05); ph = np.arctan2(gy, gx); co_ = 1 - cong * .5 * rr ** 2; du = (gx * math.cos(a_) - gy * math.sin(a_)) * R_ * co_; dv = (gx * math.sin(a_) + gy * math.cos(a_)) * R_ * co_; h = .035 + .012 * len(DA) + cong * R_ * 1.5 * rr ** 2 * (1 + .55 * np.sin(3 * ph + pha))
            uv = np.stack([.5 + (gx + 1) / 2 * (d - 1), .5 + (1 - gy) / 2 * (d - 1)], -1); luoi(m, tam(u + (du + .05) / W_, v + (dv - .06) / D_, .018 + .001 * len(DA)), bong, uv); luoi(m, tam(u + du / W_, v + dv / D_, h), la, uv)
DAI_ = [phang(c) for c in ((128, 138, 70), (150, 124, 72), (116, 92, 56))]; CUONG = phang((120, 112, 62))
for i, x in enumerate((-34.2, -33.95, -33.7, -30.6, -30.35, -27.0, -26.75, -26.5)):              # đài sen buộc cuống treo ngược cho khô
    y = 1.12 - .10 * (i % 2); tien(m, [(.02, y - .24), (.025, y)], CUONG, 5, 12, x, .52); tien(m, [(0, y - .53), (.13, y - .52), (.165, y - .46), (.12, y - .33), (.03, y - .22)], DAI_[i % 3], 9, 40, x, .52)
MH['gian_phoi'] = m
def cau(m, x, y, z, r, tex, n=8): i0 = len(m.v); tien(m, [(0, -r), (r * .7, -r * .7), (r, 0), (r * .7, r * .7), (0, r)], tex, n, 30); m.v[i0:] = [np.asarray(p) + (x, y, z) for p in m.v[i0:]]
BAT_S, HAT_S = [phang(c_) for c_ in ((126, 178, 66), (150, 200, 84), (100, 150, 54))], [phang(c_) for c_ in ((244, 236, 210), (228, 216, 180), (250, 246, 230))]
def gio(k, r, h, hang_, n, rb, seed=0):
    m = M(at); g = np.random.default_rng(seed); tien(m, [(r * .80, 0), (r * .98, h * .5), (r, h)], DAN, 16, 46); tien(m, [(r * 1.0, h - .10), (r * 1.09, h - .02), (r * 1.05, h + .06), (r * .9, h + .02), (r * .86, h * .8), (0, h * .8)], DANS, 16, 60)
    for i in range(n): a = i * 2.4; q = r * .82 * math.sqrt((i + .5) / n); cau(m, q * math.cos(a), h * .86 + (1 - q / r) * r * .62 + g.uniform(-.03, .03), q * math.sin(a), rb * g.uniform(.9, 1.1), hang_[i % 3])
    MH[k] = m
gio('gio_bat', .92, .95, BAT_S, 17, .27, 1); gio('gio_bat_be', .74, .55, BAT_S, 11, .25, 2); 
def anh_hat(n=76, seed=3):                                                                    # mặt hạt sen khô: hạt nhỏ sát nhau, chỗ còn vỏ nâu
    g = np.random.default_rng(seed); a = np.zeros((n, n, 4)); a[...] = (118, 88, 56, 255); y, x = np.mgrid[0:n, 0:n]; mau = ((238, 224, 188), (226, 206, 164), (206, 176, 128), (166, 122, 80))
    for i in range(int(n * n / 11)): cx, cy = g.uniform(0, n, 2); r = g.uniform(1.7, 2.3); k = np.hypot(x - cx, (y - cy) * 1.1); c = np.array(mau[g.choice(4, p=(.42, .30, .18, .10))]); a[k < r, :3] = c * .80; a[np.hypot(x - cx + .5, (y - cy + .6) * 1.1) < r * .72, :3] = c
    return Image.fromarray(a.astype(np.uint8))
HATM = anh_hat(); HAT_N = [phang(c_) for c_ in ((238, 224, 188), (222, 200, 156), (190, 152, 104))]
def gio_hat_(k, r, h, vun, n, seed):                                                          # đồ đan đựng hạt sen: mặt hạt vun giữa, vài hạt nhô lên
    m = M(at); g = np.random.default_rng(seed); tien(m, [(r * .80, 0), (r * .98, h * .5), (r, h)], DAN, 18, 46); tien(m, [(r * 1.0, h - .10), (r * 1.09, h - .02), (r * 1.05, h + .06), (r * .93, h + .03), (r * .88, h * .55)], DANS, 18, 60)
    y = lambda q: h * .80 + vun * (1 - (q / r) ** 2); R, A = np.meshgrid(np.linspace(.001, r * .93, 6), np.linspace(0, 2 * math.pi, 19), indexing='ij'); luoi(m, np.stack([R * np.sin(A), y(R) + .02 * np.sin(5 * A + 9 * R), R * np.cos(A)], -1)[::-1], HATM, np.stack([38 + R / r * 36 * np.sin(A), 38 + R / r * 36 * np.cos(A)], -1)[::-1])
    for i in range(n): a = i * 2.4; q = r * .84 * math.sqrt((i + .5) / n); cau(m, q * math.cos(a), y(q) + .025, q * math.sin(a), g.uniform(.055, .07), HAT_N[int(g.choice(3, p=(.5, .35, .15)))], 6)
    MH[k] = m
gio_hat_('gio_hat', .82, .95, .26, 34, 3); gio_hat_('nia_hat', 1.02, .20, .10, 46, 4)
m = M(at); tien(m, [(.62, 0), (.74, .5), (.72, 1.0), (.62, 1.0), (.6, .8), (0, .8)], DAN, 16, 46); MH['gio_khong'] = m
m = M(at); hop6(m, -1.3, 1.3, .42, .58, .5, -.5, GO_X, GV[2]); [hop6(m, x - .1, x + .1, 0, .42, z + .1, z - .1, GO_X) for x in (-1.15, 1.15) for z in (-.35, .35)]; hop6(m, -1.1, 1.1, .58, .92, .36, -.36, DAN, TOI_N)      # bồn hoa sen trên bàn thấp
for i, (x, z, t) in enumerate(((-.7, .1, .95), (.05, -.12, 1.25), (.72, .08, .9))):
    for q_ in (0, 90): i0 = len(m.v); dun_khoi(m, SN if i != 1 else SNT, .04, 0, .72, 0, t, sau=True); xoay_m(m, q_ + 25 * i, x, z, i0); vai_rung(m, i0, lambda p: .12 * max(0, p[1] - .8))
for i, (x, z) in enumerate(((-1.0, .3), (-.35, .34), (.4, .34), (1.05, .28), (-.4, -.3), (.6, -.3))): i0 = len(m.v); w = .42; _qa(m, la_((0, 1, 3)[i % 3], 22), (-w, .86, w), (w, .86, w), (w, 1.12, -w), (-w, 1.12, -w), (0, 1, .2)); xoay_m(m, 60 * i, x, z, i0)
MH['bon_sen'] = m
m = M(at); [thung(m, *d) for d in ((0, 0, 0, 1.05, 1, -4), (.08, .97, -.02, .72, 2, 9))]; MH['thung_cao'] = m
m = M(at); tien(m, [(.44, 0), (.56, .4), (.56, .7), (.46, 1.12), (.38, 1.12), (.36, .98), (0, .98)], toi(VAN_S, (1.02, .92, .82)), 14, 200); [tien(m, [(r * 1.02, y), (r * 1.04, y + .05), (r * 1.02, y + .1)], GO_T, 14, 60) for r, y in ((.54, .28), (.54, .74))]; MH['thung_tron'] = m
m = M(at); [thung(m, *d) for d in ((-.62, 0, 0, 1.0, 1, -3), (.55, 0, .05, .9, 2, 7))]; MH['thung_2'] = m; cuon_day('cuon_day', .55, 5)
m = M(at); [ong(m, [(x, -3, 0), (x, 2.7, 0)], [.11] * 2, GC, 6) for x in (-1.7, 1.7)]; i0 = len(m.v); LU_ = LDA[2]                    # lưới cá phơi giữa hai cọc
for i in range(7): x = -1.7 + 3.4 * i / 6; ong(m, [(x, 2.5 - .8 * math.sin(math.pi * i / 6) * .5, 0), (x + .1, 1.2 - .3 * math.sin(math.pi * i / 6), .05)], [.02] * 2, KEM, 3)
for j in range(4): ong(m, [(-1.7 + 3.4 * t, 2.5 - j * .40 - (.4 + .1 * j) * math.sin(math.pi * t), .03) for t in np.linspace(0, 1, 9)], [.025] * 9, KEM, 3)
vai_rung(m, i0, lambda p: .06); MH['luoi_phoi'] = m

# ======================== cột đèn treo cờ sen ========================
def cot_co_sen(k, s, to=1.):
    """s = 1: cờ bên phải, đèn bên trái"""
    m = M(at); hop6(m, -.42, .42, 0, .34, .42, -.42, DAB, DAN_); hop6(m, -.32, .32, .34, .5, .32, -.32, DAN_); hop6(m, -.17, .17, .5, 5.1, .17, -.17, GC); hop6(m, -1.55, 1.55, 4.36, 4.56, .11, -.11, GO_X); hop6(m, -.22, .22, 5.1, 5.24, .22, -.22, GL); hop6(m, -1.0, 1.0, 4.74, 4.88, .08, -.08, GO_X)
    for e in (-1, 1): thanh(m, (0, 3.75, 0), (e * .8, 4.40, 0), .11, .12, GO_X); hop6(m, e * 1.55 - .08, e * 1.55 + .08, 4.28, 4.66, .15, -.15, GL)
    den_treo(m, -s * 1.2, 4.36, 0, .70, .14, .12); treo_vai(m, CS6, s * 1.0, 4.34, .04, 1.12, .55); MH[k] = m
cot_co_sen('cot_sen', 1); cot_co_sen('cot_sen_t', -1)
m = M(at); hop6(m, -.13, .13, -3, 3.9, .13, -.13, GC); hop6(m, -.18, .18, 3.9, 4.02, .18, -.18, GL); hop6(m, -.6, .6, 3.4, 3.54, .07, -.07, GO_X); [den_treo(m, e * .5, 3.42, 0, .5, .08, .1) for e in (1,)]; MH['cot_den_b'] = m

# ======================== thuyền ========================
def thuyen_mui(k, s=1):
    L, B = 11.4, 3.9; m = M(at); be = lambda t: B / 2 * (.58 + .42 * math.sin(min(1, t / .30) * math.pi / 2) if t < .30 else max(.08, 1 - ((t - .30) / .70) ** 3.4)); cao = lambda t: .92 + .75 * max(0, (.24 - t) / .24) ** 1.6 + 1.25 * max(0, (t - .72) / .28) ** 1.9
    vo_thuyen(m, L, B, be, cao, THAN_T, GO_X, -.5, 26, .32); xoay_m(m, 90 * s, 0, 0, 0)
    for x in (-3.1, 0, 3.1):
        for z in (-1.35, 1.35): hop6(m, x - .09, x + .09, .5, 3.5, z + .09, z - .09, GC)
    MUI_ = soc_vai(176, 70, ((22, 10), (144, 10))); C, R_ = 19, 9; P = np.zeros((R_, C, 3)); uv = np.zeros((R_, C, 2)); i0 = len(m.v)
    for r in range(R_):
        a = math.pi * (.04 + .92 * r / (R_ - 1))
        for j in range(C): u = j / (C - 1); P[r, j] = (-3.65 + 7.3 * u, 3.24 + 1.02 * math.sin(a) ** .85 + .04 * math.cos(u * 6 * math.pi), 1.85 * math.cos(a)); uv[r, j] = (.5 + 175 * u, 69 - 68 * r / (R_ - 1))
    luoi(m, P, MUI_, uv); luoi(m, P[:, ::-1] * np.array((1, 1, .97)) - np.array((0, .05, 0)), toi(MUI_, (.66, .66, .72)), uv[:, ::-1]); Q = np.stack([P[0] - np.array([(0, .26 + .08 * (j % 2), 0) for j in range(C)]), P[0]]); luoi(m, Q, MUI_, np.stack([uv[0] * (1, 0) + (0, 69), uv[0] * (1, 0) + (0, 60)])); vai_rung(m, i0, lambda p: .04)
    for x in (-3.1, 3.1): ong(m, [(x, 3.20 + 1.0 * math.sin(a) ** .85, 1.8 * math.cos(a)) for a in np.linspace(.1, math.pi - .1, 9)], [.07] * 9, GO_X, 5)
    treo_vai(m, rem(84, 32, hoa=26), 0, 3.12, 1.50, 3.2, .16); [den_treo(m, e * 3.45, 3.3, 1.7, .60, .12, .14) for e in (-1, 1)]; den_treo(m, -4.1, 3.3, 1.4, .52, .12, .14); hop6(m, -4.2, -3.0, 3.24, 3.34, 1.5, 1.4, GO_X)
    hop6(m, -2.6, 2.6, .60, 1.05, -.55, -1.15, VG1, GV[2]); hop6(m, -.7, .7, .60, 1.12, .55, -.1, GO_X, GV[2]); thung(m, 4.0 * -s, .68, .1, .6, 1, 8); MH[k] = m
thuyen_mui('thuyen_mui', 1)
def thuyen_con(k, L, B, son):
    m = M(at); be = lambda t: B / 2 * (.60 + .40 * math.sin(min(1, t / .42) * math.pi / 2) if t < .42 else max(.04, 1 - ((t - .42) / .58) ** 2.1)); cao = lambda t: .52 + .30 * max(0, (.25 - t) / .25) ** 1.6 + .85 * max(0, (t - .55) / .45) ** 2.0; vo_thuyen(m, L, B, be, cao, THAN_T, son, -.5, 20, .34); z_ = lambda t: L / 2 - L * t
    for t in (.24, .52): hop6(m, -be(t) * .95, be(t) * .95, cao(t) - .14, cao(t) - .04, z_(t) + .2, z_(t) - .2, GV[2], GV[2])
    thanh(m, (-.35, .62, z_(.12)), (.45, .72, z_(.66)), .08, .08, GL); MH[k] = m
thuyen_con('thuyen_a', 6.6, 2.1, GO_X); thuyen_con('thuyen_b', 6.0, 1.9, GO_X)
THUYEN = [('thuyen_mui', 14.4, 23.1, 0, 11.4, 3.9), ('thuyen_a', -29, 22.4, -82, 2.1, 6.6), ('thuyen_b', -12.4, 23.2, 97, 1.9, 6.0)]      # tên, x, z, góc, rộng theo x trước khi xoay, dài theo z

# ======================== bản đồ nước, đáy, sen ========================
BS = .125; bh, bw = round(D0 / BS), round(W0 / BS); by, bx = np.mgrid[0:bh, 0:bw]; bx, bz = (bx + .5) * BS - W0 / 2, (by + .5) * BS - D0 / 2; che_ = np.zeros((bh, bw), bool); bo_ = bz < bac_z(bx) + .9; bo_ |= trong(VUNG[-1], bx, bz, .5)
for cx, cz, a, b in (DAO_H, (21.5, -28.6, 4.6, 1.7), (-22.4, -28.4, 3.0, 1.5)): bo_ |= ((bx - cx) / (a + .7)) ** 2 + ((bz - cz) / (b + .7)) ** 2 < 1
for v in VUNG: che_ |= trong(v, bx, bz)
vat_ = bo_.copy()
for x, z in TRU: vat_ |= np.hypot(bx - x, bz - z) < .28
def bau(x, z, g, B, L): c_, s_ = math.cos(math.radians(g)), math.sin(math.radians(g)); u, w = (bx - x) * c_ - (bz - z) * s_, (bx - x) * s_ + (bz - z) * c_; return (np.abs(u) / (B / 2)) ** 2.4 + (np.abs(w) / (L / 2)) ** 2.4 < .92
for _, x, z, g, B, L in THUYEN: vat_ |= bau(x, z, g, B, L)
dv = nd.distance_transform_edt(~(vat_ | che_)) * BS; dn_ = nd.distance_transform_edt(~vat_) * BS; tra_dv = lambda x, z: float(dv[int((z + D0 / 2) / BS), int((x + W0 / 2) / BS)])
r_ = np.clip(1 - dn_ / 1.7, 0, 1)
for x, w in THAC: r_ = np.maximum(r_, np.clip(1.15 - np.hypot(np.maximum(0, np.abs(bx - x) - w) / 1.6, np.maximum(0, bz - float(bac_z(x)) - 2.6) / 2.4), 0, 1))
_rg = np.random.default_rng(44); _n = nd.zoom(_rg.standard_normal((bh // 24 + 2, bw // 24 + 2)), 24, order=3)[:bh, :bw]; g_ = np.clip(.16 + .06 * _n + .34 * np.exp(-nd.distance_transform_edt(~bo_) * BS / 2.2), 0, .52)
Image.fromarray((np.dstack([nd.gaussian_filter(r_, 1.2), nd.gaussian_filter(g_, 2), np.ones_like(r_)]) * 255).clip(0, 255).astype(np.uint8)).resize((bw // 2, bh // 2), Image.BOX).save(OUT + 'ban_do_nuoc.png')
def ve_day():
    q = 12; h, w = round(D0 * q), round(W0 * q); r_ = np.random.default_rng(45); n = nd.zoom(r_.standard_normal((h // 60 + 2, w // 60 + 2)), 60, order=1)[:h, :w]; n2_ = np.kron(r_.standard_normal((h // 2 + 1, w // 2 + 1)), np.ones((2, 2)))[:h, :w]; k = 1 + .07 * np.round(n * 2) / 2 + .04 * n2_; im = Image.fromarray((np.array((136., 144, 116)) * k[..., None]).clip(0, 255).astype(np.uint8)).convert('RGBA'); D = Image.open(AI8 + 'day_kenh.png').convert('RGBA'); O = [(lambda b: b.crop(b.getbbox()))(D.crop((80 * i, 80 * j, 80 * i + 80, 80 * j + 80))) for j in (0, 1) for i in (0, 1, 2)]; V = []
    for _ in range(7600):
        X, Y = r_.uniform(-62, 62), r_.uniform(-32, 44)
        if not bo_[int((Y + D0 / 2) / BS), int((X + W0 / 2) / BS)]: V.append((Y, X, r_.choice(6, p=(.28, .20, .06, .24, .17, .05)), r_.uniform(.22, .5)))
    for Y, X, l, t in sorted(V): o = O[l]; t *= .45 if l == 5 else .8 if l > 2 else 1.; w_, h_ = max(5, round(o.width * t)), max(5, round(o.height * t * (1.2 if l < 3 else .7))); o = (ImageOps.mirror(o) if r_.random() < .5 else o).resize((w_, h_), Image.LANCZOS); a = np.array(o); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); o = Image.fromarray(a); im.paste(o, (round((X + W0 / 2) * q) - w_ // 2, round((Y + D0 / 2) * q) - h_), o)
    im.convert('RGB').save(OUT + 'day_ho.png')
ve_day()
def la_vuon(m, k, d, x, z, q, h, g):                                                              # lá đứng trên cọng, trũng ở giữa
    im = la_(k, d); w = d * U / 2; n = 10; P = np.zeros((3, n + 1, 3)); uv = np.zeros((3, n + 1, 2)); ngh = g.uniform(-.18, .18, 2); i0 = len(m.v)
    for r, f in enumerate((1.4, .62, .02)):
        for j, a in enumerate(np.linspace(0, 2 * math.pi, n + 1)): f_ = min(f, 1 / max(abs(math.sin(a)), abs(math.cos(a)))) if r == 0 else f; px_, pz_ = f_ * w * math.sin(a), f_ * w * math.cos(a); P[r, j] = (px_, h + .20 * min(1, f_) ** 2 * w + ngh[0] * px_ + ngh[1] * pz_, pz_); uv[r, j] = (d / 2 + px_ / U * .99, d / 2 + pz_ / U * .99)
    luoi(m, P, im, uv); ong(m, [(0, -.3, 0), (.05, h * .5, .02), (0, h - .01, 0)], [.05, .045, .04], COT, 5); xoay_m(m, q * 90, x, z, i0)
CUM_S = [(-39, -10, 2), (-34, -14.5, 2.2), (-32, -8, 1.8), (-20, -6.4, 1.8), (-17.6, 7.4, 1.5), (-25, 7, 1.5), (-40.5, 23.4, 2), (-35, 26.6, 2.6), (-22, 27.4, 2.4), (-18.6, 22.6, 1.7), (17.6, 28.4, 2.4), (25, 24, 2.3), (31.4, 27, 2.6), (37, 23.4, 2.2), (41, 17.4, 2.2), (41.6, 9.6, 2.2), (36.6, 8, 1.6), (28, 7.8, 1.6), (19.4, 8.4, 1.5), (17.4, -6.4, 1.4), (29, -8.4, 2.2), (40.6, -8.6, 2.2), (42, -15, 2), (28.4, -14.6, 1.7), (27.4, -23.4, 1.8), (19, -24.2, 2), (12, -24, 1.7), (-11, -23.6, 1.8), (6, 30, 2.4), (-5, 30.4, 2.6), (-46, 4, 3), (-45, 14, 2.6), (-42.6, -18, 2.2), (47, 6, 3), (48, 24, 3), (47, -12, 3), (45, -24, 2.6), (-20, -23, 1.8), (-13, 34, 2.6), (12, 36, 2.6), (-30, 34, 3), (30, 35, 3), (8.4, 9.6 + 7, 1.2)]
m = M(at); g = np.random.default_rng(9); DAT = []; hoa_ = 0
for cx, cz, r in CUM_S:
    for _ in range(round(r * 13)):
        x, z = cx + g.normal(0, r * .75), cz + g.normal(0, r * .5); t = g.random(); d = 60 if t < .18 else 44 if t < .55 else 32; R_ = d * U / 2
        if tra_dv(x, z) < R_ + .2 or any(math.hypot(x - a, z - b) < (R_ + c_) * .92 for a, b, c_ in DAT): continue
        DAT.append((x, z, R_)); k_ = int(g.choice(4, p=(.40, .34, .04, .22))); q = int(g.integers(0, 4))
        if d == 32 and g.random() < .30: la_vuon(m, k_, d, x, z, q, g.uniform(.35, .7), g)
        else: y = g.uniform(0, .03); w = d * U / 2; i0 = len(m.v); _qa(m, la_(k_, d), (-w, y, w), (w, y, w), (w, y, -w), (-w, y, -w), (0, 1, 0)); xoay_m(m, q * 90, x, z, i0)
        if g.random() < .30:
            tl = g.uniform(.85, 1.35); hoa_ += 1; i1 = len(m.v)
            for q_ in (0, 90): i0 = len(m.v); dun_khoi(m, SN if g.random() < .8 else SNT, .05, 0, 0, 0, tl, sau=True); xoay_m(m, q_ + 20, x + R_ * .5, z + R_ * .5, i0)
            vai_rung(m, i1, lambda p: .22 * max(0, p[1]))
MH['sen'] = m; print('sen', len(DAT), 'hoa', hoa_, 'tam giac', len(m.v) // 3)

# ======================== cây, đá ========================
CHG = anh('cay_hong2', G + '/gen_ai/ban_do/moc/hoa_vien_cung/ai/'); khoi('cay_hong', CHG, 24, 4, 2.0, .3); khoi('cay_hong_to', ImageOps.mirror(CHG), 26, 4, 2.7, .3); LX = toi(a8('lieu'), (.80, 1.02, .80)); khoi('lieu', LX, 26, 5, 1.15, .4)
BXI = toi(bo_co(anh('bui_la'), 8), (.76, .88, .70)); khoi('bui', BXI, 18, 5, 1.0, .4); khoi('bui_to', ImageOps.mirror(BXI), 20, 5, 1.6, .4); DQ = a8('do_quyen'); khoi('hoa_do', DQ, 18, 5, .85, .3); DV = toi(bo_co(a8('da_vuon'), 12), (.94, .98, 1.08), .35); khoi('da_vuon', DV, 18, 4, .95); khoi('da_be', ImageOps.mirror(DV), 12, 4, .58); khoi('da_to', DV, 22, 4, 1.7)
khoi('da_dung', toi(anh('da_dung', G + '/gen_ai/ban_do/moc/hoa_vien_cung/ai/'), (1.0, 1.0, 1.02)), 22, 4, 1.0)
m = M(at); cau_thang(m, 4.6, 5.4, 7.6, DAN_, DAB, DAB, DAN_, .5, .36); xoay_m(m, 0, 0, -30.5, 0); MH['bac_da'] = m      # bậc đá leo lên khe núi, lối đi Thác Ngân Hà
