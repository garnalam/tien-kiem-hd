extends RefCounted
## Tư thế tung chiêu của phái Quạt (Mắt Xoáy): lấy khung người vẽ riêng của bộ chiêu cũ (thuy_quat_kn1..5, thuy_quat_nam_kn1..5). Cách ghi: tu_the_cung.gd.

const BANG := {
	"thuy_quat": {
		"khung": preload("res://chien_dau/thuy_quat_kn.gd"),
		"chieu": [
			{"tam": 0, "cham": {"trai": 15, "xuong": 15, "len": 15},      # vung quạt ra sau, lướt qua rồi xoay người
				"truoc": [[[11, 12], 0.05], [[13, 14], 0.06]], "sau": [[[15, 16, 17], 0.045], [[20, 21, 22, 23, 24, 25, 26], 0.04], [[27, 29], 0.05]]},
			{"tam": 4, "cham": {"trai": 25, "xuong": 25, "len": 25},      # hạ mình lấy đà rồi múa hai vòng
				"truoc": [[[23, 24], 0.07]], "sau": [[[25, 26], 0.04], [[30, 31, 32, 33, 34, 35, 36], 0.036], [[31, 32, 33, 34, 35, 36], 0.036], [[37, 38, 39, 40, 41], 0.05]]},
			{"tam": 4, "cham": {"trai": 6, "xuong": 6, "len": 6},         # dang tay, giơ quạt lên khỏi đầu
				"truoc": [[[1, 3, 4, 5], 0.05]], "sau": [[[6, 7, 8, 9, 10, 11, 12], 0.065], [[13, 14], 0.05]]},
			{"tam": 2, "cham": {"trai": 27, "xuong": 27, "len": 27},      # xoay một vòng, chìa quạt buông tay
				"truoc": [[[21, 22, 23, 24, 25, 26], 0.042]], "sau": [[[27, 28], 0.05], [[29, 30, 31, 32, 33], 0.06]]},
			{"tam": 4, "cham": {"trai": 30, "xuong": 30, "len": 30},      # múa tít giữa mắt bão rồi ấn quạt xuống
				"truoc": [[[23, 24], 0.06], [[25, 26], 0.05]],
				"sau": [[[30, 31, 32, 33, 34, 35, 36, 31, 32, 33, 34, 35, 36, 31, 32, 33, 34, 35, 36, 31, 32, 33, 34, 35, 36, 31, 32, 33, 34, 35], 0.045], [[78, 79, 80], 0.045], [[81, 83, 85, 86, 87], 0.045]]},
		],
	},
	"thuy_quat_nam": {
		"khung": preload("res://chien_dau/thuy_quat_nam_kn.gd"),
		"chieu": [
			{"tam": 1, "cham": {"trai": 28, "xuong": 28, "len": 28},      # chồm người lướt qua, quạt cứa ngang
				"truoc": [[[24, 25, 26], 0.045], [[27], 0.08]], "sau": [[[28, 29, 30, 31, 32, 33, 34], 0.05], [[40, 41], 0.05]]},
			{"tam": 0, "cham": {"trai": 28, "xuong": 28, "len": 28},      # quét quạt sát đất rồi xoay hai vòng
				"truoc": [[[25, 26], 0.05], [[27], 0.06]], "sau": [[[28, 30], 0.045], [[31, 32, 33, 34, 35, 36], 0.04], [[31, 32, 33, 34, 35, 36], 0.04], [[37, 38, 39, 40], 0.05]]},
			{"tam": 0, "cham": {"trai": 4, "xuong": 4, "len": 4},         # búng quạt xoay tít trên đầu ngón tay
				"truoc": [[[1, 2, 3], 0.055]], "sau": [[[4, 5, 6, 7, 8, 9, 10, 11, 12], 0.055], [[16], 0.05]]},
			{"tam": 4, "cham": {"trai": 48, "xuong": 48, "len": 48},      # quạt xoè lớn quất nửa vòng
				"truoc": [[[44, 45], 0.06], [[46, 47], 0.055]], "sau": [[[48, 49, 50], 0.05], [[51, 52, 53, 54, 55, 56], 0.05]]},
			{"tam": 4, "cham": {"trai": 23, "xuong": 23, "len": 23},      # xoay tít giữa mắt bão, cuối cùng quạt xoè lớn quật xuống
				"truoc": [[[20, 21, 22], 0.06]],
				"sau": [[[30, 31, 32, 33, 34, 35, 36, 31, 32, 33, 34, 35, 36, 31, 32, 33, 34, 35, 36, 31, 32, 33, 34, 35, 36, 31, 32, 33, 34, 35], 0.045, 0], [[46, 47], 0.05], [[48, 49, 50, 52, 54, 55], 0.048]]},
		],
	},
}
