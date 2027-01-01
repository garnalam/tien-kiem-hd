extends RefCounted
## KHO CHIÊU CŨ: 100 chiêu phím 1-5 đã làm và duyệt (20 nhân vật, mỗi người 5 chiêu). Cất ở đây để sau này dùng lại, ĐỪNG XOÁ:
## kể cả các tệp nó trỏ tới (chieu_*.gd, *_kn.gd, *_hu*.gd, *_kn<n>.png, kn_*.png).
## Bật lại cho một phái: đổi DUNG trong chien_dau/ky_nang.gd thành "cu". Danh sách đọc được: docs/ky_nang/kho_chieu_cu.md.
## khung: giờ khung người (tools/ghep_chieu.py tự tạo) · ra: cách đánh từng chiêu · chieu: tên, nội lực tốn, hồi chiêu (giây), ảnh ô chiêu.

const BO := {
	"kim_kiem_nam": {
		"khung": preload("res://chien_dau/kim_kiem_nam_kn.gd"),
		"ra": preload("res://chien_dau/chieu_kiem_nam.gd"),
		"chieu": [
			{"ten": "Kim Quang Nhất Thiểm", "noi_luc": 15.0, "hoi": 4.0, "anh": "kn_kiem_nam_1"},
			{"ten": "Mai Hoa Kiếm Vũ", "noi_luc": 20.0, "hoi": 7.0, "anh": "kn_kiem_nam_2"},
			{"ten": "Kiếm Khí Trảm", "noi_luc": 18.0, "hoi": 6.0, "anh": "kn_kiem_nam_3"},
			{"ten": "Ngự Kiếm Phi Tiên", "noi_luc": 22.0, "hoi": 8.0, "anh": "kn_kiem_nam_4"},
			{"ten": "Vạn Kiếm Quy Tông", "noi_luc": 45.0, "hoi": 20.0, "anh": "kn_kiem_nam_5"},
		],
	},
	"kim_kiem": {
		"khung": preload("res://chien_dau/kim_kiem_kn.gd"),
		"ra": preload("res://chien_dau/chieu_kiem_nu.gd"),
		"chieu": [
			{"ten": "Kim Quang Nhất Thiểm", "noi_luc": 15.0, "hoi": 4.0, "anh": "kn_kiem_nu_1"},
			{"ten": "Ngũ Hoàn Kiếm Vũ", "noi_luc": 20.0, "hoi": 7.0, "anh": "kn_kiem_nu_2"},
			{"ten": "Kiếm Khí Trảm", "noi_luc": 18.0, "hoi": 6.0, "anh": "kn_kiem_nu_3"},
			{"ten": "Ngự Kiếm Phi Tiên", "noi_luc": 22.0, "hoi": 8.0, "anh": "kn_kiem_nu_4"},
			{"ten": "Vạn Kiếm Quy Tông", "noi_luc": 45.0, "hoi": 20.0, "anh": "kn_kiem_nu_5"},
		],
	},
	"kim_giao": {
		"khung": preload("res://chien_dau/kim_giao_kn.gd"),
		"ra": preload("res://chien_dau/chieu_giao_nam.gd"),
		"chieu": [
			{"ten": "Long Thương Xuyên Vân", "noi_luc": 15.0, "hoi": 4.0, "anh": "kn_giao_nam_1"},
			{"ten": "Bách Điểm Thương Ảnh", "noi_luc": 20.0, "hoi": 7.0, "anh": "kn_giao_nam_2"},
			{"ten": "Hoành Tảo Thiên Quân", "noi_luc": 18.0, "hoi": 6.0, "anh": "kn_giao_nam_3"},
			{"ten": "Thiên Thương Trụy", "noi_luc": 22.0, "hoi": 8.0, "anh": "kn_giao_nam_4"},
			{"ten": "Kim Long Phá Thiên", "noi_luc": 45.0, "hoi": 20.0, "anh": "kn_giao_nam_5"},
		],
	},
	"kim_giao_nu": {
		"khung": preload("res://chien_dau/kim_giao_nu_kn.gd"),
		"ra": preload("res://chien_dau/chieu_giao_nu.gd"),
		"chieu": [
			{"ten": "Long Thương Xuyên Vân", "noi_luc": 15.0, "hoi": 4.0, "anh": "kn_giao_nu_1"},
			{"ten": "Bách Điểm Thương Ảnh", "noi_luc": 20.0, "hoi": 7.0, "anh": "kn_giao_nu_2"},
			{"ten": "Phi Long Hồi Thương", "noi_luc": 18.0, "hoi": 6.0, "anh": "kn_giao_nu_3"},
			{"ten": "Thiên Thương Trụy", "noi_luc": 22.0, "hoi": 8.0, "anh": "kn_giao_nu_4"},
			{"ten": "Kim Phượng Phá Thiên", "noi_luc": 45.0, "hoi": 20.0, "anh": "kn_giao_nu_5"},
		],
	},
	"moc_cung": {
		"khung": preload("res://chien_dau/moc_cung_kn.gd"),
		"ra": preload("res://chien_dau/chieu_cung_nam.gd"),
		"chieu": [
			{"ten": "Truy Hồn Tiễn", "noi_luc": 15.0, "hoi": 4.0, "anh": "kn_cung_nam_1"},
			{"ten": "Liên Châu Tiễn", "noi_luc": 20.0, "hoi": 7.0, "anh": "kn_cung_nam_2"},
			{"ten": "Trúc Lâm Tiễn", "noi_luc": 18.0, "hoi": 6.0, "anh": "kn_cung_nam_3"},
			{"ten": "Linh Lộc Tiễn", "noi_luc": 22.0, "hoi": 8.0, "anh": "kn_cung_nam_4"},
			{"ten": "Vạn Tiễn Xuyên Vân", "noi_luc": 45.0, "hoi": 20.0, "anh": "kn_cung_nam_5"},
		],
	},
	"moc_cung_nu": {
		"khung": preload("res://chien_dau/moc_cung_nu_kn.gd"),
		"ra": preload("res://chien_dau/chieu_cung_nu.gd"),
		"chieu": [
			{"ten": "Truy Hồn Tiễn", "noi_luc": 15.0, "hoi": 4.0, "anh": "kn_cung_nu_1"},
			{"ten": "Liên Châu Tiễn", "noi_luc": 20.0, "hoi": 7.0, "anh": "kn_cung_nu_2"},
			{"ten": "Quyển Diệp Tiễn", "noi_luc": 18.0, "hoi": 6.0, "anh": "kn_cung_nu_3"},
			{"ten": "Đằng Hoa Tiễn", "noi_luc": 22.0, "hoi": 8.0, "anh": "kn_cung_nu_4"},
			{"ten": "Vạn Diệp Triều Phong", "noi_luc": 45.0, "hoi": 20.0, "anh": "kn_cung_nu_5"},
		],
	},
	"moc_gay_nam": {
		"khung": preload("res://chien_dau/moc_gay_nam_kn.gd"),
		"ra": preload("res://chien_dau/chieu_con_nam.gd"),
		"chieu": [
			{"ten": "Bàn Căn Tảo Địa", "noi_luc": 15.0, "hoi": 4.0, "anh": "kn_con_nam_1"},
			{"ten": "Phong Ba Loạn Côn", "noi_luc": 20.0, "hoi": 7.0, "anh": "kn_con_nam_2"},
			{"ten": "Đạp Mộc Thăng Thiên", "noi_luc": 18.0, "hoi": 6.0, "anh": "kn_con_nam_3"},
			{"ten": "Thái Sơn Áp Đỉnh", "noi_luc": 22.0, "hoi": 8.0, "anh": "kn_con_nam_4"},
			{"ten": "Đại Thánh Náo Thiên", "noi_luc": 45.0, "hoi": 20.0, "anh": "kn_con_nam_5"},
		],
	},
	"moc_gay": {
		"khung": preload("res://chien_dau/moc_gay_kn.gd"),
		"ra": preload("res://chien_dau/chieu_con_nu.gd"),
		"chieu": [
			{"ten": "Phong Diệp Tảo", "noi_luc": 15.0, "hoi": 4.0, "anh": "kn_con_nu_1"},
			{"ten": "Mẫu Đơn Khai", "noi_luc": 20.0, "hoi": 7.0, "anh": "kn_con_nu_2"},
			{"ten": "Thiên Châm Đột", "noi_luc": 18.0, "hoi": 6.0, "anh": "kn_con_nu_3"},
			{"ten": "Phong Ba Loạn Côn", "noi_luc": 22.0, "hoi": 8.0, "anh": "kn_con_nu_4"},
			{"ten": "Cuồng Côn", "noi_luc": 45.0, "hoi": 20.0, "anh": "kn_con_nu_5"},
		],
	},
	"thuy_truong": {
		"khung": preload("res://chien_dau/thuy_truong_kn.gd"),
		"ra": preload("res://chien_dau/chieu_truong_nam.gd"),
		"chieu": [
			{"ten": "Mưa Ngược", "noi_luc": 15.0, "hoi": 4.0, "anh": "kn_truong_nam_1"},
			{"ten": "Hơi Thở Giá", "noi_luc": 20.0, "hoi": 7.0, "anh": "kn_truong_nam_2"},
			{"ten": "Bọt Khí Đáy Hồ", "noi_luc": 18.0, "hoi": 6.0, "anh": "kn_truong_nam_3"},
			{"ten": "Khiên Xoáy Đáy Hồ", "noi_luc": 22.0, "hoi": 10.0, "anh": "kn_truong_nam_4"},
			{"ten": "Đại Hải Triều Âm", "noi_luc": 45.0, "hoi": 20.0, "anh": "kn_truong_nam_5"},
		],
	},
	"thuy_truong_nu": {
		"khung": preload("res://chien_dau/thuy_truong_nu_kn.gd"),
		"ra": preload("res://chien_dau/chieu_truong_nu.gd"),
		"chieu": [
			{"ten": "Trăng Tròn Dần", "noi_luc": 15.0, "hoi": 4.0, "anh": "kn_truong_nu_1"},
			{"ten": "Sóng Đóng Băng", "noi_luc": 20.0, "hoi": 7.0, "anh": "kn_truong_nu_2"},
			{"ten": "Lặn Triều", "noi_luc": 18.0, "hoi": 6.0, "anh": "kn_truong_nu_3"},
			{"ten": "Đèn Lồng Trăng", "noi_luc": 22.0, "hoi": 10.0, "anh": "kn_truong_nu_4"},
			{"ten": "Hóa Bóng Nước", "noi_luc": 45.0, "hoi": 20.0, "anh": "kn_truong_nu_5"},
		],
	},
	"thuy_quat_nam": {
		"khung": preload("res://chien_dau/thuy_quat_nam_kn.gd"),
		"ra": preload("res://chien_dau/chieu_quat_nam.gd"),
		"chieu": [
			{"ten": "Quạt Lăn Vai", "noi_luc": 15.0, "hoi": 4.0, "anh": "kn_quat_nam_1"},
			{"ten": "Quạt Của Bà Lão", "noi_luc": 20.0, "hoi": 7.0, "anh": "kn_quat_nam_2"},
			{"ten": "Say Sóng", "noi_luc": 18.0, "hoi": 6.0, "anh": "kn_quat_nam_3"},
			{"ten": "Cầu Gió", "noi_luc": 22.0, "hoi": 8.0, "anh": "kn_quat_nam_4"},
			{"ten": "Trận Trên Boong", "noi_luc": 45.0, "hoi": 20.0, "anh": "kn_quat_nam_5"},
		],
	},
	"thuy_quat": {
		"khung": preload("res://chien_dau/thuy_quat_kn.gd"),
		"ra": preload("res://chien_dau/chieu_quat_nu.gd"),
		"chieu": [
			{"ten": "Soi Bóng Nước", "noi_luc": 15.0, "hoi": 4.0, "anh": "kn_quat_nu_1"},
			{"ten": "Vũ Y Nước", "noi_luc": 20.0, "hoi": 18.0, "anh": "kn_quat_nu_2"},
			{"ten": "Bộ Bộ Sinh Liên", "noi_luc": 18.0, "hoi": 6.0, "anh": "kn_quat_nu_3"},
			{"ten": "Ngân Hà Vũ", "noi_luc": 22.0, "hoi": 10.0, "anh": "kn_quat_nu_4"},
			{"ten": "Song Ngư Thái Cực", "noi_luc": 45.0, "hoi": 20.0, "anh": "kn_quat_nu_5"},
		],
	},
	"hoa_dai_dao": {
		"khung": preload("res://chien_dau/hoa_dai_dao_kn.gd"),
		"ra": preload("res://chien_dau/chieu_dao_nam.gd"),
		"chieu": [
			{"ten": "Xích Lửa", "noi_luc": 15.0, "hoi": 4.0, "anh": "kn_dao_nam_1"},
			{"ten": "Múa Hoa Đao", "noi_luc": 20.0, "hoi": 7.0, "anh": "kn_dao_nam_2"},
			{"ten": "Đốt Máu", "noi_luc": 18.0, "hoi": 18.0, "anh": "kn_dao_nam_3"},
			{"ten": "Rồng Thức Giấc", "noi_luc": 22.0, "hoi": 9.0, "anh": "kn_dao_nam_4"},
			{"ten": "Thiết Kỵ Lửa", "noi_luc": 45.0, "hoi": 20.0, "anh": "kn_dao_nam_5"},
		],
	},
	"hoa_dai_dao_nu": {
		"khung": preload("res://chien_dau/hoa_dai_dao_nu_kn.gd"),
		"ra": preload("res://chien_dau/chieu_dao_nu.gd"),
		"chieu": [
			{"ten": "Hoa Sắt", "noi_luc": 15.0, "hoi": 4.5, "anh": "kn_dao_nu_1"},
			{"ten": "Cờ Lửa", "noi_luc": 22.0, "hoi": 11.0, "anh": "kn_dao_nu_2"},
			{"ten": "Niết Bàn", "noi_luc": 25.0, "hoi": 30.0, "anh": "kn_dao_nu_3"},
			{"ten": "Ráng Đỏ", "noi_luc": 22.0, "hoi": 9.0, "anh": "kn_dao_nu_4"},
			{"ten": "Lạc Nhật", "noi_luc": 45.0, "hoi": 20.0, "anh": "kn_dao_nu_5"},
		],
	},
	"hoa_tieu4": {
		"khung": preload("res://chien_dau/hoa_tieu4_kn.gd"),
		"ra": preload("res://chien_dau/chieu_tieu_nu.gd"),
		"chieu": [
			{"ten": "Lưu Ly Vũ", "noi_luc": 15.0, "hoi": 4.5, "anh": "kn_tieu_nu_1"},
			{"ten": "Tứ Phương Tiếp Tiêu", "noi_luc": 20.0, "hoi": 7.0, "anh": "kn_tieu_nu_2"},
			{"ten": "Ảo Ảnh Hoàng Sa", "noi_luc": 24.0, "hoi": 10.0, "anh": "kn_tieu_nu_3"},
			{"ten": "Kim Tiêu Vũ", "noi_luc": 22.0, "hoi": 9.0, "anh": "kn_tieu_nu_4"},
			{"ten": "Nhật Thực", "noi_luc": 45.0, "hoi": 20.0, "anh": "kn_tieu_nu_5"},
		],
	},
	"tho_riu": {
		"khung": preload("res://chien_dau/tho_riu_kn.gd"),
		"ra": preload("res://chien_dau/chieu_riu_nam.gd"),
		"chieu": [
			{"ten": "Trọng Sơn", "noi_luc": 15.0, "hoi": 6.0, "anh": "kn_riu_nam_1"},
			{"ten": "Thiên Địa Quy Nhất", "noi_luc": 22.0, "hoi": 20.0, "anh": "kn_riu_nam_2"},
			{"ten": "Từ Thạch", "noi_luc": 22.0, "hoi": 9.0, "anh": "kn_riu_nam_3"},
			{"ten": "Trống Đồng", "noi_luc": 24.0, "hoi": 10.0, "anh": "kn_riu_nam_4"},
			{"ten": "Lạn Kha", "noi_luc": 45.0, "hoi": 20.0, "anh": "kn_riu_nam_5"},
		],
	},
	"tho_riu_nu": {
		"khung": preload("res://chien_dau/tho_riu_nu_kn.gd"),
		"ra": preload("res://chien_dau/chieu_riu_nu.gd"),
		"chieu": [
			{"ten": "Múa Rìu", "noi_luc": 15.0, "hoi": 6.0, "anh": "kn_riu_nu_1"},
			{"ten": "Kim Ngưu Giáp", "noi_luc": 22.0, "hoi": 20.0, "anh": "kn_riu_nu_2"},
			{"ten": "Lên Mây", "noi_luc": 22.0, "hoi": 9.0, "anh": "kn_riu_nu_3"},
			{"ten": "Búng Rìu", "noi_luc": 24.0, "hoi": 10.0, "anh": "kn_riu_nu_4"},
			{"ten": "Đèn Kéo Quân", "noi_luc": 45.0, "hoi": 20.0, "anh": "kn_riu_nu_5"},
		],
	},
	"hoa_tieu4_nam": {
		"khung": preload("res://chien_dau/hoa_tieu4_nam_kn.gd"),
		"ra": preload("res://chien_dau/chieu_tieu_nam.gd"),
		"chieu": [
			{"ten": "Ảnh Bộ Liên Trảm", "noi_luc": 15.0, "hoi": 4.5, "anh": "kn_tieu_nam_1"},
			{"ten": "Yên Ẩn", "noi_luc": 22.0, "hoi": 9.0, "anh": "kn_tieu_nam_2"},
			{"ten": "Tam Ba Hỏa Ấn", "noi_luc": 22.0, "hoi": 8.0, "anh": "kn_tieu_nam_3"},
			{"ten": "Phân Thân", "noi_luc": 26.0, "hoi": 12.0, "anh": "kn_tieu_nam_4"},
			{"ten": "Khẩu Ký Triệu Hồi", "noi_luc": 45.0, "hoi": 20.0, "anh": "kn_tieu_nam_5"},
		],
	},
	"tho_dan_nam": {
		"khung": preload("res://chien_dau/tho_dan_nam_kn.gd"),
		"ra": preload("res://chien_dau/chieu_dan_nam.gd"),
		"chieu": [
			{"ten": "Liên Châu Thạch", "noi_luc": 18.0, "hoi": 6.0, "anh": "kn_dan_nam_1"},
			{"ten": "Địa Long Xuất Thế", "noi_luc": 28.0, "hoi": 9.0, "anh": "kn_dan_nam_2"},
			{"ten": "Long Quy Trấn Địa", "noi_luc": 32.0, "hoi": 16.0, "anh": "kn_dan_nam_3"},
			{"ten": "Thiên La Kỳ Trận", "noi_luc": 36.0, "hoi": 18.0, "anh": "kn_dan_nam_4"},
			{"ten": "Ngự Huyền Vũ", "noi_luc": 45.0, "hoi": 26.0, "anh": "kn_dan_nam_5"},
		],
	},
	"tho_dan_nu": {
		"khung": preload("res://chien_dau/tho_dan_nu_kn.gd"),
		"ra": preload("res://chien_dau/chieu_dan_nu.gd"),
		"chieu": [
			{"ten": "Mộng Điệp", "noi_luc": 18.0, "hoi": 7.0, "anh": "kn_dan_nu_1"},
			{"ten": "Điệp Vũ Hồi Phong", "noi_luc": 22.0, "hoi": 10.0, "anh": "kn_dan_nu_2"},
			{"ten": "Vạn Điệp Quy Tâm", "noi_luc": 24.0, "hoi": 12.0, "anh": "kn_dan_nu_3"},
			{"ten": "Ngự Cầm Phi Điệp", "noi_luc": 28.0, "hoi": 13.0, "anh": "kn_dan_nu_4"},
			{"ten": "Hổ Phách Lưu Ly", "noi_luc": 42.0, "hoi": 26.0, "anh": "kn_dan_nu_5"},
		],
	},
}
