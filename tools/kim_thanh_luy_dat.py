"""Đặt vật, va chạm, đèn lửa, người và cổng của Thành Lũy Hắc Biên (chạy từ kim_thanh_luy.py)."""
from ban_do import viet_canh
P = []; TL = {}                                                                      # TL: phóng to riêng phần hình của vài món mượn
def add(k, x, z, y=0., q=0., tl=0): P.append((k, x, y, z, q)); tl and TL.__setitem__(k, tl)
DT, LT, CC, BH, CD_ = 'kim/doanh_trai', 'kim/lang_tho_mo', 'kim/chien_truong_co', 'kim/bang_ho', 'hac_vuc/cong_do'
MUON = {k: DT for k in ('choi_canh', 'trong_tran', 'gia_giao', 'leu_linh', 'thung', 'thung_tron', 'thung_nuoc', 'dong_cui', 'cot_den_go', 'cot_den_go2', 'tung', 'tung_nho', 'tung_to', 'cum_thong', 'thong_to', 'da_tuyet', 'da_nho', 'bui_tuyet')}
MUON |= {k: LT for k in ('lo_ren', 'goong', 'de', 'bao_than', 'dong_quang')} | {'bep_lua': BH, 'cum_bang_0': BH, 'cum_bang_1': BH, 'cum_bang_2': BH} | {k: CD_ for k in ('cay_so', 'cay_so_n', 'co_kho', 'co_kho_n', 'co_lau', 'co_lau_n')}
MUON |= {k: CC for k in ['suon_0', 'suon_2', 'so_quy', 'xuong_0', 'xuong_1', 'xuong_2'] + [f'kiem_to_{i}' for i in range(12)] + [f'kiem_nho_{i}' for i in range(32)] + [f'co_rach_{i}' for i in range(6)]}
VUNG = [(-30, -15.6, 14, 6.2), (30, -15.6, 14, 6.2), (-18.4, -31.6, 10, 5.4), (19, -32.4, 10.4, 5.4), (-35, -42, 11, 5.8), (34.4, -42.6, 11, 5.6)]
def cach_vung(x, z): return min(math.hypot((x - a) / c_, (z - b) / d) for a, b, c_, d in VUNG)
duong_ = lambda x, z: float(gan_duong(np.array([[x]]), np.array([[z]]), BAC_)[0, 0])
# ---- thành, cổng, bậc ----
for k in ('tuong_ngoai', 'tuong_ke_nam', 'ray', 'thac_bang'): add(k, 0, 0, -HT if k == 'ray' else 0)
for k in DA_MEP: add(k, 0, 0)
for s in (-1, 1): add('thap_cong', s * XT, 0); add('tru_cong', s * 4.95, 5.6)
add('canh_d', -5.2, 6.3, 0, 34); add('canh_t', 5.2, 6.3, 0, -34); add('bac_lon', 0, ZB0, -HT); add('cong_sau', 40.8, 5.4)
for s in (-1, 1):
    for i, x in enumerate(np.arange(9.0, 47, 7.0)): add(f'coc_nhon_{i % 3}', s * x, -3.6 - .3 * (i % 2)); add(f'coc_nhon_{(i + 1) % 3}', s * (x + 1.4), -6.3 + .2 * (i % 2))
# ---- sân tường ----
add('trong_tran', -32, 12.6, 0, 0, 1.3); add('choi_canh', 27.5, 11.6); add('mai_choi', 27.5, 11.6); add('gia_giao', -20, 9.4); add('gia_giao', 17, 9.4); add('gia_giao', -24.6, 9.2)
for s in (-1, 1): add('chau_vang', s * 8, 13)
for x in DUOC_N: add('duoc', x, 5.75, 1.32)
for x in DUOC_K: add('duoc', x, 20.7, .85 + .0)
for x, z in ((-38.4, 14.6), (-26.4, 15.6), (22.4, 12.4), (35.6, 13.6)): add('coc_co', x, z)
for k, x, z in (('thung', -36.8, 9.4), ('thung_tron', -38.8, 10.6), ('thung', 31.8, 9.6), ('thung', 23.0, 8.8), ('thung_tron', 33.8, 10.8), ('thung_tron', -16.6, 8.8), ('thung', -43.0, 12.4)): add(k, x, z)
add('cum_bang_1', 45.6, 9.6); add('cum_bang_2', 44.6, 18.2)
# ---- trại dưới chân tường ----
Y = -HT; add('lo_ren', -31, 29.4, Y); add('de', -27.0, 32.4, Y); add('bao_than', -36.0, 32.0, Y); add('bao_than', -38.4, 33.4, Y); add('dong_quang', -40.4, 30.6, Y); add('dong_quang', -24.6, 28.8, Y); add('thung_nuoc', -34.0, 32.4, Y)
for x, z, q in ((-13.6, 32.6, 34), (-20.0, 37.8, 38), (-25.4, 41.2, 24)): add('goong', x, z, Y + .16, q)
for x, z, q in ((18, 29.8, 4), (32.8, 34.4, -5), (27.4, 46.8, -4)): add('leu_linh', x, z, Y, q)
add('bep_lua', 17, 36.4, Y); add('gia_giao', 10.4, 25.6, Y); add('gia_giao', -11.6, 25.6, Y)
for s in (-1, 1):
    for z in (25.6, 36.4): add('coc_co', s * 7.8, z, Y)
for k, x, z in (('cot_den_go', -9.6, 42.6), ('cot_den_go2', 9.6, 42.0), ('cot_den_go2', 23.6, 36.8), ('thung', 24.6, 29.2), ('thung', 38.4, 38.6), ('thung_tron', 36.4, 39.8), ('thung', 20.4, 48.0), ('thung_tron', 13.6, 41.4), ('dong_cui', 12.6, 33.2), ('thung', -21.4, 28.2), ('thung_tron', -19.0, 27.2), ('dong_cui', -39.8, 36.0), ('thung', -17.0, 45.0)): add(k, x, z, Y)
for k, x, z in (('tung', -42.4, 40.4), ('tung_nho', -39.6, 45.2), ('tung_nho', -33.0, 49.0), ('tung_nho', 41.6, 29.0), ('tung', 42.6, 42.6), ('tung_nho', 38.0, 47.8), ('tung_nho', 12.6, 49.4), ('tung_nho', -10.8, 48.8), ('tung_nho', -24.4, 49.6), ('tung_nho', 41.0, 35.4)): add(k, x, z, Y)
for k, x, z in (('bui_tuyet', -8.6, 40.2), ('bui_tuyet', 8.8, 46.6), ('bui_tuyet', -43.0, 34.4), ('da_nho', -36.4, 41.4), ('da_nho', 33.4, 41.8), ('bui_tuyet', 35.4, 27.0), ('bui_tuyet', -15.6, 28.4), ('da_nho', -7.6, 50.4), ('bui_tuyet', 34.4, 49.6), ('da_nho', 42.0, 33.0), ('cum_bang_0', 43.4, 26.4), ('cum_bang_1', 43.2, 38.4), ('cum_bang_2', 41.4, 24.4), ('bui_tuyet', -30.6, 45.6), ('da_nho', 8.4, 51.2)): add(k, x, z, Y)
for i, x in enumerate(np.arange(-46, 47, 4.6)):
    if abs(x) > 6: add(('tung', 'cum_thong', 'tung_nho')[i % 3], x + rng.uniform(-.8, .8), 58 + rng.uniform(-.8, .8), Y); add(('cum_thong', 'tung')[i % 2], x + 2, 64 + rng.uniform(-1, 1), Y)
# ---- chiến trường ----
add('suon_0', -43.0, -31.4); add('suon_2', 14.6, -46.6); add('so_quy', -12.4, -47.4); add('xuong_1', 8.4, -26.2); add('xuong_0', -8.8, -36.0); add('xuong_2', 42.0, -30.6); add('xuong_1', -43.0, -24.2)
for i, (x, z) in enumerate(((-7.8, -13.0), (8.2, -17.4), (-8.6, -27.4), (32.2, -34.2), (-44.0, -12.4), (9.6, -40.2))): add(f'co_rach_{i}', x, z)
for x, z, q in ((-9.6, -10.4, 6), (9.4, -10.6, -8), (-46.0, -20.6, 60), (45.6, -22.6, -50), (-30, -34.8, 14)): add('cu_ma', x, z, 0, q)
for k, x, z in (('cay_so', -45.0, -47.0), ('cay_so_n', 45.2, -34.6), ('cay_so', 25.0, -49.6), ('cay_so_n', -24.4, -49.4), ('cay_so_n', -45.6, -36.6), ('cay_so', 46.0, -11.4)): add(k, x, z)
gd = np.random.default_rng(404); DAT = [(p[1], p[3], 3.4 if p[0].startswith(('suon', 'so_quy')) else 1.8) for p in P if p[3] < -8.4]; i = 0
def trong(x, z, r=1.2): return duong_(x, z) > 5.2 and all(math.hypot(x - a, z - b) > r + c_ * .8 for a, b, c_ in DAT)
for lan in range(2000):                                                              # kiếm, lao cắm quanh mép các vùng quái, chừa giữa vùng và đường
    if i >= 58: break
    x, z = gd.uniform(-45.5, 45.5), gd.uniform(-49, -9.6); r = cach_vung(x, z)
    if r < .86 or not trong(x, z): continue
    k = (f'kiem_nho_{i % 32}', f'kiem_to_{i % 12}', f'kiem_nho_{(i * 7) % 32}', f'lao_{i % 4}')[i % 4]; add(k, x, z, 0, gd.uniform(-20, 20)); DAT.append((x, z, 1.0)); i += 1
print('kiem lao', i); i = 0
for lan in range(4000):
    if i >= 110: break
    x, z = gd.uniform(-46, 46), gd.uniform(-50, -8.8)
    if not trong(x, z, .5): continue
    add(('co_kho', 'co_kho_n', 'co_lau_n', 'co_kho', 'co_lau')[int(gd.integers(5))], x, z); DAT.append((x, z, .5)); i += 1
for x in (-62, -48, -33, -19, 17, 30, 44, 60): add(('cay_so', 'cay_so_n')[int(gd.integers(2))], x, -61 + gd.uniform(-2, 2))

dung = {p[0] for p in P}
for f in os.listdir(OUT): f.endswith(('.obj', '.obj.import')) and f.split('.')[0] not in MH and os.remove(OUT + f)
for k, m in MH.items(): assert k in dung or print('chua dat', k) is None, k; m.save(OUT + f'{k}.obj')
at.im.save(OUT + 'bang_mau.png'); mesh = {k: RES + f'{k}.obj' for k in MH} | {k: f'res://canh/{d}/{k}.obj' for k, d in MUON.items()}
LON = [k for k in MH if k.startswith(('tuong', 'thap', 'da_', 'vach', 'canh_', 'cong_', 'tru_', 'bac_'))]; VL = {'mat_tl': (RES + 'bang_mau.png', [k for k in MH if k not in LON]), 'mat_lon': (RES + 'bang_mau.png', LON)}
for i, d in enumerate((DT, LT, CC, BH, CD_)): VL[f'mat_m{i}'] = (f'res://canh/{d}/bang_mau.png', [k for k, d_ in MUON.items() if d_ == d])
HV = dict(leu_linh=[(9.4, 6.3, 0, -3.0)], choi_canh=[(5.0, 5.0, 0, 0)], trong_tran=[(4.6, 3.0, 0, 0)], gia_giao=[(3.8, 1.0, 0, -.3)], thung=[(2.4, 1.4, 0, -.5)], thung_tron=[(2.2, 1.2, 0, -.5)], thung_nuoc=[(1.6, 1.1, 0, -.2)], dong_cui=[(3.3, 1.5, 0, -.5)], cot_den_go=[(.9, .8, -.4, -.1)], cot_den_go2=[(.9, .8, .4, -.1)], da_tuyet=[(3.2, 1.8, 0, -.6)], da_nho=[(2.0, 1.1, 0, -.4)],
          tung=[(1.8, 1.4, 0, 0)], tung_nho=[(1.3, 1.1, 0, 0)], lo_ren=[(9.6, 5.8, 0, -2.5), (2.6, 2.4, -5.0, -1.6)], goong=[(2.8, 1.9, 0, 0)], de=[(1.4, .9, 0, -.2)], bao_than=[(2.2, 1.1, 0, -.2)], dong_quang=[(2.6, 1.8, 0, 0)], bep_lua=[(2.4, 1.6, 0, .2)], cum_bang_0=[(4.2, 1.5, 0, 0)], cum_bang_1=[(3.0, 1.5, 0, 0)], cum_bang_2=[(1.8, 1.4, 0, 0)],
          cay_so=[(1.7, 1.3, 0, -.1)], cay_so_n=[(1.5, 1.2, 0, -.1)], suon_0=[(11.6, 1.2, 4, 0)], suon_2=[(8.6, 1.2, 2.6, 0)], so_quy=[(8.2, 1.8, .6, -.2)], xuong_0=[(8.0, 1.2, 0, 0)], xuong_1=[(5.0, 1.1, 0, 0)], xuong_2=[(10.6, 1.3, 0, 0)], chau_vang=[(2.4, 2.4, 0, 0)], coc_co=[(1.3, 1.3, 0, 0)], cu_ma=[(5.0, 1.2, 0, 0)],
          tru_cong=[(1.1, 1.1, 0, 0)], canh_t=[(4.4, .6, 2.15, 0)], canh_d=[(4.4, .6, -2.15, 0)], cong_sau=[(6.6, 3.6, 0, .1)], **{f'co_rach_{i}': [(.8, .7, 0, 0)] for i in range(6)}, **{f'kiem_to_{i}': [(.7, .6, 0, 0)] for i in range(12)})
TEP = OUT + 'thanh_luy_hac_bien.tscn'; SP = (0, 47.2)
n = viet_canh(G, 'ThanhLuyHacBien', RES + 'nen.png', W0, ZN1 - ZN0, spawn=SP, gioi_min=(-45.4, -49.6), gioi_max=(45.6, 50.6), quai=True, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=VL, hop_va_cham=HV, den=(), out=TEP)
c = open(TEP, encoding='utf8').read(); ER, SR, N_ = [], [], []
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
def nut(ten, loai_, cha='.', **kw): N_.append(f'[node name="{ten}" type="{loai_}" parent="{cha}"]' + ''.join(f'{NL}{k} = {v}' for k, v in kw.items()))
v3 = lambda x, y, z: f'Vector3({x:.2f}, {y:.2f}, {z:.2f})'
for s_, i_ in (('tuyet_roi', 's_tuyet'), ('nguoi_cho', 's_nguoi'), ('cong_canh', 's_cong'), ('lua_chay', 's_lua'), ('hieu_ung_ren', 's_ren'), ('mat_cao', 's_cao'), ('do_hoa_nhe', 's_nhe'), ('khi_khe', 's_khe'), ('tro_bay', 's_tro'), ('loi_dan', 's_dan')): ext('Script', f'res://canh/{s_}.gd', i_)
ext('Texture2D', RES + 'nen_trai.png', 't_trai'); ext('Texture2D', 'res://canh/hac_vuc/cong_do/tro.png', 't_tro'); ext('Texture2D', 'res://canh/hac_vuc/cong_do/suong.png', 't_suong'); ext('Shader', 'res://canh/khong_khi/suong.gdshader', 'sh_suong')
for k, t in TL.items(): c = re.sub(r'(\[node name="Hinh" type="MeshInstance3D" parent="VatThe/' + k + r'_\d+"\])', rf'\1{NL}scale = Vector3({t}, {t}, {t})', c)
for k in ('mat_lon',): i_ = c.index(f'id="{k}"'); j_ = c.index('ban_kinh = 1.9', i_); c = c[:j_] + 'ban_kinh = 3.0' + c[j_ + 14:]
# ---- hai mặt đất: sân tường và chiến trường ở 0, trại ở -6 ----
sua('[node name="MatDat" type="MeshInstance3D" parent="."]' + NL, f'[node name="MatDat" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, 0, {(ZN0 + ZN1) / 2:g}){NL}')
SR.append(f'[sub_resource type="ShaderMaterial" id="m_trai"]{NL}shader = ExtResource("sh_nen"){NL}shader_parameter/anh = ExtResource("t_trai")'); SR.append(f'[sub_resource type="PlaneMesh" id="q_trai"]{NL}material = SubResource("m_trai"){NL}size = Vector2({W0:g}, {ZD1 - ZN1:g})')
nut('MatTrai', 'MeshInstance3D', position=v3(0, -HT, (ZN1 + ZD1) / 2), cast_shadow=0, mesh='SubResource("q_trai")')
sua(f'position = Vector3({SP[0]}, 0, {SP[1]})', f'position = Vector3({SP[0]}, {-HT:g}, {SP[1]})'); sua(f'position = Vector3({SP[0]}, 20.4, ', f'position = Vector3({SP[0]}, {20.4 - HT:g}, ')
r2 = lambda x0, x1, z0, z1: f'Rect2({x0:g}, {z0:g}, {x1 - x0:g}, {z1 - z0:g})'
nut('CaoTrai', 'Node3D', script='ExtResource("s_cao")', mat=r2(-70, 70, ZB0, 90), cao=f'{-HT:g}', bac=f'Array[Rect2]([{r2(-BX, BX, ZB1, ZB0)}])', phia_thap='PackedStringArray("bac")')
for ten, a, b in (('CaoTraiTay', -70, -BX), ('CaoTraiDong', BX, 70)): nut(ten, 'Node3D', script='ExtResource("s_cao")', mat=r2(a, b, ZB1, ZB0), cao=f'{-HT:g}')
# ---- ranh va chạm ----
RANH = []
def R2(x0, x1, z0, z1): RANH.append((abs(x1 - x0), z1 - z0, (x0 + x1) / 2, (z0 + z1) / 2))
for s in (-1, 1):
    R2(s * 5.4, s * 66, -8.4, ZW1 + .2); R2(s * 5.0, s * 66, ZW1, ZW0 + .1); R2(s * 5.2, s * (XT + RT_), ZW0, 6.7)
    for a, b in ([(14, 37.6), (44, 66)] if s > 0 else [(14, 66)]): R2(s * a, s * b, ZW0, ZW0 + 1.95)
    R2(s * 4.7, s * 66, ZK1 - .15, ZK0 + .1); R2(s * (BX - .1), s * (BX + 1.1), ZB1, ZB0 + .7); [R2(s * (x - 1), s * (x + 1), ZK0, ZK0 + .75) for x in (15.5, 25, 35.5)]
R2(-70, -46.6, 6, 20); R2(46.6, 70, 17.4, 20); R2(46.6, 70, 6, 11.4)
for s in (-1, 1): R2(s * 46.4, s * 60, -50, -8.4); R2(s * 6.2, s * 60, -58, -51.2); R2(s * 45.6, s * 60, 22, 60); R2(s * 5.4, s * 60, 52.6, 58)
for k, dsd in DA_MEP.items():
    for x, z, r in dsd:
        if abs(x) < 51 and -56 < z < 55: R2(x - r * .92, x + r * .92, z - r * .7, z + r * .72); R2(x - r * .6, x + r * .6, z - r * .95, z + r * .96)
nut('Ranh', 'StaticBody3D')
for i, (w, d, x, z) in enumerate(RANH): SR.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, 40, {d:.2f})'); nut(f'Ranh{i}', 'CollisionShape3D', 'Ranh', position=v3(x, 4, z), shape=f'SubResource("ranh_{i}")')
# ---- lửa, đèn, khói, khí tím, sương, tuyết ----
def lua(ten, x, y, z, co, nd_, tam): nut(ten, 'Node3D', position=v3(x, y, z), script='ExtResource("s_lua")', co=co, nang_den=nd_, tam_den=tam, lua_cam='true')
def den(ten, x, y, z, e, r): nut(ten, 'OmniLight3D', position=v3(x, y, z), light_color='Color(1, 0.72, 0.4, 1)', light_energy=e, omni_range=r, distance_fade_enabled='true', distance_fade_begin=44.0, distance_fade_length=8.0)
for i, x in enumerate(DUOC_N): lua(f'LuaN{i}', x, 1.32 + YD, 5.8, 1.0, 3.2, 8.0)
for i, x in enumerate(DUOC_K): lua(f'LuaK{i}', x, .85 + YD, 20.75, 1.0, 2.8, 7.0)
for s in (-1, 1): lua(f'LuaVang{(s + 1) // 2}', s * 8, YCV - .1, 13.1, 2.3, 4.2, 11.0); den(f'DenCong{(s + 1) // 2}', s * 4.9, 4.8, 7.6, 2.2, 7.5); den(f'DenSau{(s + 1) // 2}', 40.8 + s * 2.3, 2.2, 8.6, 1.1, 4.4); den(f'DenThap{(s + 1) // 2}', s * XT, 10.4, 5.8, 1.5, 6.0); [den(f'DenBac{(s + 1) // 2}{j}', s * 5.0, -HT + 6 * f + 2.6, ZB0 - 11.6 * f + 1.3, 2.2, 6.0) for j, f in enumerate((0, .72))]
lua('LuaThap', 27.5, 8.9, 11.8, .8, 2.6, 8.0); lua('LuaLo', -31, -HT + 1.0, 26.6, .6, 2.8, 6.4); den('DenLo', -31, -HT + 2.2, 30.6, 2.0, 7.0); lua('LuaBep', 17, -HT + .5, 36.9, .8, 2.8, 7.5)
nut('KhoiLo', 'Node3D', position=v3(-35.95, -HT + 8.6, 27.8), script='ExtResource("s_ren")', kieu='"khoi"'); nut('TiaRen', 'Node3D', position=v3(-27.0, -HT + 1.4, 32.6), script='ExtResource("s_ren")', kieu='"tia"', theo='NodePath("../ThoRenLuy")')
for i, (x, z, q) in enumerate(((18, 29.8, 4), (32.8, 34.4, -5), (27.4, 46.8, -4))): den(f'DenLeu{i}', x, -HT + 1.9, z + 1.2, 1.0, 4.4)
for i, (x, z) in enumerate(((-10, 42.6), (10, 42.0), (24, 36.8))): den(f'DenCot{i}', x, -HT + 3.4, z + .4, 1.5, 5.4)
for i, (x, z, g_) in enumerate(((-39.5, -28.2, 6), (-27.0, -24.2, -26), (-13.0, -24.0, 0), (11.0, -22.2, -6), (24.0, -24.2, 16), (40.0, -27.2, -8))): nut(f'KhiKhe{i}', 'Node3D', position=v3(x, .05, z), script='ExtResource("s_khe")', goc=g_)
nut('TroBay', 'Node3D', script='ExtResource("s_tro")', anh='ExtResource("t_tro")', so=46)
nut('TuyetRoi', 'Node3D', script='ExtResource("s_tuyet")', muc_tieu='NodePath("../NhanVat")', so_hat=300); N_[-1] = N_[-1].replace('parent="."]', 'parent="." node_paths=PackedStringArray("muc_tieu")]')
for ten, x, y, z, w, h, k in (('SuongBac', 0, 1.8, -53.6, 120, 4.0, 1), ('SuongBac2', 10, 3.6, -60, 134, 7.0, 0), ('SuongBac3', -8, 6.0, -70, 140, 11.0, 1), ('SuongHao', -28, .9, -8.9, 44, 2.0, 2), ('SuongHaoD', 28, .9, -8.9, 44, 2.0, 2)):
    toc, manh = ((.010, .30), (-.008, .38), (.012, .26))[k]; lap = max(1, round(w / 21.3 * (2.4 / h) ** .5, 2))
    SR.append(f'[sub_resource type="ShaderMaterial" id="m_{ten}"]{NL}render_priority = 1{NL}shader = ExtResource("sh_suong"){NL}shader_parameter/anh = ExtResource("t_suong"){NL}shader_parameter/lap = Vector2({lap}, 1){NL}shader_parameter/toc = {toc}{NL}shader_parameter/manh = {manh}{NL}shader_parameter/mau = Color(0.52, 0.42, 0.64, 1)'); SR.append(f'[sub_resource type="QuadMesh" id="q_{ten}"]{NL}material = SubResource("m_{ten}"){NL}size = Vector2({w}, {h})'); nut(ten, 'MeshInstance3D', position=v3(x, y, z), cast_shadow=0, mesh=f'SubResource("q_{ten}")')
# ---- người ----
NGUOI = []; CK = 2.4
def ng(ten, a_, x, z, them, y=0.): NGUOI.append((ten, a_, x, z, them, y))
for s in (-1, 1):
    for j, z in enumerate((14.8, 17.0)):
        for i in range(5): ng(f'LinhHang{(s + 1) // 2}{j}{i}', 'linh_tuan', s * (12.0 + 1.75 * i), z, f'huong_dung = "{"phai" if s < 0 else "trai"}"')
X = 'huong_dung = "xuong"'
ng('LinhGacCongLuy', 'doi_truong_thuong', -3.2, 9.8, X + f'{NL}chu_ky = 7.2{NL}nhip = 7.0{NL}tho = true'); ng('LinhTrongTuong', 'linh_trong', -28.4, 13.4, f'chu_ky = 4.8{NL}nhip = 9.0{NL}huong_dung = "trai"'); ng('LinhCanhThap', 'linh_cu', 32.0, 14.2, 'rieng = 0.4'); ng('LinhGacCongSau', 'linh_gac_gia', 37.4, 10.6, 'rieng = 0.3\nnhip = 6.0')
ng('ThoRenLuy', 'tho_ren', -28.0, 33.0, 'rieng = 0.8', Y); ng('ThoRenLuy2', 'tho_ren_riu', -23.0, 34.4, 'rieng = 0.5', Y); ng('LinhBiThuongLuy', 'bi_thuong', 20.2, 38.0, 'rieng = 0.5', Y); ng('LinhGacLoiNam', 'linh_tuan', 6.0, 44.4, X, Y)
for a_ in dict.fromkeys(n_[1] for n_ in NGUOI): ext('Texture2D', f'res://canh/nguoi/{a_}.png', f'n_{a_}'); ext('Texture2D', f'res://canh/nguoi/{a_}_khoi.png', f'k_{a_}')
for ten, a_, x, z, them, y in NGUOI: N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}position = {v3(x, y, z)}{NL}script = ExtResource("s_nguoi"){NL}anh = ExtResource("n_{a_}"){NL}khoi = ExtResource("k_{a_}"){NL}{them}')
nut('ChanNguoi', 'StaticBody3D'); SR.append(f'[sub_resource type="BoxShape3D" id="hop_nguoi"]{NL}size = Vector3(0.7, 2, 0.5)')
for ten, a_, x, z, them, y in NGUOI: nut(f'C{ten}', 'CollisionShape3D', 'ChanNguoi', position=v3(x, y + 1, z), shape='SubResource("hop_nguoi")')
nut('LoiDan', 'Node', script='ExtResource("s_dan")', chu='"Thành Lũy Hắc Biên. Ngoài cổng là đất Hắc Vực: đi giữa đường đá thì yên, rẽ vào bãi là có quái."')
# ---- cổng ----
KH = 'khoa = "Đường sang Hẻm Băng Lăng bị băng lấp, chưa đi được."'
CONG = [('Nam', 0, Y, 50.0, (9.0, 1.4), f'toi = "res://canh/kim/doanh_trai/doanh_trai.tscn"{NL}cong_den = "Bac"{NL}vao = Vector3(0, 0, -3.4){NL}huong_vao = "len"'), ('Bac', 0, 0, -48.9, (9.0, 1.4), 'khoa = "Cầu Vong Hồn ở phía trước, chưa đi được."\nvao = Vector3(0, 0, 3.4)\nhuong_vao = "xuong"'), ('Dong', 45.4, 0, 14.6, (1.4, 5.0), KH + '\nvao = Vector3(-3.4, 0, 0)\nhuong_vao = "trai"')]
nut('Cong', 'Node3D')
for t_, x_, y_, z_, (w, d), them in CONG:
    SR.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 3, {d})'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = {v3(x_, y_, z_)}{NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{them}'); nut('Vung', 'CollisionShape3D', f'Cong/{t_}', position='Vector3(0, 1.5, 0)', shape=f'SubResource("hop_cong_{t_}")')
nut('DoHoaNhe', 'Node', script='ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.29, 0.25, 0.35, 1)'), ('ambient_light_color = Color(0.66, 0.72, 0.9, 1)', 'ambient_light_color = Color(0.74, 0.70, 0.82, 1)'), ('ambient_light_energy = 0.42', 'ambient_light_energy = 0.44'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.38, 0.32, 0.47, 1)'),
               ('light_color = Color(1, 0.92, 0.78, 1)' + NL + 'light_energy = 0.8', 'light_color = Color(0.93, 0.89, 1.0, 1)' + NL + 'light_energy = 0.62'), ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 66.0'), ('adjustment_saturation = 1.1', 'adjustment_saturation = 1.02'), ('script = ExtResource("mq")' + NL, 'script = ExtResource("mq")' + NL + 'mep_x = Vector2(-37, 37)' + NL), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.03'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\ncay_roi = PackedStringArray("khong_co")\nco_buom = false\nco_tia = false\nmau_hat = Color(0.8, 0.7, 1, 0.5)\n\n[node name="ChienDau"')): sua(a_, b_)
for k in ('da_bac', 'co_kho', 'co_kho_n', 'co_lau', 'co_lau_n', 'thac_bang', 'ray'): sua(f'mesh = ExtResource("m_{k}")' + NL, f'mesh = ExtResource("m_{k}")' + NL + 'cast_shadow = 0' + NL, -1)
open(TEP, 'w', encoding='utf8', newline='\n').write(c); print('xong', n, 'vat,', len(RANH), 'ranh,', len(NGUOI), 'nguoi, atlas', at.cur, 'tam giac', sum(len(m.v) // 3 for m in MH.values()))
