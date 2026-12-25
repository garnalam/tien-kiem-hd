"""Ban do Moc 01 - Thanh Lam thanh: Cong Chinh (anh chot gen_ai/ban_do/moc/y_tuong/cong_chinh_chot.png,
   bo cuc user duyet 19/12: gen_ai/ban_do/moc/cong_chinh/ban_phac_bo_cuc.png). Khuon mau: tools/kim_vo_duong.py.
   py tools/moc_cong_chinh.py <thu-muc-project>
   Ngoai thanh (nam): san van don khach, hai sap, duong da ra Ai Thanh Mon (dong). Giua: nha cong mai ngoc kep giua hai co thu, rao coc nhon
   (vao thanh phai qua cong). Trong thanh (bac): san van, cong chao ket hoa, bon nha mai ngoc, gieng, bang cao thi. Khong co quai."""
import os, sys, math
import numpy as np
from PIL import Image, ImageOps
from scipy import ndimage as nd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ban_do import U, DOC, bo_o, Atlas, M, rung, viet_canh, lat2, _qa, phong_m, xoay_m
from khoi_nha import dun_khoi, hop6, mai_khoi, cot_go
from khoi_go import luoi, thanh, cong_muot

G = sys.argv[1]; AI = G + '/gen_ai/ban_do/moc/cong_chinh/ai/'; TC = G + '/gen_ai/ban_do/trung_chau/'
OUT = G + '/canh/moc/cong_chinh/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/moc/cong_chinh/'; NL = '\n'
rng = np.random.default_rng(101)
CT = [(-10.6, 2.2), (10.6, 2.2)]; ZC = 2.3                                       # hai co thu, tam nha cong
W0, D0 = 108., 92.; ZD = 0.
px = lambda x, z: (round((x + W0 / 2) / U), round((z - ZD + D0 / 2) / U))

def toi(im, k=(1., 1., 1.), xam=0.):
    a = np.array(im.convert('RGBA')).astype(float); a[..., :3] *= k
    if xam: L = a[..., :3] @ np.array([.3, .59, .11]); a[..., :3] = a[..., :3] * (1 - xam) + L[..., None] * xam
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))
def anh(k, d=AI): im = Image.open(d + k + '.png').convert('RGBA'); return im.crop(im.getbbox())
tho = lambda k, d=AI: Image.open(d + k + '.png').convert('RGBA')
lum = lambda a: a[..., :3] @ np.array([.3, .59, .11])

# ======================== mat dat ========================
H_, W_ = round(D0 / U), round(W0 / U); yy, xx = np.mgrid[0:H_, 0:W_]; XX, ZZ = (xx + .5) * U - W0 / 2, (yy + .5) * U - D0 / 2 + ZD
def on(sig, chia=4, hw=None):
    h, w = hw or (H_, W_); n_ = nd.gaussian_filter(rng.standard_normal((h // chia + 1, w // chia + 1)), sig); n_ /= n_.std(); return np.kron(n_, np.ones((chia, chia)))[:h, :w]
def lat_so(a, h, w): return np.tile(a, (h // a.shape[0] + 1, w // a.shape[1] + 1) + (1,) * (a.ndim - 2))[:h, :w]
CO_T = np.array(bo_o(TC + 'o_nen/co')[(1, 1, 1, 1)][0].convert('RGB')).astype(float)
c0 = lum(CO_T); c0 = c0 / np.median(c0)
def co(h, w):                                                                    # co rung: xanh am, loang lo ba sac
    g = lat_so(1 + (c0 - 1) * .95, h, w); q = on(10, hw=(h, w)) * .6 + on(3, hw=(h, w)) * .3 + on(1, hw=(h, w)) * .12
    a, b, c_ = np.array([112., 138, 52]), np.array([134., 156, 60]), np.array([92., 120, 48])
    m = np.where((q > .55)[..., None], b, np.where((q < -.6)[..., None], c_, a)); return m * g[..., None]
san = co(H_, W_); mul = np.ones((H_, W_))
# --- van go: moi hang van lay tu anh van_san, day lech ngau nhien ---
VS = np.array(tho('van_san')).astype(float)[..., :3]; vl = lum(VS); hg = vl[:, 20:110].mean(1)
KHE = [y for y in range(2, 254) if hg[y] == hg[max(0, y - 5):y + 6].min() and hg[y] < np.median(hg) * .8]
HANG = [(a, b) for a, b in zip(KHE, KHE[1:]) if 11 <= b - a <= 24] or [(i * 16, i * 16 + 16) for i in range(16)]
vl = np.clip(1 + (vl / np.median(vl) - 1) * .5, .66, 1.3)
def van(h, w, mau=(166., 114., 82.)):
    o = np.zeros((h, w)); y = 0
    while y < h:
        a, b = HANG[rng.integers(len(HANG))]; d = np.tile(vl[a:b], (1, w // 256 + 2)); k = rng.integers(0, 256); d = d[:, k:k + w] * (1 + rng.uniform(-.055, .055))
        x = rng.integers(40, 190)
        while x < w: d[1:, x:x + 1] *= .55; d[1:, x + 1:x + 2] *= 1.1; x += rng.integers(120, 240)        # dau noi van
        d[0] *= .62; d[1] *= 1.1; e = min(h - y, b - a); o[y:y + e] = d[:e]; y += b - a
    r_ = np.clip(o, .35, 1.4)[..., None] * np.array(mau); r_[..., 2] += (1 - np.clip(o, 0, 1)) * 22; return r_
DL = np.array(tho('da_lat2')).astype(float)[..., :3]; DL = np.concatenate([DL, DL[:, ::-1]], 1); DL = DL * np.array([.70, .68, .70])
def da(h, w, tl=.6):                                                             # da lat nho lai cho hop co nguoi
    s = Image.fromarray(DL.astype(np.uint8)).resize((round(512 * tl), round(256 * tl)), Image.LANCZOS); return lat_so(np.array(s).astype(float), h, w)
def o_(a, b, c_, e): x0, y0 = px(a, c_); x1, y1 = px(b, e); return max(0, y0), max(0, y1), max(0, x0), max(0, x1)
def mep(a, b, c_, e, k=.16): return np.maximum(np.maximum(a - XX, XX - b), np.maximum(c_ - ZZ, ZZ - e)) + on(1.6) * k + on(5) * k * .8
GO_V = [(-5.2, 5.2, 4.0, 12.4), (-11, 11, 12, 25.4), (-13, 13, -22, -3.4)]
DA_V = [(10.6, 60, 13.4, 18.), (-4.3, 4.3, -3.6, 4.2), (-60, -12.8, -18.6, -14.4), (-3.2, 3.2, -60, -21.8), (12.8, 21, -17, -9.6)]
DA_ = da(H_, W_) * (1 + .05 * on(7) + .03 * on(2))[..., None]
kd = np.full((H_, W_), 99.)
for v in DA_V: kd = np.minimum(kd, mep(*v))
s_ = kd < 0; san[s_] = DA_[s_]; v_ = (kd >= 0) & (kd < .12); san[v_] *= .62; v_ = (kd < 0) & (kd > -.14); san[v_] *= .86
reu = (kd < 0) & (on(4) * .6 + on(1) * .35 - np.clip(-kd, 0, 2) * .9 > .35); san[reu] = san[reu] * .35 + co(H_, W_)[reu] * .62      # reu co bo vao mep duong
VAN_ = van(H_, W_)
BO = .62                                                                         # be rong bo da quanh san van
def trong(v, n=0.): return (XX > v[0] - n) & (XX < v[1] + n) & (ZZ > v[2] - n) & (ZZ < v[3] + n)
g_ = np.zeros((H_, W_), bool); gb = g_.copy()
for v in GO_V: g_ |= trong(v); gb |= trong(v, BO)
bo = gb & ~g_ & ~trong(DA_V[1]); san[bo] = (da(H_, W_, .42) * np.array([1.02, 1.02, 1.04]))[bo]; san[g_] = VAN_[g_]
d1 = nd.distance_transform_edt(~gb) * U; san *= (1 - .42 * np.exp(-d1 / .16) * (~gb))[..., None]                                     # bong chan bo da
tr = nd.distance_transform_edt(g_) * U; san *= (1 - .34 * np.exp(-tr / .2) * g_)[..., None]; e_ = bo & (nd.distance_transform_edt(gb) * U < .07); san[e_] *= 1.14
# --- bong la lom dom (nang xuyen tan): hai bac dam nhat, dam gan co thu va ria rung ---
gan = np.zeros((H_, W_))
for cx, cz in CT: gan = np.maximum(gan, np.exp(-((XX - cx * 1.05) / 8.6) ** 2 - ((ZZ - cz - 4.5) / 7.6) ** 2))
gan = np.maximum(gan, np.clip((np.abs(XX) - 24) / 8, 0, .85)); gan = np.maximum(gan, np.clip((-ZZ - 23) / 8, 0, .8)); gan = np.maximum(gan, np.clip((ZZ - 24) / 8, 0, .6))
q = on(3.2) * .5 + on(1.2) * .42 + on(.6) * .16 + gan * 1.55 - 1.05
for nguong, he in ((0, .80), (.5, .86)): s_ = q > nguong; san[s_] *= np.array([he * .96, he, he * 1.04])
nang = (q < -.55) & (gan > .15); san[nang] *= np.array([1.13, 1.09, .98])
# --- vet toi chan vat (tuong, re cay, nha) ---
NHA = [('nha_tro', -20.5, -22.0, 16), ('nha_gac', -21.8, -6.4, 20), ('quan_tra', 21.5, -21.6, -16), ('kho_tram', 26.0, -6.4, -18)]
VC = np.zeros((H_, W_), bool)
for cx, cz in CT: VC |= (((XX - cx) / 4.2) ** 2 + ((ZZ - cz) / 3.4) ** 2) < 1
for s in (-1, 1): VC |= (np.abs(XX) > 14.4) & (np.abs(ZZ - 1.7) < .45)
for k, x, z, q_ in NHA: VC |= (np.abs(XX - x) < 4.6) & (np.abs(ZZ - z + 1.7) < 1.9)
san *= (1 - .36 * np.exp(-nd.distance_transform_edt(~VC) * U / .8))[..., None]
# --- la rung, hoa dai li ti tren co ---
LA_N = [anh(f'la_{i}', TC + 'cho_dong/ai/la/') for i in (0, 2, 8, 9, 15, 18)]
def la_nho(im, goc, co_=9): t = im.rotate(goc, expand=True, resample=Image.BICUBIC); t.thumbnail((co_, co_), Image.LANCZOS); a = np.array(t); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); return Image.fromarray(a)
KL = [la_nho(l, g, c_) for l in LA_N for g in (0, 70, 150, 230, 300) for c_ in (8, 10)]
nen = Image.fromarray(san.clip(0, 255).astype(np.uint8))
def rai(n, f):
    for _ in range(n):
        x, z = f(); l = KL[rng.integers(len(KL))]; X, Y = px(x, z); bg = Image.new('RGBA', l.size, (30, 34, 20, 0)); bg.putalpha(l.getchannel('A').point(lambda v: v * 90 // 255)); nen.paste(bg, (X + 1, Y + 1), bg); nen.paste(l, (X, Y), l)
for cx, cz in CT: rai(210, lambda: (cx + rng.normal(0, 4.4), cz + 5 + rng.normal(0, 4.2)))
rai(420, lambda: (rng.uniform(-36, 36), rng.uniform(-32, 30)))
nen.save(OUT + 'nen.png'); Image.fromarray(co(384, 384).clip(0, 255).astype(np.uint8)).save(OUT + 'co_ngoai.png')
# la roi: 6 khung x 3 mau, o 8 px, tu anh la PixelLab
lr = Image.new('RGBA', (48, 24))
for r, i in enumerate((2, 1, 3)):
    for c_ in range(6): t = la_nho(LA_N[i], c_ * 60, 8 if c_ % 3 else 7); t = t.resize((max(3, round(t.width * (1, .8, .5, .8, 1, .6)[c_])), t.height), 0); lr.paste(t, (c_ * 8 + (8 - t.width) // 2, r * 8 + (8 - t.height) // 2), t)
lr.save(OUT + 'la_rung.png')

# ======================== chat lieu ========================
at = Atlas(4096); MH = {}
DG = tho('dam_go').crop((20, 10, 236, 30)); GO_X = toi(DG, (1.12, 1.06, 1.)); GO_S = toi(DG.rotate(90, expand=True), (1.05, 1.0, .96)); GO_T = toi(DG, (.62, .58, .62)); GO_ST = GO_T.rotate(90, expand=True)
DAU = GO_X.crop((30, 2, 42, 14))
def so_ra(a, h=None, w=None): a = a[:h, :w]; return Image.fromarray(np.dstack([a.clip(0, 255), np.full(a.shape[:2], 255.)]).astype(np.uint8))
VAN_N = so_ra(van(192, 256, (142., 92., 64.))); VAN_D = VAN_N.rotate(90, expand=True); VAN_S = so_ra(van(192, 256, (160., 106., 72.)))
DA_K = so_ra(da(153, 307, .6) * .98); DA_T = so_ra(da(107, 215, .42) * 1.12); DA_D = so_ra(da(107, 215, .42) * .74)
_mn = anh('mai_nha'); VUA = _mn.crop((21, 66, 53, 79)); VUA2 = Image.new('RGBA', (64, 24)); [VUA2.paste(VUA.crop((0, 1, 32, 13)), (i * 32, j * 12)) for i in range(2) for j in range(2)]; VUA2 = toi(VUA2, (.96, .9, .84))
_v = np.random.default_rng(1).integers(-8, 8, (8, 48)); DONG = Image.fromarray(np.dstack([np.clip(v + _v - np.arange(8)[:, None] * 6, 0, 255) for v in (214, 164, 84)] + [np.full((8, 48), 255)]).astype(np.uint8))
vc = tho('vo_cay2'); vc = toi(vc, (.74, .86, .90), .12); VO_ = Image.new('RGBA', (512, 512)); VO_.paste(vc, (0, 0)); VO_.paste(ImageOps.mirror(vc), (256, 0)); VO_.paste(ImageOps.flip(VO_.crop((0, 0, 512, 256))), (0, 256))
VO = np.array(VO_).astype(float)
rm = np.kron(nd.gaussian_filter(rng.standard_normal((128, 128)), 5, mode='wrap'), np.ones((4, 4))); rm = rm / rm.std(); rm2 = np.kron(nd.gaussian_filter(rng.standard_normal((128, 128)), 1, mode='wrap'), np.ones((4, 4))); rm = rm + rm2 / rm2.std() * .5
s_ = rm > 1.15; L_ = (lum(VO) / 110)[..., None]; VO[s_, :3] = (np.array([122., 138, 48]) * np.clip(L_, .45, 1.35))[s_]; VO_ = Image.fromarray(VO.clip(0, 255).astype(np.uint8)); VO_N = VO_.rotate(90, expand=True)
VO_L = nd.gaussian_filter(lum(VO), 4, mode='wrap'); VO_L = (VO_L - VO_L.mean()) / VO_L.std()
CX = anh('co_xanh'); _lu = CX.crop((14, 62, 40, 96)); LUA = toi(_lu, (3.6, 1.75, 1.35)); CX = toi(CX, (1.9, 1.36, 1.12)); DEN = anh('long_den')
CUA = anh('cua'); CS_T = anh('tuong_cs'); CHAM = anh('cham_go').crop((0, 0, 229, 43)); LEO = toi(anh('day_leo').crop((0, 4, 122, 80)), (.84, .98, .9))
MC = toi(anh('mai_cong').crop((0, 0, 312, 72)), (1.45, 1.0, .98), .1); MN = toi(_mn.crop((0, 0, 206, 52)), (.96, 1.0, .98))
NG_C = MC.crop((90, 26, 222, 62)); NG_C = NG_C.resize((NG_C.width * 2, NG_C.height), 0); NG_N = MN.crop((42, 21, 164, 45))

# ======================== ham dung ========================
def vai_rung(m, i0, f, kenh=1):
    """gan mau dinh cho cac dinh tu i0: f(p) -> do lay; kenh 0 = la, 1 = vai"""
    c_ = list(getattr(m, 'c', None) or []); c_ += [(0, 0)] * (i0 - len(c_)); m.c = c_ + [((f(p), 0) if kenh == 0 else (0, f(p))) for p in m.v[i0:]]
def co_vai(m, x, yt, z, k, g=.42, hai=True, n_=6, im=None):
    im = im or CX; i0 = len(m.v); W, H = im.size; w_ = W * U * k / 2; hh = H * U * DOC * k
    for i in range(n_):
        r0, r1 = H * i // n_, H * (i + 1) // n_; b = im.crop((0, r0, W, r1)); ax, ay = m.at.patch(b); ya, yb = yt - r1 * U * DOC * k, yt - r0 * U * DOC * k
        for sd in (1, -1) if hai else (1,):
            zz = z + .05 * sd; q = [(x - w_, ya, zz), (x + w_, ya, zz), (x + w_, yb, zz), (x - w_, yb, zz)]; uv = (ax + .02, ay + .02, ax + W - .02, ay + b.height - .02)
            if sd < 0: q = [q[1], q[0], q[3], q[2]]; uv = (uv[2], uv[1], uv[0], uv[3])
            m.quad(*q, uv, (0, 0, sd))
    vai_rung(m, i0, lambda p: g * max(0, min(1, (yt - p[1]) / hh)))
def den_treo(m, x, y, z, tl=.5, day=.0, g=.12):
    """long den treo o (x, y, z): day = doan day tren; dung dua ca den"""
    i0 = len(m.v); h = DEN.height * U * DOC * tl
    if day: hop6(m, x - .03, x + .03, y - day, y, z + .03, z - .03, GO_ST)
    dun_khoi(m, DEN, .4 * tl * 1.6, x, y - day - h, z + .32 * tl, tl, sau=True); vai_rung(m, i0, lambda p: g * min(1, max(0, (y - p[1]) / (h + day))))
def ong(m, ds, rs, tex, n=10, u0=0, dep=1.):
    """ong cong qua cac diem ds (3D) ban kinh rs: re, canh cay. Tho go chay doc ong"""
    P0 = np.array(ds, float); t = np.gradient(P0, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True); s = np.cross(t, (0, 1, 0)); s /= np.linalg.norm(s, axis=1, keepdims=True) + 1e-9; w = np.cross(s, t)
    L = np.concatenate(([0], np.cumsum(np.linalg.norm(np.diff(P0, axis=0), axis=1)))) / U; ph = np.linspace(0, 2 * math.pi, n + 1); P = np.zeros((n + 1, len(P0), 3)); uv = np.zeros((n + 1, len(P0), 2))
    for i, a in enumerate(ph):
        for j in range(len(P0)):
            uu = u0 + L[j] % 400; vv = (a / (2 * math.pi)) * min(250, 2 * math.pi * rs[j] / U * .9); k = 1 + .16 * VO_L[int(uu) % 512, int(vv + u0) % 512]
            P[i, j] = P0[j] + (math.cos(a) * s[j] + math.sin(a) * w[j] * dep) * rs[j] * k; uv[i, j] = (uu, vv + u0 % 200)
    luoi(m, P, tex, uv)
def la_cum(m, im, x, y, z, R=20, st=6, tl=1., la=.5):
    i0 = len(m.v); phong_m(m, im, R, st); n = [np.asarray(p) for p in m.v[i0:]]; h = im.height * U * DOC * tl
    m.v[i0:] = [p * tl + np.array((x, y, z)) for p in n]; vai_rung(m, i0, lambda p: la * (.35 + .65 * min(1, max(0, (p[1] - y) / h))), 0)
def mai_c(m, tl, ye, zc, hz, x=0.): return mai_khoi(m, MC, 21, 66, [(21, 77), (30, 72), (40, 62), (46, 50), (52, 36), (57, 22), (66, 15)], ye, zc, hz, NG_C, GO_X, x=x, tl=tl)
VN_ = [(19, 38), (28, 34), (34, 26), (38, 16), (42, 7), (51, 5)]; MN_N = Image.new('RGBA', (116, 52)); MN_N.paste(MN.crop((0, 0, 58, 52)), (0, 0)); MN_N.paste(MN.crop((148, 0, 206, 52)), (58, 0))     # mai hep cho tru
def mai_n(m, tl, ye, zc, hz, x=0.): return mai_khoi(m, MN, 19, 51, VN_, ye, zc, hz, NG_N, GO_X, x=x, tl=tl)

# ======================== hai co thu ========================
RT = 3.15
def than(k, seed, guong):
    r_ = np.random.default_rng(seed); m = M(at); A, HT = 72, 13.5; ys = np.concatenate([np.linspace(0, 2.4, 9), np.linspace(2.9, HT, 18)]); th = np.linspace(0, 2 * math.pi, A + 1)
    kh = 1 + .05 * np.sin(3 * th + seed) + .035 * np.sin(7 * th + 2 * seed); P = np.zeros((len(ys), A + 1, 3)); uv = np.zeros((len(ys), A + 1, 2))
    goc = [0.15, .95, 1.75, 2.6, 3.4, 4.2, 5.0, 5.75]; mui = sum(np.exp(-((np.angle(np.exp(1j * (th - g)))) / .2) ** 2) for g in goc)          # go re quanh goc
    for i, y in enumerate(ys):
        bop = 1 + .85 * math.exp(-y / 1.15) * (.35 + .65 * mui) - .10 * math.sin(math.pi * min(1, y / 9)) + .16 * max(0, (y - 8.5) / 5) ** 1.5
        xo = th + .05 * y * (1 if not guong else -1)                             # than van nhe
        for j in range(A + 1):
            uu = (xo[j] / (2 * math.pi) * 512) % 512 if j < A else (xo[0] / (2 * math.pi) * 512) % 512; vv = 500 - y / DOC / U
            R_ = RT * bop[j] * kh[j] + .16 * VO_L[int(vv) % 512, int(uu) % 512]; P[i, j] = (R_ * math.sin(th[j]), y - .05, R_ * .84 * math.cos(th[j])); uv[i, j] = (j / A * 511, vv)
    luoi(m, P, VO_, uv)
    s = -1 if guong else 1                                                       # s: phia xa cong
    RE = [((1.2, 2.4), (2.4, 4.0), (2.6, 5.9), .72), ((2.8, 1.5), (4.8, 2.6), (6.9, 3.3), .8), ((-1.0, 2.4), (-1.6, 3.9), (-3.0, 5.0), .62), ((3.0, -.6), (5.2, -.9), (7.2, -.2), .66), ((2.2, -2.0), (3.9, -3.4), (5.6, -3.8), .6), ((-.6, -2.4), (-.8, -4.0), (-2.2, -5.0), .56), ((.2, 2.5), (.4, 4.6), (-.6, 6.6), .5)]
    for (a, b, c_, r0) in RE:
        D = cong_muot([(0, 0), (a[0] * s, a[1]), (b[0] * s, b[1]), (c_[0] * s, c_[1])], .42); t = np.linspace(0, 1, len(D)); y_ = .95 * (1 - t) ** 1.6 + .1 + .1 * np.sin(t * 9 + r0 * 9); R_ = r0 * (1 - .8 * t ** 1.3)
        ong(m, np.stack([D[:, 0], y_, D[:, 1]], -1), R_, VO_N, 9, int(r_.integers(0, 60)), .85)
    for (x1, y1, z1), (x2, y2, z2), r0 in (((3.6, 9.2, 2.2), (8.6, 9.6, 3.6), .95), ((-2.6, 10.4, 2.4), (-5.6, 11.4, 3.2), .72), ((4.4, 11.0, -1.0), (8.2, 13.0, -1.6), .8), ((-2.6, 11.6, -1.4), (-5.4, 13.0, -2.0), .62)):      # canh lon
        t = np.linspace(0, 1, 12); D = cong_muot([(0, 0), (x1 * s, z1), (x2 * s, z2)], .5); yy_ = np.interp(np.linspace(0, 1, len(D)), [0, .45, 1], [y1 - 1.6, y1, y2]); ong(m, np.stack([D[:, 0], yy_, D[:, 1]], -1), np.linspace(r0, r0 * .3, len(D)), VO_N, 9, int(r_.integers(0, 60)))
    i0 = len(m.v)                                                                # day leo bam than
    for a, y, tl in ((.1, 8.6, 1.1), (-.75, 7.4, .9), (.85, 7.0, 1.0)):
        j0 = len(m.v); w, h = LEO.width * U * tl, LEO.height * U * DOC * tl; _qa(m, LEO, (-w / 2, y - h, RT * .84 + .34), (w / 2, y - h, RT * .84 + .34), (w / 2, y, RT * .84 + .3), (-w / 2, y, RT * .84 + .3), (0, 0, 1)); xoay_m(m, math.degrees(a), 0, 0, j0)
    vai_rung(m, i0, lambda p: .12); MH[k] = m
than('co_thu_t', 3, True); than('co_thu_p', 8, False)
TL = toi(anh('tan_la'), (.70, .84, .92)); CL = anh('cum_la'); CL = toi(CL.crop((0, 0, CL.width, round(CL.height * .9))), (.78, .9, .78))
for k, s in (('tan_t', -1), ('tan_p', 1)):                                       # s: phia xa cong
    m = M(at); a_, b_ = (TL, CL) if s > 0 else (ImageOps.mirror(TL), ImageOps.mirror(CL))
    for im, x, y, z, tl in ((a_, 8.4, 6.9, 4.4, 1.0), (b_, 3.6, 8.3, 4.6, 1.05), (a_, -3.6, 9.5, 3.8, .92), (b_, 12.6, 7.2, 3.0, 1.1), (a_, 5.4, 10.2, 1.6, 1.25), (a_, -2.6, 12.0, .6, 1.2), (b_, 10.8, 10.0, -.4, 1.3), (a_, 3.0, 13.4, -2.0, 1.45), (b_, -6.4, 11.2, -1.0, 1.1), (a_, 9.6, 12.6, -3.2, 1.3)):
        la_cum(m, im, x * s, y, z, 22, 7, tl)
    for x, y, z, tl in ((7.0, 7.5, 5.6, 1.0), (3.2, 8.7, 5.8, .9)):
        i0 = len(m.v); w, h = LEO.width * U * tl, LEO.height * U * DOC * tl; _qa(m, LEO, (x * s - w / 2, y - h, z), (x * s + w / 2, y - h, z), (x * s + w / 2, y, z), (x * s - w / 2, y, z), (0, 0, 1)); vai_rung(m, i0, lambda p: .3 * max(0, (y - p[1]) / h))
    MH[k] = m

# ======================== nha cong ========================
m = M(at); HC = 5.9; Z1, Z2 = 1.7, -1.7
for s in (-1, 1):
    a, b = sorted((s * 3.75, s * 6.5)); hop6(m, a - .25, b + .25, 0, .55, Z1 + .3, Z2 - .3, DA_K, DA_T)                                     # be da
    hop6(m, a, b, .55, HC - .5, Z1 - .3, Z2 + .3, VAN_D); hop6(m, a, b, 2.9, 3.14, Z1 - .18, Z1 - .32, GO_X); hop6(m, a, b, .55, .9, Z1 - .16, Z1 - .32, GO_X)
    for x_ in (s * 3.75, s * 6.5):
        for z_ in (Z1, Z2): hop6(m, x_ - .34, x_ + .34, .55, HC, z_ + .34, z_ - .34, GO_S); hop6(m, x_ - .42, x_ + .42, .55, .95, z_ + .42, z_ - .42, DA_T); hop6(m, x_ - .4, x_ + .4, HC - 1.0, HC - .82, z_ + .4, z_ - .4, DONG)
    for z_, k in ((Z1 + .1, 1), (Z2 - .1, -1)):                                  # thanh chong cheo go cong
        thanh(m, (s * 3.75, 3.6, z_), (s * 2.2, 4.75, z_), .26, .3, GO_X); thanh(m, (s * 6.7, 4.6, z_), (s * 7.7, HC - .1, z_), .24, .26, GO_X)
    i0 = len(m.v); hop6(m, 0, 3.1, .12, 4.5, .13, -.13, VAN_D)                   # canh cong mo vao trong
    for y_ in (.5, 2.2, 3.9): hop6(m, .05, 3.05, y_, y_ + .3, .2, -.2, GO_T)
    for x_ in (.5, 1.2, 1.9, 2.6):
        for y_ in (.58, 2.28, 3.98): hop6(m, x_ - .08, x_ + .08, y_, y_ + .14, .27, -.27, DONG)
    xoay_m(m, 78 if s < 0 else 102, s * 3.45, Z2 + .1, i0)
    hop6(m, *sorted((s * 6.8, s * 8.2)), 0, 3.3, .35, -.35, VAN_D, GO_X); hop6(m, *sorted((s * 6.7, s * 8.3)), 3.3, 3.55, .5, -.5, GO_T)              # canh rao noi toi co thu
for z_ in (Z1, Z2): hop6(m, -7.3, 7.3, HC - .5, HC, z_ + .24, z_ - .24, GO_X); hop6(m, -3.7, 3.7, 4.3, 4.6, z_ + .2, z_ - .2, GO_X)
tlc = 7.0 / (CHAM.width * U); hc_ = CHAM.height * U * DOC * tlc; dun_khoi(m, CHAM, .18, 0, HC - .46 - hc_, Z1 + .3, tlc)
for x_ in np.linspace(-6.9, 6.9, 13): hop6(m, x_ - .15, x_ + .15, HC - .06, HC + .26, Z1 + .75, Z1 + .1, DAU); hop6(m, x_ - .15, x_ + .15, HC - .06, HC + .26, Z2 - .1, Z2 - .75, DAU)
hop6(m, -7.0, 7.0, HC, HC + .3, Z1 + .05, Z2 - .05, GO_T)
YN = mai_c(m, 1.25, HC + .42, 0, 2.75)
for s in (-1, 1): [den_treo(m, s * x_, 4.35, Z1 + .5, .56, .12) for x_ in (1.15, 2.6)]
MH['cong'] = m
m = M(at); [(hop6(m, s * 5.12 - 1.0, s * 5.12 + 1.0, HC - .95, HC - .83, Z1 + .46, Z1 + .34, GO_X), co_vai(m, s * 5.12, HC - .9, Z1 + .5, .78, .3, hai=False)) for s in (-1, 1)]; MH['co_cong'] = m

# ======================== rao coc nhon ========================
CN = anh('coc_nhon'); CN_T = toi(CN.crop((8, 18, 24, 100)), (.88, .84, .84)); CN_T2 = toi(CN_T, (.84, .82, .86))
def rao_coc(k, L, seed):
    r_ = np.random.default_rng(seed); m = M(at); n = round(L / .6)
    for i in range(n):
        x = -L / 2 + (i + .5) * L / n; r = .33 + r_.uniform(-.03, .03); h = 3.5 + r_.uniform(-.28, .32); tex = CN_T if r_.random() < .6 else CN_T2; z_ = r_.uniform(-.05, .05); g0 = r_.uniform(0, 1)
        g = [g0 + j * math.pi / 3 for j in range(7)]; c_ = [(x + r * math.sin(a), z_ + r * math.cos(a)) for a in g]; ax, ay = at.patch(tex); w = tex.width / 6
        for j in range(6):
            p, q_ = c_[j], c_[j + 1]; am = (g[j] + g[j + 1]) / 2; nn = (math.sin(am), 0, math.cos(am)); uv = (ax + j * w + .02, ay + 12, ax + (j + 1) * w - .02, ay + tex.height - .02)
            m.quad((p[0], 0, p[1]), (q_[0], 0, q_[1]), (q_[0], h, q_[1]), (p[0], h, p[1]), uv, nn)
            m.quad((p[0], h, p[1]), (q_[0], h, q_[1]), (x, h + .75, z_), (x, h + .75, z_), (uv[0], ay + .02, uv[2], ay + 12), (nn[0] * .8, .55, nn[2] * .8))
    for y_ in (1.0, 2.6): hop6(m, -L / 2, L / 2, y_, y_ + .22, .47, .3, GO_T)
    MH[k] = m
rao_coc('rao_coc_a', 9.6, 5); rao_coc('rao_coc_b', 9.6, 6)

# ======================== nha mai ngoc ========================
def tuong_nha(m, w, D, h, MAT, CHAN, y0=.32, nep=None):
    """than nha kin: nen da, tuong, cot goc, nep go ngang; mat truoc z=0, sau z=-D"""
    hop6(m, -w - .45, w + .45, 0, y0, .6, -D - .4, DA_K, DA_T); hop6(m, -1.5, 1.5, 0, y0 * .5, 1.05, .6, DA_K, DA_T)
    hop6(m, -w, w, y0, h, 0, -D, MAT); hop6(m, -w - .04, w + .04, y0, y0 + 1.05, .05, -D - .05, CHAN); hop6(m, -w - .07, w + .07, y0 + 1.0, y0 + 1.2, .09, -D - .09, GO_X)
    for x_ in (nep or (-w, -w / 3 - .35, w / 3 + .35, w)): hop6(m, x_ - .17, x_ + .17, y0, h, .13, -.2, GO_S)
    for x_ in (-w, w): hop6(m, x_ - .17, x_ + .17, y0, h, -D + .2, -D - .13, GO_S); hop6(m, x_ - .12, x_ + .12, y0, h, -D / 2 + .12, -D / 2 - .12, GO_S)
    hop6(m, -w - .3, w + .3, h - .34, h, .22, -D - .22, GO_X)
CSN = CS_T; DVU = CUA.crop((4, 10, 55, 38))                                      # cua so tron, o luoi vuong cat tu cua
def cua_so_tron(m, x, y, z, tl=.62): dun_khoi(m, CSN, .14, x, y, z + .12, tl)
# nha tro
m = M(at); w, D, h = 4.0, 3.1, 4.3; tuong_nha(m, w, D, h, VUA2, VAN_N); dun_khoi(m, CUA, .16, 0, .32, .12, .94)
for s in (-1, 1): cua_so_tron(m, s * 2.85, 1.75, 0); den_treo(m, s * 1.5, 3.95, .75, .48, .1)
mai_n(m, 1.3, h + .12, -D / 2, 2.15)
hop6(m, 2.2, 3.7, 1.55, 1.68, .42, .1, GO_X); MH['nha_tro'] = m
# nha linh gac: van go, cua van, gia giao
m = M(at); w, D, h = 3.8, 2.9, 4.1; tuong_nha(m, w, D, h, VAN_N, DA_K)
hop6(m, -1.2, 1.2, .32, 3.3, .14, 0, VAN_D); hop6(m, -.06, .06, .32, 3.3, .2, 0, GO_ST); [hop6(m, s * 1.3 - .14, s * 1.3 + .14, .32, 3.4, .22, 0, GO_S) for s in (-1, 1)]; hop6(m, -1.45, 1.45, 3.3, 3.52, .24, 0, GO_X); [hop6(m, s * .3 - .1, s * .3 + .1, 1.6, 1.85, .24, 0, DONG) for s in (-1, 1)]
for s in (-1, 1): dun_khoi(m, DVU, .12, s * 2.6, 1.85, .1, .78); hop6(m, s * 2.6 - 1.0, s * 2.6 + 1.0, 1.7, 1.86, .2, 0, GO_X); hop6(m, s * 2.6 - 1.0, s * 2.6 + 1.0, 2.96, 3.1, .18, 0, GO_X)
den_treo(m, -1.7, 3.8, .7, .46, .1); den_treo(m, 1.7, 3.8, .7, .46, .1); mai_n(m, 1.26, h + .12, -D / 2, 2.05); MH['nha_gac'] = m
# quan tra: hien mo, quay tra, bep am ben trong
m = M(at); w, D, h = 4.1, 3.3, 4.3; hop6(m, -w - .5, w + .5, 0, .32, .9, -D - .3, DA_K, VAN_S); hop6(m, -1.6, 1.6, 0, .16, 1.35, .9, DA_K, DA_T)
hop6(m, -w, w, .32, h, -D + .2, -D, VUA2); [hop6(m, s * w - .12, s * w + .12, .32, h, -.4, -D, VUA2) for s in (-1, 1)]
for x_ in (-w, -1.5, 1.5, w): hop6(m, x_ - .18, x_ + .18, .32, h, .16, -.2, GO_S)
for s in (-1, 1):
    hop6(m, *sorted((s * 1.6, s * (w - .1))), .32, 1.5, .05, -.5, VAN_N, GO_X); hop6(m, *sorted((s * 1.45, s * (w + .05))), 1.5, 1.66, .2, -.62, GO_X); dun_khoi(m, CS_T, .1, s * 2.75, 1.9, -D + .32, .66)
hop6(m, -w - .25, w + .25, h - .4, h, .2, -.25, GO_X); dun_khoi(m, CUA.crop((6, 8, 53, 40)), .08, 0, 1.2, -D + .3, 1.0)
for x_ in (-2.75, 0, 2.75): den_treo(m, x_, 3.95, .4, .48, .08)
SG = anh('sap_gao'); SR = anh('sap_rau'); HU_ = SG.crop((2, 18, 13, 36))
for x_ in (-3.4, -2.9, 2.2, 3.3): dun_khoi(m, HU_, .3, x_, 1.66, -.05, .9)
mai_n(m, 1.34, h + .12, -D / 2, 2.25); MH['quan_tra'] = m
# kho tram: cua kho lon, thung, bao
m = M(at); w, D, h = 3.6, 2.9, 4.1; tuong_nha(m, w, D, h, VAN_N, VAN_N, nep=(-w, -1.9, 1.9, w))
hop6(m, -1.7, 1.7, .32, 3.4, .12, 0, VAN_D); hop6(m, -.06, .06, .32, 3.4, .19, 0, GO_ST)
for s in (-1, 1): thanh(m, (s * .15, .6, .16), (s * 1.6, 3.1, .16), .12, .22, GO_X); [hop6(m, *sorted((s * .1, s * 1.68)), y_, y_ + .2, .2, 0, GO_X) for y_ in (.45, 3.1)]; dun_khoi(m, DVU.crop((0, 0, 25, 28)), .1, s * 2.75, 2.0, .1, .8)
den_treo(m, -2.1, 3.8, .7, .46, .1); mai_n(m, 1.22, h + .12, -D / 2, 2.05); MH['kho_tram'] = m

# ======================== cong chao ket hoa, tru co mai, cot den, day lua ========================
VH = anh('vong_hoa'); m = M(at)
for s in (-1, 1):
    hop6(m, s * 4 - .5, s * 4 + .5, 0, .4, .5, -.5, DA_K, DA_T); hop6(m, s * 4 - .2, s * 4 + .2, .4, 4.9, .2, -.2, GO_S); thanh(m, (s * 4, 3.4, 0), (s * 2.9, 4.4, 0), .18, .22, GO_X)
    dun_khoi(m, VH.crop((0, 0, 60, 46)), .3, s * 4, 2.1, .42, .42); den_treo(m, s * 2.3, 4.36, .3, .46, .15)
hop6(m, -5.0, 5.0, 4.4, 4.72, .17, -.17, GO_X); hop6(m, -4.5, 4.5, 4.98, 5.2, .15, -.15, GO_X); [hop6(m, x_ - .1, x_ + .1, 4.7, 5.0, .12, -.12, GO_S) for x_ in (-3, -1, 1, 3)]
i0 = len(m.v); dun_khoi(m, VH, .34, 0, 2.95, .5, .92, sau=True); vai_rung(m, i0, lambda p: .06); MH['cong_chao'] = m
m = M(at); hop6(m, -.85, .85, 0, .5, .85, -.85, DA_K, DA_T); hop6(m, -.45, .45, .5, 4.2, .45, -.45, VAN_D); [hop6(m, x_ - .14, x_ + .14, .5, 4.2, z_ + .14, z_ - .14, GO_S) for x_ in (-.45, .45) for z_ in (-.45, .45)]
hop6(m, -.75, .75, 4.0, 4.3, .75, -.75, GO_X); mai_khoi(m, MN_N, 19, 51, VN_, 4.36, 0, .86, NG_N, GO_X, tl=.64); co_vai(m, 0, 3.85, .6, .5, .25, hai=False); hop6(m, -.7, .7, 3.82, 3.92, .68, .56, GO_X); MH['tru_mai'] = m
def cot_den(k, s):
    m = M(at); hop6(m, -.42, .42, 0, .32, .42, -.42, DA_K, DA_T); hop6(m, -.15, .15, .32, 4.1, .15, -.15, GO_S); hop6(m, min(-.25, s * 1.25), max(.25, s * 1.25), 3.66, 3.86, .1, -.1, GO_X); thanh(m, (0, 3.0, 0), (s * .75, 3.68, 0), .13, .14, GO_X); hop6(m, -.24, .24, 4.1, 4.24, .24, -.24, GO_X)
    den_treo(m, s * 1.0, 3.68, 0, .58, .08, .1); MH[k] = m
cot_den('cot_den_t', -1); cot_den('cot_den_p', 1)
m = M(at); hop6(m, -.42, .42, 0, .34, .42, -.42, DA_K, DA_T); hop6(m, -.15, .15, .34, 5.7, .15, -.15, GO_S); hop6(m, -.95, .95, 5.15, 5.31, .28, .14, GO_X); hop6(m, -.2, .2, 5.7, 5.9, .2, -.2, DONG); co_vai(m, 0, 5.2, .26, .66, .5); MH['cot_co'] = m
def day_lua(k, A, B, vong, ds, tl=.5):
    """dai lua cang tu A toi B (3D), vong xuong 'vong', treo long den o cac ti le ds"""
    m = M(at); A, B = np.array(A, float), np.array(B, float); n = max(10, round(np.linalg.norm(B - A) / .55)); t = np.linspace(0, 1, n + 1)
    p = A + (B - A) * t[:, None]; p[:, 1] -= vong * 4 * t * (1 - t) * (1 - .10 * np.sin(t * math.pi * 6)); ax, ay = at.patch(LUA); L = np.concatenate(([0], np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1)))) / U
    for i in range(n):
        wa, wb = (.22 + .08 * math.sin(i * 1.3), .22 + .08 * math.sin((i + 1) * 1.3)); a, b = p[i], p[i + 1]; za, zb = .06 * math.sin(i * 1.1), .06 * math.sin((i + 1) * 1.1); u = int(L[i]) % 12
        m.quad(a + (0, -wa, za), b + (0, -wb, zb), b + (0, wb, -zb), a + (0, wa, -za), (ax + u + .02, ay + .02, ax + u + 13, ay + 33.9), (0, .35, 1))
    for T in (A, B):                                                             # dau lua buong xuong
        for dx, l_ in ((-.16, 1.1), (.14, 1.6)): m.quad(T + (dx - .13, -l_, .12), T + (dx + .13, -l_ + .12, .12), T + (dx + .13, .1, .1), T + (dx - .13, .1, .1), (ax + .02, ay + .02, ax + 8, ay + 33.9), (0, 0, 1))
    vai_rung(m, 0, lambda q_: .35)
    for d_ in ds: i = d_ * n; j = int(i); q_ = p[j] + (p[min(n, j + 1)] - p[j]) * (i - j); den_treo(m, q_[0], q_[1] - .1, q_[2] + .1, tl, .22, .3)
    MH[k] = m
day_lua('lua_t', (-17.2, 5.1, 7.0), (-9.4, 6.6, 5.1), 1.1, (.22, .52, .84)); day_lua('lua_p', (9.4, 6.6, 5.1), (17.2, 5.1, 7.0), 1.1, (.16, .48, .78))
day_lua('lua_san', (-13.6, 5.0, 0), (13.6, 5.0, 0), 1.0, (.14, .32, .5, .68, .86)); day_lua('lua_rao_t', (-25.5, 4.6, 5.6), (-17.2, 5.1, 7.0), .9, (.3, .7), .46); day_lua('lua_rao_p', (17.2, 5.1, 7.0), (25.5, 4.6, 5.6), .9, (.3, .7), .46)

# ======================== sap, rao thap, do lat vat ========================
BAT = toi(SG.crop((24, 14, 104, 48)), (1., .97, .9)); VX = toi(LUA, (.8, .85, .8)); VX = lat2(VX, 60, 8)
def sap(k, hang, W=4.4, D=2.2):
    m = M(at); y1, y2 = 3.3, 4.0
    for x_ in (-W / 2, W / 2): hop6(m, x_ - .12, x_ + .12, 0, y1, D / 2 + .12, D / 2 - .12, GO_S); hop6(m, x_ - .12, x_ + .12, 0, y2, -D / 2 + .12, -D / 2 - .12, GO_S)
    hop6(m, -W / 2 - .25, W / 2 + .25, y1 - .1, y1 + .06, D / 2 + .1, D / 2 - .1, GO_X); hop6(m, -W / 2 - .25, W / 2 + .25, y2 - .1, y2 + .06, -D / 2 + .1, -D / 2 - .1, GO_X)
    C, R_ = 15, 7; xs = np.linspace(-W / 2 - .45, W / 2 + .45, C); t = np.linspace(0, 1, R_); P = np.zeros((R_, C, 3)); uv = np.zeros((R_, C, 2)); tex = lat2(BAT, (W + .9) / U, 68)
    for r in range(R_):                                                          # bat vai vong xuong giua hai cot
        z_ = D / 2 + .55 - t[r] * (D + .8); P[r, :, 0] = xs; P[r, :, 2] = z_; P[r, :, 1] = y1 - .16 + (y2 - y1 + .3) * t[r] + .34 - .2 * np.sin(math.pi * t[r]) * (.4 + .6 * np.sin(np.linspace(0, math.pi, C))) + .05 * np.sin(xs * 2.6); uv[r, :, 0] = (xs - xs[0]) / U; uv[r, :, 1] = 66 - t[r] * 64
    i0 = len(m.v); luoi(m, P, tex, uv); e = P[0]
    for a, b in zip(e, e[1:]): _qa(m, VX.crop((0, 0, 9, 8)), a - (0, .34, -.02), b - (0, .34, -.02), b + (0, 0, .02), a + (0, 0, .02), (0, 0, 1))
    vai_rung(m, i0, lambda p: .08 + .1 * max(0, (p[2] + D / 2) / D))
    hop6(m, -W / 2 + .2, W / 2 - .2, 0, 1.05, D / 2 - .05, -.25, VAN_N); hop6(m, -W / 2 + .05, W / 2 - .05, 1.05, 1.22, D / 2 + .08, -.4, GO_X, VAN_S)
    for im, x_, z_, tl in hang: dun_khoi(m, im, .5, x_, 1.22, z_, tl)
    MH[k] = m
def cat(im, o):
    b = im.crop(o); a = np.array(b); lb, n = nd.label(a[..., 3] > 0); a[..., 3] = np.where(lb == (np.bincount(lb.ravel())[1:].argmax() + 1), 255, 0) if n else a[..., 3]; b = Image.fromarray(a); return b.crop(b.getbbox())
GAO = [cat(SG, o) for o in ((20, 73, 47, 90), (47, 76, 69, 90), (70, 78, 88, 90), (89, 79, 104, 90))]
RAU = [cat(SR, o) for o in ((20, 77, 38, 95), (50, 76, 69, 93), (59, 62, 81, 79), (82, 65, 99, 82))]
sap('sap_gao', [(GAO[0], -1.35, .85, 1.1), (GAO[1], -.2, .85, 1.1), (GAO[2], .75, .85, 1.1), (GAO[3], 1.55, .85, 1.1), (GAO[1], -.85, .2, .95), (GAO[2], .35, .2, .95), (HU_, 1.3, .2, .9)])
sap('sap_rau', [(RAU[0], -1.45, .85, 1.15), (RAU[1], -.45, .85, 1.15), (RAU[2], .6, .85, 1.1), (RAU[3], 1.5, .85, 1.1), (RAU[3], -.95, .2, 1.), (RAU[0], .1, .2, 1.), (RAU[1], 1.1, .2, 1.)])
def rao_thap(k, L):
    m = M(at); n = max(1, round(L / 1.7))
    for i in range(n + 1): x_ = -L / 2 + L * i / n; hop6(m, x_ - .13, x_ + .13, 0, 1.15, .13, -.13, GO_S); hop6(m, x_ - .17, x_ + .17, 1.15, 1.25, .17, -.17, GO_X)
    for y_ in (.38, .84): hop6(m, -L / 2, L / 2, y_, y_ + .14, .07, -.07, GO_X)
    MH[k] = m
rao_thap('rao_3', 3.4); rao_thap('rao_5', 5.1)
def khoi(k, im, R, st, tl=1., la=0.):
    m = M(at); phong_m(m, im, R, st); m.v = [np.asarray(p_) * tl for p_ in m.v]
    if la: rung(m, la=la, y0=.6 * tl, y1=im.height * U * DOC * tl)
    MH[k] = m
def bo_co(im, n):
    im = im.copy(); return im.crop((0, 0, im.width, im.height - n)).crop(im.crop((0, 0, im.width, im.height - n)).getbbox())
CR = np.array(bo_co(anh('cay_rung'), 6)).astype(float); _v = np.clip((CR[..., 1] - CR[..., 2] - 30) / 70, 0, 1)[..., None] * (CR[..., 1:2] > 90); CR[..., :3] *= (1 - _v) * np.array([.84, .86, .8]) + _v * np.array([.66, .82, .9]); CR = Image.fromarray(CR.clip(0, 255).astype(np.uint8)); CTO = toi(Image.open(G + '/canh/cay_to.png').convert('RGBA'), (1.5, .98, .66), .06); CCO = toi(Image.open(G + '/canh/cay_co.png').convert('RGBA'), (1.5, .92, .62), .12)
CTO, CCO = CTO.crop(CTO.getbbox()), CCO.crop(CCO.getbbox())
_a = np.array(anh('da_reu')).astype(float); _v = np.clip((_a[..., 0] - _a[..., 2] - 40) / 60, 0, 1)[..., None]; _a[..., :3] = _a[..., :3] * (1 - _v) * np.array([1.12, 1.08, .98]) + _a[..., :3] * _v * np.array([.66, .84, 1.3]); REU = Image.fromarray(_a.clip(0, 255).astype(np.uint8))
khoi('cay_rung', CR, 22, 6, 1.05, .3); khoi('cay_rung_to', ImageOps.mirror(CR), 24, 6, 1.35, .3); khoi('cay_xoe', CTO, 20, 5, 1.35, .35); khoi('cay_xoe2', ImageOps.mirror(CTO), 20, 5, 1.15, .35); khoi('cay_tang', CCO, 18, 4, 1.35, .3); khoi('cay_tang_to', ImageOps.mirror(CCO), 18, 4, 1.65, .3); khoi('cay_xanh', toi(ImageOps.mirror(CR), (.72, .92, 1.0)), 22, 6, 1.15, .3); khoi('cay_xanh_to', toi(CR, (.7, .9, 1.0)), 24, 6, 1.45, .3)
BL = toi(bo_co(anh('bui_la'), 8), (.92, .94, .8)); khoi('bui_la', BL, 18, 5, 1., .4); khoi('bui_la_nho', ImageOps.mirror(BL), 16, 5, .66, .4); khoi('duong_xi', toi(bo_co(anh('duong_xi'), 6), (.95, .92, .85)), 10, 4, .95, .5); khoi('duong_xi_nho', toi(bo_co(anh('duong_xi'), 6), (.95, .92, .85)), 10, 4, .65, .5)
khoi('bui_hoa', toi(anh('bui_hoa'), (1.05, .86, 1.)), 12, 4, 1., .3); khoi('hoa_hong', bo_co(anh('hoa_hong'), 7), 13, 4, .95, .3); khoi('da_reu', REU, 14, 4, 1.1); khoi('da_reu_nho', ImageOps.mirror(REU), 12, 4, .66)
khoi('chau_hoa', anh('chau_hoa'), 12, 3, .92, .12); khoi('den_da', toi(Image.open(G + '/canh/den_da.png').convert('RGBA').crop(Image.open(G + '/canh/den_da.png').getbbox()), (1.3, 1.1, .95)), 8, 2, 1.5); khoi('truc', toi(anh('truc_A', TC + 'hau_uyen/ai/'), (1.1, .95, .85)), 12, 4, 1.05, .6)
# la mo treo tren hai sap va bang (nam an khong can)

# ======================== dat vat ========================
P = []
def add(k, x, z, y=0., q=0.): P.append((k, x, y, z, q))
add('co_thu_t', *CT[0]); add('co_thu_p', *CT[1]); add('tan_t', *CT[0]); add('tan_p', *CT[1]); add('cong', 0, ZC); add('co_cong', 0, ZC)
for s in (-1, 1):
    for i in range(4): add(('rao_coc_a', 'rao_coc_b')[(i + (s > 0)) % 2], s * (14.6 + 4.8 + i * 9.6), 1.7)
    add('tru_mai', s * 4.5, -22.6); add('cot_co', s * 17.2, 7.0)
for k, x, z, q_ in NHA: add(k, x, z, 0, q_)
add('cong_chao', 0, -11); add('lua_t', 0, 0); add('lua_p', 0, 0); add('lua_rao_t', 0, 0); add('lua_rao_p', 0, 0)
for z_ in (-6.0, -19.8):
    add('lua_san', 0, z_ - .0)
    for s in (-1, 1): add('cot_co', s * 13.8, z_)
for x_, z_ in ((-6.4, 10.4), (-12.2, 19), (-13.9, -12.6), (-4.6, -27.0)): add('cot_den_p', x_, z_)
for x_, z_ in ((6.4, 10.4), (12.2, 12.2), (12.2, 19.4), (13.9, -8.2), (4.6, -27.0), (-27.0, -13.4), (27.6, 12.4)): add('cot_den_t', x_, z_)
for x_, z_ in ((-6.5, 7.4), (6.5, 7.4), (-5.4, -11), (5.4, -11), (-12.2, -4.6), (12.2, -4.6), (-12.2, -21), (7.0, -21.2)): add('chau_hoa', x_, z_)
add('sap_gao', -16.2, 16.2, 0, 14); add('sap_rau', 16.8, 22.4, 0, -14); add('xe_hang', -15.4, 23.4); add('gieng', 17, -13.0); add('bang_cao_thi', 10.2, -20.4)
for x_, z_ in ((-13.2, 24.6), (28.9, -3.6), (30.2, -4.4)): add('thung_go', x_, z_)
add('gio_qua', 14.0, 24.0); add('gio_qua', -19.2, 17.4); add('ban_tra', 18.2, -17.6); add('ban_tra', 24.4, -18.2)
for x_, z_, q_, k in ((-8.4, 11.1, 0, 'rao_3'), (8.4, 11.1, 0, 'rao_3'), (14.6, 12.4, 0, 'rao_5'), (20.0, 12.4, 0, 'rao_5'), (31.6, 12.4, 0, 'rao_5'), (15.6, 18.9, 0, 'rao_5'), (22.8, 18.9, 0, 'rao_5'), (29.6, 18.9, 0, 'rao_5'), (-12.6, 10.6, 18, 'rao_5'), (-18.4, 10.4, -16, 'rao_5'),
                      (-18.0, -13.5, 0, 'rao_5'), (-31.6, -13.5, 0, 'rao_5'), (-17.6, -19.4, 0, 'rao_5'), (-24.2, -19.4, 0, 'rao_3'), (-31.0, -19.4, 0, 'rao_5'), (-13.2, 14.6, 90, 'rao_3'), (12.9, 23.6, 90, 'rao_3')): add(k, x_, z_, 0, q_)
for x_, z_, k in ((-8.6, 8.0, 'bui_hoa'), (8.6, 8.2, 'bui_hoa'), (-14.6, 5.6, 'duong_xi'), (14.8, 5.4, 'duong_xi'), (-19.6, 5.0, 'bui_hoa'), (20.4, 5.2, 'bui_hoa'), (-12.0, 8.8, 'da_reu'), (12.6, 9.0, 'da_reu'), (-16.4, 4.0, 'da_reu_nho'), (17.0, 3.9, 'da_reu'), (-21.8, 8.4, 'hoa_hong'), (22.4, 8.6, 'hoa_hong'),
                  (-25.6, 6.2, 'bui_la'), (26.4, 6.0, 'bui_la'), (-29.8, 9.6, 'bui_la'), (30.4, 8.8, 'bui_la_nho'), (-20.8, 12.6, 'den_da'), (-22.8, 13.4, 'duong_xi'), (-20.2, 20.4, 'hoa_hong'), (-23.4, 18.0, 'bui_la'), (-19.0, 13.0, 'bui_hoa'), (-12.6, 12.9, 'duong_xi_nho'), (-19.6, 25.2, 'da_reu'), (-12.8, 27.0, 'duong_xi'), (-16.6, 26.8, 'bui_la_nho'),
                  (20.6, 24.6, 'hoa_hong'), (21.6, 20.6, 'bui_hoa'), (25.4, 21.0, 'da_reu'), (28.8, 22.8, 'bui_la'), (13.0, 26.8, 'duong_xi'), (17.0, 27.0, 'da_reu_nho'), (24.2, 25.6, 'bui_la'), (25.4, 10.6, 'duong_xi_nho'), (18.0, 10.4, 'bui_hoa'), (22.6, 10.9, 'da_reu_nho'), (-9.8, 27.2, 'bui_hoa'), (8.8, 27.4, 'bui_hoa'), (-4.6, 28.0, 'duong_xi_nho'), (4.4, 28.2, 'bui_la_nho'), (0, 28.6, 'bui_la_nho'),
                  (-9.2, -25.2, 'hoa_hong'), (9.4, -25.4, 'hoa_hong'), (-7.4, -23.6, 'bui_hoa'), (12.6, -24.4, 'bui_hoa'), (-14.8, -24.6, 'duong_xi'), (15.0, -19.6, 'duong_xi_nho'), (-15.6, -10.6, 'hoa_hong'), (-16.2, -3.6, 'bui_hoa'), (-27.2, -7.6, 'duong_xi'), (-28.0, -10.2, 'bui_la_nho'), (16.0, -3.2, 'bui_hoa'), (20.4, -5.0, 'duong_xi'), (22.8, -10.6, 'hoa_hong'), (28.6, -13.6, 'hoa_hong'),
                  (26.4, -18.0, 'duong_xi'), (31.0, -16.4, 'bui_la'), (-26.0, -21.2, 'hoa_hong'), (-28.6, -25.4, 'bui_la'), (16.4, -27.4, 'bui_la_nho'), (27.6, -25.4, 'bui_la_nho'), (-14.4, -1.4, 'duong_xi'), (14.6, -1.4, 'duong_xi'), (-30.8, 4.2, 'duong_xi'), (31.4, 4.0, 'da_reu'), (-5.2, -30.4, 'bui_hoa'), (5.4, -30.6, 'bui_hoa'), (-8.6, -29.2, 'duong_xi'), (8.8, -29.4, 'duong_xi')): add(k, x_, z_)
# rung quanh thanh: day o bac va hai ben; nam chi bui thap (cay cao o nam se che nguoi choi)
CAYS = ['cay_rung', 'cay_xanh', 'cay_xoe', 'cay_rung_to', 'cay_tang_to', 'cay_xanh_to']
for x_, z_, k in ((-30.8, -29.2, 'cay_rung_to'), (-14.2, -29.4, 'cay_xanh'), (13.6, -29.6, 'cay_xoe'), (27.2, -29.4, 'cay_rung'), (32.4, -24.0, 'cay_tang_to'), (-32.4, -23.4, 'cay_xoe'), (33.4, -9.8, 'bui_la'), (-32.0, -10.4, 'bui_la_nho'), (-31.4, -5.6, 'bui_la'), (-28.0, -1.4, 'bui_la'), (33.0, -1.0, 'bui_la'), (20.6, -1.4, 'bui_la_nho'), (-33.6, 12.4, 'cay_rung'), (-27.2, 13.0, 'bui_la_nho'), (-30.2, 20.4, 'cay_xoe'), (31.8, 24.8, 'bui_la'), (-27.6, 25.4, 'bui_la'), (-12.2, -33.6, 'cay_xanh_to'), (-6.8, -35.0, 'cay_rung_to'), (7.0, -34.8, 'cay_xanh_to'), (12.8, -34.0, 'cay_rung_to')): add(k, x_, z_)
for s in (-1, 1):
    for i, z_ in enumerate(np.arange(-31, 28, 5.2)):
        if not (-21 < z_ < -7.5 and s < 0) and not (11 < z_ < 25.5 and s > 0): add(CAYS[(i * 2 + (s > 0)) % 6], s * (37.6 + rng.uniform(-.6, .8)), z_)
        add(CAYS[(i + 3) % 6], s * (43.4 + rng.uniform(-1, 1)), z_ + 2.0) if not ((-20 < z_ < -9 and s < 0) or (10 < z_ < 23 and s > 0)) else None; add(('cay_xanh_to', 'cay_rung_to')[i % 2], s * (50 + rng.uniform(-1, 1)), z_)
for i, x_ in enumerate(np.arange(-36, 37, 6.0)):
    if abs(x_) > 4: add(CAYS[(i * 5) % 6], x_ + rng.uniform(-.8, .8), -38.4 + rng.uniform(-.8, .6)); add(CAYS[(i * 5 + 2) % 6], x_ + 3 + rng.uniform(-.8, .8), -42.6)
for i, x_ in enumerate(np.arange(-40, 41, 3.1)):                                 # mep nam: bui thap day dan ra xa (khong trong cay cao, che nguoi choi)
    add(('bui_la_nho', 'duong_xi', 'bui_hoa', 'bui_la_nho', 'duong_xi', 'da_reu_nho')[i % 6], x_ + rng.uniform(-.7, .7), 29.6 + rng.uniform(-.3, .9))
    add(('bui_la', 'hoa_hong', 'bui_la', 'bui_la', 'duong_xi')[i % 5], x_ + 1.5 + rng.uniform(-.6, .6), 32.4 + rng.uniform(-.5, .6)); add(('bui_la', 'bui_la', 'da_reu')[i % 3], x_ + rng.uniform(-.6, .6), 35.4 + rng.uniform(-.4, .8))
for k, m in MH.items(): m.save(OUT + f'{k}.obj')
at.im.crop((0, 0, 4096, 4096)).save(OUT + 'bang_mau.png')
mesh = {k: RES + f'{k}.obj' for k in MH}
for k in ('gieng', 'xe_hang', 'thung_go', 'gio_qua', 'ban_tra'): mesh[k] = f'res://canh/trung_chau/cho_dong/{k}.obj'
mesh['bang_cao_thi'] = 'res://canh/trung_chau/thien_co_cac/bang_cao_thi.obj'
NH_ = lambda w, D: [(2 * w + .5, D + .5, 0, -D / 2)]
HV = dict(co_thu_t=[(7.0, 5.4, 0, 0), (3.0, 1.6, -3.4, 3.2), (1.6, 2.0, 1.4, 3.6), (2.4, 2.4, -4.6, -.4)], co_thu_p=[(7.0, 5.4, 0, 0), (3.0, 1.6, 3.4, 3.2), (1.6, 2.0, -1.4, 3.6), (2.4, 2.4, 4.6, -.4)],
          cong=[(3.6, 4.0, -5.35, 0), (3.6, 4.0, 5.35, 0), (2.4, 1.2, -7.6, 0), (2.4, 1.2, 7.6, 0)], rao_coc_a=[(9.7, .9, 0, 0)], rao_coc_b=[(9.7, .9, 0, 0)], nha_tro=NH_(4.0, 3.1), nha_gac=NH_(3.8, 2.9), quan_tra=NH_(4.1, 3.3), kho_tram=NH_(3.6, 2.9),
          cong_chao=[(.9, .9, -4, 0), (.9, .9, 4, 0)], tru_mai=[(1.7, 1.7, 0, 0)], cot_den_t=[(.8, .7, 0, 0)], cot_den_p=[(.8, .7, 0, 0)], cot_co=[(.8, .7, 0, 0)], chau_hoa=[(1.5, .9, 0, .1)], sap_gao=[(4.7, 2.6, 0, 0)], sap_rau=[(4.7, 2.6, 0, 0)], xe_hang=[(3.8, 1.3, 0, -.3)], gieng=[(2.6, 1.4, 0, -.2)],
          bang_cao_thi=[(3.6, .7, 0, -.1)], thung_go=[(1.6, .7, 0, -.1)], gio_qua=[(1.5, .7, 0, -.1)], ban_tra=[(3.4, 1.0, 0, -.2)], rao_3=[(3.6, .5, 0, 0)], rao_5=[(5.3, .5, 0, 0)], da_reu=[(3.0, 1.3, 0, -.1)], da_reu_nho=[(1.8, .9, 0, 0)], den_da=[(1.4, .9, 0, 0)], bui_la=[(4.0, 1.2, 0, 0)], hoa_hong=[(2.2, 1.0, 0, 0)],
          cay_rung=[(1.8, 1.1, 0, 0)], cay_rung_to=[(2.2, 1.3, 0, 0)], cay_xoe=[(1.6, 1.1, 1.0, 0)], cay_xoe2=[(1.6, 1.1, -1.0, 0)], cay_tang=[(2.2, 1.2, 0, 0)], cay_tang_to=[(2.8, 1.4, 0, 0)], cay_xanh=[(1.8, 1.1, 0, 0)], cay_xanh_to=[(2.3, 1.3, 0, 0)])
SP = (29.6, 15.8)
MAT = {'mat_cc': (RES + 'bang_mau.png', [k for k in MH if k not in ('co_thu_t', 'co_thu_p', 'tan_t', 'tan_p', 'cong', 'lua_t', 'lua_p') and not k.startswith('cay_')]), 'mat_cay': (RES + 'bang_mau.png', [k for k in MH if k.startswith('cay_')]), 'mat_cg': (RES + 'bang_mau.png', ['cong']), 'mat_tan': (RES + 'bang_mau.png', ['co_thu_t', 'co_thu_p', 'tan_t', 'tan_p', 'lua_t', 'lua_p']),
       'mat_cd': ('res://canh/trung_chau/cho_dong/bang_mau.png', ['gieng', 'xe_hang', 'thung_go', 'gio_qua', 'ban_tra']), 'mat_tk': ('res://canh/trung_chau/thien_co_cac/bang_mau.png', ['bang_cao_thi'])}
n = viet_canh(G, 'CongChinh', RES + 'nen.png', W0, D0, spawn=SP, gioi_min=(-34.0, -31.0), gioi_max=(34.0, 26.6), quai=False, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=MAT, hop_va_cham=HV, den=(), out=OUT + 'cong_chinh.tscn')
c = open(OUT + 'cong_chinh.tscn', encoding='utf8').read()
ER, SR_, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
for s_, i_ in (('nguoi_cho', 's_nguoi'), ('cong_canh', 's_cong'), ('tan_cay', 's_tan'), ('do_hoa_nhe', 's_nhe')): ext('Script', f'res://canh/{s_}.gd', i_)
ext('Shader', 'res://canh/tan_cay.gdshader', 'sh_tan'); ext('Shader', 'res://canh/khong_khi/tia_nang.gdshader', 'sh_tia'); ext('Texture2D', RES + 'co_ngoai.png', 't_co'); ext('Texture2D', RES + 'la_rung.png', 't_la')
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
sua('[sub_resource type="ShaderMaterial" id="mat_tan"]\nshader = ExtResource("sh_vat")', '[sub_resource type="ShaderMaterial" id="mat_tan"]\nshader = ExtResource("sh_tan")')
i_ = c.index('id="mat_cg"'); j_ = c.index('ban_kinh = 1.9', i_); c = c[:j_] + 'ban_kinh = 3.2' + c[j_ + 14:]
i_ = c.index('id="mat_cay"'); j_ = c.index('ban_kinh = 1.9', i_); c = c[:j_] + 'ban_kinh = 4.6' + c[j_ + 14:]                 # cay cao: khoet rong hon de thay nguoi
N_.append(f'[node name="TanCay" type="Node" parent="." node_paths=PackedStringArray("muc_tieu")]{NL}script = ExtResource("s_tan"){NL}muc_tieu = NodePath("../NhanVat"){NL}vat_lieu = SubResource("mat_tan")')
# ---- ranh va cham ----
RANH = [(1.4, .7, -21.6, -2.6)]                                                  # (w, d, x, z) mep duong ray rac khac o duoi
RANH = [(7.0, 1.4, -18.6, 0.9), (7.0, 1.4, 18.6, 0.9)]                           # re cay sat rao: khong chui qua
N_.append('[node name="Ranh" type="StaticBody3D" parent="."]')
for i, (w, d, x_, z_) in enumerate(RANH): SR_.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:g}, 8, {d:g})'); N_.append(f'[node name="Ranh{i}" type="CollisionShape3D" parent="Ranh"]{NL}position = Vector3({x_:g}, 1.5, {z_:g}){NL}shape = SubResource("ranh_{i}")')
SR_.append(f'[sub_resource type="StandardMaterial3D" id="m_co"]{NL}albedo_texture = ExtResource("t_co"){NL}texture_filter = 0{NL}roughness = 1.0{NL}uv1_scale = Vector3(15, 12, 1)'); SR_.append(f'[sub_resource type="PlaneMesh" id="q_co"]{NL}material = SubResource("m_co"){NL}size = Vector2(240, 192)')
N_.append(f'[node name="CoNgoai" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, -0.08, 0){NL}cast_shadow = 0{NL}mesh = SubResource("q_co")')
def den(ten, x, y, z, e, r, mau='1, 0.78, 0.45'): N_.append(f'[node name="{ten}" type="OmniLight3D" parent="."]{NL}position = Vector3({x:.2f}, {y:.2f}, {z:.2f}){NL}light_color = Color({mau}, 1){NL}light_energy = {e}{NL}omni_range = {r}')
XA_ = '0.86, 1, 0.5'
den('DenCong', 0, 3.6, ZC + 2.6, 1.5, 6.0, XA_); den('DenLong', 0, 3.2, ZC - 1.6, .9, 5.0)
for i, (k, x, z, q_) in enumerate(NHA): a_ = math.radians(q_); den(f'DenNha{i}', x + math.sin(a_) * 1.5, 2.6, z + math.cos(a_) * 1.5, 1.5, 6.0)
for i, (x, z) in enumerate(((-5.4, 10.4), (5.4, 10.4), (-11.2, 19), (11.2, 19.4), (-12.9, -12.6), (12.9, -8.2), (0, -10.4))): den(f'DenCot{i}', x, 2.9, z + .5, 1.0, 4.6, XA_)
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_tia"]{NL}shader = ExtResource("sh_tia"){NL}shader_parameter/manh = 0.2'); SR_.append(f'[sub_resource type="QuadMesh" id="q_tia"]{NL}material = SubResource("m_tia"){NL}size = Vector2(3.4, 19)')
for i, (x_, z_, q_) in enumerate(((-19.5, 6.0, 30), (-14.0, 10.5, 28), (3.4, 9.0, 27), (21.0, 8.0, 31), (-7.0, -9.0, 28), (9.0, -13.0, 30), (-22.0, -15.0, 27), (-3.0, 20.0, 29))):
    N_.append(f'[node name="TiaNang{i}" type="MeshInstance3D" parent="."]{NL}position = Vector3({x_}, 6.2, {z_}){NL}rotation_degrees = Vector3(0, 0, {q_}){NL}cast_shadow = 0{NL}mesh = SubResource("q_tia")')
# ---- nguoi ----
DX, DP = 'huong_dung = "xuong"', 'huong_dung = "phai"'
NGUOI = [('LinhGacTrai', 'linh_gac', (-4.9, 7.0), f'rieng = 0.4\n{DX}\nnhip = 6.0'), ('LinhGacPhai', 'linh_gac', (4.9, 7.0), f'rieng = 0.3\n{DX}\nnhip = 6.0'),
         ('ThiSinhDau', 'thi_sinh_nam', (-2.9, 8.6), 'rieng = 0.0\nhuong_dung = "len"'), ('ThiSinhNu', 'thi_sinh_nu', (-2.6, 11.8), f'rieng = 0.5\n{DX}\nnhip = 8.0'), ('ThiSinhLo', 'thi_sinh_nam', (-3.2, 14.9), f'rieng = 0.35\n{DX}\nnhip = 8.0'), ('ThiSinhChu', 'thu_sinh', (-2.7, 18.2), 'rieng = 0.2\nhuong_dung = "len"'),
         ('BanGao', 'ba_gia', (-13.4, 17.4), f'rieng = 0.3\n{DX}'), ('BanRau', 'ban_nu', (13.8, 22.6), f'rieng = 0.4\n{DX}'), ('QuanTraMoc', 'ban_nu', (21.0, -19.0), f'rieng = 0.35\n{DX}'), ('XemCaoThi', 'ban_nam', (9.2, -18.6), 'rieng = 0.0\nhuong_dung = "len"'), ('GanhNuoc', 'phu_ganh', [(19.2, -11.2, 5, 'trai'), (9.0, -13.4, 0, ''), (8.6, -17.0, 0, ''), (15.4, -18.2, 4, 'phai'), (9.0, -15.0, 0, ''), (9.6, -11.6, 0, '')], 'toc = 1.1'),
         ('HaiThuoc', 'hai_thuoc', [(-30.5, -16.4, 3, 'trai'), (-8.0, -16.2, 0, ''), (-1.4, -20.6, 6, 'xuong'), (-1.2, -29.0, 3, 'len'), (-1.6, -18.0, 0, ''), (-9.4, -14.6, 5, 'rieng')], 'toc = 1.15'),
         ('ThiSinhMoi', 'thi_sinh_nam', [(31.6, 16.6, 2, 'phai'), (10.0, 17.2, 0, ''), (2.8, 11.0, 6, 'len'), (1.9, 4.0, 0, ''), (1.9, -4.0, 0, ''), (6.8, -16.6, 7, 'len'), (2.4, -6.0, 4, 'rieng'), (2.0, 4.4, 0, ''), (4.0, 13.0, 5, 'trai'), (11.0, 14.8, 0, '')], 'toc = 1.3'),
         ('BeCon', 'tre_con', [(-9.6, -7.6, 2, 'phai'), (-7.0, -18.0, 1, 'len'), (6.6, -8.4, 2, 'xuong'), (-2.0, -8.0, 0, '')], 'toc = 2.2\nco = 0.78'), ('KhachXa', 'tieu_thu', (6.8, 21.8), f'rieng = 0.25\n{DX}')]
def v3(ds): return 'PackedVector3Array(' + ', '.join(f'{x:g}, 0, {z:g}' for x, z in ds) + ')'
for ten, a_, cho, them in NGUOI:
    if not any(f'"n_{a_}"' in e for e in ER): ext('Texture2D', f'res://canh/nguoi/{a_}.png', f'n_{a_}'); ext('Texture2D', f'res://canh/nguoi/{a_}_khoi.png', f'k_{a_}')
    vt = (f'position = Vector3({cho[0]:g}, 0, {cho[1]:g}){NL}' if isinstance(cho, tuple) else f'duong = {v3([d[:2] for d in cho])}{NL}dung_tai = PackedFloat32Array({", ".join(str(d[2]) for d in cho)}){NL}nhin_tai = PackedStringArray({", ".join(chr(34) + d[3] + chr(34) for d in cho)}){NL}')
    N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_nguoi"){NL}{vt}anh = ExtResource("n_{a_}"){NL}khoi = ExtResource("k_{a_}"){NL}{them}')
# ---- cong (ba loi deu khoa toi khi map ke ben dung xong) ----
CONG = [('Dong', 33.6, 15.7, (1.4, 4.4), 'khoa = "Đường ra Ải Thanh Môn đang sửa, chưa đi được."', 'vao = Vector3(-3.6, 0, 0)\nhuong_vao = "trai"'), ('Tay', -33.6, -16.5, (1.4, 4.0), 'toi = "res://canh/moc/dai_tuyen_moc/dai_tuyen_moc.tscn"\ncong_den = "Dong"', 'vao = Vector3(3.6, 0, 0)\nhuong_vao = "phai"'),
        ('Bac', 0, -30.7, (6.0, 1.2), 'toi = "res://canh/moc/cho_thao_duoc/cho_thao_duoc.tscn"\ncong_den = "Nam"', 'vao = Vector3(0, 0, 3.6)\nhuong_vao = "xuong"')]
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, x_, z_, (w, d), kh, them in CONG:
    SR_.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 5, {d})'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_:.2f}, 0, {z_:.2f}){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{kh}{NL}{them}')
    N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 0.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); nd_ = c.index('[node '); c = c[:nd_] + (NL + NL).join(SR_) + NL + NL + c[nd_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
BM = [(8.6, 1.4, 8.2), (-8.6, 1.3, 8.0), (-15.6, 1.5, -10.4), (20.6, 1.3, 24.0), (9.4, 1.4, -24.8)]
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.17, 0.25, 0.15, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.62, 0.66, 0.42, 1)'), ('light_color = Color(1, 0.92, 0.78, 1)', 'light_color = Color(1, 0.88, 0.66, 1)'),
               ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 54.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 72.0'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.035'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\nanh_hoa = ExtResource("t_la")\ncay_roi = PackedStringArray("tan_", "cay_rung_0", "cay_xoe", "cay_xanh_0")\ncho_buom = PackedVector3Array(' + ', '.join(f'{v:g}' for b_ in BM for v in b_) + ')\n\n[node name="ChienDau"')): sua(a_, b_)
open(OUT + 'cong_chinh.tscn', 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat; hang van', len(HANG), 'noc cong', round(YN, 2), 'atlas', at.cur, 'tam giac', {k: len(m.v) // 3 for k, m in MH.items() if len(m.v) > 15000})
