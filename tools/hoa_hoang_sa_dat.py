# Phần cuối của tools/hoa_hoang_sa.py: đặt vật, va chạm, người, quái, gió cát, cổng.
P = []; RANH = []
def add(k, x, z, y=None, q=0.): P.append((k, x, cao_d(x, z) if y is None else y, z, q))
def R2(x0, x1, z0, z1, q=0.): RANH.append((x1 - x0, z1 - z0, (x0 + x1) / 2, (z0 + z1) / 2, q))
def ranh_doan(a, b, day=.8, them=.5): a, b = np.array(a, float), np.array(b, float); c_ = (a + b) / 2; d_ = b - a; RANH.append((float(np.hypot(*d_)) + them, day, float(c_[0]), float(c_[1]), -math.degrees(math.atan2(d_[1], d_[0]))))
add('nui_0', 0, 0, 0); add('nui_1', 0, 0, 0)
COC = [(-48, -4.4), (-40.4, -3.2), (-6.6, -2.2), (11.4, -3.8), (22, -7.2), (34, -12.8), (46, -15.6), (-23.6, 16.6), (-13.4, 20.8), (-15.6, 30.4), (-3.9, 35.4)]
for i, (x, z) in enumerate(COC): add(('coc_vai_a', 'coc_vai_b', 'coc_vai_c')[i % 3], x, z)
add('xe_gay', *XE); add('van_vo', *XE); add('xuong', *XUONG); add('cay_kho', *CAY)
for x, z, k in ((CAY[0] - 1.9, CAY[1] + .5, 'da_nho'), (CAY[0] + 1.9, CAY[1] + .3, 'da_nho_b'), (CAY[0] + 2.7, CAY[1] - .5, 'da_nho'), (CAY[0] - 2.8, CAY[1] - .4, 'da_nho_b'), (-22, -25.0, 'da_to'), (-19.4, -24.6, 'da_vua'), (-24.6, -23.8, 'da_nho'), (25, -23.8, 'da_vua'), (27.6, -24.4, 'da_to'), (23, -23.4, 'da_nho_b'), (-44, -20.0, 'da_vua'), (-41.6, -20.8, 'da_to'), (41, 7.6, 'da_vua'), (42.6, 8.2, 'da_nho'), (-50, 7.4, 'da_vua'), (-48.6, 8.0, 'da_nho_b'),
                (29.4, 21.0, 'da_vua'), (31.2, 21.6, 'da_nho'), (-13.4, -7.6, 'da_nho'), (50, -17.6, 'da_to'), (47.6, -18.2, 'da_nho'), (17.6, 6.8, 'da_nho_b'), (-8.6, 11.4, 'da_nho_b'), (-34, -19.6, 'da_nho')): add(k, x, z)
for i, (x, z) in enumerate(((-10, -24), (18, -23), (44.6, 9.6), (17.6, 17.8), (-49.4, 18.4), (-28, 25), (-32.4, -20.6), (47, -2.6), (-14.6, -16.4), (31.6, 27.0), (-4.4, 23.6))): add('lieu_sa' if i % 2 == 0 else 'lieu_sa_n', x, z)
for i, (x, z) in enumerate(((-21, 25.6), (-24.4, 27.6), (45, 17.6), (35.4, 22.6), (24.4, -18), (-46.4, -22.0), (-3.4, -20), (20, 23.6), (49.4, 7), (-30.6, 14.2), (14.4, 9.6), (-51, -18.8), (29.8, -19.4), (6, 2.6 - 7.6))): add(('co_kho', 'co_kho_n')[i % 2], x, z)
for (x, z), k in (((-34.6, 9.0), 'dao_gay_a'), ((-14.4, 10.6), 'dao_gay_b'), ((-29.6, -10.4), 'dao_gay_b'), ((-10.0, -5.6), 'dao_gay_a'), ((-19.6, 13.0), 'dao_gay_a')): add(k, x, z)
g = np.random.default_rng(4)                                                                 # lau quanh ao: phía nam thấp để còn thấy nước, chừa một chỗ cho lạc đà xuống uống
for i, a in enumerate(np.linspace(0, 2 * math.pi, 30, endpoint=False)):
    for f in (1.02, 1.24):
        s_, c_ = math.sin(a), math.cos(a); rr = f + g.uniform(-.06, .06); x, z = AO[0] + AO[2] * rr * c_, AO[1] + AO[3] * rr * s_
        if .16 < a < .74 or (f < 1.1 and i % 2): continue
        add('lau_n' if s_ > .25 else ('lau', 'lau_b')[i % 2] if f > 1.1 else 'lau_b', x + g.uniform(-.2, .2), z + g.uniform(-.2, .2))
dung = {p[0] for p in P}
for k in list(MH): MH[k].save(OUT + f'{k}.obj') if k in dung else MH.pop(k)
at.im.save(OUT + 'bang_mau.png'); mesh = {k: RES + f'{k}.obj' for k in MH}
HV = dict(xe_gay=[(4.6, 1.5, 0, -.2)], xuong=[(5.6, .9, 0, 0)], cay_kho=[(1.5, 1.0, 0, 0)], da_to=[(3.4, 2.2, .3, .1)], da_vua=[(2.3, 1.5, .2, .1)], lieu_sa=[(1.6, .8, 0, 0)], lieu_sa_n=[(1.1, .6, 0, 0)], **{f'coc_vai_{c_}': [(.55, .55, 0, 0)] for c_ in 'abc'})
SP = (-7.6, 37.0); cay_ = [k for k in MH if k.startswith(('lieu', 'co_kho', 'lau', 'cay_kho'))]; vach_ = ['nui_0', 'nui_1']
MAT = {'mat_hs': (RES + 'bang_mau.png', [k for k in MH if k not in cay_ + vach_]), 'mat_cay': (RES + 'bang_mau.png', cay_), 'mat_nui': (RES + 'bang_mau.png', vach_)}
TEP = OUT + 'hoang_sa.tscn'; n = viet_canh(G, 'HoangSa', RES + 'nen.png', W0, D0, spawn=SP, gioi_min=(-53.4, -30.), gioi_max=(53.4, 41.8), quai=True, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=MAT, hop_va_cham=HV, den=(), out=TEP)
for a, b in zip(VIEN, VIEN[1:] + VIEN[:1]): ranh_doan(a, b)
for i in range(14):                                                                          # quanh ao, trừ phía ngoài bản đồ
    p, q = [(AO[0] + AO[2] * 1.16 * math.cos(a), AO[1] + AO[3] * 1.16 * math.sin(a)) for a in (i / 14 * 2 * math.pi, (i + 1) / 14 * 2 * math.pi)]; max(p[0], q[0]) > -56 and ranh_doan(p, q, .5, .2)
R2(LD[0] - 2.2, LD[0] + 2.2, LD[1] - .6, LD[1] + .6)
# ======================== cảnh ========================
c = open(TEP, encoding='utf8').read(); ER, SR_, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
for s_, i_ in (('nguoi_cho', 's_nguoi'), ('cong_canh', 's_cong'), ('do_hoa_nhe', 's_nhe'), ('loi_dan', 's_dan'), ('mat_cao_anh', 's_cao'), ('gio_bien', 's_gio'), ('gio_cat', 's_cat'), ('hinh_dong', 's_dong'), ('cat_dinh_con', 's_dinh'), ('dau_chan_tuyet', 's_dau'), ('truot_cat', 's_truot'), ('loc_cat', 's_loc'), ('than_lan', 's_tl'), ('dieu_hau', 's_dieu')): ext('Script', f'res://canh/{s_}.gd', i_)
for s_, i_ in (('nen_sa', 'sh_sa'), ('vet_gio', 'sh_vet'), ('nuoc_gieng', 'sh_nuoc'), ('hai_au', 'sh_hai_au')): ext('Shader', f'res://canh/khong_khi/{s_}.gdshader', i_)
for t_, i_ in ((RES + 'nen_cat.png', 't_nen'), (RES + 'cao_thap.png', 't_cao'), (RES + 'ao.png', 't_ao'), (RES + 'than_lan.png', 't_tl'), ('res://canh/hoa/cho_sa_mac/lac_da_nam.png', 't_ld'), ('res://canh/tho/sinh_vat/dieu_hau.png', 't_dieu')): ext('Texture2D', t_, i_)
ext('ArrayMesh', RES + 'mat_cat.obj', 'mb_cat'); ext('ArrayMesh', 'res://canh/tho/sinh_vat/dieu_hau.obj', 'mb_dieu')
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
sua('res://canh/khong_khi/nen.gdshader', 'res://canh/khong_khi/nen_ke.gdshader'); sua('[node name="MatDat" type="MeshInstance3D" parent="."]', '[node name="MatDat" type="MeshInstance3D" parent="."]\nvisible = false')
i_ = c.index('id="mat_cay"'); j_ = c.index('ban_kinh = 1.9', i_); c = c[:j_] + 'ban_kinh = 3.4' + c[j_ + 14:]
V4 = lambda ds: 'Array[Vector4]([' + ', '.join('Vector4(' + ', '.join(f'{v:g}' for v in d) + ')' for d in ds) + '])'
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_sa"]{NL}shader = ExtResource("sh_sa"){NL}shader_parameter/anh = ExtResource("t_nen"){NL}shader_parameter/chieu = -1.0{NL}shader_parameter/chieu_may = -1.0'); N_.append(f'[node name="MatCat" type="MeshInstance3D" parent="."]{NL}cast_shadow = 0{NL}material_override = SubResource("m_sa"){NL}mesh = ExtResource("mb_cat")')
N_.append(f'[node name="CaoThap" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}anh = ExtResource("t_cao"){NL}goc = Vector2({BX0:g}, {BZ0:g}){NL}rong = Vector2({BW:g}, {BD:g}){NL}he = {CMAX}')
N_.append('[node name="Ranh" type="StaticBody3D" parent="."]')
for i, (w, d, x_, z_, q) in enumerate(RANH): SR_.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, 40, {d:.2f})'); N_.append(f'[node name="Ranh{i}" type="CollisionShape3D" parent="Ranh"]{NL}position = Vector3({x_:.2f}, 6, {z_:.2f}){NL}' + (f'rotation_degrees = Vector3(0, {q:.1f}, 0){NL}' if q else '') + f'shape = SubResource("ranh_{i}")')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_ao"]{NL}shader = ExtResource("sh_nuoc"){NL}shader_parameter/anh = ExtResource("t_ao")'); SR_.append(f'[sub_resource type="PlaneMesh" id="q_ao"]{NL}material = SubResource("m_ao"){NL}size = Vector2({AO_CO[0]:g}, {AO_CO[1]:g})'); N_.append(f'[node name="MatAo" type="MeshInstance3D" parent="."]{NL}position = Vector3({AO[0]}, -0.14, {AO[1]}){NL}cast_shadow = 0{NL}mesh = SubResource("q_ao")')
# ---- gió thổi từ đông sang tây ----
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_vet"]{NL}shader = ExtResource("sh_vet"){NL}shader_parameter/mau = Vector3(1.0, 0.93, 0.74)'); N_.append(f'[node name="Gio" type="Node3D" parent="."]{NL}script = ExtResource("s_gio"){NL}chat = SubResource("m_vet"){NL}huong = Vector3(-0.97, 0, 0.243){NL}theo_cao = true'); N_.append(f'[node name="GioCat" type="Node3D" parent="."]{NL}script = ExtResource("s_cat"){NL}chieu = -1.0{NL}theo_cao = true')
for i, (x, y, z, d) in enumerate(((8.4, 4.6, -18, 7), (7.4, 4.4, 20, 8), (-22, 8.6, -45, 7), (0, 8.8, -46, 7), (27, 9.4, -45, 8), (-50, 8.4, -44, 7))): N_.append(f'[node name="CatDinh{i}" type="Node3D" parent="."]{NL}position = Vector3({x}, {y}, {z}){NL}script = ExtResource("s_dinh"){NL}dai = {d}{NL}doc = true{NL}chieu = -1.0{NL}dam = 0.45')
COV = lambda ds: V4([(round(x + CO_DO[k][0], 2), round(CO_DO[k][1], 2), round(z + CO_DO[k][2], 2), s_) for x, z, k, s_ in ds]); ext('Script', 'res://canh/co_vai.gd', 's_covai'); ext('Texture2D', RES + 'vai_do.png', 't_vai')
N_.append(f'[node name="CoVai" type="MultiMeshInstance3D" parent="."]{NL}script = ExtResource("s_covai"){NL}cho = {COV([(x, z, ("coc_vai_a", "coc_vai_b", "coc_vai_c")[i % 3], (1.0, .92, 1.06)[i % 3]) for i, (x, z) in enumerate(COC)])}{NL}anh = ExtResource("t_vai")')
N_.append(f'[node name="LocCat" type="Node3D" parent="."]{NL}script = ExtResource("s_loc"){NL}duong = {V4([(-12, -13, -34, -14), (42, -7, 20, -12), (34, 18, 19, 13), (-8, 25, -26, 21)])}')
N_.append(f'[node name="TruotCat" type="Node" parent="."]{NL}script = ExtResource("s_truot")'); N_.append(f'[node name="DauChan" type="MultiMeshInstance3D" parent="."]{NL}script = ExtResource("s_dau"){NL}mau = Color(0.70, 0.49, 0.30, 1)')
N_.append(f'[node name="LacDaNam" type="Node3D" parent="."]{NL}position = Vector3({LD[0]}, 0, {LD[1]}){NL}script = ExtResource("s_dong"){NL}anh = ExtResource("t_ld"){NL}so_khung = 8{NL}fps = 3.0{NL}ti = 0.62{NL}lat = false{NL}bong = true')
for i, (x, z) in enumerate(((-27, -17), (-6.4, 7.6), (39.6, 6.6), (21, -15), (-46, 3.6), (48, 6))): N_.append(f'[node name="ThanLan{i}" type="Node3D" parent="."]{NL}position = Vector3({x}, 0, {z}){NL}script = ExtResource("s_tl"){NL}anh = ExtResource("t_tl"){NL}hat = {i + 3}{NL}vung = Rect2(-50, -24, 102, 46)')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_dieu"]{NL}shader = ExtResource("sh_hai_au"){NL}shader_parameter/anh = ExtResource("t_dieu"){NL}shader_parameter/sang_duoi = 0.12'); N_.append(f'[node name="DieuHau" type="Node3D" parent="."]{NL}script = ExtResource("s_dieu"){NL}luoi = ExtResource("mb_dieu"){NL}chat = SubResource("m_dieu"){NL}vung = {V4([(28, 8.5, 4, 9), (-36, 9.5, 6, 10)])}')
# ---- người ----
NGUOI = [('NguoiDanDuong', 'dan_duong', DAN, 'huong_dung = "xuong"\nrieng = 0.5\nnhip = 5.0'), ('NguoiBuocVai', 'buoc_vai', BUOC, 'huong_dung = "xuong"\nrieng = 0.6\nnhip = 5.0'), ('LinhGacCat', 'linh_thanh', LINH, 'huong_dung = "trai"\nrieng = 0.0')]
for ten, a_, (x, z), them in NGUOI: ext('Texture2D', f'res://canh/nguoi/{a_}.png', f'n_{a_}'); ext('Texture2D', f'res://canh/nguoi/{a_}_khoi.png', f'k_{a_}'); N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_nguoi"){NL}position = Vector3({x:g}, 0, {z:g}){NL}anh = ExtResource("n_{a_}"){NL}khoi = ExtResource("k_{a_}"){NL}{them}')
N_.append(f'[node name="LoiDan" type="Node" parent="."]{NL}script = ExtResource("s_dan"){NL}chu = "Hoàng Sa. Giữa bãi cát có một vòng cháy đen, gió thổi bao năm không xóa được."')
QUAI = [(x, z, 'cuop') for x, z in CUOP] + [(x, z, 'bo_cap') for x, z in CAP]
sua('script = ExtResource("cd")\n', 'script = ExtResource("cd")\ntha_rieng = PackedVector3Array(' + ', '.join(f'{x:g}, 0, {z:g}' for x, z, _ in QUAI) + ')\ntha_loai = PackedStringArray(' + ', '.join(f'"{t}"' for *_, t in QUAI) + f')\nhoi_sinh = 18.0\nvung_kieng = {V4([VONG])}\ncho_luc = Vector3({XE[0]}, 0, {XE[1]})\n')
# ---- cổng ----
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, x_, z_, w, d, kh in (('Nam', -8., 41.4, 11., 1.4, f'toi = "res://canh/hoa/cho_sa_mac/cho_sa_mac.tscn"{NL}cong_den = "Bac"{NL}vao = Vector3(0, 0, -4.4){NL}huong_vao = "len"'), ('Tay', -52.8, -1., 1.4, 8., f'toi = "res://canh/hoa/luc_chau/luc_chau.tscn"{NL}cong_den = "Dong"{NL}vao = Vector3(4.4, 0, 0){NL}huong_vao = "phai"'), ('Dong', 52.8, -11.8, 1.4, 9., f'toi = "res://canh/hoa/con_cat_hat/con_cat_hat.tscn"{NL}cong_den = "Tay"{NL}vao = Vector3(-4.4, 0, 0){NL}huong_vao = "trai"')):
    SR_.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 40, {d})'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_:g}, 0, {z_:g}){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{kh}'); N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 0.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR_) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.96, 0.80, 0.54, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.98, 0.83, 0.58, 1)'), ('light_color = Color(1, 0.92, 0.78, 1)', 'light_color = Color(1, 0.90, 0.78, 1)'), ('rotation_degrees = Vector3(-48, -35, 0)', 'rotation_degrees = Vector3(-46, 38, 0)'),
               ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 68.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 80.0'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.03'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\ncay_roi = PackedStringArray("khong_co")\nco_buom = false\n\n[node name="ChienDau"')): sua(a_, b_)
for k in ('co_kho_n', 'da_nho_b', 'van_vo', 'lau_n'): c = c.replace(f'mesh = ExtResource("m_{k}")' + NL, f'mesh = ExtResource("m_{k}")' + NL + 'cast_shadow = 0' + NL)
open(TEP, 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat; atlas', at.cur, 'ranh', len(RANH), 'tam giac', sum(len(MH[p[0]].v) // 3 for p in P))
from collections import Counter
print(sorted(((v * len(MH[k].v) // 3000, k, v) for k, v in Counter(p[0] for p in P).items()), reverse=True)[:12])
# ---- hai cọc vải đỏ đặt ngoài cổng bắc Chợ Sa Mạc, để hai map cùng một dấu đường ----
import re; _sh = re.search(r'\[ext_resource type="Shader"[^\n]*id="sh_vat"\]', c).group(0)
o_ = ['[gd_scene format=3]', NL.join([_sh, '[ext_resource type="Script" path="res://canh/co_vai.gd" id="cv"]', f'[ext_resource type="Texture2D" path="{RES}vai_do.png" id="tv"]', f'[ext_resource type="Texture2D" path="{RES}bang_mau.png" id="t"]', f'[ext_resource type="ArrayMesh" path="{RES}coc_vai_a.obj" id="a"]', f'[ext_resource type="ArrayMesh" path="{RES}coc_vai_c.obj" id="b"]']),
      f'[sub_resource type="ShaderMaterial" id="m"]{NL}shader = ExtResource("sh_vat"){NL}shader_parameter/anh = ExtResource("t"){NL}shader_parameter/nhan_vat = Vector3(0, 0, 0){NL}shader_parameter/ban_kinh = 0.0', f'[sub_resource type="BoxShape3D" id="h"]{NL}size = Vector3(0.55, 2.5, 0.55)', '[node name="CocVaiDo" type="Node3D"]']
for k_, x, z in (('a', -16.4, -35.4), ('b', -1.6, -36.6)): o_ += [f'[node name="Coc_{k_}" type="StaticBody3D" parent="."]{NL}position = Vector3({x}, 0, {z})', f'[node name="Hinh" type="MeshInstance3D" parent="Coc_{k_}"]{NL}material_override = SubResource("m"){NL}mesh = ExtResource("{k_}")', f'[node name="VaCham" type="CollisionShape3D" parent="Coc_{k_}"]{NL}position = Vector3(0, 1.25, 0){NL}shape = SubResource("h")']
o_.append(f'[node name="CoVai" type="MultiMeshInstance3D" parent="."]{NL}script = ExtResource("cv"){NL}cho = {COV([(-16.4, -35.4, "coc_vai_a", 1.0), (-1.6, -36.6, "coc_vai_c", 1.06)])}{NL}anh = ExtResource("tv"){NL}nhan_vat = NodePath("../../NhanVat")')
open(OUT + 'coc_dau_duong.tscn', 'w', encoding='utf8', newline='\n').write((NL + NL).join(o_) + NL)
