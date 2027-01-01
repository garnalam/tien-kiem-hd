# Phần hai của tools/hoa_xich_viem_giao.py (chạy từ tệp đó): đặt vật, va chạm, người, lửa, phi tiêu, cổng.
P = []
def add(k, x, z, y=0., q=0.): P.append((k, x, y, z, q))
for k in ('long_san', 'vach_bac', 'vach_tay', 'vach_dong', 'vach_nam', 'san_dien', 'dien_tho', 'phong_t', 'phong_d'): add(k, 0, 0)
add('be_lua', 0, -26.6, TT); [add('tru_den', e * 5.1, -23.9, TT) for e in (-1, 1)]
for i, (x, z) in enumerate(COT): add('cot_a' if i % 2 == 0 else 'cot_b', x, z, -HS, (8, -14, 12, -6, 16, -10)[i])
for x, z in DEN8: add('den_da', x, z)
TDT = [(-32.2, .3), (-32.0, 9.9)]; add('tru_den', *TDT[0]); add('den_da', *TDT[1])
add('gia_tieu', -16.2, -21.5, 0, 4); add('gia_tieu', 16.2, -21.5, 0, -4); [add('cot_tieu', e * 12.4, -20.6) for e in (-1, 1)]; add('cot_tieu', -29.2, -.4)
BX, BZ = 29.2, -4.0; add('ban_da', BX, BZ); add('ghe_da', BX + .3, BZ + 2.7)
for x, z, k in CAYV: add(k, x, z)
for x, z, k in ((-31.8, 13.0, 'lieu_do'), (33.4, 9.2, 'lieu_do'), (23.4, 25.2, 'lieu_do'), (-14.8, 28.4, 'lieu_do_n'), (13.4, 28.4, 'lieu_do_n'), (32.4, -8.8, 'lieu_do_n'), (-31.6, -6.0, 'lieu_do_n'),
                (-30.8, 16.6, 'co_kho'), (-27.6, 22.0, 'co_kho_n'), (-22.4, 26.4, 'co_kho'), (-17.0, 28.6, 'co_kho_n'), (-6.6, 29.2, 'co_kho'), (5.2, 29.4, 'co_kho_n'), (16.2, 28.4, 'co_kho'), (26.2, 23.6, 'co_kho_n'), (30.6, 19.8, 'co_kho'), (34.0, 5.0, 'co_kho_n'), (33.4, -4.8, 'co_kho'), (-31.8, -8.6, 'co_kho'), (-28.6, -13.4, 'co_kho_n'), (29.4, -12.6, 'co_kho'), (-20.6, -21.6, 'co_kho_n'), (20.8, -21.4, 'co_kho_n'), (32.8, 13.2, 'co_kho_n'),
                (-29.4, 20.4, 'da_vua'), (-28.2, 19.0, 'da_nho_b'), (28.0, 22.8, 'da_nho'), (-2.0, 29.6, 'da_vua'), (.2, 29.2, 'da_nho_b'), (10.0, 29.2, 'da_nho'), (33.8, .6, 'da_nho'), (30.6, -10.6, 'da_vua'), (-31.8, -11.6, 'da_nho_b'),
                (-29.2, 17.6, 'co_kho_n'), (-31.2, 18.0, 'co_kho_n'), (-26.4, 22.8, 'co_kho'), (-24.0, 25.4, 'co_kho_n'), (-19.6, 27.6, 'co_kho'), (-5.4, 29.6, 'co_kho_n'), (6.6, 29.8, 'co_kho'), (17.6, 27.8, 'co_kho_n'), (19.0, 28.0, 'co_kho'), (24.8, 24.6, 'co_kho_n'), (29.2, 21.2, 'co_kho_n'), (34.2, 6.6, 'co_kho'), (33.6, 11.4, 'co_kho_n'), (-30.2, -13.4, 'co_kho'), (28.2, -14.2, 'co_kho_n'), (-22.0, -20.6, 'co_kho'), (22.2, -20.4, 'co_kho')): add(k, x, z)
dung = {p[0] for p in P} | {'tieu'}
for k in list(MH): MH[k].save(OUT + f'{k}.obj') if k in dung else MH.pop(k)
at.im.save(OUT + 'bang_mau.png'); at2.im.save(OUT + 'bang_san.png'); san_ = ['long_san', 'san_dien']; mesh = {k: RES + f'{k}.obj' for k in MH}
HV = dict(be_lua=[(4.2, 2.4, 0, 0), (2.4, 4.2, 0, 0), (3.4, 3.4, 0, 0)], cot_a=[(2.1, 2.1, 0, 0)], cot_b=[(2.1, 2.1, 0, 0)], den_da=[(1.0, 1.0, 0, 0)], tru_den=[(1.2, 1.2, 0, 0)], gia_tieu=[(4.5, 1.3, 0, 0)], cot_tieu=[(1.0, 1.0, 0, 0)], ban_da=[(5.3, 2.1, 0, 0)], ghe_da=[(.9, .9, 0, 0)],
          ho_duong_g=[(1.4, 1.2, 0, 0)], lieu_do=[(1.6, 1.0, 0, 0)], lieu_do_n=[(1.2, .8, 0, 0)], da_vua=[(2.2, 1.9, .3, 0)], da_nho=[(1.5, 1.2, .2, 0)])
SP = (-35., ZCG); cay_ = [k for k in MH if k.startswith(('ho_duong', 'lieu', 'co_kho'))]; vach_ = ['vach_bac', 'vach_tay', 'vach_dong', 'vach_nam']; nha_ = ['dien_tho', 'phong_t', 'phong_d']
MAT = {'mat_cc': (RES + 'bang_mau.png', [k for k in MH if k not in cay_ + vach_ + nha_ + san_]), 'mat_san': (RES + 'bang_san.png', san_), 'mat_cay': (RES + 'bang_mau.png', cay_), 'mat_cg': (RES + 'bang_mau.png', nha_), 'mat_vach': (RES + 'bang_mau.png', vach_)}
TEP = OUT + 'xich_viem_giao.tscn'; n = viet_canh(G, 'XichViemGiao', RES + 'nen.png', W0, D0, spawn=SP, gioi_min=(-44.6, -31.4), gioi_max=(35.0, 30.4), quai=False, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=MAT, hop_va_cham=HV, den=(), out=TEP)

# ======================== cảnh ========================
c = open(TEP, encoding='utf8').read(); ER, SR_, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
for s_, i_ in (('nguoi_cho', 's_nguoi'), ('cong_canh', 's_cong'), ('do_hoa_nhe', 's_nhe'), ('loi_dan', 's_dan'), ('mat_cao', 's_cao'), ('lua_chay', 's_lua'), ('gio_bien', 's_gio'), ('tan_lua', 's_tan'), ('quang_lua', 's_quang'), ('tieu_doi', 's_tieu')): ext('Script', f'res://canh/{s_}.gd', i_)
ext('Shader', 'res://canh/khong_khi/vet_gio.gdshader', 'sh_vet'); la_ho_duong(OUT + 'la_ho_duong.png'); ext('Texture2D', RES + 'la_ho_duong.png', 't_la'); ext('ArrayMesh', RES + 'tieu.obj', 'm_tieu')
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
sua('vat_lieu = SubResource("mat_khoi")', 'vat_lieu = SubResource("mat_khoi")\nmep_x = Vector2(-31, 100)')      # góc nhìn Xa: máy quay dừng trước mép map
sua('res://canh/khong_khi/nen.gdshader', 'res://canh/khong_khi/nen_ke.gdshader')
for k, bk in (('mat_cg', 2.6), ('mat_cay', 3.8), ('mat_vach', 3.4)): i_ = c.index(f'id="{k}"'); j_ = c.index('ban_kinh = 1.9', i_); c = c[:j_] + f'ban_kinh = {bk}' + c[j_ + 14:]
RANH = []
def R2(x0, x1, z0, z1, q=0.): RANH.append((x1 - x0, z1 - z0, (x0 + x1) / 2, (z0 + z1) / 2, q))
for (a, b), (e, f_) in zip(VUNG, VUNG[1:] + VUNG[:1]):                                      # tường vô hình bám đúng đường viền sân
    L = math.hypot(e - a, f_ - b)
    if a < -55 and e < -55: continue
    ux, uz = (e - a) / L, (f_ - b) / L; RANH.append((L + .5, 1.6, (a + e) / 2 + uz * .8, (b + f_) / 2 - ux * .8, -math.degrees(math.atan2(uz, ux))))
for x, z, g in PH: s_, c_ = math.sin(math.radians(g)), math.cos(math.radians(g)); RANH.append((5.6, 1.0, x + .45 * s_, z + .45 * c_, g))
for e in (-1, 1):
    R2(*sorted((e * BWD, e * (XT + .6))), ZT - .3, ZT + .35); R2(*sorted((e * BWD, e * (BWD + .85))), ZT, ZT + SAUB); R2(*sorted((e * 8.6, e * 10.9)), -29.6, -27.6)
R2(-XT, XT, -32.4, ZS + .8)
N_.append('[node name="Ranh" type="StaticBody3D" parent="."]')
for i, (w, d, x_, z_, q) in enumerate(RANH): SR_.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, 14, {d:.2f})'); N_.append(f'[node name="Ranh{i}" type="CollisionShape3D" parent="Ranh"]{NL}position = Vector3({x_:.2f}, 3, {z_:.2f}){NL}' + (f'rotation_degrees = Vector3(0, {q:.2f}, 0){NL}' if q else '') + f'shape = SubResource("ranh_{i}")')
r2 = lambda x0, x1, z0, z1: f'Rect2({x0:g}, {z0:g}, {x1 - x0:g}, {z1 - z0:g})'
N_.append(f'[node name="MatDien" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}cao = {TT:g}{NL}mat = {r2(-XT - .6, XT + .6, -33, ZT)}{NL}bac = Array[Rect2]([{r2(-BWD, BWD, ZT, ZT + SAUB)}]){NL}phia_thap = PackedStringArray("nam")')
RD_ = BR[2] - .3; N_.append(f'[node name="MatLong" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}cao = {-HS:g}{NL}da_giac = PackedVector2Array({", ".join(f"{CX + RD_ * math.sin(2 * math.pi * i / 32):.2f}, {CZ + RD_ * math.cos(2 * math.pi * i / 32):.2f}" for i in range(32))}){NL}doc_ra = {BR[0] + .25 - RD_:g}')
# ---- lửa, đèn, gió ----
N_.append(f'[node name="LuaTho" type="Node3D" parent="."]{NL}position = Vector3(0, {TT + 2.42:g}, -26.6){NL}script = ExtResource("s_lua"){NL}co = 2.5{NL}nang_den = 3.4{NL}tam_den = 17.0')
N_.append(f'[node name="TanLua" type="Node3D" parent="."]{NL}position = Vector3(0, {TT + 3.4:g}, -26.4){NL}script = ExtResource("s_tan"){NL}hop = Vector3(1.6, 0.3, 1.2){NL}so_hat = 26{NL}nang_den = 0.0{NL}tam_den = 0.5')
for i, (x, z, g) in enumerate(PH): s_, c_ = math.sin(math.radians(g)), math.cos(math.radians(g)); N_.append(f'[node name="NhaDen{i}" type="Node3D" parent="."]{NL}position = Vector3({x + 1.5 * s_:.2f}, 2.7, {z + 1.5 * c_:.2f})'); N_.append(f'[node name="Den" type="OmniLight3D" parent="NhaDen{i}"]{NL}light_color = Color(1, 0.62, 0.3, 1){NL}light_energy = 0.8{NL}omni_range = 8.0')
QD = [(x, 1.16, z, 3.4) for x, z in DEN8 + TDT[1:]] + [(x, 2.45, z, 4.0) for x, z in TDT[:1]] + [(e * 5.1, TT + 2.45, -23.9, 3.8) for e in (-1, 1)] + [(BX - 1.8, 1.6, BZ + .1, 3.2), (0, TT + 3.3, -26.6, 9.0)]
for x, z, g in PH:
    for e in (-1, 1): s_, c_ = math.sin(math.radians(g)), math.cos(math.radians(g)); QD.append((x + e * 2.9 * c_ + .4 * s_, 2.8, z - e * 2.9 * s_ + .4 * c_, 3.2))
N_.append(f'[node name="QuangDen" type="MultiMeshInstance3D" parent="."]{NL}script = ExtResource("s_quang"){NL}cho = PackedVector4Array({", ".join(f"{v:.2f}" for q in QD for v in q)})')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_vet"]{NL}shader = ExtResource("sh_vet"){NL}shader_parameter/mau = Vector3(0.95, 0.72, 0.66)'); N_.append(f'[node name="Gio" type="Node3D" parent="."]{NL}script = ExtResource("s_gio"){NL}chat = SubResource("m_vet")')
# ---- người ----
DX = 'huong_dung = "xuong"'; RG = lambda v, n_, them='': f'rieng = {v}\n{DX}\nnhip = {n_}' + them; DUNG = lambda h: f'rieng = 0.0\nhuong_dung = "{h}"'
TX, TZ, HX, HZ = -3.4, 7.2, 4.4, 2.6
NGUOI = [('ThayTieu', 'thay_tieu', (TX, -HS, TZ), DUNG('phai')), ('HocTroTieu', 'hoc_tro_tieu', (HX, -HS, HZ), DUNG('trai')), ('BaGiuLua', 'ba_giu_lua', (-3.3, TT, -25.2), RG(.55, 4.5)), ('DoTin', 'do_tin', (25.4, 0, -3.4), RG(.6, 4.5)),
         ('GacRungDa', 'de_tu_tieu', (-27.0, 0, .2), DUNG('xuong')), ('DeTuGiaTieu', 'de_tu_tieu', (-18.0, 0, -19.4), DUNG('phai')), ('DeTuNghi', 'de_tu_tieu', (20.6, 0, 19.0), DUNG('trai')),
         ('BeNhatTieu', 'be_nhat_tieu', [(-11.6, 6.6, 4, 'rieng'), (-12.6, 1.2, 0, ''), (-9.6, -3.2, 4, 'rieng'), (-7.6, -7.4, 0, ''), (-2.4, -9.6, 5, 'rieng'), (3.0, -9.2, 3, 'rieng'), (-1.6, -7.6, 0, ''), (-7.0, -2.0, 0, ''), (-7.6, 5.4, 4, 'rieng')], 'toc = 1.2\nco = 0.78\nnhip = 5.0')]
def v3(ds): return 'PackedVector3Array(' + ', '.join(f'{x:g}, 0, {z:g}' for x, z in ds) + ')'
for ten, a_, cho, them in NGUOI:
    if not any(f'"n_{a_}"' in e for e in ER): ext('Texture2D', f'res://canh/nguoi/{a_}.png', f'n_{a_}'); ext('Texture2D', f'res://canh/nguoi/{a_}_khoi.png', f'k_{a_}')
    vt = (f'position = Vector3({cho[0]:g}, {cho[1]:g}, {cho[2]:g}){NL}' if isinstance(cho, tuple) else f'duong = {v3([d[:2] for d in cho])}{NL}dung_tai = PackedFloat32Array({", ".join(str(d[2]) for d in cho)}){NL}nhin_tai = PackedStringArray({", ".join(chr(34) + d[3] + chr(34) for d in cho)}){NL}')
    N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_nguoi"){NL}{vt}anh = ExtResource("n_{a_}"){NL}khoi = ExtResource("k_{a_}"){NL}{them}')
N_.append(f'[node name="TieuDoi" type="Node3D" parent="." node_paths=PackedStringArray("thay", "tro")]{NL}script = ExtResource("s_tieu"){NL}thay = NodePath("../ThayTieu"){NL}tro = NodePath("../HocTroTieu"){NL}luoi = ExtResource("m_tieu"){NL}anh = ExtResource("tex_mat_cc"){NL}cot = PackedVector3Array({", ".join(f"{COT[i][0]:.2f}, {-HS + y:g}, {COT[i][1]:.2f}" for i, y in ((5, 2.5), (0, 3.0), (2, 2.6)))})')
N_.append(f'[node name="LoiDan" type="Node" parent="."]{NL}script = ExtResource("s_dan"){NL}chu = "Xích Viêm Giáo. Muốn được ném, trước hết phải học bắt."')
# ---- cổng ----
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, x_, z_, y_, w, d, kh, them in (('Tay', -44.2, ZCG, 0, 1.0, 7.6, 'toi = "res://canh/hoa/pho_da_do/pho_da_do.tscn"\ncong_den = "Nam"', 'vao = Vector3(4.0, 0, 0)\nhuong_vao = "phai"'), ('CuaDa', XCD, -30.4, TT, 2.0, 1.4, 'khoa = "Cửa đá đóng kín, bên trong không nghe tiếng gì."', 'vao = Vector3(0, 0, 3)\nhuong_vao = "xuong"')):
    SR_.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 16, {d})'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_:g}, {y_:g}, {z_:g}){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{kh}{NL}{them}'); N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 0.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR_) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.17, 0.16, 0.32, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.36, 0.28, 0.48, 1)'), ('light_color = Color(1, 0.92, 0.78, 1)', 'light_color = Color(1, 0.78, 0.60, 1)'), ('light_energy = 0.8\nshadow_enabled', 'light_energy = 0.56\nshadow_enabled'),
               ('ambient_light_color = Color(0.66, 0.72, 0.9, 1)', 'ambient_light_color = Color(0.60, 0.58, 0.86, 1)'), ('ambient_light_energy = 0.42', 'ambient_light_energy = 0.46'),
               ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 62.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 80.0'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.03'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\nanh_hoa = ExtResource("t_la")\ncay_roi = PackedStringArray("ho_duong")\nco_buom = false\nco_tia = false\n\n[node name="ChienDau"')): sua(a_, b_)
sua('mesh = SubResource("mesh_nen")' + NL, 'mesh = SubResource("mesh_nen")' + NL + 'cast_shadow = 0' + NL)      # mặt đất phẳng, đổ bóng chỉ tốn máy
for k in san_: sua(f'mesh = ExtResource("m_{k}")' + NL, f'mesh = ExtResource("m_{k}")' + NL + 'cast_shadow = 0' + NL)
open(TEP, 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat; atlas', at.cur, at2.cur, 'ranh', len(RANH), 'nguoi', len(NGUOI), 'tam giac', sum(len(MH[p[0]].v) // 3 for p in P), {k: len(m.v) // 3 for k, m in MH.items() if len(m.v) > 6000})
