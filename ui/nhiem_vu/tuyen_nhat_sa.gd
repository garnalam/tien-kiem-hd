extends RefCounted
## Tuyến nhiệm vụ cấp 1-5 của Nhật Sa (Tiêu nữ). Ném vào đâu cũng báo trước. Sườn: docs/nhiem_vu/so_bo_19_nguoi.md; cốt truyện: docs/truyen_nhan_vat/vung_hoa.md.

const TEN := "Nhật Sa"
const CHO_CAT := "res://canh/hoa/cho_sa_mac/cho_sa_mac.tscn"
const HOANG_SA := "res://canh/hoa/hoang_sa/hoang_sa.tscn"
const PHO := "res://canh/hoa/pho_da_do/pho_da_do.tscn"
const DT := "res://canh/hoa/dau_truong/dau_truong.tscn"
const COC := "res://ui/nhiem_vu/kich_coc.gd"
const DUA := "res://ui/nhiem_vu/kich_dua_dan.gd"
const MAT_SAU := [["do_het", DT, ["ViemBa"]]]

const NGUOI := {}
const BAY := [
	{"canh": HOANG_SA, "tu": ["ba_muoi", 0], "den": ["ba_muoi", 2], "cho": Vector3(-23.0, 0, -1.6), "hinh": "nguoi", "anh": "dat_lac_da", "hang": 1},
]

const NHIEM_VU := [
	{"ma": "ba_muoi", "ten": "Ba mươi tên cướp", "kn": 100, "tu_nhan": true, "tu_tra": true, "sang": [HOANG_SA, "dem"], "vang": HOANG_SA, "dua_toi": [HOANG_SA, "Nam"],
		"giao": {"canh": CHO_CAT, "ten": "Hoàng Sa", "cho": Vector3(33, 0, 0)},
		"buoc": [
			{"loai": "nghe", "canh": HOANG_SA, "hud": "Đêm giữa cồn cát",
				"loi": [[TEN, "Năm ấy mình mười sáu. Lần đầu dẫn đoàn một mình."], [TEN, "Ba mươi tên cướp ập tới. Người trong đoàn chạy hết, để lại mỗi mình với ông dắt lạc đà già."], [TEN, "Mình có đúng một cây tiêu."]]},
			{"loai": "kich", "canh": HOANG_SA, "cho": Vector3(-23, 0, 1), "lui": Vector3(-23, 0, 2), "hud": "Giữ vòng lửa", "kich": "res://ui/nhiem_vu/kich_giu_vong.gd", "r": 4.4, "bo_kieng": true, "do": "Chưa thua. Nhặt tiêu lên, ném lại.",
				"dong": "Giữ vòng lửa", "nhac": "Đứng trong vòng. Cướp tới từ bốn phía. Bấm 1: Lưu Ly Vũ, trúng cả bầy đứng gần nhau.", "ket": "Trời sáng rồi!",
				"moi": {"nhac": "Đứng trong vòng. Cướp tới từ bốn phía. Bấm 3: Dẫn Hỏa nảy qua cả bầy, bấm 4: Mưa Tàn Lửa đốt chỗ chúng đứng."},
				"loi_dot": ["Đợt đầu: bên trái với bên phải!", "Bốn phía cùng lúc!", "Đợt cuối! Chúng dồn hết vào!"],
				"dot": [[["cuop", Vector3(-9, 0, 0)], ["cuop", Vector3(9, 0, 2)]], [["cuop", Vector3(-9, 0, 0)], ["cuop", Vector3(9, 0, 0)], ["cuop", Vector3(0, 0, 9)]], [["cuop", Vector3(-9, 0, 3)], ["cuop", Vector3(9, 0, 3)], ["cuop", Vector3(-4, 0, 9)], ["cuop", Vector3(5, 0, 9)]]]},
			{"loai": "nghe", "canh": HOANG_SA, "sang": [HOANG_SA, "sang"], "hud": "Trời sáng",
				"loi": [["Người Đi Buôn", "Ta quay lại nhặt xác con bé... Trời đất! Nó ngồi ăn bánh kìa!"], [TEN, "Bánh nguội rồi. Mấy người ăn không?"], [TEN, "Từ hôm ấy, bọn cướp không dám bước qua vệt cháy."]]},
		]},
	{"ma": "vai_trai", "ten": "“Vai trái nhé”", "kn": 250,
		"giao": {"canh": CHO_CAT, "nut": "LauDen", "ten": "Người Bán Đèn Đồng", "cau": "Hôm nay cá gì đây?",
			"loi": ["Cô Sa! Ba ông này không tin cô báo trước mà vẫn ném trúng. Cá một túi nước.", "Mỗi ông giơ một món, cô nói trước trúng chỗ nào rồi hẵng ném. Trượt một cái là thua."]},
		"buoc": [
			{"loai": "kich", "canh": CHO_CAT, "cho": Vector3(20, 0, 0), "tam": 2.6, "hud": "Ném đúng chỗ đã báo", "kich": "res://ui/nhiem_vu/kich_dung_luc.gd", "nem": true, "nga": false, "lai_dau": true, "dong": "Báo rồi ném trúng %d/%d",
				"nhac": "Nói trước chỗ mình sẽ ném, đợi vòng sáng khít lại rồi bấm J. Trượt là cá lại từ đầu.", "truot": "Trượt! Cá lại từ đầu.",
				"dan": [["ban_nam", Vector3(15, 0, -5), "xuong"], ["thu_sinh", Vector3(20, 0, -6), "xuong"], ["phu_ganh", Vector3(25, 0, -5), "xuong"]],
				"luot": [{"cho": Vector3(14.6, 0, -5), "y": 1.7, "tu": Vector3.ZERO, "lau": 1.9, "chu": "“Vai trái nhé!” Trúng!"}, {"cho": Vector3(20, 0, -6), "y": 2.6, "tu": Vector3.ZERO, "lau": 1.5, "chu": "“Cái mũ nhé!” Trúng!"}, {"cho": Vector3(25.4, 0, -5), "y": 1.2, "tu": Vector3.ZERO, "lau": 1.2, "chu": "“Quả dưa trên tay!” Trúng!"}]},
			{"loai": "noi", "hud": "Lấy tiền cá", "nguoi": [{"canh": CHO_CAT, "nut": "BanDuaNho", "ten": "Người Bán Dưa", "cau": "Quả dưa ấy là của chú à?",
				"loi": ["Dưa của tôi đấy! Cô ném thì ném, sao cứ phải hô lên cho cả chợ biết?"],
				"hoi": [["Không hô thì ai biết là trúng thật.", ["Trúng thì trúng, ai nói gì đâu. Mà thôi, hô cũng vui tai."]], ["Hô lên mới vui!", ["Vui cô, tốn dưa tôi."]]]}]},
		],
		"tra": {"canh": CHO_CAT, "nut": "LauDen", "ten": "Người Bán Đèn Đồng", "cau": "Túi nước đâu?",
			"loi": ["Đây, túi nước. Ba ông kia bảo cô bỏ bùa.", "Cô nói thật thì người ta không tin, mà trúng rồi người ta cũng không tin nốt. Khổ thân cô."]}},
	{"ma": "coc_vai_do", "ten": "Theo cọc vải đỏ", "kn": 500,
		"giao": {"canh": CHO_CAT, "nut": "CoiLacDa", "ten": "Người Trông Lạc Đà", "cau": "Có đoàn nào cần người dẫn không?",
			"loi": ["Có! Đoàn bốn người đang kẹt ở đầu Hoàng Sa, người dẫn đường bỏ chạy rồi.", "Cô dẫn họ theo cọc vải đỏ qua cồn, tới trạm nghỉ phía đông giùm tôi."]},
		"buoc": [
			{"loai": "kich", "canh": HOANG_SA, "cho": Vector3(-2, 0, 24), "lui": Vector3(-6, 0, 26), "cong": Vector3(34, 0, -2), "hud": "Dẫn đoàn buôn", "kich": DUA, "do": "Cát êm mà. Đứng dậy dẫn tiếp.",
				"bao": "Lại gần thì họ theo sau bạn. Dẫn họ sang trạm nghỉ phía đông.", "hud_don": "Đón đoàn buôn", "hud_dan": "Dẫn sang phía đông", "vao": "Tới trạm rồi!",
				"dan": [["dat_lac_da", Vector3(-4, 0, 22)], ["buon_lau", Vector3(0, 0, 21)], ["ban_nu", Vector3(4, 0, 23)], ["phu_ganh", Vector3(8, 0, 20)]],
				"dot": [[2, [["bo_cap", Vector3(5, 0, -4)], ["bo_cap", Vector3(-4, 0, -5)]]], [4, [["cuop", Vector3(6, 0, -5)], ["cuop", Vector3(-5, 0, -5)], ["cuop", Vector3(7, 0, 2)]]]],
				"theo": ["Theo cô Sa!", "May quá!", "Đi thôi!"], "keu": ["Có ai không?", "Cọc nào đây?", "Khát quá..."]},
		],
		"tra": {"canh": CHO_CAT, "nut": "CoiLacDa", "ten": "Người Trông Lạc Đà", "cau": "Đủ bốn người, không thiếu ai.",
			"loi": ["Cô đi trước mà cứ ngoái lại đếm người phải không? Họ kể rồi.", [TEN, "Hồi trước đoàn tôi chạy hết. Nên giờ tôi đếm."]]}},
	{"ma": "ca_la_thang", "ten": "Cá là ta thắng", "kn": 600,
		"giao": {"canh": CHO_CAT, "nut": "BanNuocCho", "ten": "Cô Bán Nước", "cau": "Sao túi nước hôm nay đắt thế?",
			"loi": ["Ngày tuyển người mà cô. Cả vùng kéo về Đấu Trường.", "Cá không? Cô lên đài mà thắng đủ ba trận thì tôi cho cô uống không một năm.", [TEN, "Một năm? Chú thua chắc rồi."]]},
		"buoc": [
			{"loai": "noi", "hud": "Tới Đấu Trường ghi danh", "nguoi": [
				{"canh": DT, "nut": "ViemBa", "ten": "Viêm Bá", "cau": "Tôi lên đài vì một túi nước.",
					"loi": ["Ha! Vì nước à? Ở vùng này đó là lý do đứng đắn nhất ta nghe từ sáng tới giờ.", "Ngươi báo trước chỗ ném thật sao? Vậy thì hợp với sân này lắm. Bọn ta cũng thích nói thẳng."]},
				{"canh": DT, "nut": "DaHongLien", "ten": "Dạ Hồng Liên", "cau": "Bà lại định mời tôi vào giáo chứ gì.",
					"loi": ["Lần thứ tư rồi. Cái gì cũng có, chỉ phải che mặt."],
					"hoi": [["Vào để che mặt à? Uổng lắm.", ["Ta biết là ngươi sẽ nói vậy. Ta vẫn hỏi, vì ngươi ném giỏi thật."]], ["Phái bà mà cho báo trước thì tôi vào.", ["Báo trước thì còn gì là ám khí nữa hả con bé?"]]],
					"het": ["Hôm nay trong sân có mấy kẻ lạ. Báo gì thì báo, đừng báo chỗ mình đứng."]}]},
		],
		"tra": {"canh": DT, "nut": "NguoiXuongTran", "ten": "Người Xướng Trận", "cau": "Ghi tên tôi vào: Nhật Sa.",
			"loi": ["Nhật Sa, người dẫn đường. Phái nào?", [TEN, "Phái của tôi. Có một người."], "...Ta ghi là 'tự do' vậy."]}},
	{"ma": "bao_truoc", "ten": "Báo trước ba trận", "kn": 1400,
		"giao": {"canh": DT, "nut": "NguoiXuongTran", "ten": "Người Xướng Trận", "cau": "Trận tới tôi chưa?",
			"loi": ["Tới rồi. Mà cô định báo trước đòn kết thật đấy à? Khán đài đang cá nhau ầm ầm.", "Nói gì thì phải làm đúng thế nhé. Hạ bằng đòn khác là họ la ó đấy."]},
		"buoc": [
			{"loai": "ha", "canh": DT, "quai": ["nv_dau_si"], "so": 1, "dau": true, "luat": {"kieu": "bao_truoc", "don": ["1"], "loi": "Ông kia! Ta kết bằng chiêu Lưu Ly Vũ!"}, "hud": "Trận 1: Đấu sĩ", "cho": Vector3(3.5, 0, 3), "lui": Vector3(-3.5, 0, 3),
				"moi": {"luat": {"kieu": "bao_truoc", "don": ["1"], "loi": "Ông kia! Ta kết bằng chiêu Châm Ngòi!"}},
				"tha": [["nv_dau_si", Vector3(3.5, 0, 3)]]},
			{"loai": "ha", "canh": DT, "quai": ["nv_de_tu_dao"], "so": 1, "dau": true, "luat": {"kieu": "bao_truoc", "don": ["K"], "loi": "Lần này là K nhé, mưa tiêu từ trên trời!"}, "hud": "Trận 2: Đao Phượng Hoàng", "cho": Vector3(3.5, 0, 3), "lui": Vector3(-3.5, 0, 3),
				"tha": [["nv_de_tu_dao", Vector3(3.5, 0, 3)]]},
			{"loai": "ha", "canh": DT, "quai": ["nv_tieu"], "so": 1, "dau": true, "luat": {"kieu": "bao_truoc", "don": ["J"], "loi": "Cùng nghề à? Ta kết bằng ném thường thôi."}, "hud": "Trận 3: Tiêu Xích Viêm", "cho": Vector3(3.5, 0, 3), "lui": Vector3(-3.5, 0, 3),
				"tha": [["nv_tieu", Vector3(3.5, 0, 3)]], "nua": [["Đệ Tử Xích Viêm Giáo", "Cô nói trước mà ta vẫn không tránh được. Tức thật!"]]},
		],
		"tra": {"canh": DT, "nut": "NguoiXuongTran", "ten": "Người Xướng Trận", "cau": "Ba trận, đúng cả ba.",
			"loi": ["Cả sân đang gọi tên cô đấy. Nhật Sa! Nhật Sa!", [TEN, "Nghe hay ghê. Cho họ gọi thêm lát nữa đi."]]}},
	{"ma": "do_het", "ten": "Hắn đỡ được hết", "kn": 1200, "tu_tra": true, "giu": "Hắn còn ở trên sân.", "cat": [DT, ["ViemBa"]],
		"giao": {"canh": DT, "nut": "CaCuocHoa", "ten": "Người Mê Đặt Cược", "cau": "Sao tự nhiên im thế?",
			"loi": ["Cô nhìn kìa. Người kéo xích ấy... Ta nhận ra hắn. Chín Mươi Chín.", "Ta không đặt trận này đâu. Lần đầu tiên trong đời ta không muốn đặt."]},
		"buoc": [
			{"loai": "kich", "canh": DT, "cho": Vector3(0, 0, 3), "dung": Vector3(0, 0, 12.0), "hud": "Trận thứ một trăm", "kich": "res://ui/nhiem_vu/kich_canh.gd",
				"vai": {"viem": ["nv_viem_ba", Vector3(-2.6, 0, 0), true], "chin": ["nv_chin_muoi_chin", Vector3(2.6, 0, 0), false]},
				"dien": [["noi", "chin", "Chín mươi chín trận. Còn thiếu một.", 2.0], ["noi", "viem", "Ta nợ ngươi trận này.", 1.8], ["nhat", "chin", "viem", false], ["nhat", "viem", "chin", true, true], ["ho", ["Viêm Bá! Viêm Bá!", "Hay!", "Đánh đi!"]], ["lam", "chin", "quy"], ["cho", 1.0],
					["vong", "chin", Color(1.0, 0.12, 0.1), 4.5], ["no", "chin", Color(1.0, 0.15, 0.12), 1.8], ["cho", 0.7], ["lam", "chin", "dung"], ["nhat", "chin", "viem", true], ["nhat", "chin", "viem", true, true], ["lam", "viem", "quy"], ["cho", 0.9], ["lam", "viem", "nam"], ["cho", 1.4], ["noi", "chin", "Một trăm.", 1.8]]},
			{"loai": "nghe", "canh": DT, "hud": "Không ai dám lên", "nhin": Vector3(0, 0, 3),
				"loi": [[TEN, "Này! Người kéo xích! Ta ném vào vai trái ngươi đấy!"], ["Chín Mươi Chín", "Báo trước à? Tốt. Lâu rồi không ai nói thật với ta."]]},
			{"loai": "kich", "canh": DT, "kn": 4450, "cho": Vector3(0, 0, 3), "lui": Vector3(-12, 0, 18.6), "hud": "Ném đúng chỗ đã báo", "kich": "res://ui/nhiem_vu/kich_tran_thua.gd",
				"trum": "nv_chin_muoi_chin", "do": true, "phu": [["nv_viem_ba", Vector3(-4.6, 0, -1.0), true, "nam"]], "nhac": "Vai trái. Cổ tay phải. Đầu gối. Báo chỗ nào hắn đỡ chỗ ấy!",
				"noi": ["Vai trái. Đỡ rồi.", "Cổ tay phải. Cũng đỡ rồi.", "Ngươi nói thật. Nên ta đỡ được."]},
			{"loai": "nghe", "canh": DT, "hud": "Hắn đi rồi",
				"loi": [[TEN, "Hắn đỡ được hết. Từng cái một."], [TEN, "Vậy từ nay mình phải nói dối à? ...Không. Uổng lắm."]]},
		]},
	{"ma": "di_theo_ta", "ten": "Đi theo ta", "kn": 2500,
		"giao": {"canh": DT, "nut": "LaoGiuCua", "ten": "Lão Giữ Cửa", "cau": "Người ta đang giẫm lên nhau kìa ông!",
			"loi": ["Mấy tên Hắc Vực còn trong sân, không ai dám ra cổng nam.", "Cô dẫn đoàn buôn quen rồi. Cô dẫn họ ra giùm lão."]},
		"buoc": [
			{"loai": "kich", "canh": DT, "giu": "Còn người kẹt trong sân.", "cho": Vector3(0, 0, 18), "lui": Vector3(0, 0, 24), "cong": Vector3(0, 0, 34), "hud": "Dẫn khán giả ra cổng nam", "kich": DUA, "do": "Bà cụ kéo tay bạn dậy.",
				"bao": "Dẫn khán giả ra như dẫn đoàn buôn: lại gần thì họ theo, đi thẳng ra cổng nam.", "hud_don": "Gom khán giả", "hud_dan": "Dẫn ra cổng nam", "vao": "Ra rồi!",
				"dan": [["ban_nu", Vector3(-16, 0, 4)], ["ba_gia", Vector3(-14, 0, 9)], ["thu_sinh", Vector3(15, 0, 4)], ["tre_con", Vector3(16, 0, 8)], ["tieu_thu", Vector3(5, 0, 18)]],
				"dot": [[2, [["nv_ma_cung", Vector3(-4, 0, 1)], ["nv_ma_cung", Vector3(4, 0, 1)]]], [5, [["nv_ma_cung", Vector3(-4, 0, 2)], ["nv_ma_cung", Vector3(4, 0, 2)], ["nv_ma_cung", Vector3(0, 0, -4)]]]],
				"theo": ["Theo cô ấy!", "Đi đâu cô?", "Đừng bỏ tôi!"], "keu": ["Cứu với!", "Lối nào ra?", "Tránh ra!"]},
			{"loai": "ha", "canh": PHO, "quai": ["nv_ma_cung"], "so": 4, "hud": "Dọn đường về phố", "cho": Vector3(0, 0, -11), "lui": Vector3(0, 0, -20), "do": "Đoàn còn đợi. Đứng dậy.",
				"nhac": "Chúng chặn ngay đầu phố! Dọn sạch cho mọi người qua.",
				"tha": [["nv_ma_cung", Vector3(-6, 0, -9)], ["nv_ma_cung", Vector3(6, 0, -9)], ["nv_ma_cung", Vector3(-3, 0, -13)], ["nv_ma_cung", Vector3(4, 0, -14)]]},
		],
		"tra": {"canh": PHO, "nut": "BanNuocGieng", "ten": "Người Bán Nước", "cau": "Cho mỗi người một gáo.",
			"loi": ["Uống đi, hôm nay tôi không lấy tiền ai cả.", "Cô đếm người suốt từ nãy. Đủ chưa?", [TEN, "Đủ. Thiếu mỗi Viêm Bá."]]}},
	{"ma": "bon_phia", "ten": "Bốn phía", "kn": 4250, "tu_nhan": true, "tu_tra": true, "sang": [HOANG_SA, "dem"], "vang": HOANG_SA,
		"giao": {"canh": HOANG_SA, "ten": "vòng cát cháy", "cho": Vector3(-23, 0, 1)},
		"buoc": [
			{"loai": "xem", "hud": "Về vòng cát cháy", "vat": [{"canh": HOANG_SA, "nut": "NvVong", "cho": Vector3(-23, 0, 3), "hinh": "", "chu": "E  Ngồi xuống cát", "o_lai": true,
				"loi": [[TEN, "Bốn năm rồi mà cát vẫn còn đen."], [TEN, "Đêm ấy ba mươi tên, mình thắng. Hôm nay có một người, mình thua."], [TEN, "Vì mình chỉ ném từ một phía."]]}]},
			{"loai": "kich", "canh": HOANG_SA, "cho": Vector3(-23, 0, 1), "hud": "Tập chiêu 2", "kich": COC,
				"bo": [[Vector3(-1.5, 0, 0), Vector3(1.5, 0, 0), Vector3(0, 0, -1.4), Vector3(0, 0, 1.4)]],
				"nhac": "Bấm 2: Tứ Phương Tiếp Tiêu. Tiêu đi từ bốn phía, trúng cả bốn cọc trong một lần.", "sai": "Chưa đủ bốn cọc. Đứng gần hơn rồi ném lại.", "dong": "Chiêu 2 trúng %d/%d cọc",
				"moi": {"hud": "Tập chiêu 3", "chieu": 2, "tre": 1.4, "nhac": "Bấm 3: Dẫn Hỏa. Một cây tiêu nảy qua cả bốn phía, trúng bốn cọc trong một lần.", "sai": "Chưa đủ bốn cọc. Quay mặt vào cọc rồi ném lại.", "dong": "Chiêu 3 trúng %d/%d cọc"}},
			{"loai": "xem", "hud": "Cho lạc đà uống nước", "vat": [{"canh": HOANG_SA, "nut": "NvLacDa", "cho": Vector3(-15, 0, 6), "hinh": "nguoi", "anh": "dat_lac_da", "chu": "E  Đưa túi nước",
				"loi": [[TEN, "Nước giếng ở chợ, mới múc sáng nay. Uống đi chứ?"], [TEN, "Nó ngửi rồi quay đi. Lần đầu tiên."], [TEN, "Kén chọn từ bao giờ vậy? ...Hay là nước có gì?"]]}]},
		]},
]
