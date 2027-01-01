extends RefCounted
## Tuyến nhiệm vụ cấp 1-5 của Chu Dã (Đao nam). Sườn: docs/nhiem_vu/so_bo_19_nguoi.md; cốt truyện: docs/truyen_nhan_vat/vung_hoa.md. Cách viết một nhiệm vụ: đầu tệp nhiem_vu.gd.
## Tạm: Viêm Bá, Chín Mươi Chín, đấu sĩ đánh nhau bằng hình ghép (tools/nv_doi_thu.gd).

const TEN := "Chu Dã"
const DT := "res://canh/hoa/dau_truong/dau_truong.tscn"
const PHO := "res://canh/hoa/pho_da_do/pho_da_do.tscn"
const HOANG_SA := "res://canh/hoa/hoang_sa/hoang_sa.tscn"
const MOC := "res://ui/nhiem_vu/kich_moc.gd"
const THA_PHIM := "res://ui/nhiem_vu/kich_tha_phim.gd"
const TRAN_TRAM := "res://ui/nhiem_vu/kich_tran_tram.gd"
const DUNG_DAY := "res://ui/nhiem_vu/kich_dung_day.gd"
const CAN_NGAN := "res://ui/nhiem_vu/kich_can_ngan.gd"
const COC := "res://ui/nhiem_vu/kich_coc.gd"
const XEM := ["XemHoaT0", "XemHoaT1", "XemHoaT2", "XemHoaT3", "XemHoaT4", "XemHoaT5", "XemHoaD0", "XemHoaD1", "XemHoaD2", "XemHoaD3", "XemHoaD4", "XemHoaD5"]
const MAT_SAU := [["mot_tram", DT, ["ViemBa"]]]      # Viêm Bá chết ở nhiệm vụ 6

const NGUOI := {
	"NvXichChung": {"ten": "Người Xích Chung", "cd": "chin_muoi_chin", "anh": "chin_muoi_chin", "canh": DT, "cho": Vector3(-21.6, 0, 18.6), "huong": "phai",
		"tu": ["tran_bay", 0], "den": ["tran_bay", 2], "loi": ["Đánh cho xong đi đã. Tao đợi."]},
	"NvMaiDao": {"ten": "Ông Mài Đao", "cd": "mai_dao", "anh": "mai_dao", "canh": PHO, "cho": Vector3(-5.0, 0, 12.0), "huong": "xuong",
		"tu": ["nguoi_chuoc", -1], "den": ["nguoi_chuoc", 2], "loi": ["Mài chậm thì đao mới bền."]},
	"NvViemTran": {"ten": "Viêm Bá", "cd": "viem_ba", "anh": "viem_ba", "canh": DT, "cho": Vector3(-3, 0, 3), "huong": "phai",
		"tu": ["mot_tram", -1], "den": ["mot_tram", 0], "loi": ["Đứng dưới đó mà xem. Đừng lên."]},
	"NvChin": {"ten": "Chín Mươi Chín", "cd": "chin_muoi_chin", "anh": "chin_muoi_chin", "canh": DT, "cho": Vector3(3, 0, 3), "huong": "trai",
		"tu": ["mot_tram", -1], "den": ["mot_tram", 0], "loi": ["..."]},
	"NvChinCua": {"ten": "Chín Mươi Chín", "cd": "chin_muoi_chin", "anh": "chin_muoi_chin", "canh": DT, "cho": Vector3(-20.0, 0, 18.4), "huong": "trai",
		"tu": ["mot_tram", 3], "den": ["mot_tram", 3], "loi": ["..."], "bo_di": Vector3(-1, 0, -0.35)},
}

const BAY := [
	{"canh": DT, "tu": ["hai_phai", -1], "den": ["hai_phai", 3], "cho": Vector3(-0.6, 1.2, -4.2), "hinh": "nguoi", "anh": "viem_ba", "hang": 2, "nam": true},
]

const NHIEM_VU := [
	{"ma": "tran_bay", "ten": "Trận thứ bảy", "kn": 100, "tu_nhan": true, "tu_tra": true, "sang": [DT, "dem"], "vang": DT, "tru": XEM,
		"giao": {"canh": DT, "ten": "sân đấu", "cho": Vector3(0, 0, 22)},
		"buoc": [
			{"loai": "nghe", "canh": DT, "hud": "Đêm trận thứ bảy", "nhin": Vector3(0, 0, 0),
				"loi": [[TEN, "Năm ấy mình mười ba tuổi. Trận thứ bảy."], ["Người Xướng Trận", "Thằng nhỏ còn sống tới trận bảy cơ à? Đẩy nó lên!"], [TEN, "Vừa đỡ nhát đầu thì đao mẻ một miếng to bằng nắm tay."]]},
			{"loai": "kich", "canh": DT, "cho": Vector3(2.5, 0, 3), "lui": Vector3(-3.5, 0, 3), "hud": "Trận thứ bảy", "kich": MOC, "do": "Chưa chết được. Đứng dậy."},
			{"loai": "noi", "hud": "Về chỗ xích", "nguoi": [{"canh": DT, "nut": "NvXichChung",
				"loi": ["Sống rồi hả? Lại đây tao coi.", "Mày hở sườn phải hai lần. Mà lấy chỗ mẻ móc đao nó thì được đấy. Ai dạy?", [TEN, "Không ai dạy."]],
				"hoi": [["Mai mày đánh trận mấy?", ["Năm mươi ba. Đừng đếm giùm tao, xui."]], ["Đau quá.", ["Đau là còn sống. Ngủ đi, mai tao chỉ cho cách che sườn."]]],
				"het": ["Nhớ nhé. Hai đứa mình cùng ra."]}]},
		]},
	{"ma": "hang_vach", "ten": "Hàng vạch dừng ở chín mươi chín", "ngan": "Hàng chín mươi chín", "kn": 250,
		"giao": {"canh": DT, "nut": "LaoGiuCua", "ten": "Lão Giữ Cửa", "cau": "Tôi lại ghé đây, ông.",
			"loi": ["Cậu Dã. Ngày tuyển người nào cậu cũng ra đứng chỗ này.", "Vách vẫn y như cũ. Sợi xích cũ ta cũng chưa cho ai gỡ."]},
		"buoc": [
			{"loai": "xem", "hud": "Xem vách và xích", "vat": [
				{"canh": DT, "nut": "NvVach", "cho": Vector3(-26.0, 0, 16.9), "hinh": "", "chu": "E  Xem hàng vạch", "xa_them": 0.8, "o_lai": true,
					"loi": [[TEN, "Hàng của mình mười bốn vạch. Rồi mình được chuộc."], [TEN, "Hàng ngay bên trên thì chín mươi chín."]]},
				{"canh": DT, "nut": "NvXich", "cho": Vector3(-22.4, 0, 19.2), "hinh": "", "chu": "E  Cầm sợi xích", "xa_them": 0.8, "o_lai": true,
					"loi": [[TEN, "Đầu này khóa cổ chân mình. Vết mòn còn đây."], [TEN, "Đầu kia trống."]]}]},
			{"loai": "noi", "hud": "Hỏi người còn nhớ", "nguoi": [
				{"canh": DT, "nut": "CaCuocHoa", "ten": "Người Mê Đặt Cược", "cau": "Anh còn nhớ Chín Mươi Chín không?",
					"loi": ["Nhớ chứ! Ta thắng nhờ hắn chín mươi chín lần. Lần thứ một trăm thì thua sạch, về không còn giọt nước."],
					"hoi": [["Hắn tên gì?", ["Tên á? Người ta đặt cược theo số, có ai hỏi tên."]], ["Sao thua?", ["Người ta cho hắn gặp Viêm Bá để bán chỗ ngồi. Ai cũng biết trước là thua, ta tiếc nên vẫn đặt."]]]},
				{"canh": DT, "nut": "CaCuocHoaBan", "ten": "Thư Sinh Xem Đấu", "cau": "Trận một trăm năm ấy, cậu có xem không?",
					"loi": ["Có. Đánh xong người ta xích hắn lại, bán xuống phía nam ngay trong đêm.", "Nghe đâu mấy hôm sau có người mang một túi tiền tới hỏi mua. Muộn mất rồi.", [TEN, "...Ừ. Muộn mất rồi."]]}]},
		],
		"tra": {"canh": DT, "nut": "LaoGiuCua", "ten": "Lão Giữ Cửa", "cau": "Không ai nhớ tên hắn cả.",
			"loi": ["Ta giữ cửa ba mươi năm, ta cũng quên. Còn cậu, cậu nhớ không?"],
			"hoi": [["Hắn không cho tôi biết.", ["Ừ. Người trong ấy sợ đặt tên cho nhau. Có tên rồi thì khó ngủ."]], ["Tôi quên rồi.", ["Cậu nói dối dở lắm, cậu Dã."]]]}},
	{"ma": "tien_cong", "ten": "Tiền công", "kn": 400,
		"giao": {"canh": DT, "nut": "NguoiXuongTran", "ten": "Người Xướng Trận", "cau": "Có việc gì trả tiền không?",
			"loi": ["Cậu thì lúc nào cũng hỏi tiền. Có đây: ngoài Hoàng Sa bọn cướp chặn đoàn chở nước cho ngày tuyển.", "Năm tên. Mỗi tên hai mươi đồng. Đi từ Phố Đá Đỏ qua Chợ Sa Mạc."]},
		"buoc": [
			{"loai": "ha", "canh": HOANG_SA, "quai": ["cuop"], "so": 5, "hud": "Hạ cướp lấy thưởng", "cho": Vector3(-12, 0, 6), "lui": Vector3(-8, 0, 24), "cang_dau": true, "do": "Mặt trời còn cao. Đứng dậy đánh tiếp.",
				"nhac": "Chu Dã học đánh lúc sắp chết: máu càng thấp, đao càng nặng.",
				"tha": [["cuop", Vector3(-14, 0, 6)], ["cuop", Vector3(-10, 0, 3)], ["cuop", Vector3(-18, 0, 2)], ["cuop", Vector3(-7, 0, 7)], ["cuop", Vector3(-13, 0, -1)]]},
			{"loai": "nghe", "canh": HOANG_SA, "hud": "Đếm tiền", "loi": [[TEN, "Năm tên. Một trăm đồng."], [TEN, "Đánh kiểu này thì người kia lại mắng cho. Hở cả hai sườn."]]},
		],
		"tra": {"canh": DT, "nut": "NguoiXuongTran", "ten": "Người Xướng Trận", "cau": "Xong năm tên.",
			"loi": ["Một trăm đồng, đếm đi. Mà cậu cất tiền vào cái túi rách ấy hoài, có thấy cậu tiêu bao giờ đâu?"],
			"hoi": [["Tiền này có chỗ rồi.", ["Chỗ nào mà năm năm chưa trả xong vậy? Thôi, ta không hỏi."]], ["Tôi không thấy đói.", ["Đói hay không thì cũng phải ăn. Cầm thêm cái bánh này đi."]]]}},
	{"ma": "nguoi_chuoc", "ten": "Người chuộc mình", "kn": 600,
		"giao": {"canh": DT, "nut": "ViemBa", "ten": "Viêm Bá", "cau": "Ông gọi tôi?",
			"loi": ["Ừ. Đem thanh đao này xuống Phố Đá Đỏ, nhờ ông già mài đao xem lại giúp ta.", [TEN, "Đao ông có mẻ đâu."], "Năm nào tới ngày này ta cũng mài. Đi đi."]},
		"buoc": [
			{"loai": "noi", "hud": "Tìm Ông Mài Đao", "nguoi": [{"canh": PHO, "nut": "NvMaiDao",
				"loi": ["Đao Viêm Bá đây mà. Năm năm rồi, năm nào ông ấy cũng bắt ta mài, mà có dùng tới đâu.", "Cậu là thằng bé ông ấy chuộc ra phải không? Hôm ấy ông ấy bán cho ta cả bao đao nạm bạc."],
				"hoi": [["Ông ấy có nói gì không?", ["Đếm tiền trên cái ghế này này. Đếm ba lượt. Rồi hỏi ta: đủ một người, thì chọn ai?"]], ["Bao đao ấy còn không?", ["Bán rồi. Ông ấy bảo giữ lại nhìn thêm bực."]]],
				"het": ["Đao xong rồi, cầm về. Dặn ông ấy: mài mãi thì lưỡi mỏng đi đấy."]}]},
			{"loai": "noi", "hud": "Gặp Dạ Hồng Liên", "nguoi": [{"canh": DT, "nut": "DaHongLien", "ten": "Dạ Hồng Liên", "cau": "Bà nhìn thanh đao này mãi.",
				"loi": ["Ta nhận ra nó. Đêm chuộc ngươi, ông ta gõ cửa giáo ta hỏi vay tiền. Người Phượng Hoàng Sơn mà đi vay ta."],
				"hoi": [["Bà có cho vay không?", ["Không. Ta bảo cứu một người thì dễ, người còn lại mới khó. Ông ta giận, bỏ về.", "Ta nói đúng. Nhưng nếu được nói lại, ta sẽ đưa tiền."]], ["Ông ấy vay để làm gì?", ["Để chuộc người thứ hai. Ta không cho vay.", "Ngươi muốn trách thì trách đi. Ta ghi sổ cả rồi."]]]}]},
		],
		"tra": {"canh": DT, "nut": "ViemBa", "ten": "Viêm Bá", "cau": "Đao của ông đây.",
			"loi": ["Ngươi đi lâu đấy. Chắc họ kể hết rồi."],
			"hoi": [["Sao ông chọn tôi?", ["Hôm ấy ngươi đánh trước, nó đánh sau. Ta tới sớm một chút thì thấy ngươi. Chỉ vậy thôi."]], ["Tôi nợ ông.", ["Ngươi không nợ ta. Ta nợ người khác."]]],
			"het": ["Thôi, lên đài đi. Hôm nay ta muốn xem ngươi đánh."]}},
	{"ma": "biet_dung", "ten": "Biết dừng", "kn": 1200,
		"giao": {"canh": DT, "nut": "NguoiXuongTran", "ten": "Người Xướng Trận", "cau": "Cho tôi đánh.",
			"loi": ["Ba trận liền. Viêm Bá với Dạ Hồng Liên đều đang nhìn đấy.", "Ở đây ai cũng biết cậu không biết dừng. Đừng để ta phải kéo cậu ra như năm ngoái."]},
		"buoc": [
			{"loai": "ha", "canh": DT, "quai": ["nv_dau_si"], "so": 1, "dau": true, "cang_dau": true, "hud": "Trận 1: Đấu sĩ", "cho": Vector3(3.5, 0, 3), "lui": Vector3(-3.5, 0, 3),
				"nhac": "Máu càng thấp, đao càng nặng.", "tha": [["nv_dau_si", Vector3(3.5, 0, 3)]]},
			{"loai": "ha", "canh": DT, "quai": ["nv_de_tu_dao"], "so": 1, "dau": true, "cang_dau": true, "hud": "Trận 2: Đao Phượng Hoàng", "cho": Vector3(3.5, 0, 3), "lui": Vector3(-3.5, 0, 3),
				"nhac": "Đệ tử của Viêm Bá. Nhát lửa quét rộng, né sang bên.", "tha": [["nv_de_tu_dao", Vector3(3.5, 0, 3)]]},
			{"loai": "ha", "canh": DT, "quai": ["nv_dau_si_gia"], "so": 1, "dau": true, "cang_dau": true, "hud": "Trận 3: Đấu sĩ già", "cho": Vector3(3.5, 0, 3), "lui": Vector3(-3.5, 0, 3),
				"nhac": "Trận cuối. Ông ta đánh ở đây từ trước khi cậu sinh ra.", "tha": [["nv_dau_si_gia", Vector3(3.5, 0, 3)]],
				"nua": [["Đấu Sĩ Già", "Khá! Ta còn ba trận nữa là đủ một trăm, không ngã ở đây được đâu."]]},
			{"loai": "kich", "canh": DT, "cho": Vector3(3.5, 0, 3), "lui": Vector3(-3.5, 0, 3), "hud": "Đừng chém nữa", "kich": THA_PHIM},
		],
		"tra": {"canh": DT, "nut": "ViemBa", "ten": "Viêm Bá", "cau": "Tôi đánh xong rồi.",
			"loi": ["Cả sân hò ngươi chém. Vậy mà ngươi bỏ đao xuống.", [TEN, "Tay tôi vẫn còn run."], "Run là phải. Dừng khó hơn chém nhiều. Năm năm trước ta không làm được."]}},
	{"ma": "mot_tram", "ten": "Một trăm", "kn": 1200, "tu_tra": true, "giu": "Hắn còn ở trên sân. Mình không đi đâu cả.", "cat": [DT, ["ViemBa"]],
		"giao": {"canh": DT, "nut": "LaoGiuCua", "ten": "Lão Giữ Cửa", "cau": "Sao cửa sắt mở vậy ông?",
			"loi": ["Có người vừa đi vào bằng cửa này. Cổ tay còn đeo xích.", "Cậu Dã... nó về rồi. Nó đòi trận thứ một trăm."]},
		"buoc": [
			{"loai": "nghe", "canh": DT, "hud": "Hắn đã về", "nhin": Vector3(0, 0, 3),
				"loi": [["Chín Mươi Chín", "Chín mươi chín trận. Còn thiếu một."], ["Viêm Bá", "Ta nợ ngươi trận này."], [TEN, "Đừng. Cả hai người, đừng đánh."], ["Người Xướng Trận", "Một... một chọi một. Không ai được xen vào."]]},
			{"loai": "kich", "canh": DT, "cho": Vector3(0, 0, 3), "lui": Vector3(0, 0, 9), "hud": "Trận thứ một trăm", "kich": TRAN_TRAM},
			{"loai": "kich", "canh": DT, "kn": 4450, "cho": Vector3(0, 0, 3), "lui": Vector3(-12, 0, 18.6), "hud": "Chặn Chín Mươi Chín", "kich": DUNG_DAY},
			{"loai": "nghe", "canh": DT, "hud": "Cửa nô lệ", "nhin": Vector3(-20, 0, 18.4),
				"loi": [["Chín Mươi Chín", "Mày vẫn hở sườn phải."], [TEN, "Tao có đi chuộc mày! Tao tới trễ, tới trễ có mấy ngày thôi!"], ["Chín Mươi Chín", "Mày ra rồi thì quên tao luôn."]]},
		]},
	{"ma": "hai_phai", "ten": "Hai phái cùng xấu hổ", "kn": 2500, "giu": "Hai phái sắp đánh nhau. Ngăn họ lại đã.",
		"giao": {"canh": DT, "nut": "DaHongLien", "ten": "Dạ Hồng Liên", "cau": "Người của bà đã nhắm sẵn trên mái.",
			"loi": ["Phải. Ta chỉ cần gật đầu. Ông ta nhìn lên, lắc đầu, và ta nghe theo.", "Đệ tử của ông ta hỏi sao ta không ra tay. Ta bảo: các người dạy ta như vậy mà.", "Giờ hai bên sắp rút đao ngay trước xác ông ta. Họ không nghe ta đâu. Ngươi ra đó giúp ta."]},
		"buoc": [
			{"loai": "kich", "canh": DT, "cho": Vector3(0, 0, 2.6), "hud": "Ngăn hai phái", "kich": CAN_NGAN, "hinh": ["de_tu_dao", "de_tu_tieu"], "nhac": "Hai phái đang bước vào nhau trên đài. Đứng vào giữa, đừng để họ rút đao.",
				"cai": [[0, "Sao các ngươi không ném?"], [1, "Ông ấy lắc đầu!"], [0, "Hèn!"], [1, "Chê ném là hèn cơ mà!"], [0, "Thầy ta chết rồi!"], [1, "Bọn ta cũng thấy mà..."]]},
			{"loai": "ha", "canh": DT, "quai": ["nv_ma_cung"], "so": 6, "hud": "Hạ lính Hắc Vực", "cho": Vector3(0, 0, 3), "lui": Vector3(0, 0, 6), "do": "Đệ tử hai phái cùng xốc bạn dậy.",
				"nhac": "Lính Hắc Vực trà trộn trong đám đông! Chúng chỉ chờ hai phái đánh nhau.",
				"tha": [["nv_ma_cung", Vector3(-7.5, 0, 0)], ["nv_ma_cung", Vector3(7.5, 0, 0)], ["nv_ma_cung", Vector3(-7.5, 0, 6)], ["nv_ma_cung", Vector3(7.5, 0, 6)], ["nv_ma_cung", Vector3(-1.5, 0, 10.5)], ["nv_ma_cung", Vector3(1.8, 0, -5.5)]]},
			{"loai": "noi", "hud": "Nói chuyện với hai phái", "nguoi": [
				{"canh": DT, "nut": "DeTuDaoXem", "ten": "Đệ Tử Phượng Hoàng Sơn", "cau": "Còn đứng được không?",
					"loi": ["Được. Lúc nãy có tên định đâm lén ta, một mũi phi tiêu bay tới trước.", "Ta chưa kịp cảm ơn. Mà... cũng không biết cảm ơn thế nào."]},
				{"canh": DT, "nut": "DeTuTieu", "ten": "Đệ Tử Xích Viêm Giáo", "cau": "Phi tiêu lúc nãy là của cậu à?",
					"loi": ["Ừ. Lần này ta không đợi ai gật đầu.", "Nếu lúc trước cũng vậy thì Viêm Bá còn sống, phải không?"],
					"hoi": [["Ông ấy không muốn thế.", ["Ta biết. Biết mà vẫn thấy khó thở."]], ["Tôi cũng tới trễ như cậu.", ["Vậy à... Vậy là không chỉ mình ta."]]]}]},
		],
		"tra": {"canh": DT, "nut": "DaHongLien", "ten": "Dạ Hồng Liên", "cau": "Họ chịu đứng chung một sân rồi.",
			"loi": ["Một bên xấu hổ vì để thầy chết, một bên xấu hổ vì đứng nhìn. Xấu hổ giống nhau cả.", "Còn ngươi?", [TEN, "Tôi quen cả hai người. Hôm nay tôi không cứu được ai."], "Về nghỉ đi. Đêm nay sân không khóa cửa."]}},
	{"ma": "quen_tao", "ten": "“Mày quên tao luôn”", "kn": 4250, "tu_nhan": true, "tu_tra": true, "sang": [DT, "dem"], "vang": DT,
		"giao": {"canh": DT, "ten": "túi tiền", "cho": Vector3(-1.5, 0, 8)},
		"buoc": [
			{"loai": "xem", "hud": "Đổ túi tiền ra đếm", "vat": [{"canh": DT, "nut": "NvTui", "cho": Vector3(-1.5, 1.2, 8), "hinh": "tui_tien", "chu": "E  Đếm tiền", "o_lai": true,
				"loi": [[TEN, "Bốn mươi ba trận. Mỗi trận một vạch trên túi."], [TEN, "Ba nghìn hai trăm đồng. Đúng giá một người."], [TEN, "Vẫn đủ."]]}]},
			{"loai": "kich", "canh": DT, "cho": Vector3(0, 0, 2), "hud": "Tập chiêu 2", "kich": COC,
				"bo": [[Vector3(-1.2, 0, 0.5), Vector3(-1.2, 0, -0.5), Vector3(0, 0, 0.9), Vector3(0, 0, -0.9), Vector3(1.2, 0, 0.5), Vector3(1.2, 0, -0.5)]],
				"nhac": "Không ngủ được thì tập. Bấm 2: Múa Hoa Đao, múa xuyên qua sáu cái cọc trong một lần.", "sai": "Chưa đủ sáu cọc. Đứng sát một đầu rồi múa xuyên qua.",
				"dong": "Chiêu 2 trúng %d/%d cọc",
				"moi": {"nhac": "Không ngủ được thì tập. Bấm 2: Vòng Than, đứng giữa sáu cái cọc mà quét một vòng.", "sai": "Chưa đủ sáu cọc. Đứng vào giữa rồi quét lại."}},
			{"loai": "xem", "hud": "Tới cửa nô lệ", "vat": [{"canh": DT, "nut": "NvVachCuoi", "cho": Vector3(-26.0, 0, 16.9), "hinh": "", "chu": "E  Xem hàng vạch", "xa_them": 0.8,
				"loi": [[TEN, "Hàng trên có thêm một vạch mới. Đủ một trăm rồi."], [TEN, "Mày bảo tao quên. Tao đếm lại tiền rồi, vẫn đủ."], [TEN, "Nên tao không quên đâu."]]}]},
		]},
]
