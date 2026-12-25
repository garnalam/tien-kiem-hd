# Phần cuối của tools/hac_te_dan.py (chạy từ tệp đó): đặt vật, va chạm, người, quạ, đèn, sương, tro, ngôi sao sáng, cổng.
P = []
def add(k, x, z, y=0., q=0.): P.append((k, x, y, z, q))
for k in ('canh_xa', 'mat_dan', 'lan_can', 'bac_thang', 'tuong_ke', 'gach_do', 'tuong_gay', 'xuong_quy', 'cong_cung', 'mai_cung'): add(k, 0, 0)
for i, (x, z) in enumerate(COT): add(f'cot_{i}', x, z, HD_)
YTRU = [HC if z < -30 else 0. for _, z in TRU_LUA]
for (x, z), y in zip(TRU_LUA, YTRU): add('chau_lua', x, z, y)
CO_ = [(-13.6, 30.2), (13.6, 30.2), (-27., 3.), (27., 3.), (-14.6, -26.4), (14.6, -26.4)]
for x, z in CO_: add('co_ma_cung', x, z)
CAY = [('cay_so', -33.4, -20.4), ('cay_so_n', -25., -25.2), ('cay_so_n', -35.4, 10.), ('cay_so', -30.4, 25.4), ('cay_ru', 34., -13.6), ('cay_so_n', 33., -24.4)]
for k, x, z in CAY: add(k, x, z)
g = np.random.default_rng(35)
def trong_co(x, z):                                                                        # chỗ được mọc cỏ: tránh đường, đàn, bậc, đồ
    return not (abs(x) < DN + .8 and z > ZN1) and math.hypot(x - CX, z - CZ) > RD + 1.3 and not (abs(x) < BB_ + 2 and z < 0) and not (abs(x) < BN + 2.2 and 0 < z < ZN0 + .6) and all(math.hypot(x - a, z - b) > 1.7 for a, b in TRU_LUA + CO_) and z > -32.6 + .9
for x, z, n in ((-27, -13, 3), (-31, 0.6, 3), (-26, 13.4, 3), (-20.6, 27, 4), (-15.6, 33.6, 3), (17.6, 33.4, 3), (21.6, 26, 4), (26.4, 13.4, 3), (31, -3.4, 3), (26, -13.6, 3), (24, -22.6, 3), (-19.6, -21.4, 3), (20.6, -20.6, 2), (35.4, 14, 3), (-36, 17.6, 3), (-37.6, -4, 2), (37.6, 7, 2), (-25.6, 21.4, 2), (26.6, 20.4, 2), (-12, -28.6, 2), (12.4, -29.2, 2), (-10.6, 34.8, 2), (10.4, 34.6, 2), (37.4, -8, 2), (-29.6, 29.6, 3), (27.4, 29.4, 3), (-17.4, -28.8, 3), (17.4, -28.4, 3), (-23.6, -9.4, 2), (-29.4, -17.6, 2)):
    for j in range(n): x_, z_ = x + g.uniform(-1.6, 1.6), z + g.uniform(-1.0, 1.0); trong_co(x_, z_) and add(('co_kho', 'co_kho_n', 'co_lau_n', 'co_lau_n')[int(g.integers(4))], x_, z_)
moc('dat'); dung = {p[0] for p in P} | {'mat_san', 'vong_cot'}
for k in list(MH): MH[k].save(OUT + f'{k}.obj') if k in dung else MH.pop(k)
at.im.save(OUT + 'bang_mau.png'); at2.im.save(OUT + 'bang_san.png'); at3.im.save(OUT + 'bang_xa.png'); san_ = ['mat_dan']; mesh = {k: RES + f'{k}.obj' for k in MH if k != 'vong_cot'}
HV = dict(chau_lua=[(1.8, 1.8, 0, 0)], co_ma_cung=[(1.3, 1.3, 0, 0)], cay_so=[(1.7, 1.3, 0, -.1)], cay_so_n=[(1.5, 1.2, 0, -.1)], cay_ru=[(1.8, 1.3, 0, -.1)])
SP = (0., 31.6); cay_ = [k for k in MH if k.startswith(('cay_', 'co_'))]; mai_ = ['mai_cung']; tuong_ = [k for k in MH if k.startswith('cot_')] + ['cong_cung', 'xuong_quy']; xa_ = ['canh_xa']; gay_ = ['gach_do', 'tuong_gay']
MAT = {'mat_cc': (RES + 'bang_mau.png', [k for k in MH if k not in cay_ + mai_ + tuong_ + san_ + xa_ + gay_ + ['mat_san', 'vong_cot']]), 'mat_bs': (RES + 'bang_san.png', san_), 'mat_cay': (RES + 'bang_mau.png', cay_), 'mat_cg': (RES + 'bang_mau.png', tuong_), 'mat_mai': (RES + 'bang_mau.png', mai_), 'mat_xa': (RES + 'bang_xa.png', xa_), 'mat_gay': (RES + 'bang_xa.png', gay_)}
TEP = OUT + 'te_dan.tscn'; n = viet_canh(G, 'TeDan', RES + 'nen.png', W0, D0, spawn=SP, gioi_min=(-42.4, -36.), gioi_max=(42.4, 37.8), quai=False, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=MAT, hop_va_cham=HV, den=(), out=TEP)
import shutil
for t_ in ('qua.png', 'tro.png', 'suong.png'): shutil.copy(G + '/canh/hac_vuc/cong_do/' + t_, OUT + t_)      # quạ, tàn tro, sương dùng chung hình với Cổng Đổ

# ======================== cảnh ========================
c = open(TEP, encoding='utf8').read(); ER, SR_, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
for s_, i_ in (('nguoi_cho', 's_nguoi'), ('ngoi_sao', 's_sao'), ('cong_canh', 's_cong'), ('do_hoa_nhe', 's_nhe'), ('loi_dan', 's_dan'), ('mat_cao', 's_cao'), ('gio_bien', 's_gio'), ('chim_se', 's_se'), ('lua_hon', 's_lua'), ('tro_bay', 's_tro')): ext('Script', f'res://canh/{s_}.gd', i_)
ext('ArrayMesh', RES + 'mat_san.obj', 'm_nen'); ext('ArrayMesh', RES + 'vong_cot.obj', 'm_vong'); ext('Shader', 'res://canh/khong_khi/vong_cot.gdshader', 'sh_vong'); ext('Shader', 'res://canh/khong_khi/sao_sang.gdshader', 'sh_sao'); ext('Texture2D', RES + 'vong_cham.png', 't_vong'); ext('Shader', 'res://canh/khong_khi/vet_gio.gdshader', 'sh_vet'); ext('Shader', 'res://canh/khong_khi/suong.gdshader', 'sh_suong'); ext('Texture2D', RES + 'suong.png', 't_suong'); ext('Shader', 'res://canh/khong_khi/quang_tron.gdshader', 'sh_quang'); ext('Texture2D', RES + 'qua.png', 't_qua'); ext('Texture2D', RES + 'tro.png', 't_tro')
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
for k, bk in (('mat_cg', 3.0), ('mat_cay', 3.2), ('mat_mai', 4.6), ('mat_gay', 3.0)): i_ = c.index(f'id="{k}"'); j_ = c.index('ban_kinh = 1.9', i_); c = c[:j_] + f'ban_kinh = {bk}' + c[j_ + 14:]
RANH = []
def R2(x0, x1, z0, z1, q=0.): RANH.append((x1 - x0, z1 - z0, (x0 + x1) / 2, (z0 + z1) / 2, q))
for a0, a1 in CUNG:                                                                         # lan can quanh đàn: từng đoạn hộp xoay theo vành
    n_ = round((a1 - a0) / 6); e = np.linspace(a0, a1, n_ + 1)
    for p, q in zip(e, e[1:]): c_ = math.radians((p + q) / 2); w_ = 2 * (RD + .6) * math.tan(math.radians((q - p) / 2)) + .1; x_, z_ = CX + RD * math.sin(c_), CZ - RD * math.cos(c_); RANH.append((w_, 1.1, x_, z_, -(p + q) / 2))
for s in (-1, 1):
    S2 = lambda a, b, z0, z1: R2(*sorted((s * a, s * b)), z0, z1); S2(BN - .05, BN + 1.3, CZ + math.sqrt(RD ** 2 - BN ** 2) - .8, ZN0 + 1.0); S2(BB_ - .05, BB_ + 1.4, ZB1 - .3, ZB0 + 1.2); S2(BB_ - .05, BB_ + 1.4, ZB0, CZ - math.sqrt(RD ** 2 - BB_ ** 2) + .6); S2(BB_ + .1, XTH + .5, ZB1 - .6, ZB1 + 1.2); S2(XTH - .6, XTH + .5, -46, ZB1)
    S2(XTH, 47, -46, -34.4); S2(12.8, XTH, -46, -37.2); S2(4.0, 5.2, ZC + 1.5, ZC + 2.8); [S2(x - .45, x + .45, ZC + .9, ZC + 2.0) for x in (8.8, 12.6)]; S2(42.0, 47, -36, 40); S2(12.4, 47, 38.2, 41); S2(4.9, 14, 38.6, 41)
R2(-13.2, 13.2, -46, ZC + .55)
for x, z in COT:                                                                            # chân cột tròn: bảy lát hộp
    for k in range(7): a = -1 + (2 * k + 1) / 7; w_ = 2.2 * math.sqrt(1 - a * a); R2(x - w_, x + w_, z + 2.2 * (a - 1 / 7), z + 2.2 * (a + 1 / 7))
R2(-38.6, -29.0, -12.8, -10.2); R2(-30.0, -27.0, -9.6, -8.2); R2(29.2, 37.4, 18.8, 21.8); R2(30.8, 33.2, 23.4, 24.6)      # xương quỷ
for q, H in zip(DONG, HDG):                                                                 # đống gạch: chặn đúng phần cao quá đầu gối
    zz = q[1] - q[3] - .4
    while zz < q[1] + q[3] + .4: xs_ = [x for x in np.arange(q[0] - q[2], q[0] + q[2] + .1, .3) if H(x, zz + .4) > .16]; xs_ and R2(min(xs_), max(xs_), zz, zz + .8); zz += .8
NG_ = [(3.9, -10.7), (-5.2, 17.4), (-6.9, -33.9), (6.9, -33.9)]; [R2(x - .42, x + .42, z - .30, z + .30) for x, z in NG_]      # chân người đứng yên
N_.append('[node name="Ranh" type="StaticBody3D" parent="."]')
for i, (w, d, x_, z_, q) in enumerate(RANH): SR_.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, 40, {d:.2f})'); N_.append(f'[node name="Ranh{i}" type="CollisionShape3D" parent="Ranh"]{NL}position = Vector3({x_:.2f}, 6, {z_:.2f}){NL}' + (f'rotation_degrees = Vector3(0, {q:.2f}, 0){NL}' if q else '') + f'shape = SubResource("ranh_{i}")')
r2 = lambda x0, x1, z0, z1: f'Rect2({min(x0, x1):g}, {z0:g}, {abs(x1 - x0):g}, {z1 - z0:g})'
dg_ = ', '.join(f'{CX + (RD + .1) * math.sin(math.radians(q)):.2f}, {CZ - (RD + .1) * math.cos(math.radians(q)):.2f}' for q in range(0, 360, 6))
N_.append(f'[node name="CaoDan" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}cao = {HD_:g}{NL}da_giac = PackedVector2Array({dg_}){NL}mat = {r2(-BN - .1, BN + .1, 20., ZN1 + .02)}{NL}bac = Array[Rect2]([{r2(-BN - .1, BN + .1, ZN1, ZN0)}]){NL}phia_thap = PackedStringArray("nam")')
N_.append(f'[node name="CaoNoi" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}cao = {HD_:g}{NL}mat = {r2(-BB_ - .1, BB_ + .1, ZB0 - .3, -16.)}')
N_.append(f'[node name="CaoThem" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}cao = {HC:g}{NL}mat = {r2(-XTH, XTH, -46, ZB1 + .02)}{NL}bac = Array[Rect2]([{r2(-BB_ - .1, BB_ + .1, ZB1, ZB1 + (ZB0 - ZB1) * HC / (HC - HD_))}]){NL}phia_thap = PackedStringArray("nam")')
# ---- gió, sương, tro, đèn tím ----
v3y = lambda ds: 'PackedVector3Array(' + ', '.join(f'{x:.3f}, {y:.3f}, {z:.3f}' for x, y, z in ds) + ')'
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_vet"]{NL}shader = ExtResource("sh_vet"){NL}shader_parameter/mau = Vector3(0.80, 0.72, 0.86)'); N_.append(f'[node name="Gio" type="Node3D" parent="."]{NL}script = ExtResource("s_gio"){NL}chat = SubResource("m_vet")')
N_.append(f'[node name="TroBay" type="Node3D" parent="."]{NL}script = ExtResource("s_tro"){NL}anh = ExtResource("t_tro"){NL}so = 54')
for ten, x, y, z, w, h, k in (('SuongSau', 0, 3.4, -41.4, 130, 7.0, 0), ('SuongSauXa', 10, 7.0, -48.6, 140, 10.0, 1), ('SuongCung', -8, 13.0, -53.5, 140, 13.0, 0), ('SuongTuongT', -32, 1.2, -29.0, 26, 2.4, 2), ('SuongTuongD', 32, 1.2, -29.0, 26, 2.4, 2), ('SuongTay', -33, 1.0, 8.0, 18, 2.0, 2), ('SuongDong', 34, 1.0, 9.0, 18, 2.0, 2), ('SuongTayNam', -28, 1.1, 34.4, 28, 2.2, 0), ('SuongDongNam', 28, 1.1, 34.4, 28, 2.2, 0), ('SuongNam', 0, 1.2, 41.0, 90, 2.6, 0)):
    toc, manh = ((.010, .30), (-.008, .40), (.012, .20))[k]; lap = max(1, round(w / 21.3 * (2.4 / h) ** .5, 2))
    SR_.append(f'[sub_resource type="ShaderMaterial" id="m_{ten}"]{NL}render_priority = 1{NL}shader = ExtResource("sh_suong"){NL}shader_parameter/anh = ExtResource("t_suong"){NL}shader_parameter/lap = Vector2({lap}, 1){NL}shader_parameter/toc = {toc}{NL}shader_parameter/manh = {manh}{NL}shader_parameter/mau = Color(0.74, 0.66, 0.79, 1)')
    SR_.append(f'[sub_resource type="QuadMesh" id="{ten}_q"]{NL}material = SubResource("m_{ten}"){NL}size = Vector2({w}, {h})'); N_.append(f'[node name="{ten}" type="MeshInstance3D" parent="."]{NL}position = Vector3({x}, {y:g}, {z}){NL}cast_shadow = 0{NL}mesh = SubResource("{ten}_q")')
for i_, mau in (('quang', '0.62, 0.30, 0.95'), ('quang_c', '0.95, 0.52, 0.20')): SR_.append(f'[sub_resource type="ShaderMaterial" id="m_{i_}"]{NL}render_priority = 2{NL}shader = ExtResource("sh_quang"){NL}shader_parameter/mau = Color({mau}, 1)'); SR_.append(f'[sub_resource type="QuadMesh" id="q_{i_}"]{NL}material = SubResource("m_{i_}")')
def quang(ten, x, y, z, to, k='quang'): N_.append(f'[node name="{ten}" type="MeshInstance3D" parent="."]{NL}transform = Transform3D({to:g}, 0, 0, 0, {to:g}, 0, 0, 0, {to:g}, {x:g}, {y:.2f}, {z:g}){NL}cast_shadow = 0{NL}mesh = SubResource("q_{k}")')
def den(ten, x, y, z, mau, nang, tam): N_.append(f'[node name="{ten}" type="OmniLight3D" parent="."]{NL}position = Vector3({x:g}, {y:.2f}, {z:g}){NL}light_color = Color({mau}, 1){NL}light_energy = {nang:g}{NL}omni_range = {tam:g}{NL}distance_fade_enabled = true{NL}distance_fade_begin = 38.0{NL}distance_fade_length = 8.0')
for i, ((x, z), y) in enumerate(zip(TRU_LUA, YTRU)): N_.append(f'[node name="LuaTim{i}" type="Node3D" parent="."]{NL}position = Vector3({x:g}, {y + YLUA:.2f}, {z:g}){NL}script = ExtResource("s_lua"){NL}co = 1.25{NL}nang_den = 1.6{NL}tam_den = 7.5'); quang(f'QuangTim{i}', x, y + YLUA + .5, z, 6.0)
# ---- vòng màu trên cột, ngôi sao sáng ----
MAUC = [(1.0, .90, .56), (.30, .92, .30), (.30, .50, 1.0), (.95, .20, .18), (1.0, .60, .16)]; SUC = [.0, .85, .12, .05, 1.]
for i, ((x, z), c_, k_) in enumerate(zip(COT, MAUC, SUC)):
    SR_.append(f'[sub_resource type="ShaderMaterial" id="m_vong{i}"]{NL}shader = ExtResource("sh_vong"){NL}shader_parameter/anh = ExtResource("t_vong"){NL}shader_parameter/mau = Color({c_[0]}, {c_[1]}, {c_[2]}, 1){NL}shader_parameter/suc = {k_}{NL}shader_parameter/pha = {i * 2.1:.1f}'); N_.append(f'[node name="VongCot{i}" type="MeshInstance3D" parent="."]{NL}position = Vector3({x:.3f}, {HD_ + YV[i]:.3f}, {z:.3f}){NL}cast_shadow = 0{NL}mesh = ExtResource("m_vong"){NL}material_override = SubResource("m_vong{i}")')
    t_ = .62 if k_ > .5 else .26; SR_.append(f'[sub_resource type="ShaderMaterial" id="m_qc{i}"]{NL}render_priority = 2{NL}shader = ExtResource("sh_quang"){NL}shader_parameter/mau = Color({c_[0] * t_:.2f}, {c_[1] * t_:.2f}, {c_[2] * t_:.2f}, 1)'); SR_.append(f'[sub_resource type="QuadMesh" id="q_qc{i}"]{NL}material = SubResource("m_qc{i}")'); quang(f'QuangCot{i}', x, HD_ + YV[i] + .36, z + 1.3, 6.4 if k_ > .5 else 4.4, f'qc{i}')
    k_ > .5 and den(f'DenCot{i}', x, HD_ + YV[i] - .4, z + 2.2, f'{c_[0]}, {c_[1]}, {c_[2]}', 1.5, 7.0)
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_sao"]{NL}render_priority = 1{NL}shader = ExtResource("sh_sao"){NL}shader_parameter/cot = PackedVector2Array({", ".join(f"{x:.3f}, {z:.3f}" for x, z in COT)}){NL}shader_parameter/mau = PackedVector3Array({", ".join(f"{c_[0] ** 1.6:.3f}, {c_[1] ** 1.6:.3f}, {c_[2] ** 1.6:.3f}" for c_ in MAUC)}){NL}shader_parameter/tam = Vector2({CX}, {CZ}){NL}shader_parameter/sang = 0.0'); SR_.append(f'[sub_resource type="PlaneMesh" id="sao_q"]{NL}size = Vector2({2 * RC + 2}, {2 * RC + 2})')
N_.append(f'[node name="NgoiSao" type="MeshInstance3D" parent="."]{NL}position = Vector3({CX}, {HD_ + .04}, {CZ}){NL}cast_shadow = 0{NL}mesh = SubResource("sao_q"){NL}material_override = SubResource("m_sao"){NL}script = ExtResource("s_sao"){NL}tam = Vector2({CX}, {CZ})')
# ---- quạ: đậu đầu cột Thổ, tường thềm; kiếm ăn ở bãi đất tây ----
def dinh(k, x, z, px=0., pz=0., py=0.):
    v = np.array(MH[k].v, float).reshape(-1, 3, 3) + (px, py, pz); a, b, c_ = v[:, 0], v[:, 1], v[:, 2]; d = (b[:, 2] - c_[:, 2]) * (a[:, 0] - c_[:, 0]) + (c_[:, 0] - b[:, 0]) * (a[:, 2] - c_[:, 2]); ok = np.abs(d) > 1e-6; d = np.where(ok, d, 1)
    u = ((b[:, 2] - c_[:, 2]) * (x - c_[:, 0]) + (c_[:, 0] - b[:, 0]) * (z - c_[:, 2])) / d; w = ((c_[:, 2] - a[:, 2]) * (x - c_[:, 0]) + (a[:, 0] - c_[:, 0]) * (z - c_[:, 2])) / d; ok &= (u >= -1e-6) & (w >= -1e-6) & (u + w <= 1 + 1e-6)
    return float((u * a[:, 1] + w * b[:, 1] + (1 - u - w) * c_[:, 1])[ok].max()) if ok.any() else None
yq = HD_ + HCOT[4] + .37; x4, z4 = COT[4]; QUA_ = [('QuaCot', [(-24.6, 0., -4.0), (-26.2, 0., -2.4), (-23.9, 0., -1.2), (-26.8, 0., -5.4)], [(x4 + .75, yq, z4 + .5), (x4 - .7, yq, z4 + .6), (x4 + .1, yq, z4 - .8)], 31, .8)]
for ten, ch, da_, hat, so in QUA_: N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_se"){NL}anh = ExtResource("t_qua"){NL}ti = 0.46{NL}so = {so}{NL}hat = {hat}{NL}cho = {v3y(ch)}{NL}dau = {v3y(da_)}')
# ---- người ----
DX = 'huong_dung = "xuong"'; RG = lambda v, n_, them='': f'rieng = {v}\n{DX}\nnhip = {n_}' + them
NGUOI = [('ThayDoCot', 'thay_do_cot', (NG_[0][0], HD_, NG_[0][1]), RG(.7, 3.2)), ('KeXaQue', 'ke_xa_que', (NG_[1][0], HD_, NG_[1][1]), RG(.4, 4.0)), ('LinhCungT', 'linh_ma_cung', (NG_[2][0], HC, NG_[2][1]), RG(.22, 4.6)), ('LinhCungP', 'linh_ma_cung', (NG_[3][0], HC, NG_[3][1]), RG(.25, 4.2))]
def nap(a_):
    if not any(f'"n_{a_}"' in e for e in ER): ext('Texture2D', f'res://canh/nguoi/{a_}.png', f'n_{a_}'); ext('Texture2D', f'res://canh/nguoi/{a_}_khoi.png', f'k_{a_}')
for ten, a_, cho, them in NGUOI: nap(a_); N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_nguoi"){NL}position = Vector3({cho[0]:.2f}, {cho[1]:.2f}, {cho[2]:.2f}){NL}anh = ExtResource("n_{a_}"){NL}khoi = ExtResource("k_{a_}"){NL}{them}')
N_.append(f'[node name="LoiDan" type="Node" parent="."]{NL}script = ExtResource("s_dan"){NL}chu = "Phế Thành: Tế Đàn. Năm cột, năm vùng đất. Ba cột đã nứt."')
# ---- cổng ----
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, x_, z_, w, d, kh, them in (('Nam', 0., 37.4, 8.0, 1.2, 'toi = "res://canh/hac_vuc/pho_ma/pho_ma.tscn"\ncong_den = "Bac"', 'vao = Vector3(0, 0, -4)\nhuong_vao = "len"'), ('Bac', 0., -35.4, 5.6, 1.2, 'toi = "res://canh/hac_vuc/tien_dien/tien_dien.tscn"\ncong_den = "Nam"', 'vao = Vector3(0, 0, 2.6)\nhuong_vao = "xuong"')):
    SR_.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 40, {d})'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_:g}, 0, {z_:g}){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{kh}{NL}{them}'); N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 0.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR_) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.52, 0.47, 0.57, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.55, 0.50, 0.60, 1)'), ('light_color = Color(1, 0.92, 0.78, 1)', 'light_color = Color(1.0, 0.95, 0.95, 1)'), ('ambient_light_color = Color(0.66, 0.72, 0.9, 1)', 'ambient_light_color = Color(0.80, 0.78, 0.82, 1)'),
               ('adjustment_saturation = 1.1', 'adjustment_saturation = 1.0'), ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 62.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 80.0'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.03'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\ncay_roi = PackedStringArray("khong_co")\nco_buom = false\nco_tia = false\nmau_hat = Color(0.72, 0.5, 1, 0.6)\n\n[node name="ChienDau"')): sua(a_, b_)
sua('vat_lieu_phu = [', 'vat_lieu_phu = [' + ''.join(f'SubResource("m_vong{i}"), ' for i in range(5)))
sua('script = ExtResource("mq")\n', 'script = ExtResource("mq")\nvung_lui = Rect2(-10, -40, 20, 12)\nlui_them = 1.25\n')
sua('mesh = SubResource("mesh_nen")' + NL, 'mesh = ExtResource("m_nen")' + NL + 'material_override = SubResource("mat_nen")' + NL + 'cast_shadow = 0' + NL)
for k in ('mat_dan', 'co_kho', 'co_kho_n', 'co_lau_n', 'canh_xa'): f'mesh = ExtResource("m_{k}")' + NL in c and sua(f'mesh = ExtResource("m_{k}")' + NL, f'mesh = ExtResource("m_{k}")' + NL + 'cast_shadow = 0' + NL, -1)
open(TEP, 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat; atlas', at.cur, at2.cur, at3.cur, 'ranh', len(RANH), 'nguoi', len(NGUOI), 'tam giac', sum(len(MH[p[0]].v) // 3 for p in P))
