# Phần cuối của tools/moc_rung_tro.py: đặt vật, va chạm, người, quái, khói, nắng, tro, cổng.
P = []; RANH = []
def add(k, x, z, y=0., q=0.): P.append((k, x, y, z, q))
def R2(x0, x1, z0, z1, q=0.): RANH.append((x1 - x0, z1 - z0, (x0 + x1) / 2, (z0 + z1) / 2, q))
def ranh_doan(a, b, day=.6, them=.3): a, b = np.array(a, float), np.array(b, float); c_ = (a + b) / 2; d_ = b - a; RANH.append((float(np.hypot(*d_)) + them, day, float(c_[0]), float(c_[1]), -math.degrees(math.atan2(d_[1], d_[0]))))
for i, (x, z, R) in enumerate(GOC): add(f'goc_{i}', x, z); add(f'than_goc_{i}', x, z); R2(x - R * 1.15, x + R * 1.15, z - R * .75, z + R * .75); R2(x - R * .7, x + R * .7, z - R * 1.1, z + R * 1.1)
for i, (x, z, R) in enumerate(CO_THU): add(f'ct_{i}', x, z); add(f'than_ct_{i}', x, z); R2(x - R * 1.25, x + R * 1.25, z - R * .8, z + R * .8); R2(x - R * .8, x + R * .8, z - R * 1.2, z + R * 1.2)
for i, (A, B, R) in enumerate(DO): add(f'do_{i}', 0, 0); add(f'than_do_{i}', 0, 0); ranh_doan(A, B, R * 1.9, 0)
for i, (A, B, h, r0) in enumerate(VOM): add(f'vom_{i}', 0, 0); ranh_doan(A, B, .8, .9)
for i, (x, z, s, tl) in enumerate(SONG): add(f'song_{i}', x, z); add(f'tan_{i}', x, z)
add('song_4', 45.4, -39.6); add('tan_4', 45.4, -39.6); add('cau_day', 0, 0); add('luong', 0, 0)
for i, (x, z) in enumerate(CON): add(f'non_{i % 3}', x + .1 * math.sin(i * 5), z, .28)
R2(VD[0], VD[2], 17.6, 26.6)
KM = {0: ('kho_0', 'kho_3'), 1: ('kho_1', 'kho_4'), 2: ('kho_2', 'kho_5')}
for i, (x, z, k) in enumerate(KHO): add(KM[k][i % 2], x, z)
add('den_vuon', 17.6, 28.4); add('thung', 41.6, 27.6); add('thung_b', 42.4, 18.2); add('xeng', 15.6, 26.2); add('binh', 16.2, 17.4)
def ban(x, z, le=0.): return min(gan(x, z, BACC) - 3.2, gan(x, z, TAYC) - 3., gan(x, z, DONGC) - 3.) > le and not (VR[0] - 2.4 - le < x < VR[2] + 2.6 + le and VR[1] - 2.6 - le < z < VR[3] + 2.2 + le)
VAT = [(x, z, R * 1.6) for x, z, R in GOC] + [(x, z, R * 1.6) for x, z, R in CO_THU] + [(x, z, 1.4) for x, z, _ in KHO] + [(x, z, 3.2) for x, z in YEU] + [(x, z, 2.4) for x, z in YEUN] + [(x, z, 1.6) for x, z in (CT, BT, HT_)] + [(x, z, 1.6) for x, z in QUY]
xa_vat = lambda x, z, le=0.: all(math.hypot(x - a, z - b) > r + le for a, b, r in VAT) and all(gan(x, z, [A, B]) > R + .9 + le for A, B, R in DO) and all(gan(x, z, [A, B]) > .9 + le for A, B, *_ in VOM)
trong_bai = lambda x, z: ((x - 24) / 13) ** 2 + ((z + 17) / 8.6) ** 2 < 1 or ((x + 27) / 10.5) ** 2 + ((z - 19) / 6.5) ** 2 < 1      # chỗ đánh để trống
for x, z, k in ((18.6, 12.0, 'da_2'), (23.2, 11.6, 'da_0'), (29.6, 11.8, 'da_2'), (35.0, 11.7, 'da_1'), (43.8, 21.6, 'da_0'), (42.6, 24.0, 'da_1'), (45, -12.4, 'da_0'), (43.4, -11.4, 'da_1'), (41.6, -5.4, 'da_2'), (-49, 27, 'da_to'), (-14, 39.8, 'da_to'), (18, 40.2, 'da_2'), (36.4, 38.6, 'da_to'), (6, 39.8, 'da_2'), (-32, 38.4, 'da_to'), (-5.4, -30.6, 'da_1'), (-22.4, -31.6, 'da_0'), (-45, -14.8, 'da_1'), (5.4, 15.2, 'da_1'), (12.6, 30.4, 'da_0')): add(k, x, z)
VAT += [(p[1], p[3], 1.5) for p in P if p[0].startswith('da_')]
for x, z, k in ((-34.4, -13.6 - 2.4, 'gn_1'), (-14.6, -29.6, 'gn_0'), (-7.6, -8.4, 'gn_2'), (-22.6, 5.6, 'gn_1'), (-39.4, 26.6, 'gn_0'), (14.6, 8.6 + 1.6, 'gn_2'), (-1.6, 14.6, 'gn_1'), (2.6, 33.4, 'gn_1'), (44.2, 31.0 - .8, 'gn_0'), (36.6, 31.8, 'gn_2'), (6.6, -26.6, 'gn_2'), (43.6, -20.0, 'gn_1'), (-41.6, -4.4 + 1.8, 'gn_2'), (-5.8, -20.4, 'gn_1')):
    if ban(x, z) and xa_vat(x, z, -.4): add(k, x, z); VAT.append((x, z, 1.4))
    else: print('bo goc nho', x, z)
g = np.random.default_rng(12); n_ = 0                                                          # cây cháy con, cỏ khô rải theo cụm, dày ở rìa, thưa ở giữa
for x, z, k in ((-43, -21.6, 'kho_4'), (-24.4, -32.4, 'kho_to'), (-15.4, -33.4, 'kho_3'), (-37.2, -29.4, 'kho_5'), (12.6, -33.2, 'kho_4'), (21.4, -33.0, 'kho_to2'), (32.4, -32.0, 'kho_5'), (37.4, -31.4, 'kho_to'), (45.2, -16.4, 'kho_3'), (44.6, 11.4 + .8, 'kho_4'), (-45.4, 4.6, 'kho_3'), (-46.6, 20.6 - 5.2, 'kho_5'), (-24.4, 9.0 - 2.4, 'kho_4'), (43.4, 28.2 - 1.0, 'kho_5'), (49.4, -4.2, 'kho_to'), (53.4, -3.2, 'kho_4'), (57.4, -5.0, 'kho_to2'), (61.6, -3.4, 'kho_0'), (50.6, 9.4, 'kho_5'), (55.2, 9.0, 'kho_4'), (59.6, 9.6, 'kho_1')):      # cửa đông: cây cháy như bên Thụ Ốc
    if xa_vat(x, z, -.7): add(k, x, z); VAT.append((x, z, 1.1))
while n_ < 70:
    x, z = g.uniform(-49, 49), g.uniform(-35, 36)
    if sau_vung(x, z) < .6 or not ban(x, z, .2) or not xa_vat(x, z) or (trong_bai(x, z) and g.random() < .8) or math.sin(x * .37 + 1) * math.cos(z * .33 + x * .1) < .02: continue
    add(('xi_0', 'xi_1', 'xi_1', 'canh_0', 'canh_1', 'gn_2')[int(g.integers(6))], x, z); VAT.append((x, z, .9)); n_ += 1
# ---- rừng xanh bao quanh ----
CAYS = ['cay_rung', 'cay_xanh', 'cay_xoe', 'cay_rung_to', 'cay_xanh', 'cay_xanh_to', 'cay_xoe2']; DC = [(a, b) for a, b, *_ in SONG] + [(45.4, -39.6)]; nc = 0
def cay(x, z, k, cach=2.9):
    global nc
    if min(math.hypot(x - a, (z - b) * 1.25) for a, b in DC) < cach or min(gan(x, z, BACC), gan(x, z, TAYC), gan(x, z, DONGC)) < 4.6 or sau_vung(x, z) > -1.4: return
    if (x > 45 and 5 < z < 19) or (x < -45 and -9 < z < 4): add(('duong_xi', 'bui_la')[int(abs(x)) % 2], x, z); DC.append((x, z)); return      # phía nam hai lối đi: chỉ cây thấp để không che đường
    DC.append((x, z)); add(k, x, z); nc += 1
for h, dz in enumerate((0., 4.6, 9.4)):                                                         # phía bắc ba lớp
    for i, x in enumerate(np.arange(-58, 59, 4.3)): z = -38.4 - dz; k = CAYS[(i * 5 + h * 2) % 7]; cay(x + (2.1 if h % 2 else 0) + g.uniform(-.8, .8), z + g.uniform(-.7, .7) + (7.5 if x < -46 or x > 47 else 2.0 if x < -38 else 0), k)
for i, z in enumerate(np.arange(-31, 30, 4.6)):
    for s, x0 in ((-1, 49.6), (1, 49.4)):
        for j in range(2): cay(s * (x0 + 1.4 + j * 4.8 + (3.6 if abs(z) < 14 else 0)) + g.uniform(-.8, .8), z + g.uniform(-.8, .8) + 2.2 * j, CAYS[(i * 3 + j + (s > 0)) % 7])
for x, z in ((-42.6, -31.6), (-40.4, -34.8), (-34.4, -36.4), (-26.6, -38.0), (-48.2, 33.6), (-52.8, 30.0), (46.8, 32.4), (51.6, 29.4)): cay(x, z, CAYS[int(abs(x)) % 7], 2.2)
VIEN = VUNG + VUNG[:1]; L_ = np.concatenate(([0], np.cumsum([math.hypot(c_ - a, d - b) for (a, b), (c_, d) in zip(VIEN, VIEN[1:])]))); V_ = np.array(VIEN)
nb = 0
for s in np.arange(.8, L_[-1], 1.55):                                                         # viền bụi, dương xỉ: ranh giới rừng sống và tro
    x, z = np.interp(s, L_, V_[:, 0]), np.interp(s, L_, V_[:, 1]); j = min(np.searchsorted(L_, s), len(V_) - 1); t = V_[j] - V_[j - 1]; t = t / np.hypot(*t); nx, nz = t[1], -t[0]
    if sau_vung(x + nx, z + nz) > 0: nx, nz = -nx, -nz
    for d_ in (1.0, 2.9):
        a, b = x + nx * (d_ + g.uniform(-.4, .5)), z + nz * (d_ + g.uniform(-.3, .4))
        if abs(a) > 52.6 and (-17 < b < -5 or -2.6 < b < 8): continue
        if min(gan(a, b, BACC), gan(a, b, TAYC), gan(a, b, DONGC)) < 3.9 or not xa_vat(a, b, -.5) or any(math.hypot(a - p, b - q) < 1.5 for p, q in DC): continue
        nam_ = b > 32; k = ('duong_xi_nho', 'bui_la_nho', 'xi_0', 'duong_xi_nho', 'da_reu_nho', 'bui_la_nho', 'duong_xi')[int(g.integers(7))] if d_ < 2 or nam_ else ('bui_la', 'duong_xi', 'bui_la_nho', 'bui_la', 'cay_tang')[int(g.integers(5))]; k = 'bui_la' if k == 'cay_tang' and (4 < b < 20 or b < 6 and a < -44) else k; add(k, a, b); nb += 1
for i, x in enumerate(np.arange(-50, 51, 3.0)):                                                  # mép nam chỉ bụi thấp
    for z in (41.6, 44.6, 48.0): add(('bui_la_nho', 'duong_xi', 'bui_la', 'da_reu')[int(g.integers(4))], x + g.uniform(-1, 1), z + g.uniform(-1.4, 1.4))
moc('dat'); dung = {p[0] for p in P}
for k in list(MH): MH[k].save(OUT + f'{k}.obj') if k in dung else MH.pop(k)
at.im.save(OUT + 'bang_mau.png'); mesh = {k: RES + f'{k}.obj' for k in MH}
HV = dict(da_0=[(2.4, 1.1, 0, 0)], da_1=[(1.7, .9, 0, 0)], da_2=[(2.6, 1.2, 0, -.1)], gn_0=[(2.3, 1.3, 0, 0)], gn_1=[(2.0, 1.1, 0, 0)], gn_2=[(1.9, 1.1, 0, 0)], thung=[(1.4, .9, 0, -.1)], thung_b=[(1.3, .8, 0, -.1)], den_vuon=[(.6, .5, 0, 0)], xeng=[(.9, .6, 0, 0)], binh=[(.9, .6, 0, 0)], **{k: [(.9, .7, 0, 0)] for k in ('kho_0', 'kho_1', 'kho_2', 'kho_3', 'kho_4', 'kho_5', 'kho_to', 'kho_to2')})
SP = (47.6, 3.0); tan_ds = [k for k in MH if k.startswith('tan_')]; than_ds = [k for k in MH if k.startswith('than_')]; cay_ = [k for k in MH if k in CAYS + ['cay_tang'] or k.startswith('kho_')]; to_ = [k for k in MH if k.startswith(('ct_', 'song_', 'cau_'))]
MAT = {'mat_rt': (RES + 'bang_mau.png', [k for k in MH if k not in tan_ds + than_ds + cay_ + to_]), 'mat_cay': (RES + 'bang_mau.png', cay_), 'mat_to': (RES + 'bang_mau.png', to_), 'mat_tan': (RES + 'bang_mau.png', tan_ds), 'mat_than': (RES + 'bang_mau.png', than_ds)}
TEP = OUT + 'rung_tro.tscn'; n = viet_canh(G, 'RungTro', RES + 'nen.png', W0, D0, spawn=SP, gioi_min=(-52.6, -41.4), gioi_max=(52.6, 36.), quai=True, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=MAT, hop_va_cham=HV, den=(), out=TEP)
# ======================== viền chặn theo đúng mép tro ========================
for a, b in zip(VIEN, VIEN[1:]):
    if (abs(a[0]) >= 54 and a[0] == b[0]) or (a[1] == b[1] == -43): continue
    d = np.subtract(b, a); nn = np.array((d[1], -d[0])) / np.hypot(*d); c_ = (np.array(a) + b) / 2; nn = nn if sau_vung(*(c_ + nn)) < 0 else -nn; ranh_doan(np.array(a) + nn * .5, np.array(b) + nn * .5, 1.0, .9)
for x, z in (CT, BT, HT_): R2(x - (.9 if (x, z) == BT else .42), x + (.9 if (x, z) == BT else .42), z - .3, z + .3)
# ======================== cảnh ========================
c = open(TEP, encoding='utf8').read(); ER, SR_, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
for s_, i_ in (('nguoi_cho', 's_nguoi'), ('cong_canh', 's_cong'), ('do_hoa_nhe', 's_nhe'), ('loi_dan', 's_dan'), ('tro_bay', 's_tro'), ('khoi_doc', 's_khoi'), ('la_cuon', 's_la'), ('dau_chan_tuyet', 's_dau'), ('quang_lua', 's_quang'), ('lua_chay', 's_lua')): ext('Script', f'res://canh/{s_}.gd', i_)
for k, i_ in (('than_hong', 'sh_than'), ('tia_nang', 'sh_tia'), ('khoi_xa', 'sh_xa'), ('quang_tron', 'sh_quang')): ext('Shader', f'res://canh/khong_khi/{k}.gdshader', i_)
ext('Shader', 'res://canh/tan_cay.gdshader', 'sh_tan'); ext('Texture2D', RES + 'co_ngoai.png', 't_co'); ext('Texture2D', RES + 'la_rung.png', 't_la'); ext('Texture2D', RES + 'la_kho.png', 't_kho'); ext('Texture2D', 'res://canh/hac_vuc/cong_do/tro.png', 't_tro')
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
sua('id="mat_tan"]\nshader = ExtResource("sh_vat")', 'id="mat_tan"]\nshader = ExtResource("sh_tan")'); sua('id="mat_than"]\nshader = ExtResource("sh_vat")', 'id="mat_than"]\nshader = ExtResource("sh_than")')
for k, bk in (('mat_cay', 3.2), ('mat_to', 3.4), ('mat_tan', 3.6), ('mat_than', 3.4)): i_ = c.index(f'id="{k}"'); j_ = c.index('ban_kinh = 1.9', i_); c = c[:j_] + f'ban_kinh = {bk}' + c[j_ + 14:]
N_.append('[node name="Ranh" type="StaticBody3D" parent="."]')
for i, (w, d, x_, z_, q) in enumerate(RANH): SR_.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, 40, {d:.2f})'); N_.append(f'[node name="Ranh{i}" type="CollisionShape3D" parent="Ranh"]{NL}position = Vector3({x_:.2f}, 6, {z_:.2f}){NL}' + (f'rotation_degrees = Vector3(0, {q:.1f}, 0){NL}' if q else '') + f'shape = SubResource("ranh_{i}")')
SR_.append(f'[sub_resource type="StandardMaterial3D" id="m_co"]{NL}albedo_texture = ExtResource("t_co"){NL}albedo_color = Color(0.55, 0.55, 0.55, 1){NL}texture_filter = 0{NL}roughness = 1.0{NL}uv1_scale = Vector3(16, 13, 1)'); SR_.append(f'[sub_resource type="PlaneMesh" id="q_co"]{NL}material = SubResource("m_co"){NL}size = Vector2(256, 208)')
N_.append(f'[node name="CoNgoai" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, -0.08, 0){NL}cast_shadow = 0{NL}mesh = SubResource("q_co")')
def hu(ten, x, y, z, s_, **kw): N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}position = Vector3({x:g}, {y:g}, {z:g}){NL}script = ExtResource("{s_}")' + ''.join(f'{NL}{k} = {v}' for k, v in kw.items()))
def den(ten, x, y, z, mau, nang, tam): N_.append(f'[node name="{ten}" type="OmniLight3D" parent="."]{NL}position = Vector3({x:g}, {y:.2f}, {z:g}){NL}light_color = Color({mau}, 1){NL}light_energy = {nang:g}{NL}omni_range = {tam:g}{NL}distance_fade_enabled = true{NL}distance_fade_begin = 38.0{NL}distance_fade_length = 8.0')
# ---- khói độc tím bò sát đất ----
for i, (x, z, p, q, w) in enumerate(KHOI): hu(f'KhoiDoc{i}', x, 0, z, 's_khoi', rong=f'Vector2({p:g}, {q:g})', manh=f'{w:g}', dai=0 if w > .8 else 1)
# ---- nắng xiên, khói xa, tro, lá ----
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_tia"]{NL}shader = ExtResource("sh_tia"){NL}shader_parameter/mau = Color(1, 0.88, 0.62, 1){NL}shader_parameter/manh = 0.22'); SR_.append(f'[sub_resource type="QuadMesh" id="q_tia"]{NL}material = SubResource("m_tia"){NL}size = Vector2(4.2, 24)')
for i, (x_, z_, q_, k_) in enumerate(((-47, -13, 32, 1.), (-41, -10.4, 30, 1.25), (-35, -12.6, 32, .9), (-30, -7.4, 29, 1.1), (-20, -4.6, 30, .8), (-8, -1.4, 30, .8), (2, -12, 29, .7), (12, 14, 30, .7), (30, 20, 29, .8))): N_.append(f'[node name="TiaNang{i}" type="MeshInstance3D" parent="."]{NL}position = Vector3({x_ - 3.4}, 7.6, {z_}){NL}rotation_degrees = Vector3(0, 0, {q_}){NL}scale = Vector3({k_}, 1, 1){NL}cast_shadow = 0{NL}mesh = SubResource("q_tia")')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_xa"]{NL}shader = ExtResource("sh_xa"){NL}shader_parameter/mau = Color(0.60, 0.56, 0.57, 1){NL}shader_parameter/manh = 0.22'); SR_.append(f'[sub_resource type="QuadMesh" id="q_xa"]{NL}material = SubResource("m_xa"){NL}size = Vector2(6, 13)')
for i, (x_, z_) in enumerate(((-26.2, -21.6), (9.0, 20.4), (-40.8, 11.6), (31.8, -8.0), (42.0, -23.4), (-15.2, -12.2))): N_.append(f'[node name="KhoiTro{i}" type="MeshInstance3D" parent="."]{NL}position = Vector3({x_}, 7.4, {z_}){NL}cast_shadow = 0{NL}mesh = SubResource("q_xa")')
N_.append(f'[node name="TroBay" type="Node3D" parent="."]{NL}script = ExtResource("s_tro"){NL}anh = ExtResource("t_tro"){NL}so = 60'); N_.append(f'[node name="LaCuon" type="Node3D" parent="."]{NL}script = ExtResource("s_la"){NL}anh = ExtResource("t_kho")'); N_.append(f'[node name="DauChan" type="MultiMeshInstance3D" parent="."]{NL}script = ExtResource("s_dau"){NL}mau = Color(0.40, 0.34, 0.36, 1)')
# ---- than hồng, đèn vườn ----
for i, (x, y, z, e, r) in enumerate(((-28.6, 1.4, -20.0, 1.0, 6.), (-41.8, 1.2, 13.0, .9, 5.), (41.6, 1.2, -22.4, .9, 5.), (31.6, .9, -5.6, .7, 3.6), (8.6, .9, 23.4, .7, 3.8), (-15, .9, -10.6, .7, 3.8), (-30, 1.2, 34.2, .8, 4.4))): den(f'ThanHong{i}', x, y, z, '1.0, 0.40, 0.14', e, r)
hu('DenVuon', 18.32, 1.55, 28.7, 's_lua', co=.22, nang_den=1.9, tam_den=7.0)
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_quang_v"]{NL}render_priority = 2{NL}shader = ExtResource("sh_quang"){NL}shader_parameter/mau = Color(0.42, 0.27, 0.09, 1)'); N_.append(f'[node name="QuangDen" type="MultiMeshInstance3D" parent="."]{NL}material_override = SubResource("m_quang_v"){NL}cast_shadow = 0{NL}script = ExtResource("s_quang"){NL}cho = PackedVector4Array(18.32, 1.6, 28.8, 2.8)')
# ---- người ----
NGUOI = [('NguoiCanhTro', 'canh_tro', CT, 'huong_dung = "xuong"\nrieng = 0.75\nnhip = 5.0'), ('NguoiBiThuong', 'bi_thuong', BT, 'huong_dung = "xuong"\nrieng = 0.4\nnhip = 5.0'), ('HocTroRungTro', 'tuoi_cay', HT_, 'rieng = 0.6\nhuong_dung = "trai"\nnhip = 6.0')]
for ten, a_, (x, z), them in NGUOI: ext('Texture2D', f'res://canh/nguoi/{a_}.png', f'n_{a_}'); ext('Texture2D', f'res://canh/nguoi/{a_}_khoi.png', f'k_{a_}'); N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_nguoi"){NL}position = Vector3({x:g}, 0, {z:g}){NL}anh = ExtResource("n_{a_}"){NL}khoi = ExtResource("k_{a_}"){NL}{them}')
N_.append(f'[node name="LoiDan" type="Node" parent="."]{NL}script = ExtResource("s_dan"){NL}chu = "Rừng Tro. Một tháng sau trận cháy, có những cái cây chết rồi mà vẫn cử động."')
# ---- quái ----
TH = [(x, z, 'yeu_moc') for x, z in YEU] + [(x, z, 'yeu_moc_nho') for x, z in YEUN] + [(x, z, 'quy') for x, z in QUY]
sua('script = ExtResource("cd")\n', 'script = ExtResource("cd")\ntha_rieng = PackedVector3Array(' + ', '.join(f'{x:g}, 0, {z:g}' for x, z, _ in TH) + ')\ntha_loai = PackedStringArray(' + ', '.join(f'"{t}"' for *_, t in TH) + ')\nhoi_sinh = 16.0\n')
# ---- cổng ----
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, x_, z_, w, d, kh in (('Dong', 52., 2.8, 1.4, 17., f'toi = "res://canh/moc/thu_oc/thu_oc.tscn"{NL}cong_den = "Tay"{NL}vao = Vector3(-4.2, 0, 0){NL}huong_vao = "trai"'), ('Tay', -52., -11., 1.4, 10.6, f'khoa = "Đường sang Mẫu Thụ chưa mở."{NL}vao = Vector3(3.8, 0, 0){NL}huong_vao = "phai"'), ('Bac', 0.2, -41., 7.8, 1.4, f'toi = "res://canh/moc/thien_nien_lam/thien_nien_lam.tscn"{NL}cong_den = "Dong"{NL}vao = Vector3(0, 0, 4.0){NL}huong_vao = "xuong"')):
    SR_.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 40, {d})'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_:g}, 0, {z_:g}){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{kh}'); N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 0.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR_) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.16, 0.19, 0.14, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.62, 0.56, 0.54, 1)'), ('light_color = Color(1, 0.92, 0.78, 1)', 'light_color = Color(1, 0.90, 0.76, 1)'),
               ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 60.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 80.0'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.03'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\nanh_hoa = ExtResource("t_la")\ncay_roi = PackedStringArray("tan_", "cay_rung_0")\nco_buom = false\n\n[node name="ChienDau"')): sua(a_, b_)
for k in ('xi_0', 'xi_1', 'duong_xi_nho', 'bui_la_nho'): c = c.replace(f'mesh = ExtResource("m_{k}")' + NL, f'mesh = ExtResource("m_{k}")' + NL + 'cast_shadow = 0' + NL)
open(TEP, 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat; atlas', at.cur, 'ranh', len(RANH), 'cay', nc, 'bui', nb, 'tam giac', sum(len(MH[p[0]].v) // 3 for p in P))
from collections import Counter
print(sorted(((v * len(MH[k].v) // 3000, k, v) for k, v in Counter(p[0] for p in P).items()), reverse=True)[:14])
