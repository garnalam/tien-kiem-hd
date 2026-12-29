extends "res://chien_dau/chieu_truong_chung.gd"
## Một lần ra chiêu 1-5 của Thủy trượng nam (Giang Trạm). Hình hiệu ứng phát lại y như ảnh động đã duyệt (tools/gif_chieu_truong_nam.py):
## tools/ghep_truong_nam.py ghi sẵn từng nhịp 0,03 giây hình nào nằm đâu (chien_dau/truong_nam_hu<n>.gd), lúc nào trúng đòn. Trượng đánh xa: người đứng yên.
## Chiêu 4 Khiên Xoáy Đáy Hồ: chưa có đồng đội nên khiên nước bọc chính anh, đang có khiên thì miễn thương.

const KHUNG := preload("res://chien_dau/thuy_truong_kn.gd").CHIEU
const HU := [preload("res://chien_dau/truong_nam_hu1.gd"), preload("res://chien_dau/truong_nam_hu2.gd"), preload("res://chien_dau/truong_nam_hu3.gd"),
	preload("res://chien_dau/truong_nam_hu4.gd"), preload("res://chien_dau/truong_nam_hu5.gd")]
# khung đòn chính: 1 dòng kim nước phóng ra, 2 hà hơi giá, 3 hất trượng (bọt vỡ), 4 nắm tay (khiên vỡ tung), 5 rồng lớn khè nước
const CHAM := [{"trai": 29, "xuong": 29, "len": 29}, {"trai": 14, "xuong": 14, "len": 14}, {"trai": 38, "xuong": 38, "len": 38},
	{"trai": 37, "xuong": 37, "len": 37}, {"trai": 60, "xuong": 60, "len": 60}]
const NGHI := [0.5, 0.6, 0.6, 0.6, 0.9]        # sau đòn chính bao lâu thì được cắt sang đòn khác / đi tiếp
const NUOC := Color(0.55, 0.85, 1.0)
const TAM := ["kn_trnam1_0", "kn_trnam2_0", "kn_trnam3_0", "kn_trnam4_0", "kn_trnam5_0"]      # giữ sẵn trong bộ nhớ


func _init() -> void:
	bang = KHUNG
	ds_hu = HU
	ten_tam = "kn_trnam"
	cham = CHAM
	nghi = NGHI
	dai_tong = [3.0, 3.0, 3.0, 3.0, 6.0]
	mau_sang = NUOC


func _chay(delta: float) -> void:
	super._chay(delta)
	mien = so == 3 and t > 0.6 and t < tc + 0.1      # chiêu 4: khiên nước đang bọc
	if so >= 3:
		_nhin(huong * (2.4 if mat == "trai" else 3.0) if t < so_nhip * NHIP - 0.3 else Vector3.ZERO)


func _exit_tree() -> void:
	if so >= 3:
		_nhin(Vector3.ZERO)
