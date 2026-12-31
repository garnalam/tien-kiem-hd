# Phần cuối của tools/hoa_oc_dao_tran.py: đặt vật, va chạm, nước, lửa, lạc đà, chó ngủ, người, cổng.
P = []; RANH = []
def add(k, x, z, y=0., q=0.): P.append((k, x, y, z, q))
def R2(x0, x1, z0, z1): RANH.append((x1 - x0, z1 - z0, (x0 + x1) / 2, (z0 + z1) / 2, 0.))
for k in ('be_nuoc', 'muong', 'ranh_bac', 'vach_bac_tay', 'vach_bac_dong'): add(k, 0, 0)
LC = 'res://canh/hoa/luc_chau/'; add('lc_tuong', RX, ZT + 30.52, 0, 180); add('lc_tuong', RX, ZT + 5.04, 0, 180)      # mượn nguyên tường, trụ, cờ, bụi đỏ của Lục Châu cho hai đầu cổng giống nhau
for x, z in ((-11.0, -22.6), (5.0, -22.6)): add('lc_co', x, z)
for k, x, z in (('lc_bui_1', -13.4, -23.7), ('lc_bui_2', 7.4, -23.6), ('lc_bui_1', 11.2, -23.9), ('lc_bui_2', 3.6, -33.6), ('lc_bui_1', -11.6, -34.2), ('lc_bui_1', 5.4, -41), ('lc_bui_2', -14.8, -39.6)): add(k, x, z)
for i, (x, z, p, q) in enumerate(GO_NAM): add(f'go_{i}', x, z); R2(x - p * .92, x + p * .92, z - q * .55, z + q * .55); R2(x - p * .62, x + p * .62, z - q * .88, z + q * .88)
for k, (x0, z0, x1, z1) in NHA.items(): add('nha_' + k, (x0 + x1) / 2, z1 - HIEN); R2(x0, x1, z0, z1 - HIEN)
for x in (.35, 5.65): R2(-17.4 + x - .2, -17.4 + x + .2, -14.45, -14.05)                       # chân cột hiên
for x in (-4.75, -.35): R2(-28.9 + x - .2, -28.9 + x + .2, -1.05, -.65)
for x in (-5.95, -1.65): R2(30.3 + x - .2, 30.3 + x + .2, -2.05, -1.65)
for x in (4.2,): R2(-28.9 + x - .5, -28.9 + x + .5, -2.4, -1.4)                                 # thang dựa tường
R2(27 + 4.6, 27 + 5.6, 12.2, 13.2)
for i, (x0, z0, x1, z1) in enumerate(GIAN):
    add(f'gian_{i}', (x0 + x1) / 2, (z0 + z1) / 2); add(f'tan_{i}', (x0 + x1) / 2, (z0 + z1) / 2)
    for x in (x0 + .3, x1 - .3):
        for z in (z0 + .3, z1 - .3): R2(x - .3, x + .3, z - .3, z + .3)
for k in ('la_dua', 'qua_dua', 'rao_dua'): add(k, (RUONG[0] + RUONG[2]) / 2, (RUONG[1] + RUONG[3]) / 2)
R2(*RUONG[::2], *RUONG[1::2])
# ---- bể, mương ----
R2(BE[0], -1.6, .2, BE[3] + .1); R2(1.6, BE[1], .2, BE[3] + .1); R2(BE[0], BE[1], BE[2], .34); R2(-2.0, -1.6, .2, 3.25); R2(1.6, 2.0, .2, 3.25)
R2(MUONG[0], MUONG[1], CAU + 1.0, -8.4); R2(-1.7, 1.7, -22.5, CAU - 1.0); R2(-1.05, 1.05, -31, -22.4)
R2(RX - 3.9, RX - 2.9, -31, ZT + .1); R2(RX + 2.7, RX + 3.7, -31, ZT + .1); R2(-44, -9.9, -30.6, BO_BAC); R2(2.5, 44, -30.6, BO_BAC)
for x, z in ((-22.3, -15.05), (12.9, -12.9), (20.0, -14.65), (-30.8, -1.65), (33.6, -2.65), (27.4, 12.95)): add('ghe', x, z)
for k, x, z in (('vo_to', -12.4, -14.9), ('vo_chong', 27.6, -14.6), ('vo_to', 29.6, -14.5), ('vo_chong', -33.0, -1.4), ('vo_to', 35.6, -2.3), ('vo_chong', 34.0, 13.6), ('xo', 34.2, 15.2), ('vo_to', 12.2, -5.4), ('vo_chong', -6.2, 1.0), ('xo', -12.4, -2.6), ('kien_1', -12.0, -5.2), ('kien_2', 38.4, -3.4), ('kien_3', -24.6, 5.0)):
    if k in MH: add(k, x, z)
add('gia_nho', 26.2, -12.9); add('quay_nho', 24.0, 14.3); add('mai_quay', 24.0, 14.3); add('gau', 2.3, .95, HB); add('tham_cho', 18, 18)
CHAU = [(-9.5, -21.4), (3.5, -22.4), (-10.6, -8.4), (10.6, -8.4), (-10.6, 3.8), (10.6, 3.8)]
for x, z in CHAU: add('chau_lua', x, z)
for x, z in ((-6.4, 21.4), (6.4, 21.4)): add('cot_co', x, z)
for x, z, k in ((-14.6, 3.6, 'cot_den'), (14.6, 3.6, 'cot_den_t'), (-6.2, 6.6, 'cot_den'), (6.2, 6.6, 'cot_den_t')): add(k, x, z)
# ---- cây vàng, bụi hoa đỏ trên dải đá bắc; hàng sau thưa dần ----
r_ = np.random.default_rng(31)
for i in range(18):
    x = -40 + i * 4.8
    if x < -13 or x > 6: add(('ho_duong', 'ho_duong_g')[i % 2], x, -27.4, YT)
    if (x + 2.3 < -12.5 or x + 2.3 > 5) and x < 40: add('lieu_do', x + 2.3, -25.75, YT)
for x in np.arange(-52, 53, 5.6):
    if x < -17 or x > 9: add(('ho_duong_g', 'ho_duong')[int(r_.integers(2))], x + r_.uniform(-1, 1), -31.6 - r_.uniform(0, 1.6))
for x, z in ((-40, 19), (39.6, 20), (30, 24.6), (39.8, 5.4)): add('lieu_do', x, z); add('lieu_do_n', x + (1.5 if x < 0 else -1.5), z + .7)
for x, z, k in ((-41.6, 13, 'da_to'), (-42, 1.8, 'da_vua'), (-42.4, -11.8, 'da_to'), (-41.8, -21.6, 'da_vua'), (41.8, -20.4, 'da_to'), (42, -12, 'da_vua'), (42.2, 9.6, 'da_to'), (41.8, 1.2, 'da_vua'), (12.4, 26.4, 'da_vua'), (-13, 24.6, 'da_vua'), (-15.6, -23.4, 'da_nho'), (9.4, -23.5, 'da_nho_b'), (-13.6, -31.8, 'da_vua'), (6.4, -36.6, 'da_vua'), (-16, -45, 'da_to'), (-20, 26.6, 'da_nho'), (34.4, -23.4, 'da_nho'), (-32, -23.2, 'da_nho_b'), (38.6, 14.6, 'da_nho')): add(k, x, z)
for x, z, k in ((-40.4, 14.6, 'co_kho'), (-14.4, 18.6, 'co_kho_n'), (12.8, 11.6, 'co_kho_n'), (-16.6, 8.2, 'co_kho_n'), (-8.4, 26.4, 'co_kho'), (9.6, 27.4, 'co_kho_n'), (37.4, -16, 'co_kho'), (-37.6, -22.6, 'co_kho_n'), (40.6, -7.4, 'co_kho_n'), (-22.6, 21.6, 'co_kho'), (24.6, 21.4, 'co_kho_n'), (-43.6, -4.6, 'lieu_do'), (43.6, -16.6, 'lieu_do'), (-44, 8.4, 'lieu_do_n'), (43.8, 15.2, 'lieu_do_n')): add(k, x, z)
for x, z in ((2.2, -14.6), (-2.2, -11.6), (2.3, -20.4), (1.75, -26.2), (1.8, -29.6), (1.9, -34), (1.8, -38.4), (2.2, -43), (-9.6, -33.2), (-9.4, -41)): add('lau_n', x, z)
for x, z, k in ((-12.6, -36.8, 'co_kho'), (4.6, -31.8, 'co_kho_n'), (8.4, -34.6, 'co_kho'), (-10.6, -45, 'co_kho_n'), (6.8, -46, 'co_kho')): add(k, x, z)
for k, x, z in (('con_cat_1', -30, -44), ('con_cat_2', 28, -43), ('con_cat_3', 48, -48), ('con_cat_1', -54, -48), ('con_cat_1', -60, -20), ('con_cat_2', -58, 4), ('con_cat_1', -60, 28), ('con_cat_2', 64, -22), ('con_cat_1', 67, 4), ('con_cat_2', 65, 28), ('con_cat_2', -40, 42), ('con_cat_1', 34, 44)): add(k, x, z)
dung = {p[0] for p in P}
for k in list(MH): MH[k].save(OUT + f'{k}.obj') if k in dung else MH.pop(k)
at.im.save(OUT + 'bang_mau.png'); mesh = {k: RES + f'{k}.obj' for k in MH}; mesh |= {k: LC + v + '.obj' for k, v in (('lc_tuong', 'tuong_nam'), ('lc_co', 'cot_phuong'), ('lc_bui_1', 'bui_1'), ('lc_bui_2', 'bui_2'))}
HV = dict(lc_co=[(1.1, 1.1, 0, 0)], ghe=[(3.0, .9, 0, 0)], vo_to=[(1.9, 1.1, 0, 0)], vo_chong=[(1.7, 1.0, 0, 0)], xo=[(1.2, .9, 0, 0)], gia_nho=[(3.8, 1.2, 0, 0)], quay_nho=[(5.2, 1.3, 0, .1)], chau_lua=[(1.5, 1.4, 0, 0)], cot_co=[(1.1, 1.1, 0, 0)], cot_den=[(.9, .9, 0, 0)], cot_den_t=[(.9, .9, 0, 0)], lieu_do=[(1.6, 1.0, 0, 0)], da_to=[(2.6, 2.0, .3, 0)], da_vua=[(1.9, 1.5, .2, 0)], da_nho=[(1.2, 1.0, .1, 0)], **{f'kien_{i}': [(2.2, 1.2, 0, 0)] for i in range(len(KN))})
SP = (RX, -25.2); cay_ = [k for k in MH if k.startswith(('ho_duong', 'lieu', 'co_kho', 'lau'))]; mai_ = [k for k in MH if k.startswith('tan_') or k == 'mai_quay']; nha_ = [k for k in MH if k.startswith('nha_')]; da__ = [k for k in MH if k.startswith(('vach_', 'go_'))]
MAT = {'mat_cc': (RES + 'bang_mau.png', [k for k in MH if k not in cay_ + mai_ + nha_ + da__]), 'mat_cay': (RES + 'bang_mau.png', cay_), 'mat_cg': (RES + 'bang_mau.png', nha_), 'mat_mai': (RES + 'bang_mau.png', mai_), 'mat_vach': (RES + 'bang_mau.png', da__), 'mat_lc': (LC + 'bang_mau.png', ['lc_tuong', 'lc_co', 'lc_bui_1', 'lc_bui_2'])}
TEP = OUT + 'oc_dao_tran.tscn'; n = viet_canh(G, 'OcDaoTran', RES + 'nen.png', W0, D0, spawn=SP, gioi_min=(-40.5, -29.2), gioi_max=(40.5, 28.6), quai=False, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=MAT, hop_va_cham=HV, den=(), out=TEP)

# ======================== cảnh ========================
c = open(TEP, encoding='utf8').read(); ER, SR_, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
for s_, i_ in (('nguoi_cho', 's_nguoi'), ('cong_canh', 's_cong'), ('do_hoa_nhe', 's_nhe'), ('loi_dan', 's_dan'), ('mat_cao', 's_cao'), ('gio_bien', 's_gio'), ('gio_cat', 's_cat'), ('hinh_dong', 's_dong'), ('lua_chay', 's_lua'), ('cat_dinh_con', 's_dinh')): ext('Script', f'res://canh/{s_}.gd', i_)
ext('Shader', 'res://canh/khong_khi/vet_gio.gdshader', 'sh_vet'); la_ho_duong(OUT + 'la_ho_duong.png'); ext('Texture2D', RES + 'la_ho_duong.png', 't_la'); ext('Shader', 'res://canh/khong_khi/nuoc_gieng.gdshader', 'sh_nuoc')
ext('Texture2D', RES + 'lac_da_tui.png', 't_ld'); ext('Texture2D', 'res://canh/moc/cho_thao_duoc/cho_tho.png', 't_cho')
for k, bk in (('mat_cg', 2.8), ('mat_cay', 3.8), ('mat_mai', 4.2), ('mat_vach', 2.6)): i_ = c.index(f'id="{k}"'); j_ = c.index('ban_kinh = 1.9', i_); c = c[:j_] + f'ban_kinh = {bk}' + c[j_ + 14:]
LD = (-15.6, -3.6); R2(LD[0] - 2.3, LD[0] + 2.3, LD[1] - .7, LD[1] + .7); R2(16.4, 19.6, 17.3, 18.7)
N_.append('[node name="Ranh" type="StaticBody3D" parent="."]')
for i, (w, d, x_, z_, q) in enumerate(RANH): SR_.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, 8, {d:.2f})'); N_.append(f'[node name="Ranh{i}" type="CollisionShape3D" parent="Ranh"]{NL}position = Vector3({x_:.2f}, 2, {z_:.2f}){NL}shape = SubResource("ranh_{i}")')
# ---- mặt nước: bể, mương, hồ ----
for ten, w, d, x, y, z, f in (('Be', LONG[1] - LONG[0] + .1, LONG[3] - LONG[2] + .1, 0, YN, (LONG[2] + LONG[3]) / 2, anh_mang), ('Muong', 2.12, 14.6, 0, YN + .02, -14.7, anh_mang), ('Hep', .88, 39.4, 0, .06, -41.8, anh_hep)):
    w, d = f(f'nuoc_{ten.lower()}.png', w, d); ext('Texture2D', RES + f'nuoc_{ten.lower()}.png', f't_n{ten}'); SR_.append(f'[sub_resource type="ShaderMaterial" id="m_n{ten}"]{NL}shader = ExtResource("sh_nuoc"){NL}shader_parameter/anh = ExtResource("t_n{ten}")'); SR_.append(f'[sub_resource type="PlaneMesh" id="q_n{ten}"]{NL}material = SubResource("m_n{ten}"){NL}size = Vector2({w:g}, {d:g})')
    N_.append(f'[node name="Nuoc{ten}" type="MeshInstance3D" parent="."]{NL}position = Vector3({x:g}, {y:g}, {z:g}){NL}cast_shadow = 0{NL}mesh = SubResource("q_n{ten}")')
V2_ = lambda *q: 'Rect2(' + ', '.join(f'{v:g}' for v in q) + ')'
N_.append(f'[node name="BacBe" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}mat = {V2_(-1.62, .1, 3.24, 1.5)}{NL}cao = {HB}{NL}bac = Array[Rect2]([{V2_(-1.62, 1.6, 3.24, 1.6)}]){NL}phia_thap = PackedStringArray("nam")')
N_.append(f'[node name="PhienDa" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}mat = {V2_(-2.2, CAU - 1, 4.4, 2)}{NL}cao = 0.42{NL}bac = Array[Rect2]([{V2_(-2.9, CAU - 1, .7, 2)}, {V2_(2.2, CAU - 1, .7, 2)}]){NL}phia_thap = PackedStringArray("tay", "dong")')
for i, (x, z) in enumerate(CHAU): N_.append(f'[node name="Lua{i}" type="Node3D" parent="."]{NL}position = Vector3({x}, 2.05, {z}){NL}script = ExtResource("s_lua"){NL}co = 1.25{NL}nang_den = 0.8{NL}tam_den = 4.8')
N_.append(f'[node name="LacDaChoNuoc" type="Node3D" parent="."]{NL}position = Vector3({LD[0]}, 0, {LD[1] + .5}){NL}script = ExtResource("s_dong"){NL}anh = ExtResource("t_ld"){NL}so_khung = 8{NL}fps = 3.0{NL}ti = 0.66{NL}bong = true')
N_.append(f'[node name="ChoNgu" type="Node3D" parent="."]{NL}position = Vector3(18, 0.04, 18.3){NL}script = ExtResource("s_dong"){NL}anh = ExtResource("t_cho"){NL}so_khung = 8{NL}fps = 3.0{NL}bong = true{NL}ti = 0.72')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_vet"]{NL}shader = ExtResource("sh_vet"){NL}shader_parameter/mau = Vector3(1.0, 0.93, 0.74)'); N_.append(f'[node name="Gio" type="Node3D" parent="."]{NL}script = ExtResource("s_gio"){NL}chat = SubResource("m_vet")'); N_.append(f'[node name="GioCat" type="Node3D" parent="."]{NL}script = ExtResource("s_cat")')
for i, (x, y, z, d) in enumerate(((-30, 6.0, -44, 11), (28, 4.3, -43, 8))): N_.append(f'[node name="CatDinh{i}" type="Node3D" parent="."]{NL}position = Vector3({x}, {y}, {z}){NL}script = ExtResource("s_dinh"){NL}dai = {d}')
# ---- người ----
def RG(v, n_, h='xuong', them=''): return f'rieng = {v}\nhuong_dung = "{h}"\nnhip = {n_}' + them
def DUNG(h, t=''): return f'rieng = 0.0\nhuong_dung = "{h}"' + t
v_ = lambda x, z: (x, 0., z); BE_ = '\nco = 0.78'
NGUOI = [('TruongTranOcDao', 'truong_lang', v_(9.6, -4.6), RG(.3, 6.0)), ('DatLacDaOcDao', 'dat_lac_da', v_(-19.2, -2.2), RG(.25, 5.0)), ('BaPhoiNho', 'ba_nhat_ca', v_(22.4, -11.6), RG(.0, 5.0)), ('NguoiTrongDua', 'trong_cay', v_(-31.4, 13.0), RG(.55, 5.0)), ('BaCuOcDao', 'ba_gia_ngoi', v_(-15.0, -14.7), RG(.3, 5.0)), ('ChuNhaBanNho', 'ban_qua', v_(24.0, 13.2), RG(.4, 6.0)),
         ('NguoiTiaNho', 'tuoi_cay', v_(-28.4, -15.4), RG(.6, 6.0)), ('ThoXayTran', 'xay_ke', v_(-22.6, 2.6), RG(.3, 6.0)), ('NguoiCatLau', 'cat_say', v_(3.4, -20.2), RG(.3, 6.0)), ('LinhGacOcDao', 'linh_thanh', v_(7.4, 24.0), RG(.2, 6.0)), ('KhachNghiChan', 'dan_duong', v_(14.4, 5.4), RG(.3, 5.0)), ('ChauMuaNho', 'tre_trai', v_(26.0, 16.0), DUNG('len', BE_)),
         ('GanhNuocOcDao', 'ganh_nuoc', [(-9.6, -1.6, 2, 'phai'), (-7.0, 3.2, 0, ''), (-1.0, 4.4, 4, 'len'), (-7.0, 3.4, 0, ''), (-12.0, .4, 0, ''), (-21.0, 1.6, 0, ''), (-31.4, 1.9, 4, 'len'), (-21.0, 1.6, 0, ''), (-12.0, .4, 0, '')], 'toc = 1.2'),
         ('TreConOcDao', 'tre_con', [(-7.6, 11, 1, 'phai'), (-3.0, 13.6, 0, ''), (3.2, 12.0, 1, 'trai'), (3.6, 7.0, 0, ''), (-2.0, 6.6, 2, 'xuong'), (-5.0, 7.6, 0, '')], 'toc = 2.3' + BE_),
         ('BeDuoiTheo', 'tre_trai', [(-4.0, 12.4, 1, 'phai'), (1.6, 13.2, 0, ''), (4.4, 9.4, 1, 'trai'), (1.0, 6.2, 0, ''), (-3.6, 7.0, 1, 'xuong')], 'toc = 2.15' + BE_),
         ('DanTranOcDao', 'ban_nam', [(26.4, .8, 4, 'len'), (17.0, 1.6, 0, ''), (8.2, 1.2, 0, ''), (8.2, 8.0, 0, ''), (4.0, 15.6, 0, ''), (17.0, 15.8, 0, ''), (22.6, 16.2, 4, 'len'), (17.0, 15.8, 0, ''), (4.0, 15.6, 0, ''), (8.2, 8.0, 0, ''), (8.2, 1.2, 0, ''), (17.0, 1.6, 0, '')], 'toc = 1.15'),
         ('CoGaiOcDao', 'ban_nu', [(-26.4, -11.4, 3, 'len'), (-14.0, -11.0, 0, ''), (-7.8, -9.6, 0, ''), (-3.4, -12.0, 0, ''), (-3.4, -18.4, 0, ''), (3.4, -18.4, 2, 'trai'), (3.4, -12.0, 0, ''), (7.6, -9.4, 0, ''), (13.4, -11.2, 0, ''), (19.8, -11.0, 3, 'phai'), (13.4, -11.2, 0, ''), (7.6, -9.4, 0, ''), (7.2, 4.4, 0, ''), (-7.4, 4.4, 0, ''), (-7.6, -9.4, 0, ''), (-14.0, -11.0, 0, '')], 'toc = 1.2'),
         ('PhuGanhNho', 'phu_ganh', [(29.4, -11.2, 3, 'len'), (13.0, -11.0, 0, ''), (8.0, -10.6, 0, ''), (8.0, 3.8, 0, ''), (2.0, 6.0, 0, ''), (2.2, 24.6, 3, 'xuong'), (2.0, 6.0, 0, ''), (8.0, 3.8, 0, ''), (8.0, -10.6, 0, ''), (13.0, -11.0, 0, '')], 'toc = 1.25')]
def v3(ds): return 'PackedVector3Array(' + ', '.join(f'{x:g}, 0, {z:g}' for x, z in ds) + ')'
def cham(x, z, t=.32): return [k for k, a, y, b, q in P if any(abs(x - a - h[2]) < h[0] / 2 + t and abs(z - b - h[3]) < h[1] / 2 + t for h in HV.get(k, []))] + [f'ranh{i}' for i, (w, d, a, b, q) in enumerate(RANH) if abs(x - a) < w / 2 + t and abs(z - b) < d / 2 + t]
XA = dict(ChuNhaBanNho=1.6)
for ten, a_, cho, them in NGUOI:
    diem = [cho[::2]] if isinstance(cho, tuple) else [d[:2] for d in cho]; diem = diem if len(diem) == 1 else [tuple(np.array(a) + (np.array(b) - a) * t) for a, b in zip(diem, diem[1:] + diem[:1]) for t in np.linspace(0, 1, 40, endpoint=False)]
    for p_ in diem:
        if cham(*p_): print('NGUOI DUNG TREN VAT', ten, np.round(p_, 1), cham(*p_)); break
    if not any(f'"n_{a_}"' in e for e in ER): ext('Texture2D', f'res://canh/nguoi/{a_}.png', f'n_{a_}'); ext('Texture2D', f'res://canh/nguoi/{a_}_khoi.png', f'k_{a_}')
    vt = (f'position = Vector3({cho[0]:g}, {cho[1]:g}, {cho[2]:g}){NL}' if isinstance(cho, tuple) else f'duong = {v3([d[:2] for d in cho])}{NL}dung_tai = PackedFloat32Array({", ".join(str(d[2]) for d in cho)}){NL}nhin_tai = PackedStringArray({", ".join(chr(34) + d[3] + chr(34) for d in cho)}){NL}')
    N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_nguoi"){NL}{vt}anh = ExtResource("n_{a_}"){NL}khoi = ExtResource("k_{a_}"){NL}{them}{NL}xa_them = {XA.get(ten, 0)}')
N_.append(f'[node name="LoiDan" type="Node" parent="."]{NL}script = ExtResource("s_dan"){NL}chu = "Ốc Đảo trấn. Nước ngầm từ Lục Châu chảy về đây, nhà nào cũng có một giàn nho."')
# ---- cổng ----
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, x_, z_, w, d, lx, kh, them in (('Bac', RX, -28.6, 5.6, 1.0, 0, 'toi = "res://canh/hoa/luc_chau/luc_chau.tscn"\ncong_den = "Nam"', 'vao = Vector3(0, 0, 3.4)\nhuong_vao = "xuong"'), ('Nam', 0, 28.0, 11.0, 1.0, 0, 'khoa = "Đường xuống Trạm Lạc Đà chưa mở."', 'vao = Vector3(0, 0, -4)\nhuong_vao = "len"')):
    SR_.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 5, {d})'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_:g}, 0, {z_:g}){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{kh}{NL}{them}'); N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3({lx:g}, 0.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR_) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.96, 0.80, 0.54, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.98, 0.83, 0.58, 1)'), ('light_color = Color(1, 0.92, 0.78, 1)', 'light_color = Color(1, 0.90, 0.78, 1)'), ('rotation_degrees = Vector3(-48, -35, 0)', 'rotation_degrees = Vector3(-46, 38, 0)'),
               ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 62.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 80.0'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.03'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\nanh_hoa = ExtResource("t_la")\ncay_roi = PackedStringArray("ho_duong")\nco_buom = false\n\n[node name="ChienDau"')): sua(a_, b_)
open(TEP, 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat; bang mau', at.cur, 'ranh', len(RANH), 'nguoi', len(NGUOI), 'tam giac', sum(len(MH[p[0]].v) // 3 for p in P if p[0] in MH), {k: len(m.v) // 3 for k, m in MH.items() if len(m.v) > 12000})
