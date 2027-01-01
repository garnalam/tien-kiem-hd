extends RefCounted
## BẢN CẤT KHO, đi cùng chieu_moi_cung_ban2.gd. Cách ghi: tu_the_cung.gd.
## Tư thế tung chiêu của phái Cung (Hỏi Gió): lấy khung người vẽ riêng của bộ chiêu cũ (moc_cung_kn1..5, moc_cung_nu_kn1..5), chọn lại khung và nhịp cho gọn.
## tam: tấm kn thứ mấy (đếm từ 0); cham: khung buông tên ở từng hướng; truoc / sau: các đoạn [[khung...], giây mỗi khung], số khung tính theo hướng ngang,
## hướng khác thì dời theo khung buông tên của hướng ấy. Khung đầu của `sau` là lúc chiêu nổ ra.

const BANG := {
	"moc_cung_nu": {
		"khung": preload("res://chien_dau/moc_cung_nu_kn.gd"),
		"chieu": [
			{"tam": 0, "cham": {"trai": 12, "xuong": 13, "len": 12},      # chồm tới giương cung, buông tên rồi đưa tay dẫn mũi tên lượn
				"truoc": [[[1, 3, 5, 8], 0.045], [[11], 0.08]], "sau": [[[12, 13, 14, 15, 16], 0.045], [[17, 18, 19, 20, 21], 0.06], [[35, 36, 37], 0.05]]},
			{"tam": 1, "cham": {"trai": 29, "xuong": 27, "len": 29},      # xoay một vòng, tóc tung, vừa dừng là bắn
				"truoc": [[[10, 11, 12, 13, 14, 15, 16, 17, 18, 19], 0.03], [[23, 25], 0.05], [[27, 28], 0.055]], "sau": [[[29, 30, 31, 32, 33], 0.05], [[35, 37, 39], 0.06]]},
			{"tam": 0, "cham": {"trai": 18, "xuong": 18, "len": 18},      # hạ cung, đưa hai ngón tay lên hỏi gió
				"truoc": [[[14, 15, 16, 17], 0.05]], "sau": [[[18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29], 0.055], [[33, 34, 36], 0.05]]},
			{"tam": 4, "cham": {"trai": 28, "xuong": 25, "len": 25},      # xoè bàn tay đẩy gió đi
				"truoc": [[[0], 0.05], [[25, 26, 27], 0.06]], "sau": [[[28, 29, 30, 31, 32, 33], 0.06], [[40, 41, 42, 43], 0.07], [[44, 46, 48], 0.05]]},
			{"tam": 4, "cham": {"trai": 19, "xuong": 17, "len": 17},      # nhắm mắt lắng gió, ngẩng lên giương cung bắn vọt lên trời
				"truoc": [[[1, 3, 5, 6, 7, 8], 0.05], [[11, 12, 13, 14, 15, 16], 0.045], [[18], 0.09]],
				"sau": [[[19, 20, 21, 22], 0.055], [[25, 26, 27, 28, 29, 30, 31, 32, 33], 0.06], [[41, 42, 43, 44, 46, 48], 0.06]]},
		],
	},
	"moc_cung": {
		"khung": preload("res://chien_dau/moc_cung_kn.gd"),
		"chieu": [
			{"tam": 3, "cham": {"trai": 11, "xuong": 9, "len": 9},        # bật lên, bắn ngay trên không rồi đáp xuống
				"truoc": [[[1, 2, 3, 4, 5, 6, 7, 8, 9], 0.038], [[10], 0.07]], "sau": [[[11, 12, 13, 14, 15, 16, 17, 18, 19], 0.055]]},
			{"tam": 1, "cham": {"trai": 41, "xuong": 38, "len": 40},      # xoay một vòng, áo choàng quét ngang
				"truoc": [[[29, 30], 0.045], [[31, 32, 33, 34, 35], 0.045], [[36, 38, 39, 40], 0.045]], "sau": [[[41, 42, 43, 44, 45, 46, 47, 48], 0.05], [[51, 53, 54], 0.05]]},
			{"tam": 0, "cham": {"trai": 16, "xuong": 16, "len": 16},      # quỳ một gối, đưa tay lên miệng huýt gió
				"truoc": [[[12, 13, 14, 15], 0.05]], "sau": [[[16, 17, 18, 19, 20, 21, 22], 0.08], [[23, 24, 25], 0.05]]},
			{"tam": 2, "cham": {"trai": 11, "xuong": 9, "len": 11},       # trượt xuống, xoè bàn tay đẩy gió đi
				"truoc": [[[1, 2, 3, 4, 5, 7, 9, 10], 0.042]], "sau": [[[11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21], 0.055], [[22, 23, 24], 0.05]]},
			{"tam": 4, "cham": {"trai": 23, "xuong": 21, "len": 23},      # nâng cung lên trời khấn gió, dang chân giương hết cỡ rồi buông
				"truoc": [[[2, 4, 5, 6, 7, 8], 0.055], [[9, 10, 12, 15, 18, 20], 0.05], [[22], 0.09]], "sau": [[[23, 24, 25, 26, 27, 28, 29, 30, 31], 0.06], [[33, 35, 37], 0.05]]},
		],
	},
}
