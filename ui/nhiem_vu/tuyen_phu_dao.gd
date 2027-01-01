extends RefCounted
## Tuyến nhiệm vụ cấp 1-5 của Phù Dao (Đàn nữ). Sườn: docs/nhiem_vu/so_bo_19_nguoi.md; cốt truyện: docs/truyen_nhan_vat/vung_tho.md.

const TEN := "Phù Dao"
const GOM := "res://canh/tho/cho_gom/cho_gom.tscn"
const DO_GOM := "res://canh/tho/cho_gom/"
const BANG := "res://canh/tho/cho_gom/bang_mau.png"
const DONG := "res://canh/tho/dong_co/dong_co.tscn"
const CAO := "res://canh/tho/cao_nguyen_gio/cao_nguyen_gio.tscn"
const DAI := "res://canh/tho/dai_tuyen_tho/dai_tuyen_tho.tscn"
const COC := "res://ui/nhiem_vu/kich_coc.gd"
const GO_AM := "res://ui/nhiem_vu/kich_go_am.gd"
const MAT_SAU := [["hai_tieng", DAI, ["LinhCuTho", "TanHoai"]]]

const NGUOI := {}
const BAY := []

const NHIEM_VU := [
	{"ma": "chum_thu_tam", "ten": "Cái chum thứ tám", "kn": 100, "tu_nhan": true, "tu_tra": true, "sang": [GOM, "hoi_tuong"], "vang": GOM,
		"giao": {"canh": GOM, "ten": "giữa chợ", "cho": Vector3(-14, 0, 16)},
		"buoc": [
			{"loai": "nghe", "canh": GOM, "cho": Vector3(-14, 0, 16), "hud": "Bảy cái chum đầu",
				"loi": [[TEN, "Chum này kêu trầm. Chum này kêu trong. Chẳng cái nào giống cái nào."], [TEN, "Bảy cái kia gõ hết rồi. Năm cái này chưa."], [TEN, "Để xem các cậu nói gì nào."]]},
			{"loai": "kich", "canh": GOM, "cho": Vector3(-14, 0, 15), "tam": 9.0, "hud": "Gõ chum", "kich": GO_AM, "dong": "Gõ lại", "vo": 2,
				"nhac": "Nghe các chum kêu theo thứ tự, rồi tới bên từng cái bấm J mà gõ lại cho đúng.", "sai": "Sai tiếng rồi. Nghe lại khúc này.",
				"nut": [{"cho": Vector3(-6, 0, 0), "ten": "Tong", "hinh": "luoi", "luoi": DO_GOM + "chum7_0.obj", "bang": BANG}, {"cho": Vector3(-3, 0, -0.6), "ten": "Tang", "hinh": "luoi", "luoi": DO_GOM + "chum7_2.obj", "bang": BANG},
					{"cho": Vector3(0, 0, 0), "ten": "Tinh", "hinh": "luoi", "luoi": DO_GOM + "chum7_4.obj", "bang": BANG}, {"cho": Vector3(3, 0, -0.6), "ten": "Tùng", "hinh": "luoi", "luoi": DO_GOM + "chum7_1.obj", "bang": BANG},
					{"cho": Vector3(6, 0, 0), "ten": "Teng", "hinh": "luoi", "luoi": DO_GOM + "chum7_5.obj", "bang": BANG}],
				"bai": [[0, 2, 1], [3, 1, 4, 2], [2, 4, 0, 3, 2]]},
			{"loai": "nghe", "canh": GOM, "hud": "Nó vỡ rồi",
				"loi": [[TEN, "Mình ngân đúng tiếng của nó. Nó tự rung lên, rồi vỡ."], [TEN, "Mấy cái bên cạnh không sao hết!"], ["Ông Bán Chum", "CÁI CHUM CỦA TA!!!"]]},
			{"loai": "kich", "canh": GOM, "cho": Vector3(-14, 0, 15), "hud": "Tập chiêu 1", "kich": COC, "chieu": 0,
				"bo": [[Vector3(-0.8, 0, 0), Vector3(0.8, 0, 0)]],
				"nhac": "Tiếng đàn lượn rồi nở thành bướm. Bấm 1: Mộng Điệp, trúng cả hai cọc.", "sai": "Chưa đủ hai cọc. Đứng gần hơn rồi gảy lại.", "dong": "Chiêu 1 trúng %d/%d cọc",
				"moi": {"bo": [[Vector3(-0.8, 0, 0)], [Vector3(0.8, 0, 0)]], "dem_tu": 1, "tre": 1.0, "nhac": "Gảy một tiếng thật vang. Bấm 1: Dội Âm, mỗi cọc một tiếng.", "sai": "Hụt rồi. Đứng thẳng hướng với cọc rồi gảy lại.", "dong": "trúng %d/%d cọc"}},
		]},
	{"ma": "cay_choi", "ten": "Cây chổi của ông", "kn": 250, "cat": [GOM, ["OngBanChum"]],
		"giao": {"canh": GOM, "nut": "CoBanVaiGom", "ten": "Cô Bán Vải", "cau": "Cô ơi, ông Bán Chum hết giận chưa?",
			"loi": ["Hết giận? Ông ấy đang cầm chổi đi tìm cháu khắp chợ kìa!", "Chạy đi! Chạy một vòng, ông ấy mỏi chân thì hết giận ngay ấy mà."]},
		"buoc": [
			{"loai": "kich", "canh": GOM, "cho": Vector3(-14, 0, 17), "hud": "Chạy khỏi cây chổi", "kich": "res://ui/nhiem_vu/kich_chay.gd", "toc": 5.0, "dong": "Chạy quanh chợ %d/%d",
				"duoi": [["ong_ban_chum", 1.4]], "keu": ["Đứng lại!", "Cái chum của ta!", "Ta mách thầy mày!"], "bat": "Ăn một chổi vào mông! Chạy lại từ chỗ vừa qua.", "chiu": "Thôi... ông chịu...",
				"nhac": "Ông Bán Chum cầm chổi đuổi theo! Chạy qua các vòng, đừng để ông chạm vào.",
				"moc": [Vector3(-4, 0, 16), Vector3(12, 0, 17), Vector3(26, 0, 12), Vector3(18, 0, 6), Vector3(6, 0, 4), Vector3(-8, 0, 6), Vector3(-24, 0, 7), Vector3(-30, 0, 15)],
				"loi": ["Hì hì!", "Ông ơi cháu xin lỗi!", "Nhường đường, nhường đường!", "Cháo thơm quá!", "Chưa bắt được đâu!", "Ông mệt chưa?", "Còn chút nữa!", "Thoát rồi!"]},
			{"loai": "noi", "hud": "Trốn vào hàng cháo", "nguoi": [{"canh": GOM, "nut": "BaBanChao", "ten": "Bà Bán Cháo Kê", "cau": "Bà cho cháu trốn nhờ!",
				"loi": ["Lại phá chum của ông ấy hả con? Chui vào đây.", "Mà con lớn rồi. Người ta bảo con gảy đàn trên Thiên Âm Môn, bị phạt nhiều nhất phái cơ à?"],
				"hoi": [["Tại khúc nào họ cũng gảy y như nhau.", ["Thì cháo nhà bà cũng ngày nào cũng y như nhau, mà con vẫn ăn đấy thôi."]], ["Dạ, nhiều nhất ạ!", ["Khoe cái ấy làm gì hả con..."]]]}]},
		],
		"tra": {"canh": GOM, "nut": "CoBanVaiGom", "ten": "Cô Bán Vải", "cau": "Ông ấy ngồi thở rồi cô ạ.",
			"loi": ["Ông ấy nhờ ta đưa cháu cái này: một cái dùi gỗ, đẽo riêng để gõ chum.", "Bảo là: đằng nào nó cũng gõ, thì gõ cho đúng chỗ khỏi vỡ."]}},
	{"ma": "ru_bo", "ten": "Ru con bò hoang", "kn": 400,
		"giao": {"canh": GOM, "nut": "BaBanChao", "ten": "Bà Bán Cháo Kê", "cau": "Cháu lên núi đây bà.",
			"loi": ["Lên Thiên Âm Môn à? Qua Đồng Cỏ thì coi chừng, bò hoang ở đấy dữ lắm.", "Hồi trước con hát ru cho cả con mèo nhà bà ngủ đấy. Thử ru nó xem sao."]},
		"buoc": [
			{"loai": "ha", "canh": DONG, "quai": ["soi_co", "bo_hoang"], "so": 5, "hud": "Hạ sói và bò hoang", "cho": Vector3(36, 0, 0), "lui": Vector3(46, 0, -4), "luat": {"kieu": "ru"}, "do": "Khúc này lạc tông rồi. Gảy lại.",
				"nhac": "Bấm 1 cho bướm bu quanh nó đã. Con nào bị làm chậm, bị giữ chân thì đánh đau gấp đôi.",
				"moi": {"nhac": "Bấm 1: Dội Âm cho nó choáng đã. Con nào đang choáng thì đánh đau gấp đôi."},
				"tha": [["soi_co", Vector3(33, 0, -2)], ["soi_co", Vector3(35, 0, 4)], ["bo_hoang", Vector3(30, 0, 1)], ["soi_co", Vector3(38, 0, 6)], ["bo_hoang", Vector3(32, 0, 6)]]},
		],
		"tra": {"canh": DONG, "nut": "OngChanBo", "ten": "Ông Chăn Bò", "cau": "Ông ơi, bò hoang ngủ hết rồi!",
			"loi": ["Ngủ cái gì mà ngủ, nó xỉu rồi kìa cô.", "Mà bướm vàng ở đâu ra thế? Đàn bò nhà ông cứ đứng ngẩn ra nhìn."]}},
	{"ma": "khuc_muoi_hai", "ten": "Khúc thứ mười hai", "kn": 600,
		"giao": {"canh": CAO, "nut": "ThayNghe", "ten": "Thầy Dạy Nghe", "cau": "Con muốn xuống Đài Tuyển Người ạ!",
			"loi": ["Muốn đi thì gảy khúc thứ mười hai. Đúng y từng nốt. Không thêm, không bớt.", "Khúc này là khúc báo tin. Sai một nốt, người ta mở nhầm cổng, có người chết đấy."]},
		"buoc": [
			{"loai": "kich", "canh": CAO, "cho": Vector3(-7.5, 0, 14), "tam": 6.0, "hud": "Gảy khúc báo tin", "kich": GO_AM, "phim": true, "dong": "Gảy lại",
				"nhac": "Nghe thầy gảy, rồi bấm W A S D theo đúng thứ tự.", "sai": "Sai nốt rồi. Thầy gảy lại cho nghe.",
				"nut": [{"cho": Vector3(0, 0, -2.2), "ten": "W", "tieng": "Tính", "cao": 1.0}, {"cho": Vector3(-2.6, 0, 0), "ten": "A", "tieng": "Tang", "cao": 1.0}, {"cho": Vector3(0, 0, 2.0), "ten": "S", "tieng": "Tùng", "cao": 1.0}, {"cho": Vector3(2.6, 0, 0), "ten": "D", "tieng": "Tình", "cao": 1.0}],
				"bai": [[0, 1, 2], [3, 0, 3, 1], [2, 1, 0, 3, 0]]},
			{"loai": "nghe", "canh": CAO, "hud": "Nốt cuối cùng",
				"loi": [[TEN, "(gảy đúng cả khúc... rồi thêm một nốt của mình)"], ["Thầy Dạy Nghe", "PHÙ DAO!"], [TEN, "Nhưng thêm nốt ấy vào nghe hay hơn mà thầy!"]]},
			{"loai": "noi", "hud": "Trốn phạt xuống Đài", "nguoi": [
				{"canh": DAI, "nut": "DeTuDanTho", "ten": "Đệ Tử Đàn", "cau": "Suỵt, đừng nói ta ở đây nhé!",
					"loi": ["Trạm trên núi vừa gảy xuống: 'Phù Dao trốn phạt, ai thấy thì giữ lại'.", "Ta gảy trả lời là chưa thấy. Lần thứ mấy rồi hả?"]}]},
		],
		"tra": {"canh": DAI, "nut": "TanHoai", "ten": "Tần Hoài", "cau": "Thầy đoàn trưởng ơi, con...",
			"loi": ["Nốt cuối con thêm vào, ta nghe thấy rồi.", [TEN, "Thầy cũng định phạt con ạ?"], "Hay lắm. Nhưng đừng gảy nó lúc báo giặc. Có đêm người ta chỉ kịp nghe đúng một khúc thôi.", "Lên đài đi. Ta muốn xem con gảy cái gì khi không ai bắt con gảy."]}},
	{"ma": "khong_hai_lan", "ten": "Không khúc nào hai lần", "ngan": "Không lặp lại", "kn": 1200,
		"giao": {"canh": DAI, "nut": "LinhGiaTrong", "ten": "Lính Đánh Trống", "cau": "Bác ơi, trống của bác kêu 'thùm' hay 'thùng'?",
			"loi": ["Bốn mươi năm đánh trống, chưa ai hỏi ta câu ấy. 'Thùm'. Trời ẩm thì 'thụp'.", "Lên đi cô bé. Người ta học thuộc đòn nhanh lắm đấy, đừng đánh mãi một kiểu."]},
		"buoc": [
			{"loai": "ha", "canh": DAI, "quai": ["nv_riu"], "so": 1, "dau": true, "luat": {"kieu": "doi_don"}, "hud": "Trận 1: Thí sinh Rìu", "cho": Vector3(7.0, 0, 4), "lui": Vector3(-1.0, 0, 4),
				"nhac": "Đánh mãi một đòn thì họ quen, hết đau. Đổi qua lại giữa J, K và 1.", "tha": [["nv_riu", Vector3(7.0, 0, 4)]]},
			{"loai": "ha", "canh": DAI, "quai": ["nv_dan"], "so": 1, "dau": true, "luat": {"kieu": "doi_don"}, "hud": "Trận 2: Sư tỷ cùng phái", "cho": Vector3(7.0, 0, 4), "lui": Vector3(-1.0, 0, 4),
				"nhac": "Sư tỷ thuộc hết mười hai khúc của phái. Gảy cái gì tỷ ấy chưa nghe đi.", "tha": [["nv_dan", Vector3(7.0, 0, 4)]],
				"nua": [["Sư Tỷ", "Khúc này là khúc thứ mấy? Ta chưa học!"], [TEN, "Dạ, chưa có số. Con mới nghĩ ra."]]},
			{"loai": "ha", "canh": DAI, "quai": ["nv_dau_si"], "so": 1, "dau": true, "luat": {"kieu": "doi_don"}, "hud": "Trận 3: Võ sĩ hẻm núi", "cho": Vector3(7.0, 0, 4), "lui": Vector3(-1.0, 0, 4),
				"nhac": "Trận cuối! Không khúc nào hai lần.", "tha": [["nv_dau_si", Vector3(7.0, 0, 4)]]},
		],
		"tra": {"canh": DAI, "nut": "LinhGiaTrong", "ten": "Lính Đánh Trống", "cau": "Con đánh có hay không bác?",
			"loi": ["Không ra bài bản gì hết. Nhưng ta gõ theo mà chẳng lạc nhịp lần nào, lạ thật.", [TEN, "Ơ, bác nghe xem. Cái anh Lính Giữ Đài kia... bước chân anh ấy kêu lạ lắm."]]}},
	{"ma": "hai_tieng", "ten": "Hai tiếng chồng nhau", "kn": 1200, "tu_tra": true, "giu": "Mình phải nghe cho ra tiếng của hắn.", "cat": [DAI, ["LinhCuTho", "TanHoai"]],
		"giao": {"canh": DAI, "nut": "DeTuDanTho", "ten": "Đệ Tử Đàn", "cau": "Sao thầy lại bị trói?",
			"loi": ["Tên lính ấy bắt thầy! Đánh gãy cả tay đoàn trưởng Thạch Sơn Phái!", "Phù Dao, đừng lên! Hắn không phải cái chum đâu!", [TEN, "Cái gì cũng có tiếng riêng. Tìm ra là vỡ thôi!"]]},
		"buoc": [
			{"loai": "kich", "canh": DAI, "cho": Vector3(3, 0, 4), "dung": Vector3(-2.6, 0, 4), "hud": "Tìm tiếng của hắn", "kich": "res://ui/nhiem_vu/kich_canh.gd",
				"vai": {"khue": ["nv_trinh_khue", Vector3(1.4, 0, 0), false], "hoai": ["nv_tan_hoai", Vector3(4.4, 0, -4.6), false]},
				"dien": [["lam", "hoai", "quy"], ["noi", "khue", "Con bé kia. Tránh ra.", 1.6], ["bam", KEY_J, "J để gảy thử một tiếng", "Tang?"], ["vong", "khue", Color(0.7, 0.7, 0.75), 2.2], ["cho", 0.9], ["bao", "Không phải tiếng này.", 1.6], ["bam", KEY_J, "J để gảy trầm hơn", "Tùng?"], ["vong", "khue", Color(1.0, 0.85, 0.4), 3.0], ["cho", 0.8], ["bao", "Có rồi! Một tiếng người. Buồn lắm.", 2.2], ["cho", 1.6],
					["bam", KEY_J, "J để ngân cho nó vỡ", "Tùng..."], ["vong", "khue", Color(1.0, 0.85, 0.4), 3.4], ["cho", 0.5], ["vong", "khue", Color(1.0, 0.1, 0.12), 5.0], ["rung", 0.6], ["no", "khue", Color(1.0, 0.12, 0.12), 1.6], ["bao", "Có tiếng thứ hai nằm chồng lên. Tiếng này không phải của người!", 3.0], ["cho", 1.8], ["noi", "khue", "Ngươi nghe thấy à?", 1.8]]},
			{"loai": "kich", "canh": DAI, "kn": 4450, "cho": Vector3(3, 0, 4), "lui": Vector3(14, 0, 16), "hud": "Chặn kẻ cầm chùy", "kich": "res://ui/nhiem_vu/kich_tran_thua.gd",
				"trum": "nv_trinh_khue", "phu": [["nv_tan_hoai", Vector3(6.4, 0, -1.8), false, "quy"]], "nhac": "Gọi tiếng này thì tiếng kia át đi! Không tìm ra được!",
				"noi": ["Đừng nghe nữa. Đau đấy.", "Ta cũng nghe thấy nó. Đêm nào cũng nghe.", "Ngủ đi, nhóc."]},
			{"loai": "nghe", "canh": DAI, "hud": "Tai còn ù",
				"loi": [[TEN, "Hai tiếng. Một tiếng người, một tiếng không phải người."], [TEN, "Nếu mình ngân cho vỡ, thì cái nào vỡ trước?"], ["Đệ Tử Đàn", "Phù Dao! Khán đài sập rồi! Có người kẹt bên dưới!"]]},
		]},
	{"ma": "duoi_gach", "ten": "Dưới đống gạch", "kn": 2500,
		"giao": {"canh": DAI, "nut": "LinhSanT", "ten": "Lính Coi Rìu", "cau": "Người kẹt ở đâu?",
			"loi": ["Đâu đó phía chân tường! Gạch đổ kín hết, gọi không thấy ai trả lời.", "Cô ở Thiên Âm Môn thì... thì nghe giùm bọn tôi. Xin cô đấy."]},
		"buoc": [
			{"loai": "kich", "canh": DAI, "giu": "Còn người dưới gạch.", "cho": Vector3(-18, 0, 13), "hud": "Tìm người kẹt", "kich": "res://ui/nhiem_vu/kich_lang_nghe.gd",
				"nhac": "Bấm J gõ xuống đất rồi lắng nghe. Tiếng đáp càng to là càng gần, sát bên thì đào lên.",
				"kep": [["ban_nam", Vector3(-24, 0, 7), "Tôi tưởng chết rồi!"], ["tre_con", Vector3(-20, 0, 18), "Chị ơi! Cháu gõ mỏi cả tay!"], ["linh_thach_son", Vector3(-9, 0, 17), "Người Thiên Âm Môn... nghe thấy tôi à?"]]},
			{"loai": "ha", "canh": DAI, "quai": ["nv_ma_cung"], "so": 6, "hud": "Hạ bọn leo tường", "cho": Vector3(-20, 0, 14), "lui": Vector3(-6, 0, 20), "do": "Tai hết ù rồi. Đứng dậy.",
				"nhac": "Hắc Vực leo tường! Chắn trước người bị thương.",
				"tha": [["nv_ma_cung", Vector3(-24, 0, 8)], ["nv_ma_cung", Vector3(-24, 0, 14)], ["nv_ma_cung", Vector3(-22, 0, 18)], ["nv_ma_cung", Vector3(-19, 0, 6)], ["nv_ma_cung", Vector3(-26, 0, 17)], ["nv_ma_cung", Vector3(-17, 0, 19)]]},
		],
		"tra": {"canh": DAI, "nut": "LinhSanT", "ten": "Lính Coi Rìu", "cau": "Ba người, đủ cả ba.",
			"loi": ["Cô gõ mấy cái mà biết họ nằm đâu... Tôi đứng ngay cạnh, có nghe thấy gì đâu.", [TEN, "Tại anh không quen nghe thôi."], "Ừ. ...Có lẽ bọn tôi không quen thật."]}},
	{"ma": "bat_keu_duc", "ten": "Cái bát kêu đục", "kn": 4250, "tu_nhan": true, "tu_tra": true, "sang": [GOM, "dem"], "vang": GOM, "tru": ["OngBanChum"],
		"giao": {"canh": GOM, "ten": "giữa chợ", "cho": Vector3(-14, 0, 14)},
		"buoc": [
			{"loai": "noi", "hud": "Gặp Ông Bán Chum", "nguoi": [{"canh": GOM, "nut": "OngBanChum", "ten": "Ông Bán Chum", "cau": "Ông ơi, cháu trả tiền cái chum.",
				"loi": ["Tiền nong gì. Nghe nói hôm nay cháu gõ mà cứu được ba mạng người.", "Gõ thử chum mới của ông xem kêu thế nào. Còn đống bát kia, ông nghe cứ là lạ."]}]},
			{"loai": "xem", "hud": "Gõ thử đồ gốm", "vat": [
				{"canh": GOM, "nut": "NvChum", "cho": Vector3(-20, 0, 8), "hinh": "luoi", "luoi": DO_GOM + "chum7_3.obj", "bang": BANG, "chu": "E  Gõ chum cũ", "o_lai": true,
					"loi": [[TEN, "Tinh... Trong veo. Đất năm ngoái."]]},
				{"canh": GOM, "nut": "NvBat1", "cho": Vector3(-10, 0, 8), "hinh": "luoi", "luoi": DO_GOM + "binh_to.obj", "bang": BANG, "chu": "E  Gõ bình mới", "o_lai": true,
					"loi": [[TEN, "Bục. Đục ngầu."]]},
				{"canh": GOM, "nut": "NvBat2", "cho": Vector3(-6, 0, 13), "hinh": "luoi", "luoi": DO_GOM + "chum7_6.obj", "bang": BANG, "chu": "E  Gõ chum mới", "o_lai": true,
					"loi": [[TEN, "Cái này cũng đục. Đất năm nay làm sao thế?"], [TEN, "Mà tiếng đục này... mình nghe ở đâu rồi. Trên người hắn."]]}]},
			{"loai": "kich", "canh": GOM, "cho": Vector3(-14, 0, 15), "hud": "Tập chiêu 2", "kich": COC,
				"bo": [[Vector3(-1.0, 0, 0), Vector3(1.0, 0, 0)]],
				"nhac": "Bấm 2: Điệp Vũ Hồi Phong. Bướm bay đi rồi quay về, trúng cả hai cọc.", "sai": "Chưa đủ hai cọc. Đứng gần hơn rồi gảy lại.", "dong": "Chiêu 2 trúng %d/%d cọc",
				"moi": {"hud": "Tập chiêu 3", "chieu": 2, "tre": 1.0, "nhac": "Bấm 3: Khúc Thách Đấu. Tiếng đàn lan một vòng rộng, trúng cả hai cọc.", "dong": "Chiêu 3 trúng %d/%d cọc"}},
			{"loai": "nghe", "canh": GOM, "hud": "Áp tai xuống đất",
				"loi": [[TEN, "Đất này người ta đào ở đâu về nhỉ?"], [TEN, "Mai hỏi thợ gốm. Rồi trốn đi xem thử."], [TEN, "Suỵt. ...Dưới đất hình như có tiếng ai thở."]]},
		]},
]
