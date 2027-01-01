extends RefCounted
## Tư thế tung chiêu của phái Rìu (Dựng Đá). Chỉ Kiều Mãn lấy khung vẽ riêng của bộ chiêu cũ (tho_riu_nu_kn1..5);
## Nghiêm Thạch không có trong bảng: khung chiêu cũ tay không, rìu vẽ rời, nên dùng khung đòn J, K (dong_tac trong chieu_moi_riu.gd). Cách ghi: tu_the_cung.gd.

const BANG := {
	"tho_riu_nu": {
		"khung": preload("res://chien_dau/tho_riu_nu_kn.gd"),
		"chieu": [
			{"tam": 2, "cham": {"trai": 40, "xuong": 43, "len": 38},      # vác rìu lên vai, bật người bổ dọc xuống
				"truoc": [[[33, 35, 36], 0.05], [[37, 38, 39], 0.045]], "sau": [[[40, 41, 42, 43, 44, 45], 0.055], [[50, 51], 0.05]]},
			{"tam": 3, "cham": {"trai": 14, "xuong": 15, "len": 17},      # xuống tấn, giơ rìu giậm mạnh
				"truoc": [[[9, 10, 11], 0.05], [[12, 13], 0.05]], "sau": [[[14], 0.06], [[15, 16, 17, 18, 19], 0.065]]},
			{"tam": 3, "cham": {"trai": 52, "xuong": 53, "len": 52},      # chống cán rìu xuống đất, đứng thẳng
				"truoc": [[[48, 49, 50, 51], 0.05]], "sau": [[[52, 53, 54, 55, 56, 57, 58, 59], 0.07], [[74], 0.05]]},
			{"tam": 4, "cham": {"trai": 54, "xuong": 46, "len": 43},      # ghì rìu ra sau rồi quét mạnh tới trước
				"truoc": [[[44, 46, 48], 0.05], [[52, 53], 0.055]], "sau": [[[54, 55, 56, 57, 58, 59], 0.06], [[63, 64], 0.05]]},
			{"tam": 3, "cham": {"trai": 43, "xuong": 46, "len": 44},      # nhảy lên, dồn cả người bổ xuống
				"truoc": [[[37, 38], 0.07], [[39, 40, 41], 0.07], [[42], 0.09]], "sau": [[[43, 44, 45, 46, 47], 0.09], [[48, 49], 0.05]]},
		],
	},
}
