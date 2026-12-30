# Phần cuối của tools/tho_rung_thong_nui.py: đặt vật, cỏ, viền chặn, người, sương, tia nắng, cổng.
P = []; RANH = []
def add(k, x, z, y=None, q=0.): P.append((k, x, cao_v(x, z) if y is None else y, z, q))
def doan(R, a, b, day=.5, them=.2): a, b = np.array(a, float), np.array(b, float); c_ = (a + b) / 2; d_ = b - a; R.append((float(np.hypot(*d_)) + them, day, float(c_[0]), float(c_[1]), -math.degrees(math.atan2(d_[1], d_[0]))))
for k in ('vach_nam', 'vach_dong', 'vach_nui', 'vach_xa', 'vach_ho', 'da_duong', 'da_vach', 'da_nau', 'nui_xa', 'bac_dong', 'bac_khe', 'rao_ho'): add(k, 0, 0, 0)
for k in ('cua_da', 're_cua', 'day_leo'): add(k, CUA_X, CUA_Z, YB + YT)
khoi_da('da_nui', [(0, 0, 2.2, 2.6), (2.4, .7, 1.5, 1.7), (-2.2, .8, 1.3, 1.4), (.9, 1.9, .9, .8), (-1.2, 1.8, .7, .5)], 11); khoi_da('da_nui_n', [(0, 0, 1.7, 1.9), (-1.9, .5, 1.2, 1.2), (1.5, .9, .9, .8)], 13)
CAY = [(k, x, z) for x, z, k in THONG_] + [('tung', -27.4, -20.4), ('tung_n', -29.8, -19.6), ('tung', -45.4, 5.6), ('tung_n', -46.6, 7.6), ('tung', 15.4, -21.8), ('tung_n', 17.8, -22.0), ('tung', 41.4, -21.6), ('tung_n', 43.8, -21.0), ('tung', 45, 13), ('tung_n', 46.6, 16), ('tung', 43.6, 2.4), ('tung_n', 41.4, 3.8), ('tung', -9.4, -23.4),
       ('hong', 14.4, -17.8), ('hong_n', 20.4, 24.6), ('tao', -11.4, -9.0), ('tao_n', -17.4, 24.4), ('hong', 45.4, -8.2), ('tao', -46, 17), ('thong_2_n', 46.4, -4.6),
       ('thong_1', -57, -12), ('thong_4', -58, 8), ('thong_1_n', -56, 26), ('thong_3', -56, 44), ('thong_2', -48, 48), ('thong_1', 58, -12), ('thong_3_n', 57, 4), ('thong_1_n', 57, 20), ('thong_2', 58, 38), ('thong_3', 48, 49), ('thong_1', 28, 50), ('thong_2_n', 15, 51), ('thong_1_n', -16, 51), ('thong_3', -31, 50),
       ('thong_2', -34, -25.6), ('thong_3_n', -44, -25), ('thong_2_n', 21, -28.0), ('thong_1', 33, -28), ('thong_2', -10.4, -29.0), ('thong_1', -52, -34), ('thong_3', -36, -36), ('thong_2', -28.4, -38), ('thong_3_n', -11.4, -37), ('thong_1', 14, -37), ('thong_2_n', 26, -36), ('thong_3', 42, -38), ('thong_1_n', 54, -36), ('tung', -40.6, -32), ('tung', -14, -33.6), ('tung_n', 18.6, -33), ('tung', 47, -30.6)] + [(('thong_1', 'thong_2', 'thong_3', 'thong_2_n')[i % 4], -60 + i * 9.4, -47.4 - (i * 37 % 5)) for i in range(14) if abs(-60 + i * 9.4 + 19) > 4.4]
DA = [('da_nui_n', -16.8, 7.0), ('da_nho', -14.6, 10.2), ('da_nui', 12.2, 34.2), ('da_nui_n', -15.6, 37.6), ('da_nui', -45.6, 23.4), ('da_to_n', 13.6, -8.8), ('da_nui', 45.4, 34.6), ('da_nui_n', 30, 40.2), ('da_to_n', -23.6, -20.0), ('da_nho', 24.6, -20.6), ('da_nho', -39.6, 4.8 - 7), ('da_to_n', 17.6, 9.2), ('da_nho', 21.6, 8.6), ('da_nho', -8.4, 22.4), ('da_nho', 8.2, 21), ('da_to_n', 46, 9.8), ('da_nho', 34.4, 38.8), ('da_nui', -56, 34), ('da_nui', 56, 28), ('da_to_n', -27.6, 24.6 - 1), ('da_nho', -47, -8.6), ('da_nui_n', 40, 11 - 7.6)]
BUI = [('bui_cam', -9.0, -5.4), ('bui_cam_n', -21.8, 1.2), ('bui_cam', -14.4, 5.6), ('bui_cam_n', 11.4, -20.4), ('bui_cam', 24.4, -17.6 - 2.6), ('bui_cam_n', 32.4, -21.2), ('bui_cam', 18.6, 20.8), ('bui_cam_n', 9.4, 16.6), ('bui_cam', 25.8, 36.4), ('bui_cam', -23, 39.6), ('bui_cam_n', -10.4, 27), ('bui_cam', -43.8, -7.6), ('bui_cam_n', -36.4, -16.8), ('bui_cam', -35.4, 25.8), ('bui_cam', 38, 20.8), ('bui_cam_n', 46.4, 21.4), ('bui_cam', 31, 4.6), ('bui_cam', 40.4, -1.2 + 2), ('bui_cam_n', 28.6, -2.6 - 1.8), ('bui_cam', -31, 40.4), ('bui_cam_n', 9.4, 40), ('bui_cam', -5.8, -22.8), ('bui_cam', 38.4, -20.8)]
VAT = [('go_muc', -26.4, 26.8), ('go_muc_n', 37.6, 33.6), ('qua_thong', -14.4, 20.6), ('qua_thong', 9.4, -3.4), ('qua_thong', -6.2, 33), ('qua_thong', 14.6, 14.4), ('qua_thong', -35, -12.4), ('qua_thong', 36.8, 27.6), ('qua_thong', -8.6, -17.4), ('qua_thong', 6.6, 28.6)]
HOV = [('xe_keo', -33.6, 15.8), ('gio_dat', -27.6, 17.6), ('gio_dat', -38.8, 11.4), ('xeng', -22.6, 11.2)]
for k, x, z in CAY + DA + BUI + VAT + HOV: add(k, x, z, round(cao_v(x, z) - .5, 3) if k.startswith('tung') else None)      # bách: tán chạm cỏ
# ---- người ----
RG = lambda v, n_, h='xuong', them='': f'rieng = {v}\nhuong_dung = "{h}"\nnhip = {n_}' + them
NGUOI = [('ThoDaoDat', 'ong_ban_chum', (-29.6, 14.0), RG(.45, 5.0, 'phai')), ('OngLaoNgheDat', 'lao_xep_gach', (6.0, -28.4), RG(.3, 5.6)), ('NguoiQuetBac', 'quet_san', (17.6, 3.4), RG(.55, 4.6, 'trai')), ('LinhRungThong', 'linh_thach_son', (4.2, 37.4), RG(.35, 4.0, 'trai')), ('NguoiHaiNam', 'hai_thuoc', (-14.2, -13.4), RG(.6, 4.8))]
# ======================== cỏ khóm theo gió, lau trắng ========================
GOC_ = dict(thong_1=1.6, thong_2=1.4, thong_3=1.4, thong_4=2.4, thong_1_n=1.4, thong_2_n=1.2, thong_3_n=1.2, tung=.8, tung_n=.7, hong=.8, hong_n=.7, tao=.7, tao_n=.6, da_nui=3.8, da_nui_n=2.9, da_to_n=2.1, da_nho=1.0, bui_cam=.9, bui_cam_n=.7, go_muc=3.4, go_muc_n=2.6, qua_thong=.5, xe_keo=2.4, gio_dat=1., xeng=1.)
TR_ = [(x, z, GOC_[k]) for k, x, z in CAY + DA + BUI + VAT + HOV] + [(CUA_X, -28, 8)] + [(q[0], q[1], 1.6) for _, _, q, _ in NGUOI]; SDBm = np.min([np.abs(s) for s in SDB] + [np.abs(SDHO)], 0); RAOS = [p for r in RAO_ for p in r]
def dat_duoc(x, z, r=.3): return tr1(SDX, x, z) < -r - .25 and tr1(SDHV, x, z) < -r and tr1(SDHO, x, z) < -r - .5 and tr1(SDBm, x, z) > r + .35 and all(math.hypot(x - a, z - b) > q + r * .6 for a, b, q in TR_) and (tr1(DI, x, z) > -.5 or z < -26 or abs(x) > 46 or z > 41 or tr1(HT, x, z) > 5)
LAU_ = []; g = np.random.default_rng(5)
for x, z in ((-24, -9.6), (-29, -12.4), (-42, -10.4), (-46, -14), (-13, -2.4), (-25.4, 1.0), (-14.6, 1.6), (-12.8, 24.6), (-13.6, 31.8), (-12.2, 34.6), (-20, 31), (-39, 33.6), (-45, 36), (-33, 29.4), (-21.6, 36.4), (-8.4, 38.6), (9.2, 24), (16.4, 31), (9.6, 34.6), (12.8, 38.6), (17.6, 38.2), (24.4, 11.6), (30.4, 11.0), (37, 13.4), (43.6, 11), (21.6, 17), (27.6, 20.4), (36, 18.4), (44.6, 20), (25.6, 29.6), (34.6, 30), (45, 38.6), (41, 31.6), (18.6, -9.2), (24.6, -14), (28.4, -10.2), (16.6, -13.4), (23.6, -8.0), (12.4, -11.6), (20.4, -19.8), (36, 4.4), (45.4, 4.8), (32, .8 + 2.4), (43.4, -5.6), (39.6, -17.8), (46, -13), (-19.4, -21.2), (-33.6, -19.4), (-43.6, -18.4), (12.6, -23.4), (-6.4, -24.4),
             (-40, -24.4), (-30.4, -25.4), (-14, -27), (16, -27), (26.4, -26.4), (37, -28.4), (45, -29), (-47, -23.4), (-54, -23), (55, -27), (-47, -31), (-32.6, -32), (-10, -34), (16.6, -34), (28.6, -33), (-54, 2), (-53, 18), (-54, 36), (54, 12), (53, -4), (54, 32), (-24, 47), (-10, 46.6), (12, 47), (24, 46), (38, 47)):
    for dx, dz, k in ((0, 0, 'co_lau'), (1.35, .6, 'co_lau_n'), (-1.2, .5, 'co_lau_n')):
        xx, zz = x + dx + g.uniform(-.25, .25), z + dz + g.uniform(-.2, .2)
        if dat_duoc(xx, zz, .3): LAU_.append((xx, zz)); add(k, xx, zz)
def rai(seed, hop, n, co=(.7, 1.25), rong=(1.0, 3.0)):
    g = np.random.default_rng(seed); o = []; x0, x1, z0, z1 = hop; cum = [(g.uniform(x0, x1), g.uniform(z0, z1), g.uniform(*rong)) for _ in range(max(3, n // 8))]; dem = 0
    while len(o) < n and dem < n * 30:
        dem += 1; a, b, r = cum[int(g.integers(len(cum)))]; x, z = a + g.normal(0, r * 1.5), b + g.normal(0, r * .7)
        if x0 < x < x1 and z0 < z < z1 and dat_duoc(x, z, .05): o.append((x, tr1(HT, x, z), z, g.uniform(*co)))
    return o
KH = {'co_nam': rai(1, (-62, 62, 22, 56), 170), 'co_tay': rai(2, (-62, -6, -22, 22), 150), 'co_dong': rai(3, (8, 62, -24, 22), 160), 'co_vach': rai(4, (-62, 62, -42, -22), 170, (.8, 1.4))}
g = np.random.default_rng(41)                                                                # cỏ mọc sát mép vách, quanh chân cửa đá
for k, V, NV, Y0, Y1 in MEPV:
    if k > 4: continue
    for i in range(1, len(V) - 1):
        x_, z_ = V[i] - NV[i] * g.uniform(.45, .9)
        if g.random() < .34 and tr1(SDX, x_, z_) < -.5: KH['co_nam' if z_ > 22 else 'co_vach' if z_ < -22 else 'co_dong'].append((x_, tr1(HT, x_, z_), z_, g.uniform(.5, .9)))
for i, (k, ds) in enumerate(KH.items()): dam_co(k, ds, 50 + i); add(k, 0, 0, 0)
print('khom co', {k: len(v) for k, v in KH.items()}, 'lau', len(LAU_)); moc('co')
print('dat sai cho', [(k, x, z, round(tr1(SDX, x, z), 1), round(tr1(SDBm, x, z), 1)) for k, x, z in CAY + DA + BUI + VAT if k != 'qua_thong' and (tr1(SDX, x, z) > -GOC_[k] * .5 or tr1(SDBm, x, z) < min(1.1, GOC_[k] * .6))])
dung = {p[0] for p in P}
for k in list(MH): MH[k].save(OUT + f'{k}.obj') if k in dung else MH.pop(k)
at.im.save(OUT + 'bang_mau.png', compress_level=1); print('atlas cao', at.cur[1] + at.cur[2]); mesh = {k: RES + f'{k}.obj' for k in MH}; moc('luu')
HV_ = dict(thong_1=[(2.3, 1.5, 0, 0)], thong_2=[(1.9, 1.3, 0, 0)], thong_3=[(1.9, 1.3, 0, 0)], thong_4=[(4.4, 2.2, 0, 0)], thong_1_n=[(2.0, 1.3, 0, 0)], thong_2_n=[(1.7, 1.2, 0, 0)], thong_3_n=[(1.7, 1.2, 0, 0)], hong=[(1.1, .9, 0, 0)], hong_n=[(1.0, .8, 0, 0)], tao=[(1.0, .9, 0, 0)], tao_n=[(.9, .8, 0, 0)], tung=[(1.1, .9, 0, 0)], tung_n=[(.9, .8, 0, 0)],
           da_nui=[(6.8, 4.0, 0, .6)], da_nui_n=[(5.0, 3.2, -.3, .3)], da_to_n=[(3.6, 2.2, -.2, .2)], da_nho=[(1.5, 1.1, .2, .1)], bui_cam=[(1.4, .8, 0, 0)], bui_cam_n=[(1.0, .7, 0, 0)], go_muc=[(7.4, 1.5, 0, .2)], go_muc_n=[(5.6, 1.2, 0, .1)], xe_keo=[(4.4, 1.5, 0, .2)], gio_dat=[(2.0, 1.0, 0, .1)], xeng=[(1.4, .5, 0, 0)])
SP = (0., 38.6); cay_ = [k for k in mesh if k.startswith(('hong', 'tao', 'tung', 'thong_'))]; gio_ = [k for k in mesh if k.startswith(('co_', 'bui_', 'day_leo'))]
MAT = {'mat_cc': (RES + 'bang_mau.png', [k for k in mesh if k not in cay_ + gio_]), 'mat_co': (RES + 'bang_mau.png', gio_), 'mat_cay': (RES + 'bang_mau.png', cay_)}
TEP = OUT + 'rung_thong_nui.tscn'; n = viet_canh(G, 'RungThongNui', RES + 'nen.png', W0, D0, spawn=SP, gioi_min=GIOI[:2], gioi_max=GIOI[2:], quai=True, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=MAT, hop_va_cham=HV_, den=(), out=TEP)
# ======================== viền chặn ========================
for q in bao_quanh(DI):
    I = gon(q[:len(q) // 2 + 1], .10); I = I[:-1] + [len(q) // 2 + v for v in gon(q[len(q) // 2:], .10)]
    for i, j in zip(I, I[1:]):
        a, b = q[i], q[j]; c_ = (a + b) / 2; L = np.hypot(*(b - a))
        if L < .02: continue
        nn = np.array((b[1] - a[1], a[0] - b[0])) / L; nn = nn if tr1(DI, *(c_ + nn * .15)) < tr1(DI, *(c_ - nn * .15)) else -nn; doan(RANH, a + nn * .25, b + nn * .25)
for r in RAO_: [doan(RANH, a, b, .4) for a, b in zip(r, r[1:])]
# ======================== cảnh ========================
c = open(TEP, encoding='utf8').read(); ER, SR_, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]') if not any(f'id="{i}"' in e for e in ER) else None; return i
for s_, i_ in (('nguoi_cho', 's_nguoi'), ('cong_canh', 's_cong'), ('do_hoa_nhe', 's_nhe'), ('loi_dan', 's_dan'), ('mat_cao_anh', 's_caoanh'), ('gio_bien', 's_gio'), ('dieu_hau', 's_dieu')): ext('Script', f'res://canh/{s_}.gd', i_)
ext('ArrayMesh', RES + 'mat_rung.obj', 'l_mat_rung')
for t_, i_ in ((RES + 'nen_rung.png', 't_nen'), (RES + 'cao_thap.png', 't_cao'), ('res://canh/tho/sinh_vat/dieu_hau.png', 't_dieu')): ext('Texture2D', t_, i_)
ext('ArrayMesh', 'res://canh/tho/sinh_vat/dieu_hau.obj', 'mb_dieu'); la_ho_duong(OUT + 'la_hong.png'); ext('Texture2D', RES + 'la_hong.png', 't_la')
for k in ('vet_gio', 'co_gio', 'co_rap', 'hai_au', 'tia_nang', 'suong_rung'): ext('Shader', f'res://canh/khong_khi/{k}.gdshader', f'sh_{k}')
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
def doi_mau(i, sh, **k):
    global c
    a_ = c.index(f'[sub_resource type="ShaderMaterial" id="{i}"]'); b_ = c.index('\n[', a_ + 5); t = c[a_:b_].rstrip()
    if sh: t = re.sub(r'shader = ExtResource\("[^"]*"\)', f'shader = ExtResource("{sh}")', t)
    for q, v in k.items(): t = re.sub(rf'\nshader_parameter/{q} = [^\n]*', '', t) + f'\nshader_parameter/{q} = {v}'
    c = c[:a_] + t + '\n' + c[b_:]
for i, sh, k in (('mat_co', 'sh_co_rap', dict(ban_kinh=2.4, nga=.30)), ('mat_cay', 'sh_co_rap', dict(ban_kinh=4.2, nga=.06, rap=.18, sang=.08)), ('mat_cc', None, {}), ('mat_khoi', None, {})): doi_mau(i, sh, chieu_may=-1.0, **k)
sua('[node name="MatDat" type="MeshInstance3D" parent="."]', '[node name="MatDat" type="MeshInstance3D" parent="."]\nvisible = false')
V2_ = lambda a, b: f'Vector2({a:g}, {b:g})'
def vl(i, sh, **k): SR_.append(f'[sub_resource type="ShaderMaterial" id="{i}"]{NL}shader = ExtResource("sh_{sh}")' + ''.join(f'{NL}shader_parameter/{q} = {v}' for q, v in k.items()))
vl('m_dat', 'co_gio', anh='ExtResource("t_nen")', rom=.06, chieu_may=-1.0); N_.append(f'[node name="MatRung" type="MeshInstance3D" parent="."]{NL}cast_shadow = 0{NL}material_override = SubResource("m_dat"){NL}mesh = ExtResource("l_mat_rung")')
N_.append('[node name="Ranh" type="StaticBody3D" parent="."]')
for i, (w, d, x_, z_, q) in enumerate(RANH): SR_.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, 40, {d:.2f})'); N_.append(f'[node name="Ranh{i}" type="CollisionShape3D" parent="Ranh"]{NL}position = Vector3({x_:.2f}, 8, {z_:.2f}){NL}' + (f'rotation_degrees = Vector3(0, {q:.1f}, 0){NL}' if q else '') + f'shape = SubResource("ranh_{i}")')
N_.append(f'[node name="CaoThap" type="Node3D" parent="."]{NL}script = ExtResource("s_caoanh"){NL}anh = ExtResource("t_cao"){NL}goc = {V2_(BX0, BZ0)}{NL}rong = {V2_(W0, D0)}{NL}he = {HE:g}')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_vet"]{NL}shader = ExtResource("sh_vet_gio"){NL}shader_parameter/mau = Vector3(1.0, 0.98, 0.90)'); N_.append(f'[node name="Gio" type="Node3D" parent="."]{NL}script = ExtResource("s_gio"){NL}chat = SubResource("m_vet"){NL}huong = Vector3(-0.97, 0, 0.243){NL}theo_cao = true')
V4 = lambda ds: 'Array[Vector4]([' + ', '.join('Vector4(' + ', '.join(f'{v:g}' for v in d) + ')' for d in ds) + '])'
vl('m_dieu', 'hai_au', anh='ExtResource("t_dieu")', sang_duoi=.12); N_.append(f'[node name="DieuHau" type="Node3D" parent="."]{NL}script = ExtResource("s_dieu"){NL}luoi = ExtResource("mb_dieu"){NL}chat = SubResource("m_dieu"){NL}bong_dat = true{NL}vung = {V4([(2, 16.0, 6, 11)])}')
# ---- tia nắng xiên qua tán thông, sương dưới chân vách ----
vl('m_tia', 'tia_nang', mau='Color(1, 0.90, 0.66, 1)', manh=.22); SR_.append(f'[sub_resource type="QuadMesh" id="q_tia"]{NL}material = SubResource("m_tia"){NL}size = Vector2(4.0, 24)')
for i, (x_, z_, q_, k_) in enumerate(((-40, -17, 31, 1.3), (-33, -13, 30, 1.0), (-26, -18, 31, 1.2), (-12, -20, 30, 1.1), (-6, -22, 31, .8), (12, -21, 30, .9), (24, -21, 30, 1.2), (-36, 4, 30, 1.0), (-18, 2, 29, .8), (10, 2, 30, .8), (34, 22, 30, 1.1), (42, 18, 31, 1.2), (-40, 30, 30, 1.0), (-22, 34, 29, .8), (18, 34, 30, .9))): N_.append(f'[node name="TiaNang{i}" type="MeshInstance3D" parent="."]{NL}position = Vector3({x_ - 3.4}, {6.8 + YB:g}, {z_}){NL}rotation_degrees = Vector3(0, 0, {q_}){NL}scale = Vector3({k_}, 1, 1){NL}cast_shadow = 0{NL}mesh = SubResource("q_tia")')
vl('m_suong', 'suong_rung', manh=.32); SR_.append(f'[sub_resource type="QuadMesh" id="q_suong"]{NL}material = SubResource("m_suong"){NL}size = Vector2(26, 5)')
for i, (x_, y_, z_) in enumerate(((-40, 4.5, -19.6), (-31, 4.5, -21.0), (17, 4.5, -23.4), (28, 4.5, -22.6), (-50, 8.1, -26), (24, 8.1, -28.6), (-36, 8.1, -27.2), (42, 7.7, -23.6), (-30, 12.7, -42), (10, 12.7, -42), (44, 12.7, -42))): N_.append(f'[node name="Suong{i}" type="MeshInstance3D" parent="."]{NL}position = Vector3({x_}, {y_}, {z_}){NL}cast_shadow = 0{NL}mesh = SubResource("q_suong")')
for ten, a_, cho, them in NGUOI: ext('Texture2D', f'res://canh/nguoi/{a_}.png', f'n_{a_}'); ext('Texture2D', f'res://canh/nguoi/{a_}_khoi.png', f'k_{a_}'); N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_nguoi"){NL}position = Vector3({cho[0]:.2f}, {cao_d(*cho):.2f}, {cho[1]:.2f}){NL}anh = ExtResource("n_{a_}"){NL}khoi = ExtResource("k_{a_}"){NL}{them}')
N_.append(f'[node name="LoiDan" type="Node" parent="."]{NL}script = ExtResource("s_dan"){NL}chu = "Rừng Thông Núi. Áp tai xuống đất, nghe như có hàng nghìn tiếng thở rất khẽ."')
sua('script = ExtResource("cd")\n', 'script = ExtResource("cd")\nhoi_sinh = 16.0\n')
# ---- cổng ----
N_.append('[node name="Cong" type="Node3D" parent="."]'); _dz = float(np.interp(46.8, [p[0] for p in DONG], [p[1] for p in DONG]))
for t_, x_, z_, w, d, kh, them in (('Nam', 0, 41.8, 10.4, 1.2, 'toi = "res://canh/tho/thach_son_phai/thach_son_phai.tscn"\ncong_den = "Bac"', 'vao = Vector3(0, 0, -3.4)\nhuong_vao = "len"'), ('Bac', _bx(-41.2), -41.0, 5.6, 1.2, 'khoa = "Đường lên Làng Thợ Gốm chưa mở."', 'vao = Vector3(0, 0, 3.4)\nhuong_vao = "xuong"'),
                                  ('Dong', 47.0, _dz, 1.2, 6.0, 'khoa = "Đường lên Sơn Tự chưa mở."', 'vao = Vector3(-3.6, 0, 1.4)\nhuong_vao = "trai"'), ('CuaDa', CUA_X, CUA_Z + 1.0, 5.6, 1.0, 'khoa = "Cửa đá đóng kín. Áp tai vào nghe có tiếng thở rất khẽ."', 'vao = Vector3(0, 0, 2.6)\nhuong_vao = "xuong"')):
    SR_.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 40, {d})'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_:g}, 0, {z_:g}){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{kh}{NL}{them}'); N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 0.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR_) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.70, 0.67, 0.64, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.80, 0.76, 0.72, 1)'), ('light_color = Color(1, 0.92, 0.78, 1)', 'light_color = Color(1, 0.90, 0.72, 1)'),
               ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 66.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 80.0'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.03'), ('vat_lieu = SubResource("mat_khoi")', 'vat_lieu = SubResource("mat_khoi")\nmep_x = Vector2(-34, 34)'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\nanh_hoa = ExtResource("t_la")\ncay_roi = PackedStringArray("hong", "hong_n", "tao")\nco_buom = false\nchieu_gio = -1.7\n\n[node name="ChienDau"')): sua(a_, b_)
for k in ('nui_xa', *KH): sua(f'mesh = ExtResource("m_{k}")' + NL, f'mesh = ExtResource("m_{k}")' + NL + 'cast_shadow = 0' + NL, -1)
open(TEP, 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat; atlas', at.cur, 'ranh', len(RANH), 'tam giac', sum(len(MH[p[0]].v) // 3 for p in P), {k: len(m.v) // 3 for k, m in MH.items() if len(m.v) > 12000}); moc('het')
