# Phần cuối của tools/tho_pho_bac.py (chạy từ tệp đó): đặt vật, va chạm, người, gió, cổng.
P = []
def add(k, x, z, y=0., q=0.): P.append((k, x, y, z, q))
for k in ('mat_doi', 'bo_dat', 'ruong_ke', 'bo_ruong', 'mat_tuong', 'tuong_thanh', 'bac_da', 'cong_da', 'mai_cong', 'cot_vach'): add(k, 0, 0)
HANG = [(-34, V1, 0), (-1.6, V1, 0), (32.4, V2, Y1), (-34, V3, Y2), (-3.4, V3, Y2), (37, V3, Y2)]; HANG_N = [(51., V1, 0), (-52., V2, Y1), (53., V3, Y2), (-54., V1, 0)]      # bốn nhà ngoài mép để phố không cụt
for x, z, y in HANG + HANG_N: add('nha_hang', x, z + 1.4, y)
for x, z, y in ((-34., 5.2, Y1), (-1.6, 5.2, Y1), (32.4, -12.8, Y2)): add('ong_khoi', x, z, y)
QM, QT, LR, XD, COI = (-15.2, V3), (10.6, V3), (7., V2), (-17., V1), (20.4, -6.2)
add('quan_mi', *QM, Y2); add('mai_mi', *QM, Y2); add('noi_mi', -18.5, -21.95, Y2); add('ban_mi', -11.9, -22.3, Y2); add('ghe_bang', -12.2, -21.15, Y2)
add('quan_tro', *QT, Y2); add('mai_tro', *QT, Y2); add('lo_ren', *LR, Y1); add('mai_ren', *LR, Y1); add('de', 8.15, -4.05, Y1); add('thung_nuoc', 10.4, -5.0, Y1); add('gia_riu', 13.9, -8.2, Y1)
add('xuong_dan', *XD); add('mai_dan', *XD); add('gia_than_dan', -19.4, 12.9); add('ban_dan', -14.2, 13.5); add('dam_go', -14.2, 14.1); add('chong_van', -26.0, 10.6); add('xe_ke', -13.6, 20.9)
add('coi_de', *COI, Y1); add('bon_cay', -11., -6., Y1); add('tao_tau', -11., -6., Y1 + HB_ - .2)
add('bao_ke', -35.4, -7.7, Y1); add('gio_tao', -15.7, -4.3, Y1); add('gio_ke', 24.6, -8.3, Y1); add('gio_ke', 17.0, -8.6, Y1); add('gio_tao', 1.9, 9.7, 0); add('thung_go', 7.6, 9.6, 0);
for x, z, y in ((-30.9, V1 + 1.5, 0), (-37.0, V1 + 1.4, 0), (29.2, V2 + 1.6, Y1), (-30.8, V3 + 1.5, Y2), (-.2, V3 + 1.5, Y2), (33.8, V3 + 1.5, Y2), (-22.3, V3 + 1.6, Y2), (-10.8, V1 + 1.4, 0)): add('chum', x, z, y)
for x, z, y, k in ((-38.3, V1, 0, 'day_tao'), (-29.2, V1, 0, 'day_ke'), (-8.9, V1, 0, 'day_ke'), (3.3, V1, 0, 'day_tao'), (12.0, V1, 0, 'day_ke'), (31.6, V1, 0, 'day_ke'), (37.4, V1, 0, 'day_tao'),
                   (-38.7, V2, Y1, 'day_tao'), (-34.6, V2, Y1, 'day_ke'), (-17.0, V2, Y1, 'day_tao'), (-4.4, V2, Y1, 'day_tao'), (1.0, V2, Y1, 'day_ke'), (22.6, V2, Y1, 'day_ke'), (28.2, V2, Y1, 'day_tao'), (36.9, V2, Y1, 'day_ke'),
                   (-38.2, V3, Y2, 'day_ke'), (-29.4, V3, Y2, 'day_tao'), (1.0, V3, Y2, 'day_tao'), (32.0, V3, Y2, 'day_ke'), (41.6, V3, Y2, 'day_tao')): add(k, x, z + .72, y)
for x, z, y, k in ((-24.6, V1, Y1, 'day_leo'), (6.6, V1, Y1, 'day_leo_n'), (15.4, V1, Y1, 'day_leo'), (35.0, V1, Y1, 'day_leo_n'), (-44.6, V1, Y1, 'day_leo'), (45.6, V1, Y1, 'day_leo'), (-31.0, V2, Y2, 'day_leo_n'), (-6.9, V2, Y2, 'day_leo'), (17.6, V2, Y2, 'day_leo'), (40.4, V2, Y2, 'day_leo_n'), (-46., V2, Y2, 'day_leo'),
                   (-25.6, V3, Y3, 'day_leo'), (-7.7, V3, Y3, 'day_leo_n'), (2.8, V3, Y3, 'day_leo_n'), (45., V3, Y3, 'day_leo'), (-43.4, V3, Y3, 'day_leo_n')): add(k, x, z + .30, y)
for i, (x, z0, z1, y) in enumerate(BT):
    for e in (-1, 1): add('den_da', x + e * 5.75, z0 + .75 if i < 2 else z0 - .1, y) if i else add('den_doi', x + e * 6.4, z0 - .9, y); add('den_da', x + e * 5.75, z1 + .6 if i < 2 else z1 + .9, y + HT)
for x, z, y in ((-8.8, 32.3, 0), (8.8, 32.3, 0), (33.0, -22.6, Y2), (-17.4, 5.5, Y1), (16.6, 5.5, Y1), (-39.4, -21.0, Y2)): add('co_ke', x, z, y)
for k, x, z, y in (('trac_bach', -41., -24., Y2), ('trac_bach', -41.6, -13., Y2), ('trac_bach', 41.6, -22.4, Y2), ('trac_bach', -41.4, 11.4, 0), ('trac_bach', 41.2, 11.4, 0), ('trac_bach_n', 38.6, 24., 0), ('trac_bach_n', -14.4, 32.6, 0), ('trac_bach_n', 14.4, 32.6, 0), ('trac_bach', 19.0, -29.4, Y3), ('trac_bach', 31.2, -29.4, Y3), ('trac_bach_n', 19.4, -39.6, Y3), ('trac_bach', 31.0, -39.4, Y3),
                   ('cay_hong', 39., -12.6, Y2), ('cay_hong', -36., 22., 0), ('cay_hong_n', 48., -6., Y1), ('cay_hong_n', 47., 18., 0), ('cay_hong_n', -50., 15., 0), ('cay_hong', -48., -22., Y2), ('cay_hong', 56., -16.4, Y2), ('trac_bach', -47., -5.6, Y1), ('trac_bach_n', 55., -7., Y1), ('trac_bach', -56., -8., Y1), ('trac_bach', 50.6, -23., Y2), ('trac_bach', -57., -20., Y2), ('trac_bach', 54., 13., 0), ('trac_bach_n', -57., 22., 0), ('trac_bach', -46.6, 26., 0),
                   ('trac_bach', -46., -44.6, Y4), ('trac_bach_n', -20., -44.4, Y4), ('trac_bach', 4., -45., Y4), ('trac_bach_n', 44., -44.8, Y4), ('cay_hong', -33., -45.2, Y4), ('cay_hong_n', 11.6, -45.2, Y4), ('cay_hong', 38., -45.2, Y4), ('trac_bach', 58., -45., Y4), ('trac_bach', 19.2, -48.6, Y4), ('trac_bach', 30.8, -48.6, Y4), ('trac_bach', -60., -44.8, Y4),
                   ('bui_cam', -39., 5.8, Y1), ('bui_cam_n', -8.2, 6.2, Y1), ('bui_cam', 12.6, 6.3, Y1), ('bui_cam_n', 38., 6.2, Y1), ('bui_cam', -14., -11.7, Y2), ('bui_cam_n', 7.6, -11.6, Y2), ('bui_cam', 22.4, -11.8, Y2), ('bui_cam', -28., 25., 0), ('bui_cam_n', -15., 25.2, 0), ('bui_cam', 14.6, 25., 0), ('bui_cam_n', 30., 25.2, 0), ('bui_cam_n', -37.4, -23.6, Y2), ('bui_cam', 34.2, 13.6, 0), ('bui_cam', -39.4, 18.2, 0),
                   ('co_lau', -43.4, 23., 0), ('co_lau_n', -41.2, 24.2, 0), ('co_lau', 42.8, 21.4, 0), ('co_lau_n', 41.6, 25., 0), ('co_lau', -21.4, 32.8, 0), ('co_lau_n', -23.2, 33.6, 0), ('co_lau', 22., 33., 0), ('co_lau_n', 24., 33.8, 0), ('co_lau', -36., 33.2, 0), ('co_lau', 37., 33.2, 0), ('co_lau', 14.6, -29.0, Y3), ('co_lau_n', 35.4, -28.8, Y3), ('co_lau', -43.8, 5.6, Y1), ('co_lau_n', 43.4, 6.0, Y1), ('co_lau', -43.4, -12.4, Y2), ('co_lau', 34.4, -12.0, Y2),
                   ('co_kho', -20.2, 24.8, 0), ('co_kho_n', 24.4, 25.4, 0), ('co_kho', 36., 16.8, 0), ('co_kho_n', -43., 16.4, 0), ('co_kho', 10., 23.8, 0), ('co_kho_n', -9.6, 24.6, 0), ('co_kho', -31.4, 25.2, 0), ('co_kho', -12.2, 33.4, 0), ('co_kho_n', 11.8, 33.6, 0), ('co_kho', 30.6, 33.0, 0), ('co_kho_n', -30., 33.0, 0),
                   ('da_nho', -43.4, 13.4, 0), ('da_to_n', 43.2, 14.8, 0), ('da_nho', 27.4, 32.8, 0), ('da_nho', -26.8, 32.6, 0), ('da_nho', 43.0, -7.4, Y1), ('da_nho', -43.4, -9.0 + 1.6, Y1), ('da_nho', 43.4, -24.4, Y2)): add(k, x, z, y)
g = np.random.default_rng(21)
for zv, y, bt in ((V1, Y1, BT[0]), (V2, Y2, BT[1]), (V3, Y3, BT[2])):                         # túm cỏ rủ trên mép vách, thưa dày không đều
    x = -62.
    while x < 62:
        x += float(g.choice((1.5, 4.2, 6.6, 9.5))) * g.uniform(.8, 1.2)
        if abs(x - bt[0]) > 6.6 and all(abs(x - q[1]) > 2 or abs(zv - q[3]) > 3 for q in P if q[0].startswith(('bui_', 'co_lau', 'co_ke', 'ong_khoi'))): add(('co_kho', 'co_kho_n', 'co_kho_n', 'co_lau_n')[int(g.integers(4))], x, zv + .15 - g.uniform(.3, 1.0), y - .06)
    for _ in range(11):                                                                    # cỏ khô chân vách
        x = float(g.uniform(-60, 60)); (abs(x - bt[0]) > 6.4 and all(abs(x - a) > 3.2 for a, z, _ in HANG if z == zv) and not any(a < x < b for a, b in {V1: ((-23, -11),), V2: ((2, 12), (17, 24), (-29, -19)), V3: ((-22, -8), (2.5, 18.6))}[zv])) and add('co_kho_n', x, zv + float(g.uniform(.8, 1.3)), y - HT)
moc('dat'); dung = {p[0] for p in P} | {'mat_san', 'coi_tren'}
for k in list(MH): MH[k].save(OUT + f'{k}.obj') if k in dung else MH.pop(k)
at.im.save(OUT + 'bang_mau.png'); at2.im.save(OUT + 'bang_san.png'); san_ = ['mat_doi', 'mat_tuong']; mesh = {k: RES + f'{k}.obj' for k in MH if k != 'coi_tren'}
HV = dict(nha_hang=[(5.1, 1.7, 0, -.75)], ong_khoi=[(1.5, 1.5, 0, 0)], quan_mi=[(11.9, 4.5, 0, 2.25)], noi_mi=[(2.2, 2.1, 0, 0)], ban_mi=[(4.3, 1.4, 0, 0)], ghe_bang=[(2.6, .6, 0, 0)], gia_than_dan=[(5.6, 1.4, 0, .15)], chong_van=[(4.6, 1.8, 0, 0)], xe_ke=[(4.2, 1.5, 0, 0)], quan_tro=[(13.2, 5.4, 0, 2.7)], lo_ren=[(8.3, 4.2, 0, 2.1)], de=[(.9, .7, 0, 0)], thung_nuoc=[(1.1, 1.0, 0, 0)], gia_riu=[(3.9, 1.3, 0, .1)], xuong_dan=[(10.3, 4.2, 0, 2.1)], ban_dan=[(4.6, 1.3, 0, 0)], coi_de=[(2.9, 2.9, 0, 0)],
          bon_cay=[(5.6, 3.6, 0, 0), (3.8, 5.4, 0, 0)], bao_ke=[(5.0, 2.4, 0, .1)], gio_tao=[(2.3, 1.2, .5, .1)], gio_ke=[(1.2, 1.1, 0, 0)], thung_go=[(2.5, 1.1, .6, 0)], chum=[(1.1, 1.0, 0, 0)], den_da=[(.9, .9, 0, 0)], den_doi=[(1.0, 1.0, 0, 0)], co_ke=[(1.0, 1.0, 0, 0)], cay_hong=[(1.5, 1.2, 0, 0)], cay_hong_n=[(1.5, 1.2, 0, 0)], trac_bach=[(1.0, .9, 0, 0)], trac_bach_n=[(.9, .8, 0, 0)], da_to_n=[(3.6, 2.2, -.2, .2)], da_nho=[(1.5, 1.1, .2, .1)], bui_cam=[(1.4, .8, 0, 0)], bui_cam_n=[(1.0, .7, 0, 0)])
SP = (0., 33.); cay_ = [k for k in MH if k.startswith(('cay_', 'trac_', 'tao_', 'co_lau', 'co_kho', 'bui_', 'ruong', 'day_'))]; mai_ = ['mai_cong', 'mai_mi', 'mai_tro', 'mai_ren', 'mai_dan']; tuong_ = ['tuong_thanh', 'cong_da', 'bo_dat', 'cot_vach', 'quan_mi', 'quan_tro', 'lo_ren', 'xuong_dan']
MAT = {'mat_cc': (RES + 'bang_mau.png', [k for k in MH if k not in cay_ + mai_ + tuong_ + san_ + ['mat_san']]), 'mat_bs': (RES + 'bang_san.png', san_), 'mat_cay': (RES + 'bang_mau.png', cay_), 'mat_cg': (RES + 'bang_mau.png', tuong_), 'mat_mai': (RES + 'bang_mau.png', mai_)}
TEP = OUT + 'pho_bac_thang.tscn'; n = viet_canh(G, 'PhoBacThang', RES + 'nen.png', W0, D0, spawn=SP, gioi_min=(-43.4, -30.4), gioi_max=(43.4, 41.6), quai=False, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=MAT, hop_va_cham=HV, den=(), out=TEP)

# ======================== cảnh ========================
c = open(TEP, encoding='utf8').read(); ER, SR_, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
for s_, i_ in (('nguoi_cho', 's_nguoi'), ('cong_canh', 's_cong'), ('do_hoa_nhe', 's_nhe'), ('loi_dan', 's_dan'), ('mat_cao', 's_cao'), ('gio_bien', 's_gio'), ('gio_cat', 's_cat'), ('hoi_nong', 's_hoi'), ('lua_chay', 's_lua'), ('hieu_ung_ren', 's_ren'), ('hinh_dong', 's_dong'), ('coi_xay', 's_coi')): ext('Script', f'res://canh/{s_}.gd', i_)
ext('ArrayMesh', RES + 'mat_san.obj', 'm_nen'); ext('ArrayMesh', RES + 'coi_tren.obj', 'm_coi'); ext('Shader', 'res://canh/khong_khi/vet_gio.gdshader', 'sh_vet'); la_ho_duong(OUT + 'la_vang.png'); ext('Texture2D', RES + 'la_vang.png', 't_la'); ext('Texture2D', 'res://canh/hoa/pho_da_do/lac_da.png', 't_lac')
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
for k, bk in (('mat_cg', 2.6), ('mat_cay', 3.4), ('mat_mai', 4.6)): i_ = c.index(f'id="{k}"'); j_ = c.index('ban_kinh = 1.9', i_); c = c[:j_] + f'ban_kinh = {bk}' + c[j_ + 14:]
RANH = []
def R2(x0, x1, z0, z1, q=0.): RANH.append((x1 - x0, z1 - z0, (x0 + x1) / 2, (z0 + z1) / 2, q))
for e in (-1, 1):
    R2(*sorted((e * 60, e * (RO - .05))), WZ0 - .4, WZ1 + .5); R2(*sorted((e * (RO - .05), e * (CGX + .3))), ZC0 - .25, ZC1 + .3)      # tường thành, hai trụ cổng
    for x, z0, z1, _ in BT: R2(*sorted((x + e * (BX - .02), x + e * (BX + .84))), z1 - .7, z0 + .9)
    R2(*sorted((e * 3.58, e * 4.44)), ZNB - .3, ZNB + LNB)
for a, b in BO + [(a, b) for i, ks in RIA if i == 0 for a, b in zip(ks, ks[1:])]:            # mép vách, mép ruộng ngoài thành
    if max(a[0], b[0]) < -46 or min(a[0], b[0]) > 46: continue
    RANH.append((math.hypot(b[0] - a[0], b[1] - a[1]) + .5, 1.0, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, -math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))))
N_.append('[node name="Ranh" type="StaticBody3D" parent="."]')
for i, (w, d, x_, z_, q) in enumerate(RANH): SR_.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, 40, {d:.2f})'); N_.append(f'[node name="Ranh{i}" type="CollisionShape3D" parent="Ranh"]{NL}position = Vector3({x_:.2f}, 6, {z_:.2f}){NL}' + (f'rotation_degrees = Vector3(0, {q:.2f}, 0){NL}' if q else '') + f'shape = SubResource("ranh_{i}")')
r2 = lambda x0, x1, z0, z1: f'Rect2({x0:g}, {z0:g}, {x1 - x0:g}, {z1 - z0:g})'
def mat_cao(ten, cao, mat, bac=()): N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}cao = {cao:g}{NL}' + (f'mat = {r2(*mat)}{NL}' if mat else '') + (f'bac = Array[Rect2]([{", ".join(r2(*b[:4]) for b in bac)}]){NL}phia_thap = PackedStringArray({", ".join(chr(34) + b[4] + chr(34) for b in bac)})' if bac else ''))
def mat_da(ten, cao, ds): N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}cao = {cao:g}{NL}da_giac = PackedVector2Array({", ".join(f"{x:.2f}, {z:.2f}" for x, z in ds)})')
XA_ = (0, .01, -99, -98.9)
for i, (zv, (x, z0, z1, y)) in enumerate(zip((V1, V2, V3), BT)):                             # ba tầng khoét chỗ bậc; dốc bậc kéo dài xuống dưới mặt sân cho khớp độ cao
    mat_da(f'MatTang{i + 1}', y + HT, [(-68, -60), (-68, zv), (x - KH_, zv), (x - KH_, z1), (x + KH_, z1), (x + KH_, zv), (68, zv), (68, -60)]); mat_cao(f'MatBac{i + 1}', y + HT, XA_, [(x - BX - .1, x + BX + .1, z1 - .02, z1 + (z0 - z1) * (y + HT) / HT, 'nam')])
mat_cao('MatBacNam', -HNB, XA_, [(-3.7, 3.7, ZNB, ZNB + LNB, 'bac')])
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_vet"]{NL}shader = ExtResource("sh_vet"){NL}shader_parameter/mau = Vector3(1.0, 0.94, 0.78)'); N_.append(f'[node name="Gio" type="Node3D" parent="."]{NL}script = ExtResource("s_gio"){NL}chat = SubResource("m_vet")'); N_.append(f'[node name="GioCat" type="Node3D" parent="."]{NL}script = ExtResource("s_cat"){NL}theo_cao = true')
def hu(ten, x, y, z, s, **k): N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}position = Vector3({x:.2f}, {y:.2f}, {z:.2f}){NL}script = ExtResource("{s}")' + ''.join(f'{NL}{a} = {b}' for a, b in k.items()))
for i, (x, z, y) in enumerate(((-34., 5.2, Y1), (-1.6, 5.2, Y1), (32.4, -12.8, Y2))): hu(f'KhoiNha{i}', x, y + 1.8, z, 's_ren', kieu='"khoi"', co=.42)
hu('KhoiLo', LR[0] - 1.7, Y1 + 6.3, LR[1] + 1.5, 's_ren', kieu='"khoi"', co=.6); hu('LuaLo', LR[0] - 1.7, Y1 + .95, LR[1] + 2.95, 's_lua', co=.62, nang_den=1.9, tam_den=4.6); hu('LuaBep', -18.5, Y2 + .24, -21.0, 's_lua', co=.34, nang_den=.9, tam_den=3.2)
hu('HoiMi', -18.5, Y2 + 1.95, -21.9, 's_hoi', co=.85); hu('HoiMi2', -18.2, Y2 + 2.05, -22.1, 's_hoi', co=.6); hu('HoiXung', -10.45, Y2 + 1.9, -22.3, 's_hoi', co=.45); hu('HoiToi', 10.4, Y1 + .95, -5.0, 's_ren', kieu='"hoi"', co=.6)
hu('TiaRen', 8.15, Y1 + 1.05, -3.8, 's_ren', kieu='"tia"', theo='NodePath("../ThoRenRiu")')
N_.append(f'[node name="LacDaKhach" type="Node3D" parent="."]{NL}position = Vector3(-40.2, {Y1:g}, -5.0){NL}script = ExtResource("s_dong"){NL}anh = ExtResource("t_lac"){NL}so_khung = 8{NL}fps = 3.5{NL}ti = 0.62{NL}bong = true')
# ---- người ----
DX = 'huong_dung = "xuong"'; RG = lambda v, n_, them='': f'rieng = {v}\n{DX}\nnhip = {n_}' + them; CK = lambda h, t, n_, lat=0: f'huong_dung = "{h}"\nnhip = {n_}\nchu_ky = {t}' + ('\nlat_viec = true' if lat else '')
VONG_ = [(COI[0] + 2.55 * math.cos(2 * math.pi * i / 16), COI[1] + 2.55 * math.sin(2 * math.pi * i / 16)) for i in range(16)]
NGUOI = [('CoBanMi', 'co_ban_mi', (-15.3, Y2, -21.4), RG(.55, 5.0)), ('ThoRenRiu', 'tho_ren_riu', (9.0, Y1, -4.2), RG(.62, 7.0)), ('ThoLamDan', 'tho_dan', (-9.8, 0, 11.6), RG(.5, 3.5)), ('NguoiXayKe', 'xay_ke', VONG_, 'toc = 1.05\nhay_dung = 0.0'),
         ('LinhCongDa', 'linh_thach_son', (6.4, 0, 33.2), RG(.25, 5.0)), ('LinhLenCung', 'linh_thach_son', (32.4, Y2, -19.8), RG(.25, 5.0)), ('KhachMuaKe', 'dat_lac_da', (-32.2, Y1, -5.4), 'rieng = 0.0\nhuong_dung = "trai"'),
         ('PhuGanhPho', 'phu_ganh', [(-36., 1.2, 3., 'len'), (-14., 1.6, 0, ''), (4.6, .2, 2.5, 'len'), (28., 1.2, 0, ''), (38., 1.0, 3., 'xuong'), (28., 2.2, 0, ''), (-14., 2.2, 0, '')], 'toc = 1.35')]
def v3(ds): return 'PackedVector3Array(' + ', '.join(f'{x:.3g}, 0, {z:.3g}' for x, z in ds) + ')'
for ten, a_, cho, them in NGUOI:
    if not any(f'"n_{a_}"' in e for e in ER): ext('Texture2D', f'res://canh/nguoi/{a_}.png', f'n_{a_}'); ext('Texture2D', f'res://canh/nguoi/{a_}_khoi.png', f'k_{a_}')
    if isinstance(cho, tuple): vt_ = f'position = Vector3({cho[0]:.2f}, {cho[1]:.2f}, {cho[2]:.2f}){NL}'
    elif len(cho[0]) == 2: vt_ = f'duong = {v3(cho)}{NL}'
    else: vt_ = f'duong = {v3([d[:2] for d in cho])}{NL}dung_tai = PackedFloat32Array({", ".join(str(d[2]) for d in cho)}){NL}nhin_tai = PackedStringArray({", ".join(chr(34) + d[3] + chr(34) for d in cho)}){NL}'
    N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_nguoi"){NL}{vt_}anh = ExtResource("n_{a_}"){NL}khoi = ExtResource("k_{a_}"){NL}{them}')
N_.append(f'[node name="CoiXay" type="Node3D" parent="." node_paths=PackedStringArray("tho")]{NL}position = Vector3({COI[0]:g}, {Y1:g}, {COI[1]:g}){NL}script = ExtResource("s_coi"){NL}tho = NodePath("../NguoiXayKe")'); N_.append(f'[node name="Hinh" type="MeshInstance3D" parent="CoiXay"]{NL}material_override = SubResource("mat_cc"){NL}mesh = ExtResource("m_coi")')
N_.append(f'[node name="LoiDan" type="Node" parent="."]{NL}script = ExtResource("s_dan"){NL}chu = "Phố Bậc Thang. Sân nhà trên là mái nhà dưới, nên ở đây ai cũng bước nhẹ chân."')
# ---- cổng ----
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, x_, z_, w, d, kh, them in (('Nam', 0., 40.6, 7.0, 1.2, 'toi = "res://canh/tho/dai_tuyen_tho/dai_tuyen_tho.tscn"\ncong_den = "Bac"', 'vao = Vector3(0, 0, -3.4)\nhuong_vao = "len"'), ('Bac', 25., -29.2, 8.0, 1.2, 'toi = "res://canh/tho/hoang_tho_cung/hoang_tho_cung.tscn"\ncong_den = "Nam"', 'vao = Vector3(0, 0, 3.4)\nhuong_vao = "xuong"'), ('Dong', 43.2, .4, 1.0, 6.6, 'toi = "res://canh/tho/cho_gom/cho_gom.tscn"\ncong_den = "Tay"', 'vao = Vector3(-4, 0, 0)\nhuong_vao = "trai"'), ('Tay', -43.2, .4, 1.0, 6.6, 'khoa = "Đường sang Làng Nông Trại chưa mở."', 'vao = Vector3(4, 0, 0)\nhuong_vao = "phai"')):
    SR_.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 40, {d})'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_:g}, 0, {z_:g}){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{kh}{NL}{them}'); N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 0.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR_) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.80, 0.66, 0.46, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.95, 0.84, 0.64, 1)'), ('light_color = Color(1, 0.92, 0.78, 1)', 'light_color = Color(1, 0.92, 0.76, 1)'),
               ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 62.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 80.0'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.03'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\nanh_hoa = ExtResource("t_la")\ncay_roi = PackedStringArray("tao_tau", "cay_hong")\nco_buom = false\n\n[node name="ChienDau"')): sua(a_, b_)
sua('mesh = SubResource("mesh_nen")' + NL, 'mesh = ExtResource("m_nen")' + NL + 'material_override = SubResource("mat_nen")' + NL + 'cast_shadow = 0' + NL)      # mặt sân tầng dưới khoét chỗ bậc nam và ruộng
for k in ('ruong_ke', 'mat_tuong', 'mat_doi', 'co_kho', 'co_kho_n', 'dam_go', 'co_lau', 'co_lau_n', 'day_leo', 'day_leo_n', 'bo_ruong'): sua(f'mesh = ExtResource("m_{k}")' + NL, f'mesh = ExtResource("m_{k}")' + NL + 'cast_shadow = 0' + NL, -1)
open(TEP, 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat; atlas', at.cur, at2.cur, 'ranh', len(RANH), 'nguoi', len(NGUOI), 'tam giac', sum(len(MH[p[0]].v) // 3 for p in P), {k: len(m.v) // 3 for k, m in MH.items() if len(m.v) > 6000})
