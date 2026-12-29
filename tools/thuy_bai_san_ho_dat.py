# Phần cuối của tools/thuy_bai_san_ho.py: đặt vật, va chạm, người, quái, biển, chim, cá, cổng.
P = []; RANH = []
def add(k, x, z, y=None, q=0.): P.append((k, x, cao_d(x, z) if y is None else y, z, q))
def R2(x0, x1, z0, z1, q=0.): RANH.append((x1 - x0, z1 - z0, (x0 + x1) / 2, (z0 + z1) / 2, q))
def ranh_doan(a, b, day=.6, them=.3): a, b = np.array(a, float), np.array(b, float); c_ = (a + b) / 2; d_ = b - a; RANH.append((float(np.hypot(*d_)) + them, day, float(c_[0]), float(c_[1]), -math.degrees(math.atan2(d_[1], d_[0]))))
add('vach_da', 0, 0, 0); add('choi', 0, 0, 0); add('mai_choi', 0, 0, 0); xc, zf, zb, wc = CHOI; R2(xc - wc / 2 - 1.1, xc + wc / 2 + 1.1, zb - .7, zf + 2.3); R2(xc - 2.0, xc + 2.0, zf + 2.3, zf + 3.0)
for x, z in ((23.8, -19.6), (38.4, -19.6)): add('cot_co', x, z)
add('gia_giao', 38.8, -17.3, q=-8)
KSH = dict(do='san_do', do_to='san_do_to', hong='san_hong', hong_nho='san_hong_nho', vang='san_vang', cam_nho='san_cam_nho')
for i, (x, z, k) in enumerate(SAN_HO): add('san_vang_b' if k == 'vang' and i % 2 else KSH[k], x, z)
for x, z, k in DA_BIEN: add(k, x, z)
for i, (x, z, s, k) in enumerate(DUOC): add(f're_duoc_{k}', x, z, SAU, (i * 47) % 50 - 25); add(f'tan_duoc_{k}', x, z, SAU, (i * 31) % 24 - 12)
for x, z, k, q in ((12.6, -13.4, 'cui_a', 0), (36.4, -12.4, 'cui_b', 0), (11.0, 14.6, 'cui_b', 0), (-10.4, -12.6, 'cui_a', 0), (-1.2, 30.6, 'cui_b', 0)): add(k, x, z, q=q)
for x, z, k in ((-32, -18.6, 'oc_xoan'), (46.8, -13.4, 'so_to'), (-2.0, 23.6, 'oc_xoan_nho'), (17.0, -15.6, 'oc_xoan_nho')): add(k, x, z)
CA_CHET = [(-44.4, -11.2), (-40.8, -7.8), (-37.6, -4.6), (-34.6, -2.0), (-24.8, -2.6), (-19.6, -4.2), (-21.4, 6.4), (-17.4, 9.0), (-14.0, 12.2), (-11.2, 15.2), (-8.6, 18.8), (22.6, 7.8), (-42.6, -9.0), (-36.0, -2.6 - 1.2), (-31.4, -1.6), (-28.4, -2.8), (-19.0, 7.0), (-15.6, 10.0), (-12.4, 13.2), (-10.2, 9.8), (-22.6, -3.8), (-11.0, -3.0), (-9.6, 12.8), (-6.2, 23.4)]
for i, (x, z) in enumerate(CA_CHET):
    if sd_(x, z) < .5 or float(tra(den_, x, z)[0]) > .42:
        for r in np.arange(.4, 5, .4):
            q_ = [(x + r * math.cos(a), z + r * math.sin(a)) for a in np.linspace(0, 6.28, 16)]; q_ = [p for p in q_ if sd_(*p) > .7 and float(tra(den_, *p)[0]) < .3]
            if q_: x, z = q_[0]; break
    add(('ca_chet_a', 'ca_chet_b', 'ca_chet_c')[i % 3], x, z, q=[8, -24, 40, 165, -60, 20, 200, -12][i % 8])
add('gio_ca', BA[0] - 2.0, BA[1] + .6)
# ---- chân vách, cửa tây cùng cảnh với cửa đông Bến Cảng: bụi xanh, đá rêu, hoa hồng ----
for x, z, k in ((-50.2, -24.2, 'bui'), (-47.0, -22.4, 'da_to'), (-43.8, -23.6, 'da_dung'), (-41.2, -22.6, 'bui'), (-55.4, -23.6, 'da_vua'), (-58.6, -24.6, 'cay_hong'), (-62.6, -23.2, 'bui'), (-66.0, -24.4, 'cay_hong'), (-51.6, -12.8, 'bui_nho'), (-48.8, -12.2, 'da_reu_nho'), (-55.6, -12.8, 'da_vua'), (-59.4, -12.6, 'bui'), (-63.6, -12.8, 'da_to'), (-68, -12.6, 'bui'), (-38.0, -22.8, 'hoa_trang'),
                (-25.8, -14.8, 'da_dung'), (-27.8, -16.4, 'bui_nho'), (-14.0, -17.4, 'da_dung_nho'), (-9.4, -18.6, 'bui'), (-6.4, -19.4, 'da_reu_nho'), (2.4, -19.4, 'bui_nho'), (7.6, -19.2, 'da_vua'), (10.0, -19.6, 'bui'), (19.0, -20.4, 'da_dung'), (21.2, -21.4, 'bui'), (41.8, -20.4, 'bui'), (44.8, -18.6, 'da_dung'), (47.6, -17.4, 'bui_nho'), (51.4, -15.6, 'da_to'), (54.2, -12.4, 'da_dung'), (56.4, -13.8, 'bui'), (52.2, -10.4, 'da_vua'), (59.4, -11.4, 'da_to'), (63, -12.6, 'bui')): add(k, x, z)
# ---- cây bụi trên đỉnh vách ----
g = np.random.default_rng(21); VX_, VZ_ = [p[0] for p in VAC], [p[1] for p in VAC]; zv = lambda x: float(np.interp(x, VX_, VZ_)); DC = []
def dinh(x, z, k, cach):
    if min([math.hypot(x - a, (z - b) * 1.2) for a, b in DC] + [99]) < cach: return
    DC.append((x, z)); add(k, x, z, HV_)
for i, x in enumerate(np.arange(-72, 73, 5.2)): x += g.uniform(-1.4, 1.4); dinh(x, zv(x) - g.uniform(1.5, 2.6), ('bui', 'bui_nho', 'bui_to', 'bui', 'hoa_trang', 'da_reu_nho', 'bui_to')[i % 7], 2.2)
for _ in range(400):
    if len(DC) > 118: break
    x = g.uniform(-72, 72); z = zv(x) - g.uniform(4.5, 26); dinh(x, z, ('cay_la', 'bui_to', 'cay_la_b', 'bui', 'bui_to', 'cay_hong', 'cay_la', 'da_vua')[int(g.integers(8))], 4.4)
dung = {p[0] for p in P}
for k in list(MH): MH[k].save(OUT + f'{k}.obj') if k in dung else MH.pop(k)
at.im.save(OUT + 'bang_mau.png'); mesh = {k: RES + f'{k}.obj' for k in MH}
HV = dict(cot_co=[(.9, .9, 0, 0)], gia_giao=[(2.4, .9, 0, 0)], san_do=[(1.9, .8, 0, 0)], san_do_to=[(2.6, 1.0, 0, 0)], san_vang=[(1.7, .7, 0, 0)], san_vang_b=[(1.5, .7, 0, 0)], san_hong=[(1.8, .8, 0, 0)], san_hong_nho=[(1.2, .6, 0, 0)], san_cam_nho=[(1.2, .6, 0, 0)], da_to=[(3.4, 1.4, 0, 0)], da_vua=[(2.1, 1.0, 0, 0)], da_dung=[(2.0, 1.0, 0, 0)], da_dung_nho=[(1.3, .7, 0, 0)], da_reu_nho=[(1.2, .6, 0, 0)],
          bui=[(1.8, .8, 0, 0)], cay_hong=[(1.0, .8, 0, 0)], cui_a=[(3.6, .9, 0, 0)], cui_b=[(3.1, .8, 0, 0)], oc_xoan=[(2.6, 1.0, 0, 0)], oc_xoan_nho=[(1.6, .7, 0, 0)], so_to=[(1.9, .9, 0, 0)], gio_ca=[(1.5, .8, 0, 0)], **{f're_duoc_{i}': [(4.2, 3.2, 0, 0)] for i in range(3)})
SP = (-47.0, -17.6); tan_ds = [k for k in MH if k.startswith('tan_')]; cay_ = [k for k in MH if k.startswith(('cay_', 'bui', 'hoa_'))]; nha_ = ['choi', 'mai_choi']; vach_ = ['vach_da']
MAT = {'mat_sh': (RES + 'bang_mau.png', [k for k in MH if k not in tan_ds + cay_ + nha_ + vach_]), 'mat_cay': (RES + 'bang_mau.png', cay_), 'mat_tan': (RES + 'bang_mau.png', tan_ds), 'mat_cg': (RES + 'bang_mau.png', nha_), 'mat_vach': (RES + 'bang_mau.png', vach_)}
TEP = OUT + 'bai_san_ho.tscn'; n = viet_canh(G, 'BaiSanHo', RES + 'nen.png', W0, D0, spawn=SP, gioi_min=(-52.8, -26.), gioi_max=(52.8, 41.), quai=True, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=MAT, hop_va_cham=HV, den=(), out=TEP)
# ======================== viền chặn: chân vách, mép nước sâu ========================
def duong_chan(ds, lech, phia, day=1.0):
    Q = chia(np.array(ds, float), 2.4, False)
    for a, b in zip(Q, Q[1:]):
        d = b - a; nn = np.array((d[1], -d[0])) / np.hypot(*d); nn = nn if phia(*((a + b) / 2 + nn)) else -nn
        if abs(a[0]) < 58 and -40 < a[1] < 46: ranh_doan(a + nn * lech, b + nn * lech, day, .5)
duong_chan(VAC, .9, lambda x, z: z > zv(x), .8)
for ds in (SAU_T, SAU_D): duong_chan(muot(ds), .3, lambda x, z: sds_(x, z) < 0)
# ======================== cảnh ========================
c = open(TEP, encoding='utf8').read(); ER, SR_, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
for s_, i_ in (('nguoi_cho', 's_nguoi'), ('cong_canh', 's_cong'), ('do_hoa_nhe', 's_nhe'), ('loi_dan', 's_dan'), ('hai_au', 's_au'), ('mat_bien', 's_bien'), ('ca_bien', 's_ca'), ('toe_nuoc', 's_toe'), ('gio_bien', 's_gio'), ('mat_cao_anh', 's_cao'), ('loi_nuoc', 's_loi'), ('sua_troi', 's_sua'), ('dau_chan_tuyet', 's_dau')): ext('Script', f'res://canh/{s_}.gd', i_)
ext('Shader', 'res://canh/khong_khi/nen.gdshader', 'sh_bai'); ext('Shader', 'res://canh/khong_khi/bien_den.gdshader', 'sh_bien'); SV = 'res://canh/thuy/sinh_vat/'
for t_, i_ in ((RES + 'ban_do_nuoc.png', 't_nuoc'), (RES + 'nuoc_den.png', 't_den'), (RES + 'nen_phu.png', 't_nen'), (RES + 'day_bien.png', 't_day'), (RES + 'phan_chieu.png', 't_phan'), (RES + 'cao_thap.png', 't_cao'), (RES + 'sua.png', 't_sua'), (RES + 'co_dinh.png', 't_co'), ('res://canh/khong_khi/nhieu_bien.png', 't_nhieu'), (SV + 'mong_dau.png', 't_au_dau'), (SV + 'mong_bien.png', 't_au')): ext('Texture2D', t_, i_)
ext('ArrayMesh', SV + 'mong_bien.obj', 'mb_au'); ext('ArrayMesh', RES + 'bai_cat.obj', 'mb_bai'); ext('ArrayMesh', RES + 'dinh_vach.obj', 'mb_dinh')
for k_ in ('hai_au', 'ca_bien', 'vong_nuoc', 'vet_gio', 'sua'): ext('Shader', f'res://canh/khong_khi/{k_}.gdshader', f'sh_{k_}')
if not os.path.exists(OUT + 'phan_chieu.png'): Image.new('RGBA', (64, 32)).save(OUT + 'phan_chieu.png')
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
sua('res://canh/khong_khi/nen.gdshader', 'res://canh/khong_khi/nen_ke.gdshader'); sua('[node name="MatDat" type="MeshInstance3D" parent="."]', '[node name="MatDat" type="MeshInstance3D" parent="."]\nvisible = false')
for k, bk in (('mat_cay', 3.2), ('mat_tan', 4.2), ('mat_cg', 4.2)): i_ = c.index(f'id="{k}"'); j_ = c.index('ban_kinh = 1.9', i_); c = c[:j_] + f'ban_kinh = {bk}' + c[j_ + 14:]
V4 = lambda ds: 'Array[Vector4]([' + ', '.join('Vector4(' + ', '.join(f'{v:g}' for v in d) + ')' for d in ds) + '])'; V3 = lambda ds: 'PackedVector3Array(' + ', '.join(f'{v:g}' for d in ds for v in d) + ')'; V2 = lambda ds: 'PackedVector2Array(' + ', '.join(f'{v:.2f}' for d in ds for v in d) + ')'
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_bien"]{NL}shader = ExtResource("sh_bien"){NL}shader_parameter/ban_do = ExtResource("t_nuoc"){NL}shader_parameter/nuoc_den = ExtResource("t_den"){NL}shader_parameter/nhieu = ExtResource("t_nhieu"){NL}shader_parameter/day_bien = ExtResource("t_day"){NL}shader_parameter/phan_chieu = ExtResource("t_phan"){NL}shader_parameter/goc = Vector2({BX0:g}, {BZ0:g}){NL}shader_parameter/co = Vector2({BW:g}, {BD:g})'
           f'{NL}shader_parameter/sau = Color(0.045, 0.27, 0.48, 1){NL}shader_parameter/vua = Color(0.06, 0.42, 0.60, 1){NL}shader_parameter/nong = Color(0.20, 0.74, 0.74, 1)')
SR_.append(f'[sub_resource type="PlaneMesh" id="q_bien"]{NL}material = SubResource("m_bien"){NL}size = Vector2(230, 130){NL}subdivide_width = 153{NL}subdivide_depth = 86')
N_.append(f'[node name="Bien" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, {NUOC}, 40){NL}cast_shadow = 0{NL}extra_cull_margin = 1.0{NL}mesh = SubResource("q_bien"){NL}script = ExtResource("s_bien"){NL}he_song = 0.62')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_bai"]{NL}shader = ExtResource("sh_bai"){NL}shader_parameter/anh = ExtResource("t_nen")'); N_.append(f'[node name="BaiCat" type="MeshInstance3D" parent="."]{NL}cast_shadow = 0{NL}material_override = SubResource("m_bai"){NL}mesh = ExtResource("mb_bai")')
SR_.append(f'[sub_resource type="StandardMaterial3D" id="m_co"]{NL}albedo_texture = ExtResource("t_co"){NL}albedo_color = Color(0.92, 0.92, 0.92, 1){NL}texture_filter = 0{NL}roughness = 1.0{NL}specular_mode = 2'); N_.append(f'[node name="DinhVach" type="MeshInstance3D" parent="."]{NL}cast_shadow = 0{NL}material_override = SubResource("m_co"){NL}mesh = ExtResource("mb_dinh")')
N_.append(f'[node name="CaoThap" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}anh = ExtResource("t_cao"){NL}goc = Vector2({BX0:g}, {BZ0:g}){NL}rong = Vector2({BW:g}, {BD:g})')
N_.append('[node name="Ranh" type="StaticBody3D" parent="."]')
for i, (w, d, x_, z_, q) in enumerate(RANH): SR_.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, 40, {d:.2f})'); N_.append(f'[node name="Ranh{i}" type="CollisionShape3D" parent="Ranh"]{NL}position = Vector3({x_:.2f}, 6, {z_:.2f}){NL}' + (f'rotation_degrees = Vector3(0, {q:.1f}, 0){NL}' if q else '') + f'shape = SubResource("ranh_{i}")')
# ---- chim, cá, sứa ----
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_au"]{NL}shader = ExtResource("sh_hai_au"){NL}shader_parameter/anh = ExtResource("t_au")')
AU = [(-26, 6.2, 4, 9), (-10, 7.0, 14, 9), (-44, 6.8, -4, 8), (30, 7.4, 8, 11), (6, 8.6, -6, 12)]; DAU_ = [(x, 0., z) for x, z in ((-13.2, 7.6), (-28.0, -5.4), (-39.4, -10.6), (-5.6, 16.4), (8.6, 25.4), (45.2, -10.2))]
N_.append(f'[node name="HaiAu" type="Node3D" parent="."]{NL}script = ExtResource("s_au"){NL}luoi = ExtResource("mb_au"){NL}chat = SubResource("m_au"){NL}anh_dau = ExtResource("t_au_dau"){NL}vung = {V4(AU)}{NL}cho_dau = {V3(DAU_)}')
dv = nd.distance_transform_edt(~(vat_ | (SD > -1.0) | (den_ > .2))) * BS; tra_dv = lambda x, z: float(tra(dv, x, z)[0])
CA = [('CaThia', 'ca_thia', 'dan', 0, 9, .62, .24, .72, 0, .07, 4.2, [(40.6, 7.2, 1.6, 1.4), (33.4, 11.0, 1.4, 1.2), (44.4, 20.4, 1.6, 1.2), (30.6, 24.4, 2.0, 1.8), (51.6, 21.2, 1.0, 1.0)]),
      ('CaBuom', 'ca_buom', 'doi', 0, 2, .42, .24, .78, 0, .05, 3.6, [(41.6, 12.6, 1.4, .9), (46.4, 6.2, 1.5, 1.4), (34.0, 24.6, 1.4, 1.2), (37.6, 9.4, 1.3, 1.1)]),
      ('CaTrich', 'ca_trich', 'dan', 0, 18, 2.2, .44, .60, 0, .10, 4.4, [(47.0, 32.0, 5.6, 2.8)]),
      ('CaDoi', 'ca_doi', 'dan', 0, 6, 1.2, .44, 1.2, 8.0, .10, 3.6, [(40.4, 38.6, 3.0, 2.8)]),
      ('CaDuoi', 'ca_duoi', 'duoi', 1, 1, 1.05, .9, 3.0, 0, 0, 1., [(53.4, 41.6, 4.4, 2.6)])]
for ten, k, kieu, kd, so, toc, sau, co_, nhay, uon_, song_, vg_ in CA:
    for x, z, rx, rz in vg_:
        for a in np.linspace(0, 6.28, 40):
            p_ = (x + (rx + .3) * math.cos(a), z + (rz + .3) * math.sin(a))
            if tra_dv(*p_) < .25: print('CA CHUI DAT', ten, x, z, [round(v, 1) for v in p_]); break
    ext('Texture2D', SV + k + '.png', f't_{k}'); ext('ArrayMesh', SV + k + '.obj', f'mb_{k}'); SR_.append(f'[sub_resource type="ShaderMaterial" id="m_{k}"]{NL}shader = ExtResource("sh_ca_bien"){NL}shader_parameter/anh = ExtResource("t_{k}"){NL}shader_parameter/kieu = {kd}{NL}shader_parameter/uon = {uon_}{NL}shader_parameter/song = {song_}')
    N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_ca"){NL}luoi = ExtResource("mb_{k}"){NL}chat = SubResource("m_{k}"){NL}kieu = "{kieu}"{NL}vung = {V4(vg_)}{NL}so_con = {so}{NL}toc = {toc}{NL}sau = {float(sau)}{NL}co = {co_}{NL}nhay = {float(nhay)}')
SUA = [(-46, 13.8 + 6, 1.0), (-38.6, 26.4, 1.15), (-49.4, 29.6, .9), (-33.6, 36.4, .85), (-43.6, 38.0, 1.1), (47.6, 35.6, 1.05), (36.0, 32.4, .8), (54.6, 34.0, .95)]
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_sua"]{NL}render_priority = 1{NL}shader = ExtResource("sh_sua"){NL}shader_parameter/anh = ExtResource("t_sua")'); N_.append(f'[node name="CaSua" type="Node3D" parent="."]{NL}script = ExtResource("s_sua"){NL}chat = SubResource("m_sua"){NL}cho = {V3(SUA)}')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_vong"]{NL}shader = ExtResource("sh_vong_nuoc")'); SR_.append(f'[sub_resource type="ShaderMaterial" id="m_vong_den"]{NL}shader = ExtResource("sh_vong_nuoc"){NL}shader_parameter/mau = Vector3(0.20, 0.09, 0.11)')
for i_, mau in (('m_giot', '0.90, 0.98, 1'), ('m_giot_den', '0.10, 0.03, 0.045')): SR_.append(f'[sub_resource type="StandardMaterial3D" id="{i_}"]{NL}shading_mode = 0{NL}albedo_color = Color({mau}, 1){NL}billboard_mode = 3{NL}billboard_keep_scale = true')
DAP = [(x, z + .9, dict(da_to=1.4, da_dung=1.2, da_vua=1.0, da_dung_nho=.8, da_reu_nho=.6)[k]) for x, z, k in DA_BIEN if sds_(x, z) < 2]
for ten, vg, dap, vo in (('ToeNuoc', 'm_giot', DAP, ''), ('ToeLoi', 'm_giot', [], ''), ('ToeDen', 'm_giot_den', [], '_den')): N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_toe"){NL}vat_vong = SubResource("m_vong{vo}"){NL}vat_giot = SubResource("{vg}")' + (f'{NL}cho_dap = {V3(dap)}' if dap else ''))
N_.append(f'[node name="LoiNuoc" type="Node" parent="."]{NL}script = ExtResource("s_loi"){NL}vung_den = {V2(LACH)}'); N_.append(f'[node name="DauChan" type="MultiMeshInstance3D" parent="."]{NL}script = ExtResource("s_dau"){NL}mau = Color(0.66, 0.50, 0.33, 1)')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_vet"]{NL}shader = ExtResource("sh_vet_gio")'); N_.append(f'[node name="GioBien" type="Node3D" parent="."]{NL}script = ExtResource("s_gio"){NL}chat = SubResource("m_vet")')
def den(ten, x, y, z, e, r, mau='1, 0.78, 0.45'): N_.append(f'[node name="{ten}" type="OmniLight3D" parent="."]{NL}position = Vector3({x:.2f}, {y:.2f}, {z:.2f}){NL}light_color = Color({mau}, 1){NL}light_energy = {e}{NL}omni_range = {r}')
den('DenChoi', xc, 3.0, zf + 1.6, 1.8, 6.5)
# ---- người ----
NGUOI = [('BaNhatCa', 'ba_nhat_ca', BA, 'huong_dung = "xuong"\nrieng = 0.6\nnhip = 5.0'), ('NguoiCaoNgheu', 'cao_ngheu', CAO, 'huong_dung = "xuong"\nrieng = 0.65\nnhip = 5.0'), ('LinhChoiGac', 'linh_ben', LINH, 'huong_dung = "xuong"\nrieng = 0.25\nnhip = 6.0')]
for ten, a_, (x, z), them in NGUOI: ext('Texture2D', f'res://canh/nguoi/{a_}.png', f'n_{a_}'); ext('Texture2D', f'res://canh/nguoi/{a_}_khoi.png', f'k_{a_}'); N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_nguoi"){NL}position = Vector3({x:g}, 0, {z:g}){NL}anh = ExtResource("n_{a_}"){NL}khoi = ExtResource("k_{a_}"){NL}{them}')
N_.append(f'[node name="LoiDan" type="Node" parent="."]{NL}script = ExtResource("s_dan"){NL}chu = "Bãi San Hô. Cá chết trắng mép nước, mà chỉ chết ở phía có dòng nước đen."')
sua('script = ExtResource("cd")\n', 'script = ExtResource("cd")\ntha_rieng = PackedVector3Array(' + ', '.join(f'{x:g}, 0, {z:g}' for x, z, _ in QUAI) + ')\ntha_loai = PackedStringArray(' + ', '.join(f'"{t}"' for *_, t in QUAI) + ')\nhoi_sinh = 16.0\n')
# ---- cổng ----
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, x_, z_, w, d, kh in (('Tay', -52., -18., 1.4, 14., f'toi = "res://canh/thuy/ben_cang/ben_cang.tscn"{NL}cong_den = "Dong"{NL}vao = Vector3(4.6, 0, 0){NL}huong_vao = "phai"'), ('Nam', 3.4, 40.2, 18., 1.4, f'toi = "res://canh/thuy/rung_ngap_man/rung_ngap_man.tscn"{NL}cong_den = "Bac"{NL}vao = Vector3(0, 0, -4.0){NL}huong_vao = "len"')):
    SR_.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 40, {d})'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_:g}, 0, {z_:g}){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{kh}'); N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 0.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR_) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.45, 0.68, 0.80, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.70, 0.86, 0.94, 1)'), ('light_color = Color(1, 0.92, 0.78, 1)', 'light_color = Color(1, 0.94, 0.82, 1)'),
               ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 66.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 80.0'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.03'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\ncay_roi = PackedStringArray("cay_hong")\nco_buom = false\n\n[node name="ChienDau"')): sua(a_, b_)
for k in ('bui_nho', 'hoa_trang', 'ca_chet_a', 'ca_chet_b', 'ca_chet_c', 'da_reu_nho'): c = c.replace(f'mesh = ExtResource("m_{k}")' + NL, f'mesh = ExtResource("m_{k}")' + NL + 'cast_shadow = 0' + NL)
open(TEP, 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat; atlas', at.cur, 'ranh', len(RANH), 'tam giac', sum(len(MH[p[0]].v) // 3 for p in P))
from collections import Counter
print(sorted(((v * len(MH[k].v) // 3000, k, v) for k, v in Counter(p[0] for p in P).items()), reverse=True)[:12])
