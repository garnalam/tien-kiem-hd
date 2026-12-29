# Phần cuối của tools/kim_bang_ho.py: đặt vật, viền chặn, mặt băng, nước, đèn, tuyết rơi, quái, cổng.
P = []; RANH_N = []                                                                         # RANH_N: mép nước sâu, chặn chân chứ không chặn mũi tên
def add(k, x, z, y=0., q=0.): P.append((k, x, y, z, q))
for k in ('vach_t0', 'vach_t1', 'vach_d0', 'vach_d1', 'long_hang', 'cua_hang', 'nhu_bang', 'da_xa', 'thong_xa', 'san_tap', 'rao_go', 'vach_ho', *[f'da_vien_{i}' for i in range(len(VIEN))], *[f'tang_{i}' for i in range(len(TANG))]): add(k, 0, 0)
x0, x1, z0, z1 = SAN_
add('gia_giao', 30.0, z0 + 1.2, YD); add('co_phai_n', 33.4, z0 + .9, YD); add('bia_tap', 34.0, z0 + 3.4, YD); add('thung', x0 + 1.4, z0 + 1.3, YD); add('den_p', x0 + .9, z1 - 1.0, YD); add('den_t', x1 - .9, z1 - 1.0, YD); add('den_p', 26.2, z0 + .9, YD)
for x, z, e in DEN_: add('den_p' if e > 0 else 'den_t', x, z)
for x, z in CHAU: add('bep_lua', x, z)
for e in (-1, 1): add('co_phai', e * 7.4, -24.0)
for k, x, z in (('cum_bang_0', -10.6, -23.7), ('cum_bang_1', -6.3, -22.7), ('cum_bang_0', 11.2, -23.6), ('cum_bang_1', 6.3, -22.7), ('cum_bang_2', 14.6, -22.7), ('cum_bang_2', -14.2, -23.2), ('cum_bang_1', 27.0, -21.2), ('cum_bang_2', -29.4, -20.4), ('cum_bang_2', -41.6, 13.9), ('cum_bang_1', -12.4, 22.6)): add(k, x, z)
# ---- cờ rách, kiếm gãy phía lối sang Chiến Trường Cổ (ngoài mép, chỉ để nhìn) ----
co_rach('co_rach_0', 0, 4.9, 1.0, 8, 1); co_rach('co_rach_1', 2, 4.5, .92, -7, 1); co_rach('co_rach_2', 1, 5.4, 1.06, 5, -1)
for k, x, z in (('co_rach_0', -47.6, -24.8), ('co_rach_1', -53, -20.6), ('co_rach_2', -40.4, -20.6), ('co_rach_1', -50.0, -8.0)): add(k, x, z)
for i, (x, z) in enumerate(((-46.6, -9.2), (-49, -18.8), (-51.4, -10.4), (-55, -18), (-44.8, -19.6), (-42.6, -19.4), (-38.0, -19.6), (-47.8, -21.6))): add(f'kiem_to_{i}', x, z)
QUAI = dict(soi=[(-37, -3.6), (-38.6, 5.2), (-36.2, 6.8), (-39.6, 12.0), (-31.4, 15.2), (-37.4, 21.0), (-34.6, 24.8), (-28.0, 26.8), (-23.6, 18.6), (-21.0, 20.4), (-24.8, 21.6), (-15.6, 17.6), (-12.8, 19.4), (-14.4, 26.4), (-8.6, 24.0), (-3.4, 19.0), (.4, 20.8), (2.4, 27.6), (6.4, 25.4), (8.4, 28.6), (10.2, 19.0), (12.8, 21.2), (17.0, 18.6), (18.8, 27.8), (21.0, 30.0),
                 (38.2, .8), (40.4, 3.6), (37.8, 7.4), (41.2, 22.4), (33.6, -18.2), (28.0, -18.6), (17.4, -21.6), (-18.6, -20.4), (-32.2, -19.4), (-21.4, -.8), (-9.6, 1.6), (3.4, 7.6), (15.4, -11.8), (25.6, -8.0)],
            gau_tuyet=[(-39, -1.0), (-33.0, 9.4), (-29.6, 23.4), (-10.0, 28.0), (41.0, 13.4), (25.4, -16.8), (14.2, -20.2), (-11.8, -21.2), (-21.4, -17.8), (-28.6, -16.6), (-24.0, -3.2), (-12.2, 3.8), (18.0, -13.6), (24.2, 2.6)],      # gấu: ổ trên bờ và quanh cửa hang, vài con ra băng
            tinh_linh_bang=[(-23.4, -12.6), (-11.4, -6.6), (-10.4, -14.6), (10.6, -4.2), (24.6, -4.4), (12.8, 4.8), (9.6, -17.8), (-4.6, 9.2), (-18.6, 6.4), (8.2, 9.6), (-27.0, 2.4), (20.0, 6.0)],      # tinh linh: chỉ trên băng, quanh hai chỗ băng vỡ
            trum_gau=[(1.5, -4.5)])      # trùm: giữa hồ, chỗ băng mỏng nhất
MOI_QUAI = [q for ds in QUAI.values() for q in ds]
# ---- thông: rìa map dày, trong map thưa, chừa lối đi và chỗ quái ----
THONG = [(-41.4, -17.6, 2), (-36.0, -21.0, 1), (-31.6, -21.6, 2), (-40.8, 3.0, 1), (-41.0, 9.0, 0), (-39.8, 15.4, 2), (-40.4, 19.6, 1), (-39.6, 27.6, 0), (-36.0, 28.2, 1), (-31.6, 28.4, 0), (-28.6, 30.2, 2), (-31.0, 19.0, 1), (-27.4, 17.6, 3), (-20.4, 30.0, 1), (-16.6, 30.0, 3), (-16.8, 22.6, 2), (-6.6, 30.2, 1), (-2.4, 24.0, 3), (6.0, 31.0, 0), (10.4, 30.6, 2), (15.0, 23.4, 2), (18.6, 30.4, 1), (39.6, 28.8, 0), (42.0, 28.2, 2), (42.2, 19.0, 1), (42.0, 10.4, 0), (42.4, 4.8, 2), (41.8, -5.4, 3), (40.4, -9.0, 3), (39.8, -18.6, 1), (36.4, -19.2, 0), (31.8, -21.4, 1), (25.8, -23.0, 2), (20.4, -23.4, 3), (-22.6, -23.4, 2), (-17.8, -23.8, 3), (-33.6, 1.6, 3)]
XA = [(-47.4, 5, 0), (-49, 12, 1), (-47.8, 21, 0), (-49, 30, 1), (-45, 34.4, 0), (-54, 9, 0), (-55, 20, 1), (-39, 34.2, 1), (-30, 35.4, 0), (-18, 35.6, 1), (-7, 35.4, 0), (8, 36, 1), (20, 35.6, 0), (32, 35.4, 1), (43, 34.4, 0), (48.4, 28, 1), (48.6, 21, 0), (49, 11, 1), (48.4, 2.6, 0), (49.6, -5, 1), (55, 8, 0), (55, 22, 1), (50.6, -20.6, 0), (57, -21.6, 1), (62, -20, 0), (46.6, -20.4, 2), (-48.6, -2, 1), (-54.6, -2.6, 0)]
CAM = [(x, z, max(a, b) + .5) for x, z, a, b, _ in TANG] + [(p[1], p[3], 1.7) for p in P if p[0].startswith(('cum_bang', 'co_phai', 'bep', 'den_', 'kiem_', 'co_rach'))] + [(x, z, 1.5) for x, z in MOI_QUAI]
def dg(x, z, ds): return float(gan_duong(np.array([[float(x)]]), np.array([[float(z)]]), ds)[0, 0])
def trong_san(x, z, r=0.): return x0 - r < x < x1 + r and z0 - r < z < BAC[3] + r
def trong_(x, z, r=.3): return ho1(x, z) < -.9 - r and dg(x, z, DUONG_D) > 2.4 + r and dg(x, z, DUONG_T) > 2.2 + r and not trong_san(x, z, .6 + r) and not (abs(x) < 4.2 and z < -19) and all(math.hypot(x - a, z - b) > R + r for a, b, R in CAM) and all(abs(x - a) > p + r or abs(z - b) > q + r for a, b, p, q, _ in VIEN) and z > (-23.4 if abs(x) < 26 else -21.6)
bo = []
for x, z, i in THONG:
    if ho1(x, z) > -1.6 or dg(x, z, DUONG_D) < 2.7 or dg(x, z, DUONG_T) < 2.6 or trong_san(x, z, .8) or any(math.hypot(x - a, z - b) < 1.5 for a, b in MOI_QUAI): bo.append((x, z)); continue
    add(f'thong_{i}', x, z); CAM.append((x, z, 1.4))
print('bo thong', bo)
for x, z, i in XA: add(f'thong_{i}', x, z)
g = np.random.default_rng(77); LAU_ = []
for _ in range(2600):                                                                       # lau khô mọc cụm quanh hồ và bên tảng đá
    if len(LAU_) > 92: break
    if g.random() < .62: t = g.uniform(0, 6.283); cx_, cz_ = 34 * math.cos(t), -3.6 + 19.6 * math.sin(t)
    else: a, b, r_ = CAM[int(g.integers(len(TANG)))]; t = g.uniform(-.5, 3.6); cx_, cz_ = a + math.cos(t) * (r_ + .5), b + math.sin(t) * (r_ + .1)
    if math.sin(cx_ * .5 + 1) * math.cos(cz_ * .42) < -.1: continue
    for _ in range(int(g.integers(1, 4))):
        x, z = cx_ + g.normal(0, .8), cz_ + g.normal(0, .5)
        if trong_(x, z, .1) and all(math.hypot(x - a, z - b) > .8 for a, b in LAU_): LAU_.append((x, z)); add(f'lau_{int(g.integers(3))}', x, z, 0., float(round(g.uniform(-16, 16))))
n_ = 0
for _ in range(5000):
    if n_ > 80: break
    x, z = g.uniform(-42, 42), g.uniform(-22, 31)
    if not trong_(x, z, .35) or math.sin(x * .33 + .6) * math.cos(z * .29 + x * .12) < .02: continue
    n_ += 1; k = ('co_0', 'co_1', 'co_2', 'co_1', 'bui_0', 'co_0')[int(g.integers(6))]; add(k, x, z); CAM.append((x, z, .5))
n_ = 0
for _ in range(3000):
    if n_ > 15: break
    x, z = g.uniform(-41, 41), g.uniform(-21, 30)
    if trong_(x, z, 1.4): n_ += 1; add(f'da_{(1, 3, 3, 0)[n_ % 4]}', x, z); CAM.append((x, z, 2.4))
moc('dat'); dung = {p[0] for p in P} | {'mat_san', 'manh_0', 'manh_1', 'manh_2'}
muon('kim_chien_truong_co_dat.py', 'def luu(m, tep)', 'for k in list(MH): luu')
add('vach_lo', 0, 0); dung.add('vach_lo')
for k in list(MH): luu(MH[k], OUT + f'{k}.obj') if k in dung else MH.pop(k)
at.im.save(OUT + 'bang_mau.png'); mesh = {k: RES + f'{k}.obj' for k in MH}
SP = (39.2, -13.); cay_ = [k for k in MH if k.startswith(('bui_', 'co_0', 'co_1', 'co_2', 'lau_', 'thong_')) and k != 'thong_xa']; vach_ = [k for k in MH if k.startswith(('vach_t', 'vach_d', 'da_vien', 'da_xa', 'tang_', 'cua_hang', 'nhu_bang', 'thong_xa'))]
MAT = {'mat_bh': (RES + 'bang_mau.png', [k for k in MH if k not in cay_ + vach_ + ['mat_san', 'long_hang']]), 'mat_cay': (RES + 'bang_mau.png', cay_), 'mat_vach': (RES + 'bang_mau.png', vach_), 'mat_hang': (RES + 'bang_mau.png', ['long_hang'])}
TEP = OUT + 'bang_ho.tscn'; n = viet_canh(G, 'BangHo', RES + 'nen.png', W0, D0, spawn=SP, gioi_min=(-44.6, -26.6), gioi_max=(44.8, 31.0), quai=True, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=MAT, hop_va_cham=HV, den=(), out=TEP)

# ======================== viền chặn ========================
R2(-48, -44.7, -30, -18.2); R2(-48, -43.4, -9.6, 34); R2(44.9, 48, -30, -17.4); R2(43.6, 48, -9.4, 34); R2(-46, 46, 31.0, 34); R2(-6, -3.0, -30, -24.6); R2(3.0, 6, -30, -24.6); R2(-4, 4, -29, -27.2)
def doan(R, a, b, day=.6, them=.3): a, b = np.array(a, float), np.array(b, float); c_ = (a + b) / 2; d_ = b - a; R.append((float(np.hypot(*d_)) + them, day, float(c_[0]), float(c_[1]), -math.degrees(math.atan2(d_[1], d_[0]))))
for (cx, cz), _ in LO:                                                                      # mép nước: bắn tia từ tâm ra tìm mép
    q = []
    for t in np.linspace(0, 2 * math.pi, 23)[:-1]:
        r = .2
        while lo1(cx + r * math.cos(t), cz + r * math.sin(t)) > 0: r += .05
        q.append((cx + (r - .12) * math.cos(t), cz + (r - .12) * math.sin(t)))
    for a, b in zip(q, q[1:] + q[:1]): doan(RANH_N, a, b, .5, .2)
print('ket', [(q, p[0]) for q in MOI_QUAI for p in P if p[0].startswith(('da_0', 'da_1', 'da_3', 'thong_', 'cum_', 'den_', 'bep')) and p[0] != 'thong_xa' and math.hypot(q[0] - p[1], q[1] - p[3]) < 1.3], '| duoi nuoc', [q for q in MOI_QUAI if lo1(*q) > -.8])

# ======================== cảnh ========================
c = open(TEP, encoding='utf8').read(); ER, SR_, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
for s_, i_ in (('cong_canh', 's_cong'), ('do_hoa_nhe', 's_nhe'), ('loi_dan', 's_dan'), ('mat_cao', 's_cao'), ('mat_cao_anh', 's_lom'), ('gio_bien', 's_gio'), ('gio_cat', 's_bui'), ('lua_chay', 's_lua'), ('quang_lua', 's_quang'), ('tuyet_roi', 's_tuyet'), ('dau_chan_tuyet', 's_dau'), ('bang_troi', 's_troi')): ext('Script', f'res://canh/{s_}.gd', i_)
ext('ArrayMesh', RES + 'mat_san.obj', 'm_nen'); [ext('ArrayMesh', RES + f'manh_{i}.obj', f'mb_manh{i}') for i in range(3)]
for k, i_ in (('vet_gio', 'sh_vet'), ('quang_tron', 'sh_quang'), ('mat_bang', 'sh_bang'), ('nuoc_gieng', 'sh_nuoc')): ext('Shader', f'res://canh/khong_khi/{k}.gdshader', i_)
if not os.path.exists(OUT + 'phan_chieu.png'): Image.new('RGBA', (64, 32)).save(OUT + 'phan_chieu.png')
TT.crop((0, 0, 256, 160)).convert('RGB').save(OUT + 'tuyet_ngoai.png')
for t_, i_ in ((RES + 'tuyet_ngoai.png', 't_tuyet'), ('res://canh/kim/kim_dien/nui.png', 't_nui'), (RES + 'mat_bang.png', 't_bang'), (RES + 'phan_chieu.png', 't_phan'), (RES + 'lom.png', 't_lom'), *[(RES + f'nuoc_{i}.png', f't_nuoc{i}') for i in range(len(LO))]): ext('Texture2D', t_, i_)
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
sua('res://canh/khong_khi/nen.gdshader', 'res://canh/khong_khi/nen_ke.gdshader')
for k, bk in (('mat_cay', 2.8), ('mat_vach', 2.6)): i_ = c.index(f'id="{k}"'); j_ = c.index('ban_kinh = 1.9', i_); c = c[:j_] + f'ban_kinh = {bk}' + c[j_ + 14:]
for ten, R, nhom in (('Ranh', RANH, ''), ('RanhNuoc', RANH_N, ' groups=["ranh_nuoc"]')):
    N_.append(f'[node name="{ten}" type="StaticBody3D" parent="."{nhom}]')
    for i, (w, d, x_, z_, q) in enumerate(R): SR_.append(f'[sub_resource type="BoxShape3D" id="{ten}_{i}"]{NL}size = Vector3({w:.2f}, 40, {d:.2f})'); N_.append(f'[node name="{ten}{i}" type="CollisionShape3D" parent="{ten}"]{NL}position = Vector3({x_:.2f}, 6, {z_:.2f}){NL}' + (f'rotation_degrees = Vector3(0, {q:.1f}, 0){NL}' if q else '') + f'shape = SubResource("{ten}_{i}")')
v4 = lambda ds: 'PackedVector4Array(' + ', '.join(f'{x:.2f}, {y:.2f}, {z:.2f}, {k:g}' for x, y, z, k in ds) + ')'
N_.append(f'[node name="SanTap" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}mat = Rect2({x0}, {z0}, {x1 - x0:g}, {z1 - z0:g}){NL}cao = {YD}{NL}bac = Array[Rect2]([Rect2({BAC[0]}, {BAC[2]}, {BAC[1] - BAC[0]:g}, {BAC[3] - BAC[2]:g})]){NL}phia_thap = PackedStringArray("nam")')
N_.append(f'[node name="LomBang" type="Node3D" parent="."]{NL}script = ExtResource("s_lom"){NL}anh = ExtResource("t_lom"){NL}goc = Vector2({hx0:g}, {hz0:g}){NL}rong = Vector2({hx1 - hx0:g}, {hz1 - hz0:g}){NL}he = -1.0')
# ---- mặt băng, nước chỗ vỡ, mảnh băng trôi ----
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_bang"]{NL}shader = ExtResource("sh_bang"){NL}shader_parameter/anh = ExtResource("t_bang"){NL}shader_parameter/phan_chieu = ExtResource("t_phan"){NL}shader_parameter/goc = Vector2({hx0:g}, {hz0:g}){NL}shader_parameter/co = Vector2({hx1 - hx0:g}, {hz1 - hz0:g})'); SR_.append(f'[sub_resource type="PlaneMesh" id="q_bang"]{NL}material = SubResource("m_bang"){NL}size = Vector2({hx1 - hx0:g}, {hz1 - hz0:g})')
N_.append(f'[node name="MatBang" type="MeshInstance3D" parent="."]{NL}position = Vector3({(hx0 + hx1) / 2:g}, {YB}, {(hz0 + hz1) / 2:g}){NL}cast_shadow = 0{NL}mesh = SubResource("q_bang")')
for i, (cx, cz, w, d) in enumerate(NUOC_): SR_.append(f'[sub_resource type="ShaderMaterial" id="m_nuoc{i}"]{NL}shader = ExtResource("sh_nuoc"){NL}shader_parameter/anh = ExtResource("t_nuoc{i}"){NL}shader_parameter/loe = Vector3(0.10, 0.22, 0.28)'); SR_.append(f'[sub_resource type="PlaneMesh" id="q_nuoc{i}"]{NL}material = SubResource("m_nuoc{i}"){NL}size = Vector2({w:g}, {d:g})'); N_.append(f'[node name="NuocHo{i}" type="MeshInstance3D" parent="."]{NL}position = Vector3({cx}, {YB - .42:.2f}, {cz}){NL}cast_shadow = 0{NL}mesh = SubResource("q_nuoc{i}")')
YM = YB - .20; N_.append(f'[node name="BangTroi" type="Node3D" parent="."]{NL}script = ExtResource("s_troi"){NL}luoi = Array[Mesh]([ExtResource("mb_manh0"), ExtResource("mb_manh1"), ExtResource("mb_manh2")]){NL}chat = SubResource("mat_bh"){NL}cho = {v4([(-17.4, YM, -9.8, 0), (-14.6, YM, -8.8, 2), (-20.0, YM, -9.2, 2), (18.8, YM, -2.6, 0), (15.2, YM, -1.8, 1), (17.6, YM, -.2, 1), (19.4, YM, 1.5, 0), (13.6, YM, .1, 2), (21.2, YM, -.6, 2)])}')
# ---- tuyết ngoài mép, núi xa ----
SR_.append(f'[sub_resource type="StandardMaterial3D" id="m_tuyet"]{NL}albedo_texture = ExtResource("t_tuyet"){NL}albedo_color = Color(0.82, 0.83, 0.94, 1){NL}texture_filter = 0{NL}roughness = 1.0{NL}uv1_scale = Vector3(26, 24, 1)'); SR_.append(f'[sub_resource type="PlaneMesh" id="q_tuyet"]{NL}material = SubResource("m_tuyet"){NL}size = Vector2(280, 160)')
N_.append(f'[node name="TuyetNgoai" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, -2.6, 0){NL}cast_shadow = 0{NL}mesh = SubResource("q_tuyet")')
SR_.append(f'[sub_resource type="StandardMaterial3D" id="m_nui"]{NL}shading_mode = 0{NL}albedo_texture = ExtResource("t_nui"){NL}albedo_color = Color(0.80, 0.74, 0.90, 1){NL}texture_filter = 0'); SR_.append(f'[sub_resource type="QuadMesh" id="q_nui"]{NL}material = SubResource("m_nui"){NL}size = Vector2(200, 64)'); N_.append(f'[node name="NuiXa" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, 24, -76){NL}cast_shadow = 0{NL}mesh = SubResource("q_nui")')
# ---- tuyết rơi, gió, dấu chân ----
N_.append(f'[node name="TuyetRoi" type="Node3D" parent="." node_paths=PackedStringArray("muc_tieu")]{NL}script = ExtResource("s_tuyet"){NL}muc_tieu = NodePath("../NhanVat"){NL}so_hat = 440')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_vet"]{NL}shader = ExtResource("sh_vet"){NL}shader_parameter/mau = Vector3(1.0, 1.0, 1.0)'); N_.append(f'[node name="Gio" type="Node3D" parent="."]{NL}script = ExtResource("s_gio"){NL}chat = SubResource("m_vet"){NL}huong = Vector3(0.98, 0, 0.2)')
N_.append(f'[node name="BuiTuyet" type="Node3D" parent="."]{NL}script = ExtResource("s_bui"){NL}tuyet = true{NL}theo_cao = true'); N_.append(f'[node name="DauChan" type="MultiMeshInstance3D" parent="."]{NL}script = ExtResource("s_dau")')
# ---- đèn, lửa, ánh hang ----
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_quang_v"]{NL}render_priority = 2{NL}shader = ExtResource("sh_quang"){NL}shader_parameter/mau = Color(0.44, 0.27, 0.10, 1)'); SR_.append(f'[sub_resource type="ShaderMaterial" id="m_quang_x"]{NL}render_priority = 2{NL}shader = ExtResource("sh_quang"){NL}shader_parameter/mau = Color(0.08, 0.24, 0.42, 1)')
DENG = [(p[1] + (1.15 if p[0] == 'den_p' else -1.15), p[2] + 3.15, p[3]) for p in P if p[0] in ('den_p', 'den_t')]
N_.append(f'[node name="QuangDen" type="MultiMeshInstance3D" parent="."]{NL}material_override = SubResource("m_quang_v"){NL}cast_shadow = 0{NL}script = ExtResource("s_quang"){NL}cho = {v4([(x, y, z + .5, 3.0) for x, y, z in DENG] + [(x, 2.3, z + .6, 3.8) for x, z in CHAU])}')
N_.append(f'[node name="QuangHang" type="MultiMeshInstance3D" parent="."]{NL}material_override = SubResource("m_quang_x"){NL}cast_shadow = 0{NL}script = ExtResource("s_quang"){NL}cho = {v4([(0, .9, -32.6, 4.6), (0, 1.6, -30.6, 6.5)])}')
def den(ten, x, y, z, mau, nang, tam): N_.append(f'[node name="{ten}" type="OmniLight3D" parent="."]{NL}position = Vector3({x:g}, {y:.2f}, {z:g}){NL}light_color = Color({mau}, 1){NL}light_energy = {nang:g}{NL}omni_range = {tam:g}{NL}distance_fade_enabled = true{NL}distance_fade_begin = 38.0{NL}distance_fade_length = 8.0')
for i, (x, y, z) in enumerate(DENG): den(f'DenCot{i}', x, y - .3, z + .9, '1.0, 0.74, 0.42', 1.5, 6.2)
den('AnhHang', 0, 2.2, -29.6, '0.36, 0.72, 1.0', 1.5, 7.5)
for i, (x, z) in enumerate(CHAU): N_.append(f'[node name="LuaBep{i}" type="Node3D" parent="."]{NL}position = Vector3({x}, 1.74, {z + .1:.2f}){NL}script = ExtResource("s_lua"){NL}co = 0.95{NL}nang_den = 1.9{NL}tam_den = 7.5')
N_.append(f'[node name="LoiDan" type="Node" parent="."]{NL}script = ExtResource("s_dan"){NL}chu = "Băng Hồ. Lớp băng ở giữa hồ mỏng lắm. Yến Sương tập kiếm trên đó từ năm sáu tuổi."')
# ---- quái ----
V4 = lambda ds: 'Array[Vector4]([' + ', '.join('Vector4(' + ', '.join(f'{v:g}' for v in d) + ')' for d in ds) + '])'; TH = [(x, z, k) for k, ds in QUAI.items() for x, z in ds]; KIENG = ((x0 + x1) / 2, 19.4, 9.0, 8.6); print('quai trong cho nghi', [q for q in TH if ((q[0] - KIENG[0]) / (KIENG[2] + .8)) ** 2 + ((q[1] - KIENG[1]) / (KIENG[3] + .8)) ** 2 < 1], 'so quai', len(TH))
sua('script = ExtResource("cd")\n', 'script = ExtResource("cd")\ntha_rieng = PackedVector3Array(' + ', '.join(f'{x:g}, 0, {z:g}' for x, z, _ in TH) + ')\ntha_loai = PackedStringArray(' + ', '.join(f'"{t}"' for *_, t in TH) + f')\nhoi_sinh = 14.0\nvung_kieng = {V4([KIENG])}\n')
# ---- cổng ----
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, x_, z_, w, d, kh in (('Dong', 44.2, -13.4, 1.2, 7.6, f'toi = "res://canh/kim/pho_ren_kiem/pho_ren_kiem.tscn"{NL}cong_den = "Tay"{NL}vao = Vector3(-4.4, 0, 0){NL}huong_vao = "trai"'), ('Tay', -44.0, -14., 1.2, 8.0, f'toi = "res://canh/kim/chien_truong_co/chien_truong_co.tscn"{NL}cong_den = "Dong"{NL}vao = Vector3(4.4, 0, 0){NL}huong_vao = "phai"'), ('Bac', 0., -26.2, 5.4, 1.2, f'khoa = "Băng Tinh Động bị băng lấp kín, chưa vào được."{NL}vao = Vector3(0, 0, 4.0){NL}huong_vao = "xuong"')):
    SR_.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 40, {d})'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_:g}, 0, {z_:g}){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{kh}'); N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 0.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR_) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.72, 0.66, 0.84, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.74, 0.71, 0.88, 1)'), ('light_color = Color(1, 0.92, 0.78, 1)\nlight_energy = 0.8', 'light_color = Color(1, 0.93, 0.92, 1)\nlight_energy = 0.62'),
               ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 58.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 80.0'), ('glow_intensity = 0.3', 'glow_intensity = 0.22'), ('ambient_light_color = Color(0.66, 0.72, 0.9, 1)', 'ambient_light_color = Color(0.74, 0.74, 0.92, 1)'), ('ambient_light_energy = 0.42', 'ambient_light_energy = 0.50'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.03'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\ncay_roi = PackedStringArray("khong_co")\nco_buom = false\nmau_hat = Color(1, 1, 1, 0.5)\n\n[node name="ChienDau"')): sua(a_, b_)
sua('mesh = SubResource("mesh_nen")' + NL, 'mesh = ExtResource("m_nen")' + NL + 'material_override = SubResource("mat_nen")' + NL + 'cast_shadow = 0' + NL)
for k in ('co_0', 'co_1', 'co_2', 'bui_0', 'lau_0', 'lau_1', 'lau_2', 'da_xa', 'thong_xa', 'vach_t1', 'vach_d1', 'vach_ho', 'vach_lo', 'long_hang', 'nhu_bang'): k in MH and sua(f'mesh = ExtResource("m_{k}")' + NL, f'mesh = ExtResource("m_{k}")' + NL + 'cast_shadow = 0' + NL, -1)
print('tinh linh ngoai bang', [q for q in QUAI['tinh_linh_bang'] if ho1(*q) < .6 or lo1(*q) > -.9], 'gan trum', [q for q in MOI_QUAI if 0 < math.dist(q, QUAI['trum_gau'][0]) < 8])
open(TEP, 'w', encoding='utf8', newline='\n').write(c)
from collections import Counter
print('xong', n, 'vat; lau', len(LAU_), 'atlas', at.cur, 'ranh', len(RANH), len(RANH_N), 'tam giac', sum(len(MH[p[0]].v) // 3 for p in P), sorted(((v * len(MH[k].v) // 3000, k, v) for k, v in Counter(p[0] for p in P).items()), reverse=True)[:10]); moc('het')
print('da nho', [(p[0], round(p[1], 1), round(p[3], 1)) for p in P if p[0].startswith('da_') and p[0][3:].isdigit()])
