extends RefCounted
## Tuyến nhiệm vụ cấp 1-5 của Đan Hà (Đao nữ). Sườn: docs/nhiem_vu/so_bo_19_nguoi.md; cốt truyện: docs/truyen_nhan_vat/vung_hoa.md. Cách viết một nhiệm vụ: đầu tệp nhiem_vu.gd.

const TEN := "Đan Hà"
const NUI := "res://canh/hoa/phuong_hoang_son/phuong_hoang_son.tscn"
const BIEN := "res://canh/hoa/bien_lua/bien_lua.tscn"
const CHO_CAT := "res://canh/hoa/cho_sa_mac/cho_sa_mac.tscn"
const HOANG_SA := "res://canh/hoa/hoang_sa/hoang_sa.tscn"
const PHO := "res://canh/hoa/pho_da_do/pho_da_do.tscn"
const DT := "res://canh/hoa/dau_truong/dau_truong.tscn"
const COC := "res://ui/nhiem_vu/kich_coc.gd"
const MAT_SAU := [["nhip_tiep", DT, ["ViemBa"]]]

const NGUOI := {
	"NvKeoRa": {"ten": "Giáo Đầu", "cd": "giao_dau", "anh": "giao_dau", "canh": BIEN, "cho": Vector3(-36.5, 0, -9.0), "huong": "phai",
		"tu": ["lan_muoi", -1], "den": ["lan_muoi", 4], "loi": ["Bỏng thì hô lên, ta vào kéo. Chín lần rồi, ta quen tay."]},
}
const BAY := []

const NHIEM_VU := [
	{"ma": "lan_muoi", "ten": "Lần thứ mười", "kn": 100, "tu_nhan": true, "tu_tra": true, "sang": [BIEN, "hoi_tuong"], "dua_toi": [BIEN, "Tay"],
		"giao": {"canh": NUI, "ten": "Biển Lửa", "cho": Vector3(-33, 0, 18.4)},
		"buoc": [
			{"loai": "nghe", "canh": BIEN, "cho": Vector3(-36, 0, -12), "hud": "Trước biển lửa",
				"loi": [[TEN, "Năm ấy mình hai mốt tuổi. Chín lần bước vào, chín lần người ta kéo mình ra."], ["Giáo Đầu", "Lại nữa à? Vết bỏng tháng trước còn chưa liền da."], [TEN, "Nằm dưỡng thương, con nhìn nó suốt. Lửa cũng thở. Phồng lên, rồi hạ xuống."]]},
			{"loai": "kich", "canh": BIEN, "cho": Vector3(-34, 0, -12), "hud": "Qua lửa", "kich": "res://ui/nhiem_vu/kich_lua_tho.gd", "hang": 5, "cach": 3.4, "rong": 2.6,
				"nhac": "Lửa phồng lên rồi hạ xuống. Đợi hàng trước mặt hạ hẳn rồi hãy bước qua."},
			{"loai": "kich", "canh": BIEN, "cho": Vector3(-8, 0, -11), "hud": "Tập chiêu 1", "kich": COC, "chieu": 0,
				"bo": [[Vector3(-1.2, 0, 0), Vector3(0, 0, 0.5), Vector3(1.2, 0, 0)]],
				"nhac": "Tà áo không cháy. Bấm 1: Hoa Sắt, trúng cả ba cọc trong một lần.", "sai": "Chưa đủ ba cọc. Đứng gần hơn rồi thử lại.", "dong": "Chiêu 1 trúng %d/%d cọc",
				"moi": {"bo": [[Vector3(-1.2, 0, 0)], [Vector3(0, 0, 0.5)], [Vector3(1.2, 0, 0)]], "dem_tu": 1, "nhac": "Tà áo không cháy. Bấm 1: Nung Đao, chém lần lượt ba cọc.", "sai": "Hụt rồi. Đứng gần hơn rồi thử lại.", "dong": "trúng %d/%d cọc"}},
			{"loai": "nghe", "canh": BIEN, "hud": "Bên kia biển lửa",
				"loi": [["Giáo Đầu", "Ba mươi năm ta đứng canh ở đây. Chưa thấy ai nhắm mắt mà đi qua."], [TEN, "Mở mắt thì sợ. Nhắm mắt thì nghe được nó thở."], ["Giáo Đầu", "Nghe lửa thì giỏi đấy. Còn nghe người thì con dở lắm."]]},
		]},
	{"ma": "vong_vang", "ten": "Vòng vàng", "kn": 250,
		"giao": {"canh": NUI, "nut": "GiaoDauDao", "ten": "Giáo Đầu", "cau": "Con về rồi đây.",
			"loi": ["Đội vòng vàng rồi thì phải ra dáng sư tỷ một chút.", "Đi một vòng thăm người ta đi. Nghe họ nói, đừng có cãi."]},
		"buoc": [
			{"loai": "noi", "hud": "Thăm người trong núi", "nguoi": [
				{"canh": NUI, "nut": "BeTapDao", "ten": "Bé Tập Đao", "cau": "Đao cầm ngược rồi kìa.",
					"loi": ["Sư tỷ! Sư tỷ cho em sờ vòng vàng cái. Mai em cũng đi qua biển lửa!"],
					"hoi": [["Mười hai tuổi mới được đi.", ["Sư tỷ mười hai tuổi đi được ba bước đã khóc mà. Giáo Đầu kể rồi!"]], ["Đừng có đi. Bỏng đấy.", ["Sư tỷ bỏng chín lần có sao đâu. Sao em lại không được?"]]]},
				{"canh": NUI, "nut": "ThuocBong", "ten": "Cô Thuốc Bỏng", "cau": "Tôi hết bỏng rồi.",
					"loi": ["Ngồi xuống. Tháo vòng ra ta coi. Đấy, vàng gặp nóng thì cháy cả trán.", "Chín lần ta bôi thuốc cho cô, chín lần dặn nghỉ một tháng. Cô nằm được mấy hôm?"],
					"hoi": [["Ba hôm.", ["Hai. Ta đếm mà. Cô chẳng bao giờ nghe hết câu của ta."]], ["Nằm lâu quên nhịp.", ["Có người đốt cả bàn tay mà vẫn cãi hay như cô, ta mới thấy lần đầu."]]]},
				{"canh": NUI, "nut": "DeTuNhaPhai", "ten": "Đệ Tử Phượng Hoàng Sơn", "cau": "Trong nhà phái có chuyện gì à?",
					"loi": ["Có đâu. Tôi canh cái ghế giữa. Đoàn trưởng xuống Đấu Trường rồi, ngày tuyển người mà.", "Hôm trước ông ngồi đây nhìn vòng vàng của cô, nói: con bé này rồi sẽ ngồi ghế này đấy. Mà nó phải học nghe đã."]}]},
		],
		"tra": {"canh": NUI, "nut": "GiaoDauDao", "ten": "Giáo Đầu", "cau": "Con thăm hết rồi.",
			"loi": ["Rồi họ nói gì?", [TEN, "Họ nói con không chịu nghe ai."], "Thế con nói sao?", [TEN, "Con cãi."], "...Ừ. Biết ngay mà."]}},
	{"ma": "ruou_chua_len", "ten": "Rượu chưa lên núi", "kn": 400,
		"giao": {"canh": NUI, "nut": "GiaoDauDao", "ten": "Giáo Đầu", "cau": "Còn việc gì nữa không?",
			"loi": ["Có. Đoàn chở rượu cho tiệc tuyển người trễ hai ngày rồi. Ra Chợ Sa Mạc hỏi thử xem.", "Đi qua Phố Đá Đỏ, cổng tây là chợ."]},
		"buoc": [
			{"loai": "noi", "hud": "Hỏi người trông lạc đà", "nguoi": [{"canh": CHO_CAT, "nut": "CoiLacDa", "ten": "Người Trông Lạc Đà", "cau": "Đoàn chở rượu đâu rồi ông?",
				"loi": ["Kẹt ngoài Hoàng Sa. Bọ cạp làm tổ đúng giữa đường, lạc đà không con nào chịu bước.", "Con bọ cạp ấy có nhịp cả đấy. Nó cong đuôi lên, chích, rồi mới hạ xuống."],
				"hoi": [["Cong lên thì lùi, hạ xuống thì chém.", ["Đúng rồi. Cô học ở đâu thế?"]], ["Như lửa ấy nhỉ.", ["Lửa hay bọ cạp thì cũng đốt như nhau thôi cô."]]]}]},
			{"loai": "ha", "canh": HOANG_SA, "quai": ["bo_cap"], "so": 5, "hud": "Hạ bọ cạp cát", "cho": Vector3(-6, 0, 10), "lui": Vector3(-8, 0, 26), "luat": {"kieu": "nhip"}, "do": "Cát nóng rát lưng. Đứng dậy đi.",
				"nhac": "Con nào cũng thở. Lúc nó hạ hơi thì chém đau gấp đôi, lúc đang phồng thì như chém vào lửa.",
				"tha": [["bo_cap", Vector3(-10, 0, 11)], ["bo_cap", Vector3(-3, 0, 9)], ["bo_cap", Vector3(2, 0, 12)], ["bo_cap", Vector3(-7, 0, 5)], ["bo_cap", Vector3(1, 0, 4)]]},
		],
		"tra": {"canh": CHO_CAT, "nut": "CoiLacDa", "ten": "Người Trông Lạc Đà", "cau": "Đường thông rồi.",
			"loi": ["Đoàn rượu vừa về tới, may quá! Họ gánh lên núi ngay đây.", "Mà cô không xuống Đấu Trường à? Đoàn trưởng của cô đang ở đó, nghe nói ngóng ai cả buổi."]}},
	{"ma": "xuong_nui", "ten": "Xuống núi", "kn": 600,
		"giao": {"canh": DT, "nut": "ViemBa", "ten": "Viêm Bá", "cau": "Thầy, con tới rồi.",
			"loi": ["Tới rồi thì đứng cạnh ta. Hôm nay đứng nhìn thôi.", [TEN, "Con không xuống tận đây để đứng nhìn."], "Thế thì đi một vòng, nghe xem người ta nói gì về phái mình. Về kể lại, rồi ta tính."]},
		"buoc": [
			{"loai": "noi", "hud": "Nghe chuyện dưới phố", "nguoi": [
				{"canh": PHO, "nut": "ThoRenDao", "ten": "Thợ Rèn Đao", "cau": "Đao Phượng Hoàng rèn ở đây phải không?",
					"loi": ["Thanh của cô thì đúng là ta rèn. Người phái cô mua đao xong là đi khoe, chưa ai hỏi ta rèn có mệt không."],
					"hoi": [["Có mệt không?", ["Ha! Mệt chứ. Cô là người đầu tiên hỏi đấy."]], ["Đao tốt thì phải khoe chứ.", ["Đấy, lại một người nữa."]]]},
				{"canh": PHO, "nut": "KeoGau", "ten": "Người Kéo Gàu", "cau": "Chú thấy phái Phượng Hoàng thế nào?",
					"loi": ["Đánh thì đẹp. Nhưng lúc nào cũng tranh nói trước.", "Nước giếng thì phải đợi nó dâng. Người mà không biết đợi thì chỉ kéo được gàu không."]}]},
			{"loai": "noi", "hud": "Gặp Dạ Hồng Liên", "nguoi": [{"canh": DT, "nut": "DaHongLien", "ten": "Dạ Hồng Liên", "cau": "Bà cũng tới xem à?",
				"loi": ["Cô bé vòng vàng. Thầy cô khoe cô với ta mấy lần rồi, tuy ông ấy không nhận là khoe."],
				"hoi": [["Phái bà toàn đánh lén.", ["Còn phái cô toàn đánh cho người ta xem. Ngồi cạnh nhau hai mươi năm, bọn ta vẫn cãi đúng câu ấy."]], ["Thầy tôi nói gì?", ["Rằng cô nghe được lửa thở mà không nghe được câu nào của ông. Ông ấy lo đấy."]]]}]},
		],
		"tra": {"canh": DT, "nut": "ViemBa", "ten": "Viêm Bá", "cau": "Con nghe hết rồi.",
			"loi": ["Nghe được gì?", [TEN, "Nghe là con phải lên đài cho họ hết nói."], "...Ta bảo con nghe, đâu phải bảo con cãi bằng đao. Thôi được. Đi ghi danh đi."]}},
	{"ma": "truoc_ca_san", "ten": "Trước mặt cả sân", "kn": 1200,
		"giao": {"canh": DT, "nut": "NguoiXuongTran", "ten": "Người Xướng Trận", "cau": "Ghi tên tôi: Đan Hà.",
			"loi": ["Vòng vàng của Phượng Hoàng Sơn! Cả sân đợi cô từ sáng tới giờ.", "Ba trận liền. Thầy cô ngồi ngay trên kia đấy."]},
		"buoc": [
			{"loai": "ha", "canh": DT, "quai": ["nv_dau_si"], "so": 1, "dau": true, "luat": {"kieu": "nhip"}, "hud": "Trận 1: Đấu sĩ", "cho": Vector3(3.5, 0, 3), "lui": Vector3(-3.5, 0, 3),
				"nhac": "Người ta cũng thở. Đợi hắn hạ hơi rồi chém.", "tha": [["nv_dau_si", Vector3(3.5, 0, 3)]]},
			{"loai": "ha", "canh": DT, "quai": ["nv_tieu"], "so": 1, "dau": true, "luat": {"kieu": "nhip"}, "hud": "Trận 2: Tiêu Xích Viêm", "cho": Vector3(3.5, 0, 3), "lui": Vector3(-3.5, 0, 3),
				"nhac": "Đệ tử Xích Viêm Giáo ném từ xa. Lướt vào thật gần.", "tha": [["nv_tieu", Vector3(3.5, 0, 3)]]},
			{"loai": "ha", "canh": DT, "quai": ["nv_dau_si_gia"], "so": 1, "dau": true, "luat": {"kieu": "nhip"}, "hud": "Trận 3: Đấu sĩ già", "cho": Vector3(3.5, 0, 3), "lui": Vector3(-3.5, 0, 3),
				"nhac": "Trận cuối.", "tha": [["nv_dau_si_gia", Vector3(3.5, 0, 3)]],
				"nua": [["Đấu Sĩ Già", "Cô bé nghe được hơi thở của ta à? Vậy ta nín thở thử xem!"]]},
		],
		"tra": {"canh": DT, "nut": "ViemBa", "ten": "Viêm Bá", "cau": "Thầy thấy chưa?",
			"loi": ["Thấy. Ba trận, không trận nào con phải nhìn lên hỏi ta.", "Lần sau nhìn lên một cái. Không phải để hỏi, để ta biết con còn nhớ có ta ở đây."],
			"hoi": [["Con nhớ mà.", ["Ừ. Thế là được rồi."]], ["Nhìn lên thì mất nhịp.", ["Cái con bé này..."]]]}},
	{"ma": "nhip_tiep", "ten": "Nhịp tiếp theo", "kn": 1200, "tu_tra": true, "giu": "Thầy còn ở trên sân. Mình không đi đâu cả.", "cat": [DT, ["ViemBa"]],
		"giao": {"canh": DT, "nut": "DeTuDaoXem", "ten": "Đệ Tử Phượng Hoàng Sơn", "cau": "Sao cả sân im vậy?",
			"loi": ["Sư tỷ! Có người kéo xích đi thẳng ra giữa sân. Hắn đòi đánh trận thứ một trăm với thầy.", "Thầy bước xuống rồi. Thầy bảo không ai được theo."]},
		"buoc": [
			{"loai": "nghe", "canh": DT, "hud": "Hắn đòi trận thứ trăm", "nhin": Vector3(0, 0, 3),
				"loi": [["Viêm Bá", "Ta nợ ngươi trận này."], [TEN, "Thầy! Để con đánh!"], ["Viêm Bá", "Đan Hà. Đứng yên đó. Lần này nghe ta một lần thôi."]]},
			{"loai": "kich", "canh": DT, "cho": Vector3(0, 0, 3), "lui": Vector3(0, 0, 9), "hud": "Trận thứ một trăm", "kich": "res://ui/nhiem_vu/kich_tran_tram.gd"},
			{"loai": "kich", "canh": DT, "kn": 4450, "cho": Vector3(0, 0, 3), "lui": Vector3(-12, 0, 18.6), "hud": "Đánh Chín Mươi Chín", "kich": "res://ui/nhiem_vu/kich_tran_thua.gd",
				"trum": "nv_chin_muoi_chin", "phu": [["nv_viem_ba", Vector3(-4.6, 0, -1.0), true, "nam"]], "nhac": "Không nghe được gì cả. Hắn không thở theo nhịp nào hết!",
				"noi": ["Ngươi nghe cái gì vậy?", "Ta tắt thở từ năm năm trước rồi.", "..."]},
			{"loai": "nghe", "canh": DT, "hud": "Sau trận đấu",
				"loi": [[TEN, "Nhịp tiếp theo là gì..."], [TEN, "Thầy ơi. Con không nghe được gì hết."]]},
		]},
	{"ma": "ai_cam_dau", "ten": "Ai cầm đầu", "kn": 2500,
		"giao": {"canh": DT, "nut": "DeTuDaoXem", "ten": "Đệ Tử Phượng Hoàng Sơn", "cau": "Người của mình còn đủ không?",
			"loi": ["Bị thương năm người. Chưa ai dám nhúc nhích, ai cũng nhìn sư tỷ.", "Lính Hắc Vực còn lẩn trong sân. Sư tỷ... giờ mình làm gì?", [TEN, "Đưa người về núi. Đi theo ta."]]},
		"buoc": [
			{"loai": "kich", "canh": DT, "giu": "Còn người bị thương trong sân.", "cho": Vector3(0, 0, 18), "lui": Vector3(0, 0, 24), "cong": Vector3(0, 0, 34), "hud": "Đưa người ra cổng nam", "kich": "res://ui/nhiem_vu/kich_dua_dan.gd", "do": "Đệ tử xốc bạn dậy.",
				"bao": "Lại gần người bị thương thì họ theo bạn. Dẫn họ ra cổng nam.", "hud_don": "Đón người bị thương", "hud_dan": "Dẫn ra cổng nam", "vao": "Ra rồi!",
				"dan": [["de_tu_dao", Vector3(-16, 0, 2)], ["de_tu_dao_nu", Vector3(-14, 0, 9)], ["bi_thuong", Vector3(15, 0, 4)], ["de_tu_dao", Vector3(16, 0, 9)], ["de_tu_dao_nu", Vector3(4, 0, 18)]],
				"dot": [[2, [["nv_ma_cung", Vector3(-4, 0, 1)], ["nv_ma_cung", Vector3(4, 0, 1)]]], [5, [["nv_ma_cung", Vector3(-4, 0, 2)], ["nv_ma_cung", Vector3(4, 0, 2)], ["nv_ma_cung", Vector3(0, 0, -4)]]]],
				"theo": ["Sư tỷ!", "Tôi đi được.", "Theo sư tỷ!"], "keu": ["Sư tỷ ơi...", "Thầy đâu rồi?", "Còn ai không?"]},
			{"loai": "kich", "canh": NUI, "cho": Vector3(-8, 0, 0), "hud": "Về núi trả lời mọi người", "kich": "res://ui/nhiem_vu/kich_hoi_nhanh.gd", "giay": 7.0,
				"nhac": "Ai cũng hỏi một lúc. Bấm 1, 2, 3 mà trả lời ngay, đừng để họ đợi.",
				"cau": [
					{"ai": "Giáo Đầu", "hinh": "giao_dau", "hoi": "Đêm nay ai gác cổng núi?", "giuc": "Đan Hà! Ai gác?", "dap": [["Con gác.", "Rồi mai con cũng gác à?"], ["Chia ba phiên, người lành gác trước.", "Được. Ta đi gọi họ."], ["Đóng cổng, không cần gác.", "...Ừ. Thì đóng."]]},
					{"ai": "Đệ tử", "hinh": "de_tu_dao", "hoi": "Mình đi báo thù cho thầy chưa?", "giuc": "Sư tỷ nói gì đi!", "dap": [["Chưa. Chôn thầy trước.", "...Vâng, sư tỷ."], ["Đi. Nhưng không phải đêm nay.", "Chúng em mài đao đợi."], ["Thầy chết đúng luật. Không ai được đi.", "Sư tỷ nói thế mà nghe được à!"]]},
					{"ai": "Bé Tập Đao", "hinh": "be_dao", "hoi": "Giờ ai là đoàn trưởng ạ?", "giuc": "Sư tỷ ơi?", "dap": [["Ta. Cho tới khi có người giỏi hơn.", "Vậy thì chắc lâu lắm ạ."], ["Chưa ai cả.", "Em tưởng là sư tỷ..."], ["Em muốn làm không?", "Không ạ. Ghế đó cao quá."]]}]},
		],
		"tra": {"canh": NUI, "nut": "GiaoDauDao", "ten": "Giáo Đầu", "cau": "Con trả lời có đúng không ạ?",
			"loi": ["Ta không biết. Chắc cũng chẳng ai biết.", "Nhưng con đã trả lời. Lúc này người ta cần có tiếng đáp lại, hơn là đáp đúng."]}},
	{"ma": "cam_co", "ten": "Cắm cờ", "kn": 4250, "tu_nhan": true, "tu_tra": true, "sang": [NUI, "dem"], "vang": NUI,
		"giao": {"canh": NUI, "ten": "bậc cao nhất", "cho": Vector3(0, 0, -15)},
		"buoc": [
			{"loai": "xem", "hud": "Nhìn chiếc ghế giữa", "vat": [{"canh": NUI, "nut": "NvGhe", "cho": Vector3(-4.2, 4.6, -24.6), "hinh": "", "chu": "E  Nhìn ghế giữa", "xa_them": 1.4, "o_lai": true,
				"loi": [[TEN, "Ghế này rộng quá."], [TEN, "Thầy ngồi có bao giờ dựa lưng đâu. Giờ mình mới để ý."]]}]},
			{"loai": "kich", "canh": NUI, "cho": Vector3(0, 0, -15), "hud": "Cắm cờ trên bậc cao", "kich": COC,
				"bo": [[Vector3(-1.4, 0, -0.8), Vector3(1.4, 0, -0.8), Vector3(-1.4, 0, 0.8), Vector3(1.4, 0, 0.8)]],
				"nhac": "Bậc cao nhất, cả vùng đều thấy. Bấm 2: Cờ Lửa, quật trúng cả bốn cọc rồi cắm cờ xuống.", "sai": "Chưa đủ bốn cọc. Đứng sát vào giữa hơn.", "dong": "Chiêu 2 trúng %d/%d cọc",
				"moi": {"hud": "Đốt lửa trên bậc cao", "nhac": "Bậc cao nhất, cả vùng đều thấy. Bấm 2: Vòng Than, quét trúng cả bốn cọc cho lửa cháy sáng."}},
			{"loai": "nghe", "canh": NUI, "hud": "Đứng dưới cờ",
				"moi": {"hud": "Đứng giữa vòng lửa", "loi": [[TEN, "Cả sa mạc nhìn thấy ngọn lửa này. Người của mình cũng thấy, kẻ kia cũng thấy."], [TEN, "Mai họ lại tới hỏi mình định làm gì."], [TEN, "Thầy ơi, con đang nghe đây. Thầy nói gì đi."]]},
				"loi": [[TEN, "Cả sa mạc nhìn thấy lá cờ này. Người của mình cũng thấy, kẻ kia cũng thấy."], [TEN, "Mai họ lại tới hỏi mình định làm gì."], [TEN, "Thầy ơi, con đang nghe đây. Thầy nói gì đi."]]},
		]},
]
