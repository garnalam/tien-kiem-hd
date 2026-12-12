"""Ban do 6 - Cho Dong (Trung Chau), theo phuong an 6D (user chon 12/12).
   python tools/cho_dong.py <thu-muc-project>
   Tay: pho tu Quang truong vao.  Bac: 2 nha lon (mai vang, mai xanh) + loi len Thien Co Cac (goc tay bac).
   Giua: san cho dat vang, gieng giua, sap xep quanh; duong da cong vong quanh cho ra Dong mon.
   Dong: tuong thanh + Dong mon (ra Doi Vong Nguyet, Binh An tran).  Goc: co + hoa anh dao.
   Buoc 1: bo cuc + mat dat (cung bo o Wang da / co xanh / duong toi / dat cat nhu map 5)."""
import os, sys, shutil
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
from ban_do import *

G = sys.argv[1]; NG = G + '/gen_ai/ban_do/trung_chau/'; VT = NG + 'cho_dong/'
OUT = G + '/canh/trung_chau/cho_dong/'; os.makedirs(OUT, exist_ok=True); os.makedirs(VT, exist_ok=True)
RES = 'res://canh/trung_chau/cho_dong/'
HU = G + '/canh/trung_chau/hau_uyen/'
rng = np.random.default_rng(66)

TW, TH = 36, 36; W0, D0 = TW * T * U, TH * T * U            # 48 x 48 don vi
NW, ND = TW * T, TH * T
px = lambda x, z: (round((x + W0 / 2) / U), round((z + D0 / 2) / U))
cot = lambda x: round((x + W0 / 2) / (T * U)); hang = lambda z: round((z + D0 / 2) / (T * U))

# ---------------- bo cuc (don vi) - doc theo anh 6D ----------------
XT, XE, ZB, ZS = -22.8, 22.8, -22.9, 24.4    # tuong bao 4 phia (cung so do map 5)
PHO = (-0.4, 4.0)                            # pho dong-tay (cung cao do voi pho map 5 / Quang truong)
LOI_BAC = (-16.0, -12.4)                     # loi doc len Thien Co Cac (x0, x1), goc tay bac nhu 6D
CHO = (2.0, 3.0, 9.0)                          # san cho tron dat vang (tam x, tam z, ban kinh)
NK = os.environ.get('NK', 'D')                 # nha: A tam anh x1.2 (cu), B tam anh 1:1, D khoi that 1:1
NHA_V = (-4.5, -19.0); NHA_X = (10.5, -19.0)  # 12/12 user: dich phai 1.5; 2 nha lon phia bac (mai vang, mai xanh): tam x, mat truoc z
CO = [(-19.0, 18.6, 1.4), (-6.0, 19.0, 1.4), (19.0, 18.6, 1.4), (-18.6, -9.0, 1.4), (17.6, -9.6, 1.4)]   # bai co tron goc (hoa anh dao)
# 12/12 bo cuc cho (BC): K cho kinh thanh (user duyet so_do_cho_kinh_thanh.png: lat da ca cho, 4 khu hang nen dat o ban co)
#   | A mot day doc pho | B hai day doi mat | C quanh gieng | D chia hang (cac ban thu truoc)
BC = os.environ.get('BC', 'K')
KHU = [(-12.6, 1.0, -12.0, -2.4), (5.0, 14.6, -12.0, -2.4), (-12.6, 1.0, 5.6, 11.4), (5.0, 14.6, 5.6, 11.4)]   # 4 khu hang: vai lua, su tra, thuoc kho, an uong (+ tuu lau)
if BC == 'K': CO = [(-19.0, 18.6, 1.4), (19.0, 18.6, 1.4), (-10.2, -15.4, 1.2), (19.4, -14.6, 1.4)]

# ---------------- mat dat: 0 da lat, 1 co xanh, 2 duong da toi, 3 dat cat ----------------
V = np.zeros((TH + 1, TW + 1), int)
def vung(x0, x1, z0, z1, k): V[hang(z0):hang(z1) + 1, cot(x0):cot(x1) + 1] = k
def tron(cx, cz, r, k):
    for i in range(TH + 1):
        for j in range(TW + 1):
            x, z = j * T * U - W0 / 2, i * T * U - D0 / 2
            if (x - cx) ** 2 + (z - cz) ** 2 <= r * r: V[i, j] = k
def duong(pts, w, k):                                                       # dai duong theo duong gap khuc, be rong w
    for i in range(TH + 1):
        for j in range(TW + 1):
            x, z = j * T * U - W0 / 2, i * T * U - D0 / 2
            for (ax, az), (bx, bz) in zip(pts, pts[1:]):
                dx, dz = bx - ax, bz - az; t = max(0, min(1, ((x - ax) * dx + (z - az) * dz) / (dx * dx + dz * dz)))
                if (x - ax - t * dx) ** 2 + (z - az - t * dz) ** 2 <= (w / 2) ** 2: V[i, j] = k; break
# 6D: nen cho la DAT VANG; duong lat da cong vong quanh cho; co + anh dao co vien da
V[:, :] = 1                                                                 # ngoai thanh: co
vung(XT - 1.4, XE + 1.4, ZB - 1.4, ZS + 1.4, 0)                             # vanh da duoi chan tuong
if BC != 'K': vung(XT + 2.0, XE - 2.0, ZB + 2.0, ZS - 2.0, 3)               # trong thanh: dat vang (K: lat da het)
vung(-W0 / 2, XT, PHO[0] - 1.4, PHO[1] + 1.4, 0); vung(XE, W0 / 2, PHO[0] - 1.4, PHO[1] + 1.4, 0)   # le da ngoai 2 cong
vung((LOI_BAC[0] + LOI_BAC[1]) / 2 - 2.6, (LOI_BAC[0] + LOI_BAC[1]) / 2 + 2.6, -D0 / 2, ZB, 0)     # le da ngoai cong bac
CONG_DUONG = [(-W0 / 2, 1.8), (-14.2, 1.8), (-9.0, 9.0), (-1.0, 13.0), (8.0, 12.4), (15.0, 7.0), (18.0, 1.8), (W0 / 2, 1.8)]
if BC != 'K': duong(CONG_DUONG, 4.4, 0)
for x0, x1, z0, z1 in (KHU if BC == 'K' else []): vung(x0 + .3, x1 - .3, z0 + .3, z1 - .3, 3)   # K: 4 khu hang nen dat                                                   # duong da cong vong phia nam cho (Quang truong -> Dong mon)
duong([((LOI_BAC[0] + LOI_BAC[1]) / 2, -D0 / 2), ((LOI_BAC[0] + LOI_BAC[1]) / 2, -12.0), (-14.2, 1.8)], 4.0, 0)   # loi da len Thien Co Cac
vung(-14.0, 18.0, -18.4, -14.0, 0)                                          # san da truoc 2 nha lon phia bac
for cx, cz, r in CO: tron(cx, cz, r + 2.0, 0)                               # vien da quanh bai co
for cx, cz, r in CO: tron(cx, cz, r, 1)                                     # bai co + anh dao
nen = ghep_nen(V, {1: bo_o(NG + 'o_nen/co_xanh'), 2: bo_o(NG + 'o_nen/duong'), 3: bo_o(NG + 'o_nen/co')}, rng)
# 12/12: la rung nam tren dat + duong (PixelLab ai/la/la_0..24, thu nho LA px), it quanh anh dao, lac dac khap san
nen = nen.convert('RGBA'); r2 = np.random.default_rng(612); LA = int(os.environ.get('LA', '14'))
KH = []
for i in range(25):
    q = Image.open(VT + f'ai/la/la_{i}.png').convert('RGBA'); q = q.crop(q.getbbox()); KH.append(q.resize((LA, round(LA * q.height / q.width)), Image.BOX))
def roi(x, z, kh):
    k_ = kh.rotate(float(r2.uniform(0, 360)), resample=Image.NEAREST, expand=True)
    a_ = np.array(k_); a_[..., 3] = np.where(a_[..., 3] > 110, 255, 0); k_ = Image.fromarray(a_)
    X, Z = px(x, z); nen.alpha_composite(k_, (X - k_.width // 2, Z - k_.height // 2))
for cx, cz, _ in CO:                                                               # quanh goc anh dao
    for _ in range(4):
        g_ = r2.uniform(0, 2 * np.pi); d_ = r2.uniform(.8, 3.0); roi(cx + d_ * np.cos(g_), cz + d_ * np.sin(g_), KH[int(r2.integers(25))])
for _ in range(30):                                                                # lac dac tren duong, cat
    roi(r2.uniform(XT + 2, XE - 2), r2.uniform(ZB + 6, ZS - 3), KH[int(r2.integers(25))])
nen.save(VT + 'nen_buoc1.png'); nen.save(OUT + 'nen.png')

# ---------------- buoc 2 (user chon 12/12: nha A, cay D): tuong 4 phia + 3 cong (y map 5), 2 nha lon, anh dao ----------------
QT = NG + 'quang_truong/'; VH = NG + 'hau_uyen/ai/'; VA = VT + 'ai/'; VP = NG + 'pho_tay/ai/'
def anh(p): im = Image.open(p).convert('RGBA'); return im.crop(im.getbbox())
def quad_anh(m, im, bl, br, tr, tl, n):
    ax, ay = m.at.patch(im); m.quad(bl, br, tr, tl, (ax + .02, ay + .02, ax + im.width - .02, ay + im.height - .02), n)
def lat(im, h):
    o = Image.new('RGBA', (im.width, h))
    for y_ in range(0, h, im.height): o.paste(im, (0, y_))
    return o
at = Atlas(4096); MH = {}
GACH = Image.open(QT + 'tuong_nen_a.png').convert('RGBA').crop((0, 20, 360, 40))   # gach xam (cung map 5)
HT = 2.6; NUA = .6
N5 = Image.open(G + '/canh/trung_chau/pho_tay/nen.png').convert('RGBA'); X5, Z5 = px(2.6, 6.4)
LOI = N5.crop((X5 + 40, Z5 + 40, X5 + 40 + round(2 * NUA / U), Z5 + 40 + 288)); LOI = lat(LOI, 360); LOI_N = LOI.rotate(90, expand=True)   # mat thanh: cung da lat map 5
BR = lat(GACH, 400); DINH = GACH.crop((0, 0, round(.6 / U), round(.45 / U)))
def mat_gach(w, h): return BR.crop((0, BR.height - max(1, round(h * .839 / U)), max(1, round(w / U)), BR.height))
def khoi(m, x0, x1, z0, z1, y0, y1, tren):
    h = y1 - y0
    quad_anh(m, mat_gach(x1 - x0, h), (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1), (0, 0, 1))
    quad_anh(m, mat_gach(x1 - x0, h), (x1, y0, z0), (x0, y0, z0), (x0, y1, z0), (x1, y1, z0), (0, 0, -1))
    quad_anh(m, mat_gach(z1 - z0, h), (x1, y0, z1), (x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (1, 0, 0))
    quad_anh(m, mat_gach(z1 - z0, h), (x0, y0, z0), (x0, y0, z1), (x0, y1, z1), (x0, y1, z0), (-1, 0, 0))
    quad_anh(m, tren, (x0, y1, z1), (x1, y1, z1), (x1, y1, z0), (x0, y1, z0), (0, 1, 0))
def tuong(m, a0, a1, c, doc, ngoai):                                              # y het map 5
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
GT = (PHO[0] - 1.0, PHO[1] + 1.0); XL = (LOI_BAC[0] + LOI_BAC[1]) / 2; GB = (XL - 2.6, XL + 2.6)   # khoang cong tay/dong, cong bac
m = M(at)
for xw_, ng_ in ((XT, -1), (XE, 1)): tuong(m, ZB - NUA, GT[0] - .3, xw_, True, ng_); tuong(m, GT[1] + .3, ZS + NUA, xw_, True, ng_)
tuong(m, XT + NUA, GB[0] - .3, ZB, False, -1); tuong(m, GB[1] + .3, XE - NUA, ZB, False, -1); tuong(m, XT + NUA, XE - NUA, ZS, False, 1)
CD(m, XT, GT[0] - .3, GT[1] + .3); CD(m, XE, GT[0] - .3, GT[1] + .3)                    # cong tay (Quang truong), Dong mon
MH['tuong_thanh'] = m
m = M(at); CD(m, 0, GB[0] - XL - .3, GB[1] - XL + .3)                                   # cong bac (Thien Co Cac): dung theo z roi xoay -90 trong luoi
m.v = [np.array((-q_[2], q_[1], q_[0])) for q_ in m.v]; m.n = [(-n_[2], n_[1], n_[0]) for n_ in m.n]; MH['cong_bac'] = m
for k, f_ in (('nha_vang', VA + 'nha_vang_A.png'), ('nha_xanh', VA + 'nha_xanh_A.png')):
    q = anh(f_); m = M(at)
    if NK == 'D':                                # user 12/12: nha la tam anh phang, vo hat -> khoi that, giu 1:1
        nha_khoi_mai(m, q.crop((25, 92, 216, 160)), q.crop((36, 92, 76, 160)), q.crop((0, 0, q.width, 92)), q.crop((50, 42, 190, 82)), q.crop((36, 100, 76, 130)), D=3.8)
    else:
        y, z = dai(m, q, q.height - 64, q.height, 0, 0, 90); dai(m, q, 0, q.height - 64, y, z, 70)
        if NK == 'A': m.v = [np.asarray(q_) * 1.2 for q_ in m.v]
    MH[k] = m
m = M(at); im = anh(VH + 'cay_hoa_D.png'); dai(m, im, 0, im.height, 0, 0, 86); MH['anh_dao'] = m
# buoc 3 (user chon 12/12: gieng 1, day den A, ca 4 sap): do cho + gio/thung kho
for k, f_, goc in (('gieng', VA + 'gieng_0.png', 84), ('sap_do', VA + 'sap_0.png', 80), ('sap_lam', VA + 'sap_1.png', 80), ('sap_ngoc', VA + 'sap_2.png', 80),
                   ('sap_tim', VA + 'sap_3.png', 80), ('day_den', VA + 'day_den_0.png', 90),
                   ('gio_qua', NG + 'vat_moi/gio_qua.png', 70), ('gio_dua', NG + 'vat_moi/gio_dua.png', 72), ('thung_go', NG + 'vat_moi/thung_go.png', 84)):
    m = M(at); im = anh(f_)
    if k.startswith('sap_'):                                                        # sap: than go dung yen, bat tren (45% tren) tach rieng de phap phoi
        r_ = round(im.height * .45); y_, z_ = dai(m, im, r_, im.height, 0, 0, goc); dai(m, im, 0, r_, y_, z_, goc); m.bat = y_
    else: dai(m, im, 0, im.height, 0, 0, goc)
    MH[k] = m
MH['gieng'].v = [np.asarray(q_) * 1.4 for q_ in MH['gieng'].v]                    # gieng 64px nho hon sap 128px -> phong 1.4
WD = anh(VA + 'day_den_0.png').width * U
# 12/12: day den ben duong cong -> cot+day xoay theo duong, 5 long den rieng luon quay ve camera (khoi bep)
for k in ['day_den_day'] + [f'day_den_long{i}' for i in range(5)]:
    m = M(at); im = Image.open(VA + k + '.png').convert('RGBA')
    if k == 'day_den_day': dai(m, im, 0, im.height, 0, 0, 90)
    else:                                                                          # long den: chi tam bao quanh long (de day long dua, quai dung yen)
        b_ = im.getbbox(); dai(m, im, b_[1], b_[3], (im.height - b_[3]) * U / .839, 0, 90)
    MH[k] = m
TL = [(18.5, ), (36, ), (54, ), (72, ), (89, )]; TL = [(c[0] + .5 - 54.5) * U for c in TL]   # tam ngang tung long so voi tam anh 109px
DAY_N = ((-7.29, 13.18, -29.9), (2.03, 15.74, 0.), (11.34, 13.41, 29.2))           # 3 day bam mep ngoai duong cong (user chon D 12/12)
if BC == 'K': DAY_N = ((3.0, -2.6, 0.), (3.0, 5.4, 0.))                         # K: 2 day ngang loi doc (user: map 6 nhieu den qua -> it day)
for k in ('day_den_cot0', 'day_den_cot1'):                                         # cot tach rieng, luon quay ve camera nhu day giua
    m = M(at); im = Image.open(VA + k + '.png').convert('RGBA'); dai(m, im, 0, im.height, 0, 0, 90); MH[k] = m
for j, (_, _, q_) in enumerate(DAY_N):                                             # soi day xoay theo duong, keo dai 1/cos de nhin chinh dien bang day giua
    m = M(at); im = Image.open(VA + 'day_den_soi.png').convert('RGBA'); dai(m, im, 0, im.height, 0, 0, 90)
    k_ = 1 / np.cos(np.radians(q_)); m.v = [np.asarray(v_) * (k_, 1, 1) for v_ in m.v]; MH[f'day_den_soi{j}'] = m
TC = [(5.5 + .5 - 54.5) * U, (103.5 + .5 - 54.5) * U]                             # tam 2 cot                                          # be ngang day den (2 cot o 2 dau)
# 12/12 user: lap cho trong bang hoa la (PixelLab ai/hoa: chau_0..15, bui_0..15, kom_0..24)
VHO = VA + 'hoa/'; HOA = []
for ten, n, tl, goc in (('chau', 16, .62, 84), ('bui', 16, .72, 80), ('kom', 25, .75, 76)):
    for i in range(n):
        m = M(at); im = anh(VHO + f'{ten}_{i}.png'); dai(m, im, 0, im.height, 0, 0, goc)
        m.v = [np.asarray(v_) * tl for v_ in m.v]; MH[f'{ten}_{i}'] = m
# 12/12 cho kinh thanh (K): do moi PixelLab ai/kinh_thanh (nen quan_B map 5): nha pho 2 tang + tuu lau = khoi that 1:1; con lai la tam anh
VK = VA + 'kinh_thanh/'
NHA_K = {'nha_pho_0': (60, 32, 137), 'nha_pho_1': (62, 33, 135), 'nha_pho_2': (60, 32, 136), 'nha_pho_3': (52, 33, 135), 'tuu_lau_0': (62, 32, 148)}   # (hang het mai, x tuong trai, x tuong phai)
DK = 3.0                                                                          # chieu sau nha pho
if BC == 'K':
    for k, (ym, x0, x1) in NHA_K.items():
        q = Image.open(VK + k + '.png').convert('RGBA'); b_ = q.getbbox(); yb = b_[3]
        mb = q.crop((0, 0, q.width, ym)).getbbox(); mai = q.crop((mb[0], mb[1], mb[2], ym))
        m = M(at); nha_khoi_mai(m, q.crop((x0, ym, x1, yb)), q.crop((x0, ym + 4, x0 + 24, yb)), mai,
                                q.crop((x0 + 20, mb[1] + 8, x1 - 20, ym - 4)), q.crop((x0 + 4, ym + 2, x0 + 28, ym + 26)), D=DK)
        MH[k] = m
    q = Image.open(VK + 'tuu_lau_0.png').convert('RGBA'); m = M(at); im = q.crop((6, 66, 31, q.getbbox()[3])); im = im.crop(im.getbbox())
    dai(m, im, 0, im.height, 0, 0, 90); MH['co_ruou'] = m                         # co ruou tach rieng (tung bay)
    for k, f_, goc, n in (('dinh_qc', 'dinh_qc_0', 80, 1), ('du_tron', 'du_tron', 82, 9), ('bien_go', 'bien_go', 88, 16), ('bep_an', 'bep_an', 78, 4),
                          ('gia_lua', 'gia_lua', 80, 4), ('ke_su', 'ke_su', 78, 4)):
        for i in range(n):
            m = M(at); im = anh(VK + (f_ if n == 1 else f'{f_}_{i}') + '.png'); dai(m, im, 0, im.height, 0, 0, goc)
            MH[k if n == 1 else f'{k}_{i}'] = m
    for i in (0, 1):
        m = M(at); im = anh(VP + f'sap_thuoc_{i}.png'); dai(m, im, 0, im.height, 0, 0, 80); MH[f'sthuoc_{i}'] = m
    m = M(at); im = anh(NG + 'vat_moi/ban_tra.png'); dai(m, im, 0, im.height, 0, 0, 72); MH['ban_tra'] = m
    m = M(at); im = anh(NG + 'vat_moi/xe_hang.png'); dai(m, im, 0, im.height, 0, 0, 80); MH['xe_hang'] = m
# 12/12 user: 'cai gi cung do do' -> cay, hoa, bat sap, long den lay theo gio (mau dinh cho shader vat_the)
H_ = lambda m: max(v[1] for v in m.v)
rung(MH['anh_dao'], la=1., y0=1.2, y1=H_(MH['anh_dao']))
for k in MH:
    h = H_(MH[k])
    if k.startswith(('bui_', 'kom_')): rung(MH[k], la=.8, y0=0., y1=h)
    elif k.startswith('chau_'): rung(MH[k], la=.8, y0=h * .4, y1=h)
    elif k.startswith('sap_'): rung(MH[k], vai=.3, y0=MH[k].bat, y1=h)
    elif k.startswith('day_den_long'):
        y_lo = min(v[1] for v in MH[k].v); MH[k].c = [(0., .6 * (1 - min(1., max(0., (v[1] - y_lo) / (h - y_lo))))) for v in MH[k].v]   # quai treo dung yen, day long dua
    elif k.startswith('day_den_soi') or k == 'day_den_day': rung(MH[k], vai=.12, y0=0., y1=h)
    elif k == 'co_ruou': rung(MH[k], vai=.5, y0=h * .55, y1=h)                    # co ruou bay (phan vai tren cot)
    elif k.startswith('du_tron_'): rung(MH[k], vai=.12, y0=h * .55, y1=h)         # tan du rung nhe
    elif k.startswith('gia_lua_'): rung(MH[k], vai=.3, y0=h * .35, y1=h)          # vai lua treo phap phoi
    elif k.startswith('bien_go_'): rung(MH[k], vai=.15, y0=h * .3, y1=h * .8)     # bien treo du dua
for k, m in MH.items(): m.save(OUT + f'{k}.obj')
at.im.save(OUT + 'bang_mau.png')
P = []
def add(k, x, z, y=0., q=0.): P.append((k, x, y, z, q))
add('tuong_thanh', 0, 0); add('cong_bac', XL, ZB)
add('nha_vang', NHA_V[0], -17.4); add('nha_xanh', NHA_X[0], -17.4)
for cx, cz, r in CO: add('anh_dao', cx + rng.uniform(-.3, .3), cz + rng.uniform(-.3, .3))
LOI_CHO = 3.0
if BC == 'K':                                                                     # sap co san xep vao 4 khu (do moi: du, bien, tuu lau... them sau)
    for k_, x_, z_ in (('sap_lam', -9.6, -5.0), ('sap_tim', -5.2, -5.0),                                # khu vai lua
                       ('sap_ngoc', 8.4, -5.0), ('sap_tim', 12.4, -9.4)):                              # khu su tra
        add(k_, x_, z_)
    add('gieng', -20.0, -13.6); add('dinh_qc', -19.6, -18.8)                     # goc tay bac: gieng + dinh quan cho co trong
    add('nha_pho_0', -18.6, -6.0, q=25.); add('nha_pho_2', -18.6, 13.0, q=25.)   # mep tay: nha pho 2 tang quay vao cho
    add('nha_pho_3', 19.0, -6.0, q=-25.); add('tuu_lau_0', 19.0, 13.0, q=-25.)   # mep dong: nha pho + tuu lau
    add('co_ruou', 16.2, 13.6); add('nha_pho_1', 18.4, -17.2)                     # co ruou truoc tuu lau; goc dong bac them 1 nha pho
    for k_, x_, z_ in (('gia_lua_0', -7.2, -15.4), ('gia_lua_3', -1.8, -15.4), ('ke_su_0', 7.8, -15.4), ('ke_su_3', 13.2, -15.4),   # hang bay truoc 2 cua hieu
                       ('gia_lua_1', -1.0, -5.2), ('gia_lua_2', -11.0, -9.6), ('du_tron_0', -7.6, -9.8), ('du_tron_6', -3.2, -9.8),   # khu vai lua
                       ('ke_su_1', 12.8, -5.2), ('ke_su_2', 6.6, -9.6), ('du_tron_4', 9.8, -9.8),                                     # khu su tra
                       ('sthuoc_0', -10.0, 8.2), ('sthuoc_1', -5.8, 8.2), ('du_tron_3', -1.6, 7.6), ('du_tron_8', -1.8, 10.6),          # khu thuoc kho
                       ('bep_an_0', 6.4, 7.2), ('bep_an_2', 10.2, 7.2), ('bep_an_1', 13.0, 9.6), ('bep_an_3', 6.2, 10.6),             # khu an uong
                       ('ban_tra', 9.4, 10.4), ('du_tron_7', 12.8, 6.6),
                       ('bien_go_0', 0.4, -2.8), ('bien_go_8', 5.6, -2.8), ('bien_go_3', 0.4, 6.0), ('bien_go_13', 5.6, 6.0),       # bien go o goc 4 khu
                       ('du_tron_5', 10.2, 17.2), ('du_tron_1', -15.0, 17.0), ('du_tron_2', 16.4, -1.8),                             # quang truong nam (thay boi), hang rong
                       ('xe_hang', -9.0, 4.6), ('thung_go', -12.0, 10.8), ('gio_qua', -8.0, 11.0), ('gio_dua', 13.4, -10.2)):
        add(k_, x_, z_)
elif BC == 'A':
    for k_, x_ in zip(('sap_do', 'sap_lam', 'sap_ngoc', 'sap_tim', 'sap_ngoc', 'sap_do', 'sap_lam'), (-16.6, -12.0, -7.4, -2.8, 8.8, 13.4, 18.0)): add(k_, x_, -1.9)
    add('gieng', -6.0, -9.6)
    for k_, x_ in (('gio_dua', -14.0), ('thung_go', -9.6), ('gio_qua', -4.0), ('gio_dua', 9.6), ('thung_go', 14.8)): add(k_, x_, 6.4)   # mep nam pho: hang bay thap
elif BC == 'B':
    for k_, x_ in zip(('sap_do', 'sap_lam', 'sap_ngoc', 'sap_tim', 'sap_do'), (-15.0, -10.4, -5.8, 10.4, 15.0)): add(k_, x_, -1.9)
    for k_, x_ in zip(('sap_tim', 'sap_ngoc', 'sap_lam', 'sap_do', 'sap_ngoc'), (-12.6, -8.0, 5.8, 10.4, 15.0)): add(k_, x_, 7.6)
    add('gieng', -6.0, -9.6)
    for k_, x_, z_ in (('gio_dua', -2.6, 7.4), ('thung_go', 1.6, -2.2), ('gio_qua', -17.6, 7.2)): add(k_, x_, z_)
elif BC == 'C':
    add('gieng', 2.0, 3.0)
    for k_, x_, z_, q_ in (('sap_do', -2.6, -3.6, 0.), ('sap_lam', 2.0, -4.4, 0.), ('sap_ngoc', 6.6, -3.6, 0.),
                           ('sap_tim', -6.0, 1.0, 35.), ('sap_do', -6.4, 6.2, 35.), ('sap_lam', 10.0, 1.0, -35.), ('sap_ngoc', 10.4, 6.2, -35.)):
        add(k_, x_, z_, q=q_)
    for k_, x_, z_ in (('gio_qua', -1.6, 1.6), ('gio_dua', 5.8, 1.4), ('thung_go', -2.4, 8.6), ('gio_qua', 6.6, 8.8)): add(k_, x_, z_)
else:
    for k_, x_, z_ in (('sap_lam', -16.0, -1.9), ('sap_lam', -11.4, -1.9), ('sap_tim', -2.6, -1.9), ('sap_ngoc', 1.8, -1.9), ('sap_do', 10.6, -1.9), ('sap_do', 15.2, -1.9),
                       ('sap_ngoc', -13.6, 9.0), ('sap_tim', -9.0, 9.0), ('sap_lam', 8.2, 9.0), ('sap_do', 12.8, 9.0)):
        add(k_, x_, z_)
    add('gieng', -6.0, -9.6)
    for k_, x_, z_ in (('gio_qua', 6.8, -1.4), ('gio_dua', 18.0, -1.2), ('thung_go', -6.4, -1.4), ('thung_go', -5.0, 9.4), ('gio_qua', 16.0, 9.2)): add(k_, x_, z_)
for x_, z_ in (((NHA_V[0] + NHA_X[0]) / 2, -13.0), ) if BC == 'K' else ((NHA_V[0], -13.0), ((NHA_V[0] + NHA_X[0]) / 2, -13.0), (NHA_X[0], -13.0)): add('day_den', x_, z_)   # day den truoc 2 nha (K: chi day giua, khong che mat tien)
for j, (x_, z_, q_) in enumerate(DAY_N):
    add(f'day_den_soi{j}', x_, z_, 0., q_); r_ = np.radians(q_); k_ = 1 / np.cos(r_)
    for t_, d_ in [(f'day_den_long{i}', d) for i, d in enumerate(TL)] + [('day_den_cot0', TC[0]), ('day_den_cot1', TC[1])]:
        add(t_, x_ + d_ * (k_ * np.cos(r_) - 1), z_ - d_ * k_ * np.sin(r_))   # cot + long khong xoay, dat dung cho tren soi day da xoay
r3 = np.random.default_rng(1212)
def o_dat(x, z, k=(1, 3)):                                                         # ca 4 goc o la co/cat (khong dat len da, duong)
    j, i = int((x + W0 / 2) // (T * U)), int((z + D0 / 2) // (T * U))
    return all(V[i + a, j + b] in k for a in (0, 1) for b in (0, 1))
def trong(x, z, d=1.6): return all((x - q[1]) ** 2 + (z - q[3]) ** 2 >= d * d for q in P)
CHAU = [(-20.6, -2.4), (-20.6, 6.0), (20.6, -2.4), (20.6, 6.0),                   # 2 ben cong tay / Dong mon (phia trong)
        (-17.6, -20.4), (-10.8, -20.4)]                                           # 2 ben cong bac
for i, (x_, z_) in enumerate(CHAU): add(f'chau_{(i * 3) % 16}', x_, z_)
BUI = [(-21.0, -15.6), (-21.0, 12.8), (21.0, -15.6), (21.0, 12.8), (-13.0, 21.8), (-1.0, 22.0), (12.0, 21.8), (-21.0, 22.0), (21.0, 22.0), (6.0, 22.2)]
BUI_RO = [1, 3, 5, 7, 8, 13, 9, 15, 2, 6]                                          # 12/12: chi bui co hoa ro (bui tron tron nhin nhu dong dat)
for i, (x_, z_) in enumerate(BUI):
    if not (BC == 'K' and abs(x_) > 20 and 8 < z_ < 18): add(f'bui_{BUI_RO[i]}', x_, z_)
for k_, x_, z_ in (('bui_4', -21.0, -20.6), ('bui_14', 21.0, -20.6)):              # 12/12: 2 goc bac them 1 bui (3 bui thi um tum - user)
    for r_ in np.arange(0, 4.01, .2):                                              # dich toi o dat/co gan nhat (khong dung tren da)
        ok = [(x_ + r_ * np.cos(g_), z_ + r_ * np.sin(g_)) for g_ in np.linspace(0, 2 * np.pi, 24, endpoint=False)]
        ok = [q_ for q_ in ok if XT + 1.2 < q_[0] < XE - 1.2 and q_[1] > ZB + 1.4 and o_dat(*q_) and trong(*q_, 1.6)]
        if ok: x_, z_ = ok[0]; break
    print('bui goc bac', k_, round(x_, 1), round(z_, 1)); add(k_, x_, z_)
GOC4 = [(XT + 1.4, -16.4, ZB + 1.6, -11.0), (16.0, XE - 1.4, ZB + 1.6, -11.0),    # 12/12 user: khom hoa sat han 4 goc (2 goc bac phai co), khong lot vao giua cho
        (XT + 1.4, -14.0, 14.0, ZS - 2.2), (14.0, XE - 1.4, 14.0, ZS - 2.2)]
n_ = 0
for g_ in range(4):
    x0, x1, z0, z1 = GOC4[g_]; dem = 0; thu = 0
    while dem < (3, 3, 6, 6)[g_] and thu < 4000:                                  # 2 goc bac 3 khom (user: um tum), 2 goc nam 6
        thu += 1; x_, z_ = r3.uniform(x0, x1), r3.uniform(z0, z1)
        if o_dat(x_, z_) and trong(x_, z_, 1.2): add(f'kom_{n_}', x_, z_); n_ += 1; dem += 1
    print('goc', g_, dem)
mesh = {k: RES + f'{k}.obj' for k in MH}
HV = dict(tuong_thanh=[(2 * NUA, GT[0] - .3 - ZB, xw_, (GT[0] - .3 + ZB) / 2) for xw_ in (XT, XE)] + [(2 * NUA, ZS - GT[1] - .3, xw_, (GT[1] + .3 + ZS) / 2) for xw_ in (XT, XE)]
                    + [(GB[0] - .3 - XT, 2 * NUA, (XT + GB[0] - .3) / 2, ZB), (XE - GB[1] - .3, 2 * NUA, (GB[1] + .3 + XE) / 2, ZB), (XE - XT, 2 * NUA, 0, ZS)],
          nha_vang=[(8.0, 3.8, 0, -1.9) if NK == 'D' else (10.6, 1.6, 0, -.6)], nha_xanh=[(8.0, 3.8, 0, -1.9) if NK == 'D' else (10.6, 1.6, 0, -.6)], anh_dao=[(1.1, .9, 0, -.1)],
          gieng=[(2.4, 1.8, 0, -.4)], sap_do=[(4.0, 1.4, 0, -.3)], sap_lam=[(4.0, 1.4, 0, -.3)], sap_ngoc=[(4.0, 1.4, 0, -.3)], sap_tim=[(4.0, 1.4, 0, -.3)],
          day_den=[(.4, .4, -WD * .42, 0), (.4, .4, WD * .42, 0)], day_den_cot0=[(.4, .4, TC[0], 0)], day_den_cot1=[(.4, .4, TC[1], 0)], gio_qua=[(1.8, .8, 0, -.2)], gio_dua=[(2.4, 1.6, 0, -.3)], thung_go=[(1.8, 1.0, 0, -.2)],
          **{k_: [(4.3, DK, 0, -DK / 2)] for k_ in NHA_K}, dinh_qc=[(3.6, 2.6, 0, -.4)], co_ruou=[(.4, .4, 0, 0)], ban_tra=[(3.6, .9, 0, -.3)], xe_hang=[(3.6, 1.2, 0, -.3)],
          **{f'du_tron_{i}': [(.5, .5, 0, 0)] for i in range(9)}, **{f'bien_go_{i}': [(.5, .5, 0, 0)] for i in range(16)}, **{f'bep_an_{i}': [(3.2, 1.2, 0, -.2)] for i in range(4)},
          **{f'gia_lua_{i}': [(3.2, 1.0, 0, -.2)] for i in range(4)}, **{f'ke_su_{i}': [(3.2, 1.0, 0, -.2)] for i in range(4)}, **{f'sthuoc_{i}': [(4.0, 1.4, 0, -.3)] for i in range(2)},
          **{f'chau_{i}': [(.8, .6, 0, -.1)] for i in range(16)}, **{f'bui_{i}': [(1.6, 1.0, 0, -.2)] for i in range(16)})
n = viet_canh(G, 'ChoDong', RES + 'nen.png', W0, D0, spawn=(-20.0, 1.8), gioi_min=(-22.0, -22.0), gioi_max=(22.0, 21.0),
              quai=False, cam_z=1.8 + 30.2, vat=P, mesh=mesh, vat_lieu={'mat_cd': (RES + 'bang_mau.png', list(MH))}, hop_va_cham=HV, den=(), out=OUT + 'cho_dong.tscn')
for t_ in ('nui_xa', 'nui_gan'): shutil.copy(HU + t_ + '.png', OUT + t_ + '.png')
c = open(OUT + 'cho_dong.tscn', encoding='utf8').read(); NL = chr(10); ZN = -D0 / 2 + 1
c = c.replace('[sub_resource', NL.join(f'[ext_resource type="Texture2D" path="{RES}{t_}.png" id="t_{t_}"]' for t_ in ('nui_xa', 'nui_gan', 'co_ngoai')) + NL + NL + '[sub_resource', 1)
SR, N_ = [], []
for t_, ly in (('nui_xa', 3), ('nui_gan', 4)):
    SR.append(f'[sub_resource type="StandardMaterial3D" id="m_{t_}"]{NL}transparency = 1{NL}shading_mode = 0{NL}albedo_texture = ExtResource("t_{t_}"){NL}texture_filter = 0{NL}uv1_scale = Vector3({ly}, 1, 1)')
def tam(ten, sr, x, y, z, w, h):
    N_.append(f'[node name="{ten}" type="MeshInstance3D" parent="."]{NL}position = Vector3({x:.3f}, {y:.3f}, {z:.3f}){NL}cast_shadow = 0{NL}mesh = SubResource("{ten}_q")')
    SR.append(f'[sub_resource type="QuadMesh" id="{ten}_q"]{NL}material = SubResource("{sr}"){NL}size = Vector2({w:.3f}, {h:.3f})')
tam('NuiXa', 'm_nui_xa', 0, 3.7, ZN - 7.6, 768 * 7.4 / 128 * 3, 7.4)
tam('NuiGan', 'm_nui_gan', 0, 2.7, ZN - 5.7, 768 * 5.4 / 128 * 4, 5.4)
shutil.copy(G + '/canh/trung_chau/pho_tay/co_ngoai.png', OUT + 'co_ngoai.png')   # co ngoai thanh: lay cua map 5 (mep map 6 toan da)
SR.append(f'[sub_resource type="StandardMaterial3D" id="m_co_ngoai"]{NL}albedo_texture = ExtResource("t_co_ngoai"){NL}texture_filter = 0{NL}roughness = 1.0{NL}uv1_scale = Vector3(50, 50, 1)')
SR.append(f'[sub_resource type="PlaneMesh" id="q_co_ngoai"]{NL}material = SubResource("m_co_ngoai"){NL}size = Vector2(200, 122)')
SR.append(f'[sub_resource type="StandardMaterial3D" id="m_troi"]{NL}shading_mode = 0{NL}albedo_color = Color(0.85, 0.9, 0.91, 1)')
SR.append(f'[sub_resource type="QuadMesh" id="q_troi"]{NL}material = SubResource("m_troi"){NL}size = Vector2(220, 30)')
N_.append(f'[node name="TroiBac" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, 13, {ZN - 10.5}){NL}cast_shadow = 0{NL}mesh = SubResource("q_troi")')
N_.append(f'[node name="CoNgoai" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, -0.06, {ZN + 57}){NL}cast_shadow = 0{NL}mesh = SubResource("q_co_ngoai")')
c = c.replace('[sub_resource', '[ext_resource type="Shader" path="res://canh/khong_khi/tia_nang.gdshader" id="sh_tia"]' + NL + NL + '[sub_resource', 1)   # 12/12: tia nang ro xuong (nhu map 3)
SR.append(f'[sub_resource type="ShaderMaterial" id="m_tia"]{NL}shader = ExtResource("sh_tia"){NL}shader_parameter/manh = 0.26')
SR.append(f'[sub_resource type="QuadMesh" id="q_tia"]{NL}material = SubResource("m_tia"){NL}size = Vector2(3.2, 16)')
for i, (x, z, q) in enumerate(((-18.5, -9.5, -26), (-13.0, -16.5, -24), (16.5, -10.5, -27), (20.0, 4.0, -25), (-19.5, 9.5, -24), (-5.0, 18.0, -26))):
    N_.append(f'[node name="TiaNang{i}" type="MeshInstance3D" parent="."]{NL}position = Vector3({x}, 5.2, {z}){NL}rotation_degrees = Vector3(0, 0, {q}){NL}cast_shadow = 0{NL}mesh = SubResource("q_tia")')
if BC == 'K':   # 12/12 user: 'can co nguoi va cho thi can co nhieu hoat anh dong hon' -> nguoi (canh/nguoi_cho.gd), ga + khoi lua bep (canh/hinh_dong.gd)
    ER = ['[ext_resource type="Script" path="res://canh/nguoi_cho.gd" id="s_nguoi"]', '[ext_resource type="Script" path="res://canh/hinh_dong.gd" id="s_dong"]']
    def tex(p, i): ER.append(f'[ext_resource type="Texture2D" path="{p}" id="{i}"]'); return i
    def v3(ds): return 'PackedVector3Array(' + ', '.join(f'{x:g}, 0, {z:g}' for x, z in ds) + ')'
    # 13/12 user: 'nguoi chi di qua di lai' -> moi nguoi co VIEC: (x, z, giay dung, nhin) - 0 giay = diem di qua (nhu Dich tram)
    # dau_bep, lam_xiec khong co hoat anh di -> dung tai cho lam viec (rieng)
    NGUOI = [  # ten nut, anh, (x, z) dung yen | [(x, z, giay, nhin)] co viec, them thuoc tinh
        ('BanVai', 'ban_nu', [(-12.4, -4.4, 10, 'rieng'), (-13.4, -8.2, 5, 'len'), (-12.4, -4.4, 6, 'xuong')], 'rieng = 0.5\ntoc = 0.8'),   # moi khach, xep vai gia sau
        ('BanSu', 'ban_nam', [(10.9, -4.4, 10, 'rieng'), (14.8, -3.6, 5, 'trai'), (10.9, -4.4, 6, 'xuong')], 'rieng = 0.5\ntoc = 0.8'),      # lau su, xem ke ben
        ('BanThuoc', 'ban_nam', [(-8.0, 9.4, 10, 'rieng'), (-3.8, 9.6, 5, 'trai'), (-10.8, 9.8, 5, 'len'), (-8.0, 9.4, 6, 'xuong')], 'rieng = 0.35\ntoc = 0.8'),  # boc thuoc, xem 2 sap
        ('DauBep', 'dau_bep', (4.3, 8.4), 'rieng = 0.75'),
        ('LamXiec', 'lam_xiec', (-5.6, 14.2), 'rieng = 0.6'),
        ('ThuSinh', 'thu_sinh', [(-21.0, 0.4, 0, ''), (-9.6, -3.0, 6, 'len'), (-1.0, -3.2, 5, 'len'), (-1.0, -0.6, 0, ''), (3.0, -0.6, 0, ''),   # tu Quang truong vao, xem lua
                                 (3.0, -13.9, 0, ''), (8.8, -13.9, 7, 'len'), (3.0, -13.9, 0, ''), (3.0, 13.0, 0, ''), (9.4, 12.4, 9, 'len'),   # xem su o cua hieu, an o quan
                                 (3.0, 13.0, 0, ''), (3.0, -0.6, 0, '')], 'toc = 1.1'),
        ('TieuThu', 'tieu_thu', [(-7.2, -13.9, 6, 'len'), (-1.8, -13.9, 5, 'len'), (3.0, -13.9, 0, ''),   # dao cac cua hieu (le z -13.9: tranh cot day den)
                                 (3.0, -0.6, 0, ''), (8.4, -0.6, 0, ''), (8.4, -3.0, 5, 'len'), (8.4, -0.6, 0, ''), (3.0, -0.6, 0, ''), (3.0, -13.9, 0, '')], 'toc = 1.0'),
        ('BaGia', 'ba_gia', [(-5.6, 11.8, 6, 'len'), (-1.0, 13.4, 0, ''), (6.2, 12.6, 7, 'len'),                                  # mua thuoc, mua do an
                             (8.0, 16.4, 6, 'phai'), (-1.0, 13.4, 0, '')], 'toc = 0.7'),                                        # dung xem thay boi
        ('PhuGanh', 'phu_ganh', [(21.0, 0.4, 0, ''), (16.4, 0.6, 0, ''), (12.8, -3.4, 4, 'len'), (3.0, -0.4, 0, ''),            # vao Dong mon, giao su
                                 (-5.2, -3.2, 4, 'len'), (-13.8, 1.4, 5, 'phai'), (3.0, 0.6, 0, ''), (21.0, 0.6, 3, 'phai')], 'toc = 1.3'),  # giao lua, boc xe hang, ra
        ('TreCon', 'tre_con', [(-3.0, 15.8, 6, 'trai'), (7.4, 15.0, 4, 'phai'), (-8.6, 16.2, 5, 'phai')], 'co = 0.8\ntoc = 1.8'),   # xem xiec, duoi ga
        ('LinhTuan', 'linh_tuan', [(-15.0, -11.0, 7, 'xuong'), (-15.0, 0.6, 5, 'phai'), (-15.0, 12.0, 6, 'phai'), (-2.0, 18.6, 6, 'len'),  # tuan vong, dung ngo
                                   (3.0, 13.0, 0, ''), (3.0, 1.2, 5, 'xuong'), (-15.0, 0.6, 0, '')], 'toc = 1.0'),
    ]
    def pf(ds): return 'PackedFloat32Array(' + ', '.join(f'{d[2]:g}' for d in ds) + ')'
    def ps(ds): return 'PackedStringArray(' + ', '.join(f'"{d[3]}"' for d in ds) + ')'
    for ten, a, cho, them in NGUOI:
        ta = tex(f'res://canh/nguoi/{a}.png', f'n_{ten}'); tk = tex(f'res://canh/nguoi/{a}_khoi.png', f'k_{ten}')
        vt = f'position = Vector3({cho[0]:g}, 0, {cho[1]:g}){NL}' if isinstance(cho, tuple) else f'duong = {v3([d[:2] for d in cho])}{NL}dung_tai = {pf(cho)}{NL}nhin_tai = {ps(cho)}{NL}'
        N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_nguoi"){NL}{vt}anh = ExtResource("{ta}"){NL}khoi = ExtResource("{tk}"){NL}{them}')   # script phai dung truoc 'duong', khong thi Godot bo qua
    DONG = RES + 'dong/'
    for i, (x, z) in enumerate(((6.4, 7.2), (13.0, 9.6), (10.2, 7.2), (6.2, 10.6))):    # khoi_bep_i phu len bep_an_i
        t = tex(f'{DONG}khoi_bep_{i}.png', f'kb{i}')
        N_.append(f'[node name="KhoiBep{i}" type="Node3D" parent="."]{NL}position = Vector3({x}, 0, {z}){NL}script = ExtResource("s_dong"){NL}anh = ExtResource("{t}"){NL}fps = 7.0{NL}goc = 78.0{NL}sang = true')
    for i, (g, x, z) in enumerate(((0, 9.0, 13.4), (1, 11.6, 14.2), (2, 7.6, 14.6), (0, -14.6, -8.8), (2, -13.8, -10.6))):
        t = tex(f'{DONG}ga_{g}.png', f'ga{g}') if f'id="ga{g}"' not in NL.join(ER) else f'ga{g}'
        N_.append(f'[node name="Ga{i}" type="Node3D" parent="."]{NL}position = Vector3({x}, 0, {z}){NL}script = ExtResource("s_dong"){NL}anh = ExtResource("{t}"){NL}lang_thang = 1.2{NL}ti = 0.55')
    c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1)
nd = c.index('[node '); c = c[:nd] + (NL + NL).join(SR) + NL + NL + c[nd:]
c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
c = c.replace('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 52.0').replace('directional_shadow_max_distance = 70.0', 'directional_shadow_max_distance = 100.0')
c = c.replace('rotation_degrees = Vector3(-48, -35, 0)', 'rotation_degrees = Vector3(-36, -35, 0)')
c = c.replace('glow_intensity = 0.3', 'glow_intensity = 0.18').replace('dof_blur_amount = 0.06', 'dof_blur_amount = 0.035')
open(OUT + 'cho_dong.tscn', 'w', encoding='utf8', newline='\n').write(c)

# ---------------- so do bo cuc de duyet ----------------
so = nen.resize((NW // 2, ND // 2)); d = ImageDraw.Draw(so)
def nhan(x, z, s):
    X, Z = px(x, z); d.text((X // 2 - 3 * len(s), Z // 2 - 6), s, fill=(255, 255, 255), stroke_width=2, stroke_fill=(0, 0, 0))
for (x0, z0, x1, z1) in ((XT - .6, ZB - .6, XT + .6, ZS + .6), (XE - .6, ZB - .6, XE + .6, ZS + .6), (XT, ZB - .6, XE, ZB + .6), (XT, ZS - .6, XE, ZS + .6)):
    d.rectangle([px(x0, z0)[0] // 2, px(x0, z0)[1] // 2, px(x1, z1)[0] // 2, px(x1, z1)[1] // 2], outline=(200, 60, 40), width=2)
nhan(NHA_V[0], NHA_V[1] + 1, 'Nha mai vang'); nhan(NHA_X[0], NHA_X[1] + 1, 'Nha mai xanh')
nhan((LOI_BAC[0] + LOI_BAC[1]) / 2, -21.4, '^ Thien Co Cac'); nhan(-19.5, 5.4, '<- Quang truong'); nhan(19.0, 5.4, 'Dong mon ->')
nhan(CHO[0], CHO[1], 'Gieng + sap cho'); nhan(0, 19.5, 'Sap + day den long'); nhan(-18.6, 18.6, 'Anh dao'); nhan(18.6, 18.6, 'Anh dao')
so.save(VT + 'so_do_buoc1.png')
print('buoc 1 xong', nen.size)
import noi_ban_do; noi_ban_do.them('cho_dong', OUT + 'cho_dong.tscn')   # cong chuyen canh (13/12)
