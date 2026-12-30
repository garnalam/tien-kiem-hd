# Phần cuối của tools/tho_thach_son.py (chạy từ tệp đó): đặt vật, va chạm, người, gió, cổng.
P = []
def add(k, x, z, y=0., q=0.): P.append((k, x, y, z, q))
def adt(k, s, t, y=0., q=0.): add(k, *tg(s, t), y, q)                                        # đặt theo trục Trường Thành
for k in ('mat_doi', 'bo_dat', 'ruong_ke', 'bo_ruong', 'mat_tuong', 'tuong_thanh', 'bac_tuong', 'thap_canh', 'mai_thap', 'bac_lon', 'bac_rung', 'san_nha', 'nha_chinh', 'mai_nha', 'cua_hem'): add(k, 0, 0)
ZH = -5.5
for x in HANG: add('nha_hang', x, ZH)
DX_, DZ_ = 8.3, 16.0; add('da_bo_doi', DX_, DZ_); add('da_vun', 13.4, 16.6)
add('gia_riu', -33.5, 10.); add('gia_da', -19.7, 10.); add('da_tap', -15.4, 11.0); add('thot', -33.4, 17.4); add('thot_n', -28.4, 18.6); add('dong_cui', -23.8, 19.4); add('ban_an', -5.7, 17.2); add('ghe_dai', -5.7, 19.3)
for x, z in ((-16.2, -5.5), (-15.2, -5.2), (-25.2, -5.4), (16.0, -5.5), (25.2, -5.4), (26.2, -5.6)): add('chum', x, z)
for x, z, y in ((-6.4, -15.6, HT), (6.4, -15.6, HT), (-40., -3., 0), (-34.2, -3.0, 0), (40., -4.4, 0)): add('co_riu', x, z, y)
adt('co_riu', 4.6, -5.6); adt('den_doi', 18.4, -9.6); add('den_doi', -7.2, -2.4); add('den_doi', 7.2, -2.4)
CAYV = [('trac_bach', -12.4, -23., HT), ('trac_bach', 12.4, -23.6, HT), ('trac_bach', -41., -13.4, HT), ('trac_bach', 36.6, -13.6, HT), ('trac_bach_n', 39.8, -14.6, HT), ('trac_bach', -41.8, 14.6, 0), ('trac_bach_n', -47., -10.4, HT), ('trac_bach', 47., -10.8, HT), ('trac_bach_n', 53., -14., HT), ('trac_bach', -52., -15., HT), ('trac_bach_n', -49.6, 12.6, 0), ('trac_bach', -54., -4.6, 0),
        ('cay_hong', -26.6, -20.4, HT), ('cay_hong_n', 30., -21.4, HT), ('cay_hong', -39., 21.4, 0), ('cay_hong_n', 46.8, 13.4, .8), ('cay_hong_n', -54., 18., 0), ('cay_hong', 52., -18., HT), ('trac_bach', 55.2, 13.6, .8), ('trac_bach_n', 61., 14.2, .8)]
for k, x, z, y in CAYV: add(k, x, z, y)
def do_cao_rung(x, z): return Y3 if z < -47.6 else Y2 if z < (-39.8 if x < BXR[0] else -38.6) else Y1
g = np.random.default_rng(21); THONG = [(-41, -29), (-35.4, -31.6), (-47.6, -28), (-30, -33.6), (-24.4, -33), (-18.6, -34), (-12.4, -34.6), (-6.4, -33.8), (.2, -35), (6.4, -33.8), (11.4, -35.4), (25.6, -33.4), (31.4, -30.6), (36.8, -31.6), (42.4, -30.6), (48.4, -30), (28.6, -36.6), (40, -35.4), (-53.6, -27.4), (-60, -26.6), (54.6, -29.4), (60.6, -28.4), (-26.6, -37), (-38.8, -35.4)]
THONG += [(x + g.uniform(-1.2, 1.2), z + g.uniform(-1.0, 1.0)) for z, x0 in ((-42.4, -60.), (-49.6, -57.)) for x in np.arange(x0, 62, 6.6) if not (z > -44 and 12.6 < x < 23.4)]
for _ in range(900):                                                                        # lấp cho rừng rậm, cây không chen gốc vào nhau
    x, z = g.uniform(-62, 62), g.uniform(-50, -31.5)
    if len(THONG) < 84 and not 12.0 < x < 24.0 and z < np.interp(x, (-62, -44, -36, -25, -14, 14, 25, 34, 62), (-25, -26.6, -28, -32.6, -34, -34, -32.6, -29, -28)) and all(math.hypot(x - a, (z - b) * 1.25) > 4.1 for a, b in THONG): THONG.append((x, z))
THONG += [(15.0, -49.8), (21.2, -49.2), (18.2, -52.6), (11.6, -52.4), (25., -52.8)]
for i, (x, z) in enumerate(THONG): add(('thong_r', 'thong_rn', 'thong_rl')[int(g.integers(3))] if z < -36 else ('thong_r', 'thong_rl', 'thong_rn', 'thong_r')[i % 4], x, z, do_cao_rung(x, z) - .05)
MEP = ZV + .15                                                                              # cỏ, bụi dọc mép vách trên và chân vách
for k, x, z, y in (('co_lau', -20., -26., HT), ('co_lau', 22.4, -25.6, HT), ('co_lau_n', 34., -17.4, HT), ('co_lau', -33., -22., HT), ('co_lau_n', .6, 32.8, 0), ('co_lau', 7.0, 33.8, 0), ('co_lau_n', -2.2, 31.8, 0), ('co_lau', 11.8, 33.6, 0), ('co_lau_n', -27.4, 22.4, 0), ('co_lau', 38.4, 10.6, .8), ('co_lau', 32.2, 14.4, .8), ('co_lau_n', 35.4, 17.0, .8), ('co_lau', 47., 9.6, .8), ('co_lau_n', -38., -15.6, HT), ('co_lau_n', 27.6, -26.6, HT), ('co_lau', -16., -28.4, HT), ('co_lau_n', 43.6, -20., HT), ('co_lau', -45., -19., HT), ('co_lau_n', -43.6, 9.6, 0), ('co_lau', -34.6, 28.0, YR[0]), ('co_lau_n', -10.6, 28.6, YR[0]), ('co_lau', -25.4, 34.8 - 4.4, YR[1]),
                   ('bui_cam', -36.4, -5.2, 0), ('bui_cam_n', -34.2, -5.0, 0), ('bui_cam', 34.2, -5.3, 0), ('bui_cam', -6.8, -5.4, 0), ('bui_cam_n', 6.9, -5.4, 0), ('bui_cam', -.6, 34.4, 0), ('bui_cam', 4.4, 34.8, 0), ('bui_cam_n', 9.4, 32.6, 0), ('bui_cam', -43., 17.6, 0), ('bui_cam_n', 33.8, 12.4, .8), ('bui_cam', 42.4, 12.0, .8), ('bui_cam', -14.8, -25.6, HT), ('bui_cam_n', 14.6, -21.4, HT), ('bui_cam', -29.6, -17.4, HT), ('bui_cam', 33., -20.0, HT), ('bui_cam_n', -10.6, -19.2, HT), ('bui_cam_n', 10.6, -19.2, HT),
                   ('co_kho', -39.4, -5.6, 0), ('co_kho_n', -24.4, -5.6, 0), ('co_kho', 24.2, -5.5, 0), ('co_kho_n', 38., -5.8, 0), ('co_kho', 43., -5.6, 0), ('co_kho', -30.6, 22.2, 0), ('co_kho_n', -17.4, 23.2, 0), ('co_kho', -9.4, 24.6, 0), ('co_kho_n', 2.2, 33.6, 0), ('co_kho', -43.4, 12.4, 0), ('co_kho_n', 30.6, 18.4, .8), ('co_kho', 36.2, 10.4, .8), ('co_kho', -21.8, -23.4, HT), ('co_kho_n', 25.6, -18.4, HT), ('co_kho', -34.4, -12.4, HT), ('co_kho_n', 32.6, -10.6, HT), ('co_kho', 9.4, 11.6 - 3.4, 0), ('co_kho_n', 18.0, 15.4, 0),
                   ('da_to_n', -36.6, -15.0, HT), ('da_nho', 25.4, -23.6, HT), ('da_to', 40.6, 13.6, .8), ('da_to_n', 35.2, 14.0, .8), ('da_nho', 24.6, -11.0, HT), ('da_nho', -39.0, -4.6 - .8, 0), ('da_to_n', 44.6, -5.0, 0), ('da_nho', -24.6, -25.4, HT), ('da_to', -45.6, 20.2, 0), ('da_nho', 10.8, 35.0, 0), ('da_to_n', 51., 12.6, .8), ('da_nho', -14.4, 32.6, YR[1]),
                   ('bo_ke', -17.6, 26.8, YR[0]), ('bo_ke', -15.4, 27.5, YR[0]), ('bo_ke', -13.1, 27.0, YR[0]), ('bo_ke', -16.4, 28.4, YR[0])): add(k, x, z, y)
x = -60.
while x < 60:                                                                              # túm cỏ rủ trên mép vách, thưa dày không đều
    x += float(g.choice((1.3, 2.6, 4.4, 6.8))) * g.uniform(.8, 1.2)
    if abs(x) > 5.8: add(('co_kho', 'co_kho_n', 'co_kho_n', 'co_lau_n')[int(g.integers(4))], x, MEP - g.uniform(.25, 1.1), HT - .06)
for s, t, k in ((3, 8.6, 'cay_chet_n'), (12, 11.4, 'cay_chet'), (20, 9.2, 'cay_chet_n'), (37, 12.2, 'cay_chet'), (30, 13.4, 'cay_chet_n'), (6, 7.0, 'co_chet'), (8, 9.8, 'co_chet'), (15, 7.6, 'co_chet'), (17.6, 12.2, 'co_chet'), (26, 9.4, 'co_chet'), (34, 8.2, 'co_chet'), (41, 15., 'co_chet')): adt(k, s, t, YN)
moc('do'); dung = {p[0] for p in P} | {'mat_san'}
for k in list(MH): MH[k].save(OUT + f'{k}.obj') if k in dung else MH.pop(k)
at.im.save(OUT + 'bang_mau.png'); at2.im.save(OUT + 'bang_san.png'); san_ = ['mat_doi', 'mat_tuong', 'san_nha']; mesh = {k: RES + f'{k}.obj' for k in MH}
HV = dict(nha_hang=[(5.1, 1.7, 0, -.75)], gia_riu=[(5.0, 1.3, 0, .1)], gia_da=[(7.0, 1.5, 0, 0)], da_tap=[(1.1, .9, 0, 0)], thot=[(1.7, 1.4, 0, 0)], thot_n=[(1.4, 1.2, 0, 0)], dong_cui=[(4.0, 1.2, 0, 0)], ban_an=[(8.8, 2.1, 0, 0)], ghe_dai=[(7.9, .6, 0, 0)], chum=[(1.1, 1.0, 0, 0)], co_riu=[(1.0, 1.0, 0, 0)], den_doi=[(1.0, 1.0, 0, 0)], cay_hong=[(1.5, 1.2, 0, 0)], cay_hong_n=[(1.5, 1.2, 0, 0)], trac_bach=[(1.0, .9, 0, 0)], trac_bach_n=[(.9, .8, 0, 0)], da_to=[(4.4, 2.6, .1, .3)], da_to_n=[(3.6, 2.2, -.2, .2)], da_nho=[(1.5, 1.1, .2, .1)], bui_cam=[(1.4, .8, 0, 0)], bui_cam_n=[(1.0, .7, 0, 0)], da_bo_doi=[(6.0, 5.6, 3.05, -3.05), (3.0, 4.8, 7.7, -2.8)])
SP = (-36., 1.9); cay_ = [k for k in MH if k.startswith(('cay_', 'trac_', 'thong', 'co_lau', 'co_kho', 'co_chet', 'bui_', 'ruong', 'bo_ke'))]; mai_ = ['mai_thap', 'mai_nha']; tuong_ = ['tuong_thanh', 'thap_canh', 'bac_tuong', 'bo_dat', 'cua_hem']
MAT = {'mat_cc': (RES + 'bang_mau.png', [k for k in MH if k not in cay_ + mai_ + tuong_ + san_ + ['mat_san']]), 'mat_bs': (RES + 'bang_san.png', san_), 'mat_cay': (RES + 'bang_mau.png', cay_), 'mat_cg': (RES + 'bang_mau.png', tuong_), 'mat_mai': (RES + 'bang_mau.png', mai_)}
TEP = OUT + 'thach_son_phai.tscn'; n = viet_canh(G, 'ThachSonPhai', RES + 'nen.png', W0, D0, spawn=SP, gioi_min=(-43.4, -37.6), gioi_max=(43.4, 32.8), quai=False, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=MAT, hop_va_cham=HV, den=(), out=TEP)

# ======================== cảnh ========================
c = open(TEP, encoding='utf8').read(); ER, SR_, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
for s_, i_ in (('nguoi_cho', 's_nguoi'), ('cong_canh', 's_cong'), ('do_hoa_nhe', 's_nhe'), ('loi_dan', 's_dan'), ('mat_cao', 's_cao'), ('gio_bien', 's_gio'), ('gio_cat', 's_cat'), ('hoi_nong', 's_hoi')): ext('Script', f'res://canh/{s_}.gd', i_)
ext('ArrayMesh', RES + 'mat_san.obj', 'm_nen'); ext('Shader', 'res://canh/khong_khi/vet_gio.gdshader', 'sh_vet'); la_ho_duong(OUT + 'la_hong.png'); ext('Texture2D', RES + 'la_hong.png', 't_la')
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
for k, bk in (('mat_cg', 2.6), ('mat_cay', 3.4), ('mat_mai', 4.6)): i_ = c.index(f'id="{k}"'); j_ = c.index('ban_kinh = 1.9', i_); c = c[:j_] + f'ban_kinh = {bk}' + c[j_ + 14:]
RANH = []
def R2(x0, x1, z0, z1, q=0.): RANH.append((x1 - x0, z1 - z0, (x0 + x1) / 2, (z0 + z1) / 2, q))
def RT(s0, s1, t0, t1): x, z = tg((s0 + s1) / 2, (t0 + t1) / 2); RANH.append((s1 - s0, t1 - t0, x, z, GOCQ))                 # hộp chéo theo tường
RT(SA, S0 - .02, -HWT - .15, -HWT + .6); RT(S1 + .02, SB, -HWT - .15, -HWT + .6); RT(SA, SB, HWT - .6, HWT + .3); R2(XB2, 48, ZT2 - HWT - .3, ZT2 + HWT + .9); RT(HX0 - .3, HX1 + .2, -HTR - .2, HTR + .2)      # hai mép mặt tường, tháp canh
RT(S0 - .75, S0 + .02, -TS - .3, -HWT); RT(S1 - .02, S1 + .75, -TS - .3, -HWT); RT(SA, 7.2, -HWT, HWT)                                                     # má bậc đá; đầu tây mặt tường đi ra ngoài khung hình
for e in (-1, 1): R2(*sorted((e * (BX - .02), e * (BX + .84))), ZB1 - .6, ZB0 + .8); R2(*sorted((NX + e * 2.75, NX + e * 3.5)), NZ - NN, NZ + .6)
R2(-9.6, 9.6, ZN1 - .2, ZSL + .35)
for e in (-1, 1): R2(*sorted((e * (NX1 - .4), e * (NX1 + .15))), ZSL, ZN0 + .2); R2(*sorted((e * 2.8, e * (NX1 + .1))), ZN0 - .45, ZN0 + .15); R2(*sorted((e * 2.8, e * 3.4)), ZN0, -16.3)
for x in COTN: R2(x - .42, x + .42, ZC_ - .4, ZC_ + .4)
for a, b in BO + [(a, b) for a, b in zip(RIA0, RIA0[1:])]:                                  # mép đồi, mép vách, mép ruộng
    if max(a[0], b[0]) < -46 or min(a[0], b[0]) > 46 or min(a[1], b[1]) > 38 or max(a[1], b[1]) < -45: continue
    RANH.append((math.hypot(b[0] - a[0], b[1] - a[1]) + .5, 1.0, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, -math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))))
N_.append('[node name="Ranh" type="StaticBody3D" parent="."]')
for i, (w, d, x_, z_, q) in enumerate(RANH): SR_.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, 24, {d:.2f})'); N_.append(f'[node name="Ranh{i}" type="CollisionShape3D" parent="Ranh"]{NL}position = Vector3({x_:.2f}, 6, {z_:.2f}){NL}' + (f'rotation_degrees = Vector3(0, {q:.2f}, 0){NL}' if q else '') + f'shape = SubResource("ranh_{i}")')
r2 = lambda x0, x1, z0, z1: f'Rect2({x0:g}, {z0:g}, {x1 - x0:g}, {z1 - z0:g})'
def mat_cao(ten, cao, mat, bac=()): N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}cao = {cao:g}{NL}' + (f'mat = {r2(*mat)}{NL}' if mat else '') + (f'bac = Array[Rect2]([{", ".join(r2(*b[:4]) for b in bac)}]){NL}phia_thap = PackedStringArray({", ".join(chr(34) + b[4] + chr(34) for b in bac)})' if bac else ''))
def mat_da(ten, cao, ds): N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}cao = {cao:g}{NL}da_giac = PackedVector2Array({", ".join(f"{x:.2f}, {z:.2f}" for x, z in ds)})')
XA_ = (0, .01, -99, -98.9); mat_da('MatThem', HT, [(-68, -52), (-68, ZV), (-4.55, ZV), (-4.55, ZB1), (4.55, ZB1), (4.55, ZV), (68, ZV), (68, -52)]); mat_cao('MatBac', HT, XA_, [(-BX - .1, BX + .1, ZB1 - .02, ZB0, 'nam')])
mat_cao('MatNha', LN, (-NX1, NX1, ZN1, ZN0), [(-2.9, 2.9, ZN0 - .01, ZN0 + 2.2 * LN, 'nam')]); mat_cao('MatRung', HT + NC, XA_, [(NX - 2.8, NX + 2.8, NZ - NN, NZ - NN + (HT + NC) / .52, 'nam')])      # kéo dài đoạn dốc xuống dưới mặt thềm cho độ cao khớp
mat_da('MatTuong', HW_, [tg(SA, -HWT), tg(SA, HWT), tg(SB, HWT), tg(SB, -HWT)]); a, b = tg((S0 + S1) / 2, -TS), tg((S0 + S1) / 2, -HWT); N_.append(f'[node name="MatBacTuong" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}cau = PackedVector3Array({a[0]:.3f}, 0, {a[1]:.3f}, {b[0]:.3f}, {HW_:g}, {b[1]:.3f}){NL}cau_rong = {S1 - S0 + .1:g}{NL}cau_vong = 0.0')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_vet"]{NL}shader = ExtResource("sh_vet"){NL}shader_parameter/mau = Vector3(1.0, 0.94, 0.78)'); N_.append(f'[node name="Gio" type="Node3D" parent="."]{NL}script = ExtResource("s_gio"){NL}chat = SubResource("m_vet")'); N_.append(f'[node name="GioCat" type="Node3D" parent="."]{NL}script = ExtResource("s_cat")')
for i, x in enumerate((-7.6, -4.0)): N_.append(f'[node name="Hoi{i}" type="Node3D" parent="."]{NL}position = Vector3({x}, 2.0, 17.1){NL}script = ExtResource("s_hoi"){NL}co = 0.55')      # hơi cháo bốc lên
# ---- người ----
DX = 'huong_dung = "xuong"'; RG = lambda v, n_, them='': f'rieng = {v}\n{DX}\nnhip = {n_}' + them; CK = lambda h, t, n_, lat=0: f'huong_dung = "{h}"\nnhip = {n_}\nchu_ky = {t}' + ('\nlat_viec = true' if lat else '')
V_ = lambda s, t: tuple(round(v, 2) for v in tg(s, t))
NGUOI = [('ThayDayRiu', 'thay_riu', (5.9, 0, 14.4), RG(.45, 4.0)), ('LinhNauBep', 'linh_bep', (-11.9, 0, 17.6), RG(.5, 4.0)), ('DeTuBoCui', 'de_tu_cui', (-31.6, 0, 18.4), RG(.9, 5.0)), ('NuDeTuDa', 'nu_de_tu_da', (-19.6, 0, 13.2), RG(.8, 4.5)),
         ('LinhCongTay', 'linh_thach_son', (-37.2, 0, -3.0), RG(.3, 5.0)), ('LinhThemTSP', 'linh_thach_son', (8.4, HT, -13.4), RG(.3, 5.0)), ('LinhCongDong', 'linh_thach_son', (35.6, 0, -3.2), RG(.25, 5.0)),
         ('LinhTrenTuong', 'linh_thach_son', [(*V_(13.4, 1.3), 3.5, 'xuong'), (*V_(20.4, 1.3), 4.0, 'xuong')], 'toc = 1.1')]
def v3(ds): return 'PackedVector3Array(' + ', '.join(f'{x:g}, 0, {z:g}' for x, z in ds) + ')'
for ten, a_, cho, them in NGUOI:
    if not any(f'"n_{a_}"' in e for e in ER): ext('Texture2D', f'res://canh/nguoi/{a_}.png', f'n_{a_}'); ext('Texture2D', f'res://canh/nguoi/{a_}_khoi.png', f'k_{a_}')
    vt = (f'position = Vector3({cho[0]:.2f}, {cho[1]:.2f}, {cho[2]:.2f}){NL}' if isinstance(cho, tuple) else f'duong = {v3([d[:2] for d in cho])}{NL}dung_tai = PackedFloat32Array({", ".join(str(d[2]) for d in cho)}){NL}nhin_tai = PackedStringArray({", ".join(chr(34) + d[3] + chr(34) for d in cho)}){NL}')
    N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_nguoi"){NL}{vt}anh = ExtResource("n_{a_}"){NL}khoi = ExtResource("k_{a_}"){NL}{them}')
N_.append(f'[node name="LoiDan" type="Node" parent="."]{NL}script = ExtResource("s_dan"){NL}chu = "Thạch Sơn Phái. Người ở đây dạy nhau: đứng cho vững đã, đánh tính sau."')
# ---- cổng ----
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, x_, z_, w, d, kh, them in (('Tay', -43.2, 1.9, 1.0, 6.4, 'toi = "res://canh/tho/dai_tuyen_tho/dai_tuyen_tho.tscn"\ncong_den = "Dong"', 'vao = Vector3(4, 0, 0)\nhuong_vao = "phai"'), ('Dong', 43.2, 1.9, 1.0, 9.0, 'toi = "res://canh/tho/cao_nguyen_gio/cao_nguyen_gio.tscn"\ncong_den = "Nam"', 'vao = Vector3(-4, 0, 0)\nhuong_vao = "trai"'), ('Bac', NX, -37.0, 5.6, 1.4, 'toi = "res://canh/tho/rung_thong_nui/rung_thong_nui.tscn"\ncong_den = "Nam"', 'vao = Vector3(0, 0, 3.4)\nhuong_vao = "xuong"')):
    SR_.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 30, {d})'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_:g}, 0, {z_:g}){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{kh}{NL}{them}'); N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 0.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR_) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.80, 0.66, 0.46, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.95, 0.84, 0.64, 1)'), ('light_color = Color(1, 0.92, 0.78, 1)', 'light_color = Color(1, 0.92, 0.76, 1)'),
               ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 62.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 80.0'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.03'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\nanh_hoa = ExtResource("t_la")\ncay_roi = PackedStringArray("cay_hong")\nco_buom = false\n\n[node name="ChienDau"')): sua(a_, b_)
sua('mesh = SubResource("mesh_nen")' + NL, 'mesh = ExtResource("m_nen")' + NL + 'material_override = SubResource("mat_nen")' + NL + 'cast_shadow = 0' + NL)      # mặt sân khoét ruộng và đất ngoài tường
for k in ('ruong_ke', 'mat_tuong', 'san_nha', 'mat_doi', 'co_kho', 'co_kho_n', 'co_chet', 'da_vun'): sua(f'mesh = ExtResource("m_{k}")' + NL, f'mesh = ExtResource("m_{k}")' + NL + 'cast_shadow = 0' + NL, -1)
open(TEP, 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat; atlas', at.cur, at2.cur, 'ranh', len(RANH), 'nguoi', len(NGUOI), 'tam giac', sum(len(MH[p[0]].v) // 3 for p in P), {k: len(m.v) // 3 for k, m in MH.items() if len(m.v) > 6000})
