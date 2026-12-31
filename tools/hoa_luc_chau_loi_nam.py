"""Đầu nam Ốc đảo Lục Châu nối với Ốc Đảo trấn: trồng cây vàng, bụi hồng, lau của trấn dọc đường và mương (31/12/2026).
   py -X utf8 tools/hoa_luc_chau_loi_nam.py      (chạy lại sau mỗi lần dựng lại Lục Châu hoặc trấn; chạy nhiều lần được)
   Đầu bên kia là lối bắc của trấn (tools/hoa_oc_dao_tran.py): cùng tường, trụ, cờ phượng, mương chạy bên đông đường."""
import os, re
G = os.path.dirname(os.path.dirname(os.path.abspath(__file__))).replace('\\', '/'); T = G + '/canh/hoa/luc_chau/luc_chau.tscn'; TR = 'res://canh/hoa/oc_dao_tran/'; NL = '\n'
CAY = [('ho_duong_g', -14.6, 39.4), ('ho_duong', -20.4, 41.6), ('ho_duong_g', 16.4, 39.6), ('ho_duong', 22.4, 42.0), ('lieu_do', -9.6, 37.6), ('lieu_do', -12.8, 36.0), ('lieu_do', 11.8, 37.4), ('lieu_do', 15.4, 35.8),
       ('lau_n', 6.4, 28.4), ('lau_n', 6.5, 31.0), ('lau_n', 6.4, 34.6), ('lau_n', 6.5, 37.0), ('lau_n', 6.4, 40.0), ('lau_n', -5.0, 35.4), ('lau_n', -4.9, 39.0)]
s = open(T, encoding='utf8').read()
s = re.sub(r'\[ext_resource [^\n]*id="tr_[^\n]*\n', '', s); s = re.sub(r'\[sub_resource type="ShaderMaterial" id="mat_tran"\]\n(?:[^\n]+\n)*\n', '', s); s = re.sub(r'\[node name="(?:LoiNam|Tran_\w+)"[^\n]*\n(?:[^\n]+\n)*\n', '', s); s = s.replace(', SubResource("mat_tran")', '')
k = sorted({c[0] for c in CAY}); ext = ''.join(f'[ext_resource type="ArrayMesh" path="{TR}{m}.obj" id="tr_{m}"]{NL}' for m in k) + f'[ext_resource type="Texture2D" path="{TR}bang_mau.png" id="tr_anh"]{NL}'
i = s.index('[ext_resource'); s = s[:i] + ext + s[i:]
i = s.index('[sub_resource'); s = s[:i] + f'[sub_resource type="ShaderMaterial" id="mat_tran"]{NL}shader = ExtResource("sh_vat"){NL}shader_parameter/anh = ExtResource("tr_anh"){NL}shader_parameter/nhan_vat = Vector3(0, 0, 0){NL}shader_parameter/ban_kinh = 3.4{NL}{NL}' + s[i:]
s, n = re.subn(r'(vat_lieu_phu = \[[^\]]*)\]', r'\1, SubResource("mat_tran")]', s, count=1); assert n == 1
nut = f'[node name="LoiNam" type="Node3D" parent="."]{NL}{NL}' + ''.join(f'[node name="Tran_{m}_{j}" type="MeshInstance3D" parent="LoiNam"]{NL}position = Vector3({x}, 0, {z}){NL}material_override = SubResource("mat_tran"){NL}mesh = ExtResource("tr_{m}"){NL}{NL}' for j, (m, x, z) in enumerate(CAY))
i = s.index('[node name="Cong" '); s = s[:i] + nut + s[i:]
m_ = re.match(r'\[gd_scene load_steps=\d+', s)
open(T, 'w', encoding='utf8', newline='\n').write(s); print('xong', len(CAY), 'cay o dau nam Luc Chau')
