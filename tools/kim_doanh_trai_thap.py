"""Mặt trước Tháp Thiết Vệ đứng ở phía đông Doanh Trại, để lối vào khớp với bên trong tháp (31/12/2026).
   py -X utf8 tools/kim_doanh_trai_thap.py [thư mục project]      (kim_doanh_trai_dat.py cũng tự gọi sau khi dựng lại map)
   Dựng canh/kim/doanh_trai/thap_ngoai.obj + bang_mau_thap.png, rồi sửa doanh_trai.tscn: bỏ rào bắc và mấy cây chỗ tháp đứng,
   đặt tháp, va chạm, đèn, dời cổng Dong tới cửa tháp (đi LÊN để vào, vì trong tháp vào từ cửa nam, nhìn lên). Chạy lại nhiều lần được."""
import os, sys, math, re
import numpy as np
from PIL import Image
from scipy import ndimage as nd
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
from ban_do import U, DOC, bo_o, Atlas, M, lat2, _qa, _tri
from khoi_nha import hop6, dun_khoi
from khoi_go import thanh, luoi, mai_tuyet
G = (sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(here)).replace('\\', '/'); NL = '\n'
KIM = G + '/gen_ai/ban_do/kim/'; AI = KIM + 'lang_tho_mo/ai/'; CH_ = KIM + 'cho_tuyet/ai/'; PR = KIM + 'pho_ren_kiem/ai/'; KD = KIM + 'kim_dien/ai/'
OUT = G + '/canh/kim/doanh_trai/'; RES = 'res://canh/kim/doanh_trai/'; CANH = OUT + 'doanh_trai.tscn'; rng = np.random.default_rng(1531)
TUY = np.array(Image.open(OUT + 'tuyet_ngoai.png').convert('RGB')).astype(np.float32)

# ======================== chất liệu: mượn của Thành Lũy và của trong tháp, cho cùng một thứ đá, cờ, đèn ========================
at = Atlas(2048); _tl = open(os.path.join(here, 'kim_thanh_luy_do.py'), encoding='utf8').read(); _th = open(os.path.join(here, 'kim_thap_do.py'), encoding='utf8').read()
exec(_tl[_tl.index('LM = open'):_tl.index('# ---- tường ngoài')], globals())
_t = np.array(toi(TDEN, (1.42, 1.34, 1.22))).astype(float); _m = _t[..., :3].mean((0, 1)); _t[..., :3] = _m * .30 + _t[..., :3] * .70; TDEN = Image.fromarray(_t.clip(0, 255).astype(np.uint8)); TD_S = toi(TDEN, (1.24, 1.23, 1.22)); TD_T = toi(TDEN, (.74, .74, .78))
GOD = toi(VAN, (.62, .50, .44)); GOT = toi(VAN, (.80, .66, .56)); DO_ = TIM((150, 40, 40)); DO_S = TIM((206, 60, 52)); THEP = TIM((206, 212, 226)); XANH = TIM((44, 56, 104)); SAN_D = toi(D_LON, (.90, .87, .96))
exec(khuc(_th, 'def long_den(', 'def den_tuong('), globals()); exec(khuc(_th, 'def cot(', '# ---- tường bắc'), globals())

# ======================== kích thước (gốc: giữa cửa, mặt tường trước) ========================
X0, Z0 = 40.0, -4.0                                                                   # chỗ đặt trong Doanh Trại
R1, S1, H1 = 5.8, 8.0, 6.0                                                            # tầng một: nửa rộng, sâu, cao
RC, HC, SC = 1.75, 3.4, 2.4                                                           # cửa: nửa rộng, cao, sâu
R2, D2, Y2, H2 = 4.2, 3.0, 6.0, 9.8                                                   # tầng hai: nửa rộng, nửa sâu, từ, tới
R3, D3, Y3, H3 = 2.9, 2.1, 9.8, 12.8                                                  # tầng ba
XT, XD = -6.2, 6.2                                                                    # hai tường thấp ôm sân
ZR = 3.1                                                                              # hàng rào bắc cũ (z -0.9)
ZS = 5.4                                                                              # sân lát tới đây, phủ hết mép tuyết của con đường
ZN = 10.1                                                                             # hàng rào nam (z 6.1)

# ======================== thân tháp ========================
m = M(at); zc = -S1 / 2
for a, b in ((-R1, -RC), (RC, R1)): hop6(m, a, b, 0, H1, 0, -S1, TDEN, TD_T)
hop6(m, -RC, RC, HC, H1, 0, -S1, TDEN, TD_T); hop6(m, -RC, RC, 0, HC, -SC, -S1, TD_T)
for a, b in ((-R1, -RC - .3), (RC + .3, R1)): hop6(m, a, b, 0, .55, .20, -.1, TD_S); tuyet_phu(m, a, b, .24, -.02, .55, .12)
hop6(m, -R1, R1, H1 - .75, H1 - .45, .18, -.1, TD_S)
for s in (-1, 1):
    x = s * (R1 + .02); hop6(m, *sorted((x, x + s * .18)), 0, .55, .2, -S1, TD_S); hop6(m, *sorted((x, x + s * .16)), H1 - .75, H1 - .45, .18, -S1, TD_S)
for x in (-R1 + .3, R1 - .3): cot(m, x, 0, H1 - .1)
for s in (-1, 1): co_treo(m, s * 4.05, H1 - 1.15, .04, .78)
# ---- trong cửa: sàn gỗ và ánh đèn ấm hắt ra, như nhìn vào tầng một ----
def _trong(w=84, h=74):
    y, x = np.mgrid[0:h, 0:w]; r = np.hypot((x - w / 2) / (w * .62), (y - h * .72) / (h * .80)); k = np.round(np.clip(1.12 - r, .12, 1) * 9) / 9
    a = np.array((236., 158, 84))[None, None] * k[..., None] + np.array((30., 20, 34)) * (1 - k[..., None]); s = y > h * .80; a[s] = a[s] * .72
    for cx in (w * .28, w * .72):                                                      # hai đèn lồng treo đằng xa
        dx = np.abs(x - cx); a[(dx < 5) & (y > h * .30) & (y < h * .48)] = (164, 108, 46); a[(dx < 3.4) & (y > h * .33) & (y < h * .46)] = (255, 226, 146); a[(dx < 1) & (y <= h * .30)] = (74, 48, 40)
    return Image.fromarray(np.dstack([a.clip(0, 255), np.full((h, w), 255.)]).astype(np.uint8))
_qa(m, _trong(), (-RC, 0, -SC + .03), (RC, 0, -SC + .03), (RC, HC, -SC + .03), (-RC, HC, -SC + .03), (0, 0, 1))
hop6(m, -RC, RC, -.1, .05, .1, -SC, GOD, toi(GOT, (1.35, 1.2, 1.05))); hop6(m, -RC - .02, RC + .02, -.1, .10, .22, .02, VANG_T)
for s in (-1, 1):                                                                      # khung cửa viền vàng, cánh gỗ đai vàng mở vào trong
    hop6(m, *sorted((s * RC, s * (RC + .26))), 0, HC + .26, .16, -.1, VANG_T); x = s * (RC - .12)
    hop6(m, x - .10, x + .10, .05, HC - .15, -.12, -SC + .1, GOD); [hop6(m, x - .13, x + .13, y, y + .18, -.10, -SC + .1, VANG_T) for y in (.45, 1.6, 2.75)]
hop6(m, -RC - .26, RC + .26, HC, HC + .26, .18, -.1, VANG)
for s in (-1, 1):                                                                      # hai trụ lớn có đèn: đúng cặp trụ ở cửa nam trong tháp
    x = s * 2.85; hop6(m, x - .62, x + .62, 0, 3.0, 1.25, .0, TDEN); hop6(m, x - .74, x + .74, 0, .7, 1.38, .0, TD_S); hop6(m, x - .76, x + .76, 3.0, 3.35, 1.40, -.05, TD_S); [hop6(m, x - .67, x + .67, y, y + .26, 1.31, .0, VANG) for y in (.9, 2.5)]; long_den(m, x, 3.35, .66, .34)
# ---- biển gỗ xanh treo ngọn thương tua đỏ trên cửa ----
yb = HC + .74; hop6(m, -1.75, 1.75, yb - .42, yb + .42, .26, .02, VANG_T); hop6(m, -1.62, 1.62, yb - .30, yb + .30, .30, .1, XANH)
thanh(m, (-1.35, yb, .38), (.75, yb, .38), .10, .12, GOT); hop6(m, .62, .92, yb - .17, yb + .17, .46, .30, DO_S); [thanh(m, (a, yb, .38), (b, yb, .38), .08, w, THEP) for a, b, w in ((.92, 1.12, .24), (1.12, 1.34, .16), (1.34, 1.48, .07))]

# ======================== mái và hai tầng trên ========================
mai_vang(m, R1 + 1.1, S1 / 2 + 1.1, H1 - .05, 1.9, noc=.60, cong=.55, z=zc, seed=3)
def tang(r, d, y0, y1, cua, w):
    hop6(m, -r, r, y0, y1, zc + d, zc - d, TDEN, TD_T); hop6(m, -r - .06, r + .06, y1 - .55, y1 - .30, zc + d + .10, zc - d - .1, VANG_T)
    for x in (-r + .22, r - .22): hop6(m, x - .30, x + .30, y0, y1, zc + d + .20, zc + d - .1, TD_S)
    for x in cua: cua_sang(m, x, y1 - 1.95, zc + d + .02, w, 1.05)
tang(R2, D2, Y2, H2, (-2.5, 0, 2.5), .56); mai_vang(m, R2 + 1.0, D2 + .95, H2 - .05, 1.6, noc=.56, cong=.5, z=zc, seed=5)
tang(R3, D3, Y3, H3, (-1.25, 1.25), .50); mai_vang(m, R3 + 1.0, D3 + 1.0, H3 - .05, 2.4, noc=.40, cong=.55, z=zc, seed=7)
yt = H3 + 2.6; thanh(m, (0, yt, zc), (0, yt + 1.5, zc), .14, .14, VANG); hop6(m, -.26, .26, yt + .2, yt + .5, zc + .26, zc - .26, VANG_S); [hop6(m, -w, w, yt + a, yt + b, zc + w * .5, zc - w * .5, THEP) for a, b, w in ((1.5, 1.75, .20), (1.75, 2.0, .13), (2.0, 2.25, .06))]

# ======================== sân lát đá và tường thấp ôm sân ========================
_qa(m, lat2(SAN_D, 2 * XD / U, ZS / U), (XT, .035, ZS), (XD, .035, ZS), (XD, .035, 0), (XT, .035, 0), (0, 1, 0))
_qa(m, lat2(toi(SAN_D, (1.12, 1.1, 1.08)), 3.4 / U, ZS / U), (-1.7, .045, ZS), (1.7, .045, ZS), (1.7, .045, 0), (-1.7, .045, 0), (0, 1, 0))
for s in (-1, 1): hop6(m, s * 1.8 - .10, s * 1.8 + .10, 0, .07, ZS, 1.4, TD_S)
hop6(m, XT, XD, 0, .07, ZS + .12, ZS - .12, TD_S)
def tuong_thap(x0, x1, z0, z1, h=1.0):                                                 # x0<x1, z0 nam, z1 bắc
    hop6(m, x0, x1, 0, h, z0, z1, TDEN); hop6(m, x0 - .08, x1 + .08, h, h + .2, z0 + .08, z1 - .08, TD_S); tuyet_phu(m, x0 - .08, x1 + .08, z0 + .08, z1 - .08, h + .2, .16)
def tru_den(x, z, h=1.75):
    hop6(m, x - .48, x + .48, 0, h, z + .48, z - .48, TDEN); hop6(m, x - .58, x + .58, 0, .4, z + .58, z - .58, TD_S); hop6(m, x - .60, x + .60, h, h + .22, z + .60, z - .60, TD_S); long_den(m, x, h + .22, z, .30)
XR_ = 31.2 - X0                                                                        # tường tây bắt vào góc rào của trại
tuong_thap(XR_, XT - .3, ZR + .28, ZR - .28); tuong_thap(XT - .28, XT + .28, ZR - .3, .1); tru_den(XT, ZR)
tuong_thap(XD - .28, XD + .28, ZN - .3, .1); tru_den(XD, ZR); tru_den(XD, ZN - .1)
m.save(OUT + 'thap_ngoai.obj'); at.im.save(OUT + 'bang_mau_thap.png'); print('thap_ngoai:', len(m.v) // 3, 'tam giac, atlas', at.cur)

# ======================== sửa cảnh ========================
c = open(CANH, encoding='utf8').read()
if 'name="ThapNgoai"' in c: print('canh da co thap, chi dung lai khoi'); raise SystemExit
def nut(ten): i = c.index(ten); i = c.rindex('\n[', 0, i + 1) + 1 if c[i] != '[' else i; j = c.find('\n[', i + 1); return i, (len(c) if j < 0 else j + 1)
def thay(cu, moi):
    global c
    assert c.count(cu) == 1, (c.count(cu), cu); c = c.replace(cu, moi)
def bo_vat(ten):                                                                       # bỏ một vật trong VatThe cùng các nút con
    global c
    c = re.sub(r'\[node name="' + ten + r'"[^\[]*', '', c); c = re.sub(r'\[node name="[^"]*"[^\]]*parent="VatThe/' + ten + r'"\][^\[]*(?:\[SubResource[^\[]*)?', '', c)
VAT = [(a, float(x), float(z)) for a, x, z in re.findall(r'\[node name="(\w+_\d+)" type="StaticBody3D" parent="VatThe"\]\nposition = Vector3\(([-\d.]+), [-\d.]+, ([-\d.]+)\)', c)]
DOI = {'cum_thong': (49.4, .4), 'tung_nho': (48.6, 1.6)}; n_bo = 0
for a, x, z in VAT:
    k = a.rsplit('_', 1)[0]
    if k.startswith('rao_') and abs(z + .9) < .05 and x > 31: bo_vat(a); n_bo += 1; continue
    if k in ('tung', 'tung_nho', 'tung_to', 'thong_to', 'cum_thong') and 31 < x < 51 and -13.8 < z < -1:
        if x > 44.5 and k in DOI: thay(f'[node name="{a}" type="StaticBody3D" parent="VatThe"]{NL}position = Vector3({x:.2f}, 0.00, {z:.2f})', f'[node name="{a}" type="StaticBody3D" parent="VatThe"]{NL}position = Vector3({DOI[k][0]:.2f}, 0.00, {z + DOI[k][1]:.2f})')       # cây mé đông: nhích ra ngoài tường
        else: bo_vat(a); n_bo += 1
    elif k == 'da_tuyet' and 32.5 < x < 34.5 and -10.5 < z < -8: thay(f'position = Vector3({x:.2f}, 0.00, {z:.2f})', f'position = Vector3(32.50, 0.00, {z:.2f})')
# ---- vật liệu, khối ----
thay('id="tex_mat_dt"]', f'id="tex_mat_dt"]{NL}[ext_resource type="ArrayMesh" path="{RES}thap_ngoai.obj" id="m_thap_ngoai"]{NL}[ext_resource type="Texture2D" path="{RES}bang_mau_thap.png" id="tex_mat_thap"]')
i, j = nut('[sub_resource type="ShaderMaterial" id="mat_dt"]'); c = c[:j] + c[i:j].replace('mat_dt', 'mat_thap') + c[j:]
thay('vat_lieu_phu = [SubResource("mat_dt")]', 'vat_lieu_phu = [SubResource("mat_dt"), SubResource("mat_thap")]' + f'{NL}vung_lui = Rect2(32.5, -4.5, 14, 10.5){NL}lui_them = 1.35')
# ---- va chạm: (x0, x1, z0, z1) theo gốc tháp ----
VC = [(-R1, -RC, -S1, .15), (RC, R1, -S1, .15), (-RC, RC, -S1, -SC), (-3.6, -2.15, 0, 1.35), (2.15, 3.6, 0, 1.35), (XR_ - .8, XT + .3, ZR - .4, ZR + .4), (XT - .4, XT + .4, 0, ZR), (XD - .4, XD + .4, 0, ZN + .4), (XT - .6, XT + .6, ZR - .6, ZR + .6), (XD - .6, XD + .6, ZR - .6, ZR + .6)]
i, j = nut('[node name="Ranh20" '); c = c[:i] + c[j:]; i, j = nut('[sub_resource type="BoxShape3D" id="ranh_20"]'); c = c[:i] + c[j:]
thay('id="ranh_21"]\nsize = Vector3(11.80, 2.50, 1.00)', 'id="ranh_21"]\nsize = Vector3(16.60, 2.50, 1.00)'); thay('position = Vector3(36.10, 1.25, 6.20)', 'position = Vector3(38.50, 1.25, 6.20)')
SR = [f'[sub_resource type="BoxShape3D" id="thap_{q}"]{NL}size = Vector3({b - a:.2f}, 4.00, {e - d:.2f})' for q, (a, b, d, e) in enumerate(VC)]
N_ = [f'[node name="ThapNgoai" type="StaticBody3D" parent="."]{NL}position = Vector3({X0:.2f}, 0, {Z0:.2f})', f'[node name="Hinh" type="MeshInstance3D" parent="ThapNgoai"]{NL}material_override = SubResource("mat_thap"){NL}mesh = ExtResource("m_thap_ngoai")']
N_ += [f'[node name="VaCham{q}" type="CollisionShape3D" parent="ThapNgoai"]{NL}position = Vector3({(a + b) / 2:.2f}, 2.00, {(d + e) / 2:.2f}){NL}shape = SubResource("thap_{q}")' for q, (a, b, d, e) in enumerate(VC)]
N_ += [f'[node name="{t}" type="OmniLight3D" parent="ThapNgoai"]{NL}position = Vector3({x:.2f}, {y:.2f}, {z:.2f}){NL}light_color = Color(1, 0.74, 0.42, 1){NL}light_energy = {e}{NL}omni_range = {r}' for t, x, y, z, e, r in (('DenCua', 0, 2.2, .5, 1.5, 5.5), ('DenTruTay', -2.85, 3.6, 1.7, .9, 4.0), ('DenTruDong', 2.85, 3.6, 1.7, .9, 4.0), ('DenSanTay', XT, 2.6, ZR + .5, .7, 4.0), ('DenSanDong', XD, 2.6, ZR + .5, .7, 4.0))]
# ---- rừng ngoài tường phía đông: máy quay giờ ra xa hơn, khỏi trống ----
CAY = [('cum_thong', 53.6, -12.2), ('thong_to', 54.0, -7.0), ('tung', 53.2, -2.4), ('tung_nho', 49.6, 3.0), ('cum_thong', 54.2, 3.2), ('da_tuyet', 49.2, 9.0), ('da_nho', 51.4, 6.6), ('tung', 53.4, 9.4), ('tung_to', 58.2, -10.4), ('thong_to', 58.6, -4.4), ('cum_thong', 59.0, 1.0),
       ('tung_to', 58.4, 6.4), ('bui_tuyet', 48.4, 6.2), ('tung', 50.2, 14.0), ('cum_thong', 54.8, 14.6), ('thong_to', 59.2, 12.0), ('tung', 50.8, 18.8), ('cum_thong', 55.4, 20.4), ('tung_to', 59.8, 17.6)]
N_ += ['[node name="CayDong" type="Node3D" parent="."]'] + [f'[node name="{k}_{q}" type="MeshInstance3D" parent="CayDong"]{NL}position = Vector3({x:.2f}, 0, {z:.2f}){NL}material_override = SubResource("mat_dt"){NL}mesh = ExtResource("m_{k}")' for q, (k, x, z) in enumerate(CAY)]
i = c.index('[node name="'); c = c[:i] + (NL + NL).join(SR) + NL + NL + c[i:]
i = c.index('[node name="Cong" type="Node3D" parent="."]'); c = c[:i] + (NL + NL).join(N_) + NL + NL + c[i:]
# ---- cổng: đứng trong cửa tháp, đi lên thì vào; từ tháp ra thì đứng trước cửa, nhìn xuống sân ----
thay('size = Vector3(1.6, 3, 5.6)', 'size = Vector3(3.4, 3, 1.4)'); i, j = nut('[node name="Dong" type="Area3D" parent="Cong"]'); g = c[i:j]
g = re.sub(r'position = .*', f'position = Vector3({X0:.2f}, 0, {Z0 - .75:.2f})', g); g = re.sub(r'vao = .*', 'vao = Vector3(0, 0, 3.6)', g); g = re.sub(r'huong_vao = .*', 'huong_vao = "xuong"', g); c = c[:i] + g + c[j:]
c = re.sub(r'gioi_han_max = Vector2\(38\.2, ', 'gioi_han_max = Vector2(45.6, ', c)
open(CANH, 'w', encoding='utf8', newline='\n').write(c); print('da dat thap, bo', n_bo, 'vat cu')
