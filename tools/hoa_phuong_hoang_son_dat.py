# Phần hai của tools/hoa_phuong_hoang_son.py (chạy từ tệp đó): đặt vật, va chạm, người, lửa, gió, cổng.
P = []
def add(k, x, z, y=0., q=0.): P.append((k, x, y, z, q))
for k in ('mat_them', 'vach_them', 'vach_bac', 'vach_tay', 'vach_dong', 'vach_nam', 'bac_da', 'san_nha', 'nha_phai', 'mai_nha', 'san_dai', 'dai_dau'): add(k, 0, 0)
add('ghe_truong', 0, -28.6, TN + .3); add('ban_dai', 0, -24.6, TN + .08); add('trong_lon', 20.6, -19.8, T1); add('ban_thuoc', 26.6, -27.6, T1); add('ghe_dai', 27.0, -24.8, T1, 4); add('chan_lua', 34.5, -33.2, T1)
for i, (x, z) in enumerate(COC): add('coc_a' if (i + i // 4) % 2 == 0 else 'coc_b', x, z, 0, 37 * i % 90)
add('gia_dao', -17.9, -9.0, 0, 3); MX, MZ = -25.6, -7.9; add('khung_mai', MX, MZ); add('ban_da', 14.4, -7.6); [add('ghe_da', x, z) for x, z in ((17.0, -7.4), (11.8, -7.4), (14.4, -5.0))]; add('vo_ruou', 19.6, -8.8)
for x, z, y in ((-8.6, -9.0, 0), (8.6, -9.0, 0), (-14.6, -17.8, T1), (14.6, -17.8, T1), (-30.2, 12.2, 0), (29.9, 13.0, 0), (28.6, -14.6, T1)): add('cot_phuong', x, z, y)
for e in (-1, 1): add('chau_nho', e * 6.6, -17.4, T1); add('chau_nho', -36.4, 18.4 + e * 4.1)
for x, z, y, k in CAYV: add(k, x, z, y)
for x, z, y, k in ((-31.4, -20.6, T1, 'lieu_do'), (-35.4, 1.6, 0, 'lieu_do'), (-28.4, 29.4, 0, 'lieu_do_n'), (27.6, 28.8, 0, 'lieu_do'), (36.0, 19.4, 0, 'lieu_do_n'), (18.0, -27.8, T1, 'lieu_do_n'), (24.0, -9.0, 0, 'lieu_do'), (10.6, 29.6, 0, 'lieu_do_n'),
                   (-35.0, -9.6, 0, 'co_kho'), (-30.4, -4.6, 0, 'co_kho_n'), (-29.4, 26.2, 0, 'co_kho_n'), (-9.6, 30.2, 0, 'co_kho'), (18.4, 30.0, 0, 'co_kho_n'), (35.2, 23.0, 0, 'co_kho'), (-33.4, -24.0, T1, 'co_kho_n'), (-20.6, -29.6, T1, 'co_kho'), (-12.8, -9.3, 0, 'co_kho_n'),
                   (-34.4, 8.8, 0, 'da_vua'), (-33.2, 10.4, 0, 'da_nho_b'), (4.2, 28.6, 0, 'da_nho'), (6.0, 29.4, 0, 'da_vua'), (-15.4, 29.2, 0, 'da_nho'), (24.4, 24.8, 0, 'da_nho_b'), (29.0, 1.6, 0, 'da_nho'), (27.2, 15.6, 0, 'da_vua'), (-28.6, -14.4, T1, 'da_nho'), (-17.6, -28.8, T1, 'da_vua'), (17.0, -29.6, T1, 'da_nho')): add(k, x, z, y)
dung = {p[0] for p in P} | {'banh_mai'}
for k in list(MH): MH[k].save(OUT + f'{k}.obj') if k in dung else MH.pop(k)
at.im.save(OUT + 'bang_mau.png'); at2.im.save(OUT + 'bang_san.png'); san_ = ['mat_them', 'san_nha', 'san_dai']; mesh = {k: RES + f'{k}.obj' for k in MH}
HV = dict(ghe_truong=[(3.0, 1.9, 0, -.1)], ban_dai=[(7.0, 1.5, 0, 0)], trong_lon=[(4.0, 2.6, 0, 0)], ban_thuoc=[(4.4, 1.5, 0, 0)], ghe_dai=[(3.0, .9, 0, 0)], coc_a=[(1.3, 1.3, 0, 0)], coc_b=[(1.3, 1.3, 0, 0)], gia_dao=[(4.0, 1.2, 0, 0)], khung_mai=[(2.0, .9, 0, 0)], ban_da=[(2.7, 2.7, 0, 0)], ghe_da=[(.9, .9, 0, 0)], vo_ruou=[(2.8, 1.6, 0, .3)],
          cot_phuong=[(1.0, 1.0, 0, 0)], chau_nho=[(1.5, 1.4, 0, 0)], ho_duong=[(1.6, 1.4, 0, 0)], ho_duong_g=[(1.4, 1.2, 0, 0)], lieu_do=[(1.6, 1.0, 0, 0)], lieu_do_n=[(1.2, .8, 0, 0)], da_vua=[(2.2, 1.9, .3, 0)], da_nho=[(1.5, 1.2, .2, 0)])
SP = (-33., 18.4); cay_ = [k for k in MH if k.startswith(('ho_duong', 'lieu', 'co_kho'))]; mai_ = ['mai_nha']; vach_ = ['vach_bac', 'vach_tay', 'vach_dong', 'vach_nam']; nha_ = ['nha_phai', 'vach_them', 'bac_da']
MAT = {'mat_cc': (RES + 'bang_mau.png', [k for k in MH if k not in cay_ + mai_ + vach_ + nha_ + san_]), 'mat_san': (RES + 'bang_san.png', san_), 'mat_cay': (RES + 'bang_mau.png', cay_), 'mat_cg': (RES + 'bang_mau.png', nha_), 'mat_vach': (RES + 'bang_mau.png', vach_), 'mat_mai': (RES + 'bang_mau.png', mai_)}
TEP = OUT + 'phuong_hoang_son.tscn'; n = viet_canh(G, 'PhuongHoangSon', RES + 'nen.png', W0, D0, spawn=SP, gioi_min=(-43.6, -34.6), gioi_max=(37.6, 31.0), quai=False, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=MAT, hop_va_cham=HV, den=(), out=TEP)

# ======================== cảnh ========================
c = open(TEP, encoding='utf8').read(); ER, SR_, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
for s_, i_ in (('nguoi_cho', 's_nguoi'), ('cong_canh', 's_cong'), ('do_hoa_nhe', 's_nhe'), ('loi_dan', 's_dan'), ('mat_cao', 's_cao'), ('lua_chay', 's_lua'), ('gio_bien', 's_gio'), ('gio_cat', 's_cat'), ('tan_lua', 's_tan'), ('da_mai', 's_mai')): ext('Script', f'res://canh/{s_}.gd', i_)
ext('Shader', 'res://canh/khong_khi/vet_gio.gdshader', 'sh_vet'); la_ho_duong(OUT + 'la_ho_duong.png'); ext('Texture2D', RES + 'la_ho_duong.png', 't_la'); ext('ArrayMesh', RES + 'banh_mai.obj', 'm_banh_mai')
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
for k, bk in (('mat_cg', 2.6), ('mat_cay', 3.8), ('mat_vach', 3.4), ('mat_mai', 5.0)): i_ = c.index(f'id="{k}"'); j_ = c.index('ban_kinh = 1.9', i_); c = c[:j_] + f'ban_kinh = {bk}' + c[j_ + 14:]
sua('vat_lieu = SubResource("mat_khoi")', 'vat_lieu = SubResource("mat_khoi")\nmep_x = Vector2(-30, 100)')      # góc nhìn Xa: máy quay dừng trước mép map
RANH = []
def R2(x0, x1, z0, z1, q=0.): RANH.append((x1 - x0, z1 - z0, (x0 + x1) / 2, (z0 + z1) / 2, q))
R2(-40, -BW, ZT1 - .7, -10.2); R2(BW, XR0 + .4, ZT1 - .7, -10.2)                          # vách mặt nam của thềm
for e in (-1, 1): R2(*sorted((e * BW, e * (BW + .95))), -12, ZB + .9)                       # má bậc thang giữa
R2(XR0 - .7, XR0 + .5, ZR0 + .4, ZR1 - .2); R2(XR0 - .7, XR0 + .4, -37, -31)                # mép tây dốc đông, đầu đường lên Biển Lửa
R2(-39, -35.2, -36, -11); R2(-39, -36.4, -36, 14.2); R2(-39, -37.2, 22.7, 34); R2(-46, -38, 12.6, 14.9); R2(-46, -38, 21.9, 24.4); R2(37.5, 41, -40, 34); R2(-40, XR0 + .3, -36, -31.3); R2(-40, 40, 30.9, 33)
R2(-40.4, -28.4, 27.2, 30.6, -45.); R2(28.6, 40.6, 27.4, 30.8, 45.)                        # hai góc nam vát chéo
R2(31, 38, -34, -32.6)
for e in (-1, 1):
    R2(*sorted((e * 4.6, e * 15.6)), -21.0, -20.2); R2(*sorted((e * XB - .3, e * XB + .5)), -31, -20.4); R2(*sorted((e * XB, e * 15.6)), -31, -20.3)
    for x in (5.8, 9.7, 13.6): R2(e * x - .5, e * x + .5, ZT - .45, ZT + .55)
R2(-XB, XB, -31, ZS + .6); R2(7.6, 13.4, -30.4, -27.6); R2(-13.8, -8.8, -30.4, -28.3)
for a in ((DX0 - .1, DX1 + .1, DZ0 - .1, DZ0 + .75), (DX1 - .75, DX1 + .1, DZ0, DZ1), (DX0, 14.8, DZ1 - .75, DZ1 + .1), (20., DX1 + .1, DZ1 - .75, DZ1 + .1), (DX0 - .1, DX0 + .75, DZ0, DZ1)): R2(*a)
R2(14.1, 14.8, DZ1, 13.6); R2(20., 20.7, DZ1, 13.6)
N_.append('[node name="Ranh" type="StaticBody3D" parent="."]')
for i, (w, d, x_, z_, q) in enumerate(RANH): SR_.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, 14, {d:.2f})'); N_.append(f'[node name="Ranh{i}" type="CollisionShape3D" parent="Ranh"]{NL}position = Vector3({x_:.2f}, 3, {z_:.2f}){NL}' + (f'rotation_degrees = Vector3(0, {q:g}, 0){NL}' if q else '') + f'shape = SubResource("ranh_{i}")')
r2 = lambda x0, x1, z0, z1: f'Rect2({x0:g}, {z0:g}, {x1 - x0:g}, {z1 - z0:g})'
def mat_cao(ten, cao, mat, bac=()): N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}cao = {cao:g}{NL}mat = {r2(*mat)}' + (f'{NL}bac = Array[Rect2]([{", ".join(r2(*b[:4]) for b in bac)}]){NL}phia_thap = PackedStringArray({", ".join(chr(34) + b[4] + chr(34) for b in bac)})' if bac else ''))
mat_cao('MatThem', T1, (-38, XR0, -36, ZT1), [(-BW, BW, ZT1, ZB, 'nam')]); mat_cao('MatDoc', T1, (XR0, XR1 + 1, -40, ZR0), [(XR0, XR1 + 1, ZR0, ZR1, 'nam')]); mat_cao('MatNha', TN, (-15.2, 15.2, -31.4, -20.4), [(-4.6, 4.6, -20.4, -20.4 + 1.5 * TN / (TN - T1), 'nam')])
mat_cao('MatBuc', TN + .3, (-2.9, 2.9, -30.4, -26.4)); mat_cao('MatDai', HD_, (DX0, DX1, DZ0, DZ1), [(14.8, 20., DZ1, 13.6, 'nam')])
# ---- lửa, gió ----
for i, (x, y, z) in enumerate(((-6.6, T1, -17.4), (6.6, T1, -17.4), (-36.4, 0, 14.3), (-36.4, 0, 22.5))): N_.append(f'[node name="Lua{i}" type="Node3D" parent="."]{NL}position = Vector3({x}, {y + 1.74:g}, {z}){NL}script = ExtResource("s_lua"){NL}co = 1.25{NL}nang_den = {.9 if i != 2 else 0}{NL}tam_den = 5.0')
N_.append(f'[node name="DenNha" type="OmniLight3D" parent="."]{NL}position = Vector3(0, {TN + 5.6:g}, -23.8){NL}light_color = Color(1, 0.82, 0.58, 1){NL}light_energy = 2.2{NL}omni_range = 11.0{NL}omni_attenuation = 0.7')
N_.append(f'[node name="TanLua" type="Node3D" parent="."]{NL}position = Vector3(34.6, 6.4, -39.5){NL}script = ExtResource("s_tan"){NL}nang_den = 5.0{NL}tam_den = 13.0')
N_.append(f'[node name="BanhMai" type="Node3D" parent="." node_paths=PackedStringArray("tho", "banh")]{NL}position = Vector3({MX:g}, {YM:g}, {MZ:g}){NL}script = ExtResource("s_mai"){NL}tho = NodePath("../MaiDao"){NL}banh = NodePath("Banh"){NL}ban_kinh = {RM:g}'); N_.append(f'[node name="Banh" type="MeshInstance3D" parent="BanhMai"]{NL}material_override = SubResource("mat_cc"){NL}mesh = ExtResource("m_banh_mai")')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_vet"]{NL}shader = ExtResource("sh_vet"){NL}shader_parameter/mau = Vector3(1.0, 0.93, 0.74)'); N_.append(f'[node name="Gio" type="Node3D" parent="."]{NL}script = ExtResource("s_gio"){NL}chat = SubResource("m_vet")'); N_.append(f'[node name="GioCat" type="Node3D" parent="."]{NL}script = ExtResource("s_cat")')
# ---- người ----
DX = 'huong_dung = "xuong"'; RG = lambda v, n_, them='': f'rieng = {v}\n{DX}\nnhip = {n_}' + them; DUNG = lambda h: f'rieng = 0.0\nhuong_dung = "{h}"'; CK = lambda h, t, n_, lat=0: f'huong_dung = "{h}"\nnhip = {n_}\nchu_ky = {t}' + ('\nlat_viec = true' if lat else '')
NGUOI = [('DauTapNam', 'de_tu_dao', (15.8, HD_, 4.9), CK('phai', 3.2, 9.0)), ('DauTapNu', 'de_tu_dao_nu', (19.0, HD_, 5.1), CK('trai', 3.2, 9.0, 1)), ('GiaoDauDao', 'giao_dau', (-17.9, 0, 5.2), RG(.6, 6.0)),
         ('ChemCocNam', 'de_tu_dao', (-23.8, 0, 3.0), CK('phai', 3.0, 9.0)), ('ChemCocNu', 'de_tu_dao_nu', (-11.9, 0, 8.4), CK('trai', 2.6, 9.0, 1)), ('BeTapDao', 'be_dao', (-23.7, 0, 13.8), CK('phai', 2.8, 7.0, 1) + '\nco = 0.8'),
         ('MaiDao', 'mai_dao', (MX - .98, 0, MZ + .30), RG(1.0, 6.0)), ('DanhTrongPhuong', 'danh_trong', (17.6, T1, -18.0), CK('phai', 2.4, 10.0, 1)), ('ThuocBong', 'thuoc_bong', (23.4, T1, -25.8), RG(.55, 5.5)),
         ('DeTuNhaPhai', 'de_tu_dao', (-11.1, TN, -24.4), DUNG('xuong')), ('GacCuaTay', 'de_tu_dao', (-33.2, 0, 13.4), DUNG('xuong')),
         ('GanhRuou', 'phu_ganh', [(-37.6, 19.4, 0, ''), (-29, 19.6, 0, ''), (-4, 17.4, 0, ''), (4.4, 9.0, 0, ''), (5.4, 0.2, 0, ''), (8.6, -3.2, 0, ''), (18.0, -3.4, 0, ''), (19.6, -6.0, 5, 'len'), (18.0, -3.4, 0, ''), (8.6, -3.2, 0, ''), (4.2, 0.2, 0, ''), (3.2, 8.6, 0, ''), (-5, 16.0, 0, ''), (-29, 17.8, 0, ''), (-37.6, 17.6, 2, 'trai')], 'toc = 1.5')]
def v3(ds): return 'PackedVector3Array(' + ', '.join(f'{x:g}, 0, {z:g}' for x, z in ds) + ')'
for ten, a_, cho, them in NGUOI:
    if not any(f'"n_{a_}"' in e for e in ER): ext('Texture2D', f'res://canh/nguoi/{a_}.png', f'n_{a_}'); ext('Texture2D', f'res://canh/nguoi/{a_}_khoi.png', f'k_{a_}')
    vt = (f'position = Vector3({cho[0]:g}, {cho[1]:g}, {cho[2]:g}){NL}' if isinstance(cho, tuple) else f'duong = {v3([d[:2] for d in cho])}{NL}dung_tai = PackedFloat32Array({", ".join(str(d[2]) for d in cho)}){NL}nhin_tai = PackedStringArray({", ".join(chr(34) + d[3] + chr(34) for d in cho)}){NL}')
    N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_nguoi"){NL}{vt}anh = ExtResource("n_{a_}"){NL}khoi = ExtResource("k_{a_}"){NL}{them}')
N_.append(f'[node name="LoiDan" type="Node" parent="."]{NL}script = ExtResource("s_dan"){NL}chu = "Phượng Hoàng Sơn. Ở đây không ai hỏi ngươi từ đâu tới, chỉ hỏi có dám đi qua lửa không."')
# ---- cổng ----
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, x_, z_, y_, w, d, kh, them in (('Tay', -43.4, 18.4, 0, 1.0, 7.0, 'toi = "res://canh/hoa/pho_da_do/pho_da_do.tscn"\ncong_den = "Dong"', 'vao = Vector3(4.0, 0, 0)\nhuong_vao = "phai"'), ('BienLua', 34.5, -32.2, 0, 7.0, 1.6, 'toi = "res://canh/hoa/bien_lua/bien_lua.tscn"\ncong_den = "Tay"', 'vao = Vector3(0, 0, 3.4)\nhuong_vao = "xuong"')):
    SR_.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 16, {d})'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_:g}, {y_:g}, {z_:g}){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{kh}{NL}{them}'); N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 0.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR_) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.62, 0.32, 0.26, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.94, 0.74, 0.56, 1)'), ('light_color = Color(1, 0.92, 0.78, 1)', 'light_color = Color(1, 0.90, 0.72, 1)'),
               ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 62.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 80.0'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.03'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\nanh_hoa = ExtResource("t_la")\ncay_roi = PackedStringArray("ho_duong")\nco_buom = false\n\n[node name="ChienDau"')): sua(a_, b_)
open(TEP, 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat; atlas', at.cur, at2.cur, 'ranh', len(RANH), 'nguoi', len(NGUOI), 'tam giac', sum(len(MH[p[0]].v) // 3 for p in P), {k: len(m.v) // 3 for k, m in MH.items() if len(m.v) > 6000})
