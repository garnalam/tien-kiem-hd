extends RefCounted
## Bản đồ nào có cổng (đang mở) sang bản đồ nào, để mũi tên nhiệm vụ biết đi cổng nào trước. Mở thêm cổng thì thêm vào đây;
## tools/_thu_mui_ten.gd so lại với cổng thật trong từng .tscn, thiếu hay thừa đều báo SAI.

const CONG := {
	"bai_san_ho": ["ben_cang", "rung_ngap_man"],
	"bang_ho": ["chien_truong_co", "pho_ren_kiem"],
	"ben_cang": ["bai_san_ho", "dai_tuyen_thuy", "van_dao"],
	"bien_lua": ["phuong_hoang_son"],
	"cao_nguyen_gio": ["dong_co", "thach_son_phai"],
	"chien_truong_co": ["bang_ho", "kiem_trung_chan_nui"],
	"cho_dong": ["quang_truong", "thien_co_cac"],
	"cho_gom": ["pho_bac_thang"],
	"cho_noi": ["lien_hoa_trach", "pho_kenh"],
	"cho_sa_mac": ["hoang_sa", "pho_da_do"],
	"cho_thao_duoc": ["cong_chinh", "rung_truc_xanh"],
	"cho_tuyet": ["dai_tuyen_nguoi", "lang_tho_mo"],
	"con_cat_hat": ["hoang_sa", "phe_tich_co_quoc"],
	"cong_chinh": ["cho_thao_duoc", "dai_tuyen_moc"],
	"cong_do": ["huyet_hoa", "pho_ma"],
	"dai_tuyen_moc": ["cong_chinh", "hoa_vien_cung", "thu_oc", "thung_lung_hoa"],
	"dai_tuyen_nguoi": ["cho_tuyet", "dong_tuyet", "kim_dien", "pho_ren_kiem"],
	"dai_tuyen_tho": ["pho_bac_thang", "thach_son_phai"],
	"dai_tuyen_thuy": ["ben_cang", "pho_kenh", "van_thuy_cung"],
	"dam_doc": ["trai_luu_day"],
	"dau_truong": ["hoa_vuong_cung", "pho_da_do"],
	"dich_tram": ["quang_truong"],
	"doanh_trai": ["dong_tuyet", "thanh_luy_hac_bien", "thap_thiet_ve"],
	"doi_bac_thang": ["dong_co"],
	"dong_co": ["cao_nguyen_gio", "doi_bac_thang"],
	"dong_tuyet": ["dai_tuyen_nguoi", "doanh_trai", "tuyet_linh"],
	"hau_uyen": ["ngu_hanh_dien"],
	"hoa_vien_cung": ["dai_tuyen_moc"],
	"hoa_vuong_cung": ["dau_truong"],
	"hoang_sa": ["cho_sa_mac", "con_cat_hat", "luc_chau"],
	"hoang_tho_cung": ["pho_bac_thang"],
	"huyet_hoa": ["cong_do"],
	"kiem_trung_chan_nui": ["chien_truong_co", "kiem_trung_dinh"],
	"kiem_trung_dinh": ["kiem_trung_chan_nui"],
	"kim_dien": ["dai_tuyen_nguoi"],
	"lang_tho_mo": ["cho_tuyet"],
	"lien_hoa_trach": ["cho_noi", "lien_hoa_tran"],
	"lien_hoa_tran": ["lien_hoa_trach"],
	"luc_chau": ["hoang_sa", "oc_dao_tran"],
	"ngu_hanh_dien": ["hau_uyen", "quang_truong", "thien_co_cac"],
	"oc_dao_tran": ["luc_chau"],
	"phe_tich_co_quoc": ["con_cat_hat"],
	"pho_bac_thang": ["cho_gom", "dai_tuyen_tho", "hoang_tho_cung"],
	"pho_da_do": ["cho_sa_mac", "dau_truong", "phuong_hoang_son", "xich_viem_giao"],
	"pho_kenh": ["cho_noi", "dai_tuyen_thuy"],
	"pho_ma": ["cong_do", "te_dan"],
	"pho_ren_kiem": ["bang_ho", "dai_tuyen_nguoi", "vo_duong"],
	"pho_tay": ["quang_truong"],
	"phuong_hoang_son": ["bien_lua", "pho_da_do"],
	"quang_truong": ["cho_dong", "dich_tram", "ngu_hanh_dien", "pho_tay"],
	"rung_ngap_man": ["bai_san_ho"],
	"rung_thong_nui": ["thach_son_phai"],
	"rung_tro": ["thien_nien_lam", "thu_oc"],
	"rung_truc_xanh": ["cho_thao_duoc", "thien_nien_lam"],
	"te_dan": ["pho_ma", "tien_dien"],
	"thach_son_phai": ["cao_nguyen_gio", "dai_tuyen_tho", "rung_thong_nui"],
	"thanh_luy_hac_bien": ["doanh_trai"],
	"thap_thiet_ve": ["doanh_trai", "thap_thiet_ve_2"],
	"thap_thiet_ve_2": ["thap_thiet_ve", "thap_thiet_ve_3"],
	"thap_thiet_ve_3": ["thap_thiet_ve_2"],
	"thien_co_cac": ["cho_dong", "ngu_hanh_dien"],
	"thien_nien_lam": ["rung_tro", "rung_truc_xanh", "vach_day_leo"],
	"thu_oc": ["dai_tuyen_moc", "rung_tro"],
	"thung_lung_hoa": ["dai_tuyen_moc"],
	"tien_dien": ["te_dan"],
	"trai_luu_day": ["dam_doc"],
	"tuyet_linh": ["dong_tuyet"],
	"vach_day_leo": ["thien_nien_lam"],
	"van_dao": ["ben_cang"],
	"van_thuy_cung": ["dai_tuyen_thuy"],
	"vo_duong": ["pho_ren_kiem"],
	"xich_viem_giao": ["pho_da_do"],
}


## Đang ở bản đồ `tu`, muốn tới `den` (tên tệp, không đuôi): bản đồ kế tiếp phải sang; "" = không có đường đi bộ.
static func ke(tu: String, den: String) -> String:
	var truoc := {tu: ""}
	var hang := [tu]
	while not hang.is_empty() and not truoc.has(den):
		var x: String = hang.pop_front()
		for y: String in CONG.get(x, []):
			if not truoc.has(y):
				truoc[y] = x
				hang.append(y)
	if tu == den or not truoc.has(den):
		return ""
	var b := den
	while truoc[b] != tu:
		b = truoc[b]
	return b
