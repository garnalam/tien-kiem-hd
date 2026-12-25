# Phần cuối của tools/hac_huyet_hoa.py (chạy từ tệp đó): đặt vật, va chạm theo mép đường, người, bếp lửa, đèn bạc, cánh hoa bay, sương, cổng.
P = []
def add(k, x, z, y=0., q=0.): P.append((k, x, y, z, q))
for k in ('go', 'bac_go', 'doi_da', *[k for k in MH if k.startswith('bh_')]): add(k, 0, 0)
for k, (x, z, n) in NHA.items(): add('nha_' + k, x, z); add('mai_' + k, x, z)
KC = ['cot_xich_lon', 'cot_xich', 'cot_xich2', 'cot_xich', 'cot_xich2', 'cot_xich']         # cột đầu (tây bắc) là của Chín Mươi Chín: xích to và dài hơn
for i, (k, (x, z)) in enumerate(zip(KC, COT)): add(k, x, z, HG, 0. if i < 3 else 180.)
for x, z in CO_: add('co_trang', x, z)
add('bep_chao', *NOI); GHE = [(-11.2, -20.4, 90.), (-10.0, -18.3, 35.), (-6.4, -18.5, -35.)]; [add('ghe', *q[:2], 0., q[2]) for q in GHE]; add('ban_thuoc', *BAN); add('chum', *CHUM[0]); add('chum2', *CHUM[1]); add('mang_tre', *CHUM[0])
add('cot_den', *CDEN)
for k, x, z in CAY: add(k, x, z)
g = np.random.default_rng(35)
for x, z, n in ((-38.6, -8, 3), (-40, 4, 3), (-38, 14, 3), (-39.6, 0.6, 3), (-39.4, 8.4, 3), (-37.8, 10.6, 2), (-32, 25, 3), (-20, 30.6, 4), (-9, 32, 3), (8.4, 31.4, 3), (18, 30.6, 4), (30, 26, 3), (36.4, 20, 3), (38.6, -2, 3), (39, -8, 2), (37.6, -16, 2), (21, -31, 3), (-20.6, -30.4, 3), (-30, -27, 3), (-36.4, -20, 3), (39.4, 14.6, 2), (39.0, 2.0, 2), (-3.6, 28.6, 1), (3.8, 28.4, 0)):
    for j in range(n): x_, z_ = x + g.uniform(-1.8, 1.8), z + g.uniform(-1., 1.); di(np.array(x_), np.array(z_)) < -.3 and not trong_nha(x_, z_) and add(('co_kho', 'co_kho_n', 'co_lau_n', 'co_lau_n')[int(g.integers(4))], x_, z_)
moc('dat'); dung = {p[0] for p in P} | {'mat_san'}
for k in list(MH): MH[k].save(OUT + f'{k}.obj') if k in dung else MH.pop(k)
at.im.save(OUT + 'bang_mau.png'); at3.im.save(OUT + 'bang_xa.png'); at4.im.save(OUT + 'bang_hoa.png'); mesh = {k: RES + f'{k}.obj' for k in MH}
HV = dict(cot_den=[(.9, .9, 0, 0)], co_trang=[(1.3, 1.3, 0, 0)], cay_so=[(1.7, 1.3, 0, -.1)], cay_so_n=[(1.5, 1.2, 0, -.1)], bep_chao=[(2.1, 1.8, 0, 0)], ghe=[(2.0, .8, 0, 0)], ban_thuoc=[(4.9, 2.2, 0, -.3)], chum=[(1.5, 1.3, 0, 0)], chum2=[(1.35, 1.2, .1, 0)],
          **{k: [(1.7, 1.6, 0, 0), (2.1, 1.4, 1.95, 0), (1.3, .8, .55, 1.1)] for k in ('cot_xich', 'cot_xich2', 'cot_xich_lon')})
SP = (39.6, 8.4); la_hoa = [k for k in MH if k.startswith('bh_')]; cay_ = [k for k in MH if k.startswith(('cay_', 'co_')) and k != 'co_trang']; mai_ = [k for k in MH if k.startswith(('mai_', 'nha_'))]; che_ = ['cot_xich', 'cot_xich2', 'cot_xich_lon', 'ban_thuoc', 'co_trang', 'mang_tre']; che_ = [k for k in che_ if k in MH]
MAT = {'mat_cc': (RES + 'bang_mau.png', [k for k in MH if k not in cay_ + mai_ + che_ + la_hoa + ['go', 'doi_da', 'mat_san']]), 'mat_cay': (RES + 'bang_mau.png', cay_), 'mat_cg': (RES + 'bang_mau.png', che_), 'mat_mai': (RES + 'bang_mau.png', mai_), 'mat_da': (RES + 'bang_xa.png', ['go', 'doi_da']), 'mat_hoa': (RES + 'bang_hoa.png', la_hoa)}
TEP = OUT + 'huyet_hoa.tscn'; n = viet_canh(G, 'HuyetHoa', RES + 'nen.png', W0, D0, spawn=SP, gioi_min=(-41., -26.), gioi_max=(43.4, 39.), quai=False, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=MAT, hop_va_cham=HV, den=(), out=TEP)
import shutil
shutil.copy(G + '/canh/hac_vuc/cong_do/suong.png', OUT + 'suong.png'); a = np.array(Image.open(G + '/canh/khong_khi/canh_hoa.png').convert('RGBA')).astype(float); L = lum(a); L = L / max(1., np.percentile(L[a[..., 3] > 0], 90)); a[..., :3] = L[..., None] * np.array((214., 48, 70)); Image.fromarray(a.clip(0, 255).astype(np.uint8)).save(OUT + 'canh_roi.png')      # cánh hoa bay: hình cánh hoa có sẵn đổi sang đỏ thắm

# ======================== viền chặn theo mép đường, mép gò ========================
def lap_vien(F, x0, x1, z0, z1, b=.5):                                                     # đường viền F = 0 (marching squares), trả về các đường gấp khúc
    X, Z = np.meshgrid(np.arange(x0, x1 + b / 2, b), np.arange(z0, z1 + b / 2, b)); V = F(X, Z); V[[0, -1]] = -1; V[:, [0, -1]] = -1; ke = {}
    def cat(p, q): t = V[p] / (V[p] - V[q]); return (X[p] + (X[q] - X[p]) * t, Z[p] + (Z[q] - Z[p]) * t)
    for i in range(V.shape[0] - 1):
        for j in np.nonzero((V[i:i + 2, :-1].max(0).clip(V[i:i + 2, 1:].max(0)) > 0) & (V[i:i + 2, :-1].min(0).clip(None, V[i:i + 2, 1:].min(0)) <= 0))[0]:
            c_ = [(i, j), (i, j + 1), (i + 1, j + 1), (i + 1, j)]; d_ = []
            for k in range(4):
                p, q = c_[k], c_[(k + 1) % 4]
                if (V[p] > 0) != (V[q] > 0): d_.append((tuple(sorted((p, q))), V[p] > 0))
            for u in range(0, len(d_), 2): s_ = d_[u:u + 2]; r_, v_ = [q[0] for q in s_ if q[1]], [q[0] for q in s_ if not q[1]]; r_ and v_ and ke.__setitem__(r_[0], v_[0])
    ra = []
    while ke:
        a_ = next(iter(ke)); o = [cat(*a_)]; c_ = a_
        while c_ in ke: c_ = ke.pop(c_); o.append(cat(*c_))
        ra.append(o)
    return ra
def gon_(ps, e=.14):                                                                       # bỏ bớt điểm gần thẳng hàng
    if len(ps) < 3: return ps
    a, b = np.array(ps[0]), np.array(ps[-1]); d = b - a; L_ = math.hypot(*d); q = np.array(ps); k = np.abs((q[:, 0] - a[0]) * d[1] - (q[:, 1] - a[1]) * d[0]) / L_ if L_ > .3 else np.hypot(q[:, 0] - a[0], q[:, 1] - a[1]); i = int(np.argmax(k)); return gon_(ps[:i + 1], e)[:-1] + gon_(ps[i:], e) if k[i] > e and 0 < i < len(ps) - 1 else [ps[0], ps[-1]]
def di_duoc(X, Z):
    s = np.where(go_(X, Z) > -1.0, -1., di(X, Z) - .15); s = np.maximum(s, go_(X, Z) - .62); return np.maximum(s, np.minimum(np.minimum(BG - .12 - np.abs(X), Z - ZB1 + 1.0), ZB0 + 1.4 - Z))
RANH = []; DAY_ = .9
def R2(x0, x1, z0, z1, q=0.): RANH.append((x1 - x0, z1 - z0, (x0 + x1) / 2, (z0 + z1) / 2, q))
VIEN = [gon_(v) for v in lap_vien(di_duoc, -45, 47, -30, 42)]
for v in VIEN:
    for (xa, za), (xb_, zb_) in zip(v, v[1:]):
        L_ = math.hypot(xb_ - xa, zb_ - za)
        if L_ < .05: continue
        nx, nz = (zb_ - za) / L_, -(xb_ - xa) / L_; mx, mz = (xa + xb_) / 2, (za + zb_) / 2
        if float(di_duoc(np.array([[mx + nx * .3]]), np.array([[mz + nz * .3]]))[0, 0]) > 0: nx, nz = -nx, -nz      # đẩy hộp ra phía ngoài lối đi
        RANH.append((L_ + .12, DAY_, mx + nx * DAY_ / 2, mz + nz * DAY_ / 2, -math.degrees(math.atan2(zb_ - za, xb_ - xa))))
print('vien', len(VIEN), 'doan', len(RANH))
for x, z, n_ in NHA.values(): w = n_ * RONG / 2 + .6; R2(x - w, x + w, z - 3.6, z + 3.62); R2(x - 1.75, x + 1.75, z + 3.4, z + 4.24)      # nhà và bậc nhà
NG_ = [(-3.6, -1.9), (5.6, -22.6), (-5.2, -20.6)]; [R2(x - .42, x + .42, z - .30, z + .30) for x, z in NG_]      # chân người đứng yên

# ======================== cảnh ========================
c = open(TEP, encoding='utf8').read(); ER, SR_, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
for s_, i_ in (('nguoi_cho', 's_nguoi'), ('cong_canh', 's_cong'), ('do_hoa_nhe', 's_nhe'), ('loi_dan', 's_dan'), ('mat_cao', 's_cao'), ('gio_bien', 's_gio'), ('tro_bay', 's_tro'), ('lua_chay', 's_lua'), ('hoi_nong', 's_hoi'), ('quang_lua', 's_quang')): ext('Script', f'res://canh/{s_}.gd', i_)
ext('ArrayMesh', RES + 'mat_san.obj', 'm_nen')
for k, i_ in (('hoa_nga', 'sh_hoa'), ('vet_gio', 'sh_vet'), ('suong', 'sh_suong'), ('quang_tron', 'sh_quang'), ('tia_nang', 'sh_tia')): ext('Shader', f'res://canh/khong_khi/{k}.gdshader', i_)
ext('Texture2D', RES + 'suong.png', 't_suong'); ext('Texture2D', RES + 'canh_roi.png', 't_canh')
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
for k, bk in (('mat_cg', 2.8), ('mat_cay', 3.2), ('mat_mai', 4.4), ('mat_da', 2.6), ('mat_hoa', 1.7)): i_ = c.index(f'id="{k}"'); j_ = c.index('ban_kinh = 1.9', i_); c = c[:j_] + f'ban_kinh = {bk}' + c[j_ + 14:]
i_ = c.index('id="mat_hoa"'); j_ = c.index('ExtResource("sh_vat")', i_); c = c[:j_] + 'ExtResource("sh_hoa")' + c[j_ + len('ExtResource("sh_vat")'):]
N_.append('[node name="Ranh" type="StaticBody3D" parent="."]')
for i, (w, d, x_, z_, q) in enumerate(RANH): SR_.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, 40, {d:.2f})'); N_.append(f'[node name="Ranh{i}" type="CollisionShape3D" parent="Ranh"]{NL}position = Vector3({x_:.2f}, 6, {z_:.2f}){NL}' + (f'rotation_degrees = Vector3(0, {q:.1f}, 0){NL}' if q else '') + f'shape = SubResource("ranh_{i}")')
dg_ = ', '.join('%.2f, %.2f' % vg(i, .995) for i in range(0, NG, 2))
N_.append(f'[node name="CaoGo" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}cao = {HG:g}{NL}da_giac = PackedVector2Array({dg_}){NL}bac = Array[Rect2]([Rect2({-BG - .1:g}, {ZB1:g}, {2 * BG + .2:g}, {ZB0 - ZB1:g})]){NL}phia_thap = PackedStringArray("nam")')
# ---- gió, cánh hoa, sương, ánh trăng ----
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_vet"]{NL}shader = ExtResource("sh_vet"){NL}shader_parameter/mau = Vector3(0.80, 0.80, 0.94)'); N_.append(f'[node name="Gio" type="Node3D" parent="."]{NL}script = ExtResource("s_gio"){NL}chat = SubResource("m_vet"){NL}huong = Vector3(0.98, 0, 0.2)')
N_.append(f'[node name="CanhHoa" type="Node3D" parent="."]{NL}script = ExtResource("s_tro"){NL}anh = ExtResource("t_canh"){NL}so = 60')
for ten, x, y, z, w, h, k in (('SuongDinh', 0, 13., -45.6, 130, 9.0, 1), ('SuongVach', -6, 5.6, -38.6, 110, 6.0, 0), ('SuongTay', -42, 2.0, -12, 22, 3.6, 2), ('SuongDong', 42, 2.2, -14, 20, 3.6, 2), ('SuongTayNam', -34, 1.6, 27, 26, 2.8, 0), ('SuongDongNam', 35, 1.6, 25, 24, 2.8, 0), ('SuongNam', 0, 1.2, 40.6, 90, 2.6, 0)):
    toc, manh = ((.010, .28), (-.008, .38), (.012, .22))[k]; lap = max(1, round(w / 21.3 * (2.4 / h) ** .5, 2))
    SR_.append(f'[sub_resource type="ShaderMaterial" id="m_{ten}"]{NL}render_priority = 1{NL}shader = ExtResource("sh_suong"){NL}shader_parameter/anh = ExtResource("t_suong"){NL}shader_parameter/lap = Vector2({lap}, 1){NL}shader_parameter/toc = {toc}{NL}shader_parameter/manh = {manh}{NL}shader_parameter/mau = Color(0.70, 0.67, 0.84, 1)')
    SR_.append(f'[sub_resource type="QuadMesh" id="{ten}_q"]{NL}material = SubResource("m_{ten}"){NL}size = Vector2({w}, {h})'); N_.append(f'[node name="{ten}" type="MeshInstance3D" parent="."]{NL}position = Vector3({x}, {y:g}, {z}){NL}cast_shadow = 0{NL}mesh = SubResource("{ten}_q")')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_tia"]{NL}render_priority = 3{NL}shader = ExtResource("sh_tia"){NL}shader_parameter/mau = Color(0.70, 0.80, 1.0, 1){NL}shader_parameter/manh = 0.15')
for i, (x, z, w, h) in enumerate(((-3, .5, 9, 15), (4.5, 3.5, 7, 14))): SR_.append(f'[sub_resource type="QuadMesh" id="q_tia{i}"]{NL}material = SubResource("m_tia"){NL}size = Vector2({w}, {h})'); N_.append(f'[node name="TiaTrang{i}" type="MeshInstance3D" parent="."]{NL}position = Vector3({x + 2:g}, {h / 2 - .4 + (HG if i < 2 else 0):g}, {z:g}){NL}rotation_degrees = Vector3(-12, 0, -16){NL}cast_shadow = 0{NL}mesh = SubResource("q_tia{i}")')
# ---- đèn bạc, cửa sổ, bếp cháo ----
v4 = lambda ds: 'PackedVector4Array(' + ', '.join(f'{x:.2f}, {y:.2f}, {z:.2f}, {k:g}' for x, y, z, k in ds) + ')'
for i_, mau in (('quang', '0.34, 0.47, 0.66'), ('quang_v', '0.52, 0.29, 0.10'), ('quang_l', '0.80, 0.46, 0.18')): SR_.append(f'[sub_resource type="ShaderMaterial" id="m_{i_}"]{NL}render_priority = 2{NL}shader = ExtResource("sh_quang"){NL}shader_parameter/mau = Color({mau}, 1)')
BACD = [(NHA[k][0] + x, y, NHA[k][1] + z + .3, 3.2) for k, x, y, z in DEN_] + [(CDEN[0] + 1.05, 2.75, CDEN[1] + .3, 3.8)]; CUAS = [(x + (i - (n_ - 1) / 2) * RONG, 2.75, z + 2.3, 4.2) for x, z, n_ in NHA.values() for i in range(n_)]
for ten, ds, k in (('QuangBac', BACD, 'quang'), ('QuangCua', CUAS, 'quang_v'), ('QuangBep', [(NOI[0], .75, NOI[1] + .5, 3.4)], 'quang_l')): N_.append(f'[node name="{ten}" type="MultiMeshInstance3D" parent="."]{NL}material_override = SubResource("m_{k}"){NL}cast_shadow = 0{NL}script = ExtResource("s_quang"){NL}cho = {v4(ds)}')
def den(ten, x, y, z, mau, nang, tam): N_.append(f'[node name="{ten}" type="OmniLight3D" parent="."]{NL}position = Vector3({x:g}, {y:.2f}, {z:g}){NL}light_color = Color({mau}, 1){NL}light_energy = {nang:g}{NL}omni_range = {tam:g}{NL}distance_fade_enabled = true{NL}distance_fade_begin = 38.0{NL}distance_fade_length = 8.0')
for k, (x, z, n_) in NHA.items(): den('DenNha_' + k, x, 3.0, z + 5.2, '0.66, 0.78, 1.0', 1.3, 9.5 if n_ > 3 else 7.5)
den('DenDuong', CDEN[0] + 1.05, 2.6, CDEN[1] + .8, '0.66, 0.78, 1.0', 1.2, 6.5)
def hu(ten, x, y, z, s_, **kw): N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}position = Vector3({x:g}, {y:g}, {z:g}){NL}script = ExtResource("{s_}")' + ''.join(f'{NL}{k} = {v}' for k, v in kw.items()))
hu('LuaBep', NOI[0], .20, NOI[1] + .1, 's_lua', co=.42, nang_den=1.2, tam_den=5.0); hu('HoiChao', NOI[0], 1.55, NOI[1], 's_hoi', co=.9)
# ---- người ----
DX = 'huong_dung = "xuong"'; RG = lambda v, n_, them='': f'rieng = {v}\n{DX}\nnhip = {n_}' + them
DN = [(11.0, -21.0), (17.6, -14.6), (24.4, -8.4), (26.0, 1.6), (22.8, 11.6), (13.4, 19.8), (1.6, 23.4), (1.2, 15.6), (1.2, 9.6), (4.6, 6.2)]; TUA = [(*p, 0., '') for p in DN[1:-1]]
NGUOI = [('ChinMuoiChin', 'chin_muoi_chin', (NG_[0][0], HG, NG_[0][1]), RG(.45, 3.0)), ('NguoiThatNut', 'nguoi_that_nut', (NG_[1][0], 0., NG_[1][1]), RG(.6, 3.2)), ('NguoiMoiBo', 'tu_do', (NG_[2][0], 0., NG_[2][1]), RG(.4, 3.4)),
         ('GanhNuocMua', 'ganh_nuoc', [(*DN[0], 5.0, 'len'), *TUA, (*DN[-1], 5.0, 'phai'), *TUA[::-1]], 'toc = 1.55')]
v3_ = lambda ds: 'PackedVector3Array(' + ', '.join(f'{x:.2f}, 0, {z:.2f}' for x, z in ds) + ')'
def nap(a_):
    if not any(f'"n_{a_}"' in e for e in ER): ext('Texture2D', f'res://canh/nguoi/{a_}.png', f'n_{a_}'); ext('Texture2D', f'res://canh/nguoi/{a_}_khoi.png', f'k_{a_}')
for ten, a_, cho, them in NGUOI:
    if not os.path.exists(G + f'/canh/nguoi/{a_}.png'): print('chua co hinh', a_); continue
    nap(a_); vt_ = f'position = Vector3({cho[0]:.2f}, {cho[1]:.2f}, {cho[2]:.2f}){NL}' if isinstance(cho, tuple) else f'duong = {v3_([d[:2] for d in cho])}{NL}dung_tai = PackedFloat32Array({", ".join(str(d[2]) for d in cho)}){NL}nhin_tai = PackedStringArray({", ".join(chr(34) + d[3] + chr(34) for d in cho)}){NL}'
    N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_nguoi"){NL}{vt_}anh = ExtResource("n_{a_}"){NL}khoi = ExtResource("k_{a_}"){NL}{them}')
N_.append(f'[node name="LoiDan" type="Node" parent="."]{NL}script = ExtResource("s_dan"){NL}chu = "Cánh Đồng Huyết Hoa. Đường chỉ đi vòng, không ai giẫm lên hoa."')
# ---- cổng ----
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, x_, z_, w, d, kh, them in (('Dong', 43.0, 8.5, 1.2, 6.4, 'toi = "res://canh/hac_vuc/cong_do/cong_do.tscn"\ncong_den = "Tay"', 'vao = Vector3(-3.6, 0, 0)\nhuong_vao = "trai"'), ('Nam', 0., 38.4, 5.4, 1.2, 'khoa = "Lối xuống Vô Đáy Uyên chưa mở."', 'vao = Vector3(0, 0, -3.6)\nhuong_vao = "len"')):
    SR_.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 40, {d})'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_:g}, 0, {z_:g}){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{kh}{NL}{them}'); N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 0.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR_) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.32, 0.28, 0.38, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.42, 0.38, 0.49, 1)'), ('light_color = Color(1, 0.92, 0.78, 1)', 'light_color = Color(0.98, 0.96, 1.0, 1)'), ('ambient_light_color = Color(0.66, 0.72, 0.9, 1)', 'ambient_light_color = Color(0.79, 0.74, 0.81, 1)'),
               ('adjustment_saturation = 1.1', 'adjustment_saturation = 1.04'), ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 62.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 80.0'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.03'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\ncay_roi = PackedStringArray("khong_co")\nco_buom = false\nco_tia = false\nmau_hat = Color(0.70, 0.82, 1, 0.6)\n\n[node name="ChienDau"')): sua(a_, b_)
sua('script = ExtResource("mq")\n', 'script = ExtResource("mq")\nvung_lui = Rect2(-20, -30, 40, 14)\nlui_them = 1.18\n')
sua('mesh = SubResource("mesh_nen")' + NL, 'mesh = ExtResource("m_nen")' + NL + 'material_override = SubResource("mat_nen")' + NL + 'cast_shadow = 0' + NL)
for k in ('co_kho', 'co_kho_n', 'co_lau_n', *la_hoa): f'mesh = ExtResource("m_{k}")' + NL in c and sua(f'mesh = ExtResource("m_{k}")' + NL, f'mesh = ExtResource("m_{k}")' + NL + 'cast_shadow = 0' + NL, -1)
open(TEP, 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat; atlas', at.cur, at3.cur, at4.cur, 'ranh', len(RANH), 'nguoi', len(NGUOI), 'tam giac', sum(len(MH[p[0]].v) // 3 for p in P))
