"""Ban do Kim 02 - Bach Ngoc thanh: Kim Dien (theo anh chot gen_ai/ban_do/kim/y_tuong/kim_dien_chot.png).
   py tools/kim_kim_dien.py <thu-muc-project>
   19/12 lam lai (user: 'dat vat cho co, map be, cay be, nhieu loi'): dung nhu Trung Chau -
   san kin 40x40: Bac them cao (di len duoc) + dien mai vang, them keo rong cham 2 hanh lang;
   2 ben: hanh lang la KHOI 3D (mat tien cot do quay vao san, mai ngoi vang doc), chay tu them xuong lan can nam;
   san: hoa van to giua, su tu sat chan bac, 2 hang cot kiem ne hoa van, den vang;
   Nam: lan can noi 2 hanh lang + bac xuong Dai Tuyen Nguoi.  Ngoai bao: rung thong to, vach da, nui xa (camera khong thay cho trong)."""
import os, sys, math
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ban_do import U, T, DOC, bo_o, ghep_nen, Atlas, M, dai, dai_lap, rung, viet_canh, lat2, _qa, _tri, nha_khoi, phong_m, nha_gap, cau_thang, xoay_m

G = sys.argv[1]; KIM = G + '/gen_ai/ban_do/kim/'; VT = KIM + 'kim_dien/'; AI = VT + 'ai/'
OUT = G + '/canh/kim/kim_dien/'; os.makedirs(OUT, exist_ok=True)
RES = 'res://canh/kim/kim_dien/'; NL = '\n'
rng = np.random.default_rng(202)

W0, D0 = 54, 50                             # user 19/12: map be -> rong them
XH = 19.0
SAU = 3.6                                   # be sau hanh lang                                   # mat trong hanh lang (x = +-XH); hanh lang sau 4.5 ra ngoai
LAN_CAN_NAM = 16.0; CONG_NAM = (-2.8, 2.8)
HL = (-5.6, LAN_CAN_NAM)                    # hanh lang doc: tu chan them toi lan can nam (khong dam len them)
THEM = (-XH - SAU, XH + SAU, -13.4, -8.4)   # mat them: rong toi mep ngoai hanh lang
BAC = (-2.6, 2.6, -8.4, -3.0)               # bac lon giua (thap o phia nam)
TW, TH = round(W0 / (T * U)), round(D0 / (T * U))
cot = lambda x: int(round((x + W0 / 2) / (T * U))); hang = lambda z: int(round((z + D0 / 2) / (T * U)))
px = lambda x, z: (round((x + W0 / 2) / U), round((z + D0 / 2) / U))

# ---------------- mat dat: san lat da trong bao, ngoai la tuyet ----------------
V = np.ones((TH + 1, TW + 1), int)                                       # 0 da lat xam, 1 tuyet, 2 duong da sam (bo o cua Dai Tuyen Nguoi)
def vung(x0, x1, z0, z1, k=1): V[max(0, hang(z0)):hang(z1) + 1, max(0, cot(x0)):cot(x1) + 1] = k
vung(-XH + .2, XH - .2, THEM[3] - .4, LAN_CAN_NAM + .6, 0)                     # san
vung(-2.4, 2.4, BAC[3] - .2, D0 / 2, 2)                                      # dao giua: tu cong nam toi chan bac lon
for x_, z_ in ((-16.6, 14.2), (16.6, 14.2)):                              # tuyet don goc san (duoi bonsai)
    for i in range(TH + 1):
        for j in range(TW + 1):
            x, z = j * T * U - W0 / 2, i * T * U - D0 / 2
            if (x - x_) ** 2 + ((z - z_) * 1.3) ** 2 <= 2.2 ** 2: V[i, j] = 1
for _ in range(4):
    for i in range(TH):
        for j in range(TW):
            o = V[i:i + 2, j:j + 2]
            if (o == 1).any() and (o == 2).any(): o[o == 1] = 0
DTN = KIM + 'dai_tuyen_nguoi/ai2/'
def toi(im, k=(.92, .93, .96), xam=0.):
    a = np.array(im.convert('RGBA')).astype(float); a[..., :3] *= k
    if xam: L = a[..., :3] @ np.array([.3, .59, .11]); a[..., :3] = a[..., :3] * (1 - xam) + L[..., None] * xam
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))
BT, BD = bo_o(DTN + 'o_tuyet'), bo_o(DTN + 'o_duong')
DA = toi(BD[(0, 0, 0, 0)][0], (1.08, 1.08, 1.06), xam=.55); TUYET = toi(BT[(1, 1, 1, 1)][0])
nen = toi(ghep_nen(V, {1: BT, 2: BD}, rng), (1.06, 1.06, 1.04), xam=.55)
dn = ImageDraw.Draw(nen)
for xx in (-2.4, 2.4):                                                     # 2 duong chi vang vien dao giua
    X0, Z0 = px(xx, BAC[3]); X1, Z1 = px(xx, LAN_CAN_NAM + .4); dn.rectangle([X0 - 2, Z0, X0 + 1, Z1], fill=(214, 170, 60, 255))
hv = Image.open(AI + 'hoa_van.png').convert('RGBA'); hv = toi(hv.crop(hv.getbbox()), (.95, .95, .95)); hv = hv.resize((hv.width * 2, hv.height * 2), Image.NEAREST)
HV_Z = 6.4; X, Z = px(0, HV_Z); nen.alpha_composite(hv, (X - hv.width // 2, Z - hv.height // 2))   # hoa van to giua san
nen.save(OUT + 'nen.png'); TUYET.save(OUT + 'tuyet_ngoai.png')

# ---------------- vat the ----------------
def anh(k): im = Image.open(AI + k + '.png').convert('RGBA'); return im.crop(im.getbbox())
at = Atlas(4096); MH = {}
def tam(k, im, goc=90, la=0., vai=0., y0=0., y1=3.):
    m = M(at); dai(m, im, 0, im.height, 0, 0, goc)
    if la or vai: rung(m, la, vai, y0, y1)
    MH[k] = m
dien = Image.open(AI + 'dien.png').convert('RGBA').crop((0, 0, 400, 187)); dien = dien.crop(dien.getbbox())
m = M(at)                                                                  # dien: khoi kin that (user 19/12 'cai nay 3D chua')
DN = dien; px_x = lambda c: (c - DN.width / 2) * U                         # cot anh -> x
BEN_D = DN.crop((150, 95, 174, 135)); HOI = DN.crop((150, 64, 174, 74)); MAU_SAU = toi(BEN_D, (.7, .7, .75))
NGOI_D = toi(DN.crop((150, 24, 190, 40)), (.9, .88, .86))                     # ngoi cat tu chinh anh dien (cung mau)
def hop(x0, x1, y0, y1, z0, z1, tex):                                      # 2 hong + mat sau + nap tren (mat truoc la anh)
    for xx, s_ in ((x0, -1), (x1, 1)):
        t = lat2(tex, (z0 - z1) / U, (y1 - y0) * .839 / U)
        if s_ > 0: _qa(m, t, (xx, y0, z0), (xx, y0, z1), (xx, y1, z1), (xx, y1, z0), (1, 0, 0))
        else: _qa(m, t, (xx, y0, z1), (xx, y0, z0), (xx, y1, z0), (xx, y1, z1), (-1, 0, 0))
    _qa(m, lat2(tex, (x1 - x0) / U, (y1 - y0) * .839 / U), (x1, y0, z1), (x0, y0, z1), (x0, y1, z1), (x1, y1, z1), (0, 0, -1))
def mai(c0, c1, r0, r1, ye, ze, zsau, goc=42, hoi_x=None):                 # mai truoc = anh (1:1), mai sau ngoi, 2 dau hoi
    yt, zt = dai(m, DN, r0, r1, ye, ze, goc, c0, c1)
    xa, xb = px_x(c0), px_x(c1)
    _qa(m, lat2(NGOI_D, (xb - xa) / U, math.hypot(yt - ye, zt - zsau) / U), (xb, ye, zsau), (xa, ye, zsau), (xa, yt, zt), (xb, yt, zt), (0, .7, -.7))
    for xx in (hoi_x or (xa + .05, xb - .05)):                             # dau hoi tam giac do duoi mai
        ax, ay = at.patch(HOI); uv = [(ax + 1, ay + 9), (ax + 12, ay + 1), (ax + 23, ay + 9)]
        _tri(m, [(xx, ye, ze), (xx, yt, zt), (xx, ye, zsau)], uv, (1 if xx > 0 else -1, 0, 0))
        _tri(m, [(xx, ye, zsau), (xx, yt, zt), (xx, ye, ze)], uv[::-1], (1 if xx > 0 else -1, 0, 0))
    return yt, zt
RX = .35
# -- tang duoi: mat tien hang 86..156 (cot 77..290), than sau 5.6
DL = 5.6; HL_ = (156 - 86) * U / .839
dai(m, DN, 86, 156, 0, 0, 90, 77, 290); hop(px_x(77), px_x(290), 0, HL_, 0, -DL, BEN_D)
ys, zs = mai(50, 317, 62, 86, HL_ + .1, RX, -DL - RX, goc=34, hoi_x=(px_x(52), px_x(315)))   # mai duoi (vay) vong ra sau
_qa(m, lat2(NGOI_D, (px_x(317) - px_x(50)) / U, 40), (px_x(50), ys, zs), (px_x(317), ys, zs), (px_x(317), ys, -DL + 1.2), (px_x(50), ys, -DL + 1.2), (0, 1, 0))
# -- tang tren: dai xa hang 52..62 (cot 97..267) dung tren mai duoi, than lui 3.6, mai tren hang 0..52 (cot 73..293)
HU = (62 - 52) * U / .839; DU = 3.6
dai(m, DN, 52, 62, ys, zs, 90, 97, 267); hop(px_x(97), px_x(267), ys, ys + HU, zs, zs - DU, MAU_SAU)
mai(73, 293, 0, 52, ys + HU + .05, zs + RX, zs - DU - RX, goc=44, hoi_x=(px_x(99), px_x(265)))
# -- 2 canh: tuong hang 115..156, mai hang 78..115
HW = (156 - 115) * U / .839; DW = 3.4
for c0, c1, w0, w1 in ((0, 78, 17, 78), (289, 366, 289, 346)):
    dai(m, DN, 115, 156, 0, 0, 90, c0, c1); hop(px_x(w0), px_x(w1), 0, HW, 0, -DW, BEN_D)
    mai(c0, c1, 78, 115, HW + .1, RX, -DW - RX, goc=40, hoi_x=(px_x(w0) + .05, px_x(w1) - .05))
MH['dien'] = m
def khoi(k, R, st, tl=1., la=0., k2=None):                                  # vat 'thoi phong' 3D (nhu cay Trung Chau)
    m = M(at); im = anh(k)
    phong_m(m, im, R, st); m.v = [np.asarray(v_) * tl for v_ in m.v]             # thu nho bang dinh, giu nguyen net pixel
    if la: rung(m, la=la, y0=1.0 * tl, y1=im.height * U * DOC * tl)
    MH[k2 or k] = m
for k, R in (('cot_kiem', 4), ('su_tu', 6), ('den_vang', 4)): khoi(k, R, 2)
khoi('vach_da', 10, 3)
for k in ('thong_to', 'cum_thong', 'bonsai_to'): khoi(k, 24, 4, la=.45)
khoi('bonsai_to', 20, 3, tl=.62, la=.45, k2='bonsai_nho'); khoi('vach_da', 8, 3, tl=.55, k2='vach_nho')
cx = anh('co_xam'); m = M(at); dai(m, cx, 0, cx.height, 0, 0, 90); rung(m, vai=.25, y0=0, y1=cx.height * U * DOC); MH['co_xam'] = m
# vach them: lan can (hang 0..22) + than tuong lap 2 lan -> them cao CAO
VT_ = anh('vach_them'); LC = VT_.crop((0, 0, VT_.width, 22)); THAN = VT_.crop((0, 22, VT_.width, VT_.height))
VACH = Image.new('RGBA', (VT_.width, 22 + 2 * THAN.height)); VACH.paste(LC, (0, 0)); VACH.paste(THAN, (0, 22)); VACH.paste(THAN, (0, 22 + THAN.height))
CAO = 2 * THAN.height * U * DOC
x0, x1, z0, z1 = THEM
m = M(at)
for a_, b_ in ((x0, BAC[0]), (BAC[1], x1)): dai_lap(m, VACH, a_, b_, 0, z1)
w_, d_ = round((x1 - x0) / U), round((z1 - z0 + 3.0) / U)                 # mat them (lan vao duoi chan dien 3 don vi)
mat = Image.new('RGBA', (w_, d_))
for yy in range(0, d_, DA.height):
    for xx in range(0, w_, DA.width): mat.paste(DA, (xx, yy))
ax, ay = at.patch(mat); zb = z0 - 3.0
m.quad((x0, CAO, z1), (x1, CAO, z1), (x1, CAO, zb), (x0, CAO, zb), (ax + .02, ay + .02, ax + w_ - .02, ay + d_ - .02), (0, 1, 0))
i0 = len(m.v)                                                              # bac lon: cau thang 3D that (user: bac phai 3D), ma cam thach mu vang
cau_thang(m, BAC[1] - BAC[0], CAO, BAC[3] - BAC[2], toi(DA, (1.12, 1.12, 1.12)), toi(DA, (.55, .57, .64)), THAN, Image.new('RGBA', (8, 8), (214, 170, 60, 255)), w_ma=.5, h_ma=.35, h_bac=.22)
xoay_m(m, 0, (BAC[0] + BAC[1]) / 2, BAC[3], i0)
for xx, s_ in ((x0, -1), (x1, 1)):                                        # 2 vach hong them
    t = lat2(THAN, (z1 - zb) / U, CAO * .839 / U)
    if s_ > 0: _qa(m, t, (xx, 0, z1), (xx, 0, zb), (xx, CAO, zb), (xx, CAO, z1), (1, 0, 0))
    else: _qa(m, t, (xx, 0, zb), (xx, 0, z1), (xx, CAO, z1), (xx, CAO, zb), (-1, 0, 0))
MH['them'] = m
# ---- hanh lang: nha khoi that (ban_do.nha_khoi: mai 4 doc, bo noc, diem mai) - 2 doc ben san (xoay 90) + 2 ngang tren them ----
MAT = anh('mat_hl'); NGOI = toi(anh('ngoi'), (.95, .93, .9)); BEN = MAT.crop((40, 0, 64, MAT.height))
VIEN = MAT.crop((0, 0, MAT.width, 7)); NOC = toi(MAT.crop((0, 0, 96, 6)), (.8, .7, .5))
def xoay(m, goc, dx, dz):                                                  # xoay quanh truc y (90: mat tien +z -> +x), roi doi cho
    c_, s_ = round(math.cos(math.radians(goc))), round(math.sin(math.radians(goc)))
    m.v = [np.array((q[0] * c_ + q[2] * s_ + dx, q[1], -q[0] * s_ + q[2] * c_ + dz)) for q in m.v]
    m.n = [(n_[0] * c_ + n_[2] * s_, n_[1], -n_[0] * s_ + n_[2] * c_) for n_ in m.n]
L = HL[1] - HL[0]
for s, k in ((-1, 'hl_tay'), (1, 'hl_dong')):
    m = M(at); nha_khoi(m, lat2(MAT, L / U, MAT.height), BEN, NGOI, NOC, VIEN, D=SAU, RX=.5, RH=1.3)
    xoay(m, -90 * s, s * XH, (HL[0] + HL[1]) / 2); MH[k] = m
WS = XH + SAU - 7.9                                                              # hanh lang ngang tren them: tu mep dien toi goc
for s, k in ((-1, 'hn_tay'), (1, 'hn_dong')):
    m = M(at); nha_khoi(m, MAT.crop((0, 0, round(WS / U), MAT.height)), BEN, NGOI, NOC, VIEN, D=2.6, RX=.5, RH=1.1)
    xoay(m, 0, s * (7.9 + WS / 2), z0 + 1.6); MH[k] = m
m = M(at)                                                                  # lan can nam noi 2 hanh lang
for a_, b_ in ((-XH, CONG_NAM[0]), (CONG_NAM[1], XH)): dai_lap(m, LC, a_, b_, 0, 0)
MH['lan_can'] = m
for k, m in MH.items(): m.save(OUT + f'{k}.obj')
at.im.save(OUT + 'bang_mau.png')

# ---------------- dat vat ----------------
P = []
def add(k, x, z, y=0., q=0.): P.append((k, x, y, z, q))
add('them', 0, 0); add('dien', 0, z0 - .2, CAO); add('lan_can', 0, LAN_CAN_NAM + .4); add('hl_tay', 0, 0); add('hl_dong', 0, 0); add('hn_tay', 0, 0, CAO); add('hn_dong', 0, 0, CAO)
for x_ in (-17.4, -13.4, -9.6, -5.4, 5.4, 9.6, 13.4, 17.4): add('co_xam', x_, z1 + .06, -1.7)
for sx in (-1, 1):
    add('su_tu', sx * 4.1, BAC[3] - .2)                                    # su tu sat chan bac
    add('den_vang', sx * 6.6, BAC[3] - .4)
    add('cot_kiem', sx * 8.6, 2.6); add('cot_kiem', sx * 12.4, 8.0); add('cot_kiem', sx * 15.6, 1.2)   # 3 cot kiem moi ben, ne hoa van
    add('den_vang', sx * 4.4, LAN_CAN_NAM - .7); add('den_vang', sx * 7.0, z1 - .9, CAO); add('den_vang', sx * 15.0, z1 - .9, CAO)
    add('den_vang', sx * 10.4, LAN_CAN_NAM - .7); add('den_vang', sx * 17.6, -4.6); add('den_vang', sx * 20.8, -7.2)
    add('bonsai_to', sx * 16.6, 14.0)                                       # bonsai to 2 goc nam san
    # ngoai bao: sau dien/them + ngoai hanh lang + phia nam (vat thap gan san)
    for i, x_ in enumerate((10.4, 15.6, 21.0, 26.4)): add('thong_to' if i % 2 == 0 else 'cum_thong', sx * x_, -17.6 - (i % 2) * 1.4)
    for i, z_ in enumerate(np.arange(-12.0, 23.0, 4.0)):
        add('thong_to' if i % 2 == 0 else 'cum_thong', sx * (25.4 + rng.uniform(-.6, .6)), z_ + rng.uniform(-.5, .5))
        add('cum_thong' if i % 2 == 0 else 'thong_to', sx * (30.2 + rng.uniform(-.8, .8)), z_ + 2.0 + rng.uniform(-.5, .5))
    add('bonsai_nho', sx * 5.0, LAN_CAN_NAM + 2.0); add('vach_nho', sx * 10.6, LAN_CAN_NAM + 3.6); add('bonsai_nho', sx * 16.0, LAN_CAN_NAM + 2.4)
    add('cum_thong', sx * 21.0, 25.0); add('cum_thong', sx * 13.0, 26.6); add('vach_da', sx * 8.6, 28.4)
mesh = {k: RES + f'{k}.obj' for k in MH}
HV = dict(dien=[(15.6, 2.0, 0, -1.2)], cot_kiem=[(1.2, 1.0, 0, -.3)], su_tu=[(2.4, 1.2, 0, -.4)], den_vang=[(.8, .7, 0, -.2)],
          bonsai_to=[(2.6, 1.2, 0, -.4)], bonsai_nho=[(1.6, .8, 0, -.3)], vach_nho=[(3.2, 1.2, 0, -.3)], thong_to=[(1.6, 1.2, 0, -.3)], cum_thong=[(4.0, 2.0, 0, -.6)], vach_da=[(6.0, 2.0, 0, -.6)])
n = viet_canh(G, 'KimDien', RES + 'nen.png', W0, D0, spawn=(0.0, 13.0), gioi_min=(-XH + .6, z0 + .6), gioi_max=(XH - .6, LAN_CAN_NAM - .3),
              quai=False, cam_z=13.0 + 30.2, vat=P, mesh=mesh, vat_lieu={'mat_kd': (RES + 'bang_mau.png', list(MH))}, hop_va_cham=HV,
              den=('den_vang',), out=OUT + 'kim_dien.tscn')
c = open(OUT + 'kim_dien.tscn', encoding='utf8').read()
ER, SR, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
for s_, i_ in (('mat_cao', 's_cao'), ('tuyet_roi', 's_tuyet'), ('nguoi_cho', 's_nguoi'), ('cong_canh', 's_cong')): ext('Script', f'res://canh/{s_}.gd', i_)
ext('Texture2D', RES + 'tuyet_ngoai.png', 't_tuyet')
Image.open(AI + 'nui.png').convert('RGB').save(OUT + 'nui.png'); ext('Texture2D', RES + 'nui.png', 't_nui')
def r2(a, b, c_, e): return f'Rect2({a:g}, {c_:g}, {b - a:g}, {e - c_:g})'
N_.append(f'[node name="MatThem" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}mat = {r2(x0, x1, z0, z1)}{NL}cao = {CAO:.3f}{NL}'
          f'bac = Array[Rect2]([{r2(*BAC)}]){NL}phia_thap = PackedStringArray("nam")')
RANH = []
def ranh(a, b, c_, e): RANH.append(((b - a), (e - c_), (a + b) / 2, (c_ + e) / 2))
t_ = .3
ranh(x0, BAC[0], z1, z1 + t_); ranh(BAC[1], x1, z1, z1 + t_)                     # mep truoc them (tru bac)
ranh(BAC[0] - .5, BAC[0], BAC[2], BAC[3]); ranh(BAC[1], BAC[1] + .5, BAC[2], BAC[3])   # vin bac
ranh(-XH, CONG_NAM[0], LAN_CAN_NAM, LAN_CAN_NAM + .8); ranh(CONG_NAM[1], XH, LAN_CAN_NAM, LAN_CAN_NAM + .8)
ranh(-XH - SAU, -XH, HL[0], HL[1]); ranh(XH, XH + SAU, HL[0], HL[1])            # 2 hanh lang
N_.append('[node name="Ranh" type="StaticBody3D" parent="."]')
for i, (w, d, cx_, cz) in enumerate(RANH):
    SR.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, 2.5, {d:.2f})')
    N_.append(f'[node name="Ranh{i}" type="CollisionShape3D" parent="Ranh"]{NL}position = Vector3({cx_:.2f}, 1.25, {cz:.2f}){NL}shape = SubResource("ranh_{i}")')
N_.append(f'[node name="TuyetRoi" type="Node3D" parent="." node_paths=PackedStringArray("muc_tieu")]{NL}script = ExtResource("s_tuyet"){NL}muc_tieu = NodePath("../NhanVat"){NL}so_hat = 450')
SR.append(f'[sub_resource type="StandardMaterial3D" id="m_tuyet"]{NL}albedo_texture = ExtResource("t_tuyet"){NL}texture_filter = 0{NL}roughness = 1.0{NL}uv1_scale = Vector3(75, 46, 1)')
SR.append(f'[sub_resource type="PlaneMesh" id="q_tuyet"]{NL}material = SubResource("m_tuyet"){NL}size = Vector2(200, 122)')
N_.append(f'[node name="TuyetNgoai" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, -0.06, 0){NL}cast_shadow = 0{NL}mesh = SubResource("q_tuyet")')
SR.append(f'[sub_resource type="StandardMaterial3D" id="m_nui"]{NL}shading_mode = 0{NL}albedo_texture = ExtResource("t_nui"){NL}texture_filter = 0')
SR.append(f'[sub_resource type="QuadMesh" id="q_nui"]{NL}material = SubResource("m_nui"){NL}size = Vector2(130, 52)')
N_.append(f'[node name="NuiXa" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, 13, -46){NL}cast_shadow = 0{NL}mesh = SubResource("q_nui")')
NGUOI = [('GacDien0', 'linh_tuan', (-2.2, z0 + .9), 'huong_dung = "xuong"', CAO), ('GacDien1', 'linh_tuan', (2.2, z0 + .9), 'huong_dung = "xuong"', CAO),
         ('GacBac0', 'linh_tuan', (-2.0, BAC[3] + 1.0), 'huong_dung = "xuong"', 0), ('GacBac1', 'linh_tuan', (2.0, BAC[3] + 1.0), 'huong_dung = "xuong"', 0),
         ('QuanVan', 'thu_sinh', [(-6.0, 13.4, 6, 'len'), (6.0, 13.4, 5, 'len')], 'toc = 0.8', 0),
         ('LinhTuan', 'linh_tuan', [(-17.4, -4.0, 5, 'phai'), (-17.4, 13.0, 4, 'phai'), (17.4, 13.0, 5, 'trai'), (17.4, -4.0, 4, 'trai')], 'toc = 1.0', 0),
         ('DoanTruongKiem', 'co_thanh_loan', (5.2, 3.6), 'huong_dung = "xuong"\nrieng = 0.4\nnhip = 6.0', 0),
         ('DoanTruongThuong', 'thiet_hoanh', (-5.2, 3.6), 'huong_dung = "xuong"\nrieng = 0.4\nnhip = 7.0', 0)]
def v3(ds): return 'PackedVector3Array(' + ', '.join(f'{x:g}, 0, {z:g}' for x, z in ds) + ')'
for ten, a, cho, them, y_ in NGUOI:
    ta = ext('Texture2D', f'res://canh/nguoi/{a}.png', f'n_{ten}'); tk = ext('Texture2D', f'res://canh/nguoi/{a}_khoi.png', f'k_{ten}')
    vt = (f'position = Vector3({cho[0]:g}, {y_:.3f}, {cho[1]:g}){NL}' if isinstance(cho, tuple) else
          f'duong = {v3([d[:2] for d in cho])}{NL}dung_tai = PackedFloat32Array({", ".join(str(d[2]) for d in cho)}){NL}nhin_tai = PackedStringArray({", ".join(chr(34) + d[3] + chr(34) for d in cho)}){NL}')
    N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_nguoi"){NL}{vt}anh = ExtResource("{ta}"){NL}khoi = ExtResource("{tk}"){NL}{them}')
N_.append('[node name="Cong" type="Node3D" parent="."]')
SR.append(f'[sub_resource type="BoxShape3D" id="hop_cong_Nam"]{NL}size = Vector3(4, 3, 1.6)')
N_.append(f'[node name="Nam" type="Area3D" parent="Cong"]{NL}position = Vector3(0, 0, {LAN_CAN_NAM - .6:g}){NL}collision_layer = 0{NL}collision_mask = 2{NL}'
          f'script = ExtResource("s_cong"){NL}toi = "res://canh/kim/dai_tuyen_nguoi/dai_tuyen_nguoi.tscn"{NL}cong_den = "Bac"{NL}vao = Vector3(0, 0, -2.4){NL}huong_vao = "len"')
N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/Nam"]{NL}position = Vector3(0, 1.5, 0){NL}shape = SubResource("hop_cong_Nam")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1)
nd = c.index('[node '); c = c[:nd] + (NL + NL).join(SR) + NL + NL + c[nd:]
c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
c = c.replace('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.62, 0.7, 0.8, 1)')
c = c.replace('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.74, 0.8, 0.9, 1)')
c = c.replace('light_color = Color(1, 0.92, 0.78, 1)', 'light_color = Color(1, 0.95, 0.86, 1)')
c = c.replace('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\nco_buom = false\n\n[node name="ChienDau"', 1)
c = c.replace('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 60.0').replace('directional_shadow_max_distance = 70.0', 'directional_shadow_max_distance = 100.0')
open(OUT + 'kim_dien.tscn', 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat,', len(RANH), 'ranh, CAO', round(CAO, 2))
