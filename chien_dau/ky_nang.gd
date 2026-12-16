extends RefCounted
## Bộ 5 chiêu phím 1-5 của từng nhân vật. Nhân vật chưa có trong BO thì các ô 1-5 để khoá.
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
			{"ten": "Mai Hoa Kiếm Vũ", "noi_luc": 20.0, "hoi": 7.0, "anh": "kn_kiem_nu_2"},
			{"ten": "Kiếm Khí Trảm", "noi_luc": 18.0, "hoi": 6.0, "anh": "kn_kiem_nu_3"},
			{"ten": "Ngự Kiếm Phi Tiên", "noi_luc": 22.0, "hoi": 8.0, "anh": "kn_kiem_nu_4"},
			{"ten": "Vạn Kiếm Quy Tông", "noi_luc": 45.0, "hoi": 20.0, "anh": "kn_kiem_nu_5"},
		],
	},
}


static func chieu(bo_hinh: String) -> Array:
	return BO[bo_hinh].chieu if BO.has(bo_hinh) else []
