extends RefCounted
## Tư thế tung chiêu của phái Đàn (nốt nhạc đá): lấy khung vẽ riêng của bộ chiêu cũ (tho_dan_nam_kn1..5, tho_dan_nu_kn1..5), chọn lại khung và nhịp. Cách ghi: tu_the_cung.gd.

const GAY_NAM := {"tam": 0, "cham": {"trai": 10, "xuong": 10, "len": 10}, "truoc": [[[8, 9], 0.05]], "sau": [[[10, 13, 15, 16, 19, 21, 22, 25, 27], 0.045], [[32, 33], 0.05], [[34], 0.2], [[35, 36, 37], 0.09]]}      # tay chạy liền trên dây, tiếng cuối quạt hết sức
const VUOT_NAM := {"tam": 1, "cham": {"trai": 5, "xuong": 5, "len": 5}, "truoc": [[[2, 3], 0.06], [[4], 0.09]], "sau": [[[5, 6], 0.065], [[12, 13], 0.065], [[12, 13], 0.065], [[12, 13], 0.065], [[14, 15, 16, 17], 0.11]]}      # giơ tay rồi vuốt đi vuốt lại
const BO_NAM := {"tam": 1, "cham": {"trai": 10, "xuong": 10, "len": 10}, "truoc": [[[2, 3], 0.05]], "sau": [[[10, 11], 0.11], [[12], 0.24], [[13], 0.12], [[14, 15, 16], 0.1]]}      # giơ tay cao rồi bổ xuống mặt đàn

const GAY_NU := {"tam": 1, "cham": {"trai": 6, "xuong": 6, "len": 6}, "truoc": [[[2, 3], 0.05]], "sau": [[[6, 7, 8, 9, 6, 7, 8, 9], 0.05], [[10, 11, 12], 0.035], [[13, 14, 15, 16], 0.1]]}      # xoay người, gảy liền tay, dang tay tiếng cuối
const VUOT_NU := {"tam": 0, "cham": {"trai": 23, "xuong": 23, "len": 23}, "truoc": [[[20, 21], 0.06], [[22], 0.09]], "sau": [[[23, 24, 25, 26, 27, 28], 0.1]]}      # bật dậy, dang tay vuốt dây
const BO_NU := {"tam": 2, "cham": {"trai": 15, "xuong": 15, "len": 15}, "truoc": [[[13, 14], 0.05]], "sau": [[[15], 0.12], [[16], 0.34], [[17], 0.12], [[18, 19, 20], 0.1]]}      # xoè tay, bật dậy gảy một tiếng dài

const BANG := {
	"tho_dan_nam": {"khung": preload("res://chien_dau/tho_dan_nam_kn.gd"), "chieu": [GAY_NAM, VUOT_NAM, BO_NAM, BO_NAM, BO_NAM]},
	"tho_dan_nu": {"khung": preload("res://chien_dau/tho_dan_nu_kn.gd"), "chieu": [GAY_NU, VUOT_NU, BO_NU, BO_NU, BO_NU]},
}
