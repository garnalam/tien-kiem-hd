"""Ban do Kim 03 - Bach Ngoc thanh: Pho Ren Kiem (theo anh chot gen_ai/ban_do/kim/y_tuong/pho_ren_kiem_chot.png,
   bo cuc user duyet 19/12: gen_ai/ban_do/kim/pho_ren_kiem/ban_phac_bo_cuc.png).
   py tools/kim_pho_ren.py <thu-muc-project>
   Bac: tuong da + 2 xuong ren (khoi kin, long lo lui sau) + cong, sau cong la bac 3D len them co pho xa.
   Tay: cong vom xoay cheo (ra Bang Ho). Dong: loi ve Dai Tuyen Nguoi. Nam: rao go, leu ren, da + tung dong kin."""
import os, sys, math
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ban_do import U, T, DOC, bo_o, ghep_nen, Atlas, M, dai, dai_lap, rung, viet_canh, lat2, _qa, _tri, phong_m, cau_thang, xoay_m, cot_vuong
from khoi_nha import dun_khoi, hop6, mai_khoi, nha_mo, rao_3d, cot_go

G = sys.argv[1]; KIM = G + '/gen_ai/ban_do/kim/'; AI = KIM + 'pho_ren_kiem/ai/'; KD = KIM + 'kim_dien/ai/'
OUT = G + '/canh/kim/pho_ren_kiem/'; os.makedirs(OUT, exist_ok=True)
RES = 'res://canh/kim/pho_ren_kiem/'; NL = '\n'
rng = np.random.default_rng(303)

W0, D0 = 88, 48                                 # nen ve rong hon vung di de loi dong/tay chay tiep ra ngoai
XT, XD = -22.4, 25.0                            # tuong doc tay / dong
ZB = -14.0                                      # tuong bac + cong bac
ZX, QX = -8.4, 18                                # mat tien 2 xuong, goc xoay vao san (nhu nha pho Cho Dong)
X_TAY, X_DONG, X_CONG = -12.5, 16.0, 2.0
GT = (-25.0, -1.4, 67)                          # cong tay: x, z, goc xoay (user 19/12 chot: lay goc cu 50 TANG them 15-20 do = 65-70)
X_LC = -26.4                                    # lan can mep tay, noi vao canh trai cong
DUONG_D = (0.0, 5.0)                            # loi dong
Z_LC, Z_RAO = 9.4, 12.8                         # lan can tay nam / rao go phia nam
CAO_THEM, Z_THEM = 2.5, -21.0                   # them pho xa sau cong
TW, TH = round(W0 / (T * U)), round(D0 / (T * U))
px = lambda x, z: (round((x + W0 / 2) / U), round((z + D0 / 2) / U))

# ---------------- mat dat: 0 gach xam, 1 tuyet ----------------
V = np.ones((TH + 1, TW + 1), int)
X_ = np.arange(TW + 1) * T * U - W0 / 2; Z_ = np.arange(TH + 1) * T * U - D0 / 2
XX, ZZ = np.meshgrid(X_, Z_)
def vung(x0, x1, z0, z1, k=0): V[(XX >= x0 - .01) & (XX <= x1 + .01) & (ZZ >= z0 - .01) & (ZZ <= z1 + .01)] = k
def dom(cx, cz, r, k=1): V[(XX - cx) ** 2 + ((ZZ - cz) * 1.4) ** 2 <= r * r] = k
vung(-23, 25, ZB, 10); vung(-4, 25, 8, 13.4)                                 # san + goc leu ren
vung(X_LC, -22, -4, 8.6)
_c, _s = math.cos(math.radians(GT[2])), math.sin(math.radians(GT[2])); _u, _w = (XX - GT[0]) * _c - (ZZ - GT[1]) * _s, (XX - GT[0]) * _s + (ZZ - GT[1]) * _c
V[(abs(_u) < 3.2) & (_w > -24) & (_w < 2)] = 0                                  # duong chay tiep ra sau cong
vung(24, 44, DUONG_D[0] - .6, DUONG_D[1] + .6)         # loi ra tay / dong
vung(-.6, 4.6, -24, ZB)                                                     # loi sau cong bac
# tuyet don: day sat chan tuong/nha/rao, mep rang cua ngau nhien, giua san de trong (khong de mang tuyet tron le loi)
_hat_ = nd.gaussian_filter(rng.standard_normal(V.shape), 1.1); _hat_ /= np.abs(_hat_).max()
CHAN = [(-23, -17.5, ZB, -10.5, 2.4), (-7.5, -2.8, ZB, -12.6, 1.6), (6.8, 11.4, ZB, -12.0, 1.8), (21, 25, ZB, -9.5, 2.2), (22.6, 25, -9.5, -1.8, 1.6),
        (-23, -20.6, -9, -5.4, 1.6), (-28, -11, 6.6, 10.5, 2.0), (-11, -3, 9.4, 10.5, 1.2), (21.6, 25, 6.4, 13.4, 1.8), (-4, 8, 12.4, 13.6, 1.2), (15, 25, 12.0, 13.6, 1.4)]
for x0, x1, z0, z1, r_ in CHAN:
    kc = np.hypot(np.maximum(0, np.maximum(x0 - XX, XX - x1)), np.maximum(0, np.maximum(z0 - ZZ, ZZ - z1)) * 1.3)
    V[kc <= r_ * (.5 + _hat_)] = 1
for (x0, x1) in ((X_TAY - 4, X_TAY + 4), (X_DONG - 4, X_DONG + 4), (X_CONG - 1.6, X_CONG + 2.6)): vung(x0, x1, ZB - 3, -4.0)
def toi(im, k=(.92, .93, .96), xam=0.):
    a = np.array(im.convert('RGBA')).astype(float); a[..., :3] *= k
    if xam: L = a[..., :3] @ np.array([.3, .59, .11]); a[..., :3] = a[..., :3] * (1 - xam) + L[..., None] * xam
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))
BO = bo_o(AI + 'o_gach'); KG = (1.16, 1.16, 1.12)
nen = ghep_nen(V, {1: BO}, rng).convert('RGBA')
a = np.array(nen).astype(float); tuyet = a[..., :3].min(-1) > 185                   # gach sang len, tuyet giu nguyen
a[~tuyet, :3] *= KG; a[tuyet, :3] *= (.95, .95, .98)
L_ = a[..., :3] @ np.array([.3, .59, .11]); a[~tuyet, :3] = a[~tuyet, :3] * .55 + L_[~tuyet][:, None] * .45 * np.array([.99, 1., 1.04])   # bot tim, ve da xam
# ba loai nen nhu Pho Tay: san gach xam + pho lat da nho sam co go da + the da lon truoc cua xuong
BD = bo_o(G + '/gen_ai/ban_do/trung_chau/o_nen/duong'); D_NHO, D_LON = BD[(1, 1, 1, 1)][0], BD[(0, 0, 0, 0)][0]
def lop(tex, mask, k):
    t = np.array(lat2(tex.convert('RGBA'), W0 / U, D0 / U)).astype(float)[..., :3] * k; mask = mask & ~tuyet; a[mask, :3] = t[mask]
def go(mask, r=5):                                                            # go da quanh mep mot manh nen
    v = mask & ~nd.binary_erosion(mask, iterations=r); e = mask & ~nd.binary_erosion(mask, iterations=1)
    a[v & ~tuyet, :3] = a[v & ~tuyet, :3] * .25 + np.array([146, 152, 166]) * .75; a[(e | (v & nd.binary_dilation(mask & ~v))) & ~tuyet, :3] *= .55
def da_giac(ds): im_ = Image.new('L', (a.shape[1], a.shape[0])); ImageDraw.Draw(im_).polygon([px(*d_) for d_ in ds], fill=255); return np.array(im_) > 0
def quay(x, z, q, ds): c_, s_ = math.cos(math.radians(q)), math.sin(math.radians(q)); return [(x + u_ * c_ + w_ * s_, z - u_ * s_ + w_ * c_) for u_, w_ in ds]
PHO = da_giac([(-23.4, 0), (0, 0), (0, -24), (4, -24), (4, 0), (44, 0), (44, 5), (-23.4, 5)]) | da_giac(quay(*GT, [(-1.9, -24), (1.9, -24), (1.9, 3.6), (-1.9, 3.6)])); lop(D_NHO, PHO, (.8, .84, .95)); go(PHO)
for x_, q_ in ((X_TAY, QX), (X_DONG, -QX)):
    t_ = da_giac(quay(x_, ZX, q_, [(-5.6, -1), (5.6, -1), (5.6, 4.4), (-5.6, 4.4)])) & ~PHO; lop(D_LON, t_, (.86, .88, .96)); go(t_)
H_, W_ = a.shape[:2]
def on(sig):
    n_ = nd.gaussian_filter(rng.standard_normal((H_ // 4, W_ // 4)), sig); n_ /= n_.std(); return np.kron(n_, np.ones((4, 4)))[:H_, :W_]
loang = np.clip(on(9) * .5 + .1, 0, 1); a[..., :3] *= (1 - .16 * loang * ~tuyet)[..., None]                 # vet uot dam nhat
gan = nd.distance_transform_edt(~tuyet) * U; bui = (on(1.2) * .5 + on(5) * .5 > .35 + gan * .55) & ~tuyet & (gan < 2.6)   # bui tuyet lam tam quanh mep
a[bui, :3] = a[bui, :3] * .45 + np.array([205, 220, 240]) * .55
yy, xx = np.mgrid[0:H_, 0:W_]; vach = .75 + .25 * np.clip(on(2), -1, 1)
for cx, cz, rx, rz, k in ((X_TAY + .8, ZX + 2.4, 3.0, 3.6, 1.), (X_DONG - .8, ZX + 2.4, 3.0, 3.6, 1.), (13.6, 12.2, 2.4, 1.4, .6)):  # anh lo hat tren gach uot
    X, Z = px(cx, cz); g = np.exp(-(((xx - X) * U / rx) ** 2 + ((yy - Z) * U / rz) ** 2)) * k * vach
    a[..., :3] += g[..., None] * np.array([92, 44, 4]) * np.where(tuyet, .35, 1)[..., None]
nen = Image.fromarray(a.clip(0, 255).astype(np.uint8)); nen.save(OUT + 'nen.png')
DA = toi(BO[(0, 0, 0, 0)][0], KG); TUYET = toi(BO[(1, 1, 1, 1)][0], (.95, .95, .98)); TUYET.save(OUT + 'tuyet_ngoai.png')

# ---------------- vat the ----------------
def anh(k, d=AI): im = Image.open(d + k + '.png').convert('RGBA'); return im.crop(im.getbbox())
at = Atlas(4096); MH = {}
def hop(m, x0, x1, y0, y1, z0, z1, tex, truoc=False):                        # khoi hop z0 (truoc) > z1 (sau): 2 hong, sau, (truoc)
    h = (y1 - y0) * .839 / U; t = lat2(tex, (z0 - z1) / U, h); tr = lat2(tex, (x1 - x0) / U, h)
    _qa(m, t, (x1, y0, z0), (x1, y0, z1), (x1, y1, z1), (x1, y1, z0), (1, 0, 0)); _qa(m, t, (x0, y0, z1), (x0, y0, z0), (x0, y1, z0), (x0, y1, z1), (-1, 0, 0))
    _qa(m, tr, (x1, y0, z1), (x0, y0, z1), (x0, y1, z1), (x1, y1, z1), (0, 0, -1))
    if truoc: _qa(m, tr, (x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0), (0, 0, 1))
def mai(m, im, c0, c1, r0, r1, ye, ze, zsau, goc, ngoi, hoi, hx, r_noc=None, hep=0):             # mai truoc = anh, mai sau = ngoi, 2 dau hoi tam giac
    f = lambda c: (c - im.width / 2) * U
    yt0, zt0 = dai(m, im, r0, r1, ye, ze, goc, c0, c1)
    k_ = (r1 - (r_noc if r_noc is not None else r0)) / (r1 - r0); yt, zt = ye + (yt0 - ye) * k_, ze + (zt0 - ze) * k_   # noc that (anh cong: giua nóc thap hon 2 dau dao)
    _qa(m, lat2(ngoi, (c1 - c0) * .92, math.hypot(yt - ye, zt - zsau) / U * .8), (f(c1) - .3, ye, zsau), (f(c0) + .3, ye, zsau), (f(c0 + hep) + .3, yt - .1, zt), (f(c1 - hep) - .3, yt - .1, zt), (0, .7, -.7))
    ax, ay = at.patch(lat2(hoi, 48, 24))
    for xx_ in hx:
        uv = [(ax + 1, ay + 23), (ax + 24, ay + 1), (ax + 47, ay + 23)]; n = (1 if xx_ > 0 else -1, 0, 0)
        _tri(m, [(xx_, ye, ze), (xx_, yt - .1, zt), (xx_, ye, zsau)], uv, n)
    return yt, zt
def hc(im, r, chan): return (chan - r) * U * DOC                             # hang anh -> do cao

XTay, XDong = anh('xuong_tay'), anh('xuong_dong2'); ONG = XTay.crop((195, 21, 225, 61)); MU_ONG = XTay.crop((192, 9, 228, 20))
GO = XTay.crop((83, 125, 89, 178)); DA_T = XTay.crop((40, 125, 78, 158))
def ong_khoi(m, x, z, y0, y1, r=.62):                                       # ong khoi khoi that + mieng
    hop(m, x - r, x + r, y0, y1, z + r, z - r, ONG, True)
    r2_ = r + .14; hop(m, x - r2_, x + r2_, y1, y1 + .45, z + r2_, z - r2_, MU_ONG, True)
    _qa(m, Image.new('RGBA', (30, 30), (30, 28, 34, 255)), (x - r2_, y1 + .45, z + r2_), (x + r2_, y1 + .45, z + r2_), (x + r2_, y1 + .45, z - r2_), (x - r2_, y1 + .45, z - r2_), (0, 1, 0))
# ---- nha khoi that (user 19/12: 'bat chuoc Trung Chau'): dung rieng, xoay vao san, long nha sau, mai cong 4 phia ----
TGA = anh('tuong'); DA_N = toi(TGA.crop((0, 24, TGA.width, TGA.height)), (.94, .93, .95)); DA_L = toi(DA, (.92, .9, .9)); GO_S = toi(XTay.crop((80, 122, 88, 176)), (1.1, 1.08, 1.05)); GO_X = toi(XTay.crop((40, 163, 78, 169)), (1.1, 1.08, 1.05)); GO_V = toi(XDong.crop((47, 110, 59, 140)), (1.35, 1.25, 1.2))
MA, MB, ML = anh('mai_a'), anh('mai_b'), anh('leu_ren3'); CDN = anh('cot_den'); DEN_T = anh('den_vang', KD).crop((0, 0, 32, 53))
NG_A, NG_B, NG_L = MA.crop((62, 54, 212, 76)), MB.crop((78, 36, 176, 66)), ML.crop((52, 20, 134, 48))
VIEN_L = [(12, 40), (26, 38), (35, 30), (40, 14), (50, 8)]
def lo_xay(m, im, hop_, D, san_, sau=1.15, rong=2.3, cao=2.25, h=4.6, x=0.):    # lo gach xay nho ra khoi vach sau + chup khoi len mai
    z1 = -D + .22; z0 = z1 + sau; A_ = im.crop(hop_)
    hop6(m, x - rong / 2, x + rong / 2, san_, san_ + cao, z0, z1, DA_N, DA_L); hop6(m, x - rong * .34, x + rong * .34, san_ + cao, h, z0 - .25, z1, DA_N)
    hop6(m, x - rong / 2 - .12, x + rong / 2 + .12, san_ + cao, san_ + cao + .14, z0 + .1, z1, GO_S)
    w_ = A_.width * U / 2; _qa(m, A_, (x - w_, san_, z0 + .02), (x + w_, san_, z0 + .02), (x + w_, san_ + A_.height * U * DOC, z0 + .02), (x - w_, san_ + A_.height * U * DOC, z0 + .02), (0, 0, 1))
    return z0
DX, HX, YX = 3.2, 4.6, 4.7                                                  # sau than, cao cot, cao mep mai
m = M(at); nha_mo(m, 9.2, DX, HX, GO_S, DA_N, DA_L, DA_L, XTay.crop((89, 121, 181, 188)), mo=4.2, XA=GO_X)
ZLO = lo_xay(m, XTay, (119, 149, 156, 189), DX, .28)
NOC_T = mai_khoi(m, MA.crop((0, 0, MA.width, 88)), 21, 84, [(21, 56), (50, 45), (64, 28), (78, 14), (84, 14)], YX, -DX / 2, 2.5, NG_A, GO_S)
for x_ in (-3.2, 3.2): dun_khoi(m, DEN_T, .35, x_, HX - .42 - DEN_T.height * U * DOC * .68, .12, .68)
ong_khoi(m, 2.9, -.95, YX + .2, NOC_T + 1.1); MH['xuong_tay'] = m
m = M(at); nha_mo(m, 8.6, DX, HX, GO_S, GO_V, DA_L, DA_L, XDong.crop((99, 100, 185, 161)), mo=4.2, XA=GO_X)
lo_xay(m, XDong, (117, 117, 164, 162), DX, .28)
n1 = mai_khoi(m, MB.crop((0, 0, MB.width, 80)), 17, 71, [(17, 74), (30, 68), (40, 58), (50, 38), (60, 16), (71, 13)], YX, -DX / 2, 2.4, NG_B, GO_S)
CUA = anh('nha_xa').crop((149, 48, 162, 71)); w2, d2, y2 = 2.5, 1.15, n1 + .95                  # tang mai tren (anh chot: xuong dong hai tang mai)
hop6(m, -w2, w2, YX + .3, y2, -DX / 2 + d2, -DX / 2 - d2, GO_V)
for x_ in (-w2, -w2 / 3, w2 / 3, w2): hop6(m, x_ - .13, x_ + .13, YX + .3, y2, -DX / 2 + d2 + .1, -DX / 2 + d2 - .1, GO_S)
NOC_D = mai_khoi(m, ML.crop((0, 0, ML.width, 57)), 12, 50, VIEN_L, y2, -DX / 2, 1.8, NG_L, GO_S)
BIEN = XDong.crop((112, 88, 168, 101)); dun_khoi(m, BIEN, .14, 0, HX - .62, .16)
for x_ in (-3.1, 3.1): dun_khoi(m, DEN_T, .35, x_, HX - .42 - DEN_T.height * U * DOC * .68, .12, .68)
ong_khoi(m, 3.35, -1.0, YX + .2, NOC_D + .5); MH['xuong_dong'] = m
m = M(at); nha_mo(m, 5.4, 2.4, 3.5, GO_S, GO_V, DA_L, DA_L, ML.crop((47, 63, 137, 123)), lung=.0, hien=.6, san=.2, mo=3.4, XA=GO_X)
mai_khoi(m, ML.crop((0, 0, ML.width, 57)), 12, 50, VIEN_L, 3.6, -1.2, 1.65, NG_L, GO_S)
hop6(m, -1.3, 1.3, .85, 1.0, -.75, -1.5, GO_X)                          # ban rен truoc lo
for x_ in (-1.15, 1.15): hop6(m, x_ - .1, x_ + .1, .2, .85, -.8, -1.4, GO_S)
for x_ in (-2.2, 2.2): dun_khoi(m, DEN_T, .3, x_, 3.5 - .42 - DEN_T.height * U * DOC * .55, .12, .55)
MH['leu_ren'] = m
m = M(at); NX = anh('nha_xa').crop((137, 38, 237, 108)); wn = NX.width * U / 2 * 1.35; hn = NX.height * U * DOC * 1.35; dn = 3.4          # nha pho xa: khoi that 1 can
_qa(m, NX, (-wn, 0, 0), (wn, 0, 0), (wn, hn, 0), (-wn, hn, 0), (0, 0, 1))
for s_ in (-1, 1): _qa(m, lat2(DA_N, dn / U, hn * .839 / U), *([(wn, 0, 0), (wn, 0, -dn), (wn, hn, -dn), (wn, hn, 0)] if s_ > 0 else [(-wn, 0, -dn), (-wn, 0, 0), (-wn, hn, 0), (-wn, hn, -dn)]), (s_, 0, 0))
mai_khoi(m, MB.crop((0, 0, MB.width, 80)), 17, 71, [(17, 74), (30, 68), (40, 58), (50, 38), (60, 16), (71, 13)], hn, -dn / 2, 2.2, NG_B, GO_S, tl=.82); MH['nha_xa'] = m

# ---- cong bac: 2 canh tuong + 2 tru go + mai, khoi that ----
CB = anh('cong_bac'); f = lambda c: (c - CB.width / 2) * U; CH = CB.height
m = M(at); dai(m, CB, 48, CH, 0, 0, 90)
GACH = CB.crop((6, 110, 50, 160)); GO_C = CB.crop((62, 80, 70, 146)); NG_C = CB.crop((70, 22, 170, 38))
for c0, c1, w0, w1 in ((0, 60, 3, 58), (180, 240, 182, 237)):
    hop(m, f(w0), f(w1), 0, hc(CB, 92, CH), 0, -1.6, GACH); mai(m, CB, c0, c1, 73, 95, hc(CB, 95, CH), .12, -1.75, 46, NG_C, GO_C, (f(w0) + .05, f(w1) - .05))
for w0, w1 in ((58, 78), (162, 182)): hop(m, f(w0), f(w1), 0, hc(CB, 50, CH), 0, -1.6, GO_C)
hop(m, f(58), f(182), hc(CB, 72, CH), hc(CB, 48, CH), 0, -1.6, GO_C)
mai_khoi(m, CB.crop((0, 0, CB.width, 49)), 12, 47, [(12, 56), (28, 46), (40, 24), (47, 22)], hc(CB, 47, CH), -.8, 1.5, NG_C, GO_C)
MH['cong_bac'] = m
# ---- cong tay: than da co vom xuyen that ----
CT = anh('cong_tay'); f = lambda c: (c - CT.width / 2) * U; CH = CT.height; DT = 3.0
m = M(at); GACH_T = CT.crop((10, 122, 40, 156)); NG_X = CT.crop((90, 26, 150, 48)); GO_X = CT.crop((100, 56, 140, 64))
for lat_ in (False, True):                                                   # mat truoc + mat sau
    i0 = len(m.v); dai(m, CT, 56, CH, 0, 0, 90)
    if lat_: xoay_m(m, 180, 0, -DT, i0)
for c0, c1, w0, w1 in ((0, 44, 5, 46), (188, 232, 186, 226)):
    hop(m, f(w0), f(w1), 0, hc(CT, 112, CH), -.3, -DT + .3, GACH_T); mai(m, CT, c0, c1, 76, 114, hc(CT, 114, CH), .5, -DT - .5, 40, NG_X, GACH_T, (f(w0), f(w1)))
VOM = [(78, CH), (78, 118)] + [(116.5 - 38.5 * math.cos(math.radians(t_)), 118 - 31 * math.sin(math.radians(t_))) for t_ in range(15, 180, 15)] + [(155, 118), (155, CH)]
for (ca, ra), (cb, rb) in zip(VOM, VOM[1:]):                                    # long vom: lop da theo cung
    A, B = (f(ca), hc(CT, ra, CH)), (f(cb), hc(CT, rb, CH)); L = math.dist(A, B); n = ((B[1] - A[1]) / L, -(B[0] - A[0]) / L, 0)
    _qa(m, lat2(toi(GACH_T, (.75, .75, .85)), DT / U, L / U), (*A, 0), (*A, -DT), (*B, -DT), (*B, 0), n)
h_ = hc(CT, 60, CH)                                                            # 2 hong ngoai than cong
for x_, s_ in ((f(43), -1), (f(189), 1)):
    _qa(m, lat2(GACH_T, DT / U, h_ * .839 / U), (x_, 0, 0), (x_, 0, -DT), (x_, h_, -DT), (x_, h_, 0), (s_, 0, 0))
mai_khoi(m, CT.crop((0, 0, CT.width, 58)), 15, 50, [(15, 76), (26, 62), (37, 30), (50, 30)], hc(CT, 50, CH), -DT / 2, 1.75, NG_X, GO_X)
xoay_m(m, 0, 0, DT / 2); MH['cong_tay'] = m
# ---- tuong da khoi: than 2 lop + mu ngoi 2 doc phu tuyet ----
TG = anh('tuong'); MU = TG.crop((0, 0, TG.width, 24)); THAN = TG.crop((0, 24, TG.width, TG.height)); DW = 1.1
THAN2 = Image.new('RGBA', (TG.width, 2 * THAN.height)); THAN2.paste(THAN, (0, 0)); THAN2.paste(toi(THAN, (.93, .93, .95)), (0, THAN.height)); HT = THAN2.height * U * DOC
def tuong(k, L, than=THAN2, mu=MU, dw=DW, tru=0.):
    m = M(at); h = than.height * U * DOC; x = L / 2; y1 = h + .62
    t = lat2(than, L / U, than.height)
    _qa(m, t, (-x, 0, dw / 2), (x, 0, dw / 2), (x, h, dw / 2), (-x, h, dw / 2), (0, 0, 1)); _qa(m, t, (x, 0, -dw / 2), (-x, 0, -dw / 2), (-x, h, -dw / 2), (x, h, -dw / 2), (0, 0, -1))
    e = lat2(than, dw / U, than.height)
    for s in (-1, 1): _qa(m, e, (s * x, 0, s * dw / 2), (s * x, 0, -s * dw / 2), (s * x, h, -s * dw / 2), (s * x, h, s * dw / 2), (s, 0, 0))
    tm = lat2(mu, L / U, mu.height); r = dw / 2 + .22                               # mu: 2 mai doc chum o noc
    for s in (-1, 1):
        _qa(m, tm, (-s * x, h - .12, s * r), (s * x, h - .12, s * r), (s * x, y1, 0), (-s * x, y1, 0), (0, .6, s * .8))
        ax, ay = at.patch(lat2(than, 40, 24)); _tri(m, [(s * x, h - .12, r), (s * x, h - .12, -r), (s * x, y1, 0)], [(ax + 1, ay + 23), (ax + 39, ay + 23), (ax + 20, ay + 1)], (s, 0, 0))
    if tru:                                                                   # tru da cach deu, mu tuyet
        n_ = max(1, round(L / tru)); r3 = dw / 2 + .14
        for i in range(n_ + 1):
            xp = -x + .25 + (L - .5) * i / n_; hop(m, xp - r3, xp + r3, 0, y1 + .12, r3, -r3, TRU, True)
            for s in (-1, 1):
                _qa(m, TUYET.crop((0, 0, 22, 14)), (xp - s * (r3 + .08), y1 + .1, s * (r3 + .08)), (xp + s * (r3 + .08), y1 + .1, s * (r3 + .08)), (xp + s * .12, y1 + .26, 0), (xp - s * .12, y1 + .26, 0), (0, .7, s * .7))
                _tri(m, [(xp + s * (r3 + .08), y1 + .1, r3 + .08), (xp + s * (r3 + .08), y1 + .1, -r3 - .08), (xp + s * .12, y1 + .26, 0)], [(ax + 1, ay + 1)] * 3, (s, .7, 0))
    MH[k] = m
XCT = CB.width * U / 2 - .15
tuong('t_bac_tay', X_CONG - XCT - (-46)); tuong('t_bac_dong', 46 - (X_CONG + XCT))
tuong('t_tay', -5.2 - ZB); tuong('t_dong', DUONG_D[0] - 1.2 - ZB)
TRU = toi(GACH_T, (1.05, 1.05, 1.1)); LCD = anh('lan_can_da'); LC_MU = lat2(TUYET, 64, 14); LC_T = toi(LCD.crop((6, 9, 246, LCD.height)), (1.1, 1.08, 1.12))
LC_2 = Image.new('RGBA', (LC_T.width, 2 * LC_T.height - 6)); LC_2.paste(LC_T, (0, 0)); LC_2.paste(LC_T, (0, LC_T.height - 6))
tuong('lc_nam', -10.6 - X_LC + .1, LC_2, MU, .55, 3.2); tuong('lc_tay', Z_LC - 3.3, LC_2, MU, .55, 3.2); tuong('lc_dong', Z_RAO - DUONG_D[1] - 1.0, LC_2, MU, .55, 3.2)
RAO_L = 27.6; TUY_R = TUYET.crop((0, 0, 24, 12)); m = M(at); rao_3d(m, RAO_L, GO_S, TUY_R, XA=GO_X); MH['rao_nam'] = m
m = M(at); rao_3d(m, 7.4, GO_S, TUY_R, XA=GO_X); MH['rao_ngan'] = m
# ---- them pho xa sau cong + cau thang 3D ----
m = M(at); xa = -50
for i in range(5):                                                             # cat dai cho vua bang mau
    x0, x1 = xa + 20 * i, xa + 20 * i + 20
    _qa(m, lat2(THAN2, 20 / U, CAO_THEM * .839 / U), (x0, 0, Z_THEM), (x1, 0, Z_THEM), (x1, CAO_THEM, Z_THEM), (x0, CAO_THEM, Z_THEM), (0, 0, 1))
tt = lat2(TUYET, 20 / U, 18 / U); ax, ay = at.patch(tt)
for i in range(5):
    x0, x1 = xa + 20 * i, xa + 20 * i + 20
    m.quad((x0, CAO_THEM, Z_THEM), (x1, CAO_THEM, Z_THEM), (x1, CAO_THEM, Z_THEM - 18), (x0, CAO_THEM, Z_THEM - 18), (ax + .02, ay + .02, ax + tt.width - .02, ay + tt.height - .02), (0, 1, 0))
_qa(m, lat2(DA, 5.2 / U, 13.5 / U), (X_CONG - 2.6, CAO_THEM + .03, Z_THEM), (X_CONG + 2.6, CAO_THEM + .03, Z_THEM), (X_CONG + 2.6, CAO_THEM + .03, Z_THEM - 13.5), (X_CONG - 2.6, CAO_THEM + .03, Z_THEM - 13.5), (0, 1, 0))
i0 = len(m.v); cau_thang(m, 5.0, CAO_THEM, 4.0, toi(DA, (1.3, 1.3, 1.3)), toi(DA, (.6, .6, .68)), THAN, TUYET.crop((0, 0, 24, 24)), w_ma=.6, h_ma=.35, h_bac=.22)
xoay_m(m, 0, X_CONG, Z_THEM + 4.0, i0); MH['them_xa'] = m

# ---- vat nho: thoi phong 3D ----
def khoi(k, im, R, st, tl=1., la=0.):
    m = M(at); phong_m(m, im, R, st); m.v = [np.asarray(v_) * tl for v_ in m.v]
    if la: rung(m, la=la, y0=1.0 * tl, y1=im.height * U * DOC * tl)
    MH[k] = m
khoi('de_ren', anh('de_ren'), 5, 2, .55); khoi('chau_than', anh('chau_than'), 6, 2, .85); khoi('thung_nuoc', anh('thung_nuoc'), 8, 2, .85)
GG = anh('gia_giao2'); m = M(at); dun_khoi(m, GG.crop((0, 0, GG.width, 104)), .42, tl=.9); MH['gia_giao'] = m
TK = anh('tu_kiem2'); m = M(at); dun_khoi(m, TK, 1.0, tl=.9); MH['tu_kiem'] = m
for k_, R_ in (('sap_kiem', 12), ('sap_giap', 12), ('dong_cui', 12), ('da_mai', 5), ('gia_cheo', 4)): khoi(k_, anh(k_), R_, 2)
khoi('xe_quang', anh('xe_quang'), 8, 2); khoi('thung_quang', anh('thung_quang'), 8, 2, .85); khoi('bao_than', anh('bao_than'), 8, 2)
m = M(at); dun_khoi(m, CDN, .3, tl=.95); MH['cot_den'] = m; khoi('da_tuyet', anh('da_tuyet'), 14, 3); khoi('da_nho', anh('da_tuyet'), 10, 3, .6)
khoi('tung', anh('tung3'), 22, 4, 1., .4); khoi('tung_nho', anh('tung3'), 18, 4, .66, .4)
khoi('thong_to', anh('thong_to', KD), 24, 4, 1., .45); khoi('cum_thong', anh('cum_thong', KD), 24, 4, 1., .45)
CV = anh('co_vang2'); m = M(at); dai(m, CV, 0, CV.height, 0, 0, 90); m.v = [np.asarray(v_) * .66 for v_ in m.v]; hcv = CV.height * U * DOC * .66
m.c = [(0, .3 * min(1, max(0, 1 - p_[1] / hcv))) for p_ in m.v]; MH['co_treo'] = m
m = M(at); cot_vuong(m, GO, -.85, -.06, 4.9, .09); cot_vuong(m, GO, .85, -.06, 4.9, .09); hop(m, -1.15, 1.15, 4.75, 4.95, 0, -.14, GO, True)
i0 = len(m.v); dai(m, CV, 0, CV.height, 0, 0, 90)
for i in range(i0, len(m.v)): m.v[i] = np.asarray(m.v[i]) * .74 + np.array((0, .72, .06))
MH['co_dung'] = m
for k, m in MH.items(): m.save(OUT + f'{k}.obj')
at.im.save(OUT + 'bang_mau.png')

# ---------------- dat vat ----------------
P = []
def add(k, x, z, y=0., q=0.): P.append((k, x, y, z, q))
add('them_xa', 0, 0); add('cong_bac', X_CONG, ZB + .8)
add('t_bac_tay', (-46 + X_CONG - XCT) / 2, ZB); add('t_bac_dong', (46 + X_CONG + XCT) / 2, ZB)
add('t_tay', XT, (ZB - 5.2) / 2, 0, 90); add('t_dong', XD, (ZB + DUONG_D[0] - 1.2) / 2, 0, 90)
add('xuong_tay', X_TAY, ZX, 0, QX); add('xuong_dong', X_DONG, ZX, 0, -QX); add('cong_tay', GT[0], GT[1], 0, GT[2])
add('lc_nam', (X_LC - .1 - 10.6) / 2, Z_LC); add('lc_tay', X_LC, (3.3 + Z_LC) / 2, 0, 90); add('lc_dong', XD, (DUONG_D[1] + 1.0 + Z_RAO) / 2, 0, 90)
add('rao_nam', XD - RAO_L / 2, Z_RAO); add('rao_ngan', -6.7, Z_LC)
for x_ in (X_CONG - 3.85, X_CONG + 3.85): add('co_treo', x_, ZB + .92, .25)
THO, DE_X = ((-9.6, -5.2, False), (12.9, -5.2, True)), .85        # 2 tho ren: x, z, quay sang phai; de dat lech DE_X ve phia tay bua
for x_, z_, l_ in THO: add('de_ren', x_ + (DE_X if l_ else -DE_X), z_ + .12)
# quanh xuong tay
add('thung_quang', -20.6, -12.0); add('bao_than', -20.0, -10.2); add('xe_quang', -20.4, -7.4); add('dong_cui', -6.0, -11.9); add('thung_nuoc', -6.4, -8.9)
add('gia_giao', 5.4, 11.4, 0, -14); add('da_mai', -14.0, -4.0)
# quanh xuong dong
add('tu_kiem', 8.3, -11.6, 0, 16); add('thung_nuoc', 7.2, -9.0); add('thung_nuoc', 9.6, -9.4); add('da_mai', 18.0, -4.0); add('thung_quang', 22.8, -11.6); add('bao_than', 23.0, -9.4)
# pho phia nam duong: sap vu khi nhin cheo kieu Cho Dong
add('sap_giap', -17.2, 7.6); add('gia_cheo', -12.0, 7.8); add('sap_kiem', -8.4, 8.0); add('cot_den', -2.6, 6.4, 0, -14); add('cot_den', -21.0, 6.6, 0, 14)
add('xe_quang', -24.2, 5.8); add('thung_quang', -8.6, 11.2); add('thung_quang', -11.4, 10.8); add('bao_than', -5.8, 11.4); add('co_dung', -3.6, 11.6, 0, 12)
add('gia_cheo', 2.0, 10.4); add('cot_den', 5.6, 6.4, 0, 14)
# goc leu ren
add('leu_ren', 14.0, 11.0, 0, -16); add('chau_than', 9.0, 9.6); add('cot_den', 21.0, 6.6, 0, -14); add('thung_nuoc', 18.8, 10.6); add('dong_cui', 22.4, 10.8)
# dong kin: rung tung ngoai tuong, pho xa tren them
for x_, z_, q_ in ((-18.5, -26.5, 20), (-8.6, -26, 16), (12.6, -26, -16), (22.5, -26.5, -20)): add('nha_xa', x_, z_, CAO_THEM, q_)
add('nha_xa', 2.0, -35.0, CAO_THEM); add('nha_xa', -33, -30, CAO_THEM); add('nha_xa', 37, -30, CAO_THEM)
for x_ in (-3.4, 7.4): add('cot_den', x_, Z_THEM - 1.0, CAO_THEM)
for i, x_ in enumerate((-42, -35.5, -29, -21.6, -6.4, 9.6, 25.6, 32, 38.5, 44)): add('tung', x_ + rng.uniform(-.5, .5), -17.4 - (i % 2) * 1.2)
for i, x_ in enumerate((-25, -5, 8.6, 28.6)): add('thong_to', x_, Z_THEM - 4.0 - (i % 2), CAO_THEM)
for sx in (-1, 1):
    for i, z_ in enumerate(np.arange(-12.5, 26, 4.2)):
        if (sx > 0 and DUONG_D[0] - 1.6 < z_ < 16.5) or (sx < 0 and -7.0 < z_ < 4.0): continue
        add('tung' if i % 2 == 0 else 'cum_thong', sx * ((33.4 if sx < 0 and z_ < 14 else 29.8) + rng.uniform(-.6, .6)), z_)
        if sx > 0 or not -9 < z_ < 0: add('thong_to' if i % 2 == 0 else 'tung', sx * (35.6 + rng.uniform(-.8, .8)), z_ + 1.6)
        add('cum_thong', sx * 41.6, z_)
for x_, z_ in ((-32.5, -9), (-33.5, 6.4), (33.5, -4.0), (33.0, 13.0)): add('da_tuyet', x_, z_)
for x_, z_ in ((-40, -2), (41, 2.5)): add('thong_to', x_, z_); add('cum_thong', x_, z_ + 3)
for x_, z_ in ((29.0, 8.6), (34.5, 9.4), (40.5, 8.8)): add('da_nho', x_, z_)                # phia nam loi dong chi de vat thap
for x_, z_ in ((30.6, 16.6), (37.0, 17.4)): add('tung_nho', x_, z_)
add('cot_den', 26.8, 6.6); add('cot_den', 26.8, -1.4)
# phia nam: da thap sat rao, tung lui xa cho khoi che san
for x_, z_ in ((-22.5, 13.6), (-15.6, 14.6), (1.0, 17.0), (22.6, 16.6)): add('da_tuyet', x_, z_)
for x_, z_ in ((-9.0, 15.0), (-3.4, 15.0), (7.4, 16.2), (15.0, 16.0)): add('da_nho', x_, z_)
for x_, z_ in ((-24.5, 18.0), (-18.5, 20.5), (-10.5, 21.5), (-2.5, 23.0), (6.0, 23.5), (13.5, 22.5), (20.0, 21.0), (26.0, 18.0)): add('tung_nho', x_, z_)
for x_ in (-14, -6, 2, 10, 18): add('cum_thong', x_, 28.5)
mesh = {k: RES + f'{k}.obj' for k in MH}
HV = dict(xuong_tay=[(10.3, 4.3, 0, -1.3)], xuong_dong=[(9.7, 4.3, 0, -1.3)], leu_ren=[(6.5, 3.2, 0, -1.0)], sap_kiem=[(4.6, 2.0, 0, -1.0)], sap_giap=[(3.8, 1.8, 0, -.8)], dong_cui=[(3.6, 1.6, 0, -.6)], da_mai=[(2.2, 1.0, 0, -.3)], gia_cheo=[(3.4, 1.2, 0, -.5)], de_ren=[(1.3, .9, 0, -.2)], chau_than=[(1.4, 1.0, 0, -.2)],
          thung_nuoc=[(1.6, 1.1, 0, -.2)], gia_giao=[(3.8, 1.0, 0, -.3)], tu_kiem=[(4.8, 1.0, 0, -.3)], xe_quang=[(3.0, 1.6, 0, -.4)], thung_quang=[(2.4, 1.5, 0, -.4)],
          bao_than=[(2.2, 1.1, 0, -.3)], cot_den=[(1.2, .9, 0, -.2)], co_dung=[(2.0, .4, 0, 0)])
n = viet_canh(G, 'PhoRenKiem', RES + 'nen.png', W0, D0, spawn=(21.0, 2.6), gioi_min=(-27.6, ZB + .9), gioi_max=(30.0, Z_RAO - .5),
              quai=False, cam_z=2.6 + 30.2, vat=P, mesh=mesh, vat_lieu={'mat_prk': (RES + 'bang_mau.png', list(MH))}, hop_va_cham=HV, den=('cot_den',), out=OUT + 'pho_ren_kiem.tscn')
c = open(OUT + 'pho_ren_kiem.tscn', encoding='utf8').read()
ER, SR, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
for s_, i_ in (('tuyet_roi', 's_tuyet'), ('nguoi_cho', 's_nguoi'), ('cong_canh', 's_cong'), ('lua_chay', 's_lua'), ('hieu_ung_ren', 's_ren')): ext('Script', f'res://canh/{s_}.gd', i_)
ext('Texture2D', RES + 'tuyet_ngoai.png', 't_tuyet'); ext('Texture2D', 'res://canh/kim/kim_dien/nui.png', 't_nui')
RANH = []                                                                    # (rong, sau, x, z, goc)
def ranh(a, b, c_, e): RANH.append((b - a, e - c_, (a + b) / 2, (c_ + e) / 2, 0))
ranh(-30, X_CONG - 1.75, ZB - 1.2, ZB + .9); ranh(X_CONG + 1.75, 34, ZB - 1.2, ZB + .9)          # tuong bac + 2 canh cong
ranh(XT - .5, XT + .5, ZB, -5.2); ranh(XD - .5, XD + .5, ZB, DUONG_D[0] - 1.2); ranh(XD - .4, XD + .4, DUONG_D[1] + 1.0, Z_RAO)
ranh(XD, 34, DUONG_D[0] - 2.0, DUONG_D[0] - 1.0); ranh(XD, 34, DUONG_D[1] + 1.0, DUONG_D[1] + 2.0)
ranh(-30, -3.0, Z_LC - .35, Z_LC + .35); ranh(-3.3, -2.7, Z_LC, Z_RAO); ranh(X_LC - .4, X_LC + .4, 2.4, Z_LC)
ca, sa = math.cos(math.radians(GT[2])), math.sin(math.radians(GT[2]))
for w0, w1 in ((-4.8, -1.45), (1.45, 4.8)):                                       # 2 mong cong tay (xoay), chua vom di qua
    xm = (w0 + w1) / 2; RANH.append((w1 - w0, 3.0, GT[0] + xm * ca, GT[1] - xm * sa, GT[2]))
RANH.append((3.4, .5, GT[0] - 1.0 * sa, GT[1] - 1.0 * ca, GT[2]))            # cong dang khoa: chan trong long vom, khong cho ra sau map
for x_ in (-9.6, 12.9): ranh(x_ - 1.2, x_ + 1.2, -5.7, -4.9)                       # 2 tho ren + de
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
N_.append(f'[node name="NuiXa" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, 16, -56){NL}cast_shadow = 0{NL}mesh = SubResource("q_nui")')
# ---- hieu ung ----
def hu(ten, x, y, z, s_, **kw): N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}position = Vector3({x:.2f}, {y:.2f}, {z:.2f}){NL}script = ExtResource("{s_}")' + ''.join(f'{NL}{k} = {v}' for k, v in kw.items()))
def tu(X, Z, q, x, z): c_, s_ = math.cos(math.radians(q)), math.sin(math.radians(q)); return X + x * c_ + z * s_, Z - x * s_ + z * c_
for t_, X_x, q_, xo, zo, noc in (('Tay', X_TAY, QX, 2.9, -.95, NOC_T + 1.5), ('Dong', X_DONG, -QX, 3.35, -1.0, NOC_D + .9)):
    x_, z_ = tu(X_x, ZX, q_, 0, ZLO + .12); hu('LuaLo' + t_, x_, 1.0, z_, 's_lua', co=.8, nang_den=3.0, tam_den=8.5)
    x_, z_ = tu(X_x, ZX, q_, xo, zo); hu('Khoi' + t_, x_, noc, z_, 's_ren', kieu='"khoi"')
x_, z_ = tu(14.0, 11.0, -16, 0, -1.1); hu('LuaLeu', x_, 1.2, z_, 's_lua', co=.55, nang_den=1.8, tam_den=5.0); hu('LuaChau', 9.0, 1.5, 9.3, 's_lua', co=.6, nang_den=1.2, tam_den=4.0)
# 2 tho ren (tools/kim_nguoi.py, trong NGUOI) nen bua len de + ga + tia nang, nhu Cho Dong
ext('Script', 'res://canh/hinh_dong.gd', 's_dong'); ext('Shader', 'res://canh/khong_khi/tia_nang.gdshader', 'sh_tia')
for i, (x_, z_, l_) in enumerate(THO): hu(f'TiaTho{i}', x_ + (DE_X if l_ else -DE_X), 1.1, z_ + .3, 's_ren', kieu='"tia"', theo=f'NodePath("../ThoRen{i}")')
for g_ in (0, 1, 2): ext('Texture2D', f'res://canh/trung_chau/cho_dong/dong/ga_{g_}.png', f'ga{g_}')
for i, (g_, x_, z_) in enumerate(((0, 1.0, 7.6), (1, 4.2, 8.4), (2, -15.0, 9.0), (0, 21.0, -3.0))):
    N_.append(f'[node name="Ga{i}" type="Node3D" parent="."]{NL}position = Vector3({x_}, 0, {z_}){NL}script = ExtResource("s_dong"){NL}anh = ExtResource("ga{g_}"){NL}lang_thang = 1.2{NL}ti = 0.55')
SR.append(f'[sub_resource type="ShaderMaterial" id="m_tia"]{NL}shader = ExtResource("sh_tia"){NL}shader_parameter/manh = 0.15'); SR.append(f'[sub_resource type="QuadMesh" id="q_tia"]{NL}material = SubResource("m_tia"){NL}size = Vector2(3.2, 16)')
for i, (x_, z_, q_) in enumerate(((-19.0, -6.0, -26), (-4.5, -9.0, -24), (8.5, 2.0, -27), (20.5, -5.0, -25), (-11.0, 8.0, -24))):
    N_.append(f'[node name="TiaNang{i}" type="MeshInstance3D" parent="."]{NL}position = Vector3({x_}, 5.2, {z_}){NL}rotation_degrees = Vector3(0, 0, {q_}){NL}cast_shadow = 0{NL}mesh = SubResource("q_tia")')
for i, (k, x, y, z, q) in enumerate(P):
    if k == 'thung_nuoc': hu(f'Hoi{i}', x, 1.9, z - .1, 's_ren', kieu='"hoi"')
    if k == 'da_mai': hu(f'Tia{i}', x, 1.75, z + .15, 's_ren', kieu='"tia"', nhip=round(float(rng.uniform(.9, 1.4)), 2))
for i, w_ in enumerate((-2.5, 2.5)):
    N_.append(f'[node name="DenCongTay{i}" type="OmniLight3D" parent="."]{NL}position = Vector3({GT[0] + w_ * math.cos(math.radians(GT[2])) + 1.9 * math.sin(math.radians(GT[2])):.2f}, 2.6, {GT[1] - w_ * math.sin(math.radians(GT[2])) + 1.9 * math.cos(math.radians(GT[2])):.2f}){NL}light_color = Color(1, 0.78, 0.45, 1){NL}light_energy = 1.1{NL}omni_range = 4.0')
# ---- nguoi ----
NGUOI = [*((f'ThoRen{i}', 'tho_ren', (x_, z_), 'rieng = 1.0' + ('\nlat_rieng = true' if l_ else '')) for i, (x_, z_, l_) in enumerate(THO)),
         ('BanKiem', 'ban_nam', (-5.6, 7.6), 'rieng = 0.5'), ('BanGiap', 'ban_nu', (-14.4, 6.6), 'rieng = 0.5'),
         ('ThoRenLeu', 'dau_bep', (11.0, 12.0), 'huong_dung = "trai"\nrieng = 0.0'),
         ('GacBac0', 'linh_tuan', (X_CONG - 2.5, ZB + 2.2), 'huong_dung = "xuong"'), ('GacBac1', 'linh_tuan', (X_CONG + 2.5, ZB + 2.2), 'huong_dung = "xuong"'),
         ('GacTay', 'linh_tuan', (-20.4, -4.2), 'huong_dung = "phai"'),
         ('GanhQuang', 'phu_ganh', [(-20.2, -5.4, 6, 'len'), (-17.6, -2.0, 0, ''), (-10.0, -2.0, 0, ''), (4.0, 1.0, 0, ''), (6.6, 7.6, 6, 'xuong'), (-2.0, 4.6, 0, ''), (-15.6, 4.6, 5, 'trai')], 'toc = 1.2'),
         ('KhachMua', 'thu_sinh', [(5.6, -10.4, 8, 'phai'), (2.0, -6.0, 0, ''), (-2.6, -10.6, 7, 'len'), (2.0, -4.0, 5, 'xuong')], 'toc = 1.0'),
         ('TieuThu', 'tieu_thu', [(21.4, 2.0, 0, ''), (16.0, 6.6, 7, 'xuong'), (7.6, 4.4, 0, ''), (-10.4, 5.2, 6, 'xuong'), (-15.6, 5.2, 6, 'xuong'), (0.0, 2.0, 4, 'trai')], 'toc = 1.0'),
         ('DeTuKiemGay', 'de_tu_kiem_gay', (9.2, -2.6), 'huong_dung = "xuong"\nrieng = 0.4\nnhip = 6.0')]
def v3(ds): return 'PackedVector3Array(' + ', '.join(f'{x:g}, 0, {z:g}' for x, z in ds) + ')'
for ten, a_, cho, them in NGUOI:
    ta = ext('Texture2D', f'res://canh/nguoi/{a_}.png', f'n_{ten}'); tk = ext('Texture2D', f'res://canh/nguoi/{a_}_khoi.png', f'k_{ten}')
    vt = (f'position = Vector3({cho[0]:g}, 0, {cho[1]:g}){NL}' if isinstance(cho, tuple) else
          f'duong = {v3([d[:2] for d in cho])}{NL}dung_tai = PackedFloat32Array({", ".join(str(d[2]) for d in cho)}){NL}nhin_tai = PackedStringArray({", ".join(chr(34) + d[3] + chr(34) for d in cho)}){NL}')
    N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_nguoi"){NL}{vt}anh = ExtResource("{ta}"){NL}khoi = ExtResource("{tk}"){NL}{them}')
# ---- cong ----
CONG = [('Dong', 28.6, sum(DUONG_D) / 2, (1.6, 5.6), 0, f'toi = "res://canh/kim/dai_tuyen_nguoi/dai_tuyen_nguoi.tscn"{NL}cong_den = "Tay"{NL}vao = Vector3(-3, 0, 0){NL}huong_vao = "trai"'),
        ('Bac', X_CONG, ZB + 1.1, (3.2, 1.2), 0, f'toi = "res://canh/kim/vo_duong/vo_duong.tscn"{NL}cong_den = "Nam"{NL}vao = Vector3(0, 0, 3){NL}huong_vao = "xuong"'),
        ('Tay', GT[0] + .6 * sa, GT[1] + .6 * ca, (2.8, 1.6), GT[2], f'toi = "res://canh/kim/bang_ho/bang_ho.tscn"{NL}cong_den = "Dong"{NL}vao = Vector3(3.2, 0, 1.4){NL}huong_vao = "phai"')]
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, x_, z_, (w, d), q_, them in CONG:
    SR.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 3, {d})')
    N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_:.2f}, 0, {z_:.2f}){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{them}')
    N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 1.5, 0){NL}' + (f'rotation_degrees = Vector3(0, {q_}, 0){NL}' if q_ else '') + f'shape = SubResource("hop_cong_{t_}")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1)
nd_ = c.index('[node '); c = c[:nd_] + (NL + NL).join(SR) + NL + NL + c[nd_:]
c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
# anh sang kieu Trung Chau, pha chieu tuyet tim nhe cho lua lo noi len
c = c.replace('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.58, 0.62, 0.8, 1)')
c = c.replace('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.68, 0.72, 0.9, 1)')
c = c.replace('light_color = Color(1, 0.92, 0.78, 1)', 'light_color = Color(1, 0.9, 0.84, 1)')
c = c.replace('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\nco_buom = false\n\n[node name="ChienDau"', 1)
c = c.replace('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 56.0').replace('directional_shadow_max_distance = 70.0', 'directional_shadow_max_distance = 100.0')
c = c.replace('rotation_degrees = Vector3(-48, -35, 0)', 'rotation_degrees = Vector3(-36, -35, 0)')
c = c.replace('glow_intensity = 0.3', 'glow_intensity = 0.22').replace('dof_blur_amount = 0.06', 'dof_blur_amount = 0.035')
open(OUT + 'pho_ren_kiem.tscn', 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat,', len(RANH), 'ranh, tuong cao', round(HT, 2), 'noc', round(NOC_T, 2), round(NOC_D, 2))
