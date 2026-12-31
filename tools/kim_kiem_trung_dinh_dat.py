# Phần cuối của tools/kim_kiem_trung_dinh.py: đặt vật, va chạm, bốn thầy và trùm, người, biển mây, đèn, cổng.
P = []
def add(k, x, z, y=0., q=0.): P.append((k, x, y, z, q))
for k in ('loi_lon', 'mep_lon', 'mep_lon_2', *[f'dao_{k}' for k in DAO], 'dao_chieu', 'da_bac', *[f'dao_nho_{i}' for i in range(len(DAON))], 'ngon_da', 'bac_lon', 'bac_nam', 'tuong_do', 'xich'): add(k, 0, 0)
add('xich_chieu', 0, 0, HL)
for k, (t, x, z, q, L) in CAU_.items(): add(t, x, z, 0, q)
add('tru_bac', 0, -.4); add('vanh_da', 0, -1.7, 1.0); add('kiem_vang', 0, .5, 1.25)
for e in (-1, 1): add('lau_to', e * 11.6, -16.2); add('lau_nho', e * 17, -16.0); add('co_den', e * 13.6, -13.4)
for i, (x, z, y) in enumerate(((-10.6, -12.6, 0), (10.6, -12.6, 0), (-20.6, 0.2, 0), (20.6, 0.2, 0), (-14.2, 12.8, 0), (14.2, 12.8, 0), (-41.4, -20.4, 0), (41.2, 17.0, 0), (-10.9, 34.6, HL))): add(f'kiem_kl_{(i * 3 + i // 4) % 4}', x, z, y)
KL = [(p[1], p[3]) for p in P if p[0].startswith('kiem_kl')]
DEN_ = [(-6.6, 16.6, 0, 'den_to'), (6.6, 16.6, 0, 'den_to'), (-6.4, 30.4, HL, 'den_to'), (6.4, 30.4, HL, 'den_to'), (-7.4, -14.6, 0, 'den_vua'), (7.4, -14.6, 0, 'den_vua'), (-23.2, -4.0, 0, 'den_vua'), (23.2, -4.0, 0, 'den_vua'), (-22.4, 5.4, 0, 'den_vua'), (22.4, 5.4, 0, 'den_vua'),
        (-40.8, 17.0, 0, 'den_vua'), (-31.4, 18.8, 0, 'den_vua'), (-30.4, -22.6, 0, 'den_vua'), (-40.6, -16.4, 0, 'den_vua'), (30.4, -22.6, 0, 'den_vua'), (40.6, -16.4, 0, 'den_vua'), (31.4, 18.8, 0, 'den_vua'), (40.4, 11.2, 0, 'den_vua')]
for x, z, y, k in DEN_: add(k, x, z, y)
CAY = [(-17.2, -13.0, 0, 'tung_0', 2.2), (17.2, -13.0, 0, 'tung_1', 2.), (18.4, 12.4, 0, 'bui_do_1', 1.3), (-18.4, 12.4, 0, 'bui_do_0', 1.4), (-41.2, -22.4, 0, 'tung_1', 2.), (40.4, -22.8, 0, 'tung_0', 2.2), (-41.8, 12.2, 0, 'bui_do_1', 1.4), (41.8, -17.8, 0, 'bui_do_0', 1.3), (-5.2, -15.0, 0, 'bui_do_1', 1.2), (-23.2, 2.2, 0, 'bui_do_1', 1.2), (10.4, 15.6, 0, 'bui_do_0', 1.3), (-11.0, 31.4, HL, 'tung_1', 2.), (11.2, 38.2, HL, 'bui_do_1', 1.3), (11.6, 31.6, HL, 'bui_do_0', 1.3)]
for x, z, y, k, _ in CAY: add(k, x, z, y)
add('mieu', 39.6, 10.0 - 1.4)
MA = [(-35.4, -19.4), (-39.8, -20.8), (-34.0, -23.0), (-32.0, -16.6), (35.4, -19.4), (39.8, -20.8), (34.0, -23.0), (32.0, -16.6), (-35.4, 14.6), (-39.8, 13.2), (-34.0, 11.0), (-32.0, 17.4), (35.4, 14.6), (39.0, 15.8), (34.0, 11.0), (32.0, 17.4), (0, -9)]
g = np.random.default_rng(77); VATC = [(x, z, 1.5) for x, z in KL] + [(x, z, 1.5) for x, z, _, _ in DEN_] + [(x, z, a + .4) for x, z, _, _, a in CAY] + [(39.6, 8.6, 2.4)] + [(x, z, 1.5) for x, z in MA] + [(8.4, 34.8, 1.8)] + [(e * 11.6, -16.4, 4) for e in (-1, 1)] + [(e * 17, -16.4, 2.4) for e in (-1, 1)] + [(e * 13.6, -13.4, 1.4) for e in (-1, 1)]
def dgd(x, z, D): return float(dg_f(np.array([[x]], np.float32), np.array([[z]], np.float32), D)[0, 0])
def thua(x, z, ds, r=1.5): return all(math.hypot(x - a, z - b) > q for a, b, q in VATC) and all(math.hypot(x - a, z - b) > r for a, b, *_ in ds) and toi_loi_cau(x, z) > 2.8 and toi_loi_cau(x, z - 3) > 2.2
NHO = []
for thu in range(9000):                                                                      # kiếm nhỏ cắm dọc rìa đảo, chừa giữa sân cho trận đánh
    i = int(g.integers(6)); y = 0.
    if i < 3: x, z = g.uniform(-25, 25), g.uniform(-18, 18); d = dgd(x, z, LON); ok = 1.3 < d < 5.4 and dgd(x, z, SAN) < 1.6 and abs(x) > 5.6 and not (z < -14.4)
    elif i < 5: k = list(DAO)[int(g.integers(4))]; a, b, p, q = DAOT[k]; x, z = a + g.uniform(-p, p), b + g.uniform(-q, q); d = dgd(x, z, DAO[k]); ok = 1.1 < d < 3.0
    else: x, z = g.uniform(-13, 13), g.uniform(27, 40); ok = dgd(x, z, CHIEU) > 1.4 and abs(x) > 4.8 and not (x > 0 and 30 < z < 38.6); y = HL
    if ok and thua(x, z, NHO): NHO.append((x, z, y))
    if len(NHO) >= 74: break
for i, (x, z, y) in enumerate(NHO): add(f'kiem_nho_{(i * 7) % 8}' if i % 5 < 3 else f'kiem_to_{i % 12}', x, z, y)
CO_D = []
for thu in range(9000):
    i = int(g.integers(5)); y = 0.
    if i < 2: x, z = g.uniform(-25, 25), g.uniform(-18, 18); ok = dgd(x, z, LON) > .9 and dgd(x, z, SAN) < -.2 and abs(x) > 5.2
    elif i < 4: k = list(DAO)[int(g.integers(4))]; a, b, p, q = DAOT[k]; x, z = a + g.uniform(-p, p), b + g.uniform(-q, q); ok = dgd(x, z, DAO[k]) > .8 and math.hypot((x - a) / 5.2, (z - b) / 4.2) > 1
    else: x, z = g.uniform(-13, 13), g.uniform(27, 40); ok = dgd(x, z, CHIEU) > 1. and abs(x) > 4.6; y = HL
    if ok and thua(x, z, NHO + CO_D, 1.2): CO_D.append((x, z, y))
    if len(CO_D) >= 44: break
for i, (x, z, y) in enumerate(CO_D): add(f'co_kho_{i % 2}', x, z, y)
for k, x, y, z, q in P:                                                                      # tự kiểm: không vật nào đứng trong lối qua cầu
    if not (x == 0 and z == 0) and not k.startswith('cau_') and toi_loi_cau(x, z) < 2.4: raise SystemExit(f'CHẮN LỐI CẦU: {k} ở ({x}, {z}), cách lối {toi_loi_cau(x, z):.1f}')
print('kiem nho', len(NHO), 'co', len(CO_D)); moc('dat')
_D = open(os.path.join(here, 'kim_chien_truong_co_dat.py'), encoding='utf8').read(); i_ = _D.index('def luu(m, tep)'); dung_ = globals()['dung']
MUON = sorted({p[0] for p in P} - set(MH)); dung = {p[0] for p in P} & set(MH); exec(_D[i_:_D.index("at.im.save(OUT")], globals())
at.im.save(OUT + 'bang_mau.png'); mesh = {k: RES + f'{k}.obj' for k in MH} | {k: CN + f'{k}.obj' for k in MUON}
for k in MUON:
    assert os.path.exists(G + mesh[k].replace('res:/', '')), k
    if k.startswith('den_'): HV[k] = [(1.3 if k == 'den_to' else 1.0, 1.0 if k == 'den_to' else .8, 0, 0)]
    if k.startswith('kiem_to_'): HV[k] = [(.7, .6, 0, 0)]
SP = (0., 37.6); cay_ = [k for k in MH if k.startswith(('bui_do', 'tung_', 'co_den'))]; vach_ = [k for k in MH if k.startswith(('loi_', 'mep_', 'dao_', 'da_bac', 'ngon_', 'bac_'))]
MAT = {'mat_dt': (RES + 'bang_mau.png', [k for k in MH if k not in cay_ + vach_]), 'mat_cay': (RES + 'bang_mau.png', cay_), 'mat_vach': (RES + 'bang_mau.png', vach_), 'mat_cn': (CN + 'bang_mau.png', [k for k in MUON if not k.startswith('co_kho')]), 'mat_cn_co': (CN + 'bang_mau.png', [k for k in MUON if k.startswith('co_kho')])}
TEP = OUT + 'kiem_trung_dinh.tscn'; n = viet_canh(G, 'KiemTrungDinh', RES + 'nen.png', W0, D0, spawn=SP, gioi_min=(-44.6, -26.6), gioi_max=(44.6, 47.), quai=True, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=MAT, hop_va_cham=HV, den=(), out=TEP)
# ---- viền chặn: quanh mép đảo, hai bên cầu, quanh trụ, tường bắc ----
def chan_mep(P_, k, bo):
    q = to_(P_, k); q = [tuple((np.array(a) + b) / 2) if j else a for a, b in zip(q, q[1:] + q[:1]) for j in (0, 1)]; q = q + q[:1]
    for (x0, z0), (x1, z1) in zip(q, q[1:]):
        if bo((x0 + x1) / 2, (z0 + z1) / 2): continue
        L = math.hypot(x1 - x0, z1 - z0); nx, nz = (z1 - z0) / L, -(x1 - x0) / L; RANH.append((L + .5, 1.2, (x0 + x1) / 2 + nx * .6, (z0 + z1) / 2 + nz * .6, -math.degrees(math.atan2(z1 - z0, x1 - x0))))
chan_mep(LON, .955, lambda x, z: gan_cau(x, z, 1.55) or (abs(x) < 4.6 and z > 14))
for k in DAO: chan_mep(DAO[k], .92, lambda x, z: gan_cau(x, z, 1.55))
for k, (a, b) in CAU.items():
    a, b = np.array(a), np.array(b); L = np.hypot(*(b - a)); d = (b - a) / L; nn = np.array((-d[1], d[0])); c_ = (a + b) / 2; q = -math.degrees(math.atan2(d[1], d[0]))
    for s in (1, -1): x, z = c_ + nn * s * 1.85; RANH.append((L + .9, .9, x, z, q))
for e in (-1, 1): R2(e * 4.4 if e > 0 else -5.6, 5.6 if e > 0 else -4.4, 16.6, 28.6); R2(e * 5.4 if e > 0 else -9, 9 if e > 0 else -5.4, 20.6, 27.2); R2(3.2 if e > 0 else -4.6, 4.6 if e > 0 else -3.2, 40, 52)
R2(-21, -4.6, -21, -15.3); R2(4.6, 21, -21, -15.3); R2(-5, 5, -19, -16.7)
def bao_dg(P_, day=1.2):                                                                     # đa giác xuôi chiều kim đồng hồ nhìn từ trên: chặn phía ngoài
    for (x0, z0), (x1, z1) in P_: L = math.hypot(x1 - x0, z1 - z0); nx, nz = (z1 - z0) / L, -(x1 - x0) / L; RANH.append((L + .3, day, (x0 + x1) / 2 + nx * (day / 2 - .5), (z0 + z1) / 2 + nz * (day / 2 - .5), -math.degrees(math.atan2(z1 - z0, x1 - x0))))
bao_dg([((-13, 30), (-9, 26.6)), ((9, 26.6), (13, 30)), ((13, 30), (13.6, 36)), ((13.6, 36), (10, 40.6)), ((10, 40.6), (3.2, 40.6)), ((-3.2, 40.6), (-10, 40.6)), ((-10, 40.6), (-13.6, 36)), ((-13.6, 36), (-13, 30)), ((-9, 26.6), (-4.4, 27.2)), ((4.4, 27.2), (9, 26.6))])
for i in range(12): t = i / 12 * math.pi; RANH.append((10.6 * abs(math.cos(t)) ** .2 if 0 else 2.9, .8, 5.1 * math.cos(2 * t), -.4 + 4.2 * math.sin(2 * t), -math.degrees(math.atan2(4.2 * math.cos(2 * t), -5.1 * math.sin(2 * t)))))
R2(-4, 4, -2.8, 2)

# ======================== cảnh ========================
c = open(TEP, encoding='utf8').read(); ER, SR_, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
for s_, i_ in (('nguoi_cho', 's_nguoi'), ('cong_canh', 's_cong'), ('do_hoa_nhe', 's_nhe'), ('loi_dan', 's_dan'), ('mat_cao', 's_cao'), ('gio_bien', 's_gio'), ('quang_lua', 's_quang'), ('tuyet_roi', 's_tuyet')): ext('Script', f'res://canh/{s_}.gd', i_)
for k, i_ in (('vet_gio', 'sh_vet'), ('quang_tron', 'sh_quang'), ('may_bien', 'sh_may')): ext('Shader', f'res://canh/khong_khi/{k}.gdshader', i_)
ext('Texture2D', RES + 'nen_chieu.png', 't_chieu'); ext('Texture2D', CN + 'vuc.png', 't_vuc')
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
sua('res://canh/khong_khi/nen.gdshader', 'res://canh/khong_khi/nen_ke.gdshader')
for k, bk in (('mat_cay', 2.4), ('mat_vach', .1)): i_ = c.index(f'id="{k}"'); j_ = c.index('ban_kinh = 1.9', i_); c = c[:j_] + f'ban_kinh = {bk}' + c[j_ + 14:]
N_.append('[node name="Ranh" type="StaticBody3D" parent="."]')
for i, (w, d, x_, z_, q) in enumerate(RANH): SR_.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, 40, {d:.2f})'); N_.append(f'[node name="Ranh{i}" type="CollisionShape3D" parent="Ranh"]{NL}position = Vector3({x_:.2f}, 6, {z_:.2f}){NL}' + (f'rotation_degrees = Vector3(0, {q:.1f}, 0){NL}' if q else '') + f'shape = SubResource("ranh_{i}")')
v4 = lambda ds: 'PackedVector4Array(' + ', '.join(f'{x:.2f}, {y:.2f}, {z:.2f}, {k:g}' for x, y, z, k in ds) + ')'; v3q = lambda ds: 'PackedVector3Array(' + ', '.join(f'{q:.3f}' for p in ds for q in p) + ')'
# ---- mặt cao: bậc lớn, chiếu nghỉ, bậc nam ----
cao_ = lambda ten, *ds: N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}' + NL.join(ds))
CV_ = [(-13, 30), (-9, 26.6), (-4.4, 26.6), (-4.4, ZB), (4.4, ZB), (4.4, 26.6), (9, 26.6), (13, 30), (13.6, 36), (10, 40.6), (3.2, 40.6), (3.2, 40.2), (-3.2, 40.2), (-3.2, 40.6), (-10, 40.6), (-13.6, 36)]
cao_('CaoChieu', 'da_giac = PackedVector2Array(' + ', '.join(f'{x:g}, {z:g}' for x, z in CV_) + ')', f'cao = {HL:g}', f'bac = Array[Rect2]([Rect2(-4.4, {ZB - SB:g}, 8.8, {SB:g})])', 'phia_thap = PackedStringArray("bac")')
cao_('CaoBacNam', f'cau = {v3q([(0, HL, 40.2), (0, HL - 6, 51.2)])}', 'cau_rong = 6.4', 'cau_vong = 0.0')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_chieu"]{NL}shader = ExtResource("sh_dat"){NL}shader_parameter/anh = ExtResource("t_chieu")'); SR_.append(f'[sub_resource type="PlaneMesh" id="q_chieu"]{NL}material = SubResource("m_chieu"){NL}size = Vector2(28, 15)'); N_.append(f'[node name="NenChieu" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, {HL:g}, 33.5){NL}cast_shadow = 0{NL}mesh = SubResource("q_chieu")')
# ---- biển mây ba lớp, núi đêm xa ----
for i, (y, w, d, z, ph, kin, dam, co, toc, m1, m2, m3) in enumerate(((-17, 260, 170, -20, .72, 1., 1., .040, '0.35, 0.04', '0.10, 0.12, 0.30', '0.20, 0.23, 0.47', '0.38, 0.41, 0.70'), (-13.5, 220, 150, -14, .50, 0., .78, .055, '0.60, 0.06', '0.15, 0.17, 0.38', '0.28, 0.31, 0.58', '0.50, 0.54, 0.83'), (-10, 200, 130, -8, .36, 0., .55, .075, '0.95, 0.10', '0.24, 0.27, 0.52', '0.38, 0.42, 0.70', '0.62, 0.66, 0.93'))):
    SR_.append(f'[sub_resource type="ShaderMaterial" id="m_may{i}"]{NL}render_priority = {i - 3}{NL}shader = ExtResource("sh_may"){NL}shader_parameter/toi = Color({m1}, 1){NL}shader_parameter/vua = Color({m2}, 1){NL}shader_parameter/sang = Color({m3}, 1){NL}shader_parameter/phu = {ph:g}{NL}shader_parameter/kin = {kin:g}{NL}shader_parameter/dam = {dam:g}{NL}shader_parameter/co = {co:g}{NL}shader_parameter/toc = Vector2({toc}){NL}shader_parameter/lech = {i * 37.}')
    SR_.append(f'[sub_resource type="PlaneMesh" id="q_may{i}"]{NL}material = SubResource("m_may{i}"){NL}size = Vector2({w}, {d})'); N_.append(f'[node name="May{i}" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, {y:g}, {z}){NL}cast_shadow = 0{NL}mesh = SubResource("q_may{i}")')
SR_.append(f'[sub_resource type="StandardMaterial3D" id="m_vuc"]{NL}shading_mode = 0{NL}disable_fog = true{NL}albedo_texture = ExtResource("t_vuc"){NL}texture_filter = 0'); SR_.append(f'[sub_resource type="QuadMesh" id="q_vuc"]{NL}material = SubResource("m_vuc"){NL}size = Vector2(230, 90)'); N_.append(f'[node name="NuiDem" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, -6, -84){NL}cast_shadow = 0{NL}mesh = SubResource("q_vuc")')
# ---- tuyết rơi, gió ----
N_.append(f'[node name="TuyetRoi" type="Node3D" parent="." node_paths=PackedStringArray("muc_tieu")]{NL}script = ExtResource("s_tuyet"){NL}muc_tieu = NodePath("../NhanVat"){NL}so_hat = 480')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_vet"]{NL}shader = ExtResource("sh_vet"){NL}shader_parameter/mau = Vector3(0.7, 0.75, 1.0)'); N_.append(f'[node name="Gio" type="Node3D" parent="."]{NL}script = ExtResource("s_gio"){NL}chat = SubResource("m_vet"){NL}huong = Vector3(0.98, 0, 0.2)')
# ---- đèn đá, ánh kiếm vàng, ánh máu ----
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_quang_v"]{NL}render_priority = 2{NL}shader = ExtResource("sh_quang"){NL}shader_parameter/mau = Color(0.44, 0.27, 0.09, 1)')
YD = {'den_to': 3.7, 'den_vua': 2.8}
N_.append(f'[node name="QuangDen" type="MultiMeshInstance3D" parent="."]{NL}material_override = SubResource("m_quang_v"){NL}cast_shadow = 0{NL}script = ExtResource("s_quang"){NL}cho = {v4([(x, y + YD[k], z + .9, 5.4 if k == "den_to" else 4.2) for x, z, y, k in DEN_] + [(0, 5.6, 1.4, 9.), (39.6, 1.5, 9.2, 3.4)])}')
def den(ten, x, y, z, mau, nang, tam): N_.append(f'[node name="{ten}" type="OmniLight3D" parent="."]{NL}position = Vector3({x:g}, {y:.2f}, {z:g}){NL}light_color = Color({mau}, 1){NL}light_energy = {nang:g}{NL}omni_range = {tam:g}{NL}distance_fade_enabled = true{NL}distance_fade_begin = 80.0{NL}distance_fade_length = 8.0')
for i, (x, z, y, k) in enumerate(DEN_): den(f'DenDa{i}', x, y + YD[k] - .5, z + 1.7, '1.0, 0.70, 0.36', 4.6 if k == 'den_to' else 3.6, 12.0 if k == 'den_to' else 9.5)
den('AnhKiem', 0, 5.0, 4.4, '1.0, 0.76, 0.40', 4.2, 14.); den('AnhMau', 0, 1.6, 3.4, '1.0, 0.24, 0.20', 1.8, 8.); den('DenMieu', 39.6, 1.8, 10.4, '1.0, 0.72, 0.38', 2.6, 7.)
for e in (-1, 1): den(f'DenLau{"T" if e < 0 else "D"}', e * 11.6, 2.4, -14.2, '1.0, 0.70, 0.38', 2.6, 9.)
# ---- người, lời dẫn ----
for ten, a_, (x, z), them in (('CoThanhLoanGiuTru', 'co_thanh_loan_ngoi', (-2.2, 5.6), 'rieng = 1.0\nnhip = 5.0'), ('ThamTung', 'tham_tung', (8.4, 34.8), 'huong_dung = "xuong"\nrieng = 0.6\nnhip = 6.0')): ext('Texture2D', f'res://canh/nguoi/{a_}.png', f'n_{a_}'); ext('Texture2D', f'res://canh/nguoi/{a_}_khoi.png', f'k_{a_}'); N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_nguoi"){NL}position = Vector3({x:g}, {HL if z > 28 else 0:g}, {z:g}){NL}anh = ExtResource("n_{a_}"){NL}khoi = ExtResource("k_{a_}"){NL}{them}')
N_.append(f'[node name="LoiDan" type="Node" parent="."]{NL}script = ExtResource("s_dan"){NL}chu = "Bốn thầy cũ giữ bốn đảo. Hạ đủ bốn, cái bóng mới xuống sân."')
sua('script = ExtResource("cd")\n', 'script = ExtResource("cd")\nhoi_sinh = 16.0\nvat_giua = Array[Vector4]([Vector4(0, -0.4, 6.6, 5.7)])\n')
# ---- cổng nam: xuống bậc về Chân Núi ----
N_.append('[node name="Cong" type="Node3D" parent="."]')
SR_.append(f'[sub_resource type="BoxShape3D" id="hop_cong_Nam"]{NL}size = Vector3(6.2, 40, 1.0)'); N_.append(f'[node name="Nam" type="Area3D" parent="Cong"]{NL}position = Vector3(0, 0, 43.4){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}toi = "res://canh/kim/kiem_trung_chan_nui/kiem_trung_chan_nui.tscn"{NL}cong_den = "Bac"{NL}vao = Vector3(0, 0, -5.4){NL}huong_vao = "len"'); N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/Nam"]{NL}position = Vector3(0, 0.5, 0){NL}shape = SubResource("hop_cong_Nam")')
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR_) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
import re; m_ = re.search(r'path="res://canh/khong_khi/nen_ke.gdshader" id="([^"]+)"', c); c = c.replace('ExtResource("sh_dat")', f'ExtResource("{m_.group(1)}")')
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.10, 0.12, 0.26, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.25, 0.27, 0.46, 1)'), ('fog_density = 0.0015', 'fog_density = 0.0016'), ('light_color = Color(1, 0.92, 0.78, 1)\nlight_energy = 0.8', 'light_color = Color(0.86, 0.88, 1.0, 1)\nlight_energy = 0.46'),
               ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 70.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 80.0'), ('ambient_light_color = Color(0.66, 0.72, 0.9, 1)', 'ambient_light_color = Color(0.72, 0.70, 0.84, 1)'), ('ambient_light_energy = 0.42', 'ambient_light_energy = 0.46'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.03'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\ncay_roi = PackedStringArray("khong_co")\nco_buom = false\nco_tia = false\nmau_hat = Color(0.8, 0.85, 1, 0.4)\n\n[node name="ChienDau"')): sua(a_, b_)
for k in ('co_kho_0', 'co_kho_1', 'ngon_da', *[f'dao_nho_{i}' for i in range(len(DAON))]): f'mesh = ExtResource("m_{k}")' in c and sua(f'mesh = ExtResource("m_{k}")' + NL, f'mesh = ExtResource("m_{k}")' + NL + 'cast_shadow = 0' + NL, -1)
open(TEP, 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat; atlas', at.cur, 'ranh', len(RANH), 'tam giac', sum(len(MH[p[0]].v) // 3 for p in P if p[0] in MH), 'muon', len(MUON))
