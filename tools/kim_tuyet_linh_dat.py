# Phần cuối của tools/kim_tuyet_linh.py: đặt vật, viền chặn, đèn, tuyết rơi, hạc, quái, cổng.
P = []; RANH_N = []                                                                         # RANH_N: mép vực, mép tầng: chặn chân chứ không chặn mũi tên
def add(k, x, z, y=None, q=0.): P.append((k, x, cao_d(x, z) if y is None else y, z, q))
for k in [*MV_, 'bac_1', 'bac_2', 'da_doc', 'rao_go']: add(k, 0, 0, 0)
add('tram_gac', *THAP); add('tu_va', *THAP); add('lua_hieu', *LUA_H); add('thung', *THUNG_); add('mom_hac', *HAC); [add(f'to_{i}', *p) for i, p in enumerate(TO)]; [add(f'mom_chim_{i}', *p[:2]) for i, p in enumerate(DAU_C[len(TO):])]; [add('co_phai', *p) for p in BC['co']]; [add(f'tang_{i}', p[0], p[1]) for i, p in enumerate(BC['da'])]
for x, z, e in DEN_: add('den_p' if e > 0 else 'den_t', x, z)
DS_ = [[tuple(p) for p in ds] for ds in DUONG]; dg = lambda x, z: min(float(gan_duong(np.array([[float(x)]]), np.array([[float(z)]]), ds)[0, 0]) for ds in DS_)
CAM = [(x, z, a + .7) for x, z, a in BC['da']] + [(p[0], p[1], 1.3) for p in DEN_] + [(*p, 2.4) for p in TO] + [(*p[:2], 1.9) for p in DAU_C[len(TO):]] + [(*THAP, 4.4), (*LUA_H, 2.6), (*THUNG_, 1.9), (HAC[0], HAC[1], 4.2)] + [(*p, 2.) for p in BC['co']] + [(x, z, 1.35) for x, z, _ in TH]
def trong_(x, z, r=.3): return tr1(DI, x, z) > r + .1 and dg(x, z) > 2.1 + r and all(math.hypot(x - a, z - b) > R + r for a, b, R in CAM) and all(not (o[0] - 1.2 < x < o[2] + 1.2 and o[1] - 1.4 < z < o[3] + 1.8) for o in THANG) and all(gan1(x, z, ds) > .7 + r for ds, _ in RAO)
gan1 = lambda x, z, ds: float(gan_duong(np.array([[float(x)]]), np.array([[float(z)]]), [tuple(p) for p in ds])[0, 0]); g = np.random.default_rng(77); bo = []; elip = lambda x, z, v, p=1.: ((x - v[1]) / v[3]) ** 2 + ((z - v[2]) / v[4]) ** 2 < p * p
# ---- thông: 24 cây theo bản phác, mỗi cây kéo thêm một hai cây con; quanh núi mọc giữa đá ----
for i, (x, z) in enumerate(BC['thong']):
    if any(math.hypot(x - a, z - b) < 1.25 for a, b, _ in TH) or tr1(DI, x, z) < .1: bo.append((x, z))
    else: add(f'thong_{(0, 1, 0, 2)[i % 4]}', x, z); CAM.append((x, z, 1.3))
for i, (x, z) in enumerate(BC['thong']):
    for dx, dz, j in ((2.0, -1.1, 2), (-1.9, .9, 3), (1.3, 1.5, 3)):
        X, Z = x + dx * g.uniform(.9, 1.3), z + dz * g.uniform(.9, 1.3)
        if trong_(X, Z, .2) and not any(elip(X, Z, v, .92) for v in VUNG): add(f'thong_{j}', X, Z); CAM.append((X, Z, 1.1))
print('bo thong', bo); [add(f'thong_{j}', x, z, round(tr1(HN, x, z), 2)) for x, z, j in XA]
n_ = 0
for _ in range(2400):                                                                       # thông thưa trong rừng phía tây và ven núi, ngoài vùng quái, ngoài lối đi
    if n_ > 15: break
    x, z = g.uniform(-43, 44), g.uniform(-36, 34)
    if (x < -10 or z > 8) and trong_(x, z, .9) and tr1(D3, x, z) < -1 and not any(elip(x, z, v, 1.1) for v in VUNG): n_ += 1; add(f'thong_{int(g.integers(1, 4))}', x, z); CAM.append((x, z, 2.0))
n_ = 0; LAU_ = []
for _ in range(4000):                                                                       # cỏ khô vàng mọc cụm bên đá, bên gốc cây như ảnh chốt
    if n_ > 105: break
    a, b, r_ = CAM[int(g.integers(len(CAM) - 1))] if g.random() < .5 else (g.uniform(-43, 44), g.uniform(-37, 35), 1.); t = g.uniform(-.4, 3.5); cx_, cz_ = a + math.cos(t) * (r_ + .1), b + math.sin(t) * r_
    for _ in range(int(g.integers(1, 4))):
        x, z = cx_ + g.normal(0, .7), cz_ + g.normal(0, .45)
        if tr1(DI, x, z) > .25 and dg(x, z) > 1.7 and math.hypot(x - THAP[0], z - THAP[1]) > 3.6 and math.hypot(x - LUA_H[0], z - LUA_H[1]) > 2.4 and all(gan1(x, z, ds) > .4 for ds in KHE) and all(math.hypot(x - a, z - b) > .8 for a, b in LAU_): n_ += 1; LAU_.append((x, z)); add(('co_0', 'co_1', 'co_2', 'bui_0', 'co_1')[int(g.integers(5))], x, z)
n_ = 0
for _ in range(2500):
    if n_ > 21: break
    x, z = g.uniform(-42, 44), g.uniform(-36, 34)
    if trong_(x, z, 1.0) and not any(elip(x, z, v, .8) for v in VUNG): n_ += 1; add(f'da_{(1, 3, 3, 0)[n_ % 4]}', x, z); CAM.append((x, z, 2.2))
moc('dat'); dung = {p[0] for p in P}; muon('kim_chien_truong_co_dat.py', 'def luu(m, tep)', 'for k in list(MH): luu')
for k in list(MH): luu(MH[k], OUT + f'{k}.obj') if k in dung else MH.pop(k)
for f_ in os.listdir(OUT):                                                                  # dọn lưới của lần dựng trước không còn dùng
    if f_.endswith('.obj') and f_[:-4] not in dung | {'mat_dat'}: os.remove(OUT + f_); os.path.exists(OUT + f_ + '.import') and os.remove(OUT + f_ + '.import')
at.im.save(OUT + 'bang_mau.png'); mesh = {k: RES + f'{k}.obj' for k in MH}; moc('luu')
SP = (0., 36.6); cay_ = [k for k in MH if k.startswith(('bui_', 'co_0', 'co_1', 'co_2', 'thong_'))]; vach_ = [k for k in MH if k.startswith(('vach_', 'nui_', 'tang_', 'cot_vuc', 'thac_', 'cot_bang', 'mom_', 'da_doc'))]; nha_ = ['tram_gac', 'tu_va']
MAT = {'mat_tl': (RES + 'bang_mau.png', [k for k in MH if k not in cay_ + vach_ + nha_]), 'mat_cay': (RES + 'bang_mau.png', cay_), 'mat_vach': (RES + 'bang_mau.png', vach_), 'mat_nha': (RES + 'bang_mau.png', nha_)}
TEP = OUT + 'tuyet_linh.tscn'
HV_C = {k: v for k, v in HV.items() if k in MH}; n = viet_canh(G, 'TuyetLinh', RES + 'nen.png', W0, D0, spawn=SP, gioi_min=(-44.6, -38.4), gioi_max=(46.4, 41.4), quai=True, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=MAT, hop_va_cham=HV_C, den=(), out=TEP)

# ======================== viền chặn ========================
def doan(R, a, b, day=.6, them=.3): a, b = np.array(a, float), np.array(b, float); c_ = (a + b) / 2; d_ = b - a; R.append((float(np.hypot(*d_)) + them, day, float(c_[0]), float(c_[1]), -math.degrees(math.atan2(d_[1], d_[0]))))
for q in bao_quanh(DI):
    I = gon(q[:len(q) // 2 + 1]); I = I[:-1] + [len(q) // 2 + v for v in gon(q[len(q) // 2:])]
    for i, j in zip(I, I[1:]):
        a, b = q[i], q[j]; c_ = (a + b) / 2; L = np.hypot(*(b - a))
        if L < .02: continue
        nn = np.array((b[1] - a[1], a[0] - b[0])) / L; nn = nn if tr1(DI, *(c_ + nn * .25)) < tr1(DI, *(c_ - nn * .25)) else -nn; ngoai = c_ + nn * 1.0; doan(RANH_N if tr1(DVUC, *ngoai) > -.4 or tr1(SACH.astype(np.float32), *ngoai) > .5 else RANH, a + nn * .3, b + nn * .3)
for o in THANG:
    for x in (o[0] + .02, o[2] - .02): R2(x - .22, x + .22, o[1] - .1, o[3] - .2)
ket = [(q[:2], p[0]) for q in TH for p in P if p[0].startswith(('da_', 'thong_', 'tang_', 'den_', 'co_phai', 'to_')) and p[0] != 'da_doc' and math.hypot(q[0] - p[1], q[1] - p[3]) < (1.7 if p[0].startswith('tang') else 1.2)]; print('quai sat vat', ket, 'ranh', len(RANH), 'mep vuc', len(RANH_N))

# ======================== cảnh ========================
c = open(TEP, encoding='utf8').read(); ER, SR_, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
for s_, i_ in (('cong_canh', 's_cong'), ('do_hoa_nhe', 's_nhe'), ('loi_dan', 's_dan'), ('mat_cao_anh', 's_cao'), ('gio_bien', 's_gio'), ('gio_cat', 's_bui'), ('lua_chay', 's_lua'), ('quang_lua', 's_quang'), ('tuyet_roi', 's_tuyet'), ('dau_chan_tuyet', 's_dau'), ('khi_khe', 's_khi'), ('hac', 's_hac')): ext('Script', f'res://canh/{s_}.gd', i_)
for k, i_ in (('vet_gio', 'sh_vet'), ('quang_tron', 'sh_quang'), ('nen', 'sh_dat')): ext('Shader', f'res://canh/khong_khi/{k}.gdshader', i_)
TT.crop((0, 0, 256, 160)).convert('RGB').save(OUT + 'tuyet_ngoai.png')
for t_, i_ in ((RES + 'nen_phu.png', 't_nen'), (RES + 'cao_thap.png', 't_cao'), (RES + 'tuyet_ngoai.png', 't_tuyet'), ('res://canh/kim/kim_dien/nui.png', 't_nui'), (RES + 'hac.png', 't_hac'), (RES + 'hac_khoi.png', 't_hack')): ext('Texture2D', t_, i_)
ext('ArrayMesh', RES + 'mat_dat.obj', 'mb_dat')
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
sua('[node name="MatDat" type="MeshInstance3D" parent="."]', '[node name="MatDat" type="MeshInstance3D" parent="."]\nvisible = false')
for k, bk in (('mat_cay', 2.8), ('mat_vach', 2.6), ('mat_nha', 3.4)): i_ = c.index(f'id="{k}"'); j_ = c.index('ban_kinh = 1.9', i_); c = c[:j_] + f'ban_kinh = {bk}' + c[j_ + 14:]
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_dat3"]{NL}shader = ExtResource("sh_dat"){NL}shader_parameter/anh = ExtResource("t_nen")'); N_.append(f'[node name="BaTang" type="MeshInstance3D" parent="."]{NL}cast_shadow = 0{NL}material_override = SubResource("m_dat3"){NL}mesh = ExtResource("mb_dat")')
N_.append(f'[node name="CaoThap" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}anh = ExtResource("t_cao"){NL}goc = Vector2({BX0:g}, {BZ0:g}){NL}rong = Vector2({BW:g}, {BD:g}){NL}he = {HE:g}')
for ten, R, nhom in (('Ranh', RANH, ''), ('RanhVuc', RANH_N, ' groups=["ranh_nuoc"]')):
    N_.append(f'[node name="{ten}" type="StaticBody3D" parent="."{nhom}]')
    for i, (w, d, x_, z_, q) in enumerate(R): SR_.append(f'[sub_resource type="BoxShape3D" id="{ten}_{i}"]{NL}size = Vector3({w:.2f}, 40, {d:.2f})'); N_.append(f'[node name="{ten}{i}" type="CollisionShape3D" parent="{ten}"]{NL}position = Vector3({x_:.2f}, 6, {z_:.2f}){NL}' + (f'rotation_degrees = Vector3(0, {q:.1f}, 0){NL}' if q else '') + f'shape = SubResource("{ten}_{i}")')
v4 = lambda ds: 'PackedVector4Array(' + ', '.join(f'{x:.2f}, {y:.2f}, {z:.2f}, {k:g}' for x, y, z, k in ds) + ')'
# ---- tuyết ngoài mép, núi xa ----
SR_.append(f'[sub_resource type="StandardMaterial3D" id="m_tuyet"]{NL}albedo_texture = ExtResource("t_tuyet"){NL}albedo_color = Color(0.72, 0.75, 0.92, 1){NL}texture_filter = 0{NL}roughness = 1.0{NL}uv1_scale = Vector3(26, 24, 1)'); SR_.append(f'[sub_resource type="PlaneMesh" id="q_tuyet"]{NL}material = SubResource("m_tuyet"){NL}size = Vector2(280, 180)')
N_.append(f'[node name="TuyetNgoai" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, {YV - 1.6:g}, 0){NL}cast_shadow = 0{NL}mesh = SubResource("q_tuyet")')
SR_.append(f'[sub_resource type="StandardMaterial3D" id="m_nui"]{NL}shading_mode = 0{NL}albedo_texture = ExtResource("t_nui"){NL}albedo_color = Color(0.80, 0.74, 0.90, 1){NL}texture_filter = 0'); SR_.append(f'[sub_resource type="QuadMesh" id="q_nui"]{NL}material = SubResource("m_nui"){NL}size = Vector2(220, 70)'); N_.append(f'[node name="NuiXa" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, 24, -84){NL}cast_shadow = 0{NL}mesh = SubResource("q_nui")')
# ---- tuyết rơi, gió, dấu chân ----
N_.append(f'[node name="TuyetRoi" type="Node3D" parent="." node_paths=PackedStringArray("muc_tieu")]{NL}script = ExtResource("s_tuyet"){NL}muc_tieu = NodePath("../NhanVat"){NL}so_hat = 520')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_vet"]{NL}shader = ExtResource("sh_vet"){NL}shader_parameter/mau = Vector3(1.0, 1.0, 1.0)'); N_.append(f'[node name="Gio" type="Node3D" parent="."]{NL}script = ExtResource("s_gio"){NL}chat = SubResource("m_vet"){NL}huong = Vector3(0.98, 0, 0.2)')
N_.append(f'[node name="BuiTuyet" type="Node3D" parent="."]{NL}script = ExtResource("s_bui"){NL}tuyet = true{NL}theo_cao = true'); N_.append(f'[node name="DauChan" type="MultiMeshInstance3D" parent="."]{NL}script = ExtResource("s_dau")')
# ---- đèn, lửa hiệu, khe nứt, ánh băng ----
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_quang_v"]{NL}render_priority = 2{NL}shader = ExtResource("sh_quang"){NL}shader_parameter/mau = Color(0.44, 0.27, 0.10, 1)'); SR_.append(f'[sub_resource type="ShaderMaterial" id="m_quang_x"]{NL}render_priority = 2{NL}shader = ExtResource("sh_quang"){NL}shader_parameter/mau = Color(0.06, 0.17, 0.32, 1)')
DENG = [(p[1] + (1.15 if p[0] == 'den_p' else -1.15), p[2] + 3.15, p[3]) for p in P if p[0] in ('den_p', 'den_t')]
N_.append(f'[node name="QuangDen" type="MultiMeshInstance3D" parent="."]{NL}material_override = SubResource("m_quang_v"){NL}cast_shadow = 0{NL}script = ExtResource("s_quang"){NL}cho = {v4([(x, y, z + .5, 3.0) for x, y, z in DENG] + [(LUA_H[0], YT3 + 2.6, LUA_H[1] + 1.0, 6.0)] + [(THAP[0] + d, YT3 + HS + 1.2, THAP[1] + 1.5, 2.2) for d in (-1.1, 0, 1.1)])}')
CBG = [(a, YV + 2.4, b, 7.) for a, b in ((34, -4), (39, 1), (45, -8), (36, -16), (47, -20), (40, -28), (54, -2))]; N_.append(f'[node name="QuangBang" type="MultiMeshInstance3D" parent="."]{NL}material_override = SubResource("m_quang_x"){NL}cast_shadow = 0{NL}script = ExtResource("s_quang"){NL}cho = {v4(CBG)}')
def den(ten, x, y, z, mau, nang, tam): N_.append(f'[node name="{ten}" type="OmniLight3D" parent="."]{NL}position = Vector3({x:g}, {y:.2f}, {z:g}){NL}light_color = Color({mau}, 1){NL}light_energy = {nang:g}{NL}omni_range = {tam:g}{NL}distance_fade_enabled = true{NL}distance_fade_begin = 38.0{NL}distance_fade_length = 8.0')
for i, (x, y, z) in enumerate(DENG): den(f'DenCot{i}', x, y - .3, z + .9, '1.0, 0.74, 0.42', 1.5, 6.2)
for i, (x, z) in enumerate(((36, -3), (42, -14), (52, -4))): den(f'AnhBang{i}', x, YV + 5, z, '0.40, 0.74, 1.0', 1.6, 13.)
den('DenThap', THAP[0], YT3 + HS + 1.4, THAP[1] + 3.0, '1.0, 0.76, 0.44', 1.0, 5.)
N_.append(f'[node name="LuaHieu" type="Node3D" parent="."]{NL}position = Vector3({LUA_H[0]:g}, {YT3 + 1.72:g}, {LUA_H[1] + .1:g}){NL}script = ExtResource("s_lua"){NL}co = 1.9{NL}lua_dam = true{NL}nang_den = 2.4{NL}tam_den = 11.0')
for i, ds in enumerate((KHE[0], KHE[3])):
    a, b = ds[0], ds[-1]; x, z = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2; N_.append(f'[node name="KhiKhe{i}" type="Node3D" parent="."]{NL}position = Vector3({x:g}, {cao_d(x, z):g}, {z:g}){NL}script = ExtResource("s_khi"){NL}dai = {math.dist(a, b) * .40:.2f}{NL}goc = {-math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])):.1f}')
N_.append(f'[node name="Hac" type="Node3D" parent="."]{NL}position = Vector3({HAC[0] + HX:g}, {YT1 + YH - .1:.2f}, {HAC[1] + HZ:g}){NL}script = ExtResource("s_hac"){NL}anh = ExtResource("t_hac"){NL}khoi = ExtResource("t_hack")')
N_.append(f'[node name="LoiDan" type="Node" parent="."]{NL}script = ExtResource("s_dan"){NL}chu = "Tuyết Lĩnh. Bạch Nhạn đứng gác trên đỉnh này ba mùa đông, học kiếm từ hạc và chim ưng."')
# ---- quái ----
KIENG = (6., -31., 13.4, 6.2); print('quai trong cho nghi', [q for q in TH if ((q[0] - KIENG[0]) / (KIENG[2] + .8)) ** 2 + ((q[1] - KIENG[1]) / (KIENG[3] + .8)) ** 2 < 1], 'so quai', len(TH))
sua('script = ExtResource("cd")\n', 'script = ExtResource("cd")\ntha_rieng = PackedVector3Array(' + ', '.join(f'{x:g}, 0, {z:g}' for x, z, _ in TH) + ')\ntha_loai = PackedStringArray(' + ', '.join(f'"{t}"' for *_, t in TH) + ')\nhoi_sinh = 14.0\ncho_dau = PackedVector3Array(' + ', '.join(f'{x:g}, {y:.2f}, {z:g}' for x, z, y in DAU_C) + ')\nvung_kieng = Array[Vector4]([Vector4(' + ', '.join(f'{v:g}' for v in KIENG) + ')])\n')
# ---- cổng ----
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, x_, z_, w, d, kh in (('Nam', 0., 40.4, 7.6, 1.4, f'toi = "res://canh/kim/dong_tuyet/dong_tuyet.tscn"{NL}cong_den = "Tay"{NL}vao = Vector3(0, 0, -3.8){NL}huong_vao = "len"'), ('Dong', 45.6, 16., 1.2, 6.4, f'khoa = "Đường sang Hẻm Băng Lăng bị băng lấp, chưa đi được."{NL}vao = Vector3(-4.0, 0, 0){NL}huong_vao = "trai"')):
    SR_.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 40, {d})'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_:g}, 0, {z_:g}){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{kh}'); N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 0.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR_) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.66, 0.60, 0.80, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.70, 0.67, 0.86, 1)'), ('light_color = Color(1, 0.92, 0.78, 1)\nlight_energy = 0.8', 'light_color = Color(1, 0.92, 0.90, 1)\nlight_energy = 0.62'),
               ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 58.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 80.0'), ('glow_intensity = 0.3', 'glow_intensity = 0.22'), ('ambient_light_color = Color(0.66, 0.72, 0.9, 1)', 'ambient_light_color = Color(0.73, 0.73, 0.92, 1)'), ('ambient_light_energy = 0.42', 'ambient_light_energy = 0.49'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.03'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\ncay_roi = PackedStringArray("khong_co")\nco_buom = false\nmau_hat = Color(1, 1, 1, 0.5)\n\n[node name="ChienDau"')): sua(a_, b_)
for k in MH:
    if k.startswith(('co_0', 'co_1', 'co_2', 'bui_', 'nui_', 'cot_vuc', 'thac_', 'cot_bang', 'vach_vuc')): sua(f'mesh = ExtResource("m_{k}")' + NL, f'mesh = ExtResource("m_{k}")' + NL + 'cast_shadow = 0' + NL, -1)
open(TEP, 'w', encoding='utf8', newline='\n').write(c)
from collections import Counter
print('xong', n, 'vat; atlas', at.cur, 'tam giac', sum(len(MH[p[0]].v) // 3 for p in P), 'thong', sum(p[0].startswith('thong') for p in P), sorted(((v * len(MH[k].v) // 3000, k, v) for k, v in Counter(p[0] for p in P).items()), reverse=True)[:10]); moc('het')
