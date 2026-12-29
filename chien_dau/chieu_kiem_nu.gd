extends "res://chien_dau/chieu_vai_chung.gd"
## Một lần ra chiêu 1-5 của kiếm nữ (Yến Sương, Kim), bản làm lại duyệt 25/12. tools/ghep_kiem_nu.py ghi sẵn từng nhịp 0,03 giây (chien_dau/kiem_nu_hu<n>.gd).
## 1 Kim Quang Nhất Thiểm: đâm lướt tới, chém hất lên không, bổ nhào cùng con én khổng lồ. 2 Ngũ Hoàn Kiếm Vũ: múa kiếm vẽ năm vòng vàng, lao xuyên cả năm, vòng vỡ.
## 3 Kiếm Khí Trảm: vừa lùi vừa chém treo ba lưỡi trăng chặn đường, hút về kiếm rồi bật ra một nhát khổng lồ. 4 Ngự Kiếm Phi Tiên: phóng kiếm buộc lụa, chạy vòng lái kiếm quấn địch, giật lụa.
## 5 Vạn Kiếm Quy Tông: hoa sen kiếm nhốt địch, chém ba lượt trên không, sen nổ thành vạn kiếm.

const KHUNG := preload("res://chien_dau/kim_kiem_kn.gd").CHIEU
const HU := [preload("res://chien_dau/kiem_nu_hu1.gd"), preload("res://chien_dau/kiem_nu_hu2.gd"), preload("res://chien_dau/kiem_nu_hu3.gd"),
	preload("res://chien_dau/kiem_nu_hu4.gd"), preload("res://chien_dau/kiem_nu_hu5.gd")]
const TAM := ["kn_knu1_0", "kn_knu2_0", "kn_knu2_1", "kn_knu3_0", "kn_knu4_0", "kn_knu5_0", "kn_knu5_1"]      # giữ sẵn trong bộ nhớ
const TIM_VANG := Color(1.0, 0.86, 0.72)


func _init() -> void:
	bang = KHUNG
	ds_hu = HU
	ten_tam = "kn_knu"
	mau_sang = TIM_VANG
	cham = []
	for h: GDScript in HU:
		cham.append(h.CHAM)
	nghi = [0.5, 0.55, 0.55, 0.55, 0.6]
	dai_tong = [4.0, 4.0, 4.0, 4.0, 4.0]
	vao_the = [0.42, 0.34, 0.24, 0.3, 0.3]
	tam_bat = [4.6, 4.6, 4.4, 4.6, 5.0]
	lech_giu = [0.5, 0.5, 0.5, 0.4, 0.4]
