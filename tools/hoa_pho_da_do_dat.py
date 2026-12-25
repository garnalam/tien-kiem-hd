# Phần hai của tools/hoa_pho_da_do.py (chạy từ tệp đó): đặt vật, va chạm, người, lửa, nước, gió, cổng.
P = []
def add(k, x, z, y=0., q=0.): P.append((k, x, y, z, q))
XC_R, XC_M = -30., -34.2                                                                    # tâm nhà lò rèn, nhà bếp quán mì
for k in ('gieng', 'mai_gieng', 'tuong_bac', 'tuong_ben', 'tuong_nam', 'tru_cong', 'canh_cua_t', 'canh_cua_p', 'cong_dong', 'mai_cong_dong', 'mai_ren', 'cot_ren', 'quan_tro', 'mai_tro', 'den_tro', 'mai_mi', 'cot_mi', 'quay_mi', 'tuong_vuon', 'gian_go', 'tan_nho'): add(k, 0, 0)
add('nha_ren', XC_R, -12); add('lo_ren', -34.2, -10.4); THO = (-29.3, -8.7); add('de', THO[0] + .80, THO[1] + .24); add('thung_toi', -31.4, -8.4); add('gia_nho', -24.6, -8.7); add('sat_than', -31.7, -10.6); add('gia_dao2', -22.0, -11.6)
add('gia_dao', -17.0, -17.4, 0, 3); add('nha_phu', 15.2, -13.4); add('nha_bep', XC_M, 18.6)
add('noi_mi', -28.3, 15.85); add('ban_an', -24.9, 18.5); add('ban_an', -20.4, 18.3, 0, 3); add('ghe', -24.9, 17.35); add('ghe', -20.4, 17.2, 0, 3); add('don', -18.0, 18.45)
add('ghe_da', -3.9, -3.9, CAO, 45); add('ghe_da', 3.9, -3.9, CAO, -45)
for x, z, k in ((4.3, -1.9, 'vo_to'), (5.4, -.7, 'vo_chong'), (4.3, .35, 'xo')): add(k, x, z, CAO)
DEN_ = [(-36.2, -6.2, 0), (-15.4, 7.0, 0), (35.6, -6.2, 180), (13.8, 7.6, 180), (-8.4, 19.6, 0), (8.4, 19.6, 180), (-13.4, -8.0, 0), (13.0, -8.4, 180)]
for x, z, q in DEN_: add('cot_den_t' if q else 'cot_den', x, z)
CO_ = [(-6.6, -17.6), (6.6, -17.6), (-11.4, -17.6), (11.4, -17.6), (-21.6, -9.0)]
for x, z in CO_: add('cot_co', x, z)
for x, z, k in ((-12.6, 21.4, 'lieu_do'), (13.2, 21.4, 'lieu_do'), (35.8, 6.8, 'lieu_do_n'), (-37.0, -17.2, 'lieu_do_n')): add('bon_vuong', x, z); add(k, x, z, .36)
add('ho_duong', CAY[0], CAY[1]); add('lieu_do_n', 34.6, 19.2); add('co_kho_n', 33.0, 20.2); add('co_kho_n', 18.2, 11.0); add('ghe', 31.4, 18.0, 0, -8); add('xo', 21.0, 19.4)
add('vo_chong', 18.9, -8.9); add('vo_to', 32.6, -9.2); add('vo_chong', 34.6, -12.4); add('vo_to', -37.2, 21.0); add('xo', -29.6, 19.8); add('vo_to', -16.6, 15.4); add('vo_chong', -20.0, -11.0)
for k, x, z in (('lieu_do', -27, 28.6), ('lieu_do', 27, 28.4), ('co_kho', -24.6, 29.6), ('co_kho_n', -8.6, 28.4), ('co_gai', 9.4, 29.2), ('co_kho', 15.4, 28.0), ('da_do', -36.0, 29.0), ('da_do_n', 18.0, 29.0), ('co_gai', -16.6, 28.2), ('da_do', 36.2, 28.4), ('co_kho_n', 30.4, 28.0), ('co_kho', -10.4, 34.6), ('da_do_n', 9.8, 34.2),
                ('co_kho_n', -6.2, -23.4), ('co_kho', 6.4, -23.6), ('da_do_n', -44.0, -7.4), ('co_kho', -44.6, 7.2), ('lieu_do', -46.6, -8.4), ('co_gai', 44.8, 8.0), ('co_kho', 45.4, -8.2), ('da_do', 47.6, 9.4)): add(k, x, z)
for x, z, k in ((-20.6, 36.4, 'ho_duong_g'), (-31.4, 37.0, 'ho_duong'), (-12.4, 34.6, 'ho_duong_g'), (12.8, 34.8, 'ho_duong'), (21.8, 36.8, 'ho_duong_g'), (32.4, 37.2, 'ho_duong'), (-40.6, 34.6, 'ho_duong'), (41.6, 34.2, 'ho_duong_g'), (-26, 42.0, 'ho_duong'), (27, 42.4, 'ho_duong'), (-9.4, 40.0, 'ho_duong'), (9.0, 39.4, 'ho_duong_g'), (-36, 39.0, 'ho_duong_g'), (38, 39.0, 'ho_duong_g'), (17.4, 41.6, 'ho_duong'), (-17.6, 42.4, 'ho_duong_g'),
                (-19, -23.6, 'ho_duong_g'), (16.8, -23.6, 'ho_duong'), (36, -23.4, 'ho_duong_g'), (-5.8, -33.0, 'ho_duong_g'), (6.4, -41.0, 'ho_duong'), (-45, 14, 'ho_duong'), (45.6, 15.4, 'ho_duong_g'), (-50, -10.6, 'ho_duong_g'), (50.6, -11, 'ho_duong')): add(k, x, z)
for x, z, k in ((-36.6, -24.4, 'nha_a'), (-27.0, -25.4, 'nha_c'), (-11.8, -24.6, 'nha_b'), (10.6, -24.8, 'nha_c'), (24.6, -24.8, 'nha_a'), (31.8, -26.4, 'nha_d'), (41.8, -25.0, 'nha_b'),                       # Xích Thành sau tường bắc
                (-41.0, -34.0, 'nha_d'), (-32.4, -35.0, 'nha_b'), (-22.4, -34.0, 'nha_a'), (-12.0, -35.2, 'nha_d'), (9.6, -34.6, 'nha_b'), (18.4, -35.4, 'nha_c'), (28.4, -34.4, 'nha_a'), (38.0, -35.2, 'nha_c'),
                (-36, -44.6, 'nha_c'), (-26.4, -45.4, 'nha_a'), (-16.4, -44.4, 'nha_b'), (-7.6, -45.6, 'nha_d'), (7.6, -45.2, 'nha_a'), (17.6, -44.6, 'nha_d'), (25.4, -45.4, 'nha_b'), (34.4, -44.6, 'nha_c'),
                (-49.4, -21, 'nha_c'), (-50.4, 12.4, 'nha_a'), (-49.0, 22.4, 'nha_b'), (49.6, -20, 'nha_a'), (51.0, 12.8, 'nha_c'), (49.4, 22.8, 'nha_d'), (-51, -33, 'nha_a'), (50, -32, 'nha_b')): add(k, x, z)
dung = {p[0] for p in P} | {'truc_quay', 'gau', 'day_gau', 'nuoc_gau'}
for k in list(MH): MH[k].save(OUT + f'{k}.obj') if k in dung else MH.pop(k)
at.im.save(OUT + 'bang_mau.png'); mesh = {k: RES + f'{k}.obj' for k in MH}
HV = dict(cot_co=[(1.0, 1.0, 0, 0)], cot_den=[(.9, .9, 0, 0)], cot_den_t=[(.9, .9, 0, 0)], don=[(.9, .8, 0, 0)], bon_vuong=[(2.3, 1.8, 0, 0)], vo_to=[(2.0, 1.1, 0, 0)], vo_chong=[(1.9, 1.0, 0, 0)], xo=[(1.2, .9, 0, 0)], gia_dao=[(4.0, 1.2, 0, 0)], gia_dao2=[(2.0, .9, 0, 0)], gia_nho=[(1.6, .9, 0, 0)], de=[(1.3, .8, 0, 0)], thung_toi=[(1.3, 1.1, 0, 0)], sat_than=[(1.6, 1.0, 0, 0)],
          noi_mi=[(1.8, 1.2, 0, 0)], ban_an=[(3.1, 1.3, 0, 0)], ghe=[(2.5, .7, 0, 0)], ghe_da=[(2.6, 1.0, 0, 0)], ho_duong=[(1.5, 1.2, 0, 0)], ho_duong_g=[(1.3, 1.0, 0, 0)], da_do=[(1.9, 1.0, 0, 0)], lieu_do=[(1.6, 1.0, 0, 0)])
SP = (0., 21.0); cay_ = [k for k in MH if k.startswith(('ho_duong', 'lieu', 'co_kho', 'co_gai'))]; mai_ = ['mai_mi', 'tan_nho', 'mai_ren', 'mai_gieng']; mai2_ = ['mai_cong_dong']; nha_ = ['tuong_bac', 'tuong_ben', 'tuong_nam', 'tru_cong', 'canh_cua_t', 'canh_cua_p', 'cong_dong', 'quan_tro', 'mai_tro', 'nha_ren', 'nha_bep', 'nha_phu', 'cot_mi', 'gian_go']
MAT = {'mat_cc': (RES + 'bang_mau.png', [k for k in MH if k not in cay_ + mai_ + mai2_ + nha_]), 'mat_cay': (RES + 'bang_mau.png', cay_), 'mat_cg': (RES + 'bang_mau.png', nha_), 'mat_mai': (RES + 'bang_mau.png', mai_), 'mat_mai2': (RES + 'bang_mau.png', mai2_)}
TEP = OUT + 'pho_da_do.tscn'; n = viet_canh(G, 'PhoDaDo', RES + 'nen.png', W0, D0, spawn=SP, gioi_min=(-41.4, -31.6), gioi_max=(41.4, 35.0), quai=False, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=MAT, hop_va_cham=HV, den=(), out=TEP)

# ======================== cảnh ========================
c = open(TEP, encoding='utf8').read(); ER, SR_, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
for s_, i_ in (('nguoi_cho', 's_nguoi'), ('cong_canh', 's_cong'), ('do_hoa_nhe', 's_nhe'), ('loi_dan', 's_dan'), ('mat_cao', 's_cao'), ('lua_chay', 's_lua'), ('gio_bien', 's_gio'), ('gio_cat', 's_cat'), ('hieu_ung_ren', 's_ren'), ('hoi_nong', 's_hoi'), ('hinh_dong', 's_dong'), ('gau_gieng', 's_gau')): ext('Script', f'res://canh/{s_}.gd', i_)
ext('Shader', 'res://canh/khong_khi/vet_gio.gdshader', 'sh_vet'); la_ho_duong(OUT + 'la_ho_duong.png'); ext('Texture2D', RES + 'la_ho_duong.png', 't_la'); ext('Shader', 'res://canh/khong_khi/nuoc_gieng.gdshader', 'sh_nuoc'); ext('Texture2D', RES + 'nuoc_gieng.png', 't_ng'); ext('Texture2D', RES + 'nuoc_mang.png', 't_nm')
[ext('ArrayMesh', RES + f'{k}.obj', f'm_{k}') for k in ('truc_quay', 'gau', 'day_gau', 'nuoc_gau')]
LDA_ = Image.new('RGBA', (192 * 8, 144))                                                       # lạc đà: 8 khung nhai, vẫy tai
for i in range(8): LDA_.paste(a9_(f'lac_da_{i + 1}'), (192 * i, 0))
LDA_.save(OUT + 'lac_da.png'); ext('Texture2D', RES + 'lac_da.png', 't_lac')
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
for k, bk in (('mat_cg', 2.8), ('mat_cay', 3.8), ('mat_mai', 4.4), ('mat_mai2', 5.6)): i_ = c.index(f'id="{k}"'); j_ = c.index('ban_kinh = 1.9', i_); c = c[:j_] + f'ban_kinh = {bk}' + c[j_ + 14:]
RANH = []
def R2(x0, x1, z0, z1, q=0.): RANH.append((x1 - x0, z1 - z0, (x0 + x1) / 2, (z0 + z1) / 2, q))
for e in (-1, 1):
    for a, b, z0, z1 in ((3.75, 41, -22.0, -18.9), (3.95, 41, 23.3, 25.6), (4.0, 6.4, -35, -21)): R2(*sorted((e * a, e * b)), z0, z1)
    R2(-42, -38.2, *sorted((e * 3.7, e * 25))); R2(37.6, 42, *sorted((e * 3.6, e * 25))); RANH.append((.5, 4.2, e * 4.95, 27.3, -26 * e))
R2(-36.3, -23.7, -19.2, -11.75); R2(-36.3, -32.2, -12, -9.5); [R2(x - .3, x + .3, -10.1, -9.5) for x in (-31.7, -28.15, -24.6)]
R2(QX0 - .2, QX1 + .2, QZB - .2, QZF + .2); [R2(x - .3, x + .3, QZF + 1.05, QZF + 1.65) for x in (QX0 + .1, QXC - 2.2, QXC + 3.4, QX1 - .1)]; R2(13.0, 17.4, -19, -13.2)
R2(-38.6, -30.0, 13.4, 18.85); [R2(x - .25, x + .25, z - .25, z + .25) for x in np.linspace(MX0, MX1, 4) for z in (MZ0, MZ1)]; R2(BX0 - .1, BX1 + .1, BZ - .7, BZ + .7)
for a in ((VX0, VX1, VZ0, VZ0 + .5), (VX0, VX1, VZ1 - .5, VZ1), (VX0, VX0 + .5, VZ0, CV0 + .3), (VX0, VX0 + .5, CV1 - .3, VZ1), (VX1 - .5, VX1, VZ0, VZ1)): R2(*a)
[R2(x - .28, x + .28, z - .28, z + .28) for x in np.linspace(PX0, PX1, 3) for z in (PZ0, PZ1)]; R2(-38.0, -33.4, 4.7, 6.0)
for w, d in ((5.4, 2.4), (2.4, 5.4), (4.4, 4.4)): R2(-w / 2, w / 2, -d / 2, d / 2)
R2(-4.1, -2.5, -.75, .45)                                                                  # tay quay và người kéo: không cho đi xuyên qua
for a, b in CUNG:
    for g in np.linspace(a + 8, b - 8, 4): gr = math.radians(g); RANH.append((1.7, 1.0, 4.96 * math.cos(gr), 4.96 * math.sin(gr), 90 - g))
N_.append('[node name="Ranh" type="StaticBody3D" parent="."]')
for i, (w, d, x_, z_, q) in enumerate(RANH): SR_.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, 8, {d:.2f})'); N_.append(f'[node name="Ranh{i}" type="CollisionShape3D" parent="Ranh"]{NL}position = Vector3({x_:.2f}, 2, {z_:.2f}){NL}rotation_degrees = Vector3(0, {q:.1f}, 0){NL}shape = SubResource("ranh_{i}")')
N_.append(f'[node name="MatGieng" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}cao = {CAO}{NL}da_giac = PackedVector2Array({", ".join(f"{(RB + .05) * math.cos(a):.3f}, {(RB + .05) * math.sin(a):.3f}" for a in np.linspace(0, 2 * math.pi, 28, endpoint=False))}){NL}doc_ra = 1.0')
# ---- nước giếng, gàu ----
for i, (t_, w, y) in enumerate((('t_ng', 1.9, 1.0), ('t_nm', 5.5, CAO + .12))):
    r2 = 2 * round(w / U) * U; SR_.append(f'[sub_resource type="ShaderMaterial" id="m_nuoc{i}"]{NL}shader = ExtResource("sh_nuoc"){NL}shader_parameter/anh = ExtResource("{t_}")'); SR_.append(f'[sub_resource type="PlaneMesh" id="q_nuoc{i}"]{NL}material = SubResource("m_nuoc{i}"){NL}size = Vector2({r2:g}, {r2:g})'); N_.append(f'[node name="Nuoc{i}" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, {y:g}, 0){NL}cast_shadow = 0{NL}mesh = SubResource("q_nuoc{i}")')
N_.append(f'[node name="GauGieng" type="Node3D" parent="." node_paths=PackedStringArray("tho", "truc", "gau", "day")]{NL}position = Vector3(0, {YT:g}, 0){NL}rotation_degrees = Vector3(0, -90, 0){NL}script = ExtResource("s_gau"){NL}tho = NodePath("../KeoGau"){NL}truc = NodePath("Truc"){NL}gau = NodePath("Gau"){NL}day = NodePath("Day"){NL}vat_nuoc = SubResource("m_nuoc0")')
for t_, k in (('Truc', 'truc_quay'), ('Gau', 'gau'), ('Day', 'day_gau')): N_.append(f'[node name="{t_}" type="MeshInstance3D" parent="GauGieng"]{NL}{'' if t_ == 'Truc' else f'position = Vector3(0.31, -1.6, 0){NL}'}mesh = ExtResource("m_{k}"){NL}surface_material_override/0 = SubResource("mat_cc")')
N_.append(f'[node name="Nuoc" type="MeshInstance3D" parent="GauGieng/Gau"]{NL}mesh = ExtResource("m_nuoc_gau"){NL}surface_material_override/0 = SubResource("mat_cc")')
# ---- lửa lò, khói, hơi, gió ----
YL_ = LO_.height * U * DOC * TLO; N_.append(f'[node name="LuaLo" type="Node3D" parent="."]{NL}position = Vector3(-34.2, {YL_ * .235:.2f}, -10.25){NL}script = ExtResource("s_lua"){NL}co = 0.9{NL}nang_den = 1.6{NL}tam_den = 6.5'); N_.append(f'[node name="KhoiLo" type="Node3D" parent="."]{NL}position = Vector3(-34.2, {YL_ + .1:.2f}, -11.1){NL}script = ExtResource("s_ren"){NL}kieu = "khoi"{NL}co = 0.55')
N_.append(f'[node name="HoiToi" type="Node3D" parent="."]{NL}position = Vector3(-31.4, 1.3, -8.4){NL}script = ExtResource("s_ren"){NL}kieu = "hoi"{NL}co = 0.8')
for i, (x, y, z, k) in enumerate(((-29.05, 1.9, 15.6, .6), (-25.6, 1.75, 18.6, .4), (-19.7, 1.75, 18.2, .4))): N_.append(f'[node name="Hoi{i}" type="Node3D" parent="."]{NL}position = Vector3({x}, {y}, {z}){NL}script = ExtResource("s_hoi"){NL}co = {k}')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_vet"]{NL}shader = ExtResource("sh_vet"){NL}shader_parameter/mau = Vector3(1.0, 0.93, 0.74)'); N_.append(f'[node name="Gio" type="Node3D" parent="."]{NL}script = ExtResource("s_gio"){NL}chat = SubResource("m_vet")'); N_.append(f'[node name="GioCat" type="Node3D" parent="."]{NL}script = ExtResource("s_cat")')
N_.append(f'[node name="LacDa" type="Node3D" parent="."]{NL}position = Vector3(-35.7, 0, 5.6){NL}script = ExtResource("s_dong"){NL}anh = ExtResource("t_lac"){NL}so_khung = 8{NL}fps = 3.5{NL}ti = 0.62{NL}bong = true')
# ---- người ----
DX = 'huong_dung = "xuong"'; RG = lambda v, n_, them='': f'rieng = {v}\n{DX}\nnhip = {n_}' + them; DUNG = lambda h: f'rieng = 0.0\nhuong_dung = "{h}"'
NGUOI = [('ThoRenDao', 'tho_ren_dao', (THO[0], 0, THO[1]), RG(.85, 8.0)), ('KhachDatDao', 'de_tu_dao', (-25.9, 0, -7.0), DUNG('trai')), ('NguoiXemDao', 'ban_nam', (-17.4, 0, -15.4), DUNG('len')),
         ('KeoGau', 'keo_gau', (-3.45, CAO, -.42), 'rieng = 0.0\nhuong_dung = "xuong"'), ('BanNuocGieng', 'ban_nuoc', (3.7, CAO, 1.0), DUNG('trai')),
         ('BeChayGieng', 'tre_con', [(-8.0, -5.6, 1, 'phai'), (-10.4, 0.0, 0, ''), (-7.6, 7.4, 2, 'phai'), (-10.4, 0.0, 0, ''), (-7.4, -7.6, 0, ''), (0.0, -9.0, 2, 'xuong'), (-7.4, -7.6, 0, '')], 'toc = 2.2\nco = 0.78'),
         ('BaNauMi', 'nau_mi', (-28.3, 0, 14.75), RG(.8, 5.0)), ('KhachAnMiHoa', 'ban_nam_ngoi', (-25.2, .12, 17.5), RG(.25, 6.0)), ('KhachAnMiHai', 'thu_sinh_ngoi_tay', (-18.0, .12, 18.6), 'rieng = 0.25\nhuong_dung = "trai"\nnhip = 6.0'), ('DeTuTieuChoMi', 'de_tu_tieu', (-16.0, 0, 19.0), DUNG('trai')),
         ('ChuQuanTro', 'chu_quan_tro', (25.0, 0, -8.2), RG(.45, 5.5)), ('TieuThuTim', 'tieu_thu', (14.8, 0, -7.0), DUNG('phai')), ('CoHaiNho', 'ban_nu', (23.0, 0, 19.2), RG(.35, 6.0)), ('BaCuVuonNho', 'ba_gia_ngoi', (31.4, .12, 18.2), RG(.3, 5.0)),
         ('NguoiLacDa', 'phu_ganh', (-32.0, 0, 6.6), DUNG('trai')), ('LinhThanhHoa', 'linh_thanh', [(6.2, 20.8, 5, 'trai'), (6.0, 13.6, 0, ''), (13.0, 5.4, 0, ''), (14.0, -4.6, 4, 'trai'), (6.4, -13.6, 0, ''), (5.6, -16.2, 5, 'xuong'), (6.4, -13.6, 0, ''), (14.0, -4.6, 0, ''), (13.0, 5.4, 0, ''), (6.0, 13.6, 0, '')], 'toc = 1.25'),
         ('ThuSinhPhoDo', 'thu_sinh', [(-30.0, 1.6, 3, 'phai'), (-14.0, 1.8, 0, ''), (-13.6, 9.6, 2, 'xuong'), (-14.0, 1.8, 0, '')], 'toc = 1.2'), ('CoDiCho', 'ban_nu', [(33.0, -1.6, 3, 'trai'), (15.4, -1.6, 0, ''), (14.6, 11.6, 3, 'phai'), (15.4, -1.6, 0, '')], 'toc = 1.3')]
def v3(ds): return 'PackedVector3Array(' + ', '.join(f'{x:g}, 0, {z:g}' for x, z in ds) + ')'
for ten, a_, cho, them in NGUOI:
    if not any(f'"n_{a_}"' in e for e in ER): ext('Texture2D', f'res://canh/nguoi/{a_}.png', f'n_{a_}'); ext('Texture2D', f'res://canh/nguoi/{a_}_khoi.png', f'k_{a_}')
    vt = (f'position = Vector3({cho[0]:g}, {cho[1]:g}, {cho[2]:g}){NL}' if isinstance(cho, tuple) else f'duong = {v3([d[:2] for d in cho])}{NL}dung_tai = PackedFloat32Array({", ".join(str(d[2]) for d in cho)}){NL}nhin_tai = PackedStringArray({", ".join(chr(34) + d[3] + chr(34) for d in cho)}){NL}')
    N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_nguoi"){NL}{vt}anh = ExtResource("n_{a_}"){NL}khoi = ExtResource("k_{a_}"){NL}{them}{NL}xa_them = {dict(BaNauMi=1.6, KhachAnMiHoa=1.0, KhachAnMiHai=.8, ThoRenDao=.6).get(ten, 0)}')
N_.append(f'[node name="LoiDan" type="Node" parent="."]{NL}script = ExtResource("s_dan"){NL}chu = "Phố Đá Đỏ, Xích Thành. Cả khu phố uống chung một cái giếng."')
# ---- cổng ----
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, x_, z_, w, d, kh, them in (('Bac', 0, -30.8, 8.0, 1.0, 'toi = "res://canh/hoa/dau_truong/dau_truong.tscn"\ncong_den = "Nam"', 'vao = Vector3(0, 0, 4.4)\nhuong_vao = "xuong"'), ('Tay', -40.8, 0, 1.0, 8.0, 'toi = "res://canh/hoa/cho_sa_mac/cho_sa_mac.tscn"\ncong_den = "Dong"', 'vao = Vector3(4.4, 0, 0)\nhuong_vao = "phai"'),
                                   ('Dong', 39.6, 0, 1.0, 8.0, 'toi = "res://canh/hoa/phuong_hoang_son/phuong_hoang_son.tscn"\ncong_den = "Tay"', 'vao = Vector3(-4.4, 0, 0)\nhuong_vao = "trai"'), ('Nam', 0, 34.0, 12.0, 1.0, 'toi = "res://canh/hoa/xich_viem_giao/xich_viem_giao.tscn"\ncong_den = "Tay"', 'vao = Vector3(0, 0, -4)\nhuong_vao = "len"')):
    SR_.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 5, {d})'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_:g}, 0, {z_:g}){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{kh}{NL}{them}'); N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 0.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR_) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.86, 0.72, 0.52, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.94, 0.82, 0.62, 1)'), ('light_color = Color(1, 0.92, 0.78, 1)', 'light_color = Color(1, 0.90, 0.72, 1)'),
               ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 62.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 80.0'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.03'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\nanh_hoa = ExtResource("t_la")\ncay_roi = PackedStringArray("ho_duong")\nco_buom = false\n\n[node name="ChienDau"')): sua(a_, b_)
open(TEP, 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat; atlas', at.cur, 'ranh', len(RANH), 'nguoi', len(NGUOI), 'tam giac', sum(len(MH[p[0]].v) // 3 for p in P), {k: len(m.v) // 3 for k, m in MH.items() if len(m.v) > 6000})
