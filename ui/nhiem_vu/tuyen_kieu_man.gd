extends RefCounted
## Tuyến nhiệm vụ cấp 1-5 của Kiều Mãn (Rìu nữ). Sườn: docs/nhiem_vu/so_bo_19_nguoi.md; cốt truyện: docs/truyen_nhan_vat/vung_tho.md.

const TEN := "Kiều Mãn"
const DONG := "res://canh/tho/dong_co/dong_co.tscn"
const CAO := "res://canh/tho/cao_nguyen_gio/cao_nguyen_gio.tscn"
const PHO := "res://canh/tho/pho_bac_thang/pho_bac_thang.tscn"
const DAI := "res://canh/tho/dai_tuyen_tho/dai_tuyen_tho.tscn"
const COC := "res://ui/nhiem_vu/kich_coc.gd"
const DUNG_LUC := "res://ui/nhiem_vu/kich_dung_luc.gd"
const MAT_SAU := [["het_dat", DAI, ["LinhCuTho", "TanHoai"]]]

const NGUOI := {}
const BAY := []
const ROM := {"hinh": "luoi", "luoi": "res://canh/tho/dong_co/dong_rom.obj", "bang": "res://canh/tho/dong_co/bang_mau.png", "to": 0.55}

const NHIEM_VU := [
	{"ma": "day_bo", "ten": "Đẩy nhau với bò", "kn": 100, "tu_nhan": true, "tu_tra": true, "sang": [DONG, "hoi_tuong"], "vang": DONG,
		"giao": {"canh": DONG, "ten": "bãi cỏ", "cho": Vector3(36, 0, 2)},
		"buoc": [
			{"loai": "nghe", "canh": DONG, "cho": Vector3(36, 0, 2), "hud": "Chín tuổi, giữa đàn bò",
				"loi": [["Ông Chăn Bò", "Con bé kia! Ra khỏi chỗ đó, chúng nó đang húc nhau!"], [TEN, "Không phải húc bằng sừng đâu ông! Con nào trượt chân trước thì con đó thua!"], [TEN, "Để cháu thử!"]]},
			{"loai": "kich", "canh": DONG, "cho": Vector3(36, 0, 2), "hud": "Đẩy nhau với bò", "kich": DUNG_LUC, "do_vat": "bo", "dong": "Đứng vững %d/%d", "truot": "Ngã lăn quay!",
				"nhac": "Bò lao tới, vòng trắng khép dần. Vòng trắng chạm vòng vàng thì bấm J mà xuống chân.",
				"luot": [{"tu": Vector3(9, 0, 0), "lau": 2.2, "to": 0.55, "chu": "Chín tuổi: đẩy được bê!"}, {"tu": Vector3(-9, 0, 1), "lau": 2.0, "to": 0.55, "chu": "Bê nữa này!"},
					{"tu": Vector3(10, 0, -1), "lau": 1.7, "to": 0.8, "chu": "Mười hai tuổi: bò cái!"}, {"tu": Vector3(-10, 0, 0), "lau": 1.5, "to": 0.8, "chu": "Không trượt tí nào!"},
					{"tu": Vector3(11, 0, 0), "lau": 1.35, "to": 1.2, "chu": "Mười sáu tuổi: BÒ MỘNG!"}]},
			{"loai": "kich", "canh": DONG, "cho": Vector3(36, 0, 2), "hud": "Tập chiêu 1", "kich": COC, "chieu": 0,
				"bo": [[Vector3(-1.0, 0, 0), Vector3(1.0, 0, 0)]],
				"nhac": "Sức đi từ đất lên chân, qua lưng rồi mới ra tay. Bấm 1: Múa Rìu, trúng cả hai cọc.", "sai": "Chưa đủ hai cọc. Đứng gần hơn rồi thử lại.", "dong": "Chiêu 1 trúng %d/%d cọc",
				"moi": {"bo": [[Vector3(-1.0, 0, 0)], [Vector3(1.0, 0, 0)]], "dem_tu": 1, "nhac": "Sức đi từ đất lên chân, qua lưng rồi mới ra tay. Bấm 1: Bổ Núi, mỗi cọc một nhát.", "sai": "Hụt rồi. Đứng gần hơn rồi thử lại.", "dong": "trúng %d/%d cọc"}},
			{"loai": "nghe", "canh": DONG, "hud": "Ba mùa hội vật",
				"loi": [["Ông Chăn Bò", "Hội vật mùa gặt, cháu thắng ba năm liền rồi. Cây rìu đồng này là của cháu."], [TEN, "Có kèm đồ ăn không ông?"]]},
		]},
	{"ma": "don_chuong", "ten": "Dọn chuồng trước khi đi", "ngan": "Dọn chuồng", "kn": 250,
		"giao": {"canh": DONG, "nut": "OngChanBo", "ten": "Ông Chăn Bò", "cau": "Ông ơi, cháu đi thi Đài Tuyển Người đây!",
			"loi": ["Đi thì đi. Nhưng dọn chuồng xong hẵng đi.", "Rơm cũ còn ba đống ngoài bãi. Rồi chào người ta một tiếng cho phải phép."]},
		"buoc": [
			{"loai": "xem", "hud": "Dọn rơm cũ", "vat": [
				{"canh": DONG, "nut": "NvRom1", "cho": Vector3(-20, 0, 6), "hinh": "luoi", "luoi": ROM.luoi, "bang": ROM.bang, "to": 0.55, "chu": "E  Vác rơm", "xa_them": 0.8, "loi": [[TEN, "Một đống. Nhẹ hều!"]]},
				{"canh": DONG, "nut": "NvRom2", "cho": Vector3(-10, 0, 17), "hinh": "luoi", "luoi": ROM.luoi, "bang": ROM.bang, "to": 0.55, "chu": "E  Vác rơm", "xa_them": 0.8, "loi": [[TEN, "Hai đống. Ơ, có quả trứng gà trong này. Của mình rồi."]]},
				{"canh": DONG, "nut": "NvRom3", "cho": Vector3(-2, 0, 8), "hinh": "luoi", "luoi": ROM.luoi, "bang": ROM.bang, "to": 0.55, "chu": "E  Vác rơm", "xa_them": 0.8, "loi": [[TEN, "Ba đống. Xong! Đi được chưa ta?"]]}]},
			{"loai": "noi", "hud": "Chào mọi người", "nguoi": [
				{"canh": DONG, "nut": "BeLuaBe", "ten": "Bé Lùa Bê", "cau": "Chị đi đây, trông bê cho kỹ nhé.",
					"loi": ["Chị đi thi thật ạ? Chị đừng xông vào đánh nhầm người ta nữa nha."],
					"hoi": [["Chị xông nhầm bao giờ?", ["Hôm qua. Hôm kia. Với cả ông bán muối nữa."]], ["Nhầm thì chị xin lỗi.", ["Ông bán muối bảo xin lỗi mà vẫn còn đau lưng."]]]},
				{"canh": DONG, "nut": "LinhGiuCau", "ten": "Lính Giữ Cầu", "cau": "Anh lính ơi, em qua cầu nhé!",
					"loi": ["Khoan. Từ sáng tới giờ sói với bò hoang cứ nhè cái cầu mà lao sang.", "Tôi có một mình, giữ không xuể. Cô khỏe, đứng giúp tôi một lúc được không?"]}]},
		],
		"tra": {"canh": DONG, "nut": "OngChanBo", "ten": "Ông Chăn Bò", "cau": "Cháu dọn xong rồi, chào xong rồi!",
			"loi": ["Bánh kê đây, sáu cái. Đi đường ăn dần.", [TEN, "(đã ăn hết ba cái)"], "...Ông gói thêm vậy."]}},
	{"ma": "ben_kia_cau", "ten": "Bên kia cầu", "kn": 500,
		"giao": {"canh": DONG, "nut": "LinhGiuCau", "ten": "Lính Giữ Cầu", "cau": "Em tới giữ cầu đây.",
			"loi": ["Tốt quá! Cô đứng ngay giữa cầu, đừng để con nào lọt sang chuồng bò.", "Chúng nó đông thì cũng chỉ qua được từng con một thôi."]},
		"buoc": [
			{"loai": "kich", "canh": DONG, "cho": Vector3(19, 0, 0), "lui": Vector3(27, 0, 0), "hud": "Giữ cầu", "kich": "res://ui/nhiem_vu/kich_giu_vong.gd", "r": 4.0, "do": "Chân còn đây, đất còn đây. Đứng dậy!",
				"dong": "Giữ cầu", "nhac": "Đứng giữa cầu. Ra khỏi vòng lâu quá là chúng tràn qua.", "ket": "Không con nào qua được!",
				"loi_dot": ["Sói từ bờ tây!", "Hai bên cùng tới!", "Bò hoang! Xuống chân đi!"],
				"dot": [[["soi_co", Vector3(-10, 0, -1)], ["soi_co", Vector3(-10, 0, 2)]], [["soi_co", Vector3(-10, 0, 0)], ["soi_co", Vector3(10, 0, 0)], ["soi_co", Vector3(10, 0, 3)]], [["bo_hoang", Vector3(-11, 0, 0)], ["soi_co", Vector3(10, 0, 0)], ["bo_hoang", Vector3(11, 0, 3)]]]},
		],
		"tra": {"canh": DONG, "nut": "LinhGiuCau", "ten": "Lính Giữ Cầu", "cau": "Chúng nó chịu thua rồi.",
			"loi": ["Cô đứng đấy như cái cột cầu ấy. Có con húc thẳng vào mà cô chỉ nhích có nửa bước.", "Đài ở cuối đường, qua Cao Nguyên Gió rồi Thạch Sơn Phái. Đi cẩn thận... mà thôi, bọn sói mới phải cẩn thận."]}},
	{"ma": "xong_nham", "ten": "Xông nhầm", "kn": 600,
		"giao": {"canh": CAO, "nut": "DeTuGacTay", "ten": "Đệ Tử Gác Cổng", "cau": "Có tiếng ai kêu ở trong kia kìa!",
			"loi": ["Kêu gì đâu? À, chắc chỗ Thợ Căng Dây...", [TEN, "Có người bị bắt nạt! Để tôi!"], "Khoan đã, chị ơi! Không phải...!"]},
		"buoc": [
			{"loai": "kich", "canh": CAO, "cho": Vector3(14, 0, 10), "dung": Vector3(8.5, 0, 10), "hud": "Can hai người giằng co", "kich": "res://ui/nhiem_vu/kich_canh.gd",
				"vai": {"a": ["de_tu_dan_nam", Vector3(-1.7, 0, 0), true], "b": ["phu_ganh", Vector3(1.7, 0, 0), false]},
				"dien": [["noi", "a", "Kéo! Kéo mạnh vào!", 1.4], ["noi", "b", "Đứt tay tôi bây giờ!", 1.4], ["noi", "a", "Không được buông!", 1.2], ["bam", KEY_J, "J để nhảy vào can", "DỪNG TAY LẠI!"], ["rung", 0.5], ["bui", "a"], ["bui", "b"], ["di", "a", Vector3(-3.4, 0, 0), 0.25], ["di", "b", Vector3(3.6, 0, 0), 0.25],
					["chu", Vector3(0, 1.2, 0), "Phựt!"], ["cho", 1.2], ["noi", "a", "...Sợi dây đàn.", 1.6], ["noi", "b", "Căng từ sáng tới giờ.", 1.8]]},
			{"loai": "noi", "hud": "Xin lỗi người ta", "nguoi": [
				{"canh": CAO, "nut": "ThoDayDan", "ten": "Thợ Căng Dây", "cau": "Cháu... tưởng họ đánh nhau.",
					"loi": ["Dây đàn dài mười hai thước, phải hai người kéo mới thẳng. Cô vừa làm đứt sợi thứ bảy."],
					"hoi": [["Để cháu kéo đền!", ["...Một mình cô kéo được à? Trời đất, thẳng băng. Thôi, coi như ta lời."]], ["Cháu xin lỗi ạ.", ["Xin lỗi thì kéo giùm sợi khác đi. ...Trời đất, khỏe thế. Thôi, hòa nhé."]]]},
				{"canh": DAI, "nut": "TanHoai", "ten": "Tần Hoài", "cau": "Bác là thầy của mấy người căng dây ạ?",
					"loi": ["Cô là người vừa kéo thẳng sợi dây một mình phải không? Trạm trên núi gảy báo xuống rồi.", "Tin đi nhanh hơn chân cô đấy. Cả vùng này đều biết cô xông nhầm rồi."]}]},
		],
		"tra": {"canh": DAI, "nut": "LucSonHa", "ten": "Lục Sơn Hà", "cau": "Cháu muốn thi!",
			"loi": ["Đứng xuống ta xem.", [TEN, "(đứng xuống)"], "...Ai dạy ngươi?", [TEN, "Mấy con bò ạ."], "Dạy được lắm. Ra sân đi."]}},
	{"ma": "khong_ai_xo", "ten": "Không ai xô nổi", "kn": 1400,
		"giao": {"canh": DAI, "nut": "LinhGiaTrong", "ten": "Lính Đánh Trống", "cau": "Cháu tới lượt chưa bác?",
			"loi": ["Tới. Luật năm nay: vẽ một vòng giữa sân, ra khỏi vòng là thua.", "Nghe nói luật này đặt ra để khó cho người ta. Nhìn cô thì ta thấy hơi lo cho người ta thật."]},
		"buoc": [
			{"loai": "ha", "canh": DAI, "quai": ["nv_dau_si"], "so": 1, "dau": true, "luat": {"kieu": "vong", "cho": Vector3(3, 0, 4), "r": 4.6}, "hud": "Trận 1: Võ sĩ hẻm núi", "cho": Vector3(6.6, 0, 4), "lui": Vector3(0.6, 0, 4),
				"nhac": "Đừng ra khỏi vòng quá một giây!", "tha": [["nv_dau_si", Vector3(6.6, 0, 4)]]},
			{"loai": "ha", "canh": DAI, "quai": ["nv_dan"], "so": 1, "dau": true, "luat": {"kieu": "vong", "cho": Vector3(3, 0, 4), "r": 4.3}, "hud": "Trận 2: Đệ tử Thiên Âm", "cho": Vector3(6.4, 0, 4), "lui": Vector3(0.6, 0, 4),
				"nhac": "Vòng hẹp hơn một chút. Hắn đánh từ xa, đợi hắn lại gần.", "tha": [["nv_dan", Vector3(6.4, 0, 4)]]},
			{"loai": "ha", "canh": DAI, "quai": ["nv_riu"], "so": 1, "dau": true, "luat": {"kieu": "vong", "cho": Vector3(3, 0, 4), "r": 4.0}, "hud": "Trận 3: Thí sinh Rìu", "cho": Vector3(6.2, 0, 4), "lui": Vector3(0.6, 0, 4),
				"nhac": "Vòng hẹp nhất.", "tha": [["nv_riu", Vector3(6.2, 0, 4)]], "nua": [["Thí Sinh Thạch Sơn Phái", "Cô ta mọc rễ à? Sao xô mãi không nhúc nhích?"]]},
		],
		"tra": {"canh": DAI, "nut": "LinhGiaTrong", "ten": "Lính Đánh Trống", "cau": "Bác ơi, thắng rồi thì có cơm không?",
			"loi": ["Có. Bếp sau lầu, bảo ta cho gấp đôi.", "Khoan... Lính Giữ Đài lên sân làm gì thế kia? Đã đến lượt anh ta đâu?"]}},
	{"ma": "het_dat", "ten": "Không còn đất để đứng", "ngan": "Hết đất để đứng", "kn": 1200, "tu_tra": true, "giu": "Người ta đang bị bắt nạt kìa! Lần này không nhầm đâu!", "cat": [DAI, ["LinhCuTho", "TanHoai"]],
		"giao": {"canh": DAI, "nut": "LinhSanD", "ten": "Lính Giữ Sân", "cau": "Hắn làm gì thầy đàn vậy?",
			"loi": ["Hắn đánh gãy tay đoàn trưởng rồi! Đừng lên, cô không phải người của phái, chuyện này...", [TEN, "Thì sao? Cứ thấy bắt nạt người ta là tôi vào!"]]},
		"buoc": [
			{"loai": "kich", "canh": DAI, "kn": 4450, "cho": Vector3(3, 0, 4), "lui": Vector3(-8, 0, 14), "hud": "Chặn kẻ cầm chùy", "kich": "res://ui/nhiem_vu/kich_tran_thua.gd",
				"trum": "nv_trinh_khue", "vo_san": 5.6, "phu": [["nv_tan_hoai", Vector3(6.4, 0, -1.8), false, "quy"]],
				"nhac": "Hắn không xô. Hắn đập nát chỗ bạn đứng! Ô nào đỏ lên thì chạy khỏi ô ấy.",
				"noi": ["Không ai xô nổi ngươi à?", "Vậy thì ta không xô.", "Hết đất rồi."]},
			{"loai": "nghe", "canh": DAI, "hud": "Dưới sàn vỡ",
				"loi": [[TEN, "Mình có trượt chân đâu..."], [TEN, "Hết đất thì đứng vào đâu được?"], ["Lính Giữ Sân", "Hắn kéo thầy Tần Hoài qua khe tường rồi. Đoàn trưởng cho đóng cổng."]]},
		]},
	{"ma": "do_nguoi", "ten": "Đỡ người xuống tường", "ngan": "Đỡ người", "kn": 2500,
		"giao": {"canh": DAI, "nut": "LinhCongNam", "ten": "Lính Gác Đường", "cau": "Người ta kẹt hết trong kia kìa!",
			"loi": ["Hắc Vực leo tường vào rồi! Khán đài còn mấy người già trẻ con chưa ra được.", "Cô khỏe, cô vào đỡ họ ra cổng nam giùm tôi!"]},
		"buoc": [
			{"loai": "kich", "canh": DAI, "giu": "Còn người kẹt trong sân.", "cho": Vector3(3, 0, 18), "lui": Vector3(3, 0, 24), "cong": Vector3(3, 0, 31.4), "hud": "Đỡ khán giả ra cổng", "kich": "res://ui/nhiem_vu/kich_dua_dan.gd", "do": "Bà cụ kéo tay bạn dậy.",
				"bao": "Lại gần thì họ theo bạn. Dẫn họ ra cổng nam.", "hud_don": "Đón khán giả", "hud_dan": "Dẫn ra cổng nam", "vao": "Ra rồi!",
				"dan": [["ba_gia", Vector3(-14, 0, 16)], ["tre_con", Vector3(-10, 0, 20)], ["thu_sinh", Vector3(16, 0, 16)], ["tieu_thu", Vector3(20, 0, 18)], ["ban_nam", Vector3(8, 0, 20)]],
				"dot": [[2, [["nv_ma_cung", Vector3(-6, 0, 0)], ["nv_ma_cung", Vector3(6, 0, 0)]]], [5, [["nv_ma_cung", Vector3(-7, 0, 0)], ["nv_ma_cung", Vector3(7, 0, -1)], ["nv_ma_cung", Vector3(3, 0, -3)]]]],
				"theo": ["Bám vào cô ấy!", "Cảm ơn con!", "Em theo chị!"], "keu": ["Cứu tôi với!", "Chân tôi đau quá!", "Mẹ ơi!"]},
			{"loai": "ha", "canh": PHO, "quai": ["nv_ma_cung"], "so": 4, "hud": "Chặn bọn đuổi theo", "cho": Vector3(0, 0, 22), "lui": Vector3(0, 0, 31), "do": "Người ta còn trông vào mình. Đứng dậy!",
				"nhac": "Mấy tên đuổi theo xuống tận phố. Đứng chắn đường, đừng cho qua!",
				"tha": [["nv_ma_cung", Vector3(-4, 0, 18)], ["nv_ma_cung", Vector3(4, 0, 18)], ["nv_ma_cung", Vector3(-8, 0, 20)], ["nv_ma_cung", Vector3(9, 0, 20)]]},
		],
		"tra": {"canh": PHO, "nut": "LinhCongDa", "ten": "Lính Gác Cổng Đá", "cau": "Ai cũng xuống tới nơi chưa?",
			"loi": ["Đủ cả. Bà cụ bảo cô vác bà với hai bọc đồ mà vẫn chạy.", [TEN, "Thầy đàn thì chưa về."], "...Không phải lỗi của cô. Về nhà một chuyến đi."]}},
	{"ma": "lui_mot_buoc", "ten": "Lùi một bước", "kn": 4250, "tu_nhan": true, "tu_tra": true, "sang": [DONG, "hung"], "vang": DONG, "tru": ["OngChanBo", "BeLuaBe"],
		"giao": {"canh": DONG, "ten": "bãi cỏ", "cho": Vector3(36, 0, 2)},
		"buoc": [
			{"loai": "noi", "hud": "Hỏi Ông Chăn Bò", "nguoi": [{"canh": DONG, "nut": "OngChanBo", "ten": "Ông Chăn Bò", "cau": "Ông ơi, cháu thua rồi.",
				"loi": ["Ngã à?", [TEN, "Cháu không trượt chân. Đất vỡ mất."], "Con đầu đàn nhà mình, cháu thấy nó thắng bao nhiêu trận rồi. Có thấy nó lùi bao giờ chưa?"],
				"hoi": [["Chưa ạ.", ["Nhìn lại đi. Nó lùi suốt. Lùi một bước cho con kia hụt chân."]], ["...Có ạ.", ["Đấy. Lùi rồi vẫn đứng, thế mới là đứng vững."]]],
				"het": ["Ra bãi đi. Nó đang đợi cháu đấy."]}]},
			{"loai": "kich", "canh": DONG, "cho": Vector3(36, 0, 2), "hud": "Lùi một bước", "kich": DUNG_LUC, "do_vat": "bo", "lui_buoc": true, "dong": "Lùi mà vẫn đứng %d/%d", "truot": "Muộn rồi!",
				"nhac": "Vẫn bấm J đúng lúc, nhưng lần này chân bạn lùi một bước cho nó hụt đà.",
				"luot": [{"tu": Vector3(10, 0, 0), "lau": 1.5, "to": 1.2, "chu": "Lùi... mà vẫn đứng!"}, {"tu": Vector3(-10, 0, 0), "lau": 1.3, "to": 1.2, "chu": "Nó hụt chân kìa!"}, {"tu": Vector3(11, 0, 0), "lau": 1.15, "to": 1.2, "chu": "Đứng vững rồi!"}]},
			{"loai": "kich", "canh": DONG, "cho": Vector3(36, 0, 2), "hud": "Tập chiêu 2", "kich": COC, "gong": 8.0,
				"bo": [[Vector3(-1.2, 0, 0), Vector3(1.2, 0, 0), Vector3(0, 0, -1.3)]],
				"nhac": "Bấm 2: Kim Ngưu Giáp. Khoác giáp vàng xong thì đánh trúng cả ba cọc trước khi giáp tan.", "nhac_gong": "Giáp vàng lên rồi! Xông vào đi.", "sai": "Giáp tan mất rồi. Bấm 2 lại.", "dong": "Khoác giáp đánh %d/%d cọc",
				"moi": {"nhac": "Bấm 2: Gầm Đất. Gầm xong có khiên đá che người, trong tám giây đánh trúng cả ba cọc.", "nhac_gong": "Khiên lên rồi! Xông vào đi.", "sai": "Khiên tan mất rồi. Bấm 2 lại.", "dong": "Có khiên đánh %d/%d cọc"}},
			{"loai": "nghe", "canh": DONG, "hud": "Ngồi giữa bãi cỏ",
				"loi": [[TEN, "Lùi một bước mà vẫn đứng. Hóa ra dễ thế."], [TEN, "Thầy đàn chắc đang đói. Bọn chúng có cho ăn không nhỉ?"], [TEN, "Mai mình quay lại Đài. Lần này hỏi cho rõ rồi mới xông vào."]]},
		]},
]
