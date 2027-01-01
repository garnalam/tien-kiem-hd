# Phần cuối của tools/tho_doi_bac_thang.py: đặt vật, cỏ, viền chặn, người, quái, gió, nước, cổng.
P = []; RANH = []
def add(k, x, z, y=None, q=0.): P.append((k, x, cao_v(x, z) if y is None else y, z, q))
def doan(R, a, b, day=.5, them=.2): a, b = np.array(a, float), np.array(b, float); c_ = (a + b) / 2; d_ = b - a; R.append((float(np.hypot(*d_)) + them, day, float(c_[0]), float(c_[1]), -math.degrees(math.atan2(d_[1], d_[0]))))
for k in ('vach_duoi', 'vach_tren', 'vach_xa', 'da_duong', 'da_vach', 'nui_xa', 'lua_chin', 'lua_xa', 'lua_non'): add(k, 0, 0, 0)
YD6 = cao_v(DINH_[0] - 6, DINH_[1]); add('choi', *CHOI); add('mai_choi', *CHOI); add('dinh', *DINH_, YD6); add('mai_dinh', *DINH_, YD6)
khoi_da('da_nui', [(0, 0, 2.5, 3.2), (2.7, .7, 1.7, 2.0), (-2.5, .8, 1.5, 1.6), (.9, 2.1, 1.0, .9), (-1.2, 2.0, .8, .6)], 11); khoi_da('da_nui_n', [(0, 0, 1.9, 2.2), (-2.1, .5, 1.3, 1.4), (1.7, .9, 1.0, .9)], 13)
CAY = [('thong_gia', -43, -37), ('thong_gia_n', -44, 11.4), ('thong_gia', 43.4, -27), ('thong_gia', 43.6, 34.4), ('trac_bach', -14.4, -38.6), ('trac_bach', -11.8, -39.6), ('trac_bach_n', -9.4, -38.4), ('trac_bach', 23.6, -37.6), ('trac_bach_n', 26, -38.6), ('trac_bach', 28.2, -37.4), ('cay_hong', 27, -6.4),
       ('thong_lun', 44.6, 13.6 - 28), ('thong_lun_n', -45.4, 31), ('thong_lun_n', 12.6, 40.4), ('thong_gia_n', -16.6, 42 - 1.4), ('cay_hong_n', -41.4, -4.4), ('thong_lun', 45, -38.4), ('cay_hong_n', 20.6, -34.4),
       ('thong_gia', -54, 30), ('thong_gia_n', 58, 14), ('thong_lun', -56, 6), ('thong_gia', 60, -24), ('thong_gia_n', 57, 40), ('trac_bach', -30, -48.4), ('trac_bach', -27.6, -48.8), ('thong_gia', -46, -47.6), ('thong_gia', 30, -47.4), ('trac_bach', -12, -55), ('trac_bach_n', -9.6, -55.4), ('trac_bach', 26, -55.4), ('trac_bach', 28.6, -55), ('thong_gia', 48, -54.6), ('thong_gia_n', -52, -55), ('trac_bach', -24, -63), ('trac_bach', 14, -62.6), ('thong_gia', -36, -71), ('thong_gia', 18, -72), ('trac_bach', 40, -71), ('trac_bach', 42.6, -71.4), ('thong_gia_n', -14, -71), ('trac_bach_n', -20.6, -55.6)]
DA = [('da_nui', -43, 28.4), ('da_nui_n', -40, 38.6), ('da_nui', 41, 40), ('da_nui_n', 28.4, 40.6), ('da_nui', 12, -39.2), ('da_nui_n', 17.6, -39.4), ('da_nui_n', -45, -29.2 - 4), ('da_to_n', -33.4, 40.6), ('da_nho', -36.6, 28.2), ('da_nho', 7.6, 39.6), ('da_to_n', 45.4, -20), ('da_nho', 41, -13.4), ('da_nho', 46.9, 6.2), ('da_to_n', 47, 25.4), ('da_nho', -45.4, -9.4), ('da_nho', -44.6, 21.8), ('da_nho', 21, -34.6), ('da_nho', -35.6, -35.4), ('da_to_n', -56, 38), ('da_nui', 56, 28), ('da_nui', -57, 17), ('da_nui_n', 56, 2)]
BUI = [('bui_cam', -38.6, 28.4), ('bui_cam_n', -12.6, 30.8), ('bui_cam', 9.4, 30.4), ('bui_cam_n', 33.4, 27.6), ('bui_cam', -39.8, -7.8), ('bui_cam_n', -28.4, -8.6), ('bui_cam', -33.4, -38.4), ('bui_cam_n', -18.4, -39.6), ('bui_cam', 21.4, -39.6), ('bui_cam_n', 31.6, -8.6), ('bui_cam', 46.6, 19.4), ('bui_cam', 45.2, -10.8 - 3), ('bui_cam_n', 22.8, -9.2), ('bui_cam', -45, 37.4), ('bui_cam_n', 5.4, -37.6), ('bui_cam', 13.6, -27.4)]
for k, x, z in CAY + DA + BUI: add(k, x, z)
VAT = [('bo_lua', 20.4, -4.2), ('bo_lua', 25.6, -22.4), ('bo_lua_1', -28.6, -7.4), ('bo_lua_1', -39.2, -5.4), ('bo_lua', -40.6, -12.9), ('rao_go', -29.6, 29.2), ('rao_go', -20.6, 29.2), ('rao_go', 17.4, 29.0), ('rao_go', 26.4, 29.0), ('den_doi', -6.6, 29.4), ('den_doi', 4.8, 29.4), ('co_riu', -9.4, 28.8), ('co_riu', 7.6, 28.8)]
for k, x, z in VAT: add(k, x, z)
# ---- người ----
RG = lambda v, n_, h='xuong', them='': f'rieng = {v}\nhuong_dung = "{h}"\nnhip = {n_}' + them
NGUOI = [('BacGiuChoi', 'ban_lua', (-29.4, -2.6), RG(.45, 5.0, 'phai')), ('OngLaoDinh', 'lao_giu_dien', (-21.2, -32.6), RG(.3, 5.6)), ('LinhGacDoi', 'linh_thach_son', (4.8, 32.6 - 1.6), RG(.35, 4.0, 'trai')), ('NguoiGanhLua', 'phu_ganh', (40.2, -8.6), RG(.55, 4.6, 'phai')), ('CoGatLua', 'co_ban_mi', (20.8, -2.2), RG(.6, 4.8))]
# ======================== cỏ khóm theo gió, lau trắng ========================
GOC_ = dict(thong_gia=1.7, thong_gia_n=1.4, thong_lun=1.3, thong_lun_n=1.1, trac_bach=.7, trac_bach_n=.6, cay_hong=1.2, cay_hong_n=1.0, da_nui=4.2, da_nui_n=3.2, da_to_n=2.1, da_nho=1.0, bui_cam=.9, bui_cam_n=.7, bo_lua=2.9, bo_lua_1=.8, rao_go=.3, den_doi=1.3, co_riu=.9)
TR_ = [(x, z, GOC_[k]) for k, x, z in CAY + DA + BUI + VAT] + [(*CHOI, 5.4), (*DINH_, 5.6)] + [(q[0], q[1], 1.6) for _, _, q, _ in NGUOI]; SDBm = np.min([np.abs(s) for s in SDB], 0)
def dat_duoc(x, z, r=.3): return tr1(SDX, x, z) < -r - .25 and tr1(SDE, x, z) < -.2 and tr1(SDN, x, z) < -r - .45 and tr1(SDL, x, z) < -r - .1 and tr1(SDBm, x, z) > r + .35 and all(math.hypot(x - a, z - b) > q + r * .6 for a, b, q in TR_)
LAU_ = []; g = np.random.default_rng(5)
for x, z in ((-36, 26.6), (-26, 26.4), (-15, 26.2), (10, 26.8), (20, 26.6), (31, 25.8), (39.6, 24), (40.4, 12), (40, 0), (41, -18), (40.6, -30), (46, -32), (-46, 24.2), (-46, 8.6), (-38, 1.6), (-46.4, -2.4), (-40.6, -10.4), (35, 14.4), (34, 2.6), (32.4, -9.4), (30.6, -20.0), (13.2, -24.8), (-38, -39), (-31.4, -32.8), (-4.6, -33.6), (13.4, -34), (17, -36), (8.6, -38.4), (-46, 34), (-30, 41), (-8, 39.4), (20, 38.6), (34.4, 37), (46, 0), (46.4, 19), (-20.4, -9.4), (-15.6, 14.4), (3.6, -12.8), (-52, 24), (-54, 12), (-53, -8), (-52, -32), (54, -8), (55, 20), (54, 34), (-36, 47), (-14, 48), (12, 47), (34, 48), (50, 46), (-50, 46)):
    for dx, dz, k in ((0, 0, 'co_lau'), (1.35, .6, 'co_lau_n'), (-1.2, .5, 'co_lau_n')):
        xx, zz = x + dx + g.uniform(-.25, .25), z + dz + g.uniform(-.2, .2)
        if dat_duoc(xx, zz, .3): LAU_.append((xx, zz)); add(k, xx, zz)
def rai(seed, hop, n, co=(.7, 1.25), rong=(1.0, 3.0)):
    g = np.random.default_rng(seed); o = []; x0, x1, z0, z1 = hop; cum = [(g.uniform(x0, x1), g.uniform(z0, z1), g.uniform(*rong)) for _ in range(max(3, n // 8))]; dem = 0
    while len(o) < n and dem < n * 30:
        dem += 1; a, b, r = cum[int(g.integers(len(cum)))]; x, z = a + g.normal(0, r * 1.5), b + g.normal(0, r * .7)
        if x0 < x < x1 and z0 < z < z1 and dat_duoc(x, z, .05): o.append((x, tr1(HT, x, z), z, g.uniform(*co)))
    return o
KH = {'co_nam': rai(1, (-62, 62, 24, 56), 170), 'co_b1': rai(2, (-62, 38, 1, 24), 70), 'co_b2': rai(3, (-62, 38, -20, 1), 80), 'co_b3': rai(4, (-62, 38, -44, -20), 80), 'co_dong': rai(5, (38, 64, -44, 24), 110), 'co_xa': rai(6, (-62, 62, -76, -46), 140, (1.0, 1.7))}
for k_, k in (('co_b1', 0), ('co_b1', 1), ('co_b2', 2), ('co_b2', 3), ('co_b3', 4), ('co_b3', 5)):                                                                       # cỏ mọc sát mép bậc
    g = np.random.default_rng(40 + k)
    for x in np.arange(-60, 36, 1.15):
        x_ = x + g.uniform(-.4, .4); z_ = float(mep_z(k, x_)) - g.uniform(.45, .8)
        if g.random() < .62 and tr1(SDX, x_, z_) < -.5 and tr1(SDN, x_, z_) < -.5: KH[k_].append((x_, tr1(HT, x_, z_), z_, g.uniform(.5, .85)))
for i, (k, ds) in enumerate(KH.items()): dam_co(k, ds, 50 + i); add(k, 0, 0, 0)
print('khom co', {k: len(v) for k, v in KH.items()}, 'lau', len(LAU_)); moc('co')
print('dat sai cho', [(k, x, z, round(tr1(SDX, x, z), 1), round(tr1(SDL, x, z), 1), round(tr1(SDBm, x, z), 1)) for k, x, z in CAY + DA + BUI + VAT if tr1(SDX, x, z) > -GOC_[k] * .55 or tr1(SDN, x, z) > -.3 or tr1(SDL, x, z) > -.2 or tr1(SDBm, x, z) < min(1.2, GOC_[k] * .6)])
dung = {p[0] for p in P} | {'mat_nuoc'}
for k in list(MH): MH[k].save(OUT + f'{k}.obj') if k in dung else MH.pop(k)
at.im.save(OUT + 'bang_mau.png', compress_level=1); print('atlas cao', at.cur[1] + at.cur[2]); mesh = {k: RES + f'{k}.obj' for k in MH if k != 'mat_nuoc'}; moc('luu')
HV_ = dict(choi=[(7.9, 5.2, 0, 0), (2.2, 1.0, 0, 2.6)], thong_gia=[(2.0, 1.3, 0, 0)], thong_gia_n=[(1.7, 1.2, 0, 0)], thong_lun=[(1.5, 1.1, 0, 0)], thong_lun_n=[(1.2, 1.0, 0, 0)], cay_hong=[(1.5, 1.2, 0, 0)], cay_hong_n=[(1.2, 1.0, 0, 0)], trac_bach=[(1.0, .9, 0, 0)], trac_bach_n=[(.9, .8, 0, 0)], da_nui=[(7.6, 4.6, 0, .6)], da_nui_n=[(5.6, 3.6, -.3, .3)], da_to_n=[(3.6, 2.2, -.2, .2)], da_nho=[(1.5, 1.1, .2, .1)],
           bui_cam=[(1.4, .8, 0, 0)], bui_cam_n=[(1.0, .7, 0, 0)], bo_lua=[(5.2, 1.1, 0, 0)], bo_lua_1=[(1.1, 1.0, 0, 0)], rao_go=[(9.1, .5, 0, 0)], den_doi=[(1.0, 1.0, 0, 0)], co_riu=[(1.0, 1.0, 0, 0)])
_dz = lambda x: float(np.interp(x, [p[0] for p in DONG[::-1] if p[1] < 0 and p[0] > 43.4], [p[1] for p in DONG[::-1] if p[1] < 0 and p[0] > 43.4])); ZD = _dz(46.8)
SP = (43.4, round(_dz(43.8), 1)); cay_ = [k for k in mesh if k.startswith(('cay_', 'trac_', 'thong_'))]; gio_ = [k for k in mesh if k.startswith(('co_lau', 'bui_', 'lua_', 'co_nam', 'co_b', 'co_dong', 'co_xa', 'co_riu'))]; mai_ = ['mai_choi', 'mai_dinh']; nha_ = ['dinh', 'choi']
MAT = {'mat_cc': (RES + 'bang_mau.png', [k for k in mesh if k not in cay_ + gio_ + mai_ + nha_]), 'mat_co': (RES + 'bang_mau.png', gio_), 'mat_cay': (RES + 'bang_mau.png', cay_), 'mat_mai': (RES + 'bang_mau.png', mai_), 'mat_nha': (RES + 'bang_mau.png', nha_)}
TEP = OUT + 'doi_bac_thang.tscn'; n = viet_canh(G, 'DoiBacThang', RES + 'nen.png', W0, D0, spawn=SP, gioi_min=GIOI[:2], gioi_max=GIOI[2:], quai=True, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=MAT, hop_va_cham=HV_, den=(), out=TEP)
# ======================== viền chặn: chân vách, bờ đá hai bên dốc, lan can đình ========================
for q in bao_quanh(DI):
    I = gon(q[:len(q) // 2 + 1], .10); I = I[:-1] + [len(q) // 2 + v for v in gon(q[len(q) // 2:], .10)]
    for i, j in zip(I, I[1:]):
        a, b = q[i], q[j]; c_ = (a + b) / 2; L = np.hypot(*(b - a))
        if L < .02: continue
        nn = np.array((b[1] - a[1], a[0] - b[0])) / L; nn = nn if tr1(DI, *(c_ + nn * .15)) < tr1(DI, *(c_ - nn * .15)) else -nn; doan(RANH, a + nn * .25, b + nn * .25)
# ======================== cảnh ========================
c = open(TEP, encoding='utf8').read(); ER, SR_, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]') if not any(f'id="{i}"' in e for e in ER) else None; return i
for s_, i_ in (('nguoi_cho', 's_nguoi'), ('cong_canh', 's_cong'), ('do_hoa_nhe', 's_nhe'), ('loi_dan', 's_dan'), ('mat_cao_anh', 's_caoanh'), ('gio_bien', 's_gio'), ('dieu_hau', 's_dieu')): ext('Script', f'res://canh/{s_}.gd', i_)
for k in ('mat_doi', 'mat_nuoc'): ext('ArrayMesh', RES + k + '.obj', 'l_' + k)
Image.new('RGB', (8, 8), (112, 0, 0)).save(OUT + 'nong.png')                                                                                          # ruộng nước nông đều
for t_, i_ in ((RES + 'nen_doi.png', 't_nen'), (RES + 'cao_thap.png', 't_cao'), (RES + 'nong.png', 't_nong'), ('res://canh/tho/sinh_vat/dieu_hau.png', 't_dieu')): ext('Texture2D', t_, i_)
ext('ArrayMesh', 'res://canh/tho/sinh_vat/dieu_hau.obj', 'mb_dieu'); la_ho_duong(OUT + 'la_hong.png'); ext('Texture2D', RES + 'la_hong.png', 't_la')
for k in ('vet_gio', 'co_gio', 'co_rap', 'hai_au', 'suoi'): ext('Shader', f'res://canh/khong_khi/{k}.gdshader', f'sh_{k}')
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
def doi_mau(i, sh, **k):
    global c
    a_ = c.index(f'[sub_resource type="ShaderMaterial" id="{i}"]'); b_ = c.index('\n[', a_ + 5); t = c[a_:b_].rstrip()
    if sh: t = re.sub(r'shader = ExtResource\("[^"]*"\)', f'shader = ExtResource("{sh}")', t)
    for q, v in k.items(): t = re.sub(rf'\nshader_parameter/{q} = [^\n]*', '', t) + f'\nshader_parameter/{q} = {v}'
    c = c[:a_] + t + '\n' + c[b_:]
for i, sh, k in (('mat_co', 'sh_co_rap', dict(ban_kinh=2.4, nga=.30)), ('mat_cay', 'sh_co_rap', dict(ban_kinh=3.4, nga=.08, rap=.30, sang=.08)), ('mat_mai', None, dict(ban_kinh=4.2)), ('mat_nha', None, dict(ban_kinh=3.0)), ('mat_cc', None, {}), ('mat_khoi', None, {})): doi_mau(i, sh, chieu_may=-1.0, **k)
sua('[node name="MatDat" type="MeshInstance3D" parent="."]', '[node name="MatDat" type="MeshInstance3D" parent="."]\nvisible = false')
V2_ = lambda a, b: f'Vector2({a:g}, {b:g})'
def vl(i, sh, **k): SR_.append(f'[sub_resource type="ShaderMaterial" id="{i}"]{NL}shader = ExtResource("sh_{sh}")' + ''.join(f'{NL}shader_parameter/{q} = {v}' for q, v in k.items()))
def luoi_(ten, k, m): N_.append(f'[node name="{ten}" type="MeshInstance3D" parent="."]{NL}cast_shadow = 0{NL}material_override = SubResource("{m}"){NL}mesh = ExtResource("l_{k}")')
vl('m_dat', 'co_gio', anh='ExtResource("t_nen")', rom=.10, chieu_may=-1.0); luoi_('MatDoi', 'mat_doi', 'm_dat')
vl('m_nuoc', 'suoi', anh='ExtResource("t_nen")', do_sau='ExtResource("t_nong")', goc=V2_(BX0, BZ0), rong=V2_(W0, D0), chieu_may=-1.0, toc=.22, nuoc='Color(0.60, 0.72, 0.76, 1)', sau_tham='Color(0.40, 0.55, 0.62, 1)'); luoi_('RuongNuoc', 'mat_nuoc', 'm_nuoc')
N_.append('[node name="Ranh" type="StaticBody3D" parent="."]')
for i, (w, d, x_, z_, q) in enumerate(RANH): SR_.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, 40, {d:.2f})'); N_.append(f'[node name="Ranh{i}" type="CollisionShape3D" parent="Ranh"]{NL}position = Vector3({x_:.2f}, 8, {z_:.2f}){NL}' + (f'rotation_degrees = Vector3(0, {q:.1f}, 0){NL}' if q else '') + f'shape = SubResource("ranh_{i}")')
N_.append(f'[node name="CaoThap" type="Node3D" parent="."]{NL}script = ExtResource("s_caoanh"){NL}anh = ExtResource("t_cao"){NL}goc = {V2_(BX0, BZ0)}{NL}rong = {V2_(W0, D0)}{NL}he = {HE:g}')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_vet"]{NL}shader = ExtResource("sh_vet_gio"){NL}shader_parameter/mau = Vector3(1.0, 0.98, 0.90)'); N_.append(f'[node name="Gio" type="Node3D" parent="."]{NL}script = ExtResource("s_gio"){NL}chat = SubResource("m_vet"){NL}huong = Vector3(-0.97, 0, 0.243){NL}theo_cao = true')
V4 = lambda ds: 'Array[Vector4]([' + ', '.join('Vector4(' + ', '.join(f'{v:g}' for v in d) + ')' for d in ds) + '])'
vl('m_dieu', 'hai_au', anh='ExtResource("t_dieu")', sang_duoi=.12); N_.append(f'[node name="DieuHau" type="Node3D" parent="."]{NL}script = ExtResource("s_dieu"){NL}luoi = ExtResource("mb_dieu"){NL}chat = SubResource("m_dieu"){NL}bong_dat = true{NL}vung = {V4([(20, 15.0, -14, 10), (-22, 14.5, 4, 11)])}')
for ten, a_, cho, them in NGUOI: ext('Texture2D', f'res://canh/nguoi/{a_}.png', f'n_{a_}'); ext('Texture2D', f'res://canh/nguoi/{a_}_khoi.png', f'k_{a_}'); N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_nguoi"){NL}position = Vector3({cho[0]:.2f}, {cao_d(*cho):.2f}, {cho[1]:.2f}){NL}anh = ExtResource("n_{a_}"){NL}khoi = ExtResource("k_{a_}"){NL}{them}')
N_.append(f'[node name="LoiDan" type="Node" parent="."]{NL}script = ExtResource("s_dan"){NL}chu = "Đồi Bậc Thang. Ruộng ở đây nuôi cơm cả nước, gió qua một lượt là lúa rạp vàng cả sáu bậc."')
sua('script = ExtResource("cd")\n', 'script = ExtResource("cd")\nhoi_sinh = 16.0\n')
# ---- cổng ----
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, x_, z_, w, d, kh, them in (('Dong', 47.0, ZD, 1.2, 7.0, 'toi = "res://canh/tho/dong_co/dong_co.tscn"\ncong_den = "Tay"', 'vao = Vector3(-3.6, 0, 1.6)\nhuong_vao = "trai"'), ('Bac', 1.2, -41.8, 7.4, 1.2, 'khoa = "Đường lên Đèo Bắc Sơn chưa mở."', 'vao = Vector3(0, 0, 3.4)\nhuong_vao = "xuong"'), ('Nam', -1., 41.8, 7.4, 1.2, 'khoa = "Đường xuống Làng Nông Trại chưa mở."', 'vao = Vector3(0, 0, -3.4)\nhuong_vao = "len"')):
    SR_.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 40, {d})'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_:g}, 0, {z_:g}){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{kh}{NL}{them}'); N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 0.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR_) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.74, 0.80, 0.84, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.82, 0.85, 0.82, 1)'), ('light_color = Color(1, 0.92, 0.78, 1)', 'light_color = Color(1, 0.94, 0.80, 1)'),
               ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 66.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 80.0'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.03'), ('vat_lieu = SubResource("mat_khoi")', 'vat_lieu = SubResource("mat_khoi")\nmep_x = Vector2(-34, 34)'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\nanh_hoa = ExtResource("t_la")\ncay_roi = PackedStringArray("cay_hong", "cay_hong_n")\nco_buom = false\nchieu_gio = -1.7\n\n[node name="ChienDau"')): sua(a_, b_)
for k in ('lua_chin', 'lua_xa', 'lua_non', 'nui_xa', *KH): sua(f'mesh = ExtResource("m_{k}")' + NL, f'mesh = ExtResource("m_{k}")' + NL + 'cast_shadow = 0' + NL, -1)
open(TEP, 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat; atlas', at.cur, 'ranh', len(RANH), 'tam giac', sum(len(MH[p[0]].v) // 3 for p in P), {k: len(m.v) // 3 for k, m in MH.items() if len(m.v) > 12000}); moc('het')
