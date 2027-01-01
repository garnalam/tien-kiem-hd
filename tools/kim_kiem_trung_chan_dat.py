# Phần cuối của tools/kim_kiem_trung_chan.py: đặt vật, va chạm, 17 bóng kiếm, đèn, tuyết, cổng.
P = []
def add(k, x, z, y=0., q=0.): P.append((k, x, y, z, q))
for k in ('vach_b0', 'vach_b1', 'vach_bac_da', 'da_xa', 'bac_da', 'cau_treo', 'dao_lon', 'nha_da', 'rao_go', *[f'dao_nho_{i}' for i in range(len(DAON))], *[f'da_vien_{i}' for i in range(len(VIEN))], *[f'tang_{i}' for i in range(len(TANG))]): add(k, 0, 0)
DEN_ = [(-6.6, -14.0, 0, 'den_to'), (6.6, -14.0, 0, 'den_to'), (24.4, -14.8, 0, 'den_vua'), (37.6, -14.2, 0, 'den_vua'), (6.9, -31.0, HL, 'den_vua'), (-20.8, -6.6, 0, 'den_vua'), (-4.6, -44, 12.2, 'den_vua'), (4.6, -44, 12.2, 'den_vua')]
for x, z, y, k in DEN_: add(k, x, z, y)
CO3 = [(-10.4, -13, 1), (10.6, -13, 0), (28.8, -15.6, 2), (37.4, 1.8, 0)]
for x, z, i in CO3: add(f'co_trang_{i}', x, z)
add('bia_da', 27.2, 13.6); add('thung_0', -37.9, -6.3); add('thung_1', -36.0, -5.7); add('thung_1', -21.4, -8.6); CAY = [(-41, -7.4, 'tung_0', 2.6), (-31, 25, 'tung_1', 2.2), (-39, 15.6, 'bui_tuyet_0', 2), (30.6, 23.6, 'bui_tuyet_1', 1.8), (13.0, -14.4, 'bui_tuyet_2', 1.1), (-16.6, 24.4, 'bui_tuyet_1', 1.4), (38.4, 21.4, 'bui_tuyet_0', 1.8), (-9.4, 25.6, 'bui_tuyet_2', 1.1), (36.8, 5.6, 'bui_tuyet_2', 1.1)]
for x, z, k, _ in CAY: add(k, x, z)
g = np.random.default_rng(29)
for i, (x, y, z, t) in enumerate(CAM): add(f'kiem_to_{(i * 5 + t * 4) % 12}', x, z, y)
MA = [(-22, 9.6), (-30, 17.4), (-19.6, 23.6), (-9, 14), (-5.4, 24.4), (4, 21), (11.4, 24.4), (16.4, 15.4), (27.6, 7), (29.6, 17.8), (37.4, 13), (20, 23.6), (26, -30.6), (31.6, -32.4), (29, -28.8), (30.9, -27), (29.2, -32.2)]
def dgd(x, z, D): return float(dg_f(np.array([[x]], np.float32), np.array([[z]], np.float32), D)[0, 0])
VATC = [(x, z, a + .7) for x, z, a in TANG] + [(x, z, a) for x, z, _, a in CAY] + [(27.2, 13.6, 2.6)] + [(x, z, 1.6) for x, z, y, _ in DEN_ if y == 0] + [(x, z, 1.2) for x, z, _ in CO3] + [(x, z, 1.4) for x, z in MA]
loi_ = [np.array(cong_muot(ds, .5)) for ds, _ in LOI]
def dat_duoc(x, z, le=.9): return dgd(x, z, SAN) < -.8 and dgd(x, z, VU) < -2 and not (x < -21 and z < -4.4) and not (z < -17 and x < 6) and all(np.hypot(q[:, 0] - x, q[:, 1] - z).min() > le for q in loi_) and all(abs(x - a) > p + .6 or abs(z - b) > q + .6 for a, b, p, q, _ in VIEN) and all(math.hypot(x - a, z - b) > r for a, b, r in VATC) and all(min(np.hypot(*(np.array((x, z)) - (np.array(a) + (np.array(b) - a) * t))) for t in np.linspace(0, 1, 9)) > .9 for ds in RAO for a, b in zip(ds, ds[1:]))
NHO = []; thu = 0
while len(NHO) < 38 and thu < 6000:                                                          # kiếm nhỏ cắm dưới tuyết, đi xuyên qua được
    thu += 1; x, z = g.uniform(-40, 41), g.uniform(-14, 27)
    if dat_duoc(x, z) and all(math.hypot(x - a, z - b) > 2.6 for a, b in NHO): NHO.append((x, z))
for i, (x, z) in enumerate(NHO): add(f'kiem_nho_{i * 7 % 32}' if i % 3 else f'kiem_to_{i % 12}', x, z)
CO_D = []; thu = 0
while len(CO_D) < 60 and thu < 6000:
    thu += 1; x, z = g.uniform(-43, 43), g.uniform(-15, 28)
    if math.sin(x * .33 + .6) * math.cos(z * .29 + x * .12) > -.1 and dat_duoc(x, z, 1.2) and all(math.hypot(x - a, z - b) > 1.1 for a, b in CO_D + NHO): CO_D.append((x, z))
for i, (x, z) in enumerate(CO_D): add(f'co_kho_{i % 2}', x, z)
print('kiem nho', len(NHO), 'co', len(CO_D)); moc('dat'); dung = {p[0] for p in P} | {'mat_san'}
_D = open(os.path.join(here, 'kim_chien_truong_co_dat.py'), encoding='utf8').read(); i_ = _D.index('def luu(m, tep)'); exec(_D[i_:_D.index("at.im.save(OUT")], globals())
at.im.save(OUT + 'bang_mau.png'); mesh = {k: RES + f'{k}.obj' for k in MH}
SP = (39.6, -6.); cay_ = [k for k in MH if k.startswith(('co_kho', 'bui_tuyet', 'tung_'))]; vach_ = [k for k in MH if k.startswith(('vach_', 'da_vien', 'da_xa', 'bac_da', 'dao_', 'nha_da', 'tang_'))]
MAT = {'mat_dt': (RES + 'bang_mau.png', [k for k in MH if k not in cay_ + vach_ + ['mat_san']]), 'mat_cay': (RES + 'bang_mau.png', cay_), 'mat_vach': (RES + 'bang_mau.png', vach_)}
TEP = OUT + 'kiem_trung_chan_nui.tscn'; n = viet_canh(G, 'KiemTrungChanNui', RES + 'nen.png', W0, D0, spawn=SP, gioi_min=(-44.6, -37.6), gioi_max=(44.8, 29.2), quai=True, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=MAT, hop_va_cham=HV, den=(), out=TEP)
R2(44.9, 48, -16, 31); R2(-48, -44.2, -12, 31); R2(-46, 46, 29.3, 32)

# ======================== cảnh ========================
c = open(TEP, encoding='utf8').read(); ER, SR_, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
for s_, i_ in (('cong_canh', 's_cong'), ('do_hoa_nhe', 's_nhe'), ('loi_dan', 's_dan'), ('mat_cao', 's_cao'), ('gio_bien', 's_gio'), ('quang_lua', 's_quang'), ('tuyet_roi', 's_tuyet'), ('dau_chan_tuyet', 's_dau')): ext('Script', f'res://canh/{s_}.gd', i_)
ext('ArrayMesh', RES + 'mat_san.obj', 'm_nen')
for k, i_ in (('vet_gio', 'sh_vet'), ('quang_tron', 'sh_quang')): ext('Shader', f'res://canh/khong_khi/{k}.gdshader', i_)
TT.crop((0, 0, 256, 160)).convert('RGB').save(OUT + 'tuyet_ngoai.png'); ext('Texture2D', RES + 'tuyet_ngoai.png', 't_tuyet'); ext('Texture2D', RES + 'vuc.png', 't_vuc')
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
sua('res://canh/khong_khi/nen.gdshader', 'res://canh/khong_khi/nen_ke.gdshader')
for k, bk in (('mat_cay', 2.4), ('mat_vach', 2.4)): i_ = c.index(f'id="{k}"'); j_ = c.index('ban_kinh = 1.9', i_); c = c[:j_] + f'ban_kinh = {bk}' + c[j_ + 14:]
N_.append('[node name="Ranh" type="StaticBody3D" parent="."]')
for i, (w, d, x_, z_, q) in enumerate(RANH): SR_.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, 40, {d:.2f})'); N_.append(f'[node name="Ranh{i}" type="CollisionShape3D" parent="Ranh"]{NL}position = Vector3({x_:.2f}, 6, {z_:.2f}){NL}' + (f'rotation_degrees = Vector3(0, {q:.1f}, 0){NL}' if q else '') + f'shape = SubResource("ranh_{i}")')
v4 = lambda ds: 'PackedVector4Array(' + ', '.join(f'{x:.2f}, {y:.2f}, {z:.2f}, {k:g}' for x, y, z, k in ds) + ')'; v3q = lambda ds: 'PackedVector3Array(' + ', '.join(f'{q:.3f}' for p in ds for q in p) + ')'
# ---- mặt cao: chiếu nghỉ và bậc dưới, nhịp trên, cầu treo, đảo đá ----
cao_ = lambda ten, *ds: N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}' + NL.join(ds))
cao_('CaoBac', f'mat = Rect2(-4.4, -32, 13, 5)', f'cao = {HL:g}', f'bac = Array[Rect2]([Rect2(-3.8, {ZB - SB:g}, 7.6, {SB:g})])', 'phia_thap = PackedStringArray("nam")')
cao_('CaoBacTren', f'cau = {v3q([(0, HL, -31.98), (0, HL + 9 * 6 / 17.4, -38)])}', 'cau_rong = 6.4', 'cau_vong = 0.0')
cao_('CaoCau', f'cau = {v3q([(8.4, HL, CAU1[0][2]), (20.7, HL, CAU1[1][2])])}', 'cau_rong = 2.9', f'cau_vong = {VG_:g}')
cao_('CaoDao', 'da_giac = PackedVector2Array(' + ', '.join(f'{x:g}, {z:g}' for x, z in DAO) + ')', f'cao = {HL:g}')
# ---- tuyết ngoài mép phía nam, núi đêm dưới vực ----
SR_.append(f'[sub_resource type="StandardMaterial3D" id="m_tuyet"]{NL}albedo_texture = ExtResource("t_tuyet"){NL}albedo_color = Color(0.72, 0.74, 0.90, 1){NL}texture_filter = 0{NL}roughness = 1.0{NL}uv1_scale = Vector3(26, 12, 1)'); SR_.append(f'[sub_resource type="PlaneMesh" id="q_tuyet"]{NL}material = SubResource("m_tuyet"){NL}size = Vector2(280, 80)')
N_.append(f'[node name="TuyetNgoai" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, -2.6, 26){NL}cast_shadow = 0{NL}mesh = SubResource("q_tuyet")')
SR_.append(f'[sub_resource type="StandardMaterial3D" id="m_vuc"]{NL}shading_mode = 0{NL}disable_fog = true{NL}albedo_texture = ExtResource("t_vuc"){NL}texture_filter = 0'); SR_.append(f'[sub_resource type="QuadMesh" id="q_vuc"]{NL}material = SubResource("m_vuc"){NL}size = Vector2(170, 80)'); N_.append(f'[node name="NuiDem" type="MeshInstance3D" parent="."]{NL}position = Vector3(20, -20, -62){NL}cast_shadow = 0{NL}mesh = SubResource("q_vuc")')
# ---- tuyết rơi, gió, dấu chân ----
N_.append(f'[node name="TuyetRoi" type="Node3D" parent="." node_paths=PackedStringArray("muc_tieu")]{NL}script = ExtResource("s_tuyet"){NL}muc_tieu = NodePath("../NhanVat"){NL}so_hat = 480')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_vet"]{NL}shader = ExtResource("sh_vet"){NL}shader_parameter/mau = Vector3(0.7, 0.75, 1.0)'); N_.append(f'[node name="Gio" type="Node3D" parent="."]{NL}script = ExtResource("s_gio"){NL}chat = SubResource("m_vet"){NL}huong = Vector3(0.98, 0, 0.2)')
N_.append(f'[node name="DauChan" type="MultiMeshInstance3D" parent="."]{NL}script = ExtResource("s_dau")')
# ---- đèn đá, nhà ----
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_quang_v"]{NL}render_priority = 2{NL}shader = ExtResource("sh_quang"){NL}shader_parameter/mau = Color(0.44, 0.27, 0.09, 1)')
YD = {'den_to': 3.7, 'den_vua': 2.8}; XCS = XN - 88 * U
N_.append(f'[node name="QuangDen" type="MultiMeshInstance3D" parent="."]{NL}material_override = SubResource("m_quang_v"){NL}cast_shadow = 0{NL}script = ExtResource("s_quang"){NL}cho = {v4([(x, y + YD[k], z + .9, 5.4 if k == "den_to" else 4.2) for x, z, y, k in DEN_] + [(XCS, 3.6, ZN + .5, 5.)])}')
def den(ten, x, y, z, mau, nang, tam): N_.append(f'[node name="{ten}" type="OmniLight3D" parent="."]{NL}position = Vector3({x:g}, {y:.2f}, {z:g}){NL}light_color = Color({mau}, 1){NL}light_energy = {nang:g}{NL}omni_range = {tam:g}{NL}distance_fade_enabled = true{NL}distance_fade_begin = 80.0{NL}distance_fade_length = 8.0')
for i, (x, z, y, k) in enumerate(DEN_): den(f'DenDa{i}', x, y + YD[k] - .5, z + 1.7, '1.0, 0.70, 0.36', 4.6 if k == 'den_to' else 3.8, 12.0 if k == 'den_to' else 10.0)
den('DenCuaSo', XCS, 2.6, ZN + 2.0, '1.0, 0.72, 0.38', 3.4, 10.0); den('DenCua', XC, 2.6, ZN + 1.8, '1.0, 0.66, 0.34', 3.0, 9.0)
N_.append(f'[node name="LoiDan" type="Node" parent="."]{NL}script = ExtResource("s_dan"){NL}chu = "Kiếm Trủng, chân núi. Máu quỷ đã ngấm vào đá, bóng kiếm trong mộ hóa điên."')
sua('script = ExtResource("cd")\n', f'script = ExtResource("cd")\ntha_rieng = {v3q([(x, 0, z) for x, z in MA])}\ntha_loai = PackedStringArray({", ".join([chr(34) + "bong_kiem" + chr(34)] * len(MA))})\nhoi_sinh = 14.0\n')
# ---- cổng: đông về Chiến Trường Cổ, bậc trên lên Đảo Đá Cao Nhất ----
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, x_, z_, w, d, kh in (('Dong', 44.3, -6.4, 1.2, 9.4, f'toi = "res://canh/kim/chien_truong_co/chien_truong_co.tscn"{NL}cong_den = "TayBac"{NL}vao = Vector3(-4.4, 0, 0){NL}huong_vao = "trai"'), ('Bac', 0, -34.6, 6.2, 1.0, f'toi = "res://canh/kim/kiem_trung_dinh/kiem_trung_dinh.tscn"{NL}cong_den = "Nam"{NL}vao = Vector3(0, 0, 4.6){NL}huong_vao = "xuong"')):
    SR_.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 40, {d})'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_:g}, 0, {z_:g}){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{kh}'); N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 0.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR_) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.13, 0.14, 0.24, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.25, 0.26, 0.40, 1)'), ('fog_density = 0.0015', 'fog_density = 0.0016'), ('light_color = Color(1, 0.92, 0.78, 1)\nlight_energy = 0.8', 'light_color = Color(0.88, 0.88, 1.0, 1)\nlight_energy = 0.42'),
               ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 70.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 80.0'), ('ambient_light_color = Color(0.66, 0.72, 0.9, 1)', 'ambient_light_color = Color(0.74, 0.70, 0.80, 1)'), ('ambient_light_energy = 0.42', 'ambient_light_energy = 0.45'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.03'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\ncay_roi = PackedStringArray("khong_co")\nco_buom = false\nco_tia = false\nmau_hat = Color(0.8, 0.85, 1, 0.4)\n\n[node name="ChienDau"')): sua(a_, b_)
sua('mesh = SubResource("mesh_nen")' + NL, 'mesh = ExtResource("m_nen")' + NL + 'material_override = SubResource("mat_nen")' + NL + 'cast_shadow = 0' + NL)
for k in ('co_kho_0', 'co_kho_1', 'da_xa', 'vach_b1', *[f'dao_nho_{i}' for i in range(len(DAON))]): k in dung and sua(f'mesh = ExtResource("m_{k}")' + NL, f'mesh = ExtResource("m_{k}")' + NL + 'cast_shadow = 0' + NL, -1)
open(TEP, 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat; atlas', at.cur, 'ranh', len(RANH), 'tam giac', sum(len(MH[p[0]].v) // 3 for p in P))
from collections import Counter
print(sorted(((v * len(MH[k].v) // 3000, k, v) for k, v in Counter(p[0] for p in P).items()), reverse=True)[:12])
