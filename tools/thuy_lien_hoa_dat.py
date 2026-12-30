# Phần cuối của tools/thuy_lien_hoa.py: đặt vật, viền chặn, nước, cá, vịt, quái, cổng.
P = []; RANH, RANH_N = [], []                                                                 # RANH_N: mép nước sâu, tay vịn cầu: chặn chân chứ không chặn tia nước
def add(k, x, z, y=None, q=0.): P.append((k, x, cao_d(x, z) if y is None else y, z, q))
def doan(R, a, b, day=.6, them=.3): a, b = np.array(a, float), np.array(b, float); c_ = (a + b) / 2; d_ = b - a; R.append((float(np.hypot(*d_)) + them, day, float(c_[0]), float(c_[1]), -math.degrees(math.atan2(d_[1], d_[0]))))
for k in ['bo_dat'] + [f'cau_{i}' for i in range(len(CAU))] + ['nha_san', 'mai_nha_san', 'san_nha']: add(k, 0, 0, 0)
for k in ('dinh', 'mai_dinh'): add(k, DINH[0], DINH[1], 0)
for k in [k for k in MH if k.startswith('sen_') and k != 'sen_cat']: add(k, 0, 0, NUOC + .14)
for x, z, r in BUI: add('tu_cau' if r >= 1.2 else 'tu_cau_nho', x, z, 0)
for i, (x, z) in enumerate(DEN_C): add('den_co' if x < 0 else 'den_co_t', x, z, 0)
g = np.random.default_rng(77); DA_ = []
for x, z, r in BUI: a = g.uniform(.3, 1.0); add('da_be', x + (r + .1) * (1 if g.random() < .5 else -1), z + .5, 0); add('hoa_trang' if g.random() < .5 else 'bui_nho', x + r * .9 * (1 if x < 0 else -1), z - .5, 0)
for x, z in ((-6.4, -14.6), (5.8, -14.4), (-16.6, 6.4), (15.8, -8.0), (-35.4, -9.6), (35.8, 9.4), (-17.0, 22.6), (16.8, 19.0), (1.2, 27.6), (-2.8, -27.8), (29.4, 11.6), (-22.4, -12.4), (4.2, 1.6), (-4.4, -3.4)):
    if tr1(SDC, x, z) > .4: DA_.append((x, z)); add('da_vuon' if tr1(SDC, x, z) > .8 and abs(x) > 5 else 'da_be', x, z, 0)
n_ = 0; dl_ = lambda x, z: min(float(gan_d(np.array([x]), np.array([z]), ds)[0]) for ds in LOI)
while n_ < 170:                                                                                # búi cỏ, hoa trắng quanh mép đảo, thưa ở lối đi
    x, z = g.uniform(-38, 38), g.uniform(-30, 30); s = tr1(SDC, x, z)
    if s < .35 or s > 3.4 and g.random() < .75 or dl_(x, z) < 1.8 or tr1(SDQ, x, z) > -.5 or math.hypot(x, z + 1.4) < 4.4: continue
    n_ += 1; add('hoa_trang' if g.random() < .10 else 'co_bui', x, z, 0, g.uniform(-20, 20))
LAU_ = []
def lau(x, z, k=None): LAU_.append((x, z)); add(k or ('lau', 'lau_b', 'lau_thap')[int(g.integers(3))], x, z, -.4 if tr1(SDL, x, z) < 0 else 0)
for x, z in ((-42.4, 21), (-43, 26.4), (-38, 31.6), (-30, 32.6), (42.4, 21), (43, 26.4), (38, 31.6), (30, 32.6), (-43, -24), (43, -24), (-40, -20), (40, -20), (-12, 32.6), (12, 32.6), (-41, 9), (41, 9)):      # khóm lau: 3-4 bụi mỗi khóm
    for i in range(4): a, r = g.uniform(0, 6.28), g.uniform(.2, 1.3); lau(x + r * math.cos(a), z + r * .6 * math.sin(a), 'lau_thap' if z > 25 else None)
for x in np.arange(-64, 64, 1.35):                                                              # dải lau sậy ven bờ bắc
    if -32.5 < x < -18.6: continue
    for dz in (.5, -1.3): lau(x + g.uniform(-.5, .5), float(bac_z(x)) + dz + g.uniform(-.4, .4), ('lau', 'lau_b', 'lau_thap')[int(g.integers(3 if dz > 0 else 2))])
for x, z in ((-39, -35.4), (-9, -35.8), (10, -36), (27, -35.6), (40, -35.2), (-52, -36), (53, -36.4), (-16, -38), (18.6, -38.6), (-33.6, -38), (33.6, -39)): add('lieu_to' if g.random() < .6 else 'lieu', x, z, 0)
for x in np.arange(-64, 64, 2.6): add(('bui', 'bui', 'da_vuon', 'tu_cau')[int(g.integers(4))] if g.random() < .8 else 'bui_nho', x + g.uniform(-.8, .8), -37.4 + g.uniform(-1.2, 1), 0); add('bui', x + g.uniform(-1, 1), -41 + g.uniform(-1.4, 1.4), 0)
for x in np.arange(-62, 63, 6.4): add('lieu_to' if g.random() < .5 else 'lieu', x + g.uniform(-1.6, 1.6), -44 + g.uniform(-1.4, 1.4), 0)
dung = {p[0] for p in P} | {'thuyen_nan'}
for k in list(MH): MH[k].save(OUT + f'{k}.obj') if k in dung else MH.pop(k)
at.im.save(OUT + 'bang_mau.png'); mesh = {k: RES + f'{k}.obj' for k in MH}
HV = dict(tu_cau=[(2.1, 1.0, 0, 0)], tu_cau_nho=[(1.6, .8, 0, 0)], den_co=[(.6, .6, 0, 0)], den_co_t=[(.6, .6, 0, 0)], da_vuon=[(1.3, .7, 0, 0)])
SP = (30.6, .4); cay_ = [k for k in MH if k.startswith(('lieu', 'bui', 'tu_cau', 'lau', 'co_', 'hoa_'))]; mai_ = ['mai_dinh']; nha_ = ['nha_san', 'mai_nha_san']; sen_ = [k for k in MH if k.startswith('sen_')]
MAT = {'mat_lh': (RES + 'bang_mau.png', [k for k in MH if k not in cay_ + mai_ + nha_ + sen_]), 'mat_cay': (RES + 'bang_mau.png', cay_), 'mat_sen': (RES + 'bang_mau.png', sen_), 'mat_cg': (RES + 'bang_mau.png', nha_), 'mat_mai': (RES + 'bang_mau.png', mai_)}
TEP = OUT + 'lien_hoa_trach.tscn'; n = viet_canh(G, 'LienHoaTrach', RES + 'nen.png', W0, D0, spawn=SP, gioi_min=(-45.9, -31.), gioi_max=(45.9, 33.6), quai=True, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=MAT, hop_va_cham=HV, den=(), out=TEP)
# ======================== viền chặn: mép thềm nông, mép cồn đình, tay vịn cầu, lan can đình ========================
def vien(ds, giu, kin=True, buoc=.25, dai=2.2):
    Q = np.array(ds + ds[:1] if kin else ds, float); S = np.concatenate(([0], np.cumsum(np.hypot(*np.diff(Q, axis=0).T)))); s = np.linspace(0, S[-1], max(2, round(S[-1] / buoc) + 1)); q = np.stack([np.interp(s, S, Q[:, k]) for k in (0, 1)], 1); T = np.gradient(q, axis=0); T /= np.hypot(T[:, 0], T[:, 1])[:, None] + 1e-9; N_ = np.stack([T[:, 1], -T[:, 0]], -1)
    if kin and sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(Q, Q[1:])) < 0: N_ = -N_
    ok = np.array([giu(*(p + n * .3)) and abs(p[0]) < 47 and p[1] > -34 for p, n in zip(q, N_)], int); f = np.flatnonzero(np.diff(np.concatenate(([0], ok, [0])))); o = 0
    for a, b in zip(f[::2], f[1::2]):
        b -= 1
        if b - a < 1: continue
        I = np.unique(np.linspace(a, b, max(1, math.ceil((b - a) * buoc / dai)) + 1).round().astype(int))
        for i, j in zip(I, I[1:]): doan(RANH_N, q[i] + (N_[i] + N_[j]) / 2 * .30, q[j] + (N_[i] + N_[j]) / 2 * .30); o += 1
    return o
ngoai = lambda x, z: tr1(DI, x, z) < 0
for v in DAO + BAI: vien(bau(*v, t=NG, n=160), ngoai)
for q in NOI: vien(q, ngoai)
vien(bau(*TAM, n=160), ngoai)
for a, b, w in CAU:
    q = goc_cau(a, b, w)
    for p, r, e in ((q[0], q[1], 1), (q[3], q[2], -1)): p, r = np.array(p), np.array(r); c_ = (np.array(a) + b) / 2; n0 = (p + r) / 2 - c_; n0 /= np.hypot(*n0); L = np.hypot(*(r - p)); t = np.arange(0, L + .01, .25); ok = np.array([tr1(SDC, *(p + (r - p) * s / L + n0 * .1)) < .15 and abs((p + (r - p) * s / L)[0]) < 48 for s in t], int); f = np.flatnonzero(np.diff(np.concatenate(([0], ok, [0])))); [doan(RANH_N, p + (r - p) * t[i] / L + n0 * .22, p + (r - p) * t[j - 1] / L + n0 * .22, .4, .1) for i, j in zip(f[::2], f[1::2]) if j - i > 1]
for i in range(8):                                                                             # nền đình cao: chỉ lên được ở bậc nam
    p, q = np.array(d8(3.42, i)), np.array(d8(3.42, i + 1)); c_ = (p + q) / 2; o_ = np.array(DINH[:2])
    if abs(c_[0]) < .3 and c_[1] > 0: [doan(RANH, o_ + (e * 1.30, c_[1] - .1), o_ + (e * 1.30, c_[1] + .7), .3, .1) for e in (-1, 1)]; continue
    doan(RANH, o_ + p, o_ + q, .36, .1)
RANH.append((1.3, 1.1, DINH[0], DINH[1] - .2, 0.)); print('ranh', len(RANH), 'mep nuoc', len(RANH_N))
# ======================== cảnh ========================
c = open(TEP, encoding='utf8').read(); ER, SR_, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
for s_, i_ in (('cong_canh', 's_cong'), ('do_hoa_nhe', 's_nhe'), ('loi_dan', 's_dan'), ('mat_bien', 's_bien'), ('ca_bien', 's_ca'), ('toe_nuoc', 's_toe'), ('mat_cao_anh', 's_cao'), ('mat_cao', 's_cao2'), ('loi_nuoc', 's_loi'), ('vit_boi', 's_vit'), ('chuon_chuon', 's_chuon'), ('thuyen_nhap', 's_thuyen')): ext('Script', f'res://canh/{s_}.gd', i_)
SV = 'res://canh/thuy/sinh_vat/'; ext('Shader', 'res://canh/khong_khi/nen.gdshader', 'sh_bai'); ext('Shader', 'res://canh/khong_khi/bien.gdshader', 'sh_bien')
for t_, i_ in ((RES + 'ban_do_nuoc.png', 't_nuoc'), (RES + 'nen_phu.png', 't_nen'), (RES + 'day_ho.png', 't_day'), (RES + 'phan_chieu.png', 't_phan'), (RES + 'cao_thap.png', 't_cao'), ('res://canh/khong_khi/nhieu_bien.png', 't_nhieu')): ext('Texture2D', t_, i_)
ext('ArrayMesh', RES + 'bai_cat.obj', 'mb_bai'); ext('ArrayMesh', RES + 'thuyen_nan.obj', 'mb_thuyen')
for k_ in ('ca_bien', 'vong_nuoc'): ext('Shader', f'res://canh/khong_khi/{k_}.gdshader', f'sh_{k_}')
if not os.path.exists(OUT + 'phan_chieu.png'): Image.new('RGBA', (64, 32)).save(OUT + 'phan_chieu.png')
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
sua('res://canh/khong_khi/nen.gdshader', 'res://canh/khong_khi/nen_ke.gdshader'); sua('[node name="MatDat" type="MeshInstance3D" parent="."]', '[node name="MatDat" type="MeshInstance3D" parent="."]\nvisible = false')
for k, bk in (('mat_cay', 2.4), ('mat_mai', 3.8)): i_ = c.index(f'id="{k}"'); j_ = c.index('ban_kinh = 1.9', i_); c = c[:j_] + f'ban_kinh = {bk}' + c[j_ + 14:]
V4 = lambda ds: 'Array[Vector4]([' + ', '.join('Vector4(' + ', '.join(f'{v:g}' for v in d) + ')' for d in ds) + '])'; V3 = lambda ds: 'PackedVector3Array(' + ', '.join(f'{v:g}' for d in ds for v in d) + ')'; V2 = lambda ds: 'PackedVector2Array(' + ', '.join(f'{v:.2f}' for d in ds for v in d) + ')'
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_bien"]{NL}shader = ExtResource("sh_bien"){NL}shader_parameter/ban_do = ExtResource("t_nuoc"){NL}shader_parameter/nhieu = ExtResource("t_nhieu"){NL}shader_parameter/day_bien = ExtResource("t_day"){NL}shader_parameter/phan_chieu = ExtResource("t_phan"){NL}shader_parameter/goc = Vector2({BX0:g}, {BZ0:g}){NL}shader_parameter/co = Vector2({BW:g}, {BD:g})'
           f'{NL}shader_parameter/sau = Color(0.02, 0.34, 0.50, 1){NL}shader_parameter/vua = Color(0.04, 0.50, 0.62, 1){NL}shader_parameter/nong = Color(0.24, 0.80, 0.80, 1)')
SR_.append(f'[sub_resource type="PlaneMesh" id="q_bien"]{NL}material = SubResource("m_bien"){NL}size = Vector2(200, 130){NL}subdivide_width = 99{NL}subdivide_depth = 64')
N_.append(f'[node name="Bien" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, {NUOC}, 14){NL}cast_shadow = 0{NL}extra_cull_margin = 1.0{NL}mesh = SubResource("q_bien"){NL}script = ExtResource("s_bien"){NL}he_song = 0.26')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_bai"]{NL}shader = ExtResource("sh_bai"){NL}shader_parameter/anh = ExtResource("t_nen")'); N_.append(f'[node name="BaiCat" type="MeshInstance3D" parent="."]{NL}cast_shadow = 0{NL}material_override = SubResource("m_bai"){NL}mesh = ExtResource("mb_bai")')
N_.append(f'[node name="CaoThap" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}anh = ExtResource("t_cao"){NL}goc = Vector2({BX0:g}, {BZ0:g}){NL}rong = Vector2({BW:g}, {BD:g})')
N_.append(f'[node name="NenDinh" type="Node3D" parent="."]{NL}script = ExtResource("s_cao2"){NL}cao = {YD}{NL}da_giac = {V2([(DINH[0] + d8(3.58, i)[0], DINH[1] + d8(3.58, i)[1]) for i in range(8)])}{NL}bac = Array[Rect2]([Rect2(-1.35, {DINH[1] + _zn:.2f}, 2.7, 0.84)]){NL}phia_thap = PackedStringArray("nam")')
for ten, R, nhom in (('Ranh', RANH, ''), ('RanhNuoc', RANH_N, ' groups=["ranh_nuoc"]')):
    N_.append(f'[node name="{ten}" type="StaticBody3D" parent="."{nhom}]')
    for i, (w, d, x_, z_, q) in enumerate(R): SR_.append(f'[sub_resource type="BoxShape3D" id="{ten}_{i}"]{NL}size = Vector3({w:.2f}, 40, {d:.2f})'); N_.append(f'[node name="{ten}{i}" type="CollisionShape3D" parent="{ten}"]{NL}position = Vector3({x_:.2f}, 6, {z_:.2f}){NL}' + (f'rotation_degrees = Vector3(0, {q:.1f}, 0){NL}' if q else '') + f'shape = SubResource("{ten}_{i}")')
N_.append(f'[node name="ThuyenNan" type="Node3D" parent="."]{NL}position = Vector3(-15.2, {NUOC}, -29.6){NL}rotation_degrees = Vector3(0, 78, 0){NL}script = ExtResource("s_thuyen"){NL}dai = 5.8{NL}rong = 1.9'); N_.append(f'[node name="Hinh" type="MeshInstance3D" parent="ThuyenNan"]{NL}material_override = SubResource("mat_lh"){NL}mesh = ExtResource("mb_thuyen")')
# ---- cá, vịt, chuồn chuồn, nước toé ----
SAT = np.maximum(SDL, DI); CA = [('CaChep', 'ca_chep', 'dan', 5, .85, .44, 1.25, 11.0, .10, 3.8, [(-30.4, -23.6, 3.4, 2.2), (30.6, -23.8, 3.4, 2.2), (0, 36.4, 6, 2.0)]), ('CaKoi', 'ca_koi', 'dan', 5, .75, .36, 1.1, 14.0, .10, 3.8, [(-9.0, -.8, 2.2, 5.0), (9.0, -.8, 2.2, 5.0)])]
for ten, k, kieu, so, toc, sau, co__, nhay, uon_, song_, vg_ in CA:
    for x, z, rx, rz in vg_:
        for a in np.linspace(0, 6.28, 40):
            p_ = (x + (rx + .3) * math.cos(a), z + (rz + .3) * math.sin(a))
            if tr1(SAT, *p_) > -.2: print('CA CHUI DAT', ten, x, z, [round(v, 1) for v in p_]); break
    ext('Texture2D', SV + k + '.png', f't_{k}'); ext('ArrayMesh', SV + k + '.obj', f'mb_{k}'); SR_.append(f'[sub_resource type="ShaderMaterial" id="m_{k}"]{NL}shader = ExtResource("sh_ca_bien"){NL}shader_parameter/anh = ExtResource("t_{k}"){NL}shader_parameter/kieu = 0{NL}shader_parameter/uon = {uon_}{NL}shader_parameter/song = {song_}{NL}shader_parameter/mau_nuoc = Color(0.06, 0.40, 0.52, 1){NL}shader_parameter/day = Vector2(1.84, 0.15)')
    N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_ca"){NL}luoi = ExtResource("mb_{k}"){NL}chat = SubResource("m_{k}"){NL}kieu = "{kieu}"{NL}vung = {V4(vg_)}{NL}so_con = {so}{NL}toc = {toc}{NL}sau = {float(sau)}{NL}co = {co__}{NL}nhay = {float(nhay)}')
for k in ('vit_duc', 'vit_cai', 'chuon'): ext('Texture2D', SV + k + '.png', f't_{k}'); ext('ArrayMesh', SV + k + '.obj', f'mb_{k}'); SR_.append(f'[sub_resource type="StandardMaterial3D" id="m_{k}"]{NL}transparency = 2{NL}alpha_scissor_threshold = 0.4{NL}cull_mode = 2{NL}albedo_texture = ExtResource("t_{k}"){NL}texture_filter = 0{NL}roughness = 1.0{NL}specular_mode = 2')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_vong"]{NL}shader = ExtResource("sh_vong_nuoc")'); SR_.append(f'[sub_resource type="StandardMaterial3D" id="m_giot"]{NL}shading_mode = 0{NL}albedo_color = Color(0.90, 0.98, 1, 1){NL}billboard_mode = 3{NL}billboard_keep_scale = true')
VIT = [(-33.6, -25.0, 2.0, 1.2), (31.0, -26.6, 3.0, 1.2)]
N_.append(f'[node name="VitBoi" type="Node3D" parent="."]{NL}script = ExtResource("s_vit"){NL}luoi_duc = ExtResource("mb_vit_duc"){NL}luoi_cai = ExtResource("mb_vit_cai"){NL}chat_duc = SubResource("m_vit_duc"){NL}chat_cai = SubResource("m_vit_cai"){NL}vat_vong = SubResource("m_vong"){NL}vung = {V4(VIT)}')
_c = [q for q in LASEN if q[2] > .9]; CC = [(_c[i * len(_c) // 9][0], _c[i * len(_c) // 9][1], i * 1.3) for i in range(9)]; N_.append(f'[node name="ChuonChuon" type="Node3D" parent="."]{NL}script = ExtResource("s_chuon"){NL}luoi = ExtResource("mb_chuon"){NL}chat = SubResource("m_chuon"){NL}cho = {V3(CC)}')
for ten in ('ToeNuoc', 'ToeLoi'): N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_toe"){NL}vat_vong = SubResource("m_vong"){NL}vat_giot = SubResource("m_giot")')
N_.append(f'[node name="LoiNuoc" type="Node" parent="."]{NL}script = ExtResource("s_loi")')
def den(ten, x, y, z, e, r, mau='1, 0.78, 0.45'): N_.append(f'[node name="{ten}" type="OmniLight3D" parent="."]{NL}position = Vector3({x:.2f}, {y:.2f}, {z:.2f}){NL}light_color = Color({mau}, 1){NL}light_energy = {e}{NL}omni_range = {r}')
den('DenDinh', 0, 3.2, .8, 1.3, 6.0)
for i, (x, z) in enumerate(DEN_C): den(f'DenCo{i}', x + (-.78 if x < 0 else .78), 3.0, z + .3, .5, 3.6)
N_.append(f'[node name="LoiDan" type="Node" parent="."]{NL}script = ExtResource("s_dan"){NL}chu = "Liên Hoa Trạch. Nước đầm còn trong, sen còn nở, mà cá dưới sâu đã có con sáng mắt tím."')
TH = [(x, z, k) for k, ds in QUAI.items() for x, z in ds]; sua('script = ExtResource("cd")\n', 'script = ExtResource("cd")\ntha_rieng = PackedVector3Array(' + ', '.join(f'{x:g}, 0, {z:g}' for x, z, _ in TH) + ')\ntha_loai = PackedStringArray(' + ', '.join(f'"{t}"' for *_, t in TH) + ')\nhoi_sinh = 14.0\n')
# ---- cổng ----
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, x_, kh in (('Dong', 45., f'toi = "res://canh/thuy/cho_noi/cho_noi.tscn"{NL}cong_den = "Tay"{NL}vao = Vector3(-4.4, 0, 0){NL}huong_vao = "trai"'), ('Tay', -45., f'toi = "res://canh/thuy/lien_hoa_tran/lien_hoa_tran.tscn"{NL}cong_den = "Dong"{NL}vao = Vector3(4.4, 0, 0){NL}huong_vao = "phai"')):
    SR_.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3(1.4, 40, 5.4)'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_:g}, 0, -0.6){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{kh}'); N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 0.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR_) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
BM = [(x, 1.4, z + .6) for x, z, r in BUI[::3]]
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.45, 0.68, 0.80, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.74, 0.88, 0.94, 1)'), ('light_color = Color(1, 0.92, 0.78, 1)', 'light_color = Color(1, 0.94, 0.82, 1)'),
               ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 66.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 80.0'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.03'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\ncay_roi = PackedStringArray("lieu")\ncho_buom = ' + V3(BM) + '\n\n[node name="ChienDau"')): sua(a_, b_)
for k in ('co_bui', 'da_be', 'hoa_trang', 'bui_nho', 'lau_thap') + tuple(sen_): c = c.replace(f'mesh = ExtResource("m_{k}")' + NL, f'mesh = ExtResource("m_{k}")' + NL + 'cast_shadow = 0' + NL)
open(TEP, 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat; atlas', at.cur, at.im.size, 'tam giac', sum(len(MH[p[0]].v) // 3 for p in P))
from collections import Counter
print(sorted(((v * len(MH[k].v) // 3000, k, v) for k, v in Counter(p[0] for p in P).items()), reverse=True)[:12])
