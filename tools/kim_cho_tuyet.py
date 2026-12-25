"""Ban do Kim 04 - Bach Ngoc thanh: Cho Tuyet (theo anh chot gen_ai/ban_do/kim/y_tuong/cho_tuyet_chot.png,
   bo cuc user duyet 19/12: gen_ai/ban_do/kim/cho_tuyet/ban_phac_bo_cuc.png). Khuon mau: tools/kim_pho_ren.py.
   py tools/kim_cho_tuyet.py <thu-muc-project>
   Bac: 2 nha hang hai tang + 2 nha nho (khoi that, xoay vao san), giua la cong vom mai vang len Lang Tho Mo, sau cong la doi tuyet co cua mo.
   Pho ngang: tay ve Dai Tuyen Nguoi, dong la cong thanh xoay 67 do ra Ai Bach Mon. Nam pho: 6 sap, hoa van da, xe truot ngua."""
import os, sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageOps
from scipy import ndimage as nd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ban_do import U, T, DOC, bo_o, ghep_nen, Atlas, M, dai, rung, viet_canh, lat2, _qa, _tri, phong_m, xoay_m
from khoi_nha import dun_khoi, hop6, mai_khoi, cot_go

G = sys.argv[1]; KIM = G + '/gen_ai/ban_do/kim/'; AI = KIM + 'cho_tuyet/ai/'; PR = KIM + 'pho_ren_kiem/ai/'; KD = KIM + 'kim_dien/ai/'; DT_ = KIM + 'dai_tuyen_nguoi/ai/'
OUT = G + '/canh/kim/cho_tuyet/'; os.makedirs(OUT, exist_ok=True)
RES = 'res://canh/kim/cho_tuyet/'; NL = '\n'
rng = np.random.default_rng(404)

W0, D0 = 88, 52
XT, XD = -25.0, 25.0                            # tuong doc tay / dong
ZB, ZN = -16.0, 15.0                            # tuong bac / tuong thap nam
PHO_Z = (-8.4, -3.8)                            # pho ngang tay - dong
TRUC = 3.0                                      # nua be rong truc bac - nam
ZH = -11.4                                      # mat tien hai nha lon
NHA = dict(nha_lon_a=(-11.6, ZH, 10), nha_lon_b=(11.8, ZH, -10), nha_nho_t=(-20.0, -11.2, 22), nha_nho_d=(20.2, -11.2, -22))
GD = (25.6, -6.1, -67)                          # cong dong: x, z, goc xoay (nhu cong tay Pho Ren, user chot 67 do)
TLC = 1.15                                      # phong cong cho vua nha hai tang
TW, TH = round(W0 / (T * U)), round(D0 / (T * U))
px = lambda x, z: (round((x + W0 / 2) / U), round((z + D0 / 2) / U))

# ---------------- mat dat: 0 gach, 1 tuyet ----------------
V = np.ones((TH + 1, TW + 1), int)
X_ = np.arange(TW + 1) * T * U - W0 / 2; Z_ = np.arange(TH + 1) * T * U - D0 / 2
XX, ZZ = np.meshgrid(X_, Z_)
def vung(x0, x1, z0, z1, k=0): V[(XX >= x0 - .01) & (XX <= x1 + .01) & (ZZ >= z0 - .01) & (ZZ <= z1 + .01)] = k
vung(XT, XD, ZB, ZN); vung(-44, XT, PHO_Z[0] - .6, PHO_Z[1] + .6); vung(-TRUC - .6, TRUC + .6, -20, ZB)
_c, _s = math.cos(math.radians(GD[2])), math.sin(math.radians(GD[2])); _u, _w = (XX - GD[0]) * _c - (ZZ - GD[1]) * _s, (XX - GD[0]) * _s + (ZZ - GD[1]) * _c
V[(abs(_u) < 3.2) & (_w > -24) & (_w < 2)] = 0                                  # duong chay tiep ra sau cong dong
_hat_ = nd.gaussian_filter(rng.standard_normal(V.shape), 1.1); _hat_ /= np.abs(_hat_).max()
CHAN = [(XT, -17, ZB, -13.6, 2.2), (17, XD, ZB, -13.6, 2.2), (XT, XT + .6, -2.6, ZN, 1.9), (XD - .6, XD, -.6, ZN, 1.9), (XT, -TRUC - 2.4, ZN - .6, ZN, 1.8), (TRUC + 2.4, XD, ZN - .6, ZN, 1.8),
        (-2.4, 2.4, ZN - .2, ZN, 1.0), (-14.6, -13.0, 8.0, 8.4, 1.2), (14.6, 16.4, 6.6, 7.2, 1.2)]
for x0, x1, z0, z1, r_ in CHAN:
    kc = np.hypot(np.maximum(0, np.maximum(x0 - XX, XX - x1)), np.maximum(0, np.maximum(z0 - ZZ, ZZ - z1)) * 1.3); V[kc <= r_ * (.5 + _hat_)] = 1
vung(-TRUC, TRUC, -20, 12)
def toi(im, k=(.92, .93, .96), xam=0.):
    a = np.array(im.convert('RGBA')).astype(float); a[..., :3] *= k
    if xam: L = a[..., :3] @ np.array([.3, .59, .11]); a[..., :3] = a[..., :3] * (1 - xam) + L[..., None] * xam
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))
BO = bo_o(PR + 'o_gach'); KG = (1.7, 1.57, 1.45)                               # cung bo gach Pho Ren, keo sang + am nhu anh chot
a = np.array(ghep_nen(V, {1: BO}, rng).convert('RGBA')).astype(float); tuyet = a[..., :3].min(-1) > 185
a[~tuyet, :3] *= KG; a[tuyet, :3] *= (.95, .95, .98)
L_ = a[..., :3] @ np.array([.3, .59, .11]); a[~tuyet, :3] = a[~tuyet, :3] * .5 + L_[~tuyet][:, None] * .5 * np.array([1.06, .99, 1.0])
BD = bo_o(G + '/gen_ai/ban_do/trung_chau/o_nen/duong'); D_NHO, D_LON = BD[(1, 1, 1, 1)][0], BD[(0, 0, 0, 0)][0]
def lop(tex, mask, k):
    t = np.array(lat2(tex.convert('RGBA'), W0 / U, D0 / U)).astype(float)[..., :3] * k; mask = mask & ~tuyet; a[mask, :3] = t[mask]
def go(mask, r=5):
    v = mask & ~nd.binary_erosion(mask, iterations=r); e = mask & ~nd.binary_erosion(mask, iterations=1)
    a[v & ~tuyet, :3] = a[v & ~tuyet, :3] * .25 + np.array([168, 166, 176]) * .75; a[(e | (v & nd.binary_dilation(mask & ~v))) & ~tuyet, :3] *= .62
def da_giac(ds): im_ = Image.new('L', (a.shape[1], a.shape[0])); ImageDraw.Draw(im_).polygon([px(*d_) for d_ in ds], fill=255); return np.array(im_) > 0
def quay(x, z, q, ds): c_, s_ = math.cos(math.radians(q)), math.sin(math.radians(q)); return [(x + u_ * c_ + w_ * s_, z - u_ * s_ + w_ * c_) for u_, w_ in ds]
hcn = lambda x0, x1, z0, z1: da_giac([(x0, z0), (x1, z0), (x1, z1), (x0, z1)])
PHO = hcn(-44, XD + .4, *PHO_Z) | hcn(-TRUC, TRUC, -20, ZN - .6) | da_giac(quay(*GD, [(-1.9, -24), (1.9, -24), (1.9, 2.6), (-1.9, 2.6)]))
lop(D_NHO, PHO, (.93, .95, 1.04)); go(PHO)
for k_, (x_, z_, q_) in NHA.items():
    w_ = 6.0 if 'lon' in k_ else 3.4
    t_ = da_giac(quay(x_, z_, q_, [(-w_, -1), (w_, -1), (w_, 2.9), (-w_, 2.9)])) & ~PHO; lop(D_LON, t_, (.94, .95, 1.03)); go(t_)
# hoa van da giua cho: khung da lon hinh thoi + phu dieu (PixelLab) xoay 45 do
HC = (0.0, 1.6); thoi = lambda r: da_giac([(HC[0], HC[1] - r), (HC[0] + r, HC[1]), (HC[0], HC[1] + r), (HC[0] - r, HC[1])])
t_ = thoi(5.3); tuyet[t_] = False; lop(D_LON, t_, (.98, .98, 1.05)); go(t_, 6)
HV_ = Image.open(AI + 'hoa_van.png').convert('RGBA'); HV_ = HV_.crop(HV_.getbbox()).rotate(45, Image.NEAREST, expand=True); hv = np.array(HV_).astype(float); hl = hv[..., :3] @ np.array([.3, .59, .11]) / 255
cx_, cz_ = px(*HC); y0_, x0_ = cz_ - hv.shape[0] // 2, cx_ - hv.shape[1] // 2; o_ = a[y0_:y0_ + hv.shape[0], x0_:x0_ + hv.shape[1]]; mk = hv[..., 3] > 0
o_[mk, :3] = (np.array([86, 84, 100]) + (np.array([186, 182, 190]) - np.array([86, 84, 100])) * hl[..., None])[mk]
H_, W_ = a.shape[:2]
def on(sig):
    n_ = nd.gaussian_filter(rng.standard_normal((H_ // 4, W_ // 4)), sig); n_ /= n_.std(); return np.kron(n_, np.ones((4, 4)))[:H_, :W_]
loang = np.clip(on(9) * .5 + .1, 0, 1); a[..., :3] *= (1 - .12 * loang * ~tuyet)[..., None]
gan = nd.distance_transform_edt(~tuyet) * U; bui = (on(1.2) * .5 + on(5) * .5 > .35 + gan * .55) & ~tuyet & (gan < 2.6)
a[bui, :3] = a[bui, :3] * .45 + np.array([215, 226, 242]) * .55
CHAU = [(-5.4, 3.4), (5.4, 3.4), (-12.0, 7.4), (13.4, 5.8), (-9.6, 12.0), (13.4, 12.9)]
yy, xx = np.mgrid[0:H_, 0:W_]; vach_ = .75 + .25 * np.clip(on(2), -1, 1)
for cx, cz, r_, k in [(x_, z_ + .6, 1.9, .55) for x_, z_ in CHAU] + [(-15.4, 13.4, 3.4, .6)] + [(x_ + math.sin(math.radians(q_)) * 2.4, z_ + 2.4, 2.8, .6) for x_, z_, q_ in NHA.values()]:
    X, Z = px(cx, cz); g = np.exp(-(((xx - X) * U / r_) ** 2 + ((yy - Z) * U / r_) ** 2)) * k * vach_
    a[..., :3] += g[..., None] * np.array([84, 42, 2]) * np.where(tuyet, .4, 1)[..., None]
Image.fromarray(a.clip(0, 255).astype(np.uint8)).save(OUT + 'nen.png')
TUYET = toi(BO[(1, 1, 1, 1)][0], (.95, .95, .98)); TUYET.save(OUT + 'tuyet_ngoai.png')
DA = toi(BO[(0, 0, 0, 0)][0], KG, .5); LAT = toi(D_LON, (.94, .95, 1.03))

# ---------------- vat the ----------------
def anh(k, d=AI): im = Image.open(d + k + '.png').convert('RGBA'); return im.crop(im.getbbox())
at = Atlas(4096); MH = {}
CT = anh('cong'); NA, NB, NC = anh('nha_a'), anh('nha_b'), anh('nha_c'); ML, MN = anh('mai_l'), anh('mai_n'); TG = anh('tuong')
XTay = anh('xuong_tay', PR); GO_S = toi(XTay.crop((80, 122, 88, 176)), (1.15, 1.1, 1.05)); GO_X = toi(XTay.crop((40, 163, 78, 169)), (1.15, 1.1, 1.05))
DA_N = CT.crop((12, 76, 54, 130)); DA_L = toi(DA, (.95, .95, .98)); DEN_T = anh('den_vang', KD).crop((0, 0, 32, 53)); CO_X = anh('co_xanh')
VUA = NB.crop((24, 96, 34, 99)); VUA = toi(NA.crop((29, 52, 37, 92)), (1., .99, .98))                       # vua kem
NG_T = ML.crop((92, 50, 216, 84)); NG_N = MN.crop((62, 22, 122, 48)); DIEM = ML.crop((92, 82, 216, 97)); VANG = ML.crop((84, 23, 228, 31)); CUA_S = NB.crop((35, 50, 75, 88))
VIEN_L = [(24, 68), (36, 66), (50, 57), (60, 46), (70, 24), (78, 10), (88, 14)]

def mai_hien(m, x0, x1, yt, yd, z1, nhoD=.75, sau=None, D=0.):
    """mai hien tang duoi: 3 doc (truoc + 2 hong) om than nha; yt cao do sat vach, yd cao do diem, z1 do chia ra truoc"""
    xa, xb = x0 - nhoD, x1 + nhoD; L = (xb - xa) / U; s = math.hypot(yt - yd, z1) / U
    _qa(m, lat2(NG_T, L, s), (xa, yd, z1), (xb, yd, z1), (x1, yt, 0), (x0, yt, 0), (0, z1, yt - yd))
    _qa(m, lat2(DIEM, L, DIEM.height), (xa, yd - DIEM.height * U * DOC, z1), (xb, yd - DIEM.height * U * DOC, z1), (xb, yd + .02, z1), (xa, yd + .02, z1), (0, 0, 1))
    _qa(m, lat2(GO_X, L, z1 / U), (xa, yd - .12, 0), (xb, yd - .12, 0), (xb, yd - .12, z1), (xa, yd - .12, z1), (0, -1, 0))
    for sd, x_, xo in ((-1, x0, xa), (1, x1, xb)):
        t = lat2(NG_T, (D + z1) / U, math.hypot(yt - yd, nhoD) / U); n = (sd * (yt - yd), nhoD, 0)
        if sd > 0: _qa(m, t, (xo, yd, z1), (xo, yd, -D), (x_, yt, -D), (x_, yt, 0), n)
        else: _qa(m, t, (xo, yd, -D), (xo, yd, z1), (x_, yt, 0), (x_, yt, -D), n)
        hop6(m, *sorted((xo, xo + sd * .06)), yd - .42, yd + .02, z1, -D, DIEM)
        p, q = np.array((xo, yd, z1)), np.array((x_, yt, 0.)); w_ = np.array((.13, 0, .09 * -sd)); l_ = np.linalg.norm(q - p) / U   # song mai vang o goc
        _qa(m, lat2(VANG, 7, l_), tuple(p - w_ + (0, .14, 0)), tuple(p + w_ + (0, .14, 0)), tuple(q + w_ + (0, .14, 0)), tuple(q - w_ + (0, .14, 0)), (0, .8, .6))
        for e in (-1, 1): _qa(m, lat2(VANG, l_, 5), tuple(p + e * w_ - (0, .06, 0)), tuple(q + e * w_ - (0, .06, 0)), tuple(q + e * w_ + (0, .14, 0)), tuple(p + e * w_ + (0, .14, 0)), (e, .2, .4))

def than(m, x0, x1, y0, y1, D, n=2):
    """than nha khoi: 2 hong + sau bang vua kem, khung go noi"""
    hop6(m, x0, x1, y0, y1, -.06, -D, VUA)
    for sd, x_ in ((-1, x0), (1, x1)):
        for z_ in [-.1] + [-D * i / n for i in range(1, n)] + [-D + .12]: hop6(m, x_ - .14, x_ + .14, y0, y1, z_ + .14, z_ - .14, GO_S)
        for y_ in (y0, (y0 + y1) / 2 - .5, y1 - .26): hop6(m, x_ - .1, x_ + .1, y_, y_ + .24, -.05, -D, GO_X)

def cua_hong(m, x, sd, y, zc, tl=.9):
    """cua so sang den o vach hong (khung noi ra)"""
    w, h = CUA_S.width * U * tl / 2, CUA_S.height * U * DOC * tl; xo = x + sd * .16
    ds = [(xo, y, zc + sd * w), (xo, y, zc - sd * w), (xo, y + h, zc - sd * w), (xo, y + h, zc + sd * w)]; _qa(m, CUA_S, *ds, (sd, 0, 0))
    hop6(m, *sorted((x, xo + sd * .1)), y - .12, y + .02, zc + w + .1, zc - w - .1, GO_X); hop6(m, *sorted((x, xo + sd * .1)), y + h, y + h + .12, zc + w + .1, zc - w - .1, GO_X)

def mat(m, im, hop_, tl, y0, z, x=0.):
    """tam mat tien cat tu anh"""
    b = im.crop(hop_); w, h = b.width * U * tl / 2, b.height * U * DOC * tl; _qa(m, b, (x - w, y0, z), (x + w, y0, z), (x + w, y0 + h, z), (x - w, y0 + h, z), (0, 0, 1)); return w, h

def den_treo(m, x, y, z, tl=.6): dun_khoi(m, DEN_T, .32, x, y - DEN_T.height * U * DOC * tl, z + .16, tl)

def nha_hang(anh_, duoi, tren, bancong, tl, D, mai_tl, hz, san=.32):
    """nha hang hai tang: nen da + tang duoi (mat tien that + cot hien + mai hien) + tang tren + ban cong nho ra + bien vang + mai cong lom"""
    m = M(at); w, h1 = mat(m, anh_, duoi, tl, san, 0); y1 = san + h1 + .3
    hop6(m, -w - .8, w + .8, 0, san, 2.15, -D - .2, DA_N, LAT); hop6(m, -2.0, 2.0, 0, san * .5, 2.6, 2.15, DA_N, LAT)      # nen da + bac
    than(m, -w, w, san, y1, D)
    for c in COT_[id(anh_)]: x_ = (c - (duoi[0] + duoi[2]) / 2) * U * tl; hop6(m, x_ - .17, x_ + .17, san, y1, .16, -.02, GO_S)         # cot noi tren mat tien
    for x_ in (-w + .1, -2.35, 2.35, w - .1): cot_go(m, x_, 1.6, san, y1 - .28, GO_S, DA_N, .15)                    # hang cot hien
    hop6(m, -w - .1, w + .1, y1 - .42, y1 - .1, 1.74, 1.46, GO_X); hop6(m, -w, w, y1 - .3, y1 + .1, .1, -.02, GO_X)
    y2 = y1 + 1.0; mai_hien(m, -w, w, y2, y1 + .06, 2.1, D=D)
    w2, h2 = mat(m, anh_, tren, tl, y2 - .35, -.02); w2 = min(w2, w - .05); y3 = y2 - .35 + h2
    than(m, -w2, w2, y2 - .35, y3, D - .12)
    for x_ in (-w2, w2): hop6(m, x_ - .16, x_ + .16, y2 - .35, y3, .04, -.2, GO_S)
    hop6(m, -w2, w2, y3 - .2, y3 + .12, .0, -.3, GO_X)
    LC = anh_.crop(bancong); bw = LC.width * U * tl / 2 * 1.25; yb = y2 + .12; hb = LC.height * U * DOC * tl * .8          # ban cong nho ra + lan can
    hop6(m, -bw, bw, yb - .16, yb, 1.05, -.1, GO_X); dun_khoi(m, lat2(LC.resize((LC.width, round(LC.height * .8)), Image.NEAREST), LC.width * 1.25, LC.height * .8), .12, 0, yb, 1.05, tl)
    for s in (-1, 1): hop6(m, *sorted((s * bw, s * (bw - .1))), yb + hb * .75, yb + hb * .9, 1.0, -.1, GO_X); hop6(m, *sorted((s * bw, s * (bw - .12))), yb, yb + hb, 1.05, .93, GO_S)
    BI = anh('bien'); dun_khoi(m, BI, .16, 0, yb - .45, 1.3, .9)                                                     # bien vang (khong chu)
    for s in (-1, 1): cua_hong(m, s * w, s, san + 1.3, -D / 2, 1.0); cua_hong(m, s * w2, s, y2 + .45, -D / 2, .95)
    for x_ in (-w + .9, w - .9): den_treo(m, x_, y1 - .42, 1.6, .62); den_treo(m, x_, y3 - .1, .3, .5)
    for x_ in (-w * .62, w * .62): dun_khoi(m, CO_X, .06, x_, y1 - 2.95, 1.85, .5)                                   # co xanh treo truoc hien
    noc = mai_khoi(m, ML.crop((0, 0, ML.width, 99)), 24, 88, VIEN_L, y3 + .42, -D / 2, hz, NG_T, GO_X, tl=mai_tl); return m, noc, w
COT_ = {id(NA): (22, 76, 140, 197), id(NB): (21, 87, 159, 224)}
MH['nha_lon_a'], NOC_A, WA = nha_hang(NA, (18, 119, 202, 181), (22, 41, 198, 100), (78, 79, 138, 100), 1.25, 3.6, .97, 2.35)
MH['nha_lon_b'], NOC_B, WB = nha_hang(NB, (17, 121, 229, 183), (17, 44, 229, 96), (88, 82, 160, 101), 1.15, 3.6, 1.0, 2.4)
mat(MH['nha_lon_b'], NA, (80, 121, 138, 180), 1.42, .33, .04)
# ---- nha nho ----
m = M(at); san, tl, D = .28, 1.3, 3.2; w, h1 = mat(m, NC, (4, 86, 99, 145), tl, san, 0); y1 = san + h1
hop6(m, -w - .5, w + .5, 0, san, 1.1, -D - .2, DA_N, LAT); hop6(m, -1.3, 1.3, 0, san * .5, 1.5, 1.1, DA_N, LAT); than(m, -w, w, san, y1, D)
mai_hien(m, -w, w, y1 + .62, y1 - .1, 1.15, .5, D=D); y2 = y1 + .3
w2, h2 = mat(m, NC, (4, 35, 99, 83), tl, y2, -.02); y3 = y2 + h2; than(m, -w + .03, w - .03, y2, y3, D - .05)
for yy_, yz_ in ((san, y1), (y2, y3)):
    for x_ in (-w + .05, w - .05): hop6(m, x_ - .17, x_ + .17, yy_, yz_, .12, -.2, GO_S)
hop6(m, -w, w, y3 - .1, y3 + .16, .08, -.3, GO_X)
for s in (-1, 1): cua_hong(m, s * w, s, san + 1.3, -D / 2, .9); cua_hong(m, s * w, s, y2 + .5, -D / 2, .85)
den_treo(m, w - .55, y1 - .2, .9, .6); den_treo(m, -w + .55, y1 - .2, .9, .6)
NOC_C = mai_khoi(m, MN.crop((0, 0, MN.width, 55)), 9, 50, [(9, 48), (20, 44), (30, 37), (38, 24), (44, 8), (50, 18)], y3 + .2, -D / 2, 1.95, NG_N, GO_X, tl=1.04)
MH['nha_nho_t'] = m; MH['nha_nho_d'] = m

# ---- cong thanh (dung cho ca cong bac va cong dong): than da co vom xuyen that ----
f = lambda c: (c - CT.width / 2) * U; CH = CT.height; DT = 2.0; hc = lambda r: (CH - r) * U * DOC
m = M(at); TC = CT.copy(); p_ = np.array(TC); p_[:69, :57] = 0; p_[:69, 184:] = 0; TC = Image.fromarray(p_)
GACH_T = CT.crop((12, 76, 54, 130)); NG_C = CT.crop((76, 14, 164, 37)); NG_W = CT.crop((10, 49, 52, 64)); HONG = CT.crop((95, 38, 150, 46))
for lat_ in (False, True):
    i0 = len(m.v); dai(m, TC, 47, CH, 0, 0, 90)
    if lat_: xoay_m(m, 180, 0, -DT, i0)
def hop(m, x0, x1, y0, y1, z0, z1, tex): hop6(m, x0, x1, y0, y1, z0, z1, tex)
for c0, c1, w0, w1 in ((0, 58, 9, 57), (182, 240, 184, 231)):                      # 2 canh: khoi da + mai rieng
    hop6(m, f(w0), f(w1), 0, hc(70), -.04, -DT + .04, GACH_T)
    i_ = CT.crop((c0, 43, c1, 69)); r_ = DT / 2 + .34; yd, yt = hc(62), hc(62) + .62
    for s in (-1, 1):
        x0_, x1_ = f(c0 + 1), f(c1 - 1); t = lat2(NG_W, (x1_ - x0_) / U, NG_W.height)
        q = [(x0_, yd, -DT / 2 + s * r_), (x1_, yd, -DT / 2 + s * r_), (x1_, yt, -DT / 2), (x0_, yt, -DT / 2)]
        _qa(m, t, *(q if s > 0 else (q[1], q[0], q[3], q[2])), (0, r_, s * .62))
        hop6(m, x0_, x1_, yd - .34, yd, *sorted((-DT / 2 + s * r_, -DT / 2 + s * (r_ - .14)), reverse=True), CT.crop((10, 62, 52, 69)))
    hop6(m, f(c0 + 1), f(c1 - 1), yt - .06, yt + .16, -DT / 2 + .12, -DT / 2 - .12, VANG)
    xo = f(w0) if c0 == 0 else f(w1); sd = -1 if c0 == 0 else 1; ax, ay = at.patch(lat2(GACH_T, 40, 24))
    _tri(m, [(xo, yd, -DT / 2 + r_), (xo, yd, -DT / 2 - r_), (xo, yt, -DT / 2)], [(ax + 1, ay + 23), (ax + 39, ay + 23), (ax + 20, ay + 1)], (sd, 0, 0))
VOM = [(89, CH), (89, 92)] + [(120 - 31 * math.cos(math.radians(t_)), 92 - 31 * math.sin(math.radians(t_))) for t_ in range(15, 180, 15)] + [(151, 92), (151, CH)]
for (ca, ra), (cb, rb) in zip(VOM, VOM[1:]):
    A, B = (f(ca), hc(ra)), (f(cb), hc(rb)); L = math.dist(A, B); n = ((B[1] - A[1]) / L, -(B[0] - A[0]) / L, 0)
    _qa(m, lat2(toi(GACH_T, (.78, .78, .86)), DT / U, L / U), (*A, 0), (*A, -DT), (*B, -DT), (*B, 0), n)
for x_, s_ in ((f(58), -1), (f(183), 1)): _qa(m, lat2(GACH_T, DT / U, hc(47) * .839 / U), (x_, 0, 0), (x_, 0, -DT), (x_, hc(47), -DT), (x_, hc(47), 0), (s_, 0, 0))
for c_ in (70, 169): dun_khoi(m, CT.crop((c_ - 9, 64, c_ + 9, 99)), .3, f(c_), hc(99), .32)                  # den long noi khoi tuong
yn_ = mai_khoi(m, CT.crop((0, 0, 240, 43)), 10, 35, [(10, 74), (18, 68), (25, 60), (35, 52)], hc(36), -DT / 2, 1.2, NG_C, HONG)
hop6(m, f(75), f(165), yn_ - .12, yn_ + .16, -DT / 2 + .24, -DT / 2 - .24, VANG)                 # bo noc vang (canh tren anh la vien den)
hop6(m, f(54), f(186), hc(46), hc(36), .22, -DT - .22, HONG)
dun_khoi(m, CO_X, .07, 0, hc(47) - CO_X.height * U * DOC * .55, .3, .55)                                          # co xanh treo giua vom nhu anh chot
xoay_m(m, 0, 0, DT / 2); m.v = [np.asarray(v_) * TLC for v_ in m.v]; MH['cong'] = m
XCT = f(231) * TLC - .1; VOM_X = f(151) * TLC; DTC = DT * TLC

# ---- tuong da khoi + mu ngoi vang phu tuyet ----
THAN = toi(TG.crop((0, 8, TG.width, 31)), (.86, .85, .88)); DW = 1.1
def lop_tuong(n): o = Image.new('RGBA', (THAN.width, n * THAN.height)); [o.paste(THAN, (0, i * THAN.height)) for i in range(n)]; return o
def tuong(k, L, n=3, dw=DW, tru=0.):
    m = M(at); th = lop_tuong(n); h = th.height * U * DOC; x = L / 2; y1 = h + .55; t = lat2(th, L / U, th.height)
    _qa(m, t, (-x, 0, dw / 2), (x, 0, dw / 2), (x, h, dw / 2), (-x, h, dw / 2), (0, 0, 1)); _qa(m, t, (x, 0, -dw / 2), (-x, 0, -dw / 2), (-x, h, -dw / 2), (x, h, -dw / 2), (0, 0, -1))
    e = lat2(th, dw / U, th.height); r = dw / 2 + .24; mu = NG_C; tm = lat2(mu, L / U, mu.height)
    for s in (-1, 1):
        _qa(m, e, (s * x, 0, s * dw / 2), (s * x, 0, -s * dw / 2), (s * x, h, -s * dw / 2), (s * x, h, s * dw / 2), (s, 0, 0))
        _qa(m, tm, (-s * x, h - .1, s * r), (s * x, h - .1, s * r), (s * x, y1, 0), (-s * x, y1, 0), (0, .7, s * .7))
        ax, ay = at.patch(lat2(THAN, 40, 22)); _tri(m, [(s * x, h - .1, r), (s * x, h - .1, -r), (s * x, y1, 0)], [(ax + 1, ay + 21), (ax + 39, ay + 21), (ax + 20, ay + 1)], (s, 0, 0))
    hop6(m, -x, x, y1 - .05, y1 + .12, .1, -.1, VANG)
    if tru:
        n_ = max(1, round(L / tru)); r3 = dw / 2 + .2
        for i in range(n_ + 1):
            xp = -x + .3 + (L - .6) * i / n_; hop6(m, xp - r3, xp + r3, 0, y1 + .2, r3, -r3, GACH_T); hop6(m, xp - r3 - .12, xp + r3 + .12, y1 + .2, y1 + .4, r3 + .12, -r3 - .12, VANG, TUYET.crop((0, 0, 28, 28)))
    MH[k] = m; return h
HT = tuong('t_bac', 42 - XCT, 4); tuong('t_tay_b', PHO_Z[0] - .6 - ZB, 4, tru=7); tuong('t_tay_n', ZN - PHO_Z[1] - .6, 3, tru=6); tuong('t_dong_b', 5.0, 4); tuong('t_dong_n', ZN + 1.2, 3, tru=6); tuong('t_nam', XD - XT + .6, 1, .7, tru=5.2)

# ---- doi tuyet sau cong: doc thoai, duong len, cua mo ----
Z1, Z2, CAO = ZB - 2.6, ZB - 10.5, 3.4
m = M(at); tt = lat2(TUYET, 16 / U, 14 / U); td = lat2(toi(D_NHO, (.93, .95, 1.04)), 5.6 / U, 14 / U)
ds = 16; n1 = (0, Z1 - Z2, CAO)
for i in range(6):
    x0, x1 = -48 + 16 * i, -32 + 16 * i
    _qa(m, lat2(TUYET, ds / U, math.hypot(CAO, Z1 - Z2) / U), (x0, 0, Z1), (x1, 0, Z1), (x1, CAO, Z2), (x0, CAO, Z2), n1)
    _qa(m, tt, (x0, CAO, Z2), (x1, CAO, Z2), (x1, CAO + 1.2, Z2 - 20), (x0, CAO + 1.2, Z2 - 20), (0, 1, .06))
DG = [(0., 0., Z1 + .3), (.3, CAO, Z2), (3.6, CAO + .3, Z2 - 5.0), (9.6, CAO + .35, Z2 - 6.2)]                 # duong len uon sang cua mo
for (xa, ya, za), (xb, yb, zb) in zip(DG, DG[1:]):
    L = math.dist((xa, ya, za), (xb, yb, zb)); d_ = np.array((zb - za, 0, -(xb - xa))) / math.hypot(zb - za, xb - xa) * -2.0
    _qa(m, lat2(toi(D_NHO, (.98, .98, 1.06)), 4 / U, L / U), (xa - d_[0], ya + .05, za - d_[2]), (xa + d_[0], ya + .05, za + d_[2]), (xb + d_[0], yb + .05, zb + d_[2]), (xb - d_[0], yb + .05, zb - d_[2]), (0, 1, .3))
MH['doi_xa'] = m
CM = Image.open(AI + 'cua_mo2.png').convert('RGBA').crop((33, 22, 144, 130)); m = M(at); dun_khoi(m, CM, 1.2, tl=1.15); MH['cua_mo'] = m

# ---- sap + do: thoi phong ----
def khoi(k, im, R, st, tl=1., la=0.):
    m = M(at); phong_m(m, im, R, st); m.v = [np.asarray(v_) * tl for v_ in m.v]
    if la: rung(m, la=la, y0=1.0 * tl, y1=im.height * U * DOC * tl)
    MH[k] = m
guong = ImageOps.mirror                                                             # day phai: soi guong cho mat sap quay vao giua cho
khoi('sap_da', anh('sap_da3'), 12, 2, 1.12); khoi('sap_sat', anh('sap_sat_cat'), 12, 2, 1.1); khoi('sap_thit', guong(anh('sap_thit')), 12, 2, 1.12)
khoi('sap_gao', guong(anh('sap_gao2')), 12, 2, 1.12); khoi('sap_an', anh('sap_an'), 12, 2, 1.1); khoi('sap_tra', guong(anh('sap_tra_cat')), 12, 2, 1.1)
khoi('xe_truot', anh('xe_truot2'), 10, 2, 1.25); khoi('hu', anh('hu2'), 8, 2, .9); khoi('thung', anh('thung', DT_), 10, 2, 1.2); khoi('chau_lua', anh('chau_lua'), 7, 2, .92)
khoi('gian_go', anh('gian_go'), 8, 2, 1.5); khoi('vach', toi(anh('vach'), (.94, .97, 1.06), .35), 44, 5, 1.25); khoi('vach_l', toi(guong(anh('vach')), (.94, .97, 1.06), .35), 44, 5, 1.1)
khoi('da_tuyet', anh('da_tuyet', PR), 14, 3); khoi('da_nho', anh('da_tuyet', PR), 10, 3, .6); khoi('tung', anh('tung3', PR), 22, 4, 1., .4); khoi('tung_nho', anh('tung3', PR), 18, 4, .66, .4)
khoi('thong_to', anh('thong_to', KD), 24, 4, 1., .45); khoi('cum_thong', anh('cum_thong', KD), 24, 4, 1., .45)
m = M(at); dun_khoi(m, anh('cot_den', PR), .3, tl=.95); MH['cot_den'] = m
# ban go + ghe dai khoi (truoc nha, quan an)
m = M(at); hop6(m, -1.3, 1.3, .92, 1.08, .42, -.42, GO_X)
for x_ in (-1.1, 1.1): [hop6(m, x_ - .09, x_ + .09, 0, .92, z_ + .09, z_ - .09, GO_S) for z_ in (-.3, .3)]
HU = anh('hu2'); dun_khoi(m, HU, .35, -.3, 1.08, .2, .5); MH['ban_hu'] = m
m = M(at); hop6(m, -1.2, 1.2, .5, .64, .24, -.24, GO_X); [hop6(m, x_ - .1, x_ + .1, 0, .5, .2, -.2, GO_S) for x_ in (-.95, .95)]; MH['ghe'] = m
# cot co: tru + xa khoi, vai bay
CC = anh('cot_co'); p_ = np.array(CC).astype(int); DE_ = CC.crop((0, 116, CC.width, CC.height)); tl = 1.0; hcc = lambda r: (CC.height - r) * U * DOC
m = M(at); dun_khoi(m, DE_, .5, 0, 0, .25); xc = (23 - CC.width / 2) * U; hop6(m, xc - .11, xc + .11, .6, hcc(20), .11, -.11, GO_S)
dun_khoi(m, CC.crop((18, 0, 29, 17)), .22, xc, hcc(20), .11); hop6(m, -1.25, 1.25, hcc(30), hcc(24), .2, .02, GO_X)
m.c = [(0, 0)] * len(m.v)
for im_, x_, k_, hx in ((CO_X.crop((6, 4, 44, 99)), xc, .86, 4), (CO_X, 0, 0, 0)):
    if not k_: continue
    i0 = len(m.v); n_ = 5; H2 = im_.height
    for i in range(n_): r0, r1 = H2 * i // n_, H2 * (i + 1) // n_; y_ = hcc(30) - r1 * U * DOC * k_; j0 = len(m.v); dai(m, im_, r0, r1, 0, .24, 90); m.v[j0:] = [np.array((v_[0] * k_ + x_, v_[1] * k_ + y_, v_[2])) for v_ in m.v[j0:]]
    m.c += [(0, .42 * max(0, 1 - (v_[1] - (hcc(30) - H2 * U * DOC * k_)) / (H2 * U * DOC * k_))) for v_ in m.v[i0:]]
VV = p_.astype(np.uint8)[21:64, 7:19]; VV = Image.fromarray(VV)                                             # vai vang nho hai ben
for s in (-1, 1):
    i0 = len(m.v); k_ = 1.15; dai(m, VV, 0, VV.height, 0, .2, 90); h_ = VV.height * U * DOC * k_
    m.v[i0:] = [np.array((v_[0] * k_ + s * 1.0, v_[1] * k_ + hcc(30) - h_, v_[2])) for v_ in m.v[i0:]]; m.c += [(0, .36 * max(0, 1 - (v_[1] - hcc(30) + h_) / h_)) for v_ in m.v[i0:]]
MH['cot_co'] = m
for k, m in MH.items(): m.save(OUT + f'{k}.obj')
at.im.save(OUT + 'bang_mau.png')

# ---------------- dat vat ----------------
P = []
def add(k, x, z, y=0., q=0.): P.append((k, x, y, z, q))
add('doi_xa', 0, 0); add('cong', 0, ZB + .4); add('cong', GD[0], GD[1], 0, GD[2])
LB = 42 - XCT
for s in (-1, 1): add('t_bac', s * (XCT + LB / 2), ZB)
add('t_tay_b', XT, (ZB + PHO_Z[0] - .6) / 2, 0, 90); add('t_tay_n', XT, (PHO_Z[1] + .6 + ZN) / 2, 0, 90); add('t_dong_b', XD + .6, ZB + 2.5, 0, 90); add('t_dong_n', XD + .0, (ZN - 1.2) / 2, 0, 90); add('t_nam', 0, ZN)
for k_, (x_, z_, q_) in NHA.items(): add(k_, x_, z_, 0, q_)
# truoc nha
add('ban_hu', -16.2, -7.9, 0, 12); add('ban_hu', 7.0, -8.9, 0, -8); add('hu', -6.6, -8.9); add('thung', -5.6, -13.4); add('thung', 5.7, -13.6); add('hu', 16.6, -8.8); add('hu', -22.8, -9.2)
# 6 sap (anh san goc cheo)
SAP = dict(sap_sat=(-9.4, 2.0), sap_thit=(9.4, 2.0), sap_da=(-18.6, 4.4), sap_gao=(18.6, 4.0), sap_an=(-17.6, 12.6), sap_tra=(20.0, 12.4))
for k_, (x_, z_) in SAP.items(): add(k_, x_, z_)
for x_, z_ in CHAU: add('chau_lua', x_, z_)
for x_, z_ in ((-13.6, .4), (13.6, .4), (-23.4, -.6), (23.0, 4.6), (-22.9, 8.2)): add('cot_co', x_, z_, 0, -12 if x_ > 0 else 12)
for x_, z_ in ((-4.2, 11.6), (4.2, 11.6)): add('cot_den', x_, z_, 0, 14 if x_ < 0 else -14)
add('xe_truot', 12.6, 9.4); add('thung', 8.4, 13.2); add('hu', 11.2, 13.4); add('thung', -23.0, 13.2); add('hu', -22.6, 10.6); add('ghe', -15.0, 14.0); add('thung', -7.2, 13.4); add('hu', 13.6, 2.6); add('hu', -21.8, 5.6)
# doi sau tuong: lang mo xa
def cao_doi(z): return max(0., min(CAO, (Z1 - z) / (Z1 - Z2) * CAO)) if z > Z2 else CAO + (Z2 - z) * .06
def addd(k, x, z, q=0.): add(k, x, z, cao_doi(z) - .12, q)
add('vach', 34.0, -18.4); add('cua_mo', 31.6, -14.2); add('gian_go', 37.4, -14.6); add('da_tuyet', 27.6, -15.2); add('da_nho', 35.0, -13.2); add('vach_l', -33.0, -17.6); add('da_nho', -28.6, -14.4); addd('vach', 22.0, Z2 - 9.0); addd('vach_l', 2.0, Z2 - 12.5); addd('vach_l', -14.0, Z2 - 8.0); addd('vach', -29, Z2 - 9.5); addd('vach_l', 36, Z2 - 10.5); addd('vach', -42, Z2 - 12)
addd('cot_den', -2.8, Z2 - .6); addd('cot_den', 3.4, Z2 - .2); addd('da_tuyet', 17.2, Z2 - 4.6); addd('da_tuyet', 6.8, Z2 - 6.4)
for i, x_ in enumerate((-42, -36, -30, -24.4, -18.6, -9.0, 7.6, 15.4, 24.6, 30.4, 36.4, 42)): addd('tung' if i % 2 else 'thong_to', x_ + rng.uniform(-.6, .6), Z1 - 1.0 - (i % 3) * 1.7)
for i, x_ in enumerate((-33, -21, -7.4, 19, 28)): addd('cum_thong', x_, Z2 - 2.0 - (i % 2) * 1.5)
for x_, z_ in ((-5.4, Z1 - 1.6), (5.6, Z1 - 2.4), (-12.6, Z1 - 3.0)): addd('da_nho', x_, z_)
for sx in (-1, 1):
    for i, z_ in enumerate(np.arange(-14, 27, 4.2)):
        if sx < 0 and z_ < 5.4: continue
        if sx > 0 and z_ < 2.0: continue
        add('tung' if i % 2 == 0 else 'cum_thong', sx * (30.2 + rng.uniform(-.6, .6)), z_); add('thong_to' if i % 2 == 0 else 'tung', sx * (35.8 + rng.uniform(-.8, .8)), z_ + 1.6); add('cum_thong', sx * 41.8, z_)
for x_, z_ in ((-32.6, -11.4), (-30.4, 2.0), (-38, 3.4), (33.4, 2.4), (41, -11), (-41, -12.4)): add('da_tuyet', x_, z_)
add('tung', -38.5, -13.0); add('cum_thong', -43, -2.0); add('tung_nho', -34.0, 1.6); add('tung_nho', 38.5, 1.0); add('cum_thong', 42.5, -5); add('cot_den', -28.4, PHO_Z[1] + 1.4); add('cot_den', -28.4, PHO_Z[0] - .9)
for x_, z_ in ((-22.5, 17.4), (-12.0, 18.0), (3.0, 18.4), (13.6, 17.6), (23.2, 17.8)): add('da_nho', x_, z_)
for x_, z_ in ((-26.4, 19.0), (-19, 20.6), (-9.5, 21.6), (-2.6, 22.4), (7.4, 22.0), (16.4, 21.4), (21.6, 20.6), (27, 19)): add('tung_nho', x_, z_)
for x_ in (-20, -11, -2, 7, 16, 25): add('cum_thong', x_, 29.0)
mesh = {k: RES + f'{k}.obj' for k in MH}
HV = dict(nha_lon_a=[(2 * WA + 1.2, 5.6, 0, -1.0)], nha_lon_b=[(2 * WB + 1.2, 5.6, 0, -1.0)], nha_nho_t=[(6.0, 4.2, 0, -1.1)], nha_nho_d=[(6.0, 4.2, 0, -1.1)],
          sap_da=[(5.8, 2.6, 0, -1.2)], sap_sat=[(5.0, 2.4, 0, -1.1)], sap_thit=[(5.6, 2.6, 0, -1.2)], sap_gao=[(5.4, 2.6, 0, -1.2)], sap_an=[(7.8, 3.2, 0, -1.5)], sap_tra=[(6.4, 2.8, 0, -1.3)],
          xe_truot=[(4.0, 1.6, 0, -.8)], hu=[(1.9, .9, 0, -.3)], thung=[(2.4, 1.4, 0, -.5)], chau_lua=[(1.4, 1.0, 0, -.2)], cot_den=[(1.2, .9, 0, -.2)], cot_co=[(1.2, .8, 0, 0)], ban_hu=[(2.6, 1.0, 0, 0)], ghe=[(2.4, .6, 0, 0)])
n = viet_canh(G, 'ChoTuyet', RES + 'nen.png', W0, D0, spawn=(-20.4, -6.0), gioi_min=(-30.0, ZB + .9), gioi_max=(XD + 2.0, ZN - .5),
              quai=False, cam_z=-6.0 + 30.2, vat=P, mesh=mesh, vat_lieu={'mat_ct': (RES + 'bang_mau.png', list(MH))}, hop_va_cham=HV, den=('cot_den',), out=OUT + 'cho_tuyet.tscn')
c = open(OUT + 'cho_tuyet.tscn', encoding='utf8').read()
ER, SR, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
for s_, i_ in (('tuyet_roi', 's_tuyet'), ('nguoi_cho', 's_nguoi'), ('cong_canh', 's_cong'), ('lua_chay', 's_lua'), ('hieu_ung_ren', 's_ren'), ('hinh_dong', 's_dong')): ext('Script', f'res://canh/{s_}.gd', i_)
ext('Texture2D', RES + 'tuyet_ngoai.png', 't_tuyet'); ext('Texture2D', 'res://canh/kim/kim_dien/nui.png', 't_nui')
RANH = []                                                                    # (rong, sau, x, z, goc)
def ranh(a, b, c_, e): RANH.append((b - a, e - c_, (a + b) / 2, (c_ + e) / 2, 0))
ranh(-32, -VOM_X, ZB - 1.2, ZB + 1.5); ranh(VOM_X, 32, ZB - 1.2, ZB + 1.5)       # tuong bac + 2 canh cong
ranh(XT - .6, XT + .6, ZB, PHO_Z[0] - .6); ranh(XT - .6, XT + .6, PHO_Z[1] + .6, ZN); ranh(XD - .5, XD + 1.2, ZB, -10.6); ranh(XD - .6, XD + .6, -1.4, ZN)
ranh(-34, XT, PHO_Z[0] - 1.6, PHO_Z[0] - .6); ranh(-34, XT, PHO_Z[1] + .6, PHO_Z[1] + 1.6); ranh(-34, 34, ZN - .4, ZN + .4)
ca, sa = math.cos(math.radians(GD[2])), math.sin(math.radians(GD[2]))
for w0, w1 in ((-5.6, -VOM_X), (VOM_X, 5.6)): xm = (w0 + w1) / 2; RANH.append((w1 - w0, DTC, GD[0] + xm * ca, GD[1] - xm * sa, GD[2]))   # 2 mong cong dong
RANH.append((3.4, .5, GD[0] + .5 * sa, GD[1] + .5 * ca, GD[2]))                  # cong dang khoa: chan trong long vom
ranh(-VOM_X - .2, VOM_X + .2, ZB - .6, ZB - .1)
ranh(XD - .6, 31, -2.0, -1.0)                                                   # bit khe giua dau tuong dong va mong nam cong dong
NG_D = (8.4, 9.0); ranh(NG_D[0] - 1.9, NG_D[0] + 1.9, NG_D[1] - .6, NG_D[1] + .2)      # ngua
BD_, BT_ = (-13.6, 4.0), (15.6, 11.6)
for x_, z_ in (BD_, BT_): ranh(x_ - .6, x_ + .6, z_ - .4, z_ + .25)
N_.append('[node name="Ranh" type="StaticBody3D" parent="."]')
for i, (w, d, cx_, cz, q_) in enumerate(RANH):
    SR.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, 2.5, {d:.2f})')
    N_.append(f'[node name="Ranh{i}" type="CollisionShape3D" parent="Ranh"]{NL}position = Vector3({cx_:.2f}, 1.25, {cz:.2f}){NL}' + (f'rotation_degrees = Vector3(0, {q_}, 0){NL}' if q_ else '') + f'shape = SubResource("ranh_{i}")')
N_.append(f'[node name="TuyetRoi" type="Node3D" parent="." node_paths=PackedStringArray("muc_tieu")]{NL}script = ExtResource("s_tuyet"){NL}muc_tieu = NodePath("../NhanVat"){NL}so_hat = 450')
SR.append(f'[sub_resource type="StandardMaterial3D" id="m_tuyet"]{NL}albedo_texture = ExtResource("t_tuyet"){NL}texture_filter = 0{NL}roughness = 1.0{NL}uv1_scale = Vector3(150, 92, 1)')
SR.append(f'[sub_resource type="PlaneMesh" id="q_tuyet"]{NL}material = SubResource("m_tuyet"){NL}size = Vector2(200, 122)')
N_.append(f'[node name="TuyetNgoai" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, -0.06, 0){NL}cast_shadow = 0{NL}mesh = SubResource("q_tuyet")')
SR.append(f'[sub_resource type="StandardMaterial3D" id="m_nui"]{NL}shading_mode = 0{NL}albedo_texture = ExtResource("t_nui"){NL}texture_filter = 0')
SR.append(f'[sub_resource type="QuadMesh" id="q_nui"]{NL}material = SubResource("m_nui"){NL}size = Vector2(160, 64)')
N_.append(f'[node name="NuiXa" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, 18, -60){NL}cast_shadow = 0{NL}mesh = SubResource("q_nui")')
# ---- hieu ung ----
def hu(ten, x, y, z, s_, **kw): N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}position = Vector3({x:.2f}, {y:.2f}, {z:.2f}){NL}script = ExtResource("{s_}")' + ''.join(f'{NL}{k} = {v}' for k, v in kw.items()))
def tu(X, Z, q, x, z): c_, s_ = math.cos(math.radians(q)), math.sin(math.radians(q)); return X + x * c_ + z * s_, Z - x * s_ + z * c_
def den(ten, x, y, z, e, r): N_.append(f'[node name="{ten}" type="OmniLight3D" parent="."]{NL}position = Vector3({x:.2f}, {y:.2f}, {z:.2f}){NL}light_color = Color(1, 0.76, 0.44, 1){NL}light_energy = {e}{NL}omni_range = {r}')
for i, (x_, z_) in enumerate(CHAU): hu(f'Lua{i}', x_, 1.45, z_ + .2, 's_lua', co=.62, nang_den=1.5, tam_den=4.6)
xa_, za_ = SAP['sap_an']
for i, (dx, y_) in enumerate(((-1.6, 2.5), (.4, 2.9), (2.4, 3.2))): hu(f'HoiNoi{i}', xa_ + dx, y_, za_ + .5, 's_ren', kieu='"hoi"')
hu('HoiTra', SAP['sap_tra'][0] - 1.6, 3.4, SAP['sap_tra'][1] + .4, 's_ren', kieu='"hoi"')
den('DenBep', xa_ + .6, 2.6, za_ + 1.2, 1.5, 5.5); den('DenTra', SAP['sap_tra'][0], 2.6, SAP['sap_tra'][1] + 1.2, 1.0, 4.5); den('DenSat', SAP['sap_sat'][0] + 2, 2.4, SAP['sap_sat'][1] + 1.0, .8, 4.0)
for k_, (x_, z_, q_) in NHA.items():
    ws = (-3.6, 0, 3.6) if 'lon' in k_ else (0,)
    for i, w_ in enumerate(ws): xq, zq = tu(x_, z_, q_, w_, 1.3); den(f'Den_{k_}_{i}', xq, 2.7, zq, 1.2, 4.6)
for i, w_ in enumerate((-2.4, 2.4)):
    den(f'DenCongBac{i}', w_, 3.4, ZB + 2.6, 1.1, 4.4); xq, zq = tu(*GD, w_, 2.2); den(f'DenCongDong{i}', xq, 3.4, zq, 1.1, 4.4)
hu('LuaMo', 31.6, 1.2, -13.8, 's_lua', co=.9, nang_den=3.0, tam_den=9.0)
# ngua (PixelLab, 8 khung) + ga + tia nang
for k_, x_, z_, t_, l_, f_ in (('ngua', *NG_D, 1.0, 'false', 5.0),):
    ext('Texture2D', RES + f'dong/{k_}.png', f't_{k_}')
    N_.append(f'[node name="{k_}" type="Node3D" parent="."]{NL}position = Vector3({x_}, 0, {z_}){NL}script = ExtResource("s_dong"){NL}anh = ExtResource("t_{k_}"){NL}fps = {f_}{NL}bong = true{NL}ti = {t_}{NL}lat = {l_}')
for g_ in (0, 1, 2): ext('Texture2D', f'res://canh/trung_chau/cho_dong/dong/ga_{g_}.png', f'ga{g_}')
for i, (g_, x_, z_) in enumerate(((0, 6.4, 12.4), (1, 15.4, 9.0), (2, -11.0, 9.4), (0, -7.0, 11.0))):
    N_.append(f'[node name="Ga{i}" type="Node3D" parent="."]{NL}position = Vector3({x_}, 0, {z_}){NL}script = ExtResource("s_dong"){NL}anh = ExtResource("ga{g_}"){NL}lang_thang = 1.2{NL}ti = 0.55')
ext('Shader', 'res://canh/khong_khi/tia_nang.gdshader', 'sh_tia')
SR.append(f'[sub_resource type="ShaderMaterial" id="m_tia"]{NL}shader = ExtResource("sh_tia"){NL}shader_parameter/manh = 0.15'); SR.append(f'[sub_resource type="QuadMesh" id="q_tia"]{NL}material = SubResource("m_tia"){NL}size = Vector2(3.2, 16)')
for i, (x_, z_, q_) in enumerate(((-21.0, -6.0, -26), (-4.5, -7.0, -24), (6.5, 4.0, -27), (19.5, -4.0, -25), (-12.0, 9.0, -24))):
    N_.append(f'[node name="TiaNang{i}" type="MeshInstance3D" parent="."]{NL}position = Vector3({x_}, 5.2, {z_}){NL}rotation_degrees = Vector3(0, 0, {q_}){NL}cast_shadow = 0{NL}mesh = SubResource("q_tia")')
# ---- nguoi ----
xg0, zg0 = tu(*GD, -3.4, 2.6); xg1, zg1 = tu(*GD, 3.4, 2.6)
NGUOI = [('BanDa', 'ban_da', BD_, 'rieng = 0.5'), ('BanTra', 'ban_tra', BT_, 'rieng = 0.5'),
         ('BanThit', 'ban_nam', (5.6, 4.8 + .6), 'rieng = 0.5'), ('BanGao', 'ban_nu', (15.2, 4.6), 'rieng = 0.5'), ('DauBep', 'dau_bep', (-12.6, 12.9), 'huong_dung = "trai"\nrieng = 0.6'),
         ('GacBac0', 'linh_tuan', (-2.9, ZB + 2.9), 'huong_dung = "xuong"'), ('GacBac1', 'linh_tuan', (2.9, ZB + 2.9), 'huong_dung = "xuong"'),
         ('GacDong0', 'linh_tuan', (round(xg0, 2), round(zg0, 2)), 'huong_dung = "trai"'), ('GacDong1', 'linh_tuan', (round(xg1, 2), round(zg1, 2)), 'huong_dung = "trai"'),
         ('PhuGanh', 'phu_ganh', [(10.2, 11.2, 7, 'len'), (4.0, 11.0, 0, ''), (4.2, 6.8, 0, ''), (6.4, 5.4, 0, ''), (2.0, -2.6, 0, ''), (-4.6, -6.4, 0, ''), (-5.4, -9.8, 6, 'len'), (-2.0, -4.6, 0, ''), (2.2, 6.4, 0, '')], 'toc = 1.2'),
         ('KhachDa', 'thu_sinh', [(-12.1, 4.5, 8, 'trai'), (-9.4, 8.2, 0, ''), (-7.4, 5.0, 7, 'len'), (-3.4, 7.0, 0, ''), (-9.4, 8.2, 0, '')], 'toc = 1.0'),
         ('TieuThu', 'tieu_thu', [(-21.0, -5.0, 0, ''), (-10.4, -7.2, 7, 'len'), (0.0, -6.0, 0, ''), (12.2, -7.2, 7, 'len'), (16.4, -2.6, 0, ''), (16.2, 0.6, 0, ''), (0.0, -2.4, 4, 'xuong')], 'toc = 1.0'),
         ('BaGia', 'ba_gia', [(17.4, 8.4, 8, 'xuong'), (16.6, 6.4, 7, 'len'), (22.0, 7.0, 4, 'trai')], 'toc = 0.7'),
         ('TreCon', 'tre_con', [(5.6, 10.4, 6, 'phai'), (-3.0, 12.2, 4, 'phai'), (-6.4, 9.0, 5, 'xuong'), (2.0, 8.4, 0, '')], 'co = 0.8\ntoc = 1.8')]
def v3(ds): return 'PackedVector3Array(' + ', '.join(f'{x:g}, 0, {z:g}' for x, z in ds) + ')'
for ten, a_, cho, them in NGUOI:
    ta = ext('Texture2D', f'res://canh/nguoi/{a_}.png', f'n_{ten}'); tk = ext('Texture2D', f'res://canh/nguoi/{a_}_khoi.png', f'k_{ten}')
    vt = (f'position = Vector3({cho[0]:g}, 0, {cho[1]:g}){NL}' if isinstance(cho, tuple) else
          f'duong = {v3([d[:2] for d in cho])}{NL}dung_tai = PackedFloat32Array({", ".join(str(d[2]) for d in cho)}){NL}nhin_tai = PackedStringArray({", ".join(chr(34) + d[3] + chr(34) for d in cho)}){NL}')
    N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_nguoi"){NL}{vt}anh = ExtResource("{ta}"){NL}khoi = ExtResource("{tk}"){NL}{them}')
# ---- cong ----
CONG = [('Tay', -28.6, sum(PHO_Z) / 2, (1.6, 5.2), 0, f'toi = "res://canh/kim/dai_tuyen_nguoi/dai_tuyen_nguoi.tscn"{NL}cong_den = "Dong"{NL}vao = Vector3(2.8, 0, 0){NL}huong_vao = "phai"'),
        ('Bac', 0, ZB + 1.3, (2.8, 1.6), 0, f'toi = "res://canh/kim/lang_tho_mo/lang_tho_mo.tscn"{NL}cong_den = "Nam"{NL}vao = Vector3(0, 0, 3.2){NL}huong_vao = "xuong"'),
        ('Dong', GD[0] + 1.4 * sa, GD[1] + 1.4 * ca, (3.0, 2.2), GD[2], 'khoa = "Chưa mở: Ải Bạch Môn"')]
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, x_, z_, (w, d), q_, them in CONG:
    SR.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 3, {d})')
    N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_:.2f}, 0, {z_:.2f}){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{them}')
    N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 1.5, 0){NL}' + (f'rotation_degrees = Vector3(0, {q_}, 0){NL}' if q_ else '') + f'shape = SubResource("hop_cong_{t_}")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1)
nd_ = c.index('[node '); c = c[:nd_] + (NL + NL).join(SR) + NL + NL + c[nd_:]
c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.62, 0.64, 0.8, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.72, 0.73, 0.88, 1)'),
               ('light_color = Color(1, 0.92, 0.78, 1)', 'light_color = Color(1, 0.89, 0.8, 1)'), ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 56.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_max_distance = 100.0'),
               ('rotation_degrees = Vector3(-48, -35, 0)', 'rotation_degrees = Vector3(-36, -35, 0)'), ('glow_intensity = 0.3', 'glow_intensity = 0.22'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.035'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\nco_buom = false\n\n[node name="ChienDau"')):
    assert a_ in c, a_; c = c.replace(a_, b_, 1)
open(OUT + 'cho_tuyet.tscn', 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat,', len(RANH), 'ranh, tuong', round(HT, 2), 'noc', round(NOC_A, 2), round(NOC_B, 2), round(NOC_C, 2), 'WA/WB', round(WA, 2), round(WB, 2))
