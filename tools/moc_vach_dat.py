# Phần cuối của tools/moc_vach.py: đặt vật, va chạm, độ cao, người, vực sương, hiệu ứng, cổng.
import shutil
P = []; RANH = []; GOCT = []
def add(k, x, z, y=None, q=0.): P.append((k, x, cao(x, z) if y is None else y, z, q))
def R2(x0, x1, z0, z1, q=0.): RANH.append((x1 - x0, z1 - z0, (x0 + x1) / 2, (z0 + z1) / 2, q))
def ranh_doan(ds, day=.6, them=.2):
    for a, b in zip(ds, ds[1:]):
        a, b = np.array(a, float), np.array(b, float); c_ = (a + b) / 2; d_ = b - a
        if np.hypot(*d_) > .05: RANH.append((float(np.hypot(*d_)) + them, day, float(c_[0]), float(c_[1]), -math.degrees(math.atan2(d_[1], d_[0]))))
def vat(k, x, z, w, d, q=0., dz=0., y=None): add(k, x, z, y, q); R2(x - w / 2, x + w / 2, z - d / 2 + dz, z + d / 2 + dz); GOCT.append((x, z, max(w, d) * .55 + .3))
VUC_ = ('vach_nam', 'day_vuc', 'ngon_cay')
for k in ('vach_bac', 'go_da', 'bac_go', 'nha_than', 'nha_mai', 'khe_da', 'da_ke', 'day_vach', 'canh_vat', 'la_vat', 'day_trang_tri') + VUC_: add(k, 0, 0, 0)
# ======================== va chạm ========================
ranh_doan([(x, mep_b(x) + .35) for x in np.arange(-47, 48, 2.)], .9); ranh_doan([(x, mep_n(x) - .25) for x in np.arange(-47, 48, 2.)], .7)
for e in (-1, 1): R2(*sorted((e * 46.6, e * 47.4)), -13, 16)
ranh_doan([(-21.7, -12), (-21.4, -9.6), (-20.3, -8.25), (-15.6, -7.95), (-10.8, -8.15), (-9.9, -8.45)], .7)                       # chân gờ đá, phía dưới
ranh_doan([(XN - 4.7, -9.0), (XN + 3.6, -9.0)], .3); ranh_doan([(-20.6, -9.0), (-20.6, -12)], .5); R2(XN + 3.4, -9.9, -8.75, -8.45); R2(-21, -9.9, -12.2, ZT_N + .1); R2(-10.4, -9.7, -12.2, -10.35)              # trên hiên: lan can, vách nhà
for e in (-1, 1): R2(THANG[0] - .1, THANG[1] + .1, THANG[2] + e * .98 - .1, THANG[2] + e * .98 + .1)
R2(XK - 3.9, XK + 3.9, -12, -7.4); R2(XK - 2.6, XK + 2.6, -7.5, -6.5)                          # vũng sâu dưới thác
for i, (x, z, tl, *_) in enumerate(CO_THU):
    add(f'ct_{i}', x, z); add(f'tan_{i}', x, z); r_ = 3.15 * tl; R2(x - r_ * 1.3, x + r_ * 1.3, z - r_ * .8, z + r_ * .85); R2(x - r_ * .8, x + r_ * .8, z - r_ * 1.2, z + r_ * 1.25); GOCT.append((x, z, r_ * 2.0))
# ======================== đồ, cây, đá ========================
moi = np.random.default_rng(77); XOAY = lambda a=20: float(moi.uniform(-a, a))
vat('khung_day', -9.4, -7.0, 2.6, .5); vat('cuon_day', -11.6, -6.9, 1.3, 1.1); vat('cuon_day_nho', -10.9, -6.0, .9, .8); vat('cuon_day', -12.9, -5.7, 1.2, 1.0)
for x, z, k in ((-1, 9.6, 0), (.8, 10.5, 1), (-2.8, 10.9, 1), (17.6, 8.6, 0), (19.2, 9.8, 1), (16.2, 10.4, 1), (-18.6, 9.4, 0), (4.6, 7.6, 1)): add('bo_cong_anh', x, z, q=XOAY()); GOCT.append((x, z, .8))
for x, z, k in ((-45.6, -5.4, 'nam_sang_to'), (-43.4, -7.4, 'nam_sang'), (-46.0, 7.0, 'nam_sang_to'), (-44.0, 9.6, 'nam_sang'), (-41.2, -6.6, 'nam_sang'), (-39.6, 11.8, 'nam_sang'), (-31.2, -9.4, 'nam_sang')): vat(k, x, z, 1.2, .7, XOAY(12))
for x, z, k in ((-42.6, -8.8, 'da_0'), (-23.4, -9.0, 'da_1'), (4.4, -9.6, 'da_0'), (5.2, -8.0, 'da_1'), (16.0, -9.0, 'da_0'), (17.4, -7.8, 'da_be'), (28.6, -10.2, 'da_1'), (44.2, -8.6, 'da_0'), (6.4, 5.0, 'da_1'), (13.2, 4.4, 'da_be'), (7.0, 11.4, 'da_be'), (12.9, 11.0, 'da_1'), (-33.8, 12.4, 'da_0'), (-15.8, 12.6, 'da_1'), (22.4, 12.6, 'da_1'), (36.6, 11.8, 'da_0'), (-37.6, 5.4, 'da_1'), (41.2, 4.6, 'da_1')):
    a = dict(da_0=1.5, da_1=1.1, da_be=.8)[k]; vat(k, x, z, a * 1.7, a * .8, XOAY(12))
for x, z, k in ((-39.0, -7.6, 'duong_xi'), (-33.6, -7.0, 'duong_xi'), (-29.4, -10.0, 'bui_hoa'), (-25.4, -10.2, 'duong_xi'), (-22.8, -7.2, 'hoa_hong'), (-18.4, -6.9, 'bui_hoa'), (-14.6, -6.8, 'duong_xi'), (-2.6, -9.4, 'duong_xi'), (2.8, -8.6, 'bui_hoa'), (5.0, -10.3, 'duong_xi'), (15.2, -10.4, 'duong_xi'), (19.6, -10.0, 'bui_hoa'), (24.6, -10.3, 'duong_xi'), (34.6, -9.6, 'bui_hoa'), (43.0, -6.6, 'duong_xi'), (45.4, -8.0, 'bui_la'),
                (6.0, -7.0, 'duong_xi_nho'), (6.9, 8.8, 'duong_xi_nho'), (12.6, 7.4, 'duong_xi'), (-41.6, 5.8, 'duong_xi'), (-39.8, 9.0, 'bui_hoa'), (42.6, 7.6, 'duong_xi'), (44.6, 5.0, 'bui_thap'), (39.6, 9.6, 'hoa_hong'), (-44.6, 6.0, 'bui_thap')):
    if k in ('bui_la', 'hoa_hong'): vat(k, x, z, 2.0, .9, XOAY())
    else: add(k, x, z, q=XOAY()); GOCT.append((x, z, 1.0))
g = np.random.default_rng(12); VTA = [(-16.6, 10.2, 2.4), (10, 0, 2.6)]; n_ = 0
for i, x in enumerate(np.arange(-45, 46, 2.05)):                                             # mép vực: bụi thấp, dây leo bò, chừa chỗ Mộc Tích hay leo và chỗ suối rơi
    x = float(x + g.uniform(-.6, .6)); k = ('bui_thap', 'duong_xi_nho', 'bui_hoa_thap', 'duong_xi_nho', 'bui_thap', 'da_be')[i % 6]
    if abs(x - 10) < 2.9 or any(abs(x - a) < .9 for a in (-31, -24.6, -18.8, 21.6, 28, 34.6)) or g.random() < .16: continue
    add(k, x, mep_n(x) - .45 + g.uniform(-.2, .1), 0, XOAY())
RAI = []; NHO = ('duong_xi_nho', 'bui_hoa_thap', 'bui_thap', 'duong_xi_nho', 'bui_hoa', 'duong_xi'); TIM_ = [tuple(p) for p in cong_muot(DUONG, 1.2)]
def trong(x, z):
    A = lambda v: np.array([v], np.float32)
    if gan_d(A(x), A(z), TIM_)[0] < RD + 1.0 or nu1(x, z) > -.9 or not mep_b(x) + 1.4 < z < mep_n(x) - 1.6 or cao(x, z) > 0 or (-12.6 < x < -3 and z < -4.6) or (-22.4 < x < -9 and z < -7.2) or abs(z + 4.0) < 2.2 and 2 < x < 18: return False
    if any(math.hypot((x - cx) / (a_ + .4), (z - cz) / (b_ + 1.2)) < 1 for cx, cz, a_, b_ in ((-28, 9.4, 10, 4.2), (29, 9.4, 11, 4.2), (31, -7, 8.4, 2.9))): return False          # vùng quái: để trống cho dễ đánh
    return all(math.hypot((x - cx) / (A_ + .8), (z - cz) / (B_ + .8)) > 1 for cx, cz, A_, B_ in BAI)
for _ in range(900):
    x, z = g.uniform(-45, 45), g.uniform(-10, 13)
    if n_ < 46 and trong(x, z) and all(math.hypot(x - a, z - b) > r for a, b, r in GOCT) and all(math.hypot(x - a, z - b) > 2.2 for a, b in RAI): RAI.append((x, z)); add(NHO[int(g.integers(6))], x, z, q=XOAY()); n_ += 1
for x, z, k in ((-52, -7.6, 'cay_xanh_to'), (-52, 8.4, 'bui_la'), (-56, -5.0, 'cay_rung_to'), (-55, 11, 'bui_la'), (52, -8.4, 'cay_rung_to'), (56, 13.0, 'bui_la'), (56.6, -6.6, 'cay_xanh_to'), (53.6, 8.4, 'bui_la')): add(k, x, z, 0, XOAY(10))
for x, z, k in ((49.8, 5.4, 'bui_thap'), (49.8, -6.4, 'bui_la'), (-49.4, -4.4, 'bui_la'), (-49.6, 6.4, 'bui_thap'), (48.6, 11.4, 'duong_xi'), (-48.8, 11.6, 'duong_xi')): add(k, x, z, 0, XOAY())
print('bui rai', n_); moc('dat')
# ======================== ghi khối, cảnh ========================
RIENG = ('mat_san', 'mat_suoi', 'suoi', 'thac_tren', 'thac_duoi', 'day_du'); dung = {p[0] for p in P} | set(RIENG)
for k in list(MH): MH[k].save(OUT + f'{k}.obj') if k in dung else MH.pop(k)
at.im.save(OUT + 'bang_mau.png'); mesh = {k: RES + f'{k}.obj' for k in MH if k not in RIENG}; SP = (43., -1.2)
tan_ = [k for k in mesh if k.startswith(('tan_', 'ct_'))]; cay_ = [k for k in mesh if k.startswith('cay_')]; hoa_ = [k for k in mesh if k.startswith(('bui_', 'hoa_', 'duong_xi', 'bo_cong_anh', 'nam_'))]; vach_ = ['vach_bac', 'go_da', 'day_vach', 'canh_vat', 'la_vat', 'day_trang_tri']
BMA = RES + 'bang_mau.png'; MAT = {'mat_tl': (BMA, [k for k in mesh if k not in tan_ + cay_ + hoa_ + vach_ + list(VUC_) + ['nha_mai']]), 'mat_hoa': (BMA, hoa_), 'mat_vachb': (BMA, vach_), 'mat_cay': (BMA, cay_), 'mat_mai': (BMA, ['nha_mai']), 'mat_tan': (BMA, tan_), 'mat_vuc': (BMA, ['vach_nam']), 'mat_vucla': (BMA, ['day_vuc', 'ngon_cay'])}
TEP = OUT + 'vach_day_leo.tscn'; n = viet_canh(G, 'VachDayLeo', RES + 'nen.png', W0, D0, spawn=SP, gioi_min=(-46.4, -11.4), gioi_max=(46.4, 14.4), quai=True, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=MAT, hop_va_cham={}, den=(), out=TEP)
c = open(TEP, encoding='utf8').read(); ER, SR_, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
for s_, i_ in (('nguoi_cho', 's_nguoi'), ('cong_canh', 's_cong'), ('do_hoa_nhe', 's_nhe'), ('loi_dan', 's_dan'), ('mat_cao', 's_cao'), ('bui_nuoc', 's_bui'), ('tan_cay', 's_tan'), ('leo_vach', 's_leo'), ('day_du', 's_du'), ('hat_bay', 's_hat')): ext('Script', f'res://canh/{s_}.gd', i_)
for k, i_ in (('tia_nang', 'sh_tia'), ('suoi', 'sh_suoi'), ('thac', 'sh_thac'), ('vuc_suong', 'sh_vuc'), ('suong', 'sh_suong')): ext('Shader', f'res://canh/khong_khi/{k}.gdshader', i_)
ext('Shader', 'res://canh/tan_cay.gdshader', 'sh_tan'); ext('Shader', 'res://canh/khong_khi/nen_ke.gdshader', 'sh_nen_ke'); shutil.copy(G + '/canh/hac_vuc/cong_do/suong.png', OUT + 'suong.png')
for k, i_ in (('la_rung', 't_la'), ('do_sau', 't_sau'), ('day_nuoc', 't_day'), ('suong', 't_suong'), ('tich_leo', 't_tich'), ('hat_bay', 't_hat')): ext('Texture2D', RES + k + '.png', i_)
for k in RIENG: ext('ArrayMesh', RES + k + '.obj', 'l_' + k)
sua('mesh = SubResource("mesh_nen")' + NL, 'mesh = ExtResource("l_mat_san")' + NL + 'material_override = SubResource("mat_nen")' + NL)
for k in ('mat_tan', 'mat_mai'): sua(f'id="{k}"]\nshader = ExtResource("sh_vat")', f'id="{k}"]\nshader = ExtResource("sh_tan")')
MS = '0.60, 0.77, 0.73'
for k, s_ in (('mat_vuc', 'sh_vuc'), ('mat_vucla', 'sh_vuc')): sua(f'id="{k}"]\nshader = ExtResource("sh_vat")', f'id="{k}"]\nshader = ExtResource("{s_}")\nshader_parameter/mau_suong = Color({MS}, 1)\nshader_parameter/y_tren = -1.5\nshader_parameter/y_duoi = -13.5\nshader_parameter/day = 0.88')
for k, bk in (('mat_cay', 4.6), ('mat_mai', 1.6), ('mat_tan', 3.6), ('mat_vachb', 1.5), ('mat_hoa', 1.7)): i_ = c.index(f'id="{k}"'); j_ = c.index('ban_kinh = 1.9', i_); c = c[:j_] + f'ban_kinh = {bk}' + c[j_ + 14:]
r2 = lambda x0, x1, z0, z1: f'Rect2({x0:g}, {z0:g}, {x1 - x0:g}, {z1 - z0:g})'
for t_, m_ in (('TanCay', 'mat_tan'), ('MaiNha', 'mat_mai')): N_.append(f'[node name="{t_}" type="Node" parent="." node_paths=PackedStringArray("muc_tieu")]{NL}script = ExtResource("s_tan"){NL}muc_tieu = NodePath("../NhanVat"){NL}vat_lieu = SubResource("{m_}"){NL}' + ('z_mo = -99.0' if m_ == 'mat_tan' else f'chi_trong = {r2(-20.8, -9.9, -10.8, -8.9)}'))
N_.append('[node name="Ranh" type="StaticBody3D" parent="."]')
for i, (w, d, x_, z_, q) in enumerate(RANH): SR_.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, 40, {d:.2f})'); N_.append(f'[node name="Ranh{i}" type="CollisionShape3D" parent="Ranh"]{NL}position = Vector3({x_:.2f}, 6, {z_:.2f}){NL}' + (f'rotation_degrees = Vector3(0, {q:.1f}, 0){NL}' if q else '') + f'shape = SubResource("ranh_{i}")')
# ---- độ cao ----
def cao_(ten, *ds): N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}' + NL.join(ds))
dg = lambda ds: 'da_giac = PackedVector2Array(' + ', '.join(f'{x:.2f}, {z:.2f}' for x, z in ds) + ')'
cao_('GoNha', f'cao = {y0n:g}', f'mat = {r2(-21.4, -9.9, -13.6, -8.75)}')
cao_('BacGo', 'cau = PackedVector3Array(' + ', '.join(f'{v:.2f}' for v in (THANG[0] - .02, y0n, THANG[2], THANG[1] + .1, 0, THANG[2])) + ')', f'cau_rong = {THANG[3] + .1:g}', 'cau_vong = 0.0')
for t_, z0, z1 in (('LongSuoiBac', -6.6, -2.7), ('LongSuoiNam', 2.7, 14.)):                    # lội suối; chỗ đá kê thì đi trên mặt đá
    A = [p for p in SUOI if z0 < p[1] < z1]; cao_(t_, 'cao = -0.24', dg([(x - nua(z) + .3, z) for x, z in A] + [(x + nua(z) - .3, z) for x, z in A[::-1]]))
# ---- nước, vực ----
V2_ = lambda a, b: f'Vector2({a:g}, {b:g})'
def vl(i, sh, uu=0, **k): SR_.append(f'[sub_resource type="ShaderMaterial" id="{i}"]{NL}' + (f'render_priority = {uu}{NL}' if uu else '') + f'shader = ExtResource("sh_{sh}")' + ''.join(f'{NL}shader_parameter/{q} = {v}' for q, v in k.items()))
def luoi_(ten, k, m): N_.append(f'[node name="{ten}" type="MeshInstance3D" parent="."]{NL}cast_shadow = 0{NL}material_override = SubResource("{m}"){NL}mesh = ExtResource("l_{k}")')
vl('m_suoi', 'suoi', anh='ExtResource("t_day")', do_sau='ExtResource("t_sau")', goc=V2_(X0, Z0), rong=V2_(W0, D0), nuoc='Color(0.40, 0.68, 0.66, 1)', sau_tham='Color(0.16, 0.44, 0.48, 1)', toc=.95); vl('m_thac', 'thac', y_tren=-60., y_duoi=-90.); vl('m_thac2', 'thac', mau_suong=f'Color({MS}, 1)', y_tren=-1.8, y_duoi=-13.0, day=.86); vl('m_nen_ke', 'nen_ke', anh='ExtResource("nen")')
luoi_('MatSuoi', 'mat_suoi', 'm_nen_ke'); luoi_('Suoi', 'suoi', 'm_suoi'); luoi_('ThacTren', 'thac_tren', 'm_thac'); luoi_('ThacDuoi', 'thac_duoi', 'm_thac2')
for ten, p, ng, cl, to, dam, gi, sl in (('BuiChan', (XK, .1, ZK + 1.5), 1.1, 1.1, 1.0, .26, 12, 10), ('BuiMep', (10, -.6, ZMV + .9), 1.5, .8, 1.3, .22, 8, 8), ('BuiVuc', (10, -8.5, ZMV + 3.4), 2.4, 1.6, 2.6, .30, 0, 10)): N_.append(f'[node name="{ten}" type="CPUParticles3D" parent="."]{NL}position = Vector3({p[0]:g}, {p[1]:g}, {p[2]:.2f}){NL}script = ExtResource("s_bui"){NL}amount = {sl}{NL}ngang = {ng}{NL}cao_len = {cl}{NL}to = {to}{NL}dam = {dam}{NL}giot = {gi}')
for i, (y, z, w, h, lap, toc, manh) in enumerate(((-6.4, 21, 150, 9, 3, .006, .42), (-9.4, 24, 160, 13, 2.4, -.004, .62), (-12.4, 29, 170, 18, 2, .003, .85))):               # ba lớp sương trong vực, trôi ngược chiều nhau
    vl(f'm_suong{i}', 'suong', 1 + i, anh='ExtResource("t_suong")', lap=V2_(lap, 1), toc=toc, manh=manh, mau='Color(0.80, 0.91, 0.87, 1)'); SR_.append(f'[sub_resource type="QuadMesh" id="q_suong{i}"]{NL}material = SubResource("m_suong{i}"){NL}size = Vector2({w}, {h})'); N_.append(f'[node name="SuongVuc{i}" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, {y}, {z}){NL}rotation_degrees = Vector3(-38, 0, 0){NL}cast_shadow = 0{NL}mesh = SubResource("q_suong{i}")')
CHO_LEO = [(-27.6, 2.), (-32.4, 9.5), (-18.8, 15.), (-38.4, 5.), (28.0, 0.), (21.6, 8.), (34.6, 13.5), (40.2, 4.), (-3.4, 11.)]; N_.append(f'[node name="LeoVach" type="Node3D" parent="."]{NL}script = ExtResource("s_leo"){NL}anh = ExtResource("t_tich"){NL}cho = PackedVector3Array(' + ', '.join(f'{x:g}, {mep_n(x):.2f}, {t:g}' for x, t in CHO_LEO) + ')')
N_.append(f'[node name="DayDu" type="Node3D" parent="."]{NL}position = Vector3(10.1, 0, -4.6){NL}script = ExtResource("s_du"){NL}cao_goc = 12.9{NL}dai = {DDU}{NL}nua = 4.9{NL}luoi = ExtResource("l_day_du"){NL}chat = SubResource("mat_tl")')
for i, (x, z, sl) in enumerate(((-1, 9.8, 16), (17.6, 9.2, 12), (-18.6, 9.4, 6))): N_.append(f'[node name="HatBay{i}" type="CPUParticles3D" parent="."]{NL}position = Vector3({x}, 1.1, {z}){NL}amount = {sl}{NL}script = ExtResource("s_hat"){NL}anh = ExtResource("t_hat")')
# ---- nắng xiên, đèn ----
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_tia"]{NL}shader = ExtResource("sh_tia"){NL}shader_parameter/mau = Color(1, 0.94, 0.66, 1){NL}shader_parameter/manh = 0.2'); SR_.append(f'[sub_resource type="QuadMesh" id="q_tia"]{NL}material = SubResource("m_tia"){NL}size = Vector2(3.4, 20)')
for i, (x_, z_, q_) in enumerate(((-27, 2, 29), (-12, 5, 30), (3, 0, 29), (18, 4, 30), (27, 2, 28), (40, 1, 29))): N_.append(f'[node name="TiaNang{i}" type="MeshInstance3D" parent="."]{NL}position = Vector3({x_}, 6.4, {z_}){NL}rotation_degrees = Vector3(0, 0, {q_}){NL}cast_shadow = 0{NL}mesh = SubResource("q_tia")')
def den(ten, x, y, z, e, r, mau='1, 0.78, 0.45'): N_.append(f'[node name="{ten}" type="OmniLight3D" parent="."]{NL}position = Vector3({x:.2f}, {y:.2f}, {z:.2f}){NL}light_color = Color({mau}, 1){NL}light_energy = {e}{NL}omni_range = {r}')
den('DenNha', XN + .4, y0n + 2.2, -9.0, 1.3, 7.0); den('DenNam', -44.4, 1.3, -5.2, .9, 5.0, '0.4, 0.95, 1'); den('DenNam2', -45, 1.3, 8.6, .8, 4.6, '0.4, 0.95, 1')
N_.append(f'[node name="LoiDan" type="Node" parent="."]{NL}script = ExtResource("s_dan"){NL}chu = "Vách Dây Leo. Người ở đây đi đâu cũng bám dây, ít khi chạm đất."')
# ---- người ----
NGUOI = [('VLBenDay', 'ben_day', (-7.2, 0, -6.4), 'rieng = 0.55\nhuong_dung = "xuong"\nnhip = 7.0'), ('VLCungThu', 'cung_thu', (-16.6, 0, 9.6), 'rieng = 0.0\nhuong_dung = "xuong"')]
for ten, a_, cho, them in NGUOI:
    ext('Texture2D', f'res://canh/nguoi/{a_}.png', f'n_{a_}'); ext('Texture2D', f'res://canh/nguoi/{a_}_khoi.png', f'k_{a_}'); N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_nguoi"){NL}position = Vector3({cho[0]:g}, {cho[1]:g}, {cho[2]:g}){NL}anh = ExtResource("n_{a_}"){NL}khoi = ExtResource("k_{a_}"){NL}{them}')
# ---- cổng ----
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, x_, z_, w, d, kh in (('Dong', 46.0, -1.4, 1.4, 6.0, f'toi = "res://canh/moc/thien_nien_lam/thien_nien_lam.tscn"{NL}cong_den = "Tay"{NL}vao = Vector3(-4.0, 0, 0){NL}huong_vao = "trai"'), ('Tay', -46.0, 1.4, 1.4, 6.0, f'khoa = "Đường sang Linh Mộc Cấm Địa chưa mở."{NL}vao = Vector3(4.0, 0, 0){NL}huong_vao = "phai"')):
    SR_.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 40, {d})'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_:g}, 0, {z_:g}){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{kh}'); N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 0.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR_) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
BM = [(-1.0, 1.3, 8.8), (17.8, 1.2, 8.0), (-22.8, 1.2, -6.6), (2.0, 1.2, -8.4), (38.8, 1.2, 9.0)]
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.45, 0.58, 0.55, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.72, 0.82, 0.66, 1)'), ('light_color = Color(1, 0.92, 0.78, 1)', 'light_color = Color(1, 0.92, 0.72, 1)'),
               ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 60.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 74.0'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.03'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\nanh_hoa = ExtResource("t_la")\ncay_roi = PackedStringArray("tan_")\ncho_buom = PackedVector3Array(' + ', '.join(f'{v:g}' for b in BM for v in b) + ')\n\n[node name="ChienDau"'),
               ('vat_lieu = SubResource("mat_khoi")', f'vat_lieu = SubResource("mat_khoi")\nngo_z = Vector4(-7, 11, -4.6, 1.6)\nvung_lui = {r2(-47, 47, -12, 15)}\nlui_them = 1.12\nmep_x = Vector2(-37, 39)')): sua(a_, b_)
for k in ('duong_xi_nho', 'bui_la_nho', 'bo_cong_anh', 'ngon_cay', 'day_vuc', 'vach_nam', 'da_ke'): c = c.replace(f'mesh = ExtResource("m_{k}")' + NL, f'mesh = ExtResource("m_{k}")' + NL + 'cast_shadow = 0' + NL)
open(TEP, 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat; atlas', at.cur, 'ranh', len(RANH), 'tam giac', sum(len(MH[p[0]].v) // 3 for p in P))
from collections import Counter
print(sorted(((v * len(MH[k].v) // 3000, k, v) for k, v in Counter(p[0] for p in P).items()), reverse=True)[:14])
