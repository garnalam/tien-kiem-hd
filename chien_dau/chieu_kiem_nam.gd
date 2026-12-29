extends "res://chien_dau/chieu_vai_chung.gd"
## Một lần ra chiêu 1-5 của kiếm nam (Thẩm Dạ, Kim), bản làm lại duyệt 25/12. tools/ghep_kiem_nam.py ghi sẵn từng nhịp 0,03 giây (chien_dau/kiem_nam_hu<n>.gd).
## 1 Kim Quang Nhất Thiểm: sáu nhát để lại vệt sáng, vệt bị hút hết về lưỡi kiếm, rồi lướt một đường xuyên qua, cột sáng nổ sau lưng. 2 Mai Hoa Kiếm Vũ: mỗi nhát kiếm cây mai mọc thêm và nở hoa, nhát đâm cuối nở đóa mai khổng lồ.
## 3 Kiếm Khí Trảm: chuỗi chém, kéo lê kiếm tóe lửa, hất lên ba lớp trăng khuyết, chốt một nhát nứt sân. 4 Ngự Kiếm Phi Tiên: đứng trên kiếm lượn vòng quanh địch, bật lên không múa bốn nhát, bổ xuống vỡ sóng.
## 5 Vạn Kiếm Quy Tông: năm người thầy bằng ánh vàng hiện ra, lần lượt đánh, dồn thành thanh cự kiếm cắm xuống.

const KHUNG := preload("res://chien_dau/kim_kiem_nam_kn.gd").CHIEU
const HU := [preload("res://chien_dau/kiem_nam_hu1.gd"), preload("res://chien_dau/kiem_nam_hu2.gd"), preload("res://chien_dau/kiem_nam_hu3.gd"),
	preload("res://chien_dau/kiem_nam_hu4.gd"), preload("res://chien_dau/kiem_nam_hu5.gd")]
const TAM := ["kn_knam1_0", "kn_knam1_1", "kn_knam2_0", "kn_knam2_1", "kn_knam3_0", "kn_knam4_0", "kn_knam4_1", "kn_knam5_0", "kn_knam5_1"]      # giữ sẵn trong bộ nhớ
const TIM_VANG := Color(1.0, 0.86, 0.72)


func _init() -> void:
	bang = KHUNG
	ds_hu = HU
	ten_tam = "kn_knam"
	mau_sang = TIM_VANG
	cham = []
	for h: GDScript in HU:
		cham.append(h.CHAM)
	nghi = [0.5, 0.55, 0.55, 0.55, 0.6]
	dai_tong = [4.0, 4.0, 4.0, 4.0, 4.0]
	vao_the = [0.18, 0.36, 0.16, 0.5, 0.4]
	tam_bat = [4.6, 4.6, 4.4, 4.6, 5.0]
	lech_giu = [0.5, 0.5, 0.5, 0.4, 0.4]
