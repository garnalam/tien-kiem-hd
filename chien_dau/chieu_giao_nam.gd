extends "res://chien_dau/chieu_vai_chung.gd"
## Một lần ra chiêu 1-5 của giáo nam (Hàn Liệt, Kim), bản làm lại duyệt 25/12. tools/ghep_giao_nam.py ghi sẵn từng nhịp 0,03 giây (chien_dau/giao_nam_hu<n>.gd).
## 1 Long Thương Xuyên Vân: ghìm thương rồi đâm một nhát thật dài, mũi thương sáng xuyên vòng mây. 2 Bách Điểm Thương Ảnh: dộng cán, tám cây thương mọc hai bên, ba nhịp đâm cả hàng, nhịp cuối phóng loạt.
## 3 Hoành Tảo Thiên Quân: hai nhát quét thấp, giơ thương lấy đà rồi nhảy quét một vòng, thương kéo lá cờ trận thêu rồng. 4 Thiên Thương Trụy: giơ thương hứng sét trên không rồi cắm thẳng xuống.
## 5 Kim Long Phá Thiên: vung thương thắp vòng đuốc, lửa xoáy thành rồng vàng quấn quanh, xông vào cùng đầu rồng.

const KHUNG := preload("res://chien_dau/kim_giao_kn.gd").CHIEU
const HU := [preload("res://chien_dau/giao_nam_hu1.gd"), preload("res://chien_dau/giao_nam_hu2.gd"), preload("res://chien_dau/giao_nam_hu3.gd"),
	preload("res://chien_dau/giao_nam_hu4.gd"), preload("res://chien_dau/giao_nam_hu5.gd")]
const TAM := ["kn_gnam1_0", "kn_gnam2_0", "kn_gnam2_1", "kn_gnam3_0", "kn_gnam4_0", "kn_gnam4_1", "kn_gnam5_0", "kn_gnam5_1"]      # giữ sẵn trong bộ nhớ
const TRANG_VANG := Color(1.0, 0.88, 0.66)


func _init() -> void:
	bang = KHUNG
	ds_hu = HU
	ten_tam = "kn_gnam"
	mau_sang = TRANG_VANG
	cham = []
	for h: GDScript in HU:
		cham.append(h.CHAM)
	nghi = [0.5, 0.55, 0.55, 0.55, 0.6]
	dai_tong = [4.0, 4.5, 4.0, 4.0, 4.6]
	vao_the = [0.2, 0.4, 0.36, 0.4, 0.45]
	tam_bat = [4.6, 4.6, 4.4, 4.6, 5.0]
	lech_giu = [0.5, 0.5, 0.5, 0.4, 0.4]
