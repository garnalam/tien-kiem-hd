extends RefCounted
## Tuyến nhiệm vụ cấp 1-5 của Thẩm Dạ (Kiếm nam). Truyện: docs/nhiem_vu/tham_da_1_5.md. Cách viết một nhiệm vụ: đầu tệp nhiem_vu.gd.
## Tạm: chưa có đường từ Kiếm Trủng xuống núi nên Thẩm Tùng đưa đi; Tuyết Lĩnh và bậc thềm thành chưa có bản đồ nên nhiệm vụ 3, 7 đặt ở
## Đồng Tuyết Trắng; Thẩm Tùng mượn hình ông lão giữ điện; đối thủ, lính Hắc Vực, Đồng Vũ đánh nhau bằng hình ghép (tools/nv_doi_thu.gd).

const TEN := "Thẩm Dạ"
const KIEM_TRUNG := "res://canh/kim/kiem_trung_chan_nui/kiem_trung_chan_nui.tscn"
const DONG_TUYET := "res://canh/kim/dong_tuyet/dong_tuyet.tscn"
const DAI := "res://canh/kim/dai_tuyen_nguoi/dai_tuyen_nguoi.tscn"
const VO_DUONG := "res://canh/kim/vo_duong/vo_duong.tscn"
const BONG := "res://ui/nhiem_vu/kich_bong.gd"
const CAM_CU := "res://ui/nhiem_vu/kich_cam_cu.gd"
const DUA_DAN := "res://ui/nhiem_vu/kich_dua_dan.gd"
const COC := "res://ui/nhiem_vu/kich_coc.gd"

const KIEM := "res://canh/kim/kiem_trung_chan_nui/"
const CHAT_KIEM := "VatThe/kiem_to_0_121/Hinh"
const CU_KIEM := Vector3(9.2, 0, -10.5)          # chỗ cắm cự kiếm vàng
const DAO_CAO := Vector3(15.8, 1.03, -19.7)      # đảo đá lơ lửng, chỗ cái bóng thứ hai đứng quay lưng
const LINH_GAC := ["GacBac0", "GacBac1", "GacNam0", "GacNam1"]      # sân vắng thì lính vẫn đứng gác (một người lo xe về Kinh Thành)
const THIET_HOANH := Vector3(-14, 0, -21)        # nơi Thiết Hoành đứng lại, dưới chân thành

## Người riêng của tuyến này, chỉ hiện từ bước `tu` tới hết bước `den` ([mã nhiệm vụ, số bước]; -1 = lúc chưa nhận; không có den = ở mãi).
const NGUOI := {
	"NvThamTung": {"ten": "Thẩm Tùng", "cd": "lao_giu_dien", "anh": "lao_giu_dien", "canh": KIEM_TRUNG, "cho": Vector3(-10, 0, -9.0), "huong": "xuong",
		"tu": ["quet_tuyet", -1], "loi": ["Mộ có cha trông rồi. Con cứ đi đi."],
		"dua": {"cau": "Cha đưa con xuống núi.", "canh": DONG_TUYET, "cong": "Tay"}},
	"NvBachNhan": {"ten": "Bạch Nhạn", "cd": "@kim_giao_nu", "anh": "@kim_giao_nu", "canh": DONG_TUYET, "cho": Vector3(-15.0, 0, 1.0), "huong": "trai",
		"tu": ["xuong_nui", 1], "den": ["xuong_nui", 1], "loi": ["Tôi đi báo đây!"], "bo_di": Vector3(1, 0, -1)},
	"NvDongVu": {"ten": "Người Trẻ Ở Góc", "cd": "ke_cam_hai", "anh": "ke_cam_hai", "canh": DAI, "cho": Vector3(-20.0, 0, 9.0), "huong": "phai",
		"tu": ["nguoi_con_song", 0], "den": ["ba_tran", 4], "loi": ["Thi tốt nhé."]},
	"NvTrongTai": {"ten": "Trọng Tài", "cd": "trong_tai", "anh": "trong_tai", "canh": DAI, "cho": Vector3(-6.2, 0, -7.6), "huong": "xuong",
		"tu": ["ba_tran", -1], "den": ["luoi_hai", -1], "loi": ["Đánh cho đẹp vào."]},
	"NvThanhLoan": {"ten": "Cố Thanh Loan", "cd": "co_thanh_loan", "anh": "co_thanh_loan", "canh": DAI, "cho": Vector3(10.6, 0, -9.0), "huong": "trai",
		"tu": ["ba_tran", -1], "den": ["luoi_hai", 0], "loi": ["Lo đánh đi."]},
	"NvThietHoanh": {"ten": "Thiết Hoành", "cd": "thiet_hoanh", "anh": "thiet_hoanh", "canh": DAI, "cho": Vector3(-10.6, 0, -9.0), "huong": "phai",
		"tu": ["ba_tran", -1], "den": ["luoi_hai", 0], "loi": ["Bánh còn mềm không? Ăn rồi hẵng đánh!"]},
	"NvTruongLao": {"ten": "Trưởng Lão Vạn Kiếm", "cd": "truong_lao_luat", "anh": "truong_lao_luat", "canh": DAI, "cho": Vector3(12.6, 0, -8.0), "huong": "trai",
		"tu": ["ba_tran", -1], "den": ["luoi_hai", 0], "loi": ["Chiêu ấy... lão không nhìn lầm đâu."]},
	"NvYenSuong": {"ten": "Yến Sương", "cd": "@kim_kiem", "anh": "@kim_kiem", "canh": DAI, "cho": Vector3(4.0, 0, -4.5), "huong": "trai",
		"tu": ["luoi_hai", -1], "den": ["luoi_hai", 0], "loi": ["Mời."], "bo_di": Vector3(1, 0, -0.6)},
	"NvHanLiet": {"ten": "Hàn Liệt", "cd": "@kim_giao", "anh": "@kim_giao", "canh": DAI, "cho": Vector3(3.0, 0, 7.4), "huong": "trai",
		"tu": ["luoi_hai", 4], "den": ["nua_banh", 0], "loi": ["Đi nhanh lên, tôi giữ chỗ này."]},
	"NvThanhLoanDem": {"ten": "Cố Thanh Loan", "cd": "co_thanh_loan", "anh": "co_thanh_loan", "canh": VO_DUONG, "cho": Vector3(-5.0, 0, 11.0), "huong": "xuong",
		"tu": ["nam_nhat", -1], "loi": ["Mai tới tập. Đừng tới sớm quá."]},
}

## Đồ chỉ bày cho thấy.
const BAY := [
	{"canh": KIEM_TRUNG, "tu": ["cai_bong", -1], "den": ["cai_bong", 0], "cho": CU_KIEM, "hinh": "luoi", "luoi": KIEM + "kiem_to_0.obj", "chat": CHAT_KIEM, "to": 1.35, "vang": true},
	{"canh": KIEM_TRUNG, "tu": ["cai_bong", 1], "den": ["quet_tuyet", 1], "cho": DAO_CAO, "hinh": "nguoi", "anh": "@kim_kiem_nam", "hang": 0, "bong": true},
	{"canh": DONG_TUYET, "tu": ["nua_banh", 1], "den": ["nam_nhat", -1], "cho": THIET_HOANH, "hinh": "nguoi", "anh": "thiet_hoanh", "hang": 1},
	{"canh": DONG_TUYET, "tu": ["nua_banh", 1], "den": ["nua_banh", 9], "cho": THIET_HOANH + Vector3(-2.6, 0, -1.0), "hinh": "nguoi", "anh": "linh_ma_cung", "hang": 2, "nam": true},
	{"canh": DONG_TUYET, "tu": ["nua_banh", 1], "den": ["nua_banh", 9], "cho": THIET_HOANH + Vector3(-1.5, 0, 1.9), "hinh": "nguoi", "anh": "linh_ma_cung", "hang": 2, "nam": true, "lat": true},
	{"canh": DONG_TUYET, "tu": ["nua_banh", 1], "den": ["nua_banh", 9], "cho": THIET_HOANH + Vector3(2.7, 0, -0.9), "hinh": "nguoi", "anh": "linh_ma_cung", "hang": 2, "nam": true},
	{"canh": DONG_TUYET, "tu": ["nua_banh", 1], "den": ["nua_banh", 9], "cho": THIET_HOANH + Vector3(3.4, 0, 1.4), "hinh": "nguoi", "anh": "linh_ma_cung", "hang": 2, "nam": true, "lat": true},
	{"canh": DONG_TUYET, "tu": ["nam_nhat", -1], "den": ["nam_nhat", -1], "cho": THIET_HOANH + Vector3(0.9, 0, 0.9), "hinh": "nua_banh"},
]

const NHIEM_VU := [
	{"ma": "cai_bong", "ten": "Cái bóng khó thắng nhất", "ngan": "Cái bóng khó thắng", "kn": 100, "tu_nhan": true, "tu_tra": true,
		"giao": {"canh": KIEM_TRUNG, "ten": "cái bóng", "cho": Vector3(3, 0, -8)},
		"buoc": [
			{"loai": "kich", "canh": KIEM_TRUNG, "cho": Vector3(3, 0, -8), "lui": Vector3(-3, 0, -8), "hud": "Đấu với cái bóng", "kich": BONG, "do": "Bóng kiếm biết giữ mình, và giữ cả người học."},
			{"loai": "xem", "hud": "Rút cự kiếm", "sang": [KIEM_TRUNG, "hung"], "vat": [{"canh": KIEM_TRUNG, "nut": "NvCuKiem", "cho": CU_KIEM, "xa_them": 0.8,
				"hinh": "luoi", "luoi": KIEM + "kiem_to_0.obj", "chat": CHAT_KIEM, "to": 1.35, "vang": true, "chu": "E  Rút kiếm",
				"loi": [[TEN, "Mười hai năm. Cuối cùng cũng thắng được ông."]]}]},
			{"loai": "nghe", "canh": KIEM_TRUNG, "hud": "Ngước nhìn lên", "sang": [KIEM_TRUNG, "hung"], "nhin": Vector3(14.5, 0, -17.5),
				"loi": [[TEN, "Trên đảo đá kia còn một người nữa. Đứng quay lưng, không nhúc nhích."]]},
		]},
	{"ma": "quet_tuyet", "ten": "Quét tuyết", "kn": 250, "sang": [KIEM_TRUNG, "sang"],
		"giao": {"canh": KIEM_TRUNG, "nut": "NvThamTung", "ten": "Thẩm Tùng",
			"loi": ["Dậy rồi à? Quét giúp cha năm thanh phía đông. Nhẹ tay, người ta đang ngủ."]},
		"buoc": [
			{"loai": "xem", "hud": "Phủi tuyết cho kiếm", "vat": [
				{"canh": KIEM_TRUNG, "nut": "NvChoTrong", "cho": CU_KIEM, "hinh": "", "chu": "E  Nhìn chỗ trống", "xa_them": 0.8, "o_lai": true,
					"loi": [[TEN, "Trống rồi. Nhìn lạ thật."]]},
				{"canh": KIEM_TRUNG, "nut": "NvKiemGay", "cho": Vector3(12.4, 0, -3.4), "hinh": "luoi", "luoi": KIEM + "kiem_to_9.obj", "chat": CHAT_KIEM, "chu": "E  Phủi tuyết", "tung_tuyet": true, "o_lai": true,
					"loi": [[TEN, "Người này dạy mình té. Té sao cho đứng dậy được."]]},
				{"canh": KIEM_TRUNG, "nut": "NvKiemManh", "cho": Vector3(17.4, 0, -7.2), "hinh": "luoi", "luoi": KIEM + "kiem_to_2.obj", "chat": CHAT_KIEM, "chu": "E  Phủi tuyết", "tung_tuyet": true, "o_lai": true,
					"loi": [[TEN, "Người này hay nhường. Mình chín tuổi đã biết."]]},
				{"canh": KIEM_TRUNG, "nut": "NvSongKiem", "cho": Vector3(22.6, 0, -8.6), "hinh": "luoi", "luoi": KIEM + "kiem_to_5.obj", "chat": CHAT_KIEM, "chu": "E  Phủi tuyết", "tung_tuyet": true, "o_lai": true,
					"loi": [[TEN, "Thanh kia đâu? Hỏi mãi ông ấy không trả lời."]]},
				{"canh": KIEM_TRUNG, "nut": "NvKiemLua", "cho": Vector3(24.6, 0, -3.6), "hinh": "luoi", "luoi": KIEM + "kiem_to_7.obj", "chat": CHAT_KIEM, "lua": true, "chu": "E  Phủi tuyết", "tung_tuyet": true, "o_lai": true,
					"loi": [[TEN, "Lụa này năm nào cũng có người lên thay. Mình chưa gặp người đó."]]},
			]},
		],
		"tra": {"canh": KIEM_TRUNG, "nut": "NvThamTung", "ten": "Thẩm Tùng",
			"loi": ["Nó chịu theo con rồi đấy à. Vậy thì xuống núi đi.", [TEN, "Xuống làm gì ạ?"], "Mười hai năm con toàn đánh với người chết. Xuống xem người sống đánh ra sao."],
			"hoi": [["Còn mộ ai trông?", ["Cha trông từ hồi chưa có con kia mà."]], ["Con sợ con thua.", ["Thua người sống thì hỏi lại được. Sướng hơn chứ."]]],
			"het": ["Bộ giáp này hồi trẻ cha thắng ba trận mới được đấy. Mặc vào, kẻo lạnh."]}},
	{"ma": "xuong_nui", "ten": "Xuống núi", "kn": 400, "sang": [KIEM_TRUNG, "sang"],
		"giao": {"canh": KIEM_TRUNG, "nut": "NvThamTung", "ten": "Thẩm Tùng",
			"loi": ["Đường xuống dạo này nhiều sói. Tới Bạch Ngọc thành thì tìm ông trưởng lão ghi danh.", "Cầm lấy gói này. Ông to lớn hay ghé đầu tháng gửi cho con. Vẫn bánh cũ.", "Đi, cha đưa con xuống tới chân núi."]},
		"buoc": [
			{"loai": "ha", "canh": DONG_TUYET, "quai": ["soi"], "so": 3, "hud": "Hạ sói đi lẻ", "cho": Vector3(-29, 0, -6),
				"tha": [["soi", Vector3(-36, 0, -9)], ["soi", Vector3(-29, 0, -4)], ["soi", Vector3(-22, 0, -8)]]},
			{"loai": "noi", "hud": "Gặp cô gái cầm thương", "nguoi": [{"canh": DONG_TUYET, "nut": "NvBachNhan",
				"loi": ["Này! Anh có thấy nhóm người nào đi trong tuyết mà không đốt lửa không?", [TEN, "Không đốt lửa thì chết cóng chứ."],
					"Đúng rồi! Vậy mà họ không chết. Tôi đi báo đây!"]}]},
			{"loai": "xem", "hud": "Xem dấu chân lạ", "vat": [{"canh": DONG_TUYET, "nut": "NvDauChan", "cho": Vector3(-8, 0, 20), "hinh": "dau_chan", "chu": "E  Xem dấu chân",
				"loi": [[TEN, "Chừng hai chục người. Ngủ giữa tuyết, không nhóm lửa."], [TEN, "Cô ấy nói thật."]]}]},
			{"loai": "ha", "canh": DONG_TUYET, "quai": ["soi"], "so": 5, "hud": "Hạ bầy sói", "cho": Vector3(-30, 0, 16)},
		],
		"tra": {"canh": DAI, "nut": "TruongLaoGhi", "ten": "Trưởng Lão Ghi Danh", "cau": "Cháu tới ghi danh.",
			"loi": ["Tên? Quê? Thầy là ai?", [TEN, "Thẩm Dạ. Kiếm Trủng. Thầy thì... chết cả rồi."], "Ờ. Chia buồn.", "Khoan. Cả là mấy người?"]}},
	{"ma": "nguoi_con_song", "ten": "Người còn sống", "kn": 600,
		"giao": {"canh": DAI, "nut": "TruongLaoGhi", "ten": "Trưởng Lão Ghi Danh", "cau": "Bao giờ tới lượt cháu?",
			"loi": ["Tên cậu lão ghi rồi. Phía trước còn mấy người nữa.", "Đứng không thì lạnh. Đi một vòng, hỏi chuyện người ta cho biết cái đài này là gì."]},
		"buoc": [
			{"loai": "noi", "hud": "Hỏi chuyện quanh đài", "nguoi": [
				{"canh": DAI, "nut": "GacNam0", "ten": "Lính Thiên Cương Môn", "cau": "Hai đoàn trưởng là người thế nào?",
					"loi": ["Bà Cố Thanh Loan ấy à? Đêm rằm nào cũng trốn việc. Kiêu lắm.", "Đoàn trưởng chúng tôi thì ăn chung nồi với lính."]},
				{"canh": DAI, "nut": "BaGia", "ten": "Bà Bán Khoai Nướng", "cau": "Bà xem đài này lâu chưa?",
					"loi": ["Năm ngoái có đứa thắng một trận rồi khóc suốt đêm. Thắng mà khóc, lạ không?", "Ăn khoai đi cháu."]},
				{"canh": DAI, "nut": "NvDongVu",
					"loi": ["Anh có nhớ tên ai từng thua trên đài này không?"],
					"hoi": [["Không.", []], ["Tôi mới tới lần đầu.", []]],
					"het": ["Ừ. Chẳng ai nhớ cả.", "Thi tốt nhé."]}]},
		],
		"tra": {"canh": DAI, "nut": "TruongLaoGhi", "ten": "Trưởng Lão Ghi Danh", "cau": "Cháu hỏi chuyện xong rồi.",
			"loi": ["Về rồi đấy à? Nghe được gì chưa?", [TEN, "Người thắng thì khóc. Người thua thì chẳng ai nhớ tên."], "Ừ. Vậy là cậu hiểu cái đài này rồi đấy."]}},
	{"ma": "ba_tran", "ten": "Ba trận", "kn": 900,
		"giao": {"canh": DAI, "nut": "TruongLaoGhi", "ten": "Trưởng Lão Ghi Danh", "cau": "Tới lượt cháu chưa ạ?",
			"loi": ["Tới lượt cậu. Ba trận, thắng đủ thì được nhận. Thua thì đánh lại ngay trận đó.", "Lên đài đi, trọng tài đang gọi tên cậu."]},
		"buoc": [
			{"loai": "noi", "hud": "Lên đài gặp trọng tài", "nguoi": [{"canh": DAI, "nut": "NvTrongTai",
				"loi": ["Thẩm Dạ, Kiếm Trủng! Chào hai vị đoàn trưởng đi.", [TEN, "Bà hay lên núi đêm rằm. Ông to lớn hay ghé đầu tháng. Là hai người ấy?"],
					"Ông Thiết Hoành đang làm bộ cắn một cái bánh kìa. Quen nhau à?"]}]},
			{"loai": "ha", "canh": DAI, "quai": ["nv_cong_tu"], "so": 1, "dau": true, "hud": "Trận 1: Công tử họ Kim", "cho": Vector3(3.5, 0, -4.5), "lui": Vector3(-3, 0, -4.5),
				"nhac": "Hắn hô tên chiêu xong mới đánh. Nghe hô thì né, rồi đánh lại.", "tha": [["nv_cong_tu", Vector3(3.5, 0, -4.5)]]},
			{"loai": "ha", "canh": DAI, "quai": ["nv_thien_cuong"], "so": 1, "dau": true, "hud": "Trận 2: Lính Thiên Cương", "cho": Vector3(3.5, 0, -4.5), "lui": Vector3(-3, 0, -4.5),
				"nhac": "Thương của hắn rất dài. Dùng chiêu 1 lướt qua bên hông.", "tha": [["nv_thien_cuong", Vector3(3.5, 0, -4.5)]]},
			{"loai": "ha", "canh": DAI, "quai": ["nv_van_kiem"], "so": 1, "dau": true, "hud": "Trận 3: Đệ tử Vạn Kiếm", "cho": Vector3(3.5, 0, -4.5), "lui": Vector3(-3, 0, -4.5),
				"nhac": "Hắn cũng biết chiêu 1! Chờ hắn lướt hết đà rồi hãy ra tay.", "tha": [["nv_van_kiem", Vector3(3.5, 0, -4.5)]],
				"nua": [["Trưởng Lão Vạn Kiếm", "Dừng! Chiêu đó là của sư phụ ta. Người mất ba mươi năm rồi. Ai dạy ngươi?"], [TEN, "Dạ, chính ông ấy."], ["Cố Thanh Loan", "Để nó đánh."]]},
		],
		"tra": {"canh": DAI, "nut": "NvTrongTai", "ten": "Trọng Tài",
			"loi": ["Đủ ba trận! Cả sân vỗ tay cho cậu kìa.", "Khoan xuống. Người giữ đài năm nay ra rồi: Yến Sương, Vạn Kiếm Tông."]}},
	{"ma": "luoi_hai", "ten": "Lưỡi hái", "kn": 1200, "tu_tra": true, "giu": "Người dân còn kẹt trong sân. Không bỏ đi lúc này được!",
		"giao": {"canh": DAI, "nut": "NvYenSuong", "ten": "Yến Sương",
			"loi": [[TEN, "Xin chỉ giáo."], "Mời."]},
		"buoc": [
			{"loai": "nghe", "canh": DAI, "hud": "Có chuyện rồi!", "nhin": Vector3(0, 0, -6),
				"loi": [["Tiếng Trong Đám Đông", "Khói! Phía Kiếm Trủng có khói!"], ["Thiết Hoành", "Bà nhanh chân hơn. Đi đi."], ["Tiếng Trong Đám Đông", "Bà Cố Thanh Loan bỏ chạy kìa!"]]},
			{"loai": "ha", "canh": DAI, "quai": ["nv_ma_cung"], "so": 6, "kn": 4450, "hoang": DAI, "hud": "Hạ lính Hắc Vực", "cho": Vector3(0, 0, 6), "lui": Vector3(0, 0, -4),
				"do": "Hàn Liệt kéo bạn ra sau hàng người.", "nhac": "Lính Hắc Vực xông vào khán đài!",
				"tha": [["nv_ma_cung", Vector3(-9, 0, 5)], ["nv_ma_cung", Vector3(9, 0, 5)], ["nv_ma_cung", Vector3(-3, 0, 6.6)], ["nv_ma_cung", Vector3(3, 0, 6.6)], ["nv_ma_cung", Vector3(-12, 0, 8)], ["nv_ma_cung", Vector3(12, 0, 8)]]},
			{"loai": "nghe", "canh": DAI, "hoang": DAI, "hud": "Kẻ cầm lưỡi hái", "loi": [["Đồng Vũ", "Kiếm đẹp đấy. Có ai nhớ tên ngươi chưa?"]]},
			{"loai": "kich", "canh": DAI, "hoang": DAI, "cho": Vector3(0, 0, -5), "lui": Vector3(0, 0, 7.4), "hud": "Giữ chân hắn", "kich": CAM_CU, "do": "Hàn Liệt kéo bạn ra, nghỉ một hơi rồi vào lại."},
			{"loai": "nghe", "canh": DAI, "hud": "Hắn quay đi", "vang": DAI, "tru": LINH_GAC,
				"loi": [[TEN, "Mấy ông ấy... lúc nào cũng chừa một bước lùi. Hắn thì không."], [TEN, "Tay hắn run bần bật. Hắn uống thuốc gì đó rồi quay đi."]]},
		]},
	{"ma": "nua_banh", "ten": "Nửa cái bánh", "kn": 2500, "tu_tra": true, "vang": DAI, "tru": LINH_GAC,
		"giao": {"canh": DAI, "nut": "NvHanLiet", "ten": "Hàn Liệt",
			"loi": ["Dậy được không? Đất dưới chân thành nứt ra rồi, có thứ gì chui lên.", "Còn năm người dân kẹt ngoài đó. Đoàn trưởng tôi đang chặn một mình phía tây."]},
		"buoc": [
			{"loai": "kich", "canh": DONG_TUYET, "cho": Vector3(0, 0, -16), "lui": Vector3(0, 0, -24), "hud": "Đưa dân vào thành", "kich": DUA_DAN, "do": "Hàn Liệt kéo bạn về chân cổng. Người dân đang chờ, quay lại đón họ.",
				"giu": "Còn người dân kẹt ngoài này. Đưa họ vào thành đã!",
				"keu": ["Cứu với!", "Ở đây này!", "Cứu tôi!"], "theo": ["Tôi theo cậu!", "Đi, đi mau!", "Cảm ơn cậu!"],
				"cong": Vector3(0, 0, -30),
				"dan": [["ba_gia", Vector3(-3, 0, -13)], ["tre_con", Vector3(4, 0, -11)], ["tieu_thu", Vector3(-8, 0, -11)], ["tho_mo", Vector3(8, 0, -13)], ["thu_sinh", Vector3(0, 0, -6)]],
				"dot": [[1, [["khi", Vector3(-5, 0, 1)], ["khi", Vector3(5, 0, 1)]]], [3, [["khi", Vector3(-5, 0, -2)], ["coc", Vector3(4, 0, 2)]]], [5, [["khi", Vector3(0, 0, -5)]]]]},      # [đón được mấy người thì thả, [loại, cách nhân vật bao xa]]
			{"loai": "xem", "hud": "Tìm Thiết Hoành", "vat": [{"canh": DONG_TUYET, "nut": "NvOngTo", "cho": THIET_HOANH + Vector3(0, 0, 0.6), "hinh": "", "chu": "E  Gọi ông", "xa_them": 0.6,
				"loi": [[TEN, "Bốn kẻ kia nằm cả rồi. Ông ơi?"], [TEN, "Ông vẫn đứng. Nhưng ông không còn thở nữa."]]}]},
			{"loai": "xem", "hud": "Nhặt gói giấy", "vat": [{"canh": DONG_TUYET, "nut": "NvGoiGiay", "cho": THIET_HOANH + Vector3(0.9, 0, 0.9), "hinh": "goi_giay", "chu": "E  Nhặt gói giấy",
				"loi": [[TEN, "Cùng loại giấy. Cùng loại bánh."]]}]},
			{"loai": "xem", "hud": "Bẻ đôi cái bánh", "vat": [{"canh": DONG_TUYET, "nut": "NvNuaBanh", "cho": THIET_HOANH + Vector3(0.9, 0, 0.9), "hinh": "nua_banh", "chu": "E  Đặt nửa cái bánh",
				"loi": [[TEN, "Cháu còn chưa kịp cảm ơn ông."]]}]},
		]},
	{"ma": "nam_nhat", "ten": "Năm nhát trong một hơi", "ngan": "Năm nhát một hơi", "kn": 4250, "sang": [VO_DUONG, "dem"], "vang": VO_DUONG,
		"giao": {"canh": VO_DUONG, "nut": "NvThanhLoanDem", "ten": "Cố Thanh Loan",
			"loi": [[TEN, "Cha cháu còn ở trên đó..."], "Ông ấy không sao. Ta vừa ở trên đó về.", "Cậu là đứa đêm nào cũng đánh nhau ầm ầm, không cho ai ngồi yên."],
			"hoi": [["Sao hôm nay bà bỏ đi?", ["Ta không trả lời được.", "Cảm ơn vì đã hỏi, thay vì chửi."]], ["Sao cháu thua hắn?", ["Vì thầy cậu toàn là người biết giữ mình. Hắn thì không giữ gì cả."]]],
			"het": ["Hắn không cần mạng. Cậu thì cần. Vậy phải nhanh hơn hắn."]},
		"buoc": [
			{"loai": "nghe", "canh": VO_DUONG, "hud": "Nghe chỉ dạy", "cho": Vector3(-5, 0, 11),
				"loi": [[TEN, "Có một ông dạy cháu đâm năm nhát. Cháu chưa bao giờ làm kịp."], ["Cố Thanh Loan", "Cậu thở mấy lần?"], [TEN, "...Năm."], ["Cố Thanh Loan", "Thở một lần thôi."]]},
			{"loai": "kich", "canh": VO_DUONG, "cho": Vector3(3, 0, 12), "hud": "Tập chiêu 2", "kich": COC,
				"moi": {"hud": "Tập chiêu 4", "chieu": 3, "tre": 1.2, "nhac": "Bấm 4: Phong Luân Kiếm. Đứng giữa năm cọc, để kiếm bay xoay quanh người chém đủ cả năm.", "dong": "Chiêu 4 trúng %d/%d cọc"}},
		],
		"tra": {"canh": VO_DUONG, "nut": "NvThanhLoanDem", "ten": "Cố Thanh Loan",
			"loi": ["Tuyết trên cả năm cọc rơi cùng một lúc. Được rồi, Vạn Kiếm Tông nhận cậu.", "Mai tới tập. Đừng tới sớm quá."]}},
]
