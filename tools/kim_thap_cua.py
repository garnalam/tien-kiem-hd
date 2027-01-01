"""Cửa nam tầng một Tháp Thiết Vệ mở ra đúng cái sân tuyết ở Doanh Trại (tools/kim_doanh_trai_thap.py), thay cho mặt tường thả xuống hố đen (31/12/2026).
   py -X utf8 tools/kim_thap_cua.py [thư mục project]      (kim_thap_dat.py cũng tự gọi sau khi dựng lại ba tầng)
   Dựng canh/kim/thap_thiet_ve/cua_dat.obj + bang_mau_cua.png, rồi sửa thap_thiet_ve.tscn (chỉ tầng một). Chạy lại nhiều lần được."""
import os, sys
here = os.path.dirname(os.path.abspath(__file__)); _dt = open(os.path.join(here, 'kim_doanh_trai_thap.py'), encoding='utf8').read()
_ma = _dt[_dt.index('import os, sys'):_dt.index('# ======================== kích thước')].replace('__file__', repr(os.path.abspath(__file__))); exec(_ma, globals())      # chất liệu, đèn, cờ: y như ngoài sân
exec(_dt[_dt.index('def tuong_thap('):_dt.index('XR_ = 31.2')], globals())
OUT = G + '/canh/kim/thap_thiet_ve/'; RES = 'res://canh/kim/thap_thiet_ve/'; CANH = OUT + 'thap_thiet_ve.tscn'
XH, ZN, HN = 22.6, 14.4, 1.0                                                           # như kim_thap.py: nửa rộng tường nam, mép trong, cao
ZM = ZN + 2.0                                                                          # mặt ngoài tường nam = mặt trước tháp ở Doanh Trại (x 40, z -4)
m = M(at)

# ---- nền ngoài cửa: cắt đúng khoảnh nền Doanh Trại trước tháp, lát sân, sáng ban ngày ----
RX_, SAU_ = 40.0, 26.0; W_, H_ = round(2 * RX_ / U), round(SAU_ / U); yy, xx = np.mgrid[0:H_, 0:W_]; X = (xx + .5) * U - RX_; Z = (yy + .5) * U
a = np.tile(TUY, (H_ // TUY.shape[0] + 1, W_ // TUY.shape[1] + 1, 1))[:H_, :W_].astype(float); nen = np.array(Image.open(G + '/canh/kim/doanh_trai/nen.png').convert('RGB')).astype(float)
cx, cz = round((40 + 52) / U), round((-4 + 40) / U); x0 = cx - W_ // 2; w_ = min(W_, nen.shape[1] - x0); a[:, :w_] = nen[cz:cz + H_, x0:x0 + w_]
def lat(vung, tex, k=(1, 1, 1)):
    t = np.array(tex.convert('RGB')).astype(float) * k; a[vung] = np.tile(t, (H_ // t.shape[0] + 1, W_ // t.shape[1] + 1, 1))[:H_, :W_][vung]
san = (np.abs(X) < 6.2) & (Z < 5.4); lat(san, SAN_D); lat(san & (np.abs(X) < 1.7), SAN_D, (1.12, 1.1, 1.08))
lat(((np.abs(np.abs(X) - 1.8) < .1) & (Z > 1.4) & (Z < 5.4)) | ((np.abs(X) < 6.2) & (np.abs(Z - 5.4) < .12)), TD_S)
bong = np.clip(1 - Z / 1.6, 0, 1) * (np.abs(X) > 3.2); a *= (1 - .34 * np.round(bong * 5) / 5)[..., None]                    # bóng chân tường
a = a * (1.16, 1.15, 1.16)                    # đèn trong tháp dịu hơn ngoài trời nên nâng nền lên cho ra nắng tuyết
nen_ = Image.fromarray(a.clip(0, 255).astype(np.uint8)).convert('RGBA'); Y_ = .012
_qa(m, nen_, (-RX_, Y_, ZM + SAU_), (RX_, Y_, ZM + SAU_), (RX_, Y_, ZM), (-RX_, Y_, ZM), (0, 1, 0))
tuyet_ = Image.fromarray((TUY * (1.16, 1.15, 1.16)).clip(0, 255).astype(np.uint8)).convert('RGBA')
for s in (-1, 1): x0, x1 = sorted((s * 25.6, s * 54)); _qa(m, lat2(tuyet_, (x1 - x0) / U, (ZM + 34) / U), (x0, Y_, ZM), (x1, Y_, ZM), (x1, Y_, -34), (x0, Y_, -34), (0, 1, 0))      # tuyết hai bên hông tháp, khỏi lộ khoảng đen
_qa(m, lat2(toi(SAN_D, (1.04, 1.02, 1.04)), 6.4 / U, (ZM - 14.45) / U), (-3.2, Y_, ZM), (3.2, Y_, ZM), (3.2, Y_, 14.45), (-3.2, Y_, 14.45), (0, 1, 0)); hop6(m, -3.2, 3.2, 0, .06, ZM + .10, ZM - .16, VANG_T)

# ---- tường nam cắt ngang thấp cho khỏi che sàn: mặt cắt phẳng, không có răng tường như trên thành ----
for s in (-1, 1):
    x0, x1 = sorted((s * 4.9, s * XH)); hop6(m, x0, x1, 0, HN, ZM, ZN, TDEN, TD_T); hop6(m, x0, x1, 0, .34, ZM + .20, ZM - .1, TD_S); tuyet_phu(m, x0, x1, ZM + .24, ZM - .02, .34, .12)
    for z0, z1 in ((ZM + .06, ZM - .26), (ZN + .26, ZN - .06)): hop6(m, x0, x1, HN, HN + .14, z0, z1, TD_S)
    for x in (11, 17): hop6(m, s * x - .42, s * x + .42, 0, HN + .14, ZM + .42, ZM - .1, TDEN, TD_S)
    # ---- trụ cửa, đèn, cánh gỗ mở vào trong: như cũ ----
    x = s * 4.1; hop6(m, x - .95, x + .95, 0, 3.0, ZN + 2.3, ZN - .2, TDEN); hop6(m, x - 1.08, x + 1.08, 0, .7, ZN + 2.45, ZN - .34, TD_S); hop6(m, x - 1.1, x + 1.1, 3.0, 3.35, ZN + 2.46, ZN - .36, TD_S); [hop6(m, x - 1.0, x + 1.0, y, y + .26, ZN + 2.36, ZN - .26, VANG) for y in (.9, 2.5)]; long_den(m, x, 3.35, ZN + 1.1, .34)
    q = lambda z_: (s * (3.15 - .25 * (ZN - z_)), z_); (xa, za), (xb, zb) = q(ZN + .1), q(ZN - 2.7)
    thanh(m, (xa, 1.25, za), (xb, 1.25, zb), .22, 2.4, GOD); [thanh(m, (xa, y, za), (xb, y, zb), .30, .16, VANG_T) for y in (.45, 1.25, 2.1)]; thanh(m, (xa, 2.5, za), (xb, 2.5, zb), .30, .14, VANG); hop6(m, xb - .16, xb + .16, 0, 2.6, zb + .14, zb - .14, VANG_T)
# ---- tường thấp ôm sân và ba trụ đèn: cùng chỗ với ngoài Doanh Trại ----
tuong_thap(-8.8, -6.5, ZM + 3.38, ZM + 2.82); tuong_thap(-6.48, -5.92, ZM + 2.8, ZM + .1); tru_den(-6.2, ZM + 3.1); tuong_thap(5.92, 6.48, ZM + 9.8, ZM + .1); tru_den(6.2, ZM + 3.1); tru_den(6.2, ZM + 10.0)
m.save(OUT + 'cua_dat.obj'); at.im.save(OUT + 'bang_mau_cua.png'); print('cua_dat:', len(m.v) // 3, 'tam giac, atlas', at.cur)

# ======================== sửa cảnh tầng một ========================
c = open(CANH, encoding='utf8').read()
if 'name="CuaDat"' in c: print('canh da co cua moi, chi dung lai khoi'); raise SystemExit
exec(_dt[_dt.index('def nut(ten)'):_dt.index('VAT = [')], globals())
for k in ('tuong_nam', 'cua_nam'):
    ds = re.findall(r'\[node name="(' + k + r'_\d+)"', c); assert len(ds) == 1, (k, ds); bo_vat(ds[0]); c, n_ = re.subn(r'\[ext_resource type="ArrayMesh"[^\n]*id="m_' + k + r'"\]\n', '', c); assert n_ == 1, k
thay('id="tex_mat_lon"]', f'id="tex_mat_lon"]{NL}[ext_resource type="ArrayMesh" path="{RES}cua_dat.obj" id="m_cua_dat"]{NL}[ext_resource type="Texture2D" path="{RES}bang_mau_cua.png" id="tex_mat_cua"]')
i, j = nut('[sub_resource type="ShaderMaterial" id="mat_lon"]'); c = c[:j] + c[i:j].replace('mat_lon', 'mat_cua') + c[j:]; thay('SubResource("mat_lon")]\n', 'SubResource("mat_lon"), SubResource("mat_cua")]\n')
N_ = [f'[node name="CuaDat" type="MeshInstance3D" parent="."]{NL}material_override = SubResource("mat_cua"){NL}mesh = ExtResource("m_cua_dat")']
N_ += [f'[node name="{t}" type="OmniLight3D" parent="."]{NL}position = Vector3({x:.2f}, {y:.2f}, {z:.2f}){NL}light_color = Color(1, 0.74, 0.42, 1){NL}light_energy = 1.4{NL}omni_range = 5.5' for t, x, y, z in (('DenSanTay', -6.2, 2.7, ZM + 3.6), ('DenSanDong', 6.2, 2.7, ZM + 3.6))]
# ---- rào nam, đá, bụi: khối của Doanh Trại, đúng chỗ như ngoài đó (chỉ đồ thấp, cây cao sẽ che mất sàn tháp) ----
DT = 'res://canh/kim/doanh_trai/'; DO_DT = [('rao_81', -4.75, 10.1), ('rao_81', 3.35, 10.1), ('rao_81', -12.85, 10.1), ('bui_tuyet', 8.6, 5.2), ('da_nho', 11.6, 3.4), ('da_nho', 9.4, 9.6), ('bui_tuyet', 14.8, 7.4), ('da_nho', 19.0, 4.2), ('bui_tuyet', 20.6, 9.0)]
thay('id="tex_mat_cua"]', 'id="tex_mat_cua"]' + ''.join(f'{NL}[ext_resource type="ArrayMesh" path="{DT}{k}.obj" id="dt_{k}"]' for k in dict.fromkeys(d[0] for d in DO_DT)) + f'{NL}[ext_resource type="Texture2D" path="{DT}bang_mau.png" id="tex_mat_dt"]')
i, j = nut('[sub_resource type="ShaderMaterial" id="mat_cua"]'); c = c[:j] + c[i:j].replace('mat_cua', 'mat_dt') + c[j:]; thay('SubResource("mat_cua")]\n', 'SubResource("mat_cua"), SubResource("mat_dt")]\n')
N_ += [f'[node name="NgoaiSan{q}" type="MeshInstance3D" parent="."]{NL}position = Vector3({x:.2f}, 0, {ZM + z:.2f}){NL}material_override = SubResource("mat_dt"){NL}mesh = ExtResource("dt_{k}")' for q, (k, x, z) in enumerate(DO_DT)]
for q in (0, 1): c, n_ = re.subn(r'(\[node name="DenCua' + str(q) + r'"[^\n]*\nposition = Vector3\([^,]*, [^,]*, )[^)]*', r'\g<1>17.10', c); assert n_ == 1      # đèn cửa ra trước lồng đèn cho mặt đèn sáng
i = c.index('[node name="Cong" type="Node3D" parent="."]'); c = c[:i] + (NL + NL).join(N_) + NL + NL + c[i:]
# ---- cổng ngay bậc cửa; tới nơi thì đứng hẳn trong cửa ----
i, j = nut('[node name="Nam" type="Area3D" parent="Cong"]'); g = c[i:j]; g = re.sub(r'position = .*', 'position = Vector3(0.00, 0.00, 17.60)', g); g = re.sub(r'vao = Vector3.*', 'vao = Vector3(0, 0, -4.2)', g); c = c[:i] + g + c[j:]
c, n_ = re.subn(r'(\[node name="NhanVat"[^\n]*\nposition = )Vector3\([^)]*\)', r'\1Vector3(0, 0, 13.4)', c); assert n_ == 1
c, n_ = re.subn(r'(\[node name="MayQuay"[^\n]*\nposition = )Vector3\([^)]*\)', r'\1Vector3(0, 20.4, 43.6)', c); assert n_ == 1
open(CANH, 'w', encoding='utf8', newline='\n').write(c); print('da doi cua nam tang mot')
