extends RefCounted
## Tuyến nhiệm vụ cấp 1-5 của Dạ Ảnh (Tiêu nam). Cả tuyến không bước lên đài đấu lần nào. Sườn: docs/nhiem_vu/so_bo_19_nguoi.md; cốt truyện: docs/truyen_nhan_vat/vung_hoa.md.

const TEN := "Dạ Ảnh"
const GIAO := "res://canh/hoa/xich_viem_giao/xich_viem_giao.tscn"
const CHO_CAT := "res://canh/hoa/cho_sa_mac/cho_sa_mac.tscn"
const HOANG_SA := "res://canh/hoa/hoang_sa/hoang_sa.tscn"
const PHO := "res://canh/hoa/pho_da_do/pho_da_do.tscn"
const DT := "res://canh/hoa/dau_truong/dau_truong.tscn"
const COC := "res://ui/nhiem_vu/kich_coc.gd"
const MAT_SAU := [["khong_gat", DT, ["ViemBa"]], ["sao_khong", DT, ["DaHongLien"]]]

const NGUOI := {
	"NvLienXua": {"ten": "Dạ Hồng Liên", "cd": "da_hong_lien", "anh": "da_hong_lien", "canh": GIAO, "cho": Vector3(6.5, 0, -0.5), "huong": "trai",
		"tu": ["bat_truoc", -1], "den": ["bat_truoc", 4], "loi": ["Học bắt trước, học ném sau."]},
	"NvLienPho": {"ten": "Dạ Hồng Liên", "cd": "da_hong_lien", "anh": "da_hong_lien", "canh": PHO, "cho": Vector3(3.0, 0, -11.0), "huong": "trai",
		"tu": ["sao_khong", 1], "den": ["sao_khong", 2], "loi": ["Đi trước đi. Ta ngồi thêm một lát."]},
}
const BAY := []

const NHIEM_VU := [
	{"ma": "bat_truoc", "ten": "Học bắt trước", "kn": 100, "tu_nhan": true, "tu_tra": true, "sang": [GIAO, "hoi_tuong"], "vang": GIAO,
		"giao": {"canh": GIAO, "ten": "sân cột đá", "cho": Vector3(0, 0, 3)},
		"buoc": [
			{"loai": "nghe", "canh": GIAO, "cho": Vector3(0, 0, 3), "hud": "Năm thứ nhất",
				"loi": [["Dạ Hồng Liên", "Giáo ta học bắt trước, học ném sau."], [TEN, "Bao lâu thì được ném?"], ["Dạ Hồng Liên", "Tới lúc ngươi thôi hỏi câu ấy."]]},
			{"loai": "kich", "canh": GIAO, "cho": Vector3(0, 0, 3), "hud": "Học bắt tiêu", "kich": "res://ui/nhiem_vu/kich_dung_luc.gd", "do_vat": "tieu", "dong": "Học bắt tiêu %d/%d", "nga": false,
				"nhac": "Tiêu dội qua mấy cây cột đá rồi mới tới. Vòng sáng khít lại thì bấm đúng phím hiện ra.", "truot": "Trúng vai rồi!",
				"luot": [
					{"tu": [Vector3(9, 0, -4), Vector3(-7, 0, -6)], "lau": 2.3, "phim": KEY_L, "phim_ten": "L", "chu": "Năm đầu: né được"},
					{"tu": [Vector3(9, 0, -4), Vector3(-6, 0, 6)], "lau": 2.0, "phim": KEY_L, "phim_ten": "L", "chu": "Năm thứ hai: né được"},
					{"tu": [Vector3(9, 0, -4), Vector3(0, 0, -8), Vector3(-8, 0, 2)], "lau": 2.0, "chu": "Năm thứ ba: chạm được!"},
					{"tu": [Vector3(9, 0, -4), Vector3(4, 0, 7), Vector3(-7, 0, -4)], "lau": 1.7, "chu": "Năm thứ tư: chạm được!"},
					{"tu": [Vector3(9, 0, -4), Vector3(-7, 0, -5), Vector3(-5, 0, 7), Vector3(7, 0, 5)], "lau": 1.9, "chu": "Năm thứ năm: BẮT ĐƯỢC!"}]},
			{"loai": "kich", "canh": GIAO, "cho": Vector3(0, 0, 3), "hud": "Cầm tiêu lần đầu", "kich": COC, "chieu": 0,
				"bo": [[Vector3(-1.6, 0, 0.6), Vector3(0, 0, -0.8), Vector3(1.6, 0, 0.6)]],
				"nhac": "Năm năm, giờ mới được cầm tiêu. Bấm 1: Ảnh Bộ Liên Trảm, trúng cả ba cọc trong một lần.", "sai": "Chưa đủ ba cọc. Thử lại.", "dong": "Chiêu 1 trúng %d/%d cọc",
				"moi": {"bo": [[Vector3(-1.6, 0, 0.6)], [Vector3(0, 0, -0.8)], [Vector3(1.6, 0, 0.6)]], "tre": 1.0, "dem_tu": 1, "nhac": "Năm năm, giờ mới được cầm tiêu. Bấm 1: Châm Ngòi, ba phi tiêu liền vào một cọc.", "sai": "Hụt rồi. Quay mặt vào cọc rồi thử lại.", "dong": "trúng %d/%d cọc"}},
			{"loai": "nghe", "canh": GIAO, "hud": "Một cái tên",
				"loi": [["Dạ Hồng Liên", "Ngươi tên gì?"], [TEN, "Con không có tên."], ["Dạ Hồng Liên", "Vậy tạm gọi là Dạ Ảnh. Khi nào có tên thật thì nói ta sửa."]]},
		]},
	{"ma": "ten_gi", "ten": "Tên gì?", "kn": 250,
		"giao": {"canh": GIAO, "nut": "ThayTieu", "ten": "Thầy Dạy Tiêu", "cau": "Có việc cho tôi không?",
			"loi": ["Đi một vòng xem ai cần gì. Rồi sang Người Dò Tin, ông ta tìm cậu từ sáng.", "À, mà ông ta không biết tìm bằng tên gì nên cứ hỏi 'cái cậu ấy đâu rồi'."]},
		"buoc": [
			{"loai": "noi", "hud": "Đi một vòng trong giáo", "nguoi": [
				{"canh": GIAO, "nut": "BaGiuLua", "ten": "Bà Giữ Lửa", "cau": "Bà cần thêm dầu không?",
					"loi": ["Thằng Đêm đấy à? Dầu còn. Lại sưởi đi, ngoài kia lạnh."],
					"hoi": [["(im lặng)", ["Ừ, không nói cũng được. Ngồi đây."]], ["Vâng.", ["Hôm nay chịu nói một tiếng cơ đấy. Quý hóa quá."]]]},
				{"canh": GIAO, "nut": "DeTuNghi", "ten": "Đệ Tử Xích Viêm Giáo", "cau": "Đêm nay anh gác?",
					"loi": ["Ơ, anh Bóng! Tới lúc nào thế? Lần nào anh tới cũng làm tôi giật mình.", "Ở đây ai cũng gọi anh một kiểu. Tên thật là gì vậy?"],
					"hoi": [["(im lặng)", ["Thôi, coi như tôi chưa hỏi."]], ["Gọi sao cũng được.", ["Vậy tôi gọi anh Bóng nhé."]]]},
				{"canh": GIAO, "nut": "DeTuGiaTieu", "ten": "Đệ Tử Giữ Giá Tiêu", "cau": "Cho tôi ba cây tiêu.",
					"loi": ["Đây, Năm Năm. Người duy nhất ở đây mượn ba cây thì trả đủ ba cây.", "Năm Năm là tên bọn tôi đặt cho anh đấy. Bắt tiêu suốt năm năm mà!"]}]},
		],
		"tra": {"canh": GIAO, "nut": "DoTin", "ten": "Người Dò Tin", "cau": "Ông tìm tôi.",
			"loi": ["Đúng cậu rồi. Cậu... à... cậu gì ấy nhỉ?"],
			"hoi": [["Có việc gì?", ["Đúng là cậu. Chỉ có cậu mới trả lời kiểu ấy."]], ["Dạ Ảnh.", ["Ừ, Dạ Ảnh. Cái tên ấy là ai đặt cho cậu vậy? ...Thôi, làm việc đã."]]]}},
	{"ma": "loi_khai", "ten": "Hai lời khai lệch nhau", "ngan": "Hai lời khai", "kn": 500, "sang": [CHO_CAT, "dem"],
		"giao": {"canh": GIAO, "nut": "DoTin", "ten": "Người Dò Tin", "cau": "Ông nói đi.",
			"loi": ["Đoàn chở nước bị cướp đêm kia. Có hai người khai về cùng một ông khách, mà hai lời lệch nhau.", "Hỏi Chủ Quán Trọ ở Phố Đá Đỏ, rồi hỏi người bán dao găm ngoài Chợ Sa Mạc. Một trong hai người nói dối."]},
		"buoc": [
			{"loai": "noi", "hud": "Nghe hai lời khai", "nguoi": [
				{"canh": PHO, "nut": "ChuQuanTro", "ten": "Chủ Quán Trọ", "cau": "Đêm kia ông khách ấy ở đâu?",
					"loi": ["Ở quán tôi, uống tới gà gáy! Tôi rót rượu cho ông ta mà.", "Giày ông ta á? Sạch bong. Cát sỏi gì đâu."]},
				{"canh": CHO_CAT, "nut": "BanDaoGam", "ten": "Người Bán Dao Găm", "cau": "Đêm kia có ai mua dao không?",
					"loi": ["Có một ông, nửa đêm gõ cửa, lấy sáu con dao. Đế giày đầy cát ướt.", "Cát mà ướt thì chỉ có cát dính nước của đoàn bị cướp thôi, đúng không cậu?"]}]},
			{"loai": "xem", "hud": "Xem dấu ngoài chợ", "vat": [
				{"canh": CHO_CAT, "nut": "NvDau1", "cho": Vector3(26, 0, -2), "hinh": "dau_chan", "chu": "E  Xem dấu chân",
					"loi": [[TEN, "Dấu lún sâu. Người này vác nặng."]]},
				{"canh": CHO_CAT, "nut": "NvDau2", "cho": Vector3(4, 0, 2), "hinh": "manh_ao", "chu": "E  Xem mảnh vải",
					"loi": [[TEN, "Vải này ở Phố Đá Đỏ mới có. Khăn lau bàn của quán trọ."]]},
				{"canh": CHO_CAT, "nut": "NvDau3", "cho": Vector3(-8, 0, -20), "hinh": "dau_chan", "chu": "E  Xem dấu chân",
					"loi": [[TEN, "Ra cổng bắc. Sáu người, đi về phía Hoàng Sa."], [TEN, "Vậy là ông chủ quán nói dối."]]}]},
			{"loai": "ha", "canh": HOANG_SA, "quai": ["cuop"], "so": 6, "hud": "Hạ bọn cướp nước", "cho": Vector3(6, 0, 12), "lui": Vector3(-8, 0, 26), "do": "Còn thở. Đứng dậy.",
				"nhac": "Bọn cướp đang chia nước. Chiêu 1 lướt qua từng tên một.",
				"moi": {"nhac": "Bọn cướp đang chia nước. Chiêu 3 nảy qua năm tên một lượt."},
				"tha": [["cuop", Vector3(4, 0, 12)], ["cuop", Vector3(8, 0, 10)], ["cuop", Vector3(10, 0, 14)], ["cuop", Vector3(2, 0, 9)], ["cuop", Vector3(6, 0, 16)], ["cuop", Vector3(12, 0, 11)]]},
		],
		"tra": {"canh": GIAO, "nut": "DoTin", "ten": "Người Dò Tin", "cau": "Chủ quán trọ nói dối.",
			"loi": ["Ta cũng ngờ thế. Ông ấy có đứa con bị chúng giữ. Giờ cướp hết rồi thì thả ông ấy ra được.", "Cậu có hỏi vì sao ông ấy nói dối không?", [TEN, "Không."], "Lần sau hỏi nhé. Đoàn trưởng ghi sổ, ba đêm liền chỉ nghĩ đúng mỗi câu ấy."]}},
	{"ma": "cho_nam", "ten": "Chỗ nằm", "kn": 600,
		"giao": {"canh": GIAO, "nut": "DoTin", "ten": "Người Dò Tin", "cau": "Còn việc nữa à?",
			"loi": ["Đoàn trưởng gọi cậu xuống Đấu Trường. Ngày tuyển người, đông lắm.", "Bà cần một chỗ thấy được hết cả sân mà không ai thấy cậu."]},
		"buoc": [
			{"loai": "xem", "hud": "Thử ba chỗ nằm", "vat": [
				{"canh": DT, "nut": "NvCho1", "cho": Vector3(-30, 0, 0), "hinh": "", "chu": "E  Thử nằm ở đây", "o_lai": true,
					"loi": [[TEN, "Vướng cột cờ. Chỉ thấy nửa sân."]]},
				{"canh": DT, "nut": "NvCho2", "cho": Vector3(28, 0, 2), "hinh": "", "chu": "E  Thử nằm ở đây", "o_lai": true,
					"loi": [[TEN, "Chiều nắng rọi thẳng vào mắt."]]},
				{"canh": DT, "nut": "NvCho3", "cho": Vector3(12.8, 0, -5), "hinh": "", "chu": "E  Thử nằm ở đây", "o_lai": true,
					"loi": [[TEN, "Thấy hết. Thấy cả cổ người đứng giữa sân."], [TEN, "Chỗ này."]]}]},
			{"loai": "noi", "hud": "Nghe Viêm Bá nói", "nguoi": [{"canh": DT, "nut": "ViemBa", "ten": "Viêm Bá", "cau": "(đi ngang qua)",
				"loi": ["Này, cậu che mặt. Ta thấy cậu đi vòng quanh sân ba lượt rồi.", "Người Xích Viêm phải không? Lên đài một trận đi, ta xem."],
				"hoi": [["(lắc đầu)", ["Tiếc nhỉ. Người giỏi mà không ai biết mặt thì buồn lắm."]], ["Tôi không quen đứng chỗ sáng.", ["Ta từng ở chỗ tối mười năm. Ra ngoài sáng rồi thì không muốn về nữa."]]]}]},
		],
		"tra": {"canh": DT, "nut": "DaHongLien", "ten": "Dạ Hồng Liên", "cau": "Tôi chọn được chỗ rồi.",
			"loi": ["Từ đó ngươi thấy ta không?", [TEN, "Thấy."], "Tốt. Nhìn ta. Ta gật thì ném, chưa gật thì chưa ném.", "Giết một người dễ lắm. Nên phải có hai người cùng muốn thì mới được làm."]}},
	{"ma": "ba_nguoi", "ten": "Ba người trong khán đài", "ngan": "Ba kẻ trà trộn", "kn": 1700,
		"giao": {"canh": DT, "nut": "DaHongLien", "ten": "Dạ Hồng Liên", "cau": "Có người lạ trong khán đài.",
			"loi": ["Ta đếm được ba. Họ không nhìn lên sân lần nào, tay cứ thò vào trong áo.", "Hắc Vực. Đừng để cả sân loạn lên. Hạ họ lúc khán đài đang reo."]},
		"buoc": [
			{"loai": "kich", "canh": DT, "cho": Vector3(0, 0, 18), "hud": "Hạ kẻ trà trộn", "kich": "res://ui/nhiem_vu/kich_ha_len.gd", "nhac": "Tới sát sau lưng, đợi khán đài reo rồi bấm J. Bấm lúc im thì ai cũng quay lại nhìn.",
				"dau": ["nv_dau_si", "nv_dau_si_gia", Vector3(0, 0, 3)],
				"ten": [["buon_lau", Vector3(-15, 0, 8), "phai"], ["phu_ganh", Vector3(4, 0, 18.5), "len"], ["buon_lau", Vector3(17, 0, 3), "trai"]],
				"reo": [Vector3(-12.5, 0, 10), Vector3(0, 0, 19), Vector3(13, 0, 10)]},
		],
		"tra": {"canh": DT, "nut": "DaHongLien", "ten": "Dạ Hồng Liên", "cau": "Xong ba người.",
			"loi": ["Ta nhìn từ đầu tới cuối mà còn suýt không thấy.", "Người thứ ba cầm cái này. Lệnh bài của Hắc Vực. Chúng đến xem, chưa phải đến đánh. Chúng đợi ai đó."]}},
	{"ma": "khong_gat", "ten": "Cái gật đầu không tới", "ngan": "Cái gật đầu", "kn": 1200, "tu_tra": true, "giu": "Chưa ai gật đầu. Không được rời chỗ.", "cat": [DT, ["ViemBa"]],
		"giao": {"canh": DT, "nut": "DaHongLien", "ten": "Dạ Hồng Liên", "cau": "Người kéo xích kia là ai?",
			"loi": ["Chín Mươi Chín. Nô lệ cũ ở đây. Người hắn sặc mùi máu quỷ.", "Về chỗ của ngươi đi. Nhìn ta, đừng nhìn ai khác."]},
		"buoc": [
			{"loai": "kich", "canh": DT, "cho": Vector3(0, 0, 3), "dung": Vector3(12.6, 0, -2.0), "hud": "Giữ đích ngắm", "kich": "res://ui/nhiem_vu/kich_canh.gd", "nhac": "Từ chỗ nằm thấy rõ cổ hắn. (Giữ Enter để tua nhanh)",
				"vai": {"viem": ["nv_viem_ba", Vector3(-2.6, 0, 0), true], "chin": ["nv_chin_muoi_chin", Vector3(2.6, 0, 0), false]},
				"dien": [["noi", "viem", "Ta nợ ngươi trận này.", 1.8], ["nhat", "chin", "viem", false], ["nhat", "viem", "chin", true], ["nhat", "viem", "chin", true, true], ["lam", "chin", "quy"], ["cho", 1.0],
					["vong", "chin", Color(1.0, 0.12, 0.1), 4.5], ["no", "chin", Color(1.0, 0.15, 0.12), 1.8], ["rung", 0.35], ["cho", 0.8], ["lam", "chin", "dung"],
					["bao", "Hắn uống máu quỷ. Đích ngắm ở ngay cổ hắn.", 2.5], ["bam", KEY_J, "J để ném", "(tay không động)"], ["san", "...", ["DaHongLien"]], ["noi", "viem", "(ngước lên, lắc đầu)", 1.8],
					["bam", KEY_J, "J để ném", "Bà ấy chưa gật."], ["nhat", "chin", "viem", true], ["bam", KEY_J, "J để ném", "Gật đi... gật đi!"], ["nhat", "chin", "viem", true, true], ["lam", "viem", "quy"], ["cho", 0.9], ["lam", "viem", "nam"], ["cho", 1.4], ["noi", "chin", "Một trăm.", 1.8]]},
			{"loai": "kich", "canh": DT, "kn": 4450, "cho": Vector3(-15, 0, 18.4), "lui": Vector3(-6, 0, 21.5), "hud": "Chặn hắn ở cửa nô lệ", "kich": "res://ui/nhiem_vu/kich_tran_thua.gd",
				"trum": "nv_chin_muoi_chin", "tu_xa": Vector3(1.6, 0, 0), "nhac": "Không ai gật đầu. Anh tự nhảy xuống, chặn hắn ở cửa nô lệ.",
				"noi": ["Ta thấy ngươi trên đó. Suốt trận.", "Sao lúc nãy không ném?", "..."]},
			{"loai": "nghe", "canh": DT, "hud": "Cửa nô lệ trống",
				"loi": [[TEN, "Hắn đi qua cửa ấy, không ngoái lại."], [TEN, "Ba lần mình muốn ném. Ba lần tay không động."]]},
		]},
	{"ma": "sao_khong", "ten": "“Sao không ra tay?”", "kn": 2500,
		"giao": {"canh": DT, "nut": "DaHongLien", "ten": "Dạ Hồng Liên", "cau": "...",
			"loi": ["Đừng nói gì cả. Là ta không gật.", "Ngươi đi nghe họ mắng đi. Nghe giùm ta. Rồi ra Phố Đá Đỏ, lính Hắc Vực còn trên đường rút."]},
		"buoc": [
			{"loai": "noi", "hud": "Nghe họ mắng", "nguoi": [
				{"canh": DT, "nut": "DeTuDaoXem", "ten": "Đệ Tử Phượng Hoàng Sơn", "cau": "(đứng yên cho họ mắng)",
					"loi": ["Người của các ngươi nằm trên mái, ta thấy hết! Sao không ném?", "Hôm trước chê bọn ta khoe mẽ, hôm nay thì đứng nhìn thầy ta chết!"],
					"hoi": [["(im lặng)", ["Nói gì đi chứ! ...Đi đi. Đi cho khuất mắt ta."]], ["Người trên mái là tôi.", ["Ngươi... ngươi thấy thầy ta lắc đầu không? Thấy rồi à. Vậy thì... thôi. Đi đi."]]]},
				{"canh": DT, "nut": "DeTuTieu", "ten": "Đệ Tử Xích Viêm Giáo", "cau": "Anh cũng bị mắng à?",
					"loi": ["Họ bảo đoàn trưởng mình hèn. Mình không biết cãi sao.", "Anh Bóng, nếu bà ấy gật thì anh ném trúng không?", [TEN, "Trúng."], "...Tôi ước gì mình đừng hỏi."]}]},
			{"loai": "ha", "canh": PHO, "quai": ["nv_ma_cung"], "so": 6, "hud": "Hạ lính Hắc Vực", "cho": Vector3(0, 0, -10), "lui": Vector3(0, 0, -20), "do": "Tay lại động được rồi. Đứng dậy.",
				"nhac": "Chúng rút qua Phố Đá Đỏ. Lần này không đợi ai gật.",
				"tha": [["nv_ma_cung", Vector3(-6, 0, -9)], ["nv_ma_cung", Vector3(6, 0, -9)], ["nv_ma_cung", Vector3(-3, 0, -13)], ["nv_ma_cung", Vector3(4, 0, -14)], ["nv_ma_cung", Vector3(-8, 0, -4)], ["nv_ma_cung", Vector3(9, 0, -4)]]},
		],
		"tra": {"canh": PHO, "nut": "NvLienPho", "ten": "Dạ Hồng Liên",
			"loi": ["Ta ra xem ngươi có cần giúp không. Hóa ra không.", "Ngươi giận ta không?"],
			"hoi": [["(im lặng)", ["Ừ. Vậy là có."]], ["Tôi giận tôi.", ["Vậy thì hai ta giống nhau rồi."]]],
			"het": ["Về giáo đi. Bà Giữ Lửa để phần cơm cho ngươi đấy."]}},
	{"ma": "truoc_lua", "ten": "Trước ngọn lửa", "kn": 4250, "tu_nhan": true, "tu_tra": true, "sang": [GIAO, "dem"], "vang": GIAO, "tru": ["BaGiuLua"],
		"giao": {"canh": GIAO, "ten": "bếp lửa", "cho": Vector3(-3.3, 0, -22)},
		"buoc": [
			{"loai": "noi", "hud": "Gặp Bà Giữ Lửa", "nguoi": [{"canh": GIAO, "nut": "BaGiuLua", "ten": "Bà Giữ Lửa", "cau": "Bà còn thức à?",
				"loi": ["Lửa thức thì ta thức. Ngồi xuống.", "Trong giáo có lệ: ai làm xong việc thì đứng trước lửa mà nói 'tôi làm đúng'. Nói thử xem."],
				"hoi": [["Tôi...", ["Không nói được à?"]], ["Tôi làm theo lệnh.", ["Ta có hỏi lệnh đâu. Ta hỏi đúng hay không."]], ["(im lặng)", ["Lửa đợi được. Ta cũng đợi được."]]],
				"het": ["Ba mươi năm, người nói được câu ấy ngay thì ta toàn thấy họ sai.", "Đi tập đi. Tay bận thì đầu mới chịu nghĩ."]}]},
			{"loai": "kich", "canh": GIAO, "cho": Vector3(0, 0, 3), "hud": "Tập chiêu 2", "kich": COC,
				"bo": [[Vector3(0, 0, 0)], [Vector3(-0.9, 0, 0), Vector3(0.9, 0, 0)]],
				"nhac": "Sân cột đá, giữa đêm. Bấm 2: Yên Ẩn, tan vào khói rồi hiện ra sau lưng cọc.", "sai": "Chưa trúng hết. Đứng gần hơn rồi thử lại.", "dong": "Chiêu 2 trúng %d/%d cọc",
				"moi": {"hud": "Tập chiêu 3", "chieu": 2, "tre": 1.2, "nhac": "Sân cột đá, giữa đêm. Bấm 3: Dẫn Hỏa, tiêu nảy từ cọc này sang cọc kia.", "sai": "Chưa trúng hết. Quay mặt vào cọc rồi thử lại.", "dong": "Chiêu 3 trúng %d/%d cọc"}},
			{"loai": "nghe", "canh": GIAO, "hud": "Khói tan",
				"loi": [[TEN, "Tan vào khói thì không ai thấy mình. Mình quen như vậy."], [TEN, "Mà hắn thấy. Từ dưới sân, hắn nhìn lên đúng chỗ mình nằm."], [TEN, "Nếu hôm đó mình cứ ném thì sao?"]]},
		]},
]
