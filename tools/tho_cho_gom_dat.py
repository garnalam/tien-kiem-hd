# Phần cuối của tools/tho_cho_gom.py (chạy từ tệp đó): đặt vật, va chạm, người, chim, hiệu ứng, cổng.
P = []
def add(k, x, z, y=0., q=0.): P.append((k, x, y, z, q))
for k in ('mat_doi', 'bo_dat', 'ruong_ke', 'bo_ruong', 'mat_tuong', 'tuong_thanh', 'bac_da', 'cot_vach', 'vach_chum', 'vach_chum_da', 'tuong_chum'): add(k, 0, 0)
for k, (x, z, w, y) in SAP.items(): add('sap_' + k, x, z, y); add('mai_sap_' + k, x, z, y)
add('vai_treo', *SAP['vai'][:2]); add('be_chum', *TC); add('chum_da_vo', VO[0], VO[1], HB_); XH = 35.3
for x in (-XH, XH, -55., 54.4): add('nha_hang', x, tai_x(V2, x) + 1.5, YT)
for x in (-XH, XH): add('ong_khoi', x, -27.4, YD)
add('chum_nuoc', -30.6, -8.9, YT); add('chum_ruou', 31.9, -8.9, YT)
add('cum_1', -23.0, -18.9, YT); add('cum_2', 23.2, -18.9, YT); add('cum_3', -40.0, -12.6, YT); add('cum_2', 40.4, -12.8, YT); add('cum_1', -10.8, -3.2); add('cum_3', 10.0, -3.4); add('cum_1', 29.6, 22.4); add('thung_go', -29.6, 21.4); add('binh_to', 17.0, 18.9); add('chum_vo', 34.0, 20.2); add('bao_hat', -32.6, -.6); add('ban_an', 33.4, 1.7); add('ghe_bang', 33.4, 3.0); add('ghe_bang', 33.4, .35)
for x, k in ((-7.4, 'tao_tau'), (7.4, 'hong_lon')): add('bon_cay', x, -20.4, YT); add(k, x, -20.4, YT + HT_ - .2)
for e in (-1, 1): add('den_da', e * 6.0, .35); add('den_da', e * 5.9, -10.45, YT); add('co_gom', e * 8.5, -10.2, YT); add('co_gom', e * 13.8, 3.6); add('den_doi', e * 36.2, 4.5); add('den_doi', e * 17.0, 4.4)
for x, k in ((-39.7, 'day_ke'), (-31.0, 'day_tao'), (31.0, 'day_ke'), (39.7, 'day_tao'), (-20.4, 'day_ke'), (20.8, 'day_tao')): add(k, x, tai_x(V2, x) + .72, YT)
for x, k in ((-27.4, 'day_leo'), (-13.6, 'day_leo_n'), (1.2, 'day_leo'), (13.2, 'day_leo_n'), (27.6, 'day_leo'), (-46.6, 'day_leo'), (47., 'day_leo_n'), (-62., 'day_leo_n'), (62., 'day_leo')): add(k, x, tai_x(V2, x) + .30, YD)
for x, k in ((-42.6, 'day_leo_n'), (43.4, 'day_leo_n'), (-50., 'day_leo'), (52., 'day_leo')): add(k, x, tai_x(V1, x) + .30, YT)
for k, x, z, y in (('trac_bach', -41.4, -20.2, YT), ('trac_bach', 41.4, -20.2, YT), ('trac_bach', -41.6, 1.0, 0), ('trac_bach', 41.6, .2, 0), ('trac_bach', -23.4, -27.2, YD), ('trac_bach_n', -20.6, -28.4, YD), ('trac_bach', 0., -27.6, YD), ('trac_bach', 23.4, -27.2, YD), ('trac_bach_n', 20.4, -28.6, YD), ('trac_bach', -44., -28., YD), ('trac_bach', 44., -28., YD), ('trac_bach', -58., -27., YD), ('trac_bach_n', 58., -27., YD), ('bui_cam', -47.6, 13.8, 0), ('trac_bach', 50., 1.4, 0), ('trac_bach', -51., 1.2, 0),
                   ('trac_bach', -48., -18., YT), ('trac_bach_n', 48.6, -18.4, YT), ('cay_hong', -46.6, -9., YT), ('cay_hong_n', 47., -9.6, YT), ('cay_hong_n', 55.6, 3.0, 0), ('cay_hong', -58., -12., YT), ('cay_hong', 59., -12., YT), ('trac_bach', -60., 2., 0), ('trac_bach', 60., 0., 0), ('cay_hong_n', -31., -28.6, YD), ('cay_hong', 30.6, -29., YD), ('cay_hong_n', 11., -29.4, YD), ('cay_hong_n', -12., -29.6, YD),
                   ('trac_bach', -36., -43., YN), ('trac_bach_n', -16., -43.4, YN), ('trac_bach', 6., -43.6, YN), ('trac_bach', 30., -43., YN), ('cay_hong', -26., -44., YN), ('cay_hong_n', 18., -44., YN), ('trac_bach_n', 46., -43.6, YN), ('trac_bach', -52., -43.6, YN),
                   ('trac_bach', -45., 25.6, YR), ('trac_bach_n', -49.6, 27., YR), ('trac_bach', 46., 25.8, YR), ('trac_bach_n', 51., 27., YR), ('cay_hong', -56., 24., YR), ('cay_hong_n', 58., 24.4, YR),
                   ('bui_cam', -38.6, 15.4, 0), ('bui_cam_n', 38.8, 16.2, 0), ('bui_cam_n', -26.2, -21.8, YT), ('bui_cam', 26.4, -21.8, YT), ('bui_cam_n', -13.0, -8.0, YT), ('bui_cam', 14.2, -8.1, YT), ('bui_cam_n', 21.4, -8.4, YT), ('bui_cam', -20.6, -8.3, YT), ('bui_cam', -34.0, 28.8, YR), ('bui_cam_n', -18., 28.7, YR), ('bui_cam', -4., 28.9, YR), ('bui_cam_n', 12., 28.6, YR), ('bui_cam', 26., 28.9, YR), ('bui_cam', 38., 27.8, YR), ('bui_cam_n', -40.4, -5.0, YT), ('bui_cam', 40.8, -6.0, YT),
                   ('co_lau', -43.0, 3.4, 0), ('co_lau_n', 43.2, 2.8, 0), ('co_lau', -43.2, -15.6, YT), ('co_lau', 43.2, -15.8, YT), ('co_lau', -4., -26.6, YD), ('co_lau_n', -6.4, -27.2, YD), ('co_lau', 4.8, -26.8, YD), ('co_lau', 15.6, -26.6, YD), ('co_lau_n', -17., -26.8, YD), ('co_lau', -40., -26.4, YD), ('co_lau', 40.2, -26.4, YD), ('co_lau', -26., 28.9, YR), ('co_lau_n', -11., 28.8, YR), ('co_lau', 5., 28.9, YR), ('co_lau_n', 19., 28.8, YR), ('co_lau', 33., 28.7, YR), ('co_lau', -48., 15., 0), ('co_lau', 48., 16.4, 0),
                   ('co_kho', -20.4, 14.4, 0), ('co_kho_n', 21., 14.6, 0), ('co_kho', -36.6, 14.8, 0), ('co_kho_n', 35.4, 15.6, 0), ('co_kho_n', -31.4, 22.6, 0), ('co_kho', 32.2, 23.4, 0), ('co_kho_n', -11., 24.2, 0), ('co_kho', 11.4, 24.0, 0), ('co_kho_n', 0., 24.4, 0), ('co_kho', -16.8, -7.8, YT), ('co_kho_n', 25., -7.8, YT), ('co_kho', -11.2, -8.0, YT), ('co_kho_n', 11.6, -8.0, YT),
                   ('da_nho', -43.0, 14.4, 0), ('da_nho', 42.6, 15.6, 0), ('da_to_n', -37.8, -26.4, YD), ('da_nho', 10., -26.6, YD), ('da_nho', -28.4, -26.6, YD), ('da_to_n', 37.6, -26.6, YD), ('da_nho', -30., 28.4, YR), ('da_nho', 23., 28.4, YR)): add(k, x, z, y)
g = np.random.default_rng(21); x = -62.
while x < 62:                                                                              # cỏ rủ mép vách đất phía sau
    x += float(g.choice((1.5, 4.2, 6.6, 9.5))) * g.uniform(.8, 1.2); all(abs(x - q[1]) > 2 or q[2] < YD or q[3] < -30 for q in P if q[0].startswith(('bui_', 'co_lau', 'ong_', 'da_to'))) and add(('co_kho', 'co_kho_n', 'co_kho_n', 'co_lau_n')[int(g.integers(4))], x, tai_x(V2, x) + .15 - g.uniform(.3, 1.0), YD - .06)
for _ in range(16):                                                                         # cỏ khô chân vách
    x = float(g.uniform(-60, 60)); abs(x) > 6.4 and all(abs(x - q[0]) > q[2] + .6 for q in SAP.values() if q[3] == 0 and q[1] < 5) and add('co_kho_n', x, tai_x(V1, x) + float(g.uniform(1.25, 1.6)) + .1, 0)
moc('dat'); dung = {p[0] for p in P} | {'mat_san'} | {f'chum7_{i}' for i in range(7)}
for k in list(MH): MH[k].save(OUT + f'{k}.obj') if k in dung else MH.pop(k)
at.im.save(OUT + 'bang_mau.png'); at2.im.save(OUT + 'bang_san.png'); san_ = ['mat_doi', 'mat_tuong']; mesh = {k: RES + f'{k}.obj' for k in MH if not k.startswith('chum7_')}
HV = {f'sap_{k}': [(2 * v[2] + .5, 3.9, 0, -.5)] for k, v in SAP.items()}
HV.update(be_chum=[(6.7, 3.2, 0, 0), (5.2, 5.2, 0, 0), (3.2, 6.7, 0, 0)], nha_hang=[(5.5, 1.7, 0, -.8)], ong_khoi=[(1.5, 1.5, 0, 0)], chum_nuoc=[(7.8, 3.8, 0, 0)], chum_ruou=[(8.4, 3.2, 0, 0)], cum_1=[(2.2, 1.8, .4, .3)], cum_2=[(2.0, 1.8, -.4, .3)], cum_3=[(2.2, 1.2, .5, 0)], thung_go=[(2.5, 1.1, .6, 0)], binh_to=[(2.0, 1.3, .4, .1)], chum_vo=[(2.4, 1.3, 0, .2)], bao_hat=[(2.4, 1.8, .5, .4)], ban_an=[(2.3, 1.3, 0, 0)], ghe_bang=[(2.2, .5, 0, 0)], bon_cay=[(4.1, 2.6, 0, 0), (2.8, 4.0, 0, 0)],
          den_da=[(.9, .9, 0, 0)], den_doi=[(1.0, 1.0, 0, 0)], co_gom=[(1.0, 1.0, 0, 0)], cay_hong=[(1.5, 1.2, 0, 0)], cay_hong_n=[(1.5, 1.2, 0, 0)], trac_bach=[(1.0, .9, 0, 0)], trac_bach_n=[(.9, .8, 0, 0)], da_to_n=[(3.6, 2.2, -.2, .2)], da_nho=[(1.5, 1.1, .2, .1)], bui_cam=[(1.4, .8, 0, 0)], bui_cam_n=[(1.0, .7, 0, 0)])
SP = (-37., ZD); cay_ = [k for k in MH if k.startswith(('cay_', 'trac_', 'tao_', 'hong_', 'co_lau', 'co_kho', 'bui_', 'ruong', 'day_', 'vai_treo'))]; mai_ = ['mai_sap_' + k for k in SAP]; tuong_ = ['tuong_thanh', 'bo_dat', 'cot_vach', 'vach_chum', 'vach_chum_da'] + ['sap_' + k for k in SAP]
MAT = {'mat_cc': (RES + 'bang_mau.png', [k for k in MH if k not in cay_ + mai_ + tuong_ + san_ + ['mat_san'] and not k.startswith('chum7_')]), 'mat_bs': (RES + 'bang_san.png', san_), 'mat_cay': (RES + 'bang_mau.png', cay_), 'mat_cg': (RES + 'bang_mau.png', tuong_), 'mat_mai': (RES + 'bang_mau.png', mai_)}
TEP = OUT + 'cho_gom.tscn'; n = viet_canh(G, 'ChoGom', RES + 'nen.png', W0, D0, spawn=SP, gioi_min=(-43.4, -22.4), gioi_max=(43.4, 25.6), quai=False, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=MAT, hop_va_cham=HV, den=(), out=TEP)

# ======================== chim sẻ: ghép khung đứng, mổ, vỗ cánh ========================
def o_se(im, bay=False):                                                                    # ô 56 x 48: dáng đứng có bàn chân ở đúng giữa ô, hàng 45; dáng bay giữ nguyên khung gốc
    o = Image.new('RGBA', (56, 48)); im = im if bay else cat_(im)
    if bay: o.paste(im, ((56 - im.width) // 2, (48 - im.height) // 2), im); return o
    a = np.array(im)[-3:, :, 3] > 0; x = int(np.clip(round(28 - np.nonzero(a)[1].mean()), 0, 56 - im.width)); o.paste(im, (x, 46 - im.height), im); return o
_s = aP('se'); lb, _ = nd.label(np.array(_s)[..., 3] > 0, np.ones((3, 3))); _o = sorted([(q, i + 1) for i, q in enumerate(nd.find_objects(lb)) if (lb[q] == i + 1).sum() > 150], key=lambda q: q[0][1].start); SE = []
for q, i in _o: a = np.array(_s); a[lb != i] = 0; SE.append(Image.fromarray(a))
VC2 = [Image.open(AIP + f'se_bay_{i}.png').convert('RGBA') for i in range(8) if os.path.exists(AIP + f'se_bay_{i}.png')]; print('chim', len(SE), len(VC2)); KS = [o_se(SE[i]) for i in (0, 1, 2, 3)] + ([o_se(i, True) for i in VC2] or [o_se(cat_(SE[4]), True)])
_t = Image.new('RGBA', (56 * len(KS), 48)); [_t.paste(k, (56 * i, 0)) for i, k in enumerate(KS)]; _t.save(OUT + 'chim_se.png')

# ======================== cảnh ========================
c = open(TEP, encoding='utf8').read(); ER, SR_, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
for s_, i_ in (('nguoi_cho', 's_nguoi'), ('cong_canh', 's_cong'), ('do_hoa_nhe', 's_nhe'), ('loi_dan', 's_dan'), ('mat_cao', 's_cao'), ('gio_bien', 's_gio'), ('gio_cat', 's_cat'), ('hoi_nong', 's_hoi'), ('lua_chay', 's_lua'), ('hieu_ung_ren', 's_ren'), ('chum_ngan', 's_ngan'), ('chim_se', 's_se')): ext('Script', f'res://canh/{s_}.gd', i_)
ext('ArrayMesh', RES + 'mat_san.obj', 'm_nen'); [ext('ArrayMesh', RES + f'chum7_{i}.obj', f'm_c7_{i}') for i in range(7)]; ext('Shader', 'res://canh/khong_khi/vet_gio.gdshader', 'sh_vet'); ext('Shader', 'res://canh/khong_khi/vong_ngan.gdshader', 'sh_vong'); la_ho_duong(OUT + 'la_vang.png'); ext('Texture2D', RES + 'la_vang.png', 't_la'); ext('Texture2D', RES + 'chim_se.png', 't_se')
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
for k, bk in (('mat_cg', 2.6), ('mat_cay', 3.4), ('mat_mai', 4.6)): i_ = c.index(f'id="{k}"'); j_ = c.index('ban_kinh = 1.9', i_); c = c[:j_] + f'ban_kinh = {bk}' + c[j_ + 14:]
RANH = []
def R2(x0, x1, z0, z1, q=0.): RANH.append((x1 - x0, z1 - z0, (x0 + x1) / 2, (z0 + z1) / 2, q))
def doan_(a, b, day, lui=0.): L = math.hypot(b[0] - a[0], b[1] - a[1]); nx, nz = -(b[1] - a[1]) / L, (b[0] - a[0]) / L; RANH.append((L + .4, day, (a[0] + b[0]) / 2 + nx * lui, (a[1] + b[1]) / 2 + nz * lui, -math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))))
for e in (-1, 1): R2(*sorted((e * (BX - .02), e * (BX + .84))), BT[2] - .7, BT[1] + .9)
for a, b in DOAN: doan_(a, b, 2.0, .15)                                                      # vách chum: chặn cả trên lẫn dưới
for a, b in zip(TC_[::3], TC_[3::3] + [TC_[-1]]): a != b and doan_(a, b, 1.5, -.45)           # tường chum mé nam
for a, b in BO:
    if max(a[0], b[0]) < -46 or min(a[0], b[0]) > 46: continue
    RANH.append((math.hypot(b[0] - a[0], b[1] - a[1]) + .5, 1.0, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, -math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))))
N_.append('[node name="Ranh" type="StaticBody3D" parent="."]')
for i, (w, d, x_, z_, q) in enumerate(RANH): SR_.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, 40, {d:.2f})'); N_.append(f'[node name="Ranh{i}" type="CollisionShape3D" parent="Ranh"]{NL}position = Vector3({x_:.2f}, 6, {z_:.2f}){NL}' + (f'rotation_degrees = Vector3(0, {q:.2f}, 0){NL}' if q else '') + f'shape = SubResource("ranh_{i}")')
r2 = lambda x0, x1, z0, z1: f'Rect2({x0:g}, {z0:g}, {x1 - x0:g}, {z1 - z0:g})'
N_.append(f'[node name="MatTang" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}cao = {HT:g}{NL}da_giac = PackedVector2Array({", ".join(f"{x:.2f}, {z:.2f}" for x, z in [(-68, -60)] + V1[:4] + [(-KH_, -6.), (-KH_, BT[2]), (KH_, BT[2]), (KH_, -6.)] + V1[4:] + [(68, -60)])})')
N_.append(f'[node name="MatBac" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}cao = {HT:g}{NL}mat = {r2(0, .01, -99, -98.9)}{NL}bac = Array[Rect2]([{r2(-BX - .1, BX + .1, BT[2] - .02, BT[1])}]){NL}phia_thap = PackedStringArray("nam")')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_vet"]{NL}shader = ExtResource("sh_vet"){NL}shader_parameter/mau = Vector3(1.0, 0.94, 0.78)'); SR_.append(f'[sub_resource type="ShaderMaterial" id="m_vong"]{NL}shader = ExtResource("sh_vong")'); N_.append(f'[node name="Gio" type="Node3D" parent="."]{NL}script = ExtResource("s_gio"){NL}chat = SubResource("m_vet")'); N_.append(f'[node name="GioCat" type="Node3D" parent="."]{NL}script = ExtResource("s_cat"){NL}theo_cao = true')
def hu(ten, x, y, z, s, **k): N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}position = Vector3({x:.2f}, {y:.2f}, {z:.2f}){NL}script = ExtResource("{s}")' + ''.join(f'{NL}{a} = {b}' for a, b in k.items()))
for i, x in enumerate((-XH, XH)): hu(f'KhoiNha{i}', x, YD + 1.8, -27.4, 's_ren', kieu='"khoi"', co=.42)
cx, cz = SAP['chao'][:2]; hu('LuaBep', cx - 2.55, .22, cz + 1.02, 's_lua', co=.30, nang_den=.8, tam_den=3.0); hu('LuaBep2', cx - .75, .22, cz + 1.02, 's_lua', co=.28, nang_den=.6, tam_den=2.6); hu('HoiChao', cx - 2.55, 1.62, cz + .35, 's_hoi', co=.8); hu('HoiChao2', cx - .75, 1.62, cz + .35, 's_hoi', co=.65); hu('HoiBat', 33.0, 1.3, 1.8, 's_hoi', co=.28)
v3y = lambda ds: 'PackedVector3Array(' + ', '.join(f'{x:.3f}, {y:.3f}, {z:.3f}' for x, y, z in ds) + ')'
def dinh(k, x, z, px=0., pz=0., py=0.):                                                       # mặt trên cùng của khối k tại (x, z): để chim đậu đúng mặt đá, mặt gỗ
    v = np.array(MH[k].v, float).reshape(-1, 3, 3) + (px, py, pz); a, b, c_ = v[:, 0], v[:, 1], v[:, 2]; d = (b[:, 2] - c_[:, 2]) * (a[:, 0] - c_[:, 0]) + (c_[:, 0] - b[:, 0]) * (a[:, 2] - c_[:, 2]); ok = np.abs(d) > 1e-6; d = np.where(ok, d, 1)
    u = ((b[:, 2] - c_[:, 2]) * (x - c_[:, 0]) + (c_[:, 0] - b[:, 0]) * (z - c_[:, 2])) / d; w = ((c_[:, 2] - a[:, 2]) * (x - c_[:, 0]) + (a[:, 0] - c_[:, 0]) * (z - c_[:, 2])) / d; ok &= (u >= -1e-6) & (w >= -1e-6) & (u + w <= 1 + 1e-6)
    return float((u * a[:, 1] + w * b[:, 1] + (1 - u - w) * c_[:, 1])[ok].max()) if ok.any() else None
def tren_vach(x): z = tai_x([DOAN[0][0], DOAN[0][1], DOAN[1][1]], x) + .16; return (x, dinh('vach_chum_da', x, z), z)
DEN_ = (-36.2, 4.5); DAU = [tren_vach(-35.4), tren_vach(-31.6)] + [(DEN_[0] + dx, dinh('den_doi', DEN_[0] + dx, DEN_[1] + dz, DEN_[0], DEN_[1]), DEN_[1] + dz) for dx, dz in ((-.17, .12), (.50, .20))] + [tren_vach(-33.3)]; print('cho dau', [tuple(round(q, 2) for q in p) for p in DAU])
N_.append(f'[node name="ChimSe" type="Node3D" parent="."]{NL}script = ExtResource("s_se"){NL}anh = ExtResource("t_se"){NL}ti = 0.40{NL}cho = {v3y([(-33.7, .01, 2.0), (-31.7, .01, 2.3), (-34.7, .01, 3.3), (-32.7, .01, 4.3), (-32.5, .01, 3.1)])}{NL}dau = {v3y(DAU)}')
# đàn thứ hai: nhặt hạt cỏ khô ở bãi cát phía nam sân tròn, đậu trên miệng và nắp chum của tường chum
def tren_chum(x0):                                                                          # cái chum gần x0 nhất: đậu lên vành phía sau, thân chim không che vào miệng chum nên thấy rõ chân
    x, z = min(_da, key=lambda q: abs(q[0] - x0) + abs(q[1] - 26.) * .2); ds = [(dinh('tuong_chum', x + dx, z + dz) or 0, -abs(dx), dx, dz) for dx in (-.14, 0., .14) for dz in np.arange(-.56, -.05, .02)]; y, _, dx, dz = max(ds); return (x + dx, y, z + dz)
DAU2 = [tren_chum(x) for x in (-6.4, -2.6, 1.0, 3.6, 7.0, -9.8)]; print('dau chum', [tuple(round(q, 2) for q in p) for p in DAU2])
N_.append(f'[node name="ChimSe2" type="Node3D" parent="."]{NL}script = ExtResource("s_se"){NL}anh = ExtResource("t_se"){NL}ti = 0.40{NL}hat = 71{NL}cho = {v3y([(-4.4, .01, 21.9), (-1.9, .01, 22.9), (.7, .01, 21.4), (2.4, .01, 23.0), (4.3, .01, 22.0), (-3.2, .01, 23.6)])}{NL}dau = {v3y(DAU2)}')
# ---- người ----
DX = 'huong_dung = "xuong"'; RG = lambda v, n_, them='': f'rieng = {v}\n{DX}\nnhip = {n_}' + them
GO_ = [(TC[0] + (RB_ + .52) * math.cos(math.radians(90 + (a - 90) * .82 + 11)), TC[1] + (RB_ + .52) * math.sin(math.radians(90 + (a - 90) * .82 + 11))) for _, _, a, _, _ in C7]; DG = [(x, z, 3.4, 'rieng') for x, z in GO_]; DG = DG + DG[-2:0:-1]      # đi dọc bệ gõ từng cái rồi quay lại; đứng chếch bên trái cái chum
NGUOI = [('CoBanBat', 'co_ban_bat', (-11.2, YT, -16.6), RG(.55, 3.5)), ('OngNanTho', 'ong_nan_tho', (11.2, YT, -16.6), RG(.6, 4.0)), ('OngBanChum', 'ong_ban_chum', (-25.2, YT, -8.9), RG(.4, 5.0)), ('BeGoChum', 'be_go_chum', DG, 'co = 0.68\ntoc = 1.1\nnhip = 3.6'),
         ('BanHatGiong', 'ban_nam', (-20.8, 0, 1.4), RG(.4, 6.0)), ('BaBanChao', 'ba_gia', (21.0, 0, 1.4), 'rieng = 0.0\n' + DX), ('CoBanVaiGom', 'ban_nu', (-17.2, 0, 22.8), RG(.4, 6.0)), ('KhachMuaGom', 'ban_gom', (17.0, 0, 22.9), RG(.5, 4.0)), ('LinhLoiDong', 'linh_thach_son', (39.8, 0, 4.4), RG(.25, 5.0)),
         ('PhuGanhGom', 'phu_ganh', [(-37., 10.4, 3., 'len'), (-14., 10.2, 0, ''), (-6.2, 6.6, 0, ''), (-2.4, 3.6, 0, ''), (2.4, 3.6, 0, ''), (6.2, 6.6, 0, ''), (14., 7.8, 0, ''), (34., 7.6, 3., 'len'), (14., 7.0, 0, ''), (5.6, 5.4, 0, ''), (0., 2.8, 0, ''), (-5.6, 5.4, 0, ''), (-14., 8.6, 0, '')], 'toc = 1.35')]
def v3(ds): return 'PackedVector3Array(' + ', '.join(f'{x:.4g}, 0, {z:.4g}' for x, z in ds) + ')'
for ten, a_, cho, them in NGUOI:
    if not any(f'"n_{a_}"' in e for e in ER): ext('Texture2D', f'res://canh/nguoi/{a_}.png', f'n_{a_}'); ext('Texture2D', f'res://canh/nguoi/{a_}_khoi.png', f'k_{a_}')
    vt_ = f'position = Vector3({cho[0]:.2f}, {cho[1]:.2f}, {cho[2]:.2f}){NL}' if isinstance(cho, tuple) else f'duong = {v3([d[:2] for d in cho])}{NL}dung_tai = PackedFloat32Array({", ".join(str(d[2]) for d in cho)}){NL}nhin_tai = PackedStringArray({", ".join(chr(34) + d[3] + chr(34) for d in cho)}){NL}'
    N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_nguoi"){NL}{vt_}anh = ExtResource("n_{a_}"){NL}khoi = ExtResource("k_{a_}"){NL}{them}')
f32 = lambda ds: 'PackedFloat32Array(' + ', '.join(f'{v:.3f}' for v in ds) + ')'
N_.append(f'[node name="ChumNgan" type="Node3D" parent="." node_paths=PackedStringArray("be")]{NL}script = ExtResource("s_ngan"){NL}be = NodePath("../BeGoChum"){NL}luoi = Array[Mesh]([{", ".join(f"ExtResource({chr(34)}m_c7_{i}{chr(34)})" for i in range(7))}]){NL}cho = {v3y([(x, HB_, z) for x, z, *_ in C7])}{NL}to = {f32([q[3] for q in C7])}{NL}cao = {f32([q[4] for q in C7])}{NL}chat = SubResource("mat_cc"){NL}chat_vong = SubResource("m_vong")')
N_.append(f'[node name="LoiDan" type="Node" parent="."]{NL}script = ExtResource("s_dan"){NL}chu = "Chợ Gốm. Hàng nghìn cái chum cái bát, không có hai cái nào kêu giống nhau."')
# ---- cổng ----
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, x_, z_, w, d, kh, them in (('Tay', -43.2, ZD, 1.0, 6.6, 'toi = "res://canh/tho/pho_bac_thang/pho_bac_thang.tscn"\ncong_den = "Dong"', 'vao = Vector3(4, 0, 0)\nhuong_vao = "phai"'), ('Dong', 43.2, ZD, 1.0, 6.6, 'khoa = "Đường sang Làng Thợ Gốm chưa mở."', 'vao = Vector3(-4, 0, 0)\nhuong_vao = "trai"')):
    SR_.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 40, {d})'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_:g}, 0, {z_:g}){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{kh}{NL}{them}'); N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 0.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR_) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.80, 0.66, 0.46, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.95, 0.84, 0.64, 1)'), ('light_color = Color(1, 0.92, 0.78, 1)', 'light_color = Color(1, 0.92, 0.76, 1)'),
               ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 62.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 80.0'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.03'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\nanh_hoa = ExtResource("t_la")\ncay_roi = PackedStringArray("tao_tau", "hong_lon", "cay_hong")\nco_buom = false\n\n[node name="ChienDau"')): sua(a_, b_)
sua('mesh = SubResource("mesh_nen")' + NL, 'mesh = ExtResource("m_nen")' + NL + 'material_override = SubResource("mat_nen")' + NL + 'cast_shadow = 0' + NL)
for k in ('ruong_ke', 'mat_tuong', 'mat_doi', 'co_kho', 'co_kho_n', 'co_lau', 'co_lau_n', 'day_leo', 'day_leo_n', 'bo_ruong'): sua(f'mesh = ExtResource("m_{k}")' + NL, f'mesh = ExtResource("m_{k}")' + NL + 'cast_shadow = 0' + NL, -1)
open(TEP, 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat; atlas', at.cur, at2.cur, 'ranh', len(RANH), 'nguoi', len(NGUOI), 'tam giac', sum(len(MH[p[0]].v) // 3 for p in P), {k: len(m.v) // 3 for k, m in MH.items() if len(m.v) > 9000})
