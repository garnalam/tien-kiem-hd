# Phần cuối của tools/hoa_luc_chau.py: đặt vật, viền chặn, nước, cá, lạc đà, lửa, gió cát, quái, cổng.
P = []; RANH, RANH_N = [], []                                                                 # RANH_N: mép nước sâu: chặn chân chứ không chặn mũi tên
def add(k, x, z, y=None, q=0.): P.append((k, x, max(0., cao_d(x, z)) if y is None else y, z, q))
def doan(R, a, b, day=.6, them=.3): a, b = np.array(a, float), np.array(b, float); c_ = (a + b) / 2; d_ = b - a; R.append((float(np.hypot(*d_)) + them, day, float(c_[0]), float(c_[1]), -math.degrees(math.atan2(d_[1], d_[0]))))
for k in ('vach_tb', 'vach_db', 'vach_t', 'vach_d', 'ranh_da', 'tuong_nam'): add(k, 0, 0, 0)
for k in ('dinh', 'mai_dinh'): add(k, *DINH_, 0)
add('gieng', *GIENG, 0); add('mang', *MANG, 0); add('leu', *LEU, 0); add('mai_leu', *LEU, 0); add('gian_go', *GIAN, 0); add('tan_nho', *GIAN, 0)
for i, (x, z) in enumerate(UG): add(('u_gieng', 'u_gieng_b')[i % 2], x, z, 0)
add('thung_go', -36.2, -.4); add('kien_0', -33.4, -3.3); add('vo_0', -31.6, -3.4); add('vo_1', -36.9, -3.2); add('thung_go', -35.5, 14.4); add('vo_2', -33.6, 14.9); add('kien_1', -30.6, 11.2); add('vo_1', 14.6, 8.4)
for x, z in CHAU: add('chau', x, z)
for x, z in CO_: add('cot_phuong', x, z)
g = np.random.default_rng(77); cam = [(x, z, a + .3) for x, z, a in DA] + [(x, z, 1.6) for x, z in CHAU] + [(x, z, 1.) for x, z in CO_] + [(x, z, 1.9) for x, z in UG] + [(*DINH_, 5.), (*GIENG, 2.9), (*LEU, 4.9), (*GIAN, 4.9), (*MANG, 2.9), (*LD, 2.4)]
dl_ = lambda x, z: min(float(gan_d(np.array([x]), np.array([z]), ds)[0]) for ds in LOI)
def trong_(x, z, r=.3): return tr1(SDD, x, z) > r and tr1(SDH, x, z) < -.6 - r and tr1(dr_, x, z) > 1.2 + r and not (abs(x) < 3.9 and z > 29) and all(math.hypot(x - a, z - b) > R_ + r for a, b, R_ in cam)
for j, (x, z, a) in enumerate(DA): add('da_vua' if a < 1.25 else ('da_to', 'da_to_b')[j % 2], x, z, None if cao_d(x, z) > 0 else 0)
CAY_ = []                                                                                      # hồ dương mọc cụm: cây chính như bản phác, thêm một hai cây nhỏ đứng sau
for j, (x, z, v) in enumerate(DUONG_):
    CAY_.append((x, z)); add(f'duong_{j % 2}' if v else f'duong_x{j % 2}', x, z)
    for dx, dz, i in ((1.5, -.8, 2), (-1.4, .4, 1)) if j % 3 != 1 else ((-1.5, -.6, 2),):
        X, Z = x + dx, z + dz
        if tr1(SDD, X, Z) > .3 and tr1(SDH, X, Z) < -1.4 and dl_(X, Z) > 1.7 and math.hypot(X - DINH_[0], Z - DINH_[1]) > 5 and math.hypot(X - GIENG[0], Z - GIENG[1]) > 3 and all(math.hypot(X - a, Z - b) > 2 for v_ in QUAI.values() for a, b in v_): CAY_.append((X, Z)); add(f'duong_{i}' if (v and i == 2) or g.random() < .4 else f'duong_x{i}', X, Z)
cam += [(x, z, .8) for x, z in CAY_]; BUI__ = list(BUI_)
for _ in range(5000):                                                                          # thêm bụi lá đỏ ven vách, ven cồn, tránh lối đi
    if len(BUI__) > 40: break
    x, z = g.uniform(-41, 41), g.uniform(-33, 33)
    if trong_(x, z, .7) and tr1(SDD, x, z) < 3. and dl_(x, z) > 2.4 and all(math.dist((x, z), q) > 4.2 for q in BUI__) and all(math.dist((x, z), q) > 1.4 for v_ in QUAI.values() for q in v_): BUI__.append((x, z))
for j, (x, z) in enumerate(BUI__): add(f'bui_{j % 4 + 1}', x, z); cam.append((x, z, .9))
n_ = 0
for x, z, r, h in sorted(CH, key=lambda q: -q[1]):                                              # vài bụi đỏ mọc trên gờ vách thấp
    if n_ < 26 and 1.2 < h < 3.2 and r > .8 and g.random() < .34: n_ += 1; add(f'bui_{n_ % 4 + 1}', x, z, round(h - .25, 2))
LAU_ = []                                                                                       # lau vàng: bờ bắc và hai mũi hồ cao, bờ nam thấp và thưa để còn thấy nước; chừa miệng rãnh và chỗ lội
q = np.argwhere((SDH > -1.0) & (SDH < .35)); q = q[np.random.default_rng(9).permutation(len(q))]
for i, j in q:
    x, z = float(bx[i, j]), float(bz[i, j]); nam = z > -8.2 + .012 * x * x * .55 and ((x - 1) / 19.4) ** 2 + ((z + 19) / 11.6) ** 2 > 1.25; mui = abs(x) > 17
    if abs(x - 6) < 1.7 and z > -2 or (nam and (math.sin(x * .62 + 1) > .45 and not mui)) or (not nam and (-5.4 < x < -.6 or math.sin(x * .55 + 2.2) > .55)): continue
    if any(math.hypot(x - a, (z - b) * 1.25) < (1.15 if nam else 1.3 + .5 * math.sin(x * 1.7) ** 2) for a, b in LAU_): continue
    LAU_.append((x, z)); y = round(max(tr1(CAO_L, x, z), NUOC - .1), 2)
    add(('lau_n', 'lau_n2')[int(g.integers(2))] if nam and not mui and z > -7 else ('lau', 'lau_b', 'lau_n')[int(g.choice(3, p=(.34, .36, .30)))], x, z, y, float(round(g.uniform(-20, 20))))
n_ = 0
for _ in range(9000):
    if n_ > 105: break
    cx_, cz_ = g.uniform(-41, 41), g.uniform(-33, 33)
    if not trong_(cx_, cz_, .3) or dl_(cx_, cz_) < 1.5 or (tr1(SDD, cx_, cz_) > 6 and g.random() < .6): continue
    for _ in range(int(g.integers(1, 4))):
        x, z = cx_ + g.normal(0, .7), cz_ + g.normal(0, .5)
        if trong_(x, z, .15) and dl_(x, z) > 1.2: n_ += 1; add('co_kho' if g.random() < .4 else 'co_kho_n', x, z, None, g.uniform(-15, 15))
for _ in range(1100):
    x, z = g.uniform(-41, 41), g.uniform(-33, 33)
    if trong_(x, z, .6) and dl_(x, z) > 1.9 and (tr1(SDD, x, z) < 2.4 or tr1(SDH, x, z) > -2.4 and g.random() < .5): add(('da_nho', 'da_nho_b')[int(g.integers(2))], x, z, None, g.uniform(0, 360)); cam.append((x, z, 1.4))
dung = {p[0] for p in P}
for k in list(MH): MH[k].save(OUT + f'{k}.obj') if k in dung else MH.pop(k)
at.im.save(OUT + 'bang_mau.png'); mesh = {k: RES + f'{k}.obj' for k in MH}
HV_ = dict(chau=[(1.5, 1.5, 0, 0)], cot_phuong=[(1.0, 1.0, 0, 0)], da_to=[(2.5, 1.9, .1, 0)], da_to_b=[(2.3, 1.8, .1, 0)], da_vua=[(1.9, 1.4, .2, 0)], **{f'duong_{s}{i}': [(.8 - .1 * (i == 2), .6, 0, 0)] for s in ('', 'x') for i in range(3)}, vo_0=[(1.4, 1., 0, .1)], vo_1=[(1.4, 1., 0, .1)], vo_2=[(1.4, 1., 0, .1)],
           gieng=[(4.0, 3.0, 0, 0), (2.6, 4.2, 0, 0)], u_gieng=[(2.2, 1.7, 0, 0)], u_gieng_b=[(1.8, 1.4, 0, 0)], mang=[(4.7, 2.4, 0, 0)], thung_go=[(2.3, 1.2, 0, 0)], kien_0=[(1.6, .9, 0, .1)], kien_1=[(1.6, .9, 0, .1)], dinh=[(.6, .6, ex * XC, ez * ZC_) for ex in (-1, 1) for ez in (-1, 1)] + [(2 * XC, .4, 0, -ZC_), (1.3, 1.1, 0, -.5)],
           leu=[(.4, .4, x, z) for x, z in ((-3.8, -2.6), (3.8, -2.6), (-3.8, 1.0), (3.8, 1.0))], gian_go=[(.5, .5, x, z) for x in (-3.8, 0., 3.8) for z in (-2.8, 2.8)])
SP = (39., -5.); cay_ = [k for k in MH if k.startswith(('duong_', 'bui_', 'co_kho', 'lau', 'tan_nho'))]; mai_ = ['mai_dinh', 'mai_leu']; vach_ = ['vach_tb', 'vach_db', 'vach_t', 'vach_d']
MAT = {'mat_lc': (RES + 'bang_mau.png', [k for k in MH if k not in cay_ + mai_ + vach_]), 'mat_cay': (RES + 'bang_mau.png', cay_), 'mat_vach': (RES + 'bang_mau.png', vach_), 'mat_mai': (RES + 'bang_mau.png', mai_)}
TEP = OUT + 'luc_chau.tscn'; n = viet_canh(G, 'LucChau', RES + 'nen.png', W0, D0, spawn=SP, gioi_min=(-41.6, -39.8), gioi_max=(45.6, 38.4), quai=True, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=MAT, hop_va_cham=HV_, den=(), out=TEP)
# ======================== viền chặn: mép bãi và mép nước sâu ========================
muon('thuy_ngap_man_dat.py', 'def bao_quanh(A, b=2)', 'for q in bao_quanh(DI):')
for q in bao_quanh(DI):
    I = gon(q[:len(q) // 2 + 1]); I = I[:-1] + [len(q) // 2 + v for v in gon(q[len(q) // 2:])]
    for i, j in zip(I, I[1:]):
        a, b = q[i], q[j]; c_ = (a + b) / 2; L = np.hypot(*(b - a))
        if L < .02 or abs(c_[0]) > 50 or not -45 < c_[1] < 43: continue
        nn = np.array((b[1] - a[1], a[0] - b[0])) / L; nn = nn if tr1(DI, *(c_ + nn * .25)) < tr1(DI, *(c_ - nn * .25)) else -nn; doan(RANH_N if tr1(SDH, *c_) > .4 else RANH, a + nn * .3, b + nn * .3)
def R2(x0, x1, z0, z1, q=0.): RANH.append((x1 - x0, z1 - z0, (x0 + x1) / 2, (z0 + z1) / 2, q))
R2(-3.9, -2.9, 30.6, 42); R2(2.7, 3.7, 30.6, 42); R2(LD[0] - 1.9, LD[0] + 1.9, LD[1] - .6, LD[1] + .6); print('ranh', len(RANH), 'mep nuoc', len(RANH_N))
# ======================== cảnh ========================
c = open(TEP, encoding='utf8').read(); ER, SR_, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
for s_, i_ in (('cong_canh', 's_cong'), ('do_hoa_nhe', 's_nhe'), ('loi_dan', 's_dan'), ('mat_cao_anh', 's_cao'), ('mat_cao', 's_cao2'), ('mat_bien', 's_bien'), ('ca_bien', 's_ca'), ('toe_nuoc', 's_toe'), ('loi_nuoc', 's_loi'), ('chuon_chuon', 's_chuon'), ('lua_chay', 's_lua'), ('hinh_dong', 's_dong'), ('gio_bien', 's_gio'), ('gio_cat', 's_cat'), ('cat_dinh_con', 's_dinh'), ('dau_chan_tuyet', 's_dau'), ('dieu_hau', 's_dieu')): ext('Script', f'res://canh/{s_}.gd', i_)
for s_, i_ in (('nen_sa', 'sh_sa'), ('vet_gio', 'sh_vet'), ('nuoc_gieng', 'sh_mang'), ('bien', 'sh_bien'), ('ca_bien', 'sh_ca_bien'), ('vong_nuoc', 'sh_vong_nuoc'), ('hai_au', 'sh_hai_au')): ext('Shader', f'res://canh/khong_khi/{s_}.gdshader', i_)
la_ho_duong(OUT + 'la_ho_duong.png'); SV = 'res://canh/thuy/sinh_vat/'
def anh_mang(tep, w, d):                                                                    # ảnh mặt nước hình chữ nhật cho nuoc_gieng.gdshader
    W, H = round(w / U), round(d / U); u, v = np.meshgrid(np.arange(W) + .5, np.arange(H) + .5); e = np.minimum(np.minimum(u, W - u), np.minimum(v, H - v)) * U; nong = np.clip(1 - e / .4, 0, 1); a = np.zeros((H, W, 4)); a[..., :3] = np.array((56., 138, 164)) * (1 - nong[..., None]) + np.array((112., 194, 198)) * nong[..., None]; a[..., 3] = (.42 + .52 * nong) * 255; Image.fromarray(a.clip(0, 255).astype(np.uint8)).save(OUT + tep)
anh_mang('nuoc_mang.png', 3.88, 1.5)
if not os.path.exists(OUT + 'phan_chieu.png'): Image.new('RGBA', (64, 32)).save(OUT + 'phan_chieu.png')
for t_, i_ in ((RES + 'nen_cat.png', 't_nen'), (RES + 'cao_thap.png', 't_cao'), (RES + 'lom.png', 't_lom'), (RES + 'ban_do_nuoc.png', 't_nuoc'), (RES + 'day_ho.png', 't_day'), (RES + 'phan_chieu.png', 't_phan'), (RES + 'la_ho_duong.png', 't_la'), (RES + 'nuoc_mang.png', 't_mang'), ('res://canh/khong_khi/nhieu_bien.png', 't_nhieu'), ('res://canh/hoa/cho_sa_mac/lac_da_uong.png', 't_ld'), ('res://canh/tho/sinh_vat/dieu_hau.png', 't_dieu')): ext('Texture2D', t_, i_)
ext('ArrayMesh', RES + 'mat_cat.obj', 'mb_cat'); ext('ArrayMesh', 'res://canh/tho/sinh_vat/dieu_hau.obj', 'mb_dieu')
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
sua('res://canh/khong_khi/nen.gdshader', 'res://canh/khong_khi/nen_ke.gdshader'); sua('[node name="MatDat" type="MeshInstance3D" parent="."]', '[node name="MatDat" type="MeshInstance3D" parent="."]\nvisible = false')
for k, bk in (('mat_cay', 2.6), ('mat_vach', 3.0), ('mat_mai', 4.2)): i_ = c.index(f'id="{k}"'); j_ = c.index('ban_kinh = 1.9', i_); c = c[:j_] + f'ban_kinh = {bk}' + c[j_ + 14:]
V4 = lambda ds: 'Array[Vector4]([' + ', '.join('Vector4(' + ', '.join(f'{v:g}' for v in d) + ')' for d in ds) + '])'; V3 = lambda ds: 'PackedVector3Array(' + ', '.join(f'{v:g}' for d in ds for v in d) + ')'; V2_ = lambda ds: 'PackedVector2Array(' + ', '.join(f'{v:.2f}' for d in ds for v in d) + ')'
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_sa"]{NL}shader = ExtResource("sh_sa"){NL}shader_parameter/anh = ExtResource("t_nen"){NL}shader_parameter/chieu = -1.0{NL}shader_parameter/chieu_may = -1.0'); N_.append(f'[node name="MatCat" type="MeshInstance3D" parent="."]{NL}cast_shadow = 0{NL}material_override = SubResource("m_sa"){NL}mesh = ExtResource("mb_cat")')
for ten, t_, he in (('CaoThap', 't_cao', CMAX), ('LomNuoc', 't_lom', -1.)): N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}anh = ExtResource("{t_}"){NL}goc = Vector2({BX0:g}, {BZ0:g}){NL}rong = Vector2({BW:g}, {BD:g}){NL}he = {he:g}')
N_.append(f'[node name="NenDinh" type="Node3D" parent="."]{NL}script = ExtResource("s_cao2"){NL}cao = {YD}{NL}da_giac = {V2_([(DINH_[0] + a * 3.62, DINH_[1] + b * 3.06) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))])}{NL}doc_ra = 0.55')
# ---- nước hồ, rãnh ----
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_bien"]{NL}shader = ExtResource("sh_bien"){NL}shader_parameter/ban_do = ExtResource("t_nuoc"){NL}shader_parameter/nhieu = ExtResource("t_nhieu"){NL}shader_parameter/day_bien = ExtResource("t_day"){NL}shader_parameter/phan_chieu = ExtResource("t_phan"){NL}shader_parameter/goc = Vector2({BX0:g}, {BZ0:g}){NL}shader_parameter/co = Vector2({BW:g}, {BD:g})'
           f'{NL}shader_parameter/sau = Color(0.03, 0.33, 0.40, 1){NL}shader_parameter/vua = Color(0.07, 0.48, 0.52, 1){NL}shader_parameter/nong = Color(0.34, 0.78, 0.70, 1)')
SR_.append(f'[sub_resource type="PlaneMesh" id="q_bien"]{NL}material = SubResource("m_bien"){NL}size = Vector2(56, 84){NL}subdivide_width = 27{NL}subdivide_depth = 41'); N_.append(f'[node name="Bien" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, {NUOC}, 14){NL}cast_shadow = 0{NL}extra_cull_margin = 1.0{NL}mesh = SubResource("q_bien"){NL}script = ExtResource("s_bien"){NL}he_song = 0.18')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_mang"]{NL}shader = ExtResource("sh_mang"){NL}shader_parameter/anh = ExtResource("t_mang")'); SR_.append(f'[sub_resource type="PlaneMesh" id="q_mang"]{NL}material = SubResource("m_mang"){NL}size = Vector2(3.88, 1.5)'); N_.append(f'[node name="NuocMang" type="MeshInstance3D" parent="."]{NL}position = Vector3({MANG[0]}, 0.62, {MANG[1]}){NL}cast_shadow = 0{NL}mesh = SubResource("q_mang")')
N_.append(f'[node name="LacDaUong" type="Node3D" parent="."]{NL}position = Vector3({LD[0]}, 0, {LD[1]}){NL}script = ExtResource("s_dong"){NL}anh = ExtResource("t_ld"){NL}so_khung = 8{NL}fps = 4.0{NL}ti = 0.62{NL}lat = false{NL}bong = true')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_vong"]{NL}shader = ExtResource("sh_vong_nuoc")'); SR_.append(f'[sub_resource type="StandardMaterial3D" id="m_giot"]{NL}shading_mode = 0{NL}albedo_color = Color(0.90, 0.98, 1, 1){NL}billboard_mode = 3{NL}billboard_keep_scale = true')
for ten in ('ToeNuoc', 'ToeLoi'): N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_toe"){NL}vat_vong = SubResource("m_vong"){NL}vat_giot = SubResource("m_giot")')
N_.append(f'[node name="LoiNuoc" type="Node" parent="."]{NL}script = ExtResource("s_loi")')
VG_CA = [(-14, -4.8, 3.6, 1.8), (1, -3.4, 4.4, 1.6), (15, -5.4, 3.6, 1.8)]
for x, z, rx, rz in VG_CA:
    if min(tr1(SDH, x + (rx + .3) * math.cos(a), z + (rz + .3) * math.sin(a)) for a in np.linspace(0, 6.28, 40)) < .8: print('CA SAT BO', x, z)
ext('Texture2D', SV + 'ca_chep.png', 't_ca_chep'); ext('ArrayMesh', SV + 'ca_chep.obj', 'mb_ca_chep'); SR_.append(f'[sub_resource type="ShaderMaterial" id="m_ca_chep"]{NL}shader = ExtResource("sh_ca_bien"){NL}shader_parameter/anh = ExtResource("t_ca_chep"){NL}shader_parameter/kieu = 0{NL}shader_parameter/uon = 0.1{NL}shader_parameter/song = 3.8{NL}shader_parameter/mau_nuoc = Color(0.07, 0.42, 0.46, 1){NL}shader_parameter/day = Vector2(1.84, 0.15)')
N_.append(f'[node name="CaChep" type="Node3D" parent="."]{NL}script = ExtResource("s_ca"){NL}luoi = ExtResource("mb_ca_chep"){NL}chat = SubResource("m_ca_chep"){NL}kieu = "dan"{NL}vung = {V4(VG_CA)}{NL}so_con = 4{NL}toc = 0.8{NL}sau = 0.42{NL}co = 1.05{NL}nhay = 13.0')
ext('Texture2D', SV + 'chuon.png', 't_chuon'); ext('ArrayMesh', SV + 'chuon.obj', 'mb_chuon'); SR_.append(f'[sub_resource type="StandardMaterial3D" id="m_chuon"]{NL}transparency = 2{NL}alpha_scissor_threshold = 0.4{NL}cull_mode = 2{NL}albedo_texture = ExtResource("t_chuon"){NL}texture_filter = 0{NL}roughness = 1.0{NL}specular_mode = 2')
N_.append(f'[node name="ChuonChuon" type="Node3D" parent="."]{NL}script = ExtResource("s_chuon"){NL}luoi = ExtResource("mb_chuon"){NL}chat = SubResource("m_chuon"){NL}cho = {V3([(round(LAU_[i * len(LAU_) // 7][0], 1), round(LAU_[i * len(LAU_) // 7][1], 1), i * 1.3) for i in range(7)])}')
for ten, R, nhom in (('Ranh', RANH, ''), ('RanhNuoc', RANH_N, ' groups=["ranh_nuoc"]')):
    N_.append(f'[node name="{ten}" type="StaticBody3D" parent="."{nhom}]')
    for i, (w, d, x_, z_, q) in enumerate(R): SR_.append(f'[sub_resource type="BoxShape3D" id="{ten}_{i}"]{NL}size = Vector3({w:.2f}, 40, {d:.2f})'); N_.append(f'[node name="{ten}{i}" type="CollisionShape3D" parent="{ten}"]{NL}position = Vector3({x_:.2f}, 6, {z_:.2f}){NL}' + (f'rotation_degrees = Vector3(0, {q:.1f}, 0){NL}' if q else '') + f'shape = SubResource("{ten}_{i}")')
# ---- gió thổi từ đông sang tây, lửa, chim ----
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_vet"]{NL}shader = ExtResource("sh_vet"){NL}shader_parameter/mau = Vector3(1.0, 0.93, 0.74)'); N_.append(f'[node name="Gio" type="Node3D" parent="."]{NL}script = ExtResource("s_gio"){NL}chat = SubResource("m_vet"){NL}huong = Vector3(-0.97, 0, 0.243){NL}theo_cao = true'); N_.append(f'[node name="GioCat" type="Node3D" parent="."]{NL}script = ExtResource("s_cat"){NL}chieu = -1.0{NL}theo_cao = true')
for i, (x, y, z, d) in enumerate(((-28, 9.6, -66, 8), (19, 9.8, -66, 8), (-40, 8.2, -54, 7), (43, 9.8, -66, 8), (27, 8.8, -57, 7))): N_.append(f'[node name="CatDinh{i}" type="Node3D" parent="."]{NL}position = Vector3({x}, {y}, {z}){NL}script = ExtResource("s_dinh"){NL}dai = {d}{NL}doc = true{NL}chieu = -1.0{NL}dam = 0.45')
N_.append(f'[node name="DauChan" type="MultiMeshInstance3D" parent="."]{NL}script = ExtResource("s_dau"){NL}mau = Color(0.70, 0.49, 0.30, 1)')
for i, (x, z) in enumerate(CHAU): N_.append(f'[node name="Lua{i}" type="Node3D" parent="."]{NL}position = Vector3({x}, 2.08, {z}){NL}script = ExtResource("s_lua"){NL}co = 1.25{NL}nang_den = 0.8{NL}tam_den = 4.6')
N_.append(f'[node name="DenDinh" type="OmniLight3D" parent="."]{NL}position = Vector3({DINH_[0]}, 3.0, {DINH_[1] + 1.2}){NL}light_color = Color(1, 0.76, 0.46, 1){NL}light_energy = 1.0{NL}omni_range = 5.0')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_dieu"]{NL}shader = ExtResource("sh_hai_au"){NL}shader_parameter/anh = ExtResource("t_dieu"){NL}shader_parameter/sang_duoi = 0.12'); N_.append(f'[node name="DieuHau" type="Node3D" parent="."]{NL}script = ExtResource("s_dieu"){NL}luoi = ExtResource("mb_dieu"){NL}chat = SubResource("m_dieu"){NL}vung = {V4([(-20, 9, -4, 10)])}')
N_.append(f'[node name="LoiDan" type="Node" parent="."]{NL}script = ExtResource("s_dan"){NL}chu = "Ốc đảo Lục Châu. Nước ngầm đi cả trăm dặm dưới cát, tới đây mới trồi lên. Cả trấn sống nhờ cái hồ này."')
KIENG = (1, -19, 18.4, 9.4); TH = [(x, z, k) for k, ds in QUAI.items() for x, z in ds]; print('quai trong cho nghi', [q for q in TH if ((q[0] - KIENG[0]) / (KIENG[2] + .8)) ** 2 + ((q[1] - KIENG[1]) / (KIENG[3] + .8)) ** 2 < 1], '| ket trong vat', [(q, p[0]) for q in TH for p in P if p[0].startswith(('da_', 'duong', 'thung', 'vo_', 'kien', 'u_', 'cot', 'chau')) and math.hypot(q[0] - p[1], q[1] - p[3]) < 1.3 and p[0] not in ('da_nho', 'da_nho_b')])
sua('script = ExtResource("cd")\n', 'script = ExtResource("cd")\ntha_rieng = PackedVector3Array(' + ', '.join(f'{x:g}, 0, {z:g}' for x, z, _ in TH) + ')\ntha_loai = PackedStringArray(' + ', '.join(f'"{t}"' for *_, t in TH) + f')\nhoi_sinh = 14.0\nvung_kieng = {V4([KIENG])}\ncho_luc = Vector3({LEU[0]}, 0, {LEU[1]})\n')
# ---- cổng ----
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, x_, z_, w, d, kh in (('Dong', 45., -5., 1.2, 8.6, f'toi = "res://canh/hoa/hoang_sa/hoang_sa.tscn"{NL}cong_den = "Tay"{NL}vao = Vector3(-4.4, 0, 0){NL}huong_vao = "trai"'), ('Nam', 0., 37.4, 6., 1.4, f'toi = "res://canh/hoa/oc_dao_tran/oc_dao_tran.tscn"\ncong_den = "Bac"{NL}vao = Vector3(0, 0, -4.4){NL}huong_vao = "len"'), ('Bac', -5.4, -39.4, 9.4, 1.4, f'khoa = "Lối lên Đèo Bắc bị cát vùi, chưa đi được."{NL}vao = Vector3(0, 0, 4.4){NL}huong_vao = "xuong"')):
    SR_.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 40, {d})'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_:g}, 0, {z_:g}){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{kh}'); N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 0.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR_) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.96, 0.80, 0.54, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.98, 0.83, 0.58, 1)'), ('light_color = Color(1, 0.92, 0.78, 1)', 'light_color = Color(1, 0.90, 0.78, 1)'), ('rotation_degrees = Vector3(-48, -35, 0)', 'rotation_degrees = Vector3(-46, 38, 0)'),
               ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 68.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 80.0'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.03'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\nanh_hoa = ExtResource("t_la")\ncay_roi = PackedStringArray("duong_0", "duong_1")\nco_buom = false\n\n[node name="ChienDau"')): sua(a_, b_)
for k in ('co_kho', 'co_kho_n', 'da_nho_b', 'lau_n', 'lau_n2'): c = c.replace(f'mesh = ExtResource("m_{k}")' + NL, f'mesh = ExtResource("m_{k}")' + NL + 'cast_shadow = 0' + NL)
open(TEP, 'w', encoding='utf8', newline='\n').write(c)
from collections import Counter
print('xong', n, 'vat; lau', len(LAU_), 'bui', len(BUI__), 'atlas', at.cur, at.im.size, 'tam giac', sum(len(MH[p[0]].v) // 3 for p in P), sorted(((v * len(MH[k].v) // 3000, k, v) for k, v in Counter(p[0] for p in P).items()), reverse=True)[:8]); moc('het')
import subprocess, sys; subprocess.run([sys.executable, '-X', 'utf8', os.path.join(here, 'hoa_luc_chau_loi_nam.py')], check=True)      # cây của Ốc Đảo trấn ở đầu nam
