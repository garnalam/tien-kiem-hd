# Phần cuối của tools/hac_trai_luu_day.py (chạy từ tệp đó): đặt vật, va chạm, người, bếp lửa, khói, sương, ba cổng khóa.
P = []
def add(k, x, z, y=0., q=0.): P.append((k, x, y, z, q))
for k in ('vach_nam', 'da_ngoai', 'rung', 'go_tro', *[k for k in MH if k.startswith(('rao_bac', 'rao_doc'))]): add(k, 0, 0)
add('cong_go', 0, RZ); add('cong_go2', -RX, 0, 0, 90.); add('cong_go2', RX, 0, 0, -90.)
for k, ds in dict(go=['nha_go'], la=['nha_la', 'mai_la_'], san=['nha_san', 'mai_san'], dat=['nha_dat_', 'mai_dat_'], vai=['leu_vai']).items(): x, z, g_ = NHA[k]; [add(t, x, z, 0., g_) for t in ds]
add('bep_lua', *BEP); [add('ghe_go', x, z, 0., g_) for x, z, g_ in GHE]; add('chum_mua', *CHUM); [add(k, x, z) for k, x, z in BON]; add('bang_tin', *BANG, 0., -8.); add('day_phoi', *PHOI, 0., 6.); add('xe_keo', *XE, 0., 24.)
for x, z in LUA: add('chau_lua_', x, z)
g = np.random.default_rng(36)
for x, z, n in ((-39.8, -12.6, 3), (-39.4, -26.8, 3), (-23.6, -26.6, 3), (-22.6, -15.4, 2), (-6.8, -22.4, 2), (6.6, -20.6, 2), (24.0, -26.4, 3), (24.0, -15.6, 2), (39.8, -26.6, 3), (39.6, -12.8, 3), (-39.6, 21.6, 3), (-38.8, 11.4, 2), (-20.0, 22.6, 3), (-13.6, 8.4, 2), (13.6, 8.0, 2), (20.8, 23.8, 2), (31.4, 23.0, 3), (39.4, 12.8, 2), (39.4, 22.6, 3), (-13.6, -13.4, 0), (22.6, -8.6, 2), (-20.6, -8.0, 2), (-15.8, 24.6, 2), (16.4, 25.0, 2)):
    for j in range(n):
        x_, z_ = x + g.uniform(-1.5, 1.5), z + g.uniform(-.9, .9)
        if float(loi(np.array(x_), np.array(z_))) < -.5 and z_ < zmep(x_) - .8 and abs(x_) < RX - .8: add(('co_kho', 'co_kho_n', 'co_lau_n', 'co_lau_n')[int(g.integers(4))], x_, z_)
for _ in range(34):                                                                        # ngoài rào: cỏ khô thưa, phía tây ven vũng nước nhiều cỏ lau
    x_, z_ = (-g.uniform(44, 62) if g.random() < .7 else g.uniform(44, 60)), g.uniform(-30, 21); abs(z_) > 6.5 and add(('co_lau', 'co_lau_n', 'co_kho')[int(g.integers(3))], x_, z_)
moc('dat'); dung = {p[0] for p in P} | {'mat_san'}
for k in list(MH): MH[k].save(OUT + f'{k}.obj') if k in dung else MH.pop(k)
at.im.save(OUT + 'bang_mau.png'); at3.im.save(OUT + 'bang_xa.png'); mesh = {k: RES + f'{k}.obj' for k in MH}
HV = dict(nha_go=[(8.7, 9.6, 0, .1), (1.7, 2.9, 5.0, 0)], nha_la=[(9.4, 5.4, 0, 0), (5.4, 9.4, 0, 0), (7.6, 7.6, 0, 0), (1.0, .9, 1.9, 4.9)], nha_san=[(11.6, 7.2, 0, .2), (2.6, 1.6, 0, 4.4)], nha_dat_=[(8.6, 9.0, 0, 0), (2.0, 2.5, 5.0, 1.6)],
          leu_vai=[(9.9, 8.9, 0, 0), (1.6, 1.1, 2.0, 5.6), (.4, .4, -2.5, 6.9), (.4, .4, .3, 6.9), (.4, .4, 3.1, 6.9)], bep_lua=[(5.2, 1.8, 0, 0), (3.8, 3.2, 0, 0)], ghe_go=[(4.7, .85, 0, 0)], chum_mua=[(5.5, 3.2, 0, -.1), (.9, .8, 2.75, 1.5)], bon_hoa=[(7.5, 2.6, 0, 0)], bon_trong=[(7.5, 2.6, 0, 0)],
          bang_tin=[(5.5, .7, 0, 0)], day_phoi=[(9.0, .5, 0, 0)], xe_keo=[(3.3, 2.4, 0, 0), (2.2, 1.6, -2.6, 0)], chau_lua_=[(1.5, 1.35, 0, 0)])
SP = (0., 8.2); cay_ = [k for k in MH if k.startswith('co_') or k in ('rung', 'day_phoi')]; mai_ = [k for k in MH if k.startswith(('mai_', 'nha_', 'leu_'))]; che_ = [k for k in MH if k.startswith(('rao_bac', 'rao_doc', 'cong_go'))] + ['chum_mua', 'bang_tin', 'bon_hoa']; da_ = ['vach_nam', 'da_ngoai']
MAT = {'mat_cc': (RES + 'bang_mau.png', [k for k in MH if k not in cay_ + mai_ + che_ + da_ + ['mat_san']]), 'mat_cay': (RES + 'bang_mau.png', cay_), 'mat_cg': (RES + 'bang_mau.png', che_), 'mat_mai': (RES + 'bang_mau.png', mai_), 'mat_da': (RES + 'bang_xa.png', da_)}
TEP = OUT + 'trai_luu_day.tscn'; n = viet_canh(G, 'TraiLuuDay', RES + 'nen.png', W0, D0, spawn=SP, gioi_min=(-46.8, -34.), gioi_max=(46.8, 29.6), quai=False, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=MAT, hop_va_cham=HV, den=(), out=TEP)
import shutil
shutil.copy(G + '/canh/hac_vuc/cong_do/suong.png', OUT + 'suong.png')

# ======================== viền chặn: rào, cánh cổng, mép vách ========================
RANH = []
def R2(x0, x1, z0, z1, q=0.): RANH.append((x1 - x0, z1 - z0, (x0 + x1) / 2, (z0 + z1) / 2, q))
for e in (-1, 1):
    a, b = sorted((e * 4.75, e * (RX + 1))); R2(a, b, RZ - .8, RZ + .75); a, b = sorted((e * 3.72, e * 4.5)); R2(a, b, RZ - .5, RZ + 4.9); a, b = sorted((e * 4.0, e * 5.4)); R2(a, b, -36, RZ - .4)      # rào bắc, cánh cổng bắc, lề đường ngoài cổng
    a, b = sorted((e * (RX - .75), e * (RX + .8)))
    R2(a, b, RZ - 1, -5.1); R2(a, b, 5.1, 26)
    for s_ in (-1, 1): p, q_ = sorted((s_ * 4.1, s_ * 4.9)); u, v = sorted((e * (RX + .5), e * (RX - 5.3))); R2(u, v, p, q_); p, q_ = sorted((s_ * 4.6, s_ * 6.0)); u, v = sorted((e * (RX + .4), e * (RX + 6))); R2(u, v, p, q_)
for (xa, za), (xb_, zb_) in zip(MEP[1:-1], MEP[2:-1]): L_ = math.hypot(xb_ - xa, zb_ - za); RANH.append((L_ + .5, 1.6, (xa + xb_) / 2, (za + zb_) / 2 + .1, -math.degrees(math.atan2(zb_ - za, xb_ - xa))))
NG_ = [(-3.6, 17.9), (21.4, -15.7), (4.4, 21.2)]; [R2(x - .42, x + .42, z - .30, z + .30) for x, z in NG_]      # chân người đứng yên

# ======================== cảnh ========================
c = open(TEP, encoding='utf8').read(); ER, SR_, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
for s_, i_ in (('nguoi_cho', 's_nguoi'), ('cong_canh', 's_cong'), ('do_hoa_nhe', 's_nhe'), ('loi_dan', 's_dan'), ('mat_cao', 's_cao'), ('gio_bien', 's_gio'), ('tro_bay', 's_tro'), ('lua_chay', 's_lua'), ('hoi_nong', 's_hoi'), ('quang_lua', 's_quang'), ('chim_se', 's_se'), ('chim_bay_ngang', 's_ngang')): ext('Script', f'res://canh/{s_}.gd', i_)
ext('ArrayMesh', RES + 'mat_san.obj', 'm_nen')
for k, i_ in (('vet_gio', 'sh_vet'), ('suong', 'sh_suong'), ('quang_tron', 'sh_quang')): ext('Shader', f'res://canh/khong_khi/{k}.gdshader', i_)
ext('Texture2D', RES + 'suong.png', 't_suong'); shutil.copy(G + '/canh/hac_vuc/cong_do/tro.png', OUT + 'tro.png'); ext('Texture2D', RES + 'tro.png', 't_tro'); shutil.copy(G + '/canh/hac_vuc/cong_do/qua.png', OUT + 'qua.png'); ext('Texture2D', RES + 'qua.png', 't_qua')
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
for k, bk in (('mat_cg', 2.6), ('mat_cay', 3.0), ('mat_mai', 4.6), ('mat_da', 2.6)): i_ = c.index(f'id="{k}"'); j_ = c.index('ban_kinh = 1.9', i_); c = c[:j_] + f'ban_kinh = {bk}' + c[j_ + 14:]
N_.append('[node name="Ranh" type="StaticBody3D" parent="."]')
for i, (w, d, x_, z_, q) in enumerate(RANH): SR_.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, 40, {d:.2f})'); N_.append(f'[node name="Ranh{i}" type="CollisionShape3D" parent="Ranh"]{NL}position = Vector3({x_:.2f}, 6, {z_:.2f}){NL}' + (f'rotation_degrees = Vector3(0, {q:.1f}, 0){NL}' if q else '') + f'shape = SubResource("ranh_{i}")')
# ---- gió, tro, sương ----
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_vet"]{NL}shader = ExtResource("sh_vet"){NL}shader_parameter/mau = Vector3(0.80, 0.80, 0.94)'); N_.append(f'[node name="Gio" type="Node3D" parent="."]{NL}script = ExtResource("s_gio"){NL}chat = SubResource("m_vet"){NL}huong = Vector3(0.98, 0, 0.2)')
N_.append(f'[node name="TroBay" type="Node3D" parent="."]{NL}script = ExtResource("s_tro"){NL}anh = ExtResource("t_tro"){NL}so = 60')
for ten, x, y, z, w, h, k in (('SuongBac', 0, 9., -49., 130, 8.0, 1), ('SuongRung', -4, 2.6, -35.4, 110, 4.6, 0), ('SuongTay', -53, 1.8, -9, 24, 3.4, 2), ('SuongTayNam', -52, 1.6, 15, 24, 3.0, 2), ('SuongDong', 54, 2.0, -12, 22, 3.2, 2), ('SuongVach', 0, -5.6, 36.5, 150, 7.0, 0), ('SuongVach2', 8, -9.5, 41., 150, 9.0, 1)):
    toc, manh = ((.010, .28), (-.008, .38), (.012, .22))[k]; lap = max(1, round(w / 21.3 * (2.4 / h) ** .5, 2))
    SR_.append(f'[sub_resource type="ShaderMaterial" id="m_{ten}"]{NL}render_priority = 1{NL}shader = ExtResource("sh_suong"){NL}shader_parameter/anh = ExtResource("t_suong"){NL}shader_parameter/lap = Vector2({lap}, 1){NL}shader_parameter/toc = {toc}{NL}shader_parameter/manh = {manh}{NL}shader_parameter/mau = Color(0.70, 0.67, 0.84, 1)')
    SR_.append(f'[sub_resource type="QuadMesh" id="{ten}_q"]{NL}material = SubResource("m_{ten}"){NL}size = Vector2({w}, {h})'); N_.append(f'[node name="{ten}" type="MeshInstance3D" parent="."]{NL}position = Vector3({x}, {y:g}, {z}){NL}cast_shadow = 0{NL}mesh = SubResource("{ten}_q")')
# ---- lửa, cửa sổ, khói ----
v4 = lambda ds: 'PackedVector4Array(' + ', '.join(f'{x:.2f}, {y:.2f}, {z:.2f}, {k:g}' for x, y, z, k in ds) + ')'
for i_, mau in (('quang_v', '0.52, 0.29, 0.10'), ('quang_l', '0.80, 0.46, 0.18')): SR_.append(f'[sub_resource type="ShaderMaterial" id="m_{i_}"]{NL}render_priority = 2{NL}shader = ExtResource("sh_quang"){NL}shader_parameter/mau = Color({mau}, 1)')
def N3(k, x, y, z): a_, b_ = ngoai(k, x, z); return a_, y, b_
CUAS = [(*N3('go', -1.75, 2.3, 4.9), 2.6), (*N3('go', -4.3, 2.3, -.4), 2.4), (*N3('la', 0, 1.9, 4.8), 3.0), (*N3('san', -2.9, 3.1, 2.5), 2.6), (*N3('dat', -2.75, 2.1, 4.5), 1.9), (*N3('dat', 2.75, 2.1, 4.5), 1.9), (*N3('dat', 0, 4.65, 4.5), 1.7)]
for ten, ds, k in (('QuangCua', CUAS, 'quang_v'), ('QuangLua', [(x, 1.9, z + .4, 3.0) for x, z in LUA] + [(BEP[0], .9, BEP[1] + 1.5, 5.6)], 'quang_l')): N_.append(f'[node name="{ten}" type="MultiMeshInstance3D" parent="."]{NL}material_override = SubResource("m_{k}"){NL}cast_shadow = 0{NL}script = ExtResource("s_quang"){NL}cho = {v4(ds)}')
def den(ten, x, y, z, mau, nang, tam): N_.append(f'[node name="{ten}" type="OmniLight3D" parent="."]{NL}position = Vector3({x:g}, {y:.2f}, {z:g}){NL}light_color = Color({mau}, 1){NL}light_energy = {nang:g}{NL}omni_range = {tam:g}{NL}distance_fade_enabled = true{NL}distance_fade_begin = 38.0{NL}distance_fade_length = 8.0')
for k, (x, y, z), t_ in (('Go', N3('go', -.4, 2.6, 6.6), 7.5), ('La', N3('la', 0, 1.8, 6.4), 6.5), ('San', N3('san', -1.6, 3.4, 4.6), 7.5), ('Dat', N3('dat', 0, 2.6, 6.6), 7.5), ('Vai', N3('vai', 0, 1.8, 6.2), 6.)): den('DenNha' + k, x, y, z, '1.0, 0.72, 0.44', .9, t_)
def hu(ten, x, y, z, s_, **kw): N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}position = Vector3({x:g}, {y:g}, {z:g}){NL}script = ExtResource("{s_}")' + ''.join(f'{NL}{k} = {v}' for k, v in kw.items()))
hu('LuaBep', BEP[0], .34, BEP[1] + .35, 's_lua', co=1.1, nang_den=2.2, tam_den=12.0); hu('HoiChao', BEP[0], 2.1, BEP[1], 's_hoi', co=1.1); hu('KhoiNha', *KHOI_O[:1], KHOI_O[2], KHOI_O[1], 's_hoi', co=1.9)
for i, (x, z) in enumerate(LUA): hu(f'LuaChau{i}', x, 1.72, z, 's_lua', co=.70, nang_den=2.0, tam_den=9.0)
# ---- người ----
DX = 'huong_dung = "xuong"'; RG = lambda v, n_, them='': f'rieng = {v}\n{DX}\nnhip = {n_}' + them
DN = [(16.4, 14.6), (9.6, 13.6), (5.2, 9.6), (3.0, 3.0), (-2.6, -3.2), (-8.0, -7.7)]; TUA = [(*p, 0., '') for p in DN[1:-1]]
NGUOI = [('BaGiuBep', 'ba_giu_bep', (NG_[0][0], 0., NG_[0][1]), RG(.5, 3.0)), ('NguoiVaLuoi', 'va_luoi', (NG_[1][0], 0., NG_[1][1]), RG(.6, 4.2)), ('DuaTreTrai', 'tre_trai', (NG_[2][0], 0., NG_[2][1]), RG(.6, 4.0, '\nco = 0.78')),
         ('NguoiTrongKieu', 'trong_kieu', [(*DN[0], 4.5, 'len'), *TUA, (*DN[-1], 5.5, 'len'), *TUA[::-1]], 'toc = 1.5')]
v3_ = lambda ds: 'PackedVector3Array(' + ', '.join(f'{x:.2f}, 0, {z:.2f}' for x, z in ds) + ')'
def nap(a_):
    if not any(f'"n_{a_}"' in e for e in ER): ext('Texture2D', f'res://canh/nguoi/{a_}.png', f'n_{a_}'); ext('Texture2D', f'res://canh/nguoi/{a_}_khoi.png', f'k_{a_}')
for ten, a_, cho, them in NGUOI:
    if not os.path.exists(G + f'/canh/nguoi/{a_}.png'): print('chua co hinh', a_); continue
    nap(a_); vt_ = f'position = Vector3({cho[0]:.2f}, {cho[1]:.2f}, {cho[2]:.2f}){NL}' if isinstance(cho, tuple) else f'duong = {v3_([d[:2] for d in cho])}{NL}dung_tai = PackedFloat32Array({", ".join(str(d[2]) for d in cho)}){NL}nhin_tai = PackedStringArray({", ".join(chr(34) + d[3] + chr(34) for d in cho)}){NL}'
    N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_nguoi"){NL}{vt_}anh = ExtResource("n_{a_}"){NL}khoi = ExtResource("k_{a_}"){NL}{them}')
N_.append(f'[node name="LoiDan" type="Node" parent="."]{NL}script = ExtResource("s_dan"){NL}chu = "Trại Lưu Đày. Năm mái nhà, năm quê cũ, chung một bếp lửa."')
# ---- quạ đen: hai con mổ mầm khô trong bồn đất trống, ba con chờ đồ thừa gần bếp, hai con ở cổng tây; ba con bay ngang trời ----
v3q = lambda ds: 'PackedVector3Array(' + ', '.join(f'{q:.3f}' for p in ds for q in p) + ')'
def cot_phoi(e): u, v = quay_(e * 4.3, 0, 6.); return PHOI[0] + u, 3.31, PHOI[1] + v + .06
for ten, hat, so_, cho_, dau_ in (('QuaBon', 27, .5, [(6.6, .70, -10.1), (9.8, .70, -9.8)], [(2.3, 5.68, RZ + .05), (3.7, 5.68, RZ + .05)]), ('QuaBep', 31, .8, [(13.6, 0, 20.4), (15.4, 0, 21.6), (12.6, 0, 22.4)], [cot_phoi(-1), (17.0, 4.15, CHUM[1] - 1.86), (19.3, 4.15, CHUM[1] - 1.86)]), ('QuaTay', 43, .7, [(-34.6, 0, 7.4), (-33.0, 0, 8.4)], [(-RX, 5.68, -1.6), (-RX, 5.68, 1.2)])):
    N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_se"){NL}anh = ExtResource("t_qua"){NL}ti = 0.46{NL}so = {so_:g}{NL}hat = {hat}{NL}tu_bay = true{NL}cho = {v3q(cho_)}{NL}dau = {v3q(dau_)}')
N_.append(f'[node name="QuaBayNgang" type="Node3D" parent="."]{NL}script = ExtResource("s_ngang"){NL}anh = ExtResource("t_qua"){NL}ti = 0.46')
# ---- cổng (ba map kế bên chưa có) ----
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, x_, z_, w, d, kh, them in (('Bac', 0., -33.4, 7.6, 1.2, 'khoa = "Đường vào Hắc Lâm chưa mở."', 'vao = Vector3(0, 0, 3.6)\nhuong_vao = "xuong"'), ('Tay', -46.2, 0., 1.2, 8.8, 'toi = "res://canh/hac_vuc/dam_doc/dam_doc.tscn"\ncong_den = "Dong"', 'vao = Vector3(3.6, 0, 0)\nhuong_vao = "phai"'), ('Dong', 46.2, 0., 1.2, 8.8, 'khoa = "Đường sang Núi Tro chưa mở."', 'vao = Vector3(-3.6, 0, 0)\nhuong_vao = "trai"')):
    SR_.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 40, {d})'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_:g}, 0, {z_:g}){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{kh}{NL}{them}'); N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 0.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR_) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.32, 0.28, 0.38, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.42, 0.38, 0.49, 1)'), ('light_color = Color(1, 0.92, 0.78, 1)', 'light_color = Color(1.0, 0.94, 0.92, 1)'), ('ambient_light_color = Color(0.66, 0.72, 0.9, 1)', 'ambient_light_color = Color(0.80, 0.74, 0.80, 1)'),
               ('adjustment_saturation = 1.1', 'adjustment_saturation = 1.04'), ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 62.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 80.0'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.03'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\ncay_roi = PackedStringArray("khong_co")\nco_buom = false\nco_tia = false\nmau_hat = Color(1, 0.74, 0.46, 0.6)\n\n[node name="ChienDau"')): sua(a_, b_)
sua('mesh = SubResource("mesh_nen")' + NL, 'mesh = ExtResource("m_nen")' + NL + 'material_override = SubResource("mat_nen")' + NL + 'cast_shadow = 0' + NL)
for k in ('co_kho', 'co_kho_n', 'co_lau', 'co_lau_n', 'bon_hoa', 'vach_nam', 'go_tro'): f'mesh = ExtResource("m_{k}")' + NL in c and sua(f'mesh = ExtResource("m_{k}")' + NL, f'mesh = ExtResource("m_{k}")' + NL + 'cast_shadow = 0' + NL, -1)
open(TEP, 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat; atlas', at.cur, at3.cur, 'ranh', len(RANH), 'nguoi', len(NGUOI), 'tam giac', sum(len(MH[p[0]].v) // 3 for p in P))
