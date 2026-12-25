"""Hàm dựng đồ vùng Hỏa tách từ tools/hoa_pho_da_do.py (map đã duyệt) để các map sau dùng lại:
   cột sơn, biển lửa, đầu nóc, mặt tròn, mái vải, lan can, sân đá tròn, trụ kem, cột đèn. Dùng: from hoa_do import *"""
from hoa_chung import *
from ban_do import _qa, _quad_dinh

LUA_ = CO.crop((round(CO.width * .5) - 15, 76, round(CO.width * .5) + 15, 112)); _a = np.array(LUA_).astype(int); _a[~((_a[..., 0] > 190) & (_a[..., 1] > 110)), 3] = 0; LUA_ = Image.fromarray(_a.astype(np.uint8)); LUA_ = LUA_.crop(LUA_.getbbox())
DENG = Image.open(G + '/gen_ai/ban_do/hoa/pho_da_do/ai/den_dong.png').convert('RGBA'); DENG = DENG.crop(DENG.getbbox())


def cot_son(m, x, z, y0, y1, r=.24):
    hop6(m, x - r, x + r, y0 + .34, y1, z + r, z - r, SON); hop6(m, x - r - .14, x + r + .14, y0, y0 + .34, z + r + .14, z - r - .14, DKB, DKN)
    for y in (y0 + .8, y1 - .8): hop6(m, x - r - .05, x + r + .05, y, y + .16, z + r + .05, z - r - .05, VANG)


def bien_lua(m, x, y, z, w=2.0, h=1.15):
    hop6(m, x - w / 2, x + w / 2, y, y + h, z + .12, z - .04, SON_T)
    for a in ((x - w / 2 - .08, x + w / 2 + .08, y - .08, y + .06), (x - w / 2 - .08, x + w / 2 + .08, y + h - .06, y + h + .08), (x - w / 2 - .08, x - w / 2 + .06, y, y + h), (x + w / 2 - .06, x + w / 2 + .08, y, y + h)): hop6(m, *a, z + (.18 if a[1] - a[0] > .5 else .165), z - .04, VANG)
    dun_khoi(m, LUA_, .08, x, y + .1, z + .2, (h - .2) / (LUA_.height * U * DOC))


def dau_noc(m, y, zc, x=0.): tien(m, [(.32, y), (.38, y + .22), (.2, y + .36), (.3, y + .62), (.34, y + .8), (.12, y + 1.1), (0, y + 1.5)], VANG, 10, 46, x, zc)


def dia(m, r, y, tex, n=16, x=0., z=0.):                                                  # mặt tròn phẳng, vân trải thẳng nên không có đường nối
    w = round(2 * r / U) + 2; ax, ay = at.patch(lat2(tex, w, w)); q = [(r * math.sin(2 * math.pi * i / n), r * math.cos(2 * math.pi * i / n)) for i in range(n)]; uv = lambda p: (ax + w / 2 + p[0] / U, ay + w / 2 + p[1] / U)
    for i in range(0, n - 2, 2): t = [q[0], q[i + 1], q[i + 2], q[(i + 3) % n]]; _quad_dinh(m, [(x + p[0], y, z + p[1]) for p in t], [uv(p) for p in t], [(0, 1, 0)] * 4)


def tach(im, cao_min=16):                                                                 # tách từng món trong một ảnh, trái sang phải
    lb, _ = nd.label(nd.binary_dilation(np.array(im)[..., 3] > 0, iterations=1)); o = sorted((o for o in nd.find_objects(lb) if o[0].stop - o[0].start > cao_min and o[1].stop - o[1].start > 14), key=lambda o: o[1].start)
    return [(lambda t: t.crop(t.getbbox()))(im.crop((q[1].start, q[0].start, q[1].stop, q[0].stop))) for q in o]


def mai_vai(m, x0, x1, zb, yb, zf, yf, tex, vong, nhip_, diem=None, hd=.55, g=.10):
    """mái vải chữ nhật: mép sau (yb, zb), mép trước (yf, zf), võng giữa hai cột; diềm trước và hai bên"""
    C_, R_ = max(17, 8 * nhip_ + 1), 7; xs = np.linspace(x0, x1, C_); P_ = np.zeros((R_, C_, 3)); uv = np.zeros((R_, C_, 2)); L = math.hypot(yb - yf, zf - zb) / U; t2 = lat2(tex, (x1 - x0) / U + 2, tex.height); DV = (x1 - x0) / nhip_
    for r in range(R_):
        t = r / (R_ - 1); vo = np.abs(np.sin(math.pi * (xs - x0) / DV)); P_[r, :, 0] = xs; P_[r, :, 1] = yf + (yb - yf) * t - (.06 + vong * math.sin(math.pi * t)) * vo + .10 * (1 - vo); P_[r, :, 2] = zf + (zb - zf) * t; uv[r, :, 0] = (xs - x0) / U; uv[r, :, 1] = (t2.height - 1) * (1 - t)
    i0 = len(m.v); luoi(m, P_, t2, uv)
    if diem is not None:
        hh = diem.height * U * DOC * hd; e_ = P_[0]; u_ = 0
        for j, (a, b) in enumerate(zip(e_, e_[1:])):
            w = max(2, round((b[0] - a[0]) / U)); u_ = u_ if u_ + w < diem.width else 0; _qa(m, diem.crop((u_, 0, u_ + w, diem.height)), a - (0, hh, -.02), b - (0, hh, -.02), b + (0, .04, .02), a + (0, .04, .02), (0, 0, 1)); u_ += w
        for s_, c0 in ((-1, 0), (1, -1)): a, b = P_[0, c0], P_[-1, c0]; q = (a, b) if s_ > 0 else (b, a); _qa(m, lat2(diem, L, diem.height), q[0] - (0, hh, 0), q[1] - (0, hh, 0), q[1] + (0, .04, 0), q[0] + (0, .04, 0), (s_, 0, 0))
    vai_rung(m, i0, lambda p: g * (.5 + max(0, min(1, (p[2] - zb) / (zf - zb))))); return P_


def lan_can_go(m, a, b, y, z, k=.42):
    hop6(m, a, b, y + .86, y + .98, z + .1, z - .1, SON_N); hop6(m, a, b, y + .16, y + .26, z + .08, z - .08, SON_N)
    for x in np.arange(a + .2, b, k): hop6(m, x - .05, x + .05, y, y + .88, z + .05, z - .05, SON)


def san_tron(r, buoc=1.35):                                                                # mặt lát đá theo vòng
    q = round(r / U) + 2; u, v = np.meshgrid(np.arange(2 * q) - q + .5, np.arange(2 * q) - q + .5); R = np.hypot(u, v) * U; g = np.arctan2(v, u) / (2 * math.pi) % 1; r_ = np.random.default_rng(6); vg = np.floor(R / buoc).astype(int); sl = np.array([4, 8, 14, 20, 26, 32, 38])[np.clip(vg, 0, 6)]; o = np.floor(g * sl + .5 * (vg % 2)).astype(int)
    nz = np.kron(r_.standard_normal((q, q)), np.ones((2, 2))); a = np.array((230., 206, 168)) * (1 + r_.uniform(-.045, .045, (8, 60))[np.clip(vg, 0, 7), o % 60] + .014 * nz)[..., None]
    mach = (np.abs((R % buoc) - buoc / 2) > buoc / 2 - .035) | (np.abs(((g * sl + .5 * (vg % 2)) % 1) - .5) > .5 - .035 / np.maximum(.4, 2 * math.pi * R / sl)); a[mach] *= .80; a[(R > r - .30)] *= 1.05; a[(R > r - .36) & (R < r - .30)] *= .76
    return Image.fromarray(np.dstack([a.clip(0, 255), np.full(a.shape[:2], 255.)]).astype(np.uint8))


def tru_kem(m, x, z, h, r=.95):
    hop6(m, x - r - .14, x + r + .14, 0, .6, z + r + .14, z - r - .14, DKT, DKB); hop6(m, x - r, x + r, .6, h, z + r, z - r, GKEM, DKB); hop6(m, x - r - .12, x + r + .12, h, h + .26, z + r + .12, z - r - .12, DKN); hop6(m, x - r - .03, x + r + .03, h * .62, h * .62 + .16, z + r + .03, z - r - .03, DKN); hop6(m, x - r * .6, x + r * .6, h + .26, h + .56, z + r * .6, z - r * .6, DKB, DKN)


def khoi_do(k, im, day, tl): m = M(at); dun_khoi(m, im, day, 0, 0, day / 2, tl, sau=True); MH[k] = m


def cot_den(k, s):
    m = M(at); hop6(m, -.42, .42, 0, .3, .42, -.42, DKT, DKB); hop6(m, -.28, .28, .3, .52, .28, -.28, DKB, DKN); hop6(m, -.11, .11, .52, 4.5, .11, -.11, SON); tien(m, [(.14, 4.5), (.2, 4.64), (.08, 4.78), (.14, 4.92), (0, 5.2)], VANG, 8, 40)      # cột đèn đồng
    hop6(m, *sorted((-.10 * s, 1.15 * s)), 4.06, 4.22, .08, -.08, SON_N); thanh(m, (0, 3.5, 0), (.62 * s, 4.08, 0), .10, .12, SON); hop6(m, *sorted((1.08 * s, 1.24 * s)), 4.0, 4.28, .11, -.11, VANG); den_treo(m, .86 * s, 4.04, 0, .40, .08, .06, DENG); MH[k] = m
