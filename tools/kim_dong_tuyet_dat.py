# Phần cuối của tools/kim_dong_tuyet.py: đặt vật, va chạm, người, quái, thỏ, tuyết, gió, cổng.
P = []
def add(k, x, z, y=None, q=0.): P.append((k, x, cao_go(x, z) if y is None else y, z, q))
def cao_go(x, z): return max([0.] + [h * max(0., 1 - ((x - a) / p) ** 2 - ((z - b) / q) ** 2) ** 1.5 for a, b, p, q, h in GO])
for k in ('khe_vach', 'tuong_thanh', 'cong_thanh', 'tuyet_chan', 'pho_thanh', 'doi_xa', *[f'vach_{i}' for i in range(len(VACH))]): add(k, 0, 0, 0.)
def gan(x, z, ds): return float(gan_duong(np.array([[float(x)]]), np.array([[float(z)]]), ds)[0, 0])
def trong(x, z, le=1.):                                                                     # chỗ đặt cây bụi: tránh đường, khe nứt, ổ sói, lối đi
    return gan(x, z, NAMC) > 3.6 + le and gan(x, z, TAYC) > 3.2 + le and all(math.hypot((x - k['c'][0]) / (6.2 + le), (z - k['c'][1]) / (4.2 + le)) > 1 for k in KHE) and ((x + 30) / (11 + le)) ** 2 + ((z - 16.6) / (8 + le)) ** 2 > 1 and z > -27.6
CAY = [(-49.6, -26.2, 0), (-44.0, -27.0, 1), (-34.2, -26.8, 2), (-27.4, -26.8, 3), (-16.0, -22.6, 0), (-12.6, -24.8, 1), (-33.0, -20.0, 1), (-46.4, -20.8, 3), (18.2, -26.6, 1), (28.4, -21.6, 0), (43.0, -26.4, 0), (48.6, -26.6, 1), (44.6, -19.8, 3), (50.8, -18.0, 0),
       (47.4, -12.2, 2), (-50.6, -1.2, 0), (-44.2, 3.0, 1), (-35.0, 1.2, 0), (-52.0, 11.2, 1), (-49.4, 19.4, 0), (-50.8, 27.4, 3), (-43.2, 27.4, 2), (-33.0, 30.4, 0), (-22.0, 29.0, 1), (-12.0, 32.6, 0), (-47.6, 33.6, 1), (-27.0, 36.2, 2), (-38.0, 38.6, 0),
       (14.4, 34.4, 0), (31.4, 30.6, 1), (38.6, 27.8, 0), (44.6, 30.2, 3), (50.6, 19.6, 0), (47.2, 14.6, 2), (50.4, 2.0, 1), (49.0, -4.8, 0), (43.6, 37.6, 1), (51.2, 27.8, 2)]
CAY = [c for c in CAY if trong(c[0], c[1], .2) or print('bo cay', c)]
for x, z, k in CAY: add(f'cay_{k}', x, z)
g = np.random.default_rng(11)
for x, z, k in CAY[::2]: x_, z_ = x + g.uniform(-2.2, 2.2), z + g.uniform(.5, 1.3); trong(x_, z_, .1) and add(('bui_0', 'bui_1', 'co_0')[int(g.integers(3))], x_, z_)
n_ = 0
while n_ < 105:                                                                             # cỏ khô, bụi thưa rải theo cụm
    x, z = g.uniform(-52, 52), g.uniform(-27, 38); o = math.sin(x * .31 + 1.2) * math.cos(z * .27 + x * .11)
    if o < .05 or not trong(x, z, .35) or any(math.hypot(x - p[1], z - p[3]) < 1.3 for p in P[18:]): continue
    add(('co_0', 'co_1', 'co_1', 'bui_1', 'co_0', 'bui_0')[int(g.integers(6))], x, z); n_ += 1
for x, z, k in ((-39.6, 11.0, 0), (-20.4, 12.2, 1), (-37.4, 22.6, 1), (-23.8, 23.4, 0), (15.0, -3.4, 1), (43.2, 1.4, 0), (33.6, 17.8, 1), (20.8, 17.6, 0), (45.0, 10.2, 1), (7.8, 12.8, 1), (-7.6, 14.8, 0), (9.2, -6.2, 1), (-18.6, -13.4, 0), (36.8, -8.0, 0), (9.0, 27.8, 0), (-8.4, 28.0, 1)): add(f'da_{k}', x, z)
i_ = 0
for ds, w, dau, cuoi in ((NAMC, 3.75, -27., 37.), (TAYC, 3.35, -51., -7.)):                   # cọc mốc hai bên đường, cách đều theo chiều dài đường
    a = np.array(ds); L = np.concatenate(([0], np.cumsum(np.hypot(*np.diff(a, axis=0).T))))
    for s in np.arange(2., L[-1], 5.2):
        x, z = np.interp(s, L, a[:, 0]), np.interp(s, L, a[:, 1]); k = min(np.searchsorted(L, s), len(a) - 1); t = a[k] - a[k - 1]; t /= np.hypot(*t)
        for e in (-1, 1):
            x_, z_ = x - t[1] * e * w, z + t[0] * e * w; v = z_ if ds is NAMC else x_
            if dau < v < cuoi and min(gan(x_, z_, NAMC), 99) > 3.5 and gan(x_, z_, TAYC) > 3.1: add(f'coc_{i_ % 3}', x_, z_, 0., [0., 25., -20.][i_ % 3]); i_ += 1
NB = (6.9, -23.4); XTR = (9.9, -23.9); LG_ = ((-6.0, 33.4), (6.0, 33.4)); CLU = ((-7.7, 33.0), (7.7, 33.0)); add('xe_truot', *XTR); [add('chau_lua', *p) for p in CLU]
P = [p for p in P if not (p[0].startswith(('co_', 'bui_', 'da_', 'coc_')) and any(math.hypot(p[1] - a, p[3] - b) < r for a, b, r in ((*NB, 1.7), (*XTR, 2.4), (*LG_[0], 1.9), (*LG_[1], 1.9))))]
COC_ = [(p[1], p[3]) for p in P if p[0].startswith('coc_')]; P = [p for p in P if not (p[0].startswith(('co_', 'bui_', 'da_', 'cay_')) and any(math.hypot(p[1] - a, p[3] - b) < 1.5 for a, b in COC_))]                # cọc mốc đứng thoáng, không lẫn vào bụi
moc('dat'); dung = {p[0] for p in P} | {'mat_san'}
for k in list(MH): MH[k].save(OUT + f'{k}.obj') if k in dung else MH.pop(k)
at.im.save(OUT + 'bang_mau.png'); atk.im.save(OUT + 'bang_khe.png'); mesh = {k: RES + f'{k}.obj' for k in MH}
HV = dict(cay_0=[(.9, .7, 0, 0)], cay_1=[(.9, .7, 0, 0)], cay_2=[(.8, .6, 0, 0)], cay_3=[(.8, .6, 0, 0)], da_0=[(2.0, 1.2, 0, -.3)], da_1=[(1.4, .9, 0, -.2)], coc_0=[(.4, .4, 0, 0)], coc_1=[(.4, .4, 0, 0)], coc_2=[(.4, .4, 0, 0)], xe_truot=[(3.8, 1.5, 0, 0)], chau_lua=[(1.3, .9, 0, -.1)])
SP = (0., -26.6); cay_ = [k for k in MH if k.startswith(('cay_', 'bui_', 'co_'))]; vach_ = [k for k in MH if k.startswith(('vach_', 'doi_'))]; thanh_ = ['tuong_thanh', 'cong_thanh', 'tuyet_chan', 'pho_thanh']
MAT = {'mat_dt': (RES + 'bang_mau.png', [k for k in MH if k not in cay_ + vach_ + thanh_ + ['mat_san', 'khe_vach']]), 'mat_cay': (RES + 'bang_mau.png', cay_), 'mat_vach': (RES + 'bang_mau.png', vach_), 'mat_thanh': (RES + 'bang_mau.png', thanh_), 'mat_khe': (RES + 'bang_khe.png', ['khe_vach'])}
TEP = OUT + 'dong_tuyet.tscn'; n = viet_canh(G, 'DongTuyet', RES + 'nen.png', W0, D0, spawn=SP, gioi_min=(-52.6, -33.), gioi_max=(52.6, 40.6), quai=True, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=MAT, hop_va_cham=HV, den=(), out=TEP)
import shutil

# ======================== viền chặn ========================
def R2(x0, x1, z0, z1, q=0.): RANH.append((x1 - x0, z1 - z0, (x0 + x1) / 2, (z0 + z1) / 2, q))
for e in (-1, 1):
    a, b = sorted((e * RV, e * 4.75)); R2(a, b, ZS - 4, ZC + .3); a, b = sorted((e * 4.2, e * 10.4)); R2(a, b, ZS - 1, ZT + 2.2); a, b = sorted((e * 10, e * 56)); R2(a, b, ZS, ZT + .9)
    for x in (16, 30, 46): R2(e * x - 2.0, e * x + 2.0, ZT, ZT + 1.6)
    a, b = sorted((e * 3.9, e * 9.4)); R2(a, b, 39.6, 44)                                    # hai bên lối nam
R2(-56, -52.4, -34, -19.4); R2(-56, -52.4, -12.4, 44); R2(52.4, 56, -34, 44); R2(-56, -9, 39.7, 44); R2(9, 56, 39.7, 44)
for k_ in KHE:                                                                              # khe lớn chặn, nhánh hẹp bước qua được
    cx, cz = k_['c']; w, ps = k_['nhanh'][0]; ps = np.array(ps)[::2]; L = np.linspace(0, 1, len(ps))
    for (a, b), (c_, d), u in zip(ps, ps[1:], (L[:-1] + L[1:]) / 2):
        r = w * math.sin(np.clip(u, .02, .98) * math.pi) ** .8
        if r > .42: RANH.append((math.hypot(c_ - a, d - b) + .25, r + .2, cx + (a + c_) / 2, cz + (b + d) / 2, -math.degrees(math.atan2(d - b, c_ - a))))
for x, z in (NB, *LG_): R2(x - .42, x + .42, z - .30, z + .30)

# ======================== cảnh ========================
c = open(TEP, encoding='utf8').read(); ER, SR_, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
for s_, i_ in (('nguoi_cho', 's_nguoi'), ('cong_canh', 's_cong'), ('do_hoa_nhe', 's_nhe'), ('loi_dan', 's_dan'), ('go_tuyet', 's_go'), ('gio_bien', 's_gio'), ('gio_cat', 's_bui'), ('lua_chay', 's_lua'), ('quang_lua', 's_quang'), ('tuyet_roi', 's_tuyet'), ('dau_chan_tuyet', 's_dau'), ('tho_tuyet', 's_tho'), ('khi_khe', 's_khi')): ext('Script', f'res://canh/{s_}.gd', i_)
ext('ArrayMesh', RES + 'mat_san.obj', 'm_nen')
for k, i_ in (('vet_gio', 'sh_vet'), ('quang_tron', 'sh_quang'), ('day_khe', 'sh_day')): ext('Shader', f'res://canh/khong_khi/{k}.gdshader', i_)
TT.crop((0, 0, 256, 160)).convert('RGB').save(OUT + 'tuyet_ngoai.png'); ext('Texture2D', RES + 'tuyet_ngoai.png', 't_tuyet'); ext('Texture2D', 'res://canh/kim/kim_dien/nui.png', 't_nui'); ext('Texture2D', RES + 'tho.png', 't_tho')
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
sua('res://canh/khong_khi/nen.gdshader', 'res://canh/khong_khi/nen_ke.gdshader')
for k, bk in (('mat_cay', 2.4), ('mat_vach', 2.4), ('mat_thanh', 3.0)): i_ = c.index(f'id="{k}"'); j_ = c.index('ban_kinh = 1.9', i_); c = c[:j_] + f'ban_kinh = {bk}' + c[j_ + 14:]
N_.append('[node name="Ranh" type="StaticBody3D" parent="."]')
for i, (w, d, x_, z_, q) in enumerate(RANH): SR_.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, 40, {d:.2f})'); N_.append(f'[node name="Ranh{i}" type="CollisionShape3D" parent="Ranh"]{NL}position = Vector3({x_:.2f}, 6, {z_:.2f}){NL}' + (f'rotation_degrees = Vector3(0, {q:.1f}, 0){NL}' if q else '') + f'shape = SubResource("ranh_{i}")')
v4 = lambda ds: 'PackedVector4Array(' + ', '.join(f'{x:.2f}, {y:.2f}, {z:.2f}, {k:g}' for x, y, z, k in ds) + ')'; v3q = lambda ds: 'PackedVector3Array(' + ', '.join(f'{q:.3f}' for p in ds for q in p) + ')'
N_.append(f'[node name="GoTuyet" type="Node3D" parent="."]{NL}script = ExtResource("s_go"){NL}go = {v4([t[:4] for t in GO])}{NL}cao_go = PackedFloat32Array({", ".join(f"{t[4]:g}" for t in GO)})')
# ---- tuyết ngoài mép, núi xa ----
SR_.append(f'[sub_resource type="StandardMaterial3D" id="m_tuyet"]{NL}albedo_texture = ExtResource("t_tuyet"){NL}albedo_color = Color(0.84, 0.85, 0.95, 1){NL}texture_filter = 0{NL}roughness = 1.0{NL}uv1_scale = Vector3(26, 24, 1)'); SR_.append(f'[sub_resource type="PlaneMesh" id="q_tuyet"]{NL}material = SubResource("m_tuyet"){NL}size = Vector2(280, 160)')
N_.append(f'[node name="TuyetNgoai" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, -2.6, 0){NL}cast_shadow = 0{NL}mesh = SubResource("q_tuyet")')
SR_.append(f'[sub_resource type="StandardMaterial3D" id="m_nui"]{NL}shading_mode = 0{NL}albedo_texture = ExtResource("t_nui"){NL}texture_filter = 0'); SR_.append(f'[sub_resource type="QuadMesh" id="q_nui"]{NL}material = SubResource("m_nui"){NL}size = Vector2(200, 64)'); N_.append(f'[node name="NuiXa" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, 27, -74){NL}cast_shadow = 0{NL}mesh = SubResource("q_nui")')
# ---- khe nứt: đáy sáng, hạt tím bay lên, đèn ----
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_day"]{NL}shader = ExtResource("sh_day")'); SR_.append(f'[sub_resource type="PlaneMesh" id="q_day"]{NL}material = SubResource("m_day"){NL}size = Vector2(14, 10.5)')
for i, k_ in enumerate(KHE):
    cx, cz = k_['c']; (ax, az), (bx, bz) = k_['A'], k_['B']
    N_.append(f'[node name="DayKhe{i}" type="MeshInstance3D" parent="."]{NL}position = Vector3({cx}, -1.95, {cz}){NL}cast_shadow = 0{NL}mesh = SubResource("q_day")')
    N_.append(f'[node name="KhiKhe{i}" type="Node3D" parent="."]{NL}position = Vector3({cx}, 0, {cz}){NL}script = ExtResource("s_khi"){NL}dai = {math.hypot(bx - ax, bz - az) * .36:.2f}{NL}goc = {-math.degrees(math.atan2(bz - az, bx - ax)):.1f}')
# ---- tuyết rơi, gió, dấu chân ----
N_.append(f'[node name="TuyetRoi" type="Node3D" parent="." node_paths=PackedStringArray("muc_tieu")]{NL}script = ExtResource("s_tuyet"){NL}muc_tieu = NodePath("../NhanVat"){NL}so_hat = 460')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_vet"]{NL}shader = ExtResource("sh_vet"){NL}shader_parameter/mau = Vector3(1.0, 1.0, 1.0)'); N_.append(f'[node name="Gio" type="Node3D" parent="."]{NL}script = ExtResource("s_gio"){NL}chat = SubResource("m_vet"){NL}huong = Vector3(0.98, 0, 0.2)')
N_.append(f'[node name="BuiTuyet" type="Node3D" parent="."]{NL}script = ExtResource("s_bui"){NL}tuyet = true{NL}theo_cao = true'); N_.append(f'[node name="DauChan" type="MultiMeshInstance3D" parent="."]{NL}script = ExtResource("s_dau")')
# ---- đèn cổng, chậu lửa ----
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_quang_v"]{NL}render_priority = 2{NL}shader = ExtResource("sh_quang"){NL}shader_parameter/mau = Color(0.42, 0.25, 0.09, 1)')
N_.append(f'[node name="QuangDen" type="MultiMeshInstance3D" parent="."]{NL}material_override = SubResource("m_quang_v"){NL}cast_shadow = 0{NL}script = ExtResource("s_quang"){NL}cho = {v4([(e * 4.05, 3.3, ZC + 1.1, 2.6) for e in (-1, 1)] + [(x, 1.7, z + .4, 2.6) for x, z in CLU] + [(e * 7.2, YT + .65, ZT + 1.4, 3.2) for e in (-1, 1)])}')
def den(ten, x, y, z, mau, nang, tam): N_.append(f'[node name="{ten}" type="OmniLight3D" parent="."]{NL}position = Vector3({x:g}, {y:.2f}, {z:g}){NL}light_color = Color({mau}, 1){NL}light_energy = {nang:g}{NL}omni_range = {tam:g}{NL}distance_fade_enabled = true{NL}distance_fade_begin = 38.0{NL}distance_fade_length = 8.0')
den('DenCong', 0, 3.6, ZC + 2.6, '1.0, 0.78, 0.48', 1.5, 9.)
def hu(ten, x, y, z, s_, **kw): N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}position = Vector3({x:g}, {y:g}, {z:g}){NL}script = ExtResource("{s_}")' + ''.join(f'{NL}{k} = {v}' for k, v in kw.items()))
for i, (x, z) in enumerate(CLU): hu(f'LuaChau{i}', x, 1.55, z + .2, 's_lua', co=.68, nang_den=1.8, tam_den=7.0)
# ---- người ----
NGUOI = [('NguoiBaySoi', 'bay_soi', NB, 'huong_dung = "xuong"\nrieng = 0.45\nnhip = 5.0'), ('LinhDongTuyet', 'linh_tuan', LG_[0], 'huong_dung = "xuong"\nxa_them = 0.4'), ('LinhDongTuyet2', 'linh_tuan', LG_[1], 'huong_dung = "xuong"\nxa_them = 0.4')]
for a_ in dict.fromkeys(t[1] for t in NGUOI): ext('Texture2D', f'res://canh/nguoi/{a_}.png', f'n_{a_}'); ext('Texture2D', f'res://canh/nguoi/{a_}_khoi.png', f'k_{a_}')
for ten, a_, (x, z), them in NGUOI: N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_nguoi"){NL}position = Vector3({x:g}, 0, {z:g}){NL}anh = ExtResource("n_{a_}"){NL}khoi = ExtResource("k_{a_}"){NL}{them}')
N_.append(f'[node name="LoiDan" type="Node" parent="."]{NL}script = ExtResource("s_dan"){NL}chu = "Đồng Tuyết Trắng. Ít lâu sau ngày tuyển người, đất ngoài thành bắt đầu nứt."')
# ---- thỏ ----
for i, (x, z) in enumerate(((13., -20.6), (-14., 26.), (40.6, -16.4))): N_.append(f'[node name="Tho{i}" type="Node3D" parent="."]{NL}position = Vector3({x:g}, 0, {z:g}){NL}script = ExtResource("s_tho"){NL}anh = ExtResource("t_tho"){NL}hat = {i * 5 + 2}')
# ---- quái ----
SOI = [(-34.5, 13.4), (-26.2, 12.2), (-30.4, 18.4), (-37.2, 19.4), (-23.6, 20.2)] + [(24, -17), (31, -21.5), (33.5, -14.5), (19, 25), (28, 26)]   # thêm 28/12/2026 (user: quái các map hơi ít)
def giua(k_, u): ps = np.array(k_['nhanh'][0][1]); p = ps[int(round(u * (len(ps) - 1)))]; return k_['c'][0] + p[0], k_['c'][1] + p[1]
QUY = [giua(KHE[0], .38), giua(KHE[0], .66), giua(KHE[1], .42), giua(KHE[1], .66), giua(KHE[2], .52), giua(KHE[0], .14), giua(KHE[0], .9), giua(KHE[1], .14), giua(KHE[2], .2), giua(KHE[2], .84)]
sua('script = ExtResource("cd")\n', f'script = ExtResource("cd")\ntha_rieng = {v3q([(x, 0, z) for x, z in SOI + QUY])}\ntha_loai = PackedStringArray({", ".join(["%s" % chr(34) + t + chr(34) for t in ["soi"] * len(SOI) + ["quy"] * len(QUY)])})\nhoi_sinh = 14.0\n')
# ---- cổng ----
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, x_, z_, w, d, kh in (('Bac', 0., -32.4, 5.6, 1.6, f'toi = "res://canh/kim/dai_tuyen_nguoi/dai_tuyen_nguoi.tscn"{NL}cong_den = "Nam"{NL}vao = Vector3(0, 0, 4.4){NL}huong_vao = "xuong"'), ('Tay', -52.0, -16., 1.4, 6.4, f'toi = "res://canh/kim/tuyet_linh/tuyet_linh.tscn"{NL}cong_den = "Nam"{NL}vao = Vector3(3.6, 0, 0){NL}huong_vao = "phai"'), ('Nam', 0., 40.2, 7.6, 1.4, f'toi = "res://canh/kim/doanh_trai/doanh_trai.tscn"{NL}cong_den = "Nam"{NL}vao = Vector3(0, 0, -3.6){NL}huong_vao = "len"')):
    SR_.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 40, {d})'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_:g}, 0, {z_:g}){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{kh}'); N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 0.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR_) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.70, 0.70, 0.84, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.78, 0.77, 0.89, 1)'), ('light_color = Color(1, 0.92, 0.78, 1)', 'light_color = Color(1, 0.93, 0.87, 1)'),
               ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 58.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 80.0'), ('rotation_degrees = Vector3(-48, -35, 0)', 'rotation_degrees = Vector3(-40, -35, 0)'), ('glow_intensity = 0.3', 'glow_intensity = 0.16'), ('ambient_light_color = Color(0.66, 0.72, 0.9, 1)', 'ambient_light_color = Color(0.74, 0.74, 0.90, 1)'), ('ambient_light_energy = 0.42', 'ambient_light_energy = 0.56'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.03'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\ncay_roi = PackedStringArray("khong_co")\nco_buom = false\nmau_hat = Color(1, 1, 1, 0.5)\n\n[node name="ChienDau"')): sua(a_, b_)
sua('mesh = SubResource("mesh_nen")' + NL, 'mesh = ExtResource("m_nen")' + NL + 'material_override = SubResource("mat_nen")' + NL + 'cast_shadow = 0' + NL)
for k in ('co_0', 'co_1', 'bui_0', 'bui_1', 'khe_vach', 'pho_thanh', 'doi_xa', 'tuyet_chan'): sua(f'mesh = ExtResource("m_{k}")' + NL, f'mesh = ExtResource("m_{k}")' + NL + 'cast_shadow = 0' + NL, -1)
open(TEP, 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat; atlas', at.cur, atk.cur, 'ranh', len(RANH), 'cay', len(CAY), 'tam giac', sum(len(MH[p[0]].v) // 3 for p in P))
from collections import Counter
print(sorted(((v * len(MH[k].v) // 3000, k, v) for k, v in Counter(p[0] for p in P).items()), reverse=True)[:12])
