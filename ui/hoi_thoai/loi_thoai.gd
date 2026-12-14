extends RefCounted
## Lời thoại NPC. Khoá theo tên nút trong cảnh (BanThuoc...), không có thì theo tên ảnh (ban_nam...).
## Mỗi người: ten (biển tên), cd (ảnh chân dung ui/hoi_thoai/cd_<cd>.png), các đoạn; đoạn "goc" là lúc bắt chuyện.
## Đoạn: loi = các trang chữ (bấm để sang trang), chon = [biểu tượng, câu trả lời, đoạn kế ("" = kết thúc)].

const TAM_BIET := ["tam_biet", "Tạm biệt.", ""]

const NGUOI := {
	"BanThuoc": {"ten": "Lão Bán Thuốc", "cd": "ban_nam",
		"goc": {"loi": ["Hà hà, lại là vị đạo hữu đây! Lần này muốn tìm vật gì? Tiệm ta vừa nhập về vài vị thuốc tốt đấy."],
			"chon": [["tui_tien", "Xem hàng hoá.", "hang"], ["noi_chuyen", "Hỏi chuyện.", "chuyen"], TAM_BIET]},
		"hang": {"loi": ["Hồi Huyết Đan, Hồi Linh Đan, lá thuốc mới hái sáng nay... món nào cũng có.",
			"Chỉ là quầy còn đang sắp hàng, đạo hữu ghé lại sau nhé."], "chon": [["tam_biet", "Để lần sau.", ""]]},
		"chuyen": {"loi": ["Nghe nói ngoài cổng thành dạo này yêu thú ra quấy phá, khách mua thuốc trị thương đông hẳn.",
			"Đạo hữu ra ngoài nhớ mang theo vài viên Hồi Huyết Đan, phòng khi bất trắc."],
			"chon": [["hoi", "Yêu thú ở đâu?", "yeu"], TAM_BIET]},
		"yeu": {"loi": ["Phía nam Kinh Thành, gần rừng trúc. Lính tuần ở quảng trường biết rõ hơn ta."], "chon": [TAM_BIET]}},
	"BanVai": {"ten": "Cô Bán Vải", "cd": "ban_nu",
		"goc": {"loi": ["Vải lụa Tô Châu, gấm Thục, đều là hàng thượng hạng! Công tử xem thử một tấm không?"],
			"chon": [["tui_tien", "Xem hàng hoá.", "hang"], ["noi_chuyen", "Hỏi chuyện.", "chuyen"], TAM_BIET]},
		"hang": {"loi": ["Tấm gấm đỏ này may áo choàng thì đẹp phải biết... À, hàng đang về, mai mới bày đủ."],
			"chon": [["tam_biet", "Để lần sau.", ""]]},
		"chuyen": {"loi": ["Chợ Đông đông nhất là giờ Thìn. Tiểu thư nhà họ Lâm ngày nào cũng ghé chọn vải đấy."], "chon": [TAM_BIET]}},
	"BanSu": {"ten": "Chủ Hàng Sứ", "cd": "ban_nam",
		"goc": {"loi": ["Bát sứ men lam, bình cổ trăm năm, nhẹ tay giùm ta nhé, vỡ là đền đấy!"],
			"chon": [["tui_tien", "Xem hàng hoá.", "hang"], TAM_BIET]},
		"hang": {"loi": ["Đồ sứ của ta chỉ bán cho người biết thưởng thức. Khi nào quầy dọn xong, mời đạo hữu quay lại."],
			"chon": [["tam_biet", "Để lần sau.", ""]]}},
	"DauBep": {"ten": "Đầu Bếp", "cd": "dau_bep",
		"goc": {"loi": ["Mì hoành thánh nóng hổi đây! Ăn một bát, đi ba dặm không biết mỏi!"],
			"chon": [["nau_an", "Cho một bát.", "an"], ["noi_chuyen", "Hỏi chuyện.", "chuyen"], TAM_BIET]},
		"an": {"loi": ["Bếp đang nhóm lửa lại, khách quan đợi chút nhé. Lần sau ta mời bát đầu tiên!"], "chon": [TAM_BIET]},
		"chuyen": {"loi": ["Ta nấu ở Chợ Đông hai mươi năm rồi. Ai đi qua đây cũng phải dừng chân ngửi mùi nước dùng của ta."],
			"chon": [TAM_BIET]}},
	"LamXiec": {"ten": "Người Làm Xiếc", "cd": "lam_xiec",
		"goc": {"loi": ["Hây! Xem ta nhào lộn ba vòng trên không đây! Huynh đài có muốn thử sức với ta không?"],
			"chon": [["ti_thi", "Tỉ thí một trận.", "ti_thi"], ["noi_chuyen", "Hỏi chuyện.", "chuyen"], TAM_BIET]},
		"ti_thi": {"loi": ["Ha ha, khí thế lắm! Nhưng giữa chợ đông người, đợi lúc vắng khách ta đấu với huynh."], "chon": [TAM_BIET]},
		"chuyen": {"loi": ["Đoàn xiếc của ta đi khắp Trung Châu. Kinh Thành là nơi thưởng tiền hậu nhất đấy."], "chon": [TAM_BIET]}},
	"ThuSinh": {"ten": "Thư Sinh", "cd": "thu_sinh",
		"goc": {"loi": ["Tại hạ đang lên kinh ứng thí. Huynh đài cũng là người đọc sách sao?"],
			"chon": [["hoi", "Hỏi về Kinh Thành.", "kinh"], TAM_BIET]},
		"kinh": {"loi": ["Kinh Thành có bảy khu: quảng trường, hoàng cung, Chợ Đông, dịch trạm...",
			"Mỗi khu đều có chuyện lạ riêng, huynh cứ đi hết một vòng sẽ rõ."], "chon": [TAM_BIET]}},
	"TieuThu": {"ten": "Lâm Tiểu Thư", "cd": "tieu_thu",
		"goc": {"loi": ["Ngươi là ai? Sao cứ nhìn ta mãi vậy?"],
			"chon": [["tang_qua", "Tặng quà.", "qua"], ["noi_chuyen", "Hỏi chuyện.", "chuyen"], TAM_BIET]},
		"qua": {"loi": ["Ngươi... ngươi chưa có gì để tặng mà cũng dám mở lời? Thật là!"], "chon": [TAM_BIET]},
		"chuyen": {"loi": ["Ta chỉ ra chợ chọn vải thôi. Phụ thân không cho ta đi xa hơn cổng Chợ Đông."], "chon": [TAM_BIET]}},
	"BaGia": {"ten": "Bà Lão", "cd": "ba_gia",
		"goc": {"loi": ["Cậu trẻ ơi, cậu có thấy đứa cháu gái nhà già này đâu không? Con bé chạy đi chơi từ sáng..."],
			"chon": [["nhiem_vu", "Để cháu tìm giúp.", "nhan"], ["hoi", "Cháu bà trông thế nào?", "chau"], TAM_BIET]},
		"nhan": {"loi": ["Ôi, tốt quá! Con bé hay chạy quanh chợ, tóc buộc hai búi, mặc áo đỏ. Già cảm ơn cậu nhiều lắm."], "chon": [TAM_BIET]},
		"chau": {"loi": ["Con bé nhỏ xíu, tóc hai búi, áo đỏ, nghịch lắm. Hễ thấy hàng kẹo là đứng lì không chịu đi."],
			"chon": [["nhiem_vu", "Để cháu tìm giúp.", "nhan"], TAM_BIET]}},
	"PhuGanh": {"ten": "Phu Gánh Hàng", "cd": "phu_ganh",
		"goc": {"loi": ["Tránh đường, tránh đường! Gánh nặng lắm đấy!"],
			"chon": [["noi_chuyen", "Hỏi chuyện.", "chuyen"], TAM_BIET]},
		"chuyen": {"loi": ["Ta gánh hàng từ dịch trạm vào chợ, ngày chục chuyến. Mệt thì mệt nhưng có cơm ăn."], "chon": [TAM_BIET]}},
	"TreCon": {"ten": "Bé Con", "cd": "tre_con",
		"goc": {"loi": ["Hì hì, huynh có kẹo hồ lô không? Cho muội một xâu đi mà!"],
			"chon": [["tang_qua", "Cho kẹo.", "keo"], ["hoi", "Bà em đang tìm đấy.", "ba"], TAM_BIET]},
		"keo": {"loi": ["Huynh không có kẹo à? Hứ, vậy lần sau nhớ mang nhé!"], "chon": [TAM_BIET]},
		"ba": {"loi": ["Á, chết rồi! Muội quên mất. Muội chạy về ngay đây!"], "chon": [TAM_BIET]}},
	"LinhTuan": {"ten": "Lính Tuần", "cd": "linh_tuan",
		"goc": {"loi": ["Đứng lại! À, là thiếu hiệp. Gần đây yêu thú ngoài thành quấy nhiễu, đi lại phải cẩn thận."],
			"chon": [["nhiem_vu", "Ta sẽ trừ yêu thú.", "nhan"], ["hoi", "Yêu thú từ đâu tới?", "yeu"], TAM_BIET]},
		"nhan": {"loi": ["Tốt lắm! Hạ đủ mười con, quan phủ sẽ trọng thưởng. Chúc thiếu hiệp thuận lợi."], "chon": [TAM_BIET]},
		"yeu": {"loi": ["Từ núi sâu phía nam kéo xuống. Có kẻ nói linh khí trong núi đang loạn, chẳng biết thật giả."],
			"chon": [["nhiem_vu", "Ta sẽ trừ yêu thú.", "nhan"], TAM_BIET]}},
}

## Người chưa có lời riêng (ở bản đồ khác): theo tên ảnh.
const THEO_ANH := {
	"ban_nam": {"ten": "Người Bán Hàng", "cd": "ban_nam", "goc": {"loi": ["Hàng tốt giá rẻ đây, khách quan ghé xem!"], "chon": [TAM_BIET]}},
	"ban_nu": {"ten": "Cô Bán Hàng", "cd": "ban_nu", "goc": {"loi": ["Mời khách quan xem hàng, hôm nay có đồ mới về!"], "chon": [TAM_BIET]}},
	"ba_gia": {"ten": "Bà Lão", "cd": "ba_gia", "goc": {"loi": ["Tuổi già chân yếu, đi một đoạn lại phải nghỉ."], "chon": [TAM_BIET]}},
	"dau_bep": {"ten": "Đầu Bếp", "cd": "dau_bep", "goc": {"loi": ["Đói chưa? Bếp ta lúc nào cũng có đồ nóng!"], "chon": [TAM_BIET]}},
	"lam_xiec": {"ten": "Người Làm Xiếc", "cd": "lam_xiec", "goc": {"loi": ["Xem ta biểu diễn này! Hây!"], "chon": [TAM_BIET]}},
	"linh_tuan": {"ten": "Lính Tuần", "cd": "linh_tuan", "goc": {"loi": ["Đang tuần tra, xin đừng làm phiền."], "chon": [TAM_BIET]}},
	"phu_ganh": {"ten": "Phu Gánh Hàng", "cd": "phu_ganh", "goc": {"loi": ["Gánh này phải giao trước giờ Ngọ, ta đi đây!"], "chon": [TAM_BIET]}},
	"thu_sinh": {"ten": "Thư Sinh", "cd": "thu_sinh", "goc": {"loi": ["Sách vở chất đầy bụng, chỉ thiếu bạc trong túi."], "chon": [TAM_BIET]}},
	"tieu_thu": {"ten": "Tiểu Thư", "cd": "tieu_thu", "goc": {"loi": ["Hừ, đừng cản đường ta."], "chon": [TAM_BIET]}},
	"tre_con": {"ten": "Bé Con", "cd": "tre_con", "goc": {"loi": ["Huynh chơi trốn tìm với muội không?"], "chon": [TAM_BIET]}},
}


static func cua(npc: Node) -> Dictionary:
	if NGUOI.has(String(npc.name)):
		return NGUOI[String(npc.name)]
	var anh: Texture2D = npc.get("anh")
	var k := anh.resource_path.get_file().get_basename() if anh else ""
	return THEO_ANH.get(k, THEO_ANH["ban_nam"])
