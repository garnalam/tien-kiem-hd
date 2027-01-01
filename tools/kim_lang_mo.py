"""Ban do Kim 05 - Lang Tho Mo Bac (theo anh chot gen_ai/ban_do/kim/y_tuong/lang_tho_mo_chot.png,
   bo cuc user duyet 19/12: gen_ai/ban_do/kim/lang_tho_mo/ban_phac_bo_cuc.png). Khuon mau: tools/kim_cho_tuyet.py.
   py tools/kim_lang_mo.py <thu-muc-project>
   Lang nui KHONG co quai. Bac: cua mo khung go trong vach da, ray cong ra san, xe goong chay; 5 nha go mai doc phu tuyet day.
   Nam: duong da ve Cho Tuyet. Dong bac: duong nui len Deo Tuyet (khoa). Cua mo: Mo Sat Sau (khoa)."""
import os, sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageOps
from scipy import ndimage as nd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ban_do import U, T, DOC, bo_o, ghep_nen, Atlas, M, dai, rung, viet_canh, lat2, _qa, _tri, phong_m, xoay_m, cau_thang
from khoi_nha import dun_khoi, hop6, cot_go, nha_mo, rao_3d
from khoi_go import thanh, luoi, mai_tuyet, vach_nui, cong_muot, duong_ray

G = sys.argv[1]; KIM = G + '/gen_ai/ban_do/kim/'; AI = KIM + 'lang_tho_mo/ai/'; CH_ = KIM + 'cho_tuyet/ai/'; PR = KIM + 'pho_ren_kiem/ai/'; KD = KIM + 'kim_dien/ai/'; DT_ = KIM + 'dai_tuyen_nguoi/ai/'
OUT = G + '/canh/kim/lang_tho_mo/'; os.makedirs(OUT, exist_ok=True)
RES = 'res://canh/kim/lang_tho_mo/'; NL = '\n'
rng = np.random.default_rng(505)

W0, D0 = 104, 72                                                              # user 19/12: 'cac nha san sat nhau qua, chat choi' -> noi san, gian nha
SAN = [(-34.6, -7), (-25, -12.6), (28.6, -12.6), (33, -5), (32.6, 8), (34, 19), (29, 23.2), (-30, 23.2), (-34.6, 17)]
NHA = dict(lo_ren=(-19.4, -7.0, -12), quan_com=(-29.6, 6.0, 26), nha_o=(-17.6, 18.6, -10), nha_truong=(21.4, -6.2, -14), nha_tro=(27.4, 16.0, -20))   # x, z mat tien, xoay
XM, ZM = 1.4, -14.4                                                            # cua mo
RAY = [(XM, -17.6), (XM, -15), (XM, -12), (.6, -9.2), (-1.6, -6.6), (-4.8, -4.9), (-9.4, -4.2)]
DEO = [(26.4, 1.4), (28.8, -1.4), (31.6, -4.4), (35.6, -8.3), (41.6, -10.9), (52.0, -11.9)]          # duong nui len Deo Tuyet
VACH_T = [(-52, -2), (-42, -5), (-35.6, -10.6), (-27, -14.2), (-12, -14.6), (XM - 6.2, -14.9)]
VACH_D = [(XM + 6.2, -14.9), (14, -14.8), (27, -15.4), (34, -18), (42, -18.2), (52, -17.4)]
CHAU = [(-11.4, 21.2), (-14.0, -1.8), (-7.0, 10.6)]
DEN = [(-6.4, -11.6, 0), (-12.2, 4.2, 0), (14.2, -2.6, 1), (-5.0, 20.2, 0), (5.0, 20.2, 1), (31.4, 5.4, 1), (-29.6, -5.4, 0), (12.4, 9.4, 1)]
CO = [(-6.2, 22.2), (6.2, 22.2), (-10.6, -10.2), (16.6, .8)]
TW, TH = round(W0 / (T * U)), round(D0 / (T * U))
px = lambda x, z: (round((x + W0 / 2) / U), round((z + D0 / 2) / U))

# ---------------- mat dat: 0 dat, 1 tuyet ----------------
S_ = 8
def mat_na(ds, rong=0):                                                        # mat na tren luoi min S_ diem / don vi
    im = Image.new('L', (W0 * S_, D0 * S_)); d = ImageDraw.Draw(im); q = [((x + W0 / 2) * S_, (z + D0 / 2) * S_) for x, z in ds]
    if rong: [d.ellipse((x - rong * S_, y - rong * S_, x + rong * S_, y + rong * S_), fill=255) for x, y in q]; d.line(q, fill=255, width=round(2 * rong * S_))
    else: d.polygon(q, fill=255)
    return np.array(im) > 0
DEO_C = [tuple(p) for p in cong_muot(DEO)]; RAY_C = [tuple(p) for p in cong_muot(RAY)]
dat_ = mat_na(SAN) | mat_na(DEO_C, 2.6) | mat_na([(0, 18), (0, 35)], 3.2) | mat_na([(XM, -18), (XM, -10)], 3.4)
trong = nd.distance_transform_edt(dat_) / S_; ngoai = nd.distance_transform_edt(~dat_) / S_; kc = trong - ngoai
hat = nd.gaussian_filter(rng.standard_normal(kc.shape), 1.1 * S_); hat /= hat.std()
kc = kc + hat * .55
for x_, z_, r_ in ((-11.2, -11.8, 1.8), (13.6, 21.6, 2.2), (-17.4, 5.8, 1.6), (17.4, -.2, 1.7), (5.8, -12.6, 1.5), (-27.0, -3.4, 2.2), (11.2, 5.6, 1.5), (-4.4, -.6, 1.0), (28.6, 4.6, 2.4), (-5.2, 6.4, 1.1), (6.2, 10.2, 1.8), (-26.6, 22.0, 2.4), (-11.6, -7.0, 1.0), (19.4, 9.0, 1.8), (-20.6, 12.0, 1.4), (-32.4, 14.4, 1.8), (31.8, 11.2, 1.4), (-1.0, 2.6, .8)):
    yy, xx = np.mgrid[0:D0 * S_, 0:W0 * S_]; r = np.hypot(xx / S_ - W0 / 2 - x_, (yy / S_ - D0 / 2 - z_) * 1.4); kc = np.minimum(kc, r - r_ + hat * .4)
V = np.ones((TH + 1, TW + 1), int)
for r in range(TH + 1):
    for c_ in range(TW + 1): V[r, c_] = int(kc[min(D0 * S_ - 1, round(r * T * U * S_)), min(W0 * S_ - 1, round(c_ * T * U * S_))] < .35)
def toi(im, k=(.92, .93, .96), xam=0.):
    a = np.array(im.convert('RGBA')).astype(float); a[..., :3] *= k
    if xam: L = a[..., :3] @ np.array([.3, .59, .11]); a[..., :3] = a[..., :3] * (1 - xam) + L[..., None] * xam
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))
BO = bo_o(AI + 'o_dat'); BD = bo_o(G + '/gen_ai/ban_do/trung_chau/o_nen/duong'); D_NHO, D_LON = BD[(1, 1, 1, 1)][0], BD[(0, 0, 0, 0)][0]
a = np.array(ghep_nen(V, {1: BO}, rng).convert('RGBA')).astype(float)
_h, _w = a.shape[:2]; _l = [nd.gaussian_filter(rng.standard_normal((_h // 2 + 1, _w // 2 + 1)), 9) for _ in range(2)]; _l = [np.kron(l_ / l_.std() * 5.5, np.ones((2, 2)))[:_h, :_w] for l_ in _l]      # uon mep tuyet cho khoi vuong theo o
_y, _x = np.mgrid[0:_h, 0:_w]; a = a[np.clip(_y + _l[0], 0, _h - 1).round().astype(int), np.clip(_x + _l[1], 0, _w - 1).round().astype(int)]
tuyet = a[..., 0] - a[..., 2] < 12; H_, W_ = a.shape[:2]
def on(sig, chia=4):
    n_ = nd.gaussian_filter(rng.standard_normal((H_ // chia, W_ // chia)), sig); n_ /= n_.std(); return np.kron(n_, np.ones((chia, chia)))[:H_, :W_]
def lop(tex, k): return np.array(lat2(tex.convert('RGBA'), W0 / U, D0 / U)).astype(float)[..., :3] * k
def phong(m_): return np.array(Image.fromarray((m_ * 255).astype(np.uint8)).resize((W_, H_), Image.BILINEAR)).astype(float) / 255
L_ = a[..., :3] @ np.array([.3, .59, .11]); dat = ~tuyet
NL_ = Image.open(AI + 'nen_lang.png').convert('RGBA').crop((32, 30, 228, 222)); n_ = np.array(NL_).astype(float); n_[n_[..., 3] < 128, :3] = np.median(n_[n_[..., 3] >= 128, :3], axis=0); NL_ = Image.fromarray(n_.astype(np.uint8)).convert('RGB')   # nen dat da (PixelLab), lat guong cho lien mach
doi_ = Image.new('RGB', (NL_.width * 2, NL_.height * 2)); [doi_.paste(i_, (x_, y_)) for i_, x_, y_ in ((NL_, 0, 0), (ImageOps.mirror(NL_), NL_.width, 0), (ImageOps.flip(NL_), 0, NL_.height), (ImageOps.flip(ImageOps.mirror(NL_)), NL_.width, NL_.height))]
lon = np.kron((V[:-1, :-1] | V[1:, :-1] | V[:-1, 1:] | V[1:, 1:]), np.ones((T, T), int)) > 0; he = np.where(lon, np.clip(L_ / np.median(L_[dat]), .5, 1.08), 1.)
a[dat, :3] = (np.array(lat2(doi_.convert('RGBA'), W0 / U, D0 / U)).astype(float)[..., :3] * np.array([1.1, 1.12, 1.12]) * he[..., None])[dat]; L_ = a[..., :3] @ np.array([.3, .59, .11]); a[dat, :3] = (a[..., :3] * .6 + L_[..., None] * .4 * np.array([1.03, .99, 1.02]))[dat]
ha = np.array(Image.fromarray((np.clip(kc, -4, 4) * 30 + 125).astype(np.uint8)).resize((W_, H_), Image.BILINEAR)).astype(float) / 30 - 125 / 30
duong = phong(mat_na([(0, 16), (0, 36)], 2.7) | mat_na(DEO_C, 1.9)) > .5
toa = nd.gaussian_filter(phong(mat_na([(0, 17), (1.4, 8), (1.2, -3), (8, 2.6)], 3.4)), 60)
m1 = dat & ((on(7) * .45 + on(1.4) * .2 + toa * 1.1) > .78); m2 = dat & duong
da1, da2 = lop(D_LON, (.98, .92, .96)), lop(D_NHO, (.96, .93, 1.02))
a[m1, :3] = (a[..., :3] * .58 + da1 * .42)[m1]
v_ = duong & nd.binary_erosion(duong, iterations=2); a[m2, :3] = da2[m2]; a[m2 & ~v_, :3] *= .72
loang = np.clip(on(9) * .5 + .1, 0, 1); a[..., :3] *= (1 - .13 * loang * dat)[..., None]
bui = (on(1.2) * .5 + on(5) * .5 > .3 + np.maximum(0, ha) * .5) & dat & ~duong; a[bui, :3] = a[bui, :3] * .42 + np.array([214, 224, 242]) * .58
than_ = nd.gaussian_filter((phong(mat_na(RAY_C, 1.25)) > .5).astype(float), 8) + on(1.2) * .12 > .5              # da dam, bui than duoi ray
a[than_, :3] = a[than_, :3] * .45 + np.array([92, 84, 92]) * .42
tb_ = np.array([228, 234, 247]); a[tuyet, :3] = a[tuyet, :3] * .5 + tb_ * .49
yy, xx = np.mgrid[0:H_, 0:W_]; vach_ = .75 + .25 * np.clip(on(2), -1, 1)
SANG = [(x_, z_ + .6, 2.1, .6) for x_, z_ in CHAU] + [(x_ + (.9 if not l_ else -.9), z_ + .6, 1.7, .4) for x_, z_, l_ in DEN] + [(x_ + math.sin(math.radians(q_)) * 1.9, z_ + 1.9, 2.8, .55) for x_, z_, q_ in NHA.values()] + [(XM, -12.6, 3.0, .5)]
for cx, cz, r_, k in SANG:
    X, Z = px(cx, cz); g = np.exp(-(((xx - X) * U / r_) ** 2 + ((yy - Z) * U / r_) ** 2)) * k * vach_
    a[..., :3] += g[..., None] * np.array([88, 44, 2]) * np.where(tuyet, .45, 1)[..., None]
Image.fromarray(a.clip(0, 255).astype(np.uint8)).save(OUT + 'nen.png')
t_ = np.array(BO[(1, 1, 1, 1)][0].convert('RGBA')).astype(float); t_[..., :3] = t_[..., :3] * .5 + tb_ * .49; TUYET = Image.fromarray(t_.clip(0, 255).astype(np.uint8)); TUYET.save(OUT + 'tuyet_ngoai.png')

# ---------------- vat the ----------------
def anh(k, d=AI): im = Image.open(d + k + '.png').convert('RGBA'); return im.crop(im.getbbox())
tho = lambda k, d=AI: Image.open(d + k + '.png').convert('RGBA')
at = Atlas(4096); MH = {}
MQ, MN_, MT, MR = tho('mat_quan'), tho('mat_nha'), tho('mat_truong'), tho('mat_tro'); MA = tho('mai_tuyet'); DK = tho('da_ke'); XTay = anh('xuong_tay', PR)
AM = (1.3, 1.16, 1.02)                                                         # go am, sang hon go Pho Ren (anh chot: go nau vang)
DG_ = tho('dam_go'); DG_T, DG_N = DG_.crop((12, 7, 234, 30)), DG_.crop((12, 10, 234, 19)); GO_X = toi(DG_N, (.72, .64, .62)); GO_S = toi(DG_N.rotate(90, expand=True), (.68, .6, .58)); VAN = toi(MA.crop((24, 72, 232, 84)), (.78, .74, .78))
DAU = toi(tho('dong_cui', PR).crop((31, 52, 41, 62)), (1.5, 1.5, 1.35), .35)   # dau khuc go tron
DA_K = toi(DK.crop((6, 31, 246, 48)), (1.12, 1.1, 1.12)); DA_M = toi(D_LON, (.96, .95, 1.04)); M_T = toi(tho('mai_rom').crop((79, 38, 189, 101)), (.99, .93, .96), .35); REM = MA.crop((24, 54, 232, 67)); VUA = toi(MR.crop((30, 36, 40, 58)), (.92, .9, .92)); CUA_S = MR.crop((42, 32, 70, 60))
CO_X = anh('co_xanh', CH_); GOONG = tho('goong'); QUANG = toi(GOONG.crop((24, 13, 58, 25)), (1.1, 1.1, 1.2)); CD = tho('cot_den_go'); DEN_G = CD.crop((39, 24, 56, 64)); DEN_G = DEN_G.crop(DEN_G.getbbox()); LO_G = XTay.crop((119, 149, 156, 189))
TT = lat2(TUYET, 64, 64)

def mat(m, im, hop_, tl, y0, z, x=0., cao=1.):
    b = im.crop(hop_); w, h = b.width * U * tl / 2, b.height * U * DOC * tl * cao; _qa(m, b, (x - w, y0, z), (x + w, y0, z), (x + w, y0 + h, z), (x - w, y0 + h, z), (0, 0, 1)); return w, h

def tuyet_phu(m, x0, x1, z0, z1, y, day=.16):
    """goi tuyet mem nam tren mat phang (dau cot, xa, tuong)"""
    n = max(3, round((x1 - x0) / .35) + 1); xs = np.linspace(x0, x1, n); on_ = nd.gaussian_filter(rng.standard_normal(n), .8); on_ = on_ / (np.abs(on_).max() + 1e-6) * .3
    P = np.zeros((4, n, 3)); ce = np.where((np.arange(n) == 0) | (np.arange(n) == n - 1), .35, 1.)
    for r, (zz, k) in enumerate(((z0 + .05, -.25), (z0 - .04, .8), (z1 + .04, .8), (z1 - .05, -.25))): P[r, :, 0] = xs; P[r, :, 1] = y + day * k * (1 + on_) * (ce if k > 0 else 1); P[r, :, 2] = zz
    luoi(m, P, TT, np.stack(np.meshgrid(np.clip((xs - x0) / U % 62, 1, 62), (1, 8, 20, 28)), -1))
    for x_, s in ((x0, -1), (x1, 1)):
        f, b = (z0, z1) if s > 0 else (z1, z0); _qa(m, TT.crop((0, 0, 8, 4)), (x_, y - .03, f), (x_, y - .03, b), (x_, y + day * .35, b), (x_, y + day * .35, f), (s, 0, 0))

def than(m, x0, x1, y0, y1, D, tex, n=2, cot=GO_S):
    hop6(m, x0, x1, y0, y1, -.06, -D, tex)
    for sd, x_ in ((-1, x0), (1, x1)):
        for z_ in [-.1] + [-D * i / n for i in range(1, n)] + [-D + .12]: hop6(m, x_ - .15, x_ + .15, y0, y1, z_ + .15, z_ - .15, cot)
        for y_ in (y0, (y0 + y1) / 2 - .5, y1 - .26): hop6(m, x_ - .1, x_ + .1, y_, y_ + .24, -.05, -D, GO_X)

def cua_hong(m, x, sd, y, zc, tl=1.1):
    w, h = CUA_S.width * U * tl / 2, CUA_S.height * U * DOC * tl; xo = x + sd * .17
    _qa(m, CUA_S, (xo, y, zc + sd * w), (xo, y, zc - sd * w), (xo, y + h, zc - sd * w), (xo, y + h, zc + sd * w), (sd, 0, 0)); hop6(m, *sorted((x, xo + sd * .14)), y - .1, y + .04, zc + w + .1, zc - w - .1, GO_X); tuyet_phu(m, *sorted((x, xo + sd * .16)), zc + w + .1, zc - w - .1, y + .04, .07)

DH = tho('dau_hoi')
def dau_hoi(m, ds, n):
    """tam giac dau hoi: ds = (trai, phai, dinh)"""
    b = DH.crop((10, 8, 134, 80)); ax, ay = at.patch(b); _tri(m, ds, [(ax + 1, ay + 70), (ax + 123, ay + 70), (ax + 62, ay + 1)], n)

def mai_doc(m, xa, xb, zc, hz, ye, RH, seed, day=.38, go=True):
    """mai hai doc phu tuyet day, noc chay theo x tu xa toi xb; khuc go tron lo ra hai dau noc + hai dau diem"""
    mc = [(ye, zc + hz), (ye + RH * .47, zc + hz * .5), (ye + RH, zc), (ye + RH * .47, zc - hz * .5), (ye, zc - hz)]
    mai_tuyet(m, xa, xb, mc, M_T, GO_X if go else None, REM, day=day, rng=np.random.default_rng(seed))
    for y_, z_, r_ in ((ye + RH - .2, zc, .4), (ye - .1, zc + hz - .24, .32), (ye - .1, zc - hz + .24, .32)): thanh(m, (xa - .28, y_, z_), (xb + .28, y_, z_), r_, r_, GO_X, DAU)
    return ye + RH

def nen_nha(m, w, D, san, hien=.9, bac=1.2, xb=0.):
    hop6(m, -w - .5, w + .5, 0, san, hien, -D - .3, DA_K, DA_M); hop6(m, xb - bac, xb + bac, 0, san * .5, hien + .42, hien, DA_K, DA_M); tuyet_phu(m, -w - .52, xb - bac - .3, hien + .02, hien - .5, san, .13); tuyet_phu(m, xb + bac + .3, w + .52, hien + .02, hien - .5, san, .13)

def nha_go(m, im, hop_, tl, D, tex, RH, seed, san=.32, cao=1., them=0., chia=.75, bac=1.2, xb=0., doc=False):
    """nha go mai doc: mat tien that + than khoi + dau hoi + mai tuyet. doc=True: noc chay vao trong, dau hoi quay ra san. them: vach go noi tren mat tien."""
    w, h = mat(m, im, hop_, tl, san, 0, cao=cao); nen_nha(m, w, D, san, bac=bac, xb=xb); y1 = san + h + them
    than(m, -w, w, san, y1, D, tex)
    if them: _qa(m, lat2(VAN, 2 * w / U, them / U), (-w, san + h, .0), (w, san + h, .0), (w, y1, .0), (-w, y1, .0), (0, 0, 1))
    for x_ in (-w + .02, w - .02): hop6(m, x_ - .2, x_ + .2, san, y1, .16, -.24, GO_S)
    hop6(m, -w - .1, w + .1, san + h - .06, san + h + .26, .14, -.1, GO_X)
    if not doc:
        noc = mai_doc(m, -w - chia, w + chia, -D / 2, D / 2 + .6, y1 - .18, RH, seed)
        for s in (-1, 1): dau_hoi(m, [(s * (w + .06), y1 - .3, s * D / 2 - D / 2), (s * (w + .06), y1 - .3, -s * D / 2 - D / 2), (s * (w + .06), noc - .06, -D / 2)], (s, 0, 0))
    else:
        i0 = len(m.v); noc = mai_doc(m, -.95, D + .6, 0, w + .7, y1 - .3, RH, seed); xoay_m(m, 90, 0, 0, i0)
        dau_hoi(m, [(-w - .1, y1 - .3, .07), (w + .1, y1 - .3, .07), (0, noc - .06, .07)], (0, 0, 1)); dau_hoi(m, [(w, y1 - .3, -D - .05), (-w, y1 - .3, -D - .05), (0, noc - .06, -D - .05)], (0, 0, -1))
    return w, y1, noc

def ong_khoi(m, x, z, y0, y1, r=.62, chan=0.):
    if chan: hop6(m, x - r - .4, x + r + .4, y0, chan, z + r + .3, z - r - .3, DA_K, TT.crop((0, 0, 28, 28))); tuyet_phu(m, x - r - .42, x + r + .42, z + r + .32, z + r - .02, chan, .16)
    hop6(m, x - r, x + r, y0, y1, z + r, z - r, DA_K); r2 = r + .16; hop6(m, x - r2, x + r2, y1, y1 + .34, z + r2, z - r2, DA_K, Image.new('RGBA', (30, 30), (34, 31, 38, 255)))
    for a_, b_, c_, d_ in ((-r2, r2, r2, r2 - .3), (-r2, r2, -r2 + .3, -r2), (-r2, -r2 + .3, r2, -r2), (r2 - .3, r2, r2, -r2)): tuyet_phu(m, x + a_, x + b_, z + c_, z + d_, y1 + .34, .2)

def den_treo(m, x, y, z, tl=.9): dun_khoi(m, DEN_G, .34, x, y - DEN_G.height * U * DOC * tl, z + .17, tl, sau=True)

# ---- 1. lo ren lang: mo mat tien, lo gach do lua, ong khoi da lon ben trai ----
m = M(at); WR, DR, HR = 7.4, 4.6, 4.0
nha_mo(m, WR, DR, HR, GO_S, VAN, DA_K, DA_M, XTay.crop((89, 121, 181, 188)), mo=4.0, XA=GO_X, lung=.95)
z1 = -DR + .24; z0 = z1 + 1.2; hop6(m, -1.2, 1.2, .28, 2.6, z0, z1, DA_K, DA_M); hop6(m, -.8, .8, 2.6, HR, z0 - .3, z1, DA_K); _qa(m, LO_G, (-.95, .28, z0 + .02), (.95, .28, z0 + .02), (.95, 2.5, z0 + .02), (-.95, 2.5, z0 + .02), (0, 0, 1))
NOC1 = mai_doc(m, -WR / 2 - .8, WR / 2 + .8, -DR / 2, DR / 2 + .75, HR - .1, 3.0, 11)
for s in (-1, 1): dau_hoi(m, [(s * (WR / 2 + .06), HR - .3, s * DR / 2 - DR / 2), (s * (WR / 2 + .06), HR - .3, -s * DR / 2 - DR / 2), (s * (WR / 2 + .06), NOC1 - .06, -DR / 2)], (s, 0, 0))
OK1 = (-WR / 2 - 1.35, -DR / 2 + .5); ong_khoi(m, *OK1, 0, NOC1 + .9, .78, 3.0)
for x_ in (-2.0, 2.0): den_treo(m, x_, HR - .45, .16, .8)
MH['lo_ren'] = m
# ---- 2. quan com tho: mat tien rem xanh, mai hien mot doc co cot, mai chinh cao hon ----
m = M(at); W2, Y2, NOC2 = nha_go(m, MQ, (14, 20, 192, 79), 1.14, 5.2, VUA, 3.3, 12, them=.95, bac=1.5, doc=True)
h2 = Y2 - .95; mai_tuyet(m, -W2 - .5, W2 + .5, [(h2 - .2, 1.55), (h2 + .62, .05)], M_T, GO_X, REM, day=.3, rng=np.random.default_rng(22))
hop6(m, -W2 - .5, W2 + .5, 0, .3, 1.7, .9, DA_K, DA_M)
for x_ in (-W2 + .1, -1.75, 1.75, W2 - .1): cot_go(m, x_, 1.25, .3, h2 - .28, GO_S, DA_K, .16)
hop6(m, -W2 - .2, W2 + .2, h2 - .5, h2 - .22, 1.4, 1.12, GO_X)
for x_ in (-W2 + .9, W2 - .9): den_treo(m, x_, h2 - .5, 1.25, .8)
for s in (-1, 1): cua_hong(m, s * W2, s, 1.5, -2.5)
ong_khoi(m, 2.4, -3.4, Y2, NOC2 + .9, .5); MH['quan_com'] = m
# ---- 3. nha o + kho cui ben trai ----
m = M(at); W3, Y3, NOC3 = nha_go(m, MN_, (21, 20, 153, 63), 1.42, 4.2, VAN, 2.8, 13, cao=1.06, xb=1.75, bac=1.0)
xk0, xk1 = -W3 - 3.0, -W3 - .1; GOC = toi(tho('dong_cui', PR).crop((26, 64, 70, 88)), (1.45, 1.35, 1.2), .25)
for i in range(3): hop6(m, xk0 + .25, xk1, .08 + i * .78, .08 + (i + 1) * .78, -.5 - i * .06, -3.2, GOC)
for x_ in (xk0 + .1, xk1 - .05):
    for z_ in (.35, -3.5): hop6(m, x_ - .14, x_ + .14, 0, 2.8, z_ + .14, z_ - .14, GO_S)
hop6(m, xk0 - .1, xk1 + .1, 2.6, 2.86, .48, .22, GO_X); mai_tuyet(m, xk0 - .45, xk1 + .1, [(2.75, .9), (3.3, -1.5), (3.6, -3.7)], M_T, GO_X, REM, day=.32, rng=np.random.default_rng(23))
for s in (-1, 1): cua_hong(m, s * W3, s, 1.4, -2.2)
den_treo(m, W3 + .1, Y3 - .55, .5, .85); MH['nha_o'] = m
# ---- 4. nha truong mo tren be da ----
m = M(at); W4, Y4, NOC4 = nha_go(m, MT, (24, 29, 152, 72), 1.42, 4.6, VUA, 3.1, 14, cao=1.06, bac=1.1, doc=True)
for s in (-1, 1): cua_hong(m, s * W4, s, 1.4, -2.2)
ong_khoi(m, 1.9, -3.0, Y4 + .3, NOC4 + .95, .48); den_treo(m, -1.9, Y4 - .25, .5, .8); den_treo(m, 1.9, Y4 - .25, .5, .8); MH['nha_truong'] = m
HB = 1.25; m = M(at); WB, DB = 9.8, 8.0                                         # be da ke, tuyet phu vien, bac da truoc cua
hop6(m, -WB / 2, WB / 2, 0, HB, 2.5, 2.5 - DB, DA_K, DA_M)
for a_, b_, c_, d_ in ((-WB / 2 - .06, -1.5, 2.56, 1.7), (1.5, WB / 2 + .06, 2.56, 1.7), (-WB / 2 - .06, -WB / 2 + .6, 1.7, 2.5 - DB), (WB / 2 - .6, WB / 2 + .06, 1.7, 2.5 - DB)): tuyet_phu(m, a_, b_, c_, d_, HB, .2)
i0 = len(m.v); cau_thang(m, 2.4, HB, 1.7, DA_M, DA_K, DA_K, TT); xoay_m(m, 0, 0, 4.2, i0); MH['be_da'] = m
# ---- 5. nha tro: dau hoi quay ra san (noc chay vao trong) ----
m = M(at); W5, Y5, NOC5 = nha_go(m, MR, (30, 24, 176, 66), 1.42, 5.4, VUA, 3.3, 15, cao=1.14, doc=True, bac=1.3)
for s in (-1, 1): cua_hong(m, s * W5, s, 1.4, -1.6); cua_hong(m, s * W5, s, 1.4, -3.9)
den_treo(m, -W5 - .1, Y5 - .6, .6, .85); den_treo(m, W5 + .1, Y5 - .6, .6, .85); MH['nha_tro'] = m

# ---- 7. cua mo: khung go lon + ham that (tranh long ham dat sau) ----
m = M(at); HM = 7.0; LM = tho('long_mo').crop((14, 9, 131, 86)); TOI = toi(tho('vach_mo').crop((150, 60, 250, 160)), (.62, .56, .6)); GLN = toi(DG_T, (.84, .75, .72)); GL = GLN.rotate(90, expand=True)
_qa(m, LM, (-3.9, 0, -3.1), (3.9, 0, -3.1), (3.9, 6.5, -3.1), (-3.9, 6.5, -3.1), (0, 0, 1))
for s in (-1, 1):
    f_, b_ = (0, -3.1) if s < 0 else (-3.1, 0)
    _qa(m, TOI, (s * 3.9, 0, f_), (s * 3.9, 0, b_), (s * 3.9, 6.5, b_), (s * 3.9, 6.5, f_), (-s, 0, 0)); hop6(m, s * 4.45 - .55, s * 4.45 + .55, 0, HM - .7, .75, -.4, GL); hop6(m, s * 4.45 - .75, s * 4.45 + .75, 0, .55, .95, -.5, DA_K); tuyet_phu(m, s * 4.45 - .77, s * 4.45 + .77, .97, .7, .55, .14)
    hop6(m, s * 3.55 - .25, s * 3.55 + .25, 0, HM - 1.1, -1.2, -1.7, GO_S); thanh(m, (s * 3.9, 4.2, .5), (s * 2.0, HM - .75, .5), .42, .46, GLN, DAU)
    den_treo(m, s * 3.05, HM - 1.35, .55, 1.15)
    for y_ in (1.7, 5.6): hop6(m, s * 4.45 - .6, s * 4.45 + .6, y_, y_ + .22, .8, -.4, Image.new('RGBA', (8, 8), (62, 58, 72, 255)))                # dai sat om cot
_qa(m, TOI, (-3.9, 6.45, -3.1), (3.9, 6.45, -3.1), (3.9, 6.45, 0), (-3.9, 6.45, 0), (0, -1, 0)); hop6(m, -3.8, 3.8, HM - 1.3, HM - .85, -1.2, -1.7, GO_X)
thanh(m, (-5.9, HM - .35, .2), (5.9, HM - .35, .2), 1.15, .72, GLN, DAU); thanh(m, (-5.3, HM + .25, .1), (5.3, HM + .25, .1), .95, .5, GLN, DAU)
for z_ in (-.9, -2.0, -3.1): hop6(m, -4.9, 4.9, HM - .1, HM + .35, z_ + .5, z_ - .5, GO_X, TT)                  # dam noc ham chay vao nui
tuyet_phu(m, -5.4, 5.4, .62, -.5, HM + .5, .3); [hop6(m, *x_, 0, HM + .3, -.4, -6.0, TOI, TT) for x_ in ((-5.6, -3.9), (3.9, 5.6))]; hop6(m, -5.6, 5.6, 6.5, HM + .3, -3.4, -6.4, TOI, TT); tuyet_phu(m, -5.5, 5.5, -.5, -6.6, HM + .3, .6); tuyet_phu(m, -5.95, -5.3, .8, -.4, HM, .2); tuyet_phu(m, 5.3, 5.95, .8, -.4, HM, .2)
dun_khoi(m, CO_X, .08, 0, HM - 2.75, .98, .72); MH['cua_mo'] = m
# ---- 8. ray + cuc chan cuoi ray ----
SAT = toi(GOONG.crop((24, 27, 28, 44)), (.9, .9, 1.05), .6); m = M(at); duong_ray(m, RAY, GO_S, SAT)
MH['ray'] = m
m = M(at); [thanh(m, (0, 0, z_), (0, 1.15, z_), .3, .3, GO_S, DAU) for z_ in (-.7, .7)]; thanh(m, (.1, .85, -1.1), (.1, .85, 1.1), .36, .4, GLN, DAU); [thanh(m, (-.9, .05, z_), (-.05, .9, z_), .2, .2, GO_X) for z_ in (-.7, .7)]; tuyet_phu(m, -.12, .3, 1.1, -1.1, 1.05, .12); MH['chan_ray'] = m
# ---- dong quang, xe goong ----
def dong(m, rx, rz, h, x=0., y=0., z=0., tex=None, seed=1, n=9):
    g = np.random.default_rng(seed); t = np.linspace(-1, 1, n); P = np.zeros((n, n, 3)); cuc = g.uniform(-.5, 1, (n, n))
    for r in range(n): P[r, :, 0] = x + t * rx; P[r, :, 2] = z - t[r] * rz; P[r, :, 1] = y + h * np.sqrt(np.clip((1 - t ** 2) * (1 - t[r] ** 2), 0, 1)) + cuc[r] * .16 * ((np.abs(t) < .95) & (abs(t[r]) < .95))
    te = lat2(tex or QUANG, 2 * rx / U, 2 * rz / U + 4); luoi(m, P, te, np.stack(np.meshgrid((t + 1) / 2 * (te.width - 1), (1 - (t + 1) / 2) * (te.height - 1)), -1))
BEN_X, DAU_X, BANH = GOONG.crop((24, 27, 70, 44)), GOONG.crop((12, 24, 28, 45)), GOONG.crop((26, 41, 42, 59)); SAT2 = toi(GOONG.crop((24, 27, 28, 44)), (.8, .8, .95), .7)
m = M(at); lb, lt, wb, wt, yb, yt = .95, 1.35, .5, .82, .62, 1.62
for s in (-1, 1):
    q = [(-lb, yb, s * wb), (lb, yb, s * wb), (lt, yt, s * wt), (-lt, yt, s * wt)]; _qa(m, BEN_X, *(q if s > 0 else (q[1], q[0], q[3], q[2])), (0, -.3, s))
    q = [(s * lb, yb, wb), (s * lb, yb, -wb), (s * lt, yt, -wt), (s * lt, yt, wt)]; _qa(m, DAU_X, *(q if s > 0 else (q[1], q[0], q[3], q[2])), (s, -.3, 0))
    hop6(m, -lt - .05, lt + .05, yt - .1, yt + .06, s * wt + .07, s * wt - .07, SAT2); hop6(m, s * lt - .07, s * lt + .07, yt - .1, yt + .06, wt, -wt, SAT2)
    for x_ in (-.62, .62): dun_khoi(m, BANH, .14, x_, .2, s * .62 + .07, .86, sau=True)
hop6(m, -lb, lb, yb - .14, yb, wb, -wb, SAT2); dong(m, lt - .04, wt - .04, .72, 0, yt - .08, 0, seed=3); MH['goong'] = m
# ---- 10. gian can cau ----
m = M(at)
for sx in (-1, 1):
    for sz in (-1, 1): thanh(m, (sx * 2.0, 0, sz * 1.5), (sx * 1.7, 4.6, sz * 1.3), .42, .42, GL, DAU); hop6(m, sx * 2.0 - .36, sx * 2.0 + .36, 0, .3, sz * 1.5 + .36, sz * 1.5 - .36, DA_K)
for y_, k in ((1.5, 1.0), (3.5, .9)):
    hop6(m, -2.1 * k, 2.1 * k, y_, y_ + .2, 1.75 * k, -1.75 * k, GLN, VAN)
    for s in (-1, 1): thanh(m, (-2.3 * k, y_ + .62, s * 1.7 * k), (2.3 * k, y_ + .62, s * 1.7 * k), .2, .34, GLN, DAU); thanh(m, (s * 2.1 * k, y_ + .62, -1.8 * k), (s * 2.1 * k, y_ + .62, 1.8 * k), .2, .34, GLN, DAU)
    tuyet_phu(m, -2.3 * k, 2.3 * k, 1.8 * k, 1.6 * k, y_ + .79, .1); dong(m, 1.85 * k, 1.5 * k, 1.05, 0, y_ + .3, 0, seed=int(y_ * 10))
for s in (-1, 1): thanh(m, (s * 1.95, .3, 1.55), (-s * 1.9, 1.5, 1.62), .2, .2, GLN); thanh(m, (s * 1.85, 1.8, 1.5), (-s * 1.75, 3.4, 1.45), .18, .18, GLN)
thanh(m, (-.4, 3.6, -.6), (-.4, 7.4, -.6), .5, .5, GL, DAU); TAY = (-4.1, 8.0); thanh(m, (1.6, 6.3, -.6), (TAY[0] - .35, TAY[1] + .12, -.6), .44, .52, GLN, DAU); thanh(m, (-.5, 5.4, -.6), (-2.5, 7.35, -.6), .28, .3, GLN); thanh(m, (1.3, 6.2, -.6), (.9, 4.4, -.6), .1, .1, SAT2)     # tay can vuon sang trai (phia cua mo): vuon phai thi khuat sau mai nha truong mo
tuyet_phu(m, -.68, -.12, -.32, -.88, 7.5, .22); dun_khoi(m, BANH, .2, TAY[0], TAY[1] - .75, -.5, .7, sau=True); MH['can_cau'] = m
m = M(at); thanh(m, (0, -2.6, 0), (0, 0, 0), .08, .08, SAT2)                       # gau: goc o dau tay can, treo xuong
for s in (-1, 1): thanh(m, (s * .55, -3.35, 0), (0, -2.55, 0), .07, .07, SAT2)
hop6(m, -.55, .55, -4.1, -3.3, .5, -.5, GOONG.crop((28, 28, 42, 43))); dong(m, .54, .5, .42, 0, -3.36, 0, seed=8, n=6); m.v = [np.asarray(p_) * 1.1 for p_ in m.v]; MH['gau'] = m

# ---- vach nui ----
VM = toi(tho('vach_da'), (1.08, 1.04, 1.06), .15); VACH_G = [(XM - 6.0, -20.6), (XM, -20.8), (XM + 6.0, -20.6)]                 # mot vach lien, lom vao sau cua mo
m = M(at); HV1 = vach_nui(m, VACH_T + VACH_G + VACH_D, VM, TUYET, tl=.82, loi=2.0, nhap=1.5, rng=np.random.default_rng(31)); MH['vach_t'] = m
m = M(at); vach_nui(m, [(-54, -15), (-36, -20.4), (-16, -22.5), (2, -24), (18, -22.8), (36, -24.4), (54, -23)], toi(VM, (.94, .96, 1.05)), TUYET, y0=7.6, tl=.95, loi=2.6, nhap=2.4, rng=np.random.default_rng(34)); MH['vach_x'] = m

# ---- 15. tuong da thap + tru, rao go ----
def tuong_da(k, L, h=1.25):
    m = M(at); hop6(m, -L / 2, L / 2, 0, h, .5, -.5, DA_K, TT.crop((0, 0, 24, 24))); tuyet_phu(m, -L / 2 - .05, L / 2 + .05, .56, -.56, h, .34); MH[k] = m
m = M(at); hop6(m, -.75, .75, 0, 1.9, .75, -.75, DA_K); hop6(m, -.85, .85, 1.9, 2.1, .85, -.85, DA_K); tuyet_phu(m, -.88, .88, .88, -.88, 2.1, .42); MH['tru_da'] = m
def rao(L):
    k = f'rao_{round(L * 10)}'
    if k not in MH: m = M(at); rao_3d(m, L, GO_S, TT.crop((0, 0, 24, 24)), h=1.5, XA=GO_X); MH[k] = m
    return k
# ---- 12. cot den go, 13. co xanh ----
CDB = CD.crop(CD.getbbox())
for k, im in (('cot_den_go', CDB), ('cot_den_go2', ImageOps.mirror(CDB))): m = M(at); dun_khoi(m, im, .34, tl=1.02, sau=True); MH[k] = m
m = M(at); hop6(m, -.16, .16, 0, 5.2, .16, -.16, GO_S); hop6(m, -.3, .3, 0, .5, .3, -.3, DA_K); thanh(m, (-.35, 4.85, 0), (2.1, 4.85, 0), .2, .24, GO_X, DAU); thanh(m, (0, 3.9, 0), (.9, 4.8, 0), .16, .16, GO_X); tuyet_phu(m, -.2, .2, .2, -.2, 5.2, .2); tuyet_phu(m, .2, 2.1, .12, -.12, 4.97, .12)
m.c = [(0, 0)] * len(m.v); i0 = len(m.v); n_ = 6; H2 = CO_X.height; k_ = .78; yt_ = 4.75
for i in range(n_):
    r0, r1 = H2 * i // n_, H2 * (i + 1) // n_
    for sd in (1, -1):
        b = CO_X.crop((0, r0, CO_X.width, r1)); w_ = CO_X.width * U * k_ / 2; ya, yb_ = yt_ - r1 * U * DOC * k_, yt_ - r0 * U * DOC * k_; zz = .07 * sd
        q = [(1.1 - w_, ya, zz), (1.1 + w_, ya, zz), (1.1 + w_, yb_, zz), (1.1 - w_, yb_, zz)]; ax, ay = at.patch(b); uv = (ax + .02, ay + .02, ax + b.width - .02, ay + b.height - .02)
        if sd < 0: q = [q[1], q[0], q[3], q[2]]; uv = (uv[2], uv[1], uv[0], uv[3])
        m.quad(*q, uv, (0, 0, sd))
hh = H2 * U * DOC * k_; m.c += [(0, .42 * max(0, 1 - (p_[1] - (yt_ - hh)) / hh)) for p_ in m.v[i0:]]; MH['co'] = m

# ---- do thoi phong ----
def khoi(k, im, R, st, tl=1., la=0.):
    m = M(at); phong_m(m, im, R, st); m.v = [np.asarray(p_) * tl for p_ in m.v]
    if la: rung(m, la=la, y0=1.0 * tl, y1=im.height * U * DOC * tl)
    MH[k] = m
khoi('gieng', anh('gieng'), 14, 2, 1.12); khoi('kho_bao', ImageOps.mirror(anh('kho_bao')), 14, 2, 1.0); khoi('gian_thit', anh('gian_thit'), 5, 2, 1.1)
khoi('chau_lua', anh('chau_lua', CH_), 7, 2, 1.0); khoi('thung', anh('thung', DT_), 10, 2, 1.2); khoi('hu', anh('hu2', CH_), 8, 2, .9); khoi('thung_quang', anh('thung_quang', PR), 10, 2, .95); khoi('bao_than', anh('bao_than', PR), 8, 2, .95)
khoi('da_tuyet', anh('da_tuyet', PR), 14, 3); khoi('da_nho', anh('da_tuyet', PR), 10, 3, .6); khoi('tung', anh('tung3', PR), 22, 4, 1., .4); khoi('tung_nho', anh('tung3', PR), 18, 4, .66, .4); khoi('tung_to', anh('tung3', PR), 24, 4, 1.3, .4)
khoi('thong_to', anh('thong_to', KD), 24, 4, 1., .45); khoi('cum_thong', anh('cum_thong', KD), 24, 4, 1., .45); khoi('de', anh('de_ren', PR), 8, 2, .6)
khoi('thung_tron', anh('thung_tron'), 9, 2, .82); khoi('thot_cui', anh('thot_cui'), 9, 2, .86); khoi('ban_com', anh('ban_com'), 8, 2, .98); khoi('bao_gao', anh('bao_gao'), 12, 2, .84); khoi('nguoi_tuyet', anh('nguoi_tuyet'), 12, 2, .86); khoi('bui_tuyet', anh('bui_tuyet'), 8, 2, .95)
m = M(at); dong(m, 1.5, 1.1, 1.15, seed=5, n=8); MH['dong_quang'] = m
m = M(at); hop6(m, -1.3, 1.3, .92, 1.08, .42, -.42, GO_X); [hop6(m, x_ - .09, x_ + .09, 0, .92, z_ + .09, z_ - .09, GO_S) for x_ in (-1.1, 1.1) for z_ in (-.3, .3)]; dun_khoi(m, anh('hu2', CH_), .35, -.3, 1.08, .2, .5); MH['ban_hu'] = m
m = M(at); hop6(m, -1.2, 1.2, .5, .64, .24, -.24, GO_X); [hop6(m, x_ - .1, x_ + .1, 0, .5, .2, -.2, GO_S) for x_ in (-.95, .95)]; MH['ghe'] = m

# ---------------- dat vat ----------------
P = []
def add(k, x, z, y=0., q=0.): P.append((k, x, y, z, q))
def tu(X, Z, q, x, z): c_, s_ = math.cos(math.radians(q)), math.sin(math.radians(q)); return X + x * c_ + z * s_, Z - x * s_ + z * c_
def doan(f, x0, z0, x1, z1): add(f(math.hypot(x1 - x0, z1 - z0)), (x0 + x1) / 2, (z0 + z1) / 2, 0, math.degrees(math.atan2(-(z1 - z0), x1 - x0)))
for k in ('vach_t', 'vach_x', 'ray'): add(k, 0, 0)
add('cua_mo', XM, ZM); add('can_cau', 9.6, -11.4); add('chan_ray', -10.35, -4.1, 0, 187)
for k_, (x_, z_, q_) in NHA.items(): add(k_, x_, z_, HB if k_ == 'nha_truong' else 0, q_)
add('be_da', *NHA['nha_truong'][:2], 0, NHA['nha_truong'][2]); add('goong', 4.6, -9.2, 0, 24)
add('gieng', 8.0, 1.6); add('kho_bao', 13.4, 17.0); add('gian_thit', -21.0, 3.4, 0, 6)
for x_, z_, l_ in DEN: add('cot_den_go2' if l_ else 'cot_den_go', x_, z_)
for x_, z_ in CO: add('co', x_ - 1.1, z_)
for x_, z_ in CHAU: add('chau_lua', x_, z_)
tuong_da('tuong_nam', 32.0); add('tuong_nam', -20.1, 24.4); add('tuong_nam', 20.1, 24.4); add('tru_da', -4.0, 24.4); add('tru_da', 4.0, 24.4); add('tru_da', 36.4, 24.4); add('tru_da', -36.4, 24.4)
doan(rao, -34.4, 23.4, -13.4, 23.4); doan(rao, 10.4, 23.4, 34.4, 23.4); doan(rao, 26.6, -4.4, 29.1, -5.4)
RAO_D = [((29.1, -5.4), (31.6, -9.0)), ((31.6, -9.0), (37.2, -12.6)), ((37.2, -12.6), (44.2, -14.3)), ((30.4, 0.6), (34.6, -3.4)), ((34.6, -3.4), (39.6, -7.0)), ((39.6, -7.0), (46.6, -8.6))]
for (x0, z0), (x1, z1) in RAO_D: doan(rao, x0, z0, x1, z1)
# do lat vat
N1, N2, N3, N4, N5 = NHA.values()
for k_, x_, z_ in (('thung_quang', 6.6, -10.6), ('dong_quang', 6.2, -12.6), ('thung_quang', -5.6, -12.9), ('da_nho', -5.1, -10.6), ('bao_than', -12.2, -11.8), ('da_nho', -9.4, -13.0), ('thung_tron', -26.6, -2.6), ('dong_quang', 14.6, -12.4), ('thung', -31.6, -6.6),
                   ('thung_tron', 4.7, 2.6), ('nguoi_tuyet', 5.4, 9.8), ('bao_gao', 18.6, 18.2), ('thung', 9.0, 21.8), ('hu', 31.8, 19.2), ('thung_tron', 20.0, 21.6), ('thung', 17.2, 3.2), ('thung', -31.0, 20.6), ('bao_gao', -24.0, 1.2), ('thung_quang', 12.6, -6.4)): add(k_, x_, z_)
for k_, N, x0, z0, q0 in (('ban_com', N2, 3.6, 5.6, 0), ('ban_com', N2, -1.6, 6.6, 0), ('thung_tron', N2, 6.6, .6, 0), ('hu', N2, -5.6, 2.2, 0), ('thot_cui', N3, -5.6, 3.6, 0), ('ban_hu', N3, 3.2, 4.4, -10), ('hu', N5, -5.8, .8, 0), ('ghe', N5, 3.0, 2.2, -20)): xq, zq = tu(*N, x0, z0); add(k_, xq, zq, 0, q0)
add('ghe', -7.2, 13.2); add('ghe', -10.2, 10.4, 0, 84); add('ghe', -4.0, 10.6, 0, -80)                         # quay quanh dong lua giua san
for x_, z_ in ((-11.2, -11.2), (13.8, 22.2), (-18.0, 6.2), (9.2, 6.8), (-27.6, -3.8), (29.4, 4.2), (6.8, 10.8), (-27.2, 22.4), (19.8, 9.6), (-32.8, 14.8), (-35.4, 4.4), (34.6, 7.4), (-35.2, 11.4), (34.8, 14.6), (32.8, -2.4), (-8.2, 26.6), (9.4, 26.8), (-15.8, 26.4), (17.4, 26.6), (-24, 26.8), (25, 26.6), (27.8, -13.4), (34.4, -14.6)): add('bui_tuyet', x_, z_)
TR_ = tu(*N1, 1.9, 3.6); add('de', TR_[0] - .85, TR_[1] + .2)
# cay + da bao quanh
HD = HV1 + .5
for x_, z_, k_ in ((-46, -9, 'tung'), (-40, -13, 'thong_to'), (-32, -18.4, 'tung'), (-23.5, -19, 'tung_to'), (-15, -18.6, 'tung'), (-8.6, -19.4, 'tung'), (10.6, -18.8, 'tung'), (19.4, -19.4, 'tung_to'), (27, -20.4, 'tung'), (34, -22.4, 'thong_to'), (41, -22.6, 'tung'), (49, -22, 'tung')): add(k_, x_, z_, HD - .2)
for i, z_ in enumerate(np.arange(-4, 37, 4.0)):
    add(('tung', 'cum_thong', 'tung_to')[i % 3], -39.8 - 3.4 * (17 < z_ < 34) + rng.uniform(-.6, .6), z_); add(('thong_to', 'tung')[i % 2], -43.8 + rng.uniform(-.8, .8), z_ + 1.5); add('cum_thong', -49.4, z_)
for i, z_ in enumerate(np.arange(5.8, 37, 4.0)):                                       # phia dong bat dau thap dan de khong che duong len Deo Tuyet
    add('tung_nho' if i == 0 else ('tung', 'cum_thong', 'tung_to')[i % 3], 39.2 + 3.4 * (17 < z_ < 34) + rng.uniform(-.6, .6), z_); add(('tung', 'thong_to')[i % 2], 44.0 + rng.uniform(-.8, .8), z_ + 1.4); add('cum_thong', 49.6, z_)
for x_, z_, k_ in ((-36.2, -7.8, 'tung'), (-40.0, 12.0, 'tung_nho'), (36.0, 10.6, 'tung_nho'), (38.6, 16.4, 'tung_nho'), (35.6, -15.4, 'tung'), (29.4, -13.6, 'tung'), (41.6, -16.0, 'tung_nho'), (50.0, -1.6, 'tung'), (50.6, -5.0, 'thong_to'), (42.4, 1.8, 'tung_nho'), (47.4, 1.6, 'tung_nho'), (-35.6, -1.6, 'tung_nho'), (25.0, -14.0, 'tung_nho'), (-31.0, -12.0, 'tung_nho')): add(k_, x_, z_)
for x_, z_ in ((-36.6, 6.2), (36.2, 13.4), (37.0, 4.4), (39.4, 25.0), (-14.6, -13.4), (32.4, -13.0), (44.6, -3.0), (-39.6, 26.4), (-24.6, -12.4), (19.4, -13.2)): add('da_tuyet', x_, z_)
for x_, z_ in ((-30.5, 26.8), (-20.0, 27.0), (-11.6, 26.4), (-6.2, 26.4), (6.4, 26.6), (13.4, 26.8), (21.6, 26.8), (30.2, 27.0)): add('da_nho', x_, z_)
for x_, z_ in ((-27, 31.6), (-16.6, 32.2), (-10.6, 33.0), (10.8, 32.8), (17.8, 32.0), (27.4, 31.6)): add('tung_nho', x_, z_)
for x_ in (-33, -25, -17, -8.6, 8.6, 17, 25, 33): add('cum_thong', x_, 36.0)
for k, m in MH.items(): m.save(OUT + f'{k}.obj')
at.im.save(OUT + 'bang_mau.png')
mesh = {k: RES + f'{k}.obj' for k in MH}
HV = dict(lo_ren=[(WR + 1.1, DR + 1.0, 0, -DR / 2 + .25), (2.6, 2.2, *OK1)], quan_com=[(2 * W2 + 1.2, 7.3, 0, -1.9)], nha_o=[(2 * W3 + .9, 5.6, 0, -1.9), (3.2, 4.2, (xk0 + xk1) / 2, -1.5)], be_da=[(WB, DB, 0, 2.5 - DB / 2), (3.4, 1.8, 0, 3.4)], nha_tro=[(2 * W5 + 1.0, 6.6, 0, -2.4)],
          can_cau=[(4.8, 3.8, 0, 0)], gieng=[(3.4, 2.2, 0, -.8)], kho_bao=[(6.6, 3.0, 0, -1.4)], gian_thit=[(5.4, .8, 0, -.2)], goong=[(2.8, 1.7, 0, 0)], chan_ray=[(1.4, 2.2, 0, 0)], de=[(1.4, .9, 0, -.2)],
          thung=[(2.4, 1.4, 0, -.5)], hu=[(1.9, .9, 0, -.3)], thung_quang=[(2.6, 1.6, 0, -.6)], bao_than=[(2.6, 1.1, 0, -.4)], dong_quang=[(2.8, 2.0, 0, 0)], chau_lua=[(1.4, 1.0, 0, -.2)], cot_den_go=[(.9, .8, -.4, -.1)], cot_den_go2=[(.9, .8, .4, -.1)], co=[(.8, .8, 0, 0)],
          thung_tron=[(2.2, 1.2, 0, -.5)], thot_cui=[(2.6, 1.2, 0, -.5)], ban_com=[(2.9, 1.6, 0, -.7)], bao_gao=[(2.6, 1.2, 0, -.5)], nguoi_tuyet=[(1.5, 1.0, 0, -.3)], ban_hu=[(2.6, 1.0, 0, 0)], ghe=[(2.4, .6, 0, 0)], tru_da=[(1.7, 1.7, 0, 0)], da_tuyet=[(3.2, 1.8, 0, -.6)], da_nho=[(2.0, 1.1, 0, -.4)])
n = viet_canh(G, 'LangThoMo', RES + 'nen.png', W0, D0, spawn=(0, 24.8), gioi_min=(-35.0, -14.0), gioi_max=(37.5, 30.2),
              quai=False, cam_z=24.8 + 30.2, vat=P, mesh=mesh, vat_lieu={'mat_lm': (RES + 'bang_mau.png', list(MH))}, hop_va_cham=HV, den=('cot_den_go', 'cot_den_go2'), out=OUT + 'lang_tho_mo.tscn')
c = open(OUT + 'lang_tho_mo.tscn', encoding='utf8').read()
ER, SR, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
for s_, i_ in (('tuyet_roi', 's_tuyet'), ('nguoi_cho', 's_nguoi'), ('cong_canh', 's_cong'), ('lua_chay', 's_lua'), ('hieu_ung_ren', 's_ren'), ('hinh_dong', 's_dong'), ('xe_goong', 's_goong'), ('du_dua', 's_dua')): ext('Script', f'res://canh/{s_}.gd', i_)
ext('Texture2D', RES + 'tuyet_ngoai.png', 't_tuyet'); ext('Texture2D', 'res://canh/kim/kim_dien/nui.png', 't_nui')
ext('ArrayMesh', RES + 'gau.obj', 'mx_gau')
# ---- ranh va cham ----
RANH = []
def ranh(a, b, c_, e): RANH.append((b - a, e - c_, (a + b) / 2, (c_ + e) / 2, 0))
def ranh_doan(x0, z0, x1, z1, day=1.0): RANH.append((math.hypot(x1 - x0, z1 - z0) + .4, day, (x0 + x1) / 2, (z0 + z1) / 2, round(math.degrees(math.atan2(-(z1 - z0), x1 - x0)), 1)))
for ds in (VACH_T, VACH_D):
    for (x0, z0), (x1, z1) in zip(ds, ds[1:]): ranh_doan(x0, z0 + .6, x1, z1 + .6, 2.4)
for s in (-1, 1): ranh(XM + s * 4.45 - .8, XM + s * 4.45 + .8, ZM - 1.2, ZM + 1.0)
ranh(XM - 3.9, XM + 3.9, ZM - 1.7, ZM - 1.2)                                    # trong ham: chan sau cong khoa
ranh(-38, -3.2, 23.2, 25.0); ranh(3.2, 38, 23.2, 25.0); ranh(-4.4, -3.3, 24, 35); ranh(3.3, 4.4, 24, 35)
ranh(-37.4, -34.8, -12, 24); ranh(33.6, 35.2, 1.4, 24); ranh_doan(30.4, .8, 34.4, 1.6, .8)
for (x0, z0), (x1, z1) in RAO_D: ranh_doan(x0, z0, x1, z1, .6)
ranh_doan(26.0, -4.4, 29.2, -5.4, .8); ranh_doan(38.8, -13.6, 41.6, -6.4, .6)
MO_ = (-2.5, -10.5); ranh(MO_[0] - .5, MO_[0] + .5, MO_[1] - .4, MO_[1] + .25); ranh(TR_[0] - .6, TR_[0] + .6, TR_[1] - .5, TR_[1] + .2)
N_.append('[node name="Ranh" type="StaticBody3D" parent="."]')
for i, (w, d, cx_, cz, q_) in enumerate(RANH):
    SR.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, 2.5, {d:.2f})')
    N_.append(f'[node name="Ranh{i}" type="CollisionShape3D" parent="Ranh"]{NL}position = Vector3({cx_:.2f}, 1.25, {cz:.2f}){NL}' + (f'rotation_degrees = Vector3(0, {q_}, 0){NL}' if q_ else '') + f'shape = SubResource("ranh_{i}")')
N_.append(f'[node name="TuyetRoi" type="Node3D" parent="." node_paths=PackedStringArray("muc_tieu")]{NL}script = ExtResource("s_tuyet"){NL}muc_tieu = NodePath("../NhanVat"){NL}so_hat = 520')
SR.append(f'[sub_resource type="StandardMaterial3D" id="m_tuyet"]{NL}albedo_texture = ExtResource("t_tuyet"){NL}texture_filter = 0{NL}roughness = 1.0{NL}uv1_scale = Vector3(150, 92, 1)')
SR.append(f'[sub_resource type="PlaneMesh" id="q_tuyet"]{NL}material = SubResource("m_tuyet"){NL}size = Vector2(200, 122)')
N_.append(f'[node name="TuyetNgoai" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, -0.06, 0){NL}cast_shadow = 0{NL}mesh = SubResource("q_tuyet")')
SR.append(f'[sub_resource type="StandardMaterial3D" id="m_nui"]{NL}shading_mode = 0{NL}albedo_texture = ExtResource("t_nui"){NL}texture_filter = 0')
SR.append(f'[sub_resource type="QuadMesh" id="q_nui"]{NL}material = SubResource("m_nui"){NL}size = Vector2(160, 64)')
N_.append(f'[node name="NuiXa" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, 24, -62){NL}cast_shadow = 0{NL}mesh = SubResource("q_nui")')
# ---- hieu ung ----
def hu(ten, x, y, z, s_, **kw): N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}position = Vector3({x:.2f}, {y:.2f}, {z:.2f}){NL}script = ExtResource("{s_}")' + ''.join(f'{NL}{k} = {v}' for k, v in kw.items()))
def den(ten, x, y, z, e, r): N_.append(f'[node name="{ten}" type="OmniLight3D" parent="."]{NL}position = Vector3({x:.2f}, {y:.2f}, {z:.2f}){NL}light_color = Color(1, 0.74, 0.42, 1){NL}light_energy = {e}{NL}omni_range = {r}')
for i, (x_, z_) in enumerate(CHAU): hu(f'Lua{i}', x_, 1.58, z_ + .2, 's_lua', co=.68, nang_den=1.7, tam_den=5.0)
x_, z_ = tu(*N1, 0, -DR + 1.7); hu('LuaLo', x_, 1.0, z_, 's_lua', co=.6, nang_den=2.6, tam_den=6.0)
for i, (N, x0, z0, y_) in enumerate(((N1, *OK1, NOC1 + 1.35), (N2, 2.4, -3.4, NOC2 + 1.35), (N4, 1.9, -3.0, HB + NOC4 + 1.4))): xk, zk = tu(*N, x0, z0); hu(f'Khoi{i}', xk, y_, zk, 's_ren', kieu='"khoi"')
hu('TiaRen', TR_[0] - .85, 1.35, TR_[1] + .3, 's_ren', kieu='"tia"', theo='NodePath("../ThoRen")'); hu('TiaCuoc', MO_[0] - 1.25, .8, MO_[1] + .75, 's_ren', kieu='"tia"', theo='NodePath("../ThoMo")')
x_, z_ = tu(*N2, 0, 1.2); hu('HoiCom', x_, 2.4, z_, 's_ren', kieu='"hoi"')
for i, (x0, z0) in enumerate(((3.6, 5.6), (-1.6, 6.6))): xq, zq = tu(*N2, x0, z0); hu(f'HoiBan{i}', xq + .2, 1.9, zq + .1, 's_ren', kieu='"hoi"')
for k_, (N, ws, z0, y_) in dict(quan=(N2, (-2.8, 0, 2.8), 3.0, 2.6), o=(N3, (-1.6, 1.6), 1.5, 2.6), truong=(N4, (-2.4, 2.4), 1.6, 3.8), tro=(N5, (-2.8, 0, 2.8), 1.7, 2.7)).items():
    for i, w_ in enumerate(ws): xq, zq = tu(*N, w_, z0); den(f'Den_{k_}_{i}', xq, y_, zq, 1.3, 5.0)
den('DenHam', XM, 3.6, ZM - 1.0, 2.6, 7.0); den('DenMoT', XM - 3, 4.2, ZM + 1.8, 1.4, 5.0); den('DenMoP', XM + 3, 4.2, ZM + 1.8, 1.4, 5.0)
# gau quang du dua
N_.append(f'[node name="Gau" type="Node3D" parent="."]{NL}position = Vector3({9.6 + TAY[0]:.2f}, {TAY[1] - .2:.2f}, {-11.4 - .6:.2f}){NL}script = ExtResource("s_dua")'); N_.append(f'[node name="Hinh" type="MeshInstance3D" parent="Gau"]{NL}material_override = SubResource("mat_lm"){NL}mesh = ExtResource("mx_gau")')
# xe goong chay + tho day
RC = [p for p in cong_muot(RAY, .6) if p[1] > -16.4]; RC = RC[:len(RC) - 4]
N_.append(f'[node name="XeGoong" type="Node3D" parent="."]{NL}script = ExtResource("s_goong"){NL}duong = PackedVector3Array(' + ', '.join(f'{x:.2f}, 0, {z:.2f}' for x, z in RC) + f'){NL}tho = NodePath("../ThoDay"){NL}toc = 1.1')
SR.append(f'[sub_resource type="BoxShape3D" id="hop_goong"]{NL}size = Vector3(2.9, 2.2, 1.7)')
N_.append(f'[node name="Hinh" type="MeshInstance3D" parent="XeGoong"]{NL}position = Vector3(0, 0.16, 0){NL}material_override = SubResource("mat_lm"){NL}mesh = ExtResource("m_goong")')
N_.append(f'[node name="Than" type="AnimatableBody3D" parent="XeGoong"]{NL}sync_to_physics = false'); N_.append(f'[node name="VaCham" type="CollisionShape3D" parent="XeGoong/Than"]{NL}position = Vector3(0, 1.1, 0){NL}shape = SubResource("hop_goong")')
for g_ in (0, 1, 2): ext('Texture2D', f'res://canh/trung_chau/cho_dong/dong/ga_{g_}.png', f'ga{g_}')
for i, (g_, x_, z_) in enumerate(((0, -14.0, 7.6), (1, -16.4, 9.4), (2, 16.0, 6.8), (0, 21.6, 20.0), (1, -22.0, 10.4))):
    N_.append(f'[node name="Ga{i}" type="Node3D" parent="."]{NL}position = Vector3({x_}, 0, {z_}){NL}script = ExtResource("s_dong"){NL}anh = ExtResource("ga{g_}"){NL}lang_thang = 1.2{NL}ti = 0.55')
ext('Shader', 'res://canh/khong_khi/tia_nang.gdshader', 'sh_tia')
SR.append(f'[sub_resource type="ShaderMaterial" id="m_tia"]{NL}shader = ExtResource("sh_tia"){NL}shader_parameter/manh = 0.14'); SR.append(f'[sub_resource type="QuadMesh" id="q_tia"]{NL}material = SubResource("m_tia"){NL}size = Vector2(3.2, 16)')
for i, (x_, z_, q_) in enumerate(((-25.0, -2.0, -26), (-4.5, -6.0, -24), (9.5, 6.0, -27), (27.5, 1.0, -25), (-13.0, 12.0, -24), (-27.0, 14.0, -26), (18.0, 13.0, -25))):
    N_.append(f'[node name="TiaNang{i}" type="MeshInstance3D" parent="."]{NL}position = Vector3({x_}, 5.2, {z_}){NL}rotation_degrees = Vector3(0, 0, {q_}){NL}cast_shadow = 0{NL}mesh = SubResource("q_tia")')
# ---- nguoi ----
xq, zq = tu(*N2, 1.2, 4.0)
NGUOI = [('ThoRen', 'tho_ren', TR_, 'rieng = 1.0'), ('ThoMo', 'tho_mo', MO_, 'rieng = 1.0'), ('ThoDay', 'tho_day', (XM, -14.0), 'rieng = 0.0'),
         ('ThoNghi', 'tho_mo', (-9.4, 9.4), 'rieng = 0.0\nhuong_dung = "phai"'), ('DauBep', 'dau_bep', (round(xq, 2), round(zq, 2)), 'rieng = 0.6'),
         ('GacMo', 'linh_tuan', (XM + 6.0, ZM + 2.2), 'huong_dung = "xuong"\nxa_them = 0.6'),
         ('PhuGanh', 'phu_ganh', [(12.4, 19.4, 7, 'len'), (6.6, 18.0, 0, ''), (1.6, 8.0, 0, ''), (3.4, -5.0, 0, ''), (8.0, -7.6, 6, 'len'), (3.4, -4.0, 0, ''), (2.6, 8.0, 0, ''), (1.8, 15.6, 0, ''), (6.6, 18.0, 0, '')], 'toc = 1.2'),
         ('BaGia', 'ba_gia', [(10.8, 3.4, 8, 'trai'), (11.4, 7.4, 0, ''), (21.6, 8.4, 7, 'xuong'), (14.4, 7.2, 0, '')], 'toc = 0.7'),
         ('KhachTro', 'thu_sinh', [(22.8, 20.0, 8, 'phai'), (14.6, 20.2, 0, ''), (7.4, 19.2, 0, ''), (2.6, 14.0, 6, 'len'), (7.2, 19.4, 0, '')], 'toc = 1.0'),
         ('TreCon', 'be_den_mo', [(3.6, 10.6, 6, 'phai'), (-1.8, 7.4, 0, ''), (-2.6, 14.4, 4, 'rieng'), (3.4, 13.6, 5, 'len')], 'co = 0.8\ntoc = 1.8\nnhip = 6.0'),
         ('LinhGacGia', 'linh_gac_gia', (29.0, -5.0), 'huong_dung = "xuong"\nrieng = 0.35\nnhip = 6.0')]
def v3(ds): return 'PackedVector3Array(' + ', '.join(f'{x:g}, 0, {z:g}' for x, z in ds) + ')'
for ten, a_, cho, them in NGUOI:
    ta = ext('Texture2D', f'res://canh/nguoi/{a_}.png', f'n_{ten}'); tk = ext('Texture2D', f'res://canh/nguoi/{a_}_khoi.png', f'k_{ten}')
    vt = (f'position = Vector3({cho[0]:g}, 0, {cho[1]:g}){NL}' if isinstance(cho, tuple) else
          f'duong = {v3([d[:2] for d in cho])}{NL}dung_tai = PackedFloat32Array({", ".join(str(d[2]) for d in cho)}){NL}nhin_tai = PackedStringArray({", ".join(chr(34) + d[3] + chr(34) for d in cho)}){NL}')
    N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_nguoi"){NL}{vt}anh = ExtResource("{ta}"){NL}khoi = ExtResource("{tk}"){NL}{them}')
# ---- cong ----
CONG = [('Nam', 0, 29.8, (6.4, 1.6), 0, f'toi = "res://canh/kim/cho_tuyet/cho_tuyet.tscn"{NL}cong_den = "Bac"{NL}vao = Vector3(0, 0, -3.4){NL}huong_vao = "len"'),
        ('Mo', XM, ZM + .1, (6.6, 1.8), 0, 'khoa = "Chưa mở: Mỏ Sắt Sâu"'),
        ('DongBac', 37.9, -9.6, (2.2, 6.0), 24, 'khoa = "Chưa mở: Đèo Tuyết"')]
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
open(OUT + 'lang_tho_mo.tscn', 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat,', len(RANH), 'ranh; vach', round(HV1, 2), 'noc', [round(v, 2) for v in (NOC1, NOC2, NOC3, NOC4, NOC5)], 'atlas', at.cur)
