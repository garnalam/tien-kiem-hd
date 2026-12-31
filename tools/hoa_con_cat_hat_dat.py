# Phần cuối của tools/hoa_con_cat_hat.py: đặt vật, va chạm, người, quái, gió cát, cổng.
P = []; RANH = []; HS_ = 'res://canh/hoa/hoang_sa/'; LC = 'res://canh/hoa/luc_chau/'
def add(k, x, z, y=None, q=0.): P.append((k, x, cao_d(x, z) if y is None else y, z, q))
def R2(x0, x1, z0, z1, q=0.): RANH.append((x1 - x0, z1 - z0, (x0 + x1) / 2, (z0 + z1) / 2, q))
def ranh_doan(a, b, day=.8, them=.5): a, b = np.array(a, float), np.array(b, float); c_ = (a + b) / 2; d_ = b - a; RANH.append((float(np.hypot(*d_)) + them, day, float(c_[0]), float(c_[1]), -math.degrees(math.atan2(d_[1], d_[0]))))
# ---- trại cướp ----
add('leu_to', *LEU_['to'], 0); add('leu_trai', *LEU_['trai'], 0); add('leu_phai', *LEU_['phai'], 0); add('bep', *BEP, 0); add('goc_ngoi', -3.4, -1.5, 0); add('goc_ngoi', 3.4, -1.6, 0); add('gia_dao', *GIA, 0); add('cot_co_den', *CO, 0); add('dong_kien', *KIEN[0], 0)
for k, x, z, q in (('kien_ba', -18.9, 1.3, 4), ('kien_ba', 21.4, 1.0, -6), ('thung_mot', -22.4, .5, 8), ('thung_mot', -6.1, -9.9, -6), ('thung_mot', -4.9, -9.6, 7), ('thung_mot', -8.9, -13.0, 12), ('thung_ba', 3.4, -11.0, -4), ('thung_ba', 13.3, .4, 6), ('thung_mot', 12.4, 1.7, -10)): add(k, x, z, 0, q)
# ---- đá hát, tháp đổ, bậc đá ----
for x, z, k in DA_LO: add(f'da_hat_{k}', x, z)
add('thap_to', 38, -17.6); add('thap_nho', 32, -18.4); add('thap_vun', 43.2, -18.6); add('da_vun', 36.2, -16.6); add('thap_vun', 28.4, -19.2); add('da_vun', 45.8, -17.6)
add('bac_a', -50.6, -15.6, None, 4); add('bac_b', -45.4, -17.4, None, -8)      # chân núi đá đỏ nối sang từ Hoàng Sa
for x, z, k, q in GACH: add(f'bac_{k}', x, z, None, q)
for x, z, k in ((-24.4, -17.8, 'da_vua'), (-18.6, -17.4, 'da_nho'), (-30.4, -17.6, 'da_vua'), (20.8, 12.4, 'da_vua'), (15.4, 13.2, 'da_nho'), (-14.2, 13.6, 'da_nho'), (45.8, -.2, 'da_vua'), (-46.8, -14.0, 'da_vua'), (-52.6, -12.4, 'da_vua'), (-51, 1.6, 'da_vua'), (-48.8, 2.4, 'da_nho'),
                (-3.4, 12.4, 'da_nho_b'), (4.2, 14.6, 'da_nho'), (-3.6, 19.4, 'da_nho'), (3.8, 21.8, 'da_nho_b'), (5.4, 20.6, 'da_nho'), (-17.6, 31.0, 'da_vua'), (17.2, 33.6, 'da_vua'), (16.4, 25.6, 'da_nho'), (26.6, -13.0, 'da_nho_b'), (47.6, -6.0, 'da_nho'), (9.4, -20.6, 'da_nho'), (-10.6, -19.4, 'da_nho_b')): add(k, x, z)
for x, z, w, d in ((-1.9, 10.6, 0, 0), (2.2, 11.8, 0, 0), (-2.0, 14.4, 0, 0), (2.0, 16.6, 0, 0), (-2.4, 18.0, 0, 0), (1.4, 20.6, 0, 0), (-2.6, 22.6, 0, 0)): add('da_lat', x, z)
# ---- cọc vải đỏ như bên Hoàng Sa ----
COC = [(-49, -9.6), (-36.4, -10.8), (46.6, -15.6)]
for i, (x, z) in enumerate(COC): add(('coc_vai_a', 'coc_vai_b', 'coc_vai_c')[i % 3], x, z)
# ---- cây cỏ: liễu đỏ, lau trắng ----
for i, (x, z) in enumerate(((-37.6, -18.6), (-33.6, -19.6), (-14.4, -18.8), (-11.4, -20.0), (22.4, -20.4), (25.4, -20.6), (47.4, -2.2), (39.6, 9.6), (-35.2, 11.2), (-13.6, 15.4), (11.4, 13.4), (22.8, 12.2), (-46.8, 3.6), (-52.4, -14.6), (-20.4, 14.4), (17.4, 30.4), (-18.4, 27.4), (45.6, 6.2))): add(f'lc_bui_{(1, 3, 2, 4)[i % 4]}', x, z)
g = np.random.default_rng(4)
for cx, cz, n, r in ((-31.8, -18.0, 5, 1.5), (-23.4, -18.2, 3, .7), (-17.0, -20.0, 5, 1.8), (-13.0, -20.8, 3, 1.2), (-45.4, 6.0, 6, 2.0), (-41, 8.6, 4, 1.6), (-24.0, 16.6, 6, 2.0), (-19.6, 23.8, 5, 1.6), (12.4, 14.8, 4, 1.2), (24.0, 14.0, 6, 1.7), (27.6, -20.8, 4, 1.4), (20.0, 22.6, 4, 1.4), (46.4, 8.4, 4, 1.4), (-19.4, 33.0, 4, 1.2), (18.4, 35.6, 4, 1.2)):
    for i in range(n): a = g.uniform(0, 6.28); q = r * math.sqrt(g.random()); add(('lau', 'lau_b', 'lau_n')[i % 3], cx + q * math.cos(a) * 1.5, cz + q * math.sin(a) * .7)
dem = 0
while dem < 40:                                                                               # cỏ khô rải thưa, tránh đường, tránh trại
    x, z = g.uniform(-50, 50), g.uniform(-21, 37)
    if min(gan(x, z, p) for p in LOI) < 3.2 or tra(SD, x, z)[0] < .8 or (x / 16.6) ** 2 + ((z - 32) / 5.4) ** 2 < 1 or math.hypot(x / 25, (z + 4) / 10) < 1 and g.random() < .75 or min(math.hypot(x - p[1], (z - p[3]) * 1.3) for p in P) < 1.8: continue
    add(('co_kho', 'co_kho_n')[dem % 2], x, z); dem += 1
# ---- đá lát cũ hai bên lối nam ----
m = M(at); [(lambda i0: (hop6(m, -w / 2, w / 2, -.04, .10 + .03 * i, d / 2, -d / 2, phang((172, 138, 110)), mat_dinh((206, 172, 134), 3 + i, 60)), xoay_m(m, q, x, z, i0)))(len(m.v)) for i, (x, z, w, d, q) in enumerate(((-.42, 0, .85, .62, 8), (.46, .12, .72, .56, -12), (.02, .62, .9, .5, 4)))]; MH['da_lat'] = m
dung_ = {p[0] for p in P}
for k in list(MH): MH[k].save(OUT + f'{k}.obj') if k in dung_ else MH.pop(k)
at.im.save(OUT + 'bang_mau.png'); BUI = [f'lc_bui_{i}' for i in (1, 2, 3, 4)]; mesh = {k: RES + f'{k}.obj' for k in MH}; mesh |= {k: LC + k[3:] + '.obj' for k in BUI}
HV = dict(leu_to=[(8.9, 5.7, 0, 0), (.3, .3, -1.85, 3.95), (.3, .3, 1.85, 3.95)], leu_trai=[(6.4, 4.6, 0, 0)], leu_phai=[(6.4, 4.6, 0, 0)], bep=[(3.3, 2.1, 0, 0)], goc_ngoi=[(.8, .8, 0, 0)], gia_dao=[(5.0, 1.5, 0, 0)], cot_co_den=[(1.1, 1.0, 0, 0)], dong_kien=[(4.2, 1.9, -.6, .4), (3.2, 1.2, 2.7, .85)], kien_ba=[(3.1, 1.15, 0, 0)], thung_mot=[(1.2, 1.2, 0, 0)], thung_ba=[(2.4, 1.3, 0, .1)],
          da_hat_a=[(5.4, 1.5, 0, 0)], da_hat_b=[(2.6, 1.0, 0, 0)], da_hat_c=[(7.6, 1.4, 0, 0)], thap_to=[(4.4, 2.7, 0, 0)], thap_nho=[(2.2, 1.7, 0, 0)], thap_vun=[(1.8, 1.4, 0, 0)], bac_a=[(6.8, 2.2, 0, .1), (1.4, .9, 1.0, 1.5)], bac_b=[(4.6, 2.0, .1, 0)], bac_c=[(4.0, 1.8, 0, 0)], bac_n=[(2.2, 1.1, 0, .1)], da_to=[(3.4, 2.2, .3, .1)], da_vua=[(2.3, 1.5, .2, .1)], **{k: [(1.5, .6, 0, .1)] for k in BUI}, **{f'coc_vai_{c_}': [(.55, .55, 0, 0)] for c_ in 'abc'})
SP = (-48.4, -6.2); cay_ = [k for k in MH if k.startswith(('co_kho', 'lau'))]; leu_ = ['leu_to', 'leu_trai', 'leu_phai']
MAT = {'mat_cc': (RES + 'bang_mau.png', [k for k in MH if k not in cay_ + leu_]), 'mat_cay': (RES + 'bang_mau.png', cay_), 'mat_leu': (RES + 'bang_mau.png', leu_), 'mat_lc': (LC + 'bang_mau.png', BUI)}
TEP = OUT + 'con_cat_hat.tscn'; n = viet_canh(G, 'ConCatHat', RES + 'nen.png', W0, D0, spawn=SP, gioi_min=(-53.4, -30.), gioi_max=(53.4, 40.), quai=True, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=MAT, hop_va_cham=HV, den=(), out=TEP)
for a, b in zip(VIEN, VIEN[1:] + VIEN[:1]): ranh_doan(a, b)
# ======================== cảnh ========================
c = open(TEP, encoding='utf8').read(); ER, SR_, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
for s_, i_ in (('nguoi_cho', 's_nguoi'), ('cong_canh', 's_cong'), ('do_hoa_nhe', 's_nhe'), ('loi_dan', 's_dan'), ('mat_cao_anh', 's_cao'), ('gio_bien', 's_gio'), ('gio_cat', 's_cat'), ('cat_dinh_con', 's_dinh'), ('dau_chan_tuyet', 's_dau'), ('truot_cat', 's_truot'), ('loc_cat', 's_loc'), ('than_lan', 's_tl'), ('lua_chay', 's_lua'), ('co_vai', 's_covai')): ext('Script', f'res://canh/{s_}.gd', i_)
for s_, i_ in (('nen_sa', 'sh_sa'), ('vet_gio', 'sh_vet')): ext('Shader', f'res://canh/khong_khi/{s_}.gdshader', i_)
for t_, i_ in ((RES + 'nen_cat.png', 't_nen'), (RES + 'cao_thap.png', 't_cao'), (HS_ + 'than_lan.png', 't_tl'), (HS_ + 'vai_do.png', 't_vai'), (RES + 'co_den.png', 't_den')): ext('Texture2D', t_, i_)
ext('ArrayMesh', RES + 'mat_cat.obj', 'mb_cat')
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
sua('res://canh/khong_khi/nen.gdshader', 'res://canh/khong_khi/nen_ke.gdshader'); sua('[node name="MatDat" type="MeshInstance3D" parent="."]', '[node name="MatDat" type="MeshInstance3D" parent="."]\nvisible = false')
i_ = c.index('id="mat_cay"'); j_ = c.index('ban_kinh = 1.9', i_); c = c[:j_] + 'ban_kinh = 3.4' + c[j_ + 14:]
V4 = lambda ds: 'Array[Vector4]([' + ', '.join('Vector4(' + ', '.join(f'{v:g}' for v in d) + ')' for d in ds) + '])'
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_sa"]{NL}shader = ExtResource("sh_sa"){NL}shader_parameter/anh = ExtResource("t_nen"){NL}shader_parameter/chieu = -1.0{NL}shader_parameter/chieu_may = -1.0'); N_.append(f'[node name="MatCat" type="MeshInstance3D" parent="."]{NL}cast_shadow = 0{NL}material_override = SubResource("m_sa"){NL}mesh = ExtResource("mb_cat")')
N_.append(f'[node name="CaoThap" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}anh = ExtResource("t_cao"){NL}goc = Vector2({BX0:g}, {BZ0:g}){NL}rong = Vector2({BW:g}, {BD:g}){NL}he = {CMAX}')
N_.append('[node name="Ranh" type="StaticBody3D" parent="."]')
for i, (w, d, x_, z_, q) in enumerate(RANH): SR_.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, 40, {d:.2f})'); N_.append(f'[node name="Ranh{i}" type="CollisionShape3D" parent="Ranh"]{NL}position = Vector3({x_:.2f}, 6, {z_:.2f}){NL}' + (f'rotation_degrees = Vector3(0, {q:.1f}, 0){NL}' if q else '') + f'shape = SubResource("ranh_{i}")')
# ---- gió thổi từ đông sang tây, cát tuôn trên các đỉnh cồn ----
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_vet"]{NL}shader = ExtResource("sh_vet"){NL}shader_parameter/mau = Vector3(1.0, 0.93, 0.74)'); N_.append(f'[node name="Gio" type="Node3D" parent="."]{NL}script = ExtResource("s_gio"){NL}chat = SubResource("m_vet"){NL}huong = Vector3(-0.97, 0, 0.243){NL}theo_cao = true'); N_.append(f'[node name="GioCat" type="Node3D" parent="."]{NL}script = ExtResource("s_cat"){NL}chieu = -1.0{NL}theo_cao = true')
for i, (x, z, d) in enumerate(((-31, -42, 8), (-6, -44, 9), (22, -44, 9), (50, -44, 8), (-9, -37, 6), (18, -36.6, 6), (47, -36, 6), (-25, -33, 6), (32, 25, 7), (-33, 26, 7))): N_.append(f'[node name="CatDinh{i}" type="Node3D" parent="."]{NL}position = Vector3({x}, {max(cao_d(x + e, z) for e in (-1.5, -.75, 0, .75, 1.5)):.2f}, {z}){NL}script = ExtResource("s_dinh"){NL}dai = {d}{NL}doc = true{NL}chieu = -1.0{NL}dam = 0.5')
COV = lambda ds: V4([(round(x + CO_DO[k][0], 2), round(CO_DO[k][1], 2), round(z + CO_DO[k][2], 2), s_) for x, z, k, s_ in ds])
N_.append(f'[node name="CoVai" type="MultiMeshInstance3D" parent="."]{NL}script = ExtResource("s_covai"){NL}cho = {COV([(x, z, ("coc_vai_a", "coc_vai_b", "coc_vai_c")[i % 3], (1.0, .92, 1.06)[i % 3]) for i, (x, z) in enumerate(COC)])}{NL}anh = ExtResource("t_vai")')
N_.append(f'[node name="CoDen" type="MultiMeshInstance3D" parent="."]{NL}script = ExtResource("s_covai"){NL}cho = {V4([(CO[0] - .06, 5.94, CO[1] + .04, 1.9)])}{NL}anh = ExtResource("t_den"){NL}rong = 1.12')
N_.append(f'[node name="LocCat" type="Node3D" parent="."]{NL}script = ExtResource("s_loc"){NL}duong = {V4([(30, 11, 8, 14), (-26, 9, -42, 2), (12, 26, -12, 24), (46, -14, 26, -13)])}')
N_.append(f'[node name="TruotCat" type="Node" parent="."]{NL}script = ExtResource("s_truot")'); N_.append(f'[node name="DauChan" type="MultiMeshInstance3D" parent="."]{NL}script = ExtResource("s_dau"){NL}mau = Color(0.70, 0.49, 0.30, 1)')
N_.append(f'[node name="LuaBep" type="Node3D" parent="."]{NL}position = Vector3({BEP[0]}, 0.32, {BEP[1] + .1}){NL}script = ExtResource("s_lua"){NL}co = 1.15{NL}co_khoi = true{NL}gio_khoi = -1.0{NL}than = true{NL}lua_cam = true{NL}nang_den = 1.6{NL}tam_den = 6.0')
for i, (k, a_, b_, hd_) in enumerate((('to', 4.2, 2.6, 2.35), ('trai', 2.95, 2.05, 1.95), ('phai', 2.95, 2.05, 1.95))): N_.append(f'[node name="DenLeu{i}" type="OmniLight3D" parent="."]{NL}position = Vector3({LEU_[k][0] + a_ - .5:g}, {hd_ - 1.2:g}, {LEU_[k][1] + b_ + .7:g}){NL}light_color = Color(1, 0.74, 0.36, 1){NL}light_energy = 0.9{NL}omni_range = 3.4')
for i, (x, z) in enumerate(((-37, 6.4), (-9, 11.4), (29, 10.8), (12, 24), (-43, -8.8), (-13, 25))): N_.append(f'[node name="ThanLan{i}" type="Node3D" parent="."]{NL}position = Vector3({x}, 0, {z}){NL}script = ExtResource("s_tl"){NL}anh = ExtResource("t_tl"){NL}hat = {i + 3}{NL}vung = Rect2(-46, -18, 92, 44)')
# ---- người ----
NGUOI = [('NguoiChepTieng', 'thu_sinh', NGHE, 'huong_dung = "phai"\nrieng = 0.0'), ('LaiBuonMatHang', 'dat_lac_da', LAI, 'huong_dung = "phai"\nrieng = 0.0')]
for ten, a_, (x, z), them in NGUOI: ext('Texture2D', f'res://canh/nguoi/{a_}.png', f'n_{a_}'); ext('Texture2D', f'res://canh/nguoi/{a_}_khoi.png', f'k_{a_}'); N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_nguoi"){NL}position = Vector3({x:g}, 0, {z:g}){NL}anh = ExtResource("n_{a_}"){NL}khoi = ExtResource("k_{a_}"){NL}{them}')
N_.append(f'[node name="LoiDan" type="Node" parent="."]{NL}script = ExtResource("s_dan"){NL}chu = "Cồn Cát Hát. Gió lùa qua đá thủng, cả triền cát ngân lên như có người hát."')
# chỗ quái: tools/vung_quai.py, chay_dung.py tự gắn sau khi dựng
sua('script = ExtResource("cd")\n', f'script = ExtResource("cd")\nhoi_sinh = 18.0\ncho_luc = Vector3({KIEN[0][0]}, 0, {KIEN[0][1]})\n')
# ---- cổng ----
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, x_, z_, w, d, kh in (('Tay', -52.8, -6., 1.4, 9., f'toi = "res://canh/hoa/hoang_sa/hoang_sa.tscn"{NL}cong_den = "Dong"{NL}vao = Vector3(4.4, 0, 0){NL}huong_vao = "phai"'), ('Dong', 52.8, -12., 1.4, 10., f'toi = "res://canh/hoa/phe_tich_co_quoc/phe_tich_co_quoc.tscn"{NL}cong_den = "Tay"{NL}vao = Vector3(-4.4, 0, 0){NL}huong_vao = "trai"')):
    SR_.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 40, {d})'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_:g}, 0, {z_:g}){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{kh}'); N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 0.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR_) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.96, 0.80, 0.54, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.98, 0.83, 0.58, 1)'), ('light_color = Color(1, 0.92, 0.78, 1)', 'light_color = Color(1, 0.90, 0.78, 1)'), ('rotation_degrees = Vector3(-48, -35, 0)', 'rotation_degrees = Vector3(-46, 38, 0)'),
               ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 68.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 80.0'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.03'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\ncay_roi = PackedStringArray("khong_co")\nco_buom = false\n\n[node name="ChienDau"')): sua(a_, b_)
for k in ('co_kho_n', 'da_nho_b', 'lau_n', 'da_lat'): c = c.replace(f'mesh = ExtResource("m_{k}")' + NL, f'mesh = ExtResource("m_{k}")' + NL + 'cast_shadow = 0' + NL)
open(TEP, 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat; atlas', at.cur, 'ranh', len(RANH), 'tam giac', sum(len(MH[p[0]].v) // 3 for p in P if p[0] in MH))
