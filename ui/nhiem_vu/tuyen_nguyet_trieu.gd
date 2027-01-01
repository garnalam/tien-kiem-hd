extends RefCounted
## Tuyến nhiệm vụ cấp 1-5 của Nguyệt Triều (Trượng nữ). Sườn: docs/nhiem_vu/so_bo_19_nguoi.md; cốt truyện: docs/truyen_nhan_vat/vung_thuy.md.
## Bãi San Hô đang là cảnh cá đã chết, nên nhiệm vụ 1-7 chơi bên nước trong và cất Bà Nhặt Cá đi.

const TEN := "Nguyệt Triều"
const BAI := "res://canh/thuy/bai_san_ho/bai_san_ho.tscn"
const DAI := "res://canh/thuy/dai_tuyen_thuy/dai_tuyen_thuy.tscn"
const COC := "res://ui/nhiem_vu/kich_coc.gd"
const CANH := "res://ui/nhiem_vu/kich_canh.gd"
const SAN := [Vector3(0, 0, 4.6), 7.0]
const DAU := ["ThiTruong", "ThiQuat"]
const CAT_BAI := [BAI, ["BaNhatCa"]]
const MAT_SAU := []
const NUOC := Color(0.55, 0.85, 1.0)

const NGUOI := {
	"NvLaoLuoi": {"ten": "Lão Vá Lưới", "cd": "va_luoi", "anh": "va_luoi", "canh": BAI, "cho": Vector3(17, 0, 1.0), "huong": "xuong", "tu": ["dem_ngay", -1], "den": ["hen_cuoi_thang", -1],
		"loi": ["Lưới rách thì vá. Trăng khuyết thì đợi. Có gì đâu mà lo."]},
	"NvBeVoOc": {"ten": "Bé Nhặt Ốc", "cd": "tre_trai", "anh": "tre_trai", "canh": BAI, "cho": Vector3(30, 0, 8.0), "huong": "trai", "tu": ["dem_ngay", -1], "den": ["hen_cuoi_thang", -1],
		"loi": ["Chị ơi, con ốc này nó thổi được này! Tu tu!"]},
}
const BAY := []

const NHIEM_VU := [
	{"ma": "dem_ram", "ten": "Đêm rằm", "kn": 100, "tu_nhan": true, "tu_tra": true, "sang": [BAI, "dem"], "vang": BAI,
		"giao": {"canh": BAI, "ten": "mép nước", "cho": Vector3(26, 0, 0)},
		"buoc": [
			{"loai": "kich", "canh": BAI, "cho": Vector3(26, 0, 0), "dung": Vector3(26, 0, 2.4), "hud": "Gọi nước", "kich": CANH, "nhac": "Năm mười sáu tuổi, một mình trên bãi biển.",
				"vai": {"a": ["tre_trai", Vector3(-4.6, 0, 1.4), true], "n": ["ngu_dan", Vector3(4.8, 0, 1.0), false]},
				"dien": [["bao", "Đêm rằm.", 1.8], ["bam", KEY_J, "J để vẫy tay", "Dâng lên!"], ["nuoc", "a"], ["nuoc", "n"], ["vong", "a", NUOC, 7.0], ["vong", "n", NUOC, 7.0], ["rung", 0.5], ["no", "a", NUOC, 1.6], ["no", "n", NUOC, 1.6], ["noi", "n", "Trời đất ơi, cả bãi biển đứng dậy!", 2.2],
					["bao", "Bảy đêm sau, trăng còn một nửa.", 2.0], ["bam", KEY_J, "J để vẫy tay", "Dâng lên."], ["vong", "a", NUOC, 3.2], ["nuoc", "a"], ["noi", "a", "Ơ, có tới đầu gối em thôi.", 1.8],
					["bao", "Đêm ba mươi. Trời không có trăng.", 2.2], ["bam", KEY_J, "J để vẫy tay", "...Dâng lên?"], ["cho", 0.8], ["bui", "a"], ["noi", "a", "Chị ơi, chị xin em gáo nước à?", 2.0]]},
			{"loai": "kich", "canh": BAI, "cho": Vector3(26, 0, 0), "hud": "Tập chiêu 1", "kich": COC, "chieu": 0,
				"bo": [[Vector3(0, 0, 0)], [Vector3(-0.8, 0, 0), Vector3(0.8, 0, 0)]],
				"nhac": "Ít nước thì gom lại thành lưỡi trăng mỏng. Bấm 1: Trăng Tròn Dần.", "sai": "Hụt rồi. Đứng thẳng hướng với cọc, làm lại.", "dong": "Chiêu 1 trúng %d/%d cọc",
				"moi": {"bo": [[Vector3(0, 0, 0)], [Vector3(-0.8, 0, 0)], [Vector3(0.8, 0, 0)]], "tre": 1.0, "dem_tu": 1, "nhac": "Ít nước thì gom lại thành một giọt. Bấm 1: Giọt Ngân.", "dong": "trúng %d/%d cọc"}},
			{"loai": "nghe", "canh": BAI, "hud": "Không ai dạy được",
				"loi": [[TEN, "Trăng kéo nước biển, và kéo cả mình. Không ai dạy mà có, cũng không ai chữa được."], [TEN, "Nên phải học đánh cho khéo vào những đêm yếu nhất."]]},
		]},
	{"ma": "dem_ngay", "ten": "Đếm ngày", "kn": 250, "cat": CAT_BAI, "cat_quai": BAI,
		"giao": {"canh": BAI, "nut": "LinhChoiGac", "ten": "Lính Chòi Gác", "cau": "Có tin gì từ Thủy Đô không?",
			"loi": ["Có! Mai mở Đài Tuyển Người. Cô ở Bích Thủy Cung, chắc phải đi chứ?", [TEN, "Mai... là ngày bao nhiêu?"], "Lính gác như tôi ngày nào chẳng giống ngày nào. Cô hỏi mấy người dưới bãi ấy."]},
		"buoc": [
			{"loai": "noi", "hud": "Hỏi mai là ngày mấy", "nguoi": [
				{"canh": BAI, "nut": "NguoiCaoNgheu", "ten": "Người Cào Nghêu", "cau": "Mai là ngày mấy hả bác?",
					"loi": ["Tôi chỉ đếm nghêu. Nhưng nước mấy hôm nay ròng xa lắm, nghêu nhiều thế này thì gần cuối tháng rồi."]},
				{"canh": BAI, "nut": "NvLaoLuoi", "ten": "Lão Vá Lưới", "cau": "Ông ơi, bao giờ hết tháng?",
					"loi": ["Mỗi ngày ta buộc một nút vào dây. Để ta đếm... hai mươi chín nút. Hôm nay hai mươi chín.", "Vậy mai là ba mươi. Đêm không trăng, đánh cá sướng nhất tháng đấy."],
					"hoi": [["Cháu thì chẳng sướng tí nào.", ["À, con bé gọi nước đây mà. Thôi, cứ đi. Trăng có mất đi đâu, nó trốn một đêm thôi."]], ["Ông buộc nhầm nút nào không?", ["Bốn mươi năm ta mới nhầm một nút. Hôm ấy ta lấy vợ."]]]},
				{"canh": BAI, "nut": "NvBeVoOc", "ten": "Bé Nhặt Ốc", "cau": "Em ơi, đêm qua em có thấy trăng không?",
					"loi": ["Có! Mỏng dính à, như cái móng tay út của em nè.", "Chị yếu rồi đúng không? Hôm rằm chị làm sóng to thế cơ mà!"]}]},
		],
		"tra": {"canh": BAI, "nut": "LinhChoiGac", "ten": "Lính Chòi Gác", "cau": "Mai đúng ba mươi.",
			"loi": ["Ba mươi thì sao?", [TEN, "Thì tôi gọi được đúng một gáo nước."], "...Một gáo thì cũng rửa được mặt. Mà cô đã đi đâu, dưới bãi đang có người kêu cua kẹp kìa."]}},
	{"ma": "mot_gao_nuoc", "ten": "Một gáo nước", "kn": 400, "cat": CAT_BAI,
		"giao": {"canh": BAI, "nut": "NguoiCaoNgheu", "ten": "Người Cào Nghêu", "cau": "Bác bị cua kẹp ạ?",
			"loi": ["Cua đá bò lên cả đàn! Càng to bằng cái mẹt! Cô gọi sóng cuốn hết đi giùm tôi!", [TEN, "Sóng thì không có. Để tôi thử với một gáo nước."]]},
		"buoc": [
			{"loai": "ha", "canh": BAI, "quai": ["cua_da"], "so": 5, "hud": "Hạ cua đá", "cho": Vector3(24, 0, 2), "lui": Vector3(34, 0, 2), "luat": {"kieu": "noi_luc", "phan": 0.5}, "do": "Chưa cạn đâu. Đứng dậy.",
				"nhac": "Chân khí chỉ còn nửa thanh. Đánh J cho đầy lại, để dành chiêu cho lúc cần.",
				"tha": [["cua_da", Vector3(20, 0, 0)], ["cua_da", Vector3(22, 0, 5)], ["cua_da", Vector3(27, 0, -3)], ["cua_da", Vector3(18, 0, 4)], ["cua_da", Vector3(24, 0, 8)]]},
		],
		"tra": {"canh": BAI, "nut": "NguoiCaoNgheu", "ten": "Người Cào Nghêu", "cau": "Hết cua rồi bác.",
			"loi": ["Tôi thấy cô vẩy có tí nước mà lật ngửa được cả con cua. Khéo thật đấy.", "Tối nay đêm hai chín. Lên thuyền sớm đi, sáng mai tới Thủy Đô là vừa."]}},
	{"ma": "hen_cuoi_thang", "ten": "Hẹn cuối tháng", "kn": 600,
		"giao": {"canh": DAI, "nut": "LinhDaiBac", "ten": "Lính Giữ Cầu", "cau": "Tôi tới ghi danh.",
			"loi": ["Nguyệt Triều hả? Có mấy người đợi cô từ sáng rồi. Họ... vui lắm.", "Đang đứng quanh sân ấy."]},
		"buoc": [
			{"loai": "noi", "hud": "Mấy người đang đợi", "nguoi": [
				{"canh": DAI, "nut": "ChoLuot", "ten": "Người Chờ Lượt", "cau": "Anh đợi tôi à?",
					"loi": ["Đợi cả tháng rồi! Rằm vừa rồi cô hất tôi xuống hồ, nhớ không?", "Hôm nay ba mươi. Đấu nhé? Đấu nhé?"], "hoi": [["Lại ba mươi à. Được.", ["Cô nhận dễ thế thì tôi lại thấy ngại."]], ["Anh nhớ lịch giỏi nhỉ.", ["Tôi khoanh đỏ trên tường luôn mà."]]]},
				{"canh": DAI, "nut": "ChoLuotQuat", "ten": "Cô Gái Chờ Lượt", "cau": "Cô cũng khoanh lịch à?",
					"loi": ["Băng Tâm Các bọn tôi không cần khoanh. Đi biển thì ai chẳng biết hôm nay nước ròng.", "Không trăng thì cô đánh bằng gì?", [TEN, "Bằng trượng."]]},
				{"canh": DAI, "nut": "MacHaiDuong", "ten": "Mạc Hải Đường", "cau": "Mạc các chủ gọi tôi ạ?",
					"loi": ["Ta muốn nhìn tận mặt người kéo được biển. Con bé này, tay lạnh ngắt.", "Con gần nước nhất vùng này. Dạo này con có thấy nước hồ... khác không?"],
					"hoi": [["Hơi đục hơn, từ phía sâu.", ["...Ừ. Ta cũng thấy vậy. Đừng nói với ai vội."]], ["Con chưa để ý.", ["Để ý giùm ta. Có gì thì tới tìm ta, đừng tìm người khác."]]]}]},
		],
		"tra": {"canh": DAI, "nut": "TramUyen", "ten": "Trầm Uyên", "cau": "Đoàn trưởng, con tới rồi.",
			"loi": ["Ngày tuyển người không dời được. Luật là luật.", [TEN, "Con biết. Con không xin dời."], "Vậy thì lên đi. Còn một gáo nước thì đánh cho ra một gáo nước."]}},
	{"ma": "luoi_trang", "ten": "Lưỡi trăng mỏng", "kn": 1200, "cat": [DAI, DAU],
		"giao": {"canh": DAI, "nut": "DanhTrong", "ten": "Người Đánh Trống", "cau": "Ba trận phải không?",
			"loi": ["Ba. Cả ba người đều xin đấu đúng hôm nay. Ta đánh trống bao năm chưa thấy ai đắt hàng như cô.", "Để dành sức vào. Ta gõ chậm cho."]},
		"buoc": [
			{"loai": "ha", "canh": DAI, "quai": ["nv_truong"], "so": 1, "dau": true, "san": SAN, "luat": {"kieu": "noi_luc", "phan": 0.5}, "hud": "Trận 1: Người đếm lịch", "cho": Vector3(4.4, 0, 5), "lui": Vector3(-4, 0, 5),
				"nhac": "Nửa thanh chân khí. Dùng J lấy lại sức, thấy hắn sững thì mới ra chiêu.", "tha": [["nv_truong", Vector3(4.4, 0, 5)]]},
			{"loai": "ha", "canh": DAI, "quai": ["nv_quat"], "so": 1, "dau": true, "san": SAN, "luat": {"kieu": "noi_luc", "phan": 0.5}, "hud": "Trận 2: Đệ tử Băng Tâm", "cho": Vector3(4.4, 0, 5), "lui": Vector3(-4, 0, 5),
				"nhac": "Người này nhanh. Giữ khoảng cách.", "tha": [["nv_quat", Vector3(4.4, 0, 5)]], "nua": [["Đệ Tử Băng Tâm Các", "Không trăng mà vẫn đánh được thế này à?"], [TEN, "Trăng không có. Tôi thì vẫn đây."]]},
			{"loai": "ha", "canh": DAI, "quai": ["nv_dau_si"], "so": 1, "dau": true, "san": SAN, "luat": {"kieu": "noi_luc", "phan": 0.4}, "hud": "Trận 3: Võ sĩ vùng cao", "cho": Vector3(4.4, 0, 5), "lui": Vector3(-4, 0, 5),
				"nhac": "Sức cạn dần rồi. Trúng đúng chỗ là đủ.", "tha": [["nv_dau_si", Vector3(4.4, 0, 5)]]},
		],
		"tra": {"canh": DAI, "nut": "DanhTrong", "ten": "Người Đánh Trống", "cau": "Hết sức rồi bác ạ.",
			"loi": ["Ba trận với một gáo nước! Ba người kia đang xóa lịch kìa.", "Cô ngồi nghỉ đi. ... Ơ, sao nước hồ dâng lên? Cô gọi à?", [TEN, "Không phải tôi."]]}},
	{"ma": "dem_ba_muoi", "ten": "Đêm ba mươi", "kn": 1200, "tu_tra": true, "giu": "Nước đang nghe lời kẻ khác. Mình phải ở lại.", "cat": [DAI, DAU],
		"giao": {"canh": DAI, "nut": "ChoLuot", "ten": "Người Chờ Lượt", "cau": "Chạy đi! Mặt nước không ổn!",
			"loi": ["Có người dưới nước! Cả đàn! Lên tới sân rồi!", "Cô còn sức không? Tôi... tôi xin lỗi chuyện cái lịch!"]},
		"buoc": [
			{"loai": "ha", "canh": DAI, "quai": ["yeu_ngu"], "so": 4, "hud": "Đánh yêu ngư lên sân", "cho": Vector3(0, 0, 5), "lui": Vector3(0, 0, 21), "do": "Còn một chút nữa thôi. Đứng dậy.", "luat": {"kieu": "noi_luc", "phan": 0.4}, "nhac": "Hắc Vực trồi lên quanh sân!",
				"tha": [["yeu_ngu", Vector3(-5, 0, 3)], ["yeu_ngu", Vector3(5, 0, 3)], ["yeu_ngu", Vector3(-4, 0, 8)], ["yeu_ngu", Vector3(4, 0, 8)]]},
			{"loai": "kich", "canh": DAI, "kn": 4450, "cho": Vector3(0, 0, 5), "lui": Vector3(0, 0, 21), "hud": "Dồn chút sức cuối", "kich": "res://ui/nhiem_vu/kich_tran_thua.gd",
				"trum": "nv_thuy_ma", "can_trung": 6, "loi_trung": "Lưỡi trăng cứa được một vệt!", "nhac": "Còn bao nhiêu dồn hết ra! Đánh trúng hắn sáu lần.", "noi": ["Nước của ngươi đâu, cô bé?", "Trăng còn chẳng thèm lên nhìn ngươi.", "Xuống dưới đó mà gọi."]},
			{"loai": "nghe", "canh": DAI, "hud": "Rơi xuống nước", "sang": [DAI, "duoi_nuoc"],
				"loi": [[TEN, "Lạnh. Tối. Không nghe thấy gì nữa."], [TEN, "Khoan... rong rêu đang nghiêng về một phía."]]},
		]},
	{"ma": "nuoc_nguoc", "ten": "Nước chảy ngược", "kn": 2500, "tu_nhan": true, "cat": [DAI, DAU],
		"giao": {"canh": DAI, "ten": "đáy nước", "cho": Vector3(0, 0, 20)},
		"buoc": [
			{"loai": "kich", "canh": DAI, "sang": [DAI, "duoi_nuoc"], "vang": DAI, "giu": "Đang ở dưới nước. Theo dòng đã.", "cho": Vector3(0, 0, 20), "hud": "Theo dòng nước", "kich": "res://ui/nhiem_vu/kich_chay.gd", "dung": 0.9, "dong": "Theo dòng nước %d/%d",
				"nhac": "Dưới nước. Tới từng chỗ, đứng yên xem nước kéo về đâu.",
				"moc": [Vector3(0, 0, 20), Vector3(1, 0, 13), Vector3(0, 0, 6), Vector3(2, 0, -6), Vector3(1, 0, -17), Vector3(0, 0, -27)],
				"loi": ["Đêm không trăng thì nước phải đứng yên.", "Vậy mà nó kéo.", "Kéo ngược với trăng.", "Về phía chỗ sâu nhất hồ.", "Long Vương Huyệt...", "Hết hơi rồi! Ngoi lên!"]},
			{"loai": "ha", "canh": DAI, "quai": ["yeu_ngu", "nv_ma_cung"], "so": 6, "hud": "Dọn bọn còn sót", "cho": Vector3(0, 0, -28.5), "lui": Vector3(0, 0, -21), "do": "Thở được là đánh được. Đứng dậy.",
				"nhac": "Ngoi lên thì pháo đã nổ: Trầm Uyên giết kẻ cầm đầu rồi. Còn bọn này!",
				"tha": [["yeu_ngu", Vector3(-2.5, 0, -28)], ["yeu_ngu", Vector3(2.5, 0, -28)], ["nv_ma_cung", Vector3(0, 0, -31)], ["yeu_ngu", Vector3(-4, 0, -30.5)], ["nv_ma_cung", Vector3(4, 0, -30.5)], ["nv_ma_cung", Vector3(0, 0, -26.5)]]},
			{"loai": "noi", "hud": "Kể cho ba người nghe", "nguoi": [
				{"canh": DAI, "nut": "TrongTaiThuy", "ten": "Trọng Tài", "cau": "Nước dưới hồ chảy ngược!", "loi": ["Cô vừa rơi xuống hồ, uống mấy ngụm rồi? Nghỉ đi đã. Mình thắng rồi!"]},
				{"canh": DAI, "nut": "ChoLuot", "ten": "Người Chờ Lượt", "cau": "Anh có thấy nước lạ không?", "loi": ["Nước nào chẳng là nước? Đi uống rượu mừng đi! Đoàn trưởng đánh có một chiêu thôi đấy!"]},
				{"canh": DAI, "nut": "TramUyen", "ten": "Trầm Uyên", "cau": "Đoàn trưởng, nước chảy về Long Vương Huyệt.",
					"loi": ["...", "Con mệt rồi. Đừng nói chuyện đó với ai.", [TEN, "Đoàn trưởng cũng thấy ạ?"], "Về nghỉ đi."]}]},
		],
		"tra": {"canh": DAI, "nut": "MacHaiDuong", "ten": "Mạc Hải Đường", "cau": "Các chủ dặn có gì thì tìm người.",
			"loi": [[TEN, "Nước kéo ngược với trăng. Về phía Long Vương Huyệt."], "Con nói lại lần nữa. Chậm thôi.", "...Ta không bảo con nói sai. Nhưng hôm nay không ai muốn nghe đâu. Về bãi biển, trông nước giùm ta."]}},
	{"ma": "vung_den", "ten": "Vũng nước đen đầu tiên", "ngan": "Vũng nước đen", "kn": 4250, "tu_nhan": true, "tu_tra": true, "sang": [BAI, "dem"], "vang": BAI,
		"giao": {"canh": BAI, "ten": "mép nước", "cho": Vector3(26, 0, 0)},
		"buoc": [
			{"loai": "xem", "hud": "Đi dọc mép nước", "vat": [
				{"canh": BAI, "nut": "NvNuoc1", "cho": Vector3(18, 0, 3), "hinh": "", "chu": "E  Vốc thử nước", "o_lai": true, "loi": [[TEN, "Trong. Mặn. Không sao cả."]]},
				{"canh": BAI, "nut": "NvNuoc2", "cho": Vector3(6, 0, -3), "hinh": "luoi", "luoi": "res://canh/thuy/bai_san_ho/ca_chet_a.obj", "bang": "res://canh/thuy/bai_san_ho/bang_mau.png", "chu": "E  Xem con cá", "o_lai": true, "loi": [[TEN, "Một con cá chết. Mắt nó đen kịt."]]},
				{"canh": BAI, "nut": "NvNuoc3", "cho": Vector3(-6, 0, 1), "hinh": "vet_don", "chu": "E  Xem vũng đen", "o_lai": true, "loi": [[TEN, "Vũng này mới thấm. To bằng cái nón."], [TEN, "Tay mình chạm vào thì buốt tới vai. Đây không phải nước nữa rồi."]]}]},
			{"loai": "kich", "canh": BAI, "cho": Vector3(-6, 0, 5), "hud": "Tập chiêu 2", "kich": COC,
				"bo": [[Vector3(-0.8, 0, 0), Vector3(0.8, 0, 0)]],
				"nhac": "Đêm nay có một vành trăng mới. Bấm 2: Sóng Đóng Băng, trúng cả hai cọc.", "sai": "Sóng lệch rồi. Đứng thẳng hướng rồi làm lại.", "dong": "Chiêu 2 trúng %d/%d cọc",
				"moi": {"bo": [[Vector3(-0.8, 0, 0)], [Vector3(0.8, 0, 0)]], "tre": 1.0, "dem_tu": 1, "nhac": "Đêm nay có một vành trăng mới. Bấm 2: Dải Suối, nối nước vào từng cọc.", "sai": "Dòng nước đứt rồi. Lại gần hơn rồi làm lại.", "dong": "nối %d/%d cọc"}},
			{"loai": "nghe", "canh": BAI, "hud": "Đứng giữa bãi",
				"loi": [[TEN, "Sáng mai người ta sẽ bảo tại trời nóng."], [TEN, "Mình biết nước từ đâu tới. Đi ngược nó là thấy."], [TEN, "Trăng còn mỏng quá. Đợi mình vài hôm nữa nhé."]]},
		]},
]
