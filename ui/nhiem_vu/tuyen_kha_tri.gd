extends RefCounted
## Tuyến nhiệm vụ cấp 1-5 của Kha Trì (Côn nam). Sườn: docs/nhiem_vu/so_bo_19_nguoi.md; cốt truyện: docs/truyen_nhan_vat/vung_moc.md. Cách viết một nhiệm vụ: đầu tệp nhiem_vu.gd.

const TEN := "Kha Trì"
const DAI := "res://canh/moc/dai_tuyen_moc/dai_tuyen_moc.tscn"
const TRUC := "res://canh/moc/rung_truc_xanh/rung_truc_xanh.tscn"
const CONG := "res://canh/moc/cong_chinh/cong_chinh.tscn"
const THUNG := "res://canh/moc/thung_lung_hoa/thung_lung_hoa.tscn"
const TRO := "res://canh/moc/rung_tro/rung_tro.tscn"
const TRO_BANG := "res://canh/moc/rung_tro/bang_mau.png"
const COC := "res://ui/nhiem_vu/kich_coc.gd"
const CONG_THAY := "res://ui/nhiem_vu/kich_cong_thay.gd"
const SAN := [Vector3(0, 0, 3.5), 7.0]
const DAU := ["DauConNam", "DauConNu", "CungThu"]
const GIUA := Vector3(0, 0, 3.5)
const MAT_SAU := [["bay_lan", DAI, ["CoBach"]], ["cong_thay", DAI, ["PhongCuuNuong"]]]
const GAY_KHO := {"hinh": "luoi", "luoi": "res://canh/moc/rung_tro/canh_0.obj", "bang": TRO_BANG, "to": 0.7}
const GAY_LA := {"hinh": "luoi", "luoi": "res://canh/moc/thu_oc/con_0.obj", "bang": "res://canh/moc/thu_oc/bang_mau.png", "to": 0.4}

const NGUOI := {
	"NvHaiThuoc": {"ten": "Người Hái Thuốc", "cd": "hai_thuoc", "anh": "hai_thuoc", "canh": TRUC, "cho": Vector3(34, 0, 6), "huong": "trai",
		"tu": ["loi_hai_thuoc", 0], "den": ["muoi_nam", -1], "loi": ["Rắn nằm cả trong gốc trúc, nhìn mãi mới thấy."]},
	"NvCoBachTinh": {"ten": "Cổ Bách", "cd": "co_bach", "anh": "co_bach", "canh": CONG, "cho": Vector3(2, 0, -14), "huong": "xuong",
		"tu": ["cong_thay", 2], "den": ["cay_chua_chet", -1], "loi": ["Ta... chưa chết được đâu."]},
}
const BAY := [
	{"canh": TRO, "tu": ["cay_chua_chet", 0], "den": ["cay_chua_chet", 9], "cho": Vector3(34, 0, 4), "hinh": "luoi", "luoi": "res://canh/moc/rung_tro/than_goc_0.obj", "bang": TRO_BANG, "to": 0.6},
]

const NHIEM_VU := [
	{"ma": "cay_gay_kho", "ten": "Cây gậy khô", "kn": 60, "tu_nhan": true, "tu_tra": true, "sang": [THUNG, "hoi_tuong"], "vang": THUNG,
		"giao": {"canh": THUNG, "ten": "sân tập Bách Thảo Cốc", "cho": Vector3(18, 0, -4)},
		"buoc": [
			{"loai": "nghe", "canh": THUNG, "cho": Vector3(18, 0, -4), "hud": "Mười hai tuổi, xin học",
				"loi": [["Cổ Bách", "Bao giờ... cây gậy này ra lá... thì ta dạy."], [TEN, "Mười hai tuổi, thầy cắm một cây gậy khô xuống đất. Ai cũng bảo thầy đuổi khéo mình."], [TEN, "Thì mình đợi. Đợi trong vòng ba bước chân."]]},
			{"loai": "kich", "canh": THUNG, "cho": Vector3(18, 0, -4), "lui": Vector3(18, 0, -5.5), "hud": "Giữ cây gậy khô", "kich": "res://ui/nhiem_vu/kich_giu_vong.gd", "r": 3.0, "do": "Cây gậy vẫn còn đó. Đứng dậy.",
				"bo_kieng": true, "thu": [GAY_KHO, GAY_KHO, GAY_LA], "ten_thu": "Cây gậy", "dong": "Giữ cây gậy khô",
				"nhac": "Đừng đi quá ba bước. Ra khỏi vòng lâu là chúng nhổ mất cây gậy.", "ket": "Cây gậy... ra lá rồi!",
				"loi_dot": ["Mùa đông thứ nhất: sói đói", "Mùa thu thứ tư: người đi nhổ củi", "Mùa xuân thứ bảy: chúng lại tới"],
				"dot": [[["soi", Vector3(-6.4, 0, 0)], ["soi", Vector3(6.4, 0, 0)]], [["cuop", Vector3(-6.4, 0, -1)], ["cuop", Vector3(6.4, 0, -1)]], [["soi", Vector3(-6.4, 0, 0)], ["cuop", Vector3(6.4, 0, 0)], ["soi", Vector3(5, 0, -2.6)]]]},
			{"loai": "kich", "canh": THUNG, "cho": Vector3(18, 0, -4), "hud": "Tập chiêu 1", "kich": COC, "chieu": 0,
				"bo": [[Vector3(-1.0, 0, 0), Vector3(1.0, 0, 0)]],
				"nhac": "Rút gậy lên, rễ dài hơn cả người. Bấm 1: Bàn Căn Tảo Địa, quét trúng cả hai cọc.", "sai": "Chưa đủ hai cọc. Đứng lại gần, thong thả làm lại.", "dong": "Chiêu 1 trúng %d/%d cọc",
				"moi": {"bo": [[Vector3(-1.0, 0, 0)], [Vector3(1.0, 0, 0)]], "dem_tu": 1, "nhac": "Rút gậy lên, rễ dài hơn cả người. Bấm 1: Chấn Căn, mỗi cọc một gậy.", "sai": "Hụt rồi. Đứng lại gần, thong thả làm lại.", "dong": "trúng %d/%d cọc"}},
			{"loai": "nghe", "canh": THUNG, "hud": "Bảy năm đã qua",
				"loi": [["Cổ Bách", "...Bảy năm. Con đứng đây... thật à?"], [TEN, "Dạ. Mỗi trận thắng con xâu một hạt gỗ."], ["Cổ Bách", "Ừm... Mai... lên đài với ta."]]},
		]},
	{"ma": "chuoi_hat", "ten": "Chuỗi hạt gỗ", "kn": 250,
		"giao": {"canh": DAI, "nut": "GhiDanh", "ten": "Cô Ghi Danh", "cau": "Tôi là Kha Trì.",
			"loi": ["Kha Trì... À, người đứng giữ cây gậy! Chuỗi hạt trên cổ là thật hả?", "Từ sáng tới giờ mấy người hỏi thăm rồi đấy. Đi một vòng cho họ ngắm đi."]},
		"buoc": [
			{"loai": "noi", "hud": "Kể chuyện ba hạt gỗ", "nguoi": [
				{"canh": DAI, "nut": "XemDauCon", "ten": "Em Gái", "cau": "Em muốn xem hạt nào?",
					"loi": ["Hạt to nhất này! Hạt này đánh ai thế ạ?", [TEN, "Lợn rừng. Nó húc ba ngày, tôi đứng ba ngày."], "Rồi ai thắng?", [TEN, "Nó đói trước."]]},
				{"canh": DAI, "nut": "ThuaRoi", "ten": "Thí Sinh Vừa Trượt", "cau": "Cậu hỏi hạt bị nứt à?",
					"loi": ["Ừ. Hạt nứt là trận thua hả?"],
					"hoi": [["Trận thắng mà gãy tay.", ["...Gãy tay mà vẫn đứng đó?", [TEN, "Tay kia còn lành."]]], ["Trận bão. Tôi ôm cây gậy.", ["Đánh nhau với bão mà cũng xâu hạt à? ...Ừ, đáng lắm."]]]},
				{"canh": DAI, "nut": "CanhDong", "ten": "Lính Gác Đài", "cau": "Anh nhìn hạt nhỏ nhất đấy à?",
					"loi": ["Hạt bé tí thế này thì đánh ai?", [TEN, "Một thằng bé tới nhổ gậy về nấu cháo cho mẹ."], "Cậu đánh nó?", [TEN, "Tôi đi kiếm củi cho nó. Lúc về, cây gậy vẫn còn. Tính là một trận."]]}]},
		],
		"tra": {"canh": DAI, "nut": "CoBach", "ten": "Cổ Bách", "cau": "Thầy, con tới xin học.",
			"loi": ["Học... gì nữa? Ngồi xuống đã.", "Ta hết cái... để dạy con rồi.", [TEN, "Vậy con ngồi đây."], "...Ừ. Ngồi đi."]}},
	{"ma": "loi_hai_thuoc", "ten": "Lối của người hái thuốc", "ngan": "Lối hái thuốc", "kn": 500,
		"giao": {"canh": DAI, "nut": "CoBach", "ten": "Cổ Bách", "cau": "Thầy có việc gì sai con không?",
			"loi": ["Trong Rừng Trúc... rắn ra chắn lối. Người hái thuốc... không vào được.", "Con đi đi. Chậm thôi... rắn nó cũng chậm."]},
		"buoc": [
			{"loai": "ha", "canh": TRUC, "quai": ["ran_truc"], "so": 5, "hud": "Dọn rắn trúc", "cho": Vector3(22, 0, 5), "lui": Vector3(35, 0, 4), "do": "Đứng dậy. Chưa lùi bước nào.",
				"nhac": "Rắn phun độc từ xa. Thấy nó ngóc đầu thì lướt vào sát mà đánh.",
				"tha": [["ran_truc", Vector3(24, 0, 4)], ["ran_truc", Vector3(19, 0, 8)], ["ran_truc", Vector3(14, 0, 5)], ["ran_truc", Vector3(18, 0, 13)], ["ran_truc", Vector3(9, 0, 7)]]},
		],
		"tra": {"canh": TRUC, "nut": "NvHaiThuoc", "ten": "Người Hái Thuốc", "cau": "Lối đi được rồi.",
			"loi": ["Cậu là học trò cụ Cổ Bách à? Ngày trước cũng có một cậu hay dọn lối cho ta. Chữa bệnh mát tay lắm.", "Tên là Ôn Hành. Đi mấy năm rồi, không biết giờ ra sao."]}},
	{"ma": "muoi_nam", "ten": "Mười năm không nói", "kn": 600,
		"giao": {"canh": DAI, "nut": "GhiSo", "ten": "Người Ghi Sổ", "cau": "Trông anh mệt thế?",
			"loi": ["Ta chuyển lời cho hai vị từ sáng, khản cả cổ. Cách nhau có hai bước chân!", "Cậu kiên nhẫn có tiếng. Làm thay ta một lúc, xin cậu đấy."]},
		"buoc": [
			{"loai": "noi", "hud": "Nghe Phong Cửu Nương", "nguoi": [{"canh": DAI, "nut": "PhongCuuNuong", "ten": "Phong Cửu Nương", "cau": "Bà cần chuyển lời gì ạ?",
				"loi": ["Bảo cái ông kia: năm nay Trại ta chọn người trước!"]}]},
			{"loai": "noi", "hud": "Nói lại với Cổ Bách", "nguoi": [{"canh": DAI, "nut": "CoBach", "ten": "Cổ Bách", "cau": "Bà ấy bảo Trại chọn người trước.",
				"loi": ["Ừm. Bảo bà ấy... năm ngoái cũng trước rồi."]}]},
			{"loai": "noi", "hud": "Quay lại Cửu Nương", "nguoi": [{"canh": DAI, "nut": "PhongCuuNuong", "ten": "Phong Cửu Nương", "cau": "Thầy tôi bảo năm ngoái cũng trước rồi.",
				"loi": ["Năm ngoái là năm ngoái! Hỏi ông ấy cái lưng còn đau không, đau thì ngồi dịch ra chỗ nắng!"]}]},
			{"loai": "noi", "hud": "Quay lại Cổ Bách", "nguoi": [{"canh": DAI, "nut": "CoBach", "ten": "Cổ Bách", "cau": "Bà ấy hỏi... lưng thầy còn đau không.",
				"loi": ["..."], "hoi": [["Bà ấy bảo thầy ra chỗ nắng.", ["Bảo bà ấy... ta ngồi đây được."]], ["(đợi thầy trả lời)", ["...Đỡ rồi. Đừng nói lại câu này."]]]}]},
		],
		"tra": {"canh": DAI, "nut": "GhiSo", "ten": "Người Ghi Sổ", "cau": "Tôi chuyển xong rồi.",
			"loi": ["Bốn lượt mà cậu không cáu à? Ta làm hai năm, cáu mỗi ngày.", [TEN, "Hai người ấy cũng đang đợi. Đợi người kia nói trước."], "...Cậu nói đúng nghề của cậu quá."]}},
	{"ma": "trong_vong", "ten": "Không ra khỏi vòng", "ngan": "Trong vòng", "kn": 1600, "cat": [DAI, DAU],
		"giao": {"canh": DAI, "nut": "XemDau", "ten": "Người Cha", "cau": "Bác nhìn cái vòng giữa sân à?",
			"loi": ["Người ta vẽ riêng cho cậu đấy. Đánh trong vòng, bước ra là thua.", "Ba trận. Mà ta nghe nói cậu đứng trong vòng ba bước chân bảy năm rồi?"]},
		"buoc": [
			{"loai": "ha", "canh": DAI, "quai": ["nv_con"], "so": 1, "dau": true, "san": SAN, "luat": {"kieu": "vong", "cho": GIUA, "r": 4.6}, "hud": "Trận 1: Đồng môn", "cho": Vector3(3.6, 0, 3.5), "lui": Vector3(-2.4, 0, 3.5),
				"nhac": "Đừng ra khỏi vòng quá một giây.", "tha": [["nv_con", Vector3(3.6, 0, 3.5)]]},
			{"loai": "ha", "canh": DAI, "quai": ["nv_cung"], "so": 1, "dau": true, "san": SAN, "luat": {"kieu": "vong", "cho": GIUA, "r": 4.3}, "hud": "Trận 2: Cung thủ Trại", "cho": Vector3(3.6, 0, 3.5), "lui": Vector3(-2.4, 0, 3.5),
				"nhac": "Hắn đứng xa bắn để dụ bạn ra. Cứ ở trong vòng mà đợi hắn lại gần.", "tha": [["nv_cung", Vector3(3.6, 0, 3.5)]]},
			{"loai": "ha", "canh": DAI, "quai": ["nv_dau_si"], "so": 1, "dau": true, "san": SAN, "luat": {"kieu": "vong", "cho": GIUA, "r": 4.0}, "hud": "Trận 3: Võ sĩ hẻm núi", "cho": Vector3(3.4, 0, 3.5), "lui": Vector3(-2.4, 0, 3.5),
				"nhac": "Vòng hẹp nhất. Hẹp thế này thì quen rồi.", "tha": [["nv_dau_si", Vector3(3.4, 0, 3.5)]],
				"nua": [["Võ Sĩ", "Ngươi không biết lùi à?"], [TEN, "Lùi thì mất cây gậy."]]},
		],
		"tra": {"canh": DAI, "nut": "XemDau", "ten": "Người Cha", "cau": "Xong ba trận.",
			"loi": ["Dấu chân cậu không ra ngoài vạch lấy một cái. Ta về bảo con gái ta: học người này.", "Ơ, có người lên chào cụ Cổ Bách kìa. Ai nhỉ? Trông quen quá."]}},
	{"ma": "bay_lan", "ten": "Bảy lần", "kn": 1200, "tu_tra": true, "giu": "Thầy còn nằm ở đó.", "cat": [DAI, DAU + ["CoBach"]],
		"giao": {"canh": DAI, "nut": "CanhDong", "ten": "Lính Gác Đài", "cau": "Người vừa lên đài là ai?",
			"loi": ["Ôn Hành, sư huynh của cậu đấy! Hắn quỳ lạy cụ, rồi đứng lên đánh cụ gục luôn!", "Hắn còn đứng đó kìa! Đừng để hắn lại gần cụ!"]},
		"buoc": [
			{"loai": "kich", "canh": DAI, "kn": 4450, "cho": GIUA, "lui": Vector3(-4, 0, 6), "hud": "Chắn trước thầy", "kich": "res://ui/nhiem_vu/kich_tran_thua.gd",
				"trum": "nv_on_hanh", "lan": 7, "phu": [["nv_co_bach", Vector3(-4.6, 0, -0.8), true, "nam"]], "nhac": "Hắn đánh ngã thì bấm J liên tục mà đứng dậy. Bao nhiêu lần cũng đứng.",
				"noi": ["Tránh ra. Ta không đánh ngươi.", "Hai lần rồi.", "Xương sườn gãy rồi đấy. Nằm yên đi.", "Ngươi giữ cái gì mà ghê vậy?", "Năm...", "Thầy có dạy ngươi cái gì đâu.", "Ngươi giống ta ngày trước."]},
			{"loai": "nghe", "canh": DAI, "hud": "Hắn bỏ đi",
				"loi": [["Ôn Hành", "Đủ rồi. Đưa ông ấy ra khỏi chỗ khói này đi."], [TEN, "Hắn quay lưng đi mất. Mình vẫn đứng."], [TEN, "Thầy... thầy nằm yên. Con đây."]]},
		]},
	{"ma": "cong_thay", "ten": "Cõng thầy", "kn": 2500, "tu_nhan": true, "cat": [DAI, DAU + ["CoBach"]],
		"giao": {"canh": DAI, "ten": "chỗ thầy nằm", "cho": Vector3(0, 0, 4)},
		"buoc": [
			{"loai": "kich", "canh": DAI, "giu": "Còn phải đưa thầy đi.", "cho": Vector3(0, 0, 4), "lui": Vector3(-4, 0, 6), "hud": "Cõng thầy qua lửa", "kich": CONG_THAY, "hinh": "co_bach", "do": "Thầy vẫn thở. Đứng dậy.",
				"nhac": "Đang cõng thì đi chậm, không đánh được. Bấm J để đặt thầy xuống, E để cõng lại.",
				"moc": [Vector3(6, 0, 7), Vector3(13, 0, 5), Vector3(20, 0, 6), Vector3(28, 0, 5)],
				"dot": {1: [["nv_ma_cung", Vector3(4, 0, 0)], ["nv_ma_cung", Vector3(3, 0, 3)]], 2: [["nv_ma_cung", Vector3(4, 0, 0)], ["nv_ma_cung", Vector3(4, 0, -3)]]},
				"lua": [Vector3(8, 0, 2), Vector3(16, 0, 9), Vector3(17, 0, 2), Vector3(24, 0, 1), Vector3(3, 0, 11)],
				"loi": ["Bỏ... ta xuống.", "Con... cứng đầu.", "Rừng... cháy cả rồi.", "Ừm... đi đi."]},
			{"loai": "kich", "canh": CONG, "cho": Vector3(-26, 0, -17), "lui": Vector3(-28, 0, -17), "hud": "Cõng thầy tới chỗ nghỉ", "kich": CONG_THAY, "hinh": "co_bach", "do": "Thầy vẫn thở. Đứng dậy.",
				"nhac": "Ra khỏi khói rồi. Đi thêm một đoạn cho thầy ngồi nghỉ.",
				"moc": [Vector3(-20, 0, -17), Vector3(-10, 0, -17), Vector3(0, 0, -16.5)], "dot": {1: [["nv_ma_cung", Vector3(5, 0, 1)], ["nv_ma_cung", Vector3(5, 0, 3)]]},
				"loi": ["Tiếng rìu...", "Ở Thụ Ốc... có người đốn cây.", "Ta... ngồi đây được."]},
		],
		"tra": {"canh": CONG, "nut": "NvCoBachTinh", "ten": "Cổ Bách", "cau": "Thầy tỉnh hẳn chưa?",
			"loi": ["Ta nghe hết rồi. Lệnh đốn cây đó... là của ta. Ai hỏi thì con cứ nói vậy.", [TEN, "Nhưng lúc ấy thầy..."], "Là của ta.", "Con về rừng xem... còn cây nào sống không."]}},
	{"ma": "cay_chua_chet", "ten": "Cái cây chưa chết", "kn": 4250, "tu_nhan": true, "tu_tra": true, "sang": [TRO, "hung"],
		"giao": {"canh": TRO, "ten": "gốc cây cháy", "cho": Vector3(34, 0, 4)},
		"buoc": [
			{"loai": "xem", "hud": "Xem gốc cây cháy", "vat": [
				{"canh": TRO, "nut": "NvGocChay", "cho": Vector3(34, 0, 5), "hinh": "", "chu": "E  Sờ gốc cây", "o_lai": true, "xa_them": 0.7,
					"loi": [["Người Canh Tro", "Cây đó chết rồi, cậu ơi. Cháy tới lõi rồi."], [TEN, "Bên trong còn ấm. Chắc là chưa chết."], [TEN, "Mình canh nó một đêm xem sao."]]}]},
			{"loai": "kich", "canh": TRO, "cho": Vector3(34, 0, 5.4), "lui": Vector3(38, 0, 5), "hud": "Canh gốc cây", "kich": "res://ui/nhiem_vu/kich_giu_vong.gd", "r": 3.6, "do": "Cây vẫn đứng đó. Đứng dậy.",
				"nhac": "Quỷ nhỏ trồi lên từ tro. Đừng rời gốc cây.", "dong": "Canh gốc cây cháy", "ket": "Hết rồi. Gốc cây vẫn còn.",
				"loi_dot": ["Tro động đậy...", "Lại trồi lên!"],
				"dot": [[["quy", Vector3(-7, 0, 1)], ["quy", Vector3(7, 0, 1)]], [["quy", Vector3(-7, 0, 0)], ["quy", Vector3(7, 0, 3)], ["quy", Vector3(0, 0, 8)]]]},
			{"loai": "kich", "canh": TRO, "cho": Vector3(28, 0, 5), "hud": "Tập chiêu 2", "kich": COC,
				"bo": [[Vector3(-0.8, 0, 0), Vector3(0.8, 0, 0)]],
				"nhac": "Bấm 2: Phong Ba Loạn Côn. Múa côn kín quanh người, trúng cả hai cọc.", "sai": "Còn hở. Đứng sát hơn rồi thử lại.", "dong": "Chiêu 2 trúng %d/%d cọc",
				"moi": {"nhac": "Bấm 2: Dây Quấn. Quăng dây leo ra, quấn lấy cả hai cọc.", "sai": "Còn hở. Quay mặt vào cọc rồi thử lại.", "dong": "Dây quấn %d/%d cọc"}},
			{"loai": "nghe", "canh": TRO, "hud": "Ngồi canh tới sáng",
				"loi": [[TEN, "Bảy năm còn đợi được. Cây này chắc cũng cỡ đó."], [TEN, "Dưới gốc có vệt gì tím tím. Chắc là nhựa cây."], [TEN, "Mai mình mang nước tới."]]},
		]},
]
