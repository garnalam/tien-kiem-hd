extends RefCounted
## Tuyến nhiệm vụ cấp 1-5 của Nghiêm Thạch (Rìu nam). Sườn: docs/nhiem_vu/so_bo_19_nguoi.md; cốt truyện: docs/truyen_nhan_vat/vung_tho.md. Cách viết một nhiệm vụ: đầu tệp nhiem_vu.gd.

const TEN := "Nghiêm Thạch"
const PHAI := "res://canh/tho/thach_son_phai/thach_son_phai.tscn"
const CAO := "res://canh/tho/cao_nguyen_gio/cao_nguyen_gio.tscn"
const DONG := "res://canh/tho/dong_co/dong_co.tscn"
const DAI := "res://canh/tho/dai_tuyen_tho/dai_tuyen_tho.tscn"
const DA := {"hinh": "luoi", "luoi": "res://canh/tho/thach_son_phai/da_to.obj", "bang": "res://canh/tho/thach_son_phai/bang_mau.png", "to": 1.5}
const COC := "res://ui/nhiem_vu/kich_coc.gd"
const MAT_SAU := [["lon_roi_nhi", DAI, ["LinhCuTho", "TanHoai"]]]

const NGUOI := {}
const BAY := [
	{"canh": PHAI, "tu": ["moi_ngay", 0], "den": ["moi_ngay", 1], "cho": Vector3(4, 0, 5.4), "hinh": "luoi", "luoi": "res://canh/tho/thach_son_phai/da_to.obj", "bang": "res://canh/tho/thach_son_phai/bang_mau.png", "to": 1.5},
]

const NHIEM_VU := [
	{"ma": "moi_ngay", "ten": "Mỗi ngày một nhát", "kn": 100, "tu_nhan": true, "tu_tra": true, "sang": [PHAI, "hoi_tuong"], "vang": PHAI,
		"giao": {"canh": PHAI, "ten": "tảng đá", "cho": Vector3(4, 0, 5)},
		"buoc": [
			{"loai": "nghe", "canh": PHAI, "cho": Vector3(4, 0, 5), "hud": "Ngày đầu vào phái",
				"loi": [["Thầy Dạy Rìu", "Tảng đá này là của con. Mỗi ngày con được bổ một nhát. Một thôi."], [TEN, "Một nhát thì bao giờ mới vỡ ạ?"], ["Thầy Dạy Rìu", "Vậy thì trước khi bổ, nhìn cho kỹ vào."]]},
			{"loai": "xem", "hud": "Nhìn tảng đá", "vat": [
				{"canh": PHAI, "nut": "NvVan", "cho": Vector3(4, 0, 7.6), "hinh": "", "chu": "E  Xem vân đá", "o_lai": true,
					"loi": [[TEN, "Vân chạy từ trên xuống, xuôi hết về phía tay trái."]]},
				{"canh": PHAI, "nut": "NvNuoc", "cho": Vector3(1.6, 0, 5.8), "hinh": "", "chu": "E  Xem chỗ ướt", "o_lai": true,
					"loi": [[TEN, "Bên trái lúc nào cũng ướt. Nước chui vào được, vậy là trong ấy có khe."]]},
				{"canh": PHAI, "nut": "NvDuc", "cho": Vector3(6.4, 0, 5.8), "hinh": "", "chu": "E  Gõ thử", "o_lai": true,
					"loi": [[TEN, "Bên phải kêu đanh. Đặc cứng."]]}]},
			{"loai": "kich", "canh": PHAI, "cho": Vector3(4, 0, 5.4), "hud": "Bổ một nhát", "kich": "res://ui/nhiem_vu/kich_mot_nhat.gd", "da": DA,
				"diem": [Vector3(0, 0, 2.4), Vector3(2.5, 0, 0.6), Vector3(-2.5, 0, 0.6)], "dung": 2,
				"nhac": "Mỗi ngày một nhát. Chọn một chỗ đứng, quay mặt vào đá rồi bấm 1: Trọng Sơn.", "sai": "Đá không suy suyển. Mỗi ngày chỉ được một nhát. Hôm sau.",
				"moi": {"nhac": "Mỗi ngày một nhát. Chọn một chỗ đứng, quay mặt vào đá rồi bấm 1: Bổ Núi."}},
			{"loai": "nghe", "canh": PHAI, "hud": "Tảng đá tách đôi",
				"loi": [["Thầy Dạy Rìu", "Nhát ấy có mạnh hơn mọi ngày đâu."], [TEN, "Dạ không. Con chỉ thấy đúng chỗ."], ["Thầy Dạy Rìu", "Ba năm. Từ nay con đánh với ai thì cũng cứ nhìn như vậy."]]},
		]},
	{"ma": "gio_to_lam", "ten": "“Gió to lắm.”", "kn": 250,
		"giao": {"canh": PHAI, "nut": "ThayDayRiu", "ten": "Thầy Dạy Rìu", "cau": "Thầy gọi con.",
			"loi": ["Đi một vòng, giục mọi người thu dọn. Mai cả phái xuống Đài Tuyển Người.", "Mà... hôm nay đúng ngày giỗ đoạn tường phía tây. Họ hỏi gì con thì cứ kệ họ."]},
		"buoc": [
			{"loai": "noi", "hud": "Đi một vòng", "nguoi": [
				{"canh": PHAI, "nut": "LinhNauBep", "ten": "Lính Nấu Bếp", "cau": "Mai dọn bếp sớm nhé.",
					"loi": ["Hôm nay ta nấu dư một trăm bát. Năm nào cũng vậy.", "Bọn Thiên Âm Môn còn dám nói đêm ấy có gảy đàn. Cậu đứng trên tường, cậu có nghe thấy không?"],
					"hoi": [["Gió to lắm.", ["Đấy! Ta biết ngay mà. Bọn nói dối."]], ["(im lặng)", ["Thôi, cậu không muốn nhắc thì ta không hỏi nữa."]]]},
				{"canh": PHAI, "nut": "DeTuBoCui", "ten": "Đệ Tử Bổ Củi", "cau": "Củi đủ rồi, nghỉ đi.",
					"loi": ["Sư huynh là người duy nhất về được từ đêm gió lớn, phải không? Lúc ấy bao nhiêu tuổi ạ?", [TEN, "Mười sáu."], "Bằng em bây giờ. Thế... có tiếng đàn không ạ?"],
					"hoi": [["Gió to lắm.", ["Dạ. Ai hỏi huynh cũng trả lời y như vậy nhỉ."]], ["Bổ củi tiếp đi.", ["Dạ... Mà sư huynh vừa bảo em nghỉ cơ mà?"]]]},
				{"canh": PHAI, "nut": "NuDeTuDa", "ten": "Nữ Đệ Tử", "cau": "Đếm tới đâu rồi?",
					"loi": ["Một trăm. Em đếm cho đủ một trăm người trên bia.", "Đội trưởng Trịnh Khuê trẻ nhất, chưa tới hai mươi tư. Huynh ở đội của anh ấy à?"],
					"hoi": [["Anh ấy đẩy anh qua cổng.", ["...Em không biết chuyện đó. Em xin lỗi."]], ["Ừ.", ["Vậy hôm nay huynh thắp cho anh ấy một nén nhé."]]]}]},
		],
		"tra": {"canh": PHAI, "nut": "ThayDayRiu", "ten": "Thầy Dạy Rìu", "cau": "Con báo mọi người rồi.",
			"loi": ["Họ lại hỏi chuyện tiếng đàn chứ gì. Con trả lời sao?", [TEN, "Con bảo gió to."], "Sáu năm rồi con chỉ nói đúng ba chữ. Tảng đá con còn nhìn ra chỗ nứt, chẳng lẽ ta nhìn con mà không ra?"]}},
	{"ma": "dung_nhin_da", "ten": "Đứng nhìn đã", "kn": 400,
		"giao": {"canh": PHAI, "nut": "LinhCongDong", "ten": "Lính Gác Lối Đông", "cau": "Đường lên Đồng Cỏ có gì không?",
			"loi": ["Sói cỏ kéo về đông lắm, người chăn bò xin mình giúp một tay.", "Đi hết hẻm là Cao Nguyên Gió, qua đó mới tới Đồng Cỏ. Đi ngang nhà bọn đàn thì đừng nói chuyện với ai."]},
		"buoc": [
			{"loai": "ha", "canh": DONG, "quai": ["soi_co"], "so": 5, "hud": "Hạ sói hoang", "cho": Vector3(36, 0, 0), "lui": Vector3(46, 0, -4), "luat": {"kieu": "dung_yen"}, "do": "Chân còn vững. Đứng dậy.",
				"nhac": "Đứng yên mà nhìn. Đứng càng lâu, nhát sau càng nặng, nặng nhất gấp ba.",
				"tha": [["soi_co", Vector3(34, 0, -2)], ["soi_co", Vector3(37, 0, 3)], ["soi_co", Vector3(32, 0, 2)], ["soi_co", Vector3(39, 0, 0)], ["soi_co", Vector3(35, 0, 6)]]},
		],
		"tra": {"canh": DONG, "nut": "LinhGiuCau", "ten": "Lính Giữ Cầu", "cau": "Bên kia cầu hết sói rồi.",
			"loi": ["Tôi đứng đây xem từ nãy. Cậu cứ đứng im, tôi tưởng cậu sợ.", "Rồi một nhát, con đầu đàn bay ra tận bờ suối. Thôi, xuống Đài đi, mai mở rồi đấy."]}},
	{"ma": "mot_tram_ten", "ten": "Một trăm cái tên", "kn": 600,
		"giao": {"canh": DAI, "nut": "LinhCongNam", "ten": "Lính Gác Đường", "cau": "Thạch Sơn Phái tới đủ chưa?",
			"loi": ["Đủ rồi, thiếu mỗi cậu. Bia tưởng niệm để dưới chân tường phía tây ấy, ai đi qua cũng ghé.", "Đoàn trưởng cũng đứng ở đó từ sáng."]},
		"buoc": [
			{"loai": "xem", "hud": "Đọc bia dưới chân tường", "vat": [{"canh": DAI, "nut": "NvBia", "cho": Vector3(-24.4, 0, 12.0), "hinh": "luoi", "luoi": "res://canh/tho/dai_tuyen_tho/da_nho.obj", "bang": "res://canh/tho/dai_tuyen_tho/bang_mau.png", "to": 1.6, "chu": "E  Đọc bia", "o_lai": true,
				"loi": [[TEN, "Một trăm cái tên. Dòng đầu tiên: Trịnh Khuê, lính giữ tường."], [TEN, "Đội trưởng. Em lại tới đây."]]}]},
			{"loai": "noi", "hud": "Người lính áo choàng cũ", "nguoi": [{"canh": DAI, "nut": "LinhCuTho", "ten": "Lính Giữ Đài", "cau": "Anh đứng ở đây lâu chưa?",
				"loi": ["Lâu rồi. Đứng đây nhìn được cả sân lẫn mặt tường.", "Người đứng kiểu ấy là lính giữ tường phía tây. Bây giờ chẳng còn ai đứng như vậy nữa đâu."],
				"hoi": [["Anh biết đoạn tường ấy à?", ["Biết. Gió ở đó to lắm."]], ["Mình gặp nhau chưa nhỉ?", ["Chắc chưa. Mặt lính thì ai chẳng giống ai."]]]}]},
		],
		"tra": {"canh": DAI, "nut": "LucSonHa", "ten": "Lục Sơn Hà", "cau": "Đoàn trưởng.",
			"loi": ["Đọc bia rồi à.", [TEN, "Dạ. Con vừa gặp một người lính cũ. Dáng đứng quen lắm."], "Lính cũ còn mấy người đâu... Thôi. Ra ghi danh đi. Đứng cho vững đã, đánh tính sau."]}},
	{"ma": "ba_nhat_riu", "ten": "Ba nhát", "kn": 1200,
		"giao": {"canh": DAI, "nut": "LinhGiaTrong", "ten": "Lính Đánh Trống", "cau": "Tôi lên sân được chưa?",
			"loi": ["Tảng Đá đấy à? Năm ngoái cậu đứng im lâu quá, ta tưởng cậu ngủ, suýt nữa đánh trống nghỉ.", "Ba trận. Cứ đứng bao lâu tùy cậu, nhưng nhát nào cũng phải ra nhát."]},
		"buoc": [
			{"loai": "ha", "canh": DAI, "quai": ["nv_riu"], "so": 1, "dau": true, "luat": {"kieu": "dung_yen"}, "hud": "Trận 1: Thí sinh Rìu", "cho": Vector3(6.6, 0, 4), "lui": Vector3(-0.6, 0, 4),
				"nhac": "Đừng vội. Đứng yên cho đầy thanh rồi hãy bổ.", "tha": [["nv_riu", Vector3(6.6, 0, 4)]]},
			{"loai": "ha", "canh": DAI, "quai": ["nv_dan"], "so": 1, "dau": true, "luat": {"kieu": "dung_yen"}, "hud": "Trận 2: Đệ tử Thiên Âm", "cho": Vector3(6.6, 0, 4), "lui": Vector3(-0.6, 0, 4),
				"nhac": "Người của Thiên Âm Môn. Tiếng đàn bay từ xa tới, lướt vào rồi đứng lại.", "tha": [["nv_dan", Vector3(6.6, 0, 4)]],
				"nua": [["Đệ Tử Thiên Âm Môn", "Này, anh có nghe tôi gảy không đấy? Hay lại định nói là gió?"], [TEN, "..."]]},
			{"loai": "ha", "canh": DAI, "quai": ["nv_dau_si"], "so": 1, "dau": true, "luat": {"kieu": "dung_yen"}, "hud": "Trận 3: Võ sĩ hẻm núi", "cho": Vector3(6.6, 0, 4), "lui": Vector3(-0.6, 0, 4),
				"nhac": "Trận cuối. Chờ hắn ra tay, né xong rồi đứng lại.", "tha": [["nv_dau_si", Vector3(6.6, 0, 4)]]},
		],
		"tra": {"canh": DAI, "nut": "LinhGiaTrong", "ten": "Lính Đánh Trống", "cau": "Xong ba trận.",
			"loi": ["Ba trận mà ta đếm cậu bổ được mấy nhát đâu. Khán đài nín thở theo cậu, mệt lắm.", "Ơ kìa. Lính Giữ Đài đi đâu thế? Sao anh ta lại cầm chùy?"]}},
	{"ma": "lon_roi_nhi", "ten": "“Lớn rồi nhỉ.”", "kn": 1200, "tu_tra": true, "giu": "Người trên sân kia... Mình phải biết đó có phải anh ấy không.", "cat": [DAI, ["LinhCuTho", "TanHoai"]],
		"giao": {"canh": DAI, "nut": "LinhSanD", "ten": "Lính Giữ Sân", "cau": "Có chuyện gì trên sân vậy?",
			"loi": ["Lính Giữ Đài! Hắn vung chùy đánh gãy tay đoàn trưởng, rồi túm lấy thầy Tần Hoài!", "Áo choàng của mình, dáng đứng của mình... Hắn là người của mình mà!"]},
		"buoc": [
			{"loai": "nghe", "canh": DAI, "hud": "Kẻ cầm chùy", "nhin": Vector3(3, 0, 4),
				"loi": [["Lục Sơn Hà", "Không ai lại gần! Hắn biết từng viên gạch của tường này!"], [TEN, "Vai trái thấp hơn vai phải. Chân trước xoay ra ngoài."], [TEN, "Không thể nào."]]},
			{"loai": "kich", "canh": DAI, "kn": 4450, "cho": Vector3(3, 0, 4), "lui": Vector3(-8, 0, 14), "hud": "Lên sân, chặn hắn lại", "kich": "res://ui/nhiem_vu/kich_tran_thua.gd",
				"trum": "nv_trinh_khue", "tu_dung": 3, "phu": [["nv_tan_hoai", Vector3(6.0, 0, -1.6), false, "quy"]], "noi": ["Đứng vững hơn hồi đó rồi.", "Nữa đi.", "..."],
				"nhac": "Nhìn cho ra hắn là ai. Chém trúng hắn ba nhát.", "loi_dung": ["Đội trưởng?", "*Lớn rồi nhỉ.", "(nhát rìu dừng lại giữa chừng)", "*Hồi đó ta bảo chạy đi. Giờ ngươi đứng đây làm gì?"]},
			{"loai": "nghe", "canh": DAI, "hud": "Khe tường khép lại",
				"loi": [["Lục Sơn Hà", "Hắn kéo Tần Hoài qua khe tường phía tây. Khe ấy chỉ lính cũ mới biết."], [TEN, "Hắn hỏi thầy Tần Hoài một câu. Con nghe thấy."], [TEN, "“Đêm đó, ông có gảy không?”"]]},
		]},
	{"ma": "dong_cong", "ten": "“Đóng cổng!”", "kn": 2500,
		"giao": {"canh": DAI, "nut": "LucSonHa", "ten": "Lục Sơn Hà", "cau": "Tay đoàn trưởng...",
			"loi": ["Gãy thôi. Nhìn xuống đồng kia. Chỗ không có gió mà cỏ vẫn rung.", "ĐÓNG CỔNG! Không ai được ra!", [TEN, "Mặt đoàn trưởng trắng bệch. Như thể bà đã nói câu này một lần rồi."]]},
		"buoc": [
			{"loai": "kich", "canh": DAI, "giu": "Hai phái sắp đánh nhau. Chưa đi được.", "cho": Vector3(-16, 0, 16), "hud": "Can hai phái", "kich": "res://ui/nhiem_vu/kich_can_ngan.gd", "hinh": ["linh_thach_son", "de_tu_dan_nam"],
				"nhac": "Đứng vào giữa, đừng để họ chạm mặt nhau.",
				"cai": [[1, "Mở cổng! Thầy bọn ta còn ở ngoài!"], [0, "Đêm đó ai cứu người của bọn ta?"], [1, "Bọn ta gảy đứt cả bảy dây!"], [0, "Không ai nghe thấy gì hết!"], [1, "Hỏi người trở về ấy! Hỏi hắn đi!"], [0, "Nghiêm Thạch, nói cho chúng biết đi!"]]},
			{"loai": "ha", "canh": DAI, "quai": ["nv_ma_cung"], "so": 6, "hud": "Hạ bọn leo tường", "cho": Vector3(-20, 0, 14), "lui": Vector3(-6, 0, 20), "luat": {"kieu": "dung_yen"}, "do": "Tường còn thì nhà còn. Đứng dậy.",
				"nhac": "Hắc Vực leo tường! Đứng vững rồi hãy bổ.",
				"tha": [["nv_ma_cung", Vector3(-24, 0, 8)], ["nv_ma_cung", Vector3(-24, 0, 14)], ["nv_ma_cung", Vector3(-22, 0, 18)], ["nv_ma_cung", Vector3(-19, 0, 6)], ["nv_ma_cung", Vector3(-26, 0, 17)], ["nv_ma_cung", Vector3(-17, 0, 19)]]},
		],
		"tra": {"canh": DAI, "nut": "LucSonHa", "ten": "Lục Sơn Hà", "cau": "Tường yên rồi.",
			"loi": ["Lúc họ hỏi, con mở miệng rồi lại thôi. Ta thấy.", "Con định nói gì?"],
			"hoi": [["Gió to lắm.", ["...Ừ. Ta cũng có một câu như thế."]], ["Không có gì ạ.", ["Không sao đâu. Người Thổ mình ai cũng nói câu ấy."]]]}},
	{"ma": "bo_vao_dau", "ten": "Không biết bổ vào đâu", "ngan": "Bổ vào đâu", "kn": 4250, "tu_nhan": true, "tu_tra": true, "sang": [PHAI, "dem"], "vang": PHAI, "tru": ["ThayDayRiu", "LinhNauBep"],
		"giao": {"canh": PHAI, "ten": "sân tập", "cho": Vector3(-4, 0, 5)},
		"buoc": [
			{"loai": "noi", "hud": "Định nói ra", "nguoi": [
				{"canh": PHAI, "nut": "LinhNauBep", "ten": "Lính Nấu Bếp", "cau": "Đêm gió lớn ấy...",
					"loi": ["Ừ? Đêm ấy làm sao?"], "hoi": [["...Tôi đói quá. Còn cháo không?", ["Còn. Ngồi xuống đây."]], ["...Thôi, không có gì.", ["Mặt cậu không giống không có gì."]]]},
				{"canh": PHAI, "nut": "ThayDayRiu", "ten": "Thầy Dạy Rìu", "cau": "Thầy ơi. Con có chuyện này.",
					"loi": ["Nói đi."], "hoi": [["...Mai con bổ sang tảng khác được không ạ?", ["Được. Lúc nào con nói được chuyện kia thì hẵng gọi ta."]], ["(im lặng)", ["Ta đợi con sáu năm rồi. Đợi thêm một đêm cũng được."]]]}]},
			{"loai": "kich", "canh": PHAI, "cho": Vector3(4, 0, 5.4), "hud": "Bổ xuống đêm nay", "kich": COC, "gong": 7.0,
				"bo": [[Vector3(-1.1, 0, 0), Vector3(1.1, 0, 0)]],
				"nhac": "Bấm 2: Thiên Địa Quy Nhất. Dồn sức xong thì trong bảy giây đánh trúng cả hai cọc.", "nhac_gong": "Sức dồn đủ rồi. Bổ đi!", "sai": "Sức tan mất rồi. Bấm 2 lại.", "dong": "Dồn sức rồi bổ %d/%d cọc",
				"moi": {"nhac": "Bấm 2: Gầm Đất. Gầm cho hết một hơi, rồi trong bảy giây đánh trúng cả hai cọc.", "nhac_gong": "Đất rung rồi. Bổ đi!", "sai": "Hết hơi rồi. Bấm 2 lại.", "dong": "Gầm rồi bổ %d/%d cọc"}},
			{"loai": "nghe", "canh": PHAI, "hud": "Đứng trước tảng đá",
				"loi": [[TEN, "Anh ấy hỏi thầy Tần Hoài, chứ không hỏi mình."], [TEN, "Mà mình là người duy nhất trả lời được."], [TEN, "Nhìn tảng đá thì ra chỗ nứt. Chuyện này thì không biết bổ vào đâu."]]},
		]},
]
