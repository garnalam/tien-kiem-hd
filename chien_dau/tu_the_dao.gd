extends RefCounted
## Tư thế tung chiêu của phái Đao (Biển Lửa). Chỉ Đan Hà lấy khung vẽ riêng của bộ chiêu cũ (hoa_dai_dao_nu_kn1..5);
## Chu Dã không có trong bảng: khung chiêu cũ của Chu Dã tay không, đao vẽ rời, nên dùng khung đòn J, K (dong_tac trong chieu_moi_dao.gd). Cách ghi: tu_the_cung.gd.

const BANG := {
	"hoa_dai_dao_nu": {
		"khung": preload("res://chien_dau/hoa_dai_dao_nu_kn.gd"),
		"chieu": [
			{"tam": 4, "cham": {"trai": 15, "xuong": 15, "len": 15},      # kéo đao sau lưng, lướt tới đâm thẳng qua
				"truoc": [[[2, 3, 4], 0.05], [[14], 0.05]], "sau": [[[15, 16, 17, 18, 19], 0.05], [[26, 28, 30], 0.05]]},
			{"tam": 1, "cham": {"trai": 9, "xuong": 9, "len": 9},         # hạ thấp người, xoay đao một vòng rưỡi
				"truoc": [[[4, 5], 0.055], [[6], 0.06]], "sau": [[[9, 10, 11, 12, 13, 14, 15, 16], 0.036], [[24, 26, 28, 30, 32, 34, 36, 37], 0.036], [[39, 40, 42], 0.05]]},
			{"tam": 2, "cham": {"trai": 22, "xuong": 22, "len": 22},      # cắm đao, nhắm mắt nghe lửa thở rồi mở mắt đứng dậy
				"truoc": [[[19, 20, 21], 0.06]], "sau": [[[22, 24, 26, 28, 30], 0.07], [[36, 38, 40], 0.06]]},
			{"tam": 3, "cham": {"trai": 11, "xuong": 11, "len": 11},      # giơ đao ra sau, bổ xuống sát đất
				"truoc": [[[3, 4, 5], 0.055], [[8, 9, 10], 0.035]], "sau": [[[11, 12, 13, 14, 15], 0.06], [[60, 62, 64], 0.05]]},
			{"tam": 3, "cham": {"trai": 59, "xuong": 59, "len": 59},      # lửa dồn về lưỡi đao, nhảy lên bổ xuống
				"truoc": [[[46, 47, 48, 49, 50, 51, 52, 53, 54], 0.055], [[56, 57, 58], 0.035]], "sau": [[[59, 60, 61, 62, 63, 64, 65, 66], 0.07]]},
		],
	},
}
