extends RefCounted
## Tuyến nhiệm vụ cấp 1-5 của Giang Trạm (Trượng nam). Sườn: docs/nhiem_vu/so_bo_19_nguoi.md; cốt truyện: docs/truyen_nhan_vat/vung_thuy.md. Cách viết một nhiệm vụ: đầu tệp nhiem_vu.gd.

const TEN := "Giang Trạm"
const CUNG := "res://canh/thuy/van_thuy_cung/van_thuy_cung.tscn"
const BEN := "res://canh/thuy/ben_cang/ben_cang.tscn"
const BEN_BANG := "res://canh/thuy/ben_cang/bang_mau.png"
const DAI := "res://canh/thuy/dai_tuyen_thuy/dai_tuyen_thuy.tscn"
const COC := "res://ui/nhiem_vu/kich_coc.gd"
const SAN := [Vector3(0, 0, 4.6), 7.0]
const DAU := ["ThiTruong", "ThiQuat"]
const MAT_SAU := []

const NGUOI := {
	"NvThayDem": {"ten": "Trầm Uyên", "cd": "tram_uyen", "anh": "tram_uyen", "canh": CUNG, "cho": Vector3(4.0, 0, 5.2), "huong": "trai",
		"tu": ["dung_hoi", 0], "den": ["dung_hoi", 3], "loi": ["Khuya rồi. Đi ngủ đi."]},
}
const BAY := []

const NHIEM_VU := [
	{"ma": "mot_hoi_tho", "ten": "Một hơi thở", "kn": 60, "tu_nhan": true, "tu_tra": true, "sang": [CUNG, "duoi_nuoc"], "vang": CUNG,
		"giao": {"canh": CUNG, "ten": "đáy hồ", "cho": Vector3(12, 0, 8)},
		"buoc": [
			{"loai": "nghe", "canh": CUNG, "cho": Vector3(12, 0, 8), "hud": "Dưới đáy hồ",
				"loi": [["Trầm Uyên", "Từ nay tập ở đây."], [TEN, "Mười tuổi, thầy dắt mình xuống đáy hồ. Dưới này cái gì cũng chậm."], [TEN, "Vung thừa một chút là hết hơi, phải ngoi lên làm lại."]]},
			{"loai": "ha", "canh": CUNG, "quai": ["yeu_ngu"], "so": 3, "hud": "Đánh trong một hơi thở", "cho": Vector3(12, 0, 8), "lui": Vector3(22, 0, 8), "luat": {"kieu": "hoi_tho"}, "do": "Trầm Uyên kéo bạn lên lấy hơi rồi đẩy xuống lại.",
				"nhac": "Thanh Hơi tụt dần, đòn nào trượt là mất thêm. Tới thật gần rồi hãy đánh.",
				"tha": [["yeu_ngu", Vector3(6, 0, 7)], ["yeu_ngu", Vector3(8, 0, 11)], ["yeu_ngu", Vector3(16, 0, 11)]]},
			{"loai": "kich", "canh": CUNG, "cho": Vector3(12, 0, 8), "hud": "Tập chiêu 1", "kich": COC, "chieu": 0,
				"bo": [[Vector3(-0.8, 0, 0), Vector3(0.8, 0, 0)]],
				"nhac": "Rồng nước không gầm, chỉ lặng lẽ đi. Bấm 1: Mưa Ngược, trúng cả hai cọc.", "sai": "Thừa một nhịp rồi. Đứng thẳng hướng với cọc, làm lại.", "dong": "Chiêu 1 trúng %d/%d cọc",
				"moi": {"bo": [[Vector3(-0.8, 0, 0)], [Vector3(0.8, 0, 0)]], "tre": 1.0, "dem_tu": 1, "nhac": "Nước không gầm, chỉ lặng lẽ đi. Bấm 1: Giọt Ngân, mỗi cọc một giọt.", "dong": "trúng %d/%d cọc"}},
			{"loai": "nghe", "canh": CUNG, "hud": "Mười năm sau",
				"loi": [[TEN, "Mười năm sau, hai thầy trò quần nhau mấy chục chiêu mà chỉ dùng một hơi thở."], ["Trầm Uyên", "Khá lắm. Không thừa một ly."]]},
		]},
	{"ma": "dieu_thu_nhat", "ten": "Điều thứ nhất", "kn": 250,
		"giao": {"canh": CUNG, "nut": "VtcTruongLaoLuat", "ten": "Trưởng Lão Giữ Luật", "cau": "Con tới đọc luật sáng nay.",
			"loi": ["Một trăm điều luật khắc trên mấy tấm bia ngoài sân tây. Mai cung mở Đài Tuyển Người, đọc lại cho nhớ.", "Rồi ghé kho xem hàng tịch thu đã xếp gọn chưa."]},
		"buoc": [
			{"loai": "xem", "hud": "Đọc bia luật", "vat": [
				{"canh": CUNG, "nut": "NvBia1", "cho": Vector3(-24.4, 0, -9.2), "hinh": "", "chu": "E  Đọc bia đầu", "o_lai": true, "xa_them": 0.5,
					"loi": [[TEN, "Điều thứ nhất: người của cung mà uống máu quỷ thì phải chết."], [TEN, "Ngắn nhất, mà khắc sâu nhất."]]},
				{"canh": CUNG, "nut": "NvBia2", "cho": Vector3(-24.4, 0, -4.0), "hinh": "", "chu": "E  Đọc bia giữa", "o_lai": true, "xa_them": 0.5,
					"loi": [[TEN, "Điều thứ ba mươi mốt: thân thích phạm luật, tội như người ngoài."], [TEN, "Thầy từng xử phạt cả em ruột mình theo đúng điều này."]]},
				{"canh": CUNG, "nut": "NvBia3", "cho": Vector3(-24.4, 0, -14.4), "hinh": "", "chu": "E  Đọc bia cuối", "o_lai": true, "xa_them": 0.5,
					"loi": [[TEN, "Bia này không có chữ."], [TEN, "Hồi bé mình hỏi thầy. Thầy bảo: để dành cho điều chưa ai nghĩ ra."]]}]},
			{"loai": "noi", "hud": "Ghé kho tịch thu", "nguoi": [
				{"canh": CUNG, "nut": "VtcCanhKho", "ten": "Đệ Tử Canh Kho", "cau": "Hàng tịch thu xếp xong chưa?",
					"loi": ["Dạ, đoàn trưởng tự tay xếp. Chìa khóa ông cũng tự giữ, bọn em có được vào đâu.", "Ba năm rồi, lọ thuốc máu quỷ nào bắt được cũng đưa vào đây. Chắc đầy lắm rồi."],
					"hoi": [["Thầy giữ thì yên tâm.", ["Dạ. Cả Thủy Đô này ai cũng yên tâm."]], ["Mùi gì tanh vậy?", ["Mùi thuốc đấy ạ. Đêm nào gió ngược cũng thoảng ra."]]]}]},
		],
		"tra": {"canh": CUNG, "nut": "VtcTruongLaoLuat", "ten": "Trưởng Lão Giữ Luật", "cau": "Con đọc xong rồi ạ.",
			"loi": ["Đọc lại điều thứ nhất cho ta nghe.", [TEN, "Người của cung mà uống máu quỷ thì phải chết."], "Tốt. Luật là luật. Ra bến giúp người ta đi, sáng nay thuyền vào đông lắm."]}},
	{"ma": "thung_khong_dau", "ten": "Thùng không dấu", "kn": 400,
		"giao": {"canh": BEN, "nut": "LinhCauTrai", "ten": "Lính Tuần Bến", "cau": "Cung cho tôi ra soát hàng.",
			"loi": ["May quá! Ba thuyền vừa cập bến, mỗi thuyền dỡ xuống một thùng.", "Thùng nào soát rồi thì có dấu sáp của cung. Không có dấu thì cứ mở ra."]},
		"buoc": [
			{"loai": "xem", "hud": "Soát ba thùng hàng", "vat": [
				{"canh": BEN, "nut": "NvThung1", "cho": Vector3(12, 0, 0), "hinh": "luoi", "luoi": "res://canh/thuy/ben_cang/thung_1.obj", "bang": BEN_BANG, "chu": "E  Xem dấu sáp", "o_lai": true, "xa_them": 0.7,
					"loi": [[TEN, "Dấu sáp còn nguyên. Vải của Chợ Nổi."]]},
				{"canh": BEN, "nut": "NvThung2", "cho": Vector3(19, 0, 1.4), "hinh": "luoi", "luoi": "res://canh/thuy/ben_cang/thung_2.obj", "bang": BEN_BANG, "chu": "E  Xem dấu sáp", "o_lai": true, "xa_them": 0.7,
					"loi": [[TEN, "Có dấu. Muối."]]},
				{"canh": BEN, "nut": "NvThung3", "cho": Vector3(27, 0, 0), "hinh": "luoi", "luoi": "res://canh/thuy/ben_cang/thung_3.obj", "bang": BEN_BANG, "chu": "E  Xem dấu sáp", "o_lai": true, "xa_them": 0.7,
					"loi": [[TEN, "Không có dấu."], [TEN, "Dưới lớp rơm toàn lọ đỏ. Thuốc máu quỷ."], ["Kẻ Buôn Lậu", "Này! Ai cho mở thùng của ông!"]]}]},
			{"loai": "ha", "canh": BEN, "quai": ["lau_dao", "lau_no"], "so": 5, "hud": "Hạ bọn buôn lậu", "cho": Vector3(24, 0, -1), "lui": Vector3(12, 0, -2), "do": "Hít một hơi. Đứng dậy.",
				"nhac": "Đứng xa mà đánh. Tên cầm nỏ bắn thẳng, thấy hắn giương nỏ thì lướt ngang.",
				"tha": [["lau_dao", Vector3(29, 0, -2)], ["lau_dao", Vector3(31, 0, 0)], ["lau_no", Vector3(33, 0, -3)], ["lau_dao", Vector3(28, 0, 2)], ["lau_no", Vector3(34, 0, 0)]]},
		],
		"tra": {"canh": BEN, "nut": "LinhCauPhai", "ten": "Lính Tuần Bến", "cau": "Thùng này đem về cung.",
			"loi": ["Lại lọ đỏ à? Tháng này là thùng thứ sáu rồi. Cứ bị bắt mà chúng cứ chở, lạ thật.", "Đoàn trưởng dặn: cứ đem thẳng về kho, đừng mở ra đếm."]}},
	{"ma": "ngay_mo_dai", "ten": "Ngày mở đài", "kn": 600,
		"giao": {"canh": DAI, "nut": "LinhDaiBac", "ten": "Lính Giữ Cầu", "cau": "Đoàn trưởng tới chưa?",
			"loi": ["Tới từ lúc trời chưa sáng. Ông ấy ngồi trong lầu tây, cạnh Mạc các chủ.", "Hai người ấy ngồi cạnh nhau mà không cãi thì chắc trời sắp bão."]},
		"buoc": [
			{"loai": "noi", "hud": "Chào người trên đài", "nguoi": [
				{"canh": DAI, "nut": "TrongTaiThuy", "ten": "Trọng Tài", "cau": "Tôi tới ghi danh.",
					"loi": ["Giang Trạm. Khỏi ghi cũng thuộc.", "Năm ngoái có người thua cậu mà không biết mình thua lúc nào. Năm nay ra đòn chậm chậm cho người ta kịp nhìn nhé."]},
				{"canh": DAI, "nut": "MacHaiDuong", "ten": "Mạc Hải Đường", "cau": "Mạc các chủ.",
					"loi": ["Tiểu Trạm lớn quá rồi. Hồi năm tuổi con khóc nhè trên thuyền của ta, con còn nợ ta một cái khăn đấy.", "Dạo này thầy con có ngủ được không?"],
					"hoi": [["Thầy vẫn khỏe ạ.", ["Ừ. Khỏe hơn cả hồi ta mới gặp ông ấy. Lạ nhỉ."]], ["Sao các chủ hỏi vậy?", ["Hỏi thăm thôi. Người già mà khỏe ra thì ai cũng mừng."]]]}]},
		],
		"tra": {"canh": DAI, "nut": "TramUyen", "ten": "Trầm Uyên", "cau": "Thầy. Con ghi danh rồi.",
			"loi": ["Sắp tới lượt chưa?", [TEN, "Dạ sắp."], "Đừng cố thắng cho nhanh. Đánh cho hết động tác thừa. Rồi có ngày con ngồi vào chỗ này."]}},
	{"ma": "khong_thua", "ten": "Không động tác thừa", "ngan": "Không thừa", "kn": 1200, "cat": [DAI, DAU],
		"giao": {"canh": DAI, "nut": "DanhTrong", "ten": "Người Đánh Trống", "cau": "Tới lượt tôi chưa?",
			"loi": ["Tới rồi. Ba trận. Cả khán đài đang cá xem cậu đánh mấy đòn thì xong.", "Người ta đếm từng đòn đấy. Đánh ít mà trúng nặng thì hay."]},
		"buoc": [
			{"loai": "ha", "canh": DAI, "quai": ["nv_quat"], "so": 1, "dau": true, "san": SAN, "luat": {"kieu": "it_don", "tot": 14}, "hud": "Trận 1: Đệ tử Băng Tâm", "cho": Vector3(4.4, 0, 5), "lui": Vector3(-4, 0, 5),
				"nhac": "Đòn nào cũng nặng hơn thường ngày. Đánh trúng càng ít đòn mà hạ được càng tốt.", "tha": [["nv_quat", Vector3(4.4, 0, 5)]]},
			{"loai": "ha", "canh": DAI, "quai": ["nv_dau_si"], "so": 1, "dau": true, "san": SAN, "luat": {"kieu": "it_don", "tot": 14}, "hud": "Trận 2: Võ sĩ vùng cao", "cho": Vector3(4.4, 0, 5), "lui": Vector3(-4, 0, 5),
				"nhac": "Hắn hay vung rộng. Đợi hắn vung xong.", "tha": [["nv_dau_si", Vector3(4.4, 0, 5)]]},
			{"loai": "ha", "canh": DAI, "quai": ["nv_truong"], "so": 1, "dau": true, "san": SAN, "luat": {"kieu": "it_don", "tot": 16}, "hud": "Trận 3: Đồng môn", "cho": Vector3(4.4, 0, 5), "lui": Vector3(-4, 0, 5),
				"nhac": "Người cùng cung, cùng một bài. Ai thừa một động tác thì thua.", "tha": [["nv_truong", Vector3(4.4, 0, 5)]],
				"nua": [["Đồng Môn", "Sư huynh... đánh mà không thấy thở à?"], [TEN, "Có thở. Một lần."]]},
		],
		"tra": {"canh": DAI, "nut": "DanhTrong", "ten": "Người Đánh Trống", "cau": "Xong ba trận.",
			"loi": ["Ta gõ trống còn nhiều hơn số đòn cậu đánh. Thầy cậu gật đầu kìa, thấy không?", "Ơ... sao mặt hồ sủi bọt thế?"]}},
	{"ma": "troi_len", "ten": "Từ dưới nước trồi lên", "ngan": "Trồi lên", "kn": 1200, "tu_tra": true, "giu": "Hắn đang ở trên sân. Mình là người của cung.", "cat": [DAI, DAU],
		"giao": {"canh": DAI, "nut": "TrongTaiThuy", "ten": "Trọng Tài", "cau": "Nước hồ làm sao vậy?",
			"loi": ["Cái gì đó đang trồi lên quanh sân! Hắc Vực! Chúng nó bơi dưới nước tới!", "Cho dân chạy trước! Giang Trạm, giữ lấy sân!"]},
		"buoc": [
			{"loai": "ha", "canh": DAI, "quai": ["yeu_ngu"], "so": 4, "hud": "Đánh yêu ngư lên sân", "cho": Vector3(0, 0, 5), "lui": Vector3(0, 0, 21), "do": "Hít một hơi. Đứng dậy.", "nhac": "Chúng trồi lên khắp mép sân!",
				"tha": [["yeu_ngu", Vector3(-5, 0, 3)], ["yeu_ngu", Vector3(5, 0, 3)], ["yeu_ngu", Vector3(-4, 0, 8)], ["yeu_ngu", Vector3(4, 0, 8)]]},
			{"loai": "kich", "canh": DAI, "kn": 4450, "cho": Vector3(0, 0, 5), "lui": Vector3(0, 0, 21), "hud": "Chặn kẻ cầm đầu", "kich": "res://ui/nhiem_vu/kich_tran_thua.gd",
				"trum": "nv_thuy_ma", "nhac": "Kẻ cầm đầu trồi lên giữa sân. Cầm cự!", "noi": ["Đòn của Bích Thủy Cung à? Ta biết hết.", "Gọn đấy. Nhưng yếu.", "Gọi thầy ngươi ra đây."]},
			{"loai": "nghe", "canh": DAI, "hud": "Nằm dưới sân",
				"loi": [[TEN, "Mình không thừa động tác nào. Vậy mà vẫn thua."], [TEN, "Có tiếng guốc gỗ trên cầu. Chậm rãi. Mình nhận ra tiếng bước ấy."]]},
		]},
	{"ma": "mot_chieu", "ten": "Một chiêu", "kn": 2500, "tu_nhan": true, "cat": [DAI, DAU],
		"giao": {"canh": DAI, "ten": "sân đấu", "cho": Vector3(0, 0, 18)},
		"buoc": [
			{"loai": "kich", "canh": DAI, "cat": [DAI, DAU + ["TramUyen"]], "cho": Vector3(0, 0, 5), "dung": Vector3(-4.6, 0, 7), "hud": "Thầy bước ra", "kich": "res://ui/nhiem_vu/kich_canh.gd",
				"vai": {"ma": ["nv_thuy_ma", Vector3(1.6, 0, 0), false], "uyen": ["nv_tram_uyen", Vector3(-3.4, 0, -1.6), true]},
				"dien": [["noi", "ma", "Cuối cùng cũng chịu ra.", 1.6], ["di", "uyen", Vector3(-1.8, 0, 0), 1.4], ["noi", "uyen", "Điều thứ bảy: kẻ xông vào Thủy Đô, chết.", 2.2], ["nhat", "ma", "uyen", true], ["bao", "Chùy chém sâu vào vai Trầm Uyên!", 1.6], ["noi", "uyen", "...", 1.0], ["nuoc", "ma"], ["nhat", "uyen", "ma", true, true], ["no", "ma", Color(0.5, 0.85, 1.0), 2.2], ["rung", 0.6], ["lam", "ma", "nam"], ["cho", 0.8], ["noi", "ma", "Thì ra ông... cũng...", 1.6], ["ho", ["THẮNG RỒI!", "Đoàn trưởng!", "Đốt pháo lên!"]], ["bao", "Tiếng pháo nổ át hết câu cuối của hắn.", 2.4]]},
			{"loai": "ha", "canh": DAI, "cat": [DAI, DAU + ["TramUyen"]], "di_theo": ["tram_uyen"], "quai": ["yeu_ngu", "nv_ma_cung"], "so": 6, "hud": "Quét sạch bọn còn lại", "cho": Vector3(0, 0, -28.5), "lui": Vector3(0, 0, -21), "do": "Trầm Uyên kéo bạn đứng dậy bằng một tay.",
				"nhac": "Đánh cạnh thầy. Đuổi hết chúng ở sân bắc!",
				"tha": [["yeu_ngu", Vector3(-2.5, 0, -28)], ["yeu_ngu", Vector3(2.5, 0, -28)], ["nv_ma_cung", Vector3(0, 0, -31)], ["yeu_ngu", Vector3(-4, 0, -30.5)], ["nv_ma_cung", Vector3(4, 0, -30.5)], ["nv_ma_cung", Vector3(0, 0, -26.5)]]},
		],
		"tra": {"canh": DAI, "nut": "TramUyen", "ten": "Trầm Uyên", "cau": "Thầy! Vai thầy...",
			"loi": ["Xước da thôi. Kim mất đoàn trưởng, Mộc thì cháy rừng. Chỉ có Thủy mình thắng. Cứ để người ta đốt pháo.", [TEN, "Con thua hắn. Thầy chỉ đánh có một chiêu."], "Con còn trẻ. Tối về cung, thay băng cho ta."]}},
	{"ma": "dung_hoi", "ten": "“Đừng hỏi.”", "kn": 4250, "tu_nhan": true, "tu_tra": true, "sang": [CUNG, "dem"], "vang": CUNG,
		"giao": {"canh": CUNG, "ten": "sân cung", "cho": Vector3(12, 0, 8)},
		"buoc": [
			{"loai": "xem", "hud": "Lấy băng và nước ấm", "vat": [
				{"canh": CUNG, "nut": "NvBang", "cho": Vector3(16, 0, 7), "hinh": "goi_giay", "chu": "E  Lấy băng sạch", "loi": [[TEN, "Vết chém sâu tới xương. Chắc phải thay ba lớp băng."]]},
				{"canh": CUNG, "nut": "NvNuocAm", "cho": Vector3(10, 0, 11), "hinh": "luoi", "luoi": "res://canh/thuy/ben_cang/chum.obj", "bang": BEN_BANG, "to": 0.6, "chu": "E  Múc nước ấm", "o_lai": true, "loi": [[TEN, "Nước ấm rồi. Đi thôi, thầy đang đợi."]]}]},
			{"loai": "noi", "hud": "Thay băng cho thầy", "nguoi": [{"canh": CUNG, "nut": "NvThayDem", "ten": "Trầm Uyên", "cau": "Thầy, để con thay băng.",
				"loi": [[TEN, "(gỡ lớp băng cuối) ..."], [TEN, "Vết thương... liền rồi. Mới sáng nay còn thấy xương."], "Đừng hỏi."],
				"hoi": [["...Dạ.", ["Con ngoan. Cất băng đi, đừng để ai thấy."]], ["(quấn lại băng như cũ)", ["Ừ. Quấn cho dày vào."]]]}]},
			{"loai": "kich", "canh": CUNG, "cho": Vector3(12, 0, 8), "hud": "Tập chiêu 2", "kich": COC,
				"bo": [[Vector3(-0.8, 0, 0), Vector3(0.8, 0, 0)]],
				"nhac": "Bấm 2: Hơi Thở Giá. Nước dưới chân địch hóa băng đâm lên, trúng cả hai cọc.", "sai": "Tay còn run. Đứng thẳng hướng rồi làm lại.", "dong": "Chiêu 2 trúng %d/%d cọc",
				"moi": {"bo": [[Vector3(-0.8, 0, 0)], [Vector3(0.8, 0, 0)]], "tre": 1.0, "dem_tu": 1, "nhac": "Bấm 2: Dải Suối. Nối dòng nước vào từng cọc, hút lực của nó về mình.", "dong": "nối %d/%d cọc"}},
			{"loai": "nghe", "canh": CUNG, "hud": "Một mình ngoài sân",
				"loi": [[TEN, "Thầy bảo đừng hỏi. Mình không hỏi."], [TEN, "Mười mấy năm nay thầy chưa sai bao giờ."], [TEN, "...Vậy sao tay mình run?"]]},
		]},
]
