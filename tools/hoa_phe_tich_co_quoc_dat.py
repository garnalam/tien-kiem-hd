# Phần cuối của tools/hoa_phe_tich_co_quoc.py: đặt vật, va chạm, người, quái, gió cát, lửa, cổng.
P = []; RANH = []; HS_ = 'res://canh/hoa/hoang_sa/'; LC = 'res://canh/hoa/luc_chau/'
def add(k, x, z, y=None, q=0.): P.append((k, x, cao_d(x, z) if y is None else y, z, q))
def R2(x0, x1, z0, z1, q=0.): RANH.append((x1 - x0, z1 - z0, (x0 + x1) / 2, (z0 + z1) / 2, q))
def ranh_doan(a, b, day=.8, them=.5): a, b = np.array(a, float), np.array(b, float); c_ = (a + b) / 2; d_ = b - a; RANH.append((float(np.hypot(*d_)) + them, day, float(c_[0]), float(c_[1]), -math.degrees(math.atan2(d_[1], d_[0]))))
# ---- tường bắc: từ cổng vòm nhỏ sang góc đông; các khối lùi tới so le, lún sâu cạn khác nhau ----
for k, x, z, y in (('vom_nho', -28.8, -22.6, -.1), ('tuong_1', -21.0, -23.7, -1.1), ('thap_t', -16, -22.9, -.2), ('tuong_3', -9.1, -23.6, -.7), ('tuong_2', -.5, -23.2, -.2), ('cong_bac', 10, -23.0, 0), ('tuong_1', 19.6, -23.6, -.5), ('bich_hoa', 28.2, -23.0, 0), ('tuong_2', 38.4, -23.7, -.9), ('thap_d', 44.2, -22.8, -.2), ('tuong_3', 52.6, -23.5, -.3)): add(k, x, z, y)
add('tuong_dong', 57.0, -15.4, 0); add('tuong_ngan', 57.0, -5.0, 0, 6)
# ---- cổng vòm lớn đứng chéo trên lối tây, cột hai bên đại lộ ----
VOM = (-44, 0, 55); VT_W, VT_X = 3.6, 4.4; TR_V = [(-44 + e * 4.4 * math.cos(math.radians(55)), -e * 4.4 * math.sin(math.radians(55))) for e in (-1, 1)]; add('vom_lon', VOM[0], VOM[1], -.65, VOM[2]); add('tuong_cong_bac', -37.5, -9.4, 0, -35); add('tuong_cong_nam', -47.1, 9.9, 0, 7)
for k, x, z in (('cot_gay_a', -29, -8.6), ('cot', -18, -8.6), ('cot_b', -7, -8.6), ('cot', 24, -8.6), ('cot_gay_c', 34, -8.6), ('cot_gay_b', -29, 8.6), ('cot_gay_c', -18, 8.6), ('cot_b', -7, 8.6), ('cot_xich', 24, 9.4), ('cot_gay_a', 35, 9.4)): add(k, x, z)
add('khe_vach', 0, 0, 0); add('xich', 24, 9.4, 0); add('cot_nga_a', -11, 11.8, 0, 8); add('cot_nga_a', 4, 11.9, 0, -7); add('cot_nga_b', 14, -12.6, 0, 10); add('dai_nuoc', 12, 0, 0)
# ---- hầm mộ ----
add('ham_mo', (HX0 + HX1) / 2, (HZ0 + HZ1) / 2, 0); TRU = [(41.3, -5.3), (50.7, -5.3), (41.3, 3.0), (50.7, 3.0)]; [add('tru_lua', x, z, 0) for x, z in TRU]
# ---- nhà đổ tây nam, bậc đá, tường thấp ----
add('nha_do', -40.6, 20.6, 0); add('cot_mai', -39.4, 17.2, 0); add('mai_vai_do', -39.4, 17.2, 0); add('tuong_tay_nha', -46.2, 17.4, 0); add('tuong_ngan', -34.6, 14.2, 0, -4)
add('tuong_thap_a', -28.6, 22.4, -.3); add('bac_nam', -21, 22.6, 0); add('tuong_thap_b', -15.4, 23.2, -.3); add('tuong_thap_c', -38.0, 9.9, -.7, 6); add('tuong_thap_d', 30.0, 23.8, -.9, 4)
add('gian_nho', 49.4, 18.4); add('tan_nho', 49.4, 18.4); add('tuong_thap_b', 43.4, 24.0, -.4); add('tuong_2', 51.6, 24.4, -2.4); add('tuong_thap_a', 33.4, 24.6, -.8)
for k, x, z in (('da_do_a', -24.4, -20.2), ('da_do_b', -8.0, -21.0), ('da_do_a', 4.4, -20.9), ('da_do_b', 15.8, -20.8), ('da_do_a', 34.6, -21.0), ('da_do_b', 47.8, -19.8), ('da_do_a', 54.6, -9.4), ('da_do_b', -32.2, 10.6), ('da_do_a', -11.6, 21.6), ('da_do_b', 38.0, 21.6), ('da_do_a', 27.0, 22.6), ('da_do_b', -45.0, 9.8), ('da_do_a', -34.4, -7.4), ('da_do_a', -32.0, -19.4), ('da_do_b', 53.8, 6.4)): add(k, x, z)
for k, x, z in (('da_le_a', -14.8, -6.4), ('da_le_b', -16.0, -10.8), ('da_le_c', -4.4, -10.8), ('da_le_a', -26.8, 6.6), ('da_le_b', -31.4, -10.8), ('da_le_c', 20.8, -7.0), ('da_le_b', 27.2, -9.6), ('da_le_a', 31.4, -10.4), ('da_le_c', 36.6, -11.0), ('da_le_b', 16.6, -14.2), ('da_le_a', -8.2, 13.4), ('da_le_c', 7.4, 13.4), ('da_le_b', 1.0, 10.6), ('da_le_c', 33.0, 11.4), ('da_le_a', 37.6, 10.8), ('da_le_b', 21.4, 11.2), ('da_le_c', 6.6, 2.8), ('da_le_b', 17.2, -3.6), ('da_le_c', -21.2, 10.0), ('da_le_b', -46.6, 7.0), ('da_le_a', -42.6, -8.4), ('da_le_c', -39.0, 2.2), ('da_le_b', 53.0, -6.4), ('da_le_c', 39.0, -7.6), ('da_le_a', -13.0, -19.4), ('da_le_c', 22.6, -20.2)): add(k, x, z)
for k, x, z, q in (('vo_to', -8.9, 10.9, 0), ('binh_tron', -7.0, 11.6, 0), ('binh', 17.9, 2.2, 0), ('binh_nam', 16.6, 3.5, 0), ('vo_to', 48, 21.0, 0), ('vo_chong', 45.8, 20.2, 0), ('vo_to', -39.4, 17.0, 0), ('vo_chong', -41.4, 17.8, 0), ('xo', -37.2, 17.8, 0), ('binh_nam', 21.0, 12.8, 0), ('binh', -30.8, 6.4, 0), ('binh_tron', 40.3, -1.0, 0)): add(k, x, z)
# ---- cây: hồ dương vàng, liễu đỏ, lau trắng, cỏ khô ----
for k, x, z in (('ho_duong', 7.6, 25.6), ('ho_duong_g', 13.2, 26.2), ('ho_duong', 54.0, -12.4), ('ho_duong_g', 54.8, -3.0), ('ho_duong_g', -48.8, 23.4), ('ho_duong', 57.6, 10.4)): add(k, x, z)
for k, x, z in (('lieu_do', -34.0, -18.2), ('lieu_do', 20.2, -19.4), ('lieu_do', -45.6, 24.0), ('lieu_do', 36.2, 22.0), ('lieu_do_n', -50.4, 12.0), ('lieu_do_n', 35.4, -20.2), ('lieu_do_n', -13.6, -20.0), ('lieu_do_n', 52.6, 21.8), ('lieu_do_n', -55.4, -11.2)): add(k, x, z)
g = np.random.default_rng(4)
for cx, cz, n, r in ((-51.6, 19.0, 8, 2.6), (-32.6, 24.8, 6, 1.8), (-25.6, 25.6, 6, 1.9), (-6.6, 24.6, 7, 2.0), (53.8, 12.6, 6, 1.4), (-55.6, 11.2, 4, 1.4), (19.6, 24.8, 5, 1.6), (-41.0, -12.8, 4, 1.4), (56.4, 3.6, 3, 1.0)):
    for i in range(n): a = g.uniform(0, 6.28); q = r * math.sqrt(g.random()); add(('lau', 'lau_b', 'lau_n')[i % 3], cx + q * math.cos(a) * 1.5, cz + q * math.sin(a) * .7)
dem = 0
while dem < 44:                                                                               # cỏ khô mọc nơi cát lấp, chân cột, chân tường
    x, z = g.uniform(-53, 54), g.uniform(-20.5, 22.4); sat = min(math.hypot(x - p[1], z - p[3]) for p in P if p[0].startswith(('cot', 'da_', 'tuong')))
    if any(abs(x - k['c'][0]) < 6.6 and abs(z - k['c'][1]) < 3.4 for k in KHE): continue
    if min(math.hypot(x - q_[0], z - q_[1]) for q_ in (RAP, DO_GIENG, *TR_V)) < 3.0 or min(gan(x, z, p) for p in LOI) < 2.6 or tra(SD, x, z)[0] < .6 or HX0 - 1.6 < x < HX1 + 1.6 and HZ0 - 1.6 < z < HZ1 + 1.6 or math.hypot(x - 12, z) < 4.6 or min(math.hypot(x - p[1], (z - p[3]) * 1.2) for p in P) < 1.5: continue
    if not (sat < 2.6 or cao_d(x, z) > .04 or x < -34) and g.random() < .93: continue
    add(('co_kho', 'co_kho_n')[dem % 2], x, z); dem += 1
COC = [(-55, -4.4), (-54.8, 4.6)]                                    # cọc vải đỏ nối từ Cồn Cát Hát sang
for i, (x, z) in enumerate(COC): add(('coc_vai_a', 'coc_vai_b', 'coc_vai_c')[i % 3], x, z)
dung_ = {p[0] for p in P}
for k in list(MH): MH[k].save(OUT + f'{k}.obj') if k in dung_ else MH.pop(k)
at.im.save(OUT + 'bang_mau.png'); mesh = {k: RES + f'{k}.obj' for k in MH}
HV = dict(vom_nho=[(3.4, 1.5, -3.4, 0), (3.2, 1.5, 3.4, 0)], cong_bac=[(12.4, 2.2, 0, 0)], bich_hoa=[(13.6, 1.8, 0, 0)], thap_t=[(6.4, 3.2, 0, 0)], thap_d=[(6.6, 3.2, 0, 0)], tuong_1=[(7.4, 1.7, 0, 0)], tuong_2=[(7.6, 1.7, 0, 0)], tuong_3=[(7.8, 1.7, 0, 0)], nha_do=[(12.0, 1.5, 0, 0)], tuong_thap_a=[(5.4, 1.4, 0, 0)], tuong_thap_b=[(5.4, 1.4, 0, 0)], tuong_thap_c=[(2.8, 1.4, 0, 0)], tuong_thap_d=[(3.4, 1.4, 0, 0)],
          tuong_dong=[(1.7, 13.8, 0, 0)], tuong_cong_bac=[(1.7, 10.4, 0, 0)], tuong_cong_nam=[(1.7, 9.0, 0, 0)], tuong_ngan=[(1.5, 4.2, 0, 0)], tuong_tay_nha=[(1.5, 5.8, 0, 0)], vom_lon=[(VT_W, 2.1, -VT_X, 0), (VT_W, 2.1, VT_X, 0)], cot_nga_a=[(4.8, 1.8, 0, 0)], cot_nga_b=[(3.6, 1.8, 0, 0)], dai_nuoc=[(7.7, 4.0, 0, 0), (6.2, 6.2, 0, 0), (4.0, 7.7, 0, 0)], ham_mo=[(9.2, 7.6, 0, -.1)], tru_lua=[(1.6, 1.6, 0, 0)], cot_mai=[(.5, .5, 4.4, -2.0), (.5, .5, 4.2, 2.5)],
          **{k: [(3.5, 3.5, 0, 0)] for k in ('cot', 'cot_b', 'cot_xich', 'cot_gay_a', 'cot_gay_b', 'cot_gay_c')}, da_do_a=[(3.0, 1.4, 0, .1)], da_do_b=[(2.2, 1.1, 0, .1)], da_le_a=[(1.0, .9, 0, 0)], bac_nam=[(3.6, 2.8, 0, .3)], vo_to=[(1.9, 1.1, 0, 0)], vo_chong=[(1.7, 1.0, 0, 0)], xo=[(1.2, .9, 0, 0)], binh=[(1.2, .9, 0, .2)], binh_nam=[(1.3, .9, 0, .2)], binh_tron=[(1.5, 1.0, 0, .2)],
          gian_nho=[(.6, .6, x, z) for x in (-5.2, 0, 5.2) for z in (-2.3, 2.3)], ho_duong=[(1.5, 1.2, 0, 0)], ho_duong_g=[(1.3, 1.0, 0, 0)], lieu_do=[(1.9, 1.0, 0, 0)], lieu_do_n=[(1.4, .8, 0, 0)], **{f'coc_vai_{c_}': [(.55, .55, 0, 0)] for c_ in 'abc'})
SP = (-50, 0.); cay_ = [k for k in MH if k.startswith(('co_kho', 'lau', 'ho_duong', 'lieu'))]; mai_ = ['tan_nho', 'mai_vai_do']; cot_ = [k for k in MH if k.startswith(('cot', 'vom', 'thap'))]
MAT = {'mat_cc': (RES + 'bang_mau.png', [k for k in MH if k not in cay_ + mai_ + cot_]), 'mat_cay': (RES + 'bang_mau.png', cay_), 'mat_cot': (RES + 'bang_mau.png', cot_), 'mat_mai': (RES + 'bang_mau.png', mai_)}
TEP = OUT + 'phe_tich_co_quoc.tscn'; n = viet_canh(G, 'PheTichCoQuoc', RES + 'nen.png', W0, D0, spawn=SP, gioi_min=(-57.6, -22.), gioi_max=(56., 24.), quai=True, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=MAT, hop_va_cham=HV, den=(), out=TEP)
VD = []
for p in VIEN: VD += [(-46.4, 20.4), (-46.8, 14.6)] if p == (-35.6, 13) else [p]                 # người đi được vào dưới mái hiên nhà đổ, nền cát thì vẫn theo VIEN
for a, b in zip(VD, VD[1:] + VD[:1]): ranh_doan(a, b)
for k_ in KHE:                                                                               # khe lớn chặn, nhánh hẹp bước qua được
    cx, cz = k_['c']; w, ps = k_['nhanh'][0]; ps = np.array(ps)[::2]; L = np.linspace(0, 1, len(ps))
    for (a, b), (c_, d), u in zip(ps, ps[1:], (L[:-1] + L[1:]) / 2):
        r = w * math.sin(np.clip(u, .02, .98) * math.pi) ** .8
        if r > .42: RANH.append((math.hypot(c_ - a, d - b) + .25, r + .2, cx + (a + c_) / 2, cz + (b + d) / 2, -math.degrees(math.atan2(d - b, c_ - a))))
print('cho quy chui len', [giua_khe(k, u) for k in KHE for u in (.12, .32, .5, .68, .88)], 'cao', max(cao_d(*giua_khe(k, u)) for k in KHE for u in np.linspace(0, 1, 9)))
# ======================== cảnh ========================
c = open(TEP, encoding='utf8').read(); ER, SR_, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
for s_, i_ in (('nguoi_cho', 's_nguoi'), ('cong_canh', 's_cong'), ('do_hoa_nhe', 's_nhe'), ('loi_dan', 's_dan'), ('mat_cao_anh', 's_cao'), ('gio_bien', 's_gio'), ('gio_cat', 's_cat'), ('cat_dinh_con', 's_dinh'), ('truot_cat', 's_truot'), ('loc_cat', 's_loc'), ('than_lan', 's_tl'), ('lua_chay', 's_lua'), ('co_vai', 's_covai'), ('khi_khe', 's_khi')): ext('Script', f'res://canh/{s_}.gd', i_)
for s_, i_ in (('nen_sa', 'sh_sa'), ('vet_gio', 'sh_vet'), ('day_khe', 'sh_day')): ext('Shader', f'res://canh/khong_khi/{s_}.gdshader', i_)
la_ho_duong(OUT + 'la_ho_duong.png')
for t_, i_ in ((RES + 'nen_cat.png', 't_nen'), (RES + 'cao_thap.png', 't_cao'), (HS_ + 'than_lan.png', 't_tl'), (HS_ + 'vai_do.png', 't_vai'), (RES + 'la_ho_duong.png', 't_la')): ext('Texture2D', t_, i_)
ext('ArrayMesh', RES + 'mat_cat.obj', 'mb_cat')
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
sua('res://canh/khong_khi/nen.gdshader', 'res://canh/khong_khi/nen_ke.gdshader'); sua('[node name="MatDat" type="MeshInstance3D" parent="."]', '[node name="MatDat" type="MeshInstance3D" parent="."]\nvisible = false')
for k, bk in (('mat_cot', 3.0), ('mat_cay', 3.4), ('mat_mai', 4.2), ('mat_cc', 2.4)): i_ = c.index(f'id="{k}"'); j_ = c.index('ban_kinh = 1.9', i_); c = c[:j_] + f'ban_kinh = {bk}' + c[j_ + 14:]
V4 = lambda ds: 'Array[Vector4]([' + ', '.join('Vector4(' + ', '.join(f'{v:g}' for v in d) + ')' for d in ds) + '])'
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_sa"]{NL}shader = ExtResource("sh_sa"){NL}shader_parameter/anh = ExtResource("t_nen"){NL}shader_parameter/chieu = -1.0{NL}shader_parameter/chieu_may = -1.0'); N_.append(f'[node name="MatCat" type="MeshInstance3D" parent="."]{NL}cast_shadow = 0{NL}material_override = SubResource("m_sa"){NL}mesh = ExtResource("mb_cat")')
N_.append(f'[node name="CaoThap" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}anh = ExtResource("t_cao"){NL}goc = Vector2({BX0:g}, {BZ0:g}){NL}rong = Vector2({BW:g}, {BD:g}){NL}he = {CMAX}')
N_.append('[node name="Ranh" type="StaticBody3D" parent="."]')
for i, (w, d, x_, z_, q) in enumerate(RANH): SR_.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, 40, {d:.2f})'); N_.append(f'[node name="Ranh{i}" type="CollisionShape3D" parent="Ranh"]{NL}position = Vector3({x_:.2f}, 6, {z_:.2f}){NL}' + (f'rotation_degrees = Vector3(0, {q:.1f}, 0){NL}' if q else '') + f'shape = SubResource("ranh_{i}")')
# ---- gió thổi từ đông sang tây như bên Cồn Cát Hát, cát tuôn trên đỉnh cồn ----
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_vet"]{NL}shader = ExtResource("sh_vet"){NL}shader_parameter/mau = Vector3(1.0, 0.90, 0.70)'); N_.append(f'[node name="Gio" type="Node3D" parent="."]{NL}script = ExtResource("s_gio"){NL}chat = SubResource("m_vet"){NL}huong = Vector3(-0.97, 0, 0.243){NL}theo_cao = true'); N_.append(f'[node name="GioCat" type="Node3D" parent="."]{NL}script = ExtResource("s_cat"){NL}chieu = -1.0{NL}theo_cao = true')
for i, (x, z, d) in enumerate(((-46, -17.6, 7), (-26, -52, 9), (-17, -42, 7), (12.4, -40, 7), (47, -40, 7), (-46, 26.6, 7), (22, 33, 8), (-20, 33, 8))): N_.append(f'[node name="CatDinh{i}" type="Node3D" parent="."]{NL}position = Vector3({x}, {max(cao_d(x + e, z) for e in (-1.5, -.75, 0, .75, 1.5)):.2f}, {z}){NL}script = ExtResource("s_dinh"){NL}dai = {d}{NL}doc = true{NL}chieu = -1.0{NL}dam = 0.5')
COV = lambda ds: V4([(round(x + CO_DO[k][0], 2), round(CO_DO[k][1] + cao_d(x, z), 2), round(z + CO_DO[k][2], 2), s_) for x, z, k, s_ in ds])
N_.append(f'[node name="CoVai" type="MultiMeshInstance3D" parent="."]{NL}script = ExtResource("s_covai"){NL}cho = {COV([(x, z, ("coc_vai_a", "coc_vai_b", "coc_vai_c")[i % 3], (1.0, .92, 1.06)[i % 3]) for i, (x, z) in enumerate(COC)])}{NL}anh = ExtResource("t_vai")')
N_.append(f'[node name="LocCat" type="Node3D" parent="."]{NL}script = ExtResource("s_loc"){NL}duong = {V4([(36, 12, 8, 13.6), (6, -10.6, -14, -11), (-34, -4, -52, 3), (52, 9, 40, 14)])}')
N_.append(f'[node name="TruotCat" type="Node" parent="."]{NL}script = ExtResource("s_truot"){NL}')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_day"]{NL}shader = ExtResource("sh_day")'); SR_.append(f'[sub_resource type="PlaneMesh" id="q_day"]{NL}material = SubResource("m_day"){NL}size = Vector2(14, 10.5)')
for i, k_ in enumerate(KHE):                                                                 # đáy khe sáng tím, khí tím rỉ lên
    cx, cz = k_['c']; (ax, az), (bx_, bz_) = k_['A'], k_['B']
    N_.append(f'[node name="DayKhe{i}" type="MeshInstance3D" parent="."]{NL}position = Vector3({cx}, -1.95, {cz}){NL}cast_shadow = 0{NL}mesh = SubResource("q_day")')
    N_.append(f'[node name="KhiKhe{i}" type="Node3D" parent="."]{NL}position = Vector3({cx}, 0, {cz}){NL}script = ExtResource("s_khi"){NL}dai = {math.hypot(bx_ - ax, bz_ - az) * .36:.2f}{NL}goc = {-math.degrees(math.atan2(bz_ - az, bx_ - ax)):.1f}')
for i, (x, z) in enumerate(TRU): N_.append(f'[node name="LuaTru{i}" type="Node3D" parent="."]{NL}position = Vector3({x}, 2.26, {z}){NL}script = ExtResource("s_lua"){NL}co = 0.85{NL}co_khoi = true{NL}gio_khoi = -1.0{NL}than = true{NL}lua_cam = true{NL}nang_den = 1.7{NL}tam_den = 6.5')
N_.append(f'[node name="DenHam" type="OmniLight3D" parent="."]{NL}position = Vector3(46, -0.9, -2.4){NL}light_color = Color(1, 0.5, 0.2, 1){NL}light_energy = 0.7{NL}omni_range = 4.0')
for i, (x, z) in enumerate(((-32, 5.6), (-8, -11.4), (27, 12.6), (19, 10.6), (-47, -8.6), (38, -11.4))): N_.append(f'[node name="ThanLan{i}" type="Node3D" parent="."]{NL}position = Vector3({x}, 0, {z}){NL}script = ExtResource("s_tl"){NL}anh = ExtResource("t_tl"){NL}hat = {i + 3}{NL}vung = Rect2(-48, -18, 98, 38)')
# ---- người ----
NGUOI = [('NguoiRapHoaVan', 'truong_lao_ghi', RAP, 'huong_dung = "phai"\nrieng = 0.0'), ('ThoDoGiengCan', 'keo_gau', DO_GIENG, 'huong_dung = "phai"\nrieng = 0.0')]
for ten, a_, (x, z), them in NGUOI: ext('Texture2D', f'res://canh/nguoi/{a_}.png', f'n_{a_}'); ext('Texture2D', f'res://canh/nguoi/{a_}_khoi.png', f'k_{a_}'); N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_nguoi"){NL}position = Vector3({x:g}, 0, {z:g}){NL}anh = ExtResource("n_{a_}"){NL}khoi = ExtResource("k_{a_}"){NL}{them}')
N_.append(f'[node name="LoiDan" type="Node" parent="."]{NL}script = ExtResource("s_dan"){NL}chu = "Phế Tích Cổ Quốc. Cát đã nuốt nửa tòa thành, chỉ còn bốn chậu lửa trước hầm mộ là chưa ai thấy tắt."')
sua('script = ExtResource("cd")\n', 'script = ExtResource("cd")\nhoi_sinh = 18.0\n')
# ---- cổng: tây về Cồn Cát Hát; hầm mộ xuống Lăng Mộ Sa Vương còn khóa ----
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, x_, z_, w, d, kh in (('Tay', -56.6, 0., 1.4, 10., f'toi = "res://canh/hoa/con_cat_hat/con_cat_hat.tscn"{NL}cong_den = "Dong"{NL}vao = Vector3(4.4, 0, 0){NL}huong_vao = "phai"'), ('BacHam', 46., 3.3, 6.2, 1.2, f'khoa = "Đường xuống Lăng Mộ Sa Vương chưa mở."{NL}vao = Vector3(0, 0, 2.6){NL}huong_vao = "xuong"')):
    SR_.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 40, {d})'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_:g}, 0, {z_:g}){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{kh}'); N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 0.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR_) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
# chiều muộn: nắng cam thấp hơn bên Cồn Cát Hát một chút, cùng hướng, bóng dài ngả xanh
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.95, 0.72, 0.48, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.96, 0.74, 0.52, 1)'), ('light_color = Color(1, 0.92, 0.78, 1)', 'light_color = Color(1, 0.84, 0.66, 1)'), ('rotation_degrees = Vector3(-48, -35, 0)', 'rotation_degrees = Vector3(-39, 38, 0)'),
               ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 68.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 80.0'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.03'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\nanh_hoa = ExtResource("t_la")\ncay_roi = PackedStringArray("ho_duong")\nchieu_gio = -1.0\nco_buom = false\n\n[node name="ChienDau"')): sua(a_, b_)
for k in ('co_kho_n', 'lau_n', 'da_le_c', 'khe_vach'): c = c.replace(f'mesh = ExtResource("m_{k}")' + NL, f'mesh = ExtResource("m_{k}")' + NL + 'cast_shadow = 0' + NL)
open(TEP, 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat; atlas', at.cur, 'ranh', len(RANH), 'tam giac', sum(len(MH[p[0]].v) // 3 for p in P if p[0] in MH))
