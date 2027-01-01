"""Cong cu dung ban do 2.5D dung chung (rut ra tu tools/trung_chau.py).
   24 px = 1 don vi; mat dung nhan 1/0.839 (camera nghieng 33 do) de pixel tren man hinh giu 1:1.
   Quy tac: do cao (cong, tuong, nha) dat o mep bac; mep nam de thap vi camera nhin tu phia nam."""
import os, json, math, re
import numpy as np
from PIL import Image

U = 1 / 24; DOC = 1 / .839; T = 32


# ---------------- mat dat: ghep o Wang ----------------
def bo_o(duong_dan):
    """doc bo o Wang 16 cua PixelLab: tra ve {(NW,NE,SW,SE): [anh o]} voi 1 = 'upper'"""
    m = json.load(open(duong_dan + '.json', encoding='utf8')); im = Image.open(duong_dan + '.png').convert('RGB')
    d = {}
    for t in m['tileset_data']['tiles']:
        c = t['corners']; b = t['bounding_box']
        k = tuple(int(c[q] == 'upper') for q in ('NW', 'NE', 'SW', 'SE'))
        d.setdefault(k, []).append(im.crop((b['x'], b['y'], b['x'] + b['width'], b['y'] + b['height'])))
    return d


def ghep_nen(V, bo, rng):
    """V: luoi dinh (TH+1)x(TW+1) so nguyen; bo: {gia_tri_dinh: bo o} - o nao co dinh k>0 dung bo[k],
       con lai dung bo[1]. Hai gia tri >0 khac nhau khong duoc ke nhau."""
    TH, TW = V.shape[0] - 1, V.shape[1] - 1
    nen = Image.new('RGB', (TW * T, TH * T))
    for r in range(TH):
        for c in range(TW):
            g = (V[r, c], V[r, c + 1], V[r + 1, c], V[r + 1, c + 1]); kk = {v for v in g if v > 0}
            assert len(kk) <= 1, (r, c, g)
            b = bo[kk.pop() if kk else 1]; k = tuple(int(v > 0) for v in g)
            nen.paste(b[k][rng.integers(len(b[k]))], (c * T, r * T))
    return nen


def dan_tron(nen, im, cx, cy, r, mem=6):
    """dan anh len nen tai tam (cx,cy) px, chi trong hinh tron ban kinh r (bien mo mem px)"""
    w, h = im.size; yy, xx = np.mgrid[0:h, 0:w]; d = np.hypot(xx - w / 2 + .5, yy - h / 2 + .5)
    a = np.clip((r - d) / mem, 0, 1)
    src = np.array(im.convert('RGB'), float); x0, y0 = int(cx - w / 2), int(cy - h / 2)
    dst = np.array(nen, float); sub = dst[y0:y0 + h, x0:x0 + w]
    sub[:] = sub * (1 - a[..., None]) + src * a[..., None]
    return Image.fromarray(dst.astype(np.uint8))


# ---------------- bang mau + luoi ----------------
class Atlas:
    def __init__(s, n=1024): s.n = n; s.im = Image.new('RGBA', (n, n)); s.cur = [0, 0, 0]; s.co = {}
    def patch(s, im):
        w, h = im.size; khoa_ = (im.size, im.mode, im.tobytes())                # manh giong het da dan roi thi dung lai cho cu
        if khoa_ in s.co: return s.co[khoa_]
        if s.cur[0] + w + 2 > s.n: s.cur[0] = 0; s.cur[1] += s.cur[2] + 2; s.cur[2] = 0
        x, y = s.cur[0], s.cur[1]; assert y + h < s.n, 'day atlas'
        for b_, c_ in (((0, 0, w, 1), (x, y - 1)), ((0, h - 1, w, h), (x, y + h)), ((0, 0, 1, h), (x - 1, y)), ((w - 1, 0, w, h), (x + w, y))): s.im.paste(im.crop(b_), c_)      # loang vien ra khe 1 px: mep manh khong bi lem vach sang nhap nhay
        s.im.paste(im, (x, y)); s.cur[0] += w + 2; s.cur[2] = max(s.cur[2], h); s.co[khoa_] = (x, y); return (x, y)


class M:
    def __init__(s, at): s.at = at; s.v = []; s.t = []; s.n = []
    def quad(s, bl, br, tr, tl, uv, n):
        x0, y0, x1, y1 = uv; t = [(x0, y1), (x1, y1), (x1, y0), (x0, y0)]; p = [np.asarray(q, float) for q in (bl, br, tr, tl)]
        for i in (0, 1, 2, 0, 2, 3): s.v.append(p[i]); s.t.append(t[i]); s.n.append(n)
    def save(s, path):
        A = s.at.n
        with open(path, 'w', newline='\n') as o:
            c = list(getattr(s, 'c', None) or []); c += [(0, 0)] * (len(s.v) - len(c))
            for p, (r, g) in zip(s.v, c): o.write('v %.4f %.4f %.4f %.2f %.2f 0\n' % (p[0], p[1], p[2], r, g))
            for t in s.t: o.write('vt %.6f %.6f\n' % (t[0] / A, 1 - t[1] / A))
            for n in s.n: o.write('vn %.3f %.3f %.3f\n' % tuple(n))
            for i in range(1, len(s.v) + 1, 3): o.write('f ' + ' '.join(f'{j}/{j}/{j}' for j in (i, i + 1, i + 2)) + '\n')


def dai(m, im, r0, r1, y0, z0, goc=90, c0=0, c1=None, x=0.):
    """dai anh (hang r0..r1, cot c0..c1) dung tu (y0,z0); goc 90 = thang dung, nho hon = nga ve sau.
       Do dai chon sao cho len man hinh 1 px anh = 1 px nen. Tra ve (y,z) mep tren."""
    c1 = c1 or im.width; ax, ay = m.at.patch(im.crop((c0, r0, c1, r1))); w = (c1 - c0) * U; h = r1 - r0
    th = math.radians(goc); L = h * U / (.839 * math.sin(th) + .545 * math.cos(th))
    y1, z1 = y0 + L * math.sin(th), z0 - L * math.cos(th); xa = x + (c0 - im.width / 2) * U
    n = (0, math.cos(th), math.sin(th))
    m.quad((xa, y0, z0), (xa + w, y0, z0), (xa + w, y1, z1), (xa, y1, z1), (ax + .02, ay + .02, ax + c1 - c0 - .02, ay + h - .02), n)
    return y1, z1


def dai_lap(m, mau, x0, x1, y0, z0):
    """mat dung lap lai manh anh 'mau' tu x0 den x1 (mat thang dung)"""
    ax, ay = m.at.patch(mau); pw, ph = mau.size; h = ph * U * DOC; x = x0
    while x < x1 - 1e-3:
        w = min(pw * U, x1 - x); cw = w / U
        m.quad((x, y0, z0), (x + w, y0, z0), (x + w, y0 + h, z0), (x, y0 + h, z0), (ax + .02, ay + .02, ax + cw - .02, ay + ph - .02), (0, 0, 1))
        x += w


def rung(m, la=0., vai=0., y0=.5, y1=3.):
    """mau dinh cho shader vat_the: r = la cay dung dua, g = vai/long den phat pho.
       Do lay tang dan theo do cao (y0 dung yen -> y1 lay het), goc khong nhuc nhich."""
    m.c = []
    for p in m.v:
        k = min(1., max(0., (p[1] - y0) / max(.01, y1 - y0)))
        m.c.append((la * k, vai * k))
    return m


# ---------------- canh .tscn ----------------
def viet_canh(G, ten_nut, path_nen, W0, D0, spawn, gioi_min, gioi_max, cam_z, vat, mesh, vat_lieu, hop_va_cham, den=(), out=None, quai=True):
    """vat: [(ten_mesh, x, y, z, xoay)]; mesh: {ten: res path}; vat_lieu: {ten_mat: (res atlas, [ten mesh])}
       hop_va_cham: {ten_mesh: [(w, d, x, z), ...]}  (rong, sau, tam lech)  ; den: ten mesh gan den"""
    s = open(G + '/main.tscn', encoding='utf8').read(); s = s[:s.index('[node name="VatThe"')]
    s = re.sub(r'^\[gd_scene[^\]]*\]', '[gd_scene format=3]', s)
    if not quai: s = s.replace('script = ExtResource("cd")\n', 'script = ExtResource("cd")\nco_quai = false\n', 1)   # map trong thanh: khong tha quai
    s = s.replace('res://canh/khong_khi/nen_hoa.png', path_nen).replace('size = Vector2(60, 52)', f'size = Vector2({W0:g}, {D0:g})')
    s = s.replace('[node name="Main" type="Node3D"]', f'[node name="{ten_nut}" type="Node3D"]')
    s = s.replace('[node name="MatDat" type="MeshInstance3D" parent="."]\nposition = Vector3(0, 0, -2)', '[node name="MatDat" type="MeshInstance3D" parent="."]')
    s = s.replace('[node name="NhanVat" parent="." instance=ExtResource("nv")]\nposition = Vector3(0, 0, 1)',
                  f'[node name="NhanVat" parent="." instance=ExtResource("nv")]\nposition = Vector3({spawn[0]}, 0, {spawn[1]})\n'
                  f'gioi_han_min = Vector2({gioi_min[0]}, {gioi_min[1]})\ngioi_han_max = Vector2({gioi_max[0]}, {gioi_max[1]})')
    s = s.replace('position = Vector3(0, 20.4, 31.2)', f'position = Vector3({spawn[0]}, 20.4, {cam_z})')
    s = s.replace('vat_lieu = SubResource("mat_khoi")', 'vat_lieu = SubResource("mat_khoi")\nvat_lieu_phu = [' + ', '.join(f'SubResource("{k}")' for k in vat_lieu) + ']')
    s = re.sub(r'\[ext_resource type="ArrayMesh"[^\n]*\n', '', s)
    s = re.sub(r'\n\[sub_resource type="BoxShape3D"[^\[]*', '\n', s)
    dung = sorted({v[0] for v in vat})
    ext = [f'[ext_resource type="ArrayMesh" path="{mesh[k]}" id="m_{k}"]' for k in dung]
    ext += [f'[ext_resource type="Texture2D" path="{a}" id="tex_{k}"]' for k, (a, _) in vat_lieu.items()]
    s = s.replace('[ext_resource type="Texture2D" path="res://canh/mo_hinh/bang_mau.png" id="bang_mau"]',
                  '[ext_resource type="Texture2D" path="res://canh/mo_hinh/bang_mau.png" id="bang_mau"]\n' + '\n'.join(ext))
    sub = [f'[sub_resource type="ShaderMaterial" id="{k}"]\nshader = ExtResource("sh_vat")\nshader_parameter/anh = ExtResource("tex_{k}")\n'
           'shader_parameter/nhan_vat = Vector3(0, 0, 0)\nshader_parameter/ban_kinh = 1.9' for k in vat_lieu]
    hop = {}
    for k in dung:
        for (w, d, _, _) in hop_va_cham.get(k, []):
            hop.setdefault((w, d), f'box_{len(hop)}')
    sub += [f'[sub_resource type="BoxShape3D" id="{i}"]\nsize = Vector3({w}, 2.5, {d})' for (w, d), i in hop.items()]
    s = s.replace(f'[node name="{ten_nut}"', '\n\n'.join(sub) + f'\n\n[node name="{ten_nut}"')
    mat_cua = {m_: k for k, (_, ds) in vat_lieu.items() for m_ in ds}
    o = [s.rstrip('\n'), '[node name="VatThe" type="Node3D" parent="."]']
    for j, (k, x, y, z, q) in enumerate(vat):
        n = f'{k}_{j:03d}'; a = f'VatThe/{n}'
        o.append(f'[node name="{n}" type="StaticBody3D" parent="VatThe"]\nposition = Vector3({x:.2f}, {y:.2f}, {z:.2f})' + (f'\nrotation_degrees = Vector3(0, {q:.0f}, 0)' if q else ''))
        o.append(f'[node name="Hinh" type="MeshInstance3D" parent="{a}"]\nmaterial_override = SubResource("{mat_cua.get(k, "mat_khoi")}")\nmesh = ExtResource("m_{k}")')
        for i, (w, d, cx, cz) in enumerate(hop_va_cham.get(k, [])):
            o.append(f'[node name="VaCham{i}" type="CollisionShape3D" parent="{a}"]\nposition = Vector3({cx}, 1.25, {cz})\nshape = SubResource("{hop[(w, d)]}")')
        if k in den:
            o.append(f'[node name="Den" type="OmniLight3D" parent="{a}"]\nposition = Vector3(0, 3.6, 0.5)\nlight_color = Color(1, 0.75, 0.45, 1)\nlight_energy = 0.6\nomni_range = 4.0')
    open(out, 'w', encoding='utf8', newline='\n').write('\n\n'.join(o) + '\n')
    return len(vat)


# ---------------- cong doc tuong (cong tay map 4, Tay mon map 5) ----------------
def _qa(m, im, bl, br, tr, tl, n):
    ax, ay = m.at.patch(im); m.quad(bl, br, tr, tl, (ax + .02, ay + .02, ax + im.width - .02, ay + im.height - .02), n)


def lat2(pt, w, h):
    """lat manh anh pt ca 2 chieu cho du w x h px"""
    w, h = max(1, round(w)), max(1, round(h)); o = Image.new('RGBA', (w, h))
    for y_ in range(0, h, pt.height):
        for x_ in range(0, w, pt.width): o.paste(pt, (x_, y_))
    return o


def cot_vuong(m, COT, x, z, h, r=.28):
    """cot vuong du 4 mat (nhin goc nao cung khong det)"""
    im = COT.resize((round(2 * r / U), COT.height), Image.NEAREST)
    for (a, b, n) in (((x - r, z + r), (x + r, z + r), (0, 0, 1)), ((x + r, z + r), (x + r, z - r), (1, 0, 0)),
                      ((x + r, z - r), (x - r, z - r), (0, 0, -1)), ((x - r, z - r), (x - r, z + r), (-1, 0, 0))):
        _qa(m, im, (a[0], 0, a[1]), (b[0], 0, b[1]), (b[0], h, b[1]), (a[0], h, a[1]), n)


def cong_doc(m, x, z0, z1, hc, COT, NGOI, VIEN, HOI, GO, RX=1.45, NHO=.85, K=.87):   # user 12/12: mai hoi to -> thu nho ~15%
    """cong tren tuong chay doc (bac-nam), loi di dong-tay xuyen qua giua 2 cot (x, z0) va (x, z1).
       Mai 2 doc cong (doc o nóc, thoai o diem mai), noc chay doc tuong, dau hoi nhin ve nam.
       NGOI: manh ngoi nhin tu tren (ranh xuoi doc, mai hien o duoi); VIEN: dai dau ngoi (mat cat diem mai);
       HOI: van go do bit dau hoi; GO: go do lam xa."""
    zs, zn = max(z0, z1) + NHO, min(z0, z1) - NHO; L = zs - zn
    cot_vuong(m, COT, x, z0, hc); cot_vuong(m, COT, x, z1, hc)
    gx = lambda w_, h_: lat2(GO, w_ / U, h_ * .839 / U)                                     # xa doc giua 2 cot, ngay duoi mai
    for (a, b, n) in (((x + .2, zs - NHO + .3), (x + .2, zn + NHO - .3), (1, 0, 0)), ((x - .2, zn + NHO - .3), (x - .2, zs - NHO + .3), (-1, 0, 0))):
        _qa(m, gx(L - 2 * NHO + .6, .5), (a[0], hc - .5, a[1]), (b[0], hc - .5, b[1]), (b[0], hc, b[1]), (a[0], hc, a[1]), n)
    _qa(m, gx(.4, .5), (x - .2, hc - .5, zs - NHO + .3), (x + .2, hc - .5, zs - NHO + .3), (x + .2, hc, zs - NHO + .3), (x - .2, hc, zs - NHO + .3), (0, 0, 1))
    P = [(0., hc + 1.35 * K), (RX * .5, hc + .55 * K), (RX, hc + .22 * K)]                               # mat cat mai: noc -> giua -> diem mai (cong lom)
    T = [(RX + .12 * K, hc + .38 * K)]                                                                # mui hien hoi vot len o goc
    for s in (1, -1):
        for (px_, py_), (qx_, qy_) in zip(P, P[1:]):
            seg = math.hypot(qx_ - px_, qy_ - py_); im = lat2(NGOI, L / U, seg * .75 / U)
            n = (s * (py_ - qy_), qx_ - px_, 0)
            _qa(m, im, (x + s * qx_, qy_, zs), (x + s * qx_, qy_, zn), (x + s * px_, py_, zn), (x + s * px_, py_, zs), n)
        for zz in (zs, zn):                                                                  # dai dau ngoi o 2 dau hoi, theo duong cong mai
            for (px_, py_), (qx_, qy_) in zip(P + T, P[1:] + T):
                _qa(m, lat2(VIEN, math.hypot(qx_ - px_, qy_ - py_) / U, .2 * .839 / U), (x + s * px_, py_ - .2, zz), (x + s * qx_, qy_ - .2, zz), (x + s * qx_, qy_, zz), (x + s * px_, py_, zz), (0, 0, 1))
        _qa(m, lat2(VIEN, L / U, .2 * .839 / U), (x + s * RX, hc + .02, zs), (x + s * RX, hc + .02, zn), (x + s * RX, hc + .22 * K, zn), (x + s * RX, hc + .22 * K, zs), (s, 0, 0))   # mep diem mai doc 2 ben
    for zz in (zs - .3, zn + .3):                                                            # van bit dau hoi (lui vao duoi mai)
        _qa(m, lat2(HOI, RX * 1.0 / U, .8 * .839 / U), (x - RX * .5, hc + .55 * K, zz), (x + RX * .5, hc + .55 * K, zz), (x, hc + 1.3 * K, zz), (x, hc + 1.3 * K, zz), (0, 0, 1))
        _qa(m, lat2(HOI, RX * 1.9 / U, .35 * .839 / U), (x - RX * .95, hc + .2 * K, zz), (x + RX * .95, hc + .2 * K, zz), (x + RX * .5, hc + .55 * K, zz), (x - RX * .5, hc + .55 * K, zz), (0, 0, 1))
    yr = hc + 1.35 * K                                                                           # bo noc: khoi doc theo noc, 2 dau vot len
    _qa(m, lat2(VIEN, .3 / U, L / U), (x - .15, yr + .22, zs), (x + .15, yr + .22, zs), (x + .15, yr + .22, zn), (x - .15, yr + .22, zn), (0, 1, 0))
    for s in (1, -1): _qa(m, lat2(VIEN, L / U, .22 * .839 / U), (x + s * .15, yr - .02, zs), (x + s * .15, yr - .02, zn), (x + s * .15, yr + .22, zn), (x + s * .15, yr + .22, zs), (s, 0, 0))
    for zz, d in ((zs, 1), (zn, -1)):
        _qa(m, lat2(VIEN, .3 / U, .5 * .839 / U), (x - .15, yr - .02, zz), (x + .15, yr - .02, zz), (x + .15, yr + .5, zz + d * .2), (x - .15, yr + .5, zz + d * .2), (0, 0, 1))


# ---------------- dinh / thuy ta bat giac khoi that (user 12/12: nha, lau la tam anh phang -> dung khoi) ----------------
def _tri(m, p, uv, n):
    """tam giac: p 3 dinh 3D, uv 3 diem (px trong atlas)"""
    for q, t in zip(p, uv): m.v.append(np.asarray(q, float)); m.t.append(t); m.n.append(n)


def _da_giac(m, im, tam, R, y, n_canh=8, xoay=22.5, len_=1):
    """mat ngang da giac deu: anh im phu theo toa do phang (1 px = U, chieu sau thu .545)"""
    ax, ay = m.at.patch(im); cx, cz = tam; W, H = im.size
    pts = [(cx + R * math.cos(math.radians(xoay + 360 / n_canh * i)), cz + R * math.sin(math.radians(xoay + 360 / n_canh * i))) for i in range(n_canh)]
    uv = lambda x, z: (ax + min(W - .02, max(.02, W / 2 + (x - cx) / U)), ay + min(H - .02, max(.02, H / 2 + (z - cz) / U)))   # 1 px = U nhu mat dat
    for i in range(n_canh):
        a, b = pts[i], pts[(i + 1) % n_canh]
        _tri(m, [(cx, y, cz), (b[0], y, b[1]), (a[0], y, a[1])], [uv(cx, cz), uv(*b), uv(*a)], (0, len_, 0))
    return pts


def thuy_ta_khoi(m, R, hc, COT, NGOI, VIEN, GO, DA, SAN, LAN, cua=(1, 3, 5, 7), hb=.4, RE=None):
    """thuy ta bat giac tam (0,0): nen da cao hb (mat ben DA, mat tren SAN), 8 cot vuong cao hc tren nen,
       lan can LAN o cac canh khong phai cua, xa GO duoi mai, mai 8 mat cong lom lop NGOI, gờ VIEN doc 8 song mai,
       dau dao vot len o 8 goc. cua: chi so canh de trong (canh i nam giua goc i va i+1, goc i o 22.5+45i do)."""
    RE = RE or R * 1.32
    ang = [math.radians(22.5 + 45 * i) for i in range(8)]
    P = lambda r, y, i: (r * math.cos(ang[i % 8]), y, r * math.sin(ang[i % 8]))
    # nen da
    for i in range(8):
        a, b = P(R, 0, i), P(R, 0, i + 1); L = math.dist(a, b)
        n = ((a[0] + b[0]) / 2, 0, (a[2] + b[2]) / 2)
        _qa(m, lat2(DA, L / U, hb * .839 / U), (b[0], 0, b[2]), (a[0], 0, a[2]), (a[0], hb, a[2]), (b[0], hb, b[2]), n)
    _da_giac(m, SAN, (0, 0), R, hb)
    # bac len o cac cua (khoi thap truoc moi cua)
    for i in cua:
        mid = ((ang[i] + ang[(i + 1) % 8]) / 2 if i < 7 else (ang[7] + ang[0] + 2 * math.pi) / 2)
        ux, uz = math.cos(mid), math.sin(mid); vx, vz = -uz, ux; d0 = R * math.cos(math.radians(22.5)); w = 1.0
        dd, yy = .5, hb / 2
        c0 = (ux * d0, uz * d0); c1 = (ux * (d0 + dd), uz * (d0 + dd))
        A0, B0 = (c1[0] - vx * w, c1[1] - vz * w), (c1[0] + vx * w, c1[1] + vz * w)
        _qa(m, lat2(DA, 2 * w / U, yy * .839 / U), (A0[0], 0, A0[1]), (B0[0], 0, B0[1]), (B0[0], yy, B0[1]), (A0[0], yy, A0[1]), (ux, 0, uz))
        _qa(m, lat2(SAN.crop((0, 0, 24, 24)), 2 * w / U, dd / U), (A0[0], yy, A0[1]), (B0[0], yy, B0[1]), (c0[0] + vx * w, yy, c0[1] + vz * w), (c0[0] - vx * w, yy, c0[1] - vz * w), (0, 1, 0))
    # cot
    RC = R - .35
    for i in range(8):
        x, _, z = P(RC, 0, i)
        im = COT.resize((round(.32 / U), COT.height), Image.NEAREST)
        for (a, b, n) in (((x - .16, z + .16), (x + .16, z + .16), (0, 0, 1)), ((x + .16, z + .16), (x + .16, z - .16), (1, 0, 0)),
                          ((x + .16, z - .16), (x - .16, z - .16), (0, 0, -1)), ((x - .16, z - .16), (x - .16, z + .16), (-1, 0, 0))):
            _qa(m, lat2(im, im.width, hc * .839 / U), (a[0], hb, a[1]), (b[0], hb, b[1]), (b[0], hb + hc, b[1]), (a[0], hb + hc, a[1]), n)
    # lan can + xa duoi mai (2 mat, nhin trong lan ngoai)
    for i in range(8):
        a, b = P(RC, 0, i), P(RC, 0, i + 1); L = math.dist(a, b); n = ((a[0] + b[0]) / 2, 0, (a[2] + b[2]) / 2)
        y0 = hb + hc - .42
        _qa(m, lat2(GO, L / U, .42 * .839 / U), (b[0], y0, b[2]), (a[0], y0, a[2]), (a[0], y0 + .42, a[2]), (b[0], y0 + .42, b[2]), n)
        _qa(m, lat2(GO, L / U, .42 * .839 / U), (a[0], y0, a[2]), (b[0], y0, b[2]), (b[0], y0 + .42, b[2]), (a[0], y0 + .42, a[2]), (-n[0], 0, -n[2]))
        if i not in cua:
            hl = LAN.height * U * DOC
            _qa(m, lat2(LAN, L / U, LAN.height), (b[0], hb, b[2]), (a[0], hb, a[2]), (a[0], hb + hl, a[2]), (b[0], hb + hl, b[2]), n)
            _qa(m, lat2(LAN, L / U, LAN.height), (a[0], hb, a[2]), (b[0], hb, b[2]), (b[0], hb + hl, b[2]), (a[0], hb + hl, a[2]), (-n[0], 0, -n[2]))
    # mai 8 mat cong lom: vanh hien RE -> giua -> dinh
    y = hb + hc
    VO = [(RE, y + .15), (R * .78, y + .75), (R * .36, y + 1.45), (.18, y + 1.95)]
    for i in range(8):
        for (r0, y0_), (r1, y1_) in zip(VO, VO[1:]):
            a0, b0, a1, b1 = P(r0, y0_, i), P(r0, y0_, i + 1), P(r1, y1_, i), P(r1, y1_, i + 1)
            L0 = math.dist(a0, b0); seg = math.hypot(r0 - r1, y1_ - y0_)
            mx, mz = (a0[0] + b0[0]) / 2, (a0[2] + b0[2]) / 2; ml = math.hypot(mx, mz)
            n = (mx / ml * (y1_ - y0_), r0 - r1, mz / ml * (y1_ - y0_))
            _qa(m, lat2(NGOI, L0 / U, seg * .75 / U), b0, a0, a1, b1, n)
        a0, b0 = P(RE, y + .15, i), P(RE, y + .15, i + 1)                                    # dai dau ngoi doc vanh hien
        mx, mz = (a0[0] + b0[0]) / 2, (a0[2] + b0[2]) / 2
        _qa(m, lat2(VIEN, math.dist(a0, b0) / U, .2 * .839 / U), (b0[0], y - .05, b0[2]), (a0[0], y - .05, a0[2]), a0, b0, (mx, 0, mz))
    for i in range(8):                                                                       # song mai + dau dao vot
        pts = [P(r, yy, i) for r, yy in VO] + [(0, y + 2.1, 0)]
        tip = P(RE + .45, y + .7, i)
        pts = [tip] + pts
        for p, q in zip(pts, pts[1:]):
            s = math.dist(p, q); t = (-math.sin(ang[i]) * .1, 0, math.cos(ang[i]) * .1)
            _qa(m, lat2(VIEN, s / U, .22 * .839 / U), (p[0] - t[0], p[1], p[2] - t[2]), (q[0] - t[0], q[1], q[2] - t[2]), (q[0] - t[0], q[1] + .22, q[2] - t[2]), (p[0] - t[0], p[1] + .22, p[2] - t[2]), (0, 0, 1))
            _qa(m, lat2(VIEN, s / U, .22 * .839 / U), (q[0] + t[0], q[1], q[2] + t[2]), (p[0] + t[0], p[1], p[2] + t[2]), (p[0] + t[0], p[1] + .22, p[2] + t[2]), (q[0] + t[0], q[1] + .22, q[2] + t[2]), (0, 0, 1))
    # bup sen dinh mai
    yt = y + 2.1
    for (a, b, n) in (((-.18, .18), (.18, .18), (0, 0, 1)), ((.18, .18), (.18, -.18), (1, 0, 0)), ((.18, -.18), (-.18, -.18), (0, 0, -1)), ((-.18, -.18), (-.18, .18), (-1, 0, 0))):
        _qa(m, lat2(GO, .36 / U, .5 * .839 / U), (a[0], yt - .1, a[1]), (b[0], yt - .1, b[1]), (b[0] * .3, yt + .5, b[1] * .3), (a[0] * .3, yt + .5, a[1] * .3), n)
    hop = [(.4, .4, round(P(RC, 0, i)[0], 3), round(P(RC, 0, i)[2], 3)) for i in range(8)]
    for i in range(8):
        if i in cua: continue
        mx_, mz_ = (P(RC, 0, i)[0] + P(RC, 0, i + 1)[0]) / 2, (P(RC, 0, i)[2] + P(RC, 0, i + 1)[2]) / 2
        hop.append((1.5, 1.5, round(mx_, 3), round(mz_, 3)))
    return hop


def nha_khoi(m, MAT, BEN, NGOI, NOC, VIEN, D=4.0, RX=.9, RH=None, xoay_mat=None):
    """nha khoi that, mat truoc o z=0, lui ve bac toi z=-D, tam x=0. MAT: anh mat tien (giu 1 px = 1 px man hinh,
       khong phong to); BEN: manh tuong lap cho 2 hong + mat sau; NGOI: manh ngoi lap tren mai; NOC: dai bo noc;
       VIEN: dai diem mai. Mai 4 dốc cong lom, noc chay ngang, 4 goc vot len."""
    W = MAT.width * U; H = MAT.height * U / .839; RH = RH or min(W, D) * .55
    dai(m, MAT, 0, MAT.height, 0, 0, 90)
    for s in (-1, 1):
        x = s * W / 2
        _qa(m, lat2(BEN, D / U, MAT.height), (x, 0, 0), (x, 0, -D), (x, H, -D), (x, H, 0), (s, 0, 0))
    _qa(m, lat2(BEN, W / U, MAT.height), (-W / 2, 0, -D), (W / 2, 0, -D), (W / 2, H, -D), (-W / 2, H, -D), (0, 0, -1))
    zc = -D / 2; hx0, hz0 = W / 2 + RX, D / 2 + RX; hx1, hz1 = max(.3, (W - D) / 2), 0.
    VO = [(0, .1), (.5, .38), (1, 1.)]                                                        # (t, cao tuong doi): cong lom
    R = [(hx0 + (hx1 - hx0) * t, hz0 + (hz1 - hz0) * t, H + RH * c) for t, c in VO]
    for (ax, az, ay), (bx, bz, by) in zip(R, R[1:]):
        sl = math.hypot(hz0 * 0 + (az - bz), by - ay)
        for s in (1, -1):                                                                      # mat truoc / sau
            _qa(m, lat2(NGOI, 2 * ax / U, math.hypot(az - bz, by - ay) * .75 / U),
                (-ax, ay, zc + s * az), (ax, ay, zc + s * az), (bx, by, zc + s * bz), (-bx, by, zc + s * bz), (0, az - bz, s * (by - ay)))
            _qa(m, lat2(NGOI, 2 * az / U, math.hypot(ax - bx, by - ay) * .75 / U),       # hong trai / phai
                (s * ax, ay, zc - az), (s * ax, ay, zc + az), (s * bx, by, zc + bz), (s * bx, by, zc - bz), (s * (by - ay), ax - bx, 0))
    ax, az, ay = R[0]                                                                          # dai diem mai 4 phia
    for s in (1, -1):
        _qa(m, lat2(VIEN, 2 * ax / U, VIEN.height), (-ax, ay - VIEN.height * U / .839, zc + s * az), (ax, ay - VIEN.height * U / .839, zc + s * az), (ax, ay, zc + s * az), (-ax, ay, zc + s * az), (0, 0, s))
        _qa(m, lat2(VIEN, 2 * az / U, VIEN.height), (s * ax, ay - VIEN.height * U / .839, zc - az), (s * ax, ay - VIEN.height * U / .839, zc + az), (s * ax, ay, zc + az), (s * ax, ay, zc - az), (s, 0, 0))
    bx, bz, by = R[-1]; hn = NOC.height * U / .839                                              # bo noc
    for s in (1, -1):
        _qa(m, lat2(NOC, 2 * bx / U + 8, NOC.height), (-bx - .15, by - .05, zc + s * .14), (bx + .15, by - .05, zc + s * .14), (bx + .15, by + hn, zc + s * .14), (-bx - .15, by + hn, zc + s * .14), (0, 0, s))
    for sx in (1, -1):                                                                         # song mai 4 goc + dau vot
        for sz in (1, -1):
            pts = [(sx * (R[0][0] + .5), R[0][2] + .55, zc + sz * (R[0][1] + .5))] + [(sx * a_, y_, zc + sz * b_) for a_, b_, y_ in R]
            for p, q in zip(pts, pts[1:]):
                s_ = math.dist(p, q)
                for d_ in (-.09, .09):
                    _qa(m, lat2(VIEN, s_ / U, 5), (p[0] + d_, p[1], p[2] - d_ * sx * sz), (q[0] + d_, q[1], q[2] - d_ * sx * sz), (q[0] + d_, q[1] + .2, q[2] - d_ * sx * sz), (p[0] + d_, p[1] + .2, p[2] - d_ * sx * sz), (0, 0, sz))
    return W, H


def nha_khoi_mai(m, MAT, BEN, MAI, NGOI, HOI, D=3.8, RX=.6):
    """nha khoi that mai 2 doc (user 12/12 chon D, che mai ngoi ghep bi vet chu V):
       MAT mat tien 1:1; MAI: nguyen mai ve trong anh (ca dau dao, bo noc), rong hon MAT -> phu mai truoc dung 1 px = 1 px;
       mai sau lop NGOI; 2 dau hoi bit HOI. Mat cat mai cong lom: diem mai -> giua -> noc."""
    W = MAT.width * U; H = MAT.height * U / .839; XS = MAI.width * U / 2; zc = -D / 2
    dai(m, MAT, 0, MAT.height, 0, 0, 90)
    for s in (-1, 1):
        x = s * W / 2
        _qa(m, lat2(BEN, D / U, MAT.height), (x, 0, 0), (x, 0, -D), (x, H, -D), (x, H, 0), (s, 0, 0))
    _qa(m, lat2(BEN, W / U, MAT.height), (-W / 2, 0, -D), (W / 2, 0, -D), (W / 2, H, -D), (-W / 2, H, -D), (0, 0, -1))
    hz = D / 2 + RX
    px_ = lambda dz, dy: (dy * .839 + dz * .545) / U
    RH = (MAI.height * U - hz * .545) / (.9 * .839)                                            # chon do cao noc de mai truoc vua khit so hang anh
    P = [(hz, H + .1), (hz * .5, H + .38 * RH), (0., H + RH)]                                    # (z lech tam, y)
    hs = [px_(a[0] - b[0], b[1] - a[1]) for a, b in zip(P, P[1:])]; tong = sum(hs)
    r1 = MAI.height; ax, ay = m.at.patch(MAI)
    for (za, ya), (zb, yb), h_ in zip(P, P[1:], hs):                                           # mai truoc: hang anh duoi -> tren
        r0 = r1 - MAI.height * h_ / tong
        n = (0, za - zb, yb - ya)
        m.quad((-XS, ya, zc + za), (XS, ya, zc + za), (XS, yb, zc + zb), (-XS, yb, zc + zb), (ax + .02, ay + r0 + .02, ax + MAI.width - .02, ay + r1 - .02), n)
        r1 = r0
        _qa(m, lat2(NGOI, 2 * XS / U, math.hypot(za - zb, yb - ya) * .75 / U),                    # mai sau
            (-XS, ya, zc - za), (XS, ya, zc - za), (XS, yb, zc - zb), (-XS, yb, zc - zb), (0, za - zb, -(yb - ya)))
    for s in (-1, 1):                                                                          # dau hoi: tam giac go duoi mai
        x = s * (W / 2 + .05)
        for (za, ya), (zb, yb) in zip(P, P[1:]):
            for sz in (1, -1):
                _qa(m, lat2(HOI, abs(za) / U + 1, (yb - H) * .839 / U + 1), (x, H, zc + sz * min(za, D / 2)), (x, H, zc), (x, yb, zc), (x, ya if za <= D / 2 else H + .1, zc + sz * min(za, D / 2)), (s, 0, 0))
    return W, H


# ---------------- khoi 3D tu 1 anh (cung cach tools/tao_khoi.py cua Trung Chau, nhung vao bang mau chung) ----------------
def _nm(x, y, z): l = (x * x + y * y + z * z) ** .5; return (x / l, y / l, z / l)


def _quad_dinh(m, P, T, N):
    """tu giac voi uv (px atlas) + phap tuyen rieng tung dinh"""
    for i in (0, 1, 2, 0, 2, 3): m.v.append(np.asarray(P[i], float)); m.t.append(T[i]); m.n.append(N[i])


def phong_m(m, im, R=24, st=4):
    """'thoi phong' anh (cay, tuong da, su tu...) thanh khoi tron phong ve phia camera; 1 px anh = 1 px man hinh.
       R: do phong toi da (px), st: buoc luoi (px). Goc anh dat o (0,0,0), giua theo x."""
    from scipy import ndimage as nd
    a = np.array(im.convert('RGBA')); a[a[..., 3] < 128] = 0
    H, W = a.shape[:2]; ax, ay = m.at.patch(Image.fromarray(a)); s = st * 2
    mk = np.pad(a[..., 3] > 0, s); d = np.minimum(nd.distance_transform_edt(mk), R)
    z = np.sqrt(np.clip(1 - (1 - d / R) ** 2, 0, 1)) * R * .85
    if R >= 16:
        L = np.pad(a[..., :3] @ np.array([.3, .59, .11]) / 255., s); z += nd.gaussian_filter(np.where(mk, L, 0), 3) * R * .35
    z *= np.clip((H + s - np.arange(z.shape[0])) / (.3 * H) - .2, 0, 1)[:, None]      # chan ap sat dat
    z = nd.gaussian_filter(z, 1.5); gy, gx = np.gradient(nd.gaussian_filter(z, 2))
    ys = list(range(0, H, st)) + [H]; xs = list(range(0, W, st)) + [W]
    P = lambda x, y: ((x - W / 2) * U, (H - y) * U * DOC, z[y + s, x + s] * U)
    N = lambda x, y: _nm(-gx[y + s, x + s], gy[y + s, x + s] + .15, 1)
    T = lambda x, y: (ax + min(W - .02, max(.02, x)), ay + min(H - .02, max(.02, y)))
    for y0, y1 in zip(ys, ys[1:]):
        for x0, x1 in zip(xs, xs[1:]):
            if not a[max(0, y0 - 1):y1 + 1, max(0, x0 - 1):x1 + 1, 3].any(): continue
            q = [(x0, y1), (x1, y1), (x1, y0), (x0, y0)]
            _quad_dinh(m, [P(*c) for c in q], [T(*c) for c in q], [N(*c) for c in q])


def nha_gap(m, im, doan, day=2.0, x=0.):
    """'gap' anh nha thanh khoi: doan = [(hang tren, hang duoi, loai)] tu DUOI len; 'w' tuong dung, 'r' mai nga ve sau,
       's' bac. Hai hong co be day 'day' (tuong) lay mau diem mep anh. Mat truoc chan o z=0, giua theo x."""
    a = np.array(im.convert('RGBA')); H, W = a.shape[:2]; ax, ay = m.at.patch(im)
    bac = [e for e in doan if e[2] == 's']; z = sum((b - t) * 1.07 * U for t, b, _ in bac); y = 0.; truoc = None
    for t, b, k in doan:
        if k == 'r' and truoc in ('w', 's'): z += .35
        dy, dz = {'w': (DOC, 0), 'r': (.7, -.75), 's': (.5, -1.07)}[k]; n = _nm(0, -dz, dy)
        Y = lambda r: y + (b - r) * dy * U; Zr = lambda r: z + (b - r) * dz * U
        m.quad((x - W / 2 * U, Y(b), Zr(b)), (x + W / 2 * U, Y(b), Zr(b)), (x + W / 2 * U, Y(t), Zr(t)), (x - W / 2 * U, Y(t), Zr(t)),
               (ax + .02, ay + t + .02, ax + W - .02, ay + b - .02), n)
        if k == 'w':                                                                      # 2 hong: 1 mat/doan, bam mep than tuong (bo mui mai cong)
            hs = [np.flatnonzero(a[r, :, 3] > 127) for r in range(t, b)]; hs = [h for h in hs if len(h)]
            if hs:
                L_, R_ = max(h[0] for h in hs), min(h[-1] for h in hs) + 1
                for xp, sg, tx in ((L_, -1, L_ + 1.5), (R_, 1, R_ - 1.5)):
                    f = x + (xp - W / 2) * U - sg * .01
                    A, B = (f, Y(b), Zr(b)), (f, Y(t), Zr(t)); A2, B2 = (f, A[1], A[2] - day), (f, B[1], B[2] - day)
                    u = (ax + tx - .3, ay + t + .02, ax + tx + .3, ay + b - .02)
                    if sg > 0: m.quad(A, A2, B2, B, u, (1, 0, 0))
                    else: m.quad(A2, A, B, B2, u, (-1, 0, 0))
        y += (b - t) * dy * U; z += (b - t) * dz * U; truoc = k


def xoay_m(m, goc, dx=0., dz=0., i0=0):
    """xoay dinh m tu chi so i0 quanh truc y (goc 90: mat +z -> +x) roi doi (dx, dz)"""
    c_, s_ = math.cos(math.radians(goc)), math.sin(math.radians(goc))
    for i in range(i0, len(m.v)):
        q = m.v[i]; m.v[i] = np.array((q[0] * c_ + q[2] * s_ + dx, q[1], -q[0] * s_ + q[2] * c_ + dz))
        n_ = m.n[i]; m.n[i] = (n_[0] * c_ + n_[2] * s_, n_[1], -n_[0] * s_ + n_[2] * c_)


def cau_thang(m, w, cao, sau, MAT, CO, MA, MA_TREN, w_ma=.5, h_ma=.3, h_bac=.2):
    """cau thang 3D that (user 19/12: 'bac khong 3D'): rong w (giua x=0), chan bac o z=0 (thap, y=0),
       len dan ve -z toi z=-sau, y=cao. Moi bac: co bac dung (CO) + mat bac nam (MAT). 2 ma ben (MA) mat tren doc (MA_TREN).
       Xoay/doi cho bang xoay_m."""
    n = max(1, round(cao / h_bac)); h = cao / n; d = sau / n; x0, x1 = -w / 2, w / 2
    for i in range(n):
        y, z = i * h, -i * d
        _qa(m, lat2(CO, w / U, h * .839 / U), (x0, y, z), (x1, y, z), (x1, y + h, z), (x0, y + h, z), (0, 0, 1))
        _qa(m, lat2(MAT, w / U, d * .545 / U + 1), (x0, y + h, z), (x1, y + h, z), (x1, y + h, z - d), (x0, y + h, z - d), (0, 1, 0))
    for a, b, s in ((x0 - w_ma, x0, -1), (x1, x1 + w_ma, 1)):                # 2 ma: khoi doc chay theo bac
        yt0, yt1 = h_ma + h, cao + h_ma
        for xx, nx in ((a, -1), (b, 1)):
            t = lat2(MA, sau / U, (cao + h_ma) * .839 / U)
            P = [(xx, 0, 0), (xx, 0, -sau), (xx, yt1, -sau), (xx, yt0, 0)]
            if nx < 0: P = [P[1], P[0], P[3], P[2]]
            _qa(m, t, *P, (nx, 0, 0))
        _qa(m, lat2(MA, (b - a) / U, yt0 * .839 / U), (a, 0, 0), (b, 0, 0), (b, yt0, 0), (a, yt0, 0), (0, 0, 1))
        L = math.hypot(sau, yt1 - yt0)
        _qa(m, lat2(MA_TREN, (b - a) / U, L * .6 / U), (a, yt0, 0), (b, yt0, 0), (b, yt1, -sau), (a, yt1, -sau), _nm(0, sau, yt1 - yt0))
