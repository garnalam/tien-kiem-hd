"""Ban do Kim 06 - Vo Duong Kiem Tong, Van Kiem Tong (theo anh chot gen_ai/ban_do/kim/y_tuong/vo_duong_kiem_tong_chot.png,
   bo cuc user duyet 19/12: gen_ai/ban_do/kim/vo_duong/ban_phac_bo_cuc.png). Khuon mau: tools/kim_lang_mo.py, them cao: tools/kim_kim_dien.py.
   py tools/kim_vo_duong.py <thu-muc-project>
   San luyen kiem KHONG co quai. Bac: dai dien hai tang mai vang + hai canh tren them cao (di len duoc). Giua: tuong kiem, ba phi kiem luon quanh.
   Sau o tap thay day tro. Nam: cong hai tru, bac xuong thap 1.1 don vi, duong ve Pho Ren Kiem."""
import os, sys, math
import numpy as np
from PIL import ImageFilter, Image, ImageOps
from scipy import ndimage as nd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ban_do import U, DOC, bo_o, Atlas, M, rung, viet_canh, lat2, _qa, _da_giac, phong_m, xoay_m, cau_thang, dai_lap
from khoi_nha import dun_khoi, hop6, mai_khoi, nha_mo
from khoi_go import luoi, vach_nui

G = sys.argv[1]; KIM = G + '/gen_ai/ban_do/kim/'; AI = KIM + 'vo_duong/ai/'; CH_ = KIM + 'cho_tuyet/ai/'; PR = KIM + 'pho_ren_kiem/ai/'; KD = KIM + 'kim_dien/ai/'; LM = KIM + 'lang_tho_mo/ai/'; D2 = KIM + 'dai_tuyen_nguoi/ai2/'
OUT = G + '/canh/kim/vo_duong/'; os.makedirs(OUT, exist_ok=True)
RES = 'res://canh/kim/vo_duong/'; NL = '\n'
rng = np.random.default_rng(606)

XT = 28.4                                                                      # tuong dong / tay
THEM = (-XT, XT, -23.6, -9.6); BAC = (-4.4, 4.4, -9.6, -5.6); CAO = 2.0        # them cao + bac len
ZS, HA = 20.6, 1.1; BAC_N = (-3.7, 3.7, 21.2, 23.8)                            # mep nam san, duong ngoai thap hon san HA
TK = (0., 1.)                                                                  # tam tuong kiem
O_TAP = [(s * 15.6, z) for s in (-1, 1) for z in (-3.8, 3.5, 10.8)]; OW, OD = 9.4, 4.6
CHAU = [(-6.8, -7.8), (6.8, -7.8), (-21.4, -7.8), (21.4, -7.8), (-11.0, 17.2), (11.0, 17.2)]
GIA = [(-11.2, -7.9, 0), (-16.4, -7.9, 0), (11.2, -7.9, 0), (16.4, -7.9, 0), (-25.2, 12.8, 0), (25.2, 12.8, 0)]
GO_N = [(s * x, z) for s in (-1, 1) for x, z in ((23.9, -1.0), (26.0, .9), (23.7, 2.5))]
CO = [(-26.4, -7.6), (26.4, -7.6), (-26.6, 7.0), (26.6, 7.0), (-16.2, 22.6), (16.2, 22.6)]
W0, D0 = 104., 48.; ZD = -3.4                                                   # tam nen dat dat o z = ZD: z -27.4 .. 20.6
px = lambda x, z: (round((x + W0 / 2) / U), round((z - ZD + D0 / 2) / U))

def toi(im, k=(.92, .93, .96), xam=0.):
    a = np.array(im.convert('RGBA')).astype(float); a[..., :3] *= k
    if xam: L = a[..., :3] @ np.array([.3, .59, .11]); a[..., :3] = a[..., :3] * (1 - xam) + L[..., None] * xam
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))
def anh(k, d=AI): im = Image.open(d + k + '.png').convert('RGBA'); return im.crop(im.getbbox())
tho = lambda k, d=AI: Image.open(d + k + '.png').convert('RGBA')

# ---------------- mat dat ----------------
H_, W_ = round(D0 / U), round(W0 / U); yy, xx = np.mgrid[0:H_, 0:W_]; XX, ZZ = (xx + .5) * U - W0 / 2, (yy + .5) * U - D0 / 2 + ZD
def on(sig, chia=4, hw=None):
    h, w = hw or (H_, W_); n_ = nd.gaussian_filter(rng.standard_normal((h // chia + 1, w // chia + 1)), sig); n_ /= n_.std(); return np.kron(n_, np.ones((chia, chia)))[:h, :w]
TUYET = Image.open(G + '/canh/kim/lang_tho_mo/tuyet_ngoai.png').convert('RGBA'); TUYET.save(OUT + 'tuyet_ngoai.png')
BD = bo_o(G + '/gen_ai/ban_do/trung_chau/o_nen/duong'); D_NHO = BD[(1, 1, 1, 1)][0]
lum = lambda a: a[..., :3] @ np.array([.3, .59, .11])
NS_L = lum(np.array(tho('nen_san')).astype(float)); NS_L = NS_L / np.median(NS_L); NS_L = 1 + (NS_L - 1) * 1.35          # net khe da ro hon
MAU_SAN = np.array([172., 160., 172.])                                          # xam tim am nhu anh chot
def lat_so(a, h, w): return np.tile(a, (h // a.shape[0] + 1, w // a.shape[1] + 1))[:h, :w]
def san_da(h, w):
    vien = np.kron(rng.standard_normal((h // 43 + 2, w // 43 + 2)), np.ones((43, 43)))[:h, :w]                                # tung vien dam nhat khac nhau
    return (lat_so(NS_L, h, w) * (1 + .035 * on(9, hw=(h, w)) + .02 * on(2, hw=(h, w)) + .025 * vien))[..., None] * MAU_SAN
san = san_da(H_, W_); mul = np.ones((H_, W_))
def nhan(m_, x, y): h, w = m_.shape; mul[y:y + h, x:x + w] *= m_                  # nhan he so sang toi (px goc trai tren)
# duong chinh giua san: gach nho, vien da
gn = lum(np.array(D_NHO.convert('RGBA')).astype(float)); gn = 1 + (gn / np.median(gn) - 1) * .8; GN = gn
dg = (np.abs(XX) < 3.2) & (ZZ > 6.0); san[dg] = (lat_so(GN, H_, W_)[..., None] * MAU_SAN * np.array([.95, .95, .98]))[dg]
for x_ in (-3.5, 3.2): x0, _ = px(x_, 0); y0 = px(0, 6.0)[1]; san[y0:, x0:x0 + 7] = MAU_SAN * 1.13; mul[y0:, x0] *= .62; mul[y0:, x0 + 6] *= .62
# o tap: vien hoi van tu anh o_tap2 (lap canh, giu goc)
OT = lum(np.array(anh('o_tap2')).astype(float)); OT = np.clip(1 + (OT / np.median(OT) - 1) * 1.05, .35, 1.12); g_ = 18
def khung(cx, cz, w, d):
    x0, y0 = px(cx - w / 2, cz - d / 2); w, d = round(w / U), round(d / U); k = np.ones((d, w)) * 1.1
    tren = np.ones((g_, 148)); tren[:7] = OT[:7, 18:166]; t_ = lat_so(tren, g_, w - 2 * g_); k[:g_, g_:-g_] *= t_; k[-g_:, g_:-g_] *= t_[::-1]
    b_ = lat_so(tren, g_, d - 2 * g_).T; k[g_:-g_, :g_] *= b_; k[g_:-g_, -g_:] *= b_[:, ::-1]
    c_ = OT[:g_, :g_]; k[:g_, :g_] *= c_; k[:g_, -g_:] *= c_[:, ::-1]; k[-g_:, :g_] *= c_[::-1]; k[-g_:, -g_:] *= c_[::-1, ::-1]
    for i, v in ((8, .8), (22, .7), (23, .7), (24, 1.16), (27, .8)): k[i, i:w - i] *= v; k[d - 1 - i, i:w - i] *= v; k[i:d - i, i] *= v; k[i:d - i, w - 1 - i] *= v
    nhan(k, x0, y0)
for c_ in O_TAP: khung(*c_, OW, OD)
h_ = np.array(anh('hoa_van')).astype(float); l_ = lum(h_); l_ = np.where(h_[..., 3] > 127, 1 + (l_ / np.median(l_[h_[..., 3] > 127]) - 1) * 1.5, 1.); x0, y0 = px(0, 9.6); nhan(np.clip(l_, .5, 1.2), x0 - l_.shape[1] // 2, y0 - l_.shape[0] // 2)
san = san * mul[..., None]
# bong chan tuong, them, be (am chan)
def hinh_hop(ds):
    m_ = np.zeros((H_, W_), bool)
    for a, b, c_, e in ds: x0, y0 = px(a, c_); x1, y1 = px(b, e); m_[max(0, y0):max(0, y1), max(0, x0):max(0, x1)] = True
    return m_
VAT_C = hinh_hop([(-60, 60, -60, THEM[3]), (-60, -XT, -60, 60), (XT, 60, -60, 60), (-60, -7.4, ZS - .7, 60), (7.4, 60, ZS - .7, 60)] + [(x - 2.6, x + 2.6, z - .4, z + .3) for x, z, _ in GIA] + [(x - .6, x + .6, z - .5, z + .5) for x, z in CHAU + CO + GO_N]) | (np.hypot(XX - TK[0], ZZ - TK[1]) < 4.5)
xa = nd.distance_transform_edt(~VAT_C) * U
san *= (1 - .28 * np.exp(-xa / .45))[..., None]
# tuyet dong: sat tuong, goc san, quanh be; tranh duong chinh va long o tap
tranh = np.zeros((H_, W_))
for cx, cz in O_TAP: tranh = np.maximum(tranh, np.clip(1.4 - np.maximum(np.abs(XX - cx) - OW / 2 + .7, np.abs(ZZ - cz) - OD / 2 + .7) * 1.4, 0, 1.6))
tranh = np.maximum(tranh, np.clip(1.5 - (np.abs(XX) - 3.6) * .9, 0, 1.6) * (ZZ > 4)); tranh = np.maximum(tranh, np.clip(1.5 - (np.abs(XX) - 5) * .9, 0, 1.5) * (ZZ < -2))
muc = on(8) * .42 + on(2.6) * .24 + on(.8) * .07 + 1.25 * np.exp(-xa / .8) - tranh - .98
BONG_T, T_ = np.array([226., 229., 243.]), np.array(lat2(TUYET, W_, H_)).astype(float)[..., :3]
tu_ = (np.abs(XX) < XT) & (ZZ > THEM[3] - 1); s1 = (muc > 0) & tu_
mep = s1 & ~(np.roll(muc, 2, 0) > 0); duoi = s1 & ~(np.roll(muc, -2, 0) > 0)
a = san.copy(); bong = nd.shift(s1.astype(float), (3, 2), order=0) > 0; a[bong & ~s1] *= .84
bui = tu_ & ~s1 & (muc > -.16) & (on(.5, 2) > .4); a[bui] = a[bui] * .5 + BONG_T * .5                                    # rac tuyet quanh mep
a[s1] = T_[s1] * .55 + BONG_T * .45; a[mep] = np.array([246, 247, 253]); a[duoi] = np.array([188, 190, 220])
ng = np.abs(XX) >= XT; a[ng] = T_[ng]
vach_ = .8 + .2 * np.clip(on(2), -1, 1)
for cx, cz, r_, k in [(x, z + .5, 2.6, .62) for x, z in CHAU] + [(0, -4.6, 5.0, .34), (0, 18.0, 3.4, .2), (-3.1, 3.6, 1.6, .35), (3.1, 3.6, 1.6, .35)]:
    a += (np.exp(-(((XX - cx) / r_) ** 2 + ((ZZ - cz) / r_) ** 2)) * k * vach_)[..., None] * np.array([92, 46, 4])
Image.fromarray(a.clip(0, 255).astype(np.uint8)).save(OUT + 'nen.png')

# ---------------- chat lieu ----------------
at = Atlas(4096); MH = {}; TT = lat2(TUYET, 64, 64)
DG_ = tho('dam_go', LM).crop((12, 10, 234, 19)); GO_X = toi(DG_, (.86, .78, .66)); GO_S = toi(DG_.rotate(90, expand=True), (.8, .7, .6)); GO_T = toi(DG_, (.42, .32, .32)); DAU = toi(DG_.crop((20, 0, 30, 9)), (1.05, 1.0, .9))
_v = np.random.default_rng(1).integers(-8, 8, (8, 48)); VANG = Image.fromarray(np.dstack([np.clip(v + _v - np.arange(8)[:, None] * 6, 0, 255) for v in (228, 176, 78)] + [np.full((8, 48), 255)]).astype(np.uint8))
VT = anh('vach_them', KD); GD = toi(VT.crop((3, 22, 185, 55)), (.86, .80, .87)); GD2 = Image.new('RGBA', (GD.width, 66)); GD2.paste(GD, (0, 0)); GD2.paste(GD, (0, 33)); DA_T = toi(VT.crop((6, 25, 30, 33)), (.92, .87, .93)); DA_D = toi(GD, (.72, .7, .76))
TG_T = toi(tho('tuong_thanh', D2).crop((74, 44, 310, 72)), (1.28, 1.1, 1.1), .25); TG2 = Image.new('RGBA', (236, 84)); [TG2.paste(TG_T, (0, i * 28)) for i in range(3)]
LC = toi(anh('lan_can'), (1.1, 1.04, 1.1)); CUA = toi(anh('cua_so'), (1.1, .93, .78)); CO_X = anh('co_xanh', CH_); CD = tho('cot_den_go', LM); DEN_G = CD.crop((39, 24, 56, 64)); DEN_G = DEN_G.crop(DEN_G.getbbox()); LG = toi(anh('ngoi', KD), (.97, .9, .82)); LD = anh('long_dien')
def da_mat(w, d, tuyet=.0):                                                     # anh mat da (px) co lat + chut tuyet
    b = san_da(d, w) * 1.04
    if tuyet:
        q = on(6, hw=(d, w)) * .45 + on(2, hw=(d, w)) * .25 - 1 + tuyet * 2.2 * np.exp(-np.arange(d) / (d * .16))[:, None]; s_ = q > 0; b[s_] = np.array([232, 234, 246]); b[s_ & ~(np.roll(q, -2, 0) > 0)] = np.array([190, 192, 220])
    return Image.fromarray(np.dstack([b.clip(0, 255), np.full((d, w), 255.)]).astype(np.uint8))
DA_M = da_mat(240, 128)

def tuyet_phu(m, x0, x1, z0, z1, y, day=.16):
    """goi tuyet mem nam tren mat phang"""
    n = max(3, round((x1 - x0) / .35) + 1); xs = np.linspace(x0, x1, n); on_ = nd.gaussian_filter(rng.standard_normal(n), .8); on_ = on_ / (np.abs(on_).max() + 1e-6) * .3
    P = np.zeros((4, n, 3)); ce = np.where((np.arange(n) == 0) | (np.arange(n) == n - 1), .35, 1.)
    for r, (zz, k) in enumerate(((z0 + .05, -.25), (z0 - .04, .8), (z1 + .04, .8), (z1 - .05, -.25))): P[r, :, 0] = xs; P[r, :, 1] = y + day * k * (1 + on_) * (ce if k > 0 else 1); P[r, :, 2] = zz
    luoi(m, P, TT, np.stack(np.meshgrid(np.clip((xs - x0) / U % 62, 1, 62), (1, 8, 20, 28)), -1))
    for x_, s in ((x0, -1), (x1, 1)):
        f, b = (z0, z1) if s > 0 else (z1, z0); _qa(m, TT.crop((0, 0, 8, 4)), (x_, y - .03, f), (x_, y - .03, b), (x_, y + day * .35, b), (x_, y + day * .35, f), (s, 0, 0))
def co_vai(m, x, yt, z, k, g=.42, hai=True, n_=6):
    """la co xanh treo tu yt xuong, cat dai de bay (mau dinh g tang dan xuong duoi)"""
    i0 = len(m.v); W, H = CO_X.size; w_ = W * U * k / 2; hh = H * U * DOC * k
    for i in range(n_):
        r0, r1 = H * i // n_, H * (i + 1) // n_; b = CO_X.crop((0, r0, W, r1)); ax, ay = at.patch(b); ya, yb = yt - r1 * U * DOC * k, yt - r0 * U * DOC * k
        for sd in (1, -1) if hai else (1,):
            zz = z + .05 * sd; q = [(x - w_, ya, zz), (x + w_, ya, zz), (x + w_, yb, zz), (x - w_, yb, zz)]; uv = (ax + .02, ay + .02, ax + W - .02, ay + b.height - .02)
            if sd < 0: q = [q[1], q[0], q[3], q[2]]; uv = (uv[2], uv[1], uv[0], uv[3])
            m.quad(*q, uv, (0, 0, sd))
    c_ = list(getattr(m, 'c', None) or []); m.c = c_ + [(0, 0)] * (i0 - len(c_)) + [(0, g * max(0, min(1, (yt - p_[1]) / hh))) for p_ in m.v[i0:]]
def den_treo(m, x, y, z, tl=.9): dun_khoi(m, DEN_G, .34, x, y - DEN_G.height * U * DOC * tl, z + .17, tl, sau=True)

# ---------------- mai: keo dai bang cach chen them dai ngoi giua ----------------
MTU = anh('mai_tuyet')
def keo(im, n):
    g = im.width // 2; o = Image.new('RGBA', (im.width + n, im.height)); o.paste(im.crop((0, 0, g, im.height)), (0, 0)); o.paste(im.crop((g, 0, im.width, im.height)), (g + n, 0))
    o.paste(ImageOps.mirror(im.crop((g - n // 2, 0, g, im.height))), (g, 0)); o.paste(ImageOps.mirror(im.crop((g, 0, g + n - n // 2, im.height))), (g + n // 2, 0)); return o
VIEN_T = [(13, 75), (24, 71), (36, 63), (45, 51), (52, 30), (60, 9), (66, 12)]; NG_T = MTU.crop((78, 39, 218, 47))   # dai giua mai: soc ngoi vang xen tuyet, lop hai hong + mat sau
def mai(m, im, tl, ye, zc, hz): return mai_khoi(m, im, 14, 66, VIEN_T, ye, zc, hz, NG_T, GO_X, tl=tl)

# ---------------- dai dien hai tang ----------------
WD, DD, HD = 19.6, 6.0, 5.1; m = M(at)
nha_mo(m, WD, DD, HD, GO_S, GD2, DA_T, DA_M, None, lung=0, hien=.9, san=.3, mo=6.8, XA=GO_X)
for s in (-1, 1):
    a0, b0 = sorted((s * 3.55, s * (WD / 2 - .3))); hop6(m, a0, b0, .3, HD - .42, -.12, -.5, GD2, DA_T)                                   # tuong da hai ben
    for x_ in (5.0, 8.0): dun_khoi(m, CUA, .16, s * x_, .86, .0, .96); hop6(m, s * x_ - 1.2, s * x_ + 1.2, .72, .88, .2, -.12, DA_T); hop6(m, s * x_ - 1.14, s * x_ + 1.14, 4.3, 4.44, .1, -.12, GO_X)
    for x_ in (3.5, 6.5, 9.5): hop6(m, s * x_ - .42, s * x_ + .42, 0, .9, .34, -.5, DA_T); hop6(m, s * x_ - .3, s * x_ + .3, .9, HD - .1, .22, -.4, GO_S if x_ < 4 else GD2, DA_T)
    den_treo(m, s * 3.5, HD - .6, .55, 1.0); den_treo(m, s * 9.5, HD - .6, .55, .9)
    i0 = len(m.v); dun_khoi(m, CUA, .12, CUA.width * U * 1.12 / 2, .3, .06, 1.12, sau=True); xoay_m(m, 66 if s < 0 else 114, s * 3.25, -.45, i0)  # canh cua mo vao trong
    hop6(m, s * 3.5 - .1, s * 3.5 + .1, .3, HD - .3, -.4, -3.4, GO_T)
ZL = -3.4; hop6(m, -3.5, 3.5, .3, HD - .3, ZL, ZL - .2, GO_T)                                                                           # vach trong + ban tho kiem
for x_ in (-3.1, -1.65, 0, 1.65, 3.1): hop6(m, x_ - .09, x_ + .09, .3, HD - .3, ZL + .07, ZL - .02, GO_X)
dun_khoi(m, LD.crop((22, 5, 64, 68)), .5, 0, .3, ZL + 1.5, 1.2); [dun_khoi(m, LD.crop(b_), .06, x_, 1.5, ZL + .3, 1.0) for b_, x_ in (((0, 0, 13, 50), -1.9), ((73, 0, 86, 50), 1.9))]
hop6(m, -WD / 2 - .1, WD / 2 + .1, HD - .42, HD + .1, .12, -.5, GO_X); hop6(m, -WD / 2, WD / 2, HD + .1, HD + .3, .3, -DD, GO_T)          # xa + dau
for x_ in np.arange(-WD / 2 + .45, WD / 2, .98): hop6(m, x_ - .16, x_ + .16, HD - .06, HD + .24, .46, .1, DAU)
YE = HD + .42; YN = mai(m, keo(MTU, 100), 1.42, YE, -DD / 2, DD / 2 + 1.0)
W2, D2_ = 13.2, 3.4; Z2 = -DD / 2 + D2_ / 2 - .1; Y2 = YN + 1.2
hop6(m, -W2 / 2, W2 / 2, YE + .2, Y2, Z2, Z2 - D2_, GO_T)                                                                              # tang tren: dai cua so sang + xa
for x_ in np.linspace(-5.4, 5.4, 7): dun_khoi(m, CUA.crop((5, 8, 47, 30)), .05, x_, Y2 - 1.12, Z2 + .05, .88)
for x_ in np.linspace(-6.3, 6.3, 8): hop6(m, x_ - .15, x_ + .15, YE + .3, Y2, Z2 + .14, Z2, GO_S)
hop6(m, -W2 / 2 - .2, W2 / 2 + .2, Y2 - .26, Y2 + .06, Z2 + .2, Z2 - D2_ - .1, GO_X)
YN2 = mai(m, MTU, 1.3, Y2 + .2, Z2 - D2_ / 2, D2_ / 2 + 1.05); MH['dien'] = m
m = M(at); hop6(m, -.75, .75, HD - .22, HD - .06, .62, .48, GO_X); co_vai(m, 0, HD - .12, .6, .42, .3)                                           # co giua cua dien, hai co tru
for s in (-1, 1): hop6(m, s * 6.5 - .85, s * 6.5 + .85, HD - .5, HD - .38, .44, .22, GO_X); co_vai(m, s * 6.5, HD - .45, .42, .66, .3)
MH['co_dien'] = m
# ---------------- canh dien ----------------
WC, DC, HC = 12.4, 4.6, 3.9; m = M(at)
hop6(m, -WC / 2 - .4, WC / 2 + .4, 0, .3, .6, -DC - .2, DA_T, DA_M); hop6(m, -WC / 2, WC / 2, .3, HC, -.1, -DC, GD2, DA_T)
for x_ in (-4.05, 0, 4.05): dun_khoi(m, CUA, .16, x_, .62, .02, .86); hop6(m, x_ - 1.1, x_ + 1.1, .5, .64, .18, -.1, DA_T); hop6(m, x_ - 1.0, x_ + 1.0, 3.6, 3.74, .1, -.1, GO_X)
for x_ in (-6.05, -2.03, 2.03, 6.05): hop6(m, x_ - .34, x_ + .34, .3, .8, .26, -.3, DA_T); hop6(m, x_ - .22, x_ + .22, .8, HC, .16, -.3, GO_S)
hop6(m, -WC / 2 - .1, WC / 2 + .1, HC - .3, HC + .08, .12, -.4, GO_X); hop6(m, -WC / 2, WC / 2, HC + .08, HC + .22, .24, -DC, GO_T)
for x_ in np.arange(-WC / 2 + .4, WC / 2, .97): hop6(m, x_ - .13, x_ + .13, HC - .04, HC + .18, .36, .08, DAU)
YNC = mai(m, MTU, 1.18, HC + .34, -DC / 2, DC / 2 + .85); [den_treo(m, x_, HC - .3, .5, .85) for x_ in (-2.03, 2.03)]; MH['canh'] = m

# ---------------- them cao + bac ----------------
VACH = GD2.crop((0, 0, GD2.width, round(CAO / (U * DOC)))); x0, x1, z0, z1 = THEM; m = M(at)
for a_, b_ in ((x0, BAC[0]), (BAC[1], x1)): dai_lap(m, VACH, a_, b_, 0, z1); hop6(m, a_, b_, CAO - .16, CAO - .005, z1 + .16, z1 - .3, DA_T); hop6(m, a_, b_, 0, .22, z1 + .14, z1, DA_D, DA_T)
t_ = da_mat(round((x1 - x0) / U), round((z1 - z0) / U), .5); ax, ay = at.patch(t_); m.quad((x0, CAO, z1), (x1, CAO, z1), (x1, CAO, z0), (x0, CAO, z0), (ax + .02, ay + .02, ax + t_.width - .02, ay + t_.height - .02), (0, 1, 0))
i0 = len(m.v); cau_thang(m, BAC[1] - BAC[0], CAO, BAC[3] - BAC[2], toi(DA_M, (1.1, 1.1, 1.1)), toi(DA_M, (.68, .67, .74)), GD2, DA_T, w_ma=.6, h_ma=.45, h_bac=.2); xoay_m(m, 0, 0, BAC[3], i0)
for s in (-1, 1): x_ = s * (BAC[1] + .3); hop6(m, x_ - .48, x_ + .48, 0, 1.25, BAC[3] + .5, BAC[3] - .46, GD2, DA_T); tuyet_phu(m, x_ - .5, x_ + .5, BAC[3] + .52, BAC[3] - .48, 1.25, .26)
MH['them'] = m
NL_C = 4; TLC = (x1 - BAC[1] - .7) / NL_C / (LC.width * U); m = M(at); dun_khoi(m, LC, .3, tl=TLC, sau=True); MH['lan_can'] = m

# ---------------- tuong kiem ----------------
KS = anh('tuong_kiem2'); k_ = Image.new('RGBA', (64, 219 - 46)); k_.paste(KS.crop((0, 0, 64, 40)), (0, 0)); k_.paste(KS.crop((0, 86, 64, 219)), (0, 40)); KS = k_   # can ngan bot cho chac
TLK = 1.42; m = M(at); YB = 1.0
def bat_giac(m, R, y0, y1, tren):
    q = [(R * math.cos(math.radians(22.5 + 45 * i)), R * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)]; h = (y1 - y0) * .839 / U
    for (xa_, za_), (xb_, zb_) in zip(q, q[1:] + q[:1]): _qa(m, lat2(GD2, math.hypot(xa_ - xb_, za_ - zb_) / U, h), (xb_, y0, zb_), (xa_, y0, za_), (xa_, y1, za_), (xb_, y1, zb_), (xa_ + xb_, 0, za_ + zb_))
    _da_giac(m, tren, (0, 0), R, y1)
bat_giac(m, 4.5, 0, .42, da_mat(240, 240)); bat_giac(m, 3.7, .42, YB, da_mat(200, 200)); DTU = anh('da_tuyet', PR)
for im_, x_, z_, tl, q in ((DTU, -.1, -1.2, .74, 0), (DTU, -1.35, .1, .46, 30), (DTU, 1.45, .2, .48, -26), (ImageOps.mirror(DTU), .05, 1.25, .42, 0)):
    i0 = len(m.v); phong_m(m, im_, 22, 3); m.v[i0:] = [np.asarray(p_) * tl for p_ in m.v[i0:]]; xoay_m(m, q, x_, z_, i0); m.v[i0:] = [np.asarray(p_) + np.array((0, YB - .05, 0)) for p_ in m.v[i0:]]
HKS = KS.height * U * DOC * TLK; YK = .35; dun_khoi(m, KS, .15, 0, YK, .5, TLK, sau=True); YG = YK + HKS * (1 - 66 / KS.height)                       # YG: cao do dau quai
MH['tuong_kiem'] = m
m = M(at); [co_vai(m, s * 1.62, YG + .1, .42, .62, .5) for s in (-1, 1)]; MH['co_kiem'] = m
# phi kiem: ba thanh ve cheo trong khung vuong; xoay ve nam ngang, mui ve -x. Bang mau rieng cho mep muot (canh/phi_kiem.gdshader)
PKI = [anh(f'pk2_{k}') for k in ('lam', 'do', 'tim')]; at_pk = Atlas(512); at_qg = Atlas(512)
def nam_ngang(m, goc, tam):
    c_, s_ = math.cos(goc), math.sin(goc); q = lambda x_, y_: (x_ * c_ - y_ * s_, x_ * s_ + y_ * c_)
    m.v = [np.array((*q(p_[0] - tam[0], p_[1] / DOC - tam[1]), p_[2])) for p_ in m.v]; m.n = [(*q(n_[0], n_[1]), n_[2]) for n_ in m.n]
for i, im_ in enumerate(PKI):
    W_, H_ = im_.size; al = np.array(im_)[..., 3] >= 128; yy, xx = np.nonzero(al); X_ = (xx + .5 - W_ / 2) * U; Y_ = (H_ - yy - .5) * U
    w_, vt_ = np.linalg.eigh(np.cov(X_, Y_)); tr = vt_[:, 1] * (1 if vt_[0, 1] > 0 else -1); goc = math.pi - math.atan2(tr[1], tr[0]); tam = (X_.mean(), Y_.mean())
    pr = X_ * tr[0] + Y_ * tr[1]; g_ = (pr.max() + pr.min()) / 2 - (tam[0] * tr[0] + tam[1] * tr[1]); tam = (tam[0] + tr[0] * g_, tam[1] + tr[1] * g_)   # tam = giua chieu dai
    m = M(at_pk); dun_khoi(m, im_, .16, 0, 0, .08, 1.0, sau=True); nam_ngang(m, goc, tam); m.save(OUT + f'phi_kiem_{i}.obj')
    V_ = 20; k_ = Image.new('L', (W_ + 2 * V_, H_ + 2 * V_)); k_.paste(Image.fromarray((al * 255).astype(np.uint8)), (V_, V_)); f_ = lambda r_: np.array(k_.filter(ImageFilter.GaussianBlur(r_)), float) / 255
    qr = np.clip(f_(3) * .55 + f_(7) * 1.1, 0, 1); qg = np.clip(f_(1.2), 0, 1); im2 = Image.fromarray(np.dstack([qr * 255, qg * 255, qg * 0, qr * 0 + 255]).astype(np.uint8), 'RGBA')
    m = M(at_qg); ax, ay = at_qg.patch(im2); w2, h2 = im2.size; x2 = w2 / 2 * U; y0_, y1_ = -V_ * U * DOC, (H_ + V_) * U * DOC
    m.quad((-x2, y0_, 0), (x2, y0_, 0), (x2, y1_, 0), (-x2, y1_, 0), (ax + .5, ay + .5, ax + w2 - .5, ay + h2 - .5), (0, 0, 1)); nam_ngang(m, goc, tam); m.save(OUT + f'phi_kiem_quang_{i}.obj')
at_pk.im.save(OUT + 'phi_kiem.png'); at_qg.im.save(OUT + 'phi_kiem_quang.png')

# ---------------- cong nam: hai tru mai vang ----------------
MT_ = anh('mai_tru').crop((4, 0, 99, 33)); m = M(at); WT, DT, HT = 3.5, 2.9, 4.3
hop6(m, -WT / 2 - .2, WT / 2 + .2, 0, .7, DT / 2 + .2, -DT / 2 - .2, GD2, DA_T); hop6(m, -WT / 2, WT / 2, .7, HT - .5, DT / 2, -DT / 2, GD2)
for x_ in (-WT / 2, WT / 2): [hop6(m, x_ - .2, x_ + .2, .7, HT - .5, z_ + .2, z_ - .2, DA_T) for z_ in (-DT / 2, DT / 2)]
hop6(m, -WT / 2 - .25, WT / 2 + .25, HT - .5, HT - .2, DT / 2 + .25, -DT / 2 - .25, GO_X); hop6(m, -WT / 2 - .1, WT / 2 + .1, HT - .2, HT + .1, DT / 2 + .1, -DT / 2 - .1, GO_T)
for x_ in np.linspace(-1.5, 1.5, 5): hop6(m, x_ - .13, x_ + .13, HT - .24, HT + .02, DT / 2 + .42, DT / 2, DAU)
YNT = mai_khoi(m, MT_, 7, 29, [(7, 20), (14, 18), (18, 10), (21, 3), (29, 5)], HT + .2, 0, 1.35, LG, GO_X, tl=1.22); MH['tru_cong'] = m
m = M(at); hop6(m, -1.0, 1.0, HT - .72, HT - .58, DT / 2 + .34, DT / 2 + .2, GO_X); co_vai(m, 0, HT - .62, DT / 2 + .34, .72, .32, hai=False); MH['co_cong'] = m
m = M(at); cau_thang(m, BAC_N[1] - BAC_N[0], HA, BAC_N[3] - BAC_N[2], toi(DA_M, (1.06, 1.06, 1.06)), toi(DA_M, (.66, .65, .72)), GD2, DA_T, w_ma=.5, h_ma=.3, h_bac=.22); MH['bac_nam'] = m
m = M(at); _qa(m, DA_M.crop((0, 0, round(7.6 / U), round(.62 / U))), (-3.8, 0, 21.2), (3.8, 0, 21.2), (3.8, 0, ZS - .02), (-3.8, 0, ZS - .02), (0, 1, 0)); MH['tran'] = m     # mat noi san voi dau bac

# ---------------- tuong bao ----------------
def tuong(k, L, h, y0=0., tru=7.2, dw=.9):
    m = M(at); hop6(m, -L / 2, L / 2, y0, h, dw / 2, -dw / 2, TG2); hop6(m, -L / 2, L / 2, h, h + .2, dw / 2 + .12, -dw / 2 - .12, DA_T); tuyet_phu(m, -L / 2, L / 2, dw / 2 + .14, -dw / 2 - .14, h + .2, .34)
    n_ = max(1, round(L / tru))
    for i in range(n_ + 1):
        xp = -L / 2 + .5 + (L - 1.) * i / n_; hop6(m, xp - .62, xp + .62, y0, h + .55, dw / 2 + .22, -dw / 2 - .22, GD2); hop6(m, xp - .74, xp + .74, h + .55, h + .75, dw / 2 + .34, -dw / 2 - .34, DA_T); tuyet_phu(m, xp - .76, xp + .76, dw / 2 + .36, -dw / 2 - .36, h + .75, .36)
    MH[k] = m
tuong('t_bac', THEM[3] - THEM[2] + .6, CAO + 1.9); tuong('t_nam', ZS - THEM[3], 2.5); tuong('t_cong', XT - 7.2, 1.15, -HA, 6.8); tuong('t_xa', 24., 1.15, -HA, 8.)
# ---------------- nui, mat dat thap phia nam ----------------
VM = toi(tho('vach_da', LM), (1.06, .98, 1.04), .12); V1 = [(-56, -14), (-46, -19), (-37, -22.4), (-30, -24.2), (-14, -24.6), (0, -24.8), (14, -24.6), (30, -24.2), (37, -22.4), (46, -19), (56, -14)]
m = M(at); HV1 = vach_nui(m, V1, VM, TUYET, tl=.95, loi=2.2, nhap=1.8, rng=np.random.default_rng(41)); MH['vach_1'] = m
m = M(at); vach_nui(m, [(-58, -27), (-38, -31), (-18, -32.4), (0, -33), (18, -32.2), (38, -31.4), (58, -27)], toi(VM, (1.0, .96, 1.06)), TUYET, y0=8.6, tl=1.05, loi=2.8, nhap=3.0, rng=np.random.default_rng(44)); MH['vach_2'] = m
Wt, Dt = 104., 22.; h2, w2 = round(Dt / U), round(Wt / U); X2, Z2_ = np.meshgrid((np.arange(w2) + .5) * U - Wt / 2, (np.arange(h2) + .5) * U + ZS)
b = np.array(lat2(TUYET, w2, h2)).astype(float)[..., :3]; q = np.abs(X2) + on(3, hw=(h2, w2)) * .16 + on(8, hw=(h2, w2)) * .22; dd_ = q < 3.0; g2 = lat_so(GN, h2, w2)[..., None] * MAU_SAN * np.array([.9, .89, .95])
b[dd_] = g2[dd_]; mp = dd_ & (q > 2.82); b[mp] *= .74; bt = dd_ & (on(5, hw=(h2, w2)) * .5 + on(1.5, hw=(h2, w2)) * .3 > .72 + (3 - q) * .12); b[bt] = np.array([226, 229, 243]); kt = ~dd_ & (q < 3.3); b[kt] = np.array([200, 203, 226])
Image.fromarray(b.clip(0, 255).astype(np.uint8)).save(OUT + 'nen_nam.png')
m = M(at); [_qa(m, lat2(TUYET, 24 / U, 3 / U), (s * 40 - 12, -HA - .02, 23.4), (s * 40 + 12, -HA - .02, 23.4), (s * 40 + 12, .02, ZS - .1), (s * 40 - 12, .02, ZS - .1), (0, 1, .3)) for s in (-1, 1)]; MH['bo_tuyet'] = m

# ---------------- do lat vat ----------------
def khoi(k, im, R, st, tl=1., la=0.):
    m = M(at); phong_m(m, im, R, st); m.v = [np.asarray(p_) * tl for p_ in m.v]
    if la: rung(m, la=la, y0=1.0 * tl, y1=im.height * U * DOC * tl)
    MH[k] = m
m = M(at); dun_khoi(m, anh('gia_kiem'), .34, tl=1.06, sau=True); MH['gia_kiem'] = m
khoi('nguoi_go', anh('nguoi_go'), 9, 2, .7)
m = M(at); hop6(m, -.78, .78, 0, .2, .74, -.74, DA_T); hop6(m, -.6, .6, .2, .78, .56, -.56, GD2); hop6(m, -.72, .72, .78, .92, .68, -.68, DA_T); i0 = len(m.v); phong_m(m, anh('chau_lua', CH_), 7, 2); m.v[i0:] = [np.asarray(p_) * .86 + np.array((0, .9, 0)) for p_ in m.v[i0:]]; MH['chau_lua'] = m; CLY = .92 + 1.36
m = M(at); HP = 7.0; hop6(m, -.75, .75, 0, .22, .75, -.75, DA_T); hop6(m, -.56, .56, .22, .95, .56, -.56, GD2); hop6(m, -.68, .68, .95, 1.1, .68, -.68, DA_T); tuyet_phu(m, -.66, .66, .66, -.66, 1.1, .16)
hop6(m, -.14, .14, 1.1, HP, .14, -.14, GO_S); hop6(m, -1.35, 1.35, HP - .62, HP - .44, .34, .16, GO_X); hop6(m, -.2, .2, HP, HP + .24, .2, -.2, VANG); [hop6(m, s * 1.35 - .1, s * 1.35 + .1, HP - .7, HP - .36, .36, .14, VANG) for s in (-1, 1)]; tuyet_phu(m, -1.3, 1.3, .36, .14, HP - .44, .1)
co_vai(m, 0, HP - .52, .3, .96, .55); MH['co'] = m
m = M(at); WB, DB = 5.0, 3.4; hop6(m, -WB / 2, WB / 2, 0, .95, DB / 2, -DB / 2, GD2); hop6(m, -WB / 2 - .12, WB / 2 + .12, .95, 1.15, DB / 2 + .12, -DB / 2 - .12, DA_T); tuyet_phu(m, -WB / 2 + .2, WB / 2 - .2, DB / 2 - .16, -DB / 2 + .16, 1.1, .36); MH['bon'] = m
T3 = anh('tung3', PR); khoi('tung', T3, 22, 4, 1., .4); khoi('tung_nho', T3, 18, 4, .66, .4); khoi('tung_to', T3, 24, 4, 1.3, .4); khoi('tung_bon', T3, 22, 4, .86, .4)
khoi('thong_to', anh('thong_to', KD), 24, 4, 1., .45); khoi('cum_thong', anh('cum_thong', KD), 24, 4, 1., .45); khoi('da_tuyet', DTU, 14, 3); khoi('da_nho', DTU, 10, 3, .6); khoi('bui_tuyet', anh('bui_tuyet', LM), 8, 2, .95); khoi('den_vang', anh('den_vang', KD), 7, 2, .62)
khoi('su_tu', toi(anh('su_tu', KD), (1.12, 1.05, 1.1)), 12, 2, 1.0)

# ---------------- dat vat ----------------
P = []
def add(k, x, z, y=0., q=0.): P.append((k, x, y, z, q))
for k in ('them', 'vach_1', 'vach_2', 'bo_tuyet', 'tran'): add(k, 0, 0)
ZDN, ZCN, XC = -14.2, -15.8, 18.4; add('dien', 0, ZDN, CAO); add('co_dien', 0, ZDN, CAO)
for s in (-1, 1):
    add('canh', s * XC, ZCN, CAO); add('bon', s * 23.6, -12.0, CAO); add('tung_bon', s * 23.6, -12.1, CAO + 1.0)
    for i in range(NL_C): add('lan_can', s * (BAC[1] + .7 + (i + .5) * LC.width * U * TLC), THEM[3] + .06, CAO)
    add('t_bac', s * (XT + .45), (THEM[2] + THEM[3]) / 2, 0, 90); add('t_nam', s * (XT + .45), (THEM[3] + ZS) / 2, 0, 90)
    add('tru_cong', s * 5.75, 20.9, -HA); add('co_cong', s * 5.75, 20.9, -HA); add('t_cong', s * (7.3 + XT + .6) / 2, 20.9); add('t_xa', s * (XT + .9 + 12), 20.9)
    add('den_vang', s * 3.1, TK[1] + 2.6, .42); add('su_tu', s * 6.3, -11.0, CAO)
add('bac_nam', 0, BAC_N[3], -HA); add('tuong_kiem', *TK); add('co_kiem', *TK)
for x_, z_, q_ in GIA: add('gia_kiem', x_, z_, 0, q_)
for x_, z_ in GO_N: add('nguoi_go', x_, z_)
for x_, z_ in CHAU: add('chau_lua', x_, z_)
for x_, z_ in CO: add('co', x_, z_, -HA if z_ > ZS else 0)
# tung, da ngoai tuong
for s in (-1, 1):
    for i, z_ in enumerate(np.arange(-17, 20.5, 4.2)):
        add(('tung', 'cum_thong', 'tung_to', 'tung')[(i + (s > 0)) % 4], s * (34.4 + rng.uniform(-.4, .7)), z_); add(('thong_to', 'tung')[i % 2], s * (39.4 + rng.uniform(-.8, .8)), z_ + 1.8); add('cum_thong', s * (44.5 + rng.uniform(-1, 1)), z_)
    for x_, z_, k_ in ((31.2, -19.6, 'da_tuyet'), (30.9, 1.0, 'da_nho'), (31.0, 14.6, 'bui_tuyet'), (30.8, -6.4, 'bui_tuyet'), (31.2, 18.4, 'da_nho')): add(k_, s * x_, z_)
    for x_, z_, k_ in ((10.6, 30.4, 'tung_nho'), (14.8, 31.2, 'tung_nho'), (20.2, 30.2, 'tung_nho'), (25.2, 31.0, 'tung_nho'), (33.4, 28.0, 'tung_nho'), (37.0, 26.4, 'tung'), (43.6, 25.0, 'tung_to'), (9.6, 35.4, 'tung'), (15.6, 36.0, 'cum_thong'), (21.8, 35.6, 'tung'), (28.0, 35.8, 'cum_thong'), (34.0, 33.4, 'tung'), (40.6, 33.0, 'thong_to')): add(k_, s * (x_ + rng.uniform(-.3, .3)), z_, -HA)   # phia nam: cay thap / xa de khong che san
    for x_, z_, k_ in ((5.2, 25.4, 'da_nho'), (4.9, 28.8, 'bui_tuyet'), (7.6, 23.0, 'bui_tuyet'), (12.4, 22.8, 'da_tuyet'), (22.4, 23.2, 'da_nho'), (27.2, 23.4, 'bui_tuyet'), (5.8, 32.6, 'da_nho'), (17.4, 26.2, 'da_nho'), (10.6, 26.4, 'da_tuyet'), (21.8, 26.8, 'bui_tuyet'), (14.0, 24.4, 'bui_tuyet'), (27.4, 27.0, 'da_tuyet')): add(k_, s * x_, z_, -HA)
    for x_, z_, k_ in ((14.6, -27.4, 'tung'), (20.5, -28.0, 'tung_to'), (27.0, -27.0, 'thong_to'), (33.4, -26.6, 'tung'), (40.6, -24.6, 'tung_to'), (48, -21.4, 'tung'), (9.0, -28.6, 'cum_thong')): add(k_, s * x_, z_, HV1 + .3)
add('tung', -3.4, -28.6, HV1 + .4); add('tung_nho', 3.8, -28.0, HV1 + .3)
for k, m in MH.items(): m.save(OUT + f'{k}.obj')
at.im.save(OUT + 'bang_mau.png')
mesh = {k: RES + f'{k}.obj' for k in MH}
HV = dict(dien=[(WD + 1.2, DD + 1.2, 0, -DD / 2 + .3)], canh=[(WC + .9, DC + 1.0, 0, -DC / 2 + .2)], bon=[(WB + .3, DB + .3, 0, 0)], tuong_kiem=[(8.5, 3.6, 0, 0), (6.4, 6.4, 0, 0), (3.6, 8.5, 0, 0)], tru_cong=[(WT + .4, DT + .4, 0, 0)],
          gia_kiem=[(5.0, .9, 0, -.15)], nguoi_go=[(1.5, .9, 0, -.1)], chau_lua=[(1.6, 1.5, 0, 0)], co=[(1.5, 1.5, 0, 0)], su_tu=[(2.0, 1.2, 0, -.2)], da_tuyet=[(3.2, 1.8, 0, -.6)], da_nho=[(2.0, 1.1, 0, -.4)])
n = viet_canh(G, 'VoDuong', RES + 'nen.png', W0, D0, spawn=(0, 27.0), gioi_min=(-XT + .6, -15.0), gioi_max=(XT - .6, 33.0),
              quai=False, cam_z=27.0 + 30.2, vat=P, mesh=mesh, vat_lieu={'mat_vd': (RES + 'bang_mau.png', list(MH))}, hop_va_cham=HV, den=(), out=OUT + 'vo_duong.tscn')
c = open(OUT + 'vo_duong.tscn', encoding='utf8').read()
a_ = '[node name="MatDat" type="MeshInstance3D" parent="."]'; assert a_ in c; c = c.replace(a_, a_ + f'{NL}position = Vector3(0, 0, {ZD})', 1)
ER, SR, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
for s_, i_ in (('tuyet_roi', 's_tuyet'), ('nguoi_cho', 's_nguoi'), ('cong_canh', 's_cong'), ('lua_chay', 's_lua'), ('mat_cao', 's_cao'), ('phi_kiem', 's_phi')): ext('Script', f'res://canh/{s_}.gd', i_)
ext('Texture2D', RES + 'tuyet_ngoai.png', 't_tuyet'); ext('Texture2D', 'res://canh/kim/kim_dien/nui.png', 't_nui'); ext('Texture2D', RES + 'nen_nam.png', 't_nam'); ext('Texture2D', RES + 'phi_kiem.png', 't_phi'); ext('Texture2D', RES + 'phi_kiem_quang.png', 't_phiq'); [ext('ArrayMesh', RES + f'phi_kiem{q_}_{i}.obj', f'mx_phi{q_}{i}') for i in range(3) for q_ in ('', '_quang')]
# ---- mat cao / mat thap ----
def r2(a, b, c_, e): return f'Rect2({a:g}, {c_:g}, {b - a:g}, {e - c_:g})'
N_.append(f'[node name="MatThem" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}mat = {r2(*THEM)}{NL}cao = {CAO:g}{NL}bac = Array[Rect2]([{r2(*BAC)}]){NL}phia_thap = PackedStringArray("nam")')
N_.append(f'[node name="MatNam" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}mat = {r2(-60, 60, BAC_N[3], 60)}{NL}cao = {-HA:g}{NL}bac = Array[Rect2]([{r2(*BAC_N)}]){NL}phia_thap = PackedStringArray("bac")')
# ---- ranh va cham ----
RANH = []
def ranh(a, b, c_, e): RANH.append((b - a, e - c_, (a + b) / 2, (c_ + e) / 2))
for s in (-1, 1):
    a, b = sorted((s * BAC[1], s * XT)); ranh(a, b, THEM[3] - .12, THEM[3] + .35)                      # mep them
    a, b = sorted((s * BAC[1], s * (BAC[1] + .9))); ranh(a, b, BAC[2], BAC[3] + .5)                      # vin bac
    a, b = sorted((s * XT, s * (XT + 1.2))); ranh(a, b, -25, ZS + 1)
    a, b = sorted((s * 7.2, s * (XT + 1))); ranh(a, b, 20.3, 21.5)
    a, b = sorted((s * 3.7, s * 4.5)); ranh(a, b, 19.3, 24.2); a, b = sorted((s * 3.6, s * 5.0)); ranh(a, b, 23.6, 36)
    a, b = sorted((s * 9.6, s * 12.6)); ranh(a, b, -20, -15.2)
TAP = [(cx - 1.9, cz + .5, cx + 1.9, cz + .5) for cx, cz in O_TAP]
for x_, z_ in [(a, b) for t in TAP for a, b in (t[:2], t[2:])] + [(-8.6, 14.4), (6.4, 8.4), (-2.9, -12.2), (2.9, -12.2)]: ranh(x_ - .45, x_ + .45, z_ - .35, z_ + .25)   # nguoi dung yen
N_.append('[node name="Ranh" type="StaticBody3D" parent="."]')
for i, (w, d, cx_, cz) in enumerate(RANH):
    SR.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, 8, {d:.2f})')
    N_.append(f'[node name="Ranh{i}" type="CollisionShape3D" parent="Ranh"]{NL}position = Vector3({cx_:.2f}, 1.5, {cz:.2f}){NL}shape = SubResource("ranh_{i}")')
N_.append(f'[node name="TuyetRoi" type="Node3D" parent="." node_paths=PackedStringArray("muc_tieu")]{NL}script = ExtResource("s_tuyet"){NL}muc_tieu = NodePath("../NhanVat"){NL}so_hat = 480')
def phang(ten, tex, w, d, x, y, z, uv=None):
    SR.append(f'[sub_resource type="StandardMaterial3D" id="m_{ten}"]{NL}albedo_texture = ExtResource("{tex}"){NL}texture_filter = 0{NL}roughness = 1.0' + (f'{NL}uv1_scale = Vector3({uv[0]}, {uv[1]}, 1)' if uv else ''))
    SR.append(f'[sub_resource type="PlaneMesh" id="q_{ten}"]{NL}material = SubResource("m_{ten}"){NL}size = Vector2({w:g}, {d:g})')
    N_.append(f'[node name="{ten}" type="MeshInstance3D" parent="."]{NL}position = Vector3({x:g}, {y:g}, {z:g}){NL}cast_shadow = 0{NL}mesh = SubResource("q_{ten}")')
phang('NenNam', 't_nam', Wt, Dt, 0, -HA, ZS + Dt / 2); phang('TuyetNgoai', 't_tuyet', 200, 122, 0, -HA - .08, 0, (150, 92))
SR.append(f'[sub_resource type="StandardMaterial3D" id="m_nui"]{NL}shading_mode = 0{NL}albedo_texture = ExtResource("t_nui"){NL}texture_filter = 0')
SR.append(f'[sub_resource type="QuadMesh" id="q_nui"]{NL}material = SubResource("m_nui"){NL}size = Vector2(160, 64)')
N_.append(f'[node name="NuiXa" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, 26, -70){NL}cast_shadow = 0{NL}mesh = SubResource("q_nui")')
# ---- hieu ung ----
def hu(ten, x, y, z, s_, **kw): N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}position = Vector3({x:.2f}, {y:.2f}, {z:.2f}){NL}script = ExtResource("{s_}")' + ''.join(f'{NL}{k} = {v}' for k, v in kw.items()))
def den(ten, x, y, z, e, r, mau='1, 0.74, 0.42'): N_.append(f'[node name="{ten}" type="OmniLight3D" parent="."]{NL}position = Vector3({x:.2f}, {y:.2f}, {z:.2f}){NL}light_color = Color({mau}, 1){NL}light_energy = {e}{NL}omni_range = {r}')
for i, (x_, z_) in enumerate(CHAU): hu(f'Lua{i}', x_, CLY, z_ + .2, 's_lua', co=.66, nang_den=1.8, tam_den=5.6)
den('DenDien', 0, CAO + 3.4, ZDN - 1.4, 3.2, 7.5); den('DenTho', 0, CAO + 1.6, ZDN - 1.2, 1.6, 4.0)
for s, t_ in ((-1, 'T'), (1, 'P')):
    den('DenTru' + t_, s * 3.5, CAO + 3.6, ZDN + 1.6, 1.5, 5.5); den('DenCua' + t_, s * 8.0, CAO + 2.6, ZDN + 1.8, .8, 5.0); den('DenCanhA' + t_, s * (XC - 2), CAO + 2.2, ZCN + 1.8, .8, 5.0); den('DenCanhB' + t_, s * (XC + 2), CAO + 2.2, ZCN + 1.8, .8, 5.0)
    den('DenBe' + t_, s * 3.1, 2.1, TK[1] + 2.9, 1.0, 3.6)
for i in range(3):
    hu(f'PhiKiem{i}', TK[0], 0, TK[1], 's_phi', luoi=f'ExtResource("mx_phi{i}")', anh='ExtResource("t_phi")', luoi_quang=f'ExtResource("mx_phi_quang{i}")', anh_quang='ExtResource("t_phiq")', mau=('Color(0.2, 0.62, 1, 1)', 'Color(1, 0.68, 0.22, 1)', 'Color(0.66, 0.34, 1, 1)')[i], ban_kinh=(6.2, 5.7, 6.5)[i], cao=(4.1, 4.3, 4.2)[i], pha=f'{i * math.tau / 3:.4f}', nghieng=(5.0, 8.0, 3.0)[i])
ext('Shader', 'res://canh/khong_khi/tia_nang.gdshader', 'sh_tia')
SR.append(f'[sub_resource type="ShaderMaterial" id="m_tia"]{NL}shader = ExtResource("sh_tia"){NL}shader_parameter/manh = 0.14'); SR.append(f'[sub_resource type="QuadMesh" id="q_tia"]{NL}material = SubResource("m_tia"){NL}size = Vector2(3.2, 17)')
for i, (x_, z_, q_) in enumerate(((-21.0, -4.0, -26), (-9.5, 3.0, -24), (8.5, -3.0, -27), (20.5, 5.0, -25), (-17.0, 13.0, -24), (11.0, 14.0, -26))):
    N_.append(f'[node name="TiaNang{i}" type="MeshInstance3D" parent="."]{NL}position = Vector3({x_}, 5.4, {z_}){NL}rotation_degrees = Vector3(0, 0, {q_}){NL}cast_shadow = 0{NL}mesh = SubResource("q_tia")')
# ---- nguoi ----
NGUOI = [('KiemSu', 'kiem_su', (-2.9, -12.2, CAO), 'rieng = 0.0\nhuong_dung = "xuong"'), ('GacDien', 'de_tu_nu', (2.9, -12.2, CAO), 'rieng = 0.0\nhuong_dung = "xuong"'), ('QuetSan', 'quet_san', (-8.6, 14.4), 'rieng = 1.0\nnhip = 7.0'), ('DoiDau', 'de_tu_nam', (6.4, 8.4), 'rieng = 0.45\nhuong_dung = "xuong"'),
         ('GiamThi', 'kiem_su', [(-9.6, -5.2, 6, 'trai'), (-9.4, 7.2, 6, 'trai'), (-9.6, 12.8, 0, ''), (9.4, 12.6, 5, 'phai'), (9.4, 3.4, 6, 'phai'), (9.6, -5.4, 0, '')], 'toc = 1.0'),
         ('DeTuMoi', 'de_tu_nam', [(0.6, 19.0, 4, 'len'), (1.6, 12.8, 0, ''), (9.8, 15.2, 0, ''), (22.0, 15.2, 6, 'phai'), (21.4, 7.2, 5, 'phai'), (9.8, 14.8, 0, '')], 'toc = 1.3')]
for i, (xa_, za_, xb_, zb_) in enumerate(TAP):
    tr_, th_ = (('de_tu_nam', 'kiem_su'), ('de_tu_nu', 'kiem_su'), ('de_tu_nam', 'de_tu_nu'), ('de_tu_nam', 'de_tu_nu'), ('de_tu_nam', 'kiem_su'), ('de_tu_nu', 'kiem_su'))[i]
    NGUOI += [(f'Tro{i}', tr_, (xa_, za_), 'rieng = 0.7\nhuong_dung = "phai"\nnhip = 8.0' + ('\nlat_rieng = true' if tr_ == 'de_tu_nu' else '')), (f'Thay{i}', th_, (xb_, zb_), 'rieng = 0.55\nhuong_dung = "trai"\nnhip = 7.0')]
def v3(ds): return 'PackedVector3Array(' + ', '.join(f'{x:g}, 0, {z:g}' for x, z in ds) + ')'
for ten, a_, cho, them in NGUOI:
    if not any(f'"n_{a_}"' in e for e in ER): ext('Texture2D', f'res://canh/nguoi/{a_}.png', f'n_{a_}'); ext('Texture2D', f'res://canh/nguoi/{a_}_khoi.png', f'k_{a_}')
    vt = (f'position = Vector3({cho[0]:g}, {cho[2] if len(cho) > 2 else 0:g}, {cho[1]:g}){NL}' if isinstance(cho, tuple) else
          f'duong = {v3([d[:2] for d in cho])}{NL}dung_tai = PackedFloat32Array({", ".join(str(d[2]) for d in cho)}){NL}nhin_tai = PackedStringArray({", ".join(chr(34) + d[3] + chr(34) for d in cho)}){NL}')
    N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_nguoi"){NL}{vt}anh = ExtResource("n_{a_}"){NL}khoi = ExtResource("k_{a_}"){NL}{them}')
# ---- cong ----
CONG = [('Nam', 0, 32.2, (7.4, 1.6), f'toi = "res://canh/kim/pho_ren_kiem/pho_ren_kiem.tscn"{NL}cong_den = "Bac"{NL}vao = Vector3(0, 0, -3.6){NL}huong_vao = "len"')]
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, x_, z_, (w, d), them in CONG:
    SR.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 5, {d})')
    N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_:.2f}, 0, {z_:.2f}){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{them}')
    N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 0.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
# may quay o xa nen bong nang 4 lop phi mat 2 lop dau: dung 1 lop; cac hieu ung hau ky ve muc nhe (chi rieng map nay)
ext('Script', 'res://canh/do_hoa_nhe.gd', 's_nhe'); N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1)
nd_ = c.index('[node '); c = c[:nd_] + (NL + NL).join(SR) + NL + NL + c[nd_:]
c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.66, 0.62, 0.78, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.78, 0.71, 0.84, 1)'),
               ('light_color = Color(1, 0.92, 0.78, 1)', 'light_color = Color(1, 0.87, 0.77, 1)'), ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 58.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 75.0'),
               ('rotation_degrees = Vector3(-48, -35, 0)', 'rotation_degrees = Vector3(-38, -35, 0)'), ('glow_intensity = 0.3', 'glow_intensity = 0.24'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.035'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\nco_buom = false\n\n[node name="ChienDau"')):
    assert a_ in c, a_; c = c.replace(a_, b_, 1)
open(OUT + 'vo_duong.tscn', 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat,', len(RANH), 'ranh; noc', [round(v, 2) for v in (YN, YN2, YNC, YNT, HV1)], 'kiem', round(HKS, 2), round(YG, 2), 'atlas', at.cur)
