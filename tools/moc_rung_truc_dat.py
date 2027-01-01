# Phần cuối của tools/moc_rung_truc.py: đặt vật, va chạm, nắng, lá rơi, 19 quái, cổng.
P = []; RANH = []
def add(k, x, z, y=None, q=0.): P.append((k, x, cao(x, z) if y is None else y, z, q))
def R2(x0, x1, z0, z1, q=0.): RANH.append((x1 - x0, z1 - z0, (x0 + x1) / 2, (z0 + z1) / 2, q))
def ranh_doan(ds, day=.6, them=.3):
    for a, b in zip(ds, ds[1:]): a, b = np.array(a, float), np.array(b, float); c_ = (a + b) / 2; d_ = b - a; RANH.append((float(np.hypot(*d_)) + them, day, float(c_[0]), float(c_[1]), -math.degrees(math.atan2(d_[1], d_[0]))))
for k in ('vach_tay', 'vach_giua', 'vach_dong', 'vach_bac', 'da_buoc'): add(k, 0, 0, 0)
for ds in (MEP_T, MEP_G, MEP_D): ranh_doan([(x, z + .55) for x, z in ds], 1.5)                    # vách
for e in (-1, 1): a, b = sorted((e * 3.62, e * 4.3)); R2(a, b, BZ0 - BSB - .3, BZ0 + .3)
R2(30.4, 31.15, DOC_[2] - .2, DOC_[3] + .2); R2(37.05, 37.8, DOC_[2] - .2, DOC_[3] + .2)
R2(-17.8, -10.6, -5.4, -1.0); R2(-17, -9.4, -8, -5)                                             # lòng hồ sâu
moi = np.random.default_rng(77); XOAY = lambda: float(moi.uniform(-24, 24)); GOCT = []
for i, (x, z, k) in enumerate(CUM):
    add(('tre_4', 'tre_0', 'tre_1', 'tre_3' if i % 2 else 'tre_2')[k], x, z, q=XOAY()); r_ = (1.5, 1.3, 1.15, .8)[k]; R2(x - r_, x + r_, z - r_ * .7, z + r_ * .7); GOCT.append((x, z, r_ + .9))
for i, (x, z, tl) in enumerate(CO_THU): add(f'ct_{i}', x, z); add(f'tan_{i}', x, z); r_ = 3.15 * tl; R2(x - r_ * 1.35, x + r_ * 1.35, z - r_ * .8, z + r_ * .8); R2(x - r_ * .8, x + r_ * .8, z - r_ * 1.3, z + r_ * 1.3); GOCT.append((x, z, r_ * 2.3))
for x, z, r_ in DAR: k = 'da_0' if r_ >= 1 else 'da_1' if r_ > .72 else 'da_2'; add(k, x, z, q=XOAY() * .5); a = {'da_0': 1.7, 'da_1': 1.2, 'da_2': .8}[k]; R2(x - a, x + a, z - a * .55, z + a * .35); GOCT.append((x, z, a + .5))
for i, (x, z) in enumerate(BIA): add('bia' if i % 2 else 'bia_b', x, z); R2(x - 1.2, x + 1.2, z - .7, z + .35); GOCT.append((x, z, 2))
add('gia_cung', *GIA); R2(GIA[0] - 1.7, GIA[0] + 1.7, GIA[1] - .5, GIA[1] + .4); add('thung_ten', *TEN); R2(TEN[0] - .8, TEN[0] + .8, TEN[1] - .6, TEN[1] + .5); add('khan', *KHAN); R2(KHAN[0] - .7, KHAN[0] + .7, KHAN[1] - .5, KHAN[1] + .4); add('ong_truc', *ONG); R2(ONG[0] - .9, ONG[0] + .6, ONG[1] - .5, ONG[1] + .4)
add('gian_thuoc', *GIAN); R2(GIAN[0] - 1.9, GIAN[0] + 1.9, GIAN[1] - .3, GIAN[1] + 1.1); add('gio_thuoc', GIAN[0] - 2.6, GIAN[1] + 1.2); R2(GIAN[0] - 3.2, GIAN[0] - 2.0, GIAN[1] + .8, GIAN[1] + 1.5); GOCT += [(*GIA, 2.4), (*TEN, 1.4), (*KHAN, 1.6), (*ONG, 1.4), (*GIAN, 3)]
# ======================== rừng trúc dày bao quanh ========================
g = np.random.default_rng(12); DB = [([tuple(p) for p in cong_muot(ds, 1.)] if len(ds) > 2 else ds, w) for ds, w in DUONG]; ban = lambda x, z, le=0.: min(gan(x, z, ds) - w / 2 for ds, w in DB) > le and nuoc_f(np.array([x]), np.array([z]))[0] < -.5 - le
nr = 0; RUNG = []
def rung(x, z, cach=2.3, le=1.6):
    global nr
    if any(math.hypot(x - a, (z - b) * 1.15) < cach for a, b in RUNG) or not ban(x, z, le) or any(math.hypot(x - a, z - b) < r + .6 for a, b, r in GOCT): return
    RUNG.append((x, z)); add(f'rung_{int(g.integers(3))}', x, z, q=float(g.uniform(-40, 40))); nr += 1
for h, z0 in enumerate((-38.4, -41.6, -45.4)):                                                   # bắc: ba lớp
    for x in np.arange(-55, 56, 3.1): rung(x + (1.5 if h % 2 else 0) + g.uniform(-.7, .7), z0 + g.uniform(-.6, .6))
for s_ in (-1, 1):                                                                              # tây, đông: ba lớp; cửa đường để thoáng
    for h, x0 in enumerate((44.8, 48.4, 52.4)):
        for z in np.arange(-35, 28, 3.2):
            x = s_ * (x0 + g.uniform(-.6, .6)); z_ = z + (1.6 if h % 2 else 0) + g.uniform(-.6, .6)
            if abs(z_ - zs(x)) < 1.9 and z_ > zs(x) - 1.: continue
            rung(x, z_, 2.3, 2.2)
for x, z in ((-41.6, 27.4), (-43.4, 24.4), (42.4, 27.4), (43.6, 24.0)): rung(x, z, 2.3)
for x in np.arange(-44, 45, 1.9):                                                                # nam: bụi thấp để không che người
    for z in (30.2, 32.4, 35.0, 38.2):
        x_, z_ = x + g.uniform(-.8, .8), z + g.uniform(-.6, .6)
        if nuoc_f(np.array([x_]), np.array([z_]))[0] < -.8: add(('bui_truc', 'bui_truc_b', 'truc_mang', 'bui_truc', 'duong_xi')[int(g.integers(5))], x_, z_)
for ds in ([(-46, -36.8), (-20, -37.8), (-9.4, -37.8)], [(1.2, -37.8), (46, -36.8)], [(43.9, -38), (43.9, -12.6)], [(-43.9, -38), (-43.9, -13)], [(-43.9, 9.6), (-43.9, 30)], [(43.9, 7.2), (43.9, 30)], [(-43.9, -12), (-43.9, .6)], [(43.9, -11), (43.9, -1.)], [(-46, 29.6), (46, 29.6)]): ranh_doan(ds, 1.0)
# ======================== bụi, dương xỉ, hoa, măng: mọc quanh gốc, chân vách, bờ nước ========================
QM = [(x, z, 1.5) for ds in MA.values() for x, z in ds]; n_ = 0; thu = 0; RAI = []
trong = lambda x, z: abs(x) < 43 and -36.6 < z < 28.6 and ban(x, z, .5) and dgd(x, z, BAI) < -.9 and not (30 < x < 38.2 and -17.6 < z < -3) and not (abs(x) < 4.8 and -12 < z < -2.6) and not (-.3 < z - zs(x) < 1.5)
def dat(k, x, z, cach=1.1):
    global n_
    if not trong(x, z) or any(math.hypot(x - a, z - b) < r * .72 for a, b, r in GOCT) or any(math.hypot(x - a, z - b) < r for a, b, r in QM) or any(math.hypot(x - a, z - b) < cach for a, b in RAI): return False
    RAI.append((x, z)); add(k, x, z, q=float(g.uniform(-20, 20))); n_ += 1; return True
NHO = ('duong_xi_nho', 'bui_truc_nho', 'duong_xi_nho', 'bui_truc_nho', 'duong_xi', 'bui_truc')
for x in np.arange(-43, 43, 3.1):                                                                # chân vách
    if abs(x) > 5 and not 29.8 < x < 38.4: dat(NHO[int(g.integers(6))], x + g.uniform(-.4, .4), zs(x) + 1.75 + g.uniform(0, .5), 1.6)
for x, z, r_ in GOCT[:len(CUM) + 2]:
    for _ in range(3): a = g.uniform(0, 6.28); dat(NHO[int(g.integers(6))], x + math.cos(a) * r_ * 1.02, z + math.sin(a) * r_ * .95, .9)
while thu < 1500 and n_ < 185:
    thu += 1; x, z = g.uniform(-42, 42), g.uniform(-36, 28)
    if math.sin(x * .37 + 1) * math.cos(z * .33 + x * .1) > .05: dat(NHO[int(g.integers(4))], x, z, 1.7)
print('rung', nr, 'bui', n_); moc('dat'); dung = {p[0] for p in P} | {'mat_san', 'suoi_tren', 'suoi_duoi', 'thac', 'thac_ong'}
for k in list(MH): MH[k].save(OUT + f'{k}.obj') if k in dung else MH.pop(k)
at.im.save(OUT + 'bang_mau.png'); RIENG = ('mat_san', 'suoi_tren', 'suoi_duoi', 'thac', 'thac_ong'); mesh = {k: RES + f'{k}.obj' for k in MH if k not in RIENG}; SP = (40.4, 3.)
tan_ = [k for k in mesh if k.startswith(('tan_', 'tre_', 'rung_', 'khan'))]; to_ = [k for k in mesh if k.startswith('ct_')]; cay_ = [k for k in mesh if k.startswith(('bui_', 'duong_xi', 'truc_mang'))]; vach_ = [k for k in mesh if k.startswith('vach_')]
MAT = {'mat_rt': (RES + 'bang_mau.png', [k for k in mesh if k not in tan_ + to_ + cay_ + vach_]), 'mat_cay': (RES + 'bang_mau.png', cay_), 'mat_to': (RES + 'bang_mau.png', to_), 'mat_tan': (RES + 'bang_mau.png', tan_), 'mat_vach': (RES + 'bang_mau.png', vach_)}
TEP = OUT + 'rung_truc_xanh.tscn'; n = viet_canh(G, 'RungTrucXanh', RES + 'nen.png', W0, D0, spawn=SP, gioi_min=(-45, -38.6), gioi_max=(45, 28.8), quai=True, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=MAT, hop_va_cham={}, den=(), out=TEP)
# ======================== cảnh ========================
c = open(TEP, encoding='utf8').read(); ER, SR_, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
for s_, i_ in (('cong_canh', 's_cong'), ('do_hoa_nhe', 's_nhe'), ('loi_dan', 's_dan'), ('mat_cao', 's_cao'), ('la_cuon', 's_la'), ('bui_nuoc', 's_bui')): ext('Script', f'res://canh/{s_}.gd', i_)
for k, i_ in (('tia_nang', 'sh_tia'), ('suoi', 'sh_suoi'), ('thac', 'sh_thac')): ext('Shader', f'res://canh/khong_khi/{k}.gdshader', i_)
ext('Shader', 'res://canh/tan_cay.gdshader', 'sh_tan')
for k, i_ in (('co_ngoai', 't_co'), ('la_truc', 't_la'), ('do_sau', 't_sau'), ('day_nuoc', 't_day')): ext('Texture2D', RES + k + '.png', i_)
for k in RIENG: ext('ArrayMesh', RES + k + '.obj', 'l_' + k)
sua('res://canh/khong_khi/nen.gdshader', 'res://canh/khong_khi/nen_ke.gdshader'); sua('mesh = SubResource("mesh_nen")' + NL, 'mesh = ExtResource("l_mat_san")' + NL + 'material_override = SubResource("mat_nen")' + NL)
sua('id="mat_tan"]\nshader = ExtResource("sh_vat")', 'id="mat_tan"]\nshader = ExtResource("sh_tan")')
for k, bk in (('mat_cay', 2.2), ('mat_to', 3.2), ('mat_tan', 3.6), ('mat_vach', 2.0)): i_ = c.index(f'id="{k}"'); j_ = c.index('ban_kinh = 1.9', i_); c = c[:j_] + f'ban_kinh = {bk}' + c[j_ + 14:]
N_.append('[node name="Ranh" type="StaticBody3D" parent="."]')
for i, (w, d, x_, z_, q) in enumerate(RANH): SR_.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, 40, {d:.2f})'); N_.append(f'[node name="Ranh{i}" type="CollisionShape3D" parent="Ranh"]{NL}position = Vector3({x_:.2f}, 6, {z_:.2f}){NL}' + (f'rotation_degrees = Vector3(0, {q:.1f}, 0){NL}' if q else '') + f'shape = SubResource("ranh_{i}")')
# ---- độ cao: đồi, bậc, dốc, lòng suối ----
def cao_(ten, *ds): N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}' + NL.join(ds))
dg = lambda ds: 'da_giac = PackedVector2Array(' + ', '.join(f'{x:.2f}, {z:.2f}' for x, z in ds) + ')'
def bo_suoi(S, nua, e):                                                                       # bờ suối bên e (-1 tây, 1 đông), từ bắc xuống
    A = np.array(S, float)[::2]; t = np.gradient(A, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True); s = np.stack([t[:, 1], -t[:, 0]], -1); s = np.where(s[:, :1] * e < 0, -s, s); return [(float(x), float(z)) for x, z in A + s * nua]
NT = [p for p in SUOI_T if p[1] > -50]; tw, td = bo_suoi(NT, HWT - .2, -1), bo_suoi(NT, HWT - .2, 1)
cao_('DoiTay', f'cao = {HC:g}', dg([(-60, -50)] + tw + [(-14.2, -9.3)] + [p for p in MEP_T if p[0] < -14.5][::-1] + [(-60, -14.4)])); cao_('LongSuoiTren', f'cao = {HC - .3:g}', dg(tw + [(-14.2, -9.2), (-11.8, -9.2)] + td[::-1]))
cao_('DoiDong', f'cao = {HC:g}', dg([(60, -50), (60, -13)] + MEP_D[2::-1] + [(37.2, DOC_[2]), (31, DOC_[2])] + MEP_G[::-1] + [(4.2, BZ0 - BSB), (-4.2, BZ0 - BSB), (-4.2, -9), (-11.8, -9.2)] + td[::-1]))
cao_('BacDa', f'cao = {HC:g}', f'bac = Array[Rect2]([Rect2(-3.7, {BZ0 - BSB:g}, 7.4, {BSB + .02:g})])', 'phia_thap = PackedStringArray("nam")'); cao_('DocDong', f'cao = {HC:g}', f'bac = Array[Rect2]([Rect2(31, {DOC_[2]:g}, 6.2, {DOC_[3] - DOC_[2] + .02:g})])', 'phia_thap = PackedStringArray("nam")')
ND = [p for p in SUOI_D if 2 < p[1] < 34]; cao_('LongSuoiDuoi', 'cao = -0.32', dg(bo_suoi(ND, HWD - .2, -1) + bo_suoi(ND, HWD - .2, 1)[::-1])); cao_('LongHo', 'cao = -0.34', dg([(x + (.35 if x < -13 else -.35), z + (.3 if z < -1.5 else -.3)) for x, z in HO[::2]]))
for i, (x, z) in enumerate(DAS + DAB): cao_(f'DaBuoc{i}', 'cao = 0.06', f'mat = Rect2({x - .72:.2f}, {z - .56:.2f}, 1.44, 1.12)')
# ---- nước, thác ----
V2_ = lambda a, b: f'Vector2({a:g}, {b:g})'
def vl(i, sh, **k): SR_.append(f'[sub_resource type="ShaderMaterial" id="{i}"]{NL}shader = ExtResource("sh_{sh}")' + ''.join(f'{NL}shader_parameter/{q} = {v}' for q, v in k.items()))
def luoi_(ten, k, m): N_.append(f'[node name="{ten}" type="MeshInstance3D" parent="."]{NL}cast_shadow = 0{NL}material_override = SubResource("{m}"){NL}mesh = ExtResource("l_{k}")')
vl('m_suoi', 'suoi', anh='ExtResource("t_day")', do_sau='ExtResource("t_sau")', goc=V2_(X0, Z0), rong=V2_(W0, D0), nuoc='Color(0.34, 0.60, 0.56, 1)', sau_tham='Color(0.12, 0.36, 0.38, 1)', toc=.8); vl('m_thac', 'thac'); luoi_('SuoiTren', 'suoi_tren', 'm_suoi'); luoi_('SuoiDuoi', 'suoi_duoi', 'm_suoi'); luoi_('Thac', 'thac', 'm_thac'); luoi_('NuocOng', 'thac_ong', 'm_thac')
for t_, pos, k in (('BuiThac', (-13, .1, -6.5), dict(amount=14, ngang=1.6, cao_len=1.5, to=1.5, dam=.26, giot=16)), ('BuiOng', (ONG[0] + 1.3, 0, ONG[1] + .3), dict(amount=4, ngang=.2, cao_len=.4, to=.4, dam=.2, giot=4))): N_.append(f'[node name="{t_}" type="CPUParticles3D" parent="."]{NL}position = Vector3({pos[0]:.2f}, {pos[1]:.2f}, {pos[2]:.2f}){NL}script = ExtResource("s_bui")' + ''.join(f'{NL}{q} = {v}' for q, v in k.items()))
# ---- đất ngoài rìa, nắng xiên, lá ----
SR_.append(f'[sub_resource type="StandardMaterial3D" id="m_co"]{NL}albedo_texture = ExtResource("t_co"){NL}albedo_color = Color(0.42, 0.44, 0.40, 1){NL}texture_filter = 0{NL}roughness = 1.0{NL}uv1_scale = Vector3(16, 13, 1)'); SR_.append(f'[sub_resource type="PlaneMesh" id="q_co"]{NL}material = SubResource("m_co"){NL}size = Vector2(256, 208)'); N_.append(f'[node name="CoNgoai" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, -0.5, 0){NL}cast_shadow = 0{NL}mesh = SubResource("q_co")')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_tia"]{NL}shader = ExtResource("sh_tia"){NL}shader_parameter/mau = Color(1, 0.95, 0.66, 1){NL}shader_parameter/manh = 0.24'); SR_.append(f'[sub_resource type="QuadMesh" id="q_tia"]{NL}material = SubResource("m_tia"){NL}size = Vector2(3.8, 22)')
for i, (x_, z_, q_, k_) in enumerate(((-32, -20, 31, 1.2), (-22, -14, 30, .9), (-33, 8, 30, 1.), (-20, 6, 29, .8), (-2, -14, 30, 1.), (6, 8, 30, .8), (14, -18, 31, 1.3), (23, -15, 29, .9), (22, 14, 30, 1.), (36, 9, 30, .9), (-8, 21, 29, 1.))): N_.append(f'[node name="TiaNang{i}" type="MeshInstance3D" parent="."]{NL}position = Vector3({x_ - 3.4}, {7 + cao(x_, z_):g}, {z_}){NL}rotation_degrees = Vector3(0, 0, {q_}){NL}scale = Vector3({k_}, 1, 1){NL}cast_shadow = 0{NL}mesh = SubResource("q_tia")')
N_.append(f'[node name="LoiDan" type="Node" parent="."]{NL}script = ExtResource("s_dan"){NL}chu = "Rừng Trúc Xanh. Bãi bắn của cung thủ Mộc Linh giờ bị bầy Hầu Yêu chiếm giữ."')
TH = [(x, HC if z < zs(x) else 0, z, k) for k, ds in MA.items() for x, z in ds]; sua('script = ExtResource("cd")\n', 'script = ExtResource("cd")\ntha_rieng = PackedVector3Array(' + ', '.join(f'{x:g}, {y:g}, {z:g}' for x, y, z, _ in TH) + ')\ntha_loai = PackedStringArray(' + ', '.join(f'"{t}"' for *_, t in TH) + ')\nhoi_sinh = 14.0\n')
# ---- cổng ----
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, x_, z_, w, d, kh in (('Dong', 44.6, 3., 1.4, 7.4, f'toi = "res://canh/moc/cho_thao_duoc/cho_thao_duoc.tscn"{NL}cong_den = "Bac"{NL}vao = Vector3(-4.4, 0, 0){NL}huong_vao = "trai"'), ('Tay', -44.6, 5., 1.4, 7.4, f'toi = "res://canh/moc/thien_nien_lam/thien_nien_lam.tscn"{NL}cong_den = "Bac"{NL}vao = Vector3(4.4, 0, 0){NL}huong_vao = "phai"'), ('Bac', -4., -38.4, 7.4, 1.4, f'khoa = "Đường lên Trúc Hương trấn chưa mở."{NL}vao = Vector3(0, 0, 4.2){NL}huong_vao = "xuong"')):
    SR_.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 40, {d})'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_:g}, 0, {z_:g}){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{kh}'); N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 0.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR_) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.20, 0.27, 0.13, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.74, 0.82, 0.60, 1)'), ('light_color = Color(1, 0.92, 0.78, 1)', 'light_color = Color(1, 0.94, 0.76, 1)'),
               ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 62.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 80.0'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.03'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\nanh_hoa = ExtResource("t_la")\ncay_roi = PackedStringArray("tre_", "rung_")\n\n[node name="ChienDau"')): sua(a_, b_)
for k in ('duong_xi_nho', 'bui_truc_nho', 'da_buoc'): c = c.replace(f'mesh = ExtResource("m_{k}")' + NL, f'mesh = ExtResource("m_{k}")' + NL + 'cast_shadow = 0' + NL)
open(TEP, 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat; atlas', at.cur, 'ranh', len(RANH), 'tam giac', sum(len(MH[p[0]].v) // 3 for p in P))
from collections import Counter
print(sorted(((v * len(MH[k].v) // 3000, k, v) for k, v in Counter(p[0] for p in P).items()), reverse=True)[:12])
