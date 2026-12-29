# Phần cuối của tools/hoa_bien_lua.py: đặt vật, viền chặn, lửa, quái, cổng.
P = []; RANH, RANH_N = [], []                                                                 # RANH_N: mép khe lửa, lan can cầu: chặn chân chứ không chặn tia nóng
def add(k, x, z, y=None, q=0.): P.append((k, x, cao_d(x, z) if y is None else y, z, q))
def doan(R, a, b, day=.6, them=.3): a, b = np.array(a, float), np.array(b, float); c_ = (a + b) / 2; d_ = b - a; R.append((float(np.hypot(*d_)) + them, day, float(c_[0]), float(c_[1]), -math.degrees(math.atan2(d_[1], d_[0]))))
for k in ('vach_khe', 'vach_tang', 'vach_bac', 'vach_tay', 'vach_dong', 'vach_nam', 'cau_bac', 'vom_da', 'phien_da', 'bac_da', 'cong_tay', 'mieu', 'mai_mieu', 'cua_dong', 'nho_cua'): add(k, 0, 0, 0)
add('quay', qx, qz, YC_); add('mai_quay', qx, qz, YC_); add('ghe_dai', *GHE)
for x, z, i in VO_: add(f'vo_{i}', x, z)
for x, z in CHAU: add('chau', x, z)
for x, z in CO_: add('cot_phuong', x, z)
g = np.random.default_rng(77); cam = [(x, z, a + .3) for x, z, a in TANG_DA] + [(x, z, 1.6) for x, z in CHAU] + [(x, z, 1.) for x, z in CO_] + [(x, z, 1.) for x, z, _ in VO_] + [(qx + d, qz, 2.2) for d in (-2.4, 0, 2.4)] + [(GHE[0], GHE[1], 2.6)]
dl_ = lambda x, z: min(float(gan_d(np.array([x]), np.array([z]), ds)[0]) for ds in LOI); lua_ = lambda x, z: min(float(gan_d(np.array([x]), np.array([z]), q)[0]) for v in LUA for q in v)
def trong_(x, z, r=.3): return tr1(DI, x, z) > r and tr1(SK, x, z) > r + .5 and all(math.hypot(x - a, z - b) > R_ + r for a, b, R_ in cam) and lua_(x, z) > r + .8 and not (MIEU[0] - .6 < x < MIEU[2] + .6 and z < MIEU[3] + 1.9) and not any(tr1(co, x, z) > -.8 for co in (SCAU,))
SCAU = co_dau(cau_m | bac_m | doc_m)
for j, (x, z, a) in enumerate(TANG_DA): add('da_vua' if a < 1.25 else ('da_to', 'da_to_b')[j % 2], x, z)
CAY_ = []                                                                                      # hồ dương mọc cụm hai ba cây cao thấp
for j, (x, z) in enumerate(DUONG_): CAY_.append((x, z)); add(f'duong_{j % 2}', x, z)
for j, (x, z) in enumerate(DUONG_):
    for dx, dz, i in ((1.5, -.7, 2), (-1.3, .5, 1)) if j % 3 != 1 else ((-1.4, -.6, 2),):
        X, Z = x + dx, z + dz; tr1(DI, X, Z) > .3 and tr1(SK, X, Z) > .8 and dl_(X, Z) > 1.8 and lua_(X, Z) > 1.4 and tr1(SCAU, X, Z) < -.8 and (CAY_.append((X, Z)), add(f'duong_{i}', X, Z))
cam += [(x, z, .7) for x, z in CAY_]; BUI__ = [(x, z) for x, z in BUI_]
for _ in range(4000):                                                                          # bụi lá đỏ, cỏ khô: ven vách, ven khe, tránh lối đi
    if len(BUI__) > 40: break
    x, z = g.uniform(-45, 44), g.uniform(-32, 33.6)
    if trong_(x, z, .7) and tr1(SD_S, x, z) < 3.4 and dl_(x, z) > 2.2 and all(math.dist((x, z), q) > 4.6 for q in BUI__): BUI__.append((x, z))
for j, (x, z) in enumerate(BUI__): add(f'bui_{j % 4 + 1}', x, z); cam.append((x, z, .9))
n_ = 0
for _ in range(9000):
    if n_ > 115: break
    cx_, cz_ = g.uniform(-45, 44), g.uniform(-32, 34)
    if not trong_(cx_, cz_, .3) or dl_(cx_, cz_) < 1.3: continue
    for _ in range(int(g.integers(1, 4))):
        x, z = cx_ + g.normal(0, .7), cz_ + g.normal(0, .5)
        if trong_(x, z, .15) and dl_(x, z) > 1.1: n_ += 1; add('co_kho' if g.random() < .4 else 'co_kho_n', x, z, None, g.uniform(-15, 15))
for _ in range(900):
    x, z = g.uniform(-45, 44), g.uniform(-32, 34)
    if trong_(x, z, .6) and dl_(x, z) > 1.8 and tr1(SD_S, x, z) < 2.4: add(('da_nho', 'da_nho_b')[int(g.integers(2))], x, z, None, g.uniform(0, 360)); cam.append((x, z, 1.3))
dung = {p[0] for p in P}
for k in list(MH): MH[k].save(OUT + f'{k}.obj') if k in dung else MH.pop(k)
at.im.save(OUT + 'bang_mau.png'); mesh = {k: RES + f'{k}.obj' for k in MH}
HV_ = dict(chau=[(1.6, 1.5, 0, 0)], cot_phuong=[(1.0, 1.0, 0, 0)], da_to=[(2.7, 2.1, .1, 0)], da_to_b=[(2.7, 2.1, .1, 0)], da_vua=[(2.2, 1.7, .2, 0)], duong_0=[(.8, .7, 0, 0)], duong_1=[(.8, .7, 0, 0)], duong_2=[(.7, .6, 0, 0)], vo_0=[(1.6, 1.1, 0, .1)], vo_1=[(1.5, 1.1, 0, .1)], vo_2=[(1.5, 1.1, 0, .1)], ghe_dai=[(4.4, 1.0, 0, 0)], quay=[(7.2, 3.2, 0, -.1)])
SP = (-38., -12.); cay_ = [k for k in MH if k.startswith(('duong_', 'bui_', 'co_kho', 'nho_cua'))]; mai_ = ['mai_mieu', 'mai_quay']; vach_ = ['vach_bac', 'vach_tay', 'vach_dong', 'vach_nam', 'cua_dong']; nha_ = ['cong_tay', 'mieu']
MAT = {'mat_bl': (RES + 'bang_mau.png', [k for k in MH if k not in cay_ + mai_ + vach_ + nha_]), 'mat_cay': (RES + 'bang_mau.png', cay_), 'mat_cg': (RES + 'bang_mau.png', nha_), 'mat_vach': (RES + 'bang_mau.png', vach_), 'mat_mai': (RES + 'bang_mau.png', mai_)}
TEP = OUT + 'bien_lua.tscn'; n = viet_canh(G, 'BienLua', RES + 'nen.png', W0, D0, spawn=SP, gioi_min=(-45.6, -33.4), gioi_max=(44.4, 34.4), quai=True, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=MAT, hop_va_cham=HV_, den=(), out=TEP)
# ======================== viền chặn ========================
bx_, bz_ = bx, bz; muon('thuy_ngap_man_dat.py', 'def bao_quanh(A, b=2)', 'for q in bao_quanh(DI):')
for q in bao_quanh(DI):
    I = gon(q[:len(q) // 2 + 1]); I = I[:-1] + [len(q) // 2 + v for v in gon(q[len(q) // 2:])]
    for i, j in zip(I, I[1:]):
        a, b = q[i], q[j]; c_ = (a + b) / 2; L = np.hypot(*(b - a))
        if L < .02: continue
        nn = np.array((b[1] - a[1], a[0] - b[0])) / L; nn = nn if tr1(DI, *(c_ + nn * .25)) < tr1(DI, *(c_ - nn * .25)) else -nn; doan(RANH_N if tr1(SK, *c_) < .7 else RANH, a + nn * .3, b + nn * .3)
def R2(x0, x1, z0, z1, q=0.): RANH.append((x1 - x0, z1 - z0, (x0 + x1) / 2, (z0 + z1) / 2, q))
for a in ((MIEU[0] - .1, BAC_M[0] + .25, MIEU[3] - .45, MIEU[3] + .1), (BAC_M[2] - .25, MIEU[2] + .1, MIEU[3] - .45, MIEU[3] + .1), (MIEU[0] - .2, MIEU[0] + .15, MIEU[1], MIEU[3]), (MIEU[2] - .15, MIEU[2] + .2, MIEU[1], MIEU[3]), (BAC_M[0] - .1, BAC_M[0] + .3, MIEU[3], BAC_M[3]), (BAC_M[2] - .3, BAC_M[2] + .1, MIEU[3], BAC_M[3]), (hx0 - .3, hx1 + .3, MIEU[1], hz0 + .5)): R2(*a)
for x, z in TRU: R2(x - 1.05, x + 1.05, z - 1.05, z + 1.05)
for z in (BAC[1], BAC[3]): R2(-19.3, BAC[2] + .1, z - .3, z + .3)                                # má bậc thang, bên dốc nam
for x in (DOC_[0] - .3, DOC_[2] + .3): R2(x - .35, x + .35, 5., 8.8)
R2(cx - 3.2, cx - 1.9, zf - 1.6, zf + .3); R2(cx + 1.9, cx + 3.2, zf - 1.6, zf + .3); print('ranh', len(RANH), 'mep khe', len(RANH_N))
# ======================== cảnh ========================
c = open(TEP, encoding='utf8').read(); ER, SR_, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
for s_, i_ in (('cong_canh', 's_cong'), ('do_hoa_nhe', 's_nhe'), ('loi_dan', 's_dan'), ('mat_cao_anh', 's_cao'), ('lua_chay', 's_lua'), ('lua_tho', 's_tho'), ('lua_khe', 's_khe'), ('gio_bien', 's_gio'), ('tan_lua', 's_tan')): ext('Script', f'res://canh/{s_}.gd', i_)
ext('Shader', 'res://canh/khong_khi/nen.gdshader', 'sh_dat'); ext('Shader', 'res://canh/khong_khi/day_lua.gdshader', 'sh_day'); ext('Shader', 'res://canh/khong_khi/vet_gio.gdshader', 'sh_vet'); la_ho_duong(OUT + 'la_ho_duong.png'); ext('Texture2D', RES + 'la_ho_duong.png', 't_la'); ext('Texture2D', RES + 'nen_phu.png', 't_nen'); ext('Texture2D', RES + 'cao_thap.png', 't_cao'); ext('ArrayMesh', RES + 'mat_dat.obj', 'mb_dat')
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
sua('[node name="MatDat" type="MeshInstance3D" parent="."]', '[node name="MatDat" type="MeshInstance3D" parent="."]\nvisible = false')
for k, bk in (('mat_cg', 2.6), ('mat_cay', 3.0), ('mat_vach', 3.4), ('mat_mai', 4.4)): i_ = c.index(f'id="{k}"'); j_ = c.index('ban_kinh = 1.9', i_); c = c[:j_] + f'ban_kinh = {bk}' + c[j_ + 14:]
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_dat3"]{NL}shader = ExtResource("sh_dat"){NL}shader_parameter/anh = ExtResource("t_nen")'); N_.append(f'[node name="BaTang" type="MeshInstance3D" parent="."]{NL}cast_shadow = 0{NL}material_override = SubResource("m_dat3"){NL}mesh = ExtResource("mb_dat")')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_day"]{NL}shader = ExtResource("sh_day")'); SR_.append(f'[sub_resource type="PlaneMesh" id="q_day"]{NL}material = SubResource("m_day"){NL}size = Vector2(44, 116)'); N_.append(f'[node name="DayKhe" type="MeshInstance3D" parent="."]{NL}position = Vector3(2, {YKHE}, 0){NL}cast_shadow = 0{NL}mesh = SubResource("q_day")')
N_.append(f'[node name="CaoThap" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}anh = ExtResource("t_cao"){NL}goc = Vector2({BX0:g}, {BZ0:g}){NL}rong = Vector2({BW:g}, {BD:g}){NL}he = {HE:g}')
for ten, R, nhom in (('Ranh', RANH, ''), ('RanhKhe', RANH_N, ' groups=["ranh_nuoc"]')):
    N_.append(f'[node name="{ten}" type="StaticBody3D" parent="."{nhom}]')
    for i, (w, d, x_, z_, q) in enumerate(R): SR_.append(f'[sub_resource type="BoxShape3D" id="{ten}_{i}"]{NL}size = Vector3({w:.2f}, 40, {d:.2f})'); N_.append(f'[node name="{ten}{i}" type="CollisionShape3D" parent="{ten}"]{NL}position = Vector3({x_:.2f}, 6, {z_:.2f}){NL}' + (f'rotation_degrees = Vector3(0, {q:.1f}, 0){NL}' if q else '') + f'shape = SubResource("{ten}_{i}")')
# ---- lửa ----
V3 = lambda ds: 'PackedVector3Array(' + ', '.join(f'{v:g}' for d in ds for v in d) + ')'
for i, (v, le) in enumerate(zip(LUA, (0., 2.2, 4.1, 1.2, 3.4, 5.2))): N_.append(f'[node name="LuaTho{i}" type="Node3D" parent="."]{NL}script = ExtResource("s_tho"){NL}doan = Array[PackedVector3Array]([' + ', '.join(V3([(round(x, 2), cao_d(x, z), round(z, 2)) for x, z in q]) for q in v) + f']){NL}lech = {le}')
NG_ = []; g = np.random.default_rng(12); du = 0.                                               # lửa trong khe: hai hàng so le, dưới cầu thì thấp
for a, b in zip(KHE_D, KHE_D[1:]):
    L = math.dist(a, b); t = du
    while t < L:
        x, z = a[0] + (b[0] - a[0]) * t / L, a[1] + (b[1] - a[1]) * t / L; e = -1 if len(NG_) % 2 else 1; u = ((b[0] - a[0]) / L, (b[1] - a[1]) / L); q = g.uniform(.2, 1.3) * e; X, Z = x - u[1] * q, z + u[0] * q
        s = g.uniform(.72, 1.02) * (.62 if any(tr1(SCAU, X, Z - d) > -1.2 for d in (0, 2, 4)) else 1); NG_.append((round(X, 2), YKHE + .02, round(Z, 2), round(s, 2))); t += .92
    du = t - L
NG_.sort(key=lambda q: q[2]); N_.append(f'[node name="LuaKhe" type="MultiMeshInstance3D" parent="."]{NL}script = ExtResource("s_khe"){NL}cho = PackedVector4Array(' + ', '.join(f'{v:g}' for q in NG_ for v in q) + ')')
def den(ten, x, y, z, e, r, mau='1, 0.56, 0.24'): N_.append(f'[node name="{ten}" type="OmniLight3D" parent="."]{NL}position = Vector3({x:.2f}, {y:.2f}, {z:.2f}){NL}light_color = Color({mau}, 1){NL}light_energy = {e}{NL}omni_range = {r}{NL}omni_attenuation = 0.8')
for i, z in enumerate((-32, -23, -13, -3, 7, 16, 25, 35)): den(f'DenKhe{i}', float(np.interp(z, [p[1] for p in KHE_D], [p[0] for p in KHE_D])), .2, z, 2.4, 9.)
for i, (x, z) in enumerate(CHAU): N_.append(f'[node name="Lua{i}" type="Node3D" parent="."]{NL}position = Vector3({x}, {cao_d(x, z) + 2.28:g}, {z}){NL}script = ExtResource("s_lua"){NL}co = 1.35{NL}nang_den = 0.9{NL}tam_den = 5.0')
N_.append(f'[node name="LuaThieng" type="Node3D" parent="."]{NL}position = Vector3({mxc:g}, {YLM:g}, -30.95){NL}script = ExtResource("s_lua"){NL}co = 1.6{NL}nang_den = 1.8{NL}tam_den = 7.0')
for i, (x, z) in enumerate(((9, -22), (16.4, 2), (1, 21))): N_.append(f'[node name="TanLua{i}" type="Node3D" parent="."]{NL}position = Vector3({x}, 0, {z}){NL}script = ExtResource("s_tan"){NL}hop = Vector3(5, 0.6, 9){NL}so_hat = 46{NL}nang_den = 0.0{NL}tam_den = 4.0')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_vet"]{NL}shader = ExtResource("sh_vet"){NL}shader_parameter/mau = Vector3(1.0, 0.86, 0.66)'); N_.append(f'[node name="Gio" type="Node3D" parent="."]{NL}script = ExtResource("s_gio"){NL}chat = SubResource("m_vet")')
N_.append(f'[node name="LoiDan" type="Node" parent="."]{NL}script = ExtResource("s_dan"){NL}chu = "Hẻm Xích Nham, Biển Lửa. Lửa ở đây biết thở: đừng chạy, chờ nó hạ xuống rồi hãy bước."')
TH = [(x, z, k) for k, ds in QUAI.items() for x, z in ds]; sua('script = ExtResource("cd")\n', 'script = ExtResource("cd")\ntha_rieng = PackedVector3Array(' + ', '.join(f'{x:g}, 0, {z:g}' for x, z, _ in TH) + ')\ntha_loai = PackedStringArray(' + ', '.join(f'"{t}"' for *_, t in TH) + ')\nhoi_sinh = 14.0\nvung_kieng = Array[Vector4]([Vector4(-34, -13, 13.2, 17.4), Vector4(-30.5, -3.6, 12, 9.4)])\n')
# ---- cổng ----
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, x_, z_, w, d, kh in (('Tay', -45.2, -12., 1.2, 8., f'toi = "res://canh/hoa/phuong_hoang_son/phuong_hoang_son.tscn"{NL}cong_den = "BienLua"{NL}vao = Vector3(6.4, 0, 0){NL}huong_vao = "phai"'), ('HoaDiemDong', cx, 17.1, 3.8, 1.6, f'khoa = "Cửa Hỏa Diệm Động. Hơi nóng hắt ra rát mặt, chưa vào được."{NL}vao = Vector3(0, 0, 3.4){NL}huong_vao = "xuong"')):
    SR_.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 40, {d})'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_:g}, 0, {z_:g}){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{kh}'); N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 0.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR_) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.40, 0.16, 0.14, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.86, 0.46, 0.34, 1)'), ('light_color = Color(1, 0.92, 0.78, 1)', 'light_color = Color(1, 0.86, 0.68, 1)'),
               ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 62.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 80.0'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.03'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\nanh_hoa = ExtResource("t_la")\ncay_roi = PackedStringArray("duong_0", "duong_1")\nco_buom = false\n\n[node name="ChienDau"')): sua(a_, b_)
for k in ('co_kho', 'co_kho_n', 'da_nho_b'): c = c.replace(f'mesh = ExtResource("m_{k}")' + NL, f'mesh = ExtResource("m_{k}")' + NL + 'cast_shadow = 0' + NL)
open(TEP, 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat; atlas', at.cur, at.im.size, 'tam giac', sum(len(MH[p[0]].v) // 3 for p in P), 'lua khe', len(NG_)); moc('het')
