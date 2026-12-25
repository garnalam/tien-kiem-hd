# Phần hai của tools/hoa_vuong_cung.py (chạy từ tệp đó): đặt vật, va chạm, người, lửa, gió, cổng.
P = []
def add(k, x, z, y=0., q=0.): P.append((k, x, y, z, q))
for k in ('dat_nam', 'nen_1', 'nen_2', 'bac_da', 'lan_can', 'dien', 'mai_dien', 'hanh_lang_t', 'hanh_lang_d', 'mai_hl_t', 'mai_hl_d', 'tuong_bac', 'tuong_ben', 'tuong_nam', 'cong_nam', 'mai_cong_nam'): add(k, 0, 0)
for x in (-2.7, 2.7): add('ghe_da', x, -27.0, T2 + .12)
add('ban_dai', 0, -24.6, T2 + .12); add('chao_lon', 0, CZ)
for e in (-1, 1):
    for z in (-4.4, 15.6): add('chau_nho', e * 8.2 if z < 0 else e * 9.4, z)
    for z in (-6.0, 11.0, 20.4): add('cot_phuong' if e < 0 else 'cot_tieu', e * 28.6, z)
    for z in (-6., 12.): add('ghe_dai', e * 36.0, z, 0, 90)
    add('bon_da', e * 32.8, -24.0); add('ho_duong_g', e * 32.8, -24.1, .74)
for i, (x, z) in enumerate(CAY): add('bon_da', x, z); add('ho_duong_g' if i in (1, 2) else 'ho_duong', x, z - .1, .74)
BIA_P = (29.8, .2); NEM = (22.8, 1.0); add('gia_dao', -28.4, 1.6, 0, 12); add('bia', *BIA_P, 0, -46)
for x, z, k in ((-31, -43, 'nui_a'), (-16, -46, 'nui_b'), (-2, -47, 'nui_c'), (13, -45, 'nui_b'), (29, -43, 'nui_a'), (45, -37, 'nui_b'), (-46, -38, 'nui_c'), (-49, -21, 'nui_a'), (-50, -4, 'nui_c'), (-49, 13, 'nui_b'), (49, -20, 'nui_c'), (50, -3, 'nui_a'), (49, 14, 'nui_c')): add(k, x, z)
for x, z, k in ((-15.4, 36.6, 'nui_thap'), (-9.4, 33.0, 'nui_thap_b'), (-27, 34.0, 'nui_thap'), (15.0, 34.8, 'nui_thap'), (22.4, 37.4, 'nui_thap_b'), (31, 34.6, 'nui_thap'), (-37, 37, 'nui_thap_b')): add(k, x, z, -HAN)
for x, z, k in ((-11.6, 34.6, 'co_kho'), (-19.6, 32.6, 'lieu_do'), (-22.6, 36.4, 'co_kho_n'), (11.0, 33.0, 'lieu_do'), (18.6, 32.4, 'co_kho'), (26.4, 33.2, 'co_kho_n'), (-31.6, 32.6, 'co_kho'), (35.4, 32.8, 'lieu_do'), (8.6, 36.6, 'co_kho_n'), (-7.4, 36.4, 'da_do')): add(k, x, z, -HAN)
dung = {p[0] for p in P}
for k in list(MH): MH[k].save(OUT + f'{k}.obj') if k in dung else MH.pop(k)
at.im.save(OUT + 'bang_mau.png'); at2.im.save(OUT + 'bang_san.png'); san_ = ['nen_1', 'nen_2', 'dat_nam']; mesh = {k: RES + f'{k}.obj' for k in MH}
HV = dict(ghe_da=[(2.8, 1.9, 0, -.1)], ban_dai=[(8.1, 1.7, 0, 0)], chao_lon=[(5.0, 2.2, 0, 0), (2.2, 5.0, 0, 0), (4.0, 4.0, 0, 0)], chau_nho=[(1.5, 1.4, 0, 0)], cot_phuong=[(1.0, 1.0, 0, 0)], cot_tieu=[(1.0, 1.0, 0, 0)], ghe_dai=[(3.0, .9, 0, 0)], bon_da=[(3.5, 3.0, 0, 0)], gia_dao=[(4.0, 1.2, 0, 0)], bia=[(1.6, 1.2, 0, -.2)],
          nui_thap=[(6.0, 4.2, 0, 0)], nui_thap_b=[(4.0, 3.2, 0, 0)], da_do=[(1.9, 1.0, 0, 0)], lieu_do=[(1.6, 1.0, 0, 0)])
SP = (0., 32.6); cay_ = [k for k in MH if k.startswith(('ho_duong', 'lieu', 'co_kho'))]; mai_ = ['mai_dien', 'mai_hl_t', 'mai_hl_d']; mai2_ = ['mai_cong_nam']; nha_ = ['cong_nam', 'dien', 'tuong_nam', 'tuong_bac', 'tuong_ben', 'hanh_lang_t', 'hanh_lang_d']
MAT = {'mat_cc': (RES + 'bang_mau.png', [k for k in MH if k not in cay_ + mai_ + mai2_ + nha_ + san_]), 'mat_san': (RES + 'bang_san.png', san_), 'mat_cay': (RES + 'bang_mau.png', cay_), 'mat_cg': (RES + 'bang_mau.png', nha_), 'mat_mai': (RES + 'bang_mau.png', mai_), 'mat_mai2': (RES + 'bang_mau.png', mai2_)}
TEP = OUT + 'hoa_vuong_cung.tscn'; n = viet_canh(G, 'HoaVuongCung', RES + 'nen.png', W0, D0, spawn=SP, gioi_min=(-37.4, -30.6), gioi_max=(37.4, 36.4), quai=False, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=MAT, hop_va_cham=HV, den=(), out=TEP)

# ======================== cảnh ========================
c = open(TEP, encoding='utf8').read(); ER, SR_, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
for s_, i_ in (('nguoi_cho', 's_nguoi'), ('cong_canh', 's_cong'), ('do_hoa_nhe', 's_nhe'), ('loi_dan', 's_dan'), ('mat_cao', 's_cao'), ('lua_chay', 's_lua'), ('gio_bien', 's_gio'), ('ten_bay', 's_ten')): ext('Script', f'res://canh/{s_}.gd', i_)
ext('Shader', 'res://canh/khong_khi/vet_gio.gdshader', 'sh_vet'); la_ho_duong(OUT + 'la_ho_duong.png'); ext('Texture2D', RES + 'la_ho_duong.png', 't_la')
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
sua('res://canh/khong_khi/nen.gdshader', 'res://canh/khong_khi/nen_ke.gdshader')
for k, bk in (('mat_cg', 2.8), ('mat_cay', 3.8), ('mat_mai', 5.0), ('mat_mai2', 6.4)): i_ = c.index(f'id="{k}"'); j_ = c.index('ban_kinh = 1.9', i_); c = c[:j_] + f'ban_kinh = {bk}' + c[j_ + 14:]
RANH = []
def R2(x0, x1, z0, z1): RANH.append((x1 - x0, z1 - z0, (x0 + x1) / 2, (z0 + z1) / 2, 0.))
for e in (-1, 1):
    for a, b, z0, z1 in ((37.5, 41, -34, 28), (5.6, 41, 25.0, 28.3), (3.5, 6.4, 24.6, 28.2), (BW, BW + .8, 28.2, ZN + BS_ + .1),                                       # tường, cổng nam, má bậc
                         (BW, X1_ + .1, Z1 - .8, Z1 + .1), (X1_ - .8, X1_ + .1, -31, Z1), (BW, BW + 1., Z1, Z1 + BS_ + .3), (BW, X2_ + .1, Z2 - .8, Z2 + .1), (X2_ - .8, X2_ + .1, -31, Z2), (BW, BW + 1., Z2, Z2 + BS_ + .3),      # hai tầng nền
                         (XB - .4, XB + .5, -31, ZT + .3)): R2(*sorted((e * a, e * b)), z0, z1)
    for x in (7., 11.6, 16.4): R2(e * x - .5, e * x + .5, ZT - .45, ZT + .55)
    R2(e * 7 - .4, e * 7 + .4, ZS, ZS + 1.3)
    for z in np.linspace(-12.6, 20.6, 7): R2(e * 31.8 - .35, e * 31.8 + .35, z - .35, z + .35)
R2(-41, 41, -34, -30.4); R2(-XB, XB, -31, ZS + .3)
N_.append('[node name="Ranh" type="StaticBody3D" parent="."]')
for i, (w, d, x_, z_, q) in enumerate(RANH): SR_.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, 12, {d:.2f})'); N_.append(f'[node name="Ranh{i}" type="CollisionShape3D" parent="Ranh"]{NL}position = Vector3({x_:.2f}, 3, {z_:.2f}){NL}shape = SubResource("ranh_{i}")')
r2 = lambda x0, x1, z0, z1: f'Rect2({x0:g}, {z0:g}, {x1 - x0:g}, {z1 - z0:g})'
def mat_cao(ten, cao, mat, bac=None, phia='nam'): N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}cao = {cao:g}{NL}mat = {r2(*mat)}' + (f'{NL}bac = Array[Rect2]([{r2(*bac)}]){NL}phia_thap = PackedStringArray("{phia}")' if bac else ''))
mat_cao('MatTang1', T1, (-X1_, X1_, -31, Z1), (-BW, BW, Z1, Z1 + BS_)); mat_cao('MatTang2', T2, (-X2_, X2_, -31, Z2), (-BW, BW, Z2, Z2 + 2 * BS_))
mat_cao('MatNam', -HAN, (-BW, BW, ZN + BS_ - .3, 44), (-BW, BW, ZN - .3, ZN + BS_ - .3), 'bac'); mat_cao('MatNamT', -HAN, (-50, -BW, ZN + .1, 44)); mat_cao('MatNamD', -HAN, (BW, 50, ZN + .1, 44))
# ---- lửa, gió ----
for i, (x, z, k) in enumerate(((0, .1, 1.9), (-.62, .3, 1.35), (.62, .25, 1.45))): N_.append(f'[node name="LuaLon{i}" type="Node3D" parent="."]{NL}position = Vector3({x}, 2.6, {CZ + z}){NL}script = ExtResource("s_lua"){NL}co = {k}{NL}nang_den = {2.0 if i == 0 else 0}{NL}tam_den = {9.0 if i == 0 else 1}')
N_.append(f'[node name="DenDien" type="OmniLight3D" parent="."]{NL}position = Vector3(0, 8.6, -23.4){NL}light_color = Color(1, 0.82, 0.58, 1){NL}light_energy = 2.2{NL}omni_range = 11.0{NL}omni_attenuation = 0.7')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_vet"]{NL}shader = ExtResource("sh_vet"){NL}shader_parameter/mau = Vector3(1.0, 0.93, 0.74)'); N_.append(f'[node name="Gio" type="Node3D" parent="."]{NL}script = ExtResource("s_gio"){NL}chat = SubResource("m_vet")')
# ---- người ----
DX = 'huong_dung = "xuong"'; RG = lambda v, n_, them='': f'rieng = {v}\n{DX}\nnhip = {n_}' + them; DUNG = lambda h: f'rieng = 0.0\nhuong_dung = "{h}"'; T2_ = T2 + .05
NGUOI = [('QuanCungHoa', 'quan_cung', (-4.9, T2_ + .08, -22.9), RG(.35, 5.0)), ('ThuKyCung', 'thu_sinh', (4.9, T2_ + .08, -22.9), DUNG('xuong')),
         ('HauTraCung', 'hau_tra', [(12.0, -20.2, 3, 'xuong'), (2.4, -20.3, 0, ''), (2.4, -22.7, 4, 'len'), (2.4, -20.3, 0, ''), (-12.0, -20.2, 3, 'xuong'), (-2.4, -20.3, 0, ''), (-2.4, -22.7, 4, 'len'), (-2.4, -20.3, 0, '')], 'toc = 1.3'),
         ('LinhThemT', 'linh_thanh', (-7.4, T1, -14.2), DUNG('xuong')), ('LinhThemD', 'linh_thanh', (7.4, T1, -14.2), DUNG('xuong')), ('LinhCungHoaT', 'linh_thanh', (-10.6, 0, 22.8), DUNG('xuong')), ('LinhCungHoaD', 'linh_thanh', (10.6, 0, 22.8), DUNG('xuong')),
         ('GiuLuaCung', 'giu_lua', (-3.9, 0, 7.4), RG(.5, 6.0)), ('QuetLaCung', 'quet_la', (-15.6, 0, 14.2), RG(1.0, 7.0)),
         ('DeTuDaoCung', 'de_tu_dao', (-24.6, 0, 3.4), 'huong_dung = "xuong"\nnhip = 9.0\nchu_ky = 3.4'), ('DeTuTieuCung', 'de_tu_tieu', (NEM[0], 0, NEM[1]), 'huong_dung = "phai"\nnhip = 8.0\nchu_ky = 3.0'),
         ('CaiNhauDao', 'de_tu_dao', (13.0, 0, 11.4), DUNG('phai')), ('TuDoCung', 'tu_do', (-13.4, 0, -7.4), RG(.45, 7.0)), ('SuGiaNuoc', 'su_gia_nuoc', (14.6, T1, -15.0), RG(.4, 5.5)), ('CaiNhauTieu', 'de_tu_tieu', (15.8, 0, 11.4), DUNG('trai'))]
def v3(ds): return 'PackedVector3Array(' + ', '.join(f'{x:g}, 0, {z:g}' for x, z in ds) + ')'
for ten, a_, cho, them in NGUOI:
    if not any(f'"n_{a_}"' in e for e in ER): ext('Texture2D', f'res://canh/nguoi/{a_}.png', f'n_{a_}'); ext('Texture2D', f'res://canh/nguoi/{a_}_khoi.png', f'k_{a_}')
    vt = (f'position = Vector3({cho[0]:g}, {cho[1]:g}, {cho[2]:g}){NL}' if isinstance(cho, tuple) else f'duong = {v3([d[:2] for d in cho])}{NL}dung_tai = PackedFloat32Array({", ".join(str(d[2]) for d in cho)}){NL}nhin_tai = PackedStringArray({", ".join(chr(34) + d[3] + chr(34) for d in cho)}){NL}')
    N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_nguoi"){NL}{vt}anh = ExtResource("n_{a_}"){NL}khoi = ExtResource("k_{a_}"){NL}{them}')
N_.append(f'[node name="PhiTieu" type="Node3D" parent="." node_paths=PackedStringArray("nguoi")]{NL}script = ExtResource("s_ten"){NL}nguoi = NodePath("../DeTuTieuCung"){NL}kieu = "tieu"{NL}tu = Vector3({NEM[0] + 1.1:g}, 1.95, {NEM[1] + .05:g}){NL}den = Vector3({BIA_P[0] - .10:g}, {.82 + BIA[1].height * U * DOC * .31:.2f}, {BIA_P[1] + .26:g}){NL}chu_ky = 3.0{NL}nhip = 8.0{NL}khung_tha = 3.0{NL}bay = 0.2')
N_.append(f'[node name="LoiDan" type="Node" parent="."]{NL}script = ExtResource("s_dan"){NL}chu = "Hỏa Vương Cung. Gọi là cung vua mà không có ngai, chỉ có hai chiếc ghế đá ngang nhau."')
# ---- cổng ----
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, x_, z_, w, d, kh, them in (('Nam', 0, 35.8, 14.0, 1.0, 'toi = "res://canh/hoa/dau_truong/dau_truong.tscn"\ncong_den = "Bac"', 'vao = Vector3(0, 0, -3.0)\nhuong_vao = "len"'),):
    SR_.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 7, {d})'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_:g}, 0, {z_:g}){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{kh}{NL}{them}'); N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 0.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR_) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.86, 0.66, 0.50, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.94, 0.80, 0.62, 1)'), ('light_color = Color(1, 0.92, 0.78, 1)', 'light_color = Color(1, 0.90, 0.72, 1)'),
               ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 62.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 80.0'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.03'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\nanh_hoa = ExtResource("t_la")\ncay_roi = PackedStringArray("ho_duong")\nco_buom = false\n\n[node name="ChienDau"')): sua(a_, b_)
open(TEP, 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat; atlas', at.cur, at2.cur, 'ranh', len(RANH), 'nguoi', len(NGUOI), 'tam giac', sum(len(MH[p[0]].v) // 3 for p in P), {k: len(m.v) // 3 for k, m in MH.items() if len(m.v) > 6000})
