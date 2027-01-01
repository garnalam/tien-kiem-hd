extends RefCounted
## Tuyến nhiệm vụ cấp 1-5 của Bạch Nhạn (Thương nữ). Sườn: docs/nhiem_vu/so_bo_19_nguoi.md. Cách viết một nhiệm vụ: đầu tệp nhiem_vu.gd.
## Việc 1-3 ở Tuyết Lĩnh: con hạc trên đỉnh cạnh trạm gác, dấu vết dọc đường xuống, sói vây ở chân núi. Hạc vẽ tay ngay trong kich_hac.gd.

const TEN := "Bạch Nhạn"
const TUYET_LINH := "res://canh/kim/tuyet_linh/tuyet_linh.tscn"
const LANG_MO := "res://canh/kim/lang_tho_mo/lang_tho_mo.tscn"
const CHO_TUYET := "res://canh/kim/cho_tuyet/cho_tuyet.tscn"
const DONG_TUYET := "res://canh/kim/dong_tuyet/dong_tuyet.tscn"
const DAI := "res://canh/kim/dai_tuyen_nguoi/dai_tuyen_nguoi.tscn"
const HAC := "res://ui/nhiem_vu/kich_hac.gd"
const CAM_CU := "res://ui/nhiem_vu/kich_cam_cu.gd"
const COC := "res://ui/nhiem_vu/kich_coc.gd"
const LINH_GAC := ["GacBac0", "GacBac1", "GacNam0", "GacNam1"]
const LINH_THEO := ["linh_tuan", "linh_thanh", "linh_tuan"]

const NGUOI := {
	"NvThamDa": {"ten": "Người Đeo Cự Kiếm", "cd": "@kim_kiem_nam", "anh": "@kim_kiem_nam", "canh": DONG_TUYET, "cho": Vector3(-15.0, 0, 1.0), "huong": "xuong",
		"tu": ["chay_xuong", 1], "den": ["chay_xuong", 1], "loi": ["Tôi không thấy ai cả."], "bo_di": Vector3(1, 0, -0.4)},
	"NvTrongTai": {"ten": "Trọng Tài", "cd": "trong_tai", "anh": "trong_tai", "canh": DAI, "cho": Vector3(-6.2, 0, -7.6), "huong": "xuong",
		"tu": ["ba_tran_cau", -1], "den": ["tre_roi", -1], "loi": ["Đánh cho đẹp vào."]},
	"NvThanhLoan": {"ten": "Cố Thanh Loan", "cd": "co_thanh_loan", "anh": "co_thanh_loan", "canh": DAI, "cho": Vector3(10.6, 0, -9.0), "huong": "trai",
		"tu": ["ba_tran_cau", -1], "den": ["tre_roi", 0], "loi": ["Thương pháp này ta chưa thấy bao giờ."]},
	"NvThietHoanh": {"ten": "Thiết Hoành", "cd": "thiet_hoanh", "anh": "thiet_hoanh", "canh": DAI, "cho": Vector3(-10.6, 0, -9.0), "huong": "phai",
		"tu": ["ba_tran_cau", -1], "den": ["tre_roi", 0], "loi": ["Cây thương ấy hồi trước lính ai cũng chê nhẹ. Ha ha!"]},
	"NvHanLiet": {"ten": "Hàn Liệt", "cd": "@kim_giao", "anh": "@kim_giao", "canh": DAI, "cho": Vector3(3.0, 0, 7.4), "huong": "trai",
		"tu": ["tre_roi", 4], "den": ["chi_co_biet", 2], "loi": ["Tôi ở lại giữ chỗ này."]},
}

const BAY := []

const NHIEM_VU := [
	{"ma": "con_hac", "ten": "Con hạc", "kn": 100, "tu_nhan": true, "tu_tra": true,
		"giao": {"canh": TUYET_LINH, "ten": "trạm gác", "cho": Vector3(4, 0, -20)},
		"buoc": [
			{"loai": "nghe", "canh": TUYET_LINH, "hud": "Trạm gác Tuyết Lĩnh", "loi": [[TEN, "Ba mùa đông một mình trên này rồi. Cha cứ hỏi ai dạy con đánh thương."], [TEN, "Một con hạc. Nói ra chắc cha cười."]]},
			{"loai": "kich", "canh": TUYET_LINH, "cho": Vector3(-4, 0, -25), "lui": Vector3(-8, 0, -25), "sang": [TUYET_LINH, "hoi_tuong_nui"], "hud": "Bắt chước con hạc", "kich": HAC, "chieu": 0, "kieu": "tuyet", "gan": 1.7,
				"bo": [[Vector3(0, 0, 0)], [Vector3(5.0, 0, 1.0)], [Vector3(1.0, 0, 3.0)]],
				"nhac": "Mùa đông đầu tiên. Con hạc bật lên, bổ xuống đúng một điểm. Bấm 1 làm theo nó.", "sai": "Lệch rồi. Đứng cách ụ tuyết chừng bốn bước, quay mặt vào nó rồi bấm 1.",
				"moi": {"gan": 2.4, "nhac": "Mùa đông đầu tiên. Con hạc bật lên, bổ xuống đúng một điểm. Bấm 1: Phá Quan, lao tới đâm đúng điểm ấy."}},
			{"loai": "nghe", "canh": TUYET_LINH, "sang": [TUYET_LINH, "hoi_tuong_nui"], "hud": "Nhớ lại mùa đông ấy", "loi": [[TEN, "Mình ngã suốt cả mùa. Tới lúc hết ngã thì sói cũng hết dám lại gần."], [TEN, "Tua trắng này là lông nó rụng đấy."]]},
		]},
	{"ma": "khong_lua", "ten": "Người không đốt lửa", "kn": 250, "tu_nhan": true, "tu_tra": true,
		"giao": {"canh": TUYET_LINH, "ten": "dấu vết lạ", "cho": Vector3(22, 0, 15)},
		"buoc": [
			{"loai": "xem", "hud": "Xem dấu vết lạ", "vat": [
				{"canh": TUYET_LINH, "nut": "NvBepLanh", "cho": Vector3(22, 0, 15), "hinh": "bep_lanh", "chu": "E  Sờ thử bếp", "o_lai": true,
					"loi": [[TEN, "Củi xếp sẵn mà không đốt. Họ ngồi quanh cái bếp lạnh này cả đêm."]]},
				{"canh": TUYET_LINH, "nut": "NvDauChan", "cho": Vector3(-16, 0, 15), "hinh": "dau_chan", "chu": "E  Đếm dấu chân", "o_lai": true,
					"loi": [[TEN, "Hai mươi mốt người. Bước đều như lính, mà không phải lính mình."]]},
				{"canh": TUYET_LINH, "nut": "NvManhAo", "cho": Vector3(1, 0, 31), "hinh": "manh_ao", "chu": "E  Nhặt mảnh áo", "o_lai": true,
					"loi": [[TEN, "Vải đen, viền đỏ. Ở vùng này không ai mặc thế cả."]]}]},
			{"loai": "nghe", "canh": TUYET_LINH, "hud": "Phải đi báo", "loi": [[TEN, "Đêm nào họ cũng gần thành hơn một chút. Phải báo cho dưới đó biết!"]]},
		]},
	{"ma": "chay_xuong", "ten": "Chạy xuống núi", "kn": 400, "tu_nhan": true, "tu_tra": true,
		"giao": {"canh": TUYET_LINH, "ten": "bầy sói", "cho": Vector3(0, 0, 17)},
		"buoc": [
			{"loai": "ha", "canh": TUYET_LINH, "quai": ["soi"], "so": 6, "hud": "Phá vòng vây sói", "cho": Vector3(0, 0, 17), "giu": "Bầy sói chặn hết đường. Hạ chúng đã!",
				"nhac": "Sói vây kín rồi. Bấm 1 nhảy ra khỏi vòng vây rồi đánh lại.",
				"moi": {"nhac": "Sói vây kín rồi. Bấm 3: Quét Trận, hất ngã cả vòng rồi đánh lại."},
				"tha": [["soi", Vector3(-6, 0, 17)], ["soi", Vector3(-4, 0, 21)], ["soi", Vector3(3, 0, 21.5)], ["soi", Vector3(6, 0, 17.5)], ["soi", Vector3(4, 0, 13)], ["soi", Vector3(-4, 0, 14)]]},
			{"loai": "noi", "hud": "Hỏi người đi đường", "nguoi": [{"canh": DONG_TUYET, "nut": "NvThamDa",
				"loi": [[TEN, "Này! Anh có thấy nhóm người nào đi trong tuyết mà không đốt lửa không?"], "Không đốt lửa thì chết cóng chứ.", [TEN, "Đúng rồi! Vậy mà họ không chết. Tôi đi báo đây!"]]}]},
		]},
	{"ma": "khong_tin", "ten": "Không ai tin", "kn": 600, "tu_nhan": true,
		"giao": {"canh": DONG_TUYET, "ten": "người gác thành", "cho": Vector3(0, 0, -25)},
		"buoc": [
			{"loai": "noi", "hud": "Đi báo tin", "nguoi": [
				{"canh": DAI, "nut": "GacNam0", "ten": "Lính Thiên Cương Môn", "cau": "Có người lạ đang tới gần thành!",
					"loi": ["Người lạ thì đầy, hôm nay thi mà. Họ làm gì cô?", [TEN, "Họ đi trong tuyết mà không đốt lửa."]],
					"hoi": [["Tôi đếm được hai mươi mốt người.", ["Cô ở trên núi một mình lâu quá rồi đấy."]], ["Anh ra xem dấu chân đi!", ["Bỏ gác đi xem dấu chân à? Cô nghĩ sao vậy?"]]]},
				{"canh": CHO_TUYET, "nut": "BanTra", "ten": "Người Bán Trà", "cau": "Bác có thấy ai mặc áo đen viền đỏ không?",
					"loi": ["Có. Mấy hôm nay có người mua trà. Lạ cái là gọi trà nóng rồi để nguội mới uống.", [TEN, "Bác báo lính chưa?"], "Người ta trả tiền đàng hoàng, báo cái gì?"]},
				{"canh": LANG_MO, "nut": "LinhGacGia", "ten": "Lính Gác Già", "cau": "Cha, có người lạ dưới chân Tuyết Lĩnh.",
					"loi": ["Không đốt lửa á? Cha gác trên ấy hai chục năm, chưa thấy bao giờ.", [TEN, "Con đếm rồi mà cha."], "Hay con mệt quá? Cha không dám nói với ai đâu, họ cười cho."]}]},
		],
		"tra": {"canh": DAI, "nut": "TruongLaoGhi", "ten": "Trưởng Lão Ghi Danh", "cau": "Cháu cần gặp hai vị đoàn trưởng.",
			"loi": ["Ai cũng cần gặp họ cả. Nhưng thắng ba trận trên đài thì được nói trước mặt họ một câu.", [TEN, "Một câu là đủ."]]}},
	{"ma": "ba_tran_cau", "ten": "Ba trận đổi một câu", "kn": 1000,
		"giao": {"canh": DAI, "nut": "TruongLaoGhi", "ten": "Trưởng Lão Ghi Danh", "cau": "Ghi tên cháu đi ạ.",
			"loi": ["Bạch Nhạn, trạm gác Tuyết Lĩnh. Thầy là ai?", [TEN, "Một con hạc."], "...Lão ghi là “tự học” nhé. Lên đài đi."]},
		"buoc": [
			{"loai": "ha", "canh": DAI, "quai": ["nv_cong_tu"], "so": 1, "dau": true, "hud": "Trận 1: Công tử họ Kim", "cho": Vector3(3.5, 0, -4.5), "lui": Vector3(-3, 0, -4.5),
				"nhac": "Nhanh lên. Họ có thể tới bất cứ lúc nào.", "tha": [["nv_cong_tu", Vector3(3.5, 0, -4.5)]]},
			{"loai": "ha", "canh": DAI, "quai": ["nv_van_kiem"], "so": 1, "dau": true, "sang": [DAI, "toi1"], "hud": "Trận 2: Đệ tử Vạn Kiếm", "cho": Vector3(3.5, 0, -4.5), "lui": Vector3(-3, 0, -4.5),
				"nhac": "Trời hình như tối đi một chút.", "tha": [["nv_van_kiem", Vector3(3.5, 0, -4.5)]]},
			{"loai": "ha", "canh": DAI, "quai": ["nv_thien_cuong"], "so": 1, "dau": true, "sang": [DAI, "toi2"], "hud": "Trận 3: Lính Thiên Cương", "cho": Vector3(3.5, 0, -4.5), "lui": Vector3(-3, 0, -4.5),
				"nhac": "Mới giữa trưa mà đã phải nheo mắt.", "tha": [["nv_thien_cuong", Vector3(3.5, 0, -4.5)]],
				"nua": [["Tiếng Trong Đám Đông", "Sao hôm nay trời tối sớm thế nhỉ?"], [TEN, "Không phải tối. Chim trên núi bay hết cả rồi kìa."], ["Lính Thiên Cương Môn", "Đang đánh nhau mà cô nhìn chim à?"]]},
		],
		"tra": {"canh": DAI, "nut": "NvTrongTai", "ten": "Trọng Tài",
			"loi": ["Đủ ba trận! Cô muốn nói gì với hai vị đoàn trưởng thì tới mà nói.", [TEN, "Cảm ơn. Mong là còn kịp."]]}},
	{"ma": "tre_roi", "ten": "Trễ mất rồi", "kn": 1200, "tu_tra": true, "sang": [DAI, "toi2"], "giu": "Người dân còn kẹt trong sân. Không bỏ đi lúc này được!",
		"giao": {"canh": DAI, "nut": "NvThietHoanh", "ten": "Thiết Hoành",
			"loi": ["Đánh hay lắm! Nào, cô bé muốn nói gì?", [TEN, "Có hai mươi mốt người đi trong tuyết mà không đốt lửa. Họ đang tới đây..."]]},
		"buoc": [
			{"loai": "nghe", "canh": DAI, "hud": "Có chuyện rồi!", "nhin": Vector3(0, 0, -6),
				"loi": [["Tiếng Trong Đám Đông", "Khói! Phía Kiếm Trủng có khói!"], ["Thiết Hoành", "Bà nhanh chân hơn. Đi đi."], [TEN, "Trễ mất rồi."]]},
			{"loai": "ha", "canh": DAI, "quai": ["nv_ma_cung"], "so": 6, "kn": 4450, "hoang": DAI, "hud": "Hạ lính Hắc Vực", "cho": Vector3(0, 0, 6), "lui": Vector3(0, 0, -4),
				"do": "Hàn Liệt kéo bạn ra sau hàng người.", "nhac": "Áo đen viền đỏ. Đúng là họ!",
				"tha": [["nv_ma_cung", Vector3(-9, 0, 5)], ["nv_ma_cung", Vector3(9, 0, 5)], ["nv_ma_cung", Vector3(-3, 0, 6.6)], ["nv_ma_cung", Vector3(3, 0, 6.6)], ["nv_ma_cung", Vector3(-12, 0, 8)], ["nv_ma_cung", Vector3(12, 0, 8)]]},
			{"loai": "nghe", "canh": DAI, "hoang": DAI, "hud": "Kẻ cầm lưỡi hái",
				"loi": [["Đồng Vũ", "Cô là người ngồi trên núi nhìn bọn ta đấy à?"], [TEN, "Tôi báo rồi. Không ai tin."], ["Đồng Vũ", "Ừ. Ta biết cảm giác ấy."]]},
			{"loai": "kich", "canh": DAI, "hoang": DAI, "cho": Vector3(0, 0, -5), "lui": Vector3(0, 0, 7.4), "hud": "Giữ chân hắn", "kich": CAM_CU, "do": "Hàn Liệt kéo bạn ra, nghỉ một hơi rồi vào lại."},
			{"loai": "nghe", "canh": DAI, "hud": "Hắn quay đi", "vang": DAI, "tru": LINH_GAC,
				"loi": [[TEN, "Giá mà mình chạy nhanh hơn một ngày."], [TEN, "Bọn chúng rút rồi. Chắc lại đi lối cũ."]]},
		]},
	{"ma": "chi_co_biet", "ten": "Chỉ cô biết lối", "kn": 2500, "tu_tra": true, "vang": DAI, "tru": LINH_GAC, "di_theo": LINH_THEO,
		"giao": {"canh": DAI, "nut": "NvHanLiet", "ten": "Hàn Liệt",
			"loi": ["Bọn chúng rút rồi, mà không ai biết đi lối nào.", [TEN, "Tôi biết."], "...Lần này tôi nghe cô. Dẫn mấy người này đi theo."]},
		"buoc": [
			{"loai": "xem", "hud": "Tìm dấu ở Chợ Tuyết", "vat": [{"canh": CHO_TUYET, "nut": "NvDauCho", "cho": Vector3(0, 0, -2), "hinh": "manh_ao", "chu": "E  Xem mảnh vải",
				"loi": [[TEN, "Chúng đi xuyên qua chợ, rồi vòng xuống Đồng Tuyết."], ["Lính Theo Sau", "Sao cô biết?"], [TEN, "Tôi nhìn họ đi suốt ba tháng nay mà."]]}]},
			{"loai": "xem", "hud": "Tìm dấu ở Đồng Tuyết", "vat": [{"canh": DONG_TUYET, "nut": "NvDauDong", "cho": Vector3(-20, 0, 0), "hinh": "bep_lanh", "chu": "E  Sờ thử bếp",
				"loi": [[TEN, "Lại một cái bếp lạnh. Vẫn không đốt lửa."], [TEN, "Tuyết còn hằn chỗ ngồi. Họ ở ngay phía tây kia."]]}]},
			{"loai": "ha", "canh": DONG_TUYET, "quai": ["nv_ma_cung"], "so": 6, "hud": "Hạ toán lính Hắc Vực", "cho": Vector3(-29, 0, -6), "lui": Vector3(-20, 0, 0), "do": "Lính kéo bạn ra khỏi vòng đánh.",
				"nhac": "Lính chạy theo cô rồi. Đánh đi, họ đâm giúp!",
				"tha": [["nv_ma_cung", Vector3(-28, 0, -6)], ["nv_ma_cung", Vector3(-31, 0, -3)], ["nv_ma_cung", Vector3(-31, 0, -9)], ["nv_ma_cung", Vector3(-35, 0, -6)], ["nv_ma_cung", Vector3(-35, 0, -10)], ["nv_ma_cung", Vector3(-27, 0, -10)]]},
			{"loai": "nghe", "canh": DONG_TUYET, "hud": "Lính thở phào", "loi": [["Lính Theo Sau", "Cô chỉ đúng từng bước một. Xin lỗi, hôm trước bọn tôi cười cô."], [TEN, "Lần sau tôi nói thì chạy theo luôn nhé."]]},
		]},
	{"ma": "duoi_cong", "ten": "Đuôi công trong tuyết", "ngan": "Đuôi công", "kn": 4250, "sang": [LANG_MO, "dem"], "vang": LANG_MO, "tru": ["LinhGacGia"],
		"giao": {"canh": LANG_MO, "nut": "LinhGacGia", "ten": "Lính Gác Già", "cau": "Con về rồi, cha.",
			"loi": ["Cha nghe người ta kể rồi. Con nói đúng, vậy mà cha cũng không tin con."],
			"hoi": [["Có ai tin đâu, riêng gì cha.", ["Cha thì phải khác chứ."]], ["Con giận cha một tí thôi.", ["Giận đi. Cha đáng."]]],
			"het": ["Thế ngoài con hạc, trên ấy còn con gì dạy con nữa?", [TEN, "Một con công. Nó xòe đuôi giữa tuyết. Để con đánh cho cha xem."]]},
		"buoc": [
			{"loai": "kich", "canh": LANG_MO, "cho": Vector3(20, 0, 1.6), "hud": "Tập chiêu 2", "kich": COC, "chieu": 1,
				"bo": [[Vector3(0.3, 0, -1.9), Vector3(0.1, 0, -1.0), Vector3(0, 0, 0), Vector3(0.1, 0, 1.0), Vector3(0.3, 0, 1.9)]],
				"nhac": "Bấm 2: Bách Điểm Thương Ảnh. Lông công bắn ra như cái quạt, trúng cả năm cọc một lần.", "sai": "Chưa đủ năm cọc. Đứng trước giữa quạt, xa ra vài bước rồi thử lại.",
				"dong": "Trúng %d/%d cọc",
				"moi": {"nhac": "Bấm 2: Bão Mũi Thương. Mũi thương xoè ra như lông công, trúng cả năm cọc một lần.", "sai": "Chưa đủ năm cọc. Đứng trước giữa quạt rồi thử lại."}},
		],
		"tra": {"canh": LANG_MO, "nut": "LinhGacGia", "ten": "Lính Gác Già", "cau": "Cha thấy chưa?",
			"loi": ["Đẹp. Cha què chân chứ mắt còn tốt.", [TEN, "Mai con xuống Thành Lũy, xin vào hàng lính."], "Ừ, đi đi. Lần này có người đứng cạnh con."]}},
]
