extends RefCounted
## Tuyến nhiệm vụ cấp 1-5 của Hàn Liệt (Thương nam). Sườn: docs/nhiem_vu/so_bo_19_nguoi.md. Cách viết một nhiệm vụ: đầu tệp nhiem_vu.gd.
## Tập đâm (việc 1, 8) ở Doanh Trại; gác chặn sói (việc 3) ở Đồng Tuyết Trắng, ngay ngoài cổng trại.
## Tạm: bậc thềm thành chưa có bản đồ nên chỗ Thiết Hoành ngã xuống đặt ở Đồng Tuyết Trắng (cùng chỗ với tuyến Thẩm Dạ).

const TEN := "Hàn Liệt"
const TRAI := "res://canh/kim/doanh_trai/doanh_trai.tscn"
const DONG_TUYET := "res://canh/kim/dong_tuyet/dong_tuyet.tscn"
const DAI := "res://canh/kim/dai_tuyen_nguoi/dai_tuyen_nguoi.tscn"
const KIM_DIEN := "res://canh/kim/kim_dien/kim_dien.tscn"
const COC := "res://ui/nhiem_vu/kich_coc.gd"
const GIU_HANG := "res://ui/nhiem_vu/kich_giu_hang.gd"
const DUA_DAN := "res://ui/nhiem_vu/kich_dua_dan.gd"
const CAM_CU := "res://ui/nhiem_vu/kich_cam_cu.gd"
const CAN_NGAN := "res://ui/nhiem_vu/kich_can_ngan.gd"
const LINH_GAC := ["GacBac0", "GacBac1", "GacNam0", "GacNam1"]
const THIET_HOANH := Vector3(-14, 0, -21)

const NGUOI := {
	"NvLinhMoiTrai": {"ten": "Lính Mới", "cd": "linh_thanh", "anh": "linh_thanh", "canh": TRAI, "cho": Vector3(-3.4, 0, 11.0), "huong": "xuong",
		"tu": ["nhat_nghin", -1], "den": ["tam_mua", -1], "loi": ["Em đếm giúp anh nhé!"]},
	"NvLinhMoi": {"ten": "Lính Mới", "cd": "linh_thanh", "anh": "linh_thanh", "canh": DONG_TUYET, "cho": Vector3(-3.0, 0, 30.0), "huong": "xuong",
		"tu": ["tam_mua", 0], "den": ["ba_nhat", 2], "nghi": [["giu_hang", 0]], "loi": ["Em gác đây, anh cứ đi đi!"]},
	"NvTrongTai": {"ten": "Trọng Tài", "cd": "trong_tai", "anh": "trong_tai", "canh": DAI, "cho": Vector3(-6.2, 0, -7.6), "huong": "xuong",
		"tu": ["ba_nhat", -1], "den": ["ba_nhat", 3], "loi": ["Đánh cho đẹp vào."]},
	"NvThanhLoan": {"ten": "Cố Thanh Loan", "cd": "co_thanh_loan", "anh": "co_thanh_loan", "canh": DAI, "cho": Vector3(10.6, 0, -9.0), "huong": "trai",
		"tu": ["ba_nhat", -1], "den": ["giu_lenh", 0], "loi": ["Một nhát thôi à? Được."]},
	"NvThietHoanh": {"ten": "Thiết Hoành", "cd": "thiet_hoanh", "anh": "thiet_hoanh", "canh": DAI, "cho": Vector3(-10.6, 0, -9.0), "huong": "phai",
		"tu": ["ba_nhat", -1], "den": ["giu_lenh", 0], "loi": ["Đánh đi! Bánh ta để phần cho."]},
	"NvLinhMoiDai": {"ten": "Lính Mới", "cd": "linh_thanh", "anh": "linh_thanh", "canh": DAI, "cho": Vector3(2.4, 0, 7.4), "huong": "xuong",
		"tu": ["giu_lenh", 4], "den": ["quay_lai", 3], "loi": ["Em đứng đây. Em không bỏ chỗ đâu."]},
	"NvLinhMoiDem": {"ten": "Lính Mới", "cd": "linh_thanh", "anh": "linh_thanh", "canh": TRAI, "cho": Vector3(-6.0, 0, 10.0), "huong": "phai",
		"tu": ["hang_khong", -1], "loi": ["Mai em lại gác với anh."]},
}

const BAY := [
	{"canh": DONG_TUYET, "tu": ["quay_lai", 0], "den": ["hang_khong", -1], "cho": THIET_HOANH, "hinh": "nguoi", "anh": "thiet_hoanh", "hang": 1},
	{"canh": DONG_TUYET, "tu": ["quay_lai", 0], "den": ["quay_lai", 9], "cho": THIET_HOANH + Vector3(-2.6, 0, -1.0), "hinh": "nguoi", "anh": "linh_ma_cung", "hang": 2, "nam": true},
	{"canh": DONG_TUYET, "tu": ["quay_lai", 0], "den": ["quay_lai", 9], "cho": THIET_HOANH + Vector3(-1.5, 0, 1.9), "hinh": "nguoi", "anh": "linh_ma_cung", "hang": 2, "nam": true, "lat": true},
	{"canh": DONG_TUYET, "tu": ["quay_lai", 0], "den": ["quay_lai", 9], "cho": THIET_HOANH + Vector3(2.7, 0, -0.9), "hinh": "nguoi", "anh": "linh_ma_cung", "hang": 2, "nam": true},
	{"canh": DONG_TUYET, "tu": ["quay_lai", 0], "den": ["quay_lai", 9], "cho": THIET_HOANH + Vector3(3.4, 0, 1.4), "hinh": "nguoi", "anh": "linh_ma_cung", "hang": 2, "nam": true, "lat": true},
	{"canh": DAI, "tu": ["giu_lenh", 2], "den": ["giu_lenh", 3], "cho": Vector3(-2.4, 0, 8.0), "hinh": "nguoi", "anh": "thi_sinh_nu", "hang": 0},
	{"canh": DAI, "tu": ["giu_lenh", 2], "den": ["giu_lenh", 3], "cho": Vector3(-0.9, 0, 8.0), "hinh": "nguoi", "anh": "thi_sinh_nam", "hang": 0},
	{"canh": DAI, "tu": ["giu_lenh", 2], "den": ["giu_lenh", 3], "cho": Vector3(0.9, 0, 8.0), "hinh": "nguoi", "anh": "linh_thanh", "hang": 0},
	{"canh": DAI, "tu": ["giu_lenh", 2], "den": ["giu_lenh", 3], "cho": Vector3(2.4, 0, 8.0), "hinh": "nguoi", "anh": "de_tu_nu", "hang": 0},
]

const NHIEM_VU := [
	{"ma": "nhat_nghin", "ten": "Nhát thứ một nghìn", "kn": 100,
		"giao": {"canh": TRAI, "nut": "NvLinhMoiTrai", "ten": "Lính Mới",
			"loi": ["Anh Liệt! Em đếm giúp anh rồi, sáng nay được chín trăm chín mươi bảy nhát.", "Còn ba nhát nữa thôi. Cọc em dựng sẵn cho anh kia kìa."]},
		"buoc": [
			{"loai": "kich", "canh": TRAI, "cho": Vector3(0, 0, 6), "lui": Vector3(0, 0, 11), "hud": "Tập đâm thẳng", "kich": COC, "chieu": 0, "thang": 0.8,
				"bo": [[Vector3(-1.6, 0, 0), Vector3(0, 0, 0), Vector3(1.6, 0, 0)], [Vector3(0, 0, -1.6), Vector3(0, 0, 0), Vector3(0, 0, 1.6)], [Vector3(-1.2, 0, 1.2), Vector3(0, 0, 0), Vector3(1.2, 0, -1.2)]],
				"nhac": "Đứng sao cho ba cọc thẳng một hàng trước mặt, rồi bấm 1: Long Thương Xuyên Vân.", "sai": "Chưa xuyên đủ ba cọc. Đứng thẳng hàng với cả ba rồi đâm lại.",
				"dem_tu": 998, "dong": "xuyên %d/%d cọc",
				"moi": {"nhac": "Đứng sao cho ba cọc thẳng một hàng trước mặt, rồi bấm 1: Phá Quan."}},
		],
		"tra": {"canh": TRAI, "nut": "NvLinhMoiTrai", "ten": "Lính Mới",
			"loi": ["Một nghìn! Một nhát xuyên cả ba cọc, em nhìn còn không kịp.", [TEN, "Đứng đúng chỗ thì đâm mới trúng. Thế thôi."]]}},
	{"ma": "tam_mua", "ten": "Tám mùa tua đỏ", "kn": 250,
		"giao": {"canh": TRAI, "nut": "NvLinhMoiTrai", "ten": "Lính Mới",
			"loi": ["Anh ơi, bao giờ em mới được buộc tua đỏ như anh?", [TEN, "Giữ tường qua một mùa đông. Để anh ra ngoài đồng hỏi mấy người kia, rồi kể cậu nghe."], "Em cũng sắp ra đấy thay gác. Gặp anh ngoài cổng trại nhé!"]},
		"buoc": [
			{"loai": "noi", "hud": "Hỏi chuyện tua đỏ", "nguoi": [
				{"canh": DONG_TUYET, "nut": "LinhDongTuyet", "ten": "Lính Hai Mùa", "cau": "Tua của cậu mấy mùa rồi?",
					"loi": ["Hai. Mùa đầu em khóc suốt, nước mắt đông lại trên má luôn."]},
				{"canh": DONG_TUYET, "nut": "LinhDongTuyet2", "ten": "Lính Năm Mùa", "cau": "Hàng của anh hồi đầu mấy người?",
					"loi": ["Mười hai. Giờ còn bốn.", "Tua thì ai cũng thấy. Tám người kia thì chẳng ai hỏi."]},
				{"canh": DONG_TUYET, "nut": "NguoiBaySoi", "ten": "Người Bẫy Sói", "cau": "Bác có thấy ai bán tua đỏ không?",
					"loi": ["Tôi bán da sói bốn chục năm. Chưa thấy ai bán cái tua ấy bao giờ."]},
			]},
		],
		"tra": {"canh": DONG_TUYET, "nut": "NvLinhMoi", "ten": "Lính Mới",
			"loi": ["Anh tám mùa rồi. Thế hàng của anh còn mấy người?"],
			"hoi": [["Đếm người còn, đừng đếm người mất.", ["Dạ. Em nhớ rồi."]], ["Còn một chỗ trống cho cậu.", ["Vậy em đứng cạnh anh nhé!"]]]}},
	{"ma": "giu_hang", "ten": "Giữ hàng", "kn": 450,
		"giao": {"canh": DONG_TUYET, "nut": "NvLinhMoi", "ten": "Lính Mới",
			"loi": ["Sói kéo tới kìa anh! Cả bầy luôn!", "Hàng mình có ba người. Anh đứng giữa nhé, đừng đi đâu đấy!"]},
		"buoc": [
			{"loai": "kich", "canh": DONG_TUYET, "cho": Vector3(0, 0, 27), "lui": Vector3(0, 0, 27), "hud": "Giữ hàng", "kich": GIU_HANG, "do": "Hàng vỡ rồi. Đứng dậy, vào lại hàng!",
				"huong": Vector3(0, 0, -1), "dong_doi": [["linh_tuan", Vector3(-1.9, 0, 0)], ["linh_thanh", Vector3(1.9, 0, 0)]],
				"nhac": "Đứng trong vòng sáng. Bạn đâm thì cả hàng cùng đâm. Bước ra ngoài là người bên cạnh bị cắn.",
				"dot": [[["soi", Vector3(-2, 0, -8)], ["soi", Vector3(2.5, 0, -8.5)]],
					[["soi", Vector3(-6, 0, -6)], ["soi", Vector3(0, 0, -8.5)], ["soi", Vector3(6, 0, -6)]],
					[["soi", Vector3(-6, 0, -5.5)], ["soi", Vector3(-2, 0, -8.5)], ["soi", Vector3(2, 0, -8.5)], ["soi", Vector3(6, 0, -5.5)]]]},
		],
		"tra": {"canh": DONG_TUYET, "nut": "NvLinhMoi", "ten": "Lính Mới",
			"loi": ["Không ai bị cắn! Em đâm trúng một con, anh thấy không?", [TEN, "Thấy. Mà cậu không bỏ chỗ, thế mới giỏi."]]}},
	{"ma": "hai_ben", "ten": "Thiếu người hai bên", "kn": 600,
		"giao": {"canh": DONG_TUYET, "nut": "NvLinhMoi", "ten": "Lính Mới",
			"loi": ["Anh đâm giỏi thế, sao không lên đài thi?", [TEN, "Phải xin đoàn trưởng đã. Ông ấy đang ở Kim Điện."]]},
		"buoc": [
			{"loai": "noi", "hud": "Xin Thiết Hoành", "nguoi": [{"canh": KIM_DIEN, "nut": "DoanTruongThuong", "ten": "Thiết Hoành", "cau": "Đoàn trưởng, cho tôi lên đài.",
				"loi": ["Ha ha! Ăn gì chưa đã? Rồi, đứng đấy ta nói cho nghe.", "Mày đâm giỏi nhất ta từng thấy. Nhưng thiếu người đứng hai bên thì mày không biết đặt chân ở đâu."],
				"hoi": [["Vậy tôi học đứng một mình.", ["Học không được đâu. Phải ngã vài lần mới biết."]], ["Tôi chỉ biết đâm thẳng.", ["Thì cứ đâm thẳng. Thử xem tới đâu."]]],
				"het": ["Đi ghi danh đi, bảo là ta cho. Cầm theo cái bánh này!"]}]},
		],
		"tra": {"canh": DAI, "nut": "TruongLaoGhi", "ten": "Trưởng Lão Ghi Danh", "cau": "Ghi cho tôi một tên.",
			"loi": ["Hàn Liệt, Thiên Cương Môn. Tám mùa tua đỏ mà giờ mới lên đài?", [TEN, "Trước giờ hàng thiếu người, không đi được."]]}},
	{"ma": "ba_nhat", "ten": "Ba nhát", "kn": 1400,
		"giao": {"canh": DAI, "nut": "TruongLaoGhi", "ten": "Trưởng Lão Ghi Danh", "cau": "Tới lượt tôi chưa?",
			"loi": ["Tới rồi. Ba trận, thua thì đánh lại ngay trận đó.", "Dưới kia họ đang cá xem cậu kết thúc bằng nhát nào đấy."]},
		"buoc": [
			{"loai": "ha", "canh": DAI, "quai": ["nv_cong_tu"], "so": 1, "dau": true, "hud": "Trận 1: Công tử họ Kim", "cho": Vector3(3.5, 0, -4.5), "lui": Vector3(-3, 0, -4.5),
				"nhac": "Đánh cho yếu đi, rồi kết thúc bằng chiêu 1.", "phuc": "Công tử họ Kim: “Một nhát thôi á? Ta còn chưa hô tên chiêu mà!”", "tha": [["nv_cong_tu", Vector3(3.5, 0, -4.5)]]},
			{"loai": "ha", "canh": DAI, "quai": ["nv_thien_cuong"], "so": 1, "dau": true, "hud": "Trận 2: Lính Thiên Cương", "cho": Vector3(3.5, 0, -4.5), "lui": Vector3(-3, 0, -4.5),
				"nhac": "Người cùng hàng, cùng một thế đâm. Ai đứng đúng chỗ hơn thì thắng.", "phuc": "Lính Thiên Cương: “Cùng một nhát ấy, sao anh đâm xa thế?”", "tha": [["nv_thien_cuong", Vector3(3.5, 0, -4.5)]]},
			{"loai": "ha", "canh": DAI, "quai": ["nv_van_kiem"], "so": 1, "dau": true, "hud": "Trận 3: Đệ tử Vạn Kiếm", "cho": Vector3(3.5, 0, -4.5), "lui": Vector3(-3, 0, -4.5),
				"nhac": "Hắn lướt rất nhanh. Chờ hắn hết đà rồi đâm.", "phuc": "Đệ tử Vạn Kiếm: “Đâm thẳng mà không đỡ được. Tôi phục.”", "tha": [["nv_van_kiem", Vector3(3.5, 0, -4.5)]],
				"nua": [["Thiết Hoành", "Liệt! Chân trái mày đang chừa chỗ cho ai đấy?"], [TEN, "...Quen chân thôi, đoàn trưởng."]]},
		],
		"tra": {"canh": DAI, "nut": "NvTrongTai", "ten": "Trọng Tài",
			"loi": ["Đủ ba trận! Đoàn trưởng cậu cười rung cả ghế kìa.", [TEN, "Đứng một mình trên này trống quá."]]}},
	{"ma": "giu_lenh", "ten": "“Giữ hàng!”", "kn": 1200, "tu_tra": true, "giu": "Lệnh là giữ hàng. Không bỏ đi lúc này được!",
		"giao": {"canh": DAI, "nut": "NvThietHoanh", "ten": "Thiết Hoành",
			"loi": ["Khá! Thấy chưa, đứng một mình cũng có chết đâu.", "Lại đây ăn bánh đã. Rồi ta với mày nói chuyện vào hàng nào."]},
		"buoc": [
			{"loai": "nghe", "canh": DAI, "hud": "Có chuyện rồi!", "nhin": Vector3(0, 0, -6),
				"loi": [["Tiếng Trong Đám Đông", "Khói! Phía Kiếm Trủng có khói!"], ["Thiết Hoành", "Thanh Loan, bà nhanh chân hơn. Đi đi. Còn Liệt! Giữ hàng! Đưa đám trẻ ra khỏi đây!"], [TEN, "Rõ!"]]},
			{"loai": "kich", "canh": DAI, "hoang": DAI, "chua_hai": true, "kn": 4450, "cho": Vector3(0, 0, 7), "lui": Vector3(0, 0, 7.4), "hud": "Xếp đám trẻ vào hàng", "kich": DUA_DAN, "do": "Lính cùng hàng kéo bạn dậy. Đám trẻ đang chờ, quay lại đón họ.",
				"bao": "Đón bốn người trẻ, dẫn về xếp hàng trước cổng nam.", "hud_don": "Gọi đám trẻ", "hud_dan": "Dẫn về cổng nam", "vao": "Vào hàng!",
				"keu": ["Anh lính ơi!", "Đi đâu bây giờ?", "Tôi sợ!"], "theo": ["Tôi theo anh!", "Đứng sau anh nhé!", "Rõ!"],
				"cong": Vector3(0, 0, 8.0),
				"dan": [["thi_sinh_nu", Vector3(-11.8, 0, 3.0)], ["thi_sinh_nam", Vector3(-11.8, 0, -10.6)], ["linh_thanh", Vector3(11.8, 0, -10.6)], ["de_tu_nu", Vector3(11.8, 0, 3.0)]],
				"dot": [[1, [["nv_ma_cung", Vector3(3, 0, 4)]]], [2, [["nv_ma_cung", Vector3(5, 0, -1)]]], [3, [["nv_ma_cung", Vector3(-3, 0, 4)]]], [4, [["nv_ma_cung", Vector3(-2, 0, 5)]]]]},
			{"loai": "nghe", "canh": DAI, "hoang": DAI, "hud": "Kẻ cầm lưỡi hái",
				"loi": [["Đồng Vũ", "Một cây thương đứng chắn trước cả đám. Không sợ à?"], [TEN, "Sau lưng tôi còn người."]]},
			{"loai": "kich", "canh": DAI, "hoang": DAI, "cho": Vector3(0, 0, 2.0), "lui": Vector3(0, 0, 7.0), "giu": Vector3(0, 0, 6.2), "hud": "Đứng đầu hàng", "kich": CAM_CU, "do": "Người trong hàng đỡ bạn dậy. Vào lại chỗ!",
				"bao": "Đứng trong vòng sáng mà chặn hắn. Rời chỗ là hàng sau lưng không rút được."},
			{"loai": "nghe", "canh": DAI, "hud": "Ra hết rồi", "vang": DAI, "tru": LINH_GAC,
				"loi": [[TEN, "Đủ người. Ra hết rồi."], [TEN, "...Đoàn trưởng đâu?"]]},
		]},
	{"ma": "quay_lai", "ten": "Quay đầu lại", "kn": 2500, "tu_tra": true, "vang": DAI, "tru": LINH_GAC,
		"giao": {"canh": DAI, "nut": "NvLinhMoiDai", "ten": "Lính Mới",
			"loi": ["Anh Liệt... Đoàn trưởng ở ngoài chân thành, phía tây.", "Ông ấy không trả lời em."]},
		"buoc": [
			{"loai": "xem", "hud": "Ra chân thành tìm ông", "vat": [{"canh": DONG_TUYET, "nut": "NvOngTo", "cho": THIET_HOANH + Vector3(0, 0, 0.6), "hinh": "", "chu": "E  Báo cáo", "xa_them": 0.6,
				"loi": [[TEN, "Báo đoàn trưởng, hàng còn đủ. Tôi đưa họ ra hết rồi."], [TEN, "Ông trả lời đi chứ."]]}]},
			{"loai": "ha", "canh": DONG_TUYET, "quai": ["nv_ma_cung"], "so": 4, "hud": "Dọn lính Hắc Vực", "cho": Vector3(-14, 0, -13), "lui": Vector3(0, 0, -24), "do": "Lính cùng hàng kéo bạn về chân cổng.",
				"nhac": "Lính Hắc Vực còn sót lại. Đừng để chúng tới gần ông.",
				"tha": [["nv_ma_cung", Vector3(-19, 0, -13)], ["nv_ma_cung", Vector3(-9, 0, -13)], ["nv_ma_cung", Vector3(-16, 0, -9)], ["nv_ma_cung", Vector3(-12, 0, -9)]]},
			{"loai": "kich", "canh": DAI, "cho": Vector3(0, 0, 8.2), "hud": "Ngăn hai phái", "kich": CAN_NGAN, "hinh": ["linh_tuan", "de_tu_nam"],
				"nhac": "Hai phái sắp đánh nhau trước cổng nam. Đứng vào giữa họ!",
				"cai": [[0, "Đoàn trưởng các người bỏ chạy!"], [1, "Sư phụ ta đi chặn giặc!"], [0, "Đi giữ mộ thì có!"], [1, "Nói lại xem nào!"], [0, "Ông ấy chết rồi! Bà ta đâu?"], [1, "...Chúng ta cũng không biết."]]},
			{"loai": "nghe", "canh": DAI, "hud": "Hai bên im lặng", "loi": [[TEN, "Ông ấy còn chưa lạnh. Ai muốn đánh thì bước qua tôi trước."], [TEN, "...Về chỗ hết đi."]]},
		]},
	{"ma": "hang_khong", "ten": "Hàng không người", "kn": 4250, "sang": [TRAI, "dem"], "vang": TRAI,
		"giao": {"canh": TRAI, "nut": "NvLinhMoiDem", "ten": "Lính Mới",
			"loi": ["Hàng mình tám người. Đêm nay chỉ có anh với em thôi à?", [TEN, "Cậu ngồi nghỉ đi. Để tôi gác."]]},
		"buoc": [
			{"loai": "nghe", "canh": TRAI, "hud": "Tám chỗ trống", "cho": Vector3(0, 0, 9), "loi": [[TEN, "Bên trái bốn, bên phải bốn. Chỗ ai người nấy vẫn còn đây."]]},
			{"loai": "kich", "canh": TRAI, "cho": Vector3(0, 0, 5), "hud": "Tập chiêu 2", "kich": COC, "chieu": 1,
				"bo": [[Vector3(-3.85, 0, 0), Vector3(-2.75, 0, 0), Vector3(-1.65, 0, 0), Vector3(-0.55, 0, 0), Vector3(0.55, 0, 0), Vector3(1.65, 0, 0), Vector3(2.75, 0, 0), Vector3(3.85, 0, 0)]],
				"nhac": "Đứng trước giữa hàng cọc, bấm 2: Bách Điểm Thương Ảnh. Một mình đâm đủ tám chỗ.", "sai": "Chưa đủ tám cọc. Đứng giữa, cách hàng cọc vài bước rồi thử lại.",
				"dong": "Trúng %d/%d cọc",
				"moi": {"bo": [[Vector3(-1.2, 0, 0.5), Vector3(-0.4, 0, 0.5), Vector3(0.4, 0, 0.5), Vector3(1.2, 0, 0.5), Vector3(-1.2, 0, -0.5), Vector3(-0.4, 0, -0.5), Vector3(0.4, 0, -0.5), Vector3(1.2, 0, -0.5)]],
					"nhac": "Đứng trước giữa hai hàng cọc, bấm 2: Bão Mũi Thương. Một mình đâm đủ tám chỗ.", "sai": "Chưa đủ tám cọc. Đứng giữa, quay mặt vào cọc rồi thử lại."}},
		],
		"tra": {"canh": TRAI, "nut": "NvLinhMoiDem", "ten": "Lính Mới",
			"loi": ["Em thấy tám cây thương mọc lên hai bên anh! Như có người đứng đấy thật.", [TEN, "Ừ. Họ vẫn đứng đấy."]]}},
]
