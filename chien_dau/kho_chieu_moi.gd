extends RefCounted
## BỘ CHIÊU MỚI: nam nữ cùng phái dùng chung 5 chiêu (thiết kế: docs/ky_nang/chieu_moi.md). Phái nào chưa có ở đây thì game vẫn dùng chiêu cũ.
## don_thuong: bản chơi thử, người mượn khung đòn J, JJ, JJJ, K có sẵn (chieu_moi.gd), hình ô chiêu và hiệu ứng cũng mượn tạm.
## Sau này vẽ riêng thì bỏ don_thuong, thêm "khung" như kho_chieu_cu.gd.

const KIEM := {
	"don_thuong": true,
	"ra": preload("res://chien_dau/chieu_moi_kiem.gd"),
	"chieu": [
		{"ten": "Xuyên Liêm", "noi_luc": 15.0, "hoi": 6.0, "anh": "kn_tieu_nu_4"},
		{"ten": "Loạn Vũ Kim Tuyến", "noi_luc": 20.0, "hoi": 7.0, "anh": "kn_kiem_nu_1"},
		{"ten": "Kiếm Ảnh Tùy Thân", "noi_luc": 30.0, "hoi": 20.0, "anh": "kn_kiem_nam_5"},
		{"ten": "Phong Luân Kiếm", "noi_luc": 22.0, "hoi": 9.0, "anh": "kn_kiem_nu_2"},
		{"ten": "Nhất Kiếm Phân Sơn", "noi_luc": 32.0, "hoi": 12.0, "anh": "kn_kiem_nam_3"},
	],
}
const CUNG := {
	"don_thuong": true,
	"tu_the": preload("res://chien_dau/tu_the_cung.gd").BANG,      # lúc tung chiêu dùng khung người vẽ riêng
	"ra": preload("res://chien_dau/chieu_moi_cung.gd"),
	"chieu": [
		{"ten": "Bắn Liên Thanh", "noi_luc": 14.0, "hoi": 4.0, "anh": "kn_cung_doc_1"},
		{"ten": "Bắn Xuyên", "noi_luc": 18.0, "hoi": 7.0, "anh": "kn_cung_doc_2"},
		{"ten": "Đàn Tên Độc", "noi_luc": 28.0, "hoi": 20.0, "anh": "kn_cung_doc_3"},
		{"ten": "Mưa Tên Nhựa", "noi_luc": 22.0, "hoi": 10.0, "anh": "kn_cung_doc_4"},
		{"ten": "Bão Tên", "noi_luc": 32.0, "hoi": 13.0, "anh": "kn_cung_doc_5"},
	],
}
## Bản bồ công anh, tên bay thẳng, cất kho 31/12/2026 (người dùng thay bằng bộ mộc độc cung chung cho nam nữ).
const CUNG_BAN3 := {
	"don_thuong": true,
	"tu_the": preload("res://chien_dau/tu_the_cung_ban3.gd").BANG,
	"ra": preload("res://chien_dau/chieu_moi_cung_ban3.gd"),
	"chieu": [
		{"ten": "Bắn Liên Thanh", "noi_luc": 14.0, "hoi": 4.0, "anh": "kn_cung_nu_1"},
		{"ten": "Bắn Xuyên", "noi_luc": 18.0, "hoi": 7.0, "anh": "kn_cung_nu_2"},
		{"ten": "Hai Ngón Tay", "noi_luc": 28.0, "hoi": 20.0, "anh": "kn_cung_nu_5"},
		{"ten": "Gió Đổi Chiều", "noi_luc": 22.0, "hoi": 10.0, "anh": "kn_cung_nu_3"},
		{"ten": "Một Trời Bồ Công Anh", "noi_luc": 32.0, "hoi": 13.0, "anh": "kn_cung_nu_4"},
	],
}
## Bản tên lượn vòng, cất kho 31/12/2026 (người dùng chọn bắn thẳng).
const CUNG_BAN2 := {
	"don_thuong": true,
	"tu_the": preload("res://chien_dau/tu_the_cung_ban2.gd").BANG,
	"ra": preload("res://chien_dau/chieu_moi_cung_ban2.gd"),
	"chieu": [
		{"ten": "Tên Đi Vòng", "noi_luc": 14.0, "hoi": 4.0, "anh": "kn_cung_nu_1"},
		{"ten": "Qua Ba Thân Cây", "noi_luc": 18.0, "hoi": 7.0, "anh": "kn_cung_nu_2"},
		{"ten": "Hai Ngón Tay", "noi_luc": 28.0, "hoi": 20.0, "anh": "kn_cung_nu_5"},
		{"ten": "Gió Đổi Chiều", "noi_luc": 22.0, "hoi": 10.0, "anh": "kn_cung_nu_3"},
		{"ten": "Một Trời Bồ Công Anh", "noi_luc": 32.0, "hoi": 13.0, "anh": "kn_cung_nu_4"},
	],
}
## Bản chơi thử đầu của Cung, cất kho, chưa dùng.
const CUNG_BAN1 := {
	"don_thuong": true,
	"ra": preload("res://chien_dau/chieu_moi_cung_ban1.gd"),
	"chieu": [
		{"ten": "Tên Rễ", "noi_luc": 14.0, "hoi": 5.0, "anh": "kn_cung_nu_3"},
		{"ten": "Tên Ký Sinh", "noi_luc": 18.0, "hoi": 8.0, "anh": "kn_cung_nam_2"},
		{"ten": "Mưa Phấn Mê", "noi_luc": 22.0, "hoi": 10.0, "anh": "kn_cung_nu_1"},
		{"ten": "Rừng Gai", "noi_luc": 20.0, "hoi": 8.0, "anh": "kn_cung_nam_3"},
		{"ten": "Mắt Rừng", "noi_luc": 28.0, "hoi": 20.0, "anh": "kn_cung_nu_5"},
	],
}
const TRUONG := {
	"don_thuong": true,
	"hoi_tho": true,      # quái có ba bọt khí trên đầu: chien_dau/hoi_tho.gd
	"tu_the": preload("res://chien_dau/tu_the_truong.gd").BANG,
	"ra": preload("res://chien_dau/chieu_moi_truong.gd"),
	"chieu": [
		{"ten": "Không Thừa Một Ly", "noi_luc": 15.0, "hoi": 4.0, "anh": "kn_quat_nu_2"},
		{"ten": "Dìm Xuống Đáy", "noi_luc": 22.0, "hoi": 9.0, "anh": "kn_quat_nu_1"},
		{"ten": "Nín Thở", "noi_luc": 30.0, "hoi": 20.0, "anh": "kn_truong_nam_4"},
		{"ten": "Bong Bóng Giam", "noi_luc": 20.0, "hoi": 8.0, "anh": "kn_truong_nam_3"},
		{"ten": "Đáy Hồ Dâng Lên", "noi_luc": 40.0, "hoi": 16.0, "anh": "kn_truong_nu_1"},
	],
}
## Bản chơi thử đầu của Trượng, cất kho, chưa dùng.
const TRUONG_BAN1 := {
	"don_thuong": true,
	"ra": preload("res://chien_dau/chieu_moi_truong_ban1.gd"),
	"chieu": [
		{"ten": "Giọt Ngân", "noi_luc": 15.0, "hoi": 4.5, "anh": "kn_quat_nu_2"},
		{"ten": "Dải Suối", "noi_luc": 20.0, "hoi": 9.0, "anh": "kn_quat_nu_4"},
		{"ten": "Cột Triều", "noi_luc": 22.0, "hoi": 8.0, "anh": "kn_quat_nu_1"},
		{"ten": "Mưa Lạnh", "noi_luc": 24.0, "hoi": 12.0, "anh": "kn_truong_nam_1"},
		{"ten": "Cam Lộ", "noi_luc": 35.0, "hoi": 22.0, "anh": "kn_quat_nu_3"},
	],
}
const DAO := {
	"don_thuong": true,
	"bien_lua": true,      # vệt lửa cháy trên đất: chien_dau/bien_lua.gd
	"tu_the": preload("res://chien_dau/tu_the_dao.gd").BANG,
	"ra": preload("res://chien_dau/chieu_moi_dao.gd"),
	"chieu": [
		{"ten": "Bước Qua Lửa", "noi_luc": 14.0, "hoi": 4.0, "anh": "kn_dao_nam_1"},
		{"ten": "Khép Vòng", "noi_luc": 22.0, "hoi": 9.0, "anh": "kn_tieu_nu_5"},
		{"ten": "Lần Thứ Mười", "noi_luc": 30.0, "hoi": 22.0, "anh": "kn_dao_nu_3"},
		{"ten": "Lửa Bò", "noi_luc": 20.0, "hoi": 7.0, "anh": "kn_dao_nu_4"},
		{"ten": "Cả Biển Cùng Cháy", "noi_luc": 38.0, "hoi": 16.0, "anh": "kn_dao_nam_4"},
	],
}
## Bản chơi thử đầu của Đao, cất kho, chưa dùng.
const DAO_BAN1 := {
	"don_thuong": true,
	"ra": preload("res://chien_dau/chieu_moi_dao_ban1.gd"),
	"chieu": [
		{"ten": "Nung Đao", "noi_luc": 14.0, "hoi": 4.0, "anh": "kn_dao_nam_1"},
		{"ten": "Vòng Than", "noi_luc": 20.0, "hoi": 8.0, "anh": "kn_tieu_nu_5"},
		{"ten": "Bùng Tro", "noi_luc": 22.0, "hoi": 9.0, "anh": "kn_dao_nu_1"},
		{"ten": "Lưỡi Lửa Dài", "noi_luc": 20.0, "hoi": 8.0, "anh": "kn_dao_nu_4"},
		{"ten": "Máu Sôi", "noi_luc": 30.0, "hoi": 22.0, "anh": "kn_dao_nam_3"},
	],
}
const RIU := {
	"don_thuong": true,
	"khien_an": true,      # không vẽ mấy mảnh khiên vàng bay quanh người (che mất giáp đá); khiên còn bao nhiêu xem vạch vàng trên thanh máu
	"ra": preload("res://chien_dau/chieu_moi_riu.gd"),
	"chieu": [
		{"ten": "Rẽ Sóng Đá", "noi_luc": 15.0, "hoi": 5.0, "anh": "kn_riu_da_1"},
		{"ten": "Thành Đá", "noi_luc": 18.0, "hoi": 8.0, "anh": "kn_riu_da_2"},
		{"ten": "Giáp Đá", "noi_luc": 30.0, "hoi": 20.0, "anh": "kn_riu_da_3"},
		{"ten": "Vực Khép Núi Mọc", "noi_luc": 22.0, "hoi": 9.0, "anh": "kn_riu_da_4", "tam_ngam": 10.0},
		{"ten": "Khai Thiên Phủ", "noi_luc": 34.0, "hoi": 14.0, "anh": "kn_riu_da_5"},
	],
}
## Bản Dựng Đá (cột đá mọc quanh mình, bổ vỡ thì đá văng), cất kho, chưa dùng.
const RIU_BAN3 := {
	"don_thuong": true,
	"tu_the": preload("res://chien_dau/tu_the_riu_ban3.gd").BANG,
	"dung_da": true,      # cột đá mọc quanh mình, đòn J, K bổ vỡ (chien_dau/dung_da.gd)
	"ra": preload("res://chien_dau/chieu_moi_riu_ban3.gd"),
	"chieu": [
		{"ten": "Khai Sơn", "noi_luc": 15.0, "hoi": 5.0, "anh": "kn_con_nam_4"},
		{"ten": "Giậm Đất Dựng Thành", "noi_luc": 18.0, "hoi": 8.0, "anh": "kn_riu_nam_4"},
		{"ten": "Đứng Cho Vững", "noi_luc": 30.0, "hoi": 20.0, "anh": "kn_dan_nam_3"},
		{"ten": "Một Đường Xẻ Đá", "noi_luc": 20.0, "hoi": 8.0, "anh": "kn_riu_xe_da", "tam_ngam": 13.0},
		{"ten": "Cả Mặt Đất Lên Tiếng", "noi_luc": 32.0, "hoi": 13.0, "anh": "kn_riu_nu_2"},
	],
}
## Bản Dựng Đá đầu (chiêu 4 là tảng đá lăn), cất kho, chưa dùng.
const RIU_BAN2 := {
	"don_thuong": true,
	"tu_the": preload("res://chien_dau/tu_the_riu_ban2.gd").BANG,
	"dung_da": true,      # cột đá mọc quanh mình, đòn J, K bổ vỡ (chien_dau/dung_da.gd)
	"ra": preload("res://chien_dau/chieu_moi_riu_ban2.gd"),
	"chieu": [
		{"ten": "Khai Sơn", "noi_luc": 15.0, "hoi": 5.0, "anh": "kn_con_nam_4"},
		{"ten": "Giậm Đất Dựng Thành", "noi_luc": 18.0, "hoi": 8.0, "anh": "kn_riu_nam_4"},
		{"ten": "Đứng Cho Vững", "noi_luc": 30.0, "hoi": 20.0, "anh": "kn_dan_nam_3"},
		{"ten": "Đá Lăn Dốc", "noi_luc": 20.0, "hoi": 8.0, "anh": "kn_dan_nam_1"},
		{"ten": "Cả Mặt Đất Lên Tiếng", "noi_luc": 32.0, "hoi": 13.0, "anh": "kn_riu_nu_2"},
	],
}
## Bản chơi thử đầu của Rìu, cất kho, chưa dùng.
const RIU_BAN1 := {
	"don_thuong": true,
	"ra": preload("res://chien_dau/chieu_moi_riu_ban1.gd"),
	"chieu": [
		{"ten": "Bổ Núi", "noi_luc": 15.0, "hoi": 5.0, "anh": "kn_con_nam_4"},
		{"ten": "Gầm Đất", "noi_luc": 18.0, "hoi": 10.0, "anh": "kn_riu_nu_2"},
		{"ten": "Lật Đất", "noi_luc": 20.0, "hoi": 7.0, "anh": "kn_riu_nam_4"},
		{"ten": "Ném Tảng", "noi_luc": 18.0, "hoi": 8.0, "anh": "kn_dan_nam_1"},
		{"ten": "Giáp Hoàng Thổ", "noi_luc": 32.0, "hoi": 22.0, "anh": "kn_dan_nam_3"},
	],
}
const GIAO := {
	"don_thuong": true,
	"tu_the": preload("res://chien_dau/tu_the_giao.gd").BANG,
	"ra": preload("res://chien_dau/chieu_moi_giao.gd"),
	"chieu": [
		{"ten": "Bách Thương", "noi_luc": 15.0, "hoi": 4.0, "anh": "kn_giao_thep_1"},
		{"ten": "Quét Ngang Nghìn Quân", "noi_luc": 20.0, "hoi": 8.0, "anh": "kn_giao_thep_2"},
		{"ten": "Thần Tốc", "noi_luc": 30.0, "hoi": 20.0, "anh": "kn_giao_thep_3"},
		{"ten": "Truy Phong", "noi_luc": 22.0, "hoi": 9.0, "anh": "kn_giao_thep_4"},
		{"ten": "Thương Phá Giáp", "noi_luc": 32.0, "hoi": 13.0, "anh": "kn_giao_thep_5"},
	],
}
## Bản "quân trận" (bóng lính đánh cùng), cất kho 31/12/2026: người dùng thay bằng bộ hiệu ứng thép theo cây giáo cầm tay.
const GIAO_BAN2 := {
	"don_thuong": true,
	"ra": preload("res://chien_dau/chieu_moi_giao_ban2.gd"),
	"chieu": [
		{"ten": "Nhất Tề", "noi_luc": 15.0, "hoi": 4.0, "anh": "kn_giao_nu_2"},
		{"ten": "Vây Giáo", "noi_luc": 20.0, "hoi": 8.0, "anh": "kn_giao_nam_2"},
		{"ten": "Điểm Binh", "noi_luc": 30.0, "hoi": 20.0, "anh": "kn_riu_nam_3"},
		{"ten": "Vũ Thương", "noi_luc": 22.0, "hoi": 9.0, "anh": "kn_giao_nam_4"},
		{"ten": "Thiên Quân Xung Trận", "noi_luc": 32.0, "hoi": 12.0, "anh": "kn_giao_nam_5"},
	],
}
## Bản "lấy đà" cất kho, chưa dùng.
const GIAO_DA := {
	"don_thuong": true,
	"ra": preload("res://chien_dau/chieu_moi_giao_da.gd"),
	"da": preload("res://chien_dau/da_giao.gd"),
	"chieu": [
		{"ten": "Phá Quan", "noi_luc": 15.0, "hoi": 5.0, "anh": "kn_giao_nam_1"},
		{"ten": "Chống Giáo Vượt Không", "noi_luc": 20.0, "hoi": 7.0, "anh": "kn_giao_nam_4"},
		{"ten": "Chiến Ý Kim Thân", "noi_luc": 30.0, "hoi": 20.0, "anh": "kn_riu_nam_3"},
		{"ten": "Đảo Thiên Thương", "noi_luc": 22.0, "hoi": 9.0, "anh": "kn_giao_nam_3"},
		{"ten": "Nhất Thương Xuyên Vân", "noi_luc": 32.0, "hoi": 12.0, "anh": "kn_giao_nam_5"},
	],
}
const GAY := {
	"don_thuong": true,
	"gay_song": true,      # cây gậy lớn dần theo đòn trúng: chien_dau/gay_song.gd
	"tu_the": preload("res://chien_dau/tu_the_gay.gd").BANG,
	"ra": preload("res://chien_dau/chieu_moi_gay.gd"),
	"chieu": [
		{"ten": "Bàn Căn Tảo Địa", "noi_luc": 15.0, "hoi": 5.0, "anh": "kn_con_nam_1"},
		{"ten": "Bổ Thân Cây", "noi_luc": 20.0, "hoi": 7.0, "anh": "kn_con_nam_4"},
		{"ten": "Ra Lá", "noi_luc": 30.0, "hoi": 22.0, "anh": "kn_con_nu_4"},
		{"ten": "Vươn Cành", "noi_luc": 20.0, "hoi": 8.0, "anh": "kn_con_nu_3"},
		{"ten": "Vạn Mộc Hồi Xuân", "noi_luc": 40.0, "hoi": 18.0, "anh": "kn_con_nam_2"},
	],
}

## Bản Gậy đầu tiên, cất lại để dành.
const GAY_BAN1 := {
	"don_thuong": true,
	"ra": preload("res://chien_dau/chieu_moi_gay_ban1.gd"),
	"chieu": [
		{"ten": "Chấn Căn", "noi_luc": 15.0, "hoi": 5.0, "anh": "kn_con_nam_3"},
		{"ten": "Dây Quấn", "noi_luc": 20.0, "hoi": 9.0, "anh": "kn_con_nu_1"},
		{"ten": "Bào Tử Độc", "noi_luc": 22.0, "hoi": 9.0, "anh": "kn_cung_nu_2"},
		{"ten": "Ném Mầm", "noi_luc": 20.0, "hoi": 8.0, "anh": "kn_con_nu_4"},
		{"ten": "Vỏ Cây Cổ", "noi_luc": 30.0, "hoi": 22.0, "anh": "kn_con_nam_1"},
	],
}
const QUAT := {
	"don_thuong": true,
	"mat_xoay": true,      # quái bị cuốn quay quanh người: chien_dau/mat_xoay.gd
	"tu_the": preload("res://chien_dau/tu_the_quat.gd").BANG,
	"ra": preload("res://chien_dau/chieu_moi_quat.gd"),
	"chieu": [
		{"ten": "Phẩy Quạt", "noi_luc": 14.0, "hoi": 4.0, "anh": "kn_quat_nam_2"},
		{"ten": "Thuận Dòng", "noi_luc": 22.0, "hoi": 9.0, "anh": "kn_quat_nu_4"},
		{"ten": "Mắt Bão", "noi_luc": 30.0, "hoi": 21.0, "anh": "kn_quat_nam_4"},
		{"ten": "Buông Tay", "noi_luc": 18.0, "hoi": 7.0, "anh": "kn_quat_nam_3"},
		{"ten": "Lốc Vân Đảo", "noi_luc": 38.0, "hoi": 16.0, "anh": "kn_truong_nu_2"},
	],
}
## Bản chơi thử đầu của Quạt, cất kho, chưa dùng.
const QUAT_BAN1 := {
	"don_thuong": true,
	"ra": preload("res://chien_dau/chieu_moi_quat_ban1.gd"),
	"chieu": [
		{"ten": "Rẽ Nước", "noi_luc": 14.0, "hoi": 4.0, "anh": "kn_quat_nam_2"},
		{"ten": "Xoáy Lụa", "noi_luc": 20.0, "hoi": 8.0, "anh": "kn_quat_nu_4"},
		{"ten": "Sóng Vỗ", "noi_luc": 22.0, "hoi": 8.0, "anh": "kn_truong_nu_2"},
		{"ten": "Quạt Én", "noi_luc": 18.0, "hoi": 7.0, "anh": "kn_quat_nam_3"},
		{"ten": "Áo Sương", "noi_luc": 32.0, "hoi": 20.0, "anh": "kn_quat_nam_4"},
	],
}
const TIEU := {
	"don_thuong": true,
	"hoi_tieu": true,      # phi tiêu cắm lại trên đất, gọi về được: chien_dau/hoi_tieu.gd
	"tu_the": preload("res://chien_dau/tu_the_tieu.gd").BANG,
	"ra": preload("res://chien_dau/chieu_moi_tieu.gd"),
	"chieu": [
		{"ten": "Ghim Lửa", "noi_luc": 12.0, "hoi": 4.0, "anh": "kn_tieu_nam_1"},
		{"ten": "Năm Ngả Cùng Về", "noi_luc": 16.0, "hoi": 6.0, "anh": "kn_tieu_nam_3"},
		{"ten": "Tay Không Bắt Tiêu", "noi_luc": 28.0, "hoi": 22.0, "anh": "kn_tieu_nam_5"},
		{"ten": "Trọn Một Vòng", "noi_luc": 22.0, "hoi": 9.0, "anh": "kn_tieu_nu_2"},
		{"ten": "Vạn Tiêu Quy Tâm", "noi_luc": 36.0, "hoi": 16.0, "anh": "kn_tieu_nu_4"},
	],
}
## Bản Hồi Tiêu trước (chiêu 1 cắm, chiêu 2 gọi về, chiêu 3 tự ném lại; không dùng lẻ được), cất kho, chưa dùng.
const TIEU_BAN2 := {
	"don_thuong": true,
	"hoi_tieu": "res://chien_dau/hoi_tieu_ban2.gd",      # phi tiêu cắm lại trên đất, gọi về được: chien_dau/hoi_tieu.gd
	"tu_the": preload("res://chien_dau/tu_the_tieu_ban2.gd").BANG,
	"ra": preload("res://chien_dau/chieu_moi_tieu_ban2.gd"),
	"chieu": [
		{"ten": "Ghim Lửa", "noi_luc": 12.0, "hoi": 3.5, "anh": "kn_tieu_nam_1"},
		{"ten": "Gọi Về", "noi_luc": 14.0, "hoi": 5.0, "anh": "kn_tieu_nam_3"},
		{"ten": "Tay Không Bắt Tiêu", "noi_luc": 28.0, "hoi": 22.0, "anh": "kn_tieu_nam_5"},
		{"ten": "Trọn Một Vòng", "noi_luc": 22.0, "hoi": 9.0, "anh": "kn_tieu_nu_2"},
		{"ten": "Vạn Tiêu Quy Tâm", "noi_luc": 36.0, "hoi": 16.0, "anh": "kn_tieu_nu_4"},
	],
}
## Bản chơi thử đầu của Tiêu, cất kho, chưa dùng.
const TIEU_BAN1 := {
	"don_thuong": true,
	"ra": preload("res://chien_dau/chieu_moi_tieu_ban1.gd"),
	"chieu": [
		{"ten": "Châm Ngòi", "noi_luc": 14.0, "hoi": 4.0, "anh": "kn_tieu_nam_1"},
		{"ten": "Tiêu Mặt Trời", "noi_luc": 22.0, "hoi": 10.0, "anh": "kn_tieu_nu_2"},
		{"ten": "Dẫn Hỏa", "noi_luc": 20.0, "hoi": 8.0, "anh": "kn_tieu_nam_3"},
		{"ten": "Mưa Tàn Lửa", "noi_luc": 24.0, "hoi": 10.0, "anh": "kn_tieu_nu_3"},
		{"ten": "Hơi Nóng", "noi_luc": 28.0, "hoi": 22.0, "anh": "kn_tieu_nam_5"},
	],
}
const DAN := {
	"don_thuong": true,
	"khien_an": true,      # không vẽ mấy mảnh khiên vàng bay quanh người (rối với nốt đá trên khuông); khiên còn bao nhiêu xem vạch vàng trên thanh máu
	"tu_the": preload("res://chien_dau/tu_the_dan.gd").BANG,
	"ra": preload("res://chien_dau/chieu_moi_dan.gd"),
	"chieu": [
		{"ten": "Ngũ Âm Ấn", "noi_luc": 14.0, "hoi": 5.0, "anh": "kn_dan_da_1"},
		{"ten": "Vuốt Dây", "noi_luc": 18.0, "hoi": 7.0, "anh": "kn_dan_da_2"},
		{"ten": "Khuông Nhạc Đá", "noi_luc": 30.0, "hoi": 20.0, "anh": "kn_dan_da_3"},
		{"ten": "Chuông Đá", "noi_luc": 22.0, "hoi": 9.0, "anh": "kn_dan_da_4"},
		{"ten": "Địa Thủ Gảy Đàn", "noi_luc": 34.0, "hoi": 14.0, "anh": "kn_dan_da_5"},
	],
}
## Bản Nối Dây (buộc dây đàn vào bầy quái), cất kho 31/12/2026, chưa dùng.
const DAN_BAN2 := {
	"don_thuong": true,
	"day_dan": true,      # quái bị buộc dây đàn, đánh J, K một con thì cả chuỗi đau (chien_dau/day_dan.gd)
	"tu_the": preload("res://chien_dau/tu_the_dan_ban2.gd").BANG,
	"ra": preload("res://chien_dau/chieu_moi_dan_ban2.gd"),
	"chieu": [
		{"ten": "Trạm Này Gọi Trạm Kia", "noi_luc": 14.0, "hoi": 5.0, "anh": "kn_dan_nu_5"},
		{"ten": "Bảy Dây Một Mối", "noi_luc": 18.0, "hoi": 8.0, "anh": "kn_dan_nu_3"},
		{"ten": "Khúc Giữ Thành", "noi_luc": 30.0, "hoi": 22.0, "anh": "kn_dan_nam_3"},
		{"ten": "Dộng Nhịp", "noi_luc": 22.0, "hoi": 8.0, "anh": "kn_con_nam_4"},
		{"ten": "Cả Dãy Tường Thành Đàn", "noi_luc": 38.0, "hoi": 16.0, "anh": "kn_dan_nam_2"},
	],
}
## Bản chơi thử đầu của Đàn, cất kho, chưa dùng.
const DAN_BAN1 := {
	"don_thuong": true,
	"ra": preload("res://chien_dau/chieu_moi_dan_ban1.gd"),
	"chieu": [
		{"ten": "Dội Âm", "noi_luc": 15.0, "hoi": 5.0, "anh": "kn_dan_nu_5"},
		{"ten": "Dây Đất", "noi_luc": 18.0, "hoi": 8.0, "anh": "kn_dan_nu_3"},
		{"ten": "Khúc Thách Đấu", "noi_luc": 20.0, "hoi": 10.0, "anh": "kn_riu_nu_2"},
		{"ten": "Địa Chấn Khúc", "noi_luc": 22.0, "hoi": 8.0, "anh": "kn_con_nam_4"},
		{"ten": "Khiên Cộng Hưởng", "noi_luc": 32.0, "hoi": 22.0, "anh": "kn_dan_nam_3"},
	],
}

const BO := {
	"kim_kiem_nam": KIEM,
	"kim_kiem": KIEM,
	"moc_cung": CUNG,
	"moc_cung_nu": CUNG,
	"thuy_truong": TRUONG,
	"thuy_truong_nu": TRUONG,
	"hoa_dai_dao": DAO,
	"hoa_dai_dao_nu": DAO,
	"tho_riu": RIU,
	"tho_riu_nu": RIU,
	"kim_giao": GIAO,
	"kim_giao_nu": GIAO,
	"moc_gay_nam": GAY,
	"moc_gay": GAY,
	"thuy_quat_nam": QUAT,
	"thuy_quat": QUAT,
	"hoa_tieu4_nam": TIEU,
	"hoa_tieu4": TIEU,
	"tho_dan_nam": DAN,
	"tho_dan_nu": DAN,
}
