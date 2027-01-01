# Phần cuối của tools/hac_cong_do.py (chạy từ tệp đó): đặt vật, va chạm, người, quạ, quỷ nhỏ, lửa tím, sương, tro, cổng.
P = []
def add(k, x, z, y=0., q=0.): P.append((k, x, y, z, q))
for k in ('tuong_thanh', 'khoi_cong', 'khung_go', 'mai_cong', 'dong_keo', 'gach_tay', 'gach_dong', 'nha_sau', 'pho_xa'): add(k, 0, 0, HT)
for k in ('mat_tren', 'tuong_ke', 'bac_thang', 'gach_thap', 'mai_thap', 'xa_thap', 'suon_quy', 'da_den'): add(k, 0, 0)
CUAX, CUAZ = 8.5, ZC + 1.2 + 2.25; GIO = [(-10.4, -12.8), (10.4, -12.8)]; COMCX = [(-15.2, -13.), (15.2, -13.)]
add('tram_gac', TX_, TZ_, HT); add('mai_tram', TX_, TZ_, HT); add('gia_thuong', -29.2, -16.2, HT); add('cua_do', CUAX, CUAZ, HT)
for x, z in GIO: add('gio_lua', x, z, HT)
for x, z in COMCX: add('co_ma_cung', x, z, HT)
CAY = [('cay_so', -38., -3.), ('cay_so_n', 37.4, -2.6), ('cay_so', 35.4, 22.6), ('cay_so_n', -15.4, 26.6)]
for k, x, z in CAY: add(k, x, z)
COC = [(s * 6.4, z) for z in (19., 25., 31.) for s in (-1, 1)] + [(-40., 14.), (-32., 14.)]
for i, (x, z) in enumerate(COC): add(f'coc_{i % 3}', x, z)
add('den_giay', -41.4, 4.2); add('gach_moi', -31.0, -22.2, HT); add('do_ke_moi', 23.6, -19.5, HT)
g = np.random.default_rng(33); CAM = [(*p, 1.2) for p in COC]
def trong_co(x, z):                                                                        # chỗ được mọc cỏ dưới sân: tránh đường, bậc, xương, tháp
    return abs(x) > DN + .7 and not (x < 0 and DTAY[0] - .6 < z < DTAY[1] + .7) and not (abs(x) < 8.4 and z < 1.6) and el(x, z, *THAP, 9.4, 7.0) > 1.02 and not (-36.6 < x < -19.6 and 18.4 < z < 22.8) and all(math.hypot(x - a, z - b) > r for a, b, r in CAM)
for x, z, n in ((-31, -5.6, 3), (-14, -6, 3), (13, -5.8, 3), (30, -5.6, 3), (9, 4.2, 2), (18, 16.8, 2), (36, 13, 3), (12, 25.6, 3), (27, 25.4, 3), (-37, 15, 2), (-22, 16.2, 2), (-10.6, 20, 3), (-26, 26.4, 3), (-41, -1, 2), (41, 6, 3), (40.4, 25, 2), (-39.6, 26.6, 3), (17.6, 31, 3), (-19, 31.4, 3), (7.6, 14, 2), (-8.4, 3.4, 2), (33.4, 17.6, 2), (-34.6, 1.8, 2), (24.6, -6.6, 2), (-22.6, -6.6, 2), (39.6, -5.8, 2), (-7.4, 28.6, 2), (8, 29, 2)):
    for j in range(n):
        x_, z_ = x + g.uniform(-1.6, 1.6), z + g.uniform(-1.0, 1.0); trong_co(x_, z_) and add(('co_kho', 'co_kho_n', 'co_lau_n', 'co_kho')[int(g.integers(4))], x_, z_)
for x in np.arange(-41, 42, 4.6): x_ = x + g.uniform(-1.4, 1.4); abs(x_) > 9.2 and add(('co_kho_n', 'co_kho')[int(g.integers(2))], x_, -7.5 + g.uniform(-.2, .3))      # cỏ chân tường kè
for x, z in ((-41.8, -24.6), (-39.9, -24.8), (39.6, -24.8), (41.4, -24.5), (18.2, -24.8), (16.4, -24.7), (-17.6, -24.7), (-15.6, -24.8)): add(('co_kho_n', 'co_kho')[int(g.integers(2))], x, z, HT)
for x, z in ((-46, -8.4 + 2), (46, 28), (-46.4, 30.6), (44.2, 1.)): add('co_lau', x, z)
moc('dat'); dung = {p[0] for p in P} | {'mat_san'}
for k in list(MH): MH[k].save(OUT + f'{k}.obj') if k in dung else MH.pop(k)
at.im.save(OUT + 'bang_mau.png'); at2.im.save(OUT + 'bang_san.png'); san_ = ['mat_tren']; mesh = {k: RES + f'{k}.obj' for k in MH}
HV = dict(gia_thuong=[(4.0, 1.4, 0, .1)], cua_do=[(4.9, 2.9, .1, -.75)], gio_lua=[(1.7, 1.7, 0, 0)], co_ma_cung=[(1.1, 1.1, 0, 0)], cay_so=[(1.7, 1.3, 0, -.1)], cay_so_n=[(1.5, 1.2, 0, -.1)], den_giay=[(.9, .9, 0, 0)], coc_0=[(.8, .7, 0, 0)], coc_1=[(.8, .7, 0, 0)], coc_2=[(.8, .7, 0, 0)], gach_moi=[(3.9, .7, -.1, 0), (1.7, 1.1, 3.5, .45)], do_ke_moi=[(1.0, .9, .95, .1)])
SP = (0., 28.6); cay_ = [k for k in MH if k.startswith(('cay_', 'co_'))]; mai_ = ['mai_cong', 'dong_keo', 'mai_tram', 'mai_thap']; tuong_ = ['tuong_thanh', 'khoi_cong', 'khung_go', 'tram_gac', 'gach_tay', 'gach_dong', 'gach_thap', 'xa_thap', 'suon_quy', 'da_den']
MAT = {'mat_cc': (RES + 'bang_mau.png', [k for k in MH if k not in cay_ + mai_ + tuong_ + san_ + ['mat_san']]), 'mat_bs': (RES + 'bang_san.png', san_), 'mat_cay': (RES + 'bang_mau.png', cay_), 'mat_cg': (RES + 'bang_mau.png', tuong_), 'mat_mai': (RES + 'bang_mau.png', mai_)}
TEP = OUT + 'cong_do.tscn'; n = viet_canh(G, 'CongDo', RES + 'nen.png', W0, D0, spawn=SP, gioi_min=(-42.6, -28.6), gioi_max=(42.4, 32.8), quai=True, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=MAT, hop_va_cham=HV, den=(), out=TEP)
# ---- bảng hình quạ: ô 56 x 48, chân dáng đứng ở hàng 45, dáng bay ở hàng 36 ----
qa = aH('qua'); QA = []
for i in range(4):
    t = np.array(qa.crop((i * 56, 0, i * 56 + 56, 56))).astype(int); t[(t[..., 0] > t[..., 2] + 40) & (t[..., 1] > t[..., 2] + 14), 3] = 0; lb, nn = nd.label(t[..., 3] > 0, np.ones((3, 3))); t[lb != 1 + int(np.argmax(nd.sum(t[..., 3] > 0, lb, range(1, nn + 1)))), 3] = 0; QA.append(cat_(Image.fromarray(t.astype(np.uint8))))
print('qua', [t.size for t in QA]); qb = aH('qua_bay'); lb, nn = nd.label(nd.binary_dilation(np.array(qb)[..., 3] > 0, iterations=2)); QB = [cat_(qb.crop((o[1].start, 0, o[1].stop, qb.height))) for o in sorted((o for o in nd.find_objects(lb) if o[1].stop - o[1].start > 30), key=lambda o: o[1].start)]; print('qua bay', [t.size for t in QB])
def o_qua(t, bay=False):
    o = Image.new('RGBA', (56, 48)); k = .84 if bay else 1.; t = nho_(t, k) if k != 1 else t
    if t.width > 56: t = nho_(t, 55.5 / t.width)
    a = np.array(t)[..., 3] > 0; x = 28 - t.width // 2; y = (46 - t.height) if not bay else max(0, min(48 - t.height, 24 - t.height // 2)); o.paste(t, (x, y), t); return o
KS = [o_qua(QA[0]), o_qua(QA[0]), o_qua(QA[1]), o_qua(QA[2])] + [o_qua(QB[i], True) for i in (0, 1, 2, 1)]; sh = Image.new('RGBA', (56 * len(KS), 48)); [sh.paste(t, (i * 56, 0)) for i, t in enumerate(KS)]; sh.save(OUT + 'qua.png')
_t = np.random.default_rng(3); tro = Image.new('RGBA', (48, 24))                             # tàn tro: 6 khung x 3 màu, mảnh cháy cong lật qua lật lại
for r, c_ in enumerate(((196, 182, 200), (150, 134, 156), (96, 82, 106))):
    for i in range(6): w_ = (4, 3, 2, 1, 2, 3)[i]; [tro.putpixel((i * 8 + 2 + dx, r * 8 + 3 + (dx * (i % 3) // 3)), (*c_, 255)) for dx in range(w_)]; w_ > 2 and tro.putpixel((i * 8 + 3, r * 8 + 4), (*(int(v * .8) for v in c_), 255))
tro.save(OUT + 'tro.png')
_f = np.fft.rfft2(_t.standard_normal((64, 512))); _ky, _kx = np.fft.fftfreq(64)[:, None] * 64, np.fft.rfftfreq(512)[None] * 512; _v = np.fft.irfft2(_f * np.exp(-((_kx / 9.) ** 2 + (_ky / 3.2) ** 2)), s=(64, 512)); _v = (_v / _v.std() + .55).clip(0, 2.0) / 2.0      # sương: vân mềm lặp liền hai đầu, chia 7 bậc cho hợp nét điểm ảnh
_v += (_t.random((64, 512)) - .5) * .05; sg = np.zeros((64, 512, 4), np.uint8); sg[..., :3] = (226, 214, 234); sg[..., 3] = (np.round(_v.clip(0, 1) * 7) / 7 * 255).astype(np.uint8); Image.fromarray(sg).save(OUT + 'suong.png')

# ======================== cảnh ========================
c = open(TEP, encoding='utf8').read(); ER, SR_, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
for s_, i_ in (('nguoi_cho', 's_nguoi'), ('cong_canh', 's_cong'), ('do_hoa_nhe', 's_nhe'), ('loi_dan', 's_dan'), ('mat_cao', 's_cao'), ('gio_bien', 's_gio'), ('chim_se', 's_se'), ('lua_hon', 's_lua'), ('tro_bay', 's_tro'), ('bui_roi', 's_bui')): ext('Script', f'res://canh/{s_}.gd', i_)
ext('ArrayMesh', RES + 'mat_san.obj', 'm_nen'); ext('Shader', 'res://canh/khong_khi/vet_gio.gdshader', 'sh_vet'); ext('Shader', 'res://canh/khong_khi/suong.gdshader', 'sh_suong'); ext('Texture2D', RES + 'suong.png', 't_suong'); ext('Shader', 'res://canh/khong_khi/quang_tron.gdshader', 'sh_quang'); ext('Texture2D', RES + 'qua.png', 't_qua'); ext('Texture2D', RES + 'tro.png', 't_tro')
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
for k, bk in (('mat_cg', 3.0), ('mat_cay', 3.4), ('mat_mai', 5.0)): i_ = c.index(f'id="{k}"'); j_ = c.index('ban_kinh = 1.9', i_); c = c[:j_] + f'ban_kinh = {bk}' + c[j_ + 14:]
RANH = []
def R2(x0, x1, z0, z1, q=0.): RANH.append((x1 - x0, z1 - z0, (x0 + x1) / 2, (z0 + z1) / 2, q))
def tron2(cx, cz, rx, rz, k=7):                                                              # đống đổ hình bầu dục: ghép nhiều lát
    for i in range(k): a = -1 + (2 * i + 1) / k; w = rx * math.sqrt(1 - a * a); R2(cx - w, cx + w, cz + rz * (a - 1 / k), cz + rz * (a + 1 / k))
for e in (-1, 1):
    S2 = lambda a, b, z0, z1: R2(*sorted((e * a, e * b)), z0, z1)
    S2(XC - .2, 45, ZT1, ZT0 + .75); S2(DN - .1, XC + .1, ZT1 - 2, ZC + .3); [S2(x - .45, x + .45, ZG - .45, ZG + .45) for x in (5.1, 8.7)]      # tường, khối cổng, chân cột
    [S2(x - 1.3, x + 1.3, ZT0, ZT0 + 1.7) for x in (13., 20., 36.)]; S2(BX + .95, 45, ZB1 - .25, ZK + .6); S2(BX - .02, BX + 1.35, ZB1 - .5, ZB0 + 1.0)      # trụ tường, tường kè, má bậc
    zz = -30.; HH = HVO[e]
    while zz < -19.2:                                                                       # đống gạch chỗ tường vỡ: chặn đúng phần cao quá đầu gối
        xs_ = [x for x in np.arange(18, 38, .3) if HH(e * x, zz + .4) > .14]; xs_ and S2(min(xs_), max(xs_), zz, zz + .8); zz += .8
tron2(THAP[0], THAP[1], 7.9, 5.8); R2(14.8, 17.2, 11.6, 13.8); R2(28.6, 31.2, 3.8, 6.0); R2(28.6, 31.4, 9.8, 12.2)
for x, z, h, ra in SUON: R2(x - ra * .36, x + ra * .42, z - .5, z + .5)
R2(-36.8, -20.4, 18.5, 20.1); w, d = 3.3, 1.9
R2(TX_ - w - .2, TX_ + w + .2, TZ_ - d - .2, TZ_ - d + 1.3); [R2(TX_ + s * w - .25, TX_ + s * w + .25, TZ_ - d, TZ_ + d + .2) for s in (-1, 1)]; [R2(TX_ + a, TX_ + b, TZ_ + d - .2, TZ_ + d + .25) for a, b in ((-w, -1.1), (1.1, w))]      # trạm gác, vào được cửa trước
R2(42.2, 45, -9, 34); R2(-46, -42.6, -9, DTAY[0] - .8); R2(-46, -42.6, DTAY[1] + .9, 34)      # đá đen hai mép
for x, z, r in DA_MEP:                                                                     # chặn sát chân từng tảng đá hàng trong, chừa lối đường tây
    if abs(x) < 47 and z < 38.5: R2(x - r * .94, x + r * .94, z - r * .74, z + r * .74); R2(x - r * .62, x + r * .62, z - r * .98, z + r * .98)
for i, x in enumerate(np.arange(5.6, 43, 3.)): zz = 34.8 - .16 * max(0, x + 1.5 - 8); R2(x, x + 3, zz - .3, zz + 3); R2(-x - 3, -x, zz - .3, zz + 3)
R2(DN + .2, 5.8, 33.6, 40); R2(-5.8, -DN - .2, 33.6, 40)
N_.append('[node name="Ranh" type="StaticBody3D" parent="."]')
for i, (w, d, x_, z_, q) in enumerate(RANH): SR_.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, 40, {d:.2f})'); N_.append(f'[node name="Ranh{i}" type="CollisionShape3D" parent="Ranh"]{NL}position = Vector3({x_:.2f}, 6, {z_:.2f}){NL}shape = SubResource("ranh_{i}")')
# hàng rào chỉ chặn quỷ (lớp 4), người đi qua bình thường: quỷ sợ lửa tím nên không lên bậc
SR_.append(f'[sub_resource type="BoxShape3D" id="ranh_quy"]{NL}size = Vector3(15, 40, 0.8)'); N_.append(f'[node name="RanhQuy" type="StaticBody3D" parent="."]{NL}collision_layer = 4{NL}collision_mask = 0'); N_.append(f'[node name="Hop" type="CollisionShape3D" parent="RanhQuy"]{NL}position = Vector3(0, 6, 1.6){NL}shape = SubResource("ranh_quy")')
r2 = lambda x0, x1, z0, z1: f'Rect2({min(x0, x1):g}, {z0:g}, {abs(x1 - x0):g}, {z1 - z0:g})'
N_.append(f'[node name="CaoTren" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}cao = {HT:g}{NL}mat = {r2(-68, 68, -60, ZB1 + .02)}{NL}bac = Array[Rect2]([{r2(-BX - .1, BX + .1, ZB1, ZB0)}]){NL}phia_thap = PackedStringArray("nam")')
# ---- gió, sương, tro, lửa tím, bụi mái sập ----
v3y = lambda ds: 'PackedVector3Array(' + ', '.join(f'{x:.3f}, {y:.3f}, {z:.3f}' for x, y, z in ds) + ')'
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_vet"]{NL}shader = ExtResource("sh_vet"){NL}shader_parameter/mau = Vector3(0.80, 0.72, 0.86)'); N_.append(f'[node name="Gio" type="Node3D" parent="."]{NL}script = ExtResource("s_gio"){NL}chat = SubResource("m_vet")')
N_.append(f'[node name="TroBay" type="Node3D" parent="."]{NL}script = ExtResource("s_tro"){NL}anh = ExtResource("t_tro")')
for ten, x, y, z, w, h, k in (('SuongVom', 0, HT + 1.5, -31.4, 12, 3.4, 1), ('SuongPho', 0, HT + 2.2, -36, 118, 5.4, 1), ('SuongPhoXa', 8, HT + 4.2, -46, 130, 8.0, 0), ('SuongPhoNua', -10, HT + 6.2, -56, 130, 10.0, 1), ('SuongKe', -25, 1.15, -7.4, 34, 2.4, 2), ('SuongKeD', 25, 1.15, -7.4, 34, 2.4, 2), ('SuongXuong', -28, 1.1, 17.6, 30, 2.2, 2), ('SuongThap', 24, 1.2, 15.8, 32, 2.4, 2), ('SuongNam', 0, 1.2, 33.8, 84, 2.6, 0)):
    toc, manh = ((.010, .30), (-.008, .40), (.012, .32))[k]; lap = max(1, round(w / 21.3 * (2.4 / h) ** .5, 2))
    SR_.append(f'[sub_resource type="ShaderMaterial" id="m_{ten}"]{NL}render_priority = 1{NL}shader = ExtResource("sh_suong"){NL}shader_parameter/anh = ExtResource("t_suong"){NL}shader_parameter/lap = Vector2({lap}, 1){NL}shader_parameter/toc = {toc}{NL}shader_parameter/manh = {manh}{NL}shader_parameter/mau = Color(0.74, 0.66, 0.79, 1)')
    SR_.append(f'[sub_resource type="QuadMesh" id="{ten}_q"]{NL}material = SubResource("m_{ten}"){NL}size = Vector2({w}, {h})'); N_.append(f'[node name="{ten}" type="MeshInstance3D" parent="."]{NL}position = Vector3({x}, {y:g}, {z}){NL}cast_shadow = 0{NL}mesh = SubResource("{ten}_q")')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_quang"]{NL}render_priority = 2{NL}shader = ExtResource("sh_quang"){NL}shader_parameter/mau = Color(0.62, 0.30, 0.95, 1)'); SR_.append(f'[sub_resource type="QuadMesh" id="q_quang"]{NL}material = SubResource("m_quang")')
for i, (x, z) in enumerate(GIO): N_.append(f'[node name="LuaTim{i}" type="Node3D" parent="."]{NL}position = Vector3({x:g}, {HT + YLUA:.2f}, {z:g}){NL}script = ExtResource("s_lua"){NL}co = 1.25{NL}nang_den = 1.8{NL}tam_den = 9.0'); N_.append(f'[node name="QuangTim{i}" type="MeshInstance3D" parent="."]{NL}transform = Transform3D(7, 0, 0, 0, 7, 0, 0, 0, 7, {x:g}, {HT + YLUA + .5:.2f}, {z:g}){NL}cast_shadow = 0{NL}mesh = SubResource("q_quang")')
N_.append(f'[node name="DenGiay" type="OmniLight3D" parent="."]{NL}position = Vector3(-40.3, 2.9, 4.6){NL}light_color = Color(1, 0.72, 0.38, 1){NL}light_energy = 1.5{NL}omni_range = 6.0')
N_.append(f'[node name="BuiMaiSap" type="Node3D" parent="."]{NL}position = Vector3(6.2, {HT + 7.0:g}, {ZC + .9:g}){NL}script = ExtResource("s_bui"){NL}rong = 2.6{NL}cao = 6.8')
def dinh(k, x, z, px=0., pz=0., py=0.):                                                       # mặt trên cùng của khối k tại (x, z): để quạ đậu đúng mặt
    v = np.array(MH[k].v, float).reshape(-1, 3, 3) + (px, py, pz); a, b, c_ = v[:, 0], v[:, 1], v[:, 2]; d = (b[:, 2] - c_[:, 2]) * (a[:, 0] - c_[:, 0]) + (c_[:, 0] - b[:, 0]) * (a[:, 2] - c_[:, 2]); ok = np.abs(d) > 1e-6; d = np.where(ok, d, 1)
    u = ((b[:, 2] - c_[:, 2]) * (x - c_[:, 0]) + (c_[:, 0] - b[:, 0]) * (z - c_[:, 2])) / d; w = ((c_[:, 2] - a[:, 2]) * (x - c_[:, 0]) + (a[:, 0] - c_[:, 0]) * (z - c_[:, 2])) / d; ok &= (u >= -1e-6) & (w >= -1e-6) & (u + w <= 1 + 1e-6)
    return float((u * a[:, 1] + w * b[:, 1] + (1 - u - w) * c_[:, 1])[ok].max()) if ok.any() else None
dd = lambda x, z, ks, y=0.: (x, max(q for q in (dinh(k, x, z, 0, 0, y) for k in ks) if q is not None), z)
TH_ = ('mai_thap', 'gach_thap', 'xa_thap'); QUA_ = [('QuaThap', [(18.2, 0., 17.2), (20.1, 0., 18.0), (22.6, 0., 17.4), (24.3, 0., 18.4)], [dd(18.6, 7.2, TH_), dd(20.4, 6.2, TH_), dd(21.9, 5.4, TH_), dd(17.0, 7.9, TH_)], 23, .8), ('QuaTuong', [(-22.6, HT, -20.4), (-20.9, HT, -21.4), (-19.4, HT, -20.6)], [dd(-20.4, ZT0 + .3, ('tuong_thanh',), HT), dd(-19.7, ZT0 + .3, ('tuong_thanh',), HT), dd(-13., ZT0 + .2, ('tuong_thanh',), HT)], 41, .5)]
for ten, ch, da_, hat, so in QUA_: print(ten, [tuple(round(v, 2) for v in p) for p in da_]); N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_se"){NL}anh = ExtResource("t_qua"){NL}ti = 0.46{NL}so = {so}{NL}hat = {hat}{NL}cho = {v3y(ch)}{NL}dau = {v3y(da_)}')
# ---- người ----
DX = 'huong_dung = "xuong"'; RG = lambda v, n_, them='': f'rieng = {v}\n{DX}\nnhip = {n_}' + them
NGUOI = [('LaoXepGach', 'lao_xep_gach', (-32.9, HT, -20.9), RG(1.0, 3.4)), ('KeMoiToi', 'ke_moi_toi', (22.9, HT, -19.6), RG(.55, 3.6)), ('CoLayThuoc', 'co_lay_thuoc', (13.6, HT, -20.6), RG(.5, 3.8)),
         ('LinhCuaDo', 'linh_ma_cung', (-6.8, HT, -15.6), RG(.30, 4.4)), ('LinhCuaDo2', 'linh_ma_cung', (6.8, HT, -15.6), RG(.22, 4.6)), ('LinhTuanDo', 'linh_ma_cung', [(-39., -12.1, 3.5, 'xuong'), (-17.8, -12.1, 3.5, 'xuong')], 'toc = 0.95\nnhip = 5.0')]
def v3(ds): return 'PackedVector3Array(' + ', '.join(f'{x:.4g}, 0, {z:.4g}' for x, z in ds) + ')'
for ten, a_, cho, them in NGUOI:
    if not any(f'"n_{a_}"' in e for e in ER): ext('Texture2D', f'res://canh/nguoi/{a_}.png', f'n_{a_}'); ext('Texture2D', f'res://canh/nguoi/{a_}_khoi.png', f'k_{a_}')
    vt_ = f'position = Vector3({cho[0]:.2f}, {cho[1]:.2f}, {cho[2]:.2f}){NL}' if isinstance(cho, tuple) else f'duong = {v3([d[:2] for d in cho])}{NL}dung_tai = PackedFloat32Array({", ".join(str(d[2]) for d in cho)}){NL}nhin_tai = PackedStringArray({", ".join(chr(34) + d[3] + chr(34) for d in cho)}){NL}'
    N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_nguoi"){NL}{vt_}anh = ExtResource("n_{a_}"){NL}khoi = ExtResource("k_{a_}"){NL}{them}')
N_.append(f'[node name="LoiDan" type="Node" parent="."]{NL}script = ExtResource("s_dan"){NL}chu = "Phế Thành: Cổng Đổ. Cánh cửa nằm ở ngoài tường, vết húc lại ở mặt trong."')
# ---- cổng ----
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, x_, z_, w, d, kh, them in (('Bac', 0., -28.4, 8.0, 1.2, 'toi = "res://canh/hac_vuc/pho_ma/pho_ma.tscn"\ncong_den = "Nam"', 'vao = Vector3(0, 0, 3.6)\nhuong_vao = "xuong"'), ('Tay', -42.4, 9., 1.2, 5.6, 'toi = "res://canh/hac_vuc/huyet_hoa/huyet_hoa.tscn"\ncong_den = "Dong"', 'vao = Vector3(3.4, 0, 0)\nhuong_vao = "phai"'), ('Nam', 0., 32.8, 8.0, 1.2, 'khoa = "Đường xuống Vô Đáy Uyên chưa mở."', 'vao = Vector3(0, 0, -3.6)\nhuong_vao = "len"')):
    SR_.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 40, {d})'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_:g}, 0, {z_:g}){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{kh}{NL}{them}'); N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 0.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR_) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
QUY = [(17, 28), (29.4, 23.4), (12.6, 17.4), (-16.6, 20.6), (-27, 25.8)] + [(-26, -1), (-13, 1), (14.5, -4), (32, -3), (36.5, 13), (-35.5, 26), (25, 28.5)]   # thêm 28/12/2026 (user: quái các map hơi ít)
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.52, 0.47, 0.57, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.55, 0.50, 0.60, 1)'), ('light_color = Color(1, 0.92, 0.78, 1)', 'light_color = Color(1.0, 0.95, 0.95, 1)'), ('ambient_light_color = Color(0.66, 0.72, 0.9, 1)', 'ambient_light_color = Color(0.80, 0.78, 0.82, 1)'),
               ('adjustment_saturation = 1.1', 'adjustment_saturation = 1.0'), ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 62.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 80.0'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.03'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\ncay_roi = PackedStringArray("khong_co")\nco_buom = false\nco_tia = false\nmau_hat = Color(0.72, 0.5, 1, 0.6)\n\n[node name="ChienDau"')): sua(a_, b_)
sua('script = ExtResource("mq")\n', 'script = ExtResource("mq")\nvung_lui = Rect2(-32, -29, 64, 17)\nlui_them = 1.32\n')
sua('script = ExtResource("cd")\n', 'script = ExtResource("cd")\ntha_rieng = ' + v3(QUY) + '\n')
sua('mesh = SubResource("mesh_nen")' + NL, 'mesh = ExtResource("m_nen")' + NL + 'material_override = SubResource("mat_nen")' + NL + 'cast_shadow = 0' + NL)
for k in ('mat_tren', 'co_kho', 'co_kho_n', 'co_lau', 'co_lau_n', 'nha_sau', 'pho_xa'): sua(f'mesh = ExtResource("m_{k}")' + NL, f'mesh = ExtResource("m_{k}")' + NL + 'cast_shadow = 0' + NL, -1)
open(TEP, 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat; atlas', at.cur, at2.cur, 'ranh', len(RANH), 'nguoi', len(NGUOI), 'tam giac', sum(len(MH[p[0]].v) // 3 for p in P))
