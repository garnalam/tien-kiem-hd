extends RefCounted
## Dữ liệu hệ thống kỹ năng (docs/he_thong_ky_nang.md). Thêm chiêu mới chỉ cần thêm một dòng vào CHIEU
## và tên nó vào NHANH, không phải sửa code: cách ra đòn chọn trong các "kieu" có sẵn ở chien_dau.gd (thi_trien).
##
## Mỗi chiêu:
##   ten, he, loai: "don" (đánh 1 con), "nhieu" (nhiều con kèm hiệu ứng xấu), "buff" (cho mình),
##                  "tuyet" (tuyệt kỹ, cả vùng), "noi_tai" (luôn có tác dụng, không chiếm ô)
##   mo_ta: một dòng hiện trong bảng kỹ năng
##   mp, hoi, sat: mảng 5 bậc. sat nhân với sat_thuong của nhân vật (đòn J nhát 1 = 1.0)
##   tam: tầm nhắm (m), so: số mục tiêu tối đa, ban_kinh: bán kính nổ / vùng
##   hieu_ung: hiệu ứng xấu gây lên quái {loai, giay, luc (mảng 5 bậc hoặc số), ti_le (0..1, mặc định 1)}
##             loai: dot (đốt), cham, dong_bang, chay_mau, pha_giap, doc, choang, day_lui
##   buff: cho bản thân {giay, giam_sat, tang_cong, hut_mau} mỗi khoá là mảng 5 bậc hoặc số
##   noi_tai: {loai, ...}: "dot_khi_danh" (ti_le), "danh_quai_chay" (tang)
##   dang: dáng ra chiêu: "chieu" (dáng chiêu K), "bo" (nhát 3 nhảy bổ), "chem" (nhát 1)
##   kieu: cách ra đòn (chien_dau.gd thi_trien): diem, phong, quat, mua, mua_lon, quanh, buff
##   hinh: tên hình hiệu ứng / loại vật rơi / hình phi tiêu bay (tuỳ kieu), mau: màu ánh đèn và chớp nổ
##   vfx: hình riêng của chiêu (chien_dau/<anh>.png, vẽ bằng PixelLab vfx_workbench, xem chien_dau.gd kn_vfx):
##        {anh, cot, hang, so, w, h, neo (điểm đặt xuống đất/vào chỗ nổ), fps, co (phóng to),
##         trung (giây tới lúc đòn chạm), mot (kieu quanh: chỉ một hình lớn, bỏ các vòng cột lửa)}
##   co_bay: cỡ tấm hình phi tiêu khi bay (kieu phong, quat), mét ngang x dọc; khung_bay: số khung chạy
##           (ảnh <hinh>_0.png ...); vfx_trung: hình nổ chỗ phi tiêu trúng (như vfx, dat = false)
##   rung, chop, dung, cham: cảm giác đòn lúc chạm (chien_dau.gd _kn_va): rung máy quay, chớp màn hình
##           (độ đậm 0..1), dừng hình (giây), cham = true: tuyệt kỹ làm chậm quái và nhạt màu cảnh lúc ra chiêu
##   kieu buff có vfx: hình chạy một lần sau lưng lúc bật buff
##   aura: hình lặp quanh người lúc buff còn (nhan_vat.gd _hien_aura): {co, sau = {...}, truoc = {...}},
##         mỗi lớp {anh, cot, hang, so, w, h, neo (điểm chân), fps}; sau = sau lưng, truoc = trước người

const KHOI_DAU := {
	"hoa_dai_dao": ["huyen_hoa_dao", "phan_giap", "liet_diem_thang_long", "thien_hoa_lac", "tam_muoi_chan_hoa"],
	"hoa_dai_dao_nu": ["huyen_hoa_dao", "phan_giap", "liet_diem_thang_long", "thien_hoa_lac", "tam_muoi_chan_hoa"],
	"hoa_tieu4": ["hoa_tieu", "liet_hoa_phan_kim", "liet_hoa_phan_tam", "truy_phong_tieu", "van_thien_kiep_hoa"],
	"hoa_tieu4_nam": ["hoa_tieu", "liet_hoa_phan_kim", "liet_hoa_phan_tam", "truy_phong_tieu", "van_thien_kiep_hoa"],
	"kim_kiem": ["kim_quang_nhat_thiem", "mai_hoa_kiem_vu", "kiem_khi_tram", "ngu_kiem_phi_tien", "van_kiem_quy_tong"],
	"kim_giao": ["long_thuong_xuyen_van", "bach_diem_thuong_anh", "phi_long_hoi_thuong", "thien_thuong_truy", "kim_long_pha_thien"],
	"kim_giao_nu": ["long_thuong_xuyen_van", "bach_diem_thuong_anh", "phi_long_hoi_thuong", "thien_thuong_truy", "kim_long_pha_thien"],
	"moc_cung": ["truy_hon_tien", "lien_chau_tien", "pha_lam_tien_kn", "lac_nhan_xa", "van_tien_xuyen_van"],
	"moc_cung_nu": ["truy_hon_tien", "lien_chau_tien", "pha_lam_tien_kn", "lac_nhan_xa", "van_tien_xuyen_van"],
	"moc_gay": ["ban_can_tao_dia", "phong_ba_loan_con", "thang_long_con", "thanh_long_bat_con", "van_moc_hoi_xuan"],
	"moc_gay_nam": ["ban_can_tao_dia", "phong_ba_loan_con", "thang_long_con", "thanh_long_bat_con", "van_moc_hoi_xuan"],
	"thuy_truong": ["thuy_tien", "bang_lang_thu", "thuy_lao_thang", "thuy_kinh_ho_the", "dai_hai_trieu_am"],
	"thuy_truong_nu": ["thuy_tien", "bang_lang_thu", "thuy_lao_thang", "thuy_kinh_ho_the", "dai_hai_trieu_am"],
	"thuy_quat": ["phong_diep_tram", "tan_hoa_phien_vu", "phien_phong_lang", "toan_phong_phien", "bang_phong_quyen"],
	"thuy_quat_nam": ["phong_diep_tram", "tan_hoa_phien_vu", "phien_phong_lang", "toan_phong_phien", "bang_phong_quyen"],
	"tho_riu": ["khai_son_liet_dia", "hoi_toan_phi_phu", "chan_dia_liet_thach", "ba_vuong_hoanh_tao", "khai_thien_pha_thach"],
	"tho_riu_nu": ["khai_son_liet_dia", "hoi_toan_phi_phu", "chan_dia_liet_thach", "ba_vuong_hoanh_tao", "khai_thien_pha_thach"],
	"tho_dan_nu": ["cam_am_tram", "lien_huyen_khuc", "thach_am_chan", "son_ha_chan", "thien_am_quy_tong"],
	"tho_dan_nam": ["cam_am_tram", "lien_huyen_khuc", "thach_am_chan", "son_ha_chan", "thien_am_quy_tong"],
	"kim_kiem_nam": ["kim_quang_nhat_thiem", "mai_hoa_kiem_vu", "kiem_khi_tram", "ngu_kiem_phi_tien", "van_kiem_quy_tong"],
}
const SO_O := 5            # số ô trên thanh kỹ năng (phím 1..5)
const BAC_TOI_DA := 5
const CAN_BAC_TRUOC := 2   # chiêu bậc sau chỉ mở khi chiêu bậc trước đạt chừng này
const DIEM_DAU := 4        # điểm kỹ năng có sẵn lúc vào game
const KINH_NGHIEM := {"ma": 30, "khi": 20, "coc": 40}   # giết một con được bao nhiêu
const MAU_HE := {
	"kim": Color(1.0, 0.85, 0.4), "moc": Color(0.55, 1.0, 0.45), "thuy": Color(0.45, 0.8, 1.0),
	"hoa": Color(1.0, 0.55, 0.25), "tho": Color(0.95, 0.75, 0.4),
}
const TEN_HE := {"kim": "Kim", "moc": "Mộc", "thuy": "Thủy", "hoa": "Hỏa", "tho": "Thổ"}
const TEN_HIEU_UNG := {
	"dot": "Đốt", "cham": "Chậm", "dong_bang": "Đóng băng", "chay_mau": "Chảy máu", "pha_giap": "Phá giáp",
	"doc": "Trúng độc", "choang": "Choáng", "day_lui": "Đẩy lùi",
}

## Nhân vật nào thuộc nước nào, dùng vũ khí gì (vũ khí = nhánh chính, xếp trước trong bảng).
## Chưa có tên ở đây thì chưa có kỹ năng (thanh 1..5 để trống).
const NHAN_VAT := {
	"nu_024": ["hoa", "dao"],
	"hoa_dai_dao": ["hoa", "dao"], "hoa_dai_dao_nu": ["hoa", "dao"],
	"hoa_tieu4": ["hoa", "tieu"], "hoa_tieu4_nam": ["hoa", "tieu"],
	"kim_kiem": ["kim", "kiem"], "kim_kiem_nam": ["kim", "kiem"],
	"kim_giao": ["kim", "giao"], "kim_giao_nu": ["kim", "giao"], "moc_cung": ["moc", "cung"], "moc_cung_nu": ["moc", "cung"], "moc_gay": ["moc", "gay"], "moc_gay_nam": ["moc", "gay"], "thuy_truong": ["thuy", "truong"], "thuy_truong_nu": ["thuy", "truong"], "thuy_quat": ["thuy", "quat"], "thuy_quat_nam": ["thuy", "quat"], "tho_riu": ["tho", "riu"], "tho_riu_nu": ["tho", "riu"], "tho_dan_nu": ["tho", "dan"], "tho_dan_nam": ["tho", "dan"],
}

## Cây kỹ năng của từng nước: mỗi vũ khí một nhánh 5 bậc, "chung" là chiêu của cả nước, không cần bậc trước.
const NHANH := {
	"hoa": {
		"dao": {"ten": "Nhánh Đao", "chieu": ["huyen_hoa_dao", "phan_giap", "chay_lan", "liet_diem_thang_long", "thien_hoa_lac", "tam_muoi_chan_hoa"]},
		"tieu": {"ten": "Nhánh Tiêu", "chieu": ["hoa_tieu", "liet_hoa_phan_kim", "hoa_vu", "liet_hoa_phan_tam", "truy_phong_tieu", "van_thien_kiep_hoa"]},
		"chung": {"ten": "Chung", "chieu": ["thi_huyet_no_diem", "hoa_vu_ho_than"]},
	},
	"kim": {
		"giao": {"ten": "Nhánh Giáo", "chieu": ["long_thuong_xuyen_van", "bach_diem_thuong_anh", "phi_long_hoi_thuong", "thien_thuong_truy", "kim_long_pha_thien"]},
		"kiem": {"ten": "Nhánh Kiếm", "chieu": ["kim_quang_nhat_thiem", "mai_hoa_kiem_vu", "kiem_khi_tram", "ngu_kiem_phi_tien", "van_kiem_quy_tong"]},
	},
	"moc": {
		"cung": {"ten": "Nhánh Cung", "chieu": ["truy_hon_tien", "lien_chau_tien", "pha_lam_tien_kn", "lac_nhan_xa", "van_tien_xuyen_van"]},
		"gay": {"ten": "Nhánh Gậy", "chieu": ["ban_can_tao_dia", "phong_ba_loan_con", "thang_long_con", "thanh_long_bat_con", "van_moc_hoi_xuan"]},
	},
	"thuy": {
		"truong": {"ten": "Nhánh Trượng", "chieu": ["thuy_tien", "bang_lang_thu", "thuy_lao_thang", "thuy_kinh_ho_the", "dai_hai_trieu_am"]},
		"quat": {"ten": "Nhánh Quạt", "chieu": ["phong_diep_tram", "tan_hoa_phien_vu", "phien_phong_lang", "toan_phong_phien", "bang_phong_quyen"]},
	},
	"tho": {
		"riu": {"ten": "Nhánh Rìu", "chieu": ["khai_son_liet_dia", "hoi_toan_phi_phu", "chan_dia_liet_thach", "ba_vuong_hoanh_tao", "khai_thien_pha_thach"]},
		"dan": {"ten": "Nhánh Đàn", "chieu": ["cam_am_tram", "lien_huyen_khuc", "thach_am_chan", "son_ha_chan", "thien_am_quy_tong"]},
	},
}

const CHIEU := {
	# ---------- Hỏa, nhánh Đao (đánh gần, sát thương) ----------
	"huyen_hoa_dao": {
		ten = "Huyền Hỏa Đao", he = "hoa", loai = "nhieu",
		mo_ta = "Mở đòn: lướt xuyên qua kẻ địch, rút đao chém ngang một nhát. Mọi con dọc đường lướt trúng đòn và bị gắn Hỏa ấn, đường lửa cháy lại trên đất vài giây.",
		mp = [18, 17, 16, 15, 14], hoi = [4.0, 3.7, 3.4, 3.1, 2.8], sat = [2.4, 2.8, 3.2, 3.6, 4.0],
		tam = 8.0, so = 1, ban_kinh = 1.3,
		hieu_ung = {loai = "dot", giay = 3.0, luc = [3, 4, 5, 6, 7]},
		dang = "chem", kieu = "diem", hinh = "cot_lua", mau = Color(1.0, 0.55, 0.25),
		# Class Đao Hỏa, chiêu 1: lướt xuyên (qua = dừng sau lưng con đang nhắm), quay lại không cần, rút đao chém ngang;
		# chém dọc cả đường lướt (vung "duong"), gắn 1 Hỏa ấn, để lại đường lửa (vet_lua)
		chuoi = [
			# Bản kiếm hiệp (dáng kn_dao_phap): hạ thế tấn, tay đặt chuôi đao ...
			{anh = "kn_dao_phap", so = 17, fps = 24.0, tu_anh = 0, den_anh = 6, trung_anh = 99, hang = "luot"},
			# ... khoảng lặng (cảnh tối, quái chậm), rồi rút đao chém một nhát lướt xuyên: nét mực thủy mặc, bụi gió cuốn ...
			{anh = "kn_dao_phap", so = 17, fps = 30.0, tu_anh = 7, den_anh = 11, trung_anh = 99, hang = "luot", lang = 0.3, giay = 0.13,
				lao = 1.0, qua = 2.6, bong = true, bui = true, cung_vao = {anh = "vet_dao_muc", thep = true, co_thep = 0.95, dep = 0.42, co = 1.35, xoay = -8.0, giay = 0.28}},
			# ... thu thế đứng yên sau lưng địch; chém xong một nhịp, cả đường địch mới tóe vết mực lửa
			{anh = "kn_dao_phap", so = 17, fps = 10.0, tu_anh = 11, den_anh = 16, trung_anh = 14, hang = "luot", giu = true, sat = 1.0,
				vung = "duong", tam = 1.5, day = 5.0, an = 1, bep = 0.8, muc_quai = {anh = "vet_dao_muc", dep = 0.5, co = 0.75, xoay = -20.0, giay = 0.3},
				rung = 0.5, chop = 0.12, dung = 0.09, sang = 3.0, khung_dung = 0.0, tia = 0.35},
		],
	},
	"phan_giap": {
		ten = "Phần Giáp", he = "hoa", loai = "nhieu",
		mo_ta = "Áp sát chém chéo hai nhát thành chữ thập lửa rồi đâm thẳng hai mũi, phá giáp. Mũi đâm cuối kích nổ Hỏa ấn trên con trúng: mỗi tầng thêm sát thương.",
		mp = [24, 23, 22, 21, 20], hoi = [7.0, 6.5, 6.0, 5.5, 5.0], sat = [1.6, 1.8, 2.0, 2.2, 2.5],
		tam = 7.0, so = [2, 2, 3, 3, 4], ban_kinh = 1.0,
		hieu_ung = {loai = "pha_giap", giay = 5.0, luc = [0.2, 0.25, 0.3, 0.35, 0.4], kem = {loai = "dot", giay = 3.0, luc = [3, 3, 4, 4, 5]}},
		dang = "chieu", kieu = "diem", hinh = "cot_lua", mau = Color(1.0, 0.45, 0.2),
		# Class Đao Hỏa, chiêu 2: chữ X (chém chéo xuống, chém chéo ngược), hai mũi đâm; mũi cuối kích nổ Hỏa ấn (no_an)
		chuoi = [
			# Bản kiếm hiệp (dáng kn_phan_giap): hai nhát chém chéo hai tay vặn người thành chữ X nét mực ...
			{anh = "kn_phan_giap", so = 17, fps = 22.0, tu_anh = 0, den_anh = 6, trung_anh = 5, hang = "luot", da = 1.3, lao = 10.0, toi = 1.2,
				nhich = 4.0, sat = 0.35, tam = 2.4, day = 2.0, bep = 0.5, dung = 0.04, rung = 0.15, khung_dung = 0.04, tia = 0.3,
				cung = {anh = "vet_dao_muc", thep = true, xoay = 30.0, co = 0.9, giay = 0.22}},
			{anh = "kn_phan_giap", so = 17, fps = 22.0, tu_anh = 7, den_anh = 10, trung_anh = 9, hang = "luot", nhich = 4.0, sat = 0.35, tam = 2.4,
				day = 2.0, bep = 0.5, dung = 0.04, rung = 0.15, khung_dung = 0.04, tia = 0.3,
				cung = {anh = "vet_dao_muc", thep = true, xoay = -30.0, nguoc = true, co = 0.9, giay = 0.22}},
			# ... khoảng lặng, rồi xuống tấn sâu đâm thẳng một mũi dồn cả người: phá giáp, kích nổ Hỏa ấn
			{anh = "kn_phan_giap", so = 17, fps = 20.0, tu_anh = 11, den_anh = 16, trung_anh = 14, hang = "luot", lang = 0.22, nhich = 12.0, bui = true,
				sat = 0.8, tam = 3.0, day = 10.0, no_an = 0.5, bep = 0.9, rung = 0.4, chop = 0.08, dung = 0.07, sang = 3.0, khung_dung = 0.12, tia = 0.25,
				cung = {anh = "vet_dao_muc", dep = 0.18, co = 1.4, giay = 0.25}},
		],
	},
	"liet_diem_thang_long": {
		ten = "Liệt Diễm Thăng Long", he = "hoa", loai = "nhieu",
		mo_ta = "Hạ thấp người rồi chém hất ngược lên, lửa bốc thành hàng cột như rồng lửa vút lên trước mặt. Quái phía trước bị hất tung lên không và gắn Hỏa ấn.",
		mp = [20, 19, 18, 17, 16], hoi = [6.0, 5.6, 5.2, 4.8, 4.4], sat = [2.0, 2.3, 2.6, 2.9, 3.3],
		tam = 6.0, ban_kinh = 2.8,
		hieu_ung = {loai = "dot", giay = 3.0, luc = [3, 4, 5, 6, 7]},
		dang = "chem", kieu = "diem", hinh = "cot_lua", mau = Color(1.0, 0.45, 0.15),
		# Class Đao Hỏa, chiêu 3 (hất): áp sát, chém hất lên (hat = lực hất tung), hàng cột lửa trước mặt (cot)
		chuoi = [
			# Bản kiếm hiệp (dáng kn_thang_long2): áp sát, hạ người thật thấp, đao sát đất sau lưng ...
			{anh = "kn_thang_long2", so = 17, fps = 22.0, tu_anh = 0, den_anh = 9, trung_anh = 99, hang = "luot", lao = 8.0, toi = 1.3},
			# ... khoảng lặng, rồi chém vút một nhát chéo từ đất lên trời, cả người nhón lên; thu thế giơ đao cao
			{anh = "kn_thang_long2", so = 17, fps = 18.0, tu_anh = 10, den_anh = 16, trung_anh = 12, hang = "luot", lang = 0.2, sat = 1.0, vung = "quat", tam = 2.8,
				day = 2.0, hat = 11.0, an = 1, cot = 2, bep = 0.8, bui = true, rung = 0.4, chop = 0.1, dung = 0.06, sang = 3.0, khung_dung = 0.12, tia = 0.25,
				cung = {anh = "vet_dao_muc", thep = true, nguoc = true, co = 1.15, xoay = 12.0, giay = 0.25}},
		],
	},
	"thien_hoa_lac": {
		ten = "Thiên Hỏa Lạc", he = "hoa", loai = "nhieu",
		mo_ta = "Lướt tới, tung người lên cao rồi bổ đao thẳng xuống. Mặt đất nứt toác, vòng cột lửa phun lên. Quái đang bị hất trên không bị đập xuống đất và chịu gấp rưỡi sát thương.",
		mp = [24, 23, 22, 21, 20], hoi = [8.0, 7.5, 7.0, 6.5, 6.0], sat = [3.0, 3.4, 3.8, 4.3, 4.8],
		tam = 7.0, ban_kinh = 3.0,
		hieu_ung = {loai = "dot", giay = 3.0, luc = [4, 5, 6, 7, 8]},
		dang = "bo", kieu = "diem", hinh = "cot_lua", mau = Color(1.0, 0.5, 0.2),
		# Class Đao Hỏa, chiêu 4 (truy kích): bổ đất, đánh ngã (đập quái trên không xuống), khong_trung = nhân sát thương lên quái đang bay
		chuoi = [
			# Bản kiếm hiệp (dáng kn_thien_hoa): lao tới vừa giơ đao lên quá đầu ...
			{anh = "kn_thien_hoa", so = 17, fps = 24.0, tu_anh = 0, den_anh = 7, trung_anh = 99, hang = "luot", lao = 18.0, toi = 1.8},
			# ... treo đao một nhịp (khoảng lặng), bổ thẳng một nhát dọc, xuống tấn sâu cắm đao xuống đất rồi đứng yên
			{anh = "kn_thien_hoa", so = 17, fps = 18.0, tu_anh = 8, den_anh = 16, trung_anh = 11, hang = "luot", lang = 0.25, nhay = 1.4, sat = 1.0, vung = "dat", tam = 2.6,
				day = 12.0, nga = true, khong_trung = 1.5, an = 1, cot_vong = 4, co_song = 1.6, bep = 1.0, bui = true, rung = 0.8, chop = 0.15,
				dung = 0.11, sang = 4.0, khung_dung = 0.16, tia = 0.25, tre_cot = 0.14, cung = {anh = "vet_dao_muc", thep = true, co = 1.35, xoay = 5.0, giay = 0.28}},
		],
	},
	"chay_lan": {
		ten = "Cháy Lan", he = "hoa", loai = "noi_tai",
		mo_ta = "Nội tại: đòn đánh có tỉ lệ đốt quái.",
		noi_tai = {loai = "dot_khi_danh", ti_le = [0.1, 0.15, 0.2, 0.25, 0.3], giay = 2.5, luc = [2, 3, 3, 4, 5]},
	},
	"thi_huyet_no_diem": {
		ten = "Thị Huyết Nộ Diễm", he = "hoa", loai = "buff",
		mo_ta = "Đứng tấn vận khí, lưỡi đao rực đỏ, lửa giận bốc nhẹ sau lưng: tăng sát thương, đánh trúng hút máu.",
		mp = [30, 29, 28, 27, 26], hoi = [18.0, 17.0, 16.0, 15.0, 14.0],
		buff = {giay = 8.0, tang_cong = [0.2, 0.25, 0.3, 0.35, 0.4], hut_mau = [0.05, 0.06, 0.07, 0.08, 0.1]},
		aura = {co = 0.5, sau = {phat = 0.8, anh = "kn_thi_huyet_no_diem", cot = 4, hang = 3, so = 12, w = 68, h = 103, neo = Vector2(34, 88), fps = 12.0}},
		chuoi = [
			{anh = "kn_thi_huyet", so = 13, fps = 14.0, trung_anh = 11, hang = "chieu", den = 8, sat = 0.0, vung = "khong",
				buff = true, rung = 0.3, chop = 0.08, sang = 4.0},
		],
		dang = "chieu", kieu = "buff", mau = Color(1.0, 0.3, 0.2),
	},
	"tam_muoi_chan_hoa": {
		ten = "Tam Muội Chân Hỏa", he = "hoa", loai = "tuyet",
		mo_ta = "Tuyệt kỹ: xoay đao thành lốc lửa cuốn tới (bấm hướng để lái), hút quái vào và cứa liên tục, gắn Hỏa ấn. Kết bằng nhát bổ giữa lốc kích nổ mọi Hỏa ấn quanh người.",
		mp = [60, 58, 56, 54, 52], hoi = [30.0, 28.0, 26.0, 24.0, 22.0], sat = [4.0, 4.6, 5.2, 5.8, 6.5],
		tam = 0.0, ban_kinh = 4.5,
		hieu_ung = {loai = "dot", giay = 4.0, luc = [5, 6, 7, 8, 10]},
		dang = "bo", kieu = "quanh", hinh = "cot_lua", mau = Color(1.0, 0.5, 0.2),
		chuoi = [
			# Lốc đao: xoay cả người lặp trong "lap" giây, tiến tới (bấm hướng để lái), hút quái vào, mỗi nhịp một vòng đao mực viền lửa
			{bep = 0.3, bong = true, dung = 0.025, cung = {anh = "vet_dao_muc", vong = true, dep = 0.4, co = 1.15, giay = 0.15, loc = 2, than = 3},
				anh = "kn_tam_muoi", so = 17, fps = 30.0, tu_anh = 2, den_anh = 11, hang = "j2", lap = 1.6, di = 3.2, nhip = 0.2,
				sat = 0.22, vung = "tron", tam = 2.4, day = 0.5, hut = 0.5, an = 1, rung = 0.1, sang = 3.0, tia = 0.35},
			# dừng lốc: đảo đao một vòng rồi giơ quá đầu (dáng kn_tam_muoi_ket, liền mạch, không đứng chờ) ...
			{anh = "kn_tam_muoi_ket", so = 17, fps = 26.0, tu_anh = 3, den_anh = 9, trung_anh = 99, hang = "luot", bong = true},
			# ... khoảng lặng, bổ kết thẳng xuống, kích nổ mọi Hỏa ấn quanh người; đủ chuỗi đỉnh thì thêm màn kết liên hoàn (ket)
			{anh = "kn_tam_muoi_ket", so = 17, fps = 18.0, tu_anh = 10, den_anh = 16, trung_anh = 14, hang = "luot", lang = 0.22, sat = 1.0, vung = "tron", tam = 4.5,
				no_an = 0.6, nga = true, day = 10.0, cot_vong = 6, co_song = 2.0, ket = true, bep = 1.0, bui = true, rung = 0.9, chop = 0.25, dung = 0.13,
				sang = 6.0, khung_dung = 0.16, tia = 0.3, tre_cot = 0.14, cung = {anh = "vet_dao_muc", thep = true, co = 1.5, giay = 0.3}},
		],
	},
	# ---------- Hỏa, nhánh Tiêu (đánh xa, nhiều mục tiêu) ----------
	"hoa_tieu": {
		ten = "Hỏa Tiêu", he = "hoa", loai = "don",
		mo_ta = "Ném mạnh phi tiêu bốn cánh bốc lửa, bay xa rồi quay về tay; trúng cả lượt đi lẫn lượt về, đốt mọi con trên đường.",
		mp = [16, 15, 14, 13, 12], hoi = [3.5, 3.2, 2.9, 2.6, 2.3], sat = [2.4, 2.8, 3.2, 3.6, 4.0],
		tam = 11.0, so = 1, tam_xa = 12.0,
		hieu_ung = {loai = "dot", giay = 3.0, luc = [3, 4, 5, 6, 7]},
		dang = "chem", kieu = "phong", hinh = "kn_hoa_tieu", co_bay = Vector2(3.8, 1.35), mau = Color(1.0, 0.55, 0.25),
		khung_bay = 6, vfx_trung = {anh = "kn_hoa_tieu_no", cot = 4, hang = 3, so = 12, w = 99, h = 89, neo = Vector2(55, 35), fps = 16.0, dat = false},
		chuoi = [
			# Class Hỏa Tiêu, chiêu 1 (mở đòn, dáng kn_nem): rút phi tiêu sau lưng, vặn người lấy đà ...
			{anh = "kn_nem", so = 17, fps = 26.0, tu_anh = 0, den_anh = 12, trung_anh = 99, hang = "luot"},
			# ... khoảng lặng giữ thế, rồi vung tay ném mạnh: phi tiêu lửa lớn bay xa, gắn Hỏa ấn; lượt về kéo quái lại gần
			{anh = "kn_nem", so = 17, fps = 20.0, tu_anh = 13, den_anh = 16, trung_anh = 15, hang = "luot", lang = 0.18, giu = true,
				sat = 1.0, vung = "khong", rung = 0.3, sang = 4.0,
				tieu4 = {anh = "tieu4_banh", co = 1.35, xa = 9.0, gio_di = 0.4, gio_ve = 0.42, ban_kinh = 1.3, nhan_ve = 1.0,
					an = 1, keo = 2.5, bep = 0.6, dung = 0.04}},
		],
	},
	"liet_hoa_phan_kim": {
		ten = "Liệt Hỏa Phần Kim", he = "hoa", loai = "nhieu",
		mo_ta = "Ném phi tiêu bốn cánh nảy từ con này sang con khác (3 tới 6 con theo bậc), mỗi lần trúng bùng lửa phá giáp, rồi về tay.",
		mp = [22, 21, 20, 19, 18], hoi = [6.0, 5.6, 5.2, 4.8, 4.4], sat = [1.4, 1.6, 1.8, 2.0, 2.2],
		tam = 10.0, so = [3, 3, 5, 5, 7], tam_xa = 10.0,
		hieu_ung = {loai = "pha_giap", giay = 4.0, luc = [0.15, 0.2, 0.25, 0.3, 0.35]},
		dang = "chem", kieu = "quat", hinh = "kn_liet_hoa_phan_kim", co_bay = Vector2(2.5, 0.87), mau = Color(1.0, 0.6, 0.3),
		khung_bay = 6, vfx_trung = {anh = "kn_hoa_tieu_no", cot = 4, hang = 3, so = 12, w = 99, h = 89, neo = Vector2(55, 35), fps = 16.0, dat = false},
		chuoi = [
			# Class Hỏa Tiêu, chiêu 2 (dáng kn_phan_kim): ôm phi tiêu trước ngực, hạ người cuộn tay ...
			{anh = "kn_phan_kim", so = 17, fps = 24.0, tu_anh = 0, den_anh = 9, trung_anh = 99, hang = "luot"},
			# ... khoảng lặng, xoay người hất trái tay: phi tiêu nảy từ con này sang con khác, mỗi lần trúng kích nổ Hỏa ấn
			{anh = "kn_phan_kim", so = 17, fps = 20.0, tu_anh = 10, den_anh = 16, trung_anh = 12, hang = "luot", lang = 0.15, giu = true,
				sat = 1.0, vung = "khong", rung = 0.25, sang = 4.0,
				tieu4 = {kieu = "nay", so_nay = [3, 4, 4, 5, 6], xa = 9.0, tam_nay = 6.0, co = 1.25, no_an = 0.5, bep = 0.5, dung = 0.03}},
		],
	},
	"hoa_vu": {
		ten = "Hỏa Vũ", he = "hoa", loai = "noi_tai",
		mo_ta = "Nội tại: quái đang bị đốt chịu thêm sát thương từ mọi đòn.",
		noi_tai = {loai = "danh_quai_chay", tang = [0.1, 0.15, 0.2, 0.25, 0.3]},
	},
	"liet_hoa_phan_tam": {
		ten = "Liệt Hỏa Phần Tâm", he = "hoa", loai = "nhieu",
		mo_ta = "Tung người ném phi tiêu bốn cánh vọt lên cao rồi cắm xuống chỗ địch, xoáy tại chỗ như lưỡi cưa lửa vài giây, cứa liên tục rồi bay về.",
		mp = [30, 29, 28, 27, 26], hoi = [9.0, 8.5, 8.0, 7.5, 7.0], sat = [2.4, 2.8, 3.2, 3.6, 4.0],
		tam = 9.0, ban_kinh = 2.7,
		hieu_ung = {loai = "dot", giay = 4.0, luc = [4, 5, 6, 7, 8]},
		dang = "chieu", kieu = "mua", hinh = "tieu", mau = Color(1.0, 0.55, 0.25),
		chuoi = [
			# Class Hỏa Tiêu, chiêu 3 (hất): tung người lấy đà ...
			{anh = "kn_phan_tam", so = 17, fps = 22.0, tu_anh = 0, den_anh = 9, trung_anh = 99, hang = "j3"},
			# ... khoảng lặng trên đà, ném phi tiêu vọt cao cắm xuống chỗ địch thành lưỡi cưa lửa; bật khỏi đất thì hất tung quái
			{anh = "kn_phan_tam", so = 17, fps = 18.0, tu_anh = 10, den_anh = 16, trung_anh = 11, hang = "j3", lang = 0.15, giu = true,
				sat = 1.0, vung = "khong", rung = 0.3, sang = 5.0,
				tieu4 = {kieu = "cua", nham = true, gio_di = 0.45, gio_xoay = [1.2, 1.3, 1.4, 1.5, 1.6], gio_ve = 0.4, nhan_xoay = 0.3,
					co = 1.3, an = 1, hat_cuoi = 10.0, bep = 0.6, dung = 0.05}},
		],
	},
	"truy_phong_tieu": {
		ten = "Truy Phong Hỏa Tiêu", he = "hoa", loai = "nhieu",
		mo_ta = "Ném phi tiêu xé gió tới trước, tung người đuổi theo bắt lại giữa không trung rồi bổ phi tiêu xuống đất. Quái đang bị hất bị đập xuống, chịu gấp rưỡi sát thương; vòng lửa phụt lên, gắn Hỏa ấn.",
		mp = [24, 23, 22, 21, 20], hoi = [8.0, 7.5, 7.0, 6.5, 6.0], sat = [3.0, 3.4, 3.8, 4.3, 4.8],
		tam = 7.0, ban_kinh = 2.8,
		hieu_ung = {loai = "dot", giay = 3.0, luc = [4, 5, 6, 7, 8]},
		dang = "bo", kieu = "diem", hinh = "cot_lua", mau = Color(1.0, 0.5, 0.2),
		# Class Hỏa Tiêu, chiêu 4 (truy kích, dáng kn_truy): ném phi tiêu đi trước ...
		chuoi = [
			{anh = "kn_truy", so = 17, fps = 24.0, tu_anh = 0, den_anh = 6, trung_anh = 4, hang = "j1", sat = 0.4, vung = "khong", rung = 0.15,
				tieu4 = {co = 1.2, xa = 5.5, gio_di = 0.28, gio_ve = 0.3, ban_kinh = 1.2, nhan_ve = 0.6, bep = 0.4}},
			# ... lướt đuổi theo ...
			{anh = "kn_truy", so = 17, fps = 24.0, tu_anh = 7, den_anh = 11, trung_anh = 99, hang = "luot", lao = 16.0, toi = 1.6, bong = true},
			# ... tung người bắt phi tiêu, khoảng lặng trên không, bổ thẳng xuống đất: đập quái đang bay, vòng lửa
			{anh = "kn_truy", so = 17, fps = 18.0, tu_anh = 12, den_anh = 16, trung_anh = 14, hang = "luot", lang = 0.2, nhay = 1.6,
				sat = 1.0, vung = "dat", tam = 2.6, day = 12.0, nga = true, khong_trung = 1.5, an = 1, cot_vong = 4, co_song = 1.5,
				bep = 1.0, bui = true, rung = 0.7, chop = 0.12, dung = 0.1, sang = 4.0, khung_dung = 0.14, tia = 0.25, tre_cot = 0.12,
				cung = {anh = "vet_dao_muc", thep = true, co = 1.2, xoay = 5.0, giay = 0.25}},
		],
	},
	"van_thien_kiep_hoa": {
		ten = "Vạn Thiên Kiếp Hỏa", he = "hoa", loai = "tuyet",
		mo_ta = "Tuyệt kỹ: xoay người tung ra một bão phi tiêu bốn cánh, bay vòng quanh người nở rộng dần cứa mọi con, rồi cùng phóng ra bốn phía và bay về.",
		mp = [60, 58, 56, 54, 52], hoi = [32.0, 30.0, 28.0, 26.0, 24.0], sat = [2.2, 2.5, 2.8, 3.1, 3.5],
		tam = 0.0, ban_kinh = 7.0, so = [7, 8, 9, 10, 12],
		hieu_ung = {loai = "dot", giay = 3.0, luc = [4, 5, 6, 7, 8]},
		dang = "chieu", kieu = "mua_lon", hinh = "hoa", mau = Color(1.0, 0.5, 0.2),
		chuoi = [
			# Class Hỏa Tiêu, chiêu 5 (tuyệt kỹ): xoay người tung bão phi tiêu bay vòng quanh, nở rộng, cứa và gắn Hỏa ấn ...
			{anh = "kn_van_thien", so = 17, fps = 14.0, tu_anh = 0, den_anh = 8, trung_anh = 2, hang = "j2", bong = true, sat = 1.0, vung = "khong",
				rung = 0.4, sang = 6.0,
				tieu4 = {kieu = "quanh", so = [4, 5, 6, 7, 8], r_dau = 0.8, r_cuoi = 3.4, gio_quay = 1.4, toc_quay = 8.0,
					xa = 6.0, gio_di = 0.35, gio_ve = 0.45, nhan_quay = 0.3, an = 1, co = 1.15}},
			# ... khoảng lặng, rồi vung hai tay: cả bão phi tiêu bung ra bốn phía, kích nổ mọi Hỏa ấn quanh người; đủ chuỗi đỉnh thì kết liên hoàn
			{anh = "kn_van_thien", so = 17, fps = 12.0, tu_anh = 9, den_anh = 16, trung_anh = 14, hang = "j2", lang = 0.3, giu = true,
				sat = 1.0, vung = "tron", tam = 4.5, no_an = 0.6, nga = true, day = 10.0, cot_vong = 6, co_song = 2.0, ket = true,
				bep = 1.0, rung = 0.8, chop = 0.2, dung = 0.12, sang = 6.0, khung_dung = 0.14, tia = 0.3, tre_cot = 0.12},
		],
	},
	# ---------- Hỏa, chiêu chung của nước ----------
	"hoa_vu_ho_than": {
		ten = "Hỏa Vũ Hộ Thân", he = "hoa", loai = "buff",
		mo_ta = "Múa vũ khí xoay tròn đỡ đòn: giảm sát thương phải nhận. Phái phi tiêu thì 2 tới 4 phi tiêu bốn cánh bay vòng sát người như khiên, cứa con nào áp sát.",
		mp = [25, 24, 23, 22, 20], hoi = [20.0, 19.0, 18.0, 17.0, 16.0],
		buff = {giay = 10.0, giam_sat = [0.25, 0.3, 0.35, 0.4, 0.5]},
		aura = {co = 0.75, sau = {anh = "kn_hoa_vu_ho_than_sau", cot = 5, hang = 5, so = 24, w = 63, h = 45, neo = Vector2(32, 33), fps = 12.0},
			truoc = {anh = "kn_hoa_vu_ho_than_truoc", cot = 5, hang = 5, so = 24, w = 61, h = 37, neo = Vector2(30, 25), fps = 12.0}},
		chuoi = [
			{anh = "kn_ho_than", so = 13, fps = 16.0, trung_anh = 6, hang = "j2", sat = 0.5, vung = "khong", buff = true, rung = 0.15, sang = 4.0,
				tieu4 = {kieu = "khien", rieng = true, so = [2, 2, 3, 3, 4], r_dau = 1.15, r_cuoi = 1.15, gio_quay = 10.0, toc_quay = 6.0,
					ban_kinh = 0.6, nhan_quay = 0.2}},
		],
		dang = "chieu", kieu = "buff", mau = Color(1.0, 0.65, 0.3),
	},
	# ---------- Kim, nhánh Kiếm (class Kim Kiếm: kiếm thẳng, nhanh, chảy máu, phá giáp, Kiếm ấn) ----------
	# Hệ Kim dùng Kiếm ấn (chien_dau/kiem_an.gd) thay Hỏa ấn: "an" gắn tầng, "no_an" kích nổ thành nhát chém vàng làm chảy máu nặng;
	# cột lửa (cot, cot_vong) thành kiếm khí vàng từ trời cắm xuống (chien_dau.gd kiem_cam). Vệt chém: vet_kiem_muc (lõi trắng ngà, mép vàng).
	"kim_quang_nhat_thiem": {
		ten = "Kim Quang Nhất Thiểm", he = "kim", loai = "nhieu",
		mo_ta = "Mở đòn: hạ tấn rút kiếm ra sau, lặng một nhịp rồi lướt đâm xuyên như tia chớp vàng. Mọi con dọc đường bị cứa chảy máu và gắn Kiếm ấn.",
		mp = [18, 17, 16, 15, 14], hoi = [4.0, 3.7, 3.4, 3.1, 2.8], sat = [2.4, 2.8, 3.2, 3.6, 4.0],
		tam = 8.0, so = 1, ban_kinh = 1.3,
		hieu_ung = {loai = "chay_mau", giay = 4.0, luc = [3, 4, 5, 6, 7]},
		dang = "chem", kieu = "diem", hinh = "kiem", mau = Color(1.0, 0.85, 0.4),
		chuoi = [
			# hạ tấn thật thấp, kiếm kéo ra sau lưng ...
			{anh = "kn_nhat_thiem", so = 17, fps = 24.0, tu_anh = 0, den_anh = 9, trung_anh = 99, hang = "luot"},
			# ... khoảng lặng, rồi một mũi đâm lướt xuyên qua địch, vệt kiếm vàng thẳng tắp theo đường lướt ...
			{anh = "kn_nhat_thiem", so = 17, fps = 30.0, tu_anh = 10, den_anh = 13, trung_anh = 99, hang = "luot", lang = 0.3, giay = 0.12,
				lao = 1.0, qua = 2.6, bong = true, bui = true, cung_vao = {anh = "vet_kiem_muc", thep = true, co_thep = 0.95, dep = 0.3, co = 1.4, giay = 0.26}},
			# ... đứng thu kiếm sau lưng địch; một nhịp sau cả đường địch mới tóe vết chém vàng
			{anh = "kn_nhat_thiem", so = 17, fps = 9.0, tu_anh = 14, den_anh = 16, trung_anh = 15, hang = "luot", giu = true, sat = 1.0,
				vung = "duong", tam = 1.5, day = 5.0, an = 1, bep = 0.6, muc_quai = {anh = "vet_kiem_muc", dep = 0.45, co = 0.8, xoay = -15.0, giay = 0.28},
				rung = 0.5, chop = 0.1, dung = 0.09, sang = 3.0, khung_dung = 0.0, tia = 0.35},
		],
	},
	"mai_hoa_kiem_vu": {
		ten = "Mai Hoa Kiếm Vũ", he = "kim", loai = "nhieu",
		mo_ta = "Áp sát đâm liên hồi như hoa mai rụng, mỗi mũi phá giáp và gắn Kiếm ấn; mũi đâm dài cuối cùng kích nổ mọi Kiếm ấn trên con trúng.",
		mp = [24, 23, 22, 21, 20], hoi = [7.0, 6.5, 6.0, 5.5, 5.0], sat = [1.6, 1.8, 2.0, 2.2, 2.5],
		tam = 7.0, so = [2, 2, 3, 3, 4], ban_kinh = 1.0,
		hieu_ung = {loai = "pha_giap", giay = 5.0, luc = [0.15, 0.2, 0.25, 0.3, 0.35], kem = {loai = "chay_mau", giay = 3.0, luc = [2, 3, 3, 4, 5]}},
		dang = "chieu", kieu = "diem", hinh = "kiem", mau = Color(1.0, 0.88, 0.45),
		chuoi = [
			# lao tới sát địch ...
			{anh = "kn_mai_hoa", so = 17, fps = 24.0, tu_anh = 0, den_anh = 3, trung_anh = 99, hang = "luot", lao = 12.0, toi = 1.3, bong = true},
			# ... đâm liên hồi: múa lặp các khung đâm, cứ nhip giây một mũi trúng ...
			{anh = "kn_mai_hoa", so = 17, fps = 26.0, tu_anh = 4, den_anh = 12, hang = "luot", lap = 1.0, di = 0.5, nhip = 0.12, bong = true,
				sat = 0.16, vung = "quat", tam = 2.5, day = 0.6, an = 1, bep = 0.25, dung = 0.015, rung = 0.08, sang = 3.0, tia = 0.3,
				cung = {anh = "vet_kiem_muc", dep = 0.16, co = 0.75, giay = 0.12}},
			# ... khoảng lặng, mũi đâm dài dồn cả người: kích nổ Kiếm ấn
			{anh = "kn_mai_hoa", so = 17, fps = 18.0, tu_anh = 13, den_anh = 16, trung_anh = 14, hang = "luot", lang = 0.15, nhich = 8.0, bui = true,
				sat = 0.8, vung = "quat", tam = 3.0, day = 9.0, no_an = 0.5, bep = 0.8, rung = 0.4, chop = 0.08, dung = 0.07, sang = 3.0, khung_dung = 0.12, tia = 0.3,
				cung = {anh = "vet_kiem_muc", thep = true, dep = 0.18, co = 1.4, giay = 0.25}},
		],
	},
	"kiem_khi_tram": {
		ten = "Kiếm Khí Trảm", he = "kim", loai = "nhieu",
		mo_ta = "Giơ kiếm quá đầu, lặng một nhịp rồi chém chéo một nhát trời giáng: quái trước mặt bị hất tung, ba lưỡi kiếm khí vàng bay xuyên ra xa, gắn Kiếm ấn.",
		mp = [20, 19, 18, 17, 16], hoi = [6.0, 5.6, 5.2, 4.8, 4.4], sat = [2.0, 2.3, 2.6, 2.9, 3.3],
		tam = 6.0, ban_kinh = 2.8,
		hieu_ung = {loai = "chay_mau", giay = 4.0, luc = [3, 4, 5, 6, 7]},
		dang = "chem", kieu = "diem", hinh = "kiem", mau = Color(1.0, 0.85, 0.4),
		chuoi = [
			# hai tay giơ kiếm lên quá đầu ...
			{anh = "kn_kiem_khi", so = 17, fps = 22.0, tu_anh = 0, den_anh = 8, trung_anh = 99, hang = "luot"},
			# ... khoảng lặng, chém chéo xuống tận đất: hất tung quái gần, phóng kiếm khí xuyên thấu
			{anh = "kn_kiem_khi", so = 17, fps = 18.0, tu_anh = 9, den_anh = 16, trung_anh = 11, hang = "luot", lang = 0.2, sat = 1.0, vung = "quat", tam = 2.8,
				day = 2.0, hat = 11.0, an = 1, khi = 2, anh_khi = "kim_kiem_khi", khi_sat = 0.6, an_khi = 1, khi_them = 2, bep = 0.8, bui = true,
				rung = 0.45, chop = 0.1, dung = 0.06, sang = 3.0, khung_dung = 0.12, tia = 0.25,
				cung = {anh = "vet_kiem_muc", thep = true, co = 1.4, xoay = 20.0, giay = 0.26}},
		],
	},
	"ngu_kiem_phi_tien": {
		ten = "Ngự Kiếm Phi Tiên", he = "kim", loai = "nhieu",
		mo_ta = "Vuốt hai ngón dọc lưỡi kiếm gọi kiếm khí vàng bay vòng rồi lao vào địch, rồi tung người đâm cắm kiếm xuống đất. Quái đang bị hất bị đập xuống, chịu gấp rưỡi sát thương; vòng kiếm khí cắm quanh, gắn Kiếm ấn.",
		mp = [24, 23, 22, 21, 20], hoi = [8.0, 7.5, 7.0, 6.5, 6.0], sat = [3.0, 3.4, 3.8, 4.3, 4.8],
		tam = 7.0, ban_kinh = 2.8,
		hieu_ung = {loai = "chay_mau", giay = 4.0, luc = [4, 5, 6, 7, 8]},
		dang = "bo", kieu = "diem", hinh = "kiem", mau = Color(1.0, 0.85, 0.4),
		chuoi = [
			# dựng kiếm trước mặt, hai ngón vuốt dọc lưỡi: kiếm khí vàng hiện ra bay vòng quanh người rồi lao vào địch ...
			{anh = "kn_ngu_kiem", so = 17, fps = 20.0, tu_anh = 0, den_anh = 5, trung_anh = 3, hang = "luot", sat = 1.0, vung = "khong",
				phi = [3, 3, 4, 4, 5], phi_sat = 0.35, cho_phi = 0.3, an = 1, rung = 0.15, sang = 4.0},
			# ... tung người lướt tới ...
			{anh = "kn_ngu_kiem", so = 17, fps = 24.0, tu_anh = 6, den_anh = 10, trung_anh = 99, hang = "luot", lao = 15.0, toi = 1.6, bong = true},
			# ... khoảng lặng trên không, cắm kiếm xuống đất: đập quái đang bay, vòng kiếm khí cắm quanh
			{anh = "kn_ngu_kiem", so = 17, fps = 18.0, tu_anh = 11, den_anh = 16, trung_anh = 14, hang = "luot", lang = 0.2, nhay = 1.5,
				sat = 1.0, vung = "dat", tam = 2.6, day = 12.0, nga = true, khong_trung = 1.5, an = 1, cot_vong = 6,
				bep = 1.0, bui = true, rung = 0.7, chop = 0.12, dung = 0.1, sang = 4.0, khung_dung = 0.14, tia = 0.25, tre_cot = 0.1,
				cung = {anh = "vet_kiem_muc", thep = true, co = 1.2, xoay = 5.0, giay = 0.25}},
		],
	},
	"van_kiem_quy_tong": {
		ten = "Vạn Kiếm Quy Tông", he = "kim", loai = "tuyet",
		mo_ta = "Tuyệt kỹ: xoay một vòng kiếm, gọi bầy kiếm khí vàng bay vòng rồi lao vào mọi con quanh người, chỉ kiếm lên trời rồi chém xuống: kiếm trận từ trời cắm xuống hai vòng, kích nổ mọi Kiếm ấn.",
		mp = [60, 58, 56, 54, 52], hoi = [30.0, 28.0, 26.0, 24.0, 22.0], sat = [4.0, 4.6, 5.2, 5.8, 6.5],
		tam = 0.0, ban_kinh = 4.5,
		hieu_ung = {loai = "chay_mau", giay = 5.0, luc = [5, 6, 7, 8, 10]},
		dang = "chieu", kieu = "quanh", hinh = "kiem", mau = Color(1.0, 0.85, 0.4),
		chuoi = [
			# xoay một vòng kiếm cứa quanh người, bầy kiếm khí vàng hiện ra bay vòng rồi lao đi ...
			{anh = "kn_van_kiem", so = 17, fps = 16.0, tu_anh = 0, den_anh = 8, trung_anh = 3, hang = "luot", bong = true, sat = 0.5, vung = "tron", tam = 3.0,
				day = 2.0, an = 1, phi = [6, 7, 8, 9, 10], phi_sat = 0.3, cho_phi = 0.55, rung = 0.4, sang = 6.0, tia = 0.3,
				cung = {anh = "vet_kiem_muc", vong = true, dep = 0.4, co = 1.2, giay = 0.2}},
			# ... chỉ kiếm lên trời, khoảng lặng, chém xuống: kiếm trận cắm xuống hai vòng, kích nổ mọi Kiếm ấn; đủ chuỗi đỉnh thì kết liên hoàn
			{anh = "kn_van_kiem", so = 17, fps = 14.0, tu_anh = 9, den_anh = 16, trung_anh = 13, hang = "luot", lang = 0.3, giu = true,
				sat = 1.0, vung = "tron", tam = 4.5, no_an = 0.6, nga = true, day = 10.0, tran_kiem = 8, ket = true, ket_ten = "THIÊN KIẾM LIÊN HOÀN!",
				bep = 1.0, rung = 0.8, chop = 0.2, dung = 0.12, sang = 6.0, khung_dung = 0.14, tia = 0.3,
				cung = {anh = "vet_kiem_muc", thep = true, co = 1.5, giay = 0.3}},
		],
	},
	# ---------- Kim, nhánh Giáo (làm lại 14/12/2026: giáo = tầm với dài, đường thẳng, đâm xuyên; vung "thang" là dải thẳng trước mặt) ----------
	"long_thuong_xuyen_van": {
		ten = "Long Thương Xuyên Vân", he = "kim", loai = "nhieu",
		mo_ta = "Mở đòn: hạ tấn mũi giáo chúc xuống, lặng một nhịp rồi xung phong đâm xuyên qua cả hàng địch như rồng vút mây. Cả đường bị cứa chảy máu, gắn Kiếm ấn.",
		mp = [18, 17, 16, 15, 14], hoi = [4.0, 3.7, 3.4, 3.1, 2.8], sat = [2.4, 2.8, 3.2, 3.6, 4.0],
		tam = 7.0, ban_kinh = 2.0,
		hieu_ung = {loai = "chay_mau", giay = 4.0, luc = [3, 4, 5, 6, 7]},
		dang = "chem", kieu = "diem", hinh = "giao", mau = Color(1.0, 0.85, 0.4),
		chuoi = [
			{anh = "kn_giao_1", so = 17, fps = 24.0, tu_anh = 0, den_anh = 9, trung_anh = 99, hang = "luot"},
			{anh = "kn_giao_1", so = 17, fps = 30.0, tu_anh = 10, den_anh = 13, trung_anh = 99, hang = "luot", lang = 0.3, giay = 0.12,
				lao = 1.0, qua = 3.4, bong = true, bui = true, cung_vao = {anh = "vet_kiem_muc", thep = true, co_thep = 0.95, dep = 0.3, co = 1.4, giay = 0.26}},
			{anh = "kn_giao_1", so = 17, fps = 9.0, tu_anh = 14, den_anh = 16, trung_anh = 15, hang = "luot", giu = true, sat = 1.0,
				vung = "duong", tam = 1.3, day = 5.0, an = 1, bep = 0.6, muc_quai = {anh = "vet_kiem_muc", dep = 0.45, co = 0.8, xoay = -15.0, giay = 0.28},
				rung = 0.5, chop = 0.1, dung = 0.09, sang = 3.0, khung_dung = 0.0, tia = 0.35},
		],
	},
	"bach_diem_thuong_anh": {
		ten = "Bách Điểm Thương Ảnh", he = "kim", loai = "nhieu",
		mo_ta = "Đứng tấn đâm liên hồi trăm mũi giáo thẳng về trước, mỗi mũi kèm bóng giáo vàng, cả dải dài trước mặt bị phá giáp, gắn Kiếm ấn; mũi cuối phóng cây giáo vàng khổng lồ xuyên hàng, kích nổ Kiếm ấn.",
		mp = [24, 23, 22, 21, 20], hoi = [7.0, 6.5, 6.0, 5.5, 5.0], sat = [1.6, 1.8, 2.0, 2.2, 2.5],
		tam = 7.0, ban_kinh = 2.0,
		hieu_ung = {loai = "pha_giap", giay = 5.0, luc = [0.15, 0.2, 0.25, 0.3, 0.35], kem = {loai = "chay_mau", giay = 3.0, luc = [2, 3, 3, 4, 5]}},
		dang = "chieu", kieu = "diem", hinh = "giao", mau = Color(1.0, 0.85, 0.4),
		chuoi = [
			{anh = "kn_giao_2", so = 17, fps = 24.0, tu_anh = 0, den_anh = 3, trung_anh = 99, hang = "luot"},
			{anh = "kn_giao_2", so = 17, fps = 28.0, tu_anh = 4, den_anh = 12, hang = "luot", lap = 1.1, di = 0.0, nhip = 0.1, bong = true,
				sat = 0.15, vung = "thang", tam = 4.2, rong = 0.9, day = 0.4, an = 1, bep = 0.2, dung = 0.015, rung = 0.08, sang = 3.0, tia = 0.3,
				goi = [{ham = "giao_ao", sat = 0.25}],
				cung = {anh = "vet_kiem_muc", dep = 0.16, co = 0.75, giay = 0.12}},
			{anh = "kn_giao_2", so = 17, fps = 18.0, tu_anh = 13, den_anh = 16, trung_anh = 14, hang = "luot", lang = 0.15, bui = true,
				sat = 0.8, vung = "thang", tam = 5.0, rong = 1.1, day = 9.0, no_an = 0.5, bep = 0.8, rung = 0.4, chop = 0.08, dung = 0.07, sang = 3.0, khung_dung = 0.12, tia = 0.3,
				goi = [{ham = "giao_vang", sat = 0.6}],
				cung = {anh = "vet_kiem_muc", thep = true, dep = 0.18, co = 1.4, giay = 0.25}},
		],
	},
	"phi_long_hoi_thuong": {
		ten = "Phi Long Hồi Thương", he = "kim", loai = "nhieu",
		mo_ta = "Vung giáo phóng thẳng: cây giáo vàng bay xuyên hàng 10 m, con nào trúng cũng chảy máu, gắn Kiếm ấn; rồi giật giáo về, kéo cả hàng quái tới trước mặt và hất chúng lên.",
		mp = [20, 19, 18, 17, 16], hoi = [6.0, 5.6, 5.2, 4.8, 4.4], sat = [2.0, 2.3, 2.6, 2.9, 3.3],
		tam = 10.0, ban_kinh = 2.0,
		hieu_ung = {loai = "chay_mau", giay = 4.0, luc = [3, 4, 5, 6, 7]},
		dang = "chem", kieu = "diem", hinh = "giao", mau = Color(1.0, 0.85, 0.4),
		chuoi = [
			{anh = "kn_giao_nem", so = 17, fps = 22.0, tu_anh = 0, den_anh = 8, trung_anh = 99, hang = "luot"},
			{anh = "kn_giao_nem", so = 17, fps = 18.0, tu_anh = 9, den_anh = 16, trung_anh = 10, hang = "luot", lang = 0.15, sat = 1.0, vung = "khong",
				rung = 0.3, sang = 4.0, chop = 0.06, dung = 0.05, khung_dung = 0.06,
				goi = [{ham = "giao_keo", sat = 1.0, xa = 10.0}],
				cung = {anh = "vet_kiem_muc", thep = true, dep = 0.2, co = 1.3, giay = 0.22}},
		],
	},
	"thien_thuong_truy": {
		ten = "Thiên Thương Trụy", he = "kim", loai = "nhieu",
		mo_ta = "Phóng ba bóng giáo vàng tới trước rồi tung người lên cao, cắm giáo xuống đất. Quái đang bị hất bị đập xuống, chịu gấp rưỡi sát thương; vòng kiếm khí cắm quanh.",
		mp = [24, 23, 22, 21, 20], hoi = [8.0, 7.5, 7.0, 6.5, 6.0], sat = [3.0, 3.4, 3.8, 4.3, 4.8],
		tam = 7.0, ban_kinh = 2.0,
		hieu_ung = {loai = "pha_giap", giay = 5.0, luc = [0.15, 0.2, 0.25, 0.3, 0.35]},
		dang = "bo", kieu = "diem", hinh = "giao", mau = Color(1.0, 0.85, 0.4),
		chuoi = [
			{anh = "kn_giao_4", so = 17, fps = 20.0, tu_anh = 0, den_anh = 5, trung_anh = 3, hang = "luot", sat = 1.0, vung = "khong", rung = 0.15, sang = 4.0,
				goi = [{ham = "giao_ao", sat = 0.3, so = 3, rong = 0.6, cach = 0.08}]},
			{anh = "kn_giao_4", so = 17, fps = 24.0, tu_anh = 6, den_anh = 10, trung_anh = 99, hang = "luot", lao = 15.0, toi = 1.6, bong = true},
			{anh = "kn_giao_4", so = 17, fps = 18.0, tu_anh = 11, den_anh = 16, trung_anh = 14, hang = "luot", lang = 0.2, nhay = 1.5,
				sat = 1.0, vung = "dat", tam = 2.6, day = 12.0, nga = true, khong_trung = 1.5, an = 1, cot_vong = 6,
				bep = 1.0, bui = true, rung = 0.7, chop = 0.12, dung = 0.1, sang = 4.0, khung_dung = 0.14, tia = 0.25, tre_cot = 0.1,
				cung = {anh = "vet_kiem_muc", thep = true, co = 1.2, xoay = 5.0, giay = 0.25}},
		],
	},
	"kim_long_pha_thien": {
		ten = "Kim Long Phá Thiên", he = "kim", loai = "tuyet",
		mo_ta = "Tuyệt kỹ: thu giáo tụ lực rồi dồn hết sức đâm một mũi thẳng tắp: ba cây giáo vàng khổng lồ nối đuôi bay xuyên, hàng kiếm khí cắm dọc một đường dài 9 m, kích nổ mọi Kiếm ấn trên đường.",
		mp = [60, 58, 56, 54, 52], hoi = [30.0, 28.0, 26.0, 24.0, 22.0], sat = [4.0, 4.6, 5.2, 5.8, 6.5],
		tam = 0.0, ban_kinh = 4.5,
		hieu_ung = {loai = "chay_mau", giay = 5.0, luc = [5, 6, 7, 8, 10]},
		dang = "chieu", kieu = "diem", hinh = "giao", mau = Color(1.0, 0.85, 0.4),
		chuoi = [
			{anh = "kn_giao_tu", so = 17, fps = 20.0, tu_anh = 0, den_anh = 10, trung_anh = 99, hang = "luot", bong = true},
			{anh = "kn_giao_tu", so = 17, fps = 16.0, tu_anh = 11, den_anh = 16, trung_anh = 12, hang = "luot", lang = 0.35, giu = true,
				sat = 1.0, vung = "thang", tam = 9.5, rong = 1.4, no_an = 0.6, nga = true, day = 10.0, cot = 10, ket = true, ket_ten = "KIM LONG LIÊN HOÀN!",
				bep = 1.0, rung = 0.8, chop = 0.2, dung = 0.12, sang = 6.0, khung_dung = 0.14, tia = 0.3,
				goi = [{ham = "giao_vang", sat = 0.5, so = 3, cach = 0.12}],
				cung = {anh = "vet_kiem_muc", thep = true, co = 1.5, giay = 0.3}},
		],
	},

	# ---------- Mộc, nhánh Cung (class: 5 chiêu theo vũ khí, ấn hệ moc trong chien_dau/an_he.gd) ----------
	"truy_hon_tien": {
		ten = "Truy Hồn Tiễn", he = "moc", loai = "nhieu",
		mo_ta = "Mở đòn: lùi lại giương cung hết cỡ, lặng một nhịp rồi buông một mũi tên xuyên thấu cả hàng địch, đánh ngã, gây độc và gắn Mộc ấn.",
		mp = [18, 17, 16, 15, 14], hoi = [4.0, 3.7, 3.4, 3.1, 2.8], sat = [2.4, 2.8, 3.2, 3.6, 4.0],
		tam = 10.0, ban_kinh = 2.0,
		hieu_ung = {loai = "doc", giay = 4.0, luc = [3, 4, 5, 6, 7]},
		dang = "chem", kieu = "diem", hinh = "cung", mau = Color(0.55, 1.0, 0.45),
		chuoi = [
			{anh = "kn_cung_1", so = 17, fps = 22.0, tu_anh = 0, den_anh = 8, trung_anh = 99, hang = "luot"},
			{anh = "kn_cung_1", so = 17, fps = 18.0, tu_anh = 9, den_anh = 16, trung_anh = 11, hang = "luot", lang = 0.25, giu = true, sat = 1.0, vung = "quat", tam = 9.0,
				day = 6.0, an = 1, bep = 0.5, rung = 0.4, chop = 0.08, dung = 0.06, sang = 3.0, khung_dung = 0.1, tia = 0.3,
				goi = [{ham = "ten", sat = 0.6, kieu = {xuyen = true, nga = true, to = true}}]},
		],
	},
	"lien_chau_tien": {
		ten = "Liên Châu Tiễn", he = "moc", loai = "nhieu",
		mo_ta = "Bắn liên châu, mũi nọ nối mũi kia, mỗi mũi gắn Mộc ấn; loạt ba mũi cuối kích nổ Mộc ấn: rễ cây trồi lên trói chân, độc ngấm, người bắn hút máu.",
		mp = [24, 23, 22, 21, 20], hoi = [7.0, 6.5, 6.0, 5.5, 5.0], sat = [1.6, 1.8, 2.0, 2.2, 2.5],
		tam = 10.0, ban_kinh = 2.0,
		hieu_ung = {loai = "doc", giay = 4.0, luc = [2, 3, 3, 4, 5], kem = {loai = "cham", giay = 2.0, luc = 0.4}},
		dang = "chieu", kieu = "diem", hinh = "cung", mau = Color(0.55, 1.0, 0.45),
		chuoi = [
			{anh = "kn_cung_2", so = 17, fps = 24.0, tu_anh = 0, den_anh = 3, trung_anh = 99, hang = "luot", bong = true},
			{anh = "kn_cung_2", so = 17, fps = 26.0, tu_anh = 4, den_anh = 12, hang = "luot", lap = 1.0, di = 0.4, nhip = 0.12, bong = true,
				sat = 0.16, vung = "quat", tam = 9.0, day = 0.6, an = 1, bep = 0.25, dung = 0.015, rung = 0.08, sang = 3.0, tia = 0.3,
				goi = [{ham = "ten", sat = 0.3}]},
			{anh = "kn_cung_2", so = 17, fps = 18.0, tu_anh = 13, den_anh = 16, trung_anh = 14, hang = "luot", lang = 0.15, nhich = 6.0, bui = true,
				sat = 0.8, vung = "quat", tam = 9.0, day = 9.0, no_an = 0.5, bep = 0.8, rung = 0.4, chop = 0.08, dung = 0.07, sang = 3.0, khung_dung = 0.12, tia = 0.3,
				goi = [{ham = "ten", sat = 0.4, so = 3, rong = 0.3, kieu = {xuyen = true}}]},
		],
	},
	"pha_lam_tien_kn": {
		ten = "Phá Lâm Tiễn", he = "moc", loai = "nhieu",
		mo_ta = "Giương cung bắn thẳng lên trời: mũi tên xanh khổng lồ cắm xuống chỗ địch, hất tung quái, rễ cây trồi thành hàng, gắn Mộc ấn.",
		mp = [20, 19, 18, 17, 16], hoi = [6.0, 5.6, 5.2, 4.8, 4.4], sat = [2.0, 2.3, 2.6, 2.9, 3.3],
		tam = 10.0, ban_kinh = 2.0,
		hieu_ung = {loai = "doc", giay = 4.0, luc = [3, 4, 5, 6, 7]},
		dang = "chem", kieu = "diem", hinh = "cung", mau = Color(0.55, 1.0, 0.45),
		chuoi = [
			{anh = "kn_cung_3", so = 17, fps = 22.0, tu_anh = 0, den_anh = 8, trung_anh = 99, hang = "luot"},
			{anh = "kn_cung_3", so = 17, fps = 18.0, tu_anh = 9, den_anh = 16, trung_anh = 11, hang = "luot", lang = 0.2, sat = 1.0, vung = "quat", tam = 8.0,
				day = 2.0, hat = 11.0, an = 1, cot = 3, bep = 0.8, bui = true, rung = 0.45, chop = 0.1, dung = 0.06, sang = 3.0, khung_dung = 0.12, tia = 0.25,
				goi = [{ham = "pha_lam", sat = 0.6}]},
		],
	},
	"lac_nhan_xa": {
		ten = "Lạc Nhạn Xạ", he = "moc", loai = "nhieu",
		mo_ta = "Bắn ba mũi toả quạt rồi tung người lên không, bắn chúc xuống đất. Quái đang bị hất bị đập xuống, chịu gấp rưỡi sát thương; vòng rễ cây trồi quanh.",
		mp = [24, 23, 22, 21, 20], hoi = [8.0, 7.5, 7.0, 6.5, 6.0], sat = [3.0, 3.4, 3.8, 4.3, 4.8],
		tam = 10.0, ban_kinh = 2.0,
		hieu_ung = {loai = "doc", giay = 4.0, luc = [4, 5, 6, 7, 8]},
		dang = "bo", kieu = "diem", hinh = "cung", mau = Color(0.55, 1.0, 0.45),
		chuoi = [
			{anh = "kn_cung_4", so = 17, fps = 20.0, tu_anh = 0, den_anh = 5, trung_anh = 3, hang = "luot", sat = 1.0, vung = "khong", rung = 0.15, sang = 4.0,
				goi = [{ham = "ten", sat = 0.3, so = 3, rong = 0.5}]},
			{anh = "kn_cung_4", so = 17, fps = 24.0, tu_anh = 6, den_anh = 10, trung_anh = 99, hang = "luot", lao = 9.0, toi = 1.6, bong = true},
			{anh = "kn_cung_4", so = 17, fps = 18.0, tu_anh = 11, den_anh = 16, trung_anh = 14, hang = "luot", lang = 0.2, nhay = 1.5,
				sat = 1.0, vung = "dat", tam = 2.6, day = 12.0, nga = true, khong_trung = 1.5, an = 1, cot_vong = 6,
				bep = 1.0, bui = true, rung = 0.7, chop = 0.12, dung = 0.1, sang = 4.0, khung_dung = 0.14, tia = 0.25, tre_cot = 0.1},
		],
	},
	"van_tien_xuyen_van": {
		ten = "Vạn Tiễn Xuyên Vân", he = "moc", loai = "tuyet",
		mo_ta = "Tuyệt kỹ: xoay người bắn năm mũi toả quanh, rồi quỳ giương cung bắn vút lên trời: mưa tên trút xuống chỗ địch, hai vòng rễ cây trồi lên, kích nổ mọi Mộc ấn.",
		mp = [60, 58, 56, 54, 52], hoi = [30.0, 28.0, 26.0, 24.0, 22.0], sat = [4.0, 4.6, 5.2, 5.8, 6.5],
		tam = 0.0, ban_kinh = 4.5,
		hieu_ung = {loai = "doc", giay = 5.0, luc = [5, 6, 7, 8, 10]},
		dang = "chieu", kieu = "diem", hinh = "cung", mau = Color(0.55, 1.0, 0.45),
		chuoi = [
			{anh = "kn_cung_5", so = 17, fps = 16.0, tu_anh = 0, den_anh = 8, trung_anh = 3, hang = "luot", bong = true, sat = 0.5, vung = "tron", tam = 3.0,
				day = 2.0, an = 1, rung = 0.4, sang = 6.0, tia = 0.3,
				goi = [{ham = "ten", sat = 0.3, so = 5, rong = 1.4}]},
			{anh = "kn_cung_5", so = 17, fps = 14.0, tu_anh = 9, den_anh = 16, trung_anh = 13, hang = "luot", lang = 0.3, giu = true,
				sat = 1.0, vung = "tron", tam = 4.5, no_an = 0.6, nga = true, day = 10.0, tran_kiem = 8, ket = true, ket_ten = "VẠN TIỄN LIÊN HOÀN!",
				bep = 1.0, rung = 0.8, chop = 0.2, dung = 0.12, sang = 6.0, khung_dung = 0.14, tia = 0.3,
				goi = [{ham = "mua", sat = 0.5, loai = "ten", bk = 3.2}, {ham = "pha_lam", sat = 0.4, tre = 0.2}]},
		],
	},
	# ---------- Mộc, nhánh Gậy (làm lại 14/12/2026: côn pháp nhanh, nhiều nhát nhỏ, đánh vòng quanh người, linh hoạt) ----------
	"ban_can_tao_dia": {
		ten = "Bàn Căn Tảo Địa", he = "moc", loai = "nhieu",
		mo_ta = "Mở đòn: hạ người sát đất, quét gậy hai vòng ngang mắt cá quanh người. Vòng đầu gắn Mộc ấn, vòng sau quật ngã cả đám; rễ cây trồi quanh chân trói chậm, trúng độc.",
		mp = [18, 17, 16, 15, 14], hoi = [4.0, 3.7, 3.4, 3.1, 2.8], sat = [2.4, 2.8, 3.2, 3.6, 4.0],
		tam = 3.0, ban_kinh = 2.0,
		hieu_ung = {loai = "doc", giay = 4.0, luc = [3, 4, 5, 6, 7], kem = {loai = "cham", giay = 2.0, luc = 0.4}},
		dang = "chem", kieu = "diem", hinh = "gay", mau = Color(0.55, 1.0, 0.45),
		chuoi = [
			{anh = "kn_gay_tao", so = 17, fps = 26.0, tu_anh = 0, den_anh = 4, trung_anh = 99, hang = "luot"},
			{anh = "kn_gay_tao", so = 17, fps = 26.0, tu_anh = 5, den_anh = 9, trung_anh = 7, hang = "luot", sat = 0.5, vung = "tron", tam = 2.7,
				day = 1.0, an = 1, rung = 0.15, dung = 0.03, khung_dung = 0.03, sang = 3.0, tia = 0.25,
				cung = {anh = "vet_moc_muc", vong = true, dep = 0.3, co = 1.1, giay = 0.16}},
			{anh = "kn_gay_tao", so = 17, fps = 24.0, tu_anh = 10, den_anh = 16, trung_anh = 11, hang = "luot", sat = 0.7, vung = "tron", tam = 2.9,
				day = 3.0, nga = true, an = 1, cot_vong = 6, bep = 0.4, rung = 0.3, chop = 0.06, dung = 0.05, khung_dung = 0.05, sang = 3.0, tia = 0.25,
				cung = {anh = "vet_moc_muc", vong = true, dep = 0.3, co = 1.25, giay = 0.18}},
		],
	},
	"phong_ba_loan_con": {
		ten = "Phong Ba Loạn Côn", he = "moc", loai = "nhieu",
		mo_ta = "Áp sát rồi múa gậy loạn đả, hai đầu gậy quật liên hồi quanh người, vừa đánh vừa lướt theo hướng bấm; mỗi nhát gắn Mộc ấn. Nhát giáng cuối kích nổ Mộc ấn: rễ cây trói chân, độc ngấm, hút máu.",
		mp = [24, 23, 22, 21, 20], hoi = [7.0, 6.5, 6.0, 5.5, 5.0], sat = [1.6, 1.8, 2.0, 2.2, 2.5],
		tam = 7.0, ban_kinh = 2.0,
		hieu_ung = {loai = "doc", giay = 4.0, luc = [2, 3, 3, 4, 5], kem = {loai = "cham", giay = 2.0, luc = 0.4}},
		dang = "chieu", kieu = "diem", hinh = "gay", mau = Color(0.55, 1.0, 0.45),
		chuoi = [
			{anh = "kn_gay_2", so = 17, fps = 26.0, tu_anh = 0, den_anh = 3, trung_anh = 99, hang = "luot", lao = 10.0, toi = 1.5, bong = true},
			{anh = "kn_gay_2", so = 17, fps = 30.0, tu_anh = 4, den_anh = 12, hang = "luot", lap = 1.4, di = 3.2, nhip = 0.08, bong = true,
				sat = 0.11, vung = "tron", tam = 2.3, day = 0.5, an = 1, bep = 0.15, dung = 0.01, rung = 0.06, sang = 3.0, tia = 0.25,
				cung = {anh = "vet_moc_muc", dep = 0.16, co = 0.75, giay = 0.1}},
			{anh = "kn_gay_2", so = 17, fps = 20.0, tu_anh = 13, den_anh = 16, trung_anh = 14, hang = "luot", lang = 0.1, bui = true,
				sat = 0.8, vung = "tron", tam = 2.8, day = 6.0, no_an = 0.5, bep = 0.6, rung = 0.35, chop = 0.08, dung = 0.06, sang = 3.0, khung_dung = 0.1, tia = 0.3,
				cung = {anh = "vet_moc_muc", thep = false, dep = 0.18, co = 1.4, giay = 0.25}},
		],
	},
	"thang_long_con": {
		ten = "Thăng Long Côn", he = "moc", loai = "nhieu",
		mo_ta = "Hạ gậy sát đất rồi hất ngược lên: quái trước mặt bị hất tung tại chỗ (không văng xa), rễ cây trồi thành hàng, gắn Mộc ấn.",
		mp = [20, 19, 18, 17, 16], hoi = [6.0, 5.6, 5.2, 4.8, 4.4], sat = [2.0, 2.3, 2.6, 2.9, 3.3],
		tam = 7.0, ban_kinh = 2.0,
		hieu_ung = {loai = "doc", giay = 4.0, luc = [3, 4, 5, 6, 7]},
		dang = "chem", kieu = "diem", hinh = "gay", mau = Color(0.55, 1.0, 0.45),
		chuoi = [
			{anh = "kn_gay_3", so = 17, fps = 24.0, tu_anh = 0, den_anh = 8, trung_anh = 99, hang = "luot"},
			{anh = "kn_gay_3", so = 17, fps = 20.0, tu_anh = 9, den_anh = 16, trung_anh = 11, hang = "luot", lang = 0.15, sat = 1.0, vung = "quat", tam = 2.8,
				day = 0.3, hat = 7.5, an = 1, cot = 3, bep = 0.6, bui = true, rung = 0.4, chop = 0.08, dung = 0.05, sang = 3.0, khung_dung = 0.1, tia = 0.25,
				cung = {anh = "vet_moc_muc", thep = false, co = 1.4, xoay = 20.0, giay = 0.26}},
		],
	},
	"thanh_long_bat_con": {
		ten = "Thanh Long Bật Côn", he = "moc", loai = "nhieu",
		mo_ta = "Chống gậy xuống đất bật người lên, phi tới đạp song cước vào địch rồi đáp xuống. Quái đang bị hất trúng đạp văng xa, chịu gấp rưỡi sát thương, gắn Mộc ấn.",
		mp = [24, 23, 22, 21, 20], hoi = [8.0, 7.5, 7.0, 6.5, 6.0], sat = [3.0, 3.4, 3.8, 4.3, 4.8],
		tam = 7.0, ban_kinh = 2.0,
		hieu_ung = {loai = "doc", giay = 4.0, luc = [4, 5, 6, 7, 8]},
		dang = "bo", kieu = "diem", hinh = "gay", mau = Color(0.55, 1.0, 0.45),
		chuoi = [
			{anh = "kn_gay_bat", so = 17, fps = 24.0, tu_anh = 0, den_anh = 5, trung_anh = 99, hang = "luot"},
			{anh = "kn_gay_bat", so = 17, fps = 22.0, tu_anh = 6, den_anh = 9, trung_anh = 99, hang = "luot", lao = 14.0, toi = 1.4, bong = true, nhay = 0.7},
			{anh = "kn_gay_bat", so = 17, fps = 18.0, tu_anh = 10, den_anh = 16, trung_anh = 11, hang = "luot",
				sat = 1.0, vung = "quat", tam = 2.6, day = 13.0, nga = true, khong_trung = 1.5, an = 1, cot = 3,
				bep = 0.8, bui = true, rung = 0.55, chop = 0.1, dung = 0.08, sang = 4.0, khung_dung = 0.1, tia = 0.3,
				goi = [{ham = "moc_linh", sat = 0.35, tai_cho = false}],
				cung = {anh = "vet_moc_muc", thep = false, co = 1.2, giay = 0.22}},
		],
	},
	"van_moc_hoi_xuan": {
		ten = "Vạn Mộc Hồi Xuân", he = "moc", loai = "tuyet",
		mo_ta = "Tuyệt kỹ: múa gậy xoay tít thành lốc, vừa lướt vừa cuốn quái xung quanh vào, quật liên hồi; rồi giáng gậy xuống: cột sáng xanh và hai vòng rễ cây, kích nổ mọi Mộc ấn (càng nhiều ấn càng hút máu nhiều).",
		mp = [60, 58, 56, 54, 52], hoi = [30.0, 28.0, 26.0, 24.0, 22.0], sat = [4.0, 4.6, 5.2, 5.8, 6.5],
		tam = 0.0, ban_kinh = 4.5,
		hieu_ung = {loai = "doc", giay = 5.0, luc = [5, 6, 7, 8, 10]},
		dang = "chieu", kieu = "diem", hinh = "gay", mau = Color(0.55, 1.0, 0.45),
		chuoi = [
			{anh = "kn_gay_5", so = 17, fps = 24.0, tu_anh = 0, den_anh = 8, hang = "luot", lap = 1.0, di = 1.5, nhip = 0.09, bong = true,
				sat = 0.14, vung = "tron", tam = 3.0, hut = 0.35, day = 0.5, an = 1, rung = 0.08, dung = 0.01, sang = 4.0, tia = 0.25,
				cung = {anh = "vet_moc_muc", vong = true, dep = 0.4, co = 1.2, giay = 0.16}},
			{anh = "kn_gay_5", so = 17, fps = 14.0, tu_anh = 9, den_anh = 16, trung_anh = 13, hang = "luot", lang = 0.25, giu = true,
				sat = 1.0, vung = "tron", tam = 4.5, no_an = 0.6, nga = true, day = 10.0, tran_kiem = 8, ket = true, ket_ten = "VẠN MỘC LIÊN HOÀN!",
				bep = 1.0, rung = 0.8, chop = 0.2, dung = 0.12, sang = 6.0, khung_dung = 0.14, tia = 0.3,
				goi = [{ham = "moc_linh", sat = 0.5}],
				cung = {anh = "vet_moc_muc", thep = false, co = 1.5, giay = 0.3}},
		],
	},

	# ---------- Thủy, nhánh Trượng (class đánh xa: đứng yên xả chiêu tầm 10–12 m, vung "xa", một chiêu hộ thân) ----------
	"thuy_tien": {
		ten = "Thủy Tiễn", he = "thuy", loai = "nhieu",
		mo_ta = "Mở đòn từ xa: đứng vững, đâm đầu trượng liên tiếp, mỗi nhát bắn một mũi tên nước bay xa 12 m xuyên hàng địch, làm chậm và gắn Thủy ấn; nhát cuối bắn ba mũi toả quạt.",
		mp = [16, 15, 14, 13, 12], hoi = [3.0, 2.8, 2.6, 2.4, 2.2], sat = [2.0, 2.3, 2.6, 2.9, 3.3],
		tam = 12.0, ban_kinh = 2.0,
		hieu_ung = {loai = "cham", giay = 3.0, luc = 0.4},
		dang = "chieu", kieu = "diem", hinh = "truong", mau = Color(0.45, 0.8, 1.0),
		chuoi = [
			# đứng tấn, trượng chĩa tới ...
			{anh = "kn_tt_1", so = 17, fps = 22.0, tu_anh = 0, den_anh = 3, trung_anh = 99, hang = "luot", nham = true},
			# ... đâm liên tiếp, mỗi nhát một mũi tên nước
			{anh = "kn_tt_1", so = 17, fps = 22.0, tu_anh = 4, den_anh = 12, hang = "luot", lap = 0.75, nhip = 0.15, nham = true,
				sat = 0.3, vung = "khong", khi = 1, anh_khi = "thuy_khi", khi_sat = 0.35, khi_xa = 12.0, an_khi = 1, rung = 0.05, sang = 2.5},
			# ... nhát cuối: ba mũi toả quạt
			{anh = "kn_tt_1", so = 17, fps = 16.0, tu_anh = 13, den_anh = 16, trung_anh = 13, hang = "luot", lang = 0.12, nham = true,
				sat = 0.6, vung = "khong", khi = 2, khi_them = 2, anh_khi = "thuy_khi", khi_sat = 0.6, khi_xa = 13.0, an_khi = 1,
				rung = 0.25, chop = 0.06, sang = 3.5},
		],
	},
	"bang_lang_thu": {
		ten = "Băng Lăng Thứ", he = "thuy", loai = "nhieu",
		mo_ta = "Giơ trượng rồi chỉ xuống chỗ địch ở xa: cụm cột nước băng phụt lên dưới chân con đang nhắm, cả cụm quái quanh đó bị đóng băng; kích nổ Thủy ấn và gắn ấn mới.",
		mp = [22, 21, 20, 19, 18], hoi = [6.0, 5.6, 5.2, 4.8, 4.4], sat = [2.2, 2.5, 2.8, 3.1, 3.5],
		tam = 11.0, ban_kinh = 2.6,
		hieu_ung = {loai = "dong_bang", giay = [1.2, 1.3, 1.4, 1.6, 1.8], luc = 0.0},
		dang = "chieu", kieu = "diem", hinh = "truong", mau = Color(0.45, 0.8, 1.0),
		chuoi = [
			{anh = "kn_tt_2", so = 17, fps = 20.0, tu_anh = 0, den_anh = 8, trung_anh = 99, hang = "luot", nham = true},
			{anh = "kn_tt_2", so = 17, fps = 16.0, tu_anh = 9, den_anh = 16, trung_anh = 11, hang = "luot", lang = 0.2, giu = true,
				sat = 1.0, vung = "xa", tam = 2.6, day = 2.0, no_an = 0.5, an = 1, cot_vong = 7, tre_cot = 0.02,
				goi = [{ham = "cot_nuoc", sat = 0.3}], bep = 0.5, rung = 0.45, chop = 0.08, dung = 0.06, sang = 4.0, khung_dung = 0.1, tia = 0.35},
		],
	},
	"thuy_lao_thang": {
		ten = "Thủy Lao Thăng", he = "thuy", loai = "nhieu",
		mo_ta = "Hất trượng vút lên: bong bóng nước bọc lấy các con quái phía trước, nhấc bổng lên không rồi vỡ, đập chúng xuống đất; quái quanh con đang nhắm bị hất tung, gắn Thủy ấn.",
		mp = [20, 19, 18, 17, 16], hoi = [7.0, 6.6, 6.2, 5.8, 5.4], sat = [2.0, 2.3, 2.6, 2.9, 3.3],
		tam = 10.0, ban_kinh = 2.6,
		hieu_ung = {loai = "cham", giay = 3.0, luc = 0.5},
		dang = "chieu", kieu = "diem", hinh = "truong", mau = Color(0.45, 0.8, 1.0),
		chuoi = [
			{anh = "kn_tt_3", so = 17, fps = 20.0, tu_anh = 0, den_anh = 7, trung_anh = 99, hang = "luot", nham = true},
			{anh = "kn_tt_3", so = 17, fps = 16.0, tu_anh = 8, den_anh = 16, trung_anh = 10, hang = "luot", lang = 0.15, giu = true,
				sat = 1.0, vung = "xa", tam = 2.6, day = 1.0, hat = 11.0, an = 1, cot_vong = 5,
				goi = [{ham = "thuy_lao", sat = 0.4}], bep = 0.6, rung = 0.4, chop = 0.08, dung = 0.05, sang = 4.0, khung_dung = 0.1, tia = 0.3},
		],
	},
	"thuy_kinh_ho_the": {
		ten = "Thủy Kính Hộ Thể", he = "thuy", loai = "nhieu",
		mo_ta = "Hộ thân: cắm trượng xuống đất, vòng cột nước bung ra hất văng quái quanh người, rồi màn bong bóng nước bọc lấy người trong vài giây: giảm sát thương phải nhận, con nào áp sát bị nước hất văng ra và làm chậm. Giữ vị trí để xả chiêu tiếp.",
		mp = [28, 27, 26, 25, 24], hoi = [14.0, 13.0, 12.0, 11.0, 10.0], sat = [1.2, 1.4, 1.6, 1.8, 2.0],
		tam = 3.2, ban_kinh = 3.2,
		hieu_ung = {loai = "cham", giay = 3.0, luc = 0.5},
		buff = {giay = [5.0, 5.5, 6.0, 6.5, 7.0], giam_sat = [0.3, 0.35, 0.4, 0.45, 0.5]},
		dang = "chieu", kieu = "diem", hinh = "truong", mau = Color(0.45, 0.8, 1.0),
		chuoi = [
			{anh = "kn_tt_4", so = 17, fps = 22.0, tu_anh = 0, den_anh = 7, trung_anh = 99, hang = "luot"},
			{anh = "kn_tt_4", so = 17, fps = 14.0, tu_anh = 8, den_anh = 16, trung_anh = 9, hang = "luot", lang = 0.12, giu = true,
				sat = 1.0, vung = "tron", tam = 3.2, day = 14.0, an = 1, cot_vong = 8, tre_cot = 0.0, buff = true,
				ho_than = {giay = [5.0, 5.5, 6.0, 6.5, 7.0], r = 2.8, sat = 0.15},
				bep = 0.4, rung = 0.5, chop = 0.06, dung = 0.05, sang = 5.0, khung_dung = 0.08, tia = 0.3},
		],
	},
	"dai_hai_trieu_am": {
		ten = "Đại Hải Triều Âm", he = "thuy", loai = "tuyet",
		mo_ta = "Tuyệt kỹ: đứng yên múa trượng quá đầu, ba rồng nước bay ra về phía địch; rồi đâm trượng tới, cả vùng quanh con đang nhắm dậy sóng: hai vòng cột nước phụt lên, kích nổ mọi Thủy ấn, đóng băng.",
		mp = [60, 58, 56, 54, 52], hoi = [30.0, 28.0, 26.0, 24.0, 22.0], sat = [4.0, 4.6, 5.2, 5.8, 6.5],
		tam = 12.0, ban_kinh = 4.0,
		hieu_ung = {loai = "dong_bang", giay = 1.5, luc = 0.0},
		dang = "chieu", kieu = "diem", hinh = "truong", mau = Color(0.45, 0.8, 1.0),
		chuoi = [
			{anh = "kn_tt_5", so = 17, fps = 14.0, tu_anh = 0, den_anh = 8, trung_anh = 4, hang = "luot", nham = true, sat = 0.5, vung = "khong",
				goi = [{ham = "thuy_long", sat = 0.3, so = 3, rong = 0.7, cach = 0.12}], rung = 0.4, sang = 6.0},
			{anh = "kn_tt_5", so = 17, fps = 14.0, tu_anh = 9, den_anh = 16, trung_anh = 12, hang = "luot", lang = 0.3, giu = true,
				sat = 1.0, vung = "xa", tam = 4.0, no_an = 0.6, nga = true, day = 6.0, tran_kiem = 8, ket = true, ket_ten = "ĐẠI HẢI TRIỀU ÂM!",
				goi = [{ham = "cot_nuoc", sat = 0.3}], bep = 1.0, rung = 0.8, chop = 0.2, dung = 0.12, sang = 6.0, khung_dung = 0.14, tia = 0.3},
		],
	},
	# ---------- Thủy, nhánh Quạt (class: 5 chiêu theo vũ khí, ấn hệ thuy trong chien_dau/an_he.gd) ----------
	"phong_diep_tram": {
		ten = "Phong Diệp Trảm", he = "thuy", loai = "nhieu",
		mo_ta = "Mở đòn: bật quạt, lặng một nhịp rồi lướt xuyên qua địch cứa ngang bằng mép quạt như lá bay. Cả đường bị chậm, gắn Thủy ấn.",
		mp = [18, 17, 16, 15, 14], hoi = [4.0, 3.7, 3.4, 3.1, 2.8], sat = [2.4, 2.8, 3.2, 3.6, 4.0],
		tam = 7.0, ban_kinh = 2.0,
		hieu_ung = {loai = "cham", giay = 3.0, luc = 0.4},
		dang = "chem", kieu = "diem", hinh = "quat", mau = Color(0.45, 0.8, 1.0),
		chuoi = [
			{anh = "kn_quat_1", so = 17, fps = 24.0, tu_anh = 0, den_anh = 9, trung_anh = 99, hang = "luot"},
			{anh = "kn_quat_1", so = 17, fps = 30.0, tu_anh = 10, den_anh = 13, trung_anh = 99, hang = "luot", lang = 0.3, giay = 0.12,
				lao = 1.0, qua = 2.6, bong = true, bui = true, cung_vao = {anh = "vet_thuy_muc", thep = false, co_thep = 0.95, dep = 0.3, co = 1.4, giay = 0.26}},
			{anh = "kn_quat_1", so = 17, fps = 9.0, tu_anh = 14, den_anh = 16, trung_anh = 15, hang = "luot", giu = true, sat = 1.0,
				vung = "duong", tam = 1.5, day = 5.0, an = 1, bep = 0.6, muc_quai = {anh = "vet_thuy_muc", dep = 0.45, co = 0.8, xoay = -15.0, giay = 0.28},
				rung = 0.5, chop = 0.1, dung = 0.09, sang = 3.0, khung_dung = 0.0, tia = 0.35},
		],
	},
	"tan_hoa_phien_vu": {
		ten = "Tán Hoa Phiến Vũ", he = "thuy", loai = "nhieu",
		mo_ta = "Múa quạt cứa liên hồi trái phải, mỗi nhát gắn Thủy ấn; nhát quét cuối kích nổ Thủy ấn: cột nước phụt lên, quái đóng băng.",
		mp = [24, 23, 22, 21, 20], hoi = [7.0, 6.5, 6.0, 5.5, 5.0], sat = [1.6, 1.8, 2.0, 2.2, 2.5],
		tam = 7.0, ban_kinh = 2.0,
		hieu_ung = {loai = "cham", giay = 3.0, luc = 0.5},
		dang = "chieu", kieu = "diem", hinh = "quat", mau = Color(0.45, 0.8, 1.0),
		chuoi = [
			{anh = "kn_quat_2", so = 17, fps = 24.0, tu_anh = 0, den_anh = 3, trung_anh = 99, hang = "luot", lao = 12.0, toi = 1.3, bong = true},
			{anh = "kn_quat_2", so = 17, fps = 26.0, tu_anh = 4, den_anh = 12, hang = "luot", lap = 1.0, di = 0.4, nhip = 0.12, bong = true,
				sat = 0.16, vung = "quat", tam = 2.5, day = 0.6, an = 1, bep = 0.25, dung = 0.015, rung = 0.08, sang = 3.0, tia = 0.3,
				cung = {anh = "vet_thuy_muc", dep = 0.16, co = 0.75, giay = 0.12}},
			{anh = "kn_quat_2", so = 17, fps = 18.0, tu_anh = 13, den_anh = 16, trung_anh = 14, hang = "luot", lang = 0.15, nhich = 6.0, bui = true,
				sat = 0.8, vung = "quat", tam = 3.0, day = 9.0, no_an = 0.5, bep = 0.8, rung = 0.4, chop = 0.08, dung = 0.07, sang = 3.0, khung_dung = 0.12, tia = 0.3,
				cung = {anh = "vet_thuy_muc", thep = false, dep = 0.18, co = 1.4, giay = 0.25}},
		],
	},
	"phien_phong_lang": {
		ten = "Phiến Phong Lãng", he = "thuy", loai = "nhieu",
		mo_ta = "Quạt một cú thật mạnh cả người vặn theo: quái trước mặt bị hất tung, cột nước trồi thành hàng, gắn Thủy ấn.",
		mp = [20, 19, 18, 17, 16], hoi = [6.0, 5.6, 5.2, 4.8, 4.4], sat = [2.0, 2.3, 2.6, 2.9, 3.3],
		tam = 7.0, ban_kinh = 2.0,
		hieu_ung = {loai = "cham", giay = 3.0, luc = 0.4},
		dang = "chem", kieu = "diem", hinh = "quat", mau = Color(0.45, 0.8, 1.0),
		chuoi = [
			{anh = "kn_quat_3", so = 17, fps = 22.0, tu_anh = 0, den_anh = 8, trung_anh = 99, hang = "luot"},
			{anh = "kn_quat_3", so = 17, fps = 18.0, tu_anh = 9, den_anh = 16, trung_anh = 11, hang = "luot", lang = 0.2, sat = 1.0, vung = "quat", tam = 2.8,
				day = 2.0, hat = 11.0, an = 1, cot = 3, bep = 0.8, bui = true, rung = 0.45, chop = 0.1, dung = 0.06, sang = 3.0, khung_dung = 0.12, tia = 0.25,
				cung = {anh = "vet_thuy_muc", thep = false, co = 1.4, xoay = 20.0, giay = 0.26}},
		],
	},
	"toan_phong_phien": {
		ten = "Toàn Phong Phiến", he = "thuy", loai = "nhieu",
		mo_ta = "Tung lốc nước băng lướt tới rồi xoay người bay lên, bổ quạt xuống. Quái đang bị hất bị đập xuống, chịu gấp rưỡi sát thương; vòng cột nước phụt quanh.",
		mp = [24, 23, 22, 21, 20], hoi = [8.0, 7.5, 7.0, 6.5, 6.0], sat = [3.0, 3.4, 3.8, 4.3, 4.8],
		tam = 7.0, ban_kinh = 2.0,
		hieu_ung = {loai = "cham", giay = 3.0, luc = 0.5},
		dang = "bo", kieu = "diem", hinh = "quat", mau = Color(0.45, 0.8, 1.0),
		chuoi = [
			{anh = "kn_quat_4", so = 17, fps = 20.0, tu_anh = 0, den_anh = 5, trung_anh = 3, hang = "luot", sat = 1.0, vung = "khong", rung = 0.15, sang = 4.0,
				goi = [{ham = "bang_phong", sat = 0.3}]},
			{anh = "kn_quat_4", so = 17, fps = 24.0, tu_anh = 6, den_anh = 10, trung_anh = 99, hang = "luot", lao = 15.0, toi = 1.6, bong = true},
			{anh = "kn_quat_4", so = 17, fps = 18.0, tu_anh = 11, den_anh = 16, trung_anh = 14, hang = "luot", lang = 0.2, nhay = 1.5,
				sat = 1.0, vung = "dat", tam = 2.6, day = 12.0, nga = true, khong_trung = 1.5, an = 1, cot_vong = 6,
				bep = 1.0, bui = true, rung = 0.7, chop = 0.12, dung = 0.1, sang = 4.0, khung_dung = 0.14, tia = 0.25, tre_cot = 0.1,
				cung = {anh = "vet_thuy_muc", thep = false, co = 1.2, xoay = 5.0, giay = 0.25}},
		],
	},
	"bang_phong_quyen": {
		ten = "Băng Phong Quyển", he = "thuy", loai = "tuyet",
		mo_ta = "Tuyệt kỹ: múa quạt xoay tròn tung ba lốc nước băng toả ra, rồi đẩy quạt tới: hai vòng cột nước phụt lên, kích nổ mọi Thủy ấn, quái đóng băng.",
		mp = [60, 58, 56, 54, 52], hoi = [30.0, 28.0, 26.0, 24.0, 22.0], sat = [4.0, 4.6, 5.2, 5.8, 6.5],
		tam = 0.0, ban_kinh = 4.5,
		hieu_ung = {loai = "dong_bang", giay = 1.5, luc = 0.0},
		dang = "chieu", kieu = "diem", hinh = "quat", mau = Color(0.45, 0.8, 1.0),
		chuoi = [
			{anh = "kn_quat_5", so = 17, fps = 16.0, tu_anh = 0, den_anh = 8, trung_anh = 3, hang = "luot", bong = true, sat = 0.5, vung = "tron", tam = 3.0,
				day = 2.0, an = 1, rung = 0.4, sang = 6.0, tia = 0.3,
				goi = [{ham = "bang_phong", sat = 0.25, so = 3, rong = 2.0, cach = 0.08}],
				cung = {anh = "vet_thuy_muc", vong = true, dep = 0.4, co = 1.2, giay = 0.2}},
			{anh = "kn_quat_5", so = 17, fps = 14.0, tu_anh = 9, den_anh = 16, trung_anh = 13, hang = "luot", lang = 0.3, giu = true,
				sat = 1.0, vung = "tron", tam = 4.5, no_an = 0.6, nga = true, day = 10.0, tran_kiem = 8, ket = true, ket_ten = "BĂNG PHONG LIÊN HOÀN!",
				bep = 1.0, rung = 0.8, chop = 0.2, dung = 0.12, sang = 6.0, khung_dung = 0.14, tia = 0.3,
				cung = {anh = "vet_thuy_muc", thep = false, co = 1.5, giay = 0.3}},
		],
	},
	# ---------- Thổ, nhánh Rìu (làm lại 14/12/2026: rìu = nặng, chậm, ít nhát mà nhát nào cũng rất nặng: khựng hình lâu, rung mạnh, phá giáp) ----------
	"khai_son_liet_dia": {
		ten = "Khai Sơn Liệt Địa", he = "tho", loai = "nhieu",
		mo_ta = "Mở đòn: giơ rìu cao quá đầu, gồng một nhịp rồi bổ dọc xuống đất: mặt đất nứt toác thành một đường thẳng, gai đá trồi lên chạy xa 9 m. Quái trên đường bị choáng, gắn Thổ ấn.",
		mp = [18, 17, 16, 15, 14], hoi = [4.0, 3.7, 3.4, 3.1, 2.8], sat = [2.4, 2.8, 3.2, 3.6, 4.0],
		tam = 9.0, ban_kinh = 2.0,
		hieu_ung = {loai = "choang", giay = 0.8, luc = 0.0, ti_le = 0.5},
		dang = "bo", kieu = "diem", hinh = "riu", mau = Color(0.95, 0.75, 0.4),
		chuoi = [
			{anh = "kn_riu_bo", so = 17, fps = 18.0, tu_anh = 0, den_anh = 11, trung_anh = 99, hang = "luot"},
			{anh = "kn_riu_bo", so = 17, fps = 12.0, tu_anh = 12, den_anh = 16, trung_anh = 13, hang = "luot", lang = 0.35, nhich = 1.5,
				sat = 1.0, vung = "thang", tam = 3.2, rong = 1.0, day = 3.0, an = 1, bep = 1.2, bui = true,
				rung = 0.8, chop = 0.12, dung = 0.16, sang = 4.0, khung_dung = 0.18, tia = 0.35,
				goi = [{ham = "gai_dat", sat = 0.5, xa = 9.0}],
				cung = {anh = "vet_tho_muc", thep = true, co = 1.3, xoay = 80.0, giay = 0.28}},
		],
	},
	"hoi_toan_phi_phu": {
		ten = "Hồi Toàn Phi Phủ", he = "tho", loai = "nhieu",
		mo_ta = "Xoay người ném rìu: cây rìu xoay tít bay thẳng 8 m chém xuyên mọi con trên đường, rồi quay về tay chém thêm lượt nữa. Mỗi lượt trúng phá giáp, gắn Thổ ấn.",
		mp = [24, 23, 22, 21, 20], hoi = [7.0, 6.5, 6.0, 5.5, 5.0], sat = [1.6, 1.8, 2.0, 2.2, 2.5],
		tam = 8.0, ban_kinh = 2.0,
		hieu_ung = {loai = "pha_giap", giay = 5.0, luc = [0.15, 0.2, 0.25, 0.3, 0.35], kem = {loai = "choang", giay = 0.5, luc = 0.0, ti_le = 0.3}},
		dang = "chieu", kieu = "diem", hinh = "riu", mau = Color(0.95, 0.75, 0.4),
		chuoi = [
			{anh = "kn_riu_nem", so = 17, fps = 14.0, tu_anh = 0, den_anh = 5, trung_anh = 99, hang = "luot"},
			{anh = "kn_riu_nem", so = 17, fps = 14.0, tu_anh = 6, den_anh = 16, trung_anh = 9, hang = "luot", lang = 0.15, sat = 1.0, vung = "khong",
				rung = 0.35, chop = 0.06, dung = 0.06, sang = 4.0, khung_dung = 0.08,
				goi = [{ham = "phi_phu", sat = 1.0, xa = 8.0}]},
		],
	},
	"chan_dia_liet_thach": {
		ten = "Chấn Địa Liệt Thạch", he = "tho", loai = "nhieu",
		mo_ta = "Gác rìu lên vai, nhấc gối rồi giậm chân xuống đất: đất quanh người chấn động, vòng cọc đá trồi lên hất tung mọi con xung quanh, gắn Thổ ấn, choáng.",
		mp = [20, 19, 18, 17, 16], hoi = [6.0, 5.6, 5.2, 4.8, 4.4], sat = [2.0, 2.3, 2.6, 2.9, 3.3],
		tam = 3.2, ban_kinh = 2.0,
		hieu_ung = {loai = "choang", giay = 1.0, luc = 0.0, ti_le = 0.5},
		dang = "bo", kieu = "diem", hinh = "riu", mau = Color(0.95, 0.75, 0.4),
		chuoi = [
			{anh = "kn_riu_dap", so = 17, fps = 15.0, tu_anh = 0, den_anh = 7, trung_anh = 99, hang = "luot"},
			{anh = "kn_riu_dap", so = 17, fps = 14.0, tu_anh = 8, den_anh = 16, trung_anh = 9, hang = "luot", lang = 0.25,
				sat = 1.0, vung = "tron", tam = 3.2, day = 0.5, hat = 7.0, an = 1, cot_vong = 7, bep = 1.0,
				rung = 0.9, chop = 0.15, dung = 0.16, sang = 4.0, khung_dung = 0.16, tia = 0.3, tre_cot = 0.05, co_song = 1.6},
		],
	},
	"ba_vuong_hoanh_tao": {
		ten = "Bá Vương Hoành Tảo", he = "tho", loai = "nhieu",
		mo_ta = "Kéo rìu ra sau gồng tụ lực, rồi bước một bước chém ngang một nhát rộng như bổ núi. Quái đang bị hất bị đập văng, chịu gần gấp đôi sát thương; quái bị ép bẹp, choáng.",
		mp = [24, 23, 22, 21, 20], hoi = [8.0, 7.5, 7.0, 6.5, 6.0], sat = [3.0, 3.4, 3.8, 4.3, 4.8],
		tam = 3.8, ban_kinh = 2.0,
		hieu_ung = {loai = "choang", giay = 1.2, luc = 0.0},
		dang = "chem", kieu = "diem", hinh = "riu", mau = Color(0.95, 0.75, 0.4),
		chuoi = [
			{anh = "kn_riu_1", so = 17, fps = 14.0, tu_anh = 0, den_anh = 9, trung_anh = 99, hang = "luot", lao = 8.0, toi = 2.4},
			{anh = "kn_riu_1", so = 17, fps = 10.0, tu_anh = 9, den_anh = 9, trung_anh = 99, hang = "luot", lang = 0.4},
			{anh = "kn_riu_1", so = 17, fps = 11.0, tu_anh = 14, den_anh = 16, trung_anh = 15, hang = "luot", nhich = 2.5,
				sat = 1.0, vung = "quat", tam = 3.8, day = 15.0, nga = true, khong_trung = 1.8, an = 1, bep = 1.4, bui = true,
				rung = 1.0, chop = 0.15, dung = 0.2, sang = 4.0, khung_dung = 0.22, tia = 0.35,
				muc_quai = {anh = "vet_tho_muc", dep = 0.45, co = 1.0, xoay = -10.0, giay = 0.3},
				cung = {anh = "vet_tho_muc", thep = true, co = 1.6, dep = 0.3, giay = 0.3}},
		],
	},
	"khai_thien_pha_thach": {
		ten = "Khai Thiên Phá Thạch", he = "tho", loai = "tuyet",
		mo_ta = "Tuyệt kỹ: vung rìu một vòng lấy đà thật chậm, giơ cao gồng hết sức rồi bổ chẻ đôi mặt đất: ba đường đất nứt cọc đá toả quạt, hai vòng cọc đá trồi lên, kích nổ mọi Thổ ấn.",
		mp = [60, 58, 56, 54, 52], hoi = [30.0, 28.0, 26.0, 24.0, 22.0], sat = [4.0, 4.6, 5.2, 5.8, 6.5],
		tam = 0.0, ban_kinh = 4.5,
		hieu_ung = {loai = "choang", giay = 1.5, luc = 0.0},
		dang = "chieu", kieu = "diem", hinh = "riu", mau = Color(0.95, 0.75, 0.4),
		chuoi = [
			{anh = "kn_riu_5", so = 17, fps = 13.0, tu_anh = 0, den_anh = 8, trung_anh = 99, hang = "luot", bong = true},
			{anh = "kn_riu_5", so = 17, fps = 12.0, tu_anh = 9, den_anh = 16, trung_anh = 13, hang = "luot", lang = 0.4, giu = true,
				sat = 1.0, vung = "tron", tam = 4.5, no_an = 0.7, nga = true, day = 10.0, cot_vong = 10, ket = true, ket_ten = "KHAI SƠN LIÊN HOÀN!",
				bep = 1.4, rung = 1.2, chop = 0.22, dung = 0.22, sang = 6.0, khung_dung = 0.22, tia = 0.35, co_song = 2.0,
				goi = [{ham = "khai_son", sat = 0.35, so = 3, rong = 1.6, cach = 0.05}],
				cung = {anh = "vet_tho_muc", thep = true, co = 1.6, giay = 0.32}},
		],
	},

	# ---------- Thổ, nhánh Đàn tranh (class: 5 chiêu theo vũ khí, ấn hệ tho trong chien_dau/an_he.gd) ----------
	"cam_am_tram": {
		ten = "Cầm Âm Trảm", he = "tho", loai = "nhieu",
		mo_ta = "Mở đòn: ôm đàn, lặng một nhịp rồi gảy mạnh một tiếng: lưỡi sóng âm bay xuyên cả hàng địch, có thể làm choáng, gắn Thổ ấn.",
		mp = [18, 17, 16, 15, 14], hoi = [4.0, 3.7, 3.4, 3.1, 2.8], sat = [2.4, 2.8, 3.2, 3.6, 4.0],
		tam = 10.0, ban_kinh = 2.0,
		hieu_ung = {loai = "choang", giay = 0.8, luc = 0.0, ti_le = 0.4},
		dang = "chem", kieu = "diem", hinh = "dan", mau = Color(0.95, 0.75, 0.4),
		chuoi = [
			{anh = "kn_dan_1", so = 17, fps = 22.0, tu_anh = 0, den_anh = 8, trung_anh = 99, hang = "luot"},
			{anh = "kn_dan_1", so = 17, fps = 18.0, tu_anh = 9, den_anh = 16, trung_anh = 11, hang = "luot", lang = 0.25, giu = true, sat = 1.0, vung = "quat", tam = 9.0,
				day = 6.0, an = 1, bep = 0.5, rung = 0.4, chop = 0.08, dung = 0.06, sang = 3.0, khung_dung = 0.1, tia = 0.3,
				goi = [{ham = "song_am", sat = 0.6, kieu = {xuyen = true, nga = true}}]},
		],
	},
	"lien_huyen_khuc": {
		ten = "Liên Huyền Khúc", he = "tho", loai = "nhieu",
		mo_ta = "Gảy đàn liên hồi, mỗi tiếng bắn một luồng sóng âm, gắn Thổ ấn; tiếng quét dây cuối bắn ba luồng toả quạt, kích nổ Thổ ấn: cọc đá hất tung, choáng.",
		mp = [24, 23, 22, 21, 20], hoi = [7.0, 6.5, 6.0, 5.5, 5.0], sat = [1.6, 1.8, 2.0, 2.2, 2.5],
		tam = 10.0, ban_kinh = 2.0,
		hieu_ung = {loai = "cham", giay = 2.5, luc = 0.4, kem = {loai = "choang", giay = 0.5, luc = 0.0, ti_le = 0.3}},
		dang = "chieu", kieu = "diem", hinh = "dan", mau = Color(0.95, 0.75, 0.4),
		chuoi = [
			{anh = "kn_dan_2", so = 17, fps = 24.0, tu_anh = 0, den_anh = 3, trung_anh = 99, hang = "luot", bong = true},
			{anh = "kn_dan_2", so = 17, fps = 26.0, tu_anh = 4, den_anh = 12, hang = "luot", lap = 1.0, di = 0.4, nhip = 0.12, bong = true,
				sat = 0.16, vung = "quat", tam = 9.0, day = 0.6, an = 1, bep = 0.25, dung = 0.015, rung = 0.08, sang = 3.0, tia = 0.3,
				goi = [{ham = "song_am", sat = 0.25}]},
			{anh = "kn_dan_2", so = 17, fps = 18.0, tu_anh = 13, den_anh = 16, trung_anh = 14, hang = "luot", lang = 0.15, nhich = 6.0, bui = true,
				sat = 0.8, vung = "quat", tam = 9.0, day = 9.0, no_an = 0.5, bep = 0.8, rung = 0.4, chop = 0.08, dung = 0.07, sang = 3.0, khung_dung = 0.12, tia = 0.3,
				goi = [{ham = "song_am", sat = 0.35, so = 3, rong = 0.5, kieu = {xuyen = true}}]},
		],
	},
	"thach_am_chan": {
		ten = "Thạch Âm Chấn", he = "tho", loai = "nhieu",
		mo_ta = "Giơ đàn quét mạnh dây: gai đá chạy thẳng tới trước, quái trúng bị hất tung, cọc đá trồi thành hàng, gắn Thổ ấn.",
		mp = [20, 19, 18, 17, 16], hoi = [6.0, 5.6, 5.2, 4.8, 4.4], sat = [2.0, 2.3, 2.6, 2.9, 3.3],
		tam = 10.0, ban_kinh = 2.0,
		hieu_ung = {loai = "choang", giay = 1.0, luc = 0.0, ti_le = 0.5},
		dang = "chem", kieu = "diem", hinh = "dan", mau = Color(0.95, 0.75, 0.4),
		chuoi = [
			{anh = "kn_dan_3", so = 17, fps = 22.0, tu_anh = 0, den_anh = 8, trung_anh = 99, hang = "luot"},
			{anh = "kn_dan_3", so = 17, fps = 18.0, tu_anh = 9, den_anh = 16, trung_anh = 11, hang = "luot", lang = 0.2, sat = 1.0, vung = "quat", tam = 8.0,
				day = 2.0, hat = 11.0, an = 1, cot = 3, bep = 0.8, bui = true, rung = 0.45, chop = 0.1, dung = 0.06, sang = 3.0, khung_dung = 0.12, tia = 0.25,
				goi = [{ham = "gai_dat", sat = 0.5, xa = 8.0}]},
		],
	},
	"son_ha_chan": {
		ten = "Sơn Hà Chấn", he = "tho", loai = "nhieu",
		mo_ta = "Bắn một bức sóng âm lớn cày đất, rồi lướt tới nhấc đàn đập xuống đất. Quái đang bị hất bị đập xuống, chịu gấp rưỡi sát thương; vòng cọc đá trồi quanh.",
		mp = [24, 23, 22, 21, 20], hoi = [8.0, 7.5, 7.0, 6.5, 6.0], sat = [3.0, 3.4, 3.8, 4.3, 4.8],
		tam = 10.0, ban_kinh = 2.0,
		hieu_ung = {loai = "choang", giay = 1.2, luc = 0.0},
		dang = "bo", kieu = "diem", hinh = "dan", mau = Color(0.95, 0.75, 0.4),
		chuoi = [
			{anh = "kn_dan_4", so = 17, fps = 20.0, tu_anh = 0, den_anh = 5, trung_anh = 3, hang = "luot", sat = 1.0, vung = "khong", rung = 0.15, sang = 4.0,
				goi = [{ham = "song_lon", sat = 0.4}]},
			{anh = "kn_dan_4", so = 17, fps = 24.0, tu_anh = 6, den_anh = 10, trung_anh = 99, hang = "luot", lao = 9.0, toi = 1.6, bong = true},
			{anh = "kn_dan_4", so = 17, fps = 18.0, tu_anh = 11, den_anh = 16, trung_anh = 14, hang = "luot", lang = 0.2, nhay = 1.5,
				sat = 1.0, vung = "dat", tam = 2.6, day = 12.0, nga = true, khong_trung = 1.5, an = 1, cot_vong = 6,
				bep = 1.0, bui = true, rung = 0.7, chop = 0.12, dung = 0.1, sang = 4.0, khung_dung = 0.14, tia = 0.25, tre_cot = 0.1},
		],
	},
	"thien_am_quy_tong": {
		ten = "Thiên Âm Quy Tông", he = "tho", loai = "tuyet",
		mo_ta = "Tuyệt kỹ: xoay người gảy năm luồng sóng âm toả quanh, rồi đặt đàn lên gối quét hết dây: cột sóng âm giáng xuống chỗ địch, hai vòng cọc đá trồi lên, kích nổ mọi Thổ ấn.",
		mp = [60, 58, 56, 54, 52], hoi = [30.0, 28.0, 26.0, 24.0, 22.0], sat = [4.0, 4.6, 5.2, 5.8, 6.5],
		tam = 0.0, ban_kinh = 4.5,
		hieu_ung = {loai = "choang", giay = 1.5, luc = 0.0},
		dang = "chieu", kieu = "diem", hinh = "dan", mau = Color(0.95, 0.75, 0.4),
		chuoi = [
			{anh = "kn_dan_5", so = 17, fps = 16.0, tu_anh = 0, den_anh = 8, trung_anh = 3, hang = "luot", bong = true, sat = 0.5, vung = "tron", tam = 3.0,
				day = 2.0, an = 1, rung = 0.4, sang = 6.0, tia = 0.3,
				goi = [{ham = "song_am", sat = 0.25, so = 5, rong = 2.4}]},
			{anh = "kn_dan_5", so = 17, fps = 14.0, tu_anh = 9, den_anh = 16, trung_anh = 13, hang = "luot", lang = 0.3, giu = true,
				sat = 1.0, vung = "tron", tam = 4.5, no_an = 0.6, nga = true, day = 10.0, tran_kiem = 8, ket = true, ket_ten = "THIÊN ÂM LIÊN HOÀN!",
				bep = 1.0, rung = 0.8, chop = 0.2, dung = 0.12, sang = 6.0, khung_dung = 0.14, tia = 0.3,
				goi = [{ham = "thien_am", sat = 0.5}]},
		],
	},
}


## Lấy giá trị theo bậc: mảng thì lấy phần tử bậc (1..5), số thì giữ nguyên.
static func theo_bac(v, bac: int):
	if v is Array:
		return v[clampi(bac, 1, v.size()) - 1]
	return v


static func nhanh_cua(ten_nv: String) -> Dictionary:
	if not NHAN_VAT.has(ten_nv):
		return {}
	return NHANH.get(NHAN_VAT[ten_nv][0], {})


## Thứ tự các nhánh để vẽ: vũ khí của nhân vật trước, vũ khí kia sau, chiêu chung cuối.
static func thu_tu_nhanh(ten_nv: String) -> Array:
	var cay := nhanh_cua(ten_nv)
	if cay.is_empty():
		return []
	var vk: String = NHAN_VAT[ten_nv][1]
	var ds := [vk]
	for k: String in cay:
		if k != vk and k != "chung":
			ds.append(k)
	if cay.has("chung"):
		ds.append("chung")
	return ds
