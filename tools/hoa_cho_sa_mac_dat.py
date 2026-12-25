# Phần hai của tools/hoa_cho_sa_mac.py (chạy từ tệp đó): đặt vật, va chạm, người, đoàn buôn, nước, gió, cổng.
P = []
def add(k, x, z, y=0., q=0.): P.append((k, x, y, z, q))
for k in ('tuong_bac', 'tuong_tay', 'thap', 'cong_bac', 'mai_cong_bac', 'cong_tay', 'mai_cong_tay', 'canh_cong0', 'canh_cong1', 'canh_cong2', 'canh_cong3', 'mang'): add(k, 0, 0)
for t, (x, z, w) in SAP.items(): add('sap_' + t, x, z); add('mai_sap_' + t, x, z)
add('rem_nho', SAP['dua'][0], SAP['dua'][1])
# ---- sân lạc đà ----
add('rao_dai', -32.6, 6.9); add('rao_ngan', -33.4, -14.6); add('yen_1', -29.2, 21.2); add('yen_2', -24.4, 21.4)
for k, x, z in (('kien_0', -37.4, 21.6), ('kien_1', -35.2, 22.6), ('kien_2', -20.6, -12.6), ('kien_1', -18.6, -11.5), ('kien_3', -22.2, -11.2), ('vo_to', -37.6, -6.9), ('xo', -35.2, -6.9), ('vo_chong', -17.2, 7.6), ('xo', -19.6, 9.9), ('bao_1', -16.8, 21.6)):
    if k in MH: add(k, x, z)
# ---- đèn, cờ, cây ----
for x, z, q in ((-15.6, -6.9, 0), (-15.6, 7.0, 0), (17.7, -6.9, 0), (22.0, 7.4, 0), (36.4, -7.2, 180), (36.4, 7.2, 180)): add('cot_den_t' if q else 'cot_den', x, z)
for x, z in ((-15.2, -17.4), (-2.8, -17.4), (-38.4, 8.0), (-13.4, 12.6), (17.6, 13.6), (-38.4, -8.4)): add('cot_co', x, z)
add('ho_duong', -34.0, -16.4); add('ho_duong_g', -24.6, -16.4); add('ho_duong_g', 38.2, -17.0); add('lieu_do_n', -38.0, -11.6); add('lieu_do_n', 38.4, -9.6); add('co_kho_n', -19.4, -17.0)
for x, z, k in ((37.4, 10.4, 'lieu_do_n'), (-14.0, 22.6, 'lieu_do_n'), (33.6, 21.6, 'lieu_do')): add('bon_vuong', x, z); add(k, x, z, .36)
add('vo_chong', 19.2, 17.0); add('vo_to', 31.6, 16.0); add('vo_chong', 17.6, -12.0); add('bao_1', -10.6, 17.2); add('vo_to', 38.0, -13.0); add('vo_chong', 28.2, -12.4)
# ---- phố đông, nhà nam, ngoài thành ----
add('nha_dong', 45.8, -6.2); add('nha_c', 44.4, -14.0); add('nha_b', 45.4, -21.0); add('nha_dong2', 45.4, 12.2); add('nha_dong', 46.2, 19.6); add('nha_a', 45.4, 27.4); add('nha_b', 55.6, -7.0); add('nha_a', 58.6, 13.0); add('nha_d', 54.0, -15.0); add('nha_c', 56, 22)
for x, z, k in ((-36.4, 31.4, 'nha_thap'), (-24.4, 30.9, 'nha_thap2'), (-13.6, 31.2, 'nha_thap'), (.6, 30.8, 'nha_thap2'), (12.6, 31.4, 'nha_thap'), (25.0, 30.6, 'nha_thap2'), (36.2, 31.4, 'nha_thap'), (-30, 39.4, 'nha_c'), (-18, 39.8, 'nha_thap'), (-6, 39.2, 'nha_b'), (6.4, 39.6, 'nha_thap'), (19, 39.4, 'nha_c'), (31, 39.8, 'nha_thap'), (43, 39.2, 'nha_b')): add(k, x, z)
for k, x, z in (('ho_duong', -19.2, 35.4), ('ho_duong_g', 7.0, 35.4), ('ho_duong', 41.6, 35.4), ('lieu_do', -5.4, 29.4), ('lieu_do', 19.2, 29.6), ('co_kho', -30.4, 28.4)): add(k, x, z)
for x, z, k in ((-39.0, 27.6, 'vo_chong'), (-33.6, 28.0, 'xo'), (-15.6, 27.8, 'vo_to'), (-11.0, 28.0, 'vo_chong'), (10.4, 28.2, 'vo_to'), (15.2, 27.8, 'xo'), (34.0, 28.2, 'vo_chong'), (39.2, 28.0, 'vo_to')): add(k, x, z, 2.86)                      # vò phơi trên mái
for k, x, z, q in (('con_cat_1', -34, -34, 0), ('con_cat_2', 14, -33.4, 0), ('con_cat_3', 40, -41, 0), ('con_cat_3', -8, -50, 0), ('con_cat_1', 16, -47, 0), ('con_cat_2', -30, -45, 0), ('con_cat_3', -56, -46, 0), ('con_cat_1', 62, -34, 0), ('con_cat_2', -60, -22, 0), ('con_cat_1', -62, 20, 0), ('con_cat_2', -56, 36, 0)): add(k, x, z, 0, q)
for k, x, z in (('co_kho', -14.6, -26.4), ('co_gai', -3.6, -27.8), ('co_kho_n', 4.6, -25.8), ('da_do', -20.6, -28.4), ('da_do_n', -2.8, -31.6), ('co_gai', 27, -27), ('co_kho', -47.4, -8.6), ('da_do', -50.6, 9.0), ('co_gai', -47.8, 8.2), ('co_kho_n', -53, -9.6), ('lieu_do', -48.6, -14.4), ('lieu_do', -16.8, -33.6)): add(k, x, z)
dung = {p[0] for p in P}
for k in list(MH): MH[k].save(OUT + f'{k}.obj') if k in dung else MH.pop(k)
at.im.save(OUT + 'bang_mau.png'); mesh = {k: RES + f'{k}.obj' for k in MH}
HV = dict(cot_co=[(1.0, 1.0, 0, 0)], cot_den=[(.9, .9, 0, 0)], cot_den_t=[(.9, .9, 0, 0)], bon_vuong=[(2.3, 1.8, 0, 0)], vo_to=[(2.0, 1.1, 0, 0)], vo_chong=[(1.9, 1.0, 0, 0)], xo=[(1.2, .9, 0, 0)], ho_duong=[(1.5, 1.2, 0, 0)], ho_duong_g=[(1.3, 1.0, 0, 0)], da_do=[(1.9, 1.0, 0, 0)], lieu_do=[(1.6, 1.0, 0, 0)], lieu_do_n=[(1.1, .8, 0, 0)],
          rao_dai=[(8.2, .5, 0, 0)], rao_ngan=[(5.8, .5, 0, 0)], yen_1=[(3.0, 1.1, 0, 0)], yen_2=[(3.0, 1.1, 0, 0)], bao_1=[(2.2, 1.3, 0, 0)], **{f'kien_{i}': [(2.4, 1.4, 0, 0)] for i in range(len(KN))})
SP = (33.0, 0.); cay_ = [k for k in MH if k.startswith(('ho_duong', 'lieu', 'co_kho', 'co_gai')) or k == 'rem_nho']; mai_ = [k for k in MH if k.startswith('mai_sap')]; mai2_ = ['mai_cong_bac', 'mai_cong_tay']
nha_ = [k for k in MH if k.startswith(('tuong', 'thap', 'cong_', 'canh_cong', 'sap_', 'nha_'))]
MAT = {'mat_cc': (RES + 'bang_mau.png', [k for k in MH if k not in cay_ + mai_ + mai2_ + nha_]), 'mat_cay': (RES + 'bang_mau.png', cay_), 'mat_cg': (RES + 'bang_mau.png', nha_), 'mat_mai': (RES + 'bang_mau.png', mai_), 'mat_mai2': (RES + 'bang_mau.png', mai2_)}
TEP = OUT + 'cho_sa_mac.tscn'; n = viet_canh(G, 'ChoSaMac', RES + 'nen.png', W0, D0, spawn=SP, gioi_min=(-41.4, -30.6), gioi_max=(41.6, 24.8), quai=False, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=MAT, hop_va_cham=HV, den=(), out=TEP)

# ======================== cảnh ========================
c = open(TEP, encoding='utf8').read(); ER, SR_, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
for s_, i_ in (('nguoi_cho', 's_nguoi'), ('cong_canh', 's_cong'), ('do_hoa_nhe', 's_nhe'), ('loi_dan', 's_dan'), ('mat_cao', 's_cao'), ('gio_bien', 's_gio'), ('gio_cat', 's_cat'), ('hinh_dong', 's_dong'), ('doan_buon', 's_doan'), ('cat_dinh_con', 's_dinh')): ext('Script', f'res://canh/{s_}.gd', i_)
ext('Shader', 'res://canh/khong_khi/vet_gio.gdshader', 'sh_vet'); la_ho_duong(OUT + 'la_ho_duong.png'); ext('Texture2D', RES + 'la_ho_duong.png', 't_la'); ext('Shader', 'res://canh/khong_khi/nuoc_gieng.gdshader', 'sh_nuoc')


def bang_dong(tep, ks, day=None):                                                          # xếp 8 khung ngang, cắt chung một khung cho khỏi giật
    b = [k.getbbox() for k in ks]; x0, y0, x1, y1 = min(q[0] for q in b), min(q[1] for q in b), max(q[2] for q in b), max(q[3] for q in b); w, h = x1 - x0 + 4, y1 - y0 + 2
    o = Image.new('RGBA', (w * 8, h)); [o.paste(k.crop((x0 - 2, y0 - 2, x1 + 2, y1)), (i * w, 0)) for i, k in enumerate(ks[:8])]; o.save(OUT + tep); return w, h


AID = AI10 + 'dong/'; dg = lambda t: [Image.open(f'{AID}{t}_{i}.png').convert('RGBA') for i in range(1, 9)]
print('lac da', bang_dong('lac_da_di.png', dg('lac_da_dung')), bang_dong('lac_da_uong.png', dg('lac_da_uong')), bang_dong('lac_da_nam.png', [Image.open(G + f'/gen_ai/ban_do/hoa/pho_da_do/ai/lac_da_{i + 1}.png').convert('RGBA') for i in range(8)]))
for t in ('di', 'uong', 'nam'): ext('Texture2D', RES + f'lac_da_{t}.png', 't_ld_' + t)
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
for k, bk in (('mat_cg', 2.8), ('mat_cay', 3.8), ('mat_mai', 4.4), ('mat_mai2', 5.6)): i_ = c.index(f'id="{k}"'); j_ = c.index('ban_kinh = 1.9', i_); c = c[:j_] + f'ban_kinh = {bk}' + c[j_ + 14:]
RANH = []
def R2(x0, x1, z0, z1, q=0.): RANH.append((x1 - x0, z1 - z0, (x0 + x1) / 2, (z0 + z1) / 2, q))
R2(-44, CGX - 3.4, -22.4, -19.0); R2(CGX + 3.4, 44, -22.4, -19.0); R2(-44, -38.0, -23.5, -17.3); R2(-44, -39.8, -19, -3.4); R2(-44, -39.8, 3.4, 27)
for e in (-1, 1): R2(*sorted((CGX + e * 3.4, CGX + e * 5.8)), -23.0, -18.4); R2(-44, -39.2, *sorted((e * 3.4, e * 5.8))); R2(*sorted((CGX + e * 3.6, CGX + e * 5.0)), -32, -22)
R2(39.6, 53, -28, -6.0); R2(39.6, 53, 6.0, 27); R2(-44, 44, 24.9, 27)
for t, (x, z, w) in SAP.items(): R2(x - w - .25, x + w + .25, z - 2.5, z + (2.5 if t == 'lua' else 1.95 if t != 'tham' else 1.6))
R2(SAP['dua'][0] - 4.0, SAP['dua'][0] - 2.3, SAP['dua'][1] + 1.9, SAP['dua'][1] + 3.0); R2(SAP['den'][0] + 2.4, SAP['den'][0] + 3.7, SAP['den'][1] + 1.9, SAP['den'][1] + 2.6)
for x0, x1, z0, z1 in MANG: R2(x0, x1, z0, z1)
LDN = [(-34.6, 10.6, False, 3.3), (-34.0, 16.4, True, 3.0), (-23.4, 14.6, False, 2.8)]          # lạc đà nằm: x, z, quay phải, nhịp
LDU = [(-28.6, -8.7, False, 5.0), (-26.8, 8.1, True, 4.4)]                                     # lạc đà uống nước ở đầu máng
for x, z, *_ in LDN: R2(x - 2.2, x + 2.2, z - .6, z + .6)
for x, z, *_ in LDU: R2(x - 1.9, x + 1.9, z - .5, z + .5)
N_.append('[node name="Ranh" type="StaticBody3D" parent="."]')
for i, (w, d, x_, z_, q) in enumerate(RANH): SR_.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, 8, {d:.2f})'); N_.append(f'[node name="Ranh{i}" type="CollisionShape3D" parent="Ranh"]{NL}position = Vector3({x_:.2f}, 2, {z_:.2f}){NL}rotation_degrees = Vector3(0, {q:.1f}, 0){NL}shape = SubResource("ranh_{i}")')
# ---- nước máng, lạc đà, gió, cát ----
for i, (x0, x1, z0, z1) in enumerate(MANG):
    w, d = anh_mang(f'nuoc_mang{i}.png', x1 - x0 - .6, z1 - z0 - .6); ext('Texture2D', RES + f'nuoc_mang{i}.png', f't_nm{i}')
    SR_.append(f'[sub_resource type="ShaderMaterial" id="m_nuoc{i}"]{NL}shader = ExtResource("sh_nuoc"){NL}shader_parameter/anh = ExtResource("t_nm{i}")'); SR_.append(f'[sub_resource type="PlaneMesh" id="q_nuoc{i}"]{NL}material = SubResource("m_nuoc{i}"){NL}size = Vector2({w:g}, {d:g})'); N_.append(f'[node name="NuocMang{i}" type="MeshInstance3D" parent="."]{NL}position = Vector3({(x0 + x1) / 2:g}, 0.24, {(z0 + z1) / 2:g}){NL}cast_shadow = 0{NL}mesh = SubResource("q_nuoc{i}")')
for t, ds, ti in (('nam', LDN, .62), ('uong', LDU, .66)):
    for i, (x, z, lat, f) in enumerate(ds): N_.append(f'[node name="LacDa{t.capitalize()}{i}" type="Node3D" parent="."]{NL}position = Vector3({x}, 0, {z}){NL}script = ExtResource("s_dong"){NL}anh = ExtResource("t_ld_{t}"){NL}so_khung = 8{NL}fps = {f}{NL}ti = {ti}{NL}lat = {str(lat).lower()}{NL}bong = true')
N_.append(f'[node name="LacDaDoanBuon" type="Node3D" parent="." node_paths=PackedStringArray("nguoi")]{NL}script = ExtResource("s_doan"){NL}nguoi = NodePath("../DatLacDa"){NL}anh = ExtResource("t_ld_di")')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_vet"]{NL}shader = ExtResource("sh_vet"){NL}shader_parameter/mau = Vector3(1.0, 0.93, 0.74)'); N_.append(f'[node name="Gio" type="Node3D" parent="."]{NL}script = ExtResource("s_gio"){NL}chat = SubResource("m_vet")'); N_.append(f'[node name="GioCat" type="Node3D" parent="."]{NL}script = ExtResource("s_cat")')
for i, (x, y, z, d) in enumerate(((-34, 6.0, -34, 11), (14, 4.3, -33.4, 8), (40, 8.0, -41, 14), (-8, 8.0, -50, 14))): N_.append(f'[node name="CatDinh{i}" type="Node3D" parent="."]{NL}position = Vector3({x}, {y}, {z}){NL}script = ExtResource("s_dinh"){NL}dai = {d}')
# ---- người ----
DX = 'huong_dung = "xuong"'; RG = lambda v, n_: f'rieng = {v}\n{DX}\nnhip = {n_}'; DUNG = lambda h: f'rieng = 0.0\nhuong_dung = "{h}"'
S_ = lambda t, dx, dz: (SAP[t][0] + dx, 0, SAP[t][1] + dz)
NGUOI = [('BanThamCho', 'ban_tham', S_('tham', 1.9, .75), RG(.6, 5.0)), ('XemTham', 'tieu_thu', (-3.6, 0, -10.4), DUNG('phai')), ('XayGiaVi', 'xay_gia_vi', S_('gia_vi', 1.75, .15), RG(.8, 8.0)), ('LauDen', 'lau_den', S_('den', .1, .15), RG(.7, 6.0)),
         ('BanDaoGam', 'ban_nam', S_('dao', 0, .15), RG(.3, 6.0)), ('DeTuTieuMuaDao', 'de_tu_tieu', (30.8, 0, -10.8), DUNG('len')),
         ('BanLua', 'ban_lua', S_('lua', -.25, 1.6), RG(.6, 5.0)), ('BaMacCaLua', 'ba_gia', (-8.4, 0, 18.1), DUNG('len')), ('BanDuaNho', 'ban_qua', S_('dua', 0, .15), RG(.4, 6.0)), ('BeThemDua', 'tre_con', (5.2, 0, 18.0), DUNG('phai') + '\nco = 0.78'),
         ('BanNuocCho', 'ban_nuoc', S_('nuoc', .9, .15), RG(.45, 6.0)), ('LinhCanhNuoc', 'linh_thanh', (31.2, 0, 17.8), DUNG('xuong')),
         ('LinhTuanCho', 'linh_thanh', [(35.0, 2.0, 4, 'trai'), (22.4, 1.6, 0, ''), (22.0, -8.4, 4, 'len'), (4.0, -7.8, 0, ''), (-8.8, -8.0, 0, ''), (-9.0, -16.0, 5, 'xuong'), (-8.8, -8.0, 0, ''), (4.0, -7.8, 0, ''), (22.0, -8.4, 0, ''), (22.4, 1.6, 0, '')], 'toc = 1.25'),
         ('DatLacDa', 'dat_lac_da', [(-58.0, -2.7, 0, ''), (-6.0, -2.7, 4, 'len'), (58.0, -2.7, 0, '')], 'toc = 1.15\nhay_dung = 0.0'), ('CoiLacDa', 'phu_ganh', (-28.2, 0, 14.0), DUNG('trai')), ('NguoiDoanBuon', 'tho_day', (-20.2, 0, -9.2), RG(0.0, 6.0)),
         ('ThuSinhCho', 'thu_sinh', (15.0, 0, 6.6), DUNG('xuong')), ('CoDaoCho', 'ban_nu', [(-13.0, 9.6, 3, 'phai'), (.4, 9.4, 0, ''), (15.2, 10.0, 0, ''), (15.4, 19.4, 3, 'phai'), (10.0, 19.6, 0, ''), (-13.4, 19.8, 2, 'len')], 'toc = 1.2')]
def v3(ds): return 'PackedVector3Array(' + ', '.join(f'{x:g}, 0, {z:g}' for x, z in ds) + ')'
XA = dict(BanThamCho=1.2, XayGiaVi=1.4, LauDen=1.4, BanDaoGam=1.4, BanLua=1.2, BanDuaNho=1.4, BanNuocCho=1.4)
for ten, a_, cho, them in NGUOI:
    if not any(f'"n_{a_}"' in e for e in ER): ext('Texture2D', f'res://canh/nguoi/{a_}.png', f'n_{a_}'); ext('Texture2D', f'res://canh/nguoi/{a_}_khoi.png', f'k_{a_}')
    vt = (f'position = Vector3({cho[0]:g}, {cho[1]:g}, {cho[2]:g}){NL}' if isinstance(cho, tuple) else (f'position = Vector3({cho[0][0]:g}, 0, {cho[0][1]:g}){NL}' if ten == 'DatLacDa' else '') + f'duong = {v3([d[:2] for d in cho])}{NL}dung_tai = PackedFloat32Array({", ".join(str(d[2]) for d in cho)}){NL}nhin_tai = PackedStringArray({", ".join(chr(34) + d[3] + chr(34) for d in cho)}){NL}')
    N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_nguoi"){NL}{vt}anh = ExtResource("n_{a_}"){NL}khoi = ExtResource("k_{a_}"){NL}{them}{NL}xa_them = {XA.get(ten, 0)}')
N_.append(f'[node name="LoiDan" type="Node" parent="."]{NL}script = ExtResource("s_dan"){NL}chu = "Chợ Sa Mạc, Xích Thành. Đoàn buôn nào qua sa mạc cũng dừng ở đây."')
# ---- cổng ----
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, x_, z_, w, d, kh, them in (('Dong', 41.2, 0, 1.0, 10.0, 'toi = "res://canh/hoa/pho_da_do/pho_da_do.tscn"\ncong_den = "Tay"', 'vao = Vector3(-4.4, 0, 0)\nhuong_vao = "trai"'), ('Tay', -41.0, 0, 1.0, 7.4, 'khoa = "Đường ra Trạm Lạc Đà chưa mở."', 'vao = Vector3(4.4, 0, 0)\nhuong_vao = "phai"'),
                                   ('Bac', CGX, -29.8, 8.0, 1.0, 'toi = "res://canh/hoa/hoang_sa/hoang_sa.tscn"\ncong_den = "Nam"', 'vao = Vector3(0, 0, 4.4)\nhuong_vao = "xuong"')):
    SR_.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 5, {d})'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_:g}, 0, {z_:g}){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{kh}{NL}{them}'); N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 0.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
ext('PackedScene', 'res://canh/hoa/hoang_sa/coc_dau_duong.tscn', 'coc_do'); N_.append('[node name="CocVaiDo" parent="." instance=ExtResource("coc_do")]')      # cọc vải đỏ dẫn ra Hoàng Sa (tools/hoa_hoang_sa_dat.py)
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR_) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.90, 0.78, 0.56, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.95, 0.84, 0.62, 1)'), ('light_color = Color(1, 0.92, 0.78, 1)', 'light_color = Color(1, 0.90, 0.72, 1)'),
               ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 62.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 80.0'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.03'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\nanh_hoa = ExtResource("t_la")\ncay_roi = PackedStringArray("ho_duong")\nco_buom = false\n\n[node name="ChienDau"')): sua(a_, b_)
open(TEP, 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat; atlas', at.cur, 'ranh', len(RANH), 'nguoi', len(NGUOI), 'tam giac', sum(len(MH[p[0]].v) // 3 for p in P), {k: len(m.v) // 3 for k, m in MH.items() if len(m.v) > 9000})
