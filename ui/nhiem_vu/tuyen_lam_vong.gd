extends RefCounted
## Tuyến nhiệm vụ cấp 1-5 của Lâm Vọng (Cung nam). Sườn: docs/nhiem_vu/so_bo_19_nguoi.md; cốt truyện: docs/truyen_nhan_vat/vung_moc.md. Cách viết một nhiệm vụ: đầu tệp nhiem_vu.gd.

const TEN := "Lâm Vọng"
const TRUC := "res://canh/moc/rung_truc_xanh/rung_truc_xanh.tscn"
const CONG := "res://canh/moc/cong_chinh/cong_chinh.tscn"
const DAI := "res://canh/moc/dai_tuyen_moc/dai_tuyen_moc.tscn"
const THU := "res://canh/moc/thu_oc/thu_oc.tscn"
const COC := "res://ui/nhiem_vu/kich_coc.gd"
const CANH := "res://ui/nhiem_vu/kich_canh.gd"
const SAN := [Vector3(0, 0, 3.5), 7.0]
const DAU := ["DauConNam", "DauConNu", "CungThu"]
const MAT_SAU := [["khoi_trang", DAI, ["CoBach"]], ["tieng_goi", DAI, ["PhongCuuNuong"]]]

const NGUOI := {
	"NvGiuBia": {"ten": "Người Giữ Bia", "cd": "cung_thu", "anh": "cung_thu", "canh": TRUC, "cho": Vector3(29, 0, -14), "huong": "trai",
		"tu": ["chua_truot", -1], "loi": ["Bia ta mới thay. Cậu bắn nhẹ tay thôi."]},
	"NvCuuNuongMu": {"ten": "Phong Cửu Nương", "cd": "phong_cuu_nuong", "anh": "phong_cuu_nuong", "canh": CONG, "cho": Vector3(-24, 0, -16), "huong": "xuong",
		"tu": ["tieng_goi", 1], "den": ["nham_mat", -1], "loi": ["Ai đấy? Đứng gần lại, ta nghe cho rõ."]},
}
const BAY := []

const NHIEM_VU := [
	{"ma": "chua_truot", "ten": "Chưa trượt mũi nào", "kn": 100, "tu_nhan": true, "tu_tra": true, "sang": [TRUC, "hoi_tuong"], "vang": TRUC,
		"giao": {"canh": TRUC, "ten": "trường bắn", "cho": Vector3(18, 0, -14)},
		"buoc": [
			{"loai": "nghe", "canh": TRUC, "cho": Vector3(18, 0, -14), "hud": "Bảy tuổi, cầm cung",
				"loi": [["Người Giữ Bia", "Cậu bé kia! Cây cung đó người lớn giương còn mỏi tay!"], [TEN, "Cháu thấy rồi. Con chim đậu ở ngọn núi bên kia, đuôi nó có ba cái lông trắng."], ["Người Giữ Bia", "...Ngọn núi bên kia? Ta còn chẳng thấy cái cây nào."]]},
			{"loai": "kich", "canh": TRUC, "cho": Vector3(12, 0, -14), "hud": "Tập chiêu 1", "kich": COC, "chieu": 0, "tre": 1.0,
				"bo": [[Vector3(0, 0, 0)], [Vector3(2.4, 0, 0)], [Vector3(4.8, 0, 0)]],
				"nhac": "Bấm 1: Truy Hồn Tiễn. Ba đích, đích sau xa hơn đích trước. Đứng yên một chỗ mà bắn thử xem.", "sai": "Mũi ấy chưa tới đích. Quay mặt về phía đích rồi bắn lại.", "dong": "Chiêu 1 trúng đích %d/%d",
				"moi": {"nhac": "Bấm 1: Bắn Liên Thanh. Ba đích, đích sau xa hơn đích trước. Đứng yên một chỗ mà bắn thử xem."}},
			{"loai": "nghe", "canh": TRUC, "hud": "Mười mấy năm sau",
				"loi": [[TEN, "Từ hôm đó tới giờ mình chưa trượt mũi nào. Không ai dạy, vì không ai biết phải dạy gì."], [TEN, "Tên mình bay thì có con sói trắng chạy theo. Người ta hỏi tại sao."], [TEN, "Chắc tại mình giỏi."]]},
		]},
	{"ma": "dau_bang", "ten": "Người đứng đầu bảng", "ngan": "Đứng đầu bảng", "kn": 250,
		"giao": {"canh": TRUC, "nut": "NvGiuBia", "ten": "Người Giữ Bia", "cau": "Hôm nay tôi đi Đài Tuyển Người.",
			"loi": ["Bảng ghi danh dán ngoài Cổng Chính rồi. Nghe nói tên cậu nằm trên cùng.", "Mấy đứa mới tới thể nào cũng hỏi bí quyết. Nghĩ sẵn câu trả lời đi."]},
		"buoc": [
			{"loai": "noi", "hud": "Trả lời ba thí sinh", "nguoi": [
				{"canh": CONG, "nut": "ThiSinhDau", "ten": "Thí Sinh Đầu Hàng", "cau": "Cậu gọi tôi à?",
					"loi": ["Huynh là Lâm Vọng phải không? Huynh ngắm thế nào mà không trượt mũi nào vậy?"],
					"hoi": [["Nhìn thấy thì bắn thôi.", ["Nhìn thấy... rồi bắn. Hết rồi à?", [TEN, "Hết rồi."]]], ["Tôi cũng không biết.", ["Huynh giấu nghề! Thôi, không nói thì thôi."]]]},
				{"canh": CONG, "nut": "ThiSinhNu", "ten": "Cô Gái Làng Trúc", "cau": "Cô cũng muốn hỏi bí quyết?",
					"loi": ["Ta chỉ hỏi cái này: lúc trời tối thì huynh bắn kiểu gì?"],
					"hoi": [["Có trăng là đủ.", ["Vậy đêm không trăng?", [TEN, "...Thì đợi sáng."]]], ["Tối thì tôi ngủ.", ["Ha ha! Yêu thú nó có ngủ đâu!"]]]},
				{"canh": CONG, "nut": "ThiSinhLo", "ten": "Thí Sinh Lo Lắng", "cau": "Đừng run. Cứ nhìn thẳng vào đích.",
					"loi": ["Ta nhìn rồi, mà tay cứ run. Hồi mới tập huynh trượt nhiều không?", [TEN, "Tôi chưa trượt bao giờ."], "...Vậy huynh đâu có biết trượt là thế nào mà chỉ."]}]},
		],
		"tra": {"canh": CONG, "nut": "XemCaoThi", "ten": "Người Xem Cáo Thị", "cau": "Bác xem giùm, tên tôi có trên bảng không?",
			"loi": ["Đứng đầu đây này: Lâm Vọng. Bên cạnh có người ghi thêm: \"chưa trượt mũi nào\".", "Con trai ta đứng thứ bốn mươi. Cậu chỉ nó được không?", [TEN, "Tôi vừa thử chỉ ba người. Không ai học được gì cả."]]}},
	{"ma": "dung_xa", "ten": "Đứng xa một chút", "kn": 500,
		"giao": {"canh": CONG, "nut": "QuanTraMoc", "ten": "Chủ Quán Trà", "cau": "Chị nhìn gì về phía rừng thế?",
			"loi": ["Bầy khỉ trong Rừng Trúc! Người gánh trà nào đi qua nó cũng giật mất thúng.", "Cậu cầm cung thì tốt quá. Mà nhớ đừng để nó áp sát, nó nhanh tay lắm."]},
		"buoc": [
			{"loai": "ha", "canh": TRUC, "quai": ["khi"], "so": 5, "hud": "Hạ Hầu Yêu", "cho": Vector3(22, 0, 5), "lui": Vector3(36, 0, 5), "luat": {"kieu": "giu_xa", "xa": 3.4}, "do": "Mắt còn thấy thì còn bắn được. Đứng dậy.",
				"nhac": "Đứng xa thì tên mạnh, để chúng áp sát thì tên yếu. Vừa lùi vừa bắn.",
				"tha": [["khi", Vector3(20, 0, 4)], ["khi", Vector3(16, 0, 8)], ["khi", Vector3(12, 0, 5)], ["khi", Vector3(24, 0, 12)], ["khi", Vector3(9, 0, 8)]]},
		],
		"tra": {"canh": CONG, "nut": "QuanTraMoc", "ten": "Chủ Quán Trà", "cau": "Đường trong rừng đi được rồi.",
			"loi": ["Người gánh trà vừa ra tới, thúng còn nguyên! Cậu uống chén trà đi.", "Bảo là từ đầu tới cuối không con nào chạm được vào áo cậu. Thế lỡ có con nào núp mà cậu không thấy thì sao?", [TEN, "Tôi thấy hết."]]}},
	{"ma": "khong_nhin_nhau", "ten": "Hai người không nhìn nhau", "ngan": "Không nhìn nhau", "kn": 600,
		"giao": {"canh": DAI, "nut": "GhiDanh", "ten": "Cô Ghi Danh", "cau": "Tôi là Lâm Vọng, tới nhận thẻ.",
			"loi": ["Thẻ số một đây. Lên đài chào hai vị đoàn trưởng rồi hãy xuống thi.", "Chào người này xong mới chào người kia nhé. Đừng nói với cả hai cùng lúc, khó xử lắm."]},
		"buoc": [
			{"loai": "noi", "hud": "Chào hai đoàn trưởng", "nguoi": [
				{"canh": DAI, "nut": "PhongCuuNuong", "ten": "Phong Cửu Nương", "cau": "Thưa đoàn trưởng, Lâm Vọng.",
					"loi": ["Ha ha! Thằng nhóc mắt cú đây rồi! Nhìn kia, chiếc lá ở cuối sân, thấy mấy đường gân?", [TEN, "Mười một. Có một đường bị sâu cắn."], "Giỏi! Bắn đi, rồi về Trại với ta!"]},
				{"canh": DAI, "nut": "CoBach", "ten": "Cổ Bách", "cau": "Thưa cụ, cháu là Lâm Vọng.",
					"loi": ["Ừm... Mắt tốt. Mà này... lúc ngủ, cháu có nghe thấy gió không?"],
					"hoi": [["Ngủ thì nghe sao được ạ?", ["Từ từ... rồi cháu nghe."]], ["Cháu không để ý.", ["Ừm. Người mắt sáng... hay quên cái tai."]]]}]},
		],
		"tra": {"canh": DAI, "nut": "GhiSo", "ten": "Người Ghi Sổ", "cau": "Hai vị giận nhau à?",
			"loi": ["Mười năm rồi. Ngồi cách nhau hai bước chân mà câu nào cũng phải nhờ ta chuyển.", "Mắt cậu tinh thế, có thấy một lần nào hai người nhìn sang nhau không?", [TEN, "Có. Lúc người kia quay đi."]]}},
	{"ma": "dem_mui_ten", "ten": "Khán đài đếm từng mũi", "ngan": "Đếm từng mũi", "kn": 1500, "cat": [DAI, DAU],
		"giao": {"canh": DAI, "nut": "XemDauCon", "ten": "Em Gái", "cau": "Em đếm gì trên tay thế?",
			"loi": ["Đếm xem anh bắn trúng mấy mũi! Cả khán đài cùng đếm!", "Ba trận nha. Anh đừng cho người ta lại gần, lại gần là em đếm không kịp."]},
		"buoc": [
			{"loai": "ha", "canh": DAI, "quai": ["nv_con"], "so": 1, "dau": true, "san": SAN, "luat": {"kieu": "giu_xa", "xa": 3.2, "dem": true}, "hud": "Trận 1: Thí sinh Côn", "cho": Vector3(4.4, 0, 3.5), "lui": Vector3(-4.4, 0, 3.5),
				"nhac": "Đứng xa thì tên mạnh. Hắn lại gần thì lướt ra.", "tha": [["nv_con", Vector3(4.4, 0, 3.5)]]},
			{"loai": "ha", "canh": DAI, "quai": ["nv_dau_si"], "so": 1, "dau": true, "san": SAN, "luat": {"kieu": "giu_xa", "xa": 3.2, "dem": true}, "hud": "Trận 2: Võ sĩ hẻm núi", "cho": Vector3(4.4, 0, 3.5), "lui": Vector3(-4.4, 0, 3.5),
				"nhac": "Hắn chạy nhanh hơn người trước. Bắn, lùi, rồi bắn.", "tha": [["nv_dau_si", Vector3(4.4, 0, 3.5)]]},
			{"loai": "ha", "canh": DAI, "quai": ["nv_cung"], "so": 1, "dau": true, "san": SAN, "luat": {"kieu": "giu_xa", "xa": 3.2, "dem": true}, "hud": "Trận 3: Cung với cung", "cho": Vector3(4.4, 0, 3.5), "lui": Vector3(-4.4, 0, 3.5),
				"nhac": "Hắn cũng bắn xa. Thấy hắn giương cung thì lướt ngang.", "tha": [["nv_cung", Vector3(4.4, 0, 3.5)]],
				"nua": [["Cung Thủ", "Huynh bắn mà không cần ngắm à?"], [TEN, "Thấy là đủ rồi."]]},
		],
		"tra": {"canh": DAI, "nut": "XemDauCon", "ten": "Em Gái", "cau": "Anh trúng mấy mũi?",
			"loi": ["Trúng hết! Em đếm hết hai bàn tay, phải mượn thêm tay của cha!", "Ơ, anh ơi, sao ngoài cổng có khói trắng thế? Ai đốt lá à?"]}},
	{"ma": "khoi_trang", "ten": "Khói trắng", "kn": 1200, "tu_tra": true, "giu": "Trắng xóa. Không thấy cổng ở đâu cả.", "khoi": DAI, "cat": [DAI, DAU + ["CoBach", "PhongCuuNuong"]],
		"giao": {"canh": DAI, "nut": "CanhDong", "ten": "Lính Gác Đài", "cau": "Khói ở đâu ra vậy?",
			"loi": ["Rừng cháy ba phía! Khói này độc, đừng hít!", "Ôn Hành! Lúc nãy hắn đi qua cổng, ta còn chào hắn! Hắn đánh gục Cổ Bách rồi!"]},
		"buoc": [
			{"loai": "ha", "canh": DAI, "quai": ["nv_ma_cung"], "so": 4, "hud": "Bắn vào đâu bây giờ?", "cho": Vector3(0, 0, 4), "lui": Vector3(0, 0, 8), "do": "Có người kéo bạn dậy, bạn không thấy là ai.",
				"nhac": "Chỉ thấy được vài bước quanh mình. Chúng tới sát mặt rồi mới hiện ra.",
				"tha": [["nv_ma_cung", Vector3(7, 0, 2)], ["nv_ma_cung", Vector3(-7, 0, 2)], ["nv_ma_cung", Vector3(6, 0, 7)], ["nv_ma_cung", Vector3(-6, 0, 7)]]},
			{"loai": "kich", "canh": DAI, "kn": 4450, "cho": Vector3(0, 0, 3.5), "lui": Vector3(6, 0, 8), "hud": "Người trong khói", "kich": "res://ui/nhiem_vu/kich_tran_thua.gd",
				"trum": "nv_on_hanh", "phu": [["nv_co_bach", Vector3(-4.0, 0, -1.6), true, "nam"]], "nhac": "Một bóng người chống côn đi ra. Hắn thấy bạn trước khi bạn thấy hắn!",
				"noi": ["Mắt đẹp đấy. Trong này thì chẳng để làm gì.", "Đừng bắn nữa. Cậu đang bắn vào khói.", "Nằm yên. Sát đất thì ít khói hơn."]},
			{"loai": "nghe", "canh": DAI, "hud": "Nằm sát đất",
				"loi": [[TEN, "Mình giương cung rồi. Mà không biết bắn vào đâu."], ["Phong Cửu Nương", "Còn đứa nào trong đó không? Kêu lên cho ta nghe!"], [TEN, "Tiếng Phong Cửu Nương. Bà ấy đang chạy vào chỗ khói dày nhất."]]},
		]},
	{"ma": "tieng_goi", "ten": "Tiếng gọi trong khói", "ngan": "Tiếng gọi", "kn": 2500, "khoi": DAI, "cat": [DAI, DAU + ["CoBach", "PhongCuuNuong"]],
		"giao": {"canh": DAI, "nut": "CanhDong", "ten": "Lính Gác Đài", "cau": "Phong Cửu Nương đâu rồi?",
			"loi": ["Bà ấy chạy vào khói hai lần rồi, lần nào cũng đẩy ra mấy đứa trẻ. Giờ lại vào nữa!", "Bọn nhỏ đứng tản trong sân, không biết lối ra. Cậu dắt chúng ra cổng đông đi!"]},
		"buoc": [
			{"loai": "kich", "canh": DAI, "giu": "Còn trẻ con trong khói.", "cho": Vector3(0, 0, 6), "lui": Vector3(20, 0, 5), "cong": Vector3(31, 0, 5), "hud": "Dắt trẻ ra cổng đông", "kich": "res://ui/nhiem_vu/kich_dua_dan.gd", "do": "Mấy bàn tay nhỏ kéo áo bạn. Đứng dậy.",
				"bao": "Nghe tiếng gọi mà tìm. Lại gần thì bọn trẻ theo bạn, dắt chúng ra cổng đông.", "hud_don": "Tìm trẻ trong khói", "hud_dan": "Dắt ra cổng đông", "vao": "Ra rồi!",
				"dan": [["tre_con", Vector3(9, 0, 6)], ["be_dao", Vector3(6, 0, 0)], ["tre_con", Vector3(-3, 0, 6)], ["be_thuyen", Vector3(-8, 0, 1)], ["tre_con", Vector3(-12, 0, 8)], ["be_go_chum", Vector3(-15, 0, 4)]],
				"dot": [[3, [["nv_ma_cung", Vector3(-6, 0, 0)], ["nv_ma_cung", Vector3(6, 0, 1)]]]],
				"theo": ["Anh ơi, em nắm áo anh nha!", "Bà ấy bảo cứ đi theo tiếng anh!", "Cay mắt quá!"], "keu": ["Có ai không?", "Em ở đây!", "Bà ơi!"]},
		],
		"tra": {"canh": CONG, "nut": "NvCuuNuongMu", "ten": "Phong Cửu Nương", "cau": "Đoàn trưởng! Sáu đứa ra đủ cả rồi.",
			"loi": ["Đủ là được. Ha ha... khói gì mà lâu tan thế? Vẫn trắng xóa.", [TEN, "...Khói tan rồi, đoàn trưởng."], "À. Vậy là tại mắt ta. Thôi, nhìn bốn mươi năm cũng chán rồi. Cậu về đi, đừng đứng đó mà khóc, ta nghe thấy đấy."]}},
	{"ma": "nham_mat", "ten": "Nhắm mắt lại", "kn": 4250, "tu_nhan": true, "tu_tra": true, "sang": [THU, "hung"],
		"giao": {"canh": THU, "ten": "chỗ rừng đã đốn", "cho": Vector3(-12, 0, 4)},
		"buoc": [
			{"loai": "noi", "hud": "Hỏi Cung Thủ Tập Bắn", "nguoi": [{"canh": THU, "nut": "CungThuTrai", "ten": "Cung Thủ Tập Bắn", "cau": "Hôm có khói, anh bắn vào đâu?",
				"loi": ["Không bắn. Ta giương cung đứng đó, tới lúc khói tan thì tay cứng đờ.", [TEN, "Tôi cũng vậy."]],
				"hoi": [["Vậy sao anh còn tập?", ["Vì lần sau lại có khói thì sao? Ta tập bịt mắt. Trượt suốt, mà cứ tập."]], ["Lần sau thì sao?", ["Lần sau ta cũng chưa biết. Nên ta tập bịt mắt. Trượt suốt."]]]}]},
			{"loai": "kich", "canh": THU, "cho": Vector3(-8, 0, 3), "hud": "Tập chiêu 2", "kich": COC, "tre": 1.0,
				"bo": [[Vector3(0, 0, 0)]],
				"nhac": "Bấm 2: Liên Châu Tiễn. Năm mũi liền nhau vào một cái đích.", "sai": "Chưa trúng. Quay mặt về phía đích rồi bắn lại.", "dong": "Chiêu 2 trúng đích %d/%d",
				"moi": {"nhac": "Bấm 2: Bắn Xuyên. Một mũi là đủ, khỏi bắn mũi thứ hai."}},
			{"loai": "kich", "canh": THU, "cho": Vector3(-8, 0, 3), "dung": Vector3(-12, 0, 3), "hud": "Nhắm mắt mà bắn", "kich": CANH, "vai": {},
				"dien": [["bao", "Mắt mở thì mũi nào cũng trúng. Giờ thử nhắm lại.", 2.4], ["toi", 0.86], ["cho", 0.6], ["bam", KEY_J, "J để buông tên", "Vút!"], ["cho", 0.8], ["toi", 0.0], ["chu", Vector3(0, 1.6, -2.4), "Trượt"], ["cho", 1.4],
					["toi", 0.86], ["cho", 0.6], ["bam", KEY_J, "J để buông tên", "Vút!"], ["cho", 0.8], ["toi", 0.0], ["chu", Vector3(1.6, 1.6, 2.0), "Trượt"], ["cho", 1.4]]},
			{"loai": "nghe", "canh": THU, "hud": "Lần đầu tiên trượt",
				"loi": [[TEN, "Hai mũi. Trượt cả hai."], [TEN, "Hóa ra trượt là thế này."], [TEN, "Bà ấy nhắm mắt cả đời còn lại. Mình mới nhắm có hai mũi tên. Mai bắn tiếp."]]},
		]},
]
