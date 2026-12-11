"""Xep lai cac vat the trong main.tscn.   python tools/xep_canh.py <thu-muc-project>
   Luu y: ghi de toan bo nhanh VatThe."""
import sys,re,random
G=sys.argv[1]; random.seed(7); P=[]
add=lambda k,x,z,q=0.:P.append((k,x,z,q))
cay=lambda x,z:add(random.choice(['thong','thong','phong','cay_co','cay_hoa']),x+random.uniform(-.5,.5),z+random.uniform(-.5,.5),random.uniform(-25,25))
add('lau',0,-7.4)
for s in(-1,1):
    add('nha',s*10.4,-7.6); add('nha_nho',s*16.6,-7.2); add('su_tu',s*4.4,-4.9)
    for z in(5,-2.5): add('den_da',s*5.2,z)
    add('cay_hoa',s*14,-4.4); 
    for z in(5.4,8): add('bui' if s>0 else 'hoa_do',s*9.4,z); add('hoa_do' if s>0 else 'bui',s*17.2,z-.8)
add('sap_hang',-7.6,-3.4,12); add('hang_vai',7.8,-3.2,-12)
add('dinh',12.8,9.5); add('cay_to',-14,9.5); add('phong',-10.4,10.4); add('phong',17.4,10.6); add('hoa_do',-13,-4.2); add('bui',12.9,-4)
for r,z in enumerate((-15,-17.6,-20.4,-23.5)):
    x=-29+r
    while x<30: cay(x,z); x+=3.1
for s in(-1,1):
    for x0 in(21.5,24.4,27.4):
        z=-11.5
        while z<20:
            if not(x0<23 and -4<z<4): cay(s*x0,z)
            z+=3.3
KH=dict(nha=(6.6,4.2,-2),nha_nho=(4.4,4.2,-2),lau=(12.6,7.4,-3.2),dinh=(4.4,4.4,-2.3),den_da=(.8,.8,0),su_tu=(1.3,1.1,0),sap_hang=(3,1.8,-.6),hang_vai=(3,1.5,-.6),thong=(.8,.8,0),phong=(.8,.8,0),cay_to=(1.4,1.4,0),cay_co=(1.4,1.4,0),cay_hoa=(.9,.9,0),bui=(1.1,.9,0),hoa_do=(1.5,.9,0))
s=open(G+'/main.tscn',encoding='utf8').read(); s=s[:s.index('[node name="VatThe"')]
i=s.index('[node '); dau,nut=s[:i],s[i:]
kho=re.split(r'\n(?=\[)',dau); bo=lambda b:re.search(r'id="(box_|mat_(?!nen|canh)|mesh_kh)',b) or (b.startswith('[ext_resource') and re.search(r'canh/(mo_hinh/|khoi/|vat_the)',b))
kho=[b.strip('\n') for b in kho if not bo(b)]
gd=kho[:1]; ext=[b for b in kho[1:] if b.startswith('[ext')]; sub=[b for b in kho[1:] if b.startswith('[sub')]
ext+=['[ext_resource type="Shader" path="res://canh/vat_the.gdshader" id="sh_vat"]','[ext_resource type="Texture2D" path="res://canh/mo_hinh/bang_mau.png" id="bang_mau"]']+[f'[ext_resource type="ArrayMesh" path="res://canh/mo_hinh/{k}.obj" id="m_{k}"]' for k in KH]
sub+=['[sub_resource type="ShaderMaterial" id="mat_khoi"]\nshader = ExtResource("sh_vat")\nshader_parameter/anh = ExtResource("bang_mau")\nshader_parameter/nhan_vat = Vector3(0, 0, 0)\nshader_parameter/ban_kinh = 1.9']+[f'[sub_resource type="BoxShape3D" id="box_{k}"]\nsize = Vector3({w}, 2, {d})' for k,(w,d,_) in KH.items()]
o=[nut.strip('\n'),'[node name="VatThe" type="Node3D" parent="."]']
for j,(k,x,z,q) in enumerate(P):
    n=f'{k}_{j:03d}'; a=f'VatThe/{n}'
    o.append(f'[node name="{n}" type="StaticBody3D" parent="VatThe"]\nposition = Vector3({x:.2f}, 0, {z:.2f})'+(f'\nrotation_degrees = Vector3(0, {q:.0f}, 0)' if q else ''))
    o.append(f'[node name="Hinh" type="MeshInstance3D" parent="{a}"]\nmaterial_override = SubResource("mat_khoi")\nmesh = ExtResource("m_{k}")')
    o.append(f'[node name="VaCham" type="CollisionShape3D" parent="{a}"]\nposition = Vector3(0, 1, {KH[k][2]})\nshape = SubResource("box_{k}")')
    if k=='den_da': o.append(f'[node name="Den" type="OmniLight3D" parent="{a}"]\nposition = Vector3(0, 1.3, 0.6)\nlight_color = Color(1, 0.7, 0.35, 1)\nlight_energy = 0.8\nomni_range = 3.5')
open(G+'/main.tscn','w',encoding='utf8',newline='\n').write('\n\n'.join(['\n'.join(gd),'\n'.join(ext),'\n\n'.join(sub)]+o)+'\n'); print(len(P),'vat the')
