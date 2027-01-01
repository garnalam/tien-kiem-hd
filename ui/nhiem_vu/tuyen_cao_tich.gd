extends RefCounted
## Tuyến nhiệm vụ cấp 1-5 của Cao Tịch (Đàn nam). Sườn: docs/nhiem_vu/so_bo_19_nguoi.md; cốt truyện: docs/truyen_nhan_vat/vung_tho.md.

const TEN := "Cao Tịch"
const CAO := "res://canh/tho/cao_nguyen_gio/cao_nguyen_gio.tscn"
const DONG := "res://canh/tho/dong_co/dong_co.tscn"
const DAI := "res://canh/tho/dai_tuyen_tho/dai_tuyen_tho.tscn"
const COC := "res://ui/nhiem_vu/kich_coc.gd"
const DAN := {"hinh": "luoi", "luoi": "res://canh/tho/cao_nguyen_gio/ban_dan.obj", "bang": "res://canh/tho/cao_nguyen_gio/bang_mau.png"}
const MAT_SAU := [["manh_ao_choang", DAI, ["LinhCuTho", "TanHoai"]]]

const NGUOI := {}
const BAY := []

const NHIEM_VU := [
	{"ma": "la_co", "ten": "Lá cờ bên kia hẻm", "kn": 100, "tu_nhan": true, "tu_tra": true, "sang": [CAO, "hoi_tuong"], "vang": CAO,
		"giao": {"canh": CAO, "ten": "chỗ gió to nhất", "cho": Vector3(14, 0, 12)},
		"buoc": [
			{"loai": "nghe", "canh": CAO, "cho": Vector3(14, 0, 12), "hud": "Sáng sau đêm gió lớn",
				"loi": [[TEN, "Sáng ấy thầy ngồi bên cây đàn đứt cả bảy dây. Mười ngón tay rách hết."], [TEN, "Ngoài cửa người ta ném đá vào."], [TEN, "Mình mang chính cây đàn ấy lên đây, cắm một lá cờ ở bên kia hẻm. Bao giờ cờ động mới thôi."]]},
			{"loai": "kich", "canh": CAO, "cho": Vector3(14, 0, 12), "hud": "Gảy ngược gió", "kich": "res://ui/nhiem_vu/kich_dung_luc.gd", "do_vat": "gio", "dong": "Gảy ngược gió %d/%d", "truot": "Gió thổi tan tiếng đàn", "nga": false, "phim_ten": "J",
				"nhac": "Gió tạt từng cơn. Vòng trắng khép vào vòng vàng là lúc gió ngớt: bấm J mà gảy.",
				"luot": [{"tu": Vector3(11, 0, 0), "lau": 2.2, "chu": "Năm đầu: tan mất"}, {"tu": Vector3(11, 0, -2), "lau": 1.9, "chu": "Năm thứ hai: đi được nửa hẻm"}, {"tu": Vector3(11, 0, 2), "lau": 1.6, "chu": "Năm thứ tư: CỜ ĐỘNG!"},
					{"tu": Vector3(11, 0, 0), "lau": 1.35, "chu": "Năm thứ năm: tiếng mỏng như lưỡi dao"}, {"tu": Vector3(11, 0, -1), "lau": 1.15, "chu": "Năm thứ sáu: CỜ ĐỨT ĐÔI!"}]},
			{"loai": "kich", "canh": CAO, "cho": Vector3(12, 0, 12), "hud": "Tập chiêu 1", "kich": COC, "chieu": 0,
				"bo": [[Vector3(0, 0, 0)], [Vector3(-0.8, 0, 0), Vector3(0.8, 0, 0)]],
				"nhac": "Tiếng đàn bay xa mà vẫn sắc. Bấm 1: Liên Châu Thạch.", "sai": "Chưa trúng hết. Đứng thẳng hàng với cọc rồi gảy lại.", "dong": "Chiêu 1 trúng %d/%d cọc",
				"moi": {"bo": [[Vector3(0, 0, 0)], [Vector3(-0.8, 0, 0)], [Vector3(0.8, 0, 0)]], "tre": 1.0, "dem_tu": 1, "nhac": "Tiếng đàn bay xa mà vẫn sắc. Bấm 1: Dội Âm, mỗi cọc một tiếng.", "dong": "trúng %d/%d cọc"}},
		]},
	{"ma": "bay_soi_day", "ten": "Bảy sợi dây", "kn": 250,
		"giao": {"canh": CAO, "nut": "ThayNghe", "ten": "Thầy Dạy Nghe", "cau": "Cờ đứt rồi, thầy ạ.",
			"loi": ["Ta nghe thấy rồi. Cả nhà phái nghe thấy.", "Con gảy giỏi hơn ta rồi. Nhưng con chưa hỏi ai lần nào: cây đàn con đang ôm là đàn gì.", "Đi hỏi đi."]},
		"buoc": [
			{"loai": "noi", "hud": "Hỏi về cây đàn", "nguoi": [
				{"canh": CAO, "nut": "ThoDayDan", "ten": "Thợ Căng Dây", "cau": "Đàn của thầy tôi, ông căng dây phải không?",
					"loi": ["Bảy sợi, tôi căng từ hôm trước. Dây mới, tốt lắm, gảy cả năm không đứt.", "Vậy mà một đêm đứt sạch. Đứt từ sợi trầm trước, rồi lên dần. Người gảy phải bật máu tay mới đứt kiểu ấy."],
					"hoi": [["Sao không ai tin thầy?", ["Vì tôi là thợ của Thiên Âm Môn. Lời tôi thì người ta tính vào phe thầy cậu rồi."]], ["Gảy to thế mà không ai nghe.", ["Hoặc có người nghe mà không nói."]]]},
				{"canh": CAO, "nut": "DeTuMai", "ten": "Đệ Tử Buộc Mái", "cau": "Đêm gió lớn, anh ở đâu?",
					"loi": ["Trên mái này, giữ cho nó khỏi bay. Gió gào tới mức tôi hét mà không nghe thấy tiếng mình.", "Tôi không nghe thấy đàn. Tôi nói thật thế, rồi cả nhà phái giận tôi mất nửa năm."],
					"hoi": [["Vậy là thầy gảy chưa đủ to.", ["Tôi có nói vậy đâu. Tôi nói tôi đứng ngược gió."]], ["Sao anh không nói dối cho xong?", ["Thầy bảo: có sao thì nói vậy. Không nghe cũng là một câu trả lời."]]]},
				{"canh": CAO, "nut": "DeTuBuocVai", "ten": "Đệ Tử Xem Gió", "cau": "Đêm ấy gió hướng nào?",
					"loi": ["Tôi có chép. Gió đông nam, cấp to nhất, thổi từ tường về đây.", "Tiếng đàn phải đi ngược gió mới tới được tường. Tới được chút nào là giỏi lắm rồi."]}]},
		],
		"tra": {"canh": CAO, "nut": "ThayNghe", "ten": "Thầy Dạy Nghe", "cau": "Đàn này là đàn báo động đêm ấy.",
			"loi": ["Rồi con nghe được gì nữa?", [TEN, "Có người nói: hoặc có ai đó nghe mà không nói."], "Con vừa nghe người khác nói hết câu. Lần đầu đấy.", "Thầy con dưới Đài Tuyển Người. Xuống với thầy đi."]}},
	{"ma": "duong_xuong_nui", "ten": "Đường xuống núi", "kn": 400,
		"giao": {"canh": CAO, "nut": "DeTuGacTay", "ten": "Đệ Tử Gác Cổng", "cau": "Đường xuống có đi được không?",
			"loi": ["Đồng Cỏ đang có sói với bò hoang, mấy đứa nhỏ xuống không được.", "Sư huynh gảy từ xa thì chúng chưa kịp tới. Cứ đứng cách ba bốn bước là vừa."]},
		"buoc": [
			{"loai": "ha", "canh": DONG, "quai": ["soi_co", "bo_hoang"], "so": 5, "hud": "Hạ sói và bò hoang", "cho": Vector3(36, 0, 0), "lui": Vector3(46, 0, -4), "luat": {"kieu": "giu_xa", "xa": 3.4}, "do": "Dây chưa đứt. Gảy tiếp.",
				"nhac": "Đứng xa thì tiếng đàn đau, để áp sát thì tiếng đàn tù. Vừa lùi vừa gảy.",
				"tha": [["soi_co", Vector3(33, 0, -2)], ["soi_co", Vector3(35, 0, 4)], ["bo_hoang", Vector3(30, 0, 1)], ["soi_co", Vector3(38, 0, 6)], ["bo_hoang", Vector3(32, 0, 6)]]},
		],
		"tra": {"canh": DONG, "nut": "LinhGiuCau", "ten": "Lính Giữ Cầu", "cau": "Đường thông rồi.",
			"loi": ["Ai gảy đàn trên kia... À. Người của Thiên Âm Môn.", "Cảm ơn. Nhưng tôi không nghe thấy tiếng đàn nào đâu nhé. Bọn tôi quen thế rồi."],
			"hoi": [["Anh vừa hỏi ai gảy đàn đấy thôi.", ["...Đi đi. Đài đang mở cửa rồi."]], ["Không cần cảm ơn.", ["Tôi cũng có cảm ơn đâu. ...Mà thôi, có."]]]}},
	{"ma": "dung_toi_dau", "ten": "Đứng tới đâu còn nghe", "ngan": "Còn nghe không?", "kn": 600,
		"giao": {"canh": DAI, "nut": "TanHoai", "ten": "Tần Hoài", "cau": "Thầy.",
			"loi": ["Tịch đấy à. Đúng lúc quá. Giúp ta một việc.", "Ta gảy, con lùi dần ra xa. Tới đâu không nghe nữa thì đứng lại.", [TEN, "Sáu năm rồi thầy vẫn thử cái này."]]},
		"buoc": [
			{"loai": "kich", "canh": DAI, "cho": Vector3(14, 0, 17), "hud": "Lùi dần ra xa", "kich": "res://ui/nhiem_vu/kich_chay.gd", "dung": 1.6, "dong": "Đứng nghe %d/%d",
				"nhac": "Tới từng chỗ, đứng yên một lúc mà nghe thầy gảy.",
				"moc": [Vector3(12, 0, 17), Vector3(3, 0, 19), Vector3(-7, 0, 18), Vector3(-16, 0, 16), Vector3(-24, 0, 13)],
				"loi": ["Rõ từng tiếng.", "Vẫn rõ.", "Còn nghe, nhỏ rồi.", "...Có tiếng gì đó.", "Chỉ còn gió."]},
			{"loai": "noi", "hud": "Hỏi người dưới tường", "nguoi": [
				{"canh": DAI, "nut": "LinhSanT", "ten": "Lính Coi Rìu", "cau": "Anh có nghe thấy đàn không?",
					"loi": ["Đàn nào? Không.", [TEN, "Thầy tôi đang gảy ngay kia mà."], "Người của Thạch Sơn Phái thì không nghe thấy đàn. Sáu năm rồi. Đừng hỏi nữa."]}]},
		],
		"tra": {"canh": DAI, "nut": "TanHoai", "ten": "Tần Hoài", "cau": "Tới chân tường thì hết nghe ạ.",
			"loi": ["Vậy à. Hay là ta gảy chưa đủ to?"],
			"hoi": [["Để con gảy cho họ nghe.", ["Gảy to thì con hơn ta lâu rồi. Nhưng con gảy cho ai nghe?"]], ["Họ không muốn nghe thì có.", ["Có thể. Nhưng ta chỉ sửa được tiếng đàn của ta thôi."]]],
			"het": ["Lên đài đi, để họ thấy. Đừng có giận người ta đấy."]}},
	{"ma": "la_o", "ten": "Khán đài la ó", "kn": 1200,
		"giao": {"canh": DAI, "nut": "LinhGiaTrong", "ten": "Lính Đánh Trống", "cau": "Cao Tịch, Thiên Âm Môn.",
			"loi": ["Thiên Âm Môn à... Nửa sân này là người nhà lính giữ tường đấy, cậu biết chứ?", "Họ la ó thì cứ để họ la. Ta già rồi, ta nghe tiếng trống thôi."]},
		"buoc": [
			{"loai": "ha", "canh": DAI, "quai": ["nv_riu"], "so": 1, "dau": true, "luat": {"kieu": "giu_xa", "xa": 3.2}, "hud": "Trận 1: Thí sinh Rìu", "cho": Vector3(7.6, 0, 4), "lui": Vector3(-1.6, 0, 4),
				"nhac": "“Đồ nói dối!” Mặc họ. Giữ khoảng cách mà gảy.", "tha": [["nv_riu", Vector3(7.6, 0, 4)]]},
			{"loai": "ha", "canh": DAI, "quai": ["nv_dau_si"], "so": 1, "dau": true, "luat": {"kieu": "giu_xa", "xa": 3.2}, "hud": "Trận 2: Võ sĩ hẻm núi", "cho": Vector3(7.6, 0, 4), "lui": Vector3(-1.6, 0, 4),
				"nhac": "Hắn xông thẳng tới. Lướt vòng ra rồi gảy.", "tha": [["nv_dau_si", Vector3(7.6, 0, 4)]],
				"nua": [["Khán đài", "Gảy to lên! Đằng nào cũng có ai nghe đâu!"], [TEN, "Nghe mà la được, tức là nghe thấy."]]},
			{"loai": "ha", "canh": DAI, "quai": ["nv_dau_si_gia"], "so": 1, "dau": true, "luat": {"kieu": "giu_xa", "xa": 3.2}, "hud": "Trận 3: Lính giải ngũ", "cho": Vector3(7.6, 0, 4), "lui": Vector3(-1.6, 0, 4),
				"nhac": "Trận cuối. Lần này khán đài im hẳn.", "tha": [["nv_dau_si_gia", Vector3(7.6, 0, 4)]]},
		],
		"tra": {"canh": DAI, "nut": "LinhGiaTrong", "ten": "Lính Đánh Trống", "cau": "Họ hết la rồi.",
			"loi": ["Họ im thì mới nghe được cậu gảy. Hay đấy.", "Mà lạ nhỉ. Cái cậu Lính Giữ Đài lúc nãy bỏ chỗ đứng, đi thẳng tới chỗ thầy cậu kìa."]}},
	{"ma": "manh_ao_choang", "ten": "Mảnh áo choàng", "kn": 1200, "tu_tra": true, "giu": "Thầy còn trong tay hắn!", "cat": [DAI, ["LinhCuTho", "TanHoai"]],
		"giao": {"canh": DAI, "nut": "DeTuDanTho", "ten": "Đệ Tử Đàn", "cau": "Thầy đâu rồi?",
			"loi": ["Sư huynh! Tên lính ấy đánh gãy tay đoàn trưởng Thạch Sơn Phái, rồi túm lấy thầy!", "Hắn kéo thầy lên sân kìa! Em gảy báo rồi mà không ai chạy tới!"]},
		"buoc": [
			{"loai": "kich", "canh": DAI, "cho": Vector3(3, 0, 4), "dung": Vector3(-3.6, 0, 4), "hud": "Hắn hỏi thầy một câu", "kich": "res://ui/nhiem_vu/kich_canh.gd",
				"vai": {"khue": ["nv_trinh_khue", Vector3(0.6, 0, 0), true], "hoai": ["nv_tan_hoai", Vector3(2.8, 0, 0), false]},
				"dien": [["lam", "hoai", "quy"], ["cho", 0.8], ["noi", "khue", "Sáu năm ta chỉ muốn hỏi một câu.", 2.0], ["noi", "khue", "Đêm đó, ông có gảy không?", 2.2], ["cho", 0.6], ["noi", "hoai", "Có.", 1.6], ["noi", "hoai", "Hay là ta gảy chưa đủ to?", 2.0], ["cho", 0.5], ["noi", "khue", "Đi theo ta. Tới chỗ ấy mà gảy lại.", 2.2], ["ngo", Vector3(-6, 0, 0)], ["cho", 0.6]]},
			{"loai": "kich", "canh": DAI, "kn": 4450, "cho": Vector3(3, 0, 4), "lui": Vector3(14, 0, 16), "hud": "Gảy trúng hắn", "kich": "res://ui/nhiem_vu/kich_tran_thua.gd",
				"trum": "nv_trinh_khue", "can_trung": 8, "loi_trung": "Xoẹt! Đứt một mảnh áo", "phu": [["nv_tan_hoai", Vector3(6.4, 0, -1.8), false, "quy"]],
				"nhac": "Gảy trúng hắn tám lần! Gục thì đứng dậy gảy tiếp.",
				"noi": ["Tiếng đàn này... sắc đấy.", "Thầy trò các ngươi gảy to thật.", "Đêm ấy mà to thế này thì..."]},
			{"loai": "nghe", "canh": DAI, "hud": "Thầy lắc đầu",
				"loi": [[TEN, "Thầy nhìn mình. Thầy lắc đầu: đừng đuổi."], [TEN, "Hắn kéo thầy qua khe tường. Cổng thì đóng."], [TEN, "Trong tay mình còn đúng một mảnh áo choàng."]]},
		]},
	{"ma": "dung_duoi", "ten": "Đừng đuổi", "kn": 2500,
		"giao": {"canh": DAI, "nut": "DeTuDanTho", "ten": "Đệ Tử Đàn", "cau": "Đưa ta xem mảnh áo.",
			"loi": ["Vải này của lính giữ tường, sư huynh. Có đường chỉ đỏ ở mép.", "Hỏi lính xem là của đoạn tường nào. Họ có chịu nói với mình không thì em không biết."]},
		"buoc": [
			{"loai": "noi", "hud": "Hỏi về mảnh áo", "nguoi": [
				{"canh": DAI, "nut": "LinhCongNam", "ten": "Lính Gác Đường", "cau": "Áo này của đoạn tường nào?",
					"loi": ["Áo lính thì ai chẳng có. Hỏi làm gì? Định đổ cho bọn ta chứa hắn à?", [TEN, "Tôi chỉ hỏi vải."], "...Chỉ đỏ thì lâu rồi không ai may nữa. Hỏi người già ấy."]},
				{"canh": DAI, "nut": "LinhSanD", "ten": "Lính Giữ Sân", "cau": "Anh nhận ra đường chỉ này không?",
					"loi": ["Không... Khoan. Anh tôi có một cái như vậy. Anh tôi ở đoạn phía tây.", "Mất rồi. Sáu năm."]},
				{"canh": DAI, "nut": "LinhGiaTrong", "ten": "Lính Đánh Trống", "cau": "Bác xem giúp cháu cái này.",
					"loi": ["Đưa đây ta... ... ...", "Cậu lấy ở đâu ra? Áo này của đội tây. Một trăm người, một trăm cái, chôn theo người hết rồi.", [TEN, "Chưa hết. Còn một cái đang đi lại ngoài kia."]]}]},
			{"loai": "ha", "canh": DAI, "quai": ["nv_ma_cung"], "so": 6, "hud": "Hạ bọn leo tường", "cho": Vector3(-20, 0, 14), "lui": Vector3(-6, 0, 20), "luat": {"kieu": "giu_xa", "xa": 3.2}, "do": "Thầy bảo đừng đuổi, chứ không bảo đừng đánh. Đứng dậy.",
				"nhac": "Hắc Vực leo tường! Đứng xa mà gảy.",
				"tha": [["nv_ma_cung", Vector3(-24, 0, 8)], ["nv_ma_cung", Vector3(-24, 0, 14)], ["nv_ma_cung", Vector3(-22, 0, 18)], ["nv_ma_cung", Vector3(-19, 0, 6)], ["nv_ma_cung", Vector3(-26, 0, 17)], ["nv_ma_cung", Vector3(-17, 0, 19)]]},
		],
		"tra": {"canh": DAI, "nut": "LucSonHa", "ten": "Lục Sơn Hà", "cau": "Mở cổng cho tôi đi cứu thầy.",
			"loi": ["Không.", [TEN, "Người của các bà mặc áo ấy bắt thầy tôi!"], "Đưa mảnh áo ta xem. ... Đường chỉ này là ta khâu.", "Cổng vẫn đóng. Ngoài kia cỏ rung mà không có gió. Ra là chết hết."]}},
	{"ma": "gay_mot_minh", "ten": "Gảy một mình", "kn": 4250, "tu_nhan": true, "tu_tra": true, "sang": [CAO, "dem"], "vang": CAO,
		"giao": {"canh": CAO, "ten": "sàn gỗ", "cho": Vector3(-7.5, 0, 12)},
		"buoc": [
			{"loai": "xem", "hud": "Ngồi vào chỗ của thầy", "vat": [{"canh": CAO, "nut": "NvNem", "cho": Vector3(-7.5, 0, 9), "hinh": "luoi", "luoi": "res://canh/tho/cao_nguyen_gio/nem_coi.obj", "bang": "res://canh/tho/cao_nguyen_gio/bang_mau.png", "chu": "E  Ngồi xuống", "o_lai": true,
				"loi": [[TEN, "Nệm của thầy mòn lệch một bên. Bên tay phải, chỗ thầy với ra sửa dây cho học trò."], [TEN, "Ngồi đây thì gió đập thẳng vào mặt. Vậy mà thầy chưa kêu bao giờ."]]}]},
			{"loai": "kich", "canh": CAO, "cho": Vector3(-7.5, 0, 14), "hud": "Tập chiêu 2", "kich": COC,
				"bo": [[Vector3(-0.8, 0, 0), Vector3(0.8, 0, 0)]],
				"nhac": "Bấm 2: Địa Long Xuất Thế. Tiếng đàn chui xuống đất rồi trồi lên, trúng cả hai cọc.", "sai": "Chưa trúng đủ hai cọc. Đứng thẳng hướng rồi gảy lại.", "dong": "Chiêu 2 trúng %d/%d cọc",
				"moi": {"hud": "Tập chiêu 4", "chieu": 3, "tre": 1.2, "nhac": "Bấm 4: Địa Chấn Khúc. Tiếng đàn chui xuống đất rồi nổ dưới chân, trúng cả hai cọc.", "dong": "Chiêu 4 trúng %d/%d cọc"}},
			{"loai": "xem", "hud": "Sửa soạn", "vat": [{"canh": CAO, "nut": "NvThung", "cho": Vector3(2, 0, 20), "hinh": "luoi", "luoi": "res://canh/tho/cao_nguyen_gio/gia_day.obj", "bang": "res://canh/tho/cao_nguyen_gio/bang_mau.png", "to": 0.7, "chu": "E  Lấy cuộn dây", "o_lai": true, "xa_them": 0.8,
				"loi": [[TEN, "Dây đàn cũ bện lại, chịu được hai người."], [TEN, "Thầy lắc đầu là bảo đừng đuổi. Con thấy rồi."], [TEN, "Nhưng con có nghe ai bao giờ đâu, thầy."]]}]},
		]},
]
