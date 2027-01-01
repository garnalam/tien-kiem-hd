extends RefCounted
## Tuyến nhiệm vụ cấp 1-5 của Đỗ Linh Chi (Côn nữ). Sườn: docs/nhiem_vu/so_bo_19_nguoi.md; cốt truyện: docs/truyen_nhan_vat/vung_moc.md. Cách viết một nhiệm vụ: đầu tệp nhiem_vu.gd.

const TEN := "Đỗ Linh Chi"
const CHO := "res://canh/moc/cho_thao_duoc/cho_thao_duoc.tscn"
const THUNG := "res://canh/moc/thung_lung_hoa/thung_lung_hoa.tscn"
const CONG := "res://canh/moc/cong_chinh/cong_chinh.tscn"
const DAI := "res://canh/moc/dai_tuyen_moc/dai_tuyen_moc.tscn"
const TRUC := "res://canh/moc/rung_truc_xanh/rung_truc_xanh.tscn"
const TRUC_BANG := "res://canh/moc/rung_truc_xanh/bang_mau.png"
const THU := "res://canh/moc/thu_oc/thu_oc.tscn"
const THU_BANG := "res://canh/moc/thu_oc/bang_mau.png"
const COC := "res://ui/nhiem_vu/kich_coc.gd"
const SAN := [Vector3(0, 0, 3.5), 7.0]
const DAU := ["DauConNam", "DauConNu", "CungThu"]
const MAT_SAU := [["quy_truoc_thay", DAI, ["CoBach", "PhongCuuNuong"]]]
const CAY := {"hinh": "luoi", "luoi": "res://canh/moc/thu_oc/cay_xanh.obj", "bang": THU_BANG, "to": 0.6}

const NGUOI := {
	"NvNguoiTrai": {"ten": "Người Truy Phong Trại", "cd": "cung_nu", "anh": "cung_nu", "canh": THU, "cho": Vector3(20, 0, 4), "huong": "phai",
		"tu": ["don", -1], "den": ["don", 1], "loi": ["Không ai được đụng vào mấy cái cây này."]},
	"NvPhuDon": {"ten": "Phu Đốn Cây", "cd": "ban_nam", "anh": "ban_nam", "canh": THU, "cho": Vector3(28, 0, 6), "huong": "trai",
		"tu": ["don", -1], "den": ["doc_ten", -1], "loi": ["Cô nói một tiếng là bọn tôi làm."]},
}
const BAY := [
	{"canh": THU, "tu": ["don", 0], "den": ["don", 0], "cho": Vector3(14, 0, 1), "hinh": "luoi", "luoi": CAY.luoi, "bang": THU_BANG, "to": 0.6},
	{"canh": THU, "tu": ["don", 0], "den": ["don", 0], "cho": Vector3(6, 0, 5), "hinh": "luoi", "luoi": CAY.luoi, "bang": THU_BANG, "to": 0.6},
	{"canh": THU, "tu": ["don", 0], "den": ["don", 0], "cho": Vector3(-2, 0, 1), "hinh": "luoi", "luoi": CAY.luoi, "bang": THU_BANG, "to": 0.6},
	{"canh": THU, "tu": ["doc_ten", 2], "den": ["doc_ten", 9], "cho": Vector3(16, 0, 3.4), "hinh": "luoi", "luoi": "res://canh/moc/thu_oc/con_0.obj", "bang": THU_BANG, "to": 0.4},
]

const NHIEM_VU := [
	{"ma": "sai_mot_ly", "ten": "Sai một ly", "kn": 100, "tu_nhan": true, "tu_tra": true, "sang": [THUNG, "hoi_tuong"], "vang": THUNG,
		"giao": {"canh": THUNG, "ten": "sân trước nhà chữa bệnh", "cho": Vector3(17, 0, -10.3)},
		"buoc": [
			{"loai": "nghe", "canh": THUNG, "cho": Vector3(17, 0, -10.3), "hud": "Mười tuổi, học huyệt",
				"loi": [["Ôn Hành", "Huynh bịt mắt rồi. Muội chạm đầu gậy vào đúng huyệt cho huynh."], [TEN, "Lỡ em chạm sai thì sao?"], ["Ôn Hành", "Sai một ly thì làm lại. Mình học chữa người trước, đánh người sau."]]},
			{"loai": "kich", "canh": THUNG, "cho": Vector3(17, 0, -10.3), "hud": "Chạm đúng huyệt", "kich": "res://ui/nhiem_vu/kich_dung_luc.gd", "lai_dau": true, "dong": "Chạm đúng huyệt %d/%d", "truot": "Sai một ly. Làm lại.",
				"dan": [["thu_sinh", Vector3(18.7, 0, -10.3), "xuong"]], "nhac": "Huyệt sáng lên trên người sư huynh. Vòng trắng khít vòng vàng thì bấm J.",
				"luot": [{"lau": 1.9, "cho": Vector3(18.7, 0, -10.2), "y": 1.5, "chu": "Vai. Đúng."}, {"lau": 1.7, "cho": Vector3(18.45, 0, -10.2), "y": 1.0, "chu": "Khuỷu tay. Đúng."}, {"lau": 1.5, "cho": Vector3(18.7, 0, -10.2), "y": 0.8, "chu": "Hông. Khá lắm."}, {"lau": 1.4, "cho": Vector3(18.6, 0, -10.2), "y": 0.4, "chu": "Đầu gối. Giỏi!"}]},
			{"loai": "kich", "canh": THUNG, "cho": Vector3(17, 0, -10.3), "hud": "Tập chiêu 1", "kich": COC, "chieu": 0,
				"bo": [[Vector3(-1.0, 0, 0), Vector3(1.0, 0, 0)]],
				"nhac": "Bấm 1: Phong Diệp Tảo. Quét một vòng, trúng cả hai cọc.", "sai": "Chưa đủ hai cọc. Hít thở đều, làm lại nào.", "dong": "Chiêu 1 trúng %d/%d cọc",
				"moi": {"bo": [[Vector3(-1.0, 0, 0)], [Vector3(1.0, 0, 0)]], "dem_tu": 1, "nhac": "Bấm 1: Chấn Căn. Dộng gậy cho rễ mọc lên, mỗi cọc một lần.", "sai": "Hụt rồi. Hít thở đều, làm lại nào.", "dong": "trúng %d/%d cọc"}},
			{"loai": "nghe", "canh": THUNG, "hud": "Bao nhiêu năm sau",
				"loi": [[TEN, "Sư huynh đi mấy năm rồi. Không ai nói vì sao."], [TEN, "Mình vẫn tập bài này mỗi sáng. Chưa sai ly nào."], [TEN, "Thôi, ra Chợ Thảo Dược phụ nhà thuốc đã. Chắc lại đông người chờ."]]},
		]},
	{"ma": "ba_thang", "ten": "Ba thang thuốc", "kn": 250,
		"giao": {"canh": CHO, "nut": "HocTroThuoc", "ten": "Học Trò Nhà Thuốc", "cau": "Hôm nay có mấy thang ạ?",
			"loi": ["Ba thang: an thần, ấm khớp, tiêu đờm. Muội gói giống nhau quá, giờ không nhớ gói nào của ai...", "Sư tỷ ra nghe họ kể bệnh rồi đưa giùm muội nhé? Sư tỷ nghe là biết liền mà."]},
		"buoc": [
			{"loai": "noi", "hud": "Đưa thuốc cho đúng", "nguoi": [
				{"canh": CHO, "nut": "KhachMuaLo", "ten": "Thư Sinh Mất Ngủ", "cau": "Anh thấy trong người thế nào?",
					"loi": ["Ta thức ba đêm rồi. Nằm xuống là chữ chạy trong đầu. Ho thì không, đau thì cũng không."],
					"hoi": [["Đưa thang an thần.", ["Uống trước khi ngủ? Vậy ta về ngủ ngay đây."]], ["Đưa thang tiêu đờm.", ["Ta có ho đâu cô? Cô nghe lại giùm."], false], ["Đưa thang ấm khớp.", ["Đầu gối ta khỏe mà. Chỉ có mắt là mở mãi."], false]]},
				{"canh": CHO, "nut": "KhachKhoai", "ten": "Bà Lão Đi Chợ", "cau": "Bà đứng lâu có mỏi không ạ?",
					"loi": ["Đêm qua trở trời, bà nằm nghe hai cái đầu gối nó kêu. Sáng ra bước xuống giường không nổi."],
					"hoi": [["Đưa thang an thần.", ["Bà ngủ được, cháu ạ. Đau quá mới thức thôi."], false], ["Đưa thang ấm khớp.", ["Ấm khớp hả? Ừ, đúng cái bà cần. Cảm ơn cháu."]], ["Đưa thang tiêu đờm.", ["Bà có ho đâu. Cháu nghe bà kể lại nhé?"], false]]},
				{"canh": CHO, "nut": "LaoGiaThuoc", "ten": "Ông Lão Giã Thuốc", "cau": "Ông ơi, nghỉ tay một chút.",
					"loi": ["Khụ... bụi thuốc bay vào họng cả tháng nay. Khụ khụ... ngủ thì ngủ được, mà ho thì ho hoài."],
					"hoi": [["Đưa thang ấm khớp.", ["Khụ... khớp ông còn giã thuốc tốt chán."], false], ["Đưa thang an thần.", ["Ông ngủ khỏe lắm. Khụ khụ... cái cổ này cơ."], false], ["Đưa thang tiêu đờm.", ["Đúng rồi. Lại còn thơm mùi vỏ quýt nữa."]]]}]},
		],
		"tra": {"canh": CHO, "nut": "HocTroThuoc", "ten": "Học Trò Nhà Thuốc", "cau": "Ba thang tới đúng ba người rồi ạ.",
			"loi": ["Sư tỷ giỏi quá! Cô chủ bảo ngày trước Ôn Hành sư huynh cũng ngồi nghe người ta kể bệnh như vậy.", [TEN, "Ta học huynh ấy mà."]]}},
	{"ma": "hai_thuoc", "ten": "Hái thuốc", "kn": 500,
		"giao": {"canh": CHO, "nut": "HocTroThuoc", "ten": "Học Trò Nhà Thuốc", "cau": "Cối trống không thế này à?",
			"loi": ["Hết lá để giã rồi! Người hái thuốc không dám vào Rừng Trúc, rắn với khỉ đầy ra.", "Sư tỷ đi hái giùm được không? Ba bụi thôi ạ."]},
		"buoc": [
			{"loai": "ha", "canh": TRUC, "quai": ["ran_truc", "khi"], "so": 5, "hud": "Mở lối vào rừng", "cho": Vector3(24, 0, 5), "lui": Vector3(36, 0, 4), "do": "Bạn tự nắn lại cổ tay rồi đứng dậy.",
				"nhac": "Một gậy đúng huyệt là chúng đổ. Rắn phun từ xa thì lướt vào sát.",
				"tha": [["ran_truc", Vector3(24, 0, 4)], ["khi", Vector3(20, 0, 8)], ["ran_truc", Vector3(15, 0, 5)], ["khi", Vector3(12, 0, 8)], ["ran_truc", Vector3(18, 0, 12)]]},
			{"loai": "xem", "hud": "Hái ba bụi thuốc", "vat": [
				{"canh": TRUC, "nut": "NvLa1", "cho": Vector3(24, 0, 9), "hinh": "luoi", "luoi": "res://canh/moc/rung_truc_xanh/duong_xi.obj", "bang": TRUC_BANG, "to": 0.45, "chu": "E  Hái thuốc", "loi": [[TEN, "Hái lá già, để lại lá non. Sang năm còn mọc."]]},
				{"canh": TRUC, "nut": "NvLa2", "cho": Vector3(16, 0, 8), "hinh": "luoi", "luoi": "res://canh/moc/rung_truc_xanh/duong_xi.obj", "bang": TRUC_BANG, "to": 0.45, "chu": "E  Hái thuốc", "loi": [[TEN, "Bụi này có vết ai cắt trước rồi. Cắt rất khéo, y như sư huynh dạy."]]},
				{"canh": TRUC, "nut": "NvLa3", "cho": Vector3(9, 0, 5), "hinh": "luoi", "luoi": "res://canh/moc/rung_truc_xanh/duong_xi.obj", "bang": TRUC_BANG, "to": 0.45, "chu": "E  Hái thuốc", "loi": [[TEN, "Đủ ba bụi. Về thôi."]]}]},
		],
		"tra": {"canh": CHO, "nut": "LaoGiaThuoc", "ten": "Ông Lão Giã Thuốc", "cau": "Lá tươi đây ông ơi.",
			"loi": ["Lá đẹp. Hái thế này là học đúng thầy rồi.", "À, nghe chưa? Có người gặp Ôn Hành ngoài cổng. Nó về rồi đấy!", [TEN, "Sư huynh... về rồi ạ?"]]}},
	{"ma": "su_huynh_ve", "ten": "Sư huynh về", "kn": 600,
		"giao": {"canh": CONG, "nut": "LinhGacTrai", "ten": "Lính Gác Cổng", "cau": "Anh có thấy Ôn Hành không?",
			"loi": ["Thấy chứ! Ta còn chào. Anh ấy hỏi thăm cái chân đau của ta nữa.", "Gầy đi nhiều. Chắc đang ở quanh đây, cô hỏi thử xem."]},
		"buoc": [
			{"loai": "noi", "hud": "Hỏi thăm sư huynh", "nguoi": [
				{"canh": CONG, "nut": "QuanTraMoc", "ten": "Chủ Quán Trà", "cau": "Chị gặp Ôn Hành chưa?", "loi": ["Vừa ngồi đây xong! Uống một chén trà, trả tiền ba chén, bảo hai chén kia cho ai khát.", "Người đâu mà tốt thế không biết."]},
				{"canh": CONG, "nut": "BanGao", "ten": "Bà Bán Gạo", "cau": "Bà ơi, sư huynh cháu có qua đây không?", "loi": ["Có! Nhìn tay bà này: run mười năm, nó cho uống có một giọt, hết run luôn!"],
					"hoi": [["Một giọt gì ạ?", ["Thuốc đỏ đỏ. Bà không hỏi. Hỏi làm gì, khỏi là được."]], ["Hay quá, bà khỏe rồi!", ["Ừ! Mai nó lại cho một giọt nữa. Nó bảo phải uống đều."]]]},
				{"canh": DAI, "nut": "XemDau", "ten": "Người Cha", "cau": "Bác có biết Ôn Hành không?", "loi": ["Ai ở đây mà không biết. Năm con bé út nhà ta sốt, cậu ấy thức với nó bốn đêm.", "Cậu ấy bảo chiều nay lên chào thầy đấy."]}]},
		],
		"tra": {"canh": DAI, "nut": "CoBach", "ten": "Cổ Bách", "cau": "Thầy! Sư huynh về rồi, thầy ơi!",
			"loi": ["...", [TEN, "Thầy không vui ạ?"], "Con... đi thi đi. Lát nữa... đừng đứng gần ta."]}},
	{"ma": "ngoi_xuong_chua", "ten": "Không mất miếng thịt nào", "ngan": "Đánh rồi chữa", "kn": 1600, "cat": [DAI, DAU],
		"giao": {"canh": DAI, "nut": "GhiDanh", "ten": "Cô Ghi Danh", "cau": "Tới lượt em chưa ạ?",
			"loi": ["Tới rồi. Ba trận. Mà sao em mang cả hòm thuốc lên sân?", [TEN, "Đánh xong thì phải chữa chứ ạ."], "...Lần đầu ta ghi danh cho người như em đấy."]},
		"buoc": [
			{"loai": "ha", "canh": DAI, "quai": ["nv_dau_si"], "so": 1, "dau": true, "san": SAN, "luat": {"kieu": "it_don", "tot": 14}, "hud": "Trận 1: Võ sĩ hẻm núi", "cho": Vector3(4.4, 0, 3.5), "lui": Vector3(-4.4, 0, 3.5),
				"nhac": "Đòn nào trúng huyệt cũng nặng. Đánh càng ít đòn, người ta càng đỡ đau.", "tha": [["nv_dau_si", Vector3(4.4, 0, 3.5)]]},
			{"loai": "xem", "hud": "Chữa cho võ sĩ", "vat": [{"canh": DAI, "nut": "NvThua1", "cho": Vector3(2.4, 0, 4), "hinh": "nguoi", "anh": "ban_nam", "hang": 2, "nam": true, "chu": "E  Chữa cho anh ta", "loi": [["Võ Sĩ", "Ơ... cô làm gì đấy?"], [TEN, "Trật khớp vai thôi. Đếm tới ba nhé. Một..."], ["Võ Sĩ", "Á! ...Ơ, hết đau rồi."]]}]},
			{"loai": "ha", "canh": DAI, "quai": ["nv_cung"], "so": 1, "dau": true, "san": SAN, "luat": {"kieu": "it_don", "tot": 14}, "hud": "Trận 2: Cung thủ Trại", "cho": Vector3(4.4, 0, 3.5), "lui": Vector3(-4.4, 0, 3.5),
				"nhac": "Hắn đứng xa. Lướt vào sát rồi hãy ra gậy.", "tha": [["nv_cung", Vector3(4.4, 0, 3.5)]]},
			{"loai": "xem", "hud": "Chữa cho cung thủ", "vat": [{"canh": DAI, "nut": "NvThua2", "cho": Vector3(2.4, 0, 4), "hinh": "nguoi", "anh": "cung_thu", "hang": 2, "nam": true, "chu": "E  Chữa cho anh ta", "loi": [["Cung Thủ", "Ta là người Truy Phong Trại. Cô chữa làm gì?"], [TEN, "Tay anh tê à? Một canh giờ nữa là cầm cung lại được."], ["Cung Thủ", "...Cảm ơn."]]}]},
			{"loai": "ha", "canh": DAI, "quai": ["nv_con"], "so": 1, "dau": true, "san": SAN, "luat": {"kieu": "it_don", "tot": 16}, "hud": "Trận 3: Đồng môn", "cho": Vector3(4.4, 0, 3.5), "lui": Vector3(-4.4, 0, 3.5),
				"nhac": "Anh ấy cũng thuộc huyệt. Đợi anh ấy vung hụt.", "tha": [["nv_con", Vector3(4.4, 0, 3.5)]],
				"nua": [["Đồng Môn", "Linh Chi, muội đánh vào huyệt cười hả? Ha ha... dừng... ha ha!"], [TEN, "Nhầm. Để muội làm lại."]]},
			{"loai": "xem", "hud": "Chữa cho đồng môn", "vat": [{"canh": DAI, "nut": "NvThua3", "cho": Vector3(2.4, 0, 4), "hinh": "nguoi", "anh": "thi_sinh_nam", "hang": 2, "nam": true, "chu": "E  Chữa cho sư huynh", "loi": [["Đồng Môn", "Ôn Hành sư huynh mà thấy trận này thì vui lắm."], [TEN, "Huynh ấy sắp lên đây rồi. Để muội ra đón."]]}]},
		],
		"tra": {"canh": DAI, "nut": "GhiDanh", "ten": "Cô Ghi Danh", "cau": "Cả ba người đều đứng dậy được rồi ạ.",
			"loi": ["Ta thấy. Khán đài lúc đầu cười, giờ thì im re.", "Ơ, người kia đang đi về phía cụ Cổ Bách kìa. Sư huynh em phải không?"]}},
	{"ma": "quy_truoc_thay", "ten": "Người quỳ trước thầy", "ngan": "Quỳ trước thầy", "kn": 1200, "tu_tra": true, "giu": "Thầy còn ở trong đó.", "cat": [DAI, DAU + ["CoBach"]],
		"giao": {"canh": DAI, "nut": "CanhDong", "ten": "Lính Gác Đài", "cau": "Đúng là sư huynh em rồi!",
			"loi": ["Ừ, anh ấy đang quỳ lạy thầy kìa. Đi mấy năm vẫn lễ phép thế.", "Chạy ra đi, đứng đây làm gì!"]},
		"buoc": [
			{"loai": "kich", "canh": DAI, "cho": Vector3(0, 0, 2), "dung": Vector3(5.6, 0, 5), "hud": "Chạy ra đón sư huynh", "kich": "res://ui/nhiem_vu/kich_canh.gd",
				"vai": {"han": ["nv_on_hanh", Vector3(0.8, 0, 0), false], "thay": ["nv_co_bach", Vector3(-1.4, 0, 0), true]},
				"dien": [["lam", "han", "quy"], ["noi", "han", "Thầy, Huyết Trì sắp cạn.", 1.8], ["noi", "han", "Mấy nghìn người dưới đó đang chờ chết.", 2.0], ["noi", "han", "Thầy mở cửa cho con cứu họ.", 1.8], ["noi", "thay", "Không... được.", 1.8], ["lam", "han", "dung"], ["noi", "han", "Con xin lỗi thầy.", 1.6], ["nhat", "han", "thay", true, true], ["rung", 0.6], ["lam", "thay", "nam"], ["cho", 1.0], ["quay", "han", true], ["noi", "han", "...Linh Chi. Muội lớn quá.", 2.2], ["ho", ["CHÁY! Rừng cháy!", "Cổ Bách gục rồi!", "Chạy đi!"]], ["cho", 1.0]]},
			{"loai": "kich", "canh": DAI, "kn": 4450, "cho": Vector3(0, 0, 3.5), "lui": Vector3(6, 0, 8), "hud": "Cản sư huynh", "kich": "res://ui/nhiem_vu/kich_tran_thua.gd",
				"trum": "nv_on_hanh", "phu": [["nv_co_bach", Vector3(-4.6, 0, -0.8), true, "nam"]], "nhac": "Huyệt nào cũng do anh ta dạy. Bạn đánh vào đâu, anh ta biết trước chỗ ấy.",
				"noi": ["Vai. Đúng rồi, muội vẫn nhớ.", "Đầu gối. Sai một ly.", "Tay muội run. Đừng đánh người mình quen."]},
			{"loai": "nghe", "canh": DAI, "hud": "Cái lọ để lại",
				"loi": [["Ôn Hành", "Phong Cửu Nương vào khói lần thứ ba rồi. Mắt bà ấy, thuốc của Bách Thảo Cốc không chữa được đâu."], ["Ôn Hành", "Cái này thì được."], [TEN, "Anh ta đặt một cái lọ nhỏ xuống cạnh tay mình, rồi đi."]]},
		]},
	{"ma": "don", "ten": "“Đốn.”", "kn": 2500, "sang": [THU, "hung"], "vang": THU,
		"giao": {"canh": DAI, "nut": "CanhDong", "ten": "Lính Gác Đài", "cau": "Lửa tới đâu rồi?",
			"loi": ["Sắp tới Thụ Ốc! Qua Thụ Ốc là tới Mẫu Thụ!", "Phải đốn một dải rừng thì lửa mới hết đường cháy. Mà cụ Cổ Bách còn bất tỉnh, không ai dám ra lệnh!", [TEN, "...Để em sang đó."]]},
		"buoc": [
			{"loai": "noi", "hud": "Nói với người Trại", "nguoi": [{"canh": THU, "nut": "NvNguoiTrai", "ten": "Người Truy Phong Trại", "cau": "Phải đốn ba hàng cây này.",
				"loi": ["Cô biết cây này tên gì không? Tên cha ta! Cây kia là em ta!", [TEN, "Lửa còn cách đây nửa khắc."], "Vậy thì cứu nó, chứ sao lại chặt nó?!"],
				"hoi": [["Không cứu hết được.", ["...", [TEN, "Đốn."]]], ["Tôi xin lỗi.", ["Xin lỗi thì được gì?", [TEN, "Không được gì cả. ...Đốn."]]]]}]},
			{"loai": "kich", "canh": THU, "giu": "Lửa đang tới.", "cho": Vector3(18, 0, 4), "lui": Vector3(20, 0, 4), "hud": "Đánh dấu cây phải đốn", "kich": "res://ui/nhiem_vu/kich_chay.gd", "gio": 40.0, "tu_do": true, "dung": 1.0, "do_vat": CAY, "vat_xong": "do", "lech_vat": Vector3(0, 0, -1.6), "dong": "Đánh dấu cây %d/%d",
				"moc": [Vector3(14, 0, 3), Vector3(8, 0, 6), Vector3(4, 0, 2), Vector3(-2, 0, 5), Vector3(-8, 0, 3), Vector3(-12, 0, 6)],
				"loi": ["\"Hà Lan\". Đốn.", "\"Lão Tứ\". Đốn.", "Tên trẻ con khắc... Đốn.", "\"A Mộc\". Đốn.", "\"Bà Sáu\". Đốn.", "\"Cha\". ...Đốn."],
				"nhac": "Đứng cạnh từng cây một giây để đánh dấu. Lửa tới trong bốn mươi giây."},
			{"loai": "nghe", "canh": THU, "hud": "Lửa tắt",
				"loi": [["Phu Đốn Cây", "Lửa dừng rồi! Nó hết đường cháy rồi!"], [TEN, "Rừng còn. Nửa Thụ Ốc thì không."], [TEN, "Không ai nhìn mình cả."]]},
		],
		"tra": {"canh": THU, "nut": "NvPhuDon", "ten": "Phu Đốn Cây", "cau": "Các chú nghỉ tay đi ạ.",
			"loi": ["Cô không sao chứ? Mặt cô trắng bệch.", "Nghe bảo cụ Cổ Bách tỉnh rồi. Cụ nói với mọi người: lệnh đó là của cụ.", [TEN, "...Không phải. Là của em."]]}},
	{"ma": "doc_ten", "ten": "Đọc từng cái tên", "kn": 4250, "tu_nhan": true, "tu_tra": true, "sang": [THU, "dem"], "vang": THU,
		"giao": {"canh": THU, "ten": "chỗ rừng đã đốn", "cho": Vector3(18, 0, 3)},
		"buoc": [
			{"loai": "xem", "hud": "Đọc tên trên gốc", "vat": [
				{"canh": THU, "nut": "NvTen1", "cho": Vector3(17.6, 0, -4.2), "hinh": "", "chu": "E  Đọc tên", "o_lai": true, "xa_them": 0.8, "loi": [[TEN, "Hà Lan."]]},
				{"canh": THU, "nut": "NvTen2", "cho": Vector3(14.6, 0, 14), "hinh": "", "chu": "E  Đọc tên", "o_lai": true, "xa_them": 0.8, "loi": [[TEN, "Lão Tứ."]]},
				{"canh": THU, "nut": "NvTen3", "cho": Vector3(6.6, 0, 21.6), "hinh": "", "chu": "E  Đọc tên", "o_lai": true, "xa_them": 0.8, "loi": [[TEN, "Chữ này trẻ con khắc. Mình không đọc được."], [TEN, "...Ngày mai mình sẽ hỏi."]]}]},
			{"loai": "xem", "hud": "Trồng cây đầu tiên", "vat": [
				{"canh": THU, "nut": "NvHo", "cho": Vector3(16, 0, 4), "hinh": "", "chu": "E  Trồng cây con", "loi": [[TEN, "Hố phải sâu ngang đầu gối. Đất phải nén bằng tay."], [TEN, "Cây này tên là Hà Lan."]]}]},
			{"loai": "kich", "canh": THU, "cho": Vector3(10, 0, 3), "hud": "Tập chiêu 2", "kich": COC,
				"bo": [[Vector3(-0.8, 0, 0), Vector3(0.8, 0, 0)]],
				"nhac": "Bấm 2: Mẫu Đơn Khai. Hoa nở quanh gậy, trúng cả hai cọc.", "sai": "Tay còn run. Đứng gần hơn rồi làm lại.", "dong": "Chiêu 2 trúng %d/%d cọc",
				"moi": {"nhac": "Bấm 2: Dây Quấn. Quăng dây leo ra, quấn lấy cả hai cọc.", "sai": "Tay còn run. Quay mặt vào cọc rồi làm lại.", "dong": "Dây quấn %d/%d cọc"}},
			{"loai": "nghe", "canh": THU, "hud": "Cái lọ trong tay áo",
				"loi": [[TEN, "Cái lọ vẫn nằm trong tay áo. Nhỏ xíu, mà nặng."], [TEN, "Nó chữa được mắt cho Phong Cửu Nương. Sư huynh chưa bao giờ nói dối mình."], [TEN, "Bà bán gạo bảo: phải uống đều. ...Nếu không uống nữa thì sao?"]]},
		]},
]
