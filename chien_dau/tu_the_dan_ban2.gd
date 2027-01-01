extends RefCounted
## Tư thế tung chiêu của phái Đàn (Nối Dây): lấy khung vẽ riêng của bộ chiêu cũ (tho_dan_nam_kn1..5, tho_dan_nu_kn1..5), chọn lại khung và nhịp. Cách ghi: tu_the_cung.gd.

const BANG := {
	"tho_dan_nam": {
		"khung": preload("res://chien_dau/tho_dan_nam_kn.gd"),
		"chieu": [
			{"tam": 1, "cham": {"trai": 5, "xuong": 5, "len": 5},         # giơ tay rồi quạt mạnh một tiếng
				"truoc": [[[2, 3], 0.05], [[4], 0.06]], "sau": [[[5, 6], 0.08], [[7, 8], 0.07]]},
			{"tam": 1, "cham": {"trai": 5, "xuong": 5, "len": 5},         # quạt dây ra, giật tay về, quạt đứt
				"truoc": [[[2, 3], 0.05], [[4], 0.06]], "sau": [[[5, 6, 7], 0.08], [[10, 11, 12], 0.09], [[13, 14, 15], 0.08]]},
			{"tam": 2, "cham": {"trai": 5, "xuong": 5, "len": 5},
				"truoc": [[[2, 3], 0.06], [[4], 0.08]], "sau": [[[5, 6, 7, 8], 0.1]]},
			{"tam": 3, "cham": {"trai": 5, "xuong": 5, "len": 5},         # gảy ba nhịp
				"truoc": [[[2, 3], 0.05], [[4], 0.06]], "sau": [[[5, 6], 0.075], [[3, 4], 0.075], [[5, 6], 0.075], [[10, 11], 0.075], [[12], 0.08], [[13, 14, 15], 0.09]]},
			{"tam": 0, "cham": {"trai": 10, "xuong": 10, "len": 10},      # dậm chân, tay chạy liền bảy dây, tiếng cuối quạt hết sức
				"truoc": [[[4, 5], 0.05], [[8, 9], 0.06]], "sau": [[[10, 13, 15, 16, 19, 21, 22, 25, 27, 28, 31], 0.075], [[32, 33], 0.08], [[34, 35, 36, 37], 0.1]]},
		],
	},
	"tho_dan_nu": {
		"khung": preload("res://chien_dau/tho_dan_nu_kn.gd"),
		"chieu": [
			{"tam": 0, "cham": {"trai": 23, "xuong": 23, "len": 23},      # bật dậy, dang tay gảy một tiếng
				"truoc": [[[20, 21], 0.05], [[22], 0.06]], "sau": [[[23, 24], 0.08], [[25, 26], 0.07]]},
			{"tam": 2, "cham": {"trai": 17, "xuong": 17, "len": 17},      # gảy, thu tay kéo về, gảy đứt
				"truoc": [[[14, 15, 16], 0.05]], "sau": [[[17, 18, 19], 0.08], [[13, 14, 15, 16], 0.07], [[17, 18, 19], 0.08]]},
			{"tam": 4, "cham": {"trai": 4, "xuong": 4, "len": 4},         # quỳ xuống gảy
				"truoc": [[[1, 2, 3], 0.065]], "sau": [[[4, 5, 6, 7, 8], 0.09]]},
			{"tam": 2, "cham": {"trai": 4, "xuong": 4, "len": 4},         # gảy ba nhịp, nhịp cuối bật dậy
				"truoc": [[[1, 2, 3], 0.055]], "sau": [[[4, 5, 6], 0.1], [[10, 11, 12], 0.09], [[15, 16], 0.055], [[17, 18, 19], 0.09]]},
			{"tam": 1, "cham": {"trai": 6, "xuong": 6, "len": 6},         # xoay một vòng, gảy liền tay, dang tay tiếng cuối
				"truoc": [[[0, 1, 2, 3], 0.05]], "sau": [[[6, 7, 8, 9, 6, 7, 8, 9], 0.085], [[10, 11, 12], 0.09], [[13, 14, 15, 16], 0.1]]},
		],
	},
}
