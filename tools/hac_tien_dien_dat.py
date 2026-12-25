# Phần cuối của tools/hac_tien_dien.py (chạy từ tệp đó): đặt vật, va chạm, người, quạ, lửa tím, hồn trong lưỡi hái, khe cửa, sương, tro, cổng.
P = []
def add(k, x, z, y=0., q=0.): P.append((k, x, y, z, q))
for k in ('mat_them', 'tuong_ke', 'lan_can', 'bac_thang', 'vach_nui', 'dien', 'mai_dien', 'do_da', 'xuong_quy'): add(k, 0, 0)
add('nha_t', -XN, -9., H1); add('nha_d', XN, -9., H1)
for x, z in LUA: add('chau_dong', x, z, H1)
KG = ['gia_hai', 'gia_hai', 'gia_hai', 'gia_hai_lon', 'gia_hai_n', 'gia_hai_n']            # giá đông bắc là của Kẻ Cầm Lưỡi Hái: lưỡi to và sẫm hơn
for k, (x, z) in zip(KG, GIA): add(k, x, z, H1)
for x, z in CO_: add('co_ma_cung', x, z, H1)
CAY = [('cay_so', -34.4, -30.4), ('cay_so_n', 34.6, -30.2), ('cay_so_n', -38.4, 9.4), ('cay_so', -39.2, 27.2), ('cay_so_n', 38.4, 11.8)]
for k, x, z in CAY: add(k, x, z, H1 if z < ZK else 0.)
g = np.random.default_rng(35)
def trong_co(x, z):                                                                        # chỗ được mọc cỏ: chỉ ngoài phần lát đá, tránh nhà, bậc, đồ
    ax = abs(x); return (ax > (34.6 if z < ZK else 26.6) or z < -28 and ax > 30) and not (ax > 34.2 and -20.4 < z < 2.4) and not ZK - 1. < z < ZK + 1.5 and not (XV[0] - .6 < x < XV[1] + .6 and 14 < z < 19.6) and z < 35.4 and all(math.hypot(x - a, z - b) > 1.3 for _, a, b in CAY)
for x, z, n in ((-32, -29.6, 4), (32, -29.4, 4), (-37, -24, 4), (37, -24.4, 4), (-33.6, -23, 2), (33.8, -22.4, 2), (-37, 4.6, 5), (37, 4.4, 5), (-36, 10.4, 4), (36.6, 13, 3), (-35.6, 13.2, 3), (-30.4, 27.6, 4), (-28.4, 33, 4), (-34, 30.4, 3), (-39.4, 22.6, 4), (28.4, 20.4, 4), (38.4, 20.6, 4), (28, 31.6, 4), (34, 31.4, 3), (-31.4, 21, 2), (39, 27, 2), (-33, -33, 2), (36.6, -31, 2)):
    for j in range(n): x_, z_ = x + g.uniform(-1.7, 1.7), z + g.uniform(-1.1, 1.1); trong_co(x_, z_) and add(('co_kho', 'co_kho_n', 'co_lau_n', 'co_lau_n')[int(g.integers(4))], x_, z_, H1 if z_ < ZK else 0.)
moc('dat'); HON_ = ('hon', 'hon_n', 'hon_lon'); dung = {p[0] for p in P} | {'mat_san', *HON_}
for k in list(MH): MH[k].save(OUT + f'{k}.obj') if k in dung else MH.pop(k)
at.im.save(OUT + 'bang_mau.png'); at2.im.save(OUT + 'bang_san.png'); at3.im.save(OUT + 'bang_xa.png'); mesh = {k: RES + f'{k}.obj' for k in MH if k not in HON_}
HV = dict(chau_dong=[(2.1, 1.9, 0, 0)], co_ma_cung=[(1.3, 1.3, 0, 0)], cay_so=[(1.7, 1.3, 0, -.1)], cay_so_n=[(1.5, 1.2, 0, -.1)], gia_hai=[(3.0, 1.3, 0, 0)], gia_hai_n=[(3.0, 1.3, 0, 0)], gia_hai_lon=[(3.0, 1.3, 0, 0)])
SP = (0., 32.6); cay_ = [k for k in MH if k.startswith(('cay_', 'co_'))]; mai_ = ['mai_dien', 'nha_t', 'nha_d']; che_ = ['dien', 'gia_hai', 'gia_hai_n', 'gia_hai_lon', 'chau_dong', 'xuong_quy', 'do_da']
MAT = {'mat_cc': (RES + 'bang_mau.png', [k for k in MH if k not in cay_ + mai_ + che_ + ['mat_them', 'vach_nui', 'mat_san', *HON_]]), 'mat_bs': (RES + 'bang_san.png', ['mat_them']), 'mat_cay': (RES + 'bang_mau.png', cay_), 'mat_cg': (RES + 'bang_mau.png', che_), 'mat_mai': (RES + 'bang_mau.png', mai_), 'mat_gay': (RES + 'bang_xa.png', ['vach_nui'])}
TEP = OUT + 'tien_dien.tscn'; n = viet_canh(G, 'TienDien', RES + 'nen.png', W0, D0, spawn=SP, gioi_min=(-42.6, -34.), gioi_max=(42.6, 38.), quai=False, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=MAT, hop_va_cham=HV, den=(), out=TEP)
import shutil
for t_ in ('qua.png', 'tro.png', 'suong.png'): shutil.copy(G + '/canh/hac_vuc/cong_do/' + t_, OUT + t_)      # quạ, tàn tro, sương dùng chung hình với Cổng Đổ

# ======================== cảnh ========================
c = open(TEP, encoding='utf8').read(); ER, SR_, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
for s_, i_ in (('nguoi_cho', 's_nguoi'), ('hon_hai', 's_hon'), ('cong_canh', 's_cong'), ('do_hoa_nhe', 's_nhe'), ('loi_dan', 's_dan'), ('mat_cao', 's_cao'), ('gio_bien', 's_gio'), ('chim_se', 's_se'), ('lua_chau', 's_lua'), ('tro_bay', 's_tro')): ext('Script', f'res://canh/{s_}.gd', i_)
ext('ArrayMesh', RES + 'mat_san.obj', 'm_nen'); [ext('ArrayMesh', RES + k + '.obj', 'm_' + k) for k in HON_]
for k, i_ in (('hon_hai', 'sh_hon'), ('khe_cua', 'sh_khe'), ('vet_gio', 'sh_vet'), ('suong', 'sh_suong'), ('quang_tron', 'sh_quang')): ext('Shader', f'res://canh/khong_khi/{k}.gdshader', i_)
ext('Texture2D', RES + 'suong.png', 't_suong'); ext('Texture2D', RES + 'qua.png', 't_qua'); ext('Texture2D', RES + 'tro.png', 't_tro')
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
for k, bk in (('mat_cg', 2.8), ('mat_cay', 3.2), ('mat_mai', 4.6), ('mat_gay', 3.0)): i_ = c.index(f'id="{k}"'); j_ = c.index('ban_kinh = 1.9', i_); c = c[:j_] + f'ban_kinh = {bk}' + c[j_ + 14:]
RANH = []
def R2(x0, x1, z0, z1): RANH.append((x1 - x0, z1 - z0, (x0 + x1) / 2, (z0 + z1) / 2))
R2(-47, XV[0], ZK - .5, ZK + 1.2); R2(XV[0], XV[1], ZK - 1., ZK + 1.9); R2(XV[1], -BN, ZK - .5, ZK + 1.2); R2(BN, 47, ZK - .5, ZK + 1.2)      # tường kè nam
for s in (-1, 1):
    S2 = lambda a, b, z0, z1: R2(*sorted((s * a, s * b)), z0, z1); S2(BN - .05, BN + 1.7, ZN1 - .9, ZN0 + 1.2); S2(BB_ - .05, BB_ + 1.7, ZB1 - .9, ZB0 + 1.2); S2(BB_ + .1, XTH + .3, ZB1 - .5, ZB1 + 1.2); S2(XTH - .5, XTH + .4, -46, ZB1 + .6)
    S2(5.35, 47, 35.9, 39); S2(4.1, 5.7, 36.0, 37.7); [S2(x - r, x + r, ZT - r, ZT + r) for x, r in ((4.6, .66), (9.4, .66), (14.2, .66), (19.6, .54), (25., .54))]
    S2(35.1, 47, -19.9, 1.9); S2(30.4, 47, -46, -35.2); S2(43.2, 47, -36, 40)               # nhà phụ, vách bắc, hai sườn
R2(-26.4, 26.4, -46, ZC + .3); R2(xb - .8, xb + .8, 18.1, 25.4); R2(27.6, 32.6, 22.7, 24.7); R2(32.4, 38.6, 24.0, 26.6); R2(31.4, 33.6, 26.8, 28.0)      # điện, bình phong, xương
for a_ in DA_: R2(*a_)
NG_ = [(21.4, -9.6), (-5.6, -29.0), (5.6, -29.0)]; [R2(x - .42, x + .42, z - .30, z + .30) for x, z in NG_]      # chân người đứng yên
N_.append('[node name="Ranh" type="StaticBody3D" parent="."]')
for i, (w, d, x_, z_) in enumerate(RANH): SR_.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, 40, {d:.2f})'); N_.append(f'[node name="Ranh{i}" type="CollisionShape3D" parent="Ranh"]{NL}position = Vector3({x_:.2f}, 6, {z_:.2f}){NL}shape = SubResource("ranh_{i}")')
r2 = lambda x0, x1, z0, z1: f'Rect2({min(x0, x1):g}, {z0:g}, {abs(x1 - x0):g}, {z1 - z0:g})'
N_.append(f'[node name="CaoSan" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}cao = {H1:g}{NL}mat = {r2(-70, 70, -60, ZK + .02)}{NL}bac = Array[Rect2]([{r2(-BN - .1, BN + .1, ZN1, ZN0)}]){NL}phia_thap = PackedStringArray("nam")')
N_.append(f'[node name="CaoThem" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}cao = {H2:g}{NL}mat = {r2(-XTH, XTH, -46, ZB1 + .02)}{NL}bac = Array[Rect2]([{r2(-BB_ - .1, BB_ + .1, ZB1, round(ZB1 + (ZB0 - ZB1) * H2 / (H2 - H1), 3))}]){NL}phia_thap = PackedStringArray("nam")')
# ---- gió, tro, sương ----
v3y = lambda ds: 'PackedVector3Array(' + ', '.join(f'{x:.3f}, {y:.3f}, {z:.3f}' for x, y, z in ds) + ')'
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_vet"]{NL}shader = ExtResource("sh_vet"){NL}shader_parameter/mau = Vector3(0.80, 0.72, 0.86)'); N_.append(f'[node name="Gio" type="Node3D" parent="."]{NL}script = ExtResource("s_gio"){NL}chat = SubResource("m_vet")')
N_.append(f'[node name="TroBay" type="Node3D" parent="."]{NL}script = ExtResource("s_tro"){NL}anh = ExtResource("t_tro"){NL}so = 54')
for ten, x, y, z, w, h, k in (('SuongDinh', 0, H1 + 17., -46.0, 130, 9.0, 1), ('SuongVach', -6, H1 + 8., -43.0, 120, 7.0, 0), ('SuongVachT', -40, H1 + 3.4, -37.4, 26, 5.0, 2), ('SuongVachD', 40, H1 + 3.4, -37.4, 26, 5.0, 2), ('SuongGocT', -36, H1 + 1.1, -31.6, 14, 2.2, 2), ('SuongGocD', 36, H1 + 1.1, -31.6, 14, 2.2, 2), ('SuongTay', -40, H1 + 1.1, 5.4, 12, 2.0, 2), ('SuongDong', 40, H1 + 1.1, 5.0, 12, 2.0, 2), ('SuongHam', -35, .9, 20.4, 11, 1.8, 2), ('SuongTayNam', -34, 1.1, 33.6, 22, 2.2, 0), ('SuongDongNam', 34, 1.1, 33.6, 22, 2.2, 0), ('SuongNam', 0, 1.2, 41.0, 90, 2.6, 0)):
    toc, manh = ((.010, .30), (-.008, .40), (.012, .22))[k]; lap = max(1, round(w / 21.3 * (2.4 / h) ** .5, 2))
    SR_.append(f'[sub_resource type="ShaderMaterial" id="m_{ten}"]{NL}render_priority = 1{NL}shader = ExtResource("sh_suong"){NL}shader_parameter/anh = ExtResource("t_suong"){NL}shader_parameter/lap = Vector2({lap}, 1){NL}shader_parameter/toc = {toc}{NL}shader_parameter/manh = {manh}{NL}shader_parameter/mau = Color(0.70, 0.62, 0.77, 1)')
    SR_.append(f'[sub_resource type="QuadMesh" id="{ten}_q"]{NL}material = SubResource("m_{ten}"){NL}size = Vector2({w}, {h})'); N_.append(f'[node name="{ten}" type="MeshInstance3D" parent="."]{NL}position = Vector3({x}, {y:g}, {z}){NL}cast_shadow = 0{NL}mesh = SubResource("{ten}_q")')
# ---- lửa tím, đèn, cửa sổ nhà phụ ----
for i_, mau in (('quang', '0.62, 0.30, 0.95'), ('quang_v', '0.80, 0.50, 0.20')): SR_.append(f'[sub_resource type="ShaderMaterial" id="m_{i_}"]{NL}render_priority = 2{NL}shader = ExtResource("sh_quang"){NL}shader_parameter/mau = Color({mau}, 1)'); SR_.append(f'[sub_resource type="QuadMesh" id="q_{i_}"]{NL}material = SubResource("m_{i_}")')
def quang(ten, x, y, z, to, k='quang'): N_.append(f'[node name="{ten}" type="MeshInstance3D" parent="."]{NL}transform = Transform3D({to:g}, 0, 0, 0, {to:g}, 0, 0, 0, {to:g}, {x:g}, {y:.2f}, {z:g}){NL}cast_shadow = 0{NL}mesh = SubResource("q_{k}")')
def den(ten, x, y, z, mau, nang, tam): N_.append(f'[node name="{ten}" type="OmniLight3D" parent="."]{NL}position = Vector3({x:g}, {y:.2f}, {z:g}){NL}light_color = Color({mau}, 1){NL}light_energy = {nang:g}{NL}omni_range = {tam:g}{NL}distance_fade_enabled = true{NL}distance_fade_begin = 38.0{NL}distance_fade_length = 8.0')
# ---- người (đặt trước lửa vì chậu lửa tìm Người Châm Lửa) ----
DX = 'huong_dung = "xuong"'; RG = lambda v, n_, them='': f'rieng = {v}\n{DX}\nnhip = {n_}' + them
CHAM = [(x + 1.95, z + .25) for x, z in LUA[:3]]; TUA = CHAM + CHAM[1:2]                     # đi lên đi xuống dọc ba chậu tây, đứng bên phải chậu mà rót
NGUOI = [('KeCamHai', 'ke_cam_hai', (NG_[0][0], H1, NG_[0][1]), RG(.5, 3.2)), ('NguoiChamLua', 'nguoi_cham_lua', [(x, z, 7.0, 'rieng') for x, z in TUA], 'toc = 1.0\nnhip = 3.6'), ('LinhDienT', 'linh_ma_cung', (NG_[1][0], H2, NG_[1][1]), RG(.22, 4.6)), ('LinhDienP', 'linh_ma_cung', (NG_[2][0], H2, NG_[2][1]), RG(.25, 4.2))]
v3_ = lambda ds: 'PackedVector3Array(' + ', '.join(f'{x:.2f}, 0, {z:.2f}' for x, z in ds) + ')'
def nap(a_):
    if not any(f'"n_{a_}"' in e for e in ER): ext('Texture2D', f'res://canh/nguoi/{a_}.png', f'n_{a_}'); ext('Texture2D', f'res://canh/nguoi/{a_}_khoi.png', f'k_{a_}')
for ten, a_, cho, them in NGUOI:
    nap(a_); vt_ = f'position = Vector3({cho[0]:.2f}, {cho[1]:.2f}, {cho[2]:.2f}){NL}' if isinstance(cho, tuple) else f'duong = {v3_([d[:2] for d in cho])}{NL}dung_tai = PackedFloat32Array({", ".join(str(d[2]) for d in cho)}){NL}nhin_tai = PackedStringArray({", ".join(chr(34) + d[3] + chr(34) for d in cho)}){NL}'
    N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_nguoi"){NL}{vt_}anh = ExtResource("n_{a_}"){NL}khoi = ExtResource("k_{a_}"){NL}{them}')
for i, (x, z) in enumerate(LUA): N_.append(f'[node name="LuaTim{i}" type="Node3D" parent="."]{NL}position = Vector3({x:g}, {H1 + YLUA:.2f}, {z:g}){NL}script = ExtResource("s_lua"){NL}co = 1.35{NL}nang_den = 1.7{NL}tam_den = 8.0'); quang(f'QuangTim{i}', x, H1 + YLUA + .5, z, 6.4)
for i, (x, z) in enumerate(DEN_): quang(f'QuangDen{i}', x, H2 + 4.36, z + .4, 3.6)
den('DenCua', 0, H2 + 3.0, ZT + 1.6, '0.68, 0.42, 1.0', 1.3, 8.0)
for s, t_ in ((-1, 'T'), (1, 'D')):
    for j, dz in enumerate((-6.0, .0, 6.0)): quang(f'QuangCua{t_}{j}', s * 36.4, H1 + 2.7, -9 + dz, 3.4, 'quang_v')
    den(f'DenNha{t_}', s * 34.6, H1 + 2.6, -9, '1.0, 0.72, 0.40', 1.1, 8.5)
# ---- hồn trong lưỡi hái, khe cửa đồng ----
for i, (k, (x, z)) in enumerate(zip(KG, GIA)):
    k_, ch = {'gia_hai': ('hon', CHO_L), 'gia_hai_n': ('hon_n', CHO_LN), 'gia_hai_lon': ('hon_lon', CHO_LL)}[k]; SR_.append(f'[sub_resource type="ShaderMaterial" id="m_hon{i}"]{NL}render_priority = 2{NL}shader = ExtResource("sh_hon"){NL}shader_parameter/sang = 0.16{NL}shader_parameter/pha = {i * 1.7:.1f}'); N_.append(f'[node name="Hon{i}" type="MeshInstance3D" parent="."]{NL}position = Vector3({x + ch[0]:.3f}, {H1 + ch[1]:.3f}, {z + ch[2]:.3f}){NL}cast_shadow = 0{NL}mesh = ExtResource("m_{k_}"){NL}material_override = SubResource("m_hon{i}"){NL}script = ExtResource("s_hon")' + (f'{NL}ngu = 0.34{NL}tam_ngoai = 7.5' if k == 'gia_hai_lon' else ''))
for t_, sz, vt_, ng_ in (('KheCua', (2.6, 6.0), f'position = Vector3(0, {H2 + 3.5:.2f}, {ZC + .32:.2f})', 0), ('KheSan', (3.4, 5.2), f'transform = Transform3D(1, 0, 0, 0, 0, 1, 0, -1, 0, 0, {H2 + .262:.3f}, {ZC + 3.0:.2f})', 1)):
    SR_.append(f'[sub_resource type="ShaderMaterial" id="m_{t_}"]{NL}render_priority = 1{NL}shader = ExtResource("sh_khe"){NL}shader_parameter/ngang = {ng_}.0'); SR_.append(f'[sub_resource type="QuadMesh" id="q_{t_}"]{NL}material = SubResource("m_{t_}"){NL}size = Vector2{sz}'); N_.append(f'[node name="{t_}" type="MeshInstance3D" parent="."]{NL}{vt_}{NL}cast_shadow = 0{NL}mesh = SubResource("q_{t_}")')
# ---- quạ: kiếm ăn ở bãi đất đông nam, bay lên đậu lan can ----
YLC = H1 + 1.02; QUA_ = [('QuaSan', [(27.4, 0., 29.4), (29.2, 0., 30.2), (26.8, 0., 27.6), (30.4, 0., 28.8)], [(24.6, YLC, ZK + .2), (28.8, YLC, ZK + .2), (32.8, YLC, ZK + .2)], 31, .8)]
for ten, ch, da_, hat, so in QUA_: N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_se"){NL}anh = ExtResource("t_qua"){NL}ti = 0.46{NL}so = {so}{NL}hat = {hat}{NL}cho = {v3y(ch)}{NL}dau = {v3y(da_)}')
N_.append(f'[node name="LoiDan" type="Node" parent="."]{NL}script = ExtResource("s_dan"){NL}chu = "Ma Cung: Tiền Điện. Sân vắng, cửa đồng vẫn đóng."')
# ---- cổng ----
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, x_, z_, w, d, kh, them in (('Nam', 0., 37.6, 8.0, 1.2, 'toi = "res://canh/hac_vuc/te_dan/te_dan.tscn"\ncong_den = "Bac"', 'vao = Vector3(0, 0, -4)\nhuong_vao = "len"'), ('Bac', 0., ZC + .9, 5.6, 1.2, 'khoa = "Cửa đồng đóng kín. Trong khe có ánh tím."', 'vao = Vector3(0, 0, 3.6)\nhuong_vao = "xuong"'), ('HamNguc', xm, ZK + 2.3, 3.0, 1.2, 'khoa = "Cửa gỗ mục, cài then từ bên trong."', 'vao = Vector3(0, 0, 2.6)\nhuong_vao = "xuong"')):
    SR_.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 40, {d})'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_:g}, 0, {z_:g}){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{kh}{NL}{them}'); N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 0.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR_) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.36, 0.31, 0.42, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.45, 0.40, 0.52, 1)'), ('light_color = Color(1, 0.92, 0.78, 1)', 'light_color = Color(0.98, 0.93, 0.97, 1)'), ('ambient_light_color = Color(0.66, 0.72, 0.9, 1)', 'ambient_light_color = Color(0.77, 0.74, 0.82, 1)'),
               ('adjustment_saturation = 1.1', 'adjustment_saturation = 1.0'), ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 62.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 80.0'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.03'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\ncay_roi = PackedStringArray("khong_co")\nco_buom = false\nco_tia = false\nmau_hat = Color(0.72, 0.5, 1, 0.6)\n\n[node name="ChienDau"')): sua(a_, b_)
sua('script = ExtResource("mq")\n', 'script = ExtResource("mq")\nvung_lui = Rect2(-30, -40, 60, 14)\nlui_them = 1.22\n')
sua('mesh = SubResource("mesh_nen")' + NL, 'mesh = ExtResource("m_nen")' + NL + 'material_override = SubResource("mat_nen")' + NL + 'cast_shadow = 0' + NL)
for k in ('mat_them', 'co_kho', 'co_kho_n', 'co_lau_n'): f'mesh = ExtResource("m_{k}")' + NL in c and sua(f'mesh = ExtResource("m_{k}")' + NL, f'mesh = ExtResource("m_{k}")' + NL + 'cast_shadow = 0' + NL, -1)
open(TEP, 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat; atlas', at.cur, at2.cur, at3.cur, 'ranh', len(RANH), 'nguoi', len(NGUOI), 'tam giac', sum(len(MH[p[0]].v) // 3 for p in P))
