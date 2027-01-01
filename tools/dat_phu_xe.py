"""Dat Phu Xe (canh/phu_xe/tram_xe.tscn) vao ban do cua 7 vung. Chay lai duoc nhieu lan; dung lai ban do nao thi chay lai lenh nay.
   python tools/dat_phu_xe.py        (o thu muc project)"""
import os, re
from PIL import Image
# ban do: (x, z cua Phu Xe, kieu "xe" / "ngua" / "khong", xe dau ben phai)
CHO = {'trung_chau/dich_tram': (-5.0, -4.5, 'khong', False),            # canh hai chiec xe co san cua Dich Tram
       'thuy/ben_cang': (4.6, 5.6, 'ngua', True), 'moc/cong_chinh': (0.1, 24.3, 'xe', False), 'hoa/cho_sa_mac': (33.0, -6.0, 'ngua', False),
       'kim/cho_tuyet': (8.6, 4.0, 'ngua', True), 'tho/dai_tuyen_tho': (8.0, 17.4, 'xe', True), 'hac_vuc/cong_do': (7.5, 22.1, 'xe', True)}
D = 'canh/phu_xe/'; KHO = 'canh/trung_chau/dich_tram/'


def xe():
    """Cat rieng hinh xe tu bang mau Dich Tram, de vung khac khong phai nap ca bang 4096."""
    ds = open(KHO + 'xe_0_l.obj').read().splitlines(); vt = [tuple(map(float, l.split()[1:3])) for l in ds if l.startswith('vt ')]
    u0, u1, v0, v1 = min(a for a, _ in vt), max(a for a, _ in vt), min(b for _, b in vt), max(b for _, b in vt)
    t = Image.open(KHO + 'bang_mau.png').convert('RGBA'); w, h = t.size
    t.crop((round(u0 * w), round((1 - v1) * h), round(u1 * w), round((1 - v0) * h))).save(D + 'xe.png')
    it = iter(vt); ra = []
    for l in ds:
        if l.startswith('vt '): a, b = next(it); l = f'vt {(a - u0) / (u1 - u0):.6f} {(b - v0) / (v1 - v0):.6f}'
        ra.append(l)
    open(D + 'xe.obj', 'w', newline='\n').write('\n'.join(ra) + '\n')


def dat(m, x, z, kieu, phai):
    f = f'canh/{m}/{m.split("/")[1]}.tscn'; s = open(f, encoding='utf8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'; s = s.replace('\r\n', '\n')
    s = re.sub(r'\[ext_resource type="PackedScene" path="res://canh/phu_xe/tram_xe.tscn" id="tram_xe"\]\n', '', s)
    s = re.sub(r'\n*\[node name="TramXe" parent="\."[^\]]*\]\n(?:[^\[\n][^\n]*\n)*', '\n', s)
    i = s.index('[ext_resource '); s = s[:i] + '[ext_resource type="PackedScene" path="res://canh/phu_xe/tram_xe.tscn" id="tram_xe"]\n' + s[i:]
    n = f'[node name="TramXe" parent="." instance=ExtResource("tram_xe")]\nposition = Vector3({x}, 0, {z})\nkieu = "{kieu}"\n' + ('ben_phai = true\n' if phai else '')
    j = s.find('[node name="Cong" type="Node3D" parent="."]')      # truoc nut Cong: tools/noi_ban_do.py cat bo moi thu tu nut nay tro di
    s = (s[:j].rstrip('\n') + '\n\n' + n + '\n' + s[j:]) if j > 0 else s.rstrip('\n') + '\n\n' + n
    open(f, 'w', encoding='utf8', newline='').write(s.replace('\n', nl)); print(m, (x, z), kieu)


if __name__ == '__main__':
    xe()
    for m, c in CHO.items(): dat(m, *c)
