# Phần cuối của tools/thuy_ngap_man.py: đặt vật, viền chặn, nước, cá, thòi lòi, quái, cổng.
P = []; RANH, RANH_N = [], []                                                                 # RANH_N: mép nước sâu, tay vịn cầu: chặn chân chứ không chặn tia nước, mũi tên
def add(k, x, z, y=None, q=0.): P.append((k, x, cao_d(x, z) if y is None else y, z, q))
def doan(R, a, b, day=.6, them=.3): a, b = np.array(a, float), np.array(b, float); c_ = (a + b) / 2; d_ = b - a; R.append((float(np.hypot(*d_)) + them, day, float(c_[0]), float(c_[1]), -math.degrees(math.atan2(d_[1], d_[0]))))
for k in [f'cau_{i}' for i in range(len(CAU))] + ['cau_da', 'nha_san', 'mai_nha_san', 'san_nha', 'leu', 'bat_leu', 'hom']: add(k, 0, 0, 0)
for k, x, z, _ in CAY: y = 0. if tr1(SDM, x, z) > .6 else -.42; add(k, x, z, y); add('tan_' + k, x, z, y)
for x, z in DEN_C: add('den_co' if x < 0 else 'den_co_t', x, z, 0)
g = np.random.default_rng(77); dl_ = lambda x, z: min(float(gan_d(np.array([x]), np.array([z]), ds)[0]) - w / 2 for ds, w in MON); cam = [(x, z, r + .2) for _, x, z, r in CAY if tr1(SDM, x, z) > 0] + [(x, z, r) for x, z, r in VUNG] + [(x + .9, z + .8, 1.4) for x, z in THUNG] + [(*q, .8) for q in DEN_C] + [(24.5, -29, 2.6), (28, -29, 2.6), (31.5, -29, 2.6)]
trong_ = lambda x, z, r=.3: all(math.hypot(x - a, z - b) > R_ + r for a, b, R_ in cam) and tr1(SDQ, x, z) < -.4; DA_ = []
for x, z in ((-11.0, 3.2), (10.6, 8.2), (-6.2, -16.4), (8.4, -19.6), (-20, 13), (29.4, 17.4), (-26, -4), (-39.6, -3), (28.6, 2), (40.6, 5), (4.4, 25), (-7, 25.4), (19.4, -30), (-8.4, -27.4), (16.4, 27.4), (12.2, 1.6)):
    if trong_(x, z) and tr1(SDM, x, z) > .5: DA_.append((x, z)); add('da_vua' if g.random() < .4 else 'da_be', x, z, 0)
cum = [(g.uniform(-50, 50), g.uniform(-34, 31)) for _ in range(420)]; n_ = 0                      # cỏ mặn mọc từng cụm, thưa ở lối đi
for cx, cz in cum:
    if tr1(SDM, cx, cz) < .5 or dl_(cx, cz) < .5 or n_ > 330: continue
    for _ in range(int(g.integers(2, 6))):
        x, z = cx + g.normal(0, .8), cz + g.normal(0, .6)
        if tr1(SDM, x, z) > .25 and trong_(x, z, .1) and dl_(x, z) > .2: n_ += 1; add(f'co_{int(g.choice(3, p=(.4, .38, .22)))}', x, z, 0, g.uniform(-20, 20))
n2_ = 0
for _ in range(6000):                                                                          # rễ thở, đước con ven mép nước
    if n2_ > 105: break
    x, z = g.uniform(-52, 52), g.uniform(-34, 34); s = tr1(SDM, x, z)
    if not -1.5 < s < 1.5 or not trong_(x, z, .2) or dl_(x, z) < .8: continue
    n2_ += 1; add(('re_tho_0', 're_tho_1', 'duoc_con', 'duoc_con2')[int(g.choice(4, p=(.36, .28, .2, .16)))], x, z, cao_d(x, z), g.uniform(0, 360) if s > 9 else 0)
dung = {p[0] for p in P} | {'thuyen_a', 'thuyen_b'}
for k in list(MH): MH[k].save(OUT + f'{k}.obj') if k in dung else MH.pop(k)
at.im.save(OUT + 'bang_mau.png'); mesh = {k: RES + f'{k}.obj' for k in MH}
HV = dict(den_co=[(.6, .6, 0, 0)], den_co_t=[(.6, .6, 0, 0)], da_vua=[(1.2, .7, 0, 0)])
SP = (0., -34.); tan_ = [k for k in MH if k.startswith('tan_')]; cay_ = [k for k in MH if k.startswith(('co_', 'duoc_con'))]; mai_ = ['bat_leu', 'mai_nha_san']; nha_ = ['nha_san']
MAT = {'mat_nm': (RES + 'bang_mau.png', [k for k in MH if k not in tan_ + cay_ + mai_ + nha_]), 'mat_tan': (RES + 'bang_mau.png', tan_), 'mat_cay': (RES + 'bang_mau.png', cay_), 'mat_cg': (RES + 'bang_mau.png', nha_), 'mat_mai': (RES + 'bang_mau.png', mai_)}
TEP = OUT + 'rung_ngap_man.tscn'; n = viet_canh(G, 'RungNgapMan', RES + 'nen.png', W0, D0, spawn=SP, gioi_min=(-45.4, -40.6), gioi_max=(45.4, 38.4), quai=True, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=MAT, hop_va_cham=HV, den=(), out=TEP)
# ======================== viền chặn: đường bao chỗ đi được (DI = 0), tay vịn cầu, gốc đước, nhà, lều, hòm, thuyền ========================
def bao_quanh(A, b=2):                                                                         # dò đường mức 0 trên lưới, nối thành chuỗi điểm
    B = A[::b, ::b]; h, w = B.shape; X = bx[0, ::b]; Z = bz[::b, 0]; D_ = B > 0; ke = {}
    def cat_(p, q): a, c_ = B[p], B[q]; t = a / (a - c_); return (float(X[p[1]] + (X[q[1]] - X[p[1]]) * t), float(Z[p[0]] + (Z[q[0]] - Z[p[0]]) * t))
    kh = (D_[:-1, :-1].astype(int) + D_[1:, :-1] + D_[:-1, 1:] + D_[1:, 1:]) % 4 != 0
    for i, j in zip(*np.nonzero(kh)):
        g4 = [(i, j), (i, j + 1), (i + 1, j + 1), (i + 1, j)]; c4 = [tuple(sorted((p, q))) for p, q in zip(g4, g4[1:] + g4[:1]) if D_[p] != D_[q]]
        for e, f in ((c4[0], c4[1]),) if len(c4) == 2 else ((c4[0], c4[1]), (c4[2], c4[3])): ke.setdefault(e, []).append(f); ke.setdefault(f, []).append(e)
    xong, ra = set(), []
    for e in sorted(ke, key=lambda e: len(ke[e])):
        if e in xong: continue
        c_ = [e]; xong.add(e)
        while True:
            t = [f for f in ke[c_[-1]] if f not in xong]
            if not t: break
            c_.append(t[0]); xong.add(t[0])
        if len(c_) > 6: ra.append(np.array([cat_(*q) for q in c_] + ([cat_(*c_[0])] if c_[0] in ke[c_[-1]] else [])))
    return ra
def gon(q, sai=.14):                                                                           # bớt điểm, lệch không quá `sai` (Douglas-Peucker)
    if len(q) < 3: return [0, len(q) - 1]
    d = q[-1] - q[0]; L = np.hypot(*d); e = np.abs(np.cross(np.append(d, 0), np.c_[q - q[0], np.zeros(len(q))])[:, 2]) / L if L > 1e-6 else np.hypot(*(q - q[0]).T); k = int(e.argmax())
    return [0, len(q) - 1] if e[k] < sai else gon(q[:k + 1], sai)[:-1] + [k + v for v in gon(q[k:], sai)]
for q in bao_quanh(DI):
    I = gon(q[:len(q) // 2 + 1]); I = I[:-1] + [len(q) // 2 + v for v in gon(q[len(q) // 2:])]
    for i, j in zip(I, I[1:]):
        a, b = q[i], q[j]; c_ = (a + b) / 2; L = np.hypot(*(b - a))
        if L < .02 or abs(c_[0]) > 48 or not -43 < c_[1] < 41: continue
        nn = np.array((b[1] - a[1], a[0] - b[0])) / L; nn = nn if tr1(DI, *(c_ + nn * .25)) < tr1(DI, *(c_ - nn * .25)) else -nn; doan(RANH_N, a + nn * .3, b + nn * .3)
def tay_vin(p, r, c_, het=False):
    p, r = np.array(p, float), np.array(r, float); n0 = (p + r) / 2 - c_; n0 /= np.hypot(*n0); L = np.hypot(*(r - p)); t = np.arange(0, L + .01, .25); ok = np.array([het or tr1(SDM, *(p + (r - p) * s / L + n0 * .1)) < .15 for s in t], int); f = np.flatnonzero(np.diff(np.concatenate(([0], ok, [0])))); [doan(RANH_N, p + (r - p) * t[i] / L + n0 * .22, p + (r - p) * t[j - 1] / L + n0 * .22, .4, .1) for i, j in zip(f[::2], f[1::2]) if j - i > 1]
for a, b, w in CAU: q = goc_cau(a, b, w); c_ = (np.array(a) + b) / 2; tay_vin(q[0], q[1], c_); tay_vin(q[3], q[2], c_)
for e in (-1, 1): RANH.append((.6, DA_Z[1] - DA_Z[0], e * (DA_W / 2 - .15), sum(DA_Z) / 2, 0.))
for k, x, z, r in CAY:
    if tr1(DI, x, z) > -r - .3 and abs(x) < 48: [RANH.append((r * 1.62, r * 1.62, x, z, q)) for q in (0., 45.)]
hop_ = lambda x0, z0, x1, z1: RANH.append((x1 - x0, z1 - z0, (x0 + x1) / 2, (z0 + z1) / 2, 0.)); hop_(-37.1, -31, -28.9, -23.9); hop_(LEU[0], LEU[1], LEU[2], LEU[3]); [hop_(x + .1, z + .05, x + 1.7, z + 1.55) for x, z in THUNG]; [RANH.append((2.0, 6.0, x, z, float(q))) for x, z, q in THUYEN]
print('ranh', len(RANH), 'mep nuoc', len(RANH_N))
# ======================== cảnh ========================
c = open(TEP, encoding='utf8').read(); ER, SR_, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
for s_, i_ in (('cong_canh', 's_cong'), ('do_hoa_nhe', 's_nhe'), ('loi_dan', 's_dan'), ('mat_bien', 's_bien'), ('ca_bien', 's_ca'), ('toe_nuoc', 's_toe'), ('mat_cao_anh', 's_cao'), ('loi_nuoc', 's_loi'), ('chuon_chuon', 's_chuon'), ('thuyen_nhap', 's_thuyen')): ext('Script', f'res://canh/{s_}.gd', i_)
SV = 'res://canh/thuy/sinh_vat/'; ext('Shader', 'res://canh/khong_khi/nen.gdshader', 'sh_bai'); ext('Shader', 'res://canh/khong_khi/bien.gdshader', 'sh_bien')
for t_, i_ in ((RES + 'ban_do_nuoc.png', 't_nuoc'), (RES + 'nen_phu.png', 't_nen'), (RES + 'day_ho.png', 't_day'), (RES + 'phan_chieu.png', 't_phan'), (RES + 'cao_thap.png', 't_cao'), ('res://canh/khong_khi/nhieu_bien.png', 't_nhieu')): ext('Texture2D', t_, i_)
ext('ArrayMesh', RES + 'mat_bun.obj', 'mb_bai'); [ext('ArrayMesh', RES + f'thuyen_{k}.obj', f'mb_thuyen_{k}') for k in 'ab']
for k_ in ('ca_bien', 'vong_nuoc'): ext('Shader', f'res://canh/khong_khi/{k_}.gdshader', f'sh_{k_}')
if not os.path.exists(OUT + 'phan_chieu.png'): Image.new('RGBA', (64, 32)).save(OUT + 'phan_chieu.png')
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
sua('res://canh/khong_khi/nen.gdshader', 'res://canh/khong_khi/nen_ke.gdshader'); sua('[node name="MatDat" type="MeshInstance3D" parent="."]', '[node name="MatDat" type="MeshInstance3D" parent="."]\nvisible = false')
for k, bk in (('mat_tan', 4.4), ('mat_mai', 3.8), ('mat_cay', 1.0)): i_ = c.index(f'id="{k}"'); j_ = c.index('ban_kinh = 1.9', i_); c = c[:j_] + f'ban_kinh = {bk}' + c[j_ + 14:]
V4 = lambda ds: 'Array[Vector4]([' + ', '.join('Vector4(' + ', '.join(f'{v:g}' for v in d) + ')' for d in ds) + '])'; V3 = lambda ds: 'PackedVector3Array(' + ', '.join(f'{v:g}' for d in ds for v in d) + ')'
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_bien"]{NL}shader = ExtResource("sh_bien"){NL}shader_parameter/ban_do = ExtResource("t_nuoc"){NL}shader_parameter/nhieu = ExtResource("t_nhieu"){NL}shader_parameter/day_bien = ExtResource("t_day"){NL}shader_parameter/phan_chieu = ExtResource("t_phan"){NL}shader_parameter/goc = Vector2({BX0:g}, {BZ0:g}){NL}shader_parameter/co = Vector2({BW:g}, {BD:g})'
           f'{NL}shader_parameter/sau = Color(0.03, 0.30, 0.30, 1){NL}shader_parameter/vua = Color(0.07, 0.44, 0.40, 1){NL}shader_parameter/nong = Color(0.34, 0.68, 0.56, 1)')
SR_.append(f'[sub_resource type="PlaneMesh" id="q_bien"]{NL}material = SubResource("m_bien"){NL}size = Vector2(200, 140){NL}subdivide_width = 99{NL}subdivide_depth = 69')
N_.append(f'[node name="Bien" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, {NUOC}, 0){NL}cast_shadow = 0{NL}extra_cull_margin = 1.0{NL}mesh = SubResource("q_bien"){NL}script = ExtResource("s_bien"){NL}he_song = 0.24')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_bai"]{NL}shader = ExtResource("sh_bai"){NL}shader_parameter/anh = ExtResource("t_nen")'); N_.append(f'[node name="MatBun" type="MeshInstance3D" parent="."]{NL}cast_shadow = 0{NL}material_override = SubResource("m_bai"){NL}mesh = ExtResource("mb_bai")')
N_.append(f'[node name="CaoThap" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}anh = ExtResource("t_cao"){NL}goc = Vector2({BX0:g}, {BZ0:g}){NL}rong = Vector2({BW:g}, {BD:g})')
for ten, R, nhom in (('Ranh', RANH, ''), ('RanhNuoc', RANH_N, ' groups=["ranh_nuoc"]')):
    N_.append(f'[node name="{ten}" type="StaticBody3D" parent="."{nhom}]')
    for i, (w, d, x_, z_, q) in enumerate(R): SR_.append(f'[sub_resource type="BoxShape3D" id="{ten}_{i}"]{NL}size = Vector3({w:.2f}, 40, {d:.2f})'); N_.append(f'[node name="{ten}{i}" type="CollisionShape3D" parent="{ten}"]{NL}position = Vector3({x_:.2f}, 6, {z_:.2f}){NL}' + (f'rotation_degrees = Vector3(0, {q:.1f}, 0){NL}' if q else '') + f'shape = SubResource("{ten}_{i}")')
for (x, z, q), k, L, B in zip(THUYEN, 'ab', (6.6, 6.2), (2.0, 1.9)): N_.append(f'[node name="Thuyen{k.upper()}" type="Node3D" parent="."]{NL}position = Vector3({x}, {NUOC}, {z}){NL}rotation_degrees = Vector3(0, {q}, 0){NL}script = ExtResource("s_thuyen"){NL}dai = {L}{NL}rong = {B}{NL}pha = {q * .3:.1f}'); N_.append(f'[node name="Hinh" type="MeshInstance3D" parent="Thuyen{k.upper()}"]{NL}material_override = SubResource("mat_nm"){NL}mesh = ExtResource("mb_thuyen_{k}")')
# ---- cá, chuồn chuồn, nước toé ----
SAT = np.maximum(SDM, DI); CA = [('CaChep', 'ca_chep', 'dan', 5, .85, .44, 1.2, 12.0, .10, 3.8, [(-31, -17.4, 2.0, .8), (-36, 24, 5, 2.4), (30, 32.4, 5, 1.6), (21.4, -36.4, 5, 1.0)]), ('CaDoi', 'ca_doi', 'dan', 5, 1.1, .40, 1.1, 9.0, .10, 3.6, [(-20.2, 1.4, .5, 2.0), (-14, 34, 4.6, 2.0), (42, 21, 1.6, 4)])]
for ten, k, kieu, so, toc, sau, co__, nhay, uon_, song_, vg_ in CA:
    for x, z, rx, rz in vg_:
        for a in np.linspace(0, 6.28, 40):
            p_ = (x + (rx + .3) * math.cos(a), z + (rz + .3) * math.sin(a))
            if tr1(SAT, *p_) > -.2: print('CA CHUI DAT', ten, x, z, [round(v, 1) for v in p_]); break
    ext('Texture2D', SV + k + '.png', f't_{k}'); ext('ArrayMesh', SV + k + '.obj', f'mb_{k}'); SR_.append(f'[sub_resource type="ShaderMaterial" id="m_{k}"]{NL}shader = ExtResource("sh_ca_bien"){NL}shader_parameter/anh = ExtResource("t_{k}"){NL}shader_parameter/kieu = 0{NL}shader_parameter/uon = {uon_}{NL}shader_parameter/song = {song_}{NL}shader_parameter/mau_nuoc = Color(0.08, 0.36, 0.34, 1)')
    N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_ca"){NL}luoi = ExtResource("mb_{k}"){NL}chat = SubResource("m_{k}"){NL}kieu = "{kieu}"{NL}vung = {V4(vg_)}{NL}so_con = {so}{NL}toc = {toc}{NL}sau = {float(sau)}{NL}co = {co__}{NL}nhay = {float(nhay)}')
k = 'chuon'; ext('Texture2D', SV + k + '.png', f't_{k}'); ext('ArrayMesh', SV + k + '.obj', f'mb_{k}'); SR_.append(f'[sub_resource type="StandardMaterial3D" id="m_{k}"]{NL}transparency = 2{NL}alpha_scissor_threshold = 0.4{NL}cull_mode = 2{NL}albedo_texture = ExtResource("t_{k}"){NL}texture_filter = 0{NL}roughness = 1.0{NL}specular_mode = 2')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_vong"]{NL}shader = ExtResource("sh_vong_nuoc")'); SR_.append(f'[sub_resource type="StandardMaterial3D" id="m_giot"]{NL}shading_mode = 0{NL}albedo_color = Color(0.86, 0.98, 0.94, 1){NL}billboard_mode = 3{NL}billboard_keep_scale = true')
CC = [(AO[0], AO[1], 0.), (-20, 8, 1.7), (-24, 3, 3.1), (26, 7.4, 4.0), (-32, 13, 5.2), (20.6, 5, 6.4)]; N_.append(f'[node name="ChuonChuon" type="Node3D" parent="."]{NL}script = ExtResource("s_chuon"){NL}luoi = ExtResource("mb_chuon"){NL}chat = SubResource("m_chuon"){NL}cho = {V3(CC)}')
for ten in ('ToeNuoc', 'ToeLoi'): N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_toe"){NL}vat_vong = SubResource("m_vong"){NL}vat_giot = SubResource("m_giot")')
N_.append(f'[node name="LoiNuoc" type="Node" parent="."]{NL}script = ExtResource("s_loi")')
def den(ten, x, y, z, e, r, mau='1, 0.78, 0.45'): N_.append(f'[node name="{ten}" type="OmniLight3D" parent="."]{NL}position = Vector3({x:.2f}, {y:.2f}, {z:.2f}){NL}light_color = Color({mau}, 1){NL}light_energy = {e}{NL}omni_range = {r}')
for i, (x, z) in enumerate(DEN_C): den(f'DenCo{i}', x + (-.82 if x < 0 else .82), 3.0, z + .3, .6, 3.8)
den('DenLeu', 28, 2.4, -27.4, 1.1, 5.); den('DenNha', -33, 3.0, -24.4, 1.0, 5.)
N_.append(f'[node name="LoiDan" type="Node" parent="."]{NL}script = ExtResource("s_dan"){NL}chu = "Rừng Ngập Mặn. Rạch nào cũng giống rạch nào, triều lên là mất lối; bọn buôn lậu trốn trong này."')
TH = [(x, z, k) for k, ds in QUAI.items() for x, z in ds]; sua('script = ExtResource("cd")\n', 'script = ExtResource("cd")\ntha_rieng = PackedVector3Array(' + ', '.join(f'{x:g}, 0, {z:g}' for x, z, _ in TH) + ')\ntha_loai = PackedStringArray(' + ', '.join(f'"{t}"' for *_, t in TH) + ')\nhoi_sinh = 14.0\n')
# ---- cổng ----
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, z_, w, kh in (('Bac', -39., 17.6, f'toi = "res://canh/thuy/bai_san_ho/bai_san_ho.tscn"{NL}cong_den = "Nam"{NL}vao = Vector3(0, 0, 4.4){NL}huong_vao = "xuong"'), ('Nam', 37., 6.6, f'khoa = "Đường sang Cầu Cổng Đông chưa mở."{NL}vao = Vector3(0, 0, -4.4){NL}huong_vao = "len"')):
    SR_.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 40, 1.4)'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3(0, 0, {z_:g}){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{kh}'); N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 0.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR_) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.42, 0.62, 0.62, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.68, 0.84, 0.82, 1)'), ('light_color = Color(1, 0.92, 0.78, 1)', 'light_color = Color(1, 0.94, 0.80, 1)'),
               ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 66.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 80.0'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.03'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\ncay_roi = PackedStringArray("tan_duoc_to")\nco_buom = false\n\n[node name="ChienDau"')): sua(a_, b_)
for k in ('co_0', 'co_1', 'co_2', 'da_be', 're_tho_0', 're_tho_1', 'duoc_con', 'duoc_con2'): c = c.replace(f'mesh = ExtResource("m_{k}")' + NL, f'mesh = ExtResource("m_{k}")' + NL + 'cast_shadow = 0' + NL)
open(TEP, 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat; atlas', at.cur, at.im.size, 'tam giac', sum(len(MH[p[0]].v) // 3 for p in P))
from collections import Counter
print(sorted(((v * len(MH[k].v) // 3000, k, v) for k, v in Counter(p[0] for p in P).items()), reverse=True)[:12]); moc('het')
