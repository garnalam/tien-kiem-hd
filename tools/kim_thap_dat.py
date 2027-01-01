"""Đặt vật, va chạm, đèn, người và cổng cho ba tầng Tháp Thiết Vệ (chạy từ kim_thap.py)."""
from ban_do import viet_canh
for f in os.listdir(OUT): f.endswith(('.obj', '.obj.import')) and f.split('.')[0] not in MH and os.remove(OUT + f)
for k, m in MH.items(): m.save(OUT + f'{k}.obj')
at.im.save(OUT + 'bang_mau.png'); mesh = {k: RES + f'{k}.obj' for k in MH}; TEN = {1: 'thap_thiet_ve', 2: 'thap_thiet_ve_2', 3: 'thap_thiet_ve_3'}
LON = [k for k in MH if k.startswith(('tuong', 'cua', 'thang', 'buc', 'be_'))]; VL = {'mat_tl': (RES + 'bang_mau.png', [k for k in MH if k not in LON]), 'mat_lon': (RES + 'bang_mau.png', LON)}
HV = dict(gia_thuong=[(3.9, 1.1, 0, 0)], hom=[(2.0, 1.7, 0, 0)], thung_tron=[(1.5, 1.4, 0, 0)], cuon_thung=[(1.4, 1.2, 0, 0)], den_da=[(1.1, 1.1, 0, 0)], chau_vang=[(2.4, 2.4, 0, 0)], gia_giap=[(7.0, 2.8, 0, -.2)])
v3 = lambda x, y, z: f'Vector3({x:.2f}, {y:.2f}, {z:.2f})'
CO_QUAI = 'thap_thiet_ve' in open(os.path.join(here, 'vung_quai.py'), encoding='utf8').read()
def tang(t):
    P = []; add = lambda k, x, z, y=0., q=0.: P.append((k, x, y, z, q)); ER, SR, N_ = [], [], []
    def ext(ty, p, i): ER.append(f'[ext_resource type="{ty}" path="{p}" id="{i}"]'); return i
    def nut(ten, loai_, cha='.', **kw): N_.append(f'[node name="{ten}" type="{loai_}" parent="{cha}"]' + ''.join(f'{NL}{k} = {v}' for k, v in kw.items()))
    # ---- vật ----
    [add(k, 0, 0) for k in ('tuong_tay', 'tuong_dong', 'tuong_nam', 'cua_nam', 'tuong_bac' if t < 3 else 'tuong_bac_3')]
    if t < 3: add('thang', XS, ZS0); add('den_da', XS - RS - .75, ZS0 + .3); add('den_da', XS + RS + .75, ZS0 + .3); [add('gia_thuong', x, ZB + 1.1) for x in (-19.2, -1.9 if t == 1 else -2.4, 15.8)]
    if t == 1: add('buc', -11, ZB + 4.5); [add('gia_thuong', s * 19.0, 12.9) for s in (-1, 1)]; [add(k, x, z) for k, x, z in (('hom', -23.3, -6.0), ('thung_tron', -23.5, 2.6), ('hom', 23.3, -6.2), ('hom', 23.4, 3.2), ('thung_tron', 23.6, -.4), ('cuon_thung', -23.6, 8.6), ('thung_tron', -13.2, 13.2), ('hom', 12.6, 13.1), ('thung_tron', 20.6, -11.4))]
    if t == 2: add('gia_giap', -11, ZB + 1.7); [add(k, x, z) for k, x, z in (('hom', -20.8, 13.0), ('hom', -18.5, 13.2), ('thung_tron', 20.9, 12.9), ('cuon_thung', 18.9, 13.2), ('hom', 20.6, -11.3))]
    if t == 3: add('be_tho', 0, ZB + 4.5); [add('gia_thuong', s * 19.0, ZB + 1.1) for s in (-1, 1)]; [add('chau_vang', s * 14.6, z) for s in (-1, 1) for z in (-5, 8)]; [add('gia_thuong', s * 13.6, ZB + 1.1) for s in (-1, 1)]; [add(k, x, z) for k, x, z in (('hom', -20.6, 13.0), ('thung_tron', 20.8, 13.0))]
    SP = (0, 16.4); TEP = OUT + TEN[t] + '.tscn'
    n = viet_canh(G, 'ThapThietVe' + ('' if t == 1 else str(t)), RES + f'nen_{t}.png', W0, ZD - ZT, spawn=SP, gioi_min=(-24.2, -16.8), gioi_max=(24.2, 19.6), quai=CO_QUAI, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=VL, hop_va_cham=HV, den=(), out=TEP)
    c = open(TEP, encoding='utf8').read()
    def sua(a_, b_, n_=1):
        nonlocal c
        assert a_ in c, a_; c = c.replace(a_, b_, n_)
    for s_, i_ in (('nguoi_cho', 's_nguoi'), ('cong_canh', 's_cong'), ('lua_chay', 's_lua'), ('mat_cao', 's_cao'), ('do_hoa_nhe', 's_nhe'), ('loi_dan', 's_dan')): ext('Script', f'res://canh/{s_}.gd', i_)
    i_ = c.index('id="mat_lon"'); j_ = c.index('ban_kinh = 1.9', i_); c = c[:j_] + 'ban_kinh = 2.6' + c[j_ + 14:]
    sua('[node name="MatDat" type="MeshInstance3D" parent="."]' + NL, f'[node name="MatDat" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, 0, {(ZT + ZD) / 2:g}){NL}')
    r2 = lambda x0, x1, z0, z1: f'Rect2({x0:g}, {z0:g}, {x1 - x0:g}, {z1 - z0:g})'
    if t < 3: nut('CaoThang', 'Node3D', script='ExtResource("s_cao")', mat=r2(XS - RS, XS + RS, ZS1 - 3, ZS1), cao=f'{HS:g}', bac=f'Array[Rect2]([{r2(XS - RS, XS + RS, ZS1, ZS0)}])', phia_thap='PackedStringArray("nam")')
    # ---- ranh va chạm ----
    RANH = []; R2 = lambda x0, x1, z0, z1: RANH.append((abs(x1 - x0), z1 - z0, (x0 + x1) / 2, (z0 + z1) / 2))
    if t < 3: R2(-30, XS - RS + .1, -17, ZB + .6); R2(XS + RS - .1, 30, -17, ZB + .6); [R2(XS + s * (RS - .15), XS + s * (RS + .5), ZS1 - 3, ZS0) for s in (-1, 1)]; R2(0, 16, -21, ZS1 - .6)
    else: R2(-30, 30, -17, ZB + .6)
    for s in (-1, 1): R2(s * XH, s * 30, -17, Z0 + .2); R2(s * (XR - .1), s * 30, Z0, Z1); R2(s * XH, s * 30, Z1 - .1, 17); R2(s * 2.95, s * 30, ZN - .35, 17); R2(s * 2.7, s * 3.5, ZN - 2.8, ZN + .2); R2(s * 2.8, s * 8, 17, 22); [R2(s * (XR - .7), s * 26, z - .8, z + .9) for z in (-7.4, 1.6, 9.2)]
    if t == 1: R2(-16.2, -5.8, ZB, ZB + 4.7); R2(-12.8, -9.2, ZB, ZB + 6.1)
    if t == 3: R2(-8.8, 8.8, ZB, ZB + 4.7); R2(-1.8, 1.8, ZB, ZB + 6.1)
    nut('Ranh', 'StaticBody3D')
    for i, (w, d, x, z) in enumerate(RANH): SR.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, 40, {d:.2f})'); nut(f'Ranh{i}', 'CollisionShape3D', 'Ranh', position=v3(x, 4, z), shape=f'SubResource("ranh_{i}")')
    # ---- đèn, lửa ----
    def den(ten, x, y, z, e, r, mau='Color(1, 0.74, 0.42, 1)'): nut(ten, 'OmniLight3D', position=v3(x, y, z), light_color=mau, light_energy=e, omni_range=r, distance_fade_enabled='true', distance_fade_begin=90.0, distance_fade_length=8.0)
    for s in (-1, 1):
        for j, z in enumerate((-3, 6)): den(f'DenTuong{(s + 1) // 2}{j}', s * 23.4, 2.6, z, 2.6, 8.0)
        den(f'DenCua{(s + 1) // 2}', s * 4.1, 3.9, ZN + .2, 2.2, 7.0)
    if t < 3: [den(f'DenThang{i}', XS + s * 3.75, 2.6, ZS0 + 1.4, 2.4, 7.5) for i, s in enumerate((-1, 1))]; den('DenDinhThang', XS, HS + 2.2, ZS1 + .4, 2.6, 7.0, 'Color(1, 0.84, 0.58, 1)')
    if t == 1: [den(f'DenBuc{i}', -11 + s * 4.2, 3.2, -10.2, 2.0, 6.4) for i, s in enumerate((-1, 1))]
    if t == 2: [den(f'DenGiap{i}', -11 + s * 2.8, 2.4, -9.9, 1.8, 6.0) for i, s in enumerate((-1, 1))]
    if t == 3:
        for i, (s, z) in enumerate(((-1, -5), (1, -5), (-1, 8), (1, 8))): nut(f'LuaVang{i}', 'Node3D', position=v3(s * 14.6, YCV - .1, z + .1), script='ExtResource("s_lua")', co=2.0, nang_den=4.0, tam_den=11.0, lua_cam='true')
        [den(f'DenTho{i}', x, 3.4, -9.4, 2.0, 7.0) for i, x in enumerate((-7.6, 0, 7.6))]
    [den(f'AnhTuyet{i}', x, 4.6, ZB + 1.6, 1.0, 6.0, 'Color(0.62, 0.78, 1, 1)') for i, x in enumerate((-19.4, 19.6))]
    # ---- người ----
    X = 'huong_dung = "xuong"'; NGUOI = {1: [('GiaoDauThap', 'giao_dau', -7.0, -6.9, X + f'{NL}rieng = 0.4'), ('LinhCuaThap', 'linh_gac_gia', 6.2, 12.7, f'rieng = 0.3{NL}nhip = 6.0')], 2: [('LinhGayTay', 'linh_ngoi', -8.2, 11.4, 'rieng = 0.4')], 3: [('LaoGiuThuong', 'lao_giu_dien', -4.0, -6.8, X)]}[t]
    for a_ in dict.fromkeys(n_[1] for n_ in NGUOI): ext('Texture2D', f'res://canh/nguoi/{a_}.png', f'n_{a_}'); ext('Texture2D', f'res://canh/nguoi/{a_}_khoi.png', f'k_{a_}')
    for ten, a_, x, z, them in NGUOI: N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}position = {v3(x, 0, z)}{NL}script = ExtResource("s_nguoi"){NL}anh = ExtResource("n_{a_}"){NL}khoi = ExtResource("k_{a_}"){NL}{them}')
    nut('ChanNguoi', 'StaticBody3D'); SR.append(f'[sub_resource type="BoxShape3D" id="hop_nguoi"]{NL}size = Vector3(0.7, 2, 0.5)'); [nut(f'C{ten}', 'CollisionShape3D', 'ChanNguoi', position=v3(x, 1, z), shape='SubResource("hop_nguoi")') for ten, a_, x, z, them in NGUOI]
    nut('LoiDan', 'Node', script='ExtResource("s_dan")', chu={1: '"Tháp Thiết Vệ, tầng một. Hình nhân đứng hai bên, đi giữa sàn gỗ thì yên."', 2: '"Tầng hai: giữ hàng. Áo giáp hai bên đâm cùng một nhịp."', 3: '"Tầng ba. Bộ giáp lớn giữ sàn, bước lên sàn gỗ là nó dậy."'}[t])
    # ---- cổng ----
    toi_ = lambda tep, cong, vao, huong: f'toi = "res://canh/kim/{tep}.tscn"{NL}cong_den = "{cong}"{NL}vao = {vao}{NL}huong_vao = "{huong}"'; TT_ = 'thap_thiet_ve/thap_thiet_ve'
    CONG = [('Nam', 0, 0, 19.0, (6.0, 1.4), toi_('doanh_trai/doanh_trai' if t == 1 else TT_ + ('' if t == 2 else '_2'), 'Dong' if t == 1 else 'Bac', 'Vector3(0, 0, -3)', 'len'))]
    if t < 3: CONG.append(('Bac', XS, 4.0, -15.9, (6.0, 1.2), toi_(TT_ + f'_{t + 1}', 'Nam', 'Vector3(0, 0, 3)', 'xuong')))
    nut('Cong', 'Node3D')
    for t_, x_, y_, z_, (w, d), them in CONG:
        SR.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 3, {d})'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = {v3(x_, y_, z_)}{NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{them}'); nut('Vung', 'CollisionShape3D', f'Cong/{t_}', position='Vector3(0, 1.5, 0)', shape=f'SubResource("hop_cong_{t_}")')
    nut('DoHoaNhe', 'Node', script='ExtResource("s_nhe")')
    c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
    for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.035, 0.032, 0.05, 1)'), ('ambient_light_color = Color(0.66, 0.72, 0.9, 1)', 'ambient_light_color = Color(0.80, 0.77, 0.84, 1)'), ('ambient_light_energy = 0.42', 'ambient_light_energy = 0.56'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.06, 0.055, 0.09, 1)'),
                   ('light_color = Color(1, 0.92, 0.78, 1)' + NL + 'light_energy = 0.8', 'light_color = Color(0.96, 0.94, 1.0, 1)' + NL + 'light_energy = 0.62'), ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 66.0'), ('adjustment_saturation = 1.1', 'adjustment_saturation = 1.04'), ('script = ExtResource("mq")' + NL, 'script = ExtResource("mq")' + NL + 'mep_x = Vector2(-11, 11)' + NL), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.02'),
                   ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\ncay_roi = PackedStringArray("khong_co")\nco_buom = false\nco_tia = false\nmau_hat = Color(1, 0.86, 0.6, 0.45)\n\n[node name="ChienDau"')): sua(a_, b_)
    open(TEP, 'w', encoding='utf8', newline='\n').write(c); print('tang', t, n, 'vat,', len(RANH), 'ranh,', len(NGUOI), 'nguoi')
for t_ in (1, 2, 3): tang(t_)
print('atlas', at.cur, 'tam giac', sum(len(m.v) // 3 for m in MH.values()))
# ---- cửa nam tầng một mở ra sân tuyết ở Doanh Trại ----
import runpy; runpy.run_path(os.path.join(here, 'kim_thap_cua.py'), run_name='__main__')
