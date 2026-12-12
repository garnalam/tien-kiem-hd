"""Dung ban do Trung Chau thanh (2.5D) tu nguon kho xxlyz3/001 da qua PixelLab.
   python tools/trung_chau.py <thu-muc-project> [anh-xem-truoc.png]
   Vao: gen_ai/ban_do/trung_chau/{o_nen,vat_moi}  ->  Ra: canh/trung_chau/{nen.png,bang_mau.png,*.obj,trung_chau.tscn}
   24 px = 1 don vi; mat dung nhan 1/0.839 (camera nghieng 33 do) de pixel tren man hinh giu 1:1."""
import sys, os, json, math, re
import numpy as np
from PIL import Image
G = sys.argv[1]; NG = G + '/gen_ai/ban_do/trung_chau/'; OUT = G + '/canh/trung_chau/'; os.makedirs(OUT, exist_ok=True)
U = 1 / 24; DOC = 1 / .839; pi = math.pi
rng = np.random.default_rng(5)

# ---------------- mat dat: ghep o Wang tu 2 bo o PixelLab ----------------
TW, TH, T = 36, 30, 32                     # 36x30 o x 32px = 1152x960 px = 48x40 don vi
def bo_o(n):
    m = json.load(open(NG + f'o_nen/{n}.json', encoding='utf8')); im = Image.open(NG + f'o_nen/{n}.png').convert('RGB')
    d = {}
    for t in m['tileset_data']['tiles']:
        c = t['corners']; b = t['bounding_box']
        k = tuple(int(c[q] == 'upper') for q in ('NW', 'NE', 'SW', 'SE'))
        d.setdefault(k, []).append(im.crop((b['x'], b['y'], b['x'] + b['width'], b['y'] + b['height'])))
    return d
CO, DUONG = bo_o('co'), bo_o('duong')
V = np.zeros((TH + 1, TW + 1), int)        # dinh: 0 da lat, 1 co cat, 2 duong da toi
def vung(x0, x1, y0, y1, k): V[y0:y1 + 1, x0:x1 + 1] = k
vung(16, 20, 0, TH, 2); vung(0, TW, 9, 11, 2)                       # truc doc ra cong + duong ngang
vung(2, 9, 13, 18, 1); vung(23, 29, 13, 18, 1); vung(30, 34, 15, 21, 1); vung(4, 12, 20, 24, 1)
nen = Image.new('RGB', (TW * T, TH * T))
for r in range(TH):
    for c in range(TW):
        g = (V[r, c], V[r, c + 1], V[r + 1, c], V[r + 1, c + 1]); assert not (1 in g and 2 in g), (r, c)
        bo = DUONG if 2 in g else CO
        k = tuple(int(v > 0) for v in g); nen.paste(bo[k][rng.integers(len(bo[k]))], (c * T, r * T))
nen.save(OUT + 'nen.png')
W0, D0 = TW * T * U, TH * T * U            # 48 x 40
X = lambda vx: -W0 / 2 + vx * T * U; Z = lambda vy: -D0 / 2 + vy * T * U

# ---------------- anh vat the: lam sach ----------------
def anh(k): return Image.open(NG + f'vat_moi/{k}.png').convert('RGBA')
nha = np.array(anh('nha_hang'))
for x0, x1, y0 in ((0, 40, 136), (164, 206, 157)):                   # den da lac + chu loi: lay doi xung ben kia
    nha[y0:, x0:x1] = nha[y0:, nha.shape[1] - x1:nha.shape[1] - x0][:, ::-1]
nha = Image.fromarray(nha)
cong = np.array(Image.open(NG + 'vat_moi/cong_thanh_tach.png').convert('RGBA'))
cong[40:92, 308:, 3] = 0; cong[116:, :14, 3] = 0; cong[116:, 322:, 3] = 0; cong[194:, :26, 3] = 0; cong[194:, 308:, 3] = 0
cong = Image.fromarray(cong)
tuong = anh('tuong').crop((0, 8, 360, 80))

# ---------------- bang mau + luoi ----------------
AT = 1024; atlas = Image.new('RGBA', (AT, AT)); cur = [0, 0, 0]
def patch(im):
    w, h = im.size
    if cur[0] + w + 2 > AT: cur[0] = 0; cur[1] += cur[2] + 2; cur[2] = 0
    x, y = cur[0], cur[1]; assert y + h < AT, 'day atlas'
    atlas.paste(im, (x, y)); cur[0] += w + 2; cur[2] = max(cur[2], h); return (x, y)
class M:
    def __init__(s): s.v = []; s.t = []; s.n = []
    def quad(s, bl, br, tr, tl, uv, n):
        """uv = (x0,y0,x1,y1) pixel trong atlas; bl..tl theo chieu kim nguoc nhin tu phia n"""
        x0, y0, x1, y1 = uv; t = [(x0, y1), (x1, y1), (x1, y0), (x0, y0)]; p = [np.asarray(q, float) for q in (bl, br, tr, tl)]
        for i in (0, 1, 2, 0, 2, 3): s.v.append(p[i]); s.t.append(t[i]); s.n.append(n)
    def save(s, k):
        with open(OUT + f'{k}.obj', 'w', newline='\n') as o:
            for p in s.v: o.write('v %.4f %.4f %.4f 0 0 0\n' % tuple(p))
            for t in s.t: o.write('vt %.6f %.6f\n' % (t[0] / AT, 1 - t[1] / AT))
            for n in s.n: o.write('vn %.3f %.3f %.3f\n' % tuple(n))
            for i in range(1, len(s.v) + 1, 3): o.write('f ' + ' '.join(f'{j}/{j}/{j}' for j in (i, i + 1, i + 2)) + '\n')
def dai(m, im, r0, r1, y0, z0, goc=90, c0=0, c1=None, x=0.):
    """dai anh (hang r0..r1, cot c0..c1) dung tu (y0,z0); goc 90 = thang dung, nho hon = nga ve sau.
       Do dai chon sao cho len man hinh dung 1 px anh = 1 px nen. Tra ve (y,z) mep tren."""
    c1 = c1 or im.width; ax, ay = patch(im.crop((c0, r0, c1, r1))); w = (c1 - c0) * U; h = r1 - r0
    th = math.radians(goc); L = h * U / (.839 * math.sin(th) + .545 * math.cos(th))
    y1, z1 = y0 + L * math.sin(th), z0 - L * math.cos(th); xa = x + (c0 - im.width / 2) * U
    n = (0, math.cos(th), math.sin(th))
    m.quad((xa, y0, z0), (xa + w, y0, z0), (xa + w, y1, z1), (xa, y1, z1), (ax + .02, ay + .02, ax + c1 - c0 - .02, ay + h - .02), n)
    return y1, z1
def hop(m, im, cr, x0, x1, y0, y1, z0, z1):
    """tuong ben/sau bang manh anh cr (cot,hang,cot,hang) lap lai theo pixel"""
    ax, ay = patch(im.crop(cr)); pw, ph = cr[2] - cr[0], cr[3] - cr[1]
    def mat(a, b, n, dai_):
        k = max(1, round(dai_ / (pw * U)));
        for i in range(k):
            p, q = a + (b - a) * i / k, a + (b - a) * (i + 1) / k
            m.quad((p[0], y0, p[1]), (q[0], y0, q[1]), (q[0], y1, q[1]), (p[0], y1, p[1]), (ax, ay, ax + pw, ay + ph), n)
    A, B, C, D = np.array([x0, z0]), np.array([x1, z0]), np.array([x1, z1]), np.array([x0, z1])
    mat(B, C, (1, 0, 0), abs(z1 - z0)); mat(D, A, (-1, 0, 0), abs(z1 - z0)); mat(C, D, (0, 0, -1), x1 - x0)

MH, VC = {}, {}                             # mo hinh, va cham (w, d, z tam)
m = M(); hf = 59 * U * DOC                  # nha hang: mat tien 105..164 dung, mai 0..105 nga 40 do
y, z = dai(m, nha, 105, 164, 0, 0); dai(m, nha, 0, 105, y, z, 40)
hop(m, nha, (100, 112, 124, 150), -4.4, 4.4, 0, hf, -.02, -3.3); MH['nha_hang'] = m; VC['nha_hang'] = (8.8, 3.3, -1.65)
m = M(); y, z = dai(m, cong, 160, 216, 0, 0); dai(m, cong, 0, 160, y, z, 62); MH['cong_thanh'] = m
m = M()                                     # tuong thanh: mat da + diem ngoi dung, mui ngoi tren nga 30 do
for x0, x1 in ((-24., -6.6), (6.6, 24.)):
    x = x0
    while x < x1 - .01:
        w = min(15., x1 - x); c1 = round(w * 24); xc = x + 7.5
        y, z = dai(m, tuong, 22, 72, 0, 0, 90, 0, c1, xc); dai(m, tuong, 0, 22, y, z, 30, 0, c1, xc); x += w
MH['tuong'] = m
for k, goc in (('cot_den', 90), ('gia_vu_khi', 84), ('ban_tra', 72), ('xe_hang', 80)):
    m = M(); im = anh('cot_den_2' if k == 'cot_den' else k); dai(m, im, 0, im.height, 0, 0, goc); MH[k] = m   # cot den cat lai du 2 long den
VC.update(cot_den=(.6, .5, -.1), gia_vu_khi=(2.6, .5, -.1), ban_tra=(3.6, .9, -.3), xe_hang=(3.6, 1.2, -.3))
for k, mm in MH.items(): mm.save(k)
atlas.save(OUT + 'bang_mau.png'); print('atlas dung', cur[1] + cur[2], 'px')

# ---------------- xep vat ----------------
P = []
def add(k, x, z, q=0.): P.append((k, x, z, q))
for s in (-1, 1): add('nha_hang', s * 13.5, -10.8)
add('cong_thanh', 0, -16.4); add('tuong', 0, -16.4)      # do cao dat phia bac: camera nhin tu nam nen khong che
for x, z in ((-6, -9.3), (6, -9.3), (-20, -4.2), (20, -4.2), (-4.4, 6.2), (4.4, 6.2), (-4.2, -14.2), (4.2, -14.2)): add('cot_den', x, z)
add('gia_vu_khi', -10.4, -2.2); add('gia_vu_khi', -6.9, -2.2)
add('ban_tra', 10.6, 1.2); add('ban_tra', -14.2, 9.6); add('ban_tra', 7.6, -12.6)
add('xe_hang', -19.5, 10.6); add('xe_hang', 18.6, -1.8); add('xe_hang', 9.5, 10.4)
add('sap_hang', -16.6, 0.2, 8); add('hang_vai', 19.5, 4.4, -10); add('sap_hang', -9.2, 9.2, -6)
for x, z in ((-21.4, 2.8), (-9.6, 11.2), (21.6, 7.6), (7.4, 2.6)): add('bui' if x > 0 else 'hoa_do', x, z)
for z, n in ((-18.2, 0), (-19.6, 1)):                         # rung sau tuong thanh
    x = -23 + n * 1.5
    while x < 23.5:
        add(['thong', 'phong', 'cay_co'][int(rng.integers(3))], x + rng.uniform(-.4, .4), z + rng.uniform(-.4, .4), rng.uniform(-25, 25))
        x += 3.1
for s in (-1, 1):
    for z in np.arange(-15, 16, 3.3): add('thong' if rng.random() < .6 else 'phong', s * (22.9 + rng.uniform(-.3, .3)), z + rng.uniform(-.4, .4), rng.uniform(-25, 25))
x = -21.5                                                     # bo nam: bui hoa thap + cay
while x < 22:
    if abs(x) > 3: add(['bui', 'hoa_do'][int(rng.integers(2))], x + rng.uniform(-.3, .3), 16.4 + rng.uniform(-.3, .3))
    add(['thong', 'phong', 'cay_co'][int(rng.integers(3))], x + 1.5 + rng.uniform(-.4, .4), 18.6 + rng.uniform(-.4, .4), rng.uniform(-25, 25)); x += 3.2
MOI = ['nha_hang', 'cong_thanh', 'tuong', 'cot_den', 'gia_vu_khi', 'ban_tra', 'xe_hang']
CU = dict(sap_hang=(3, 1.8, -.6), hang_vai=(3, 1.5, -.6), thong=(.8, .8, 0), phong=(.8, .8, 0), cay_co=(1.4, 1.4, 0), bui=(1.1, .9, 0), hoa_do=(1.5, .9, 0))
VC.update(CU)

# ---------------- canh .tscn (khung lay tu main.tscn) ----------------
s = open(G + '/main.tscn', encoding='utf8').read(); s = s[:s.index('[node name="VatThe"')]
s = re.sub(r'^\[gd_scene[^\]]*\]', '[gd_scene format=3]', s)
s = s.replace('script = ExtResource("cd")\n', 'script = ExtResource("cd")\nco_quai = false\n', 1)   # map trong thanh: khong tha quai
s = s.replace('res://canh/khong_khi/nen_hoa.png', 'res://canh/trung_chau/nen.png').replace('size = Vector2(60, 52)', f'size = Vector2({W0:g}, {D0:g})')
s = s.replace('[node name="Main" type="Node3D"]', '[node name="TrungChau" type="Node3D"]')
s = s.replace('[node name="MatDat" type="MeshInstance3D" parent="."]\nposition = Vector3(0, 0, -2)', '[node name="MatDat" type="MeshInstance3D" parent="."]')
s = s.replace('[node name="NhanVat" parent="." instance=ExtResource("nv")]\nposition = Vector3(0, 0, 1)',
              '[node name="NhanVat" parent="." instance=ExtResource("nv")]\nposition = Vector3(0, 0, 2)\ngioi_han_min = Vector2(-21.5, -15.2)\ngioi_han_max = Vector2(21.5, 15)')
s = s.replace('position = Vector3(0, 20.4, 31.2)', 'position = Vector3(0, 20.4, 32.2)')
s = s.replace('vat_lieu = SubResource("mat_khoi")', 'vat_lieu = SubResource("mat_khoi")\nvat_lieu_phu = [SubResource("mat_tc")]')
s = re.sub(r'\[ext_resource type="ArrayMesh"[^\n]*\n', '', s)
s = re.sub(r'\n\[sub_resource type="BoxShape3D"[^\[]*', '\n', s)
ext = '\n'.join([f'[ext_resource type="ArrayMesh" path="res://canh/mo_hinh/{k}.obj" id="m_{k}"]' for k in CU] +
                [f'[ext_resource type="ArrayMesh" path="res://canh/trung_chau/{k}.obj" id="m_{k}"]' for k in MOI] +
                ['[ext_resource type="Texture2D" path="res://canh/trung_chau/bang_mau.png" id="bang_tc"]'])
s = s.replace('[ext_resource type="Texture2D" path="res://canh/mo_hinh/bang_mau.png" id="bang_mau"]', '[ext_resource type="Texture2D" path="res://canh/mo_hinh/bang_mau.png" id="bang_mau"]\n' + ext)
sub = ['[sub_resource type="ShaderMaterial" id="mat_tc"]\nshader = ExtResource("sh_vat")\nshader_parameter/anh = ExtResource("bang_tc")\nshader_parameter/nhan_vat = Vector3(0, 0, 0)\nshader_parameter/ban_kinh = 1.9']
sub += [f'[sub_resource type="BoxShape3D" id="box_{k}"]\nsize = Vector3({w}, 2, {d})' for k, (w, d, _) in VC.items()]
sub += ['[sub_resource type="BoxShape3D" id="box_cot"]\nsize = Vector3(0.9, 3, 0.9)', '[sub_resource type="BoxShape3D" id="box_bien"]\nsize = Vector3(48, 3, 1)']
s = s.replace('[node name="TrungChau"', '\n\n'.join(sub) + '\n\n[node name="TrungChau"')
o = [s.rstrip('\n'), '[node name="VatThe" type="Node3D" parent="."]']
for j, (k, x, z, q) in enumerate(P):
    n = f'{k}_{j:03d}'; a = f'VatThe/{n}'
    o.append(f'[node name="{n}" type="StaticBody3D" parent="VatThe"]\nposition = Vector3({x:.2f}, 0, {z:.2f})' + (f'\nrotation_degrees = Vector3(0, {q:.0f}, 0)' if q else ''))
    o.append(f'[node name="Hinh" type="MeshInstance3D" parent="{a}"]\nmaterial_override = SubResource("{"mat_tc" if k in MOI else "mat_khoi"}")\nmesh = ExtResource("m_{k}")')
    if k == 'cong_thanh':
        for i, px in enumerate((36, 131, 202, 299)):
            o.append(f'[node name="Cot{i}" type="CollisionShape3D" parent="{a}"]\nposition = Vector3({(px - 168) * U:.2f}, 1.5, -0.3)\nshape = SubResource("box_cot")')
    elif k == 'tuong':
        for i, xx in enumerate((-15.3, 15.3)):
            o.append(f'[node name="VaCham{i}" type="CollisionShape3D" parent="{a}"]\nposition = Vector3({xx}, 1.5, -0.5)\nshape = SubResource("box_bien")\nscale = Vector3(0.36, 1, 1)')
    else:
        o.append(f'[node name="VaCham" type="CollisionShape3D" parent="{a}"]\nposition = Vector3(0, 1, {VC[k][2]})\nshape = SubResource("box_{k}")')
    if k == 'cot_den':
        o.append(f'[node name="Den" type="OmniLight3D" parent="{a}"]\nposition = Vector3(0, 3.6, 0.5)\nlight_color = Color(1, 0.75, 0.45, 1)\nlight_energy = 0.6\nomni_range = 4.0')
open(OUT + 'trung_chau.tscn', 'w', encoding='utf8', newline='\n').write('\n\n'.join(o) + '\n'); print(len(P), 'vat the')

# ---------------- xem truoc bang CPU (chieu thang, khong dung card do hoa) ----------------
if len(sys.argv) > 2:
    S = 24; CAMD = np.array([0, .545, .839]); UP = np.array([0, .839, -.545])
    def obj(path):
        v, t, f = [], [], []
        for L in open(path):
            p = L.split()
            if not p: continue
            if p[0] == 'v': v.append([float(a) for a in p[1:4]])
            elif p[0] == 'vt': t.append([float(a) for a in p[1:3]])
            elif p[0] == 'f': f.append([int(a.split('/')[0]) - 1 for a in p[1:4]])
        return np.array(v), np.array(t), np.array(f)
    mesh = {k: obj(OUT + f'{k}.obj') for k in MOI}; mesh.update({k: obj(G + f'/canh/mo_hinh/{k}.obj') for k in CU})
    tex = {k: np.array(Image.open(OUT + 'bang_mau.png' if k in MOI else G + '/canh/mo_hinh/bang_mau.png').convert('RGBA')) for k in mesh}
    x0s, y0s = -W0 / 2, -D0 / 2 * .545 - 9 * .839
    CW, CH = int(W0 * S), int((D0 * .545 + 9 * .839) * S)
    img = np.zeros((CH, CW, 3), np.uint8); zb = np.full((CH, CW), -1e9)
    g = np.array(nen); gy = (np.arange(CH)[:, None] / S + y0s) / -.545 * -1    # mat dat: screen v -> z
    for yy in range(CH):
        z = (yy / S + y0s) / .545
        if -D0 / 2 <= z < D0 / 2:
            r = int((z + D0 / 2) * 24); img[yy] = g[min(r, g.shape[0] - 1), :CW]; zb[yy] = z * .839 - 50
    L = np.array([-.384, .743, .548]); L /= np.linalg.norm(L)
    for k, x, zc, q in P:
        v, t, f = mesh[k]; tx = tex[k]; Ht, Wt = tx.shape[:2]; c, sn = math.cos(math.radians(q)), math.sin(math.radians(q))
        w = np.c_[v[:, 0] * c + v[:, 2] * sn + x, v[:, 1], -v[:, 0] * sn + v[:, 2] * c + zc]
        sx = (w[:, 0] - x0s) * S; sy = (w[:, 2] * .545 - w[:, 1] * .839 - y0s) * S; dep = w @ CAMD
        for tri in f:
            A = np.c_[sx[tri], sy[tri]]; mn = np.floor(A.min(0)).astype(int); mx = np.ceil(A.max(0)).astype(int)
            mn = np.maximum(mn, 0); mx = np.minimum(mx, [CW - 1, CH - 1])
            if (mx < mn).any(): continue
            yy, xx = np.mgrid[mn[1]:mx[1] + 1, mn[0]:mx[0] + 1] + .5
            (ax, ay), (bx, by), (cx, cy) = A; den = (by - cy) * (ax - cx) + (cx - bx) * (ay - cy)
            if abs(den) < 1e-9: continue
            l1 = ((by - cy) * (xx - cx) + (cx - bx) * (yy - cy)) / den; l2 = ((cy - ay) * (xx - cx) + (ax - cx) * (yy - cy)) / den; l3 = 1 - l1 - l2
            ins = (l1 >= -1e-4) & (l2 >= -1e-4) & (l3 >= -1e-4)
            if not ins.any(): continue
            uv = l1[..., None] * t[tri[0]] + l2[..., None] * t[tri[1]] + l3[..., None] * t[tri[2]]
            px = np.clip((uv[..., 0] * Wt).astype(int), 0, Wt - 1); py = np.clip(((1 - uv[..., 1]) * Ht).astype(int), 0, Ht - 1)
            col = tx[py, px]; d = l1 * dep[tri[0]] + l2 * dep[tri[1]] + l3 * dep[tri[2]]
            sub_ = (slice(mn[1], mx[1] + 1), slice(mn[0], mx[0] + 1)); ok = ins & (col[..., 3] > 127) & (d > zb[sub_])
            n = np.cross(w[tri[1]] - w[tri[0]], w[tri[2]] - w[tri[0]]); n = n / max(1e-9, np.linalg.norm(n))
            if n @ CAMD < 0: n = -n
            sh = .72 + .38 * max(0, n @ L)
            img[sub_][ok] = np.clip(col[..., :3][ok] * sh, 0, 255); zb[sub_][ok] = d[ok]
    Image.fromarray(img).save(sys.argv[2]); print('xem truoc', img.shape)
