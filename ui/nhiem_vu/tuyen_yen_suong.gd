extends RefCounted
## Tuyến nhiệm vụ cấp 1-5 của Yến Sương (Kiếm nữ). Sườn: docs/nhiem_vu/so_bo_19_nguoi.md. Cách viết một nhiệm vụ: đầu tệp nhiem_vu.gd.
## Tạm: Cố Thanh Loan đánh nhau bằng hình ghép (tools/nv_doi_thu.gd); Băng Hồ chưa có bản đồ nên bài tập đầu tiên đặt ở Võ Đường.

const TEN := "Yến Sương"
const DONG_TUYET := "res://canh/kim/dong_tuyet/dong_tuyet.tscn"
const DAI := "res://canh/kim/dai_tuyen_nguoi/dai_tuyen_nguoi.tscn"
const VO_DUONG := "res://canh/kim/vo_duong/vo_duong.tscn"
const PHO_REN := "res://canh/kim/pho_ren_kiem/pho_ren_kiem.tscn"
const KIM_DIEN := "res://canh/kim/kim_dien/kim_dien.tscn"
const NE := "res://ui/nhiem_vu/kich_ne.gd"
const CAM_CU := "res://ui/nhiem_vu/kich_cam_cu.gd"
const DUA_DAN := "res://ui/nhiem_vu/kich_dua_dan.gd"
const COC := "res://ui/nhiem_vu/kich_coc.gd"
const LINH_GAC := ["GacBac0", "GacBac1", "GacNam0", "GacNam1"]
const DAI_THO := "res://canh/tho/dai_tuyen_tho/"

const NGUOI := {
	"NvThanhLoan": {"ten": "Cố Thanh Loan", "cd": "co_thanh_loan", "anh": "co_thanh_loan", "canh": VO_DUONG, "cho": Vector3(0, 0, 12.6), "huong": "xuong",
		"tu": ["ta_ao", -1], "den": ["mo_duong", 2], "nghi": [["ta_ao", 0]], "loi": ["Kiếm chỉ rút một lần. Nhớ lấy."]},
	"NvThiSinh": {"ten": "Thí Sinh", "cd": "thi_sinh_nu", "anh": "thi_sinh_nu", "canh": DONG_TUYET, "cho": Vector3(2.4, 0, -19.0), "huong": "xuong",
		"tu": ["mo_duong", 1], "den": ["mo_duong", 3], "loi": ["Em đi ghi danh đây ạ!"]},
	"NvBanKiemCu": {"ten": "Người Bán Kiếm", "cd": "thi_sinh_nam", "anh": "thi_sinh_nam", "canh": PHO_REN, "cho": Vector3(4.0, 0, 2.2), "huong": "xuong",
		"tu": ["nguoi_thua", -1], "den": ["nguoi_thua", 1], "loi": ["Cô mua kiếm không? Bớt cho cô."]},
	"NvTrongTai": {"ten": "Trọng Tài", "cd": "trong_tai", "anh": "trong_tai", "canh": DAI, "cho": Vector3(-6.2, 0, -7.6), "huong": "xuong",
		"tu": ["giu_dai", -1], "den": ["nho_ten", -1], "loi": ["Cô cứ đứng yên. Để họ tự lên."]},
	"NvThanhLoanDai": {"ten": "Cố Thanh Loan", "cd": "co_thanh_loan", "anh": "co_thanh_loan", "canh": DAI, "cho": Vector3(10.6, 0, -9.0), "huong": "trai",
		"tu": ["giu_dai", -1], "den": ["nho_ten", 0], "loi": ["Chân con chậm hơn hôm qua."]},
	"NvThietHoanh": {"ten": "Thiết Hoành", "cd": "thiet_hoanh", "anh": "thiet_hoanh", "canh": DAI, "cho": Vector3(-10.6, 0, -9.0), "huong": "phai",
		"tu": ["giu_dai", -1], "den": ["nho_ten", 0], "loi": ["Học trò bà ấy đấy. Khéo thật!"]},
	"NvThamDa": {"ten": "Thẩm Dạ", "cd": "@kim_kiem_nam", "anh": "@kim_kiem_nam", "canh": DAI, "cho": Vector3(-3.0, 0, -4.5), "huong": "phai",
		"tu": ["nho_ten", -1], "den": ["nho_ten", 0], "loi": ["Xin chỉ giáo."], "bo_di": Vector3(-1, 0, -0.6)},
	"NvHanLiet": {"ten": "Hàn Liệt", "cd": "@kim_giao", "anh": "@kim_giao", "canh": DAI, "cho": Vector3(3.0, 0, 7.4), "huong": "trai",
		"tu": ["nho_ten", 4], "den": ["ghe_trong", 0], "loi": ["Đưa họ đi trước. Chỗ này để tôi."]},
	"NvDongVu": {"ten": "Đồng Vũ", "cd": "ke_cam_hai", "anh": "ke_cam_hai", "canh": DAI, "cho": Vector3(-20.0, 0, 9.0), "huong": "phai",
		"tu": ["giu_dai", -1], "den": ["nho_ten", -1], "loi": ["...Cô không nhận ra tôi à? Thôi, không có gì."]},
}

const BAY := [
	{"canh": KIM_DIEN, "tu": ["ghe_trong", 0], "den": ["ghe_trong", 9], "cho": Vector3(5.2, 0, 3.6), "hinh": "luoi", "luoi": DAI_THO + "ghe_phai.obj", "bang": DAI_THO + "bang_mau.png"},
	{"canh": KIM_DIEN, "tu": ["ghe_trong", 0], "den": ["ghe_trong", 9], "cho": Vector3(-5.2, 0, 3.6), "hinh": "luoi", "luoi": DAI_THO + "ghe_phai.obj", "bang": DAI_THO + "bang_mau.png"},
]

const NHIEM_VU := [
	{"ma": "ta_ao", "ten": "Tà áo không rách", "kn": 100,
		"giao": {"canh": VO_DUONG, "nut": "NvThanhLoan", "ten": "Cố Thanh Loan",
			"loi": ["Năm nay con giữ đài. Để ta xem tà áo con lành được bao lâu.", "Né đủ năm nhát. Rồi chạm được vào tay áo ta thì nghỉ."]},
		"buoc": [
			{"loai": "kich", "canh": VO_DUONG, "cho": Vector3(0, 0, 12.6), "lui": Vector3(-4, 0, 12.6), "hud": "Đấu tập với sư phụ", "kich": NE, "do": "Sư phụ hạ kiếm, chờ bạn đứng dậy."},
		],
		"tra": {"canh": VO_DUONG, "nut": "NvThanhLoan", "ten": "Cố Thanh Loan",
			"loi": ["Chạm rồi. Nhẹ như én đậu.", [TEN, "Sư phụ nhường con."], "Ta không nhường. Con nhanh thật. Nhưng nhanh để làm gì thì con chưa biết đâu."]}},
	{"ma": "chua_thua", "ten": "Người chưa thua", "kn": 250,
		"giao": {"canh": VO_DUONG, "nut": "NvThanhLoan", "ten": "Cố Thanh Loan",
			"loi": ["Ba đứa dưới sân tập mãi không vào. Con xuống chỉ giúp ta."]},
		"buoc": [
			{"loai": "noi", "hud": "Chỉ bài cho đệ tử", "nguoi": [
				{"canh": VO_DUONG, "nut": "Tro4", "ten": "Đệ Tử Tập Đỡ", "cau": "Đỡ thế thì văng kiếm mất.",
					"loi": ["Sư tỷ! Em đỡ nhát nào cũng tê hết cả tay."],
					"hoi": [["Đừng đỡ nữa. Né đi.", ["Né... được luôn ạ? Sao không ai bảo em sớm!"]], ["Hồi nhỏ chị cũng thế.", ["Thật ạ? Vậy em còn hy vọng!"]]],
					"het": ["Mà năm nay sư tỷ giữ đài, tụi em khỏi lo rồi."]},
				{"canh": VO_DUONG, "nut": "Tro1", "ten": "Đệ Tử Tập Chém", "cau": "Em chém mạnh quá.",
					"loi": ["Mạnh thì mới thắng chứ sư tỷ?"],
					"hoi": [["Chém nhẹ thôi, mà trúng.", ["Nhẹ mà trúng... để em nghĩ đã."]], ["Trượt thì mạnh để làm gì?", ["Ơ. Cũng đúng ha."]]],
					"het": ["Sư tỷ có thua bao giờ đâu, nói gì em cũng tin."]},
				{"canh": VO_DUONG, "nut": "DoiDau", "ten": "Đệ Tử Hiếu Thắng", "cau": "Lại rủ người ta so chiêu à?",
					"loi": ["Năm nay em định lên đài! Mà nghe sư tỷ giữ đài, em... để sang năm."],
					"hoi": [["Lên đi. Thua thì học thêm.", ["Sư tỷ nói thì dễ. Sư tỷ có thua đâu mà biết."]], ["Ừ, sang năm cũng được.", ["Hì. Biết ngay sư tỷ không khuyên em liều mà."]]]},
			]},
		],
		"tra": {"canh": VO_DUONG, "nut": "NvThanhLoan", "ten": "Cố Thanh Loan",
			"loi": ["Chúng nó nói gì với con?", [TEN, "Dạ, năm nay con giữ đài thì khỏi lo."], "Ừ. Cả thành nghĩ vậy. Nên chẳng ai lo cả."]}},
	{"ma": "mo_duong", "ten": "Mở đường", "kn": 400,
		"giao": {"canh": VO_DUONG, "nut": "NvThanhLoan", "ten": "Cố Thanh Loan",
			"loi": ["Thí sinh các nơi đang qua Đồng Tuyết Trắng. Năm nay sói xuống sớm.", "Con ra dọn đường cho họ. Ngoài đó không có trọng tài đâu."]},
		"buoc": [
			{"loai": "ha", "canh": DONG_TUYET, "quai": ["soi"], "so": 4, "hud": "Hạ sói chặn đường", "cho": Vector3(16, 0, 2),
				"nhac": "Sói đi cả bầy. Bấm Tab để đổi con đang nhắm, bấm Q để thôi nhắm.",
				"tha": [["soi", Vector3(13, 0, 0)], ["soi", Vector3(17, 0, -3)], ["soi", Vector3(20, 0, 3)]]},
			{"loai": "noi", "hud": "Gặp thí sinh vừa qua", "nguoi": [{"canh": DONG_TUYET, "nut": "NvThiSinh",
				"loi": ["Chị là Yến Sương phải không ạ? Ba năm trước em đứng dưới đài xem chị đấy!", "Năm nay em lên thi. Em... mong là không gặp chị."]}]},
			{"loai": "noi", "hud": "Báo cho lính gác", "nguoi": [
				{"canh": DONG_TUYET, "nut": "LinhDongTuyet", "ten": "Lính Thiên Cương Môn", "cau": "Đường thông rồi.",
					"loi": ["Ừ. Chỗ này ngày nào chẳng có sói. Hôm nay cô mới thấy à?"]},
				{"canh": DONG_TUYET, "nut": "LinhDongTuyet2", "ten": "Lính Thiên Cương Môn", "cau": "Tôi dọn sói xong rồi.",
					"loi": ["Bọn tôi đứng đây từ nửa đêm. Trên đài của cô có ấm không?"]}]},
		],
		"tra": {"canh": DAI, "nut": "TruongLaoGhi", "ten": "Trưởng Lão Ghi Danh", "cau": "Đường qua Đồng Tuyết thông rồi ạ.",
			"loi": ["Tốt quá. Lính Thiên Cương có nói gì với cô không?", [TEN, "Họ không cảm ơn."], "Thì có ai cảm ơn họ bao giờ đâu."]}},
	{"ma": "nguoi_thua", "ten": "Những người đã thua", "kn": 600,
		"giao": {"canh": DAI, "nut": "TruongLaoGhi", "ten": "Trưởng Lão Ghi Danh", "cau": "Bao giờ thì cháu lên đài ạ?",
			"loi": ["Còn sớm. Mà kiếm cô mẻ một vết kìa, chắc cắn phải răng sói.", "Qua Phố Rèn Kiếm mài lại đi. Bên đó khối người quen cô."]},
		"buoc": [
			{"loai": "noi", "hud": "Những người chào cô", "nguoi": [
				{"canh": PHO_REN, "nut": "DeTuKiemGay", "ten": "Đệ Tử Ôm Kiếm Gãy", "cau": "Kiếm của anh gãy lâu chưa?",
					"loi": ["Ba năm. Gãy trên đài, lúc đấu với cô. Cô không nhận ra ta à?"],
					"hoi": [["Xin lỗi. Anh tên gì nhỉ?", ["Thôi, không sao đâu. Hôm ấy cô đánh đẹp lắm."]], ["Sao anh không mua thanh mới?", ["Thầy ta trao cho đấy. Mua mới thì đâu phải nó nữa."]]]},
				{"canh": PHO_REN, "nut": "NvBanKiemCu",
					"loi": ["Yến Sương! Hồi ấy tôi thua cô, về mở hàng bán kiếm, sống cũng được lắm.", "Cô có nhớ tôi không?"],
					"hoi": [["Nhớ chứ.", ["Thế tôi tên gì?", "...Thôi, tôi đùa. Cô gặp nhiều người quá mà."]], ["Tôi không nhớ. Xin lỗi anh.", ["Ừ. Cô nói thật thế là quý rồi."]]]},
				{"canh": PHO_REN, "nut": "ThoRenLeu", "ten": "Thợ Rèn Trong Lều", "cau": "Anh vừa gọi tôi à?",
					"loi": ["Tôi trụ được mười nhịp thở trước mặt cô đấy! Kể cả xóm nghe suốt ba năm nay.", [TEN, "À... vâng. Chào anh."]]},
			]},
		],
		"tra": {"canh": PHO_REN, "nut": "ThoRen1", "ten": "Thợ Rèn", "cau": "Cho tôi lấy kiếm.",
			"loi": ["Kiếm của cô đây. Cả ba người kia đều chào cô, cô quen hết à?", [TEN, "Tôi từng thắng họ."], "Thế họ tên gì?"],
			"hoi": [["...", ["Ừ. Tôi hỏi vậy thôi."]], ["Tôi không hỏi.", ["Lần sau hỏi đi. Mất có một câu."]]]}},
	{"ma": "giu_dai", "ten": "Người giữ đài", "kn": 1200,
		"giao": {"canh": DAI, "nut": "TruongLaoGhi", "ten": "Trưởng Lão Ghi Danh", "cau": "Cháu lên đài đây ạ.",
			"loi": ["Ba người xin thách cô, đánh liền một mạch.", "Người giữ đài thì không được nghỉ lấy hơi đâu nhé."]},
		"buoc": [
			{"loai": "ha", "canh": DAI, "quai": ["nv_cong_tu"], "so": 1, "dau": true, "hud": "Người 1: Công tử họ Kim", "cho": Vector3(3.5, 0, -4.5), "lui": Vector3(-3, 0, -4.5),
				"nhac": "Máu không hồi giữa ba trận. Né được nhát nào hay nhát ấy.", "tha": [["nv_cong_tu", Vector3(3.5, 0, -4.5)]]},
			{"loai": "ha", "canh": DAI, "quai": ["nv_van_kiem"], "so": 1, "dau": true, "khong_hoi": true, "hud": "Người 2: Đệ tử Vạn Kiếm", "cho": Vector3(3.5, 0, -4.5), "lui": Vector3(-3, 0, -4.5),
				"nhac": "Đệ tử cùng phái. Hắn lướt tới thì lách sang bên.", "tha": [["nv_van_kiem", Vector3(3.5, 0, -4.5)]]},
			{"loai": "ha", "canh": DAI, "quai": ["nv_thien_cuong"], "so": 1, "dau": true, "khong_hoi": true, "hud": "Người 3: Thiên Cương", "cho": Vector3(3.5, 0, -4.5), "lui": Vector3(-3, 0, -4.5),
				"nhac": "Người cuối. Thương dài, đừng đứng thẳng trước mũi.", "tha": [["nv_thien_cuong", Vector3(3.5, 0, -4.5)]],
				"nua": [["Lính Thiên Cương Môn", "Cô đánh đẹp thật. Mà trên tường thành chẳng ai đứng đợi cho cô né đâu."], ["Thiết Hoành", "Này, trên đài không nói móc! Đánh đi!"]]},
		],
		"tra": {"canh": DAI, "nut": "NvTrongTai", "ten": "Trọng Tài",
			"loi": ["Ba trận, cô không rời đài nửa bước! Còn một người nữa vừa thắng đủ ba trận, muốn gặp cô.", [TEN, "Ai vậy?"], "Thẩm Dạ, ở Kiếm Trủng. Chào nhau theo lệ đi."]}},
	{"ma": "nho_ten", "ten": "“Nhớ tên ta không?”", "kn": 1200, "tu_tra": true, "giu": "Người dân còn kẹt trong sân. Không bỏ đi lúc này được!",
		"giao": {"canh": DAI, "nut": "NvThamDa", "ten": "Thẩm Dạ",
			"loi": ["Xin chỉ giáo.", [TEN, "Mời."]]},
		"buoc": [
			{"loai": "nghe", "canh": DAI, "hud": "Có chuyện rồi!", "nhin": Vector3(0, 0, -6),
				"loi": [["Tiếng Trong Đám Đông", "Khói! Phía Kiếm Trủng có khói!"], ["Thiết Hoành", "Bà nhanh chân hơn. Đi đi."], [TEN, "Sư phụ? Sư phụ đi đâu vậy?"]]},
			{"loai": "ha", "canh": DAI, "quai": ["nv_ma_cung"], "so": 6, "kn": 4450, "hoang": DAI, "hud": "Hạ lính Hắc Vực", "cho": Vector3(0, 0, 6), "lui": Vector3(0, 0, -4),
				"do": "Hàn Liệt kéo bạn ra sau hàng người.", "nhac": "Lính Hắc Vực xông vào khán đài!",
				"tha": [["nv_ma_cung", Vector3(-9, 0, 5)], ["nv_ma_cung", Vector3(9, 0, 5)], ["nv_ma_cung", Vector3(-3, 0, 6.6)], ["nv_ma_cung", Vector3(3, 0, 6.6)], ["nv_ma_cung", Vector3(-12, 0, 8)], ["nv_ma_cung", Vector3(12, 0, 8)]]},
			{"loai": "nghe", "canh": DAI, "hoang": DAI, "hud": "Kẻ cầm lưỡi hái",
				"loi": [["Đồng Vũ", "Ba năm trước, cũng trên đài này, ngươi thắng ta."], ["Đồng Vũ", "Nhớ tên ta không?"], [TEN, "..."]]},
			{"loai": "kich", "canh": DAI, "hoang": DAI, "cho": Vector3(0, 0, -5), "lui": Vector3(0, 0, 7.4), "hud": "Giữ chân hắn", "kich": CAM_CU, "do": "Hàn Liệt kéo bạn ra, nghỉ một hơi rồi vào lại."},
			{"loai": "nghe", "canh": DAI, "hud": "Hắn quay đi", "vang": DAI, "tru": LINH_GAC,
				"loi": [[TEN, "Mình không nhớ. Nghĩ mãi cũng không nhớ."], [TEN, "Áo mình rách rồi."]]},
		]},
	{"ma": "ghe_trong", "ten": "Chiếc ghế trống", "kn": 2500, "tu_tra": true, "vang": DAI, "tru": LINH_GAC,
		"giao": {"canh": DAI, "nut": "NvHanLiet", "ten": "Hàn Liệt",
			"loi": ["Đứng được thì giúp một tay. Bốn người còn kẹt trong sân, phải đưa lên Kim Điện.", "Họ đau, đi chậm lắm. Yêu thú lại đuổi sau lưng, cô đừng chạy trước."]},
		"buoc": [
			{"loai": "kich", "canh": DAI, "cho": Vector3(0, 0, 7), "lui": Vector3(0, 0, 8), "hud": "Đưa người bị thương đi", "kich": DUA_DAN, "do": "Hàn Liệt kéo bạn ra. Người bị thương đang chờ, quay lại đón họ.",
				"giu": "Còn người bị thương trong sân. Đưa họ lên Kim Điện đã!",
				"bao": "Đón người bị thương rồi dẫn lên cổng bắc. Họ đi chậm, quay lại chặn yêu thú.", "hud_don": "Đón người bị thương", "hud_dan": "Dẫn lên cổng bắc", "nhanh": 4.2,
				"keu": ["Chân tôi...", "Cô ơi!", "Đừng bỏ tôi!"], "theo": ["Tôi đi được.", "Cảm ơn cô!", "Chậm thôi nhé!"],
				"cong": Vector3(0, 0, -14.0),
				"dan": [["bi_thuong", Vector3(-6, 0, 7.4)], ["thi_sinh_nu", Vector3(-11.8, 0, 4.6)], ["bi_thuong", Vector3(6, 0, 7.4)], ["thu_sinh", Vector3(12, 0, 7)]],
				"dot": [[1, [["khi", Vector3(-6, 0, 1)]]], [2, [["khi", Vector3(5, 0, 2)], ["khi", Vector3(-5, 0, 1)]]], [4, [["coc", Vector3(-4, 0, 3)], ["khi", Vector3(4, 0, 3)]]]]},
			{"loai": "noi", "hud": "Vào Kim Điện", "vang": KIM_DIEN, "tru": ["GacDien0", "GacDien1", "GacBac0", "GacBac1", "QuanVan", "LinhTuan"], "nguoi": [
				{"canh": KIM_DIEN, "nut": "QuanVan", "ten": "Quan Ghi Sổ", "cau": "Tôi đưa người bị thương tới.",
					"loi": ["Đặt họ nằm bên kia. Còn sư phụ cô đâu? Cả thành đang tìm bà ấy."],
					"hoi": [["Tôi không biết.", ["Không biết... Tôi ghi vào sổ vậy nhé."]], ["Bà ấy có lý do.", ["Lý do gì thì cô phải nói tôi mới ghi được chứ."]]]},
				{"canh": KIM_DIEN, "nut": "LinhTuan", "ten": "Lính Tuần", "cau": "Ngoài kia sao rồi?",
					"loi": ["Ông Thiết Hoành chết ở chân thành rồi. Chết đứng.", "Lúc ấy sư phụ cô ở đâu?"],
					"hoi": [["...", ["Cô cũng không trả lời được, phải không?"]], ["Bà không bỏ chạy.", ["Tôi nhìn thấy bà ấy chạy. Bằng mắt tôi."]]]},
				{"canh": KIM_DIEN, "nut": "GacBac0", "ten": "Lính Gác Điện", "cau": "Cho tôi vào trong được không?",
					"loi": ["Vào đi. Mà cô ơi, sư phụ cô có về nữa không?"]}]},
			{"loai": "xem", "hud": "Hai chiếc ghế", "vang": KIM_DIEN, "tru": ["GacDien0", "GacDien1", "GacBac0", "GacBac1", "QuanVan", "LinhTuan"], "vat": [{"canh": KIM_DIEN, "nut": "NvGhe", "cho": Vector3(5.2, 0, 4.6), "hinh": "", "chu": "E  Nhìn chiếc ghế", "xa_them": 0.6,
				"loi": [[TEN, "Ghế bên kia, ông ấy không ngồi nữa. Ghế bên này thì chưa biết."], [TEN, "Sư phụ dạy mình trả lời bằng kiếm. Câu này thì kiếm nào trả lời được."]]}]},
		]},
	{"ma": "nam_vong", "ten": "Năm vòng vàng", "kn": 4250, "tu_nhan": true, "tu_tra": true, "sang": [VO_DUONG, "dem"], "vang": VO_DUONG,
		"giao": {"canh": VO_DUONG, "ten": "quyển sổ", "cho": Vector3(-5, 0, 13)},
		"buoc": [
			{"loai": "xem", "hud": "Lật sổ ghi danh", "vat": [{"canh": VO_DUONG, "nut": "NvSo", "cho": Vector3(-5, 0, 13), "hinh": "so_sach", "chu": "E  Lật sổ ba năm trước",
				"loi": [[TEN, "Sổ ghi danh ba năm trước. Cột bên trái là người thắng. Trang nào cũng có tên mình."], [TEN, "Cột bên phải... Đồng Vũ. Thua ngay trận đầu."], [TEN, "Vậy là mình đã đứng trước mặt anh ta, và không hỏi lấy một câu."]]}]},
			{"loai": "kich", "canh": VO_DUONG, "cho": Vector3(0, 0, 14), "hud": "Tập chiêu 2", "kich": COC, "kieu": "vong", "thang": 1.1,
				"bo": [[Vector3(-3.0, 0, 0), Vector3(-1.5, 0, 0), Vector3(0, 0, 0), Vector3(1.5, 0, 0), Vector3(3.0, 0, 0)]],
				"nhac": "Bấm 2: Ngũ Hoàn Kiếm Vũ. Đứng ở một đầu, quay mặt vào năm vòng rồi bay xuyên qua.", "sai": "Chưa đủ năm vòng. Đứng thẳng hàng với cả năm rồi thử lại.",
				"dong": "Bay xuyên %d/%d vòng",
				"moi": {"hud": "Tập chiêu 5", "chieu": 4, "tre": 1.0, "nhac": "Bấm 5: Nhất Kiếm Phân Sơn. Đứng ở một đầu, quay mặt vào năm vòng rồi bổ một kiếm trúng hết.", "dong": "Kiếm xuyên %d/%d vòng"}},
			{"loai": "nghe", "canh": VO_DUONG, "hud": "Một cái tên", "loi": [[TEN, "Đồng Vũ. Lần sau gặp, tôi sẽ gọi đúng tên anh."]]},
		]},
]
