"""Do nghe dung chung cho cac ban do vung Thuy, tach tu tools/thuy_ben_cang.py (mau chuan user duyet 21/12/2026):
   chat lieu (da sang, go, mai ngoi lam, vai buom, den giay vang), lan can, coc go, nha trong ben, thuyen buom, thuyen nho, thung, cot den,
   uon khoi thang theo cung tron (chia_x + uon). Dung: from thuy_chung import *  (sys.argv[1] = thu muc project)."""
from moc_mai import *
import moc_mai, moc_chung
from ban_do import _qa
from PIL import ImageDraw

AI6 = G + '/gen_ai/ban_do/thuy/ben_cang/ai/'; a6 = lambda k: anh(k, AI6); a4 = lambda k: anh(k, G + '/gen_ai/ban_do/moc/cho_thao_duoc/ai/')

# ======================== chat lieu rieng ========================
def lam(im, k=1.): a = np.array(im.convert('RGBA')).astype(float); L = lum(a) / 110.; a[..., :3] = np.dstack([L * 56, L * 92, L * 162]) * k + np.clip(L - 1.15, 0, 1)[..., None] * 60; return Image.fromarray(a.clip(0, 255).astype(np.uint8))
moc_mai.NGT = lam(moc_mai.NGT, .92); moc_mai.NOC = lam(moc_mai.NOC, .78); moc_mai.NOC_N = moc_mai.NOC.rotate(90, expand=True); NGL = moc_mai.NGT
KE = a6('ke'); KE = KE.resize((170, 64), Image.LANCZOS); _a = np.array(KE).astype(float); _a[..., :3] = _a[..., :3] * np.array([1.22, 1.16, 1.08]) + 14; KE = Image.fromarray(_a.clip(0, 255).astype(np.uint8)); KE = Image.fromarray(np.concatenate([np.array(KE), np.array(ImageOps.mirror(KE))], 1))
_a = np.array(moc_chung.DEN).astype(float); _g = (_a[..., 1] > _a[..., 0] * 1.04) & (_a[..., 1] > _a[..., 2] * 1.1) & (lum(_a) > 60); _l = lum(_a)[..., None] / 190.; _a[..., :3] = np.where(_g[..., None], np.array((268., 196, 104)) * _l + np.clip(_l - .9, 0, 1) * 90, _a[..., :3]); moc_chung.DEN = DEN = Image.fromarray(_a.clip(0, 255).astype(np.uint8))      # den giay vang am cho ben cang
_r = np.random.default_rng(12); _n = np.kron(_r.standard_normal((32, 64)), np.ones((2, 2))) * .025 + np.kron(_r.standard_normal((8, 16)), np.ones((8, 8))) * .03
def phang(mau): return Image.fromarray(np.dstack([np.clip(np.array(mau, float) * (1 + _n[..., None]), 0, 255), np.full((64, 128), 255)]).astype(np.uint8))
DAB, DAN_, DAM_ = phang((202, 195, 182)), phang((219, 212, 199)), phang((160, 153, 144)); VOI = phang((240, 236, 226))
VG1, VG2, VG3 = (toi(VAN_S, k_, .05) for k_ in ((1.22, 1.16, 1.02), (1.10, 1.02, .9), (1.32, 1.28, 1.14))); GO_D = toi(GO_X, (.92, .86, .84)); THAN_T = toi(VAN_N, (1.0, .86, .76)); SON_L = phang((52, 84, 148)); SON_D = phang((150, 62, 50))
_t = a4('day_thung'); DAY = lat2(toi(_t.crop((4, 0, _t.width - 4, _t.height)), (1.2, 1.12, .9)), 512, 64)
def keo(im, q, w, h): return im.convert('RGBA').transform((w, h), Image.QUAD, (q[0][0], q[0][1], q[3][0], q[3][1], q[2][0], q[2][1], q[1][0], q[1][1]), Image.NEAREST)      # q: tren trai, tren phai, duoi phai, duoi trai
BK, BL_ = tho('buom_kem', AI6), tho('buom_lam', AI6); BK = keo(BK, ((27, 24), (109, 7), (135, 165), (8, 165)), 132, 168); BK = toi(BK, (1.08, 1.06, 1.02)); BL_ = keo(BL_, ((9, 15), (134, 4), (134, 158), (9, 158)), 128, 160); BL_ = toi(BL_, (1.05, 1.1, 1.28))
VSEN = keo(tho('vai_sen', AI6), ((17, 6), (124, 6), (138, 52), (6, 52)), 128, 68); VSEN = toi(VSEN, (1.14, 1.12, 1.12)); VX_ = lat2(phang((232, 120, 150)), 60, 8)
COT = tho('cot_tre', AI6).crop((6, 14, 76, 70)); COT = Image.fromarray(np.concatenate([np.array(COT), np.array(ImageOps.mirror(COT))], 1)); COT = lat2(COT, 140, 112)
CS6 = a6('co_sen'); _w = tho('tuong', AI6); BAY = [(8, 17), (104, 166), (96, 105), (173, 266), (266, 275)]
TG = Image.new('RGBA', (2 * 62 + 93 + 4 * 9, 78)); _x = 0
for c0, c1 in ((8, 17), (104, 166), (8, 17), (173, 266), (8, 17), (104, 166), (8, 17)): t = _w.crop((c0, 0, c1, 78)); TG.paste(t, (_x, 0)); _x += c1 - c0
TG = TG.crop((0, 0, _x, 78)); TB = _w.crop((104, 0, 113, 78)); TB = lat2(TB, 120, 78); print('tuong', TG.size)
LDA = [a6('gio_ca'), a6('chum'), a6('luoi'), a6('muc')]

def lan_can(m, a, b, truc):
    """lan can da thap: tru co mu tron, tay vin, chan song"""
    (x0, z0), (x1, z1) = a, b; L = abs(x1 - x0) + abs(z1 - z0); n = max(1, round(L / 2.5)); d = np.array((x1 - x0, z1 - z0)) / n; g = 0 if truc == 'x' else 90
    for i in range(n + 1):
        x, z = np.array(a) + d * i; hop6(m, x - .2, x + .2, 0, 1.06, z + .2, z - .2, DAB); hop6(m, x - .27, x + .27, 1.06, 1.18, z + .27, z - .27, DAN_); hop6(m, x - .15, x + .15, 1.18, 1.36, z + .15, z - .15, DAN_)
    for i in range(n):
        p = np.array(a) + d * i; q = p + d; i0 = len(m.v); w = L / n / 2
        hop6(m, -w, w, .74, .92, .13, -.13, DAN_); hop6(m, -w, w, .1, .26, .15, -.15, DAB)
        for t in (-.5, 0, .5): hop6(m, t * w * 1.2 - .1, t * w * 1.2 + .1, .26, .74, .08, -.08, DAB)
        xoay_m(m, g, *((p + q) / 2), i0)

def tru_go(m, x, z, y1=1.1, r=.2): hop6(m, x - r, x + r, -2.6, y1, z + r, z - r, GO_S); hop6(m, x - r - .07, x + r + .07, y1, y1 + .14, z + r + .07, z - r - .07, DONG); hop6(m, x - r - .04, x + r + .04, y1 - .42, y1 - .30, z + r + .04, z - r - .04, DONG)
def day_vong(m, A, B, vo=.3, r=.055, n=7):
    A, B = np.array(A, float), np.array(B, float); ong(m, [A + (B - A) * t - np.array((0, vo * 4 * t * (1 - t), 0)) for t in np.linspace(0, 1, n)], [r] * n, DAY, 5)

def dai_nha(ten, xc, zf, zb, w, mai='mai_'):
    y0 = .5; hw = 3.8; x0, x1 = xc - w / 2, xc + w / 2; m = M(at)
    hop6(m, x0 - 1.0, x1 + 1.0, 0, y0, zf + 2.2, zb - .6, DAB, DAM_); hop6(m, x0 - 1.12, x1 + 1.12, y0 - .12, y0 + .02, zf + 2.32, zb - .7, DAN_)
    for i in range(2): hop6(m, xc - 1.9, xc + 1.9, 0, y0 * (2 - i) / 3, zf + 2.6 + i * .34, zf + 2.2, DAN_)
    T = TG.resize((round(w / U), round(hw * .839 / U)), 0); _qa(m, T, (x0, y0, zf), (x1, y0, zf), (x1, y0 + hw, zf), (x0, y0 + hw, zf), (0, 0, 1)); tb = TB.resize((round((zf - zb) / U), T.height), 0)
    _qa(m, tb, (x1, y0, zf), (x1, y0, zb), (x1, y0 + hw, zb), (x1, y0 + hw, zf), (1, 0, 0)); _qa(m, tb, (x0, y0, zb), (x0, y0, zf), (x0, y0 + hw, zf), (x0, y0 + hw, zb), (-1, 0, 0))
    GC = toi(GO_S, (1.25, 1.02, .9))
    for t in (0, .268, .732, 1): x = x0 + .2 + (w - .4) * t; hop6(m, x - .19, x + .19, y0 + .28, y0 + hw + .1, zf + 1.75 + .19, zf + 1.75 - .19, GC); hop6(m, x - .32, x + .32, y0, y0 + .28, zf + 1.75 + .32, zf + 1.75 - .32, DAN_); hop6(m, x - .23, x + .23, y0 + hw - .7, y0 + hw - .56, zf + 1.75 + .23, zf + 1.75 - .23, DONG); hop6(m, x - .1, x + .1, y0 + hw - .3, y0 + hw, zf + 1.7, zf, GO_X)
    hop6(m, x0 - .3, x1 + .3, y0 + hw - .14, y0 + hw + .2, zf + 1.95, zf + 1.55, GO_X); hop6(m, x0 - .1, x1 + .1, y0 + hw - .46, y0 + hw - .30, zf + 1.86, zf + 1.66, GO_T)
    for t in (.134, .866): x = x0 + w * t; i0 = len(m.v); tl = .62; hh = CS6.height * U * DOC * tl; ww = CS6.width * U * tl / 2; _qa(m, CS6, (x - ww, y0 + hw - .5 - hh, zf + 1.98), (x + ww, y0 + hw - .5 - hh, zf + 1.98), (x + ww, y0 + hw - .5, zf + 1.98), (x - ww, y0 + hw - .5, zf + 1.98), (0, 0, 1)); yt = y0 + hw - .5; vai_rung(m, i0, lambda p: .46 * max(0, yt - p[1]) / hh)
    for t in (.36, .64): den_treo(m, x0 + w * t, y0 + hw - .14, zf + 1.75, .56, .14, .12)
    MH[ten] = m; m = M(at); mai_lon(m, x0 - 1.5, x1 + 1.5, (zf + 1.3 + zb) / 2, (zf + 1.3 - zb) / 2 + 1.25, y0 + hw + .34, 3.1, (3.2, 3.2), .95, kt=1.35); MH[mai + ten] = m

def tien(m, prof, tex, n=28, ngang=None, x=0., z=0.):
    """khoi tron xoay: prof [(r, y)] tu duoi len"""
    prof = np.array(prof, float); th = np.linspace(0, 2 * math.pi, n + 1); s = np.concatenate(([0], np.cumsum(np.hypot(*np.diff(prof, axis=0).T)))) * .839 / U; P = np.zeros((len(prof), n + 1, 3)); uv = np.zeros((len(prof), n + 1, 2)); vv = ngang or tex.width - 2
    for i, (r, y) in enumerate(prof): P[i] = np.stack([x + r * np.sin(th), np.full(n + 1, y), z + r * np.cos(th)], -1); uv[i] = np.stack([np.linspace(0, vv, n + 1), np.full(n + 1, tex.height - 1 - s[i] % tex.height if s[-1] >= tex.height else tex.height - 1 - s[i])], -1)
    luoi(m, P, tex, uv)
def gach(w, h, mau, hg=13, rg=26, seed=2):                                          # da khoi xay thap
    r_ = np.random.default_rng(seed); a = np.zeros((h, w, 3)); a[:] = mau
    for j in range(0, h, hg):
        o = (j // hg % 2) * rg // 2
        for i in range(-rg, w, rg): k_ = 1 + r_.uniform(-.055, .055); x0, x1 = max(0, i + o), min(w, i + o + rg); a[j:j + hg, x0:x1] *= k_; a[j:j + 1, x0:x1] *= 1.05; a[j + hg - 1:j + hg, x0:x1] *= .80; a[j:j + hg, max(0, x1 - 1):x1] *= .82
    a *= 1 + np.kron(r_.standard_normal((h // 2 + 1, w // 2 + 1)), np.ones((2, 2)))[:h, :w, None] * .02; return Image.fromarray(np.dstack([a.clip(0, 255), np.full((h, w), 255)]).astype(np.uint8))

def vo_thuyen(m, L, B, be, cao, tex, son, day=-.7, n=22, lo=.42):
    """vo thuyen: t 0 = duoi (z = +L/2), 1 = mui (z = -L/2). be(t): nua be rong, cao(t): mep tren"""
    T = np.linspace(0, 1, n); MC_ = [(1, 1.0), (.985, .72), (.93, .42), (.80, .16), (.52, 0)]                     # (ti le rong, ti le cao)
    tv = lat2(tex, min(500, L / U), 96)
    for s in (1, -1):
        P = np.zeros((5, n, 3)); uv = np.zeros((5, n, 2))
        for i, (a, h) in enumerate(MC_[::-1]):
            for j, t in enumerate(T): P[i, j] = (s * be(t) * a, day + (cao(t) - day) * h, L / 2 - L * t * (1 - .05 * (1 - h) * (t > .5)) - (.05 * L * (1 - h)) * (t < .12) * (1 - t / .12)); uv[i, j] = (min(499, L * t / U), 94 - 22 * i)
        luoi(m, P if s > 0 else P[:, ::-1], tv, uv if s > 0 else uv[:, ::-1])
        for tx, dy, r in ((son, -.16, .075), (GO_D, .02, .1)): ong(m, [(s * (be(t) + .02), cao(t) + dy, L / 2 - L * t) for t in T], [r] * n, tx, 6)
    for t, nn in ((0, 1), (1, -1)):                                               # hai dau
        if be(t) < .12: continue
        z = L / 2 - L * t; b, h = be(t), cao(t); _qa(m, lat2(tex, 2 * b / U, (h - day) * .839 / U), *(((-b, day, z), (b, day, z), (b, h, z), (-b, h, z)) if nn > 0 else ((b, day, z), (-b, day, z), (-b, h, z), (b, h, z))), (0, 0, nn)); ong(m, [(-b, h + .02, z), (0, h + .06, z), (b, h + .02, z)], [.1] * 3, GO_D, 6)
    P = np.zeros((2, n, 3)); uv = np.zeros((2, n, 2)); tv = lat2(VG1.rotate(90, expand=True), min(500, L / U), 140)     # san thuyen
    for j, t in enumerate(T):
        for i, s in enumerate((1, -1)): P[i, j] = (s * be(t) * .97, cao(t) - lo, L / 2 - L * t); uv[i, j] = (min(499, L * t / U), 70 + s * min(68, be(t) / U))
    luoi(m, P, tv, uv)
def mui_tre(m, z0, z1, b, y, h, n=10):                                             # mai vom cot tre
    P = np.zeros((4, n + 1, 3)); uv = np.zeros((4, n + 1, 2)); w = min(139, (b * 3.0) / U)
    for i, t in enumerate(np.linspace(0, 1, 4)):
        for j, a in enumerate(np.linspace(0, math.pi, n + 1)): P[i, j] = (-b * math.cos(a), y + h * math.sin(a) ** .8, z0 + (z1 - z0) * t); uv[i, j] = (j / n * w, min(111, t * abs(z1 - z0) / U))
    luoi(m, P, COT, uv)
    for z in (z0, (z0 + z1) / 2, z1): ong(m, [(-b * math.cos(a) * 1.01, y + h * math.sin(a) ** .8 + .03, z) for a in np.linspace(0, math.pi, 11)], [.06] * 11, GO_X, 5)
    P = np.array([[(-b * .98 * math.cos(a) * f, y + (h * .97 * math.sin(a) ** .8) * f, z0 - .12 * np.sign(z0 - z1)) for a in np.linspace(0, math.pi, n + 1)] for f in (1, .02)]); luoi(m, P, TOI_, np.full((2, n + 1, 2), 4.))
TOI_ = phang((58, 42, 38))
def buom(m, im, x, y0, w, h, z, yaw, seed=0, g=.30):
    """canh buom co nep tre: phong nhe, dung dua theo gio"""
    i0 = len(m.v); R, C = 9, 9; P = np.zeros((R, C, 3)); uv = np.zeros((R, C, 2)); W, H = im.size
    for i, v in enumerate(np.linspace(0, 1, R)):
        for j, u in enumerate(np.linspace(0, 1, C)): be_ = 1 - .26 * v; P[i, j] = ((u - .46) * w * be_, y0 + h * v + .10 * h * (u - .5) * v, .16 * w * math.sin(u * math.pi) * (.5 + .5 * math.sin(v * math.pi)) + .07 * math.sin(v * 8 * math.pi)); uv[i, j] = (u * (W - 1), (1 - v) * (H - 1))
    luoi(m, P, im, uv); k = len(m.v)
    for i in range(0, R): v = i / (R - 1); ong(m, [P[i, j] + np.array((0, 0, .05)) for j in range(0, C, 2)], [.05] * 5, GO_X, 5)
    vai_rung(m, i0, lambda p: g * (.3 + .7 * (p[1] - y0) / h)); xoay_m(m, yaw, x, z, i0)
def co_duoi(m, x, y, z, dai_=1.5, cao_=.5, tex=None):                                # co duoi nheo tren cot
    i0 = len(m.v); P = np.zeros((3, 7, 3)); uv = np.zeros((3, 7, 2))
    for i, v in enumerate((-1, 0, 1)):
        for j, u in enumerate(np.linspace(0, 1, 7)): P[i, j] = (x + dai_ * u * (1 if v else .78 if u == 1 else 1), y + v * cao_ / 2 * (1 - .35 * u), z + .12 * math.sin(u * 5)); uv[i, j] = (4 + u * 60, 10 + 8 * v)
    luoi(m, P, tex or SON_L, uv); vai_rung(m, i0, lambda p: .95 * max(0, p[0] - x) / dai_)
VT = [toi(v, k_, .1) for v, k_ in ((VG1, (1.22, 1.16, 1.02)), (VG2, (1.22, 1.14, .98)), (VG3, (1.14, 1.10, .98)))]; GO_V = toi(VG2, (.84, .78, .70)).crop((0, 0, 60, 60))
def thung(m, x, y, z, s, k=0, q=0.):
    i0 = len(m.v); t = VT[k % 3]; hop6(m, -s / 2, s / 2, .02, s * .92, s / 2, -s / 2, t.crop((0, 0, 60, 60)))
    for yy_ in (.02, s * .92 - .12): hop6(m, -s / 2 - .04, s / 2 + .04, yy_, yy_ + .14, s / 2 + .04, -s / 2 - .04, GO_V)
    for a in (-1, 1):
        for b in (-1, 1): hop6(m, a * s / 2 - .08, a * s / 2 + .08, 0, s * .92 + .05, b * s / 2 + .08, b * s / 2 - .08, GO_V)
    thanh(m, (-s / 2 + .1, .18, s / 2 + .03), (s / 2 - .1, s * .8, s / 2 + .03), .06, .12, GO_V); m.v[i0:] = [np.asarray(p) + (0, y, 0) for p in m.v[i0:]]; xoay_m(m, q, x, z, i0)
def thuyen_buom(k, L, B, im, son, seed, bh):
    m = M(at); be = lambda t: B / 2 * (.74 + .26 * math.sin(min(1, t / .5) * math.pi / 2) if t < .5 else 1 - .56 * ((t - .5) / .5) ** 2.2); cao = lambda t: 1.75 + 1.5 * max(0, (.42 - t) / .42) ** 1.7 + 1.35 * max(0, (t - .55) / .45) ** 1.8
    vo_thuyen(m, L, B, be, cao, THAN_T, son); z_ = lambda t: L / 2 - L * t
    hop6(m, -B * .33, B * .33, 1.6, 3.05, z_(.07), z_(.27), VG2); mui_tre(m, z_(.04), z_(.33), B * .38, 2.75, 1.0)
    ym = bh + 2.9; hop6(m, -.17, .17, 1.2, ym, z_(.52) + .17, z_(.52) - .17, GO_S); hop6(m, -.23, .23, 3.2, 3.4, z_(.52) + .23, z_(.52) - .23, DONG); co_duoi(m, .1, ym - .2, z_(.52), 1.7, .55, son)
    hop6(m, -.12, .12, 1.5, bh * .62 + 2.4, z_(.80) + .12, z_(.80) - .12, GO_S)
    for i, (x, t, s) in enumerate(((-.9, .42, .9), (.35, .40, .8), (-.8, .66, .75), (.9, .64, .85))): thung(m, x * B / 5, 1.32, z_(t), s * B / 5.2, i + seed, 10 * i)
    return m, z_, ym
def thuyen_nho(k, L, B, son, ta_lang):
    m = M(at); be = lambda t: B / 2 * (.60 + .40 * math.sin(min(1, t / .42) * math.pi / 2) if t < .42 else max(.04, 1 - ((t - .42) / .58) ** 2.1)); cao = lambda t: .62 + .34 * max(0, (.25 - t) / .25) ** 1.6 + 1.0 * max(0, (t - .55) / .45) ** 2.0
    vo_thuyen(m, L, B, be, cao, THAN_T, son, -.5, 22, .3); z_ = lambda t: L / 2 - L * t; mui_tre(m, z_(.34), z_(.62), B * .44, .62, 1.05)
    hop6(m, -B * .34, B * .34, .62, .74, z_(.18) + .2, z_(.18) - .2, VG3); hop6(m, -.05, .05, .5, 2.3, z_(.05) + .05, z_(.05) - .05, GO_S); thanh(m, (0, 2.26, z_(.05)), (0, 2.26, z_(-.03)), .06, .08, GO_X); den_treo(m, 0, 2.24, z_(-.03), .5, .06, .16)
    thanh(m, (B * .30, 1.0, z_(.16)), (B * .62, -.5, z_(-.12)), .09, .09, GO_X); thanh(m, (B * .58, -.32, z_(-.08)), (B * .72, -.95, z_(-.20)), .3, .06, VG2)
    if ta_lang: hop6(m, -.05, .05, .6, 3.9, z_(.70) + .05, z_(.70) - .05, GO_S); co_duoi(m, .05, 3.6, z_(.70), 1.5, .55, SON_L); thung(m, -.3, .34, z_(.26), .5, 1, 8); ong(m, [(.38 + .2 * math.cos(a), .42 + .03 * a / 6, z_(.24) + .2 * math.sin(a)) for a in np.linspace(0, 12, 22)], [.05] * 22, DAY, 5)
    MH[k] = m

def cuon_day(k, R, n):
    m = M(at); t = np.linspace(0, n * 2 * math.pi, n * 14); r = R - .10 * ((t // (2 * math.pi)) % 3); ong(m, [(r_ * math.sin(a), .08 + .13 * (a // (2 * math.pi) // 3), r_ * math.cos(a)) for a, r_ in zip(t, r)], [.085] * len(t), DAY, 6); MH[k] = m
def cot_den_co(k, co_=True):
    """cot den ben cang: hai tay dem hai den, giua treo co sen"""
    m = M(at); hop6(m, -.55, .55, 0, .36, .55, -.55, DAB); hop6(m, -.42, .42, .36, .62, .42, -.42, DAN_); hop6(m, -.17, .17, .62, 4.7, .17, -.17, GO_S); hop6(m, -1.5, 1.5, 4.2, 4.42, .11, -.11, GO_X); hop6(m, -.24, .24, 4.7, 4.86, .24, -.24, DONG); hop6(m, -.12, .12, 4.86, 5.1, .12, -.12, DONG)
    for e in (-1, 1): thanh(m, (0, 3.5, 0), (e * .85, 4.24, 0), .12, .13, GO_X); hop6(m, e * 1.5 - .09, e * 1.5 + .09, 4.12, 4.62, .16, -.16, DONG); den_treo(m, e * 1.28, 4.22, 0, .62, .1, .1)
    if co_: i0 = len(m.v); tl = .6; hh = CS6.height * U * DOC * tl; ww = CS6.width * U * tl / 2; yt = 3.66; hop6(m, -ww, ww, yt - .05, yt + .05, .34, .22, GO_X); _qa(m, CS6, (-ww, yt - hh, .33), (ww, yt - hh, .33), (ww, yt, .33), (-ww, yt, .33), (0, 0, 1)); vai_rung(m, i0, lambda p: .52 * max(0, yt - p[1]) / hh)
    MH[k] = m

# ======================== uon theo cung tron ========================
def chia_x(m, i0=0, mx=1.3):
    """chia nho cac mat dai theo x (truoc khi uon) de cung tron khong bi gay khuc; moi mat la 6 dinh 0 1 2 0 2 3"""
    v, t, n = m.v[i0:], m.t[i0:], m.n[i0:]; c = list(getattr(m, 'c', None) or []); co_c = len(c) > 0; c += [(0, 0)] * (len(m.v) - len(c)); cc = c[i0:]
    V, T, N, C = [], [], [], []
    for k in range(0, len(v), 6):
        Q = [(np.asarray(v[k + j], float), np.asarray(t[k + j], float), np.asarray(n[k + j], float), np.asarray(cc[k + j], float)) for j in (0, 1, 2, 5)]
        a, b = max(abs(Q[1][0][0] - Q[0][0][0]), abs(Q[2][0][0] - Q[3][0][0])), max(abs(Q[3][0][0] - Q[0][0][0]), abs(Q[2][0][0] - Q[1][0][0]))
        if max(a, b) <= mx:
            V += v[k:k + 6]; T += t[k:k + 6]; N += n[k:k + 6]; C += cc[k:k + 6]; continue
        s = math.ceil(max(a, b) / mx); tr = lambda A, B, u: tuple(A[i] + (B[i] - A[i]) * u for i in range(4))
        for e in range(s):
            u0, u1 = e / s, (e + 1) / s; q = [tr(Q[0], Q[1], u0), tr(Q[0], Q[1], u1), tr(Q[3], Q[2], u1), tr(Q[3], Q[2], u0)] if a >= b else [tr(Q[0], Q[3], u0), tr(Q[1], Q[2], u0), tr(Q[1], Q[2], u1), tr(Q[0], Q[3], u1)]
            for j in (0, 1, 2, 0, 2, 3): V.append(q[j][0]); T.append(tuple(q[j][1])); N.append(tuple(q[j][2])); C.append(tuple(q[j][3]))
    m.v[i0:], m.t[i0:], m.n[i0:] = V, T, N
    if co_c: m.c = c[:i0] + C
def uon(m, i0, R, goc, tam=(0., 0.), ra=1):
    """uon khoi thang (x doc theo cung, z huong ra) vao cung tron ban kinh R quanh tam; goc: do tai x = 0 (0 = dong, 90 = nam).
       ra = 1: z duong la ra xa tam; ra = -1: z duong huong vao tam (mep trong)."""
    for i in range(i0, len(m.v)):
        x, y, z = m.v[i]; th = math.radians(goc) - ra * x / R; r = R + ra * z; c_, s_ = math.cos(th), math.sin(th); m.v[i] = np.array((tam[0] + r * c_, y, tam[1] + r * s_))
        nx, ny, nz = m.n[i]; m.n[i] = (nx * ra * s_ + nz * ra * c_, ny, -nx * ra * c_ + nz * ra * s_)


def den_ben(ten='den_ben'):
    """den long go o bon goc ben do (Van Thuy Cung va Dai Tuyen Nguoi dung chung de hai dau loi qua map giong nhau)"""
    m = M(at); G1, G2, KD, GI = phang((112, 66, 42)), phang((74, 44, 32)), phang((214, 172, 92)), phang((255, 226, 160))
    hop6(m, -.17, .17, 0, 1.5, .17, -.17, G1); hop6(m, -.27, .27, 0, .2, .27, -.27, G2); hop6(m, -.32, .32, 1.5, 1.64, .32, -.32, G2); hop6(m, -.24, .24, 1.64, 2.24, .24, -.24, GI)
    for a in (-1, 1):
        for b in (-1, 1): hop6(m, a * .27 - .045, a * .27 + .045, 1.64, 2.28, b * .27 + .045, b * .27 - .045, G1)
    hop6(m, -.46, .46, 2.26, 2.38, .46, -.46, KD); hop6(m, -.34, .34, 2.38, 2.52, .34, -.34, G2); hop6(m, -.16, .16, 2.52, 2.68, .16, -.16, G2); hop6(m, -.07, .07, 2.68, 2.86, .07, -.07, KD); MH[ten] = m
