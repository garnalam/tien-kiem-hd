extends RefCounted
## Tuyến nhiệm vụ cấp 1-5 của Thanh Nha (Cung nữ). Sườn: docs/nhiem_vu/so_bo_19_nguoi.md; cốt truyện: docs/truyen_nhan_vat/vung_moc.md. Cách viết một nhiệm vụ: đầu tệp nhiem_vu.gd.

const TEN := "Thanh Nha"
const VACH := "res://canh/moc/vach_day_leo/vach_day_leo.tscn"
const VACH_BANG := "res://canh/moc/vach_day_leo/bang_mau.png"
const TRUC_BANG := "res://canh/moc/rung_truc_xanh/bang_mau.png"
const CONG := "res://canh/moc/cong_chinh/cong_chinh.tscn"
const DAI := "res://canh/moc/dai_tuyen_moc/dai_tuyen_moc.tscn"
const THU := "res://canh/moc/thu_oc/thu_oc.tscn"
const COC := "res://ui/nhiem_vu/kich_coc.gd"
const SAN := [Vector3(0, 0, 3.5), 7.0]
const DAU := ["DauConNam", "DauConNu", "CungThu"]
const MAT_SAU := [["ai_cung_chao", DAI, ["CoBach", "PhongCuuNuong"]]]

const NGUOI := {
	"NvTrinhSat": {"ten": "Trinh Sát Truy Phong", "cd": "cung_thu", "anh": "cung_thu", "canh": VACH, "cho": Vector3(3, 0, -2.6), "huong": "trai",
		"tu": ["duoi_ca_ngay", -1], "den": ["duoi_ca_ngay", 0], "loi": ["Cô kia, đứng lại đã!"]},
	"NvTrinhSatMet": {"ten": "Trinh Sát Truy Phong", "cd": "cung_thu", "anh": "cung_thu", "canh": VACH, "cho": Vector3(-30.4, 0, 1), "huong": "phai",
		"tu": ["duoi_ca_ngay", 1], "den": ["tron_tim", -1], "loi": ["Cho ta... thở cái đã."]},
	"NvBeGao": {"ten": "Bé Trốn Sau Cây", "cd": "tre_con", "anh": "tre_con", "canh": CONG, "cho": Vector3(-28, 0, 14), "huong": "xuong", "tu": ["tron_tim", 0], "den": ["tron_tim", 1], "loi": ["Suỵt!"]},
	"NvBeMai": {"ten": "Bé Trốn Sau Nhà", "cd": "tre_trai", "anh": "tre_trai", "canh": CONG, "cho": Vector3(30, 0, -12), "huong": "xuong", "tu": ["tron_tim", 0], "den": ["tron_tim", 1], "loi": ["Suỵt!"]},
	"NvBeDai": {"ten": "Bé Trốn Ngoài Đài", "cd": "tre_con", "anh": "be_dao", "canh": DAI, "cho": Vector3(26, 0, 8), "huong": "xuong", "tu": ["tron_tim", 0], "den": ["tron_tim", 1], "loi": ["Suỵt!"]},
	"NvBeDem": {"ten": "Bé Thụ Ốc", "cd": "tre_con", "anh": "tre_con", "canh": CONG, "cho": Vector3(-24, 0, -16), "huong": "phai", "tu": ["du_bay", 1], "den": ["nua_lang", -1], "loi": ["Một, hai, ba, bốn, năm, sáu, bảy. Đủ rồi chị ơi."]},
}
const BAY := [
	{"canh": VACH, "tu": ["bo_cong_anh", 1], "den": ["bo_cong_anh", 2], "cho": Vector3(-1.8, 0, -1), "hinh": "luoi", "luoi": "res://canh/moc/vach_day_leo/bui_la.obj", "bang": VACH_BANG, "to": 0.6},
]

const NHIEM_VU := [
	{"ma": "bo_cong_anh", "ten": "Hạt bồ công anh", "kn": 100, "tu_nhan": true, "tu_tra": true, "sang": [VACH, "sang"], "vang": VACH,
		"giao": {"canh": VACH, "ten": "dưới nhà mình", "cho": Vector3(-5, 0, -1)},
		"buoc": [
			{"loai": "nghe", "canh": VACH, "cho": Vector3(-5, 0, -1), "hud": "Rừng không lối thẳng",
				"loi": [[TEN, "Ở nhà mình, giương cung lên là thấy ngay một thân cây chắn trước mặt."], [TEN, "Muốn trúng thì tên phải đi vòng. Mà vòng lối nào thì hỏi gió."]],
				"moi": {"loi": [[TEN, "Ở nhà mình, giương cung lên là thấy ngay một thân cây chắn trước mặt."], [TEN, "Muốn trúng thì phải lách tên qua kẽ lá. Mà kẽ nào thì hỏi gió."]]}},
			{"loai": "xem", "hud": "Thả hạt xem gió", "vat": [
				{"canh": VACH, "nut": "NvHat1", "cho": Vector3(-11, 0, -3.4), "hinh": "", "chu": "E  Thả hạt", "o_lai": true, "loi": [[TEN, "Hạt bay sang phải, rồi lượn lên."]]},
				{"canh": VACH, "nut": "NvHat2", "cho": Vector3(-1, 0, -5), "hinh": "", "chu": "E  Thả hạt", "o_lai": true, "loi": [[TEN, "Tới bụi cây thì gió tách làm hai."]]},
				{"canh": VACH, "nut": "NvHat3", "cho": Vector3(-6, 0, 2), "hinh": "", "chu": "E  Thả hạt", "o_lai": true, "loi": [[TEN, "Vòng ra sau rồi chụm lại. Hiểu rồi!"]]}]},
			{"loai": "kich", "canh": VACH, "cho": Vector3(0, 0, -1), "hud": "Tập chiêu 1", "kich": COC, "chieu": 0, "tre": 1.0,
				"bo": [[Vector3(0, 0, 0)]],
				"nhac": "Đích nấp sau bụi cây. Bấm 1: Truy Hồn Tiễn, mũi tên lượn vòng qua bụi mà trúng.", "sai": "Gió đổi rồi. Quay mặt về phía đích, thử lại nào.", "dong": "Chiêu 1 trúng đích %d/%d",
				"moi": {"nhac": "Đích nấp sau bụi cây. Bấm 1: Bắn Liên Thanh, mũi cuối xuyên thẳng qua bụi mà trúng."}},
			{"loai": "nghe", "canh": VACH, "hud": "Có người nhìn trộm",
				"loi": [[TEN, "Trúng rồi! Nở cả một bông bồ công anh to đùng!"], ["Tiếng ai đó", "...Cô ta vừa bắn vòng qua bụi cây à?"], [TEN, "Ai đấy?"]],
				"moi": {"loi": [[TEN, "Trúng rồi! Nhựa cây dính đầy cả đích!"], ["Tiếng ai đó", "...Cô ta vừa bắn xuyên qua bụi cây à?"], [TEN, "Ai đấy?"]]}},
		]},
	{"ma": "duoi_ca_ngay", "ten": "Đuổi cả ngày", "kn": 250, "cat_quai": VACH,
		"giao": {"canh": VACH, "nut": "NvTrinhSat", "ten": "Trinh Sát Truy Phong", "cau": "Các anh nhìn trộm tôi nãy giờ hả?",
			"loi": ["Bọn ta là người Truy Phong Trại. Cô bắn hay lắm, theo bọn ta về gặp đoàn trưởng!", [TEN, "Bắt được tôi thì tôi đi!"], "...Hả? Này! Đứng lại!"]},
		"buoc": [
			{"loai": "kich", "canh": VACH, "cho": Vector3(3, 0, -1), "hud": "Chạy quanh rừng nhà", "kich": "res://ui/nhiem_vu/kich_chay.gd", "toc": 5.0, "dong": "Chạy khắp rừng %d/%d",
				"moc": [Vector3(10, 0, -0.2), Vector3(22, 0, -2), Vector3(34, 0, -1), Vector3(24, 0, 3.6), Vector3(13.5, 0, 6), Vector3(2, 0, 6), Vector3(-14, 0, 3), Vector3(-28, 0, 0)],
				"loi": ["Lối này!", "Chậm quá!", "Ở đây cơ mà!", "Đuổi kịp chưa?", "Lội suối nào!", "Coi chừng trượt nha!", "Sắp hết đường rồi!", "Hết đường rồi!"],
				"duoi": [["cung_thu", 1.6], ["cung_nu", 2.4]], "keu": ["Đứng lại!", "Cô ta đâu rồi?", "Chạy gì nhanh thế!"], "bat": "Bị túm tay áo! Chạy lại từ chỗ vừa qua.", "chiu": "Thôi... chịu... cô thắng...",
				"nhac": "Hai người đuổi theo đúng vết chân bạn. Chạy qua từng vòng sáng, bấm L để lướt."},
		],
		"tra": {"canh": VACH, "nut": "NvTrinhSatMet", "ten": "Trinh Sát Truy Phong", "cau": "Các anh còn thở không đấy?",
			"loi": ["Hộc... hộc... Ta ở Trại mười năm... chưa đuổi ai... mệt thế này.", "Cô ở phái nào vậy?", [TEN, "Không phái nào hết. Lâu lâu tôi ghé Thụ Ốc chơi với bọn nhỏ thôi."], "Vậy ghé cả Đài Tuyển Người đi. Đoàn trưởng mà gặp cô thì cười ba ngày."]}},
	{"ma": "to_chim", "ten": "Tổ chim", "kn": 500,
		"giao": {"canh": VACH, "nut": "NvTrinhSatMet", "ten": "Trinh Sát Truy Phong", "cau": "Tiếng gì ồn vậy?",
			"loi": ["Bầy khỉ lại phá tổ chim đấy. Lứa này con đầu đàn dữ lắm, bọn ta đuổi mấy lần không đi.", [TEN, "Phá tổ chim? Ở đâu?"]]},
		"buoc": [
			{"loai": "xem", "hud": "Nhặt tổ chim rơi", "vat": [
				{"canh": VACH, "nut": "NvTo1", "cho": Vector3(-18, 0, -3), "hinh": "luoi", "luoi": "res://canh/moc/rung_truc_xanh/gio_thuoc.obj", "bang": TRUC_BANG, "to": 0.45, "chu": "E  Nhặt tổ chim", "loi": [[TEN, "Còn hai quả trứng nguyên. Ấm lắm."]]},
				{"canh": VACH, "nut": "NvTo2", "cho": Vector3(-11, 0, 2), "hinh": "luoi", "luoi": "res://canh/moc/rung_truc_xanh/gio_thuoc.obj", "bang": TRUC_BANG, "to": 0.45, "chu": "E  Nhặt tổ chim", "loi": [[TEN, "Tổ này rách rồi, vá lại vẫn được."], [TEN, "Bọn khỉ kia rồi. Đứng đó cho ta!"]]}]},
			{"loai": "ha", "canh": VACH, "quai": ["khi", "hau_dau_dan"], "so": 5, "hud": "Hạ bầy Hầu Yêu", "cho": Vector3(-4, 0, 3), "lui": Vector3(-18, 0, 3), "do": "Trứng chim còn chờ mình đem trả. Đứng dậy!",
				"nhac": "Đuổi hết cả bầy, cả con đầu đàn. Nó nhảy bổ tới thì lướt sang bên.",
				"tha": [["khi", Vector3(-4, 0, 1)], ["khi", Vector3(-2, 0, 6)], ["khi", Vector3(1, 0, 2)], ["khi", Vector3(-6, 0, 8)], ["hau_dau_dan", Vector3(2, 0, 4)]]},
		],
		"tra": {"canh": VACH, "nut": "NvTrinhSatMet", "ten": "Trinh Sát Truy Phong", "cau": "Hai tổ, bốn quả trứng. Đủ cả.",
			"loi": ["Cô đếm cả trứng à?", [TEN, "Đếm chứ. Mất quả nào thì chim mẹ biết liền."], "...Cô hợp với Trại lắm đấy. Ở đó bọn ta đếm cả cây."]}},
	{"ma": "tron_tim", "ten": "Trốn tìm", "kn": 600,
		"giao": {"canh": CONG, "nut": "BanGao", "ten": "Bà Bán Gạo", "cau": "Bà ơi, bọn nhỏ Thụ Ốc có tới không?",
			"loi": ["Tới từ sáng! Bảy đứa kéo nhau đi xem hội. Rồi ba đứa bảo chơi trốn tìm với cô Nha, trốn mất tăm.", "Bốn đứa kia đang ăn xôi đây. Con đi tìm ba đứa đó về, kẻo đông người lại lạc."]},
		"buoc": [
			{"loai": "noi", "hud": "Tìm ba đứa đang trốn", "nguoi": [
				{"canh": CONG, "nut": "NvBeGao", "ten": "Bé Trốn Sau Cây", "cau": "Thấy rồi nhé!", "loi": ["Á! Chị ăn gian! Chị thả hạt hỏi gió đúng không?", [TEN, "Hỏi cái chân em thò ra ấy."]]},
				{"canh": CONG, "nut": "NvBeMai", "ten": "Bé Trốn Sau Nhà", "cau": "Ra đi nào!", "loi": ["Em trốn từ lúc mặt trời ở kia cơ! Em giỏi không?"], "hoi": [["Giỏi! Giỏi nhất!", ["Hì hì. Mai em trốn kỹ hơn."]], ["Đói chưa?", ["...Đói rồi ạ."]]]},
				{"canh": DAI, "nut": "NvBeDai", "ten": "Bé Trốn Ngoài Đài", "cau": "Đứa cuối cùng đây rồi.", "loi": ["Chị ơi, trên đài có bà kia cười to lắm! Bà ấy hỏi em chị nào bắn tên xuyên qua bụi cây.", "Em chỉ chị đấy!"]}]},
		],
		"tra": {"canh": DAI, "nut": "PhongCuuNuong", "ten": "Phong Cửu Nương", "cau": "Bà hỏi tôi ạ?",
			"loi": ["Ha ha! Con bé làm hai trinh sát của ta nằm bẹp cả buổi đây hả?", "Không vào phái cũng được. Lên sân đánh thử cho vui, ta xem cái mũi tên xuyên bụi cây.", [TEN, "Cho vui thôi nha!"]]}},
	{"ma": "thu_cho_vui", "ten": "Thử cho vui", "kn": 1450, "cat": [DAI, DAU],
		"giao": {"canh": DAI, "nut": "XemDauCon", "ten": "Em Gái", "cau": "Em ngồi xem chị đánh hả?",
			"loi": ["Dạ! Chị kia bảo ở Thụ Ốc không ai chạm được vào chị luôn!", "Chị né cho em xem đi, né xong mới bắn ấy, đẹp hơn!"]},
		"buoc": [
			{"loai": "ha", "canh": DAI, "quai": ["nv_con"], "so": 1, "dau": true, "san": SAN, "luat": {"kieu": "ne"}, "hud": "Trận 1: Thí sinh Côn", "cho": Vector3(4.4, 0, 3.5), "lui": Vector3(-4.4, 0, 3.5),
				"nhac": "Hắn vung côn thì bấm L lướt qua. Né xong bắn mới đau.", "tha": [["nv_con", Vector3(4.4, 0, 3.5)]]},
			{"loai": "ha", "canh": DAI, "quai": ["nv_de_tu_dao"], "so": 1, "dau": true, "san": SAN, "luat": {"kieu": "ne"}, "hud": "Trận 2: Khách Hỏa Châu", "cho": Vector3(4.4, 0, 3.5), "lui": Vector3(-4.4, 0, 3.5),
				"nhac": "Anh ta đánh nhanh hơn. Đợi anh ta ra tay trước.", "tha": [["nv_de_tu_dao", Vector3(4.4, 0, 3.5)]]},
			{"loai": "ha", "canh": DAI, "quai": ["nv_cung"], "so": 1, "dau": true, "san": SAN, "luat": {"kieu": "ne"}, "hud": "Trận 3: Trinh sát Trại", "cho": Vector3(4.4, 0, 3.5), "lui": Vector3(-4.4, 0, 3.5),
				"nhac": "Người quen cũ. Tên anh ta bay thẳng, lướt ngang là hụt.", "tha": [["nv_cung", Vector3(4.4, 0, 3.5)]],
				"nua": [["Trinh Sát Truy Phong", "Lần này không có cây cho cô trốn đâu!"], [TEN, "Thì trốn sau lưng anh!"]]},
		],
		"tra": {"canh": DAI, "nut": "PhongCuuNuong", "ten": "Phong Cửu Nương", "cau": "Xong rồi. Vui thật!",
			"loi": ["Bảy đứa nhỏ kia hét to hơn cả trống! Về Trại đi, ta cho riêng một cái cây.", [TEN, "Cây thì ở yên chỗ nó mọc đi ạ. Tôi ghé chơi là được."], "Ha ha! Được! ...Ơ kìa, Ôn Hành. Lâu lắm mới thấy nó về."]}},
	{"ma": "ai_cung_chao", "ten": "Ai cũng chào hắn", "kn": 1200, "tu_tra": true, "giu": "Bọn nhỏ còn ở trong sân!", "cat": [DAI, DAU + ["CoBach"]],
		"giao": {"canh": DAI, "nut": "CanhDong", "ten": "Lính Gác Đài", "cau": "Ôn Hành là ai vậy?",
			"loi": ["Học trò giỏi nhất của cụ Cổ Bách ngày trước. Ai ốm anh ấy cũng chữa, cả chợ này quý lắm.", "Kìa, anh ấy lên chào thầy đấy. Cô lại gần mà xem."]},
		"buoc": [
			{"loai": "kich", "canh": DAI, "cho": Vector3(0, 0, 2), "dung": Vector3(-5, 0, 5), "hud": "Xem thầy trò gặp lại", "kich": "res://ui/nhiem_vu/kich_canh.gd",
				"vai": {"han": ["nv_on_hanh", Vector3(4.6, 0, 0), false], "thay": ["nv_co_bach", Vector3(-1.4, 0, 0), true]},
				"dien": [["ho", ["Ôn Hành về rồi!", "Anh Hành ơi!", "Lên đây nào!"]], ["di", "han", Vector3(0.6, 0, 0), 1.8], ["lam", "han", "quy"], ["noi", "han", "Thầy.", 1.4], ["bao", "Hắn nói nhỏ quá. Chỉ mình thầy hắn nghe được.", 2.4], ["noi", "thay", "Không... được.", 1.8], ["lam", "han", "dung"], ["noi", "han", "Con xin lỗi thầy.", 1.8], ["nhat", "han", "thay", true, true], ["rung", 0.6], ["lam", "thay", "nam"], ["cho", 0.6], ["ho", ["Hắn làm gì vậy?!", "CHÁY! Rừng cháy!", "Chạy đi!"]], ["bao", "Khói bốc lên từ ba phía rừng.", 2.2]]},
			{"loai": "ha", "canh": DAI, "quai": ["nv_ma_cung"], "so": 5, "hud": "Đánh lính Hắc Vực", "cho": Vector3(0, 0, 4), "lui": Vector3(0, 0, 9), "do": "Bọn nhỏ đang nhìn. Đứng dậy!",
				"nhac": "Chúng chui ra từ trong khói!", "tha": [["nv_ma_cung", Vector3(8, 0, 2)], ["nv_ma_cung", Vector3(-8, 0, 2)], ["nv_ma_cung", Vector3(9, 0, 7)], ["nv_ma_cung", Vector3(-9, 0, 7)], ["nv_ma_cung", Vector3(0, 0, -3)]]},
			{"loai": "kich", "canh": DAI, "kn": 4450, "cho": Vector3(0, 0, 3.5), "lui": Vector3(6, 0, 8), "hud": "Cầm chân Ôn Hành", "kich": "res://ui/nhiem_vu/kich_tran_thua.gd",
				"trum": "nv_on_hanh", "phu": [["nv_co_bach", Vector3(-4.0, 0, -1.6), true, "nam"]], "nhac": "Hắn không né mũi tên. Tên tới trước mặt hắn thì gió đẩy lệch đi!",
				"noi": ["Tên bay thẳng, tay chắc. Khéo đấy, nhưng gió hôm nay là của ta.", "Cô nhanh thật. Mấy đứa nhỏ kia thì không.", "Đưa chúng ra đi. Ta không đánh trẻ con."]},
			{"loai": "nghe", "canh": DAI, "hud": "Đếm lại",
				"loi": [[TEN, "Bọn nhỏ... một, hai... Khói dày quá, mình đếm không ra."], [TEN, "Bảy đứa. Phải đủ bảy đứa."]]},
		]},
	{"ma": "du_bay", "ten": "Đếm đủ bảy đứa", "kn": 2500, "khoi": DAI, "cat": [DAI, DAU + ["CoBach"]],
		"giao": {"canh": DAI, "nut": "CanhDong", "ten": "Lính Gác Đài", "cau": "Bảy đứa nhỏ Thụ Ốc đâu rồi?",
			"loi": ["Trong khói! Phong Cửu Nương vào tìm rồi mà mắt bà ấy...", "Cô dẫn chúng ra cổng đông. Nhớ đếm kỹ, sót đứa nào là không ai vào lại được nữa đâu!"]},
		"buoc": [
			{"loai": "kich", "canh": DAI, "giu": "Chưa đủ bảy đứa.", "cho": Vector3(0, 0, 6), "lui": Vector3(20, 0, 5), "cong": Vector3(31, 0, 5), "hud": "Dẫn bảy đứa ra cổng", "kich": "res://ui/nhiem_vu/kich_dua_dan.gd", "do": "Bạn đếm nhẩm lại từ đầu rồi đứng dậy.",
				"bao": "Bảy đứa đang trốn trong khói. Lại gần thì chúng theo bạn, dẫn ra cổng đông.", "hud_don": "Tìm trong khói", "hud_dan": "Dẫn ra cổng đông", "vao": "Thêm một đứa!",
				"dan": [["tre_con", Vector3(10, 0, 5)], ["be_dao", Vector3(6, 0, 1)], ["tre_con", Vector3(2, 0, 8)], ["be_thuyen", Vector3(-4, 0, 2)], ["tre_con", Vector3(-9, 0, 5)], ["be_go_chum", Vector3(-12, 0, 0)], ["tre_con", Vector3(-15, 0, 6)]],
				"dot": [[4, [["nv_ma_cung", Vector3(-6, 0, 0)], ["nv_ma_cung", Vector3(6, 0, 1)]]]],
				"theo": ["Chị Nha!", "Em trốn giỏi không?", "Em không khóc đâu!"], "keu": ["Chị Nha ơi!", "Em ở đây nè!", "Khói cay quá!"]},
		],
		"tra": {"canh": CONG, "nut": "NvBeDem", "ten": "Bé Thụ Ốc", "cau": "Đứng yên hết cho chị đếm!",
			"loi": ["Một, hai, ba, bốn, năm, sáu, bảy! Đủ rồi chị!", "Chị ơi, bà cười to không mở mắt được nữa. Bà bảo không sao.", "Mà sao bên Thụ Ốc nghe tiếng rìu nhiều thế ạ?"]}},
	{"ma": "nua_lang", "ten": "Nửa ngôi làng", "kn": 4250, "tu_nhan": true, "tu_tra": true, "sang": [THU, "hung"],
		"giao": {"canh": THU, "ten": "Thụ Ốc", "cho": Vector3(22, 0, 4)},
		"buoc": [
			{"loai": "xem", "hud": "Đọc tên trên ba gốc", "vat": [
				{"canh": THU, "nut": "NvGoc1", "cho": Vector3(17.6, 0, -4.2), "hinh": "", "chu": "E  Đọc tên", "o_lai": true, "xa_them": 0.8, "loi": [[TEN, "\"Hà Lan\". Mẹ của Bé Trốn Sau Cây."]]},
				{"canh": THU, "nut": "NvGoc2", "cho": Vector3(14.6, 0, 14), "hinh": "", "chu": "E  Đọc tên", "o_lai": true, "xa_them": 0.8, "loi": [[TEN, "\"Lão Tứ\". Ông hay cho mình mượn dây đu."]]},
				{"canh": THU, "nut": "NvGoc3", "cho": Vector3(6.6, 0, 21.6), "hinh": "", "chu": "E  Đọc tên", "o_lai": true, "xa_them": 0.8, "loi": [[TEN, "Chữ nhỏ xíu. Tên này do trẻ con khắc."], [TEN, "Vết rìu. Không phải lửa. Có người đốn chúng."]]}]},
			{"loai": "noi", "hud": "Hỏi ai hạ lệnh", "nguoi": [{"canh": THU, "nut": "ChepTen", "ten": "Người Chép Tên", "cau": "Ai cho đốn mấy cái cây này?",
				"loi": ["...Cô ngồi xuống đã.", [TEN, "Ai?"], "Người của Bách Thảo Cốc. Tên là Đỗ Linh Chi. Không đốn thì lửa vào tới Mẫu Thụ."],
				"hoi": [["Vậy là cô ta chọn.", ["Phải có người chọn. Ta không biết là đúng hay sai. Ta chỉ chép tên thôi."]], ["Không còn cách nào khác à?", ["Lúc ấy không ai nghĩ ra. Cô ấy là người duy nhất dám mở miệng."]]]}]},
			{"loai": "kich", "canh": THU, "cho": Vector3(12, 0, 3), "hud": "Tập chiêu 2", "kich": COC, "tre": 1.0,
				"bo": [[Vector3(0, 0, 0)]],
				"nhac": "Bấm 2: Liên Châu Tiễn. Năm cái bóng lá liễu cùng bắn với bạn.", "sai": "Tay run quá. Bắn lại.", "dong": "Chiêu 2 trúng đích %d/%d",
				"moi": {"nhac": "Bấm 2: Bắn Xuyên. Giương thật lâu, một mũi đâm thủng cả hàng."}},
			{"loai": "nghe", "canh": THU, "hud": "Nhớ một cái tên",
				"loi": [[TEN, "Bảy đứa thì đủ. Nhà của chúng nó thì không."], [TEN, "Đỗ Linh Chi. Mình nhớ mặt rồi."], [TEN, "Mai mình vào Trại. Mấy cái cây này không tự đòi nợ được."]]},
		]},
]
