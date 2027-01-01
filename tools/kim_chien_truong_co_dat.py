# Phần cuối của tools/kim_chien_truong_co.py: đặt vật, va chạm, quái, lửa, đèn, tuyết, cổng.
P = []
def add(k, x, z, y=0., q=0.): P.append((k, x, y, z, q))
for k in ('khe_vach', 'mat_ho', 'vach_b0', 'vach_b1', 'vach_b2', 'vach_tay', 'da_xa', 'da_ho', 'bac_da', 'thanh_co', 'lo_lua', 'thong_xa', *[f'da_vien_{i}' for i in range(len(VIEN))]): add(k, 0, 0)
for i, (x, z) in enumerate(DEND): add(f'den_{i}', x, z)
add('thap_to', 1.9, -28.7); add('thap_nho', -2.3, -26.3); add('can_cau', 16.4, -28.0, 2.4, -8)
XSO = (-17., -21.6); add('so_quy', *XSO); add('tuyet_so', *XSO)
for (x, z), cs, (k, *_r) in zip(((-9, -22), (13, -8), (-34, 16)), CSUON, SUON): add(k, x, z, 0., -_r[2]); cs(x, z)
for i, (a, b) in enumerate(XDAI): add(f'xuong_{i}', (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, 0., -math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])))
CORACH = [(-28, -9), (-26, 10), (31, 15), (25, -21), (18.6, -13), (-29, -20.6)]
for i, p in enumerate(CORACH): i < 5 and add(f'co_rach_{i}', *p)
add('co_rach_5', -26.4, -22.6); CORACH[5] = (-26.4, -22.6)
add('co_tuong_0', -7.2, -25.5, 6.0); add('co_tuong_1', 28.5, ZT + .95, 7.4); add('trong_tran', 19.6, 22.6)
TUNG = [(-41, 25.4, 0, 0.), (-26.6, -31.0, 1, 11.4), (-43.2, -14.6, 3, 5.2), (-42.6, -22, 1, 6.8), (36.4, -23.0, 2, 0.), (43.4, -22.8, 3, 0.)]
for x, z, i, y in TUNG: add(f'tung_{i}', x, z, y)
TO = [(-16, -16.4), (-22, -11), (-29.6, -4), (-38, 0), (-35, 1.6), (-37.4, 5), (-12, -10.4), (-16, 5.4), (-29.4, 13), (-18, 12.4), (-10, 21.8), (8.6, 21), (13, 20), (24, 7.6), (20.4, -23.0), (24.6, -14.6), (27.2, -7.6), (15, -1.6), (10, -2.6), (15.6, 4.6), (18.4, 3.6), (14, 25), (38.4, 20.4), (-24, 24.4), (-36, -4.6)]
for i, (x, z) in enumerate(TO): add(f'kiem_to_{i * 5 % 12}', x, z)
NHO = [(13.6, -15.7), (-42.1, -3.9), (-19.7, 18.3), (-30.6, -0.6), (-29.2, 23.2), (-38, 18.8), (-36.7, 12), (-37.8, 23.7), (-33.4, -1.4), (-31.5, -7.1), (9.8, -14.7), (-28.4, 18.6), (-9, -1.6), (7.7, 1.3), (-10.3, -21.4), (18.7, 26.3), (40, 10.8), (-12.1, 3.1), (25.9, 2.5), (-6.4, 3.5), (-24.1, -1.2), (-10, 16.4), (-34.3, 5), (-39.9, -8.9), (-25.3, -8.6), (-2.5, 25.9), (22.5, -5.6), (-22.5, -22.6), (-0.2, -21.8), (-15.6, 17.2), (27.7, 9.6), (-23.5, 3.9), (-20.7, 25.3), (-18.2, 21.5), (16.9, -12.1), (-18.8, -10), (15.1, 12.4), (-31.8, 22.2), (-6, 27), (21.6, -1.7), (7, 22.9), (-41.5, 13.2), (33.8, 17.7), (2.5, 17.2), (-10.7, -18), (36.4, 12.1), (-32.4, 4.2), (16.6, -2.9), (-22.1, -2.2), (-15.5, 11.9), (21.6, 10.6), (-40.5, 1.9), (-5.3, -13.9), (-22.7, -6.3), (29.7, 19.4), (-0.5, -4.6), (-21.6, -20.7), (25.3, -8.4), (36.6, 7.5), (9.5, -9.6), (-12.5, 14.5), (-25, 21.9), (-27.4, -7.1), (30.3, 8), (2.6, -0.1), (11, 0.8), (17.8, -8.8), (35.6, 2.1), (29.7, 12.2), (8.7, 15.4), (28.3, -16.4), (9.3, 26.2), (38.6, 15.1), (37.7, -21.6), (-2.6, -12.5), (-22.5, -18.6), (-17.7, 24.1), (8, 11.1), (27.2, 15.6), (10.1, 4.3), (-34.3, 14.6), (6.1, -3.7), (-16.7, -4.9), (41.8, -6.2), (-0.3, 0.5), (36.7, -7.9), (-9.2, 3.3), (-21.7, 18.3), (-28.4, -0.6), (38.5, 0.4), (-3.4, -4.7), (17.8, 15.3), (-9.8, 26.3), (28.1, -1.5), (-16.3, -9.8)]
def xa(x, z, ds): return float(gan_duong(np.array([[float(x)]]), np.array([[float(z)]]), ds)[0, 0])
def trong_lo(x, z): X_, Z_ = np.array([[x]], np.float32), np.array([[z]], np.float32); return any(abs(x - k['c'][0]) < k['bk'][0] and abs(z - k['c'][1]) < k['bk'][1] and min(xa(x - k['c'][0], z - k['c'][1], [tuple(p) for p in np.array(ps)]) - w / 2 for w, ps in k['nhanh']) < .55 for k in KHE) or (x > 29 and ho_f(X_, Z_)[0, 0] > -.9)
def trong_da(x, z, le=.5): return any(abs(x - a) < p + le and abs(z - b) < q + le for a, b, p, q, _ in VIEN) or (x < -27.6 and z < -13) or z < -23.6
bo = [p for p in NHO if trong_lo(*p) or trong_da(*p, .2)]; NHO = [p for p in NHO if p not in bo]; print('kiem nho', len(NHO), 'bo', bo)
for i, (x, z) in enumerate(NHO): add(f'kiem_nho_{i * 7 % 32}', x, z)
VATC = [(x, z, 1.0) for x, z in TO + NHO] + [(x, z, .9) for x, z in CORACH] + [(-17, -21.6, 6.4), (19.6, 22.6, 2.2)] + [(-9 + i * 2, -22 + i * .2, 1.7) for i in range(5)] + [(13 + i * 1.85, -8 + i, 1.7) for i in range(5)] + [(-34 + i * 2.6, 16 + i * .3, 1.7) for i in range(3)] + [(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, 1.1) for a, b in XDAI for t in (0, .25, .5, .75, 1)] + [(x, z, 1.4) for x, z, _, y in TUNG if y == 0]
def dat_duoc(x, z, le=0.): return min(xa(x, z, ds) - w for ds, w in LOI) > .2 + le and not trong_lo(x, z) and not trong_da(x, z) and all(math.hypot(x - a, z - b) > r * .55 for a, b, r in VATC)
g = np.random.default_rng(19); n_ = 0; CO_D = []; DA_D = []
for x, z, i in ((-25.2, -17.4, 0), (-8.6, 5.0, 1), (20.6, -.6, 2), (11.8, 23.6, 1), (-30.2, 21.0, 2), (-22.6, 14.8, 3), (9.4, 6.0, 3), (22.2, 9.8, 0), (30.4, 21.2, 1), (-12.2, 26.6, 0), (4.0, 24.6, 3), (-33.4, -5.4, 1), (34.2, 10.2, 3), (24.6, 17.6, 2), (-40.2, 14.8, 0)):
    if dat_duoc(x, z): add(f'da_{i}', x, z, 0., 0.); DA_D.append((x, z))
VATC += [(x, z, 2.2) for x, z in DA_D]
for a, b, r in VATC[:len(TO + NHO)] + [(x, z, 2) for x, z in DA_D]:                          # cỏ khô mọc quanh chân kiếm, chân đá
    for _ in range(2 if g.random() < .30 else 1): t = g.uniform(-.4, math.pi + .4); x, z = a + math.cos(t) * r * g.uniform(.7, 1.1), b + math.sin(t) * r * .7; dat_duoc(x, z) and all(math.hypot(x - p, z - q) > .8 for p, q in CO_D) and CO_D.append((x, z))
while n_ < 130:
    x, z = g.uniform(-44, 44), g.uniform(-23, 28.4); o = math.sin(x * .33 + .6) * math.cos(z * .29 + x * .12)
    if o < (.40 if math.hypot(x + 1, z - 10) < 9 else .02) or not dat_duoc(x, z, .2) or any(math.hypot(x - p, z - q) < .9 for p, q in CO_D): n_ += .02; continue
    CO_D.append((x, z)); n_ += 1
for x, z in CO_D: add(('co_0', 'co_1', 'co_2', 'co_0', 'co_1', 'co_1', 'co_2', 'bui_0')[int(g.integers(8))], x, z)
moc('dat'); dung = {p[0] for p in P} | {'mat_san'}
def luu(m, tep):                                                                            # như M.save nhưng điểm trùng nhau chỉ ghi một lần, tệp nhẹ hơn nhiều
    c = [tuple(t) for t in (getattr(m, 'c', None) or [])]; c += [(0, 0)] * (len(m.v) - len(c)); o = []; I_ = []; A = m.at.n
    for dau, ds in (('v', [f'{p[0]:.3f} {p[1]:.3f} {p[2]:.3f} {r:.2f} {g:.2f} 0' for p, (r, g) in zip(m.v, c)]), ('vt', [f'{t[0] / A:.6f} {1 - t[1] / A:.6f}' for t in m.t]), ('vn', ['%.2f %.2f %.2f' % tuple(q) for q in m.n])):
        so = {}; I_.append([so.setdefault(d, len(so) + 1) for d in ds]); o += [f'{dau} {d}' for d in so]
    o += ['f ' + ' '.join(f'{I_[0][j]}/{I_[1][j]}/{I_[2][j]}' for j in (i, i + 1, i + 2)) for i in range(0, len(m.v), 3)]; open(tep, 'w', newline='\n').write('\n'.join(o) + '\n')
for k in list(MH): luu(MH[k], OUT + f'{k}.obj') if k in dung else MH.pop(k)
for f_ in os.listdir(OUT):                                                                  # dọn lưới của lần dựng trước không còn dùng
    if f_.endswith('.obj') and f_[:-4] not in dung: os.remove(OUT + f_); os.path.exists(OUT + f_ + '.import') and os.remove(OUT + f_ + '.import')
at.im.save(OUT + 'bang_mau.png'); atk.im.save(OUT + 'bang_khe.png'); mesh = {k: RES + f'{k}.obj' for k in MH}
SP = (39.6, -3.2); cay_ = [k for k in MH if k.startswith(('bui_', 'co_0', 'co_1', 'co_2'))]; tung__ = [k for k in MH if k.startswith('tung_')]; vach_ = [k for k in MH if k.startswith(('vach_', 'da_vien', 'da_xa', 'thong_xa', 'thanh_co', 'bac_da', 'lo_lua', 'thap_', 'can_cau'))]
MAT = {'mat_dt': (RES + 'bang_mau.png', [k for k in MH if k not in cay_ + vach_ + tung__ + ['mat_san', 'khe_vach', 'mat_ho']]), 'mat_cay': (RES + 'bang_mau.png', cay_ + tung__), 'mat_vach': (RES + 'bang_mau.png', vach_), 'mat_khe': (RES + 'bang_khe.png', ['khe_vach', 'mat_ho'])}
TEP = OUT + 'chien_truong_co.tscn'; n = viet_canh(G, 'ChienTruongCo', RES + 'nen.png', W0, D0, spawn=SP, gioi_min=(-44.6, -25.), gioi_max=(44.8, 29.2), quai=True, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=MAT, hop_va_cham=HV, den=(), out=TEP)

# ======================== viền chặn ========================
def R2(x0, x1, z0, z1, q=0.): RANH.append((x1 - x0, z1 - z0, (x0 + x1) / 2, (z0 + z1) / 2, q))
R2(44.9, 48, -26, 31); R2(-48, -44.7, -14, 31); R2(-46, 46, 29.3, 32); R2(-37.6, -31.8, -20.4, -18.8)
R2(-23.4, -12.6, -27.0, -20.4); R2(-22.4, -18.6, -21, -19.6)                                # sọ quỷ
for x, z in CORACH: R2(x - .3, x + .3, z - .3, z + .3)
ranh_doan([(46, -7.9), (44, -8.0), (39, -7.7), (34.8, -9.6), (32.3, -12.7), (31.8, -17), (32.8, -19.4), (35.5, -20.7), (46, -21.2)], 1.2)
for k_ in KHE:                                                                              # khe chính và nhánh lớn chặn, vết nứt con bước qua được
    cx, cz = k_['c']
    for i, (w, ps) in enumerate(k_['nhanh']):
        if w < .7: continue
        ps = np.array(ps)[::2 if i == 0 else 1]; L = np.linspace(0, 1, len(ps))
        for (a, b), (c_, d), u in zip(ps, ps[1:], (L[:-1] + L[1:]) / 2):
            r = w * (math.sin(np.clip(u, .02, .98) * math.pi) ** .55 if i == 0 else (1 - u) ** .9)
            if r > .3: RANH.append((math.hypot(c_ - a, d - b) + .2, r, cx + (a + c_) / 2, cz + (b + d) / 2, -math.degrees(math.atan2(d - b, c_ - a))))

# ======================== cảnh ========================
c = open(TEP, encoding='utf8').read(); ER, SR_, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
for s_, i_ in (('cong_canh', 's_cong'), ('do_hoa_nhe', 's_nhe'), ('loi_dan', 's_dan'), ('mat_cao', 's_cao'), ('gio_bien', 's_gio'), ('gio_cat', 's_bui'), ('lua_chay', 's_lua'), ('quang_lua', 's_quang'), ('tuyet_roi', 's_tuyet'), ('dau_chan_tuyet', 's_dau'), ('khi_khe', 's_khi'), ('bui_nuoc', 's_khoi')): ext('Script', f'res://canh/{s_}.gd', i_)
ext('ArrayMesh', RES + 'mat_san.obj', 'm_nen')
for k, i_ in (('vet_gio', 'sh_vet'), ('quang_tron', 'sh_quang'), ('day_khe', 'sh_day')): ext('Shader', f'res://canh/khong_khi/{k}.gdshader', i_)
TT.crop((0, 0, 256, 160)).convert('RGB').save(OUT + 'tuyet_ngoai.png'); ext('Texture2D', RES + 'tuyet_ngoai.png', 't_tuyet'); ext('Texture2D', 'res://canh/kim/kim_dien/nui.png', 't_nui')
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
sua('res://canh/khong_khi/nen.gdshader', 'res://canh/khong_khi/nen_ke.gdshader')
for k, bk in (('mat_cay', 2.4), ('mat_vach', 2.4)): i_ = c.index(f'id="{k}"'); j_ = c.index('ban_kinh = 1.9', i_); c = c[:j_] + f'ban_kinh = {bk}' + c[j_ + 14:]
N_.append('[node name="Ranh" type="StaticBody3D" parent="."]')
for i, (w, d, x_, z_, q) in enumerate(RANH): SR_.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, 40, {d:.2f})'); N_.append(f'[node name="Ranh{i}" type="CollisionShape3D" parent="Ranh"]{NL}position = Vector3({x_:.2f}, 6, {z_:.2f}){NL}' + (f'rotation_degrees = Vector3(0, {q:.1f}, 0){NL}' if q else '') + f'shape = SubResource("ranh_{i}")')
v4 = lambda ds: 'PackedVector4Array(' + ', '.join(f'{x:.2f}, {y:.2f}, {z:.2f}, {k:g}' for x, y, z, k in ds) + ')'; v3q = lambda ds: 'PackedVector3Array(' + ', '.join(f'{q:.3f}' for p in ds for q in p) + ')'
N_.append(f'[node name="BacDa" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}mat = Rect2(-37.3, -19.6, 5.2, 0.6){NL}cao = 2.4{NL}bac = Array[Rect2]([Rect2(-37.3, -19, 5.2, 4.8)]){NL}phia_thap = PackedStringArray("nam")')
# ---- tuyết ngoài mép, núi xa mờ trong sương xám ----
SR_.append(f'[sub_resource type="StandardMaterial3D" id="m_tuyet"]{NL}albedo_texture = ExtResource("t_tuyet"){NL}albedo_color = Color(0.86, 0.86, 0.94, 1){NL}texture_filter = 0{NL}roughness = 1.0{NL}uv1_scale = Vector3(26, 24, 1)'); SR_.append(f'[sub_resource type="PlaneMesh" id="q_tuyet"]{NL}material = SubResource("m_tuyet"){NL}size = Vector2(280, 160)')
N_.append(f'[node name="TuyetNgoai" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, -2.6, 0){NL}cast_shadow = 0{NL}mesh = SubResource("q_tuyet")')
SR_.append(f'[sub_resource type="StandardMaterial3D" id="m_nui"]{NL}shading_mode = 0{NL}albedo_texture = ExtResource("t_nui"){NL}albedo_color = Color(0.50, 0.50, 0.62, 1){NL}texture_filter = 0'); SR_.append(f'[sub_resource type="QuadMesh" id="q_nui"]{NL}material = SubResource("m_nui"){NL}size = Vector2(200, 64)'); N_.append(f'[node name="NuiXa" type="MeshInstance3D" parent="."]{NL}position = Vector3(20, 22, -74){NL}cast_shadow = 0{NL}mesh = SubResource("q_nui")')
# ---- khe nứt: đáy sáng, hạt tím bay lên, đèn ----
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_day"]{NL}shader = ExtResource("sh_day")')
for i, k_ in enumerate(KHE):
    cx, cz = k_['c']; a_, b_ = k_['bk']; ps = np.array(k_['nhanh'][0][1]); SR_.append(f'[sub_resource type="PlaneMesh" id="q_day{i}"]{NL}material = SubResource("m_day"){NL}size = Vector2({2 * a_:.1f}, {2 * b_:.1f})'); N_.append(f'[node name="DayKhe{i}" type="MeshInstance3D" parent="."]{NL}position = Vector3({cx:.2f}, -0.92, {cz:.2f}){NL}cast_shadow = 0{NL}mesh = SubResource("q_day{i}")')
    so = 4 if i == 0 else 3                                                                 # khe dài: chia thành từng khúc, mỗi khúc một làn khí tím
    for j in range(so): a, b = ps[int(j / so * (len(ps) - 1))], ps[int((j + 1) / so * (len(ps) - 1))]; N_.append(f'[node name="KhiKhe{i}{j}" type="Node3D" parent="."]{NL}position = Vector3({cx + (a[0] + b[0]) / 2:.2f}, 0, {cz + (a[1] + b[1]) / 2:.2f}){NL}script = ExtResource("s_khi"){NL}dai = {math.hypot(*(b - a)) * .46:.2f}{NL}goc = {-math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])):.1f}')
# ---- tuyết rơi, gió, dấu chân ----
N_.append(f'[node name="TuyetRoi" type="Node3D" parent="." node_paths=PackedStringArray("muc_tieu")]{NL}script = ExtResource("s_tuyet"){NL}muc_tieu = NodePath("../NhanVat"){NL}so_hat = 420')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_vet"]{NL}shader = ExtResource("sh_vet"){NL}shader_parameter/mau = Vector3(1.0, 1.0, 1.0)'); N_.append(f'[node name="Gio" type="Node3D" parent="."]{NL}script = ExtResource("s_gio"){NL}chat = SubResource("m_vet"){NL}huong = Vector3(0.98, 0, 0.2)')
N_.append(f'[node name="BuiTuyet" type="Node3D" parent="."]{NL}script = ExtResource("s_bui"){NL}tuyet = true'); N_.append(f'[node name="DauChan" type="MultiMeshInstance3D" parent="."]{NL}script = ExtResource("s_dau")')
# ---- đèn đá, lò lửa ----
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_quang_v"]{NL}render_priority = 2{NL}shader = ExtResource("sh_quang"){NL}shader_parameter/mau = Color(0.42, 0.25, 0.09, 1)')
N_.append(f'[node name="QuangDen" type="MultiMeshInstance3D" parent="."]{NL}material_override = SubResource("m_quang_v"){NL}cast_shadow = 0{NL}script = ExtResource("s_quang"){NL}cho = {v4([(x, y + 1.75, z + .5, 2.4) for (x, z), y in zip(DEND, DENY)] + [(XL, 1.9, ZL + .9, 6.0), (28.5, YT + 1.4, ZT - .2, 3.2)])}')
def den(ten, x, y, z, mau, nang, tam): N_.append(f'[node name="{ten}" type="OmniLight3D" parent="."]{NL}position = Vector3({x:g}, {y:.2f}, {z:g}){NL}light_color = Color({mau}, 1){NL}light_energy = {nang:g}{NL}omni_range = {tam:g}{NL}distance_fade_enabled = true{NL}distance_fade_begin = 40.0{NL}distance_fade_length = 8.0')
for i, ((x, z), y) in enumerate(zip(DEND, DENY)): den(f'DenDa{i}', x + (.9 if x < -34 else -.9), y + 1.7, z + 1.1, '1.0, 0.72, 0.40', 1.5, 5.5)
def hu(ten, x, y, z, s_, loai='Node3D', **kw): N_.append(f'[node name="{ten}" type="{loai}" parent="."]{NL}position = Vector3({x:g}, {y:g}, {z:g}){NL}script = ExtResource("{s_}")' + ''.join(f'{NL}{k} = {v}' for k, v in kw.items()))
hu('LuaLo', XL, .75, ZL + .25, 's_lua', co=1.15, nang_den=2.4, tam_den=10.0); hu('KhoiLo', XL, 6.4, ZL - 1.2, 's_khoi', 'CPUParticles3D', ngang=.25, cao_len=2.2, to=1.5, dam=.30, giot=0, ti=.2)
N_.append(f'[node name="LoiDan" type="Node" parent="."]{NL}script = ExtResource("s_dan"){NL}chu = "Chiến Trường Cổ. Kiếm gãy và xương quỷ còn nằm lại dưới tuyết từ trận năm xưa."')
# ---- quỷ nhỏ: nấp dưới khe, tới gần thì nhảy lên ----
def giua(k_, u, nh=0): ps = np.array(k_['nhanh'][nh][1]); q = u * (len(ps) - 1); i = min(int(q), len(ps) - 2); p = ps[i] + (ps[i + 1] - ps[i]) * (q - i); return k_['c'][0] + p[0], k_['c'][1] + p[1]
QUY = [giua(KHE[0], u) for u in (.05, .15, .26, .36, .46, .56, .66, .76, .86, .95)] + [giua(KHE[1], u) for u in (.08, .26, .44, .62, .80, .95)]
XQUY = [(-11.5, -17.6), (-22.6, -17.4), (16.9, -2.6), (28.5, 3.4), (-30.2, 19.2), (-14.5, 14.8), (2.5, 19.5), (15.5, 16.5), (31, -22), (-41, -5), (35, 22), (-1, 2), (2, -23), (-9, 27), (-43, 23), (31, -9)]      # xương quỷ sống dậy: rải khắp bãi, cách nhau hơn 12 đơn vị
sua('script = ExtResource("cd")\n', f'script = ExtResource("cd")\ntha_rieng = {v3q([(x, 0, z) for x, z in QUY + XQUY])}\ntha_loai = PackedStringArray({", ".join([chr(34) + "quy" + chr(34)] * len(QUY) + [chr(34) + "xuong_quy" + chr(34)] * len(XQUY))})\nhoi_sinh = 14.0\n')
# ---- cổng: tây bắc lên Kiếm Trủng, đông sang Băng Hồ ----
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, x_, z_, w, d, kh in (('Dong', 44.3, -2.8, 1.2, 9.0, f'toi = "res://canh/kim/bang_ho/bang_ho.tscn"{NL}cong_den = "Tay"{NL}vao = Vector3(-4.4, 0, 0){NL}huong_vao = "trai"'), ('TayBac', -34.7, -18.2, 5.2, 1.0, f'toi = "res://canh/kim/kiem_trung_chan_nui/kiem_trung_chan_nui.tscn"{NL}cong_den = "Dong"{NL}vao = Vector3(0, 0, 6.4){NL}huong_vao = "xuong"')):
    SR_.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 40, {d})'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_:g}, 0, {z_:g}){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{kh}'); N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 0.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR_) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.50, 0.50, 0.61, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.58, 0.58, 0.70, 1)'), ('fog_density = 0.0015', 'fog_density = 0.0016'), ('light_color = Color(1, 0.92, 0.78, 1)\nlight_energy = 0.8', 'light_color = Color(1, 0.95, 0.95, 1)\nlight_energy = 0.50'),
               ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 58.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 80.0'), ('glow_intensity = 0.3', 'glow_intensity = 0.2'), ('ambient_light_color = Color(0.66, 0.72, 0.9, 1)', 'ambient_light_color = Color(0.77, 0.75, 0.85, 1)'), ('ambient_light_energy = 0.42', 'ambient_light_energy = 0.46'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.03'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\ncay_roi = PackedStringArray("khong_co")\nco_buom = false\nmau_hat = Color(1, 1, 1, 0.5)\n\n[node name="ChienDau"')): sua(a_, b_)
sua('mesh = SubResource("mesh_nen")' + NL, 'mesh = ExtResource("m_nen")' + NL + 'material_override = SubResource("mat_nen")' + NL + 'cast_shadow = 0' + NL)
for k in ('co_0', 'co_1', 'co_2', 'bui_0', 'khe_vach', 'mat_ho', 'da_xa', 'thong_xa', 'vach_b1', 'tuyet_so'): k in MH and sua(f'mesh = ExtResource("m_{k}")' + NL, f'mesh = ExtResource("m_{k}")' + NL + 'cast_shadow = 0' + NL, -1)
open(TEP, 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat; atlas', at.cur, atk.cur, 'ranh', len(RANH), 'co', len(CO_D), 'tam giac', sum(len(MH[p[0]].v) // 3 for p in P))
from collections import Counter
print(sorted(((v * len(MH[k].v) // 3000, k, v) for k, v in Counter(p[0] for p in P).items()), reverse=True)[:12])
