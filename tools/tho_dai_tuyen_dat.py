# Phần cuối của tools/tho_dai_tuyen.py (chạy từ tệp đó): đặt vật, va chạm, người, gió, cổng.
P = []
def add(k, x, z, y=0., q=0.): P.append((k, x, y, z, q))
for k in ('mat_doi', 'bo_dat', 'bac_dat', 'ruong_ke', 'mat_tuong', 'tuong_thanh', 'bac_tuong', 'thap_canh', 'mai_thap', 'san_dau', 'dai_da', 'san_lau', 'lau_ghe', 'mai_lau', 'bac_nui'): add(k, 0, 0)
for e in (-1, 1): add('ghe_phai', LM + e * 2.7, -28.4, LN); add('ban_tra', LM + e * 2.7, -26.9, LN)
add('gia_riu', -11.5, 7.9); add('trong_tran', 16.2, -3.6); add('gia_dan', 20.0, 12.3); add('den_doi', -3.4, 23.4); add('den_doi', 9.4, 23.4); CR = [(xc(z) - 2.75, z, HT) for z in (-9.6, 7.4, 20.)] + [(-9.4, -24.6, HD), (-19., -13.4, HD)]
for x, z, y in CR: add('co_riu', x, z, y)
for x, z, y in ((14.6, -25., HD), (29.2, 0.2, HD), (31.6, -9., HD), (24.8, -16.4, HD)): add('co_dan', x, z, y)
CAYV = [('cay_hong', 28.9, 17.4, .9), ('cay_hong_n', 38.4, -20.2, 3.1), ('tao_tau', -22.6, 23.2, 0), ('thong', -18.0, -30.2, HD), ('trac_bach', -11.4, -29.2, HD), ('trac_bach_n', -8.0, -30.8, HD), ('trac_bach', 13.2, -30.6, HD), ('trac_bach', 26.8, -23.8, HD), ('trac_bach', 41.4, 26.4, 1.45), ('trac_bach_n', 44.8, 29.6, 1.45), ('trac_bach_n', 50.6, 23.6, 1.45), ('cay_hong_n', 52.0, -4.6, 2.75), ('trac_bach', 47.4, -18.4, 3.1), ('thong', 55.6, 15.6, .9), ('trac_bach', -16.4, -37.0, 4.4), ('trac_bach_n', 9.6, -36.6, 4.4), ('cay_hong_n', 36.8, -32.6, 4.4), ('trac_bach_n', 48.4, -31.2, 4.4)]
for k, x, z, y in CAYV: add(k, x, z, y)
for k, x, z, y in (('co_lau', -27.2, 28.6, .9), ('co_lau_n', -17.4, 29.8, .9), ('co_lau', -8.6, 32.6, .9), ('co_lau', 13.0, 32.4, .9), ('co_lau_n', 20.6, 28.0, .9), ('co_lau', 27.4, 22.6, .9), ('co_lau', 33.2, 12.8, .9), ('co_lau_n', 41.6, 12.4, .9), ('co_lau', 12.0, -24.6, HD), ('co_lau', 27.6, -27.6, HD), ('co_lau_n', -20.0, -27.0, HD), ('co_lau', -13.4, -20.2, HD), ('co_lau_n', 32.6, -14.6, HD), ('co_lau', 36.4, -22.8 + 9.6, HD), ('co_lau_n', -31.6, 26.0, 0), ('co_lau', -31.0, 14.8, 0), ('co_lau_n', 31.2, -20.4, HD),
                   ('bui_cam', -26.4, -12.7, 0), ('bui_cam_n', -24.3, -12.9, 0), ('bui_cam_n', -28.2, 4.6, 0), ('bui_cam', -30.0, 19.8, 0), ('bui_cam', -12.0, 30.2, .9), ('bui_cam_n', 25.0, 26.2, .9), ('bui_cam', 31.0, 21.6, .9), ('bui_cam', -15.4, -25.0, HD), ('bui_cam_n', 24.6, -20.6, HD), ('bui_cam', 30.6, -3.4, HD), ('bui_cam_n', 38.8, 12.0, .9), ('bui_cam', 33.6, -24.6, HD), ('bui_cam', -6.2, -22.2, HD), ('bui_cam_n', -21.4, 28.4, .9),
                   ('co_kho', -25.2, -12.2, 0), ('co_kho_n', -27.2, -11.6, 0), ('co_kho', -29.0, -7.6, 0), ('co_kho_n', -27.6, 12.8, 0), ('co_kho', -21.0, -12.6, HD), ('co_kho_n', -17.0, -17.4, HD), ('co_kho', -9.6, -19.8, HD), ('co_kho_n', 8.6, -22.4, HD), ('co_kho', 22.6, -13.4, HD), ('co_kho_n', 33.4, -5.6, HD), ('co_kho', 27.0, -8.8, HD), ('co_kho_n', 16.2, 30.4, .9), ('co_kho', 10.6, 33.4, .9), ('co_kho_n', -5.6, 33.6, .9), ('co_kho', -24.6, 32.4, .9), ('co_kho_n', 36.0, 10.9, .9), ('co_kho', 29.6, 13.2, .9),
                   ('da_to', -29.4, 31.2, .9), ('da_to_n', -21.6, 32.6, .9), ('da_to_n', -13.4, 33.6, .9), ('da_to_n', 31.0, 13.6 + 1.0, .9), ('da_to', 39.4, 14.0, .9), ('da_to', -14.6, -29.2, HD), ('da_to_n', 31.0, -22.6, HD), ('da_nho', 24.0, 27.6, .9), ('da_nho', -25.6, 27.6, .9), ('da_nho', -31.4, 22.4, 0), ('da_nho', 22.8, -26.0, HD), ('da_nho', -20.6, -20.6, HD), ('da_nho', 28.4, 26.0 - 13.6, .9), ('da_nho', 27.2, -.4, HD), ('da_to_n', 13.6, 36.6, .9), ('da_to', -20.0, 38.4, .9),
                   ('rao_5', 18.6, 28.4, .9), ('rao_3', -9.4, 30.4, .9), ('rao_5', 35.2, .5, HD), ('rao_5', 40.6, .4, HD), ('rao_3', 34.2, 11.6, .9),
                   ('cay_chet', -42.4, -17.0, 0), ('cay_chet_n', -38.0, -24.4, 0), ('cay_chet_n', -45.6, -6.6, 0), ('cay_chet', -49.8, 8.6, 0), ('cay_chet_n', -44.0, 19.6, 0), ('cay_chet', -52.6, -23.6, 0), ('cay_chet_n', -48.4, 30.2, 0),
                   *[('co_chet', -42.6 + a, 1.6 + b, 0) for a, b in ((0, 0), (1.5, .9), (-1.4, 1.2), (.4, 2.2), (2.2, 2.8), (-.9, 3.4), (1.2, 4.2))], ('co_chet', -40.4, -12.6, 0), ('co_chet', -47.2, 13.4, 0)): add(k, x, z, y, {'rao_3': 17, 'rao_5': 16}.get(k, 0) if z > 20 and k.startswith('rao') and x > 0 else -17 if z > 20 and k.startswith('rao') else 0)
moc('do'); dung = {p[0] for p in P}
for k in list(MH): MH[k].save(OUT + f'{k}.obj') if k in dung else MH.pop(k)
at.im.save(OUT + 'bang_mau.png'); at2.im.save(OUT + 'bang_san.png'); san_ = ['mat_doi', 'mat_tuong', 'san_dau', 'san_lau']; mesh = {k: RES + f'{k}.obj' for k in MH}
HV = dict(gia_riu=[(5.0, 1.3, 0, .1)], trong_tran=[(4.4, 2.2, 0, 0)], gia_dan=[(5.0, 1.5, 0, 0)], den_doi=[(1.0, 1.0, 0, 0)], co_riu=[(1.0, 1.0, 0, 0)], co_dan=[(1.0, 1.0, 0, 0)], cay_hong=[(1.5, 1.2, 0, 0)], tao_tau=[(1.6, 1.3, 0, 0)], thong=[(1.4, 1.2, 0, 0)], trac_bach=[(1.0, .9, 0, 0)], trac_bach_n=[(.9, .8, 0, 0)], da_to=[(4.4, 2.6, .1, .3)], da_to_n=[(3.6, 2.2, -.2, .2)], da_nho=[(1.5, 1.1, .2, .1)], bui_cam=[(1.4, .8, 0, 0)], bui_cam_n=[(1.0, .7, 0, 0)], ghe_phai=[(2.0, 1.6, 0, 0)], ban_tra=[(2.8, 1.0, 0, 0)])
SP = (3., 27.4); cay_ = [k for k in MH if k.startswith(('cay_', 'tao_', 'trac_', 'thong', 'co_lau', 'co_kho', 'co_chet', 'bui_', 'ruong'))]; mai_ = ['mai_thap', 'mai_lau']; tuong_ = ['tuong_thanh', 'thap_canh', 'bac_tuong', 'bo_dat']
MAT = {'mat_cc': (RES + 'bang_mau.png', [k for k in MH if k not in cay_ + mai_ + tuong_ + san_]), 'mat_san': (RES + 'bang_san.png', san_), 'mat_cay': (RES + 'bang_mau.png', cay_), 'mat_cg': (RES + 'bang_mau.png', tuong_), 'mat_mai': (RES + 'bang_mau.png', mai_)}
TEP = OUT + 'dai_tuyen_tho.tscn'; n = viet_canh(G, 'DaiTuyenTho', RES + 'nen.png', W0, D0, spawn=SP, gioi_min=(-43., -31.5), gioi_max=(43.6, 31.6), quai=False, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=MAT, hop_va_cham=HV, den=(), out=TEP)

# ======================== cảnh ========================
c = open(TEP, encoding='utf8').read(); ER, SR_, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
for s_, i_ in (('nguoi_cho', 's_nguoi'), ('cong_canh', 's_cong'), ('do_hoa_nhe', 's_nhe'), ('loi_dan', 's_dan'), ('mat_cao', 's_cao'), ('gio_bien', 's_gio'), ('gio_cat', 's_cat')): ext('Script', f'res://canh/{s_}.gd', i_)
ext('Shader', 'res://canh/khong_khi/vet_gio.gdshader', 'sh_vet'); la_ho_duong(OUT + 'la_hong.png'); ext('Texture2D', RES + 'la_hong.png', 't_la')
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
for k, bk in (('mat_cg', 2.6), ('mat_cay', 3.8), ('mat_mai', 4.6)): i_ = c.index(f'id="{k}"'); j_ = c.index('ban_kinh = 1.9', i_); c = c[:j_] + f'ban_kinh = {bk}' + c[j_ + 14:]
RANH = []
def R2(x0, x1, z0, z1, q=0.): RANH.append((x1 - x0, z1 - z0, (x0 + x1) / 2, (z0 + z1) / 2, q))
def rao_theo(a, b, day=1.0, lui=.0, dai=.2):                                                # tường vô hình dọc đoạn a -> b, dày về phía phải khi đi từ a tới b
    L = math.hypot(b[0] - a[0], b[1] - a[1]); ux, uz = (b[0] - a[0]) / L, (b[1] - a[1]) / L; o = day / 2 + lui; RANH.append((L + dai, day, (a[0] + b[0]) / 2 - uz * o, (a[1] + b[1]) / 2 + ux * o, -math.degrees(math.atan2(uz, ux))))
for s, ds in ((1, ((-54, TA), (TB_, 56))), (-1, ((-54, 56),))):                             # hai mép mặt tường, chừa chỗ bậc đá
    for t0, t1 in ds: a, b = ra_tuong(s * HWT, t0), ra_tuong(s * HWT, t1); L = t1 - t0; x, z = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2; RANH.append((1.15, L, x, z, GOCT))
R2(HX0 - .6, HX1 + .3, HZ1 - 1, HZ0 + .5); R2(-28.2, CTX + .7, -6.25, -5.55); R2(-28.2, CTX + .7, -.85, -.15)                      # tháp canh, má bậc đá lên tường
for a in ((AX0 - .1, SX0, AZ1 - .45, AZ1 + .15), (SX1, AX1 + .1, AZ1 - .45, AZ1 + .15), (AX0 - .15, AX0 + .45, AZ0, AZ1), (AX1 - .45, AX1 + .15, AZ0, AZ1), (AX0, AX1, AZ0 - .15, AZ0 + .45), (SX0 - .7, SX0, AZ1, SZ + .3), (SX1, SX1 + .7, AZ1, SZ + .3)): R2(*a)
for x in (AX0, AX1):
    for z in (AZ0, AZ1): R2(x - .85, x + .85, z - .85, z + .85)
R2(pol(RB[0], G0)[0] - .1, 30.2, 1.35, 2.2); A, B = pol(RB[0], G1), pol(RB[3], G1); rao_theo(B, A, .8, -.2)      # hai đầu bậc đất
seen = set()
for a, b in BO:                                                                            # mép đồi, mép ruộng
    if max(a[0], b[0]) < -40 or min(a[0], b[0]) > 46 or min(a[1], b[1]) > 38: continue
    RANH.append((math.hypot(b[0] - a[0], b[1] - a[1]) + .5, 1.0, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, -math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))))
R2(LX0 - .2, LX1 + .2, LZ1 - .4, ZSL + .3)
for e in (-1, 1): R2(*sorted((LM + e * 6.5, LM + e * 7.6)), LZ1, LZ0 + .1)
for x in COTL[1:3]: R2(x - .5, x + .5, ZC_ - .5, ZC_ + .5)
for e in (-1, 1): t0 = math.radians(GOCN); d_ = (math.sin(t0), math.cos(t0)); n_ = (math.cos(t0), -math.sin(t0)); RANH.append((.8, 14., NX + n_[0] * e * 3.55 - d_[0] * 6.6, NZ + n_[1] * e * 3.55 - d_[1] * 6.6, GOCN))
N_.append('[node name="Ranh" type="StaticBody3D" parent="."]')
for i, (w, d, x_, z_, q) in enumerate(RANH): SR_.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, 18, {d:.2f})'); N_.append(f'[node name="Ranh{i}" type="CollisionShape3D" parent="Ranh"]{NL}position = Vector3({x_:.2f}, 4, {z_:.2f}){NL}' + (f'rotation_degrees = Vector3(0, {q:.2f}, 0){NL}' if q else '') + f'shape = SubResource("ranh_{i}")')
r2 = lambda x0, x1, z0, z1: f'Rect2({x0:g}, {z0:g}, {x1 - x0:g}, {z1 - z0:g})'
def mat_cao(ten, cao, mat, bac=()): N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}cao = {cao:g}{NL}' + (f'mat = {r2(*mat)}{NL}' if mat else '') + (f'bac = Array[Rect2]([{", ".join(r2(*b[:4]) for b in bac)}]){NL}phia_thap = PackedStringArray({", ".join(chr(34) + b[4] + chr(34) for b in bac)})' if bac else ''))
def mat_da(ten, cao, ds, doc=0.): N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}cao = {cao:g}{NL}da_giac = PackedVector2Array({", ".join(f"{x:.2f}, {z:.2f}" for x, z in ds)})' + (f'{NL}doc_ra = {doc:g}' if doc else ''))
for i in range(3): mat_da(f'MatBac{i + 1}', HB * (i + 1), [pol(RB[i], a) for a in np.linspace(G1, G0, 36)] + [pol(27.5, a) for a in np.linspace(G0, G1, 36)], .45)
mat_da('MatDoi', HD, [(-26, -54), (-23.5, -26), (-23.5, -14.6), (-22.4, -10.8)] + [pol(RB[3], a) for a in np.linspace(G1, G0, 40)] + [(44, 1.3), (60, 1.3), (60, -54)], .45); mat_da('MatTuong', HT, [ra_tuong(s, t) for s, t in ((-HWT, -54), (HWT, -54), (HWT, 56), (-HWT, 56))]); mat_cao('MatBacTuong', HT, (-30, CTN, -5.6, -.8), [(CTN, CTX, -5.6, -.8, 'dong')])
mat_cao('MatSan', HS, (AX0, AX1, AZ0, AZ1), [(SX0, SX1, AZ1, SZ, 'nam')]); mat_cao('MatLau', LN, (LX0, LX1, LZ1, LZ0), []); mat_cao('MatNui', HD + NC, (0, .01, -90, -89.9), [(14.8, 28.2, NZ - NN, NZ + .02 + NN * HD / NC, 'nam')])      # bậc núi: kéo dài đoạn dốc xuống dưới mặt đồi để độ cao khớp
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_vet"]{NL}shader = ExtResource("sh_vet"){NL}shader_parameter/mau = Vector3(1.0, 0.94, 0.78)'); N_.append(f'[node name="Gio" type="Node3D" parent="."]{NL}script = ExtResource("s_gio"){NL}chat = SubResource("m_vet")'); N_.append(f'[node name="GioCat" type="Node3D" parent="."]{NL}script = ExtResource("s_cat")')
# ---- người ----
DX = 'huong_dung = "xuong"'; RG = lambda v, n_, them='': f'rieng = {v}\n{DX}\nnhip = {n_}' + them; DUNG = lambda h: f'rieng = 0.0\nhuong_dung = "{h}"'; CK = lambda h, t, n_, lat=0: f'huong_dung = "{h}"\nnhip = {n_}\nchu_ky = {t}' + ('\nlat_viec = true' if lat else '')
xt = lambda z, d=.9: round(xc(z) + d, 2)
NGUOI = [('LucSonHa', 'luc_son_ha', (xc(9.4) + 5.5, 0, 9.4), CK('trai', 4.4, 5.0)), ('TanHoai', 'tan_hoai', (18.4, 0, 14.9), RG(.6, 5.0)), ('LinhCuTho', 'linh_cu', (-7.6, 0, -4.9), RG(.35, 3.0)), ('LinhGiaTrong', 'linh_trong', (13.0, 0, -2.9), CK('phai', 2.4, 8.0, 1)),
         ('ThiSinhRiu', 'thi_sinh_riu', (-11.4, 0, 3.0), CK('trai', 4.0, 4.5)), ('DeTuDanTho', 'de_tu_dan', (22.0, HD, -18.8), RG(.5, 4.5)), ('LinhSanD', 'linh_thach_son', (13.2, 0, 9.0), RG(.25, 5.0)), ('LinhSanT', 'linh_thach_son', (-7.4, 0, 12.8), RG(.3, 5.0)), ('LinhCongNam', 'linh_thach_son', (-4.6, 0, 26.0), RG(.2, 5.0)),
         ('LinhTuanTuong', 'linh_thach_son', [(xt(-10), -10, 3, 'xuong'), (xt(-3), -3, 0, ''), (xt(8), 8, 0, ''), (xt(25), 25, 3.5, 'xuong'), (xt(8, .3), 8, 0, ''), (xt(-3, .3), -3, 0, '')], 'toc = 1.2')]
KHAN = [('ban_nam', 1), ('ban_nu', 0), ('tre_con', 1), ('ba_gia', 1), ('tieu_thu', -1), ('thu_sinh', 0), ('ban_nam', -1), ('ban_nu', -1)]
for j, ((R, g_), (a_, h_)) in enumerate(zip(NGOI, KHAN)): x, z = pol(R, g_); NGUOI.append((f'XemTho{"R" if j < 4 else "D"}{j % 4}', a_ + ('_ngoi_tay' if h_ else '_ngoi'), (x, YB(R) + .05, z + .1), f'rieng = {(.4, .3, .5)[j % 3]}\nhuong_dung = "{"phai" if h_ > 0 else "trai" if h_ < 0 else "xuong"}"\nlat_rieng = {"true" if h_ > 0 else "false"}\nnhip = {(7.0, 6.0, 8.0)[j % 3]}' + ('\nco = 0.8' if a_ == 'tre_con' else '')))
def v3(ds): return 'PackedVector3Array(' + ', '.join(f'{x:g}, 0, {z:g}' for x, z in ds) + ')'
for ten, a_, cho, them in NGUOI:
    if not any(f'"n_{a_}"' in e for e in ER): ext('Texture2D', f'res://canh/nguoi/{a_}.png', f'n_{a_}'); ext('Texture2D', f'res://canh/nguoi/{a_}_khoi.png', f'k_{a_}')
    vt = (f'position = Vector3({cho[0]:.2f}, {cho[1]:.2f}, {cho[2]:.2f}){NL}' if isinstance(cho, tuple) else f'duong = {v3([d[:2] for d in cho])}{NL}dung_tai = PackedFloat32Array({", ".join(str(d[2]) for d in cho)}){NL}nhin_tai = PackedStringArray({", ".join(chr(34) + d[3] + chr(34) for d in cho)}){NL}')
    N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_nguoi"){NL}{vt}anh = ExtResource("n_{a_}"){NL}khoi = ExtResource("k_{a_}"){NL}{them}')
N_.append(f'[node name="LoiDan" type="Node" parent="."]{NL}script = ExtResource("s_dan"){NL}chu = "Đài Tuyển Người, dưới chân Trường Thành Nam. Người ở đây hay nói: tường còn thì nhà còn."')
# ---- cổng ----
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, x_, z_, w, d, kh, them in (('Bac', 20.1, -30.6, 7.4, 1.4, 'toi = "res://canh/tho/pho_bac_thang/pho_bac_thang.tscn"\ncong_den = "Nam"', 'vao = Vector3(-0.4, 0, 3.4)\nhuong_vao = "xuong"'), ('Dong', 43.2, 5.5, 1.0, 6.4, 'toi = "res://canh/tho/thach_son_phai/thach_son_phai.tscn"\ncong_den = "Tay"', 'vao = Vector3(-4, 0, 0)\nhuong_vao = "trai"'), ('Nam', 3., 31.4, 8.0, 1.0, 'khoa = "Đường ra Cổng Chính chưa mở."', 'vao = Vector3(0, 0, -4)\nhuong_vao = "len"'), ('Tay', XD, -13.7, 2.4, 1.0, 'khoa = "Cửa tháp canh sang Đoạn Tường Phía Tây đang khóa."', 'vao = Vector3(0, 0, 2.6)\nhuong_vao = "xuong"')):
    SR_.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 24, {d})'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_:g}, 0, {z_:g}){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{kh}{NL}{them}'); N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 0.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR_) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.80, 0.66, 0.46, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.95, 0.84, 0.64, 1)'), ('light_color = Color(1, 0.92, 0.78, 1)', 'light_color = Color(1, 0.92, 0.76, 1)'),
               ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 62.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 80.0'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.03'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\nanh_hoa = ExtResource("t_la")\ncay_roi = PackedStringArray("cay_hong", "tao_tau")\nco_buom = false\n\n[node name="ChienDau"')): sua(a_, b_)
sua('mesh = SubResource("mesh_nen")' + NL, 'mesh = SubResource("mesh_nen")' + NL + 'cast_shadow = 0' + NL)      # mặt đất phẳng, đổ bóng chỉ tốn máy
for k in ('ruong_ke', 'mat_tuong', 'san_dau', 'san_lau', 'mat_doi', 'co_kho', 'co_kho_n', 'co_chet'): sua(f'mesh = ExtResource("m_{k}")' + NL, f'mesh = ExtResource("m_{k}")' + NL + 'cast_shadow = 0' + NL, -1)
open(TEP, 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat; atlas', at.cur, at2.cur, 'ranh', len(RANH), 'nguoi', len(NGUOI), 'tam giac', sum(len(MH[p[0]].v) // 3 for p in P), {k: len(m.v) // 3 for k, m in MH.items() if len(m.v) > 6000})
