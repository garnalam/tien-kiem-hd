# Phần hai của tools/hoa_dau_truong.py (chạy từ tệp đó): đặt vật, va chạm, người, lửa, gió, cổng.
P = []
def add(k, x, z, y=0., q=0.): P.append((k, x, y, z, q))
for k in ('vo_dai', 'tuong_bac', 'tuong_ben', 'tuong_nam', 'cong_nam', 'mai_cong_nam', 'lau', 'mai_lau', 'ham', 'xich'): add(k, 0, 0)
for xc, zc, g in KD: add('khan_dai', xc, zc, 0, g); add('mai_khan_dai', xc, zc, 0, g)
for x, z in dinh8(AP - 1.05): add('chau_dai', round(x, 2), round(z, 2), CAO)
CC = [(-8.6, 28.6), (8.6, 28.6)]
for x, z in CC: add('chau_cong', x, z)
for x, z in ((-13.6, -18.5), (13.6, -18.5), (-17.6, -18.5), (17.6, -18.5), (-12.2, 28.2), (12.2, 28.2), (-36.6, 1.2), (36.6, 1.2), (-20.2, 28.2), (20.2, 28.2)): add('cot_co', x, z)
add('bon_cay', *CAY); add('ho_duong', CAY[0], CAY[1] - .1, .5); add('lieu_do_n', CAY[0] - 1.6, CAY[1] + 1.2, .5); add('co_kho_n', CAY[0] + 1.5, CAY[1] + 1.3, .5)
add('ghe', 23.4, 12.6, 0, 14); add('vo_to', 33.4, 11.2); add('vo_chong', 35.2, 12.2); add('xo', 32.4, 12.8)
add('trong', -10.6, -16.2); add('gia_dao', 10.6, -16.8, 0, -6); add('coc_tap', -34.6, 5.2); BIA_P = [('bia_a', 35.2, 18.2), ('bia_b', 34.6, 15.4), ('bia_c', 36.0, 21.2)]
for k, x, z in BIA_P: add(k, x, z, 0, -46)
for k, x, z in (('lieu_do', -35.6, 21.4), ('co_kho', -33.4, 22.2), ('da_do', -36.4, 18.8), ('co_kho', -15.2, 22.4), ('da_do_n', -13.6, 22.8), ('lieu_do_n', -17.2, 22.6), ('co_gai', 15.4, 22.6), ('co_kho_n', 17.2, 22.9), ('lieu_do', 30.4, 22.0), ('co_kho', 27.6, 22.7), ('da_do_n', 33.0, 22.8), ('co_kho', -36.6, 8.6), ('da_do_n', -36.8, 3.2), ('co_gai', -36.2, -6.2), ('co_kho_n', 36.4, 5.6), ('co_gai', 36.2, -5.4), ('da_do', 36.0, 7.6), ('co_kho_n', -18.8, -16.6), ('co_kho_n', 18.8, -16.8),
                ('lieu_do', -29.4, 28.0), ('co_kho', -26.6, 28.2), ('da_do', -34.4, 28.4), ('lieu_do', 28.6, 28.0), ('co_kho_n', 25.6, 28.0), ('da_do_n', 31.6, 28.2), ('co_kho', 35.4, 28.4), ('co_gai', -23.6, 28.0), ('co_kho_n', -15.6, 27.8), ('co_kho_n', 16.0, 27.8), ('vo_chong', -31.6, 28.6), ('vo_to', 33.4, 28.8)): add(k, x, z)
for x, z, k in ((-37, -25.4, 'nha_b'), (-28.6, -26.2, 'nha_a'), (-19.4, -25.2, 'nha_d'), (-11.6, -26.6, 'nha_c'), (11.4, -26.0, 'nha_a'), (20.2, -25.4, 'nha_b'), (28.0, -26.4, 'nha_c'), (36.4, -25.4, 'nha_d'),                 # Xích Thành ngoài tường
                (-33.4, -35.4, 'nha_c'), (-23.6, -36.2, 'nha_b'), (-14.6, -35.0, 'nha_a'), (-6.4, -36.0, 'nha_d'), (7.4, -35.4, 'nha_b'), (16.2, -36.2, 'nha_c'), (25.0, -35.4, 'nha_d'), (33.4, -36.2, 'nha_a'),
                (-38, -45.6, 'nha_a'), (-27.6, -46.2, 'nha_d'), (-19.0, -45.4, 'nha_c'), (-9.4, -46.4, 'nha_b'), (0, -45.4, 'nha_a'), (10.4, -46.0, 'nha_d'), (19.4, -45.4, 'nha_c'), (29.0, -46.0, 'nha_b'), (38.4, -45.4, 'nha_a'),
                (-47.4, -20, 'nha_c'), (-46.6, -10, 'nha_b'), (-47.6, 0, 'nha_a'), (-46.4, 10, 'nha_d'), (-47.8, 20, 'nha_c'), (47.6, -20, 'nha_a'), (46.4, -10, 'nha_d'), (47.6, 0, 'nha_c'), (46.8, 10, 'nha_b'), (47.8, 20, 'nha_a'), (-48, -31, 'nha_a'), (48, -31, 'nha_c')): add(k, x, z)
for x, z, k in ((-24.0, -23.9, 'ho_duong'), (15.8, -24.0, 'ho_duong_g'), (32.2, -24.2, 'ho_duong'), (-7.6, -29.8, 'ho_duong_g'), (24.4, -30.6, 'ho_duong_g'), (-32.6, -30.6, 'ho_duong_g'), (5.6, -40.4, 'ho_duong_g'), (-3.8, -40.8, 'ho_duong'), (-43.0, -5.0, 'ho_duong_g'), (43.4, -14.6, 'ho_duong_g'), (43.2, 15.4, 'ho_duong'), (-43.4, 15.0, 'ho_duong_g')): add(k, x, z)
dung = {p[0] for p in P}
for k in list(MH): MH[k].save(OUT + f'{k}.obj') if k in dung else MH.pop(k)
at.im.save(OUT + 'bang_mau.png'); mesh = {k: RES + f'{k}.obj' for k in MH}
HV = dict(khan_dai=[(18.4, 9.6, 0, -.15)], chau_dai=[(1.3, 1.2, 0, 0)], chau_cong=[(1.5, 1.4, 0, 0)], cot_co=[(1.0, 1.0, 0, 0)], bon_cay=[(5.9, 3.0, 0, 0), (3.0, 5.7, 0, 0), (4.8, 4.8, 0, 0)], ghe=[(2.7, .9, 0, 0)], vo_to=[(2.0, 1.1, 0, 0)], vo_chong=[(1.9, 1.0, 0, 0)], xo=[(1.2, .9, 0, 0)], trong=[(2.5, 2.4, 0, 0)], gia_dao=[(4.0, 1.2, 0, 0)],
          coc_tap=[(1.3, 1.2, 0, 0)], bia_a=[(1.6, 1.2, 0, -.2)], bia_b=[(1.6, 1.2, 0, -.2)], bia_c=[(1.6, 1.2, 0, -.2)], da_do=[(1.9, 1.0, 0, 0)], lieu_do=[(1.6, 1.0, 0, 0)])
SP = (0., 30.4); cay_ = [k for k in MH if k.startswith(('ho_duong', 'lieu', 'co_kho', 'co_gai'))]; mai_ = ['mai_lau', 'mai_khan_dai']; mai2_ = ['mai_cong_nam']; nha_ = ['cong_nam', 'lau', 'ham', 'tuong_nam', 'tuong_bac', 'tuong_ben']
MAT = {'mat_cc': (RES + 'bang_mau.png', [k for k in MH if k not in cay_ + mai_ + mai2_ + nha_]), 'mat_cay': (RES + 'bang_mau.png', cay_), 'mat_cg': (RES + 'bang_mau.png', nha_), 'mat_mai': (RES + 'bang_mau.png', mai_), 'mat_mai2': (RES + 'bang_mau.png', mai2_)}
TEP = OUT + 'dau_truong.tscn'; n = viet_canh(G, 'DauTruong', RES + 'nen.png', W0, D0, spawn=SP, gioi_min=(-37.4, -22.6), gioi_max=(37.4, 35.0), quai=False, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=MAT, hop_va_cham=HV, den=(), out=TEP)

# ======================== cảnh ========================
c = open(TEP, encoding='utf8').read(); ER, SR_, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
for s_, i_ in (('nguoi_cho', 's_nguoi'), ('cong_canh', 's_cong'), ('do_hoa_nhe', 's_nhe'), ('loi_dan', 's_dan'), ('mat_cao', 's_cao'), ('lua_chay', 's_lua'), ('gio_bien', 's_gio'), ('gio_cat', 's_cat'), ('ten_bay', 's_ten')): ext('Script', f'res://canh/{s_}.gd', i_)
ext('Shader', 'res://canh/khong_khi/vet_gio.gdshader', 'sh_vet'); la_ho_duong(OUT + 'la_ho_duong.png'); ext('Texture2D', RES + 'la_ho_duong.png', 't_la')
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
for k, bk in (('mat_cg', 2.8), ('mat_cay', 3.8), ('mat_mai', 4.0), ('mat_mai2', 6.4)): i_ = c.index(f'id="{k}"'); j_ = c.index('ban_kinh = 1.9', i_); c = c[:j_] + f'ban_kinh = {bk}' + c[j_ + 14:]
RANH = []
def R2(x0, x1, z0, z1): RANH.append((x1 - x0, z1 - z0, (x0 + x1) / 2, (z0 + z1) / 2, 0.))
for e in (-1, 1):
    for a, b, z0, z1 in ((2.4, 41, -24.2, -19.4), (2.4, 6.9, -24.2, -17.9), (37.8, 41, -24, 26.6), (5.7, 41, 24.0, 26.7), (2.8, 6.1, 23.3, 27.3)): R2(*sorted((e * a, e * b)), z0, z1)
R2(XH0 - .2, XH1 + .2, ZH0 - .2, ZH1 + .35); R2(-3, 3, -24.6, -23.0)
N_.append('[node name="Ranh" type="StaticBody3D" parent="."]')
for i, (w, d, x_, z_, q) in enumerate(RANH): SR_.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, 8, {d:.2f})'); N_.append(f'[node name="Ranh{i}" type="CollisionShape3D" parent="Ranh"]{NL}position = Vector3({x_:.2f}, 2, {z_:.2f}){NL}shape = SubResource("ranh_{i}")')
N_.append(f'[node name="MatDai" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}cao = {CAO}{NL}da_giac = PackedVector2Array({", ".join(f"{a:.3f}, {b:.3f}" for a, b in dinh8(AP))}){NL}doc_ra = {DOC_RA:g}')
# ---- lửa, gió, bụi cát ----
for i, (x, z) in enumerate(CC): N_.append(f'[node name="Lua{i}" type="Node3D" parent="."]{NL}position = Vector3({x}, 2.1, {z}){NL}script = ExtResource("s_lua"){NL}co = 1.7{NL}nang_den = 1.5{NL}tam_den = 6.5')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_vet"]{NL}shader = ExtResource("sh_vet"){NL}shader_parameter/mau = Vector3(1.0, 0.93, 0.74)'); N_.append(f'[node name="Gio" type="Node3D" parent="."]{NL}script = ExtResource("s_gio"){NL}chat = SubResource("m_vet")'); N_.append(f'[node name="GioCat" type="Node3D" parent="."]{NL}script = ExtResource("s_cat")')
# ---- người ----
DX = 'huong_dung = "xuong"'; RG = lambda v, n_, them='': f'rieng = {v}\n{DX}\nnhip = {n_}' + them; DUNG = lambda h: f'rieng = 0.0\nhuong_dung = "{h}"'
NEM = (25.8, 19.2)
NGUOI = [('ViemBa', 'viem_ba', (-5.0, 0, -14.8), RG(.35, 5.0)), ('DaHongLien', 'da_hong_lien', (5.0, 0, -14.8), RG(.4, 4.5)), ('NguoiXuongTran', 'nguoi_xuong', (-10.8, 0, 17.6), RG(.5, 7.0)), ('DanhTrongHoa', 'danh_trong', (-8.7, 0, -15.3), 'huong_dung = "trai"\nnhip = 10.0\nchu_ky = 2.4'),
         ('DeTuDaoTap', 'de_tu_dao', (-32.4, 0, 4.0), 'huong_dung = "xuong"\nnhip = 9.0\nchu_ky = 2.6'), ('DeTuDaoXem', 'de_tu_dao', (13.8, 0, -15.6), DUNG('trai')), ('DeTuTieu', 'de_tu_tieu', (NEM[0], 0, NEM[1]), 'huong_dung = "phai"\nnhip = 8.0\nchu_ky = 3.0'),
         ('LaoGiuCua', 'lao_giu_cua', (-24.2, 0, 16.6), RG(.35, 5.0)), ('CaCuocHoa', 'ban_nam', (12.0, 0, 19.2), RG(.45, 7.0)), ('CaCuocHoaBan', 'thu_sinh', (13.6, 0, 18.8), DUNG('trai')), ('BaLaoGocCay', 'ba_gia', (24.2, 0, 14.2), DUNG('xuong')),
         ('BanNuoc', 'ban_nuoc', [(30.6, 14.8, 4, 'rieng'), (21.0, 15.6, 0, ''), (15.0, 16.0, 3, 'rieng'), (-4.0, 17.0, 0, ''), (-14.6, 15.6, 3, 'rieng'), (-18.2, 12.0, 0, ''), (-18.0, -3.0, 5, 'rieng'), (-18.2, 12.0, 0, ''), (-4.0, 17.0, 0, ''), (15.0, 16.0, 0, ''), (21.0, 15.6, 0, '')], 'toc = 1.2\nrieng = 1.0'),
         ('BeXemDau', 'tre_con', [(15.8, -8.0, 2, 'trai'), (16.6, 6.0, 0, ''), (14.6, 13.6, 2, 'trai'), (16.6, 6.0, 0, '')], 'toc = 2.2\nco = 0.78'),
         ('PhuGanhHoa', 'phu_ganh', [(-30, 32.0, 2, 'xuong'), (-4, 31.8, 0, ''), (4.6, 32.4, 3, 'len'), (30, 32.0, 2, 'xuong'), (4.6, 33.0, 0, ''), (-4, 33.0, 0, '')], 'toc = 1.3')]
KGN = [((-6.4, 3.75, 0), 'ban_nam'), ((-3.4, 2.4, 1), 'ba_gia'), ((-.9, 3.75, 0), 'tieu_thu'), ((2.0, 1.05, 2), 'thu_sinh'), ((3.6, 3.75, 0), 'tre_con'), ((6.4, 2.4, 1), 'ban_nu')]
for b, (xc, zc, g) in zip('TD', KD):
    for j, ((lx, lz, bac_), a_) in enumerate(KGN):
        a_ = KGN[(j + 3) % 6][1] if b == 'D' else a_; gr = math.radians(g); lx_ = lx if b == 'T' else -lx - .5; x, z = xc + lx_ * math.cos(gr) + lz * math.sin(gr), zc - lx_ * math.sin(gr) + lz * math.cos(gr); tay = j % 2 == 0
        them = f'rieng = {(.45, .35, .5)[j % 3]}\n' + (f'huong_dung = "{"trai" if b == "D" else "phai"}"\nlat_rieng = {"false" if b == "D" else "true"}' if tay else DX) + f'\nnhip = {(7.0, 6.0, 8.0)[j % 3]}\nxa_them = {(1.4, 2.8, 4.2)[bac_]}' + ('\nco = 0.8' if a_ == 'tre_con' else '')
        NGUOI.append((f'XemHoa{b}{j}', a_ + ('_ngoi_tay' if tay else '_ngoi'), (round(x, 2), bac_kd(bac_), round(z, 2)), them))
def v3(ds): return 'PackedVector3Array(' + ', '.join(f'{x:g}, 0, {z:g}' for x, z in ds) + ')'
for ten, a_, cho, them in NGUOI:
    if not any(f'"n_{a_}"' in e for e in ER): ext('Texture2D', f'res://canh/nguoi/{a_}.png', f'n_{a_}'); ext('Texture2D', f'res://canh/nguoi/{a_}_khoi.png', f'k_{a_}')
    vt = (f'position = Vector3({cho[0]:g}, {cho[1]:g}, {cho[2]:g}){NL}' if isinstance(cho, tuple) else f'duong = {v3([d[:2] for d in cho])}{NL}dung_tai = PackedFloat32Array({", ".join(str(d[2]) for d in cho)}){NL}nhin_tai = PackedStringArray({", ".join(chr(34) + d[3] + chr(34) for d in cho)}){NL}')
    N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_nguoi"){NL}{vt}anh = ExtResource("n_{a_}"){NL}khoi = ExtResource("k_{a_}"){NL}{them}')
N_.append(f'[node name="PhiTieu" type="Node3D" parent="." node_paths=PackedStringArray("nguoi")]{NL}script = ExtResource("s_ten"){NL}nguoi = NodePath("../DeTuTieu"){NL}kieu = "tieu"{NL}tu = Vector3({NEM[0] + 1.1:g}, 1.95, {NEM[1] + .05:g}){NL}den = Vector3({BIA_P[0][1] - .10:g}, {.82 + BIA[1].height * U * DOC * .31:.2f}, {BIA_P[0][2] + .26:g}){NL}chu_ky = 3.0{NL}nhip = 8.0{NL}khung_tha = 3.0{NL}bay = 0.24')
N_.append(f'[node name="LoiDan" type="Node" parent="."]{NL}script = ExtResource("s_dan"){NL}chu = "Xích Thành, buổi sáng ngày tuyển người. Ai muốn được chọn thì phải bước lên võ đài."')
# ---- cổng ----
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, x_, z_, w, d, kh, them in (('Bac', 0, -21.8, 4.6, 1.2, 'toi = "res://canh/hoa/hoa_vuong_cung/hoa_vuong_cung.tscn"\ncong_den = "Nam"', 'vao = Vector3(0, 0, 5.4)\nhuong_vao = "xuong"'), ('Nam', 0, 34.4, 12.0, 1.0, 'toi = "res://canh/hoa/pho_da_do/pho_da_do.tscn"\ncong_den = "Bac"', 'vao = Vector3(0, 0, -3.6)\nhuong_vao = "len"')):
    SR_.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 5, {d})'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_:g}, 0, {z_:g}){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{kh}{NL}{them}'); N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 0.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR_) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.86, 0.72, 0.52, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.94, 0.82, 0.62, 1)'), ('light_color = Color(1, 0.92, 0.78, 1)', 'light_color = Color(1, 0.90, 0.72, 1)'),
               ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 62.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 80.0'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.03'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\nanh_hoa = ExtResource("t_la")\ncay_roi = PackedStringArray("ho_duong")\nco_buom = false\n\n[node name="ChienDau"')): sua(a_, b_)
open(TEP, 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat; atlas', at.cur, 'ranh', len(RANH), 'nguoi', len(NGUOI), 'tam giac', sum(len(MH[p[0]].v) // 3 for p in P), {k: len(m.v) // 3 for k, m in MH.items() if len(m.v) > 6000})
