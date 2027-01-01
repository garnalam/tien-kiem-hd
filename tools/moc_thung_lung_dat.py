# Phần cuối của tools/moc_thung_lung.py: đặt vật, va chạm, độ cao, người, nắng, hiệu ứng, cổng.
P = []; RANH = []; GOCT = []
def add(k, x, z, y=None, q=0.): P.append((k, x, cao(x, z) if y is None else y, z, q))
def R2(x0, x1, z0, z1, q=0.): RANH.append((x1 - x0, z1 - z0, (x0 + x1) / 2, (z0 + z1) / 2, q))
def ranh_doan(ds, day=.6, them=.2):
    for a, b in zip(ds, ds[1:]):
        a, b = np.array(a, float), np.array(b, float); c_ = (a + b) / 2; d_ = b - a
        if np.hypot(*d_) > .05: RANH.append((float(np.hypot(*d_)) + them, day, float(c_[0]), float(c_[1]), -math.degrees(math.atan2(d_[1], d_[0]))))
def vat(k, x, z, w, d, q=0., dz=0., y=None): add(k, x, z, y, q); R2(x - w / 2, x + w / 2, z - d / 2 + dz, z + d / 2 + dz); GOCT.append((x, z, max(w, d) * .55 + .3))
for k in ('ke_ruong', 'vach_bac', 'bac_go', 'khe_da', 'da_suoi', 'cau', 'rao_san'): add(k, 0, 0, 0)
# ======================== va chạm: mép kè, chừa bậc gỗ ========================
def bo_khuc(ds, cua):                                                                        # cua = [(x, z, nửa rộng)]: bỏ đoạn gần cửa bậc
    q = chia(np.array([p for p in ds if abs(p[0]) < 45], float), .6, False); o, k = [], []
    for p in q.tolist():
        if any(math.hypot(p[0] - x, p[1] - z) < r for x, z, r in cua): o.append(k); k = []
        else: k.append(p)
    return [k for k in o + [k] if len(k) > 1]
CUA = [(x, z, 1.55) for x, z, *_ in DOAN] + [(XD_, THD[2], 1.55)]
for ds in VT + [VD, VE, VF]:
    for k in bo_khuc(ds, CUA): ranh_doan(k[::3] + ([k[-1]] if (len(k) - 1) % 3 else []), .5)
for v in VB: ranh_doan([p for p in v if p[0] < 45] + ([(45, ZP)] if v[-1][0] > 45 else []), .8)
for x, z, y1, y0, s in DOAN:                                                                 # hai bên bậc gỗ
    for e in (-1, 1): R2(x + e * 1.42 - .12, x + e * 1.42 + .12, z - .1, z + s)
for e in (-1, 1): R2(THD[0], THD[1], THD[2] + e * 1.42 - .12, THD[2] + e * 1.42 + .12); a, b = sorted((e * 3.05, e * 3.9)); R2(a, b, BZ0 - BSB - .5, BZ0 + .5); a, b = sorted((e * 3.2, e * 3.65)); R2(a, b, CAU_Z[0] - .3, CAU_Z[1] + .3)
# ======================== nhà chữa bệnh ========================
add('nha_nen', 0, 0, 0); add('nha_mai', 0, 0, 0)
for x, k in ((9.4, 'bon_a'), (14.4, 'bon_b'), (25.0, 'bon_b'), (30.4, 'bon_a')): vat(k, x, -12.25, 4.2, .6)
R2(x0h, x1h, z0h - .6, ZB + .35); R2(x0h - .1, 7.3, z0h, z1h + .1); R2(32.7, x1h + .1, z0h, z1h + .1); R2(x0h, XC[2] + .1, -13.3, -12.6); R2(XC[3] - .1, x1h, -13.3, -12.6)
R2(17.2, 22.9, ZB, ZB + 1.0)
for x, _ in NAM: R2(x - 1.7, x + 1.7, -15.6, -14.5)
for x in (12.2, 27.6): R2(x - .5, x + .5, -16, -15.1)
# ======================== sân tập, luống, đồ ========================
for ds in RAO_S: ranh_doan(ds[::2] + ([ds[-1]] if len(ds) % 2 == 0 else []), .4)
vat('coc_tap', 10.3, -3.2, 1.3, .9); vat('gia_con', 24.5, -6.0, 3.0, .8, -6)
for i, (x0, z0, x1, z1, _) in enumerate(RUONG): add(f'luong_{i}', (x0 + x1) / 2, (z0 + z1) / 2); R2(x0 - .1, x1 + .1, z0 - .1, z1 + .1)
for x0, z0, x1, z1 in LUONG_DAT: add('luong_dat', (x0 + x1) / 2, (z0 + z1) / 2); R2(x0 - .3, x1 + .3, z0 - .1, z1 + .1)
vat('gian_phoi', -26.4, -12.0, 4.8, 2.0); vat('nia', -29.8, -9.7, 1.7, 1.3); vat('gio_trang', -21.6, -11.0, 1.0, .8); vat('gio_vang', -10.4, -18.9 + 1.0, 1.0, .8); vat('gio_vang', 34.0, 20.0, 1.0, .8); vat('gio_trang', 18.6, 15.8, 1.0, .8); vat('gio_trang', -5.4 - 2.6, -7.2, 1.0, .8)
for x, z, k in ((-31.6, 14.2, 'goc_b'), (-9.2, 20.8, 'goc_b'), (-14.4, 26.4, 'goc_a'), (-32.0, 20.4, 'goc_a'), (-24.6, 26.8, 'goc_b')): vat(k, x, z, 2.4 if k == 'goc_b' else 2.0, 1.1, dz=-.1)
vat('dong_canh', -21.2, 13.9, 2.8, 1.0); vat('dong_go', -27.2, 13.4, 3.1, 1.9); vat('xo', -17.8, 13.9, .9, .6); vat('xeng', -16.8, 13.7, .6, .5); vat('binh', -30.0, 23.4, .9, .6); vat('sieu', 25.8, -10.8, 1.1, .8); vat('sieu', 27.6, -11.0, 1.1, .8)
DEN_C = [(-4.1, -26.5, 'p'), (4.1, -26.5, 't'), (-4.3, -13.6, 't'), (4.3, -13.4, 'p'), (-4.3, -3.4, 't'), (4.3, -3.4, 'p'), (-4.3, 12.5, 't'), (4.3, 12.5, 'p'), (-4.3, 22.5, 't'), (4.3, 22.5, 'p')]
for x, z, k in DEN_C: vat('cot_den_' + k, x, z, .8, .7)
R2(XF, 36, ZFS - 1.0, ZFS + 1.0); R2(27.0, 29.9, 1.6, 3.2); R2(29.6, 33.0, 1.6, 3.9); R2(32.6, 35.4, 1.6, 3.4)
for (x, z, tl, *_), i in zip(CO_THU, range(9)): add(f'ct_{i}', x, z); add(f'tan_{i}', x, z); r_ = 3.15 * tl; R2(x - r_ * 1.35, x + r_ * 1.35, z - r_ * .8, z + r_ * .8); R2(x - r_ * .8, x + r_ * .8, z - r_ * 1.3, z + r_ * 1.3); GOCT.append((x, z, r_ * 2.1))
vat('re_t', -28.4, 28.0, 9.0, 2.0); vat('re_p', 28.4, 30.2, 9.0, 1.4)
moi = np.random.default_rng(77); XOAY = lambda a=20: float(moi.uniform(-a, a))
for x, z, k in ((6.4, 26.6, 'da_reu'), (-8.6, 28.2, 'da_reu'), (33.6, -9.2, 'da_reu'), (-33.4, 1.6, 'da_reu'), (34.0, 9.0, 'da_reu_nho'), (8.2, 1.4, 'da_reu_nho'), (-6.4, 11.4, 'da_reu_nho'), (-31.0, 11.6, 'da_reu_nho'), (8.8, 11.8, 'da_reu_nho'), (-8.2, -25.0, 'da_reu'), (7.6, -24.8, 'da_reu_nho')): a = 1.4 if k == 'da_reu' else .85; vat(k, x, z, a * 2, a * .9, XOAY(12))
# bụi hoa đặt tay theo ảnh chốt: hai bên đường, chân kè, chân nhà
CHAN_W = dict(bui_la=(2.6, 1.0), hoa_hong=(2.0, .9), bui_vang=(1.6, .8), hoa_trang=(1.8, .8))
for x, z, k in ((5.6, -12.4, 'hoa_hong'), (5.0, -14.6, 'bui_hoa'), (5.2, -6.6, 'bui_vang'), (6.2, -1.0, 'hoa_hong'), (5.4, 3.6, 'bui_hoa'), (-4.6, -8.6, 'bui_hoa'), (-4.4, -.4, 'hoa_hong'),
                (-5.6, 4.2, 'bui_hoa'), (-9.2, 4.8, 'hoa_trang'), (-19.4, 1.0, 'hoa_hong'), (-24.0, 1.4, 'bui_vang'), (-28.6, .6, 'hoa_hong'), (-17.2, 3.9, 'bui_hoa'), (-26.8, 3.4, 'bui_hoa'), (-8.4, 1.0 + 3.2, 'duong_xi'), (12.2, 4.9, 'bui_hoa'), (18.6, 3.6, 'hoa_hong'), (24.0, 2.4, 'bui_hoa'), (25.6, 3.8, 'duong_xi'),
                (-6.6, 17.2, 'hoa_hong'), (-7.0, 25.0, 'bui_vang'), (-9.4, 11.9, 'hoa_hong'), (-24.8, 10.8, 'hoa_trang'), (-20.0, 10.6, 'hoa_hong'), (-16.4, 11.0, 'bui_hoa'), (6.0, 17.6, 'bui_hoa'), (7.2, 20.6, 'hoa_hong'), (9.6, 17.2, 'bui_vang'), (9.8, 23.8, 'hoa_trang'), (6.4, 23.4, 'bui_la'), (13.0, 28.4, 'hoa_hong'), (22.4, 28.2, 'bui_vang'), (33.6, 27.8, 'hoa_hong'),
                (-32.6, -17.0, 'bui_la'), (-33.0, -10.6, 'hoa_hong'), (-6.6, -20.2, 'hoa_hong'), (-7.4, -12.6, 'hoa_trang'), (-6.4, -5.2 - 2.4, 'bui_vang'), (-23.6, -24.4, 'hoa_hong'), (-14.4, -24.6, 'bui_hoa'), (18.4, -24.4, 'bui_la'), (32.6, -24.6, 'hoa_hong'), (30.4, -5.0, 'hoa_hong'), (33.4, -3.6, 'hoa_trang'), (31.6, -2.6, 'bui_vang'), (34.4, -.6, 'hoa_hong'), (30.4, -.8, 'bui_hoa'), (34.2, 6.4, 'bui_la'),
                (-33.6, 26.0, 'bui_la'), (-19.4, 28.4, 'hoa_hong'), (-11.4, 27.6, 'bui_la'), (20.6, 28.8, 'bui_hoa'), (24.4, 11.1 + 1.6, 'duong_xi_nho')):
    if k in CHAN_W: vat(k, x, z, *CHAN_W[k], XOAY())
    else: add(k, x, z, q=XOAY()); GOCT.append((x, z, 1.1))
for x, z, k in ((9.4, 5.6, 'lau_a'), (17.4, 5.0, 'lau_b'), (-6.6, 6.0, 'lau_a'), (-14.6, 9.4, 'lau_a'), (-19.6, 4.6, 'lau_b'), (-30.4, 9.4, 'lau_a'), (-25.0, 8.6, 'lau_b'), (22.0, 9.6, 'lau_b'), (6.2, 10.7, 'lau_b'), (28.8, 8.0, 'lau_a'), (-10.8, 10.0, 'lau_b'), (13.4, 10.6, 'lau_a'), (-33.4, 5.0, 'lau_b')): add(k, x, z, -.05); add('lau_b' if k == 'lau_a' else 'lau_a', x + .8, z + .15, -.05, 60)
# ======================== rừng bao quanh ========================
g = np.random.default_rng(12); CAYS = ['cay_rung', 'cay_xanh', 'cay_xoe', 'cay_rung_to', 'cay_tang_to', 'cay_xanh_to']; nr = 0
def cay(k, x, z):
    global nr
    if abs(x) < 4.6 or nu1(x, z) > -1.2 or any(math.hypot(x - a, z - b) < 4.4 * t for a, b, t, *_ in CO_THU) or any(abs(z - f(x)[j]) < .9 for f, x0 in ((mep_d, XD_), (mep_e, XE), (mep_f, XF)) for j in (0, 1) if x > x0): return
    add(k, x, z, q=float(g.uniform(-14, 14))); nr += 1
for s in (-1, 1):
    for i, z in enumerate(np.arange(-31, 29, 5.0)): cay(CAYS[(i * 2 + (s > 0)) % 6], s * (37.6 + g.uniform(-.5, .8)), z + g.uniform(-.6, .6)); cay(CAYS[(i + 3) % 6], s * (43.0 + g.uniform(-1, 1)), z + 2.2); cay(('cay_xanh_to', 'cay_rung_to')[i % 2], s * (49.4 + g.uniform(-1, 1)), z)
for i, x in enumerate(np.arange(-36, 37, 5.4)): cay(CAYS[(i * 5) % 6], x + g.uniform(-.8, .8), -35.4 + g.uniform(-.8, .6)); cay(CAYS[(i * 5 + 2) % 6], x + 2.7 + g.uniform(-.8, .8), -40.4)
for x, z, k in ((-7.4, -30.6, 'cay_xanh'), (6.6, -33.8, 'cay_xanh_to'), (-6.6, -36.0, 'cay_rung_to'), (-6.4, -44, 'cay_xanh_to'), (6.4, -44.6, 'cay_rung_to'), (20.0, -25.6, 'cay_xoe'), (-31.6, -26.4, 'cay_xanh'), (34.4, -20.4, 'cay_rung'), (-29.4, -25.0, 'cay_xoe')): cay(k, x, z)
add('cay_xanh_to', -1.6, -49.4); add('cay_rung_to', 2.2, -50.2); add('bui_la', -1.2, -46.6); add('bui_la', 1.8, -46.9)
for i, x in enumerate(np.arange(-42, 43, 2.7)):                                              # mép nam: bụi thấp, chừa đường xuống Làng Tiều Phu
    if abs(x) > 4.4: add(('bui_la_nho', 'duong_xi', 'bui_hoa', 'bui_la_nho', 'hoa_hong', 'da_reu_nho')[i % 6], x + g.uniform(-.6, .6), 32.4 + g.uniform(-.3, .9))
    if abs(x) > 5.4: add(('bui_la', 'hoa_hong', 'bui_la', 'bui_la', 'duong_xi')[i % 5], x + 1.0, 35.0 + g.uniform(-.5, .6)); add(('bui_la', 'bui_la', 'da_reu')[i % 3], x, 37.8)
n_ = 0; RAI = []; NHO = ('duong_xi_nho', 'bui_hoa', 'bui_la_nho', 'duong_xi_nho', 'bui_hoa', 'duong_xi')      # bụi nhỏ rải ven rìa
def trong(x, z):
    if min(float(o_f(np.array([x]), np.array([z]), r)[0]) for r in O_DUONG) < 1.0 or nu1(x, z) > -.9 or -1.9 < float(san_f(x, z)) or float(dg_f(np.array([x]), np.array([z]), KHOANH)[0]) > -.8 or (6 < x < 34 and -18 < z < -11.4): return False
    if any(x0 - 1.8 < x < x1 + 1.8 and z0 - .8 < z < z1 + 3.4 for x0, z0, x1, z1, _ in RUONG) or any(abs(x - a) < 2.1 and b - 1.6 < z < b + 3.6 for a, b, *_ in DOAN): return False
    return all(abs(cao(x + a, z + b) - cao(x, z)) < .05 for a, b in ((.7, 0), (-.7, 0), (0, .8), (0, -.7))) and (abs(x) > 24 or abs(z) > 20 or g.random() < .35)
for _ in range(1500):
    x, z = g.uniform(-34.4, 34.4), g.uniform(-30, 29.6)
    if n_ < 70 and trong(x, z) and all(math.hypot(x - a, z - b) > r for a, b, r in GOCT) and all(math.hypot(x - a, z - b) > 2.3 for a, b in RAI): RAI.append((x, z)); add(NHO[int(g.integers(6))], x, z, q=XOAY()); n_ += 1
ranh_doan([(-45, -30.8), (-3.4, -30.8)], .8); ranh_doan([(3.4, -30.8), (45, -30.8)], .8); ranh_doan([(-45, 30.8), (-3.4, 30.8)], .8); ranh_doan([(3.4, 30.8), (45, 30.8)], .8); ranh_doan([(-35.2, -31), (-35.2, 31)], .8); ranh_doan([(35.2, -31), (35.2, 31)], .8)
print('rung', nr, 'bui', n_); moc('dat')
# ======================== ghi khối, cảnh ========================
RIENG = ('mat_san', 'mat_suoi', 'suoi', 'thac'); dung = {p[0] for p in P} | set(RIENG)
for k in list(MH): MH[k].save(OUT + f'{k}.obj') if k in dung else MH.pop(k)
at.im.save(OUT + 'bang_mau.png'); mesh = {k: RES + f'{k}.obj' for k in MH if k not in RIENG}; SP = (0., -26.4)
tay_ = ['tan_0', 'ct_0']; tan_ = [k for k in mesh if k.startswith(('tan_', 'ct_')) and k not in tay_]; cay_ = [k for k in mesh if k.startswith('cay_')]; ke_ = ['ke_ruong', 'vach_bac', 'bac_go']; hoa_ = [k for k in mesh if k.startswith(('luong_', 'bui_', 'hoa_', 'duong_xi', 'lau_')) and k != 'luong_dat']
MAT = {'mat_tl': (RES + 'bang_mau.png', [k for k in mesh if k not in tan_ + tay_ + cay_ + ke_ + hoa_ + ['nha_mai']]), 'mat_hoa': (RES + 'bang_mau.png', hoa_), 'mat_ke': (RES + 'bang_mau.png', ke_), 'mat_cay': (RES + 'bang_mau.png', cay_), 'mat_mai': (RES + 'bang_mau.png', ['nha_mai']), 'mat_tan': (RES + 'bang_mau.png', tan_), 'mat_tan_tay': (RES + 'bang_mau.png', tay_)}
TEP = OUT + 'thung_lung_hoa.tscn'; n = viet_canh(G, 'ThungLungHoa', RES + 'nen.png', W0, D0, spawn=SP, gioi_min=(-34.8, -30.8), gioi_max=(34.8, 30.2), quai=False, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=MAT, hop_va_cham={}, den=(), out=TEP)
c = open(TEP, encoding='utf8').read(); ER, SR_, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
for s_, i_ in (('nguoi_cho', 's_nguoi'), ('cong_canh', 's_cong'), ('do_hoa_nhe', 's_nhe'), ('loi_dan', 's_dan'), ('mat_cao', 's_cao'), ('bui_nuoc', 's_bui'), ('tan_cay', 's_tan'), ('hoi_nong', 's_hoi')): ext('Script', f'res://canh/{s_}.gd', i_)
for k, i_ in (('tia_nang', 'sh_tia'), ('suoi', 'sh_suoi'), ('thac', 'sh_thac')): ext('Shader', f'res://canh/khong_khi/{k}.gdshader', i_)
ext('Shader', 'res://canh/tan_cay.gdshader', 'sh_tan'); ext('Shader', 'res://canh/khong_khi/nen_ke.gdshader', 'sh_nen_ke')
for k, i_ in (('co_ngoai', 't_co'), ('la_rung', 't_la'), ('do_sau', 't_sau'), ('day_nuoc', 't_day')): ext('Texture2D', RES + k + '.png', i_)
for k in RIENG: ext('ArrayMesh', RES + k + '.obj', 'l_' + k)
sua('mesh = SubResource("mesh_nen")' + NL, 'mesh = ExtResource("l_mat_san")' + NL + 'material_override = SubResource("mat_nen")' + NL)
for k in ('mat_tan', 'mat_tan_tay', 'mat_mai'): sua(f'id="{k}"]\nshader = ExtResource("sh_vat")', f'id="{k}"]\nshader = ExtResource("sh_tan")')
for k, bk in (('mat_cay', 4.6), ('mat_mai', 1.6), ('mat_tan', 3.6), ('mat_tan_tay', 3.6), ('mat_ke', 1.5), ('mat_hoa', 1.7)): i_ = c.index(f'id="{k}"'); j_ = c.index('ban_kinh = 1.9', i_); c = c[:j_] + f'ban_kinh = {bk}' + c[j_ + 14:]
r2 = lambda x0, x1, z0, z1: f'Rect2({x0:g}, {z0:g}, {x1 - x0:g}, {z1 - z0:g})'
N_.append(f'[node name="TanCay" type="Node" parent="." node_paths=PackedStringArray("muc_tieu")]{NL}script = ExtResource("s_tan"){NL}muc_tieu = NodePath("../NhanVat"){NL}vat_lieu = SubResource("mat_tan"){NL}z_mo = -99.0')                                          # cổ thụ đứng sau hoặc ngoài rìa, không che người: không mờ
N_.append(f'[node name="TanTay" type="Node" parent="." node_paths=PackedStringArray("muc_tieu")]{NL}script = ExtResource("s_tan"){NL}muc_tieu = NodePath("../NhanVat"){NL}vat_lieu = SubResource("mat_tan_tay"){NL}chi_trong = {r2(-36, -21.5, -31, -10.5)}')                # cổ thụ phía tây xòe tán che ruộng trên: bước lên đó thì mờ
N_.append(f'[node name="MaiNha" type="Node" parent="." node_paths=PackedStringArray("muc_tieu")]{NL}script = ExtResource("s_tan"){NL}muc_tieu = NodePath("../NhanVat"){NL}vat_lieu = SubResource("mat_mai"){NL}chi_trong = {r2(x0h, x1h, z0h, z1h + .15)}')
N_.append('[node name="Ranh" type="StaticBody3D" parent="."]')
for i, (w, d, x_, z_, q) in enumerate(RANH): SR_.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, 40, {d:.2f})'); N_.append(f'[node name="Ranh{i}" type="CollisionShape3D" parent="Ranh"]{NL}position = Vector3({x_:.2f}, 6, {z_:.2f}){NL}' + (f'rotation_degrees = Vector3(0, {q:.1f}, 0){NL}' if q else '') + f'shape = SubResource("ranh_{i}")')
# ---- độ cao ----
def cao_(ten, *ds): N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}' + NL.join(ds))
dg = lambda ds: 'da_giac = PackedVector2Array(' + ', '.join(f'{x:.2f}, {z:.2f}' for x, z in ds) + ')'
for k in range(3): v = [p for p in VT[k] if p[0] > -45]; cao_(f'RuongTay{k}', f'cao = {(k + 1) * HB:g}', dg([(-45, ZP - .5)] + [(-45, v[0][1])] + v[:-1] + [(TAY[k][0], ZP - .5)]))
cao_('RungBac', f'cao = {HP:g}', f'mat = {r2(-46, 46, -50, BZ0 - BSB)}'); cao_('RungBacT', f'cao = {HP:g}', f'mat = {r2(-46, -3.6, -24, ZP)}'); cao_('RungBacP', f'cao = {HP:g}', f'mat = {r2(3.6, 46, -24, ZP)}'); cao_('BacDa', f'cao = {HP:g}', f'bac = Array[Rect2]([{r2(-3.6, 3.6, BZ0 - BSB, BZ0 + .02)}])', 'phia_thap = PackedStringArray("nam")')
for t_, v, h in (('RuongD', VD, HD_), ('RuongE', VE, HE), ('GoDa', VF, HF)): v = [p for p in v if p[0] < 45]; f = {'RuongD': mep_d, 'RuongE': mep_e, 'GoDa': mep_f}[t_]; cao_(t_, f'cao = {h:g}', dg(v + [(45, f(45)[1]), (45, f(45)[0])]))
cau_ = lambda a, b, r: ('cau = PackedVector3Array(' + ', '.join(f'{v:.2f}' for v in a + b) + ')', f'cau_rong = {r}', 'cau_vong = 0.0')
for i, (x, z, y1, y0, s) in enumerate(DOAN): cao_(f'BacGo{i}', *cau_((x, y1, z - .1), (x, y0, z + s), 2.7))
cao_('BacGoDong', *cau_((THD[1] + .1, HD_, THD[2]), (THD[0], 0., THD[2]), 2.7)); cao_('SanNha', f'cao = {CN:g}', f'mat = {r2(x0h, x1h, z0h, z1h + .1)}', f'bac = Array[Rect2]([{r2(17.4, 22.6, z1h + .09, z1h + .95)}])', 'phia_thap = PackedStringArray("nam")')
cao_('MatCau', f'cao = {YC:g}', f'mat = {r2(-3.3, 3.3, CAU_Z[0], CAU_Z[1])}', f'bac = Array[Rect2]([{r2(-3.3, 3.3, CAU_Z[0] - .5, CAU_Z[0] + .01)}, {r2(-3.3, 3.3, CAU_Z[1] - .01, CAU_Z[1] + .5)}])', 'phia_thap = PackedStringArray("bac", "nam")')
def bo_suoi(e): A = np.array([p for p in SUOI if -46 < p[0] < 31.0], float)[::2]; t = np.gradient(A, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True); s = np.stack([t[:, 1], -t[:, 0]], -1); s = np.where(s[:, 1:] * e < 0, -s, s); return [(float(x), float(z)) for x, z in A + s * np.array([HWS(x) - .25 for x, _ in A])[:, None]]
cao_('LongSuoi', 'cao = -0.34', dg(bo_suoi(-1) + bo_suoi(1)[::-1]))
# ---- nước ----
V2_ = lambda a, b: f'Vector2({a:g}, {b:g})'
def vl(i, sh, **k): SR_.append(f'[sub_resource type="ShaderMaterial" id="{i}"]{NL}shader = ExtResource("sh_{sh}")' + ''.join(f'{NL}shader_parameter/{q} = {v}' for q, v in k.items()))
def luoi_(ten, k, m): N_.append(f'[node name="{ten}" type="MeshInstance3D" parent="."]{NL}cast_shadow = 0{NL}material_override = SubResource("{m}"){NL}mesh = ExtResource("l_{k}")')
vl('m_suoi', 'suoi', anh='ExtResource("t_day")', do_sau='ExtResource("t_sau")', goc=V2_(X0, Z0), rong=V2_(W0, D0), nuoc='Color(0.40, 0.68, 0.66, 1)', sau_tham='Color(0.16, 0.44, 0.48, 1)', toc=.85); vl('m_thac', 'thac'); vl('m_nen_ke', 'nen_ke', anh='ExtResource("nen")'); luoi_('MatSuoi', 'mat_suoi', 'm_nen_ke'); luoi_('Suoi', 'suoi', 'm_suoi'); luoi_('Thac', 'thac', 'm_thac')
N_.append(f'[node name="BuiThac" type="CPUParticles3D" parent="."]{NL}position = Vector3({XT}, 0.05, 3.0){NL}script = ExtResource("s_bui"){NL}amount = 9{NL}ngang = 0.8{NL}cao_len = 0.9{NL}to = 0.9{NL}dam = 0.24{NL}giot = 10')
for i, x in enumerate((25.8, 27.6)): N_.append(f'[node name="HoiSieu{i}" type="Node3D" parent="."]{NL}position = Vector3({x}, 1.75, -10.9){NL}script = ExtResource("s_hoi")')
# ---- đất ngoài rìa, nắng xiên, đèn ----
SR_.append(f'[sub_resource type="StandardMaterial3D" id="m_co"]{NL}albedo_texture = ExtResource("t_co"){NL}albedo_color = Color(0.5, 0.52, 0.46, 1){NL}texture_filter = 0{NL}roughness = 1.0{NL}uv1_scale = Vector3(16, 13, 1)'); SR_.append(f'[sub_resource type="PlaneMesh" id="q_co"]{NL}material = SubResource("m_co"){NL}size = Vector2(256, 208)'); N_.append(f'[node name="CoNgoai" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, -0.5, 0){NL}cast_shadow = 0{NL}mesh = SubResource("q_co")')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_tia"]{NL}shader = ExtResource("sh_tia"){NL}shader_parameter/mau = Color(1, 0.94, 0.66, 1){NL}shader_parameter/manh = 0.2'); SR_.append(f'[sub_resource type="QuadMesh" id="q_tia"]{NL}material = SubResource("m_tia"){NL}size = Vector2(3.6, 20)')
for i, (x_, z_, q_) in enumerate(((-25, -17, 30), (-17, -8, 29), (-28, -2, 28), (-3, -19, 30), (9, -5, 29), (24, 0, 30), (-20, 16, 29), (12, 21, 30))): N_.append(f'[node name="TiaNang{i}" type="MeshInstance3D" parent="."]{NL}position = Vector3({x_}, {6.4 + cao(x_, z_):g}, {z_}){NL}rotation_degrees = Vector3(0, 0, {q_}){NL}cast_shadow = 0{NL}mesh = SubResource("q_tia")')
def den(ten, x, y, z, e, r, mau='1, 0.78, 0.45'): N_.append(f'[node name="{ten}" type="OmniLight3D" parent="."]{NL}position = Vector3({x:.2f}, {y:.2f}, {z:.2f}){NL}light_color = Color({mau}, 1){NL}light_energy = {e}{NL}omni_range = {r}')
for i, x in enumerate((14.2, 25.8)): den(f'DenNha{i}', x, CN + 3.2, -14.0, 1.05, 8.0)
for i in (2, 3, 6, 7): x, z, k = DEN_C[i]; den(f'DenCot{i}', x + (1 if k == 'p' else -1), cao(x, z) + 2.9, z + .5, .7, 3.6, '1, 0.86, 0.5')        # ban ngày: chỉ bốn cột đứng cạnh bậc đá và cầu hắt sáng thật
N_.append(f'[node name="LoiDan" type="Node" parent="."]{NL}script = ExtResource("s_dan"){NL}chu = "Bách Thảo Cốc. Học chữa người trước, học đánh người sau."')
# ---- người ----
DX = 'huong_dung = "xuong"'
NGUOI = [('TLDiNgai', 'di_ngai', (20.6, CN, -14.5), f'rieng = 0.4\n{DX}\nnhip = 6.0'), ('TLBeCuc', 'be_cuc', (24.1, 0, -10.6), f'rieng = 0.6\n{DX}\nnhip = 8.0\nco = 0.8'), ('TLNguoiNha', 'ba_gia_ngoi', (18.5, CN, -14.3), f'rieng = 0.2\n{DX}\nxa_them = 0.8'),
         ('TLCon1', 'con_nam', (12.6, 0, -5.4), 'huong_dung = "phai"\nnhip = 9.0\nchu_ky = 2.6'), ('TLCon2', 'con_nu', (15.4, 0, -5.4), 'huong_dung = "trai"\nnhip = 9.0\nchu_ky = 2.6'), ('TLCon3', 'con_nam', (19.6, 0, -2.4), 'huong_dung = "phai"\nnhip = 8.0\nchu_ky = 3.2'), ('TLCon4', 'con_nu', (22.4, 0, -2.4), 'huong_dung = "trai"\nnhip = 8.0\nchu_ky = 3.2'),
         ('TLXemTap', 'thi_sinh_nam', (14.2, 0, -7.4), f'rieng = 0.3\n{DX}\nnhip = 7.0'), ('TLVoDat', 'lam_vuon', (-14.4, 0, 14.5), 'rieng = 0.0\nhuong_dung = "phai"'), ('TLCungThu', 'cung_thu', (-11.6, 0, 14.5), 'rieng = 0.0\nhuong_dung = "trai"'),
         ('TLTuoiCay', 'tuoi_cay', [(-8.0, -9.4, 0, ''), (-10.6, -9.7, 5, 'len'), (-17.0, -9.7, 6, 'len'), (-20.0, -9.6, 4, 'len'), (-14.6, -9.4, 0, '')], 'toc = 1.0'), ('TLHaiThuoc', 'hai_thuoc', [(-26.0, -2.9, 5, 'len'), (-18.0, -2.9, 4, 'len'), (-9.6, -2.9, 5, 'len'), (-14.0, -2.7, 0, '')], 'toc = 1.0'),
         ('TLHaiCuc', 'ban_nu', [(21.0, 17.1, 6, 'len'), (26.0, 17.1, 5, 'len'), (31.4, 17.1, 5, 'len'), (26.0, 17.0, 0, '')], 'toc = 1.0'), ('TLBeCau', 'tre_con', (2.5, YC, 7.4), 'rieng = 0.0\nhuong_dung = "phai"\nco = 0.78')]
def v3(ds): return 'PackedVector3Array(' + ', '.join(f'{x:g}, 0, {z:g}' for x, z in ds) + ')'
for ten, a_, cho, them in NGUOI:
    if not any(f'"n_{a_}"' in e for e in ER): ext('Texture2D', f'res://canh/nguoi/{a_}.png', f'n_{a_}'); ext('Texture2D', f'res://canh/nguoi/{a_}_khoi.png', f'k_{a_}')
    vt = (f'position = Vector3({cho[0]:g}, {cho[1]:g}, {cho[2]:g}){NL}' if isinstance(cho, tuple) else f'position = Vector3({cho[0][0]:g}, {cao(*cho[0][:2]):g}, {cho[0][1]:g}){NL}duong = {v3([d[:2] for d in cho])}{NL}dung_tai = PackedFloat32Array({", ".join(str(d[2]) for d in cho)}){NL}nhin_tai = PackedStringArray({", ".join(chr(34) + d[3] + chr(34) for d in cho)}){NL}')
    N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_nguoi"){NL}{vt}anh = ExtResource("n_{a_}"){NL}khoi = ExtResource("k_{a_}"){NL}{them}')
# ---- cổng ----
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, x_, z_, w, d, kh in (('Bac', 0., -30.4, 6.0, 1.2, f'toi = "res://canh/moc/dai_tuyen_moc/dai_tuyen_moc.tscn"{NL}cong_den = "Nam"{NL}vao = Vector3(0, 0, 4.0){NL}huong_vao = "xuong"'), ('Nam', 0., 29.8, 6.0, 1.2, f'khoa = "Đường xuống Làng Tiều Phu chưa mở."{NL}vao = Vector3(0, 0, -4.0){NL}huong_vao = "len"')):
    SR_.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 40, {d})'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_:g}, 0, {z_:g}){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{kh}'); N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 0.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR_) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
BM = [(-17.0, HB + 1.2, -5.2), (-16.4, 2 * HB + 1.2, -11.6), (26.0, HD_ + 1.2, 14.6), (22.0, HE + 1.2, 22.6), (-20.0, 1.2, 10.6), (6.2, 1.2, -1.0)]
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.18, 0.27, 0.15, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.74, 0.80, 0.56, 1)'), ('light_color = Color(1, 0.92, 0.78, 1)', 'light_color = Color(1, 0.91, 0.70, 1)'),
               ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 60.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 74.0'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.03'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\nanh_hoa = ExtResource("t_la")\ncay_roi = PackedStringArray("tan_", "cay_rung_0", "cay_xoe", "cay_xanh_0")\ncho_buom = PackedVector3Array(' + ', '.join(f'{v:g}' for b in BM for v in b) + ')\n\n[node name="ChienDau"')): sua(a_, b_)
for k in ('duong_xi_nho', 'bui_la_nho', 'da_suoi', 'lau_a', 'lau_b', 'nia'): c = c.replace(f'mesh = ExtResource("m_{k}")' + NL, f'mesh = ExtResource("m_{k}")' + NL + 'cast_shadow = 0' + NL)
open(TEP, 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat; atlas', at.cur, 'ranh', len(RANH), 'tam giac', sum(len(MH[p[0]].v) // 3 for p in P))
from collections import Counter
print(sorted(((v * len(MH[k].v) // 3000, k, v) for k, v in Counter(p[0] for p in P).items()), reverse=True)[:14])
