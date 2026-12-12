"""Ban do 7 - Dich tram (Trung Chau): ben xe ngua, theo phuong an 7B (user chon 13/12).
   python tools/dich_tram.py <thu-muc-project>
   Bac: cong ra Quang truong; tay bac: tram lon mai xanh; dong bac: quay ve.
   Giua: duong da toi doc bac -> nam; tay duong: bai xe + rom + bang ban do duong; dong duong: bai ngua co rao (nen dat).
   Nam: tuong thanh + Nam mon (ra Hoang Mieu).  Tay, dong: tuong kin (khong noi map nao).
   Buoc 1: mat dat + tuong 4 phia + 2 cong (cung so do, cung do voi map 5-6)."""
import os, sys, shutil
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
from ban_do import *

G = sys.argv[1]; NG = G + '/gen_ai/ban_do/trung_chau/'; VT = NG + 'dich_tram/'
OUT = G + '/canh/trung_chau/dich_tram/'; os.makedirs(OUT, exist_ok=True); os.makedirs(VT, exist_ok=True)
RES = 'res://canh/trung_chau/dich_tram/'
HU = G + '/canh/trung_chau/hau_uyen/'
rng = np.random.default_rng(77)

TW, TH = 36, 36; W0, D0 = TW * T * U, TH * T * U            # 48 x 48 don vi (nhu map 6)
NW, ND = TW * T, TH * T
px = lambda x, z: (round((x + W0 / 2) / U), round((z + D0 / 2) / U))
cot = lambda x: round((x + W0 / 2) / (T * U)); hang = lambda z: round((z + D0 / 2) / (T * U))

# ---------------- bo cuc (don vi) - doc theo anh 7B ----------------
XT, XE, ZB, ZS = -22.8, 22.8, -22.9, 24.4    # tuong bao 4 phia (cung so do map 5, 6)
DUONG = (0.0, 4.4)                            # duong da toi doc giua: tam x, be rong (Quang truong -> Nam mon)
TRAM = (-14.0, -18.6)                         # tram lon mai xanh: tam x, mat truoc z
QUAY = (6.8, -17.6)                           # quay ve (nho); 13/12 doi tu x 13: mai chuong che (soat_canh)
BAI_NGUA = (6.6, 20.4, -10.0, 9.6)            # bai ngua co rao: x0, x1, z0, z1 (nen dat)
BAI_XE = (-20.4, -4.4, -9.0, 14.0)            # bai xe + rom (nen da, de do sau)
CO = [(-19.4, 19.4, 1.4), (19.4, 19.4, 1.4), (19.6, -19.8, 1.3)]   # bai co goc (cay sau)

# ---------------- mat dat: 0 da lat, 1 co xanh, 2 duong da toi, 3 dat ----------------
V = np.zeros((TH + 1, TW + 1), int)
def vung(x0, x1, z0, z1, k): V[hang(z0):hang(z1) + 1, cot(x0):cot(x1) + 1] = k
def tron(cx, cz, r, k):
    for i in range(TH + 1):
        for j in range(TW + 1):
            x, z = j * T * U - W0 / 2, i * T * U - D0 / 2
            if (x - cx) ** 2 + (z - cz) ** 2 <= r * r: V[i, j] = k
V[:, :] = 1                                                                 # ngoai thanh: co
vung(XT - 1.4, XE + 1.4, ZB - 1.4, ZS + 1.4, 0)                             # trong thanh + vanh duoi chan tuong: lat da
vung(DUONG[0] - 2.6, DUONG[0] + 2.6, -D0 / 2, D0 / 2, 0)                    # le da ngoai 2 cong
vung(DUONG[0] - DUONG[1] / 2, DUONG[0] + DUONG[1] / 2, -D0 / 2, D0 / 2, 2)  # duong da toi xuyen bac -> nam
vung(BAI_NGUA[0] + .4, BAI_NGUA[1] - .4, BAI_NGUA[2] + .4, BAI_NGUA[3] - .4, 3)   # bai ngua: dat
for cx, cz, r in CO: tron(cx, cz, r, 1)
nen = ghep_nen(V, {1: bo_o(NG + 'o_nen/co_xanh'), 2: bo_o(NG + 'o_nen/duong'), 3: bo_o(NG + 'o_nen/co')}, rng)
nen = nen.convert('RGBA'); r2 = np.random.default_rng(712); LA = 14             # la roi lac dac (cung bo la map 6)
KH = []
for i in range(25):
    q = Image.open(NG + f'cho_dong/ai/la/la_{i}.png').convert('RGBA'); q = q.crop(q.getbbox()); KH.append(q.resize((LA, round(LA * q.height / q.width)), Image.BOX))
def roi(x, z, kh):
    k_ = kh.rotate(float(r2.uniform(0, 360)), resample=Image.NEAREST, expand=True)
    a_ = np.array(k_); a_[..., 3] = np.where(a_[..., 3] > 110, 255, 0); k_ = Image.fromarray(a_)
    X, Z = px(x, z); nen.alpha_composite(k_, (X - k_.width // 2, Z - k_.height // 2))
for cx, cz, _ in CO:
    for _ in range(4):
        g_ = r2.uniform(0, 2 * np.pi); d_ = r2.uniform(.8, 3.0); roi(cx + d_ * np.cos(g_), cz + d_ * np.sin(g_), KH[int(r2.integers(25))])
for _ in range(24): roi(r2.uniform(XT + 2, XE - 2), r2.uniform(ZB + 6, ZS - 3), KH[int(r2.integers(25))])
nen.save(VT + 'nen_buoc1.png'); nen.save(OUT + 'nen.png')

# ---------------- tuong 4 phia + cong bac (Quang truong) + Nam mon: y het map 6 ----------------
QT = NG + 'quang_truong/'; VP = NG + 'pho_tay/ai/'
def anh(p): im = Image.open(p).convert('RGBA'); return im.crop(im.getbbox())
def quad_anh(m, im, bl, br, tr, tl, n):
    ax, ay = m.at.patch(im); m.quad(bl, br, tr, tl, (ax + .02, ay + .02, ax + im.width - .02, ay + im.height - .02), n)
def lat(im, h):
    o = Image.new('RGBA', (im.width, h))
    for y_ in range(0, h, im.height): o.paste(im, (0, y_))
    return o
at = Atlas(4096); MH = {}
GACH = Image.open(QT + 'tuong_nen_a.png').convert('RGBA').crop((0, 20, 360, 40))
HT = 2.6; NUA = .6
N5 = Image.open(G + '/canh/trung_chau/pho_tay/nen.png').convert('RGBA'); X5, Z5 = px(2.6, 6.4)
LOI = N5.crop((X5 + 40, Z5 + 40, X5 + 40 + round(2 * NUA / U), Z5 + 40 + 288)); LOI = lat(LOI, 360); LOI_N = LOI.rotate(90, expand=True)
BR = lat(GACH, 400); DINH = GACH.crop((0, 0, round(.6 / U), round(.45 / U)))
def mat_gach(w, h): return BR.crop((0, BR.height - max(1, round(h * .839 / U)), max(1, round(w / U)), BR.height))
def khoi(m, x0, x1, z0, z1, y0, y1, tren):
    h = y1 - y0
    quad_anh(m, mat_gach(x1 - x0, h), (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1), (0, 0, 1))
    quad_anh(m, mat_gach(x1 - x0, h), (x1, y0, z0), (x0, y0, z0), (x0, y1, z0), (x1, y1, z0), (0, 0, -1))
    quad_anh(m, mat_gach(z1 - z0, h), (x1, y0, z1), (x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (1, 0, 0))
    quad_anh(m, mat_gach(z1 - z0, h), (x0, y0, z0), (x0, y0, z1), (x0, y1, z1), (x0, y1, z0), (-1, 0, 0))
    quad_anh(m, tren, (x0, y1, z1), (x1, y1, z1), (x1, y1, z0), (x0, y1, z0), (0, 1, 0))
def tuong(m, a0, a1, c, doc, ngoai):
    for a in np.arange(a0, a1 - .01, 14.):
        b = min(a + 14., a1)
        if doc: khoi(m, c - NUA, c + NUA, a, b, 0, HT, LOI.crop((0, 0, LOI.width, round((b - a) / U))))
        else: khoi(m, a, b, c - NUA, c + NUA, 0, HT, LOI_N.crop((0, 0, round((b - a) / U), LOI_N.height)))
    o = c + ngoai * NUA; e0, e1 = min(o, o - ngoai * .45), max(o, o - ngoai * .45)
    for r in np.arange(a0 + .25, a1 - .5, 1.1):
        if doc: khoi(m, e0, e1, r, r + .6, HT, HT + .6, DINH)
        else: khoi(m, r, r + .6, e0, e1, HT, HT + .6, DINH)
TWP = Image.open(NG + 'vat_moi/tuong.png').convert('RGBA').crop((0, 8, 360, 80))
CGH = anh(VP + 'cong_hong.png'); NGOI_H = Image.open(NG + 'vat_moi/nha_hang.png').convert('RGBA').crop((72, 36, 196, 96))
CD = lambda m, x, z0, z1: cong_doc(m, x, z0, z1, HT + 1.5, CGH.crop((15, 38, 35, CGH.height)), NGOI_H, TWP.crop((0, 0, 120, 10)), CGH.crop((40, 13, 72, 27)), CGH.crop((19, 45, 30, 60)))
GB = (DUONG[0] - 2.6, DUONG[0] + 2.6)                                           # khoang cong bac / Nam mon
m = M(at)
for xw_, ng_ in ((XT, -1), (XE, 1)): tuong(m, ZB - NUA, ZS + NUA, xw_, True, ng_)   # tay, dong: kin
for zw_, ng_ in ((ZB, -1), (ZS, 1)):
    tuong(m, XT + NUA, GB[0] - .3, zw_, False, ng_); tuong(m, GB[1] + .3, XE - NUA, zw_, False, ng_)
MH['tuong_thanh'] = m
m = M(at); CD(m, 0, GB[0] - DUONG[0] - .3, GB[1] - DUONG[0] + .3)                  # cong: dung theo z roi xoay -90 (nhu cong bac map 6)
m.v = [np.array((-q_[2], q_[1], q_[0])) for q_ in m.v]; m.n = [(-n_[2], n_[1], n_[0]) for n_ in m.n]; MH['cong'] = m
NM = os.environ.get('NM', 'B')                                                   # 13/12 user chon B. Nam mon: A cong mai (nhu cong bac) | B cong mo 2 cot (khong mai che nguoi, camera nhin tu nam)
m = M(at)
for x_ in GB: cot_vuong(m, CGH.crop((15, 38, 35, CGH.height)), x_ + (-.3 if x_ < 0 else .3), ZS, HT + 1.5, r=.42)
MH['cong_mo'] = m
# ---------------- buoc 2 (user chon 13/12: tram 6 = ai/tram_5, quay ve B = ai/quay_1) ----------------
VA = VT + 'ai/'; TL_TRAM = float(os.environ.get('TL', '1.9')); D_TRAM = 3.6 / TL_TRAM   # 13/12 user: tram to hon, chon x1.9; sau nha giu 3.6 (sat tuong bac)
#                                      # tram: khoi that (nhu nha pho map 6), phong 1.3 cho ra nha chinh
q = Image.open(VA + 'tram_5.png').convert('RGBA'); ym, x0, x1 = 78, 24, 144; yb = q.getbbox()[3]
mb = q.crop((0, 0, q.width, ym)).getbbox(); mai = q.crop((mb[0], mb[1], mb[2], ym))
m = M(at); nha_khoi_mai(m, q.crop((x0, ym, x1, yb)), q.crop((x0, ym + 4, x0 + 24, yb)), mai, q.crop((x0 + 20, mb[1] + 8, x1 - 20, ym - 4)), q.crop((x0 + 4, ym + 2, x0 + 28, ym + 26)), D=D_TRAM)
m.v = [np.asarray(v_) * TL_TRAM for v_ in m.v]; MH['tram'] = m
m = M(at); im = anh(VA + 'quay_1.png'); dai(m, im, 0, im.height, 0, 0, 84); MH['quay_ve'] = m
# ---------------- buoc 3 (user chon 13/12 theo goi y: xe 1-3, bang 2, co 2, ngua 1/2/5/9, rom 1+6, rao 1) ----------------
from PIL import ImageOps
def the(k, f_, goc, tl=1., lat_=False):                                          # tam anh dung (card), tl: thu nho, lat_: lat ngang
    m = M(at); im = anh(VA + f_)
    if lat_: im = ImageOps.mirror(im)
    dai(m, im, 0, im.height, 0, 0, goc); m.v = [np.asarray(v_) * tl for v_ in m.v]; MH[k] = m
for i in range(3): the(f'xe_{i}', f'xe_{i}.png', 84); the(f'xe_{i}_l', f'xe_{i}.png', 84, lat_=True)
the('bang', 'bang_1.png', 86, .8); the('rom_0', 'rom_0.png', 80, .8); the('rom_5', 'rom_5.png', 80, .8)
for i in (0, 1, 4, 8): the(f'ngua_{i}', f'ngua_{i}.png', 86); the(f'ngua_{i}_l', f'ngua_{i}.png', 86, lat_=True)
TL_CO = .6; the('co', 'co_1.png', 90, TL_CO)                                       # co treo mat nam 2 cot Nam mon
y_lo = 0.; h_ = max(v[1] for v in MH['co'].v); MH['co'].c = [(0., .3 * (1 - v[1] / h_)) for v in MH['co'].v]   # dau tren dung yen, duoi bay
# rao bai ngua: khoi that (cot vuong + 3 thanh ngang co mat tren) de nhin goc nao cung thay, ke ca rao doc bac-nam
RAO = Image.open(VA + 'rao_0.png').convert('RGBA'); R_COT = RAO.crop((6, 4, 12, 14)); R_THANH = RAO.crop((16, 17, 46, 22))
H_RAO, KC_COT = 1.15, 2.0
def thanh(m, a, b, y, doc):                                                         # 1 thanh ngang tu a -> b (x hoac z), day .12, cao .14
    L = abs(b - a); im = lat2(R_THANH, L / U, .14 * .839 / U); it = lat2(R_THANH, L / U, .12 / U); t, d = .07, .06
    if not doc:
        x0, x1, z = min(a, b), max(a, b), thanh.c
        quad_anh(m, im, (x0, y, z + d), (x1, y, z + d), (x1, y + t * 2, z + d), (x0, y + t * 2, z + d), (0, 0, 1))
        quad_anh(m, im, (x1, y, z - d), (x0, y, z - d), (x0, y + t * 2, z - d), (x1, y + t * 2, z - d), (0, 0, -1))
        quad_anh(m, it, (x0, y + t * 2, z + d), (x1, y + t * 2, z + d), (x1, y + t * 2, z - d), (x0, y + t * 2, z - d), (0, 1, 0))
    else:
        z0, z1, x = min(a, b), max(a, b), thanh.c
        quad_anh(m, im, (x + d, y, z1), (x + d, y, z0), (x + d, y + t * 2, z0), (x + d, y + t * 2, z1), (1, 0, 0))
        quad_anh(m, im, (x - d, y, z0), (x - d, y, z1), (x - d, y + t * 2, z1), (x - d, y + t * 2, z0), (-1, 0, 0))
        quad_anh(m, it.rotate(90, expand=True), (x - d, y + t * 2, z1), (x + d, y + t * 2, z1), (x + d, y + t * 2, z0), (x - d, y + t * 2, z0), (0, 1, 0))
def rao(m, a0, a1, c, doc):                                                         # doan rao thang: doc=True chay theo z tai x=c
    n = max(1, round(abs(a1 - a0) / KC_COT)); ds = np.linspace(a0, a1, n + 1); thanh.c = c
    for a in ds: cot_vuong(m, lat2(R_COT, R_COT.width, H_RAO * .839 / U), c if doc else a, a if doc else c, H_RAO, r=.11)
    for y in (.3, .62, .92): thanh(m, a0, a1, y, doc)
BN = BAI_NGUA; CUA_N = (-1.4, 1.8)                                                  # cua bai ngua phia tay (nhin ra duong)
m = M(at)
rao(m, BN[0], BN[1], BN[2], False); rao(m, BN[0], BN[1], BN[3], False); rao(m, BN[2], BN[3], BN[1], True)
rao(m, BN[2], CUA_N[0], BN[0], True); rao(m, CUA_N[1], BN[3], BN[0], True)
MH['rao'] = m
# ---------------- buoc 4: cay goc (anh dao cung map 6, rung theo gio) ----------------
m = M(at); im = anh(NG + 'hau_uyen/ai/cay_hoa_D.png'); dai(m, im, 0, im.height, 0, 0, 86); MH['anh_dao'] = m
rung(m, la=1., y0=1.2, y1=max(v[1] for v in m.v))
# ---------------- buoc 5 (user chon kieu A 13/12: chuong ngua mai ngoi + gieng + den da; chuong A) ----------------
VAT = dict(den_da=(0, .8), gieng=(1, 1.0), mang=(2, 1.0), rom_tron=(3, 1.0), thung_go=(4, 1.0), bao_tai=(5, .9), thung_ruou=(6, .85), cui=(7, .9),   # ty le so voi ngua/xe
           cot_buoc=(8, 1.1), rao_ngan=(9, 1.1), tung=(10, 1.1), xo_yen=(11, .75), xe_cut=(12, .85), yen_ngua=(13, .9), doi_thung=(14, .8), lieu_bat=(15, 1.3))
for k_, (i_, tl_) in VAT.items(): the(k_, f'lap_day/vat_{i_}.png', 80, tl_)
TL_CHUONG = float(os.environ.get('TLC', '.8')); the('chuong', 'lap_day/chuong_0.png', 88, TL_CHUONG)   # .9: mai che co ban ve (soat_canh)
# 13/12 user: 'lam ngua dong' -> PixelLab animate_image_pixminimax 16 khung/con (ai/ngua_dong/n{i}_{k}.png, k=0 la anh goc)
# day: khung 0..15 + 8 khung nghi (khung 0) = 24, cat chung 1 khung bao cho ca con (day khung = mat dat)
os.makedirs(OUT + 'dong', exist_ok=True); NGUA_KH = 24
for i in (0, 1, 4, 8):
    kh = [Image.open(VA + f'ngua_dong/n{i}_{k}.png').convert('RGBA') for k in range(16)]
    bb = [k_.getbbox() for k_ in kh]; bx = (min(b_[0] for b_ in bb), min(b_[1] for b_ in bb), max(b_[2] for b_ in bb), max(b_[3] for b_ in bb))
    kh = [k_.crop(bx) for k_ in kh] + [kh[0].crop(bx)] * (NGUA_KH - 16)
    d_ = Image.new('RGBA', (kh[0].width * NGUA_KH, kh[0].height))
    for k, k_ in enumerate(kh): d_.paste(k_, (k * k_.width, 0))
    d_.save(OUT + f'dong/ngua_{i}.png')
for k, m in MH.items(): m.save(OUT + f'{k}.obj')
at.im.save(OUT + 'bang_mau.png')
P = []
def add(k, x, z, y=0., q=0.): P.append((k, x, y, z, q))
add('tuong_thanh', 0, 0); add('cong', DUONG[0], ZB); add('cong', DUONG[0], ZS) if NM == 'A' else add('cong_mo', 0, 0)   # cong_mo: toa do cot da la toa do the gioi
add('tram', TRAM[0], TRAM[1]); add('quay_ve', QUAY[0], QUAY[1])
# buoc 3: bai xe + rom + bang phia tay duong; ngua trong bai rao phia dong; co 2 cot Nam mon
add('bang', -5.6, -13.4)                                                  # canh duong, truoc tram, khong de len xe
for k_, x_, z_ in (('xe_0', -16.0, -1.6), ('xe_1_l', -8.6, -1.0), ('xe_2', -15.6, 6.6), ('xe_1', -8.4, 7.2)): add(k_, x_, z_)
for k_, x_, z_ in (('rom_0', -21.0, -7.6), ('rom_5', -20.2, -1.6), ('rom_5', -20.0, 10.6), ('rom_0', -20.0, 6.6), ('rom_5', 19.3, -0.8)): add(k_, x_, z_)
for k_, x_, z_ in (('ngua_0', 10.4, -5.6), ('ngua_1_l', 16.6, -5.0), ('ngua_4_l', 11.8, 2.6), ('ngua_8', 16.0, 4.6)): add(k_, x_, z_)
add('rao', 0, 0)
for cx, cz, _ in CO: add('anh_dao', cx, cz)
# buoc 5: chuong ngua lam bo bac bai ngua; nam bai ngua: cot buoc + 2 ngua + mang, gieng; tay nam: bai hang (thung, bao, cui, lieu); den da + tung doc duong
add('chuong', 13.5, -8.4)
for z_ in (-6.0, 0.5, 13.0):
    for x_ in (-3.2, 3.2): add('den_da', x_, z_)
for x_ in (-3.6, 3.6): add('tung', x_, 7.0)                          # tung giua 2 den, khong dung linh Nam mon
for k_, x_, z_ in (('cot_buoc', 8.4, 12.8), ('ngua_8_l', 10.2, 13.4), ('mang', 13.4, 13.6), ('cot_buoc', 18.6, 12.8), ('ngua_0', 16.8, 13.4),
                   ('gieng', 7.6, 17.2), ('doi_thung', 9.4, 17.6), ('yen_ngua', 16.8, 17.4), ('xo_yen', 11.8, 16.0), ('rom_tron', 13.6, 18.6),
                   ('rao_ngan', -16.8, 12.6), ('rao_ngan', -13.6, 12.6), ('thung_go', -9.6, 14.0), ('bao_tai', -17.2, 15.8), ('thung_ruou', -14.6, 15.4),
                   ('bao_tai', -12.2, 16.4), ('cui', -15.8, 19.6), ('thung_go', -13.0, 20.2), ('xe_cut', -10.0, 18.6), ('lieu_bat', -6.4, 17.2),
                   ('thung_go', -20.4, -13.8), ('bao_tai', -20.4, -12.2), ('rom_tron', -12.4, 10.8)): add(k_, x_, z_)
Y_CO = HT + 1.5 - .25 - max(v[1] for v in MH['co'].v)                               # treo sat dinh cot (cot cao HT + 1.5)
for x_ in GB: add('co', x_ + (-.3 if x_ < 0 else .3), ZS + .45, Y_CO)
mesh = {k: RES + f'{k}.obj' for k in MH}
HV = dict(tuong_thanh=[(2 * NUA, ZS - ZB + 2 * NUA, xw_, (ZB + ZS) / 2) for xw_ in (XT, XE)]
                    + [(GB[0] - .3 - XT, 2 * NUA, (XT + GB[0] - .3) / 2, zw_) for zw_ in (ZB, ZS)] + [(XE - GB[1] - .3, 2 * NUA, (GB[1] + .3 + XE) / 2, zw_) for zw_ in (ZB, ZS)])
HV.update({f'xe_{i}{l}': [(4.2, 1.6, 0, -.5)] for i in range(3) for l in ('', '_l')}); HV['bang'] = [(3.4, .8, 0, -.2)]
HV.update({k_: [(2.2, 1.2, 0, -.3)] for k_ in ('rom_0', 'rom_5')}); HV.update({f'ngua_{i}{l}': [(2.4, .9, 0, -.2)] for i in (0, 1, 4, 8) for l in ('', '_l')})
HV['rao'] = [(BN[1] - BN[0], .3, (BN[0] + BN[1]) / 2, z_) for z_ in (BN[2], BN[3])] + [(.3, BN[3] - BN[2], BN[1], (BN[2] + BN[3]) / 2),
            (.3, CUA_N[0] - BN[2], BN[0], (BN[2] + CUA_N[0]) / 2), (.3, BN[3] - CUA_N[1], BN[0], (CUA_N[1] + BN[3]) / 2)]
HV['anh_dao'] = [(1.1, .9, 0, -.1)]
HV.update({k_: [(64 * tl_ * U * .75, .8, 0, -.2)] for k_, (i_, tl_) in VAT.items()}); HV['den_da'] = [(.7, .7, 0, -.2)]; HV['tung'] = [(.9, .9, 0, -.2)]
HV['chuong'] = [(320 * U * TL_CHUONG * .95, 2.4, 0, -1.2)]
HV['tram'] = [((x1 - x0) * U * TL_TRAM, D_TRAM * TL_TRAM, 0, -D_TRAM * TL_TRAM / 2)]; HV['quay_ve'] = [(3.6, 1.6, 0, -.4)]
n = viet_canh(G, 'DichTram', RES + 'nen.png', W0, D0, spawn=(DUONG[0], -20.0), gioi_min=(-22.0, -22.0), gioi_max=(22.0, 21.0),
              quai=False, cam_z=-20.0 + 30.2, vat=P, mesh=mesh, vat_lieu={'mat_dt': (RES + 'bang_mau.png', list(MH))}, hop_va_cham=HV, den=(), out=OUT + 'dich_tram.tscn')

# ---------------- nui xa, troi, co ngoai thanh, tia nang: y het map 6 ----------------
for t_ in ('nui_xa', 'nui_gan'): shutil.copy(HU + t_ + '.png', OUT + t_ + '.png')
shutil.copy(G + '/canh/trung_chau/pho_tay/co_ngoai.png', OUT + 'co_ngoai.png')
c = open(OUT + 'dich_tram.tscn', encoding='utf8').read(); NL = chr(10); ZN = -D0 / 2 + 1
c = c.replace('[sub_resource', NL.join(f'[ext_resource type="Texture2D" path="{RES}{t_}.png" id="t_{t_}"]' for t_ in ('nui_xa', 'nui_gan', 'co_ngoai')) + NL + NL + '[sub_resource', 1)
c = c.replace('[sub_resource', '[ext_resource type="Shader" path="res://canh/khong_khi/tia_nang.gdshader" id="sh_tia"]' + NL + NL + '[sub_resource', 1)
SR, N_ = [], []
for t_, ly in (('nui_xa', 3), ('nui_gan', 4)):
    SR.append(f'[sub_resource type="StandardMaterial3D" id="m_{t_}"]{NL}transparency = 1{NL}shading_mode = 0{NL}albedo_texture = ExtResource("t_{t_}"){NL}texture_filter = 0{NL}uv1_scale = Vector3({ly}, 1, 1)')
def tam(ten, sr, x, y, z, w, h):
    N_.append(f'[node name="{ten}" type="MeshInstance3D" parent="."]{NL}position = Vector3({x:.3f}, {y:.3f}, {z:.3f}){NL}cast_shadow = 0{NL}mesh = SubResource("{ten}_q")')
    SR.append(f'[sub_resource type="QuadMesh" id="{ten}_q"]{NL}material = SubResource("{sr}"){NL}size = Vector2({w:.3f}, {h:.3f})')
tam('NuiXa', 'm_nui_xa', 0, 3.7, ZN - 7.6, 768 * 7.4 / 128 * 3, 7.4)
tam('NuiGan', 'm_nui_gan', 0, 2.7, ZN - 5.7, 768 * 5.4 / 128 * 4, 5.4)
SR.append(f'[sub_resource type="StandardMaterial3D" id="m_co_ngoai"]{NL}albedo_texture = ExtResource("t_co_ngoai"){NL}texture_filter = 0{NL}roughness = 1.0{NL}uv1_scale = Vector3(50, 50, 1)')
SR.append(f'[sub_resource type="PlaneMesh" id="q_co_ngoai"]{NL}material = SubResource("m_co_ngoai"){NL}size = Vector2(200, 122)')
SR.append(f'[sub_resource type="StandardMaterial3D" id="m_troi"]{NL}shading_mode = 0{NL}albedo_color = Color(0.85, 0.9, 0.91, 1)')
SR.append(f'[sub_resource type="QuadMesh" id="q_troi"]{NL}material = SubResource("m_troi"){NL}size = Vector2(220, 30)')
N_.append(f'[node name="TroiBac" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, 13, {ZN - 10.5}){NL}cast_shadow = 0{NL}mesh = SubResource("q_troi")')
N_.append(f'[node name="CoNgoai" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, -0.06, {ZN + 57}){NL}cast_shadow = 0{NL}mesh = SubResource("q_co_ngoai")')
SR.append(f'[sub_resource type="ShaderMaterial" id="m_tia"]{NL}shader = ExtResource("sh_tia"){NL}shader_parameter/manh = 0.26')
SR.append(f'[sub_resource type="QuadMesh" id="q_tia"]{NL}material = SubResource("m_tia"){NL}size = Vector2(3.2, 16)')
for i, (x, z, q) in enumerate(((-18.5, -9.5, -26), (-6.0, -16.0, -24), (16.5, -10.5, -27), (20.0, 4.0, -25), (-19.5, 9.5, -24), (-5.0, 18.0, -26))):
    N_.append(f'[node name="TiaNang{i}" type="MeshInstance3D" parent="."]{NL}position = Vector3({x}, 5.2, {z}){NL}rotation_degrees = Vector3(0, 0, {q}){NL}cast_shadow = 0{NL}mesh = SubResource("q_tia")')
# buoc 4: nguoi (canh/nguoi_cho.gd, cung bo nguoi map 6) - script viet TRUOC 'duong', khong thi Godot bo qua
ER = ['[ext_resource type="Script" path="res://canh/nguoi_cho.gd" id="s_nguoi"]']
def v3(ds): return 'PackedVector3Array(' + ', '.join(f'{x:g}, 0, {z:g}' for x, z in ds) + ')'
# 13/12 user: 'nguoi chi di qua di lai' -> moi nguoi co VIEC: (x, z, giay dung, nhin) - 0 giay = diem di qua
# nhin: len/xuong/trai/phai/rieng; nguoi_cho.gd: dung dung huong viec, thinh thoang liec quanh roi quay lai
NGUOI = [  # ten nut, anh, cac diem, thuoc tinh them
    ('LinhBac', 'linh_tuan', [(-3.6, -20.4, 14, 'xuong'), (3.6, -20.4, 14, 'xuong')], 'toc = 0.9'),          # 2 ben Bac mon, doi ben
    ('LinhNam', 'linh_tuan', [(3.8, 19.6, 14, 'xuong'), (-3.8, 19.6, 14, 'xuong')], 'toc = 0.9'),
    ('BanVe', 'ban_nu', [(4.0, -16.0, 12, 'rieng'), (6.0, -15.8, 4, 'len'), (4.0, -16.0, 8, 'xuong')], 'toc = 0.8'),   # moi khach, sap ve tren quay
    ('LuKhach', 'thu_sinh', [(1.2, -21.0, 0, ''), (1.2, -12.8, 0, ''), (-6.6, -11.4, 5, 'len'),                        # vao tu Bac mon, xem bang
                             (1.4, -12.6, 0, ''), (4.6, -14.2, 6, 'len'),                                             # mua ve (doi mat co ban ve)
                             (5.0, -10.0, 0, ''), (-3.8, -7.6, 9, 'trai'), (1.2, -12.8, 0, '')], 'toc = 1.1'),        # dung ngam xe cho xe roi quay ra
    ('XemBang', 'tieu_thu', [(-5.0, -11.6, 7, 'len'), (-8.2, -12.2, 0, ''), (-9.4, -15.2, 6, 'len'),                 # doc bang, ngam tram
                             (-3.0, -16.6, 6, 'len'), (-3.0, -12.4, 0, '')], 'toc = 0.9'),                              # vong quanh bang, khong xuyen                                                   # ngong Bac mon (khong chen quay ve)
    ('BaGia', 'ba_gia', [(-5.8, 3.2, 10, 'xuong'), (-12.6, 3.4, 8, 'xuong'), (-5.4, 4.4, 0, ''), (-5.0, 10.0, 6, 'phai')], 'toc = 0.6'), # cho xe, ngo duong
    ('PhuGanh', 'phu_ganh', [(-12.0, -14.4, 4, 'len'), (-11.8, 0.8, 0, ''), (-19.2, -0.2, 4, 'len'), (-11.8, 0.8, 0, ''),   # do hang o tram, lay rom
                             (-5.2, -0.6, 3, 'trai'), (-11.8, 0.8, 0, '')], 'toc = 1.3'),                                # chat len xe
    ('CoiNgua', 'ban_nam', [(9.3, 3.1, 7, 'phai'), (7.6, 0.2, 3, 'trai'), (13.4, -1.0, 0, ''), (12.7, -6.8, 6, 'len'),  # cham ngua, ngo cong, xem chuong
                            (14.3, -6.8, 6, 'len'), (18.8, -6.8, 0, ''), (19.0, -3.0, 4, 'xuong'), (17.2, -0.8, 0, ''),     # lay rom
                            (19.7, 4.8, 7, 'trai'), (14.5, 7.4, 0, ''), (8.2, 6.6, 0, '')], 'toc = 0.9'),                 # cho ngua an, vong nam                                       # vong phia nam, khong xuyen qua ngua
    ('TreCon', 'tre_con', [(5.4, 6.0, 6, 'phai'), (5.2, -4.0, 5, 'phai'), (5.6, -8.8, 4, 'phai'), (5.2, -4.0, 3, 'phai')], 'co = 0.8\ntoc = 1.9'),  # chay doc rao ngam ngua
]
def pf(ds): return 'PackedFloat32Array(' + ', '.join(f'{d[2]:g}' for d in ds) + ')'
def ps(ds): return 'PackedStringArray(' + ', '.join(f'"{d[3]}"' for d in ds) + ')'
for ten, a, cho, them in NGUOI:
    ta, tk = f'n_{a}', f'k_{a}'
    if f'id="{ta}"' not in NL.join(ER):
        ER.append(f'[ext_resource type="Texture2D" path="res://canh/nguoi/{a}.png" id="{ta}"]'); ER.append(f'[ext_resource type="Texture2D" path="res://canh/nguoi/{a}_khoi.png" id="{tk}"]')
    vt = f'duong = {v3([d[:2] for d in cho])}{NL}dung_tai = {pf(cho)}{NL}nhin_tai = {ps(cho)}{NL}'
    N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_nguoi"){NL}{vt}anh = ExtResource("{ta}"){NL}khoi = ExtResource("{tk}"){NL}{them}')
# ngua dong: thay tam anh tinh (Hinh) trong than va cham ngua_* bang Node3D hinh_dong.gd (giu va cham)
import re as _re
ER.append('[ext_resource type="Script" path="res://canh/hinh_dong.gd" id="s_dong"]')
for i in (0, 1, 4, 8): ER.append(f'[ext_resource type="Texture2D" path="{RES}dong/ngua_{i}.png" id="t_ngua{i}"]')
def _ngua(mo):
    n_, i_, l_ = mo.group(1), mo.group(2), mo.group(3)
    return (f'[node name="NguaDong" type="Node3D" parent="VatThe/{n_}"]{NL}script = ExtResource("s_dong"){NL}anh = ExtResource("t_ngua{i_}"){NL}'
            f'so_khung = {NGUA_KH}{NL}fps = 6.0{NL}goc = 86.0{NL}bong = true' + (f'{NL}lat = true' if l_ else ''))
c, n_ngua = _re.subn(r'\[node name="Hinh" type="MeshInstance3D" parent="VatThe/(ngua_(\d)(_l)?_\d+)"\]\nmaterial_override = [^\n]*\nmesh = [^\n]*', _ngua, c)
assert n_ngua == 6, n_ngua
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1)
nd = c.index('[node '); c = c[:nd] + (NL + NL).join(SR) + NL + NL + c[nd:]
c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
c = c.replace('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 52.0').replace('directional_shadow_max_distance = 70.0', 'directional_shadow_max_distance = 100.0')
c = c.replace('rotation_degrees = Vector3(-48, -35, 0)', 'rotation_degrees = Vector3(-36, -35, 0)')
c = c.replace('glow_intensity = 0.3', 'glow_intensity = 0.18').replace('dof_blur_amount = 0.06', 'dof_blur_amount = 0.035')
open(OUT + 'dich_tram.tscn', 'w', encoding='utf8', newline='\n').write(c)

# ---------------- so do bo cuc de duyet ----------------
so = nen.resize((NW // 2, ND // 2)); d = ImageDraw.Draw(so)
def nhan(x, z, s):
    X, Z = px(x, z); d.text((X // 2 - 3 * len(s), Z // 2 - 6), s, fill=(255, 255, 255), stroke_width=2, stroke_fill=(0, 0, 0))
def khung(x0, z0, x1, z1, mau=(200, 60, 40)):
    d.rectangle([px(x0, z0)[0] // 2, px(x0, z0)[1] // 2, px(x1, z1)[0] // 2, px(x1, z1)[1] // 2], outline=mau, width=2)
for (x0, z0, x1, z1) in ((XT - .6, ZB - .6, XT + .6, ZS + .6), (XE - .6, ZB - .6, XE + .6, ZS + .6), (XT, ZB - .6, XE, ZB + .6), (XT, ZS - .6, XE, ZS + .6)): khung(x0, z0, x1, z1)
khung(TRAM[0] - 6, TRAM[1] - 3.6, TRAM[0] + 6, TRAM[1] + .2, (240, 210, 80)); nhan(TRAM[0], TRAM[1] - 1.8, 'Tram mai xanh')
khung(QUAY[0] - 3.2, QUAY[1] - 2.6, QUAY[0] + 3.2, QUAY[1] + .2, (240, 210, 80)); nhan(QUAY[0], QUAY[1] - 1.2, 'Quay ve')
khung(*[BAI_XE[i] for i in (0, 2, 1, 3)], (240, 210, 80)); nhan((BAI_XE[0] + BAI_XE[1]) / 2, 2.0, 'Bai xe + rom'); nhan(-11.0, -6.0, 'Bang ban do duong')
khung(*[BAI_NGUA[i] for i in (0, 2, 1, 3)], (240, 210, 80)); nhan((BAI_NGUA[0] + BAI_NGUA[1]) / 2, 0, 'Bai ngua (rao go)')
nhan(DUONG[0], -21.6, '^ Quang truong'); nhan(DUONG[0], 22.6, 'Nam mon -> Hoang Mieu')
for cx, cz, _ in CO: nhan(cx, cz, 'Cay')
so.save(VT + 'so_do_buoc1.png')
print('buoc 1 xong', nen.size)
import noi_ban_do; noi_ban_do.them('dich_tram', OUT + 'dich_tram.tscn')   # cong chuyen canh (13/12)
