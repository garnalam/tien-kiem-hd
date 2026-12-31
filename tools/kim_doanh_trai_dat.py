"""Đặt vật, va chạm, hiệu ứng, người và cổng của Doanh Trại (chạy từ kim_doanh_trai.py)."""
P = []
def add(k, x, z, y=0., q=0.): P.append((k, x, y, z, q))
def doan(x0, z0, x1, z1, n):
    for i in range(n):
        a, b = i / n, (i + 1) / n; X0, Z0, X1, Z1 = x0 + (x1 - x0) * a, z0 + (z1 - z0) * a, x0 + (x1 - x0) * b, z0 + (z1 - z0) * b; add(rao(math.hypot(X1 - X0, Z1 - Z0)), (X0 + X1) / 2, (Z0 + Z1) / 2, 0, math.degrees(math.atan2(-(Z1 - Z0), X1 - X0)))
ZB = ZT + SB; add('tuong_den', 0, 0); add('bac_da', 0, ZB)
for k, x, z, q in LEU: add(k, x, z, 0, q)
for x, z, q in NHA: add('nha_go', x, z, 0, q)
add('choi_canh', *CHOI); add('noi_lon', *NOI); add('trong_tran', *TRONG)
for x, z in BAN: add('ban_an', x, z)
for x, z in GO_N: add('nguoi_go', x, z)
for x, z in CHAU: add('chau_lua', x, z)
for x, z in CHAU_T: add('chau_lua', x, z, HW)
for x, z, l_ in DEN: add('cot_den_go2' if l_ else 'cot_den_go', x, z)
for x, z in CO: add('cot_co', x, z)
for k, x, z, q in (('gia_giao', -7.0, -7.4, 0), ('gia_giao', 12.4, -16.4, 0), ('gia_giao', 21.4, -16.4, 0), ('gia_giao', 19.2, 16.4, -10), ('bia_tap', 23.0, -.4, 0), ('bia_tap', 26.6, -.6, 0),
                   ('dong_cui', -28.2, 11.4, 14), ('thung_nuoc', -19.2, 5.9, 0), ('thung_nuoc', -27.4, 7.4, 0), ('thung', -18.4, -7.6, 0), ('thung', -28.4, 2.8, 0), ('thung', 17.4, 21.2, 0), ('thung_tron', -18.6, -10.0, 0), ('thung_tron', 7.0, 13.8, 0), ('thung_tron', 18.4, 13.6, 0), ('thung', -8.0, 21.6, 0), ('thung_tron', -29.0, -7.4, 0), ('thung', 29.0, 11.6, 0), ('thung_tron', -19.0, 19.4, 0)): add(k, x, z, 0, q)
doan(-30.6, -17.6, -30.6, 23.2, 5); doan(30.6, -17.4, 30.6, -.6, 2); doan(30.6, 6.0, 30.6, 23.2, 2); doan(-30.6, 23.4, -5.4, 25.4, 3); doan(5.4, 25.4, 30.6, 23.4, 3); doan(-5.4, 25.8, -5.0, 34.0, 1); doan(5.4, 25.8, 5.0, 34.0, 1); doan(31.2, -.9, 47.4, -.9, 2); doan(31.2, 6.1, 47.4, 6.1, 2)
for x_, z_ in VET_BUI: add('bui_tuyet', x_, z_)
for i, z_ in enumerate(np.arange(-14.6, 40, 4.0)):
    add(('tung', 'cum_thong', 'tung_to')[i % 3], -34.4 + rng.uniform(-.6, .6), z_); add(('thong_to', 'tung')[i % 2], -39.0 + rng.uniform(-.8, .8), z_ + 1.6); add('cum_thong', -44.6, z_ + .6)
    if not -4.6 < z_ < 21: add(('cum_thong', 'tung', 'tung_to')[i % 3], 34.6 + rng.uniform(-.6, .6), z_); add(('tung', 'thong_to')[i % 2], 39.4 + rng.uniform(-.8, .8), z_ + 1.4); add('cum_thong', 45.0, z_ + .6)
for x_ in (34.8, 39.6, 44.2): add('tung_nho', x_ + 1.4, -3.4); add('bui_tuyet', x_ - .6, 8.2); add('da_nho', x_ + 1.6, 9.4); add('da_tuyet', x_, 13.4); add('bui_tuyet', x_ + 2, 16.0); add('tung_nho', x_ + .8, 19.6)
for i, x_ in enumerate(np.arange(-29, 30, 4.4)):                                        # phía nam để thấp cho khỏi che trại: đá, bụi; thông lùi ra xa
    if abs(x_) > 8: add(('bui_tuyet', 'da_nho', 'da_tuyet')[i % 3], x_ + rng.uniform(-.8, .8), 27.8 + rng.uniform(-.3, .8)); add('tung_nho', x_ + 1.6 + rng.uniform(-.6, .6), 34.0 + rng.uniform(-.6, .6)); add('cum_thong', x_ - .8, 38.0)
for i, x_ in enumerate(np.arange(-46, 47, 3.9)):                                         # rừng ngoài tường thành (đứng trên mặt tường nhìn ra)
    add(('tung', 'cum_thong', 'tung_to', 'thong_to')[i % 4], x_ + rng.uniform(-.7, .7), -28.0 + rng.uniform(-.8, .8)); add(('cum_thong', 'tung_to', 'tung')[i % 3], x_ + 2 + rng.uniform(-.7, .7), -33.4 + rng.uniform(-.9, .9)); add(('tung', 'thong_to')[i % 2], x_ + rng.uniform(-.7, .7), -39.2)
for x_, z_ in ((-7.6, 28.0), (7.8, 28.4), (-7.0, 32.4), (7.4, 33.6)): add('da_nho', x_, z_)
for x_, z_ in ((-33.0, 9.0), (33.6, 15.0), (-9.4, 30.8), (33.4, -9.4), (9.6, 31.4)): add('da_tuyet', x_, z_)
for k, m in MH.items(): m.save(OUT + f'{k}.obj')
at.im.save(OUT + 'bang_mau.png'); mesh = {k: RES + f'{k}.obj' for k in MH}
HV = dict(leu_lon=[(2 * LW + .3, 6.9, 0, -3.3)], leu_linh=[(2 * LW * .925 + .3, 6.3, 0, -3.0)], leu_nho=[(2 * LN + .3, 5.3, 0, -2.5)], nha_go=[(2 * WG + 1.0, 6.2, 0, -2.2)], choi_canh=[(5.0, 5.0, 0, 0)], noi_lon=[(4.2, 4.2, 0, 0), (6.4, 1.0, 0, 0)], trong_tran=[(3.8, 2.4, 0, 0)], ban_an=[(3.6, 1.8, 0, .4)], gia_giao=[(3.8, 1.0, 0, -.3)], bia_tap=[(1.8, .9, 0, -.2)],
          chau_lua=[(1.9, 1.5, 0, -.2)], cot_den_go=[(.9, .8, -.4, -.1)], cot_den_go2=[(.9, .8, .4, -.1)], cot_co=[(1.2, 1.0, 0, 0)], nguoi_go=[(1.5, .9, 0, -.1)], thung=[(2.4, 1.4, 0, -.5)], thung_tron=[(2.2, 1.2, 0, -.5)], thung_nuoc=[(1.6, 1.1, 0, -.2)], dong_cui=[(3.3, 1.5, 0, -.5)], da_tuyet=[(3.2, 1.8, 0, -.6)], da_nho=[(2.0, 1.1, 0, -.4)])
n = viet_canh(G, 'DoanhTrai', RES + 'nen.png', W0, D0, spawn=(0, 26.4), gioi_min=(-30.0, -21.9), gioi_max=(38.2, 32.4), quai=False, cam_z=26.4 + 30.2, vat=P, mesh=mesh, vat_lieu={'mat_dt': (RES + 'bang_mau.png', list(MH))}, hop_va_cham=HV, den=('cot_den_go', 'cot_den_go2'), out=OUT + 'doanh_trai.tscn')
c = open(OUT + 'doanh_trai.tscn', encoding='utf8').read(); ER, SR, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
for s_, i_ in (('tuyet_roi', 's_tuyet'), ('nguoi_cho', 's_nguoi'), ('cong_canh', 's_cong'), ('lua_chay', 's_lua'), ('hieu_ung_ren', 's_ren'), ('mat_cao', 's_cao'), ('do_hoa_nhe', 's_nhe')): ext('Script', f'res://canh/{s_}.gd', i_)
ext('Texture2D', RES + 'tuyet_ngoai.png', 't_tuyet'); ext('Texture2D', 'res://canh/kim/kim_dien/nui.png', 't_nui')
# ---- ranh va chạm: (rộng, sâu, x, z, đáy, đỉnh) ----
RANH = []
def ranh(a, b, c_, e, y0=0., y1=2.5): RANH.append((b - a, e - c_, (a + b) / 2, (c_ + e) / 2, y0, y1))
for s in (-1, 1):
    ranh(*sorted((s * 4.4, s * 48)), ZT - DWA, ZT + .2, 0, HW - .9); ranh(*sorted((s * 3.55, s * 4.6)), ZT - .5, ZB + .7, 0, HW + 3); ranh(*sorted((s * 4.4, s * 30)), ZT - .5, ZT + .1, HW - .4, HW + 3); ranh(*sorted((s * 9.0, s * 12.6)), ZT - DWA, ZT, HW - .4, HW + 3)
    [ranh(x - 1.5, x + 1.5, ZT, ZT + .9) for x in (s * 11, s * 27)]
    ranh(*sorted((s * 5.0, s * 31)), 23.9, 25.6); ranh(*sorted((s * 4.8, s * 5.8)), 25, 35)
ranh(-13, 13, ZT - DWA - .4, ZT - DWA + .6, HW - .4, HW + 3)
ranh(-31.2, -30.1, -18, 25); ranh(30.1, 31.2, -18, -.3); ranh(30.1, 31.2, 5.7, 25); ranh(30.2, 42, -1.4, -.4); ranh(30.2, 42, 5.7, 6.7)
N_.append('[node name="Ranh" type="StaticBody3D" parent="."]')
for i, (w, d, x, z, y0, y1) in enumerate(RANH):
    SR.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, {y1 - y0:.2f}, {d:.2f})'); N_.append(f'[node name="Ranh{i}" type="CollisionShape3D" parent="Ranh"]{NL}position = Vector3({x:.2f}, {(y0 + y1) / 2:.2f}, {z:.2f}){NL}shape = SubResource("ranh_{i}")')
N_.append(f'[node name="MatTuong" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}mat = Rect2(-13, {ZT - DWA:g}, 26, {DWA:g}){NL}cao = {HW:g}{NL}bac = Array[Rect2]([Rect2(-3.7, {ZT:g}, 7.4, {SB:g})]){NL}phia_thap = PackedStringArray("nam")')
N_.append(f'[node name="TuyetRoi" type="Node3D" parent="." node_paths=PackedStringArray("muc_tieu")]{NL}script = ExtResource("s_tuyet"){NL}muc_tieu = NodePath("../NhanVat"){NL}so_hat = 520')
SR += [f'[sub_resource type="StandardMaterial3D" id="m_tuyet"]{NL}albedo_texture = ExtResource("t_tuyet"){NL}texture_filter = 0{NL}roughness = 1.0{NL}uv1_scale = Vector3(150, 92, 1)', f'[sub_resource type="PlaneMesh" id="q_tuyet"]{NL}material = SubResource("m_tuyet"){NL}size = Vector2(200, 122)',
       f'[sub_resource type="StandardMaterial3D" id="m_nui"]{NL}shading_mode = 0{NL}albedo_texture = ExtResource("t_nui"){NL}texture_filter = 0', f'[sub_resource type="QuadMesh" id="q_nui"]{NL}material = SubResource("m_nui"){NL}size = Vector2(160, 64)']
N_.append(f'[node name="TuyetNgoai" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, -0.06, 0){NL}cast_shadow = 0{NL}mesh = SubResource("q_tuyet")'); N_.append(f'[node name="NuiXa" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, 27, -66){NL}cast_shadow = 0{NL}mesh = SubResource("q_nui")')
# ---- hiệu ứng: lửa chậu, bếp dưới nồi, hơi nồi, hơi bát, khói ống khói, đèn cửa ----
def hu(ten, x, y, z, s_, **kw): N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}position = Vector3({x:.2f}, {y:.2f}, {z:.2f}){NL}script = ExtResource("{s_}")' + ''.join(f'{NL}{k} = {v}' for k, v in kw.items()))
def den(ten, x, y, z, e, r): N_.append(f'[node name="{ten}" type="OmniLight3D" parent="."]{NL}position = Vector3({x:.2f}, {y:.2f}, {z:.2f}){NL}light_color = Color(1, 0.74, 0.42, 1){NL}light_energy = {e}{NL}omni_range = {r}')
def tu(X, Z, q, x, z): c_, s_ = math.cos(math.radians(q)), math.sin(math.radians(q)); return X + x * c_ + z * s_, Z - x * s_ + z * c_
for i, (x, z) in enumerate(CHAU): hu(f'Lua{i}', x, 1.98, z + .2, 's_lua', co=.9, nang_den=2.0, tam_den=6.5)
for i, (x, z) in enumerate(CHAU_T): hu(f'LuaT{i}', x, HW + 1.98, z + .2, 's_lua', co=.9, nang_den=1.8, tam_den=6.0)
hu('LuaBep', NOI[0], .45, NOI[1] + .9, 's_lua', co=1.0, nang_den=2.4, tam_den=6.5); hu('LuaBep2', NOI[0] - .8, .4, NOI[1] + .7, 's_lua', co=.6, nang_den=.0, tam_den=1.0); hu('HoiNoi', NOI[0], 2.9, NOI[1], 's_ren', kieu='"hoi"'); hu('HoiNoi2', NOI[0] + .7, 2.8, NOI[1] + .4, 's_ren', kieu='"hoi"')
for i, (x, z) in enumerate(BAN): hu(f'HoiBan{i}', x + .4, 1.6, z + .2, 's_ren', kieu='"hoi"')
for i, (x, z, q) in enumerate(NHA):
    a_, b_ = tu(x, z, q, *OKG); i or hu(f'Khoi{i}', a_, NOCG + 1.35, b_, 's_ren', kieu='"khoi"', co=.42)
    for j, w_ in enumerate((-2.6, .8, 3.0)): a_, b_ = tu(x, z, q, w_, 1.5); den(f'DenNha{i}{j}', a_, 2.4, b_, 1.2, 4.6)
for i, (k, x, z, q) in enumerate(LEU): a_, b_ = tu(x, z, q, 0, 1.2); den(f'DenLeu{i}', a_, 1.9, b_, .9, 4.2)
# ---- người ----
NGUOI = []; CK = 2.4
def ng(ten, a_, x, z, them, y=0.): NGUOI.append((ten, a_, x, z, them, y))
for i, (x, z) in enumerate(HANG): ng(f'LinhTap{i}', 'linh_tap', x, z, f'huong_dung = "phai"{NL}chu_ky = {CK}{NL}nhip = 9.0{NL}lech = 0.75')
ng('DoiTruongThuong', 'doi_truong_thuong', 26.0, -8.4, f'chu_ky = {2 * CK}{NL}nhip = 7.0{NL}tho = true')
ng('LinhBep', 'linh_bep', -15.3, 6.0, 'rieng = 0.5'); ng('LinhTrong', 'linh_trong', TRONG[0] + 2.7, TRONG[1] + .5, f'chu_ky = {CK}{NL}nhip = 9.0{NL}huong_dung = "trai"')
ng('LinhGacBac', 'linh_gac_gia', 5.9, -9.4, 'rieng = 0.3\nnhip = 6.0'); ng('LinhGacNam', 'linh_tuan', -3.6, 23.6, 'huong_dung = "phai"'); ng('LinhKho', 'linh_cu', -21.4, -7.6, 'rieng = 0.4'); ng('ThayThuocTrai', 'lao_gia_thuoc', -26.8, .7, 'rieng = 0.7')
ng('LinhGacChoi', 'linh_tuan', CHOI[0], CHOI[1] + 1.2, 'huong_dung = "xuong"', YS); ng('LinhTuong0', 'linh_tuan', -16.0, -20.2, 'huong_dung = "xuong"', HW); ng('LinhTuong1', 'linh_tuan', 16.0, -20.2, 'huong_dung = "xuong"', HW)
for i, (x, z) in enumerate(BAN):
    ng(f'LinhAn{i}0', 'linh_ngoi_tay', x - 2.35, z + .15, 'huong_dung = "phai"\nrieng = 0.0'); ng(f'LinhAn{i}1', 'linh_ngoi_tay', x + 2.35, z + .1, 'huong_dung = "trai"\nrieng = 0.35')
    ng(f'LinhAn{i}2', 'linh_ngoi', x - .8, z - .95, 'rieng = 0.12'); ng(f'LinhAn{i}3', 'linh_ngoi', x + .85, z - .9, 'rieng = 0.06')
for a_ in dict.fromkeys(n_[1] for n_ in NGUOI): ext('Texture2D', f'res://canh/nguoi/{a_}.png', f'n_{a_}'); ext('Texture2D', f'res://canh/nguoi/{a_}_khoi.png', f'k_{a_}')
for ten, a_, x, z, them, y in NGUOI: N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}position = Vector3({x:.2f}, {y:g}, {z:.2f}){NL}script = ExtResource("s_nguoi"){NL}anh = ExtResource("n_{a_}"){NL}khoi = ExtResource("k_{a_}"){NL}{them}')
N_.append('[node name="ChanNguoi" type="StaticBody3D" parent="."]'); SR.append(f'[sub_resource type="BoxShape3D" id="hop_nguoi"]{NL}size = Vector3(0.7, 2, 0.5)')      # lính đứng tập, ngồi ăn: không đi xuyên qua người
for ten, a_, x, z, them, y in NGUOI:
    if y == 0: N_.append(f'[node name="C{ten}" type="CollisionShape3D" parent="ChanNguoi"]{NL}position = Vector3({x:.2f}, 1, {z:.2f}){NL}shape = SubResource("hop_nguoi")')
# ---- cổng ----
CONG = [('Nam', 0, 0, 31.8, (9.0, 1.6), f'toi = "res://canh/kim/dong_tuyet/dong_tuyet.tscn"{NL}cong_den = "Nam"{NL}vao = Vector3(0, 0, -3.6){NL}huong_vao = "len"'),
        ('Bac', 0, HW, -21.4, (7.0, 1.4), f'toi = "res://canh/kim/thanh_luy_hac_bien/thanh_luy_hac_bien.tscn"{NL}cong_den = "Nam"{NL}vao = Vector3(0, 0, 2.2){NL}huong_vao = "xuong"'), ('Dong', 37.4, 0, 2.6, (1.6, 5.6), f'toi = "res://canh/kim/thap_thiet_ve/thap_thiet_ve.tscn"{NL}cong_den = "Nam"{NL}vao = Vector3(-3.4, 0, 0){NL}huong_vao = "trai"')]
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, x_, y_, z_, (w, d), them in CONG:
    SR.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 3, {d})'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_:.2f}, {y_:g}, {z_:.2f}){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{them}'); N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 1.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); nd_ = c.index('[node '); c = c[:nd_] + (NL + NL).join(SR) + NL + NL + c[nd_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
exec(khuc(LM, 'for a_, b_ in ((\'background_color', 'open(OUT'), globals())
open(OUT + 'doanh_trai.tscn', 'w', encoding='utf8', newline='\n').write(c); print('xong', n, 'vat,', len(RANH), 'ranh,', len(NGUOI), 'nguoi, atlas', at.cur)
# ---- mặt trước Tháp Thiết Vệ ở phía đông, dời cổng Dong tới cửa tháp ----
import runpy; runpy.run_path(os.path.join(here, 'kim_doanh_trai_thap.py'), run_name='__main__')
