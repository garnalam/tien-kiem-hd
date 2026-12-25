"""Hàm dựng cung điện và vách núi vùng Hỏa, rút từ tools/hoa_vuong_cung.py (map đã duyệt 22/12/2026) để các map sau dùng lại:
   mặt lát đá vuông, bậc thang, lan can đá chạm hoa, cột tròn sơn đỏ, cột cờ, thảm, vách cột đá đỏ. Dùng: from hoa_dien import *"""
from hoa_do import *
from ban_do import _qa, _quad_dinh, Atlas

AI9 = G + '/gen_ai/ban_do/hoa/hoa_vuong_cung/ai/'; ab = lambda k, d=AI9: Image.open(d + k + '.png').convert('RGBA'); ac_ = lambda k, d=AI9: (lambda t: t.crop(t.getbbox()))(ab(k, d))
YS = lambda t: Image.fromarray(np.dstack([t.clip(0, 255), np.full(t.shape[:2], 255.)]).astype(np.uint8))
SON_C = phang((204, 62, 48)); DDO = phang((196, 104, 78)); VACH = toi(ab('vach').crop((9, 2, 121, 126)), (1.75, 1.35, 1.2)); REM = toi(ab('rem'), (1.3, 1.25, 1.2)); RN, RD = REM.crop((151, 9, 217, 63)), REM.crop((66, 9, 103, 87))
PAN = toi(ab('lan_can').crop((13, 12, 61, 52)), (1.06, 1.02, .98)); CPH, CTI = ac_('co_phuong'), ac_('co_canh'); CTI = CTI.crop((0, 16, CTI.width, CTI.height)); CTI = CTI.crop(CTI.getbbox())


def lat_vuong(X, Z, mau, o=1.5, seed=5, lech=.045, mach=.80):                              # đá vuông lát thẳng hàng, mỗi viên một sắc
    i, j = np.floor(Z / o).astype(int), np.floor(X / o).astype(int); r_ = np.random.default_rng(seed).uniform(-lech, lech, (211, 197)); h, w = X.shape; fx, fz = X / o - j, Z / o - i; e = .05 / o
    hat = np.kron(np.random.default_rng(seed + 1).standard_normal((h // 2 + 1, w // 2 + 1)), np.ones((2, 2)))[:h, :w]; k = 1 + r_[i % 211, j % 197] + .013 * hat; k = np.where((fx < e) | (fz < e), k * mach, k); k = np.where(((fx > e) & (fx < e * 2)) | ((fz > e) & (fz < e * 2)), k * 1.045, k)
    return np.array(mau) * k[..., None]


def thang(m, w, cao, sau, y, z, x=0.):                                                    # bậc thang đá kem, chân ở z, lên dần về phía bắc
    i0 = len(m.v); BM_, BT_ = gach(300, 14, (242, 218, 176), 14, 40, 3), gach(300, 7, (200, 164, 120), 7, 40, 8); n = max(1, round(cao / .2)); h, d = cao / n, sau / n; x0, x1 = -w / 2, w / 2
    for i in range(n):
        yb, zb = i * h, -i * d; _qa(m, lat2(BT_, w / U, max(2, h * .839 / U)), (x0, yb, zb), (x1, yb, zb), (x1, yb + h, zb), (x0, yb + h, zb), (0, 0, 1)); _qa(m, lat2(BM_, w / U, d * .8 / U + 1), (x0, yb + h, zb), (x1, yb + h, zb), (x1, yb + h, zb - d), (x0, yb + h, zb - d), (0, 1, 0))
    m.v[i0:] = [p + np.array((x, y, z)) for p in m.v[i0:]]


def tru_da(m, x, y, z, h=1.25, r=.24): hop6(m, x - r, x + r, y, y + h, z + r, z - r, DKB, DKN); hop6(m, x - r - .07, x + r + .07, y + h, y + h + .13, z + r + .07, z - r - .07, DKN); tien(m, [(r * .72, y + h + .13), (r * .86, y + h + .28), (r * .5, y + h + .44), (0, y + h + .52)], VANG, 8, 40, x, z)


def lan_can_da(m, a, b, y, z, goc=0, xc=0., zc=0., tru=(1, 1)):
    """lan can đá kem: trụ vuông chóp vàng, tấm chạm hoa giữa hai trụ, tay vịn"""
    i0 = len(m.v); L = b - a; n = max(1, round(L / 2.3)); X = np.linspace(a, b, n + 1); [tru_da(m, x, y, z) for x, co_ in zip((a, b), tru) if co_]
    for x in X[1:-1]: hop6(m, x - .17, x + .17, y, y + 1.12, z + .17, z - .17, DKB, DKN)
    for p, q in zip(X, X[1:]):
        p, q = p + .17, q - .17; hop6(m, p, q, y + .14, y + .84, z + .09, z - .09, DKB); hop6(m, p, q, y, y + .14, z + .15, z - .15, DKT, DKB); hop6(m, p, q, y + .84, y + 1.02, z + .15, z - .15, DKN)
        for s in (1, -1): e = z + s * .115; Q = [(p + .1, y + .17, e), (q - .1, y + .17, e), (q - .1, y + .82, e), (p + .1, y + .82, e)]; Q = Q if s > 0 else [Q[1], Q[0], Q[3], Q[2]]; _qa(m, PAN, *Q, (0, 0, s))
    if goc: xoay_m(m, goc, xc, zc, i0)


def cot_dien(m, x, z, y0, y1, r=.36):                                                      # cột tròn sơn đỏ, đế đá hai lớp, đai vàng
    hop6(m, x - r - .28, x + r + .28, y0, y0 + .22, z + r + .28, z - r - .28, DKT, DKB); tien(m, [(r + .24, y0 + .22), (r + .26, y0 + .4), (r + .06, y0 + .58)], DKN, 14, 60, x, z); tien(m, [(r, y0 + .56), (r, y1)], SON_C, 14, 60, x, z)
    for y, h in ((y0 + .62, .3), (y1 - .95, .22), (y1 - .5, .12)): tien(m, [(r + .02, y), (r + .07, y + .04), (r + .07, y + h - .04), (r + .02, y + h)], VANG, 14, 46, x, z)


def tham_dai(w, h):                                                                        # thảm đỏ viền vàng, hình thoi ở giữa
    W, H = round(w / U), round(h / U); v, u = np.mgrid[0:H, 0:W]; d = np.minimum(np.minimum(u, W - 1 - u), np.minimum(v, H - 1 - v)); hat = np.kron(np.random.default_rng(4).standard_normal((H // 2 + 1, W // 2 + 1)), np.ones((2, 2)))[:H, :W]
    a = np.array((170., 36, 42)) * (1 + .035 * hat + .03 * ((v // 3) % 2))[..., None]; a[d < 14] = np.array((112., 22, 34)); a[(d > 3) & (d < 6)] = (232, 182, 84); a[(d > 12) & (d < 15)] = (232, 182, 84); s = (d > 6) & (d < 12) & (((u + v) // 4) % 3 == 0); a[s] = (206, 120, 62)
    q = np.abs((u - W / 2) / (W * .22)) + np.abs((v - H / 2) / (H * .34)); a[(q > .92) & (q < 1.0)] = (232, 182, 84); a[(q > .70) & (q < .74)] = (206, 120, 62); return YS(a)


def cot_co(k, im, h=5.6, tl=.46):
    m = M(at); hop6(m, -.52, .52, 0, .3, .52, -.52, DKT, DKB); hop6(m, -.38, .38, .3, .56, .38, -.38, DKB, DKN); hop6(m, -.12, .12, .56, h, .12, -.12, SON); w = im.width * U * tl / 2 + .14
    hop6(m, -w, w, h - .42, h - .26, .26, .08, SON_N); hop6(m, -.17, .17, h, h + .14, .17, -.17, VANG); tien(m, [(.05, h + .14), (.15, h + .3), (.12, h + .46), (0, h + .8)], VANG, 8, 40)
    for e in (-1, 1): hop6(m, e * w - .07, e * w + .07, h - .48, h - .2, .3, .04, VANG)
    co_vai(m, 0, h - .42, .19, tl, .34, True, 7, im); MH[k] = m


# ======================== vách cột đá đỏ ========================
def van_da(im, toi_=(128., 58, 54), vua=(204., 98, 72), sang=(240., 154, 112), ep=.62):       # giữ vân ảnh, đổi về bảng màu đá đỏ, nén tương phản
    a = np.array(im.convert('RGBA')).astype(float); L = lum(a); lo, hi = np.percentile(L, (4, 96)); t = np.clip((L - lo) / (hi - lo), 0, 1); t = .5 + (t - .5) * ep + .04; t = t[..., None]
    c = np.where(t < .5, np.array(toi_) + (np.array(vua) - np.array(toi_)) * t * 2, np.array(vua) + (np.array(sang) - np.array(vua)) * (t - .5) * 2); return YS(c)


def mat_dinh(mau, seed=3, w=120):                                                           # mặt đỉnh đá: loang, nứt, bụi cát
    g = np.random.default_rng(seed); n = nd.gaussian_filter(g.standard_normal((w // 2, w // 2)), 5); n = np.kron(n / n.std(), np.ones((2, 2))); q = np.kron(g.standard_normal((w // 2, w // 2)), np.ones((2, 2))); P = g.uniform(0, w, (16, 2)); v, u = np.mgrid[0:w, 0:w]
    d = np.sort(np.hypot(u[..., None] - P[:, 0], v[..., None] - P[:, 1]), -1); k = 1 + .07 * np.round(n * 1.5) / 1.5 + .02 * q; k[(d[..., 1] - d[..., 0]) < 2.2] *= .87; return YS(np.array(mau) * k[..., None])


class Vach:
    """vách núi ghép từ nhiều khối đá dựng đứng: mỗi khối méo một kiểu, đỉnh nghiêng, mép vỡ, chân tối dần; vân lấy từ ảnh PixelLab, chạy liền quanh khối"""
    def __init__(s, vans, dinh, seed=1):
        s.T = [[toi(t, (k * .98, k, k * 1.06)) for k in (.62, .78, .92, 1.03)] for t in vans]; s.D = [mat_dinh(np.array(dinh) * k, 3 + i) for i, k in enumerate((.92, 1.0, 1.06))]; s.V = [phang(np.array(dinh) * k) for k in (1.10, 1.18)]; s.r = np.random.default_rng(seed)
    def cot(s, m, x, z, r, h, y0=0., phu=True, det=.82):
        g = s.r; T = s.T[g.integers(len(s.T))]; W, H = T[0].size; n = int(g.integers(5, 8)); sx, sz = r * g.uniform(.92, 1.34), r * g.uniform(.80, 1.08); yaw = g.uniform(-.5, .5); th = np.sort((np.arange(n) + g.uniform(-.27, .27, n)) / n * 2 * math.pi); rk = g.uniform(.86, 1.10, n)
        co_, si = math.cos(yaw), math.sin(yaw); E = np.array([(sx * rk[j] * math.sin(t), sz * rk[j] * math.cos(t)) for j, t in enumerate(th)]); E = np.stack([E[:, 0] * co_ + E[:, 1] * si, -E[:, 0] * si + E[:, 1] * co_], 1)
        ng = g.uniform(-.20, .20, 2) + np.array((0, -.10)); top = h + E @ ng + g.uniform(-.10, .10, n) * min(1, h / 3); k = max(1, math.ceil(h / 2.9)); lv = [(0., 1.05)]
        for i in range(1, k): f = i / k + g.uniform(-.10, .10) / k; q = 1.03 - .13 * f; lv.append((f, q)); g.random() < .5 and lv.append((f + .10 / h, q - .055))
        q = .89; bev = min(.32, h * .16); L = [(np.maximum(0, (top - bev) * f), e) for f, e in lv] + [(top - bev, q), (top, q - .13)]; lx, lz = g.uniform(-.05, .05, 2) * h
        P = np.array([[(x + E[j % n, 0] * e + lx * y[j % n] / h, y0 + y[j % n], z + E[j % n, 1] * e + lz * y[j % n] / h) for j in range(n + 1)] for y, e in L]); u0 = g.uniform(0, W)
        for i in range(len(L) - 1):
            tb = (P[i + 1, :, 1].mean() - y0) / max(h, 4.); vat = i == len(L) - 2; bac_ = P[i + 1, 0, 1] - P[i, 0, 1] < .2; im = T[min(3, int(tb * 3.4 + g.uniform(0, .7)))]; ax, ay = m.at.patch(im); u = u0; v0 = g.uniform(0, 1)
            for j in range(n):
                a, b, c, d = P[i, j], P[i, j + 1], P[i + 1, j + 1], P[i + 1, j]; e = np.cross(b - a, d - a); l_ = np.linalg.norm(e)
                if l_ < 1e-6: continue
                e /= l_; w = min(W - 4, np.linalg.norm(b - a) / U); u += w
                if e[2] < -.62: continue
                if vat or bac_: _qa(m, lat2(s.V[int(vat)], 34, 8), a, b, c, d, tuple(e))
                else: hh = min(H - 3, np.linalg.norm(d - a) * .839 / U); uu = ax + (u - w) % (W - w - 2) + .5; vv = ay + v0 * (H - hh - 2); m.quad(a, b, c, d, (uu, vv, uu + w, vv + hh), tuple(e))
        D = s.D[g.integers(len(s.D))]; tx, ty = m.at.patch(D); cx, cz = g.uniform(45, D.width - 45, 2); uv = lambda p: (min(D.width - 1, max(1, cx + (p[0] - x) / U * .9)) + tx, min(D.height - 1, max(1, cz + (p[2] - z) / U * .9)) + ty)
        for j in range(0, n - 2, 2): t = [P[-1, 0], P[-1, j + 1], P[-1, j + 2], P[-1, min(j + 3, n)]]; e = np.cross(t[1] - t[0], t[2] - t[0]); e = e / (np.linalg.norm(e) + 1e-9) * (1 if e[1] > 0 else -1); _quad_dinh(m, t, [uv(p) for p in t], [tuple(e)] * 4)
        if phu and h > 1.6 and g.random() < det: a = g.uniform(-1.1, 1.1); q = g.uniform(.42, .62); s.cot(m, x + math.sin(a) * r * .95, z + math.cos(a) * r * .72, r * q, h * g.uniform(.30, .82), y0, False)
