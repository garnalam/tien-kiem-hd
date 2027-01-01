extends RefCounted
## Tuyến nhiệm vụ cấp 1-5 của Lam Tuyền (Quạt nữ). Sườn: docs/nhiem_vu/so_bo_19_nguoi.md; cốt truyện: docs/truyen_nhan_vat/vung_thuy.md.
## Hồi tưởng xoáy nước diễn ở Bãi San Hô (đáy cát, san hô) vì ngoài Vân Đảo chưa có cảnh dưới nước.

const TEN := "Lam Tuyền"
const DAO := "res://canh/thuy/van_dao/van_dao.tscn"
const BAI := "res://canh/thuy/bai_san_ho/bai_san_ho.tscn"
const DAI := "res://canh/thuy/dai_tuyen_thuy/dai_tuyen_thuy.tscn"
const COC := "res://ui/nhiem_vu/kich_coc.gd"
const SAN := [Vector3(0, 0, 4.6), 7.0]
const DAU := ["ThiTruong", "ThiQuat"]
const CAT_BAI := [BAI, ["BaNhatCa"]]
const MAT_SAU := []

const NGUOI := {
	"NvBaLao": {"ten": "Bà Lão Chờ Thuyền", "cd": "ba_gia", "anh": "ba_gia", "canh": DAI, "cho": Vector3(3.2, 0, -25.6), "huong": "trai", "tu": ["ba_nguoi", -1], "den": ["minh_co_nghe", -1],
		"loi": ["Cháu tôi đấu trận thứ ba. Bà đứng đây nhìn cho rõ."]},
}
const BAY := []

const NHIEM_VU := [
	{"ma": "nuoc_cuon", "ten": "Để mặc nước cuốn", "kn": 100, "tu_nhan": true, "tu_tra": true, "sang": [BAI, "duoi_nuoc"], "vang": BAI, "dua_toi": [BAI, "Tay"],
		"giao": {"canh": DAO, "ten": "bến Vân Đảo", "cho": Vector3(36, 0, -8.6)},
		"buoc": [
			{"loai": "nghe", "canh": BAI, "cho": Vector3(-38, 0, -4), "hud": "Thuyền lật giữa xoáy",
				"loi": [[TEN, "Năm chín tuổi, thuyền lật giữa xoáy nước ngoài Vân Đảo."], [TEN, "Người lớn ai cũng bơi ngược lại. Ai cũng đuối."], [TEN, "Mình bé quá, bơi không nổi. Nên mình để mặc nó."]]},
			{"loai": "kich", "canh": BAI, "cho": Vector3(-34, 0, -2), "hud": "Giữa xoáy nước", "kich": "res://ui/nhiem_vu/kich_xoay.gd", "r": 5.0, "khe": 20.0, "keo": ["thu_sinh", "ban_nu", "ngu_dan"],
				"nhac": "Thả tay cho nước cuốn ra rìa, trôi tới LỐI RA thì bấm L."},
			{"loai": "kich", "canh": BAI, "cho": Vector3(-34, 0, -2), "hud": "Tập chiêu 1", "kich": COC, "chieu": 0,
				"bo": [[Vector3(-1.0, 0, 0), Vector3(1.0, 0, 0)]],
				"nhac": "Mượn sức nước rồi trả lại. Bấm 1: Soi Bóng Nước, trúng cả hai cọc.", "sai": "Chưa đủ hai cọc. Đứng gần hơn rồi thử lại.", "dong": "Chiêu 1 trúng %d/%d cọc",
				"moi": {"bo": [[Vector3(-1.0, 0, 0)], [Vector3(1.0, 0, 0)]], "dem_tu": 1, "nhac": "Mượn sức nước rồi trả lại. Bấm 1: Rẽ Nước, mỗi cọc một nhát.", "sai": "Hụt rồi. Đứng gần hơn rồi thử lại.", "dong": "trúng %d/%d cọc"}},
			{"loai": "nghe", "canh": BAI, "hud": "Bên kia xoáy nước",
				"loi": [[TEN, "Nó quay mình mấy vòng, rồi thả mình ra ở phía bên kia. Không xây xát gì."], [TEN, "Cái gì càng mạnh thì càng dễ xoay."]]},
		]},
	{"ma": "doi_va_khat", "ten": "Người đòi, người khất", "ngan": "Đòi và khất", "kn": 250,
		"giao": {"canh": DAO, "nut": "VdBaLaoCho", "ten": "Bà Lão Chờ Thuyền", "cau": "Có tiếng ai cãi nhau vậy bà?",
			"loi": ["Bên Giữ Sổ Nợ với đám dân chài chứ ai. Ra tới giữa đảo rồi, sắp đánh nhau tới nơi.", "Con ra đứng giữa đi. Có con đứng đấy thì không ai đánh được ai đâu."]},
		"buoc": [
			{"loai": "kich", "canh": DAO, "giu": "Họ sắp đánh nhau rồi, chưa đi được.", "cho": Vector3(6, 0, 3), "hud": "Đứng giữa hai bên", "kich": "res://ui/nhiem_vu/kich_can_ngan.gd", "hinh": ["so_no", "ngu_dan"],
				"nhac": "Không cần đánh ai. Đứng vào giữa, đừng để họ chạm mặt nhau.",
				"cai": [[0, "Ba tháng! Ba tháng chưa trả một đồng!"], [1, "Cá có vào lưới đâu mà trả!"], [0, "Tháng trước cũng nói vậy!"], [1, "Thì tháng trước cá cũng không vào!"], [0, "Các chủ nhớ từng món đấy nhé!"], [1, "Nước đục thế kia, cá nào sống!"]]},
			{"loai": "noi", "hud": "Hỏi từng người", "nguoi": [
				{"canh": DAO, "nut": "VdGiuSoNo", "ten": "Người Giữ Sổ Nợ", "cau": "Cho em xem sổ với.",
					"loi": ["Đây. Trong sổ ghi mười hai nhà khất nợ, nhà nào cũng một lý do: nước đục, cá chết."], "hoi": [["Mười hai nhà nói dối giống nhau ạ?", ["...Ừ nhỉ. Để ta báo các chủ. Nợ thì hoãn đã."]], ["Vậy hoãn cho họ một tháng đi.", ["Một tháng. Tại cô xin đấy, chứ ta không mềm lòng đâu."]]]},
				{"canh": DAO, "nut": "VdThoThuyen", "ten": "Lão Thợ Thuyền", "cau": "Nước ngoài đảo đục thật ạ?",
					"loi": ["Đáy thuyền nào về đây cũng bám một lớp đen, cạo mãi không ra. Thuyền đi phía hồ sâu là nặng nhất."]}]},
		],
		"tra": {"canh": DAO, "nut": "VdBaLaoCho", "ten": "Bà Lão Chờ Thuyền", "cau": "Họ về hết rồi bà.",
			"loi": ["Con có đánh ai không?", [TEN, "Dạ không. Con đứng thôi."], "Hai mươi năm nay bà chưa thấy con đánh ai trước. Mà cũng chưa thấy con thua ai."]}},
	{"ma": "doi_no_ra_tay", "ten": "Đợi nó ra tay", "kn": 400, "cat": CAT_BAI,
		"giao": {"canh": BAI, "nut": "LinhChoiGac", "ten": "Lính Chòi Gác", "cau": "Anh gọi người của Băng Tâm Các ạ?",
			"loi": ["Cua đá chiếm hết bãi rồi, dân không dám xuống nhặt ốc. Mai cứng lắm, chém như gãi.", [TEN, "Vậy thì để nó đánh trước."], "...Cô nói gì cơ?"]},
		"buoc": [
			{"loai": "ha", "canh": BAI, "quai": ["cua_da"], "so": 5, "hud": "Hạ cua đá", "cho": Vector3(24, 0, 2), "lui": Vector3(34, 0, 2), "luat": {"kieu": "ne"}, "do": "Nước cuốn thì cứ để nó cuốn. Đứng dậy.",
				"nhac": "Đợi nó vung càng, bấm L lướt ra, rồi đánh ngay. Đánh trước thì chẳng ăn thua.",
				"tha": [["cua_da", Vector3(20, 0, 0)], ["cua_da", Vector3(22, 0, 5)], ["cua_da", Vector3(27, 0, -3)], ["cua_da", Vector3(18, 0, 4)], ["cua_da", Vector3(24, 0, 8)]]},
		],
		"tra": {"canh": BAI, "nut": "LinhChoiGac", "ten": "Lính Chòi Gác", "cau": "Bãi trống rồi anh.",
			"loi": ["Tôi nhìn từ trên này, cô đứng yên thì chúng nó lại tự lăn ra. Có phép à?", "À, bà lão ngồi đợi thuyền bên Vân Đảo hỏi thăm đường lên Đài đấy. Cô về đó thì giúp bà ấy một tay."]}},
	{"ma": "sang_dai", "ten": "Sang đài", "kn": 600,
		"giao": {"canh": DAO, "nut": "VdBaLaoCho", "ten": "Bà Lão Chờ Thuyền", "cau": "Bà muốn lên Đài ạ?",
			"loi": ["Cháu bà thi hôm nay! Mà đường đông quá, bà đi một mình sợ lạc.", [TEN, "Bà đi sau con. Con đi chậm thôi."], "Trông cháu hiền thế mà cũng đi thi à?"]},
		"buoc": [
			{"loai": "noi", "cat": [DAO, ["VdBaLaoCho"]], "di_theo": ["ba_gia"], "hud": "Đưa bà lão lên Đài", "nguoi": [
				{"canh": DAI, "nut": "BaHoiDuong", "ten": "Bà Lão Bán Rau", "cau": "Bà ơi, hai bà đi cùng cho vui nhé.",
					"loi": ["Ôi, bà bạn! Cũng đi xem cháu à? Lại đây, chỗ này nhìn rõ lắm!", "Con bé này ngoan ghê, đi với người già mà không giục câu nào."]},
				{"canh": DAI, "nut": "TramUyen", "ten": "Trầm Uyên", "cau": "Con chào đoàn trưởng.",
					"loi": ["Học trò của Mạc Hải Đường. Nghe nói con chưa ra tay trước bao giờ.", "Có lúc không ra tay trước thì người khác chết đấy, con ạ."], "hoi": [["Vậy lúc ấy con sẽ biết ạ?", ["...Ta cũng mong là biết. Ra ghi danh đi."]], ["(im lặng cúi chào)", ["Ừ. Người ít nói thì ta quý."]]]}]},
		],
		"tra": {"canh": DAI, "nut": "MacHaiDuong", "ten": "Mạc Hải Đường", "cau": "Sư phụ, con tới muộn.",
			"loi": ["Đưa bà lão đi đường xa mà. Ta nhìn thấy từ lúc con lên cầu.", "Lên đài cứ đứng như ngồi giữa xoáy nước ấy. Ai nóng ruột trước thì người đó thua."]}},
	{"ma": "ba_nguoi", "ten": "Ba người nóng ruột", "ngan": "Nóng ruột", "kn": 1200, "cat": [DAI, DAU],
		"giao": {"canh": DAI, "nut": "DanhTrong", "ten": "Người Đánh Trống", "cau": "Tới lượt con ạ?",
			"loi": ["Tới. Năm ngoái cô với người ta đứng nhìn nhau hết nửa nén nhang, khán đài ngủ gật cả loạt.", "Năm nay ta xếp cho cô toàn người nóng tính. Khỏi lo."]},
		"buoc": [
			{"loai": "ha", "canh": DAI, "quai": ["nv_dau_si"], "so": 1, "dau": true, "san": SAN, "luat": {"kieu": "ne"}, "hud": "Trận 1: Võ sĩ vùng cao", "cho": Vector3(4.4, 0, 5), "lui": Vector3(-4, 0, 5),
				"nhac": "Hắn vung tay thì bấm L né, né xong đánh ngay.", "tha": [["nv_dau_si", Vector3(4.4, 0, 5)]]},
			{"loai": "ha", "canh": DAI, "quai": ["nv_truong"], "so": 1, "dau": true, "san": SAN, "luat": {"kieu": "ne"}, "hud": "Trận 2: Đệ tử Bích Thủy", "cho": Vector3(4.4, 0, 5), "lui": Vector3(-4, 0, 5),
				"nhac": "Đòn bay từ xa tới. Lướt qua nó mà lại gần.", "tha": [["nv_truong", Vector3(4.4, 0, 5)]]},
			{"loai": "ha", "canh": DAI, "quai": ["nv_quat"], "so": 1, "dau": true, "san": SAN, "luat": {"kieu": "ne"}, "hud": "Trận 3: Cháu của bà lão", "cho": Vector3(4.4, 0, 5), "lui": Vector3(-4, 0, 5),
				"nhac": "Cháu của bà lão đây mà. Nhẹ tay thôi.", "tha": [["nv_quat", Vector3(4.4, 0, 5)]], "nua": [["Cháu Của Bà Lão", "Đánh đi chứ! Sao cô cứ đứng đấy cười?"], [TEN, "Tôi đang đợi anh mà."]]},
		],
		"tra": {"canh": DAI, "nut": "DanhTrong", "ten": "Người Đánh Trống", "cau": "Xong rồi ạ.",
			"loi": ["Bà lão vỗ tay cho cả hai bên luôn kìa.", "Khoan, đừng xuống vội. Mặt nước làm sao thế kia..."]}},
	{"ma": "hai_nguoi_dung_yen", "ten": "Hắn cũng đứng yên", "ngan": "Đứng yên", "kn": 1200, "tu_tra": true, "giu": "Bà lão còn trên cầu. Mình không đi được.", "cat": [DAI, DAU],
		"giao": {"canh": DAI, "nut": "ChoLuotQuat", "ten": "Cô Gái Chờ Lượt", "cau": "Sư tỷ đưa mọi người lùi ra đi.",
			"loi": ["Hắc Vực trồi lên rồi! Sư muội là người đứng gần nhất đấy!", "Đừng đợi nữa, chạy đi!", [TEN, "Em không chạy được. Sau lưng em là bà lão."]]},
		"buoc": [
			{"loai": "ha", "canh": DAI, "quai": ["yeu_ngu"], "so": 4, "hud": "Đánh yêu ngư lên sân", "cho": Vector3(0, 0, 5), "lui": Vector3(0, 0, 21), "do": "Cứ để nó cuốn, rồi đứng dậy.", "luat": {"kieu": "ne"}, "nhac": "Chúng nóng ruột lắm. Né rồi trả.",
				"tha": [["yeu_ngu", Vector3(-5, 0, 3)], ["yeu_ngu", Vector3(5, 0, 3)], ["yeu_ngu", Vector3(-4, 0, 8)], ["yeu_ngu", Vector3(4, 0, 8)]]},
			{"loai": "kich", "canh": DAI, "kn": 4450, "cho": Vector3(0, 0, 5), "lui": Vector3(0, 0, 21), "hud": "Hắn cũng đứng yên", "kich": "res://ui/nhiem_vu/kich_tran_thua.gd",
				"trum": "nv_thuy_ma", "doi_danh": true, "nhac": "Hắn bị trả đòn ba lần rồi thì đứng yên, nhìn bạn. Hắn không đánh nữa.", "noi": ["Thì ra ngươi chỉ biết đợi.", "Ta cũng biết đợi.", "Ra tay trước là thua. Ngươi biết mà."]},
			{"loai": "nghe", "canh": DAI, "hud": "Lần đầu ra tay trước",
				"loi": [[TEN, "Hắn đứng yên. Mình cũng đứng yên. Không ai xoay được ai."], [TEN, "Rồi mình ra tay trước, lần đầu trong đời. Dở tệ."], [TEN, "Có người bước qua đầu mình. Áo xanh, tay cầm trượng rồng."]]},
		]},
	{"ma": "minh_co_nghe", "ten": "Chỉ mình cô nghe", "kn": 2500, "tu_nhan": true, "cat": [DAI, DAU],
		"giao": {"canh": DAI, "ten": "sân đấu", "cho": Vector3(0, 0, 18)},
		"buoc": [
			{"loai": "kich", "canh": DAI, "cat": [DAI, DAU + ["TramUyen"]], "cho": Vector3(0, 0, 5), "dung": Vector3(3.6, 0, 6.6), "hud": "Câu cuối cùng", "kich": "res://ui/nhiem_vu/kich_canh.gd",
				"vai": {"ma": ["nv_thuy_ma", Vector3(1.6, 0, 0), false], "uyen": ["nv_tram_uyen", Vector3(-2.2, 0, 0), true]},
				"dien": [["nhat", "ma", "uyen", true], ["noi", "uyen", "Đủ rồi.", 1.0], ["nuoc", "ma"], ["nhat", "uyen", "ma", true, true], ["no", "ma", Color(0.5, 0.85, 1.0), 2.2], ["rung", 0.6], ["lam", "ma", "nam"], ["cho", 0.8], ["bao", "Bạn nằm cách hắn đúng một sải tay.", 2.2], ["noi", "ma", "Ha... thì ra...", 1.6], ["noi", "ma", "...ông cũng uống.", 2.4], ["ho", ["THẮNG RỒI!", "Đốt pháo lên!", "Đoàn trưởng muôn năm!"]], ["bao", "Pháo nổ. Không ai khác nghe thấy câu ấy.", 2.4], ["quay", "uyen", true], ["noi", "uyen", "Hắn nói gì, con có nghe không?", 2.0], ["bam", KEY_J, "J để lắc đầu", "...Dạ không."]]},
			{"loai": "ha", "canh": DAI, "quai": ["yeu_ngu", "nv_ma_cung"], "so": 5, "hud": "Dọn bọn còn sót", "cho": Vector3(0, 0, -28.5), "lui": Vector3(0, 0, -21), "do": "Bà lão còn đợi. Đứng dậy.", "luat": {"kieu": "ne"}, "nhac": "Chúng chặn đường ra cổng bắc. Né rồi trả.",
				"tha": [["yeu_ngu", Vector3(-2.5, 0, -28)], ["yeu_ngu", Vector3(2.5, 0, -28)], ["nv_ma_cung", Vector3(0, 0, -31)], ["yeu_ngu", Vector3(-4, 0, -30.5)], ["nv_ma_cung", Vector3(4, 0, -30.5)]]},
			{"loai": "kich", "canh": DAI, "giu": "Bà lão còn ở trong.", "cho": Vector3(0, 0, 16), "lui": Vector3(0, 0, 19), "cong": Vector3(0, 0, -34.4), "hud": "Đưa bà lão ra bến", "kich": "res://ui/nhiem_vu/kich_dua_dan.gd", "do": "Bà lão nắm tay bạn kéo dậy.",
				"bao": "Đón hai bà cháu, đưa ra cổng bắc.", "hud_don": "Đón bà lão", "hud_dan": "Đưa ra cổng bắc", "vao": "Cảm ơn cháu!", "dan": [["ba_gia", Vector3(-4, 0, 21)], ["de_tu_quat", Vector3(4, 0, 22)]], "dot": [],
				"theo": ["Bà theo đây!", "Tôi đi được, để tôi dìu bà."], "keu": ["Cháu ơi!", "Bà đâu rồi?"]},
		],
		"tra": {"canh": DAO, "nut": "VdBaLaoCho", "ten": "Bà Lão Chờ Thuyền", "cau": "Bà về tới đây là yên rồi.",
			"loi": ["Mình thắng rồi mà sao mặt cháu trắng bệch thế?", [TEN, "Cháu nghe thấy một câu. Cháu không biết có nên nói không."], "Nói ra thì ai đau?", [TEN, "...Cả thành phố, bà ạ."]]}},
	{"ma": "ao_nuoc", "ten": "Áo nước", "kn": 4250, "tu_nhan": true, "tu_tra": true, "sang": [DAO, "dem"], "vang": DAO,
		"giao": {"canh": DAO, "ten": "giữa đảo", "cho": Vector3(8, 0, 4)},
		"buoc": [
			{"loai": "xem", "hud": "Ngồi nghe nước", "vat": [
				{"canh": DAO, "nut": "NvNgoi", "cho": Vector3(8, 0, 8), "hinh": "luoi", "luoi": "res://canh/thuy/van_dao/chieu_tra.obj", "bang": "res://canh/thuy/van_dao/bang_mau.png", "chu": "E  Ngồi xuống", "o_lai": true, "xa_them": 0.6,
					"loi": [[TEN, "Từ đây nghe được tiếng xoáy nước."], [TEN, "Nếu nói: không ai tin, hoặc ai cũng tin. Cái nào tệ hơn?"]]}]},
			{"loai": "kich", "canh": DAO, "cho": Vector3(8, 0, 3), "hud": "Tập chiêu 2", "kich": COC, "gong": 10.0, "mac": true,
				"bo": [[Vector3(-1.3, 0, 0), Vector3(1.3, 0, 0)]],
				"nhac": "Bấm 2: Vũ Y Nước. Nước khoác lên người thành áo, rồi bấm J đánh trúng cả hai cọc.", "nhac_gong": "Áo nước lên rồi. Giờ đánh cọc đi.", "sai": "Áo nước tan rồi. Bấm 2 lại.", "dong": "Mặc áo nước đánh %d/%d cọc",
				"moi": {"hud": "Tập chiêu 5", "chieu": 4, "mac": false, "gong": 6.0, "nhac": "Bấm 5: Áo Sương. Sương khoác lên người thành áo, rồi bấm J đánh trúng cả hai cọc.", "nhac_gong": "Áo sương lên rồi. Giờ đánh cọc đi.", "sai": "Áo sương tan rồi. Bấm 5 lại.", "dong": "Mặc áo sương đánh %d/%d cọc"}},
			{"loai": "nghe", "canh": DAO, "hud": "Quyết định",
				"loi": [[TEN, "Sức của người khác, mình mượn xong là trả ngay."], [TEN, "Còn người ta mượn mà không trả thì gọi là gì?"], [TEN, "Mai mình xin Trầm đoàn trưởng chỉ cho một chiêu. Mượn thử một lần là biết."]]},
		]},
]
