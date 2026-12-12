"""Ban do 5 - Pho Tay (Trung Chau), theo phuong an 5A (user chon 12/12).
   python tools/pho_tay.py <thu-muc-project>
   Tay: tuong thanh + Tay mon (ra Rung Phong Do, Thach Linh), ngoai thanh da + phong do.
   Giua: pho chinh dong-tay (dong: ve Quang truong).
   Tay bac: san tiem ren (dat cat).  Dong bac: quan tro co san trong.
   Tay nam: san tiem thuoc (dat cat, sap, gian phoi).  Dong nam: san da lat.  Nam: phong do, bui.
   Buoc 1: bo cuc + mat dat (dung lai o Wang dat cat / co xanh / duong da cua Trung Chau)."""
import sys, os, shutil
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
from ban_do import *

G = sys.argv[1]; NG = G + '/gen_ai/ban_do/trung_chau/'; VT = NG + 'pho_tay/'
OUT = G + '/canh/trung_chau/pho_tay/'; os.makedirs(OUT, exist_ok=True); os.makedirs(VT, exist_ok=True)
RES = 'res://canh/trung_chau/pho_tay/'
HU = G + '/canh/trung_chau/hau_uyen/'
rng = np.random.default_rng(55)

TW, TH = 36, 36; W0, D0 = TW * T * U, TH * T * U            # 48 x 48 don vi
NW, ND = TW * T, TH * T
px = lambda x, z: (round((x + W0 / 2) / U), round((z + D0 / 2) / U))
cot = lambda x: round((x + W0 / 2) / (T * U)); hang = lambda z: round((z + D0 / 2) / (T * U))

# ---------------- bo cuc (don vi) ----------------
XT = -16.0                                   # tuong thanh tay (tam), day ~2.4
PHO = (-0.4, 4.0)                            # pho chinh dong-tay (z0, z1)
REN = (-13.0, -1.4, -19.6, -3.4)             # san tiem ren (x0, x1, z0, z1)
QUAN = (1.4, 17.0, -21.0, -3.4)              # khuon vien quan tro
THUOC = (-13.0, 2.6, 6.4, 19.0)              # san tiem thuoc
SAN_DN = (2.6, 24.0, 6.4, 19.0)              # san da dong nam
DUONG_DONG = (17.8, 21.4)                    # hem doc phia dong (x0, x1)

# ---------------- mat dat: 0 da lat, 1 co xanh, 2 duong da toi, 3 dat cat ----------------
V = np.ones((TH + 1, TW + 1), int)
def vung(x0, x1, z0, z1, k): V[hang(z0):hang(z1) + 1, cot(x0):cot(x1) + 1] = k
vung(XT - 2.6, W0 / 2, PHO[0] - 1.4, PHO[1] + 1.4, 0)                     # le da quanh pho chinh
vung(XT + 1.4, W0 / 2, -21.5, PHO[0], 0)                                  # khu pho bac: nen da (san ren, quan tro dat len tren)
vung(XT + 1.4, W0 / 2, PHO[1], 20.6, 0)                                   # khu pho nam
vung(REN[0] + 1.4, REN[1] - 1.4, REN[2] + 1.4, REN[3] - 1.4, 3)           # san dat cat tiem ren (vien da 1 o)
vung(THUOC[0] + 1.4, THUOC[1] - 1.4, THUOC[2] + 1.4, THUOC[3] - 1.4, 3)   # san dat cat tiem thuoc
vung(QUAN[0] + 2.8, QUAN[1] - 2.8, QUAN[2] + 4.2, QUAN[3] - 2.8, 1)       # san co trong quan tro
vung((QUAN[0] + QUAN[1]) / 2 - 1.4, (QUAN[0] + QUAN[1]) / 2 + 1.4, QUAN[2] + 4.2, QUAN[3], 0)   # loi da giua san quan
vung(XT - 2.6, W0 / 2, PHO[0], PHO[1], 2)                                 # long pho: da nho mau toi, xuyen Tay mon
# user 12/12: bo hem doc phia dong (phia bac khong noi map nao)
vung(-W0 / 2, XT - 4.0, PHO[0] - 1.4, PHO[1] + 1.4, 0); vung(-W0 / 2, XT - 2.6, PHO[0], PHO[1], 2)   # duong ra ngoai thanh
nen = ghep_nen(V, {1: bo_o(NG + 'o_nen/co_xanh'), 2: bo_o(NG + 'o_nen/duong'), 3: bo_o(NG + 'o_nen/co')}, rng)
nen.save(VT + 'nen_buoc1.png'); nen.save(OUT + 'nen.png')

# ---------------- buoc 2: tuong thanh + Tay mon, quan tro, phong do (user duyet buoc 1 12/12) ----------------
QT = NG + 'quang_truong/'; VH = NG + 'hau_uyen/ai/'; VA = VT + 'ai/'
QUAN_ = os.environ.get('QUAN', 'B'); PHONG = os.environ.get('PHONG', 'C')   # user chon 12/12: 1A, 2B, 3C
def anh(p): im = Image.open(p).convert('RGBA'); return im.crop(im.getbbox())
def quad_anh(m, im, bl, br, tr, tl, n):
    ax, ay = m.at.patch(im); m.quad(bl, br, tr, tl, (ax + .02, ay + .02, ax + im.width - .02, ay + im.height - .02), n)
at = Atlas(4096); MH = {}                                                  # 12/12: tuong bao 4 phia can them cho
GACH = Image.open(QT + 'tuong_nen_a.png').convert('RGBA').crop((0, 20, 360, 40))   # gach da xam (cung bo voi tru cong map 4)
HT = 2.6; NUA = .6; LC = .35                                                       # cao tuong thanh, nua be day, cao lan can trong
hp = round((HT + LC) * .839 / U)                                                  # so hang anh mat tuong
MAT = Image.new('RGBA', (360, hp))
for y_ in range(0, hp, 20): MAT.paste(GACH, (0, y_))
X_, Z_ = px(*SAN_DN[0:3:2]); LOI = nen.crop((X_ + 40, Z_ + 40, X_ + 40 + round(2 * NUA / U), Z_ + 40 + 360))   # mat thanh: da lat nhu san
def lat(im, h):                                                                  # lap anh theo chieu doc cho du h hang
    o = Image.new('RGBA', (im.width, h))
    for y_ in range(0, h, im.height): o.paste(im, (0, y_))
    return o
def hop(m, x0, x1, z0, z1, y0, y1, im):                                           # khoi gach: mat nam, mat dong, mat tren
    im = lat(im, 400)
    def c(w, h): return im.crop((0, im.height - max(1, round(h * .839 / U)), max(1, round(w / U)), im.height))
    quad_anh(m, c(x1 - x0, y1 - y0), (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1), (0, 0, 1))
    quad_anh(m, c(z1 - z0, y1 - y0), (x1, y0, z1), (x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (1, 0, 0))
    quad_anh(m, im.crop((0, 0, max(1, round((x1 - x0) / U)), max(1, round((z1 - z0) / U)))), (x0, y1, z1), (x1, y1, z1), (x1, y1, z0), (x0, y1, z0), (0, 1, 0))
def tuong_doc(m, xw, z0, z1, s_=1):                                               # tuong thanh doc theo z: s_ +1 tuong tay (mat trong nhin +x), -1 tuong dong
    xi = xw + s_ * NUA; xo = xw - s_ * NUA; z = z0
    while z < z1 - .01:
        w = min(360 * U, z1 - z)
        quad_anh(m, MAT.crop((0, 0, round(w / U), MAT.height)), (xi, 0, z + w), (xi, 0, z), (xi, HT + LC, z), (xi, HT + LC, z + w), (s_, 0, 0))
        quad_anh(m, LOI.crop((0, 0, LOI.width, round(w / U))), (min(xi, xo), HT, z + w), (max(xi, xo), HT, z + w), (max(xi, xo), HT, z), (min(xi, xo), HT, z), (0, 1, 0))
        z += w
    for zr in np.arange(z0 + .25, z1 - .5, 1.1):                                  # rang cua tren mep ngoai
        hop(m, min(xo, xo + s_ * .5), max(xo, xo + s_ * .5), zr, zr + .6, HT, HT + .7, GACH)
    hop(m, min(xi, xi - s_ * .3), max(xi, xi - s_ * .3), z0, z1, HT, HT + LC, GACH)  # lan can trong
def tuong_bac(m, zw, x0, x1):                                                     # tuong thanh bac (cung gach): mat trong nhin nam, rang cua mep bac
    for xa in np.arange(x0, x1 - .01, 14.): hop(m, xa, min(xa + 14., x1), zw - NUA, zw + NUA, 0, HT + LC, GACH)   # anh gach chi rong 15 don vi -> chia doan
    for xr in np.arange(x0 + .25, x1 - .5, 1.1): hop(m, xr, xr + .6, zw - NUA, zw - NUA + .5, HT + LC, HT + .7 + LC, GACH)
def tuong_nam(m, zw, x0, x1, h):                                                  # tuong nam THAP (cung gach) de khong che san phia nam (cach map 4)
    for xa in np.arange(x0, x1 - .01, 14.): hop(m, xa, min(xa + 14., x1), zw - NUA, zw + NUA, 0, h, GACH)
    for xr in np.arange(x0 + .25, x1 - .5, 1.1): hop(m, xr, xr + .6, zw - NUA, zw - NUA + .5, h, h + .5, GACH)
def mat_nam(m, xw, z, h):                                                         # dau tuong nhin ve nam (gach)
    im = MAT.crop((0, MAT.height - round(h * .839 / U), round(2 * NUA / U), MAT.height))
    quad_anh(m, im, (xw - NUA, 0, z), (xw + NUA, 0, z), (xw + NUA, h, z), (xw - NUA, h, z), (0, 0, 1))
# user 12/12: Tay mon nam doc tuong thanh, dung cach dung cong tay map 4 (cot do 2 ben loi, mai ngoi phu ngang loi, dau mai nhin nam + nhin vao pho); kieu map 5: ngoi hong
GT = (PHO[0] - 1.0, PHO[1] + 1.0)                                                 # khoang Tay mon
# user 12/12: tuong bao kin 4 phia cung mot chat lieu gach xam; cua Dong ve Quang truong (cung kieu Tay mon)
# user 12/12 (lan 2): 4 tuong phai cung cao, cung day, cung cach dung -> 1 ham tuong() cho ca 4 phia; tuong nam lui ra mep, gioi han di lai phia nam lui vao de tuong khong che nguoi choi
ZB, ZS, XE = -22.9, 24.4, 22.8                                                    # tuong bac, tuong nam, tuong dong
BR = lat(GACH, 400)
def mat_gach(w, h): return BR.crop((0, BR.height - max(1, round(h * .839 / U)), max(1, round(w / U)), BR.height))
def khoi(m, x0, x1, z0, z1, y0, y1, tren):                                        # khoi gach du 5 mat
    h = y1 - y0
    quad_anh(m, mat_gach(x1 - x0, h), (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1), (0, 0, 1))
    quad_anh(m, mat_gach(x1 - x0, h), (x1, y0, z0), (x0, y0, z0), (x0, y1, z0), (x1, y1, z0), (0, 0, -1))
    quad_anh(m, mat_gach(z1 - z0, h), (x1, y0, z1), (x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (1, 0, 0))
    quad_anh(m, mat_gach(z1 - z0, h), (x0, y0, z0), (x0, y0, z1), (x0, y1, z1), (x0, y1, z0), (-1, 0, 0))
    quad_anh(m, tren, (x0, y1, z1), (x1, y1, z1), (x1, y1, z0), (x0, y1, z0), (0, 1, 0))
LOI = lat(LOI.crop((0, 0, LOI.width, 288)), 360)                                  # 12/12: chi lay doan da (duoi 288 hang lan co)
LOI_N = LOI.rotate(90, expand=True); DINH = GACH.crop((0, 0, round(.6 / U), round(.45 / U)))
def tuong(m, a0, a1, c, doc, ngoai):                                              # doc: chay theo z tai x=c; ngoai: phia ngoai thanh (+1/-1)
    for a in np.arange(a0, a1 - .01, 14.):
        b = min(a + 14., a1)
        if doc: khoi(m, c - NUA, c + NUA, a, b, 0, HT, LOI.crop((0, 0, LOI.width, round((b - a) / U))))
        else: khoi(m, a, b, c - NUA, c + NUA, 0, HT, LOI_N.crop((0, 0, round((b - a) / U), LOI_N.height)))
    o = c + ngoai * NUA; e0, e1 = min(o, o - ngoai * .45), max(o, o - ngoai * .45)
    for r in np.arange(a0 + .25, a1 - .5, 1.1):                                    # rang cua mep ngoai
        if doc: khoi(m, e0, e1, r, r + .6, HT, HT + .6, DINH)
        else: khoi(m, r, r + .6, e0, e1, HT, HT + .6, DINH)
m = M(at)
for xw_, ng_ in ((XT, -1), (XE, 1)): tuong(m, ZB - NUA, GT[0] - .3, xw_, True, ng_); tuong(m, GT[1] + .3, ZS + NUA, xw_, True, ng_)
tuong(m, XT + NUA, XE - NUA, ZB, False, -1); tuong(m, XT + NUA, XE - NUA, ZS, False, 1)
TWP = Image.open(NG + 'vat_moi/tuong.png').convert('RGBA').crop((0, 8, 360, 80))      # ngoi hong (Quang truong)
CGH = anh(VA + 'cong_hong.png')                                                   # cong map 4 doi mai hong
NGOI_H = Image.open(NG + 'vat_moi/nha_hang.png').convert('RGBA').crop((72, 36, 196, 96))   # ngoi hong that cat tu mai nha hang (kho)
# user 12/12: 2 cot nhu map 4, mai khong phang -> cong khoi that dung chung ban_do.cong_doc
cong_doc(m, XT, GT[0] - .3, GT[1] + .3, HT + 1.5, CGH.crop((15, 38, 35, CGH.height)), NGOI_H, TWP.crop((0, 0, 120, 10)), CGH.crop((40, 13, 72, 27)), CGH.crop((19, 45, 30, 60)))
cong_doc(m, XE, GT[0] - .3, GT[1] + .3, HT + 1.5, CGH.crop((15, 38, 35, CGH.height)), NGOI_H, TWP.crop((0, 0, 120, 10)), CGH.crop((40, 13, 72, 27)), CGH.crop((19, 45, 30, 60)))   # cua Dong
MH['tuong_thanh'] = m
q = anh(VA + f'quan_{QUAN_}.png'); m = M(at); y, z = dai(m, q, q.height - 64, q.height, 0, 0, 90); dai(m, q, 0, q.height - 64, y, z, 70)
m.v = [np.asarray(q_) * 1.35 for q_ in m.v]; MH['quan_tro'] = m
q = anh(VA + 'quan_D_tron.png'); m = M(at); y, z = dai(m, q, q.height - 64, q.height, 0, 0, 90); dai(m, q, 0, q.height - 64, y, z, 70); MH['nha_ren'] = m
m = M(at); im = anh(VA + f'phong_{PHONG}.png'); dai(m, im, 0, im.height, 0, 0, 86); MH['phong_do'] = m
# buoc 3 (user chon 12/12): tiem ren = lo D + de 6 (PixelLab) + gia binh khi (kho, nhu Quang truong)
for k, f_, goc in (('lo_ren', 'lo_ren_3.png', 84), ('de_ren', 'de_5_bua.png', 80), ('sap_A', 'sap_thuoc_0.png', 80), ('sap_B', 'sap_thuoc_1.png', 80), ('sap_D', 'sap_thuoc_3.png', 80)):
    m = M(at); im = anh(VA + f_); dai(m, im, 0, im.height, 0, 0, goc); MH[k] = m
# tiem thuoc (user chon 12/12): sap C + gian phoi 3 (PixelLab) + thung go, xe hang (kho)
for k, f_, goc in (('sap_thuoc', VA + 'sap_thuoc_2.png', 80), ('gian_phoi', VA + 'gian_phoi_2.png', 84),
                   ('thung_go', NG + 'vat_moi/thung_go.png', 80), ('xe_hang', NG + 'vat_moi/xe_hang.png', 80)):
    m = M(at); im = anh(f_); dai(m, im, 0, im.height, 0, 0, goc); MH[k] = m
# san quan tro + san da dong nam (12/12): do kho (tuong thap ngoi hong, cot den, ban tra, gio, thung)
TQ = Image.open(NG + 'vat_moi/tuong.png').convert('RGBA').crop((0, 8, 360, 80))
GQ = ((QUAN[0] + QUAN[1]) / 2 - 1.4, (QUAN[0] + QUAN[1]) / 2 + 1.4)          # khoang cong san quan (theo loi da)
m = M(at)
for x0, x1 in ((QUAN[0] + 1.4, GQ[0]), (GQ[1], QUAN[1] - 1.4)):
    x = x0
    while x < x1 - .01:
        w = min(15., x1 - x); c1 = round(w * 24); xc = x + 7.5
        y, z = dai(m, TQ, 22, 72, 0, 0, 90, 0, c1, xc); dai(m, TQ, 0, 22, y, z, 30, 0, c1, xc); x += w
MH['tuong_quan'] = m
SANQ = os.environ.get('SANQ', '1')                                                # user 12/12: san quan tro - 1 bo tuong mo ra pho, 2 tuong gach thap bao 3 phia + cong mai
HQ = 1.2; NQ = .25                                                                # cao, nua day tuong san
def tuong_thap(m, a0, a1, c, doc):
    for a in np.arange(a0, a1 - .01, 14.):
        b = min(a + 14., a1); t_ = BR.crop((0, 0, round((b - a) / U), round(2 * NQ / U)))
        if doc: khoi(m, c - NQ, c + NQ, a, b, 0, HQ, t_.rotate(90, expand=True))
        else: khoi(m, a, b, c - NQ, c + NQ, 0, HQ, t_)
ZQ = QUAN[3] - 1.0; XQ = (QUAN[0] + 1.4, QUAN[1] - 1.4); ZQ0 = QUAN[2] + 2.6   # tuong truoc, 2 ben; ZQ0 = sat mat truoc quan
m = M(at)
tuong_thap(m, XQ[0], GQ[0] - .3, ZQ, False); tuong_thap(m, GQ[1] + .3, XQ[1], ZQ, False)
tuong_thap(m, ZQ0, ZQ + NQ, XQ[0], True); tuong_thap(m, ZQ0, ZQ + NQ, XQ[1], True)
MH['tuong_san'] = m
m = M(at)                                                                         # cong san: dung cong_doc (lap theo truc z) roi xoay 90 do khi dat
cong_doc(m, 0, -(GQ[1] - GQ[0]) / 2 - .3, (GQ[1] - GQ[0]) / 2 + .3, HQ + 1.7, CGH.crop((15, 38, 35, CGH.height)), NGOI_H, TWP.crop((0, 0, 120, 10)), CGH.crop((40, 13, 72, 27)), CGH.crop((19, 45, 30, 60)), RX=1.0, NHO=.6)
m.v = [np.array((-q_[2], q_[1], q_[0])) for q_ in m.v]; m.n = [(-n_[2], n_[1], n_[0]) for n_ in m.n]   # xoay -90 do ngay trong luoi de doc mai sang (xoay +90 thi doc mai nhin nam bi den)
MH['cong_san'] = m
for k, goc in (('cot_den_2', 90), ('ban_tra', 72), ('gio_dua', 72), ('gio_qua', 70)):
    m = M(at); im = anh(NG + f'vat_moi/{k}.png'); dai(m, im, 0, im.height, 0, 0, goc); MH[k] = m
m = M(at); im = anh(NG + 'vat_moi/gia_vu_khi.png'); dai(m, im, 0, im.height, 0, 0, 84); MH['gia_vu_khi'] = m
for k, m in MH.items(): m.save(OUT + f'{k}.obj')
at.im.save(OUT + 'bang_mau.png')
P = []
def add(k, x, z, y=0., q=0.): P.append((k, x, y, z, q))
add('tuong_thanh', 0, 0)
add('quan_tro', (QUAN[0] + QUAN[1]) / 2, QUAN[2] + 2.2)
for x_, z_ in ((-19.6, -19.5), (-22.4, -14.2), (-19.0, -8.6), (-22.0, 9.4), (-19.4, 14.8), (-22.2, 20.6),   # ngoai thanh, chua loi ra tay
               (-13.6, -20.9), (20.6, -20.2), (19.8, -10.4), (12.0, 15.0), (-9.6, 22.2), (-1.4, 22.8), (9.8, 22.4), (19.6, 22.6)):  # bac, nam: thua
    add('phong_do', x_ + rng.uniform(-.3, .3), z_ + rng.uniform(-.3, .3))
# user 12/12 'trong trai qua': them nha tiem ren (quan_D da tra tien, xoa chu vo nghia), cho nho o san da, cay bon, den
add('nha_ren', (REN[0] + REN[1]) / 2, REN[2] + .4)
add('lo_ren', -10.4, -13.2); add('de_ren', -7.4, -10.4)
add('gia_vu_khi', -10.8, -7.0); add('gia_vu_khi', -3.8, -13.0)
add('sap_thuoc', -5.4, 9.8); add('thung_go', -10.8, 9.4); add('xe_hang', -0.2, 14.0)
for x_, z_ in ((-10.2, 13.4), (-8.0, 16.4), (-3.6, 16.0)): add('gian_phoi', x_, z_)
if SANQ == '2': add('tuong_san', 0, 0); add('cong_san', (GQ[0] + GQ[1]) / 2, ZQ)
else: pass                                                                        # cach 1: cot den san quan nam trong day den doc pho
add('ban_tra', 5.2, -9.6)
for i_, x_ in enumerate(np.arange(-12.0, 18.1, 6.0)): add('cot_den_2', x_, (5.8, -1.9)[i_ % 2])   # user 12/12: den doc pho cach deu 6, so le nam-bac
add('sap_B', 6.2, 9.8); add('sap_A', 11.6, 9.6); add('sap_D', 17.0, 9.8)          # cho nho: 3 sap PixelLab con lai
add('ban_tra', 7.6, 15.4); add('ban_tra', 16.4, 15.8)
add('gio_dua', 20.6, 11.4); add('gio_qua', 20.2, 14.2); add('thung_go', 20.8, 17.6); add('thung_go', 20.6, -17.8)
# (den le pho da gom vao day den doc pho o tren)
# user 12/12: cay dung tren nen da phai co bon cay tron (dat co + vien gach), cat tu nen co san
CO = nen.crop((*px((QUAN[0] + QUAN[1]) / 2 - 4, -12), *px((QUAN[0] + QUAN[1]) / 2 - 2, -10)))   # manh co trong san quan
VG = lat(GACH, 60).resize((60, 60))
for k_, x_, y_, z_, q_ in P:
    if k_ != 'phong_do' or V[hang(z_), cot(x_)] != 0: continue
    cx, cz = px(x_, z_); R = round(1.1 / U); r_ = R - 4
    vg = Image.new('L', (2 * R, 2 * R)); ImageDraw.Draw(vg).ellipse((0, 0, 2 * R - 1, 2 * R - 1), 255)
    lo = Image.new('L', (2 * R, 2 * R)); ImageDraw.Draw(lo).ellipse((4, 4, 2 * R - 5, 2 * R - 5), 255)
    nen.paste(VG.resize((2 * R, 2 * R)).convert('RGB'), (cx - R, cz - R), vg)
    nen.paste(CO.resize((2 * R, 2 * R)), (cx - R, cz - R), lo)
nen.save(OUT + 'nen.png')
mesh = {k: RES + f'{k}.obj' for k in MH}
HV = dict(tuong_thanh=[(2 * NUA, GT[0] - .3 - ZB, xw_, (GT[0] - .3 + ZB) / 2) for xw_ in (XT, XE)] + [(2 * NUA, ZS - GT[1] - .3, xw_, (GT[1] + .3 + ZS) / 2) for xw_ in (XT, XE)]
                    + [(XE - XT, 2 * NUA, (XT + XE) / 2, zw_) for zw_ in (ZB, ZS)],
          quan_tro=[(12.0, 1.6, 0, -.5)], phong_do=[(1.1, .9, 0, -.1)],
          lo_ren=[(3.4, 1.4, 0, -.3)], de_ren=[(1.2, .8, 0, -.1)], gia_vu_khi=[(2.6, .5, 0, -.1)],
          sap_thuoc=[(4.0, 1.4, 0, -.3)], sap_A=[(4.0, 1.4, 0, -.3)], sap_B=[(4.0, 1.4, 0, -.3)], sap_D=[(4.0, 1.4, 0, -.3)], nha_ren=[(9.0, 1.4, 0, -.6)], gian_phoi=[(1.6, .9, 0, -.1)], thung_go=[(1.6, 1.0, 0, -.1)], xe_hang=[(3.6, 1.2, 0, -.3)],
          tuong_san=[(GQ[0] - .3 - XQ[0], 2 * NQ, (XQ[0] + GQ[0] - .3) / 2, ZQ), (XQ[1] - GQ[1] - .3, 2 * NQ, (GQ[1] + .3 + XQ[1]) / 2, ZQ), (2 * NQ, ZQ - ZQ0, XQ[0], (ZQ + ZQ0) / 2), (2 * NQ, ZQ - ZQ0, XQ[1], (ZQ + ZQ0) / 2)],
          cot_den_2=[(.6, .5, 0, -.1)], ban_tra=[(3.6, .9, 0, -.3)], gio_dua=[(2.4, 1.6, 0, -.3)], gio_qua=[(1.8, .8, 0, -.2)])
n = viet_canh(G, 'PhoTay', RES + 'nen.png', W0, D0, spawn=(20.0, 2.2), gioi_min=(-22.5, -22.0), gioi_max=(22.0, 21.0),
              quai=False, cam_z=2.2 + 30.2, vat=P, mesh=mesh, vat_lieu={'mat_pt': (RES + 'bang_mau.png', list(MH))},
              hop_va_cham=HV, den=('cot_den_2',), out=OUT + 'pho_tay.tscn')
for t_ in ('nui_xa', 'nui_gan'): shutil.copy(HU + t_ + '.png', OUT + t_ + '.png')
c = open(OUT + 'pho_tay.tscn', encoding='utf8').read(); NL = chr(10); ZB = -D0 / 2 + 1
c = c.replace('[sub_resource', NL.join(f'[ext_resource type="Texture2D" path="{RES}{t_}.png" id="t_{t_}"]' for t_ in ('nui_xa', 'nui_gan', 'co_ngoai')) + NL + NL + '[sub_resource', 1)
SR, N_ = [], []
for t_, ly in (('nui_xa', 3), ('nui_gan', 4)):
    SR.append(f'[sub_resource type="StandardMaterial3D" id="m_{t_}"]{NL}transparency = 1{NL}shading_mode = 0{NL}albedo_texture = ExtResource("t_{t_}"){NL}texture_filter = 0{NL}uv1_scale = Vector3({ly}, 1, 1)')
def tam(ten, sr, x, y, z, w, h):
    N_.append(f'[node name="{ten}" type="MeshInstance3D" parent="."]{NL}position = Vector3({x:.3f}, {y:.3f}, {z:.3f}){NL}cast_shadow = 0{NL}mesh = SubResource("{ten}_q")')
    SR.append(f'[sub_resource type="QuadMesh" id="{ten}_q"]{NL}material = SubResource("{sr}"){NL}size = Vector2({w:.3f}, {h:.3f})')
tam('NuiXa', 'm_nui_xa', 0, 3.7, ZB - 7.6, 768 * 7.4 / 128 * 3, 7.4)
tam('NuiGan', 'm_nui_gan', 0, 2.7, ZB - 5.7, 768 * 5.4 / 128 * 4, 5.4)
nen.crop((0, ND - 96, 96, ND)).save(OUT + 'co_ngoai.png')
SR.append(f'[sub_resource type="StandardMaterial3D" id="m_co_ngoai"]{NL}albedo_texture = ExtResource("t_co_ngoai"){NL}texture_filter = 0{NL}roughness = 1.0{NL}uv1_scale = Vector3(50, 50, 1)')
SR.append(f'[sub_resource type="PlaneMesh" id="q_co_ngoai"]{NL}material = SubResource("m_co_ngoai"){NL}size = Vector2(200, 122)')
SR.append(f'[sub_resource type="StandardMaterial3D" id="m_troi"]{NL}shading_mode = 0{NL}albedo_color = Color(0.85, 0.9, 0.91, 1)')
SR.append(f'[sub_resource type="QuadMesh" id="q_troi"]{NL}material = SubResource("m_troi"){NL}size = Vector2(220, 30)')
N_.append(f'[node name="TroiBac" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, 13, {ZB - 10.5}){NL}cast_shadow = 0{NL}mesh = SubResource("q_troi")')
N_.append(f'[node name="CoNgoai" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, -0.06, {ZB + 57}){NL}cast_shadow = 0{NL}mesh = SubResource("q_co_ngoai")')
nd = c.index('[node '); c = c[:nd] + (NL + NL).join(SR) + NL + NL + c[nd:]
c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
c = c.replace('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 52.0').replace('directional_shadow_max_distance = 70.0', 'directional_shadow_max_distance = 100.0')
c = c.replace('rotation_degrees = Vector3(-48, -35, 0)', 'rotation_degrees = Vector3(-36, -35, 0)')
c = c.replace('glow_intensity = 0.3', 'glow_intensity = 0.18').replace('dof_blur_amount = 0.06', 'dof_blur_amount = 0.035')
c = c.replace('mesh = ExtResource("m_cong_san")', 'mesh = ExtResource("m_cong_san")' + NL + 'cast_shadow = 0')   # mai cong san: doc nam bi doc bac do bong toi den -> tat do bong
open(OUT + 'pho_tay.tscn', 'w', encoding='utf8', newline='\n').write(c)
print(n, 'vat the')

# so do bo cuc de duyet: nen + nhan vung
so = nen.resize((NW // 2, ND // 2)); d = ImageDraw.Draw(so)
def nhan(x, z, s):
    X, Z = px(x, z); d.text((X // 2 - 3 * len(s), Z // 2 - 6), s, fill=(255, 255, 255), stroke_width=2, stroke_fill=(0, 0, 0))
d.rectangle([px(XT - 1.2, 0)[0] // 2, 0, px(XT + 1.2, 0)[0] // 2, ND // 2], outline=(200, 60, 40), width=2)
nhan(XT, -12, 'Tuong thanh'); nhan(XT, 6.2, 'Tay mon'); nhan(-20.5, -14, 'Da +'); nhan(-20.5, -12.6, 'phong do')
nhan(-21.0, 1.0, '<- Rung Phong / Thach Linh'); nhan(21.0, 5.2, 'Quang truong ->')
nhan(-7.2, -12, 'Tiem ren'); nhan(9.2, -15, 'Quan tro'); nhan(9.2, -9, '(san trong)')
nhan(-5.2, 12, 'Tiem thuoc'); nhan(13, 12, 'San da + sap'); nhan(0, 21.8, 'Phong do + bui'); nhan(0, -22.6, 'Cay + nha pho phia bac')
so.save(VT + 'so_do_buoc1.png')
print('buoc 1 xong', nen.size)
import noi_ban_do; noi_ban_do.them('pho_tay', OUT + 'pho_tay.tscn')   # cong chuyen canh (13/12)
