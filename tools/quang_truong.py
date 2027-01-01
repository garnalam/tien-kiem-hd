"""Ban do 1 - Quang truong Ngu Hanh (Trung Chau), theo phuong an 1A.
   python tools/quang_truong.py <thu-muc-project>
   Bac: dien mon mai vang tren nen cao + bac them + 2 su tu.  Giua: an Ngu Hanh + dinh dong.
   Tay: bang cao thi.  Dong: sap hang.  Dong nam: loi xuong Dia cung.  Loi ra: tay (Pho Tay), dong (Cho Dong), nam (Dich tram).
   Dung lai o nen va vat the cua Cho Dong (canh/trung_chau)."""
import sys, os
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
from ban_do import *

G = sys.argv[1]; NG = G + '/gen_ai/ban_do/trung_chau/'; VQ = NG + 'quang_truong/'
OUT = G + '/canh/trung_chau/quang_truong/'; os.makedirs(OUT, exist_ok=True)
RES = 'res://canh/trung_chau/quang_truong/'
rng = np.random.default_rng(11)

# ---------------- mat dat ----------------
TW, TH = 36, 30; W0, D0 = TW * T * U, TH * T * U            # 48 x 40 don vi
V = np.zeros((TH + 1, TW + 1), int)                           # 0 da lat, 1 co, 2 duong da toi
def vung(c0, c1, r0, r1, k): V[r0:r1 + 1, c0:c1 + 1] = k
vung(16, 20, 14, TH, 2); vung(0, TW, 14, 17, 2)               # duong nam + duong ngang dong-tay
for c0, c1, r0, r1 in ((0, 6, 0, 9), (30, TW, 0, 9), (0, 7, 21, TH), (28, 33, 23, TH)):
    vung(c0, c1, r0, r1, 1)                                   # bon goc co
nen = ghep_nen(V, {1: bo_o(NG + 'o_nen/co'), 2: bo_o(NG + 'o_nen/duong')}, rng)
nen.save(VQ + 'nen_tho.png')                                  # nen chua dan an, de lam an khop tong
px = lambda x, z: ((x + W0 / 2) / U, (z + D0 / 2) / U)
AN = (0, 0.67)                                                # tam an Ngu Hanh
nen = dan_tron(nen, Image.open(VQ + 'an_chon_tong.png'), *px(*AN), 173, 1)  # an chuan hoa (tools/an_ngu_hanh.py) + PixelLab: vanh chu -> may, canh sao van da, vanh kem ve mau gach
DC = (14.5, 10.5)                                             # loi xuong Dia cung
dc = Image.open(VQ + 'dia_cung_cua.png').convert('RGB'); x0, y0 = px(*DC); nen.paste(dc, (int(x0 - 72), int(y0 - 72)))
nen.save(OUT + 'nen.png')

# ---------------- mo hinh moi ----------------
at = Atlas(); MH = {}
def anh(k): return Image.open(VQ + k + '.png').convert('RGBA')
bac = anh('bac_them'); cong = anh('cong_dien_b')
NEN_CAO = 1.93                                                # nen dien cao bang dinh bac them
m = M(at); y, z = dai(m, bac, 8, 100, 0, 0, 20); MH['bac_them'] = (m, z)   # z: do sau bac them (am)
m = M(at); y, z = dai(m, cong, 160, 216, 0, 0); dai(m, cong, 0, 160, y, z, 62); MH['cong_dien'] = (m, 0)
m = M(at); mau = anh('tuong_nen_a').crop((0, 0, 384, round(NEN_CAO / U / DOC)))  # mat tuong nen cao (PixelLab, ca dai 384px)
dai_lap(m, mau, -24, 24, 0, 0); MH['nen_cao'] = (m, 0)
for k, goc in (('dinh_64_b_cat', 80), ('bang_cao_thi_b', 86), ('../vat_moi/cot_den_2', 90), ('dien_xa', 90),
               ('../vat_moi/gio_dua', 72), ('../vat_moi/thung_go', 84), ('../vat_moi/gio_qua', 70)):
    m = M(at); im = anh(k); k = k.split('/')[-1]; dai(m, im, 0, im.height, 0, 0, goc); MH[k] = (m, 0)
ZB = -13.4                                                    # mep bac: nen cao, cong, tuong
m = M(at); san = Image.open(VQ + 'nen_tho.png').crop((408, 0, 744, round((ZB + D0 / 2) / U)))   # san da sau cong, ngang nen cao
ax, ay = at.patch(san); m.quad((-7, 0, 0), (7, 0, 0), (7, 0, -san.height * U), (-7, 0, -san.height * U), (ax, ay, ax + san.width, ay + san.height), (0, 1, 0)); MH['san_sau'] = (m, 0)
for k, (m, _) in MH.items(): m.save(OUT + f'{k}.obj')
at.im.save(OUT + 'bang_mau.png'); print('atlas dung', at.cur[1] + at.cur[2], 'px')

# ---------------- xep vat ----------------
DZ = -MH['bac_them'][1]                                       # bac them sau bao nhieu
P = []
def add(k, x, z, y=0., q=0.): P.append((k, x, y, z, q))
add('nen_cao', 0, ZB + .02); add('bac_them', 0, ZB + DZ + .03)
add('cong_dien', 0, ZB - .05, NEN_CAO); add('san_sau', 0, ZB - .04, NEN_CAO - .01); add('tuong', 0, ZB - .05, NEN_CAO)
for s in (-1, 1): add('su_tu', s * 6.4, ZB + DZ + .9)
add('dinh_64_b_cat', AN[0] + (32 - 29.5) * U, AN[1] + .8)   # chan truoc o cot 29.5; do tren anh chup: tam 3 chan cach chan truoc ~.8 ve phia bac
add('dien_xa', 0, ZB - 3.5, NEN_CAO)                          # dien Ngu Hanh o xa, nhin qua cong
for x, z in ((-10.5, -6.2), (10.5, -6.2), (-10.5, 8.2), (10.5, 8.2), (-4.4, 12.6), (4.4, 12.6), (-20, -2.2), (20, -2.2)): add('cot_den_2', x, z)
for z in (-5.6, 4.6): add('bang_cao_thi_b', -17.4, z)
add("ban_tra", -15.6, 8.6); add('gia_vu_khi', -11.6, 9.8)
add('sap_hang', 17.2, -5.6, q=-8); add('hang_vai', 15.0, 4.2, q=10); add('xe_hang', 9.8, 9.8)
add('cot_den_2', 17.6, 10.0)                              # cot den canh loi Dia cung
add('thung_go', 20.4, -7.6); add('gio_qua', 14.4, -4.6); add('gio_qua', 12.6, 3.0)            # quanh sap hang phia dong
add('thung_go', -20.6, -7.4); add('gio_dua', -20.2, 7.4); add('thung_go', -13.0, 11.6)        # quanh bang cao thi + ban tra phia tay
for x, z in ((-21.6, ZB + 2.6), (-18.6, ZB + 3.6), (21.6, ZB + 2.6), (18.4, ZB + 3.4)): add(['thong', 'phong', 'cay_co'][int(rng.integers(3))], x, z, q=rng.uniform(-25, 25))
for x, z in ((-20.4, 11.4), (-17.2, 13.2), (-14.4, 14.6)): add("hoa_do", x, z)
for z, n in ((ZB - 1.8, 0), (ZB - 3.2, 1)):                         # rung sau tuong
    x = -23 + n * 1.5
    while x < 23.5:
        if abs(x) > 8.2: add(['thong', 'phong', 'cay_co'][int(rng.integers(3))], x + rng.uniform(-.4, .4), z + rng.uniform(-.4, .4), q=rng.uniform(-25, 25))   # chua khung cong
        x += 3.1
for s in (-1, 1):                                             # hai ben, chua loi ra dong-tay o z -3..1.5
    for z in np.arange(ZB + 1.4, 16, 3.3):
        if -4.5 < z < 2.5: continue
        add('thong' if rng.random() < .6 else 'phong', s * (22.9 + rng.uniform(-.3, .3)), z + rng.uniform(-.4, .4), q=rng.uniform(-25, 25))
x = -22.0                                                     # mep nam: bui thap thanh tung cum to nho, co khoang trong, chua loi ra nam
while x < 22:
    for i in range(int(rng.integers(1, 4))):                  # 1-3 bui mot cum
        if abs(x) > 3.8:
            add(['bui', 'hoa_do', 'bui'][int(rng.integers(3))], x + rng.uniform(-.2, .2), 16.0 + rng.uniform(-.5, 1.0), q=rng.uniform(-30, 30))
            if rng.random() < .45: add(['bui', 'hoa_do'][int(rng.integers(2))], x + rng.uniform(-.6, .6), 17.4 + rng.uniform(-.3, .6), q=rng.uniform(-30, 30))
        x += rng.uniform(.9, 1.5)
    x += rng.uniform(1.4, 3.6)

MOI = list(MH); TC = ['tuong', 'gia_vu_khi', 'ban_tra', 'xe_hang']
mesh = {k: RES + f'{k}.obj' for k in MOI}; mesh.update({k: f'res://canh/trung_chau/{k}.obj' for k in TC})
mesh.update({k: f'res://canh/mo_hinh/{k}.obj' for k in ('su_tu', 'den_da', 'sap_hang', 'hang_vai', 'thong', 'phong', 'cay_co', 'bui', 'hoa_do')})
mesh['cong_dien'] = RES + 'cong_dien.obj'
HV = dict(dinh_64_b_cat=[(2.2, 1.4, 0, -.1)], gio_dua=[(2.4, 1.6, 0, -.3)], thung_go=[(1.8, 1.0, 0, -.2)], gio_qua=[(1.8, .8, 0, -.2)], bang_cao_thi_b=[(3.4, .5, 0, -.1)], su_tu=[(1.3, 1.1, 0, 0)], den_da=[(.8, .8, 0, 0)],
          cot_den_2=[(.6, .5, 0, -.1)], gia_vu_khi=[(2.6, .5, 0, -.1)], ban_tra=[(3.6, .9, 0, -.3)], xe_hang=[(3.6, 1.2, 0, -.3)],
          sap_hang=[(3, 1.8, 0, -.6)], hang_vai=[(3, 1.5, 0, -.6)], thong=[(.8, .8, 0, 0)], phong=[(.8, .8, 0, 0)],
          cay_co=[(1.4, 1.4, 0, 0)], bui=[(1.1, .9, 0, 0)], hoa_do=[(1.5, .9, 0, 0)])
HV['den_da'] = [(.8, .8, 0, 0)]
P.append(('vung_dia_cung', DC[0], 0, DC[1], 0))               # chan loi xuong Dia cung (sau nay thanh cua chuyen canh)
mesh['vung_dia_cung'] = RES + 'trong.obj'; HV['vung_dia_cung'] = [(4.6, 4.6, 0, 0)]
open(OUT + 'trong.obj', 'w', newline='\n').write('v 0 0 0\nv 0 0 0\nv 0 0 0\nf 1 2 3\n')
n = viet_canh(G, 'QuangTruong', RES + 'nen.png', W0, D0, spawn=(0, 7), gioi_min=(-21.5, round(ZB + DZ + .6, 2)), gioi_max=(21.5, 19),
              quai=False, cam_z=37.2, vat=P, mesh=mesh,
              vat_lieu={'mat_qt': (RES + 'bang_mau.png', MOI), 'mat_tc': ('res://canh/trung_chau/bang_mau.png', TC)},
              hop_va_cham=HV, den=('cot_den_2',), out=OUT + 'quang_truong.tscn')
print(n, 'vat the')
import quang_truong_dai; quang_truong_dai.them(G)                     # noi dai san ve phia nam (28/12)
import noi_ban_do; noi_ban_do.them('quang_truong', OUT + 'quang_truong.tscn')   # cong chuyen canh (13/12)
