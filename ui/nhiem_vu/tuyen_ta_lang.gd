extends RefCounted
## Tuyến nhiệm vụ cấp 1-5 của Tạ Lãng (Quạt nam). Sườn: docs/nhiem_vu/so_bo_19_nguoi.md; cốt truyện: docs/truyen_nhan_vat/vung_thuy.md.

const TEN := "Tạ Lãng"
const BEN := "res://canh/thuy/ben_cang/ben_cang.tscn"
const CHO := "res://canh/thuy/cho_noi/cho_noi.tscn"
const DAI := "res://canh/thuy/dai_tuyen_thuy/dai_tuyen_thuy.tscn"
const COC := "res://ui/nhiem_vu/kich_coc.gd"
const DUNG_LUC := "res://ui/nhiem_vu/kich_dung_luc.gd"
const SAN := [Vector3(0, 0, 4.6), 7.0]
const DAU := ["ThiTruong", "ThiQuat"]
const MAT_SAU := []

const NGUOI := {
	"NvBaVai": {"ten": "Bà Lão Bán Vải", "cd": "ba_vai", "anh": "ba_vai", "canh": CHO, "cho": Vector3(3.0, 0, -1.6), "huong": "trai", "tu": ["on_bon_muoi", -1],
		"loi": ["Vải Chợ Nổi đây! Mua thì mua, không mua ta quạt cho mát!"]},
}
const BAY := []

const NHIEM_VU := [
	{"ma": "nem_luoi", "ten": "Tên ném lưới", "kn": 100, "tu_nhan": true, "tu_tra": true, "sang": [BEN, "hoi_tuong"], "vang": BEN,
		"giao": {"canh": BEN, "ten": "mép bến", "cho": Vector3(8, 0, -1)},
		"buoc": [
			{"loai": "nghe", "canh": BEN, "cho": Vector3(8, 0, -1), "hud": "Trận đầu tiên",
				"loi": [["Tên Cướp Biển", "Nhóc con một thuyền một quạt mà đòi săn thưởng à? Lại đây ông dạy!"], [TEN, "Năm ấy mình mười lăm. Mình tưởng cứ nhanh là thắng."]]},
			{"loai": "kich", "canh": BEN, "cho": Vector3(8, 0, -1), "hud": "Tấm lưới bay tới", "kich": DUNG_LUC, "do_vat": "luoi", "dong": "Hất lưới %d/%d", "truot": "Dính lưới!",
				"nhac": "Hắn ném lưới. Vòng trắng khép vào vòng vàng thì bấm J phẩy quạt.",
				"luot": [{"tu": Vector3(9, 0, 0), "lau": 1.1, "thua": true, "chu": "Dính lưới! Rơi tõm xuống biển."}, {"tu": Vector3(9, 0, 0), "lau": 1.9, "chu": "Một tháng sau: hất được rồi!"}, {"tu": Vector3(-9, 0, 1), "lau": 1.6, "chu": "Cổ tay hắn xoay trước khi ném!"},
					{"tu": Vector3(9, 0, 2), "lau": 1.35, "chu": "Trả lại đúng ngón ấy này!"}]},
			{"loai": "kich", "canh": BEN, "cho": Vector3(8, 0, -1), "hud": "Tập chiêu 1", "kich": COC, "chieu": 0,
				"bo": [[Vector3(-1.0, 0, 0), Vector3(1.0, 0, 0)]],
				"nhac": "Lướt qua mà cứa bằng mép quạt. Bấm 1: Quạt Lăn Vai, trúng cả hai cọc.", "sai": "Chưa đủ hai cọc. Đứng gần hơn rồi thử lại.", "dong": "Chiêu 1 trúng %d/%d cọc",
				"moi": {"bo": [[Vector3(-1.0, 0, 0)], [Vector3(1.0, 0, 0)]], "dem_tu": 1, "nhac": "Lướt qua mà cứa bằng mép quạt. Bấm 1: Rẽ Nước, mỗi cọc một nhát.", "sai": "Hụt rồi. Đứng gần hơn rồi thử lại.", "dong": "trúng %d/%d cọc"}},
			{"loai": "nghe", "canh": BEN, "hud": "Học người thắng mình",
				"loi": [[TEN, "Mình bó hắn trong chính tấm lưới của hắn, đem đi lĩnh thưởng. Rồi mời hắn một chén."], [TEN, "Từ đó ai đánh bại mình, mình học người ấy. Tới giờ là bốn mươi trận thua."]]},
		]},
	{"ma": "on_bon_muoi", "ten": "Ơn bốn mươi người", "ngan": "Bốn mươi ơn", "kn": 250,
		"giao": {"canh": BEN, "nut": "NguDan", "ten": "Ngư Dân", "cau": "Hàng của tôi về chưa bác?",
			"loi": ["Ba gói đây. Cuối năm nào cậu cũng gửi quà cho mấy người từng đánh cậu, kể cũng lạ.", "Lão Chài với cậu Thủy Thủ đang ở bến. Còn bà bán vải thì cậu phải sang Chợ Nổi."]},
		"buoc": [
			{"loai": "noi", "hud": "Tặng quà ở bến", "nguoi": [
				{"canh": BEN, "nut": "LaoChai", "ten": "Lão Chài", "cau": "Trận thứ bảy, cháu nhớ ơn ông.",
					"loi": ["Trận nào? À, cái lần cậu nhảy lên thuyền ta đòi bắt cướp, ta tưởng cướp nên phang một mái chèo.", "Rượu à? Ngon. Mà ta có dạy gì cậu đâu?"], "hoi": [["Dạy cháu ngó phía sau.", ["Ha! Vậy thì đáng một vò."]], ["Dạy cháu hỏi trước khi nhảy.", ["Bài ấy thì cậu học chưa thuộc đâu."]]]},
				{"canh": BEN, "nut": "ThuyThu", "ten": "Thủy Thủ", "cau": "Trận thứ mười chín, của anh đây.",
					"loi": ["Trận mười chín là trận tôi đá cậu bay khỏi cột buồm hả? Hôm ấy sóng to, may thôi.", "Thuyền cậu lúc nào cũng quay mũi ra khơi thế kia, không sợ người ta bảo hèn à?"], "hoi": [["Hèn thì mới sống tới giờ.", ["Nói thật nghe cũng dễ ghét."]], ["Để đi cho lẹ thôi mà.", ["Ừ. Lẹ tới mức chưa ai kịp chào cậu lần nào."]]]}]},
		],
		"tra": {"canh": CHO, "nut": "NvBaVai", "ten": "Bà Lão Bán Vải", "cau": "Trận thứ ba mươi mốt. Cháu mang trà tới.",
			"loi": ["Thằng ranh tóc bạc! Hôm ấy mày mặc cả ba xu, ta quạt có một cái mà rơi luôn xuống biển.", [TEN, "Cháu học được nửa cái quạt ấy rồi đấy bà."], "Nửa thì chưa ăn thua. Uống trà đi, bao giờ rảnh ta dạy nốt."]}},
	{"ma": "ba_to_truy_na", "ten": "Ba tờ truy nã", "kn": 500,
		"giao": {"canh": CHO, "nut": "QuanPhienCho", "ten": "Quan Phiên Chợ", "cau": "Hôm nay có tờ nào mới không?",
			"loi": ["Ba tờ! Cả ba đang lẫn trong đám đông giữa chợ. Lính cứ tới gần là chúng lủi.", "Nhìn cho kỹ rồi hãy động tay. Tuần trước có người lật nhầm mặt ông bán cá."]},
		"buoc": [
			{"loai": "kich", "canh": CHO, "cho": Vector3(0, 0, -1), "lui": Vector3(16, 0, -1), "hud": "Tìm người trong giấy", "kich": "res://ui/nhiem_vu/kich_tim_mat.gd", "do": "Nhớ mặt hắn rồi. Đứng dậy.",
				"nhac": "Đọc giấy ở góc màn hình, tìm đúng người rồi tới gần bấm J.",
				"dan": [["lao_cheo", Vector3(-7, 0, 0), "phai"], ["thu_sinh", Vector3(-4, 0, 2.6), "xuong"], ["thuy_thu", Vector3(5.6, 0, 2.6), "trai"], ["hai_thuoc", Vector3(-2, 0, -3), "phai"], ["ban_nam", Vector3(-8, 0, -3.4), "xuong"], ["phu_ganh", Vector3(6.4, 0, -1.4), "trai"], ["va_luoi", Vector3(0.6, 0, 2.8), "xuong"], ["ba_gia", Vector3(-9, 0, 2.2), "phai"]],
				"truy": [
					{"o": 0, "giay": ["Tóc bạc búi trên đỉnh đầu.", "Áo nâu vá nhiều miếng.", "Tay cầm mái chèo."], "keu": "“Lão chèo đò” giật bộ tóc giả ra!", "quai": [["lau_dao", Vector3(0, 0, 0)], ["lau_dao", Vector3(1.4, 0, 1)]]},
					{"o": 2, "giay": ["Áo trắng ngà, thắt lưng xanh.", "Buộc dải khăn xanh trên tóc.", "Tay không cầm gì."], "keu": "“Thủy thủ” rút dao trong tay áo!", "quai": [["lau_dao", Vector3(0, 0, 0)], ["lau_no", Vector3(1.6, 0, -1)]]},
					{"o": 3, "giay": ["Đội nón lá.", "Lưng đeo gùi, không gánh thúng.", "Cầm liềm."], "keu": "“Người hái thuốc” quăng gùi, huýt sáo gọi đồng bọn!", "quai": [["lau_dao", Vector3(0, 0, 0)], ["lau_dao", Vector3(-1.6, 0, 1)], ["lau_no", Vector3(1.6, 0, 1)]]}]},
		],
		"tra": {"canh": CHO, "nut": "QuanPhienCho", "ten": "Quan Phiên Chợ", "cau": "Đủ ba tờ.",
			"loi": ["Tiền thưởng đây. Này, trong người chúng toàn lọ đỏ. Đem lên cung nhé.", "Còn vài tên nữa nghe đâu trà trộn vào Đài Tuyển Người. Anh có đi không?"]}},
	{"ma": "mui_thuyen", "ten": "Mũi thuyền quay ra khơi", "ngan": "Mũi thuyền", "kn": 600,
		"giao": {"canh": BEN, "nut": "BaGiaNgongCon", "ten": "Bà Lão Ngóng Con", "cau": "Bà cho cháu hỏi đường lên Đài.",
			"loi": ["Đi thẳng cầu bắc là tới. Cậu có thuyền mà, sao không chèo sang?", [TEN, "Thuyền cháu đậu quay mũi ra khơi rồi. Quay lại thì mất công."], "Lúc nào cũng sẵn chạy thế thì mệt lắm con."]},
		"buoc": [
			{"loai": "noi", "hud": "Tìm mặt quen ở Đài", "nguoi": [
				{"canh": DAI, "nut": "CaCuoc", "ten": "Người Thích Đoán", "cau": "Có thấy ai lạ mặt không?",
					"loi": ["Lạ mặt thì có cậu. Muốn nhìn cho rõ thì lên đài mà nhìn, trên ấy thấy hết cả hai bờ.", "Ta đặt ba xu cửa cậu thua. Người ta bảo cậu thua giỏi lắm."]},
				{"canh": DAI, "nut": "TrongTaiThuy", "ten": "Trọng Tài", "cau": "Cho tôi ghi tên.",
					"loi": ["Tên?", [TEN, "Tạ Lãng. Không môn phái."], "Phái nào dạy?", [TEN, "Bốn mươi người, kể ra thì lâu lắm."], "...Ghi là 'nhiều'."]}]},
		],
		"tra": {"canh": DAI, "nut": "MacHaiDuong", "ten": "Mạc Hải Đường", "cau": "Các chủ gọi tôi?",
			"loi": ["Cậu tới đây bắt người, đừng tưởng ta không biết. Tên thứ nhất ở khán đài đông, tên thứ hai đứng cạnh quán trà.", "Cứ thi cho đàng hoàng đã. Nợ ta hai lượng tiền neo thuyền, thắng thì xóa."],
			"hoi": [["Thua thì sao?", ["Thua thì cậu lại học được một ngón nữa. Lãi còn gì."]], ["Các chủ nhớ dai thật.", ["Người đi biển không nhớ nợ thì chìm từ lâu rồi."]]]}},
	{"ma": "hoc_lom", "ten": "Học lỏm", "kn": 1400, "cat": [DAI, DAU],
		"giao": {"canh": DAI, "nut": "DanhTrong", "ten": "Người Đánh Trống", "cau": "Tôi đấu với ai?",
			"loi": ["Ba người, mỗi người một ngón. Nghe bảo cậu xem ai đánh vài lần là đánh lại được y hệt?", [TEN, "Ba lần. Ít hơn thì dở, nhiều hơn thì đau."]]},
		"buoc": [
			{"loai": "ha", "canh": DAI, "quai": ["nv_truong"], "so": 1, "dau": true, "san": SAN, "luat": {"kieu": "hoc_lom"}, "hud": "Trận 1: Đệ tử Bích Thủy", "cho": Vector3(4.4, 0, 5), "lui": Vector3(-4, 0, 5),
				"nhac": "Né đòn của hắn ba lần (bấm L đúng lúc) là học được, rồi đánh trả cho đau.", "tha": [["nv_truong", Vector3(4.4, 0, 5)]]},
			{"loai": "ha", "canh": DAI, "quai": ["nv_quat"], "so": 1, "dau": true, "san": SAN, "luat": {"kieu": "hoc_lom"}, "hud": "Trận 2: Đệ tử Băng Tâm", "cho": Vector3(4.4, 0, 5), "lui": Vector3(-4, 0, 5),
				"nhac": "Hắn cũng cầm quạt. Xem cổ tay hắn.", "tha": [["nv_quat", Vector3(4.4, 0, 5)]]},
			{"loai": "ha", "canh": DAI, "quai": ["nv_dau_si"], "so": 1, "dau": true, "san": SAN, "luat": {"kieu": "hoc_lom"}, "hud": "Trận 3: Võ sĩ vùng cao", "cho": Vector3(4.4, 0, 5), "lui": Vector3(-4, 0, 5),
				"nhac": "Nắm đấm nặng. Né ba lần rồi trả lại hắn.", "tha": [["nv_dau_si", Vector3(4.4, 0, 5)]], "nua": [["Võ Sĩ", "Ơ, đấy là ngón của tôi mà!"], [TEN, "Mượn tạm. Có trả ơn cuối năm."]]},
		],
		"tra": {"canh": DAI, "nut": "DanhTrong", "ten": "Người Đánh Trống", "cau": "Thắng hết rồi, chán ghê.",
			"loi": ["Thắng mà chán?", [TEN, "Thắng thì có học thêm được gì đâu bác."], "Vậy thì coi kìa, cái thứ đang trồi lên giữa hồ chắc dạy được cậu đấy."]}},
	{"ma": "bon_muoi_mot", "ten": "Trận bốn mươi mốt", "kn": 1200, "tu_tra": true, "giu": "Thuyền thì sẵn đấy. Nhưng xem hắn đánh thêm chút đã.", "cat": [DAI, DAU],
		"giao": {"canh": DAI, "nut": "CaCuoc", "ten": "Người Thích Đoán", "cau": "Còn nhận cược không?",
			"loi": ["Cược cái đầu cậu! Hắc Vực lên bờ rồi, chạy đi!", [TEN, "Thuyền tôi quay mũi sẵn rồi. Năm nhịp là ra khơi."], [TEN, "...Mà người kia đánh hay quá. Xem một chút thôi."]]},
		"buoc": [
			{"loai": "ha", "canh": DAI, "quai": ["yeu_ngu"], "so": 4, "hud": "Đánh yêu ngư lên sân", "cho": Vector3(0, 0, 5), "lui": Vector3(0, 0, 21), "do": "Chưa tới bốn mươi mốt đâu. Dậy.", "nhac": "Muốn xem hắn thì phải dọn đám này đã.",
				"tha": [["yeu_ngu", Vector3(-5, 0, 3)], ["yeu_ngu", Vector3(5, 0, 3)], ["yeu_ngu", Vector3(-4, 0, 8)], ["yeu_ngu", Vector3(4, 0, 8)]]},
			{"loai": "kich", "canh": DAI, "kn": 4450, "cho": Vector3(0, 0, 5), "lui": Vector3(0, 0, 21), "hud": "Trận thứ bốn mươi mốt", "kich": "res://ui/nhiem_vu/kich_tran_thua.gd",
				"trum": "nv_thuy_ma", "nhac": "Cầm cự mà nhìn cho kỹ hắn ra đòn!", "noi": ["Né cũng được đấy.", "Nhìn gì? Muốn học à?", "Ngón này ngươi học không nổi đâu."]},
			{"loai": "nghe", "canh": DAI, "hud": "Thua, mà chưa kịp học",
				"loi": [[TEN, "Bốn mươi mốt. Vai xoay trước, rồi nước mới xoáy theo..."], [TEN, "Mình nhớ được nửa ngón thì Trầm Uyên bước ra."], [TEN, "Một chiêu. Hắn chết rồi. Mà khoan... chiêu ấy sao quen thế?"]]},
		]},
	{"ma": "hai_vet", "ten": "Hai vết giống nhau", "kn": 2500, "cat": [DAI, DAU],
		"giao": {"canh": DAI, "nut": "CaCuocBan", "ten": "Phu Khuân Vác", "cau": "Mọi người reo gì thế?",
			"loi": ["Đoàn trưởng giết nó bằng một chiêu! Thắng rồi! Cả thành đốt pháo!", "Sân bắc còn vài con chạy lạc, lính đang đuổi."]},
		"buoc": [
			{"loai": "ha", "canh": DAI, "quai": ["yeu_ngu", "nv_ma_cung"], "so": 6, "hud": "Dọn bọn còn sót", "cho": Vector3(0, 0, -28.5), "lui": Vector3(0, 0, -21), "do": "Dậy. Xem xong rồi hẵng nằm.", "nhac": "Dọn cho nhanh, còn quay lại xem cái sân.",
				"tha": [["yeu_ngu", Vector3(-2.5, 0, -28)], ["yeu_ngu", Vector3(2.5, 0, -28)], ["nv_ma_cung", Vector3(0, 0, -31)], ["yeu_ngu", Vector3(-4, 0, -30.5)], ["nv_ma_cung", Vector3(4, 0, -30.5)], ["nv_ma_cung", Vector3(0, 0, -26.5)]]},
			{"loai": "xem", "hud": "Xem vết đòn trên sân", "vat": [
				{"canh": DAI, "nut": "NvVet1", "cho": Vector3(-4, 0, 7), "hinh": "vet_don", "xoan": false, "chu": "E  Xem vết thứ nhất", "o_lai": true, "loi": [[TEN, "Vết quạt của mình. Mảnh, thẳng, nông choẹt."]]},
				{"canh": DAI, "nut": "NvVet2", "cho": Vector3(3.6, 0, 7.4), "hinh": "vet_don", "chu": "E  Xem vết thứ hai", "o_lai": true, "loi": [[TEN, "Vết của kẻ đã chết. Ba vòng xoáy, mép đá cháy đen."]]},
				{"canh": DAI, "nut": "NvVet3", "cho": Vector3(1, 0, 2.2), "hinh": "vet_don", "chu": "E  Xem vết thứ ba", "o_lai": true, "loi": [[TEN, "Vết của Trầm Uyên. Ba vòng xoáy, mép đá... cũng cháy đen."], [TEN, "Hai người chưa gặp nhau bao giờ mà ra cùng một ngón. Thua bốn mươi mốt trận, mình không nhìn nhầm chuyện này được."]]}]},
		],
		"tra": {"canh": DAI, "nut": "MacHaiDuong", "ten": "Mạc Hải Đường", "cau": "Các chủ, tôi hỏi một câu thôi.",
			"loi": [[TEN, "Ai dạy Trầm đoàn trưởng ngón ấy?"], "...Cậu nhìn thấy gì?", [TEN, "Thấy hai cái vết giống nhau."], "Nói nhỏ thôi. Tiền neo thuyền ta xóa. Vài hôm nữa ta sẽ có việc nhờ cậu."]}},
	{"ma": "quat_ba_lao", "ten": "Quạt của bà lão", "kn": 4250, "tu_nhan": true, "tu_tra": true, "sang": [CHO, "dem"], "vang": CHO,
		"giao": {"canh": CHO, "ten": "giữa chợ", "cho": Vector3(10, 0, -1)},
		"buoc": [
			{"loai": "noi", "hud": "Tìm Bà Lão Bán Vải", "nguoi": [{"canh": CHO, "nut": "NvBaVai", "ten": "Bà Lão Bán Vải", "cau": "Bà ơi, dạy nốt cháu nửa kia đi.",
				"loi": ["Lại thua hả? Mặt mày hớn hở thế kia là thua rồi.", [TEN, "Trận bốn mươi mốt. Mà người dạy chết mất rồi, cháu chưa kịp hỏi."], "Vậy thì học người còn sống đi. Đứng cho vững, ta quạt đây."]}]},
			{"loai": "kich", "canh": CHO, "cho": Vector3(-2.4, 0, -1), "hud": "Đứng trước quạt của bà", "kich": DUNG_LUC, "do_vat": "gio", "nga": false, "dong": "Đỡ quạt %d/%d", "truot": "Suýt rơi xuống nước!",
				"nhac": "Bà quạt từng cơn. Vòng trắng khép vào vòng vàng thì bấm J, quạt ngược lại đúng lúc gió đổi chiều.",
				"luot": [{"tu": Vector3(7, 0, 0), "lau": 1.9, "chu": "Đừng chống. Đợi gió quay!"}, {"tu": Vector3(7, 0, 1), "lau": 1.6, "chu": "Gió nào ra khơi rồi cũng về bờ."}, {"tu": Vector3(7, 0, -1), "lau": 1.35, "chu": "Đấy! Lần này ta suýt rơi!"}]},
			{"loai": "kich", "canh": CHO, "cho": Vector3(-2.4, 0, -1), "hud": "Tập chiêu 2", "kich": COC,
				"bo": [[Vector3(-0.9, 0, 0), Vector3(0.9, 0, 0)]],
				"nhac": "Bấm 2: Quạt Của Bà Lão. Kéo gió về rồi thổi bay, trúng cả hai cọc.", "sai": "Chưa đủ hai cọc. Lùi ra một chút, đứng thẳng hướng rồi thử lại.", "dong": "Chiêu 2 trúng %d/%d cọc",
				"moi": {"nhac": "Bấm 2: Xoáy Lụa. Kéo gió xoay ba vòng quanh người, trúng cả hai cọc.", "sai": "Chưa đủ hai cọc. Đứng gần hơn rồi thử lại."}},
			{"loai": "nghe", "canh": CHO, "hud": "Uống trà với bà",
				"loi": [["Bà Lão Bán Vải", "Mày thua bốn mươi mốt trận, đi khắp biển. Có chỗ nào mày muốn ở lại không?"], [TEN, "Chưa bà ạ. Mũi thuyền cháu vẫn quay ra khơi."], [TEN, "(Mà lạ. Tối nay mình lại đậu thuyền quay mũi vào.)"]]},
		]},
]
