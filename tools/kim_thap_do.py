"""Khối 3D của Tháp Thiết Vệ (chạy từ kim_thap.py): tường bốn phía, thang, cửa nam, bục giáo đầu, bệ thờ thương, giá thương, giá giáp, thùng, chậu lửa."""
at = Atlas(2048); MH = {}; _tl = open(os.path.join(here, 'kim_thanh_luy_do.py'), encoding='utf8').read()
exec(_tl[_tl.index('LM = open'):_tl.index('# ---- ngói vàng')], globals())
def tuyet_phu(*a, **k): pass                                                          # trong nhà không có tuyết
exec(khuc(_tl, 'def bat(m, y, r', "m = M(at); hop6(m, -.30"), globals()); _cv = khuc(_tl, "m = M(at); hop6(m, -1.05, 1.05, 0, .55", "m = M(at); hop6(m, -.62"); exec(_cv, globals())
_t = np.array(toi(TDEN, (1.42, 1.34, 1.22))).astype(float); _m = _t[..., :3].mean((0, 1)); _t[..., :3] = _m * .30 + _t[..., :3] * .70; TDEN = Image.fromarray(_t.clip(0, 255).astype(np.uint8)); TD_S = toi(TDEN, (1.24, 1.23, 1.22)); TD_T = toi(TDEN, (.74, .74, .78))
GOT = mau_lai(VAN_S, (126, 92, 66), 112.); GOD = mau_lai(VAN_S, (104, 72, 54), 112.); GON = mau_lai(VAN_S, (152, 114, 80), 112.); GO_X = mau_lai(VAN_S, (78, 54, 44), 112.); GO_S = GOD; DO_ = TIM((150, 40, 40)); DO_S = TIM((206, 60, 52)); THEP = TIM((206, 212, 226)); THEP_T = TIM((128, 134, 154)); XANH = TIM((44, 56, 104)); XANH_S = TIM((66, 82, 142)); NUT_ = TIM((20, 18, 26))
def toi_dan(x0, x1, z0, m, tex=TDEN):                                                 # mặt ngoài tường nam thả xuống, tối dần
    n = 5; ys = np.linspace(HN - .3, SAU, n + 1)
    for i in range(n): k = 1 - .19 * i; hop6(m, x0, x1, ys[i + 1], ys[i], z0, z0 - .3, toi(tex, (k, k, k * 1.03)))
# ---- hình cửa sổ tuyết, cờ lớn ----
def _so_cua():
    h, w = 78, 26; y, x = np.mgrid[0:h, 0:w]; a = np.zeros((h, w, 4), np.uint8); t = y / h; c = np.array((150., 186, 226))[None, None] * (1.12 - .42 * t)[..., None]; c = np.round(c / 9) * 9; g = np.random.default_rng(3); a[..., :3] = c.clip(0, 255); a[..., 3] = 255
    for _ in range(34): i, j, r = int(g.integers(2, h - 3)), int(g.integers(2, w - 3)), int(g.integers(1, 3)); a[i:i + r, j:j + r, :3] = (240, 248, 255)
    s = y > h - 9 + 2.2 * np.sin(x / 3.1); a[s, :3] = (232, 240, 252); a[:, 12:14, :3] = (58, 54, 66); a[(y % 20 < 2), :3] = (58, 54, 66); return Image.fromarray(a)
CUA_ = _so_cua()
def _co_lon(w=84, h=132):                                                             # vải xanh thẫm viền vàng, thêu một ngọn thương và hai nhánh cuộn; không có chữ
    y, x = np.mgrid[0:h, 0:w]; day = h - 20 + 18 * (1 - np.abs(x - w / 2 + .5) / (w / 2)); v = y < day; a = np.zeros((h, w, 4), np.uint8); gap = 1 + .07 * np.round(np.sin(x / w * 5 * math.pi) * 2) / 2; a[..., :3] = (np.array((46., 58, 112))[None, None] * (gap * (1.08 - .22 * y / h))[..., None]).clip(0, 255); a[..., 3] = v * 255
    q = nd.distance_transform_edt(np.pad(v, 1))[1:-1, 1:-1]; V = np.array((226, 172, 76)); a[v & (q > 3) & (q <= 7), :3] = V; a[v & (q > 6) & (q <= 7), :3] = (152, 100, 42); a[v & (q > 10) & (q <= 11), :3] = (170, 118, 52); cx = w / 2 - .5; dx = np.abs(x - cx)
    a[(dx < 2) & (y > 40) & (y < 104), :3] = V; a[(dx < 1) & (y > 40) & (y < 104), :3] = (252, 220, 140); mui = (y > 18) & (y <= 44) & (dx < np.where(y < 34, (y - 18) * .5, (44 - y) * .8)); a[mui, :3] = (252, 224, 150); a[mui & (x > cx), :3] = V
    a[(dx < 8) & (np.abs(y - 47) < 2), :3] = V; a[(np.abs(np.hypot(dx - 13, y - 58) - 9) < 1.4) & ((dx > 10) | (y < 56)), :3] = V; a[(np.abs(np.hypot(dx - 11, y - 82) - 7) < 1.3) & (dx > 6), :3] = V; a[(np.hypot(dx, y - 104) < 4), :3] = (252, 220, 140); return Image.fromarray(a)
CO_L = _co_lon()
def co_lon(m, x, yt, z, tl=1.): w = CO_L.width * U * tl / 2; hop6(m, x - w - .3, x + w + .3, yt, yt + .22, z + .40, z + .14, VANG); dun_khoi(m, CO_L, .08, x, yt - CO_L.height * U * DOC * tl, z + .30, tl); [hop6(m, x + s * (w + .3) - .14, x + s * (w + .3) + .14, yt - .08, yt + .30, z + .46, z + .08, VANG_S) for s in (-1, 1)]
def cua_so(m, x, y, z, w=.62, h=3.5):
    hop6(m, x - w - .22, x + w + .22, y - .22, y + h + .22, z + .10, z - .02, TD_T); im = CUA_.resize((max(1, round(2 * w / U)), max(1, round(h * .839 / U))), 0); _qa(m, im, (x - w, y, z + .12), (x + w, y, z + .12), (x + w, y + h, z + .12), (x - w, y + h, z + .12), (0, 0, 1)); hop6(m, x - w - .34, x + w + .34, y - .36, y - .14, z + .34, z, TD_S)
def den_da(m, x, z, h=1.7, y=0.):                                                      # trụ đá thấp, lồng đèn vàng trên đầu
    hop6(m, x - .50, x + .50, y, y + .3, z + .50, z - .50, TD_S); hop6(m, x - .40, x + .40, y + .3, y + h, z + .40, z - .40, TDEN); hop6(m, x - .52, x + .52, y + h, y + h + .2, z + .52, z - .52, VANG_T); long_den(m, x, y + h + .2, z)
def long_den(m, x, y, z, r=.30):
    hop6(m, x - r - .08, x + r + .08, y, y + .10, z + r + .08, z - r - .08, VANG_T); hop6(m, x - r, x + r, y + .10, y + .86, z + r, z - r, SANG_); [hop6(m, x + a * r - .055, x + a * r + .055, y + .10, y + .86, z + b * r + .055, z + b * r - .055, VANG_T) for a in (-1, 1) for b in (-1, 1)]; hop6(m, x - r - .14, x + r + .14, y + .86, y + 1.0, z + r + .14, z - r - .14, VANG); hop6(m, x - .16, x + .16, y + 1.0, y + 1.2, z + .16, z - .16, VANG_T)
def den_tuong(m, x, y, z): hop6(m, x - .10, x + .10, y + 1.25, y + 1.42, z + .62, z, VANG_T); hop6(m, x - .16, x + .16, y + .9, y + 1.5, z + .10, z, VANG_T); long_den(m, x, y, z + .52, .24)
def cot(m, x, z, h, w=.62, ra=.62, tren=True):                                          # trụ tường nhô ra, đai vàng trên cao
    hop6(m, x - w, x + w, 0, h, z + ra, z - .2, TDEN); hop6(m, x - w - .12, x + w + .12, 0, .75, z + ra + .16, z - .2, TD_S); hop6(m, x - w - .14, x + w + .14, h, h + .42, z + ra + .16, z - .6, TD_S); tren and hop6(m, x - w - .06, x + w + .06, h - 1.1, h - .82, z + ra + .06, z - .1, VANG_T)
# ---- tường bắc ----
def tuong_bac(thang):
    m = M(at); D = 2.4; DOAN = [(-XR - 2.2, -14), (-14, -4), (-4, XS - RS - .8), (XS + RS + .8, 19), (19, XR + 2.2)] if thang else [(-XR - 2.2, -14), (-14, -5), (-5, 5), (5, 14), (14, XR + 2.2)]
    for a, b in DOAN:
        hop6(m, a, b, -.05, HB, ZB, ZB - D, TDEN, TD_T); hop6(m, a, b, 0, .55, ZB + .20, ZB - .1, TD_S); hop6(m, a, b, HB - .75, HB - .45, ZB + .18, ZB - .1, TD_S); hop6(m, a, b, HB, HB + .3, ZB + .14, ZB - .5, TD_S)
        n = max(1, round((b - a) / 2.6)); [hop6(m, x - .62, x + .62, HB + .3, HB + 1.0, ZB + .10, ZB - .46, TDEN) for x in (a + (b - a) * (i + .5) / n for i in range(n))]
    TRU = (-21.9, -16.8, -5.4, 1.0, 18.0, 21.9) if thang else (-21.9, -16.4, -10.6, 10.6, 16.4, 21.9)
    for x in TRU: cot(m, x, ZB, HB + .3)
    for x in ((-19.4, -3.6, 15.8, 20.0) if thang else (-19.2, -13.5, 13.5, 19.2)): cua_so(m, x, 2.3, ZB + .02, .74, 3.6)
    for x in ((3.0,) if thang else ()): co_treo(m, x, HB - 1.0, ZB + .04, .86)
    if thang:                                                                         # hai má thang, khung cửa sáng trên đỉnh thang
        for s in (-1, 1): x0, x1 = sorted((XS + s * RS, XS + s * (RS + .85))); hop6(m, x0, x1, 0, HB + .6, ZB + .5, ZS1 - 3, TDEN, TD_T); hop6(m, x0 - .08, x1 + .08, HB + .6, HB + .95, ZB + .62, ZB - 1.2, TD_S); hop6(m, x0 - .05, x1 + .05, 0, .6, ZB + .64, ZB, TD_S); den_tuong(m, (x0 + x1) / 2, 4.2, ZB + .5)
        zc = ZS1 - 1.9; hop6(m, XS - RS, XS + RS, HS - .1, HB + 3.6, zc, zc - .6, TDEN, TD_T); hop6(m, XS - 1.75, XS + 1.75, HS, HS + 3.5, zc + .10, zc - .1, VANG_T); hop6(m, XS - 1.45, XS + 1.45, HS, HS + 3.2, zc + .16, zc, SANG_); hop6(m, XS - 1.45, XS + 1.45, HS, HS + 1.0, zc + .20, zc, TIM((255, 206, 118))); hop6(m, XS - RS, XS + RS, HB + 3.6, HB + 3.95, zc + .2, zc - .7, TD_S)
        for s in (-1, 1): co_treo(m, XS + s * (RS + .42) + s * 2.2, HB - 1.0, ZB + .04, .86) if s > 0 else None
    return m
MH['tuong_bac'] = tuong_bac(True); MH['tuong_bac_3'] = tuong_bac(False)
# ---- hai tường hông (giật cấp), tường nam thấp ----
for ten, s in (('tuong_tay', -1), ('tuong_dong', 1)):
    m = M(at); B = lambda a, b: sorted((s * a, s * b))
    x0, x1 = B(XH, XR + 2.2); hop6(m, x0, x1, 0, HB, Z0, ZB, TDEN, TD_T); hop6(m, x0 - .06, x1 + .06, HB, HB + .4, Z0 + .10, Z0 - .5, TD_S); hop6(m, x0, x1, 0, .55, Z0 + .18, Z0 - .1, TD_S); hop6(m, x0, x1, HB - .75, HB - .45, Z0 + .16, Z0 - .1, TD_S)
    x0, x1 = B(XR, XR + 2.2)
    for a, b in ((Z0, -2), (-2, 4), (4, Z1)):
        hop6(m, x0, x1, 0, HH, b, a, TDEN, TD_T); xm = B(XR - .10, XR + .45); hop6(m, xm[0], xm[1], HH, HH + .3, b, a, TD_S); n = 3
        for i in range(n): zc = a + (b - a) * (i + .5) / n; hop6(m, xm[0] + .03, xm[1] - .03, HH + .3, HH + .9, zc + .55, zc - .55, TDEN)
        xb = B(XR - .20, XR + .1); hop6(m, xb[0], xb[1], 0, .55, b, a, TD_S)
    for z in (-7.4, 1.6, 9.2): xb = B(XR - .55, XR + 2.3); hop6(m, xb[0], xb[1], 0, HH + .5, z + .7, z - .7, TDEN); xc = B(XR - .70, XR + 2.4); hop6(m, xc[0], xc[1], HH + .5, HH + .9, z + .85, z - .85, TD_S); hop6(m, xc[0], xc[1], 0, .7, z + .85, z - .85, TD_S)
    for z in (-3, 6): x = s * (XR - .55); hop6(m, *sorted((x, s * XR)), 3.0, 3.18, z + .08, z - .08, VANG_T); long_den(m, x, 1.85, z, .26); hop6(m, x - .03, x + .03, 2.9, 3.1, z + .03, z - .03, VANG_T)
    x0, x1 = B(XH, XR + 2.2); hop6(m, x0, x1, 0, HN, ZN + 2, Z1, TDEN, TD_T); toi_dan(x0, x1, ZN + 2.02, m); hop6(m, x0 - .05, x1 + .05, HN, HN + .3, ZN + 2.1, ZN + 1.5, TD_S); xm = B(XH - .06, XH + .5); hop6(m, xm[0], xm[1], HN, HN + .3, ZN + 1.5, Z1, TD_S)
    hop6(m, *B(XH + .5, XR + 2.2), HN, HN + .28, Z1 + .5, Z1, TD_S); MH[ten] = m
m = M(at)
for s in (-1, 1):
    B = lambda a, b: sorted((s * a, s * b))
    for a, b in ((4.9, 11), (11, 17), (17, XH)):
        x0, x1 = B(a, b); hop6(m, x0, x1, 0, HN, ZN + 2, ZN, TDEN, TD_T); toi_dan(x0, x1, ZN + 2.02, m); hop6(m, x0, x1, HN, HN + .3, ZN + 2.1, ZN + 1.6, TD_S); hop6(m, x0, x1, HN, HN + .3, ZN + .4, ZN - .06, TD_S); n = 3
        for i in range(n): x = x0 + (x1 - x0) * (i + .5) / n; hop6(m, x - .6, x + .6, HN + .3, HN + .75, ZN + 2.06, ZN + 1.62, TDEN)
    for x in (11, 17, 23.6):
        x *= s; hop6(m, x - .75, x + .75, HN - .2, HN + .75, ZN + 2.7, ZN + 1.4, TD_S)
        for i, (y0, y1) in enumerate(((-1.4, HN - .2), (-3.4, -1.4), (-5.6, -3.4), (SAU, -5.6))): k = 1.05 - .24 * i; hop6(m, x - .62, x + .62, y0, y1, ZN + 2.5, ZN + 1.8, toi(TDEN, (k, k, k)))
    for x in (8, 14, 20): co_treo(m, s * x, HN - .35, ZN + 2.04, .74)
MH['tuong_nam'] = m
# ---- cửa nam: hai trụ lớn, hai cánh gỗ mở vào trong, lối đá ----
m = M(at)
for s in (-1, 1):
    x = s * 4.1; hop6(m, x - .95, x + .95, 0, 3.0, ZN + 2.3, ZN - .2, TDEN); hop6(m, x - 1.08, x + 1.08, 0, .7, ZN + 2.45, ZN - .34, TD_S); hop6(m, x - 1.1, x + 1.1, 3.0, 3.35, ZN + 2.46, ZN - .36, TD_S); [hop6(m, x - 1.0, x + 1.0, y, y + .26, ZN + 2.36, ZN - .26, VANG) for y in (.9, 2.5)]; long_den(m, x, 3.35, ZN + 1.1, .34); toi_dan(x - .95, x + .95, ZN + 2.32, m)
    q = lambda z_: (s * (3.15 - .25 * (ZN - z_)), z_)
    (xa, za), (xb, zb) = q(ZN + .1), q(ZN - 2.7); thanh(m, (xa, 1.25, za), (xb, 1.25, zb), .22, 2.4, GOD); [thanh(m, (xa, y, za), (xb, y, zb), .30, .16, VANG_T) for y in (.45, 1.25, 2.1)]; thanh(m, (xa, 2.5, za), (xb, 2.5, zb), .30, .14, VANG); hop6(m, xb - .16, xb + .16, 0, 2.6, zb + .14, zb - .14, VANG_T)
hop6(m, -3.2, 3.2, -.5, .0, 21, ZD - .02, TD_S, toi(D_LON, (.94, .92, 1.0))); n = 4; ys = np.linspace(-.5, SAU, n + 1); [hop6(m, -3.0, 3.0, ys[i + 1], ys[i], 20.9, 16, toi(TDEN, (.9 - .2 * i,) * 3)) for i in range(n)]
for s in (-1, 1): hop6(m, s * 3.2 - .26, s * 3.2 + .26, -.4, .42, 21, ZN + 2.4, TD_S); den_da(m, s * 3.2, 20.4, .9)
MH['cua_nam'] = m
# ---- thang ----
m = M(at); cau_thang(m, 2 * RS - .9, HS, ZS0 - ZS1, toi(D_LON, (.96, .94, 1.04)), toi(D_LON, (.70, .67, .76)), TDEN, TD_S, w_ma=.42, h_ma=.5, h_bac=.36); hop6(m, -RS, RS, HS - .5, HS, ZS1 - ZS0, ZS1 - ZS0 - 2, TD_S, toi(D_LON, (1.1, 1.0, .92))); MH['thang'] = m
m = M(at); den_da(m, 0, 0, 1.6); MH['den_da'] = m
# ---- bục giáo đầu, bệ thờ thương ----
def buc(rong, sau, cao):
    m = M(at); hop6(m, -rong, rong, 0, cao, 0, -sau, GOD, GOT); hop6(m, -rong - .1, rong + .1, cao, cao + .14, .14, -.3, VANG); hop6(m, -rong - .1, rong + .1, 0, .22, .16, -.1, GO_X); [hop6(m, *sorted((s * (rong - .12), s * (rong + .1))), cao, cao + .14, .1, -sau, VANG) for s in (-1, 1)]
    n = round(rong / 1.1); [hop6(m, x - .07, x + .07, .22, cao, .06, 0, VANG_T) for x in np.linspace(-rong + .2, rong - .2, n) if abs(x) > 1.8]
    for i in range(3): h = cao * (3 - i) / 4; hop6(m, -1.7, 1.7, 0, h, .5 * (i + 1), .5 * i, GOD, GON); hop6(m, -1.7, 1.7, h - .08, h + .03, .5 * (i + 1) + .04, .5 * (i + 1) - .1, VANG_T)
    for s in (-1, 1):
        a, b = 2.05, rong - .1; Y = cao + .14
        for x in np.linspace(a, b, max(3, round((b - a) / 1.6) + 1)): hop6(m, s * x - .11, s * x + .11, Y, Y + .95, -.02, -.24, GO_S); hop6(m, s * x - .15, s * x + .15, Y + .95, Y + 1.10, .02, -.28, VANG)
        thanh(m, (s * a, Y + .72, -.13), (s * b, Y + .72, -.13), .14, .16, GON); thanh(m, (s * a, Y + .32, -.13), (s * b, Y + .32, -.13), .10, .10, GO_S)
    return m
m = buc(5.0, 4.5, 1.15); Y = 1.15
hop6(m, -2.0, 2.0, Y + .95, Y + 1.12, -1.5, -2.9, DO_, DO_S); hop6(m, -2.05, 2.05, Y + .88, Y + .96, -1.45, -2.95, VANG_T); [hop6(m, s * 1.7 - .13, s * 1.7 + .13, Y, Y + .9, z, z - .26, GO_X) for s in (-1, 1) for z in (-1.6, -2.55)]; hop6(m, -.62, .62, Y + .1, Y + 1.14, -1.40, -1.52, XANH); hop6(m, -.62, .62, Y + .1, Y + .22, -1.36, -1.5, VANG)
hop6(m, -1.3, -.2, Y + 1.12, Y + 1.18, -1.8, -2.5, TIM((232, 218, 184))); hop6(m, -1.38, -1.22, Y + 1.12, Y + 1.28, -1.75, -2.55, VANG_T); hop6(m, -.28, -.12, Y + 1.12, Y + 1.28, -1.75, -2.55, VANG_T); tien(m, [(.12, Y + 1.12), (.22, Y + 1.3), (.16, Y + 1.44)], THEP, 10, 40, .8, -2.1); hop6(m, -.7, .7, Y, Y + .9, -3.2, -3.7, GOD); hop6(m, -.7, .7, Y + .9, Y + 2.0, -3.6, -3.75, GOD)
co_lon(m, 0, 6.35, -4.5, 1.0); [den_da(m, s * 4.2, -3.6, .8, Y) for s in (-1, 1)]; MH['buc'] = m
m = buc(8.6, 4.5, 1.15); [co_lon(m, x, 6.35 if x == 0 else 6.0, -4.5, 1.05 if x == 0 else .86) for x in (-6, 0, 6)]
for s in (-1, 1): hop6(m, s * 2.1 - .18, s * 2.1 + .18, Y, Y + 1.5, -1.7, -2.1, GO_X); hop6(m, s * 2.1 - .5, s * 2.1 + .5, Y, Y + .2, -1.4, -2.4, VANG_T); hop6(m, s * 2.1 - .30, s * 2.1 + .30, Y + 1.5, Y + 1.66, -1.6, -2.2, VANG); [hop6(m, s * 2.1 - .13, s * 2.1 + .13, Y + 1.66, Y + 2.0, z, z - .14, VANG) for z in (-1.62, -2.04)]
yk = Y + 1.80; thanh(m, (-3.9, yk, -1.9), (2.9, yk, -1.9), .17, .17, TIM((110, 54, 44))); [hop6(m, x - .08, x + .08, yk - .13, yk + .13, -1.77, -2.03, VANG) for x in (-3.9, -3.2, -1.1, 1.0, 2.5)]; hop6(m, 2.55, 2.95, yk - .30, yk + .16, -1.72, -2.08, DO_S); hop6(m, 2.62, 2.88, yk - .62, yk - .28, -1.78, -2.02, DO_)
for a_, b_, w_ in ((2.9, 3.3, .30), (3.3, 3.8, .44), (3.8, 4.3, .26), (4.3, 4.7, .10)): thanh(m, (a_, yk, -1.9), (b_, yk, -1.9), .10, w_, THEP if a_ > 3 else VANG)
[den_da(m, s * 7.6, -3.4, .8, Y) for s in (-1, 1)]; [(tien(m, [(.16, Y), (.24, Y + .3), (.10, Y + .4)], VANG_T, 10, 40, s * .9, -1.0), hop6(m, s * .9 - .05, s * .9 + .05, Y + .4, Y + .75, -.95, -1.05, DO_S)) for s in (-1, 1)]; MH['be_tho'] = m
# ---- giá thương năm ngọn tua đỏ ----
m = M(at)
for s in (-1, 1): hop6(m, s * 1.75 - .13, s * 1.75 + .13, 0, 1.75, .13, -.13, GO_X); hop6(m, s * 1.75 - .16, s * 1.75 + .16, 0, .20, .55, -.55, GO_X); hop6(m, s * 1.75 - .17, s * 1.75 + .17, 1.75, 1.9, .17, -.17, VANG_T)
for y in (.42, 1.42): hop6(m, -1.75, 1.75, y, y + .20, .20, -.20, GOT)
for i in range(5): x = -1.32 + .66 * i; h = 3.05 + .10 * (i % 2); thanh(m, (x, .24, .02), (x, h, -.10), .11, .11, (GOT, TIM((126, 52, 46)))[i % 2]); hop6(m, x - .13, x + .13, h - .26, h - .02, .04, -.22, DO_S); hop6(m, x - .09, x + .09, h - .52, h - .24, .01, -.19, DO_); [hop6(m, x - w_, x + w_, h + a_, h + b_, -.05, -.13, t_) for a_, b_, w_, t_ in ((-.02, .08, .08, VANG), (.08, .20, .09, THEP_T), (.20, .42, .14, THEP), (.42, .62, .10, THEP), (.62, .80, .06, THEP_T), (.80, .92, .03, THEP_T))]
MH['gia_thuong'] = m
# ---- giá treo giáp (tầng 2): bệ đá thấp, bộ giáp mẫu xám đứng yên ----
_g = Image.open(KIM + 'thap_thiet_ve/quai/giap_trong_2.png').convert('RGBA'); _g = _g.crop(_g.getbbox()); _a = np.array(_g).astype(float); _l = _a[..., :3] @ np.array([.3, .59, .11]); _a[..., :3] = _a[..., :3] * .75 + (_l[..., None] * .75 + 26) * np.array((.80, .82, .96)); GMAU = Image.fromarray(_a.clip(0, 255).astype(np.uint8))
m = M(at); hop6(m, -3.4, 3.4, 0, .5, 1.1, -1.5, TD_S, toi(D_LON, (.86, .86, 1.0))); hop6(m, -3.5, 3.5, .5, .62, 1.2, -1.6, VANG_T); hop6(m, -3.4, 3.4, .62, .66, 1.1, -1.5, TDEN); dun_khoi(m, GMAU, .3, 0, .66, -.2, .95); [co_treo(m, s * 2.7, 6.0, -1.66, .86) for s in (-1, 1)]; [den_da(m, s * 2.8, -.6, .5, .66) for s in (-1, 1)]; MH['gia_giap'] = m
# ---- thùng gỗ, thùng tròn, cuộn thừng ----
m = M(at); hop6(m, -.85, .85, 0, 1.45, .75, -.75, GOT, GON); [hop6(m, s * .78 - .12, s * .78 + .12, 0, 1.52, .82, -.82, GO_X) for s in (-1, 1)]; [hop6(m, -.9, .9, y, y + .2, .82, .74, GO_X) for y in (0, 1.28)]; thanh(m, (-.7, .2, .79), (.7, 1.28, .79), .06, .18, GO_X); [hop6(m, s * .78 - .16, s * .78 + .16, y, y + .24, .86, .6, VANG_T) for s in (-1, 1) for y in (-.0, 1.26)]; MH['hom'] = m
m = M(at); tien(m, [(.56, 0), (.70, .5), (.70, .95), (.58, 1.45)], GOT, 14, 60); tien(m, [(.02, 1.40), (.56, 1.40)], GON, 14, 60); [tien(m, [(r_, y), (r_ + .03, y + .13)], THEP_T, 14, 60) for r_, y in ((.64, .22), (.66, 1.06))]; MH['thung_tron'] = m
m = M(at); [tien(m, [(.30, y), (.62, y + .02), (.70, y + .11), (.62, y + .20), (.30, y + .22)], TIM((186, 148, 96) if i % 2 else (166, 128, 80)), 14, 60) for i, y in enumerate((0, .2, .4))]; MH['cuon_thung'] = m
moc('do')
