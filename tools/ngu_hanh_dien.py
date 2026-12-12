"""Ban do 2 - Ngu Hanh Dien (Trung Chau), theo phuong an 2C.
   python tools/ngu_hanh_dien.py <thu-muc-project>
   Bac: chinh dien mai vang tren nen cao + bac them + long hai ben loi tham do + phu dieu rong + thap da.
   Giua: tham do vien hoa van, 5 dan Ngu Hanh xep ngu giac (Hoa bac, Tho dong, Thuy dong nam, Moc tay nam, Kim tay).
   Hai ben: lu thap vang, hang thap da, cay.  Nam: loi ra ve Quang truong.
   Do vat: kho/ban_do/xxlyz3/002.png -> PixelLab (gen_ai/ban_do/trung_chau/ngu_hanh_dien/ai)."""
import sys, os
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
from ban_do import *

G = sys.argv[1]; NG = G + '/gen_ai/ban_do/trung_chau/'; VD = NG + 'ngu_hanh_dien/ai/'
OUT = G + '/canh/trung_chau/ngu_hanh_dien/'; os.makedirs(OUT, exist_ok=True)
RES = 'res://canh/trung_chau/ngu_hanh_dien/'; RQ = 'res://canh/trung_chau/quang_truong/'
rng = np.random.default_rng(22)
KHO = Image.open(G + '/kho/ban_do/xxlyz3/002.png').convert('RGB')

# ---------------- mat dat: gach cung dien + tham do (deu cat tu kho 002) ----------------
W0, D0 = 48, 48; NW, ND = round(W0 / U), round(D0 / U)   # sau 48: camera theo nhan vat, mep nam phai du xa de khong lo troi
px = lambda x, z: (round((x + W0 / 2) / U), round((z + D0 / 2) / U))
def lat(o, w, h):
    """lat o lap lai, o le lat guong de khong lo duong noi"""
    r = Image.new('RGB', (w, h)); tw, th = o.size
    for j in range(0, h, th):
        for i in range(0, w, tw):
            t = o
            if (i // tw) % 2: t = t.transpose(Image.FLIP_LEFT_RIGHT)
            if (j // th) % 2: t = t.transpose(Image.FLIP_TOP_BOTTOM)
            r.paste(t, (i, j))
    return r
GACH = KHO.crop((0, 400, 40, 440))                            # 2x2 vien gach hoa van san (chu ky 20 px)
PHIEN = KHO.crop((0, 0, 40, 40))                              # phien da lon dinh vang tren nen cao (nhu kho)
nen = Image.new('RGB', (NW, ND))
for j in range(0, ND, 40):
    for i in range(0, NW, 40): nen.paste(GACH, (i, j))

def tham(w, h):
    """tham do w x h px: goc + vien hoa van (chu ky 20) + long tham lat guong"""
    goc = KHO.crop((60, 400, 80, 420)); vien = KHO.crop((80, 400, 240, 420)); long_ = KHO.crop((200, 440, 300, 520))
    t = lat(long_, w, h); b = 20
    ngang = Image.new('RGB', (w - 2 * b, b))
    for i in range(0, w - 2 * b, vien.width): ngang.paste(vien, (i, 0))
    doc = Image.new('RGB', (b, h - 2 * b))
    vd = vien.rotate(90, expand=True)                          # dinh vien quay ra ngoai (trai)
    for j in range(0, h - 2 * b, vd.height): doc.paste(vd, (0, j))
    t.paste(ngang, (b, 0)); t.paste(ngang.rotate(180), (b, h - b))
    t.paste(doc, (0, b)); t.paste(doc.rotate(180), (w - b, b))
    t.paste(goc, (0, 0)); t.paste(goc.transpose(Image.FLIP_LEFT_RIGHT), (w - b, 0))
    t.paste(goc.transpose(Image.FLIP_TOP_BOTTOM), (0, h - b)); t.paste(goc.rotate(180), (w - b, h - b))
    return t

ZB = -9.0                                                     # mep nen cao
NEN_CAO = 1.93                                                # bang nen cao Quang truong (dung chung bac them)
DZ = 4.5                                                      # bac them nho ra phia nam (dai(bac_them) goc 20)
T0, T1 = ZB + DZ + .2, 10.6                                   # tham san: tu chan bac them den truoc mep nam
X0, X1 = px(-13, T0); X2, X3 = px(13, T1)
nen.paste(tham(X2 - X0, X3 - X1), (X0, X1))
nen.save(OUT + 'nen.png')

# ---------------- mo hinh ----------------
at = Atlas(); MH = {}
def anh(k): return Image.open(VD + k + '.png').convert('RGBA')
dien = anh('dien_tach')
m = M(at); y, z = dai(m, dien, 172, 220, 0, 0); dai(m, dien, 0, 172, y, z, 62); MH['chinh_dien'] = m
# long dung: 1 tan long (hang 0..36) + than cot keo dai + chan (anh kho la ca hang 6 long nhin tu tren)
lg = anh('long'); h_than = 64
ld = Image.new('RGBA', (48, 36 + h_than)); ld.paste(lg.crop((0, 0, 48, 36)), (0, 0))
than = lg.crop((0, 238, 48, 250))
for j in range(36, 36 + h_than - 32, than.height): ld.paste(than, (0, j))
ld.paste(lg.crop((0, 250, 48, 282)), (0, 36 + h_than - 32))
ld.save(VD + 'long_dung.png')
for k, im, goc in (('long_dung', ld, 90), ('thap_da', anh('thap_da'), 86), ('lu_thap', anh('lu_thap'), 80)):
    m = M(at); dai(m, im, 0, im.height, 0, 0, goc); MH[k] = m
# 5 dan Ngu Hanh chuyen dong: moi dan mot dai 16 khung 80x96 (PixelLab animate_image, than bat khoa dung yen),
# luoi rieng UV 0..1 cho mot khung; shader canh/vat_the_khung.gdshader chay khung. Phong to 1.25 lan cho be the.
NGU = ('hoa', 'kim', 'tho', 'moc', 'thuy'); DAN_DONG = {}
class _Mot: n = 1
for n in NGU:
    d = anh(f'dan_{n}_dong'); d.save(OUT + f'dan_{n}_dong.png')
    fw, fh = 80, d.height; th = np.radians(84); L = fh * U / (.839 * np.sin(th) + .545 * np.cos(th))
    y1, z1 = L * np.sin(th), -L * np.cos(th); w = fw * U
    m = M(_Mot()); m.quad((-w / 2, 0, 0), (w / 2, 0, 0), (w / 2, y1, z1), (-w / 2, y1, z1), (0, 0, 1, 1), (0, np.cos(th), np.sin(th)))
    m.v = [p * 1.25 for p in m.v]; m.save(OUT + f'dan_{n}.obj'); DAN_DONG[f'dan_{n}'] = RES + f'dan_{n}_dong.png'
def phang(m, im, x0, z0):
    """anh nam phang tren mat (1 px = 1 px nen), goc tren-trai tai (x0, z0)"""
    ax, ay = at.patch(im); w, h = im.width * U, im.height * U
    m.quad((x0, 0, z0 + h), (x0 + w, 0, z0 + h), (x0 + w, 0, z0), (x0, 0, z0), (ax + .02, ay + .02, ax + im.width - .02, ay + im.height - .02), (0, 1, 0))
SAU = 17 + ZB                                                 # do sau mat nen cao (tu mep bac ban do den ZB)
m = M(at); phang(m, lat(PHIEN, NW, round(SAU / U)), -W0 / 2, -SAU)         # mat nen cao lat phien da lon
MH['mat_nen_cao'] = m
m = M(at); phang(m, tham(96, round(4.6 / U)).crop((0, 20, 96, round(4.6 / U))), -2, -4.6)   # tham do tu bac them vao cua dien
MH['tham_len'] = m
m = M(at); rong = anh('cot_rong_cat').crop((0, 0, 34, 160)); phang(m, rong, -17 * U, -160 * U)   # phu dieu rong nam tren nen cao
MH['rong_nam'] = m
for k, m in MH.items(): m.save(OUT + f'{k}.obj')
at.im.save(OUT + 'bang_mau.png'); print('atlas dung', at.cur[1] + at.cur[2], 'px')

# ---------------- xep vat ----------------
P = []
def add(k, x, z, y=0., q=0.): P.append((k, x, y, z, q))
add('nen_cao', 0, ZB + .02); add('bac_them', 0, ZB + DZ + .03)
add('mat_nen_cao', 0, ZB, NEN_CAO - .005); add('tham_len', 0, ZB - .02, NEN_CAO)
add('chinh_dien', 0, ZB - 4.6, NEN_CAO)
add('tuong', 0, -15.6, NEN_CAO)
for s in (-1, 1):
    for z in (ZB - .7, ZB - 3.0): add('long_dung', s * 4.2, z, NEN_CAO)            # long hai ben loi tham do
    add('rong_nam', s * 9.6, ZB - .4, NEN_CAO + .01)                                   # phu dieu rong
    for x in (12.6, 16.0, 19.4): add('thap_da', s * x, ZB - 1.2, NEN_CAO)
    add('lu_thap', s * 10.2, -1.6)                                                     # lu thap vang hai ben san
    for z in (-3.0, 2.0, 7.0): add('thap_da', s * 17.2, z)
TAM, R = (0, 3.3), 5.4                                        # 5 dan xep ngu giac theo chieu sinh: Hoa -> Tho -> Kim ... (vi tri theo ban phac)
for n, g in (('hoa', 0), ('tho', 72), ('thuy', 144), ('moc', 216), ('kim', 288)):
    t = np.radians(g); add(f'dan_{n}', TAM[0] + R * np.sin(t), TAM[1] - R * np.cos(t))
for z, n in ((-17.4, 0), (-18.8, 1)):                         # rung sau tuong bac
    x = -23 + n * 1.5
    while x < 23.5:
        add(['thong', 'phong', 'cay_co'][int(rng.integers(3))], x + rng.uniform(-.4, .4), z + rng.uniform(-.4, .4), q=rng.uniform(-25, 25)); x += 3.1
for s in (-1, 1):                                             # hai ben san: cay
    for z in np.arange(ZB + 1.6, 18, 3.2):
        add('thong' if rng.random() < .6 else 'phong', s * (22.4 + rng.uniform(-.3, .3)), z + rng.uniform(-.4, .4), q=rng.uniform(-25, 25))
x = -22.0                                                     # mep nam: bui thap thanh cum, chua loi ra ve Quang truong
while x < 22:
    for i in range(int(rng.integers(1, 4))):
        if abs(x) > 3.8:
            add(['bui', 'hoa_do', 'bui'][int(rng.integers(3))], x + rng.uniform(-.2, .2), 15.4 + rng.uniform(-.4, .8), q=rng.uniform(-30, 30))
            if rng.random() < .45: add(['bui', 'hoa_do'][int(rng.integers(2))], x + rng.uniform(-.6, .6), 16.8 + rng.uniform(-.3, .5), q=rng.uniform(-30, 30))
        x += rng.uniform(.9, 1.5)
    x += rng.uniform(1.4, 3.6)

MOI = list(MH); QT = ['nen_cao', 'bac_them']; TC = ['tuong']
mesh = {k: RES + f'{k}.obj' for k in MOI + list(DAN_DONG)}; mesh.update({k: RQ + f'{k}.obj' for k in QT}); mesh.update({k: f'res://canh/trung_chau/{k}.obj' for k in TC})
mesh.update({k: f'res://canh/mo_hinh/{k}.obj' for k in ('thong', 'phong', 'cay_co', 'bui', 'hoa_do')})
DAN = [(3.2, 1.5, 0, -.25)]
HV = dict(dan_hoa=DAN, dan_kim=DAN, dan_tho=DAN, dan_moc=DAN, dan_thuy=DAN, lu_thap=[(4.6, 1.4, 0, -.3)], thap_da=[(1.2, 1.0, 0, -.1)],
          thong=[(.8, .8, 0, 0)], phong=[(.8, .8, 0, 0)], cay_co=[(1.4, 1.4, 0, 0)], bui=[(1.1, .9, 0, 0)], hoa_do=[(1.5, .9, 0, 0)])
n = viet_canh(G, 'NguHanhDien', RES + 'nen.png', W0, D0, spawn=(0, 12.5), gioi_min=(-21, round(ZB + DZ + .6, 2)), gioi_max=(21, 14.6),
              quai=False, cam_z=42.7, vat=P, mesh=mesh,
              vat_lieu={'mat_nhd': (RES + 'bang_mau.png', MOI), 'mat_qt': (RQ + 'bang_mau.png', QT), 'mat_tc': ('res://canh/trung_chau/bang_mau.png', TC),
                        **{'mat_' + k: (t, [k]) for k, t in DAN_DONG.items()}},
              hop_va_cham=HV, den=('dan_hoa', 'lu_thap'), out=OUT + 'ngu_hanh_dien.tscn')
# vat lieu dan: doi sang shader chay khung, lech pha moi dan
NL = chr(10)
c = open(OUT + 'ngu_hanh_dien.tscn', encoding='utf8').read()
c = c.replace('[ext_resource type="Shader" path="res://canh/vat_the.gdshader" id="sh_vat"]',
              '[ext_resource type="Shader" path="res://canh/vat_the.gdshader" id="sh_vat"]' + NL +
              '[ext_resource type="Shader" path="res://canh/vat_the_khung.gdshader" id="sh_khung"]')
for i, k in enumerate(DAN_DONG):
    a = f'[sub_resource type="ShaderMaterial" id="mat_{k}"]' + NL + 'shader = ExtResource("sh_vat")'
    assert c.count(a) == 1, k
    c = c.replace(a, NL.join([f'[sub_resource type="ShaderMaterial" id="mat_{k}"]', 'shader = ExtResource("sh_khung")',
                              'shader_parameter/so_khung = 16', 'shader_parameter/fps = 10.0', f'shader_parameter/lech = {i * 3.7:.1f}']))
open(OUT + 'ngu_hanh_dien.tscn', 'w', encoding='utf8', newline=NL).write(c)
print(n, 'vat the')
import noi_ban_do; noi_ban_do.them('ngu_hanh_dien', OUT + 'ngu_hanh_dien.tscn')   # cong chuyen canh (13/12)
