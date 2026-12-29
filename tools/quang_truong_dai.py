"""Noi dai Quang Truong ve phia nam (28/12, user: 'loi qua Dich Tram hoi gan, muon xa hon de tu do di chuyen').
   python tools/quang_truong_dai.py <thu-muc-project>      (chay lai khong noi them lan nua)
   Mep bac giu nguyen; mep nam z 20 -> 44, nhan vat di toi z 41 (truoc 15). San moi lay lai cac hang o da / duong / co san co.
   Quay ve cua Dich Tram dua vao san nay (user: 'loi qua map ngang hoac sau hon cai xe hang'); ban nhin tu xa cua no bo di trong noi_ban_do.BO.
   tools/quang_truong.py goi them(G) sau khi dung map; cong + map ben canh do tools/noi_ban_do.py dat."""
import os, re, sys
from PIL import Image

O = 32                                                        # px mot o dat; 24 px = 1 don vi
DAI, DI_TOI, DOI_BUI = 24, 41, 25                             # noi them / gioi han di moi / doi hang bui mep nam (don vi)
THEM = [('phong', -18.6, 18.6, 12), ('hoa_do', -15.8, 20.6, -8), ('hoa_do', -20.2, 22.4, 14), ('thong', -18.0, 25.6, -10),     # bon co tay
        ('hoa_do', -16.2, 29.8, 6), ('cay_co', -19.0, 32.6, 0), ('hoa_do', -15.8, 36.4, -12), ('phong', -18.8, 38.0, 9),
        ('cay_co', 17.2, 20.4, 0), ('hoa_do', 19.0, 23.0, 10), ('phong', 17.0, 28.4, -7), ('hoa_do', 19.2, 31.4, 8), ('thong', 16.8, 35.2, 12)]                                     # bon co dong
THEM += [(k, s * x, z, q) for s, ds in ((-1, (('thong', 22.8, 17.8, 8), ('thong', 23.1, 21.2, -14), ('phong', 22.7, 24.6, 5), ('thong', 23.0, 28.0, -6), ('thong', 22.8, 31.4, 12), ('phong', 23.1, 34.8, -8), ('thong', 22.7, 38.2, 5), ('phong', 23.0, 41.4, 14))),
                                        (1, (('phong', 23.0, 17.6, -9), ('thong', 22.7, 21.0, 16), ('thong', 23.1, 24.4, -4), ('phong', 22.8, 27.8, 11), ('thong', 23.0, 31.2, -13), ('thong', 22.7, 34.6, 7), ('phong', 23.1, 38.0, -5), ('thong', 22.9, 41.3, 10)))) for k, x, z, q in ds]
QUAY = (6.8, 34.5)                                            # quay ve: cho dung trong san moi


def noi_nen(p):
    im = Image.open(p).convert('RGB'); W, H = im.size
    assert (W, H) == (1152, 960), (W, H)
    cuoi = [im.crop((0, y, W, y + O)) for y in range(H - 4 * O, H, O)]        # 4 hang cuoi: duong + co thang doc, khong dinh loi Dia cung
    ra = Image.new('RGB', (W, H + DAI * 24)); ra.paste(im, (0, 0))
    for i, k in enumerate((1, 3, 0, 2, 1, 3, 2, 0, 3) * 2): ra.paste(cuoi[k], (0, H + i * O))
    ra.save(p)


XW, ZT0, ZT1 = 25.2, 25.0, 45.7                               # tuong hai ben: thang hang tuong Pho Tay / Cho Dong, tu goc nam cua chung toi tuong bac Dich Tram


def tuong_dai(G):
    """Tuong hai ben san moi (28/12, user: 'xay tiep tuong'): lay dung khoi gach + rang cua trong tuong_thanh.obj cua Dich Tram (chung bang mau)."""
    v, vt, vn, F = [], [], [], []
    for l in open(G + '/canh/trung_chau/dich_tram/tuong_thanh.obj'):
        t = l.split()
        if not t: continue
        if t[0] == 'v': v.append([float(a) for a in t[1:4]])
        elif t[0] == 'vt': vt.append([float(a) for a in t[1:3]])
        elif t[0] == 'vn': vn.append(t[1:4])
        elif t[0] == 'f': F.append([[int(b) - 1 for b in a.split('/')] for a in t[1:]])
    def khoi(i):                                              # moi khoi 10 tam giac: nam, bac, dong, tay, tren
        ds = [[(v[a], vt[b], vn[c]) for a, b, c in f] for f in F[i * 10:i * 10 + 10]]
        lo, hi = ([f(p[0][k] for t in ds for p in t) for k in range(3)] for f in (min, max))
        return ds, lo, [b - a for a, b in zip(lo, hi)]
    ks = [khoi(i) for i in range(len(F) // 10)]
    than = next(k for k in ks if abs(k[2][0] - 1.2) < .01 and abs(k[2][2] - 14) < .01 and abs(k[1][1]) < .01)       # doan tuong dai 14
    rang = next(k for k in ks if abs(k[2][0] - .45) < .01 and abs(k[2][2] - .6) < .01)                              # mot rang cua
    ra = []
    def dat(k, x0, z0, dai=None):
        ds, lo, co = k; ti = 1 if dai is None else dai / co[2]
        for q in range(0, 10, 2):
            goc = [p for t in ds[q:q + 2] for p in t]
            for t in ds[q:q + 2]:
                o = []
                for p, uv, n in t:
                    if ti != 1 and p[2] > lo[2] + .01:        # cat ngan: diem xa keo lai, hinh gach giu nguyen co
                        u0 = [b for a, b, _ in goc if abs(a[2] - lo[2]) < .01 and abs(a[0] - p[0]) < .01 and abs(a[1] - p[1]) < .01]
                        if u0: uv = [a + (b - a) * ti for a, b in zip(u0[0], uv)]
                    o.append(((p[0] - lo[0] + x0, p[1], (p[2] - lo[2]) * ti + z0), uv, n))
                ra.append(o)
    for s in (-1, 1):
        z = ZT0
        while z < ZT1 - .01:
            d = min(14., ZT1 - z); dat(than, s * XW - .6, z, d); z += d
        ngoai = s * XW + (.15 if s > 0 else -.6); r = ZT0 + .25
        while r < ZT1 - .5: dat(rang, ngoai, r); r += 1.1
        dat(than, (23.4 if s > 0 else -24.6), ZT1 - 1.2, 1.2); dat(rang, s * 24.0 - .225, ZT1 - 1.2)             # khuc nho noi vao goc tuong Dich Tram
    P = [p for t in ra for p in t]
    with open(G + '/canh/trung_chau/quang_truong/tuong_dai.obj', 'w', newline='\n') as f:
        for p, _, _ in P: f.write('v %.4f %.4f %.4f\n' % tuple(p))
        for _, u, _ in P: f.write('vt %.6f %.6f\n' % tuple(u))
        for _, _, n in P: f.write('vn ' + ' '.join(n) + '\n')
        for i in range(1, len(P) + 1, 3): f.write('f ' + ' '.join(f'{j}/{j}/{j}' for j in range(i, i + 3)) + '\n')


def them(G):
    D = G + '/canh/trung_chau/quang_truong/'; p = D + 'quang_truong.tscn'
    c = open(p, encoding='utf8').read()
    if 'name="CoNgoai"' in c: return 0
    noi_nen(D + 'nen.png')
    def thay(a, b):
        nonlocal c
        assert c.count(a) == 1, (a, c.count(a)); c = c.replace(a, b)
    thay('size = Vector2(48, 40)', f'size = Vector2(48, {40 + DAI})')
    thay('[node name="MatDat" type="MeshInstance3D" parent="."]\n', f'[node name="MatDat" type="MeshInstance3D" parent="."]\nposition = Vector3(0, 0, {DAI / 2:g})\n')
    c, n = re.subn(r'gioi_han_max = Vector2\(21\.5, \d+\)', f'gioi_han_max = Vector2(21.5, {DI_TOI})', c); assert n == 1
    # hang bui mep nam di theo mep moi
    c = re.sub(r'(\[node name="(?:bui|hoa_do)_\d+" type="StaticBody3D" parent="VatThe"\]\nposition = Vector3\([-\d.]+, [-\d.]+, )([\d.]+)\)',
               lambda m: f'{m[1]}{float(m[2]) + (DOI_BUI if float(m[2]) > 15.4 else 0):.2f})', c)
    # vat moi: chep nguyen khoi cua mot vat cung loai
    khoi = re.split(r'(?=\[node name="\w+_\d+" type="StaticBody3D" parent="VatThe"\])', c[c.index('[node name="VatThe"'):].split('[node name="Cong"')[0])[1:]
    moi, so = [], len(khoi)
    for k, x, z, q in THEM:
        b = next(b for b in khoi if re.match(rf'\[node name="{k}_\d+"', b)); cu = re.match(r'\[node name="(\w+)"', b)[1]
        b = b.rstrip().replace(cu, f'{k}_{so:03d}'); so += 1
        b = re.sub(r'\nposition = [^\n]*(\nrotation_degrees = [^\n]*)?', f'\nposition = Vector3({x:.2f}, 0.00, {z:.2f})' + (f'\nrotation_degrees = Vector3(0, {q}, 0)' if q else ''), b, count=1)
        moi.append(b)
    # quay ve (mo hinh + bang mau cua Dich Tram)
    moi.append(f'[node name="quay_ve_{so:03d}" type="StaticBody3D" parent="VatThe"]\nposition = Vector3({QUAY[0]:.2f}, 0.00, {QUAY[1]:.2f})\n\n'
               f'[node name="Hinh" type="MeshInstance3D" parent="VatThe/quay_ve_{so:03d}"]\nmaterial_override = SubResource("mat_dt")\nmesh = ExtResource("m_quay_ve")\n\n'
               f'[node name="VaCham0" type="CollisionShape3D" parent="VatThe/quay_ve_{so:03d}"]\nposition = Vector3(0, 1.25, -0.4)\nshape = SubResource("box_quay_ve")')
    # tuong hai ben san moi
    tuong_dai(G); so += 1; t = f'tuong_dai_{so:03d}'
    moi.append(f'[node name="{t}" type="StaticBody3D" parent="VatThe"]\nposition = Vector3(0.00, 0.00, 0.00)\n\n'
               f'[node name="Hinh" type="MeshInstance3D" parent="VatThe/{t}"]\nmaterial_override = SubResource("mat_dt")\nmesh = ExtResource("m_tuong_dai")\n\n'
               + '\n\n'.join(f'[node name="VaCham{i}" type="CollisionShape3D" parent="VatThe/{t}"]\nposition = Vector3({s * XW}, 1.25, {(ZT0 + ZT1) / 2:g})\nshape = SubResource("box_tuong_dai")' for i, s in enumerate((-1, 1))))
    thay('vat_lieu_phu = [SubResource("mat_qt"), SubResource("mat_tc")]', 'vat_lieu_phu = [SubResource("mat_qt"), SubResource("mat_tc"), SubResource("mat_dt")]')
    # co ngoai thanh: lap cho trong ngoai goc dong nam / tay nam
    moi.append('[node name="CoNgoai" type="MeshInstance3D" parent="."]\nposition = Vector3(0, -0.06, 64)\ncast_shadow = 0\nmesh = SubResource("q_co_ngoai")')
    i = c.index('[node name="Cong"') if '[node name="Cong"' in c else len(c)
    c = c[:i].rstrip() + '\n\n' + '\n\n'.join(moi) + '\n\n' + c[i:]
    c = c.replace('[sub_resource', '[ext_resource type="Texture2D" path="res://canh/trung_chau/pho_tay/co_ngoai.png" id="t_co_ngoai"]\n'
                  '[ext_resource type="ArrayMesh" path="res://canh/trung_chau/dich_tram/quay_ve.obj" id="m_quay_ve"]\n'
                  '[ext_resource type="ArrayMesh" path="res://canh/trung_chau/quang_truong/tuong_dai.obj" id="m_tuong_dai"]\n'
                  '[ext_resource type="Texture2D" path="res://canh/trung_chau/dich_tram/bang_mau.png" id="tex_mat_dt"]\n\n[sub_resource', 1)
    thay('[node name="QuangTruong" type="Node3D"]',
         '[sub_resource type="StandardMaterial3D" id="m_co_ngoai"]\nalbedo_texture = ExtResource("t_co_ngoai")\ntexture_filter = 0\nroughness = 1.0\nuv1_scale = Vector3(50, 22, 1)\n\n'
         '[sub_resource type="PlaneMesh" id="q_co_ngoai"]\nmaterial = SubResource("m_co_ngoai")\nsize = Vector2(200, 88)\n\n'
         '[sub_resource type="ShaderMaterial" id="mat_dt"]\nshader = ExtResource("sh_vat")\nshader_parameter/anh = ExtResource("tex_mat_dt")\n'
         'shader_parameter/nhan_vat = Vector3(0, 0, 0)\nshader_parameter/ban_kinh = 1.9\n\n'
         '[sub_resource type="BoxShape3D" id="box_quay_ve"]\nsize = Vector3(3.6, 2.5, 1.6)\n\n'
         f'[sub_resource type="BoxShape3D" id="box_tuong_dai"]\nsize = Vector3(1.2, 2.5, {ZT1 - ZT0:g})\n\n'
         '[node name="QuangTruong" type="Node3D"]')
    open(p, 'w', encoding='utf8', newline='\n').write(c)
    return len(THEM)


if __name__ == '__main__':
    print(them(sys.argv[1]), 'vat them')
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import noi_ban_do
    for m in ('quang_truong', 'dich_tram'): noi_ban_do.them(m, f'{sys.argv[1]}/canh/trung_chau/{m}/{m}.tscn')
