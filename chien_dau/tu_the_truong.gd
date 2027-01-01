extends RefCounted
## Tư thế tung chiêu của phái Trượng (Một Hơi Thở): lấy khung người vẽ riêng của bộ chiêu cũ (thuy_truong_kn1..5, thuy_truong_nu_kn1..5). Cách ghi: tu_the_cung.gd.

const BANG := {
	"thuy_truong": {
		"khung": preload("res://chien_dau/thuy_truong_kn.gd"),
		"chieu": [
			{"tam": 2, "cham": {"trai": 4, "xuong": 4, "len": 4},          # rút trượng, đâm thẳng một nhát, đứng yên
				"truoc": [[[1, 2], 0.05], [[3], 0.07]], "sau": [[[4, 5, 6, 7, 8, 9], 0.05], [[10, 11], 0.05]]},
			{"tam": 0, "cham": {"trai": 26, "xuong": 26, "len": 26},       # giơ trượng lên rồi ấn ngang xuống
				"truoc": [[[14, 15, 17], 0.06], [[22, 23, 24, 25], 0.035]], "sau": [[[26, 27, 28, 29, 30, 31, 32], 0.055], [[54], 0.06]]},
			{"tam": 0, "cham": {"trai": 4, "xuong": 4, "len": 4},          # quỳ một gối, chống trượng, nín thở
				"truoc": [[[1, 2, 3], 0.055]], "sau": [[[4, 5, 6, 7, 8, 9, 10, 11], 0.065], [[12, 13], 0.05]]},
			{"tam": 3, "cham": {"trai": 29, "xuong": 29, "len": 29},       # cắm trượng, đưa nắm tay ra bóp bong bóng
				"truoc": [[[2, 3, 4, 5], 0.05]], "sau": [[[29, 30, 31, 32, 33, 34, 35, 36, 37], 0.06], [[48], 0.05]]},
			{"tam": 4, "cham": {"trai": 20, "xuong": 20, "len": 20},       # nâng trượng cho nước dâng, giữ, rồi giáng xuống
				"truoc": [[[3, 4], 0.05], [[17, 18, 19], 0.05]], "sau": [[[20, 21, 22, 23, 24, 26, 28, 30, 32, 34, 36, 38, 40, 42, 44, 46], 0.07], [[50, 51, 52, 53], 0.05], [[55, 56, 57, 58], 0.055]]},
		],
	},
	"thuy_truong_nu": {
		"khung": preload("res://chien_dau/thuy_truong_nu_kn.gd"),
		"chieu": [
			{"tam": 4, "cham": {"trai": 4, "xuong": 4, "len": 4},          # một nhát trăng khuyết bổ xuống
				"truoc": [[[1, 2], 0.05], [[3], 0.07]], "sau": [[[4, 5, 6, 7, 8, 9], 0.05], [[10, 11], 0.05]]},
			{"tam": 3, "cham": {"trai": 54, "xuong": 54, "len": 54},       # vung trượng qua đầu rồi ấn xuống
				"truoc": [[[49, 50, 51, 52], 0.05], [[53], 0.05]], "sau": [[[54, 55, 56, 57, 58, 59, 60], 0.055], [[77], 0.06]]},
			{"tam": 1, "cham": {"trai": 24, "xuong": 24, "len": 24},       # nhấc trượng, cắm xuống, nước toé quanh chân
				"truoc": [[[21, 22, 23], 0.055]], "sau": [[[24, 25, 26, 27, 28, 29, 30, 31], 0.065], [[60], 0.06]]},
			{"tam": 1, "cham": {"trai": 39, "xuong": 39, "len": 39},       # xoay trượng ra sau, đưa bàn tay ra giữ bong bóng
				"truoc": [[[26, 27, 28, 37], 0.05]], "sau": [[[39, 40, 41, 42, 43, 44, 45, 46, 47], 0.06], [[58], 0.05]]},
			{"tam": 4, "cham": {"trai": 22, "xuong": 22, "len": 22},       # xoay một vòng, nhấc khỏi mặt đất, nhắm mắt kéo cả biển lên, rồi giáng xuống
				"truoc": [[[11, 12, 13, 14, 15, 16, 17], 0.036]], "sau": [[[22, 23, 24, 25, 26, 28, 30, 32, 34, 36, 38, 40, 42, 44, 46, 48], 0.07], [[51, 52, 53], 0.06, 3], [[54, 55, 56, 57], 0.06, 3]]},
		],
	},
}
