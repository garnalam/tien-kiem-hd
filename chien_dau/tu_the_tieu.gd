extends RefCounted
## Tư thế tung chiêu của phái Tiêu (Hồi Tiêu): lấy khung người vẽ riêng của bộ chiêu cũ (hoa_tieu4_kn1..5, hoa_tieu4_nam_kn1..5), tay không vì phi tiêu đã rời tay. Cách ghi: tu_the_cung.gd.

const BANG := {
	"hoa_tieu4": {
		"khung": preload("res://chien_dau/hoa_tieu4_kn.gd"),
		"chieu": [
			{"tam": 2, "cham": {"trai": 58, "xuong": 59, "len": 58},      # vung tay ra sau rồi ném thẳng
				"truoc": [[[54, 55, 56, 57], 0.045]], "sau": [[[58, 59, 60, 61, 62], 0.055], [[64, 66, 67], 0.05]]},
			{"tam": 1, "cham": {"trai": 86, "xuong": 86, "len": 86},      # bật người lên, đáp xuống vung tay xoè cả nắm phi tiêu, tay để nguyên chờ bắt
				"truoc": [[[82, 83, 84, 85], 0.045]], "sau": [[[86, 87, 88], 0.06], [[89, 90, 91, 92], 0.07]]},
			{"tam": 0, "cham": {"trai": 22, "xuong": 22, "len": 22},      # dang hai tay múa một vòng
				"truoc": [[[19, 20, 21], 0.05]], "sau": [[[22, 23, 24, 25, 26, 27, 28, 29, 30], 0.055], [[32, 34], 0.05]]},
			{"tam": 0, "cham": {"trai": 15, "xuong": 15, "len": 15},      # xoay váy một vòng, hạ thấp người ném lướt
				"truoc": [[[8, 9, 10, 11, 12, 13, 14], 0.038]], "sau": [[[15, 16, 17], 0.07], [[18, 19, 20, 21], 0.05]]},
			{"tam": 3, "cham": {"trai": 15, "xuong": 15, "len": 15},      # chắp tay trên đầu xoay tít, rồi nhảy bung người
				"truoc": [[[13, 14], 0.06]],
				"sau": [[[15, 16, 17, 18, 19, 20, 21, 22, 23, 24], 0.036], [[35, 36, 37, 38, 39, 40], 0.05], [[41, 42, 43, 44, 45], 0.055], [[46, 47], 0.05]]},
		],
	},
	"hoa_tieu4_nam": {
		"khung": preload("res://chien_dau/hoa_tieu4_nam_kn.gd"),
		"chieu": [
			{"tam": 2, "cham": {"trai": 35, "xuong": 35, "len": 35},      # rùn chân, phóng tay tới trước
				"truoc": [[[32, 33, 34], 0.055]], "sau": [[[35, 36, 37, 38], 0.075], [[39, 40, 41], 0.05]]},
			{"tam": 2, "cham": {"trai": 7, "xuong": 7, "len": 7},         # rạp người lấy đà, bật dậy vung tay xoè cả nắm phi tiêu, đưa tay lên chờ bắt
				"truoc": [[[2, 4, 6], 0.05]], "sau": [[[7, 8], 0.085], [[9, 10, 11, 12], 0.06], [[40, 41], 0.05]]},
			{"tam": 4, "cham": {"trai": 7, "xuong": 7, "len": 7},         # bắt ấn trước mặt
				"truoc": [[[3, 5, 6], 0.05]], "sau": [[[7, 8, 9, 10, 11, 12, 13, 14, 15, 16], 0.055]]},
			{"tam": 2, "cham": {"trai": 20, "xuong": 20, "len": 20},      # xoay người, quét tay sát đất
				"truoc": [[[15, 16, 17, 18, 19], 0.045]], "sau": [[[20, 21, 22], 0.08], [[31, 32, 33], 0.05]]},
			{"tam": 4, "cham": {"trai": 41, "xuong": 41, "len": 41},      # giơ tay xoay cả người, rồi đẩy mạnh về phía trước
				"truoc": [[[38, 39, 40], 0.04]],
				"sau": [[[41, 42, 43, 44, 45, 46], 0.05], [[42, 43, 44, 45, 46], 0.045], [[47, 48, 49], 0.05], [[50, 51, 52, 53, 54, 55], 0.06]]},
		],
	},
}
