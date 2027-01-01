# Phần đặt vật, người, đèn, cổng của tools/thuy_lien_hoa_tran.py.
P = []
def add(k, x, z, y=0., q=0.): P.append((k, x, y, z, q))
for k in ('mep_go', 'lan_can_go', 'vach_bac', 'dao_da', 'bo_mieu', 'nha_tro', 'mai_nha_tro', 'nha_sen', 'mai_nha_sen', 'nha_dan', 'mai_nha_dan', 'nha_lao', 'mai_nha_lao', 'mieu', 'mai_mieu', 'xuong', 'gian_phoi', 'bac_da'): add(k, 0, 0)
add('sen', 0, 0, NUOC + .07); add('thuyen_do', 18.2, -13.8); add('chong_van', 9.5, -14.3); add('cot_vai', 7.3, -19.2)
for x, z, k in ((-10.6, -1, 'cot_sen'), (10.6, -1, 'cot_sen_t'), (-4.7, 11.2, 'cot_sen_t'), (4.7, 11.2, 'cot_sen'), (-4.4, -9.4, 'cot_sen_t'), (4.4, -9.4, 'cot_sen')): add(k, x, z)
for x, z in ((-3.5, -20), (3.5, -20), (-3.5, -28.6), (3.5, -28.6)): add('cot_den_b', x, z)
for k, x, z in (('den_da', 31.6, -18.9), ('den_da', 38.8, -18.9), ('gio_hat', -37, 10.7), ('gio_bat', -36.8, 12.8), ('gio_khong', -33.2, 10.9), ('gio_bat', -15.4, 11.2), ('gio_bat_be', -14.7, 13.0), ('nia_hat', -32, 1.5), ('nia_hat', -29.6, 1.5), ('gio_khong', -23.4, .2), ('bon_sen', -17.4, -11.7), ('bon_sen', 26.6, .9), ('gio_hat', -25.6, -11.9), ('thung_cao', 21.0, 12.4), ('thung_2', 36.0, 12.4), ('thung_tron', 24.2, -10.2), ('thung_tron', -28.2, -11), ('cuon_day', -6.4, 21.4), ('thung_2', 6.2, 21.2), ('luoi_phoi', 20.9, 10.7)): add(k, x, z)
r_ = np.random.default_rng(77)
for x, z, y, k in ((-3.4, -32.4, 1.2, 'bui'), (3.5, -32.2, 1.2, 'hoa_do'), (-3.6, -34.6, 2.2, 'hoa_do'), (3.7, -34.8, 2.2, 'bui'), (-3.5, -37, 3.2, 'bui'), (3.6, -37.2, 3.2, 'bui'), (-3.2, -31.0, .2, 'da_be'), (3.3, -31.0, .2, 'da_be')): add(k, x, z, max(0, ybac(x, z)) + .2 * (-30.7 - z))
for i, z in enumerate(np.arange(-31.6, -38.2, -1.1)): [add(('bui', 'da_be', 'bui', 'hoa_do')[(i + (sx > 0)) % 4], sx * (3.45 + .25 * (i % 2)), float(z), .71 * (-30.5 - float(z)) - .3) for sx in (-1, 1)]      # che sườn dốc hai bên bậc đá
for k, x, z, y in (('bui', 3.0, -29.5, -.1), ('bui', 3.35, -29.6, 1.5), ('hoa_do', 3.6, -29.7, 2.9), ('bui', 3.9, -29.8, 4.2)): add(k, x, z, y)      # che mép cỏ dựng cạnh thác lớn
for x, z, k in ((-36.6, -25.4, 'cay_hong_to'), (-31.6, -27.2, 'cay_hong'), (-40.6, -27.6, 'cay_hong')): add(k, x, z, .1)
for x, z, k in ((-38.6, -22.6, 'hoa_do'), (-34.0, -22.4, 'da_be'), (-31.4, -23.2, 'hoa_do'), (-29.6, -25.4, 'bui'), (-40.6, -24, 'bui'), (21.0, -28.4, 'bui'), (22.8, -28.2, 'hoa_do'), (19.2, -28.4, 'hoa_do'), (24.6, -28.6, 'da_be'), (-22.8, -28.2, 'hoa_do'), (-21.2, -28.2, 'bui')): add(k, x, z, 0 if x < -28 else -.35)
for x, z, k in ((-27.2, -21.8, 'da_to'), (-41.6, -20.4, 'da_to'), (28.8, -18.8, 'da_vuon'), (30.0, -16.4, 'da_be'), (41.6, -18.6, 'da_vuon'), (40.4, -16.2, 'da_be'), (29.4, -24.0, 'da_vuon'), (40.8, -24.2, 'da_be'), (13.4, -29.6, 'da_to'), (-4.9, -29.6, 'da_vuon'), (3.0 + 1.6, -29.8, 'da_be'), (-12, -30, 'da_to'), (-15.6, -30, 'da_vuon'), (29.6, -30.2, 'da_to'), (37, -30.6, 'da_vuon'), (42, -30.2, 'da_to')): add(k, x, z, NUOC - (.5 if k == 'da_to' else .25))
for x in np.arange(-58, 58.1, 1.7):                                                              # bụi, hoa rủ sát mép vách; rừng sau lưng
    x += r_.uniform(-.6, .6); z = float(bac_z(x)); y = max(0, ybac(x, z))
    if y > 2.6 and not any(abs(x - t) < w + .9 for t, w in THAC): add(('bui_to', 'bui', 'hoa_do', 'bui_to')[int(r_.integers(4))], x, z - r_.uniform(.5, 1.0), y + .02)
for d, b, ks in ((3.6, 5.2, ('cay_rung', 'cay_xanh', 'cay_hong', 'cay_xoe2')), (7.6, 5.6, ('cay_rung_to', 'cay_xanh_to', 'cay_hong_to', 'cay_xoe')), (11.6, 6., ('cay_rung_to', 'cay_xanh_to'))):
    for x in np.arange(-60, 60.1, b):
        x += r_.uniform(-1.4, 1.4); z = float(bac_z(x)) - d
        if d < 5 and any(abs(x - t) < w + 1.4 for t, w in THAC): continue
        add(ks[int(r_.integers(len(ks)))], x, z, max(ybac(x, z), 3) + d * .2)
RIENG = ('thac',); dung = {p[0] for p in P} | {t[0] for t in THUYEN} | set(RIENG)
for k in list(MH): MH[k].save(OUT + f'{k}.obj') if k in dung else MH.pop(k)
at.im.save(OUT + 'bang_mau.png'); mesh = {k: RES + f'{k}.obj' for k in MH}
HV = dict(cot_sen=[(.9, .8, 0, 0)], cot_sen_t=[(.9, .8, 0, 0)], thuyen_do=[(9.2, 3.2, 0, 0)], chong_van=[(2.9, 4.4, 0, 0)], den_da=[(.9, .8, 0, 0)], gio_hat=[(1.6, 1.4, 0, 0)], gio_bat=[(1.8, 1.6, 0, 0)], gio_bat_be=[(1.4, 1.3, 0, 0)], gio_khong=[(1.4, 1.3, 0, 0)], nia_hat=[(1.9, 1.6, 0, 0)], bon_sen=[(2.7, 1.2, 0, 0)], thung_cao=[(1.2, 1.2, 0, 0)], thung_2=[(2.4, 1.2, 0, 0)], thung_tron=[(1.2, 1.1, 0, 0)], cuon_day=[(1.2, 1.1, 0, 0)])
for x0, z0, x1, z1 in ((-26.9, -19, -12.3, -13.2), (-31.9, 10.2, -17.9, 14.8), (19.1, -4, 29.7, -.3), (24.1, 11, 33.7, 14.8), (32.4, -24.6, 38., -19.6), (-35.6, -3.6, -24.8, .6), (9.4, -20, 24.4, -17.0)): RANH.append((x1 - x0, z1 - z0, (x0 + x1) / 2, (z0 + z1) / 2, 0.))
RANH.append((1., 8., 42.4, -.3, 0.)); RANH.append((8., 1., 0, -30.2, 0.))
SP = (38., -.3); cay_ = [k for k in MH if k.startswith(('cay_', 'bui', 'hoa_', 'lieu', 'da_vuon', 'da_be', 'da_to'))]; mai_ = [k for k in MH if k.startswith('mai_')]; nha_ = [k for k in MH if k.startswith('nha_')] + ['mieu', 'xuong', 'gian_phoi']
MAT = {'mat_cc': (RES + 'bang_mau.png', [k for k in MH if k not in cay_ + mai_ + nha_ + ['thac']]), 'mat_cay': (RES + 'bang_mau.png', cay_), 'mat_cg': (RES + 'bang_mau.png', nha_), 'mat_mai': (RES + 'bang_mau.png', mai_)}
n = viet_canh(G, 'LienHoaTran', RES + 'nen.png', W0, D0, spawn=SP, gioi_min=(-38.0, -29.4), gioi_max=(41.6, 25.0), quai=False, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=MAT, hop_va_cham=HV, den=(), out=OUT + 'lien_hoa_tran.tscn')

# ======================== cảnh ========================
TEP = OUT + 'lien_hoa_tran.tscn'; c = open(TEP, encoding='utf8').read(); ER, SR_, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
for s_, i_ in (('nguoi_cho', 's_nguoi'), ('cong_canh', 's_cong'), ('do_hoa_nhe', 's_nhe'), ('loi_dan', 's_dan'), ('thuyen_nhap', 's_thuyen'), ('mat_bien', 's_bien'), ('ca_bien', 's_ca'), ('toe_nuoc', 's_toe'), ('vit_boi', 's_vit'), ('chuon_chuon', 's_chuon')): ext('Script', f'res://canh/{s_}.gd', i_)
SV = 'res://canh/thuy/sinh_vat/'; ext('Shader', 'res://canh/khong_khi/bien.gdshader', 'sh_bien'); ext('Shader', 'res://canh/khong_khi/thac.gdshader', 'sh_thac'); ext('Texture2D', RES + 'ban_do_nuoc.png', 't_nuoc'); ext('Texture2D', 'res://canh/khong_khi/nhieu_bien.png', 't_nhieu'); ext('Texture2D', RES + 'day_ho.png', 't_day'); ext('Texture2D', RES + 'phan_chieu.png', 't_phan')
for k_ in ('ca_bien', 'vong_nuoc'): ext('Shader', f'res://canh/khong_khi/{k_}.gdshader', f'sh_{k_}')
if not os.path.exists(OUT + 'phan_chieu.png'): Image.new('RGBA', (64, 32)).save(OUT + 'phan_chieu.png')
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
sua('res://canh/khong_khi/nen.gdshader', 'res://canh/khong_khi/nen_ke.gdshader')
for k, bk in (('mat_cg', 2.6), ('mat_cay', 3.6), ('mat_mai', 3.6)): i_ = c.index(f'id="{k}"'); j_ = c.index('ban_kinh = 1.9', i_); c = c[:j_] + f'ban_kinh = {bk}' + c[j_ + 14:]
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_bien"]{NL}shader = ExtResource("sh_bien"){NL}shader_parameter/ban_do = ExtResource("t_nuoc"){NL}shader_parameter/nhieu = ExtResource("t_nhieu"){NL}shader_parameter/day_bien = ExtResource("t_day"){NL}shader_parameter/phan_chieu = ExtResource("t_phan"){NL}shader_parameter/goc = Vector2({-W0 / 2:g}, {-D0 / 2:g}){NL}shader_parameter/co = Vector2({W0:g}, {D0:g}){NL}shader_parameter/sau = Color(0.01, 0.29, 0.38, 1){NL}shader_parameter/vua = Color(0.03, 0.46, 0.52, 1){NL}shader_parameter/nong = Color(0.20, 0.64, 0.64, 1)')
SR_.append(f'[sub_resource type="PlaneMesh" id="q_bien"]{NL}material = SubResource("m_bien"){NL}size = Vector2(140, 80){NL}subdivide_width = 69{NL}subdivide_depth = 39')
N_.append(f'[node name="Bien" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, {NUOC}, 7){NL}cast_shadow = 0{NL}extra_cull_margin = 1.0{NL}mesh = SubResource("q_bien"){NL}script = ExtResource("s_bien"){NL}he_song = 0.42')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_thac"]{NL}shader = ExtResource("sh_thac"){NL}shader_parameter/nuoc = Color(0.34, 0.66, 0.74, 1){NL}shader_parameter/mau_suong = Color(0.86, 0.95, 0.97, 1){NL}shader_parameter/y_tren = 0.2{NL}shader_parameter/y_duoi = -1.8{NL}shader_parameter/day = 0.40'); ext('ArrayMesh', mesh['thac'], 'mt_thac')
N_.append(f'[node name="Thac" type="MeshInstance3D" parent="."]{NL}cast_shadow = 0{NL}material_override = SubResource("m_thac"){NL}mesh = ExtResource("mt_thac")')
for i, (k, x, z, g, B, L) in enumerate(THUYEN):
    ext('ArrayMesh', mesh[k], f'mt_{k}'); N_.append(f'[node name="Thuyen_{k}" type="Node3D" parent="."]{NL}position = Vector3({x:g}, {NUOC}, {z:g}){NL}rotation_degrees = Vector3(0, {g:g}, 0){NL}script = ExtResource("s_thuyen"){NL}dai = {L:g}{NL}rong = {B:g}{NL}nghieng = {"0.55" if B > 9 else "1.1"}{NL}pha = {i * 1.7:g}')
    N_.append(f'[node name="Hinh" type="MeshInstance3D" parent="Thuyen_{k}"]{NL}material_override = SubResource("mat_cc"){NL}mesh = ExtResource("mt_{k}")')
V4 = lambda ds: 'Array[Vector4]([' + ', '.join('Vector4(' + ', '.join(f'{v:g}' for v in d) + ')' for d in ds) + '])'; V3 = lambda ds: 'PackedVector3Array(' + ', '.join(f'{v:g}' for d in ds for v in d) + ')'
N_.append('[node name="Ranh" type="StaticBody3D" parent="."]')
for i, (w, d, x_, z_, q_) in enumerate(RANH): SR_.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, 8, {d:.2f})'); N_.append(f'[node name="Ranh{i}" type="CollisionShape3D" parent="Ranh"]{NL}position = Vector3({x_:.2f}, 2, {z_:.2f}){NL}rotation_degrees = Vector3(0, {q_:.1f}, 0){NL}shape = SubResource("ranh_{i}")')
def den(ten, x, y, z, e, r, mau='1, 0.78, 0.45'): N_.append(f'[node name="{ten}" type="OmniLight3D" parent="."]{NL}position = Vector3({x:.2f}, {y:.2f}, {z:.2f}){NL}light_color = Color({mau}, 1){NL}light_energy = {e}{NL}omni_range = {r}')
for i, (x, y, z, e, r) in enumerate(((-26.6, 2.6, -12.2, .8, 4.6), (-12.6, 2.6, -12.2, .8, 4.6), (-31.6, 2.5, 15.8, .8, 4.6), (-18.2, 2.5, 15.8, .8, 4.6), (19.0, 2.5, .6, .8, 4.6), (32.4, 2.4, 15.8, .8, 4.6), (-11.8, 3.4, -.6, .7, 5), (11.8, 3.4, -.6, .7, 5), (-3.6, 3.4, 11.6, .6, 4.6), (3.6, 3.4, 11.6, .6, 4.6), (35.2, 2.4, -20.2, 1.5, 5.6), (31.6, 1.6, -18.4, .6, 3.2), (38.8, 1.6, -18.4, .6, 3.2), (11.2, 1.8, 24.6, .8, 4.4), (17.8, 1.8, 24.6, .8, 4.4), (-23.4, 2.0, -15, .0, 1))): e and den(f'Den{i}', x, y, z, e, r)
# ---- cá, vịt, chuồn chuồn ----
CA = [('CaKoi', 'ca_koi', 'dan', 6, .75, .36, 1.1, 14.0, .10, 3.8, [(-5.1, -15.6, .9, 3.6), (-24, 7, 5, .9), (9, 20.4, 1.0, 1.4), (29.2, -10, 2.6, 2.6)]), ('CaChep', 'ca_chep', 'dan', 5, .85, .44, 1.25, 11.0, .10, 3.8, [(0, 29.6, 5, 1.8), (-34, -14, 3, 2.6), (24, 7.9, 4, 1.2)])]
for ten, k, kieu, so, toc, sau, co__, nhay, uon_, song_, vung_ in CA:
    for x, z, rx, rz in vung_:
        for a in np.linspace(0, 6.28, 40):
            p_ = (x + (rx + .4) * math.cos(a), z + (rz + .4) * math.sin(a))
            if o_vung(*p_): print('CA CHUI SAN', ten, x, z, [round(float(v), 1) for v in p_]); break
    ext('Texture2D', SV + k + '.png', f't_{k}'); ext('ArrayMesh', SV + k + '.obj', f'mb_{k}'); SR_.append(f'[sub_resource type="ShaderMaterial" id="m_{k}"]{NL}shader = ExtResource("sh_ca_bien"){NL}shader_parameter/anh = ExtResource("t_{k}"){NL}shader_parameter/kieu = 0{NL}shader_parameter/uon = {uon_}{NL}shader_parameter/song = {song_}{NL}shader_parameter/mau_nuoc = Color(0.06, 0.40, 0.48, 1)')
    N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_ca"){NL}luoi = ExtResource("mb_{k}"){NL}chat = SubResource("m_{k}"){NL}kieu = "{kieu}"{NL}vung = {V4(vung_)}{NL}so_con = {so}{NL}toc = {toc}{NL}sau = {float(sau)}{NL}co = {co__}{NL}nhay = {float(nhay)}')
for k in ('vit_duc', 'vit_cai', 'chuon'): ext('Texture2D', SV + k + '.png', f't_{k}'); ext('ArrayMesh', SV + k + '.obj', f'mb_{k}'); SR_.append(f'[sub_resource type="StandardMaterial3D" id="m_{k}"]{NL}transparency = 2{NL}alpha_scissor_threshold = 0.4{NL}cull_mode = 2{NL}albedo_texture = ExtResource("t_{k}"){NL}texture_filter = 0{NL}roughness = 1.0{NL}specular_mode = 2')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_vong"]{NL}shader = ExtResource("sh_vong_nuoc")'); SR_.append(f'[sub_resource type="StandardMaterial3D" id="m_giot"]{NL}shading_mode = 0{NL}albedo_color = Color(0.90, 0.98, 1, 1){NL}billboard_mode = 3{NL}billboard_keep_scale = true')
VIT = [(-14, -22.4, 3.0, 1.2), (-21, 22.6, 2.0, 1.4), (23.6, -6.6, 2.0, 1.2), (11.6, 28.4, 3.0, 1.2)]
for x, z, rx, rz in VIT:
    for a in np.linspace(0, 6.28, 40):
        p_ = (x + (rx + .4) * math.cos(a), z + (rz + .4) * math.sin(a))
        if tra_dv(*p_) < .4: print('VIT SAT VAT', x, z, [round(float(v), 1) for v in p_]); break
N_.append(f'[node name="VitBoi" type="Node3D" parent="."]{NL}script = ExtResource("s_vit"){NL}luoi_duc = ExtResource("mb_vit_duc"){NL}luoi_cai = ExtResource("mb_vit_cai"){NL}chat_duc = SubResource("m_vit_duc"){NL}chat_cai = SubResource("m_vit_cai"){NL}vat_vong = SubResource("m_vong"){NL}vung = {V4(VIT)}')
CC = [(CUM_S[i][0], CUM_S[i][1], j * 1.3) for j, i in enumerate((1, 3, 4, 7, 9, 11, 17, 18, 20, 22, 28))]; N_.append(f'[node name="ChuonChuon" type="Node3D" parent="."]{NL}script = ExtResource("s_chuon"){NL}luoi = ExtResource("mb_chuon"){NL}chat = SubResource("m_chuon"){NL}cho = {V3(CC)}')
N_.append(f'[node name="ToeNuoc" type="Node3D" parent="."]{NL}script = ExtResource("s_toe"){NL}vat_vong = SubResource("m_vong"){NL}vat_giot = SubResource("m_giot")')
# ---- người ----
def RG(v, n_, h='xuong', them=''): return f'rieng = {v}\nhuong_dung = "{h}"\nnhip = {n_}' + them
def DUNG(h, t=''): return f'rieng = 0.0\nhuong_dung = "{h}"' + t
v_ = lambda x, z: (x, 0., z); BE = '\nco = 0.78'
NGUOI = [('ChuTroLienHoa', 'chu_quan_tro', v_(-19.6, -10.6), RG(.4, 6.0)), ('ThoCaLienHoa', 'tho_thuyen', v_(12.4, -14.6), RG(.7, 3.6, 'phai')), ('ThoDongThuyen', 'tho_mai_xuong', v_(18.6, -10.9), RG(.4, 5.0)), ('BaPhoiSen', 'ba_nhat_ca', v_(-26.6, 2.0), RG(.4, 6.0)), ('CoHangSen', 'co_sen', v_(-25, 16.8), RG(.5, 6.0)), ('NguoiKeChuyen', 'thu_sinh', v_(22.4, 2.6), RG(.5, 5.0)), ('OngLaoLienHoa', 'lao_giu_dien', v_(26.4, 17.0), RG(.2, 7.0)), ('ConOngLao', 'ke_xa_que', v_(33.2, 16.8), DUNG('phai')),
         ('NguoiGiuMieu', 'de_tu_thuy', v_(33.2, -17.6), RG(.3, 6.0)), ('LaiDoLienHoa', 'co_lai_do', v_(4.6, 22.9), RG(.4, 5.5)), ('KhachNgheChuyenA', 'tre_con', v_(20.6, 3.7), DUNG('phai', BE)), ('KhachNgheChuyenB', 'ba_gia', v_(24.4, 3.3), DUNG('trai')), ('KhachMuaSen', 'tieu_thu', v_(-22.6, 17.2), DUNG('trai')), ('LinhGacLienHoa', 'linh_ben', v_(35.0, 1.6), RG(.25, 6.0)), ('NguDanLienHoa', 'ngu_dan', v_(-6.0, 23.2), RG(.4, 6.0, 'trai')),
         ('BeChayTran', 'tre_con', [(-6, 4, 1, 'phai'), (-2.0, 7.6, 0, ''), (4.4, 6.4, 1, 'trai'), (6.8, 1.6, 0, ''), (.6, -2.4, 2, 'xuong'), (-5.2, -.4, 0, '')], 'toc = 2.3' + BE),
         ('BeThuyenTran', 'be_thuyen', [(-3.4, 5.4, 1, 'phai'), (1.2, 8.4, 0, ''), (7.2, 4.8, 1, 'trai'), (5.4, .4, 0, ''), (-1.2, -.8, 2, 'xuong')], 'toc = 2.1'),
         ('PhuGanhSen', 'phu_ganh', [(-20.2, 17.8, 3, 'len'), (-15.0, 16.6, 0, ''), (-3.0, 15.8, 0, ''), (0, 13, 0, ''), (-1.6, 3, 0, ''), (-12.4, 1.9, 0, ''), (-23, 2.8, 3, 'len'), (-12.4, 1.9, 0, ''), (-1.6, 3, 0, ''), (0, 13, 0, ''), (-3.0, 15.8, 0, ''), (-15.0, 16.6, 0, '')], 'toc = 1.25'),
         ('DanTranDiDao', 'ban_nam', [(7, -5, 3, 'len'), (9.6, -8.4, 0, ''), (12, -10.6, 4, 'len'), (9.6, -8.4, 0, ''), (2, -4, 0, ''), (-9.4, -7.6, 0, ''), (-13.4, -10.5, 4, 'trai'), (-9.4, -7.6, 0, ''), (2, -4, 0, '')], 'toc = 1.15'),
         ('CoVeNha', 'ban_nu', [(31.6, 3.4, 2, 'len'), (19, 3.8, 0, ''), (13, 3.4, 0, ''), (2.2, 9.4, 0, ''), (1.4, 15.0, 0, ''), (9, 15.8, 0, ''), (18.6, 15.8, 3, 'phai'), (9, 15.8, 0, ''), (1.4, 15.0, 0, ''), (2.2, 9.4, 0, ''), (13, 3.4, 0, ''), (19, 3.8, 0, '')], 'toc = 1.2')]
def v3(ds): return 'PackedVector3Array(' + ', '.join(f'{x:g}, 0, {z:g}' for x, z in ds) + ')'
for ten, a_, cho, them in NGUOI:
    diem = [cho[::2]] if isinstance(cho, tuple) else [d[:2] for d in cho]; diem = diem if len(diem) == 1 else [tuple(np.array(a) + (np.array(b) - a) * t) for a, b in zip(diem, diem[1:] + diem[:1]) for t in np.linspace(0, 1, 24, endpoint=False)]
    for p_ in diem:
        if not o_vung(*p_) or tra_dv(*p_) > 0 or any(not o_vung(p_[0] + dx, p_[1] + dz) for dx, dz in ((.45, 0), (-.45, 0), (0, .45), (0, -.45))): print('NGUOI SAT MEP', ten, np.round(p_, 1)); break
        k_ = [k for k, x, y, z, q_ in P if k in HV and abs(p_[0] - x) < HV[k][0][0] / 2 + .35 and abs(p_[1] - z) < HV[k][0][1] / 2 + .3] + [i for i, r in enumerate(RANH[-9:-2]) if abs(p_[0] - r[2]) < r[0] / 2 + .35 and abs(p_[1] - r[3]) < r[1] / 2 + .3]
        if k_: print('NGUOI DUNG TREN VAT', ten, np.round(p_, 1), k_); break
    if not any(f'"n_{a_}"' in e for e in ER): ext('Texture2D', f'res://canh/nguoi/{a_}.png', f'n_{a_}'); ext('Texture2D', f'res://canh/nguoi/{a_}_khoi.png', f'k_{a_}')
    vt = (f'position = Vector3({cho[0]:g}, {cho[1]:g}, {cho[2]:g}){NL}' if isinstance(cho, tuple) else f'duong = {v3([d[:2] for d in cho])}{NL}dung_tai = PackedFloat32Array({", ".join(str(d[2]) for d in cho)}){NL}nhin_tai = PackedStringArray({", ".join(chr(34) + d[3] + chr(34) for d in cho)}){NL}')
    N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_nguoi"){NL}{vt}anh = ExtResource("n_{a_}"){NL}khoi = ExtResource("k_{a_}"){NL}{them}')
N_.append(f'[node name="LoiDan" type="Node" parent="."]{NL}script = ExtResource("s_dan"){NL}chu = "Liên Hoa trấn. Nhà nào cũng phơi sen trước cửa, thuyền đóng xong thì đặt tên theo mùa hoa."')
# ---- cổng ----
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, x_, z_, w, d, kh, them in (('Dong', 41.2, -.3, 1.0, 5.6, 'toi = "res://canh/thuy/lien_hoa_trach/lien_hoa_trach.tscn"\ncong_den = "Tay"', 'vao = Vector3(-3.4, 0, 0)\nhuong_vao = "trai"'), ('Bac', 0, -29.2, 6.4, 1.0, 'khoa = "Lối lên Thác Ngân Hà chưa mở."', 'vao = Vector3(0, 0, 3)\nhuong_vao = "xuong"'), ('Nam', 0, 24.8, 4.0, 1.0, 'khoa = "Đò xuống Bến đò Tây chưa chạy."', 'vao = Vector3(0, 0, -3)\nhuong_vao = "len"')):
    SR_.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 5, {d})'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_:g}, 0, {z_:g}){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{kh}{NL}{them}'); N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 0.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR_) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
BM = [(-17.4, 1.7, -11.7), (26.6, 1.7, .9), (-32, 1.0, 1.5), (-15.4, 1.6, 11.2)]
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.62, 0.80, 0.84, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.76, 0.88, 0.92, 1)'), ('light_color = Color(1, 0.92, 0.78, 1)', 'light_color = Color(1, 0.94, 0.82, 1)'),
               ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 66.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 80.0'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.03'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\ncay_roi = PackedStringArray("cay_hong")\ncho_buom = PackedVector3Array(' + ', '.join(f'{v:g}' for b_ in BM for v in b_) + ')\n\n[node name="ChienDau"')): sua(a_, b_)
open(TEP, 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat; bang mau', at.cur, 'ranh', len(RANH), 'nguoi', len(NGUOI), 'tam giac', sum(len(MH[p[0]].v) // 3 for p in P), {k: len(m.v) // 3 for k, m in MH.items() if len(m.v) > 12000})
