# Phần cuối của tools/moc_thien_nien.py: đặt vật, va chạm, nắng, lá rơi, 34 quái, cổng.
P = []; RANH = []; NGOAI = {}
def add(k, x, z, y=0., q=0.): P.append((k, x, y, z, q))
def cua(map_, k): t = ('tr_' if map_ == 'rung_truc_xanh' else 'ch_') + k; NGOAI[t] = f'res://canh/moc/{map_}/{k}.obj'; return t      # mượn vật đã dựng của map bên cạnh
tr, ch = (lambda k: cua('rung_truc_xanh', k)), (lambda k: cua('rung_tro', k))
def R2(x0, x1, z0, z1, q=0.): RANH.append((x1 - x0, z1 - z0, (x0 + x1) / 2, (z0 + z1) / 2, q))
def ranh_doan(ds, day=.6, them=.3):
    for a, b in zip(ds, ds[1:]): a, b = np.array(a, float), np.array(b, float); c_ = (a + b) / 2; d_ = b - a; RANH.append((float(np.hypot(*d_)) + them, day, float(c_[0]), float(c_[1]), -math.degrees(math.atan2(d_[1], d_[0]))))
tron_ = lambda x, z, r: (R2(x - r, x + r, z - r * .45, z + r * .45), R2(x - r * .45, x + r * .45, z - r, z + r), R2(x - r * .8, x + r * .8, z - r * .8, z + r * .8))
GOCT = []; moi = np.random.default_rng(77); XOAY = lambda k=24: float(moi.uniform(-k, k))
for k in ('vach_a', 'vach_b', 'vach_leo', 'cay_nn', 'cay_nn_leo', 'tan_nn'): add(k, 0, 0)
for V in VC: ranh_doan([p for p in V if p[0] > -48][::2], 1.7)
tron_(CAY[0], CAY[1], 4.9); GOCT.append((CAY[0], CAY[1], 6))
for q in RE: ranh_doan(q, 1.3); GOCT += [(*p, 1.5) for p in cong_muot(q, 1.2)]
for x, z, k in CO_THU: add(f'ct_{k}', x, z); (x, z) != (-34.4, 8.0) and add(f'tan_{k}', x, z); r_ = (2.6, 2.4, 1.8, 2.2)[k]; tron_(x, z, r_ * 1.15); GOCT.append((x, z, r_ * 2.1))
for x, z, k in TRUC_: add(tr(('tre_0', 'tre_1', 'tre_3', 'tre_2')[k]), x, z, q=XOAY()); r_ = (1.2, 1.1, .8, 1.)[k]; R2(x - r_, x + r_, z - r_ * .7, z + r_ * .7); GOCT.append((x, z, r_ + .8))
for i, (x, z, a) in enumerate(NAM): k = 'nam_do_to' if a > 1.2 and x < 0 else 'nam_cam_to' if a > 1.2 else 'nam_cam_vua' if x < 0 and a == 1 else 'nam_do_vua' if a == 1 else 'nam_do_vua' if x > 0 else 'nam_cam_vua'; add(k, x, z, q=XOAY(8)); R2(x - a * .62, x + a * .62, z - a * .4, z + a * .3); GOCT.append((x, z, a + .7))
for x, z in ((-3.4, 27.4), (3.9, 27.6), (-8.4, 25.4), (8.6, 24.8), (-6.2, 23.8), (6.4, 23.6), (-34.4, -12), (30.6, -30.2), (-17.4, 13.6)): add('nam_nho', x, z, q=XOAY())
for x, z, k in GO_: add(f'go_{k}', x, z, q=XOAY(10)); R2(x - 2.2, x + 2.2, z - .8, z + .5); GOCT.append((x, z, 2.7))
for x, z, a in DAR: add('da_0' if a > 1.15 else 'da_1', x, z, q=XOAY() * .5); r_ = 1.6 if a > 1.15 else 1.25; R2(x - r_, x + r_, z - r_ * .55, z + r_ * .35); GOCT.append((x, z, r_ + .5))
for i, (x, z, k) in enumerate(GOCC): add(ch(f'goc_{k}'), x, z); add(ch(f'than_goc_{k}'), x, z); R_ = {1: 1.3, 7: 1.9, 9: 1.3, 6: 1.6, 11: 1.2}[k]; R2(x - R_ * 1.1, x + R_ * 1.1, z - R_ * .75, z + R_ * .75); GOCT.append((x, z, R_ + .8))
for x, z in CO_: add('co_san', x, z); R2(x - .3, x + .3, z - .3, z + .3); GOCT.append((x, z, 1.4))
add('bep_tan', *BEP); [add('da_be', BEP[0] + 1.05 * math.cos(a), BEP[1] + .8 * math.sin(a), q=XOAY(90)) for a in np.linspace(0, 2 * math.pi, 8)[:-1]]; R2(BEP[0] - .9, BEP[0] + .9, BEP[1] - .6, BEP[1] + .6); GOCT.append((*BEP, 2.4)); R2(-33.6, -28.4, -27.3, -24.7)
for a in np.linspace(0, 2 * math.pi, 13)[:-1]:                                                # đá nhỏ quanh hồ, chừa bờ đông nam cho hươu xuống nước
    if not -.9 < math.remainder(a, 2 * math.pi) < 1.6: add('da_be', -30 + 6.5 * math.cos(a), -25.4 + 4.2 * math.sin(a), q=XOAY(40))
# ======================== rừng rậm bao quanh ========================
g = np.random.default_rng(12); DB = [([tuple(p) for p in cong_muot(ds, 1.)] if 2 < len(ds) < 20 else ds, w) for ds, w in DUONG]
duong_ = lambda x, z: min(gan(x, z, ds) - w / 2 for ds, w in DB); vach_ = lambda x, z: max(dgd(x, z, V + [(-70, V[-1][1])]) for V in (VA_, VB_))
RUNG = []; CAYR = ('cay_rung_to', 'cay_xanh_to', 'cay_tang_to', 'cay_xoe', 'cay_rung', 'cay_xanh'); VAR = ('kho_to', 'kho_to2', 'kho_1', 'kho_2')
def rung(x, z, ds, cach=2.6, le=2.0, y=0.):
    if any(math.hypot(x - a, (z - b) * 1.15) < cach for a, b in RUNG) or duong_(x, z) < le or any(math.hypot(x - a, z - b) < r * .8 for a, b, r in GOCT): return
    if y == 0 and vach_(x, z) > -1.6: return
    RUNG.append((x, z)); add(ds[int(g.integers(len(ds)))], x, z, y, float(g.uniform(-30, 30)))
TRE = tuple(tr(f'rung_{i}') for i in range(3)); KHO_ = tuple(ch(k) for k in VAR)
for h, z0 in enumerate((-38.6, -41.8, -45.6)):                                                 # bắc: rừng già, gần cổng thì lẫn trúc
    for x in np.arange(-56, 57, 3.3): x1 = x + (1.6 if h % 2 else 0) + g.uniform(-.8, .8); rung(x1, z0 + g.uniform(-.7, .7), TRE if -3 < x1 < 24 else CAYR)
for s_ in (-1, 1):
    for h, x0 in enumerate((44.8, 48.6, 52.8)):
        for z in np.arange(-36, 29, 3.3):
            x1 = s_ * (x0 + g.uniform(-.7, .7)); z1 = z + (1.6 if h % 2 else 0) + g.uniform(-.6, .6); chay_ = s_ > 0 and -15 < z1 < 14
            rung(x1, z1, ('bui_la', 'bui_la_nho', 'duong_xi') if s_ > 0 and -1 < z1 < 22 else KHO_ if chay_ else CAYR, 2.6, 2.4)
for V in (VA_, VB_):                                                                          # trên lưng vách
    z0, z1 = sorted((V[0][1], V[-1][1]))
    for x in np.arange(-56, -41, 3.0):
        for z in np.arange(z0 + 2.4, z1 - 2.6, 3.2): rung(x + g.uniform(-.6, .6), z + g.uniform(-.6, .6), ('bui_la', 'bui_la_nho', 'duong_xi') if x > -47 or z < z0 + 6 else CAYR, 2.6, .4, HC)
for x in np.arange(-44, 45, 1.9):                                                              # nam: bụi thấp để không che người
    for z in (31.0, 33.2, 35.8, 39.0):
        x1, z1 = x + g.uniform(-.8, .8), z + g.uniform(-.6, .6)
        if duong_(x1, z1) > .9: add(('bui_la_nho', 'duong_xi', 'bui_la_nho', 'bui_hoa', 'duong_xi_nho', 'bui_hoa')[int(g.integers(6))] if z < 32 or (z < 34 and abs(x1) < 11) else 'bui_la', x1, z1)
for ds in ([(-46, -37), (6.6, -37.4)], [(13.4, -37.4), (46, -37)], [(43.9, -38), (43.9, -6)], [(43.9, 0), (43.9, 31)], [(-43.9, -38), (-43.9, -19.6)], [(-43.9, 12.6), (-43.9, 31)], [(-46, 30.4), (-3.2, 30.4)], [(3.2, 30.4), (46, 30.4)]): ranh_doan(ds, 1.0)
# ======================== bụi, dương xỉ, hoa ========================
QM = [(x, z, 1.7) for ds in MA.values() for x, z in ds]; n_ = 0; thu = 0; RAI = []
trong = lambda x, z: abs(x) < 43 and -36.6 < z < 29.4 and duong_(x, z) > .7 and dgd(x, z, HO) < -.7 and vach_(x, z) < -1.5 and dgd(x, z, CHAY_) < -.4
def dat(k, x, z, cach=1.1):
    global n_
    if not trong(x, z) or any(math.hypot(x - a, z - b) < r * .72 for a, b, r in GOCT) or any(math.hypot(x - a, z - b) < r for a, b, r in QM) or any(math.hypot(x - a, z - b) < cach for a, b in RAI): return False
    if ((x - CX_) / 14.6) ** 2 + ((z - CZ_) / 10.4) ** 2 < 1 and (z > -4 or g.random() < .6) and g.random() < .8: return False      # trong vòng đường: để hở rễ cây ngàn năm
    RAI.append((x, z)); add(k, x, z, q=float(g.uniform(-20, 20))); n_ += 1; return True
NHO = ('duong_xi_nho', 'bui_la_nho', 'duong_xi_nho', 'bui_la_nho', 'duong_xi', 'bui_hoa')
for x, z, r_ in GOCT:
    for _ in range(3 if r_ > 2.6 else 1): a = g.uniform(0, 6.28); dat(NHO[int(g.integers(6))], x + math.cos(a) * r_ * 1.04, z + math.sin(a) * r_ * .98, 1.2)
for V in VC:                                                                                  # chân vách
    for x, z in V[::4]: dat(NHO[int(g.integers(5))], x + 1.9 + g.uniform(0, .4), z + g.uniform(-.3, .3), 1.4); dat(NHO[int(g.integers(5))], x, z + 1.9, 1.4)
for x in np.arange(-42.5, 43, 2.3):                                                           # viền trong rừng
    for z in (-36.2, 29.0):
        if z < 0 or abs(x) > 11: dat(('duong_xi', 'bui_la', 'bui_la_nho')[int(g.integers(3))], x + g.uniform(-.5, .5), z + g.uniform(-.3, .3), 1.6)
for z in np.arange(-34, 28, 2.4):
    for x in (-42.4, 42.4): dat(('duong_xi', 'bui_la', 'bui_la_nho')[int(g.integers(3))], x + g.uniform(-.4, .4), z + g.uniform(-.5, .5), 1.6)
bai_ = lambda x, z: max(dgd(x, z, b) for b in BAI)
while thu < 1600 and n_ < 250:
    thu += 1; x, z = g.uniform(-42, 42), g.uniform(-36, 29)
    if bai_(x, z) < -.5 and math.sin(x * .37 + 1) * math.cos(z * .33 + x * .1) > -.1: dat(NHO[int(g.integers(5))], x, z, 1.7)
print('rung', len(RUNG), 'bui', n_); moc('dat'); RIENG = ('mat_san', 'ho'); dung = {p[0] for p in P} | set(RIENG)
for k in list(MH): MH[k].save(OUT + f'{k}.obj') if k in dung else MH.pop(k)
at.im.save(OUT + 'bang_mau.png'); mesh = {k: RES + f'{k}.obj' for k in MH if k not in RIENG}; SP = (10., -34.); BT, BC = 'res://canh/moc/rung_truc_xanh/bang_mau.png', 'res://canh/moc/rung_tro/bang_mau.png'
tan_ = [k for k in mesh if k.startswith('tan_') and k != 'tan_nn']; to_ = [k for k in mesh if k.startswith('ct_')]; cay_ = [k for k in mesh if k.startswith(('bui_', 'duong_xi', 'cay_')) and not k.startswith('cay_nn')]; vach__ = [k for k in mesh if k.startswith('vach_')]; nn_ = ['cay_nn', 'cay_nn_leo']
MAT = {'mat_rt': (RES + 'bang_mau.png', [k for k in mesh if k not in tan_ + to_ + cay_ + vach__ + nn_ + ['tan_nn']]), 'mat_cay': (RES + 'bang_mau.png', cay_), 'mat_to': (RES + 'bang_mau.png', to_), 'mat_tan': (RES + 'bang_mau.png', tan_), 'mat_vach': (RES + 'bang_mau.png', vach__), 'mat_nn': (RES + 'bang_mau.png', nn_), 'mat_tnn': (RES + 'bang_mau.png', ['tan_nn']),
       'mat_truc': (BT, [k for k in NGOAI if k.startswith('tr_')]), 'mat_chay': (BC, [k for k in NGOAI if k.startswith('ch_') and 'than_' not in k]), 'mat_than': (BC, [k for k in NGOAI if 'than_' in k])}; mesh.update(NGOAI)
TEP = OUT + 'thien_nien_lam.tscn'; n = viet_canh(G, 'ThienNienLam', RES + 'nen.png', W0, D0, spawn=SP, gioi_min=(-45, -38.8), gioi_max=(45, 30.6), quai=True, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=MAT, hop_va_cham={}, den=(), out=TEP)
# ======================== cảnh ========================
c = open(TEP, encoding='utf8').read(); ER, SR_, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
for s_, i_ in (('cong_canh', 's_cong'), ('do_hoa_nhe', 's_nhe'), ('loi_dan', 's_dan'), ('mat_cao', 's_cao'), ('la_cuon', 's_la'), ('bui_nuoc', 's_bui')): ext('Script', f'res://canh/{s_}.gd', i_)
for k, i_ in (('tia_nang', 'sh_tia'), ('suoi', 'sh_suoi'), ('than_hong', 'sh_than')): ext('Shader', f'res://canh/khong_khi/{k}.gdshader', i_)
ext('Shader', 'res://canh/tan_cay.gdshader', 'sh_tan')
for k, i_ in (('co_ngoai', 't_co'), ('la_rung', 't_la'), ('do_sau', 't_sau'), ('day_nuoc', 't_day')): ext('Texture2D', RES + k + '.png', i_)
for k in RIENG: ext('ArrayMesh', RES + k + '.obj', 'l_' + k)
sua('res://canh/khong_khi/nen.gdshader', 'res://canh/khong_khi/nen_ke.gdshader'); sua('mesh = SubResource("mesh_nen")' + NL, 'mesh = ExtResource("l_mat_san")' + NL + 'material_override = SubResource("mat_nen")' + NL)
for k in ('mat_tan', 'mat_tnn', 'mat_truc'): sua(f'id="{k}"]\nshader = ExtResource("sh_vat")', f'id="{k}"]\nshader = ExtResource("sh_tan")')
sua('id="mat_than"]\nshader = ExtResource("sh_vat")', 'id="mat_than"]\nshader = ExtResource("sh_than")')
for k, bk in (('mat_cay', 2.4), ('mat_to', 3.2), ('mat_tan', 4.2), ('mat_vach', 2.0), ('mat_nn', 3.4), ('mat_tnn', 6.0), ('mat_truc', 3.6), ('mat_chay', 2.6), ('mat_than', 2.6)): i_ = c.index(f'id="{k}"'); j_ = c.index('ban_kinh = 1.9', i_); c = c[:j_] + f'ban_kinh = {bk}' + c[j_ + 14:]
N_.append('[node name="Ranh" type="StaticBody3D" parent="."]')
for i, (w, d, x_, z_, q) in enumerate(RANH): SR_.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, 40, {d:.2f})'); N_.append(f'[node name="Ranh{i}" type="CollisionShape3D" parent="Ranh"]{NL}position = Vector3({x_:.2f}, 6, {z_:.2f}){NL}' + (f'rotation_degrees = Vector3(0, {q:.1f}, 0){NL}' if q else '') + f'shape = SubResource("ranh_{i}")')
# ---- lòng hồ thấp hơn mặt đất ----
N_.append(f'[node name="LongHo" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}cao = -0.34{NL}da_giac = PackedVector2Array(' + ', '.join(f'{-30 + (x + 30) * .95:.2f}, {-25.4 + (z + 25.4) * .93:.2f}' for x, z in HO) + ')')
V2_ = lambda a, b: f'Vector2({a:g}, {b:g})'
def vl(i, sh, **k): SR_.append(f'[sub_resource type="ShaderMaterial" id="{i}"]{NL}shader = ExtResource("sh_{sh}")' + ''.join(f'{NL}shader_parameter/{q} = {v}' for q, v in k.items()))
def luoi_(ten, k, m): N_.append(f'[node name="{ten}" type="MeshInstance3D" parent="."]{NL}cast_shadow = 0{NL}material_override = SubResource("{m}"){NL}mesh = ExtResource("l_{k}")')
vl('m_ho', 'suoi', anh='ExtResource("t_day")', do_sau='ExtResource("t_sau")', goc=V2_(X0, Z0), rong=V2_(W0, D0), nuoc='Color(0.30, 0.56, 0.58, 1)', sau_tham='Color(0.10, 0.32, 0.38, 1)', toc=.16); luoi_('HoHuou', 'ho', 'm_ho')
# ---- đất ngoài rìa, nắng xiên, lá ----
SR_.append(f'[sub_resource type="StandardMaterial3D" id="m_co"]{NL}albedo_texture = ExtResource("t_co"){NL}albedo_color = Color(0.42, 0.44, 0.40, 1){NL}texture_filter = 0{NL}roughness = 1.0{NL}uv1_scale = Vector3(16, 13, 1)'); SR_.append(f'[sub_resource type="PlaneMesh" id="q_co"]{NL}material = SubResource("m_co"){NL}size = Vector2(256, 208)'); N_.append(f'[node name="CoNgoai" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, -0.5, 0){NL}cast_shadow = 0{NL}mesh = SubResource("q_co")')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_tia"]{NL}shader = ExtResource("sh_tia"){NL}shader_parameter/mau = Color(1, 0.95, 0.66, 1){NL}shader_parameter/manh = 0.24'); SR_.append(f'[sub_resource type="QuadMesh" id="q_tia"]{NL}material = SubResource("m_tia"){NL}size = Vector2(3.8, 22)')
for i, (x_, z_, q_, k_) in enumerate(((22, -21, 31, 1.4), (27, -25, 30, 1.6), (32, -20, 31, 1.2), (35, -27, 30, 1.), (-27, -22, 30, 1.), (-20, -17, 29, .8), (-12, 9, 30, 1.), (10, 6, 30, .9), (-28, 14, 30, 1.1), (24, 14, 30, 1.2), (31, 18, 29, .9), (1, 20, 30, .9), (10, -28, 30, .9))): N_.append(f'[node name="TiaNang{i}" type="MeshInstance3D" parent="."]{NL}position = Vector3({x_ - 3.4}, 7, {z_}){NL}rotation_degrees = Vector3(0, 0, {q_}){NL}scale = Vector3({k_}, 1, 1){NL}cast_shadow = 0{NL}mesh = SubResource("q_tia")')
N_.append(f'[node name="LoiDan" type="Node" parent="."]{NL}script = ExtResource("s_dan"){NL}chu = "Thiên Niên Lâm. Rừng già mấy nghìn năm, nơi Truy Phong Trại thả đệ tử vào tự tìm đường về."')
TH = [(x, 0, z, k) for k, ds in MA.items() for x, z in ds]; sua('script = ExtResource("cd")\n', 'script = ExtResource("cd")\ntha_rieng = PackedVector3Array(' + ', '.join(f'{x:g}, {y:g}, {z:g}' for x, y, z, _ in TH) + ')\ntha_loai = PackedStringArray(' + ', '.join(f'"{t}"' for *_, t in TH) + ')\nhoi_sinh = 14.0\ncho_luc = Vector3(-30, 0, -25.4)\n')
# ---- cổng ----
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, x_, z_, w, d, kh in (('Bac', 10., -38.4, 7.4, 1.4, f'toi = "res://canh/moc/rung_truc_xanh/rung_truc_xanh.tscn"{NL}cong_den = "Tay"{NL}vao = Vector3(0, 0, 4.2){NL}huong_vao = "xuong"'), ('Dong', 44.6, -3., 1.4, 7.4, f'toi = "res://canh/moc/rung_tro/rung_tro.tscn"{NL}cong_den = "Bac"{NL}vao = Vector3(-4.4, 0, 0){NL}huong_vao = "trai"'),
                             ('Tay', -44.6, -3., 1.4, 6., f'toi = "res://canh/moc/vach_day_leo/vach_day_leo.tscn"{NL}cong_den = "Dong"{NL}vao = Vector3(4.4, 0, 0){NL}huong_vao = "phai"'), ('Nam', 0., 30.4, 7.4, 1.4, f'khoa = "Đường xuống Nấm Lâm chưa mở."{NL}vao = Vector3(0, 0, -4.4){NL}huong_vao = "len"')):
    SR_.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 40, {d})'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_:g}, 0, {z_:g}){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{kh}'); N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 0.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR_) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.10, 0.16, 0.09, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.64, 0.76, 0.56, 1)'), ('light_color = Color(1, 0.92, 0.78, 1)', 'light_color = Color(1, 0.94, 0.76, 1)'),
               ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 62.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 80.0'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.03'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\nanh_hoa = ExtResource("t_la")\ncay_roi = PackedStringArray("tan_", "cay_")\n\n[node name="ChienDau"')): sua(a_, b_)
for k in ('duong_xi_nho', 'bui_la_nho', 'nam_nho', 'da_be'): c = c.replace(f'mesh = ExtResource("m_{k}")' + NL, f'mesh = ExtResource("m_{k}")' + NL + 'cast_shadow = 0' + NL)
open(TEP, 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat; atlas', at.cur, 'ranh', len(RANH), 'tam giac', sum(len(MH[p[0]].v) // 3 for p in P if p[0] in MH))
from collections import Counter
print(sorted(((v * len(MH[k].v) // 3000, k, v) for k, v in Counter(p[0] for p in P if p[0] in MH).items()), reverse=True)[:12])
