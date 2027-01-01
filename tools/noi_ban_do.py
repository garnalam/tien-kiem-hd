"""Noi cac ban do bang cong chuyen canh (13/12, user: 'noi cac map lai va di duoc ingame').
   python tools/noi_ban_do.py <thu-muc-project> [ten_map ...]     (khong ghi ten: ca 7 map kinh thanh)
   Them node Cong/<ten> (Area3D, canh/cong_canh.gd) vao cuoi <map>.tscn; chay lai bao nhieu lan cung duoc
   (xoa cong cu truoc). Cac tools/<map>.py goi them(...) o cuoi, nen dung lai map khong mat cong.
   Cong dat dung mep gioi han di lai cua nhan vat (nhan vat bi chan o mep -> dung trong vung cong).
   So do noi theo docs/ban_do/the_gioi.md (Trung Chau 1-7)."""
import os, re, sys

RES = 'res://canh/trung_chau/'
def canh(m): return f'{RES}{m}/{m}.tscn'

# map: [(ten cong, x, z, rong, sau, toi map, cong ben kia, lech cho dung khi toi (dx, dz), huong nhin khi toi, khoa)]
CHUA_MO = 'Chưa mở: {}'
CONG = {
    'quang_truong': [('Bac', 0, -8.3, 5, 1.6, 'ngu_hanh_dien', 'Nam', (0, 2.6), 'xuong', ''),
                     ('Tay', -21.5, 1.8, 1.6, 5, 'pho_tay', 'Dong', (2.6, 0), 'phai', ''),
                     ('Dong', 21.5, 1.8, 1.6, 5, 'cho_dong', 'Tay', (-2.6, 0), 'trai', ''),
                     ('Nam', 0, 41.0, 5, 1.6, 'dich_tram', 'Bac', (0, -7), 'len', ''),
                     ('DiaCung', 14.5, 10.5, 5.8, 5.8, '', '', (0, 0), '', CHUA_MO.format('Địa cung'))],
    'ngu_hanh_dien': [('Nam', 0, 14.6, 5, 1.6, 'quang_truong', 'Bac', (0, -2.6), 'len', ''),
                      ('Bac', 0, -3.9, 4, 1.6, 'hau_uyen', 'Nam', (2.8, 1.6), 'xuong', ''),   # toi lech dong: dan Hoa ngay duoi cua dien
                      ('Dong', 21.0, 1.85, 1.6, 4, 'thien_co_cac', 'Tay', (-2.6, 0), 'trai', '')],
    'hau_uyen': [('Nam', 0, 19.4, 5, 1.6, 'ngu_hanh_dien', 'Bac', (0, -2.6), 'len', ''),
                 ('Bac', 0, -16.6, 5, 1.6, '', '', (0, 2.6), '', CHUA_MO.format('Thủy môn → Bến đò Trung Hà'))],
    'thien_co_cac': [('Tay', -22.5, 1.85, 1.6, 4, 'ngu_hanh_dien', 'Dong', (2.6, 0), 'phai', ''),
                     ('Nam', 0, 22.5, 4, 1.6, 'cho_dong', 'Bac', (0, -2.6), 'len', '')],
    'pho_tay': [('Dong', 22.0, 1.8, 1.6, 5, 'quang_truong', 'Tay', (-2.6, 0), 'trai', ''),
                ('Tay', -22.5, 1.8, 1.6, 5, '', '', (2.6, 0), '', CHUA_MO.format('Tây môn → Rừng Phong Đỏ'))],
    'cho_dong': [('Tay', -22.0, 1.8, 1.6, 5, 'quang_truong', 'Dong', (2.6, 0), 'phai', ''),
                 ('Bac', -14.2, -22.0, 4, 1.6, 'thien_co_cac', 'Nam', (0, 2.6), 'xuong', ''),
                 ('Dong', 22.0, 1.8, 1.6, 5, '', '', (-2.6, 0), '', CHUA_MO.format('Đông môn → Đồi Vọng Nguyệt'))],
    'dich_tram': [('Bac', 0, -22.0, 5, 1.6, 'quang_truong', 'Nam', (0, 2.6), 'xuong', ''),
                  ('Nam', 0, 21.0, 5, 1.6, '', '', (0, -2.6), '', CHUA_MO.format('Nam môn → Hoang Miếu'))],
}
NL = '\n'
KT = dict(quang_truong=(48, 64), hau_uyen=(48, 196 / 3))       # rong x sau (don vi); con lai 48 x 48
def kt(m): return KT.get(m, (48, 48))
BO = {('quang_truong', 'dich_tram'): ['quay_ve']}               # vat cua map ben canh khong hien (da dua vao han trong map nay)
GIU = {('quang_truong', 'dich_tram'): ['cong', 'tuong_thanh']}  # vat cao van hien du dung giua may quay va loi di
TAM = dict(quang_truong=12)                                    # tam nen lech nam bao nhieu (Quang Truong noi dai ve nam: z -20..44)
def mep(m, s): return TAM.get(m, 0) + s * kt(m)[1] / 2        # z mep nam (s=1) / mep bac (s=-1)


def lech(m, cong):
    """Vi tri ban do ben kia (qua cong `cong` cua map m) so voi map m: hai mep sat nhau, hai cong thang hang."""
    t, x, z, w, d, toi, den = cong[:7]
    c2 = next(g for g in CONG[toi] if g[0] == den)
    W, W2 = kt(m)[0], kt(toi)[0]
    return {'Dong': ((W + W2) / 2, z - c2[2]), 'Tay': (-(W + W2) / 2, z - c2[2]),
            'Bac': (x - c2[1], mep(m, -1) - mep(toi, 1)), 'Nam': (x - c2[1], mep(m, 1) - mep(toi, -1))}[t]


def them(map_, tscn):
    c = open(tscn, encoding='utf8').read()
    c = c.replace('[ext_resource type="Script" path="res://canh/cong_canh.gd" id="s_cong"]' + NL + NL, '')   # xoa cong cu
    c = c.replace('[ext_resource type="Script" path="res://canh/canh_ben.gd" id="s_ben"]' + NL + NL, '')
    c = re.sub(r'\[sub_resource type="BoxShape3D" id="hop_cong_[^"]*"\]\nsize = [^\n]*\n\n', '', c)
    if '[node name="Cong" type="Node3D" parent="."]' in c:                      # nut cong luon o cuoi file
        c = c[:c.index('[node name="Cong" type="Node3D" parent="."]')]
    ds = CONG[map_]
    c = c.replace('[sub_resource', '[ext_resource type="Script" path="res://canh/cong_canh.gd" id="s_cong"]' + NL + NL
                  + '[ext_resource type="Script" path="res://canh/canh_ben.gd" id="s_ben"]' + NL + NL + '[sub_resource', 1)
    sr = [f'[sub_resource type="BoxShape3D" id="hop_cong_{t}"]{NL}size = Vector3({w}, 3, {d})' for t, x, z, w, d, *_ in ds]
    nd = c.index('[node '); c = c[:nd] + (NL + NL).join(sr) + NL + NL + c[nd:]
    n = ['[node name="Cong" type="Node3D" parent="."]']
    for t, x, z, w, d, toi, den, (dx, dz), huong, khoa in ds:
        n.append(f'[node name="{t}" type="Area3D" parent="Cong"]{NL}position = Vector3({x}, 0, {z}){NL}collision_layer = 0{NL}collision_mask = 2{NL}'
                 f'script = ExtResource("s_cong"){NL}toi = "{canh(toi) if toi else ""}"{NL}cong_den = "{den}"{NL}vao = Vector3({dx}, 0, {dz}){NL}'
                 f'huong_vao = "{huong}"{NL}khoa = "{khoa}"')
        n.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t}"]{NL}position = Vector3(0, 1.5, 0){NL}shape = SubResource("hop_cong_{t}")')
    n.append('[node name="Ben" type="Node3D" parent="."]')             # mot phan ban do ben canh ngoai mep (chi de nhin)
    W = kt(map_)[0]
    for g in ds:
        if g[5]:
            lx, lz = lech(map_, g); sau = abs(mep(map_, 1 if g[0] == 'Nam' else -1))
            n.append(f'[node name="{g[5]}" type="Node3D" parent="Ben"]{NL}position = Vector3({lx:g}, 0, {lz:g}){NL}'
                     f'script = ExtResource("s_ben"){NL}canh = "{canh(g[5])}"{NL}nua = Vector2({W / 2:g}, {sau:g})'
                     + (f'{NL}bo = PackedStringArray({", ".join(chr(34) + k + chr(34) for k in BO[map_, g[5]])})' if (map_, g[5]) in BO else '')
                     + (f'{NL}giu = PackedStringArray({", ".join(chr(34) + k + chr(34) for k in GIU[map_, g[5]])})' if (map_, g[5]) in GIU else ''))
    c = c.rstrip() + NL + NL + (NL + NL).join(n) + NL
    open(tscn, 'w', encoding='utf8', newline='\n').write(c)
    return len(ds)


if __name__ == '__main__':
    G = sys.argv[1]
    for m in sys.argv[2:] or list(CONG):
        print(m, them(m, f'{G}/canh/trung_chau/{m}/{m}.tscn'), 'cong')
