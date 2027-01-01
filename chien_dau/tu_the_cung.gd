extends RefCounted
## Tư thế tung chiêu của phái Cung: lấy khung người vẽ riêng của bộ chiêu cũ (moc_cung_kn1..5, moc_cung_nu_kn1..5), chọn lại khung và nhịp cho gọn.
## tam: tấm kn thứ mấy (đếm từ 0); cham: khung buông tên ở từng hướng; truoc / sau: các đoạn [[khung...], giây mỗi khung], số khung tính theo hướng ngang,
## hướng khác thì dời theo khung buông tên của hướng ấy. Khung đầu của `sau` là lúc chiêu nổ ra.

const BANG := {
	"moc_cung_nu": {
		"khung": preload("res://chien_dau/moc_cung_nu_kn.gd"),
		"chieu": [
			{"tam": 3, "cham": {"trai": 8, "xuong": 8, "len": 8},      # nạp tên bắn liền tay bốn mũi, mũi thứ năm bật người ra sau
				"truoc": [[[1, 2, 4], 0.045], [[7], 0.1]],
				"sau": [[[8, 11, 13, 14, 17, 19, 20, 23, 25, 8, 11, 13], 0.0333], [[25], 0.1], [[26, 27, 28, 29, 30, 32], 0.05], [[35, 37], 0.05]]},
			{"tam": 0, "cham": {"trai": 12, "xuong": 13, "len": 12},      # chồm tới giương cung thật lâu, buông một mũi rồi giữ dáng
				"truoc": [[[1, 3, 5], 0.05], [[8], 0.1], [[11], 0.17]], "sau": [[[12], 0.14], [[13], 0.12], [[14], 0.06], [[35, 36, 37], 0.06]]},
			{"tam": 0, "cham": {"trai": 18, "xuong": 18, "len": 18},      # hạ cung, đưa hai ngón tay lên hỏi gió
				"truoc": [[[14, 15, 16, 17], 0.05]], "sau": [[[18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29], 0.055], [[33, 34, 36], 0.05]]},
			{"tam": 4, "cham": {"trai": 28, "xuong": 25, "len": 25},      # xoè bàn tay đẩy gió đi
				"truoc": [[[0], 0.05], [[25, 26, 27], 0.06]], "sau": [[[28, 29, 30, 31, 32, 33], 0.06], [[40, 41, 42, 43], 0.07], [[44, 46, 48], 0.05]]},
			{"tam": 3, "cham": {"trai": 8, "xuong": 8, "len": 8},      # Bão Tên: bắn liền tay như chiêu 1 mà lâu gấp ba, ghìm lại lấy đà rồi mới phóng
				"truoc": [[[1, 2, 4], 0.045], [[7], 0.1]],
				"sau": [[[8, 11, 13, 14, 17, 19, 20, 23, 25, 8, 11, 13, 8, 11, 13, 14, 17, 19, 20, 23, 25, 8, 11, 13, 8, 11, 13, 14, 17, 19, 20, 23, 25, 8, 11, 13], 0.0295],
					[[25], 0.34], [[26, 28, 30, 32], 0.05], [[35, 37], 0.05]]},
		],
	},
	"moc_cung": {
		"khung": preload("res://chien_dau/moc_cung_kn.gd"),
		"chieu": [
			{"tam": 1, "cham": {"trai": 7, "xuong": 7, "len": 7},      # đứng vững, nạp tên bắn liền tay bốn mũi rồi tới mũi chốt
				"truoc": [[[3, 4, 5], 0.045], [[6], 0.1]],
				"sau": [[[7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29], 0.0333], [[30], 0.1], [[25], 0.12], [[26, 27, 28, 29], 0.05]]},
			{"tam": 1, "cham": {"trai": 41, "xuong": 38, "len": 40},      # quỳ một gối, giương cung thật lâu rồi buông một mũi
				"truoc": [[[38], 0.06], [[39], 0.12], [[40], 0.24]], "sau": [[[41, 42, 43, 44, 45, 46, 47, 48], 0.055], [[51, 53, 54], 0.05]]},
			{"tam": 0, "cham": {"trai": 16, "xuong": 16, "len": 16},      # quỳ một gối, đưa tay lên miệng huýt gió
				"truoc": [[[12, 13, 14, 15], 0.05]], "sau": [[[16, 17, 18, 19, 20, 21, 22], 0.08], [[23, 24, 25], 0.05]]},
			{"tam": 2, "cham": {"trai": 11, "xuong": 9, "len": 11},       # trượt xuống, xoè bàn tay đẩy gió đi
				"truoc": [[[1, 2, 3, 4, 5, 7, 9, 10], 0.042]], "sau": [[[11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21], 0.055], [[22, 23, 24], 0.05]]},
			{"tam": 1, "cham": {"trai": 7, "xuong": 7, "len": 7},      # Bão Tên: bắn liền tay như chiêu 1 mà lâu gấp ba, ghìm lại lấy đà rồi mới phóng
				"truoc": [[[3, 4, 5], 0.045], [[6], 0.1]],
				"sau": [[[7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29], 0.0295],
					[[30], 0.34], [[25], 0.1], [[26, 27, 28, 29], 0.05]]},
		],
	},
}


## [giây từng khung, (tấm, khung) từng khung, khung buông tên / chạm đòn là thứ mấy] của chiêu `so` ở hướng `mat`. tt: bảng của một nhân vật.
## Đoạn có thêm số thứ ba thì đoạn ấy lấy khung ở tấm khác (tu_the_gay.gd).
static func dung(tt: Dictionary, so: int, mat: String) -> Array:
	var e: Dictionary = tt.chieu[so]
	e = e.get(mat, e)      # phái Giáo: hướng này có bảng riêng (tu_the_giao.gd)
	var gio: Array = []
	var o: Array = []
	var cham := 0
	for phan: String in ["truoc", "sau"]:
		if phan == "sau":
			cham = gio.size()
		for d: Array in e[phan]:
			var tam: int = d[2] if d.size() > 2 else e.tam
			var doi: int = e.cham[mat] - e.cham.trai if d.size() < 3 else 0
			var cuoi: int = tt.khung.CHIEU[tam].gio[mat].size() - 1
			for k: int in d[0]:
				gio.append(d[1])
				o.append(Vector2i(tam, clampi(k + doi, 0, cuoi)))
	return [gio, o, cham]
