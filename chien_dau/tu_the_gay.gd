extends RefCounted
## Tư thế tung chiêu của phái Gậy (Gậy Sống): lấy khung người vẽ riêng của bộ chiêu cũ (moc_gay_kn1..5, moc_gay_nam_kn1..5), chọn lại khung và nhịp.
## Cách ghi như tu_the_cung.gd. vung: sau khi chạm bấy nhiêu giây thì người bắt đầu vung vòng (chiêu 5).

const BANG := {
	"moc_gay_nam": {
		"khung": preload("res://chien_dau/moc_gay_nam_kn.gd"),
		"chieu": [
			{"tam": 0, "cham": {"trai": 5, "xuong": 5, "len": 5},      # hạ thấp người, xoay trọn một vòng quét sát đất
				"truoc": [[[1, 2], 0.05], [[4], 0.07]], "sau": [[[5, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19], 0.034], [[29, 41, 43], 0.055]]},
			{"tam": 3, "cham": {"trai": 27, "xuong": 26, "len": 25},   # nhảy lên giơ gậy quá đầu rồi bổ xuống
				"truoc": [[[17, 18, 19, 20, 21], 0.045], [[23, 24], 0.06], [[25, 26], 0.03]], "sau": [[[27, 28, 29, 30, 31, 32, 33, 34], 0.05], [[38, 39, 41], 0.05]]},
			{"tam": 4, "cham": {"trai": 3, "xuong": 3, "len": 3},      # cắm gậy xuống bên mình, chắp tay
				"truoc": [[[0, 1], 0.06], [[2], 0.12]], "sau": [[[3, 4, 5, 6, 7, 6, 5, 4], 0.075], [[2], 0.05]]},
			{"tam": 1, "cham": {"trai": 20, "xuong": 21, "len": 20},   # vặn người ra sau rồi thọc gậy tới trước
				"truoc": [[[14, 15, 16], 0.045], [[17, 18, 19], 0.035]], "sau": [[[20, 21, 22, 21, 22], 0.09], [[23, 40], 0.07]]},
			{"tam": 4, "cham": {"trai": 3, "xuong": 3, "len": 3}, "vung": 0.42,      # dộng gậy gọi rừng, rồi xoay người vung cả cổ thụ
				"truoc": [[[0, 1], 0.07], [[2], 0.14]], "sau": [[[3, 4, 5], 0.08], [[1, 2, 4], 0.06, 0], [[5, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19], 0.04, 0], [[29, 41, 43], 0.07, 0]]},
		],
	},
	"moc_gay": {
		"khung": preload("res://chien_dau/moc_gay_kn.gd"),
		"chieu": [
			{"tam": 0, "cham": {"trai": 33, "xuong": 33, "len": 33},   # kéo gậy ra sau rồi quét ngang sát đất, tóc xoã theo
				"truoc": [[[27, 29], 0.055], [[31, 32], 0.05]], "sau": [[[33, 34, 35, 36, 37, 38], 0.07], [[39, 40, 42], 0.05]]},
			{"tam": 1, "cham": {"trai": 24, "xuong": 25, "len": 25},   # bay lên nâng gậy quá đầu rồi bổ xuống
				"truoc": [[[16, 17, 18, 19, 20], 0.045], [[21, 22], 0.06], [[23], 0.05]], "sau": [[[24, 25, 26, 27, 28, 29, 30], 0.055], [[31, 33, 35], 0.055]]},
			{"tam": 4, "cham": {"trai": 11, "xuong": 11, "len": 11},   # dựng gậy, giơ hai ngón tay
				"truoc": [[[8, 9], 0.06], [[10], 0.1]], "sau": [[[11, 12, 13, 14, 15, 14, 15], 0.085]]},
			{"tam": 4, "cham": {"trai": 3, "xuong": 3, "len": 3},      # lao người đâm thẳng gậy tới
				"truoc": [[[1], 0.08], [[2], 0.12]], "sau": [[[3, 4, 5, 6, 7], 0.09], [[8, 1], 0.07]]},
			{"tam": 3, "cham": {"trai": 14, "xuong": 14, "len": 14}, "vung": 0.36,      # dựng gậy dộng xuống, rồi vung cả cây trúc già một vòng
				"truoc": [[[8], 0.07], [[13], 0.14]], "sau": [[[14, 15], 0.13], [[16, 17], 0.05], [[8, 9, 10, 11, 12], 0.1], [[18, 21, 23], 0.06], [[30, 32], 0.06]]},
		],
	},
}
