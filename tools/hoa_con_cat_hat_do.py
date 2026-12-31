# Phần đồ 3D của tools/hoa_con_cat_hat.py: mặt cát, lều vá, cờ đen, giá đao, bếp lửa, kiện hàng, đá hát có lỗ, tháp đổ, bậc đá đỏ, lau trắng, liễu đỏ.
moc('bat dau do')
from PIL import ImageOps, ImageFilter
class _A: n = 1.
muon('hoa_hoang_sa_do.py', '# ======================== mặt cát: kéo đỉnh', '# ======================== núi đá đỏ')
AIS = HOA + 'hoang_sa/ai/'; hs = lambda k: anh(k, AIS); ap = lambda k: Image.open(HOA + 'phuong_hoang_son/ai/' + k + '.png').convert('RGBA')
VT = [van_da(ap("vach_2"), (92., 40, 42), (168., 78, 56), (226., 140, 94)), van_da(ap('vach_2').transpose(Image.FLIP_LEFT_RIGHT).crop((40, 0, 256, 160)), (104., 50, 48), (178., 84, 60), (222., 138, 96))]; DINH = (204., 128, 90)
GKHO = toi(GO_X, (.80, .80, .74)); DAY_ = phang((150, 112, 74)); GOC = Image.open(HOA + 'con_cat_hat/anh_goc.png').convert('RGB')
dk = lambda a: Image.fromarray(np.dstack([a[..., :3].clip(0, 255), a[..., 3]]).astype(np.uint8))

# ======================== đá hát, tháp đổ: cắt thẳng từ ảnh gốc, dựng dày thành khối ========================
def cat(poly, lo=(), tl=.72, chan=14):                                                       # poly, lo: toạ độ trên ảnh gốc; chan: kéo dài chân xuống dưới mặt cát
    x0, y0 = min(p[0] for p in poly) - 2, min(p[1] for p in poly) - 2; x1, y1 = max(p[0] for p in poly) + 2, max(p[1] for p in poly); S = 4
    m = Image.new('L', ((x1 - x0) * S, (y1 - y0) * S)); D = ImageDraw.Draw(m); D.polygon([((a - x0) * S, (b - y0) * S) for a, b in poly], fill=255)
    for cx, cy, rx, ry in lo: D.ellipse([(cx - rx - x0) * S, (cy - ry - y0) * S, (cx + rx - x0) * S, (cy + ry - y0) * S], fill=0)
    c = np.array(GOC.crop((x0, y0, x1, y1))).astype(float); sang = (lum(c) > 178) & (c[..., 2] > 120) | (c[..., 0] - c[..., 2] > 118) & (c[..., 1] - c[..., 2] > 62) & (lum(c) < 150); sang[:round((y1 - y0) * .72)] = False      # bông lau, lá cỏ vẽ đè lên chân đá: lấp bằng đá bên cạnh
    if sang.any(): i_ = nd.distance_transform_edt(nd.binary_dilation(sang, iterations=1), return_distances=False, return_indices=True); c = c[i_[0], i_[1]]
    w, h = round((x1 - x0) * tl), round((y1 - y0) * tl); im = Image.fromarray(c.astype(np.uint8)).resize((w, h), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1, 70, 0)); a = np.dstack([np.array(im).astype(float), np.where(np.array(m.resize((w, h), Image.BOX)) > 127, 255., 0)])
    v = (a[..., 3] > 0) & ~nd.binary_erosion(a[..., 3] > 0, border_value=0); a[v, :3] *= .80; a = np.concatenate([a, a[-1:-chan - 1:-1]]); a[..., :3] = np.round(a[..., :3] / 6) * 6; return dk(a), chan
TREN_ = mat_dinh((206, 142, 100), 17, 96); HONG_ = toi(VT[0], (.80, .78, .80))
def dung(k, im, chan, day):                                                                   # như dun_khoi nhưng mặt trên, hai cạnh, lòng lỗ lấy chất đá thật, không kéo vệt màu
    m = M(at); a = np.array(im.convert('RGBA')); a[a[..., 3] < 128] = 0; H, W = a.shape[:2]; s_ = a[..., 3] > 0; p = np.pad(s_, 1); X = lambda c: (c - W / 2) * U; Y = lambda r: (H - r - chan) * U * DOC; z, zs = day / 2, -day / 2
    ax, ay = at.patch(Image.fromarray(a)); uv = (ax + .02, ay + .02, ax + W - .02, ay + H - .02); m.quad((X(0), Y(H), z), (X(W), Y(H), z), (X(W), Y(0), z), (X(0), Y(0), z), uv, (0, 0, 1)); m.quad((X(0), Y(H), zs), (X(W), Y(H), zs), (X(W), Y(0), zs), (X(0), Y(0), zs), uv, (0, 0, -1))
    D_ = round(day / U); tr = lat2(TREN_, W, D_); ho = lat2(HONG_, D_, H); tx, ty = at.patch(tr); hx, hy = at.patch(ho)
    def chay_(v):
        i = np.flatnonzero(np.diff(np.concatenate(([0], v.astype(int), [0])))); return zip(i[::2], i[1::2])
    for r in range(H):
        for c0, c1 in chay_(s_[r] & ~p[r, 1:-1]): m.quad((X(c0), Y(r), z), (X(c1), Y(r), z), (X(c1), Y(r), zs), (X(c0), Y(r), zs), (tx + c0 + .02, ty + .02, tx + c1 - .02, ty + D_ - .02), (0, 1, 0))
        for c0, c1 in chay_(s_[r] & ~p[r + 2, 1:-1]): m.quad((X(c0), Y(r + 1), zs), (X(c1), Y(r + 1), zs), (X(c1), Y(r + 1), z), (X(c0), Y(r + 1), z), (tx + c0 + .02, ty + .02, tx + c1 - .02, ty + D_ - .02), (0, -1, 0))
    for c in range(W):
        for sd, ke in ((-1, p[1:-1, c]), (1, p[1:-1, c + 2])):
            for r0, r1 in chay_(s_[:, c] & ~ke):
                xx = X(c if sd < 0 else c + 1); m.quad((xx, Y(r1), -sd * z), (xx, Y(r1), sd * z), (xx, Y(r0), sd * z), (xx, Y(r0), -sd * z), (hx + .02, hy + r0 + .02, hx + D_ - .02, hy + r1 - .02), (sd, 0, 0))
    MH[k] = m
da_a = cat([(238, 332), (243, 308), (246, 290), (246, 275), (250, 254), (255, 246), (270, 238), (273, 222), (275, 208), (283, 200), (300, 194), (307, 185), (318, 184), (323, 178), (335, 170), (345, 167), (362, 168), (371, 174), (371, 214), (367, 222), (367, 292), (371, 308), (374, 320), (375, 332)], [(321, 270, 16.5, 21.5)], .92)
da_b = cat([(384, 334), (387, 318), (388, 302), (391, 283), (394, 270), (402, 264), (412, 257), (424, 255), (433, 262), (437, 272), (439, 290), (441, 306), (445, 322), (448, 334)], [(415, 300, 8.6, 11.8)], .92)
da_c = cat([(1013, 796), (1013, 770), (1015, 752), (1022, 746), (1048, 740), (1062, 742), (1078, 745), (1094, 755), (1097, 758), (1103, 740), (1106, 716), (1111, 696), (1118, 684), (1130, 673), (1145, 668), (1152, 660), (1168, 656), (1180, 660), (1198, 672), (1208, 686), (1216, 702), (1221, 722), (1225, 745), (1230, 765), (1236, 780), (1238, 796)], [(1169, 743, 17.4, 22.6)], .80)
dung('da_hat_a', *da_a, 1.3); dung('da_hat_b', *da_b, .8); dung('da_hat_c', *da_c, 1.2)
th_a = cat([(1418, 326), (1419, 300), (1421, 290), (1427, 283), (1428, 250), (1434, 246), (1435, 214), (1440, 206), (1452, 204), (1470, 203), (1490, 207), (1493, 215), (1494, 245), (1498, 250), (1499, 284), (1504, 290), (1508, 305), (1508, 326)], (), 1.12)
th_b = cat([(1338, 334), (1338, 306), (1342, 300), (1342, 278), (1350, 272), (1366, 269), (1375, 275), (1378, 290), (1378, 304), (1380, 334)], (), 1.12)
th_c = cat([(1308, 334), (1309, 318), (1318, 314), (1327, 320), (1329, 327), (1337, 324), (1340, 334)], (), 1.3)
dung('thap_to', *th_a, 2.6); dung('thap_nho', *th_b, 1.6); dung('thap_vun', *th_c, 1.3)

# ======================== đá đỏ ========================
for k, r, h, sd in (('da_nho', .52, .5, 3), ('da_nho_b', .38, .34, 4), ('da_vua', .9, 1.05, 5), ('da_to', 1.35, 1.9, 9)): m = M(at); V2 = Vach(VT, DINH, sd); V2.cot(m, 0, 0, r, h, -.06, False); V2.cot(m, r * .95, r * .3, r * .55, h * .55, -.05, False); MH[k] = m
VT_B = [van_da(ap('vach_2'), (78., 34, 40), (148., 66, 52), (206., 118, 80)), VT[1]]; DINH_B = (178., 100, 74)
def bac_da(k, cot_, sd):                                                                      # bậc đá đỏ: phiến đá nứt nẻ xếp tầng, tầng trên lùi vào
    m = M(at); V2 = Vach(VT_B, DINH_B, sd); [V2.cot(m, x, z, r, h, y0, False) for x, z, r, h, y0 in cot_]; MH[k] = m
bac_da('bac_a', [(-2.3, .1, 1.45, 1.15, -.1), (0, .25, 1.6, 1.25, -.1), (2.2, .1, 1.4, 1.05, -.1), (-1.3, -.35, 1.25, 1.95, -.1), (1.0, -.4, 1.2, 1.8, -.1), (-.3, -.5, .9, 2.45, -.1), (3.6, .55, .75, .6, -.1), (-3.6, .6, .7, .5, -.1), (1.0, 1.55, .7, .5, -.1), (-1.3, 1.5, .5, .35, -.1)], 3)
bac_da('bac_b', [(-1.3, .1, 1.3, 1.1, -.1), (.8, .15, 1.35, 1.4, -.1), (-.3, -.4, 1.05, 2.0, -.1), (2.2, .5, .7, .5, -.1), (-.2, 1.3, .5, .4, -.1)], 5)
bac_da('bac_c', [(-1.1, .1, 1.2, .85, -.1), (.9, .05, 1.2, 1.1, -.1), (.2, -.4, .9, 1.6, -.1), (-.4, 1.2, .55, .4, -.1)], 8)
bac_da('bac_n', [(-.5, 0, .75, .55, -.1), (.55, .2, .6, .4, -.1)], 11)
m = M(at); g = np.random.default_rng(6); V2 = Vach(VT, DINH, 21)                              # đá vụn quanh chân tháp
for x, z, r, h in ((-3.0, .9, .5, .7), (-2.2, 1.5, .34, .4), (2.6, 1.2, .6, .8), (3.5, .5, .42, .5), (1.4, 1.9, .3, .3), (-3.9, .2, .34, .36), (4.3, 1.3, .28, .3)): V2.cot(m, x, z, r, h, -.05, False)
MH['da_vun'] = m

# ======================== lều vải vá ========================
def vai_tam(w, h, mau, seed, dam=.0):                                                         # tấm vải may ghép dọc: mỗi khổ một màu, đường chỉ, miếng vá, bạc nắng ở trên, bẩn ở dưới
    g = np.random.default_rng(seed); w, h = max(8, round(w)), max(8, round(h)); n = len(mau); y, x = np.mgrid[0:h, 0:w]; me = np.round(np.arange(1, n) * w / n + g.uniform(-2, 2, n - 1)); i = np.digitize(x, me); a = np.array(mau, float)[i]
    nz = nd.gaussian_filter(g.standard_normal((h // 2 + 1, w // 2 + 1)), (3, 1.6)); nz = np.kron(nz / nz.std(), np.ones((2, 2)))[:h, :w]; k = 1 + .05 * np.round(nz * 1.4) / 1.4 + .03 * ((x + y) % 2) + .05 * np.sin(x * .55 + nz) - .17 * np.clip((y / h - .55) / .45, 0, 1) - dam
    a *= k[..., None]
    for e in me: a[:, int(e)] *= .62; a[::3, max(0, int(e) - 1)] *= 1.18
    for _ in range(max(1, round(w * h / 5200))):                                              # miếng vá khâu tay
        pw, ph = g.integers(9, 17), g.integers(8, 14); px_, py = g.integers(2, max(3, w - pw - 2)), g.integers(3, max(4, h - ph - 3)); c = np.array(((186, 142, 96), (158, 62, 48), (212, 186, 142), (136, 96, 66))[g.integers(4)], float); s_ = a[py:py + ph, px_:px_ + pw]; s_[:] = c * (1 + .04 * nz[py:py + ph, px_:px_ + pw])[..., None]
        s_[0] *= .66; s_[-1] *= .66; s_[:, 0] *= .66; s_[:, -1] *= .66; a[py - 1, px_:px_ + pw:3] = (92, 52, 40); a[min(h - 1, py + ph), px_:px_ + pw:3] = (92, 52, 40)
    a[:2] *= .84; return Image.fromarray(np.dstack([a.clip(0, 255), np.full((h, w), 255.)]).astype(np.uint8))
def diem_vai(w, mau, seed, h=15):                                                             # diềm mép lều: tua rách so le
    g = np.random.default_rng(seed); w = max(8, round(w)); im = np.array(vai_tam(w, h, mau, seed)).astype(float); x = np.arange(w); d = h - 1 - np.round(4.4 * np.abs(np.sin(x * .19 + .4)) + g.integers(0, 3, w // 2 + 1).repeat(2)[:w]); y = np.mgrid[0:h, 0:w][0]; im[y > d, 3] = 0; im[(y > d - 1.5) & (y <= d), :3] *= .66; im[0, :, :3] *= .7; return dk(im)
DO_L, KEM_L, NAU_L = (146, 44, 42), (194, 154, 110), (134, 92, 66); TOI_L = phang((44, 26, 28)); VTUONG = [(156, 112, 78), (142, 100, 70), (164, 122, 84)]
def tam(m, A, B, C, D, tex, vong=.0, tre=.0, nu=13, nv=7):                                    # tấm vải căng A B (mép dưới, trái sang phải nhìn từ ngoài) C D (mép trên phải, trái); vong: võng giữa tấm; tre: mép dưới trễ giữa hai cột
    A, B, C, D = (np.array(p, float) for p in (A, B, C, D)); u, v = np.meshgrid(np.linspace(0, 1, nu), np.linspace(0, 1, nv)); u, v = u[..., None], v[..., None]; P = (A * (1 - u) + B * u) * (1 - v) + (D * (1 - u) + C * u) * v
    n = np.cross(B - A, (C + D) / 2 - (A + B) / 2); n /= np.linalg.norm(n); P = P - n * (vong * np.sin(np.pi * v) * (.55 + .45 * np.sin(np.pi * u))); P[..., 1] -= (tre * np.sin(np.pi * u) * (1 - v) ** 1.5)[..., 0]
    luoi(m, P, tex, np.concatenate([u * (tex.width - 1), (1 - v) * (tex.height - 1)], -1)); return P
KC = lambda a, b: math.dist(a, b) / U
def leu(k, W, D, he, H, rl, mau, cua, seed, mai_truoc=0., mo=0.):
    """lều bốn mái: W, D bề ngang, sâu; he cao mép mái; H đỉnh; rl dài nóc; mau: màu từng khổ vải mái trước; cua: bề rộng cửa; mai_truoc: mái hiên chìa ra; mo > 0: mặt trước mở hẳn"""
    m = M(at); a, b = W / 2, D / 2; FL, FR, BL, BR = (-a, he, b), (a, he, b), (-a, he, -b), (a, he, -b); L, R_ = (-rl / 2, H, 0), (rl / 2, H, 0); sg = .20 + W * .018; sl = KC((0, he, b), (0, H, 0)); sl2 = KC((a, he, 0), R_)
    lat = lambda q: q[::-1]; m2 = list(mau)
    for A, B, C, D__, w, h, q, s_ in ((FL, FR, R_, L, W / U, sl, m2, 1), (BR, BL, L, R_, W / U, sl, lat(m2), 2), (BL, FL, L, L, D / U, sl2, [mau[-1], mau[0], mau[-1]], 3), (FR, BR, R_, R_, D / U, sl2, [mau[0], mau[-1], mau[0]], 4)): tam(m, A, B, C, D__, vai_tam(w, h, q, seed * 10 + s_), sg, .16)
    # vách vải: chân loe ra, cắm vào cát
    f = .24; g0 = -.06; tw = lambda w, s_: vai_tam(w / U, he / U, (VTUONG * 4)[:max(2, round(w / 1.3))], seed * 10 + s_, .05)
    ng = lambda x, z: (x * (1 + f / a), g0, z * (1 + f / b))
    tam(m, ng(a, -b), ng(-a, -b), (-a, he, -b), (a, he, -b), tw(W, 5), .05); tam(m, ng(-a, -b), ng(-a, b), (-a, he, b), (-a, he, -b), tw(D, 6), .05); tam(m, ng(a, b), ng(a, -b), (a, he, -b), (a, he, b), tw(D, 7), .05)
    c = cua / 2
    if not mo:
        for e in (-1, 1): q = (ng(-a, b), (-c, g0, b + f), (-c * .86, he, b), (-a, he, b)) if e < 0 else ((c, g0, b + f), ng(a, b), (a, he, b), (c * .86, he, b)); tam(m, *q, tw(a - c, 8 + e), .04)
        for e in (-1, 1): w_ = .62; p = [(e * c * 1.02, g0, b + f + .03), (e * (c - .16), g0, b + f + .06), (e * (c - w_), he - .1, b + .10), (e * c * .9, he, b + .06)]; p = p if e < 0 else [p[1], p[0], p[3], p[2]]; tam(m, *p, vai_tam(18, he / U, [KEM_L], seed + 40), .03, 0, 5, 5)      # vạt cửa vén
    zs = b - (1.3 if not mo else D * .62); zt = b + .04; ww = c if not mo else a - .12                                                    # trong lều tối
    _qa(m, TOI_L, (-ww, 0, zs), (ww, 0, zs), (ww, he, zs), (-ww, he, zs), (0, 0, 1)); _qa(m, phang((92, 58, 46)), (-ww, .03, zt + .1), (ww, .03, zt + .1), (ww, .03, zs), (-ww, .03, zs), (0, 1, 0))
    for e in (-1, 1): q = [(e * ww, 0, zs), (e * ww, 0, zt), (e * ww, he, zt), (e * ww, he, zs)]; q = q if e < 0 else [q[1], q[0], q[3], q[2]]; _qa(m, phang((66, 40, 36)), *q, (-e, 0, 0))
    if mo:                                                                                    # trong lều mở: thảm, đệm
        THAM = tham_dai(W * .62, D * .36); hop6(m, -W * .31, W * .31, .03, .08, b - .3, b - .3 - D * .36, phang((112, 22, 34)), THAM); hop6(m, -W * .30, -W * .08, .08, .34, b - 1.0, b - 1.7, phang((150, 58, 48)), phang((178, 74, 56)))
    # diềm quanh mái
    i0 = len(m.v); hd = 15 * U
    for A, B, w, s_ in ((FL, FR, W, 1), (BL, FL, D, 3), (FR, BR, D, 4)):
        A_, B_ = np.array(A, float), np.array(B, float); n = np.cross(B_ - A_, (0, 1, 0)); n = n / np.linalg.norm(n) * .05; tam(m, A_ + n - (0, hd, 0), B_ + n - (0, hd, 0), B_ + n + (0, .05, 0), A_ + n + (0, .05, 0), diem_vai(w / U, (m2 if s_ == 1 else [mau[-1], mau[0], mau[-1]]), seed * 7 + s_), 0, .0, 13, 2)
        for j in range(len(m.v) - (13 - 1) * 6, len(m.v)): p = m.v[j]; t = np.dot(p - A_, B_ - A_) / np.dot(B_ - A_, B_ - A_); m.v[j] = p - np.array((0, .16 * math.sin(math.pi * min(1, max(0, t))), 0))
    vai_rung(m, i0, lambda p: .10 * min(1, max(0, (he - p[1]) / hd)))
    # cột, dây, nóc
    for x, z in ((-a - .16, b + .16), (a + .16, b + .16), (-a - .16, -b - .16), (a + .16, -b - .16)):
        e, e2 = np.sign(x), np.sign(z); ong(m, [(x, -.2, z), (x + .03, he * .5, z), (x - .02 * e, he + .55, z)], [.115, .105, .085], GKHO, 7, seed); tien(m, [(.115, he - .05), (.14, he + .02), (.115, he + .1)], DAY_, 7, 30, x, z)
        ong(m, [(x, he + .3, z), (x + e * 1.05, .02, z + e2 * .5)], [.03, .03], DAY_, 5); ong(m, [(x + e * 1.05, -.1, z + e2 * .5), (x + e * 1.12, .32, z + e2 * .54)], [.06, .05], GKHO, 5)
    for x in ({-rl / 2, rl / 2}): thanh(m, (x - .32, H - .30, .12), (x + .30, H + .62, .0), .13, .13, GKHO); thanh(m, (x + .32, H - .30, .12), (x - .30, H + .56, .0), .13, .13, GKHO); tien(m, [(.18, H + .06), (.22, H + .14), (.17, H + .24)], DAY_, 8, 30, x, .06)
    if mai_truoc:                                                                             # mái hiên trước cửa lều lớn
        x1 = c + .55; z1 = b + mai_truoc; y1 = he - .12; tam(m, (-x1, y1, z1), (x1, y1, z1), (x1 * .86, he + .42, b - .35), (-x1 * .86, he + .42, b - .35), vai_tam(2 * x1 / U, KC((0, y1, z1), (0, he + .42, b - .35)), [KEM_L, DO_L, KEM_L], seed + 70), .10, .14)
        i0 = len(m.v); tam(m, (-x1, y1 - hd, z1 + .04), (x1, y1 - hd, z1 + .04), (x1, y1 + .04, z1 + .04), (-x1, y1 + .04, z1 + .04), diem_vai(2 * x1 / U, [KEM_L, DO_L, KEM_L], seed + 71), 0, .0, 13, 2)
        for j in range(i0, len(m.v)): p = m.v[j]; m.v[j] = p - np.array((0, .14 * math.sin(math.pi * (p[0] + x1) / (2 * x1)), 0))
        vai_rung(m, i0, lambda p: .10 * min(1, max(0, (y1 - p[1]) / hd)))
        for e in (-1, 1): ong(m, [(e * x1, -.2, z1), (e * x1, y1 * .5, z1 + .02), (e * x1, y1 + .4, z1)], [.10, .09, .075], GKHO, 7, seed + 3)
    # đèn lồng vàng treo cột phải
    x, z = a - .5, b + (mai_truoc or 0) * .0 + .42; hop6(m, x - .02, x + .02, he - .95, he - .1, z + .02, z - .02, GTOI_ := phang((58, 40, 36))); hop6(m, x - .15, x + .15, he - 1.42, he - 1.02, z + .15, z - .15, phang((255, 196, 84))); hop6(m, x - .19, x + .19, he - 1.02, he - .93, z + .19, z - .19, GTOI_); hop6(m, x - .19, x + .19, he - 1.5, he - 1.42, z + .19, z - .19, GTOI_)
    for e in (-.16, 0, .16): hop6(m, x + e - .018, x + e + .018, he - 1.42, he - 1.02, z + .165, z + .14, GTOI_)
    MH[k] = m
leu('leu_to', 8.4, 5.2, 2.35, 5.5, .7, [DO_L, KEM_L, KEM_L, DO_L, KEM_L, KEM_L, DO_L], 2.6, 1, 1.35); leu('leu_trai', 5.9, 4.1, 1.95, 4.2, .5, [DO_L, KEM_L, DO_L, KEM_L, KEM_L], 1.9, 2); leu('leu_phai', 5.9, 4.1, 1.95, 3.8, 3.0, [DO_L, KEM_L, KEM_L, DO_L, KEM_L], 1.9, 3, 0., 1.)
moc('leu')

# ======================== cờ đen, giá đao ========================
def ve_co_den(W=64, H=30):                                                                    # cờ đen rách đuôi, hình đầu lâu có sừng
    g = np.random.default_rng(9); y, x = np.mgrid[0:H, 0:W]; a = np.zeros((H, W, 4)); k = 1 + .05 * ((x + y) % 2) + .10 * np.sin(x * .30 + y * .1) + g.normal(0, .03, (H, W)); a[..., :3] = np.array((52., 44, 54)) * k[..., None]; a[(y < 1) | (y > H - 2), :3] *= .6
    cx, cy = 23, 14; r = np.hypot((x - cx) / 6.6, (y - cy + 1) / 6.4); mat = np.zeros((H, W), bool); mat |= r < 1; mat |= (np.abs(x - cx) < 3.6) & (y > cy + 2) & (y < cy + 9)      # sọ, hàm
    for e in (-1, 1):
        t = np.linspace(0, 1, 40); hx, hy = cx + e * (5 + 7.5 * np.sin(t * 1.9)), cy - 3 - 9.5 * t ** 1.4
        for p, q, w in zip(hx, hy, 2.3 * (1 - t) + .7): mat |= np.hypot(x - p, y - q) < w
    a[mat, :3] = (206, 190, 164)
    for e in (-1, 1): a[np.hypot(x - cx - e * 2.7, (y - cy) * 1.1) < 1.8, :3] = (46, 38, 48)
    a[(np.abs(x - cx) < 1) & (y > cy + 2) & (y < cy + 4), :3] = (46, 38, 48); a[(y > cy + 5) & (y < cy + 9) & (np.abs(x - cx) < 3.6) & ((x - cx) % 2 == 0), :3] = (92, 78, 80)
    dai = W - 1 - (np.round(11 * np.abs(np.sin(y[:, 0] * .42 + .7)) + 5 * (y[:, 0] % 5 == 0)) + g.integers(0, 4, H)); a[..., 3] = 255 * (x <= dai[:, None]); a[(x > dai[:, None] - 1.5), :3] *= .7
    for px_, py, q in ((44, 8, 2.2), (39, 22, 1.7), (52, 17, 1.6), (10, 25, 1.3)): a[np.hypot(x - px_, y - py) < q, 3] = 0
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))
ve_co_den().save(OUT + 'co_den.png')
m = M(at); ong(m, [(0, -.3, 0), (.03, 3.4, 0), (-.02, 7.5, 0)], [.17, .14, .11], GKHO, 8, 5); thanh(m, (-.42, 7.0, .02), (.34, 7.06, .02), .10, .10, GKHO)
for y in (4.9, 6.9, 2.4): tien(m, [(.15, y - .06), (.18, y), (.15, y + .07)], DAY_, 8, 40)
tien(m, [(.09, 7.5), (.16, 7.62), (.05, 8.05), (0, 8.2)], phang((120, 112, 112)), 7, 30)
V2 = Vach(VT, DINH, 31); [V2.cot(m, .42 * math.cos(a), .36 * math.sin(a), .22, .34, -.05, False) for a in np.arange(.2, 6.2, 1.25)]; MH['cot_co_den'] = m
def ve_dao(seed, W=15, H=58):                                                                 # đại đao cán gỗ: lưỡi cong lên trên, tua đỏ dưới chuôi
    g = np.random.default_rng(seed); y, x = np.mgrid[0:H, 0:W].astype(float); a = np.zeros((H, W, 4)); c = 6.; t = np.clip((26 - y) / 26, 0, 1); giua = c + 2.2 * t ** 2 * 2 - .4; r = 3.9 * np.sin(np.clip((26 - y) / 26, 0, 1) * 2.75 + .18) ** .8; luoi_ = (y < 26) & (np.abs(x - giua) < np.nan_to_num(r))
    a[luoi_] = (188, 190, 200, 255); a[luoi_ & (x > giua + .6)] = (236, 238, 240, 255); a[luoi_ & (x < giua - r * .55)] = (120, 122, 140, 255); v = luoi_ & ~nd.binary_erosion(luoi_); a[v, :3] *= .74
    can = (np.abs(x - c) < 1.1) & (y >= 26); a[can] = (112, 70, 46, 255); a[can & (x > c)] = (142, 94, 60, 255); a[(np.abs(x - c) < 2.6) & (y >= 25) & (y < 28)] = (196, 146, 66, 255)
    tua = (np.abs(x - c - 2.4 - .8 * np.sin(y * .5 + seed)) < 1.5) & (y >= 28) & (y < 39); a[tua] = (196, 40, 40, 255); a[tua & (y % 3 == 0)] = (146, 24, 32, 255); return Image.fromarray(a.clip(0, 255).astype(np.uint8))
m = M(at)
for e in (-1, 1): thanh(m, (e * 2.3, -.1, .75), (e * 2.05, 2.35, -.06), .17, .17, GKHO); thanh(m, (e * 2.3, -.1, -.75), (e * 2.05, 2.35, .06), .17, .17, GKHO); hop6(m, e * 2.18 - .08, e * 2.18 + .08, .55, .68, .62, -.62, GKHO)
for y in (.85, 1.86): ong(m, [(-2.6, y, .0), (0, y + .03, .0), (2.6, y - .02, .0)], [.095, .10, .09], GKHO, 7, 8); [tien(m, [(.11, -.05), (.135, 0), (.11, .06)], DAY_, 6, 30, e * 2.1, 0, ) if False else None for e in (-1, 1)]
for i in range(5): i0 = len(m.v); dun_khoi(m, ve_dao(i), .08, 0, 0, 0, .98); x = -1.5 + .75 * i; m.v[i0:] = [np.array((p[0] + x + .05 * p[1] * (i % 2 - .5), .10 + p[1], .34 - .11 * p[1] + p[2])) for p in m.v[i0:]]
MH['gia_dao'] = m

# ======================== bếp lửa, gốc ngồi, kiện hàng, thùng ========================
m = M(at); V2 = Vach([van_da(ap('vach_2'), (92., 80, 78), (152., 134, 122), (206., 188, 166))], (188., 170, 150), 7)
for a in np.arange(0, 6.2, .57): V2.cot(m, 1.12 * math.cos(a), .92 * math.sin(a), .25, .36, -.06, False)
dia(m, .95, .03, phang((58, 42, 44)), 12)
for a in (.3, 1.5, 2.6): thanh(m, (.62 * math.cos(a), .10, .52 * math.sin(a)), (-.62 * math.cos(a), .30, -.52 * math.sin(a)), .17, .17, toi(GO_T, (.8, .62, .6)))
for e in (-1, 1):
    for z in (-1, 1): thanh(m, (e * 1.62, -.1, z * .62), (e * 1.18, 2.7, -z * .06), .12, .12, GKHO)
    tien(m, [(.12, 2.40), (.17, 2.46), (.12, 2.56)], DAY_, 7, 30, e * 1.22, 0)
ong(m, [(-1.55, 2.5, 0), (0, 2.46, 0), (1.55, 2.5, 0)], [.07, .075, .07], GKHO, 7, 2); SAT_D = phang((60, 56, 66)); SAT_V = phang((98, 92, 102))
hop6(m, -.025, .025, 1.62, 2.44, .025, -.025, SAT_D); tien(m, [(.18, 1.02), (.40, 1.08), (.52, 1.26), (.50, 1.46), (.42, 1.58)], SAT_D, 14, 30); tien(m, [(.42, 1.56), (.54, 1.59), (.54, 1.66), (.44, 1.67)], SAT_V, 14, 40); dia(m, .44, 1.62, phang((120, 74, 46)), 14)
for e in (-1, 1): ong(m, [(e * .46, 1.6, 0), (e * .30, 1.92, 0), (0, 2.06, 0)], [.028, .028, .028], SAT_D, 5)
MH['bep'] = m
VG = toi(DAU, (1.15, 1.05, .92))
def goc_cay(k, r, h, sd): m = M(at); tien(m, [(r * 1.12, -.05), (r * 1.02, .08), (r, h - .04), (r * .94, h)], toi(GO_T, (1.15, 1.0, .92)), 10, 40); dia(m, r * .95, h + .002, phang((206, 158, 104)), 10); dia(m, r * .62, h + .008, phang((184, 132, 84)), 10); dia(m, r * .34, h + .014, phang((206, 158, 104)), 8); MH[k] = m
goc_cay('goc_ngoi', .42, .62, 1)
def vai_kien(w, h, seed, tren=False):                                                         # vải bao kiện hàng cướp được: vải gai kem, dây chão bó ngang dọc
    g = np.random.default_rng(seed); y, x = np.mgrid[0:h, 0:w]; nz = nd.gaussian_filter(g.standard_normal((h, w)), 2.2); nz /= nz.std(); a = np.array((234., 214, 168) if tren else (212., 188, 142)) * (1 + .045 * np.round(nz) + .03 * ((x + y) % 2) - .12 * (0 if tren else 1) * (y / h) ** 2)[..., None]
    for c in (round(w * .30), round(w * .70)): a[:, c - 1:c + 2] = np.array((142., 100, 62)) * (1 + .18 * ((y[:, :3] // 2) % 2))[..., None]; a[:, c + 2] *= .80
    if not tren: c = round(h * .5); a[c - 1:c + 1] = np.array((142., 100, 62)) * (1 + .18 * ((x[:2] // 2) % 2))[..., None]; a[min(h - 1, c + 1)] *= .82
    a[0] *= .80; a[-1] *= .70; a[:, 0] *= .78; a[:, -1] *= .78; return YS(a)
def kien_m(m, x, z, y, xo=0., sd=0, w=1.5, h=.92, d=1.05):
    i0 = len(m.v); b = .09; F_, T_, S_ = vai_kien(round(w / U), round(h * .839 / U), 3 + sd), vai_kien(round(w / U), round(d * .6 / U), 5 + sd, True), vai_kien(round(d / U), round(h * .839 / U), 7 + sd); q = lambda t: phang(t)
    _qa(m, F_, (-w / 2, y, d / 2), (w / 2, y, d / 2), (w / 2, y + h - b, d / 2), (-w / 2, y + h - b, d / 2), (0, 0, 1)); _qa(m, S_, (w / 2, y, d / 2), (w / 2, y, -d / 2), (w / 2, y + h - b, -d / 2), (w / 2, y + h - b, d / 2), (1, 0, 0)); _qa(m, S_, (-w / 2, y, -d / 2), (-w / 2, y, d / 2), (-w / 2, y + h - b, d / 2), (-w / 2, y + h - b, -d / 2), (-1, 0, 0)); _qa(m, F_, (w / 2, y, -d / 2), (-w / 2, y, -d / 2), (-w / 2, y + h - b, -d / 2), (w / 2, y + h - b, -d / 2), (0, 0, -1))
    V = q((226, 204, 158)); e = b; t0, t1 = y + h - b, y + h; _qa(m, T_, (-w / 2 + e, t1, d / 2 - e), (w / 2 - e, t1, d / 2 - e), (w / 2 - e, t1, -d / 2 + e), (-w / 2 + e, t1, -d / 2 + e), (0, 1, 0))
    _qa(m, V, (-w / 2, t0, d / 2), (w / 2, t0, d / 2), (w / 2 - e, t1, d / 2 - e), (-w / 2 + e, t1, d / 2 - e), (0, .7, .7)); _qa(m, V, (w / 2, t0, d / 2), (w / 2, t0, -d / 2), (w / 2 - e, t1, -d / 2 + e), (w / 2 - e, t1, d / 2 - e), (.7, .7, 0)); _qa(m, V, (-w / 2, t0, -d / 2), (-w / 2, t0, d / 2), (-w / 2 + e, t1, d / 2 - e), (-w / 2 + e, t1, -d / 2 + e), (-.7, .7, 0)); _qa(m, V, (w / 2, t0, -d / 2), (-w / 2, t0, -d / 2), (-w / 2 + e, t1, -d / 2 + e), (w / 2 - e, t1, -d / 2 + e), (0, .7, -.7)); xoay_m(m, xo, x, z, i0)
m = M(at); [kien_m(m, *q) for q in ((-1.7, .1, 0, 3, 0), (-.1, -.1, 0, -2, 1), (-.9, -.05, .92, 5, 2), (-1.0, 1.05, 0, -4, 3), (2.0, .75, 0, 4, 4), (3.4, .95, 0, -5, 5), (2.7, .8, .92, 2, 6))]; MH['dong_kien'] = m
m = M(at); [kien_m(m, *q) for q in ((-.75, 0, 0, 2, 1), (.78, .05, 0, -3, 2), (0, 0, .92, 4, 4))]; MH['kien_ba'] = m
def thung(m, x, z, s, y, xo): i0 = len(m.v); hop6(m, -s / 2, s / 2, y, y + s * .92, s / 2, -s / 2, lat2(VAN_S, 26, 24), lat2(VAN_S, 26, 26)); GD = toi(GO_X, (.74, .66, .62)); [(hop6(m, e * (s / 2 - .06) - .07, e * (s / 2 - .06) + .07, y, y + s * .94, s / 2 + .03, -s / 2 - .03, GD), hop6(m, -s / 2 - .02, s / 2 + .02, y + (s * .80 if e > 0 else .02), y + (s * .94 if e > 0 else .16), s / 2 + .03, -s / 2 - .03, GD)) for e in (-1, 1)]; xoay_m(m, xo, x, z, i0)
m = M(at); thung(m, 0, 0, 1.15, 0, 4); MH['thung_mot'] = m
m = M(at); thung(m, -.62, .1, 1.1, 0, 3); thung(m, .60, .2, .95, 0, -8); thung(m, -.5, 0, .85, 1.02, 10); MH['thung_ba'] = m

# ======================== cọc vải đỏ giống hệt bên Hoàng Sa, cây cỏ ========================
CO_DO = {}
muon('hoa_hoang_sa_do.py', 'def coc_vai(', "coc_vai('coc_vai_a'"); GKHO_, GKHO = GKHO, toi(GO_X, (.86, .90, .80)); coc_vai('coc_vai_a', 3.5, 1, 1); coc_vai('coc_vai_b', 3.1, -1, 4); coc_vai('coc_vai_c', 3.8, 1, 7); GKHO = GKHO_
LAU = hs('lau'); a = np.array(LAU).astype(float); v = (lum(a) > 150) & (a[..., 3] > 0); a[v, :3] = a[v, :3] * .45 + np.array((255., 246, 226)) * .55; LAU = dk(a)      # bông lau trắng ngà như ảnh chốt
khoi('lau', LAU, 14, 4, 1.05, .34); khoi('lau_b', ImageOps.mirror(LAU), 14, 4, .84, .34); khoi('lau_n', LAU, 12, 4, .60, .30); khoi('co_kho', CAYN[1], 10, 4, 1.1, .28); khoi('co_kho_n', CAYN[2], 8, 3, 1.0, .28); moc('do')
