# Phần cuối của tools/tho_hoang_cung.py (chạy từ tệp đó): đặt vật, va chạm, người, chim, khánh, hiệu ứng, cổng.
P = []
def add(k, x, z, y=0., q=0.): P.append((k, x, y, z, q))
for k in ('mat_doi', 'bo_dat', 'ruong_ke', 'bo_ruong', 'bac_da', 'tuong_cung', 'mai_tuong', 'san_dien', 'nen_dien', 'than_dien', 'mai_dien'): add(k, 0, 0)
for e in (-1, 1): add('ghe_da', e * GHX, GHZ, HN)
for e, t in ((-1, 'riu'), (1, 'dan')): [add(f'{k}_{t}', e * GCX, 0) for k in ('san', 'gian', 'mai')]
add('gia_riu', -31.2, 3.0, HB); add('gia_dan', 31.0, 3.0, HB); KHX, KHZ = 20.6, -14.6
add('dinh_ke', 0, 4.4); add('ke_gop', 5.5, 7.0); add('gia_khanh', KHX, KHZ)
for x, z in BON + [(-36.8, -18.8), (36.4, -18.8)]: add('bon_da', x, z); add('trac_bach_n' if z > 0 else 'trac_bach', x, z, .8)
for x, z in ((-22.2, -5.2), (-24.6, 1.0)): add('co_riu', x, z); add('co_dan', -x, z)
for e in (-1, 1): add('den_da', e * 5.6, 16.6); add('den_da', e * 5.6, -4.6)
for k, x, z in (('da_dung_1', -26.8, -19.4), ('da_dung_0', -31.8, -18.2), ('da_dung_2', -22.4, -15.8), ('da_dung_3', -18.6, -17.4), ('da_dung_3', -29.2, -15.4), ('da_nho', -24.6, -17.0), ('da_nho', -33.6, -15.6), ('da_nho', 27.6, -19.8), ('da_nho', 32.4, -9.4), ('da_nho', -31.2, -8.6), ('da_nho', 24.6, 17.0), ('da_nho', -23.6, 17.0)): add(k, x, z)
for k, x, z, y in (('co_lau', -34.6, -20.4, 0), ('co_lau_n', -29.4, -20.6, 0), ('co_lau', -23.8, -20.8, 0), ('co_lau_n', -20.2, -20.4, 0), ('co_lau', 25.2, -20.6, 0), ('co_lau_n', 28.8, -20.9, 0), ('co_lau', 33.0, -20.2, 0), ('co_lau_n', 17.6, -20.6, 0), ('co_lau', -37.6, -10.2, 0), ('co_lau', 37.4, -11.4, 0), ('co_lau_n', -37.8, -5.2, 0), ('co_lau_n', 37.8, -5.8, 0), ('co_kho', -25.4, -13.6, 0), ('co_kho_n', -30.4, -12.2, 0), ('co_kho', -20.2, -13.4, 0), ('co_kho_n', 25.6, -12.4, 0), ('co_kho', 30.2, -15.4, 0), ('co_kho_n', 17.0, -9.8, 0), ('co_kho', -17.0, -10.2, 0),
                   ('co_kho_n', -27.6, -4.4, 0), ('co_kho', 28.4, -4.6, 0), ('co_kho', -34.4, -4.0, 0), ('co_kho_n', 35.0, -3.9, 0), ('co_kho', -28., 8.4, 0), ('co_kho_n', 27.6, 8.3, 0), ('co_kho_n', -34.6, 8.5, 0), ('co_kho', 34.6, 8.4, 0), ('co_kho', -23.0, 15.4, 0), ('co_kho_n', 23.4, 15.2, 0), ('co_kho_n', -25.4, 11.0, 0), ('co_kho', 25.2, 11.6, 0),
                   ('co_kho', -6.0, 25.4, YR[0]), ('co_kho_n', 6.2, 25.3, YR[0]), ('co_kho_n', -5.8, 32.6, YR[1]), ('co_kho', 6.0, 32.5, YR[1]), ('co_lau_n', -5.9, 36.5, YR[2]), ('co_lau_n', 5.9, 38.2, YR[2]), ('co_kho', 5.6, 34.6, YR[2]), ('co_kho_n', -5.6, 40.4, YR[2]),
                   ('trac_bach', -44.6, -19., 0), ('trac_bach_n', -47.4, -14.6, 0), ('trac_bach', 45.0, -18., 0), ('trac_bach_n', 48.0, -13.2, 0), ('trac_bach', -45.2, -2., 0), ('trac_bach', 45.4, -1., 0), ('cay_hong', -50.6, -7., 0), ('cay_hong_n', 51., -6.4, 0), ('cay_hong_n', -53., 3.4, 0), ('cay_hong', 53.6, 4.4, 0), ('trac_bach', -58., -16., 0), ('trac_bach', 58.6, -15., 0), ('co_lau', -43.6, -9.6, 0), ('co_lau', 43.8, -8.6, 0), ('co_lau_n', -43.8, 3.4, 0), ('co_lau_n', 44., 4.2, 0), ('co_lau', -47.6, 6.6, 0), ('co_lau', 47.6, 7., 0)): add(k, x, z, y)
g = np.random.default_rng(26)
for i, x in enumerate(np.arange(-62, 63, 6.9)):                                              # đồi sau cung: trắc bách, hồng, cỏ lau xen nhau
    x_ = x + g.uniform(-1.6, 1.6); add(('trac_bach', 'trac_bach_n', 'cay_hong', 'trac_bach', 'cay_hong_n')[i % 5], x_, -29.4 - g.uniform(0, 3.), 2.4); add(('co_lau', 'co_lau_n')[i % 2], x_ + 2.4 + g.uniform(-.5, .5), -27.6 - g.uniform(0, 1.2), 2.4); add('co_kho', x_ - 2.2, -27.4, 2.4)
    if i % 2: add(('trac_bach', 'cay_hong')[i // 2 % 2], x_ + 3.2, -39.4 - g.uniform(0, 2), 5.4)
moc('dat'); KH_L = [f'khanh_{i}' for i in range(5)]; dung = {p[0] for p in P} | {'mat_san', *KH_L}
for k in list(MH): MH[k].save(OUT + f'{k}.obj') if k in dung else MH.pop(k)
at.im.save(OUT + 'bang_mau.png'); at2.im.save(OUT + 'bang_san.png'); san_ = ['mat_doi', 'san_dien', 'san_riu', 'san_dan']; mesh = {k: RES + f'{k}.obj' for k in MH if k not in KH_L}
HV = dict(ghe_da=[(2.5, 1.7, 0, -.1)], gia_riu=[(5.0, 1.3, 0, .1)], gia_dan=[(5.0, 1.5, 0, 0)], dinh_ke=[(6.3, 2.8, 0, 0), (5.0, 5.0, 0, 0), (2.8, 6.3, 0, 0)], ke_gop=[(3.5, 2.2, .4, .05)], gia_khanh=[(9.2, 1.5, 0, 0)], bon_da=[(3.5, 3.0, 0, 0)], co_riu=[(1.0, 1.0, 0, 0)], co_dan=[(1.0, 1.0, 0, 0)], den_da=[(1.1, 1.1, 0, 0)],
          da_dung_0=[(2.4, 1.4, 0, .4)], da_dung_1=[(2.6, 1.5, 0, .4)], da_dung_2=[(1.9, 1.2, 0, .3)], da_dung_3=[(1.3, .9, 0, .2)], da_nho=[(1.4, 1.0, .2, .1)])
SP = (0., 30.4); cay_ = [k for k in MH if k.startswith(('cay_', 'trac_', 'co_', 'ruong'))]; mai_ = ['mai_dien', 'mai_tuong']; tuong_ = ['than_dien', 'gian_riu', 'gian_dan', 'mai_riu', 'mai_dan', 'tuong_cung', 'bo_dat']
MAT = {'mat_cc': (RES + 'bang_mau.png', [k for k in MH if k not in cay_ + mai_ + tuong_ + san_ + ['mat_san'] + KH_L]), 'mat_bs': (RES + 'bang_san.png', san_), 'mat_cay': (RES + 'bang_mau.png', cay_), 'mat_cg': (RES + 'bang_mau.png', tuong_), 'mat_mai': (RES + 'bang_mau.png', mai_)}
TEP = OUT + 'hoang_tho_cung.tscn'; n = viet_canh(G, 'HoangThoCung', RES + 'nen.png', W0, D0, spawn=SP, gioi_min=(-39., -22.), gioi_max=(39., 34.4), quai=False, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=MAT, hop_va_cham=HV, den=(), out=TEP)
Image.open(G + '/canh/tho/cho_gom/chim_se.png').save(OUT + 'chim_se.png')

# ======================== cảnh ========================
c = open(TEP, encoding='utf8').read(); ER, SR_, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
for s_, i_ in (('nguoi_cho', 's_nguoi'), ('cong_canh', 's_cong'), ('do_hoa_nhe', 's_nhe'), ('loi_dan', 's_dan'), ('mat_cao', 's_cao'), ('gio_bien', 's_gio'), ('gio_cat', 's_cat'), ('khanh_da', 's_khanh'), ('chim_se', 's_se')): ext('Script', f'res://canh/{s_}.gd', i_)
ext('ArrayMesh', RES + 'mat_san.obj', 'm_nen'); [ext('ArrayMesh', RES + f'{k}.obj', f'm_{k}') for k in KH_L]; ext('Shader', 'res://canh/khong_khi/vet_gio.gdshader', 'sh_vet'); ext('Shader', 'res://canh/khong_khi/vong_ngan.gdshader', 'sh_vong'); la_ho_duong(OUT + 'la_vang.png'); ext('Texture2D', RES + 'la_vang.png', 't_la'); ext('Texture2D', RES + 'chim_se.png', 't_se')
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
for k, bk in (('mat_cg', 3.0), ('mat_cay', 3.4), ('mat_mai', 5.4)): i_ = c.index(f'id="{k}"'); j_ = c.index('ban_kinh = 1.9', i_); c = c[:j_] + f'ban_kinh = {bk}' + c[j_ + 14:]
RANH = []
def R2(x0, x1, z0, z1, q=0.): RANH.append((x1 - x0, z1 - z0, (x0 + x1) / 2, (z0 + z1) / 2, q))
R2(-NX, NX, -22.4, ZSL + .3); XK = 4.0                                                      # vách sau điện
for e in (-1, 1):
    S2 = lambda a, b, z0, z1: R2(*sorted((e * a, e * b)), z0, z1)
    S2(NX - .3, TX + .8, TZ - 1.2, TZ + .75); S2(TX - .75, TX + .8, TZ, 9.8)                   # tường cung
    S2(12.9, 13.5, ZSL, ZT + .3); S2(NX - .35, NX + .15, ZSL, NZ0 + .1); S2(XK - .3, NX + .1, NZ0 - .45, NZ0 + .15); S2(7.55, 8.25, ZT - .35, ZT + .35); S2(12.6, 13.4, ZT - .4, ZT + .4)      # vách bên, mép hiên, cột điện
    S2(3.62, 4.4, NZ0 - .1, NZ0 + 4.5)                                                        # má bậc điện
    S2(GX0 - .1, GX1 + .1, GZ1, .95); S2(GX1 - .3, GX1 + .2, GZ1, GZ0 + .1); S2(GX0 - .1, GX1 + .1, GZ0 - .25, GZ0 + .2); S2(GX0 - .15, GX0 + .15, GZ1, 2.98); S2(GX0 - .15, GX0 + .15, 5.82, GZ0); S2(GX0 - 1.75, GX0, 2.66, 2.98); S2(GX0 - 1.75, GX0, 5.82, 6.14); S2(36.5, 37.1, 5.3, 5.9); S2(26.1, 26.7, 5.45, 5.9)      # gian bên
    S2(26.1, 41., 9.1, 9.8); S2(26.0, 26.6, 9.1, 18.8); S2(BX - .02, 27., 18.15, 19.0); S2(BX - .02, BX + .84, 17.6, 29.0); S2(BX + .5, BX + 1.2, 28., 48.)      # bờ ruộng, mép sân, má bậc nam, hai bên đường
N_.append('[node name="Ranh" type="StaticBody3D" parent="."]')
for i, (w, d, x_, z_, q) in enumerate(RANH): SR_.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, 40, {d:.2f})'); N_.append(f'[node name="Ranh{i}" type="CollisionShape3D" parent="Ranh"]{NL}position = Vector3({x_:.2f}, 6, {z_:.2f}){NL}shape = SubResource("ranh_{i}")')
r2 = lambda x0, x1, z0, z1: f'Rect2({min(x0, x1):g}, {z0:g}, {abs(x1 - x0):g}, {z1 - z0:g})'
def cao_(ten, cao, mat, bac, phia): N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}cao = {cao:g}{NL}mat = {mat}{NL}bac = Array[Rect2]([{bac}]){NL}phia_thap = PackedStringArray("{phia}")')
cao_('CaoDien', HN, r2(-NX, NX, NZ1, NZ0), r2(-3.7, 3.7, NZ0 - .02, NZ0 + 3.7), 'nam'); cao_('CaoRiu', HB, r2(-GX1, -GX0, GZ1, GZ0), r2(-GX0 - .02, -GX0 + 1.7, 2.9, 5.9), 'dong'); cao_('CaoDan', HB, r2(GX0, GX1, GZ1, GZ0), r2(GX0 - 1.7, GX0 + .02, 2.9, 5.9), 'tay')
cao_('BacNam', -HD, r2(0, .01, -99, -98.9), r2(-BX - .1, BX + .1, BT[2], BT[1] + .02), 'bac'); N_.append(f'[node name="DuongDuoi" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}cao = {-HD:g}{NL}mat = {r2(-BX - 1, BX + 1, BT[1], 48)}')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_vet"]{NL}shader = ExtResource("sh_vet"){NL}shader_parameter/mau = Vector3(1.0, 0.94, 0.78)'); SR_.append(f'[sub_resource type="ShaderMaterial" id="m_vong"]{NL}shader = ExtResource("sh_vong")'); N_.append(f'[node name="Gio" type="Node3D" parent="."]{NL}script = ExtResource("s_gio"){NL}chat = SubResource("m_vet")'); N_.append(f'[node name="GioCat" type="Node3D" parent="."]{NL}script = ExtResource("s_cat"){NL}theo_cao = true')
v3y = lambda ds: 'PackedVector3Array(' + ', '.join(f'{x:.3f}, {y:.3f}, {z:.3f}' for x, y, z in ds) + ')'; f32 = lambda ds: 'PackedFloat32Array(' + ', '.join(f'{v:.3f}' for v in ds) + ')'
N_.append(f'[node name="KhanhDa" type="Node3D" parent="."]{NL}position = Vector3({KHX:g}, 0, {KHZ:g}){NL}script = ExtResource("s_khanh"){NL}luoi = Array[Mesh]([{", ".join(f"ExtResource({chr(34)}m_{k}{chr(34)})" for k in KH_L)}]){NL}cho = {v3y([(q[0], YK, 0) for q in KHANH])}{NL}rong = {f32([q[1] for q in KHANH])}{NL}cao = {f32([q[2] for q in KHANH])}{NL}chat = SubResource("mat_cc"){NL}chat_vong = SubResource("m_vong")')
def dinh(k, x, z, px=0., pz=0., py=0.):                                                       # mặt trên cùng của khối k tại (x, z): để chim đậu đúng mặt
    v = np.array(MH[k].v, float).reshape(-1, 3, 3) + (px, py, pz); a, b, c_ = v[:, 0], v[:, 1], v[:, 2]; d = (b[:, 2] - c_[:, 2]) * (a[:, 0] - c_[:, 0]) + (c_[:, 0] - b[:, 0]) * (a[:, 2] - c_[:, 2]); ok = np.abs(d) > 1e-6; d = np.where(ok, d, 1)
    u = ((b[:, 2] - c_[:, 2]) * (x - c_[:, 0]) + (c_[:, 0] - b[:, 0]) * (z - c_[:, 2])) / d; w = ((c_[:, 2] - a[:, 2]) * (x - c_[:, 0]) + (a[:, 0] - c_[:, 0]) * (z - c_[:, 2])) / d; ok &= (u >= -1e-6) & (w >= -1e-6) & (u + w <= 1 + 1e-6)
    return float((u * a[:, 1] + w * b[:, 1] + (1 - u - w) * c_[:, 1])[ok].max()) if ok.any() else None
CSE = [(x, dinh('dinh_ke', x, z, 0, 4.4), z) for x, z in ((-.95, 4.62), (-.2, 4.05), (.55, 4.75), (1.1, 4.2))]; DAU = [(x, dinh('nen_dien', x, NZ0 - .16), NZ0 - .16) for x in (-4.7, 4.7, -6.72, 6.72)]; print('se', [tuple(round(q, 2) for q in p) for p in CSE + DAU])
N_.append(f'[node name="ChimSe" type="Node3D" parent="."]{NL}script = ExtResource("s_se"){NL}anh = ExtResource("t_se"){NL}ti = 0.40{NL}so = 0.26{NL}cho = {v3y([(x, y + .01, z) for x, y, z in CSE])}{NL}dau = {v3y(DAU)}')
# ---- người ----
DX = 'huong_dung = "xuong"'; RG = lambda v, n_, them='': f'rieng = {v}\n{DX}\nnhip = {n_}' + them
NGUOI = [('LaoGiuDien', 'lao_giu_dien', [(-GHX - 1.0, -12.75, 7., 'rieng'), (-.2, -12.2, 2.6, 'len'), (GHX - 1.0, -12.75, 7., 'rieng'), (-.2, -12.2, 0., '')], 'toc = 0.9\nnhip = 4.0'), ('TruongLangKe', 'truong_lang', (3.5, 0, 8.0), RG(.5, 4.5)),
         ('CauDuaLoi', 'cau_dua_loi', [(-22.6, 4.4, 3.2, 'rieng'), (-10.8, 4.6, 0, ''), (-8.6, 9.6, 0, ''), (-5.4, 11.9, 0, ''), (5.4, 11.9, 0, ''), (8.8, 9.4, 0, ''), (10.8, 4.6, 0, ''), (22.6, 4.4, 3.2, 'rieng'), (10.8, 4.6, 0, ''), (8.8, 9.4, 0, ''), (5.4, 11.9, 0, ''), (-5.4, 11.9, 0, ''), (-8.6, 9.6, 0, ''), (-10.8, 4.6, 0, '')], 'co = 0.86\ntoc = 2.3\nnhip = 6.0'),
         ('LinhGianRiu', 'linh_thach_son', (-34.9, HB, 4.5), RG(.25, 5.0)), ('TrongDan', 'de_tu_dan_nam', (34.7, HB, 4.5), RG(.4, 5.0)), ('BaGopKe', 'ba_gia', (-3.2, 0, 14.6), 'rieng = 0.0\nhuong_dung = "len"')]
def v3(ds): return 'PackedVector3Array(' + ', '.join(f'{x:.4g}, 0, {z:.4g}' for x, z in ds) + ')'
for ten, a_, cho, them in NGUOI:
    if not any(f'"n_{a_}"' in e for e in ER): ext('Texture2D', f'res://canh/nguoi/{a_}.png', f'n_{a_}'); ext('Texture2D', f'res://canh/nguoi/{a_}_khoi.png', f'k_{a_}')
    vt_ = f'position = Vector3({cho[0]:.2f}, {cho[1]:.2f}, {cho[2]:.2f}){NL}' if isinstance(cho, tuple) else f'duong = {v3([d[:2] for d in cho])}{NL}dung_tai = PackedFloat32Array({", ".join(str(d[2]) for d in cho)}){NL}nhin_tai = PackedStringArray({", ".join(chr(34) + d[3] + chr(34) for d in cho)}){NL}'
    N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_nguoi"){NL}{vt_}anh = ExtResource("n_{a_}"){NL}khoi = ExtResource("k_{a_}"){NL}{them}')
N_.append(f'[node name="LoiDan" type="Node" parent="."]{NL}script = ExtResource("s_dan"){NL}chu = "Hoàng Thổ Cung. Một điện, hai cái ghế đá, kê cách nhau mười bước."')
# ---- cổng ----
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, x_, z_, w, d, kh, them in (('Nam', 0., 34.2, 8.0, 1.2, 'toi = "res://canh/tho/pho_bac_thang/pho_bac_thang.tscn"\ncong_den = "Bac"', 'vao = Vector3(0, 0, -3.4)\nhuong_vao = "len"'),):
    SR_.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 40, {d})'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_:g}, 0, {z_:g}){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{kh}{NL}{them}'); N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 0.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR_) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.80, 0.66, 0.46, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.95, 0.84, 0.64, 1)'), ('light_color = Color(1, 0.92, 0.78, 1)', 'light_color = Color(1, 0.92, 0.76, 1)'),
               ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 62.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 80.0'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.03'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\nanh_hoa = ExtResource("t_la")\ncay_roi = PackedStringArray("cay_hong")\nco_buom = false\n\n[node name="ChienDau"')): sua(a_, b_)
sua('mesh = SubResource("mesh_nen")' + NL, 'mesh = ExtResource("m_nen")' + NL + 'material_override = SubResource("mat_nen")' + NL + 'cast_shadow = 0' + NL)
for k in ('ruong_ke', 'mat_doi', 'co_kho', 'co_kho_n', 'co_lau', 'co_lau_n', 'bo_ruong', 'san_dien', 'san_riu', 'san_dan'): sua(f'mesh = ExtResource("m_{k}")' + NL, f'mesh = ExtResource("m_{k}")' + NL + 'cast_shadow = 0' + NL, -1)
open(TEP, 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat; atlas', at.cur, at2.cur, 'ranh', len(RANH), 'nguoi', len(NGUOI), 'tam giac', sum(len(MH[p[0]].v) // 3 for p in P))
