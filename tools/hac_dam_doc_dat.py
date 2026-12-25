# Phần cuối của tools/hac_dam_doc.py (chạy từ tệp đó): đặt vật, sậy, va chạm, người, quái, nước, thác, sương, ba cổng.
import shutil
P = []; RANH = []
def add(k, x, z, y=0., q=0.): P.append((k, x, y, z, q))
def R2(x0, x1, z0, z1, q=0.): RANH.append((x1 - x0, z1 - z0, (x0 + x1) / 2, (z0 + z1) / 2, q))
def ranh_doan(a, b, day=.8, them=.4): a, b = np.array(a, float), np.array(b, float); c_ = (a + b) / 2; d_ = b - a; RANH.append((float(np.hypot(*d_)) + them, day, float(c_[0]), float(c_[1]), -math.degrees(math.atan2(d_[1], d_[0]))))
for k in ('vach', 'cau_van', 'sao_do', 'thuyen'): add(k, 0, 0)
add('nha_san', *NHA); add('mai_san', *NHA); add('gian_phoi', *PHOI); DEN = (NHA[0] - 6.0, 3.5, NHA[1] + 3.7); add('den_say', DEN[0], DEN[2], DEN[1])
COCC = [(-2.2, 34.8), (4.6, 34.8), (-45.8, -11.6), (-45.8, -4.4)]
add('dd_rao_bac', 0, 0); add('dd_rao_nam', 0, 0); add('dd_cong', RAOX, CZ, 0, 90.); LUAT = [(RAOX + 3.6, CZ - 6.6), (RAOX + 3.6, CZ + 6.6)]
for x, z in LUAT: add('chau_lua_', x, z)
for x, z in COCC: add('coc_cong', x, z)
for k, x, z in LIEU: add(k, x, z, 0. if sd_(x, z) > 0 else YN - .2)
# ---- người, quái ----
RG = lambda v, n_, h='xuong', them='': f'rieng = {v}\nhuong_dung = "{h}"\nnhip = {n_}' + them
NG_ = [(20.6, -15.2)]; DN = [(41.6, 1.6), (40.6, -5), (38.8, -12), (39.4, -17.2)]; TUA = [(*p, 0., '') for p in DN[1:-1]]
NGUOI = [('NguoiDoNuoc', 'do_nuoc', (NG_[0][0], 0., NG_[0][1]), RG(.5, 4.0)), ('NguoiCatSay', 'cat_say', [(*DN[0], 5.0, 'xuong'), *TUA, (*DN[-1], 5.5, 'len'), *TUA[::-1]], 'toc = 1.6')]
QUAI = [(x, z, 'ran_nuoc') for x, z in RAN] + [(x, z, 'thiem_yeu') for x, z in THIEM] + [(*VUONG, 'thiem_vuong')]
# ---- sậy mọc dọc mép nước, cỏ khô trên bãi ----
dl_ = lambda x, z: min(kc(x, z, p) for p in LOI)
def cam(x, z, le=0.):
    if dl_(x, z) < 2.3 + le or any(x0 - 1.2 - le < x < x1 + 1.2 + le and z0 - 1.6 - le < z < z1 + 1.6 + le for x0, z0, x1, z1, _ in CAU): return True
    if abs(x - NHA[0]) < 7.4 and -4.6 < z - NHA[1] < 7.6 or abs(x - PHOI[0]) < 4.8 and -2 < z - PHOI[1] < 4.4 or math.hypot(x - THUYEN[0], z - THUYEN[1]) < 3.6: return True
    if any(math.hypot(x - a, z - b) < r for a, b, r in [(a, b, 2.2) for a, b in NG_ + DN] + [(a, b, 1.9) for _, a, b in LIEU] + [(a, b, 2.2) for a, b, _ in QUAI] + [(a, b, r + 1.2) for a, b, r in ROI] + [(a, b, 1.2) for a, b in SAO]): return True
    return sda_(x, z) > -.6 or x > RAOX - 1.6
g = np.random.default_rng(36); nS = 0
for _ in range(7000):
    x, z = g.uniform(-58, 58), g.uniform(-44, 46); s = sd_(x, z)
    if not (-1.7 < s < .35) or cam(x, z) or g.random() > (.62 if abs(x) < 48 and abs(z) < 37 else .4): continue
    if any(math.hypot(x - p[1], z - p[3]) < 1.15 for p in P[-40:] if p[0].startswith('say')): continue
    add('say' if g.random() < .55 else 'say_n', x, z, YN - .08 if s < 0 else 0.); nS += 1
for _ in range(900):
    x, z = g.uniform(-47, 47), g.uniform(-34, 36); s = sd_(x, z)
    if s > 1.2 and bai(x, z) and not cam(x, z, .5) and g.random() < .16: add(('co_kho', 'co_kho_n')[int(g.integers(2))], x, z)
print('say', nS, 'co kho', sum(p[0].startswith('co_kho') for p in P)); moc('dat')
# ======================== ảnh độ sâu cho mặt nước ========================
sau = np.clip(-SD / 2.0, 0, 1); gon = np.zeros_like(sau)
for x, z in COC: gon = np.maximum(gon, np.clip(1 - np.hypot(bx - x, bz - z) / 1.25, 0, 1) * .8)
for x, z, r in ROI: gon = np.maximum(gon, np.clip(1 - np.hypot(bx - x, (bz - z) * 1.3) / (r * 2.2), 0, 1))
vg_ = nd.gaussian_filter(np.random.default_rng(31).random((bh // 24 + 2, bw // 24 + 2)), 1.0); vg_ = nd.zoom(vg_, 24, order=3)[:bh, :bw]; vg_ = (vg_ > np.quantile(vg_, .42)) * 1.   # vùng có váng tím: mảng lớn, cố định
Image.fromarray(np.dstack([sau * 255, gon * 255, vg_ * 255]).clip(0, 255).astype(np.uint8)).save(OUT + 'do_sau.png')
RIENG = ('mat_san', 'mat_nuoc', 'suoi_nui', 'thac_a', 'thac_b', 'thac_c'); dung = {p[0] for p in P} | set(RIENG)
for k in list(MH): MH[k].save(OUT + f'{k}.obj') if k in dung else MH.pop(k)
at.im.save(OUT + 'bang_mau.png'); at3.im.save(OUT + 'bang_xa.png'); mesh = {k: RES + f'{k}.obj' for k in MH if k not in RIENG}
HV = dict(nha_san=[(11.6, 7.2, 0, .2), (2.6, 1.6, 0, 4.4)], gian_phoi=[(7.6, 2.2, 0, .5), (3.4, 1.0, -1.2, 2.8), (3.4, 1.0, 1.6, 3.0)], coc_cong=[(.7, .7, 0, 0)], lieu=[(1.7, 1.1, 0, 0)], lieu2=[(1.5, 1.0, 0, 0)], lieu_n=[(1.3, .9, 0, 0)], lieu_n2=[(1.1, .9, 0, 0)])
SP = (40.4, CZ); cay_ = [k for k in MH if k.startswith(('lieu', 'say', 'co_'))]; mai_ = ['mai_san', 'nha_san', 'dd_rao_bac', 'dd_rao_nam', 'dd_cong']; da_ = ['vach']
MAT = {'mat_cc': (RES + 'bang_mau.png', [k for k in mesh if k not in cay_ + mai_ + da_]), 'mat_cay': (RES + 'bang_mau.png', cay_), 'mat_mai': (RES + 'bang_mau.png', mai_), 'mat_da': (RES + 'bang_xa.png', da_)}
TEP = OUT + 'dam_doc.tscn'; n = viet_canh(G, 'DamDoc', RES + 'nen.png', W0, D0, spawn=SP, gioi_min=(-47.6, -36.), gioi_max=(47.6, 37.), quai=True, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=MAT, hop_va_cham=HV, den=(), out=TEP)
shutil.copy(G + '/canh/hac_vuc/cong_do/suong.png', OUT + 'suong.png'); shutil.copy(G + '/canh/hac_vuc/cong_do/qua.png', OUT + 'qua.png')

# ======================== chặn đường: mép nước, lan can cầu, chân người ========================
trong_cau = lambda x, z, le=.3: any(x0 - le < x < x1 + le and z0 - .45 < z < z1 + .45 for x0, z0, x1, z1, _ in CAU)
for k, ps in BO.items():
    ds = ps[::2] + ps[:1]
    for a, b in zip(ds, ds[1:]):
        mx, mz = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        if abs(mx) > 51 or abs(mz) > 41 or trong_cau(mx, mz): continue
        ranh_doan(a, b, .8, .3)
for x0, z0, x1, z1, t in CAU:
    if t == 'x': R2(x0, x1, z0 - .62, z0 - .22); R2(x0, x1, z1 + .22, z1 + .62)
    else: R2(x0 - .62, x0 - .22, z0, z1); R2(x1 + .22, x1 + .62, z0, z1)
R2(RAOX - .5, RAOX + .5, -26, CZ - 4.5); R2(RAOX - .5, RAOX + .5, CZ + 4.5, 7)                    # rào cọc hai bên cổng
for x, z in NG_: R2(x - .42, x + .42, z - .30, z + .30)

# ======================== cảnh ========================
c = open(TEP, encoding='utf8').read(); ER, SR_, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]') if not any(f'id="{i}"' in e for e in ER) else None; return i
for s_, i_ in (('nguoi_cho', 's_nguoi'), ('cong_canh', 's_cong'), ('do_hoa_nhe', 's_nhe'), ('loi_dan', 's_dan'), ('mat_cao', 's_cao'), ('gio_bien', 's_gio'), ('quang_lua', 's_quang'), ('lua_chay', 's_lua'), ('chim_se', 's_se'), ('chim_bay_ngang', 's_ngang'), ('bui_nuoc', 's_bui')): ext('Script', f'res://canh/{s_}.gd', i_)
for k in RIENG: ext('ArrayMesh', RES + k + '.obj', 'l_' + k)
for k in ('vet_gio', 'suong', 'quang_tron', 'dam_doc', 'thac', 'suoi'): ext('Shader', f'res://canh/khong_khi/{k}.gdshader', f'sh_{k}')
for t_, i_ in ((RES + 'nen.png', 't_nen'), (RES + 'do_sau.png', 't_sau'), (RES + 'suong.png', 't_suong'), (RES + 'qua.png', 't_qua')): ext('Texture2D', t_, i_)
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
for k, bk in (('mat_cay', 3.0), ('mat_mai', 4.6), ('mat_da', 2.6)): i_ = c.index(f'id="{k}"'); j_ = c.index('ban_kinh = 1.9', i_); c = c[:j_] + f'ban_kinh = {bk}' + c[j_ + 14:]
V2_ = lambda a, b: f'Vector2({a:g}, {b:g})'; SUONG = 'Color(0.70, 0.67, 0.84, 1)'
def vl(i, sh, **k): SR_.append(f'[sub_resource type="ShaderMaterial" id="{i}"]{NL}shader = ExtResource("sh_{sh}")' + ''.join(f'{NL}shader_parameter/{q} = {v}' for q, v in k.items()))
def luoi_(ten, k, m, pos=(0, 0, 0)): N_.append(f'[node name="{ten}" type="MeshInstance3D" parent="."]{NL}position = Vector3({pos[0]:g}, {pos[1]:g}, {pos[2]:g}){NL}cast_shadow = 0{NL}material_override = SubResource("{m}"){NL}mesh = ExtResource("l_{k}")')
_N = dict(anh='ExtResource("t_nen")', do_sau='ExtResource("t_sau")', goc=V2_(BX0, BZ0), rong=V2_(W0, D0))
vl('m_dam', 'dam_doc', **_N); luoi_('MatNuoc', 'mat_nuoc', 'm_dam')
vl('m_nguon', 'suoi', **{**_N, 'co_dinh': .62, 'day_rieng': 'Color(0.40, 0.40, 0.50, 1)', 'nuoc': 'Color(0.52, 0.62, 0.72, 1)', 'sau_tham': 'Color(0.30, 0.40, 0.54, 1)'}); luoi_('SuoiNui', 'suoi_nui', 'm_nguon')
vl('m_thac', 'thac', mau_suong=SUONG); [luoi_(t_, k, 'm_thac') for t_, k in (('ThacA', 'thac_a'), ('ThacB', 'thac_b'), ('ThacC', 'thac_c'))]
for t_, pos, k in (('BuiThacA', (THAC_A[0], YN + .1, -23.9), dict(amount=14, ngang=2.0, cao_len=1.7, to=2.0, dam=.30, giot=14)), ('BuiThem', (THAC_A[0], YL + .15, -28.6), dict(amount=9, ngang=1.3, cao_len=1.1, to=1.4, dam=.24, giot=10)), ('BuiThacC', (THAC_C[0], YN + .1, -28.2), dict(amount=8, ngang=1.0, cao_len=1.2, to=1.3, dam=.24, giot=10))):
    N_.append(f'[node name="{t_}" type="CPUParticles3D" parent="."]{NL}position = Vector3({pos[0]:.2f}, {pos[1]:.2f}, {pos[2]:.2f}){NL}script = ExtResource("s_bui")' + ''.join(f'{NL}{q} = {v}' for q, v in k.items()))
N_.append('[node name="Ranh" type="StaticBody3D" parent="."]')
for i, (w, d, x_, z_, q) in enumerate(RANH): SR_.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, 40, {d:.2f})'); N_.append(f'[node name="Ranh{i}" type="CollisionShape3D" parent="Ranh"]{NL}position = Vector3({x_:.2f}, 6, {z_:.2f}){NL}' + (f'rotation_degrees = Vector3(0, {q:.1f}, 0){NL}' if q else '') + f'shape = SubResource("ranh_{i}")')
# quái không qua cầu: bãi nào ở bãi nấy (tầng 4 chỉ chặn quái)
N_.append(f'[node name="RanhQuy" type="StaticBody3D" parent="."]{NL}collision_layer = 4{NL}collision_mask = 0')
for i, (x0, z0, x1, z1, t) in enumerate(CAU):
    for j, s in enumerate((.12, .88)):
        w, d, x_, z_ = (.8, z1 - z0 + 2, x0 + (x1 - x0) * s, (z0 + z1) / 2) if t == 'x' else (x1 - x0 + 2, .8, (x0 + x1) / 2, z0 + (z1 - z0) * s)
        SR_.append(f'[sub_resource type="BoxShape3D" id="rq_{i}{j}"]{NL}size = Vector3({w:.2f}, 40, {d:.2f})'); N_.append(f'[node name="Hop{i}{j}" type="CollisionShape3D" parent="RanhQuy"]{NL}position = Vector3({x_:.2f}, 6, {z_:.2f}){NL}shape = SubResource("rq_{i}{j}")')
r2 = lambda x0, x1, z0, z1: f'Rect2({x0:g}, {z0:g}, {x1 - x0:g}, {z1 - z0:g})'
for i, (x0, z0, x1, z1, t) in enumerate(CAU): N_.append(f'[node name="MatCau{i}" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}cao = {YC_:g}{NL}mat = {r2(x0 - .1, x1 + .1, z0 - .3, z1 + .3)}')
# ---- gió, sương ----
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_vet"]{NL}shader = ExtResource("sh_vet_gio"){NL}shader_parameter/mau = Vector3(0.80, 0.80, 0.94)'); N_.append(f'[node name="Gio" type="Node3D" parent="."]{NL}script = ExtResource("s_gio"){NL}chat = SubResource("m_vet"){NL}huong = Vector3(0.98, 0, 0.2)')
for ten, x, y, z, w, h, k in (('SuongBac', 20, 7., -46., 120, 9.0, 1), ('SuongSao', -6, 1.0, -21, 56, 2.6, 0), ('SuongTay', -33, .9, 9, 40, 2.3, 2), ('SuongDong', 27, .9, 11.6, 46, 2.3, 0), ('SuongNam', 0, 1.0, 44, 150, 3.6, 2), ('SuongNam2', 6, 1.6, 50, 150, 5.0, 1), ('SuongXaTay', -60, 2.0, -2, 30, 4.4, 1), ('SuongXaDong', 60, 2.0, -6, 30, 4.4, 1), ('SuongThac', -29, 1.3, -22.4, 22, 3.0, 2)):
    toc, manh = ((.010, .30), (-.008, .40), (.012, .24))[k]; lap = max(1, round(w / 21.3 * (2.4 / h) ** .5, 2))
    SR_.append(f'[sub_resource type="ShaderMaterial" id="m_{ten}"]{NL}render_priority = 1{NL}shader = ExtResource("sh_suong"){NL}shader_parameter/anh = ExtResource("t_suong"){NL}shader_parameter/lap = Vector2({lap}, 1){NL}shader_parameter/toc = {toc}{NL}shader_parameter/manh = {manh}{NL}shader_parameter/mau = {SUONG}')
    SR_.append(f'[sub_resource type="QuadMesh" id="{ten}_q"]{NL}material = SubResource("m_{ten}"){NL}size = Vector2({w}, {h})'); N_.append(f'[node name="{ten}" type="MeshInstance3D" parent="."]{NL}position = Vector3({x}, {y:g}, {z}){NL}cast_shadow = 0{NL}mesh = SubResource("{ten}_q")')
# ---- đèn nhà sàn ----
v4 = lambda ds: 'PackedVector4Array(' + ', '.join(f'{x:.2f}, {y:.2f}, {z:.2f}, {k:g}' for x, y, z, k in ds) + ')'
for i_, mau in (('quang_v', '0.52, 0.29, 0.10'), ('quang_l', '0.80, 0.46, 0.18')): SR_.append(f'[sub_resource type="ShaderMaterial" id="m_{i_}"]{NL}render_priority = 2{NL}shader = ExtResource("sh_quang_tron"){NL}shader_parameter/mau = Color({mau}, 1)')
for ten, ds, k in (('QuangCua', [(NHA[0] - 2.9, 3.1, NHA[1] + 2.5, 2.6)], 'quang_v'), ('QuangDen', [(DEN[0], DEN[1] + .3, DEN[2] + .3, 3.2)] + [(x, 1.9, z + .4, 3.0) for x, z in LUAT], 'quang_l')): N_.append(f'[node name="{ten}" type="MultiMeshInstance3D" parent="."]{NL}material_override = SubResource("m_{k}"){NL}cast_shadow = 0{NL}script = ExtResource("s_quang"){NL}cho = {v4(ds)}')
def den(ten, x, y, z, mau, nang, tam): N_.append(f'[node name="{ten}" type="OmniLight3D" parent="."]{NL}position = Vector3({x:g}, {y:.2f}, {z:g}){NL}light_color = Color({mau}, 1){NL}light_energy = {nang:g}{NL}omni_range = {tam:g}{NL}distance_fade_enabled = true{NL}distance_fade_begin = 38.0{NL}distance_fade_length = 8.0')
for i, (x, z) in enumerate(LUAT): N_.append(f'[node name="LuaChau{i}" type="Node3D" parent="."]{NL}position = Vector3({x:g}, 1.72, {z:g}){NL}script = ExtResource("s_lua"){NL}co = 0.7{NL}nang_den = 2.0{NL}tam_den = 9.0')
den('DenNhaSan', NHA[0] - 1.6, 3.4, NHA[1] + 4.6, '1.0, 0.72, 0.44', .9, 7.5); den('DenSay', DEN[0], DEN[1] + .2, DEN[2] + .8, '1.0, 0.70, 0.40', 1.8, 10.)
# ---- người ----
v3_ = lambda ds: 'PackedVector3Array(' + ', '.join(f'{x:.2f}, 0, {z:.2f}' for x, z in ds) + ')'
for ten, a_, cho, them in NGUOI:
    if not os.path.exists(G + f'/canh/nguoi/{a_}.png'): print('chua co hinh', a_); continue
    ext('Texture2D', f'res://canh/nguoi/{a_}.png', f'n_{a_}'); ext('Texture2D', f'res://canh/nguoi/{a_}_khoi.png', f'k_{a_}'); vt_ = f'position = Vector3({cho[0]:.2f}, {cho[1]:.2f}, {cho[2]:.2f}){NL}' if isinstance(cho, tuple) else f'duong = {v3_([d[:2] for d in cho])}{NL}dung_tai = PackedFloat32Array({", ".join(str(d[2]) for d in cho)}){NL}nhin_tai = PackedStringArray({", ".join(chr(34) + d[3] + chr(34) for d in cho)}){NL}'
    N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_nguoi"){NL}{vt_}anh = ExtResource("n_{a_}"){NL}khoi = ExtResource("k_{a_}"){NL}{them}')
N_.append(f'[node name="LoiDan" type="Node" parent="."]{NL}script = ExtResource("s_dan"){NL}chu = "Đầm Độc. Nước tuyết từ núi Kim chảy xuống đây thì không chảy đi đâu nữa."')
# ---- quạ: đậu đầu sào đo nước và xà giàn phơi, sà xuống bãi; ba con bay ngang trời ----
v3q = lambda ds: 'PackedVector3Array(' + ', '.join(f'{q:.3f}' for p in ds for q in p) + ')'
for ten, hat, so_, cho_, dau_ in (('QuaSao', 27, .6, [(-5.6, 0, -4.6), (-3.4, 0, -3.4)], [(SAO[2][0], 4.03, SAO[2][1]), (SAO[3][0], 4.33, SAO[3][1])]), ('QuaPhoi', 31, .7, [(33.4, 0, -15.6), (35.2, 0, -14.4)], [(PHOI[0] - 3.3, 2.98, PHOI[1]), (PHOI[0] + 3.3, 2.98, PHOI[1])])):
    N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_se"){NL}anh = ExtResource("t_qua"){NL}ti = 0.46{NL}so = {so_:g}{NL}hat = {hat}{NL}tu_bay = true{NL}cho = {v3q(cho_)}{NL}dau = {v3q(dau_)}')
N_.append(f'[node name="QuaBayNgang" type="Node3D" parent="."]{NL}script = ExtResource("s_ngang"){NL}anh = ExtResource("t_qua"){NL}ti = 0.46')
sua('script = ExtResource("cd")\n', 'script = ExtResource("cd")\ntha_rieng = PackedVector3Array(' + ', '.join(f'{x:g}, 0, {z:g}' for x, z, _ in QUAI) + ')\ntha_loai = PackedStringArray(' + ', '.join(f'"{t}"' for *_, t in QUAI) + ')\nhoi_sinh = 18.0\n')
# ---- cổng ----
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, x_, z_, w, d, kh, them in (('Dong', 47.2, CZ, 1.2, 8.8, 'toi = "res://canh/hac_vuc/trai_luu_day/trai_luu_day.tscn"\ncong_den = "Tay"', 'vao = Vector3(-6.8, 0, 0)\nhuong_vao = "trai"'), ('Tay', -47.4, -8., 1.2, 7.6, 'khoa = "Đường sang Cầu Vong Hồn chưa mở."', 'vao = Vector3(3.8, 0, 0)\nhuong_vao = "phai"'), ('Nam', 1.2, 36.8, 7.6, 1.2, 'khoa = "Đường xuống Làng Bỏ Hoang chưa mở."', 'vao = Vector3(0, 0, -3.2)\nhuong_vao = "len"')):
    SR_.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 40, {d})'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_:g}, 0, {z_:g}){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{kh}{NL}{them}'); N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 0.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR_) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.32, 0.29, 0.40, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.44, 0.40, 0.52, 1)'), ('light_color = Color(1, 0.92, 0.78, 1)', 'light_color = Color(0.96, 0.93, 1.0, 1)'), ('ambient_light_color = Color(0.66, 0.72, 0.9, 1)', 'ambient_light_color = Color(0.78, 0.75, 0.86, 1)'),
               ('adjustment_saturation = 1.1', 'adjustment_saturation = 1.04'), ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 62.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 80.0'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.03'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\ncay_roi = PackedStringArray("khong_co")\nco_buom = false\nco_tia = false\nmau_hat = Color(0.82, 0.80, 1, 0.5)\n\n[node name="ChienDau"')): sua(a_, b_)
sua('mesh = SubResource("mesh_nen")' + NL, 'mesh = ExtResource("l_mat_san")' + NL + 'material_override = SubResource("mat_nen")' + NL + 'cast_shadow = 0' + NL)
for k in ('say', 'say_n', 'co_kho', 'co_kho_n', 'vach'): f'mesh = ExtResource("m_{k}")' + NL in c and sua(f'mesh = ExtResource("m_{k}")' + NL, f'mesh = ExtResource("m_{k}")' + NL + 'cast_shadow = 0' + NL, -1)
open(TEP, 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat; atlas', at.cur, at3.cur, 'ranh', len(RANH), 'nguoi', len(NGUOI), 'tam giac', sum(len(MH[p[0]].v) // 3 for p in P))
