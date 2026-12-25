# Phần cuối của tools/hac_pho_ma.py (chạy từ tệp đó): đặt vật, va chạm, người, Ma Ảnh, quạ, đèn, sương, tro, cổng.
P = []
def add(k, x, z, y=0., q=0.): P.append((k, x, y, z, q))
for k in ('nha_sau', 'te_dan', 'pho_xa', 'mat_tren', 'tuong_ke', 'bac_thang', 'ham', 'gach_do', 'tuong_gay', 'xuong_cho', 'ong_khoi'): add(k, 0, 0)
for k, (x, z, w) in NHA.items(): add('nha_' + k, x, z); add('mai_' + k, x, z); k != 'hoang' and add('den_' + k, x, z)
NX, NZ, _ = NHA['bua']; add('day_bua', NX, NZ); add('gieng', GX, GZ); add('canh_bac', XT + .5, ZT[0] + .35, 0, 12); add('canh_nam', XT + .5, ZT[1] + .1, 0, -14); add('cua_thanh', -9.8, 32.7)
TIM = [(s * 12.4, z, q) for z in (-9., 7.) for s, q in ((-1, 0), (1, 180))]
for x, z, q in TIM: add('cot_tim', x, z, 0, q)
GIO = [(-9.4, -34.6), (9.4, -34.6)]; COMCX = [(-13.4, -34.4), (13.4, -34.4)]
for x, z in GIO: add('gio_lua', x, z, HT)
for x, z in COMCX: add('co_ma_cung', x, z, HT)
for z in ZT: add('den_tru', XT, z, 3.84)
BON = (-11.4, 21.6); add('bon_cay', *BON); add('cay_so_n', BON[0], BON[1] + .1, .5)
CAY = [('cay_so', -37., -23.6), ('cay_so_n', 37.0, -23.6), ('cay_so', 37.6, 7.6), ('cay_so_n', -37.2, 11.2)]
for k, x, z in CAY: add(k, x, z)
CHUM = [(0, 34.4, -11.4), (1, 35.8, -12.5), (2, -17.6, 22.3), (0, 33.4, 22.6), (1, 34.8, 21.7), (2, 33.6, -12.7)]
for i, x, z in CHUM: add(f'chum_{i}', x, z)
g = np.random.default_rng(34)
def trong_co(x, z):                                                                        # chỗ được mọc cỏ: tránh đường, sân, nhà, đồ
    return abs(x) > DN + .7 and not (DN0 - .7 < z < DN1 + .7 and x > HX1) and tam_canh(np.array(x), np.array(z), SA, SB, SC) > .6 and not (x < -29.6 and -11 < z < 5.4) and not (abs(x) < 8.6 and z < -22.6) and all(not (abs(x - a) < w / 2 + 1.2 and b - 6 < z < b + 5.2) for a, b, w in NHA.values()) and all(math.hypot(x - a, z - b) > 1.4 for _, a, b in CHUM) and math.hypot(x - BON[0], z - BON[1]) > 3
for x, z, n in ((-17, -20, 3), (-14.4, -13.4, 2), (-19, -7.4, 3), (15.4, -21, 3), (17.4, -11.6, 2), (-9, 13.4, 3), (-16.4, 12.0, 3), (9.6, 13.6, 3), (16.6, 9.4, 3), (33.6, 9.6, 2), (-22, 7.4, 2), (-35.6, 26.6, 3), (-24, 29.6, 3), (-13.6, 28.6, 2), (14.6, 27.4, 3), (24.4, 30, 3), (33.6, 28.2, 3), (-35.8, -14.4, 2), (36.2, -16, 3), (-31, -26.6, 3), (30.6, -26.4, 3), (-16, -27, 3), (15, -27.2, 3), (8, 28.6, 2), (-7.6, 17, 2), (7.4, 20.6, 2), (38, -6, 2), (39, 5, 2), (-38.6, 7.6, 2), (10.6, 19.4, 2)):
    for j in range(n): x_, z_ = x + g.uniform(-1.6, 1.6), z + g.uniform(-1.0, 1.0); trong_co(x_, z_) and add(('co_kho', 'co_kho_n', 'co_lau_n', 'co_kho')[int(g.integers(4))], x_, z_)
for x in np.arange(-40, 41, 5.0): x_ = x + g.uniform(-1.4, 1.4); abs(x_) > 9.2 and add(('co_kho_n', 'co_kho')[int(g.integers(2))], x_, -29.0 + g.uniform(-.2, .3))
moc('dat'); dung = {p[0] for p in P} | {'mat_san', 'coi_da'}
for k in list(MH): MH[k].save(OUT + f'{k}.obj') if k in dung else MH.pop(k)
at.im.save(OUT + 'bang_mau.png'); at2.im.save(OUT + 'bang_san.png'); at3.im.save(OUT + 'bang_xa.png'); san_ = ['mat_tren']; mesh = {k: RES + f'{k}.obj' for k in MH if k != 'coi_da'}
HV = dict(cot_tim=[(1.2, 1.2, 0, 0)], gio_lua=[(1.7, 1.7, 0, 0)], co_ma_cung=[(1.1, 1.1, 0, 0)], cay_so=[(1.7, 1.3, 0, -.1)], bon_cay=[(4.3, 4.3, 0, 0)], chum_0=[(1.6, 1.4, 0, 0)], chum_1=[(1.3, 1.1, 0, 0)], chum_2=[(1.45, 1.25, 0, 0)], cua_thanh=[(5.2, .8, 0, 0)])
SP = (0., 28.4); cay_ = [k for k in MH if k.startswith(('cay_', 'co_', 'day_bua', 'cot_tim', 'den_mai', 'den_thuoc', 'den_bua'))]; mai_ = [k for k in MH if k.startswith('mai_')]; tuong_ = [k for k in MH if k.startswith('nha_') and k != 'nha_sau'] + ['ham', 'xuong_cho']; xa_ = ['nha_sau', 'te_dan', 'ong_khoi', 'pho_xa']; gay_ = ['gach_do', 'tuong_gay', 'cua_thanh']
MAT = {'mat_cc': (RES + 'bang_mau.png', [k for k in MH if k not in cay_ + mai_ + tuong_ + san_ + xa_ + gay_ + ['mat_san', 'coi_da']]), 'mat_bs': (RES + 'bang_san.png', san_), 'mat_cay': (RES + 'bang_mau.png', cay_), 'mat_cg': (RES + 'bang_mau.png', tuong_), 'mat_mai': (RES + 'bang_mau.png', mai_), 'mat_xa': (RES + 'bang_xa.png', xa_), 'mat_gay': (RES + 'bang_xa.png', gay_)}
TEP = OUT + 'pho_ma.tscn'; n = viet_canh(G, 'PhoMa', RES + 'nen.png', W0, D0, spawn=SP, gioi_min=(-42., -34.), gioi_max=(42.4, 34.6), quai=False, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=MAT, hop_va_cham=HV, den=(), out=TEP)
import shutil
for t_ in ('qua.png', 'tro.png', 'suong.png'): shutil.copy(G + '/canh/hac_vuc/cong_do/' + t_, OUT + t_)      # quạ, tàn tro, sương dùng chung hình với Cổng Đổ

# ======================== cảnh ========================
c = open(TEP, encoding='utf8').read(); ER, SR_, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
for s_, i_ in (('nguoi_cho', 's_nguoi'), ('ma_anh', 's_ma'), ('coi_quay', 's_coi'), ('cong_canh', 's_cong'), ('do_hoa_nhe', 's_nhe'), ('loi_dan', 's_dan'), ('mat_cao', 's_cao'), ('gio_bien', 's_gio'), ('chim_se', 's_se'), ('lua_hon', 's_lua'), ('tro_bay', 's_tro')): ext('Script', f'res://canh/{s_}.gd', i_)
ext('ArrayMesh', RES + 'mat_san.obj', 'm_nen'); ext('ArrayMesh', RES + 'coi_da.obj', 'm_coi'); ext('Shader', 'res://canh/khong_khi/vet_gio.gdshader', 'sh_vet'); ext('Shader', 'res://canh/khong_khi/suong.gdshader', 'sh_suong'); ext('Texture2D', RES + 'suong.png', 't_suong'); ext('Shader', 'res://canh/khong_khi/quang_tron.gdshader', 'sh_quang'); ext('Texture2D', RES + 'qua.png', 't_qua'); ext('Texture2D', RES + 'tro.png', 't_tro')
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
for k, bk in (('mat_cg', 3.0), ('mat_cay', 3.2), ('mat_mai', 4.6), ('mat_gay', 3.0)): i_ = c.index(f'id="{k}"'); j_ = c.index('ban_kinh = 1.9', i_); c = c[:j_] + f'ban_kinh = {bk}' + c[j_ + 14:]
RANH = []
def R2(x0, x1, z0, z1, q=0.): RANH.append((x1 - x0, z1 - z0, (x0 + x1) / 2, (z0 + z1) / 2, q))
for e in (-1, 1):
    S2 = lambda a, b, z0, z1: R2(*sorted((e * a, e * b)), z0, z1); S2(BX + .95, 46, ZB1 - .25, ZK + .6); S2(BX - .02, BX + 1.35, ZB1 - .5, ZB0 + 1.0); S2(BX + 1.3, 46, -38, ZB1); S2(4.9, 13.5, 33.0, 36.6)
R2(-9, 9, -38, -35.6)
for k, (x, z, w) in NHA.items():                                                            # thân nhà và đồ trước cửa
    w /= 2; R2(x - w - .15, x + w + .15, z - 5.1, z + (2.3 if k == 'hoang' else .75)); k != 'hoang' and [R2(*sorted((x + s * (w + .15), x + s * dict(thuoc=3.9, mai=4.1, bua=3.2)[k])), z + .6, z + 2.3) for s in (-1, 1)]
x, z, _ = NHA['thuoc']; R2(x - 3.05, x + 3.05, z + 2.65, z + 3.6); R2(x - 4, x - 3, z + 2.0, z + 3.4); R2(x + 3, x + 4, z + 2.0, z + 3.4)
x, z, _ = NHA['mai']; R2(x + CX_ - 1.5, x + CX_ + 2.0, z + .7, z + 3.2); R2(x + .6, x + 3.7, z + .7, z + 2.3); R2(x + 3.9, x + 6.1, z + 2.6, z + 3.6)
x, z, _ = NHA['bua']; R2(x - 1.75, x + 1.75, z + 1.7, z + 2.8)
for k in range(5): a = -1 + (2 * k + 1) / 5; w_ = 1.95 * math.sqrt(1 - a * a); R2(GX - w_, GX + w_, GZ + 1.95 * (a - .2), GZ + 1.95 * (a + .2))
R2(-46, HX1 + .3, DN0 - 1.15, DN0 + .05); R2(-46, HX1 + .3, DN1 - .05, DN1 + 1.15); [R2(XT - .95, XT + .95, z - .95, z + .95) for z in ZT]; R2(-46, XH, DN0 - 1.9, DN0); R2(-46, XH, DN1, DN1 + 2.0); R2(-46, -40.4, DN0, DN1)
for x0, z0, q in ((XT + .5, ZT[0] + .35, 12), (XT + .5, ZT[1] + .1, -14)): a = math.radians(q); [R2(x0 + math.cos(a) * t - .3, x0 + math.cos(a) * t + .3, z0 - math.sin(a) * t - .28, z0 - math.sin(a) * t + .28) for t in np.arange(.4, 4.3, .55)]
R2(-36.2, -27.3, -10.1, -8.4)
for q, H in zip(DONG, HD):                                                                  # đống gạch: chặn đúng phần cao quá đầu gối
    zz = q[1] - q[3] - .4
    while zz < q[1] + q[3] + .4: xs_ = [x for x in np.arange(q[0] - q[2], q[0] + q[2] + .1, .3) if H(x, zz + .4) > .16]; xs_ and R2(min(xs_), max(xs_), zz, zz + .8); zz += .8
for s in (-1, 1): R2(*sorted((s * 42.0, s * 47)), -34, DN0 - .3); R2(*sorted((s * 42.0, s * 47)), DN1 + .3, 38); R2(*sorted((s * 12.6, s * 44)), 35.0, 38)
[R2(x - .42, x + .42, z - .30, z + .30) for x, z in ((-25.9, 22.5), (28.6, 21.9), (20.8, -9.), (-24.6, -6.), (10.4, -20.6))]      # chân người đứng yên
N_.append('[node name="Ranh" type="StaticBody3D" parent="."]')
for i, (w, d, x_, z_, q) in enumerate(RANH): SR_.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, 40, {d:.2f})'); N_.append(f'[node name="Ranh{i}" type="CollisionShape3D" parent="Ranh"]{NL}position = Vector3({x_:.2f}, 6, {z_:.2f}){NL}shape = SubResource("ranh_{i}")')
r2 = lambda x0, x1, z0, z1: f'Rect2({min(x0, x1):g}, {z0:g}, {abs(x1 - x0):g}, {z1 - z0:g})'
N_.append(f'[node name="CaoTren" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}cao = {HT:g}{NL}mat = {r2(-68, 68, -64, ZB1 + .02)}{NL}bac = Array[Rect2]([{r2(-BX - .1, BX + .1, ZB1, ZB0)}]){NL}phia_thap = PackedStringArray("nam")')
N_.append(f'[node name="CaoHam" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}cao = {-HS:g}{NL}mat = {r2(-50, HX0 + .02, DN0, DN1)}{NL}bac = Array[Rect2]([{r2(HX0, HX1, DN0, DN1)}]){NL}phia_thap = PackedStringArray("dong")')
for k, (x, z, w) in NHA.items(): N_.append(f'[node name="Hien_{k}" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}cao = 0.14{NL}mat = {r2(x - w / 2 - .5, x + w / 2 + .5, z - 5.2, z + dict(hoang=2.5, thuoc=4.0).get(k, 3.9))}')
# ---- gió, sương, tro, đèn tím ----
v3y = lambda ds: 'PackedVector3Array(' + ', '.join(f'{x:.3f}, {y:.3f}, {z:.3f}' for x, y, z in ds) + ')'
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_vet"]{NL}shader = ExtResource("sh_vet"){NL}shader_parameter/mau = Vector3(0.80, 0.72, 0.86)'); N_.append(f'[node name="Gio" type="Node3D" parent="."]{NL}script = ExtResource("s_gio"){NL}chat = SubResource("m_vet")')
N_.append(f'[node name="TroBay" type="Node3D" parent="."]{NL}script = ExtResource("s_tro"){NL}anh = ExtResource("t_tro"){NL}so = 54')
for ten, x, y, z, w, h, k in (('SuongTeDan', 0, HT + 1.6, -39.4, 110, 4.6, 1), ('SuongTeDanXa', 8, HT + 3.6, -47, 130, 8.0, 0), ('SuongNuaXa', -10, HT + 6.0, -57, 130, 10.0, 1), ('SuongKe', -24, 1.15, -28.4, 30, 2.4, 2), ('SuongKeD', 24, 1.15, -28.4, 30, 2.4, 2), ('SuongSan', 0, .95, 5.6, 34, 2.0, 2), ('SuongTayNam', -30, 1.1, 30.6, 26, 2.2, 0), ('SuongDongNam', 30, 1.1, 30.6, 26, 2.2, 0), ('SuongDong', 41, 1.2, -5.0, 14, 2.4, 2), ('SuongNam', 0, 1.2, 37.6, 90, 2.6, 0)):
    toc, manh = ((.010, .30), (-.008, .40), (.012, .20))[k]; lap = max(1, round(w / 21.3 * (2.4 / h) ** .5, 2))
    SR_.append(f'[sub_resource type="ShaderMaterial" id="m_{ten}"]{NL}render_priority = 1{NL}shader = ExtResource("sh_suong"){NL}shader_parameter/anh = ExtResource("t_suong"){NL}shader_parameter/lap = Vector2({lap}, 1){NL}shader_parameter/toc = {toc}{NL}shader_parameter/manh = {manh}{NL}shader_parameter/mau = Color(0.74, 0.66, 0.79, 1)')
    SR_.append(f'[sub_resource type="QuadMesh" id="{ten}_q"]{NL}material = SubResource("m_{ten}"){NL}size = Vector2({w}, {h})'); N_.append(f'[node name="{ten}" type="MeshInstance3D" parent="."]{NL}position = Vector3({x}, {y:g}, {z}){NL}cast_shadow = 0{NL}mesh = SubResource("{ten}_q")')
for i_, mau in (('quang', '0.62, 0.30, 0.95'), ('quang_c', '0.95, 0.52, 0.20')): SR_.append(f'[sub_resource type="ShaderMaterial" id="m_{i_}"]{NL}render_priority = 2{NL}shader = ExtResource("sh_quang"){NL}shader_parameter/mau = Color({mau}, 1)'); SR_.append(f'[sub_resource type="QuadMesh" id="q_{i_}"]{NL}material = SubResource("m_{i_}")')
def quang(ten, x, y, z, to, k='quang'): N_.append(f'[node name="{ten}" type="MeshInstance3D" parent="."]{NL}transform = Transform3D({to:g}, 0, 0, 0, {to:g}, 0, 0, 0, {to:g}, {x:g}, {y:.2f}, {z:g}){NL}cast_shadow = 0{NL}mesh = SubResource("q_{k}")')
def den(ten, x, y, z, mau, nang, tam): N_.append(f'[node name="{ten}" type="OmniLight3D" parent="."]{NL}position = Vector3({x:g}, {y:.2f}, {z:g}){NL}light_color = Color({mau}, 1){NL}light_energy = {nang:g}{NL}omni_range = {tam:g}{NL}distance_fade_enabled = true{NL}distance_fade_begin = 38.0{NL}distance_fade_length = 8.0')
for i, (x, z, q) in enumerate(TIM): xx = x + (1.06 if q == 0 else -1.06); quang(f'QuangCot{i}', xx, YDT, z, 4.2); den(f'DenCot{i}', xx, YDT - .3, z + .5, '0.66, 0.38, 1', 1.5, 6.5)
for i, z in enumerate(ZT): quang(f'QuangTru{i}', XT, 4.55, z, 3.6)
den('DenHam', XT + .6, 3.6, -1, '0.66, 0.38, 1', 1.6, 7.0)
for i, (x, z) in enumerate(GIO): N_.append(f'[node name="LuaTim{i}" type="Node3D" parent="."]{NL}position = Vector3({x:g}, {HT + YLUA:.2f}, {z:g}){NL}script = ExtResource("s_lua"){NL}co = 1.2{NL}nang_den = 1.7{NL}tam_den = 8.0'); quang(f'QuangTim{i}', x, HT + YLUA + .5, z, 6.4)
for k, b in (('mai', 4.1), ('thuoc', 3.9), ('bua', 3.2)): x, z, _ = NHA[k]; den('DenNha_' + k, x, 3.1, z + 3.3, '1, 0.66, 0.32', 2.3, 7.6); [quang(f'QuangNha_{k}{s + 1}', x + s * (b + .6), 3.55, z + 2.6, 2.5, 'quang_c') for s in (-1, 1)]
x, z, _ = NHA['mai']; N_.append(f'[node name="CoiDa" type="Node3D" parent="."]{NL}position = Vector3({x + CX_:.2f}, {CY_:.2f}, {z + CZ_:.2f}){NL}script = ExtResource("s_coi"){NL}luoi = ExtResource("m_coi"){NL}chat = SubResource("mat_cc")')
# ---- quạ: trên mái nhà bỏ hoang và bãi gạch ----
def dinh(k, x, z, px=0., pz=0., py=0.):
    v = np.array(MH[k].v, float).reshape(-1, 3, 3) + (px, py, pz); a, b, c_ = v[:, 0], v[:, 1], v[:, 2]; d = (b[:, 2] - c_[:, 2]) * (a[:, 0] - c_[:, 0]) + (c_[:, 0] - b[:, 0]) * (a[:, 2] - c_[:, 2]); ok = np.abs(d) > 1e-6; d = np.where(ok, d, 1)
    u = ((b[:, 2] - c_[:, 2]) * (x - c_[:, 0]) + (c_[:, 0] - b[:, 0]) * (z - c_[:, 2])) / d; w = ((c_[:, 2] - a[:, 2]) * (x - c_[:, 0]) + (a[:, 0] - c_[:, 0]) * (z - c_[:, 2])) / d; ok &= (u >= -1e-6) & (w >= -1e-6) & (u + w <= 1 + 1e-6)
    return float((u * a[:, 1] + w * b[:, 1] + (1 - u - w) * c_[:, 1])[ok].max()) if ok.any() else None
hx, hz, _ = NHA['hoang']; noc = lambda x: (x, dinh('mai_hoang', x, hz - 1.3, hx, hz), hz - 1.3)
QUA_ = [('QuaMai', [(-19.4, 0., -8.4), (-18.0, 0., -9.6), (-17.2, 0., -7.6), (-20.6, 0., -7.4)], [noc(-29.4), noc(-27.2), noc(-25.0), noc(-23.9)], 27, .8)]
for ten, ch, da_, hat, so in QUA_: print(ten, [tuple(round(v, 2) for v in p) for p in da_]); N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_se"){NL}anh = ExtResource("t_qua"){NL}ti = 0.46{NL}so = {so}{NL}hat = {hat}{NL}cho = {v3y(ch)}{NL}dau = {v3y(da_)}')
# ---- người, Ma Ảnh ----
DX = 'huong_dung = "xuong"'; RG = lambda v, n_, them='': f'rieng = {v}\n{DX}\nnhip = {n_}' + them
NGUOI = [('ThoMaiXuong', 'tho_mai_xuong', (-25.9, .14, 22.5), RG(.8, 3.4)), ('BaVeBua', 'ba_ve_bua', (28.6, .14, 21.9), RG(.75, 3.2)), ('NguoiGiuQuay', 'nguoi_giu_quay', (26., .14, -13.0), RG(.6, 3.2, '\nxa_them = 1.4')), ('NguoiDoiThuoc', 'nguoi_doi_thuoc', (20.8, 0., -9.0), RG(.6, 3.2)),
         ('LinhGacHam', 'linh_ma_cung', (-24.6, 0., -6.0), RG(.25, 4.4)), ('LinhPhoMa', 'linh_ma_cung', (10.4, 0., -20.6), RG(.22, 4.6))]
MA = [('MaAnhGanh', 'phu_ganh', [(-2.6, 30.), (-2.6, 9.), (-6.6, 4.2), (-2.6, 9.)], .85), ('MaAnhBa', 'ba_gia', [(38., .6), (17.4, .6)], .55),
      ('MaAnhThuSinh', 'thu_sinh', [(-25.8, -12.0), (-20.4, -10.6), (-16.8, -3.2), (-8.6, -2.6), (-16.8, -3.2), (-20.4, -10.6)], .7, {0: (5., 'len'), 3: (3., 'phai')}),      # về nhà cũ, đứng trước cửa đóng ván rồi lại quay ra giếng
      ('MaAnhCo', 'tieu_thu', [(2.4, -21.6), (2.4, -8.4), (17.6, -5.6), (23.6, -7.0), (23.6, -10.1), (23.6, -7.0), (17.6, -5.6), (2.4, -8.4)], .75, {0: (2., 'len'), 4: (6., 'len')})]      # vẫn ra xếp hàng trước quầy thuốc
def v3(ds): return 'PackedVector3Array(' + ', '.join(f'{x:.4g}, 0, {z:.4g}' for x, z in ds) + ')'
def nap(a_):
    if not any(f'"n_{a_}"' in e for e in ER): ext('Texture2D', f'res://canh/nguoi/{a_}.png', f'n_{a_}'); ext('Texture2D', f'res://canh/nguoi/{a_}_khoi.png', f'k_{a_}')
for ten, a_, cho, them in NGUOI: nap(a_); N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_nguoi"){NL}position = Vector3({cho[0]:.2f}, {cho[1]:.2f}, {cho[2]:.2f}){NL}anh = ExtResource("n_{a_}"){NL}khoi = ExtResource("k_{a_}"){NL}{them}')
for ten, a_, ds, toc, *viec in MA: nap(a_); viec = viec[0] if viec else {}; them = viec and f'{NL}dung_tai = PackedFloat32Array({", ".join(str(viec.get(i, (0.,))[0]) for i in range(len(ds)))}){NL}nhin_tai = PackedStringArray({", ".join(chr(34) + (viec[i][1] if i in viec else "") + chr(34) for i in range(len(ds)))})' or ''; N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_ma"){NL}duong = {v3(ds)}{NL}anh = ExtResource("n_{a_}"){NL}khoi = ExtResource("k_{a_}"){NL}toc = {toc}{NL}hay_dung = 0.0{them}')
N_.append(f'[node name="LoiDan" type="Node" parent="."]{NL}script = ExtResource("s_dan"){NL}chu = "Phế Thành: Phố Ma. Bốn ngả, một cái giếng đậy nắp. Bóng người đi ngang không ngoái lại."')
# ---- cổng ----
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, x_, z_, w, d, kh, them in (('Nam', 0., 34.4, 8.0, 1.2, 'toi = "res://canh/hac_vuc/cong_do/cong_do.tscn"\ncong_den = "Bac"', 'vao = Vector3(0, 0, -4)\nhuong_vao = "len"'), ('Bac', 0., -34.4, 8.4, 1.2, 'toi = "res://canh/hac_vuc/te_dan/te_dan.tscn"\ncong_den = "Nam"', 'vao = Vector3(0, 0, 3.6)\nhuong_vao = "xuong"'),
                                   ('Dong', 42.2, -1., 1.2, 5.6, 'khoa = "Đường sang Luyện Huyết Đường chưa mở."', 'vao = Vector3(-3.4, 0, 0)\nhuong_vao = "trai"'), ('Tay', -38.6, -1., 1.2, 5.8, 'khoa = "Hầm Ngục Ma chưa cho ai xuống."', 'vao = Vector3(4, 0, 0)\nhuong_vao = "phai"')):
    SR_.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 40, {d})'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_:g}, 0, {z_:g}){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{kh}{NL}{them}'); N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 0.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR_) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.52, 0.47, 0.57, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.55, 0.50, 0.60, 1)'), ('light_color = Color(1, 0.92, 0.78, 1)', 'light_color = Color(1.0, 0.95, 0.95, 1)'), ('ambient_light_color = Color(0.66, 0.72, 0.9, 1)', 'ambient_light_color = Color(0.80, 0.78, 0.82, 1)'),
               ('adjustment_saturation = 1.1', 'adjustment_saturation = 1.0'), ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 62.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 80.0'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.03'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\ncay_roi = PackedStringArray("khong_co")\nco_buom = false\nco_tia = false\nmau_hat = Color(0.72, 0.5, 1, 0.6)\n\n[node name="ChienDau"')): sua(a_, b_)
sua('script = ExtResource("mq")\n', 'script = ExtResource("mq")\nvung_lui = Rect2(-8, -36, 16, 10)\nlui_them = 1.25\n')
sua('mesh = SubResource("mesh_nen")' + NL, 'mesh = ExtResource("m_nen")' + NL + 'material_override = SubResource("mat_nen")' + NL + 'cast_shadow = 0' + NL)
for k in ('mat_tren', 'co_kho', 'co_kho_n', 'co_lau_n', 'nha_sau', 'pho_xa', 'te_dan', 'ong_khoi'): f'mesh = ExtResource("m_{k}")' + NL in c and sua(f'mesh = ExtResource("m_{k}")' + NL, f'mesh = ExtResource("m_{k}")' + NL + 'cast_shadow = 0' + NL, -1)
open(TEP, 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat; atlas', at.cur, at2.cur, at3.cur, 'ranh', len(RANH), 'nguoi', len(NGUOI), 'tam giac', sum(len(MH[p[0]].v) // 3 for p in P))
