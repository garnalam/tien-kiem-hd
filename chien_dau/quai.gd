extends CharacterBody3D
## Một con quái: đi dạo, thấy nhân vật thì đuổi, lấy đà rồi đánh, trúng đòn thì văng lùi.

const DUNG_HINH := preload("res://chien_dau/dung_hinh.gd")
const TV := preload("res://nhan_vat/tu_vi.gd")
const SO_DAM := preload("res://chien_dau/so_sat_thuong.gd")
# hang = hàng trong quai.png (12 khung mỗi hàng); trung = khung ra đòn.
## thu / khang: giảm bấy nhiêu phần sát thương vật lí / phép (nhiều nhất 0.3 để không phái nào kẹt ở một bãi).
const LOAI := {
	"ma": {hang = 0, dung = [0, 1], danh = [2, 3, 4, 5, 6], trung = 2, dau = 7, khang = 0.25, mau = 600.0, toc = 2.7, sat = 140.0, tam = 1.7, cao = 2.5},
	"khi": {hang = 1, dung = [0, 1, 2], danh = [3, 4, 5, 6, 7, 8], trung = 1, dau = 9, mau = 400.0, toc = 3.6, sat = 90.0, tam = 1.5, cao = 2.1},
	"coc": {hang = 2, dung = [0, 1, 2], danh = [5, 6, 7, 8], trung = 1, dau = 3, mau = 800.0, toc = 1.8, sat = 180.0, tam = 1.5, cao = 1.7},
	# Đồng Tuyết Trắng (tools/quai_tuyet.py): bảng hình riêng, có khung đi, chạy, thu mình lấy đà, ngã.
	"soi": {anh = "quai_tuyet", cot = 37, so_hang = 2, chan = 36, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [12, 13, 14, 15, 16, 17, 18, 19], da = [20, 21], danh = [21, 22, 23, 24, 25, 26, 27], trung = 2, dau = 28,
		nga = [29, 30, 31, 32, 33, 34, 35, 36], mau = 700.0, toc = 4.4, sat = 130.0, tam = 1.9, cao = 2.5, bong = 1.7, xa_nha = 17.0, kieng = true},
	"quy": {anh = "quai_tuyet", cot = 37, so_hang = 2, chan = 36, hang = 1, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [15, 16, 17, 18, 19], trung = 1, dau = 20,
		mau = 450.0, toc = 3.3, sat = 110.0, tam = 1.6, cao = 2.6, xa_nha = 17.0, chui = true},
	# Rừng Tro (tools/quai_rung_tro.py): đứng im giả làm cây khô, người tới gần mới mở mắt; người bỏ đi thì về chỗ cũ đứng im lại.
	"yeu_moc": {anh = "yeu_moc", cot = 33, so_hang = 1, chan = 63, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [14, 15, 16, 17, 18, 19], trung = 1, dau = 20,
		nga = [21, 22, 23, 24, 25, 26, 27, 28], gia_cay = [29, 30, 31, 32], mau = 2400.0, toc = 2.0, sat = 240.0, tam = 2.9, cao = 5.1, bong = 3.4, than = 0.95, xa_nha = 13.0, nang = true},
	"yeu_moc_nho": {anh = "yeu_moc_nho", cot = 33, so_hang = 1, chan = 39, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [14, 15, 16, 17, 18, 19], trung = 1, dau = 20,
		nga = [21, 22, 23, 24, 25, 26, 27, 28], gia_cay = [29, 30, 31, 32], mau = 850.0, toc = 2.7, sat = 130.0, tam = 2.0, cao = 3.5, bong = 2.2, than = 0.6, xa_nha = 13.0},
	# Bãi San Hô (tools/quai_san_ho.py): kỳ nhông nhiễm độc nấp dưới lạch nước đen; cua đá nằm im như hòn đá rêu.
	"nhong_den": {anh = "nhong_den", cot = 29, so_hang = 1, chan = 29, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [14, 15, 16, 17, 18, 19], trung = 1, dau = 20,
		nga = [21, 22, 23, 24, 25, 26, 27, 28], mau = 750.0, toc = 2.7, sat = 130.0, tam = 2.3, cao = 2.6, bong = 2.4, than = 0.7, xa_nha = 15.0, loi = true},
	"cua_da": {anh = "cua_da", cot = 33, so_hang = 1, chan = 31, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [14, 15, 16, 17, 18, 19], trung = 1, dau = 20,
		nga = [21, 22, 23, 24, 25, 26, 27, 28], gia_cay = [29, 30, 31, 32], thu = 0.25, mau = 950.0, toc = 2.2, sat = 140.0, tam = 1.9, cao = 3.0, bong = 1.9, than = 0.6, xa_nha = 13.0},
	# Hoàng Sa (tools/quai_hoang_sa.py): bọ cạp vùi mình dưới cát, tới gần thì chui lên; cướp lục xe hàng, đánh thua thì bỏ chạy, không dám vào vòng cát cháy.
	"bo_cap": {anh = "bo_cap", cot = 29, so_hang = 1, chan = 33, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [14, 15, 16, 17, 18, 19], trung = 1, dau = 20,
		nga = [21, 22, 23, 24, 25, 26, 27, 28], mau = 800.0, toc = 3.0, sat = 150.0, tam = 2.3, cao = 3.4, bong = 2.4, than = 0.65, xa_nha = 13.0, loi = true, vui = true},
	"cuop": {anh = "cuop", cot = 37, so_hang = 1, chan = 34, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [12, 13, 14, 15, 16, 17, 18, 19], da = [20, 21, 22], danh = [23, 24, 25, 26, 27], trung = 1, dau = 28,
		luc = [29, 30, 31, 32, 33, 34, 35, 36], mau = 650.0, toc = 3.7, sat = 120.0, tam = 1.9, cao = 3.3, xa_nha = 16.0, chay_tron = true, kieng = true},
	# Cồn Cát Hát (tools/quai_con_cat_hat.py): sâu cát vùi mình trong hốc cát phía nam; đại bàng đậu quanh tháp đổ; đầu lĩnh cướp giữ bếp lửa, thua thì cũng bỏ chạy như đàn em.
	"sau_cat": {anh = "sau_cat", cot = 29, so_hang = 1, chan = 39, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [14, 15, 16, 17, 18, 19], trung = 1, dau = 20,
		nga = [21, 22, 23, 24, 25, 26, 27, 28], mau = 1050.0, toc = 2.6, sat = 170.0, tam = 2.6, cao = 3.6, bong = 2.6, than = 0.7, xa_nha = 13.0, loi = true, vui = true},
	# Phế Tích Cổ Quốc (tools/quai_phe_tich_co_quoc.py): hồn lính cổ nằm thành đống cát úp mũ sắt, người bước vào mới dựng dậy; đâm giáo xa, thua thì tan lại thành cát.
	"hon_linh_co": {anh = "hon_linh_co", cot = 33, so_hang = 1, chan = 37, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [14, 15, 16, 17, 18, 19], trung = 1, dau = 20,
		nga = [21, 22, 23, 24, 25, 26, 27, 28], gia_cay = [29, 30, 31, 32], mau = 1120.0, toc = 2.6, sat = 190.0, tam = 2.9, cao = 3.7, bong = 1.6, than = 0.5, xa_nha = 13.0, mau_vo = Color(1.0, 0.8, 0.48)},
	"dai_bang": {anh = "dai_bang", cot = 38, so_hang = 1, chan = 43, hang = 0, dung = [0, 1, 2, 3, 4, 5, 6, 7], di = [0, 1, 2, 3, 4, 5, 6, 7], chay = [0, 1, 2, 3, 4, 5, 6, 7], da = [8, 9], danh = [10, 11, 12, 13, 14, 15], trung = 2, dau = 17,
		nga = [18, 19, 20, 21, 22, 23, 24, 25], mau = 880.0, toc = 4.3, sat = 160.0, tam = 3.6, cao = 4.2, bong = 1.7, than = 0.55, xa_nha = 14.0, kieng = true, thay = 12.0, bay = 0.95, dap = [26, 27, 28, 29, 30, 31, 32, 33], yen = [34, 35, 36, 37]},
	"dau_linh_cuop": {anh = "dau_linh_cuop", cot = 37, so_hang = 1, chan = 48, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [12, 13, 14, 15, 16, 17, 18, 19], da = [20, 21, 22], danh = [23, 24, 25, 26, 27], trung = 1, dau = 28,
		mau = 5600.0, toc = 3.4, sat = 270.0, tam = 2.8, cao = 4.5, bong = 1.8, than = 0.6, xa_nha = 13.0, nang = true, trum = true, chay_tron = true, hoi = 90.0},
	# Đồng Cỏ Chăn Thả (tools/quai_dong_co.py): sói rình đàn bò; bò hoang cào đất lấy đà rồi lao thẳng một mạch, người bước sang bên là trượt.
	"soi_co": {anh = "soi_dong_co", cot = 37, so_hang = 1, chan = 36, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [12, 13, 14, 15, 16, 17, 18, 19], da = [20, 21], danh = [21, 22, 23, 24, 25, 26, 27], trung = 2, dau = 28,
		nga = [29, 30, 31, 32, 33, 34, 35, 36], mau = 720.0, toc = 4.4, sat = 130.0, tam = 1.9, cao = 2.5, bong = 1.7, xa_nha = 15.0},
	"bo_hoang": {anh = "bo_hoang", cot = 45, so_hang = 1, chan = 48, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], phi = [12, 13, 14, 15, 16, 17, 18, 19], da = [20, 21, 22, 23, 24, 25, 26, 27],
		danh = [28, 29, 30, 31, 32, 33, 34, 35], trung = 1, dau = 36, nga = [37, 38, 39, 40, 41, 42, 43, 44], mau = 2300.0, toc = 2.3, sat = 260.0, tam = 2.5, cao = 4.6, bong = 2.8, than = 0.85, xa_nha = 13.0, nang = true, lao = true, lay = 1.0},
	# Đồi Bậc Thang (tools/quai_bu_nhin.py): bù nhìn rơm bị quỷ nhập, đứng im giữa lúa như bù nhìn thường, người tới gần mắt mới sáng; nhảy lò cò giữ khoảng cách rồi quăng bó rơm.
	"bu_nhin": {anh = "bu_nhin", cot = 33, so_hang = 1, chan = 35, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [15, 16, 17, 18, 19], trung = 1, dau = 20,
		nga = [21, 22, 23, 24, 25, 26, 27, 28], gia_cay = [29, 30, 31, 32], mau = 600.0, toc = 2.6, sat = 110.0, tam = 0.4, cao = 3.5, bong = 1.1, bong_dam = 0.95, than = 0.45, xa_nha = 13.0, nem = 8.0, thuc = 6.4, thay = 7.6, di_ban = 4.0, dan = "bo_rom", mau_vo = Color(0.95, 0.8, 0.4)},
	# Đồi Bậc Thang (tools/quai_doi_bac_thang.py): lợn rừng cào đất rồi lao thẳng như bò hoang nhưng nhanh và nhẹ hơn; chuột đồng to bằng con chó, chạy nhanh, máu ít, bâu lại cắn.
	"lon_rung": {anh = "lon_rung", cot = 45, so_hang = 1, chan = 35, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], phi = [12, 13, 14, 15, 16, 17, 18, 19], da = [20, 21, 22, 23, 24, 25, 26, 27],
		danh = [28, 29, 30, 31, 32, 33, 34, 35], trung = 1, dau = 36, nga = [37, 38, 39, 40, 41, 42, 43, 44], mau = 1050.0, toc = 2.7, sat = 170.0, tam = 2.2, cao = 3.0, bong = 2.5, bong_dam = 1.35, than = 0.65, xa_nha = 13.0, lao = true, lay = 0.85},
	"chuot_dong": {anh = "chuot_dong", cot = 37, so_hang = 1, chan = 27, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [12, 13, 14, 15, 16, 17, 18, 19], da = [20, 21], danh = [21, 22, 23, 24, 25, 26, 27], trung = 2, dau = 28,
		nga = [29, 30, 31, 32, 33, 34, 35, 36], mau = 420.0, toc = 4.2, sat = 90.0, tam = 1.8, cao = 2.1, bong = 1.75, bong_dam = 1.05, bong_cao = 0.12, than = 0.45, xa_nha = 13.0},
	# Rừng Thông Núi (tools/quai_rung_thong.py): hổ thu mình rồi vồ một cú dài (`vo` = tầm vồ), bước sang ngang là tránh được; tinh rễ thông giữ khoảng cách, cắm tay xuống đất cho rễ trồi lên dưới chân người (`dam_re`).
	"ho_nui": {anh = "ho_nui", cot = 41, so_hang = 1, chan = 43, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [12, 13, 14, 15, 16, 17, 18, 19], da = [20, 21, 22, 23], phi = [24, 25, 26, 27], danh = [28, 29, 30, 31], trung = 1, dau = 32,
		nga = [33, 34, 35, 36, 37, 38, 39, 40], mau = 1200.0, toc = 3.6, sat = 180.0, tam = 1.9, cao = 3.0, bong = 2.9, bong_dam = 1.35, than = 0.65, xa_nha = 13.0, vo = 4.8, lay = 0.62},
	"tinh_re": {anh = "tinh_re_thong", cot = 29, so_hang = 1, chan = 43, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [15, 16, 17, 18, 17, 18, 19, 19], trung = 1, dau = 20,
		nga = [21, 22, 23, 24, 25, 26, 27, 28], mau = 850.0, toc = 2.3, sat = 150.0, tam = 1.8, cao = 3.9, bong = 2.2, bong_dam = 1.25, than = 0.55, xa_nha = 13.0, nem = 8.0, thay = 7.8, di_ban = 3.6, dam_re = true},
	# Thành Lũy Hắc Biên (tools/quai_thanh_luy.py): yêu thú leo tường bò sát đất, tới tầm thì bật lên vồ rồi cào; lính Hắc Vực giữ khoảng cách, giơ lao ngắm, vạch trên đất báo trước hướng ném (`vach`).
	"yeu_thu": {anh = "yeu_thu_leo", cot = 41, so_hang = 1, chan = 43, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [12, 13, 14, 15, 16, 17, 18, 19], da = [20, 21, 22, 23], phi = [24, 25, 26, 27], danh = [28, 29, 30, 31], trung = 1, dau = 32,
		nga = [33, 34, 35, 36, 37, 38, 39, 40], mau = 1100.0, toc = 3.9, sat = 170.0, tam = 1.9, cao = 3.2, bong = 2.6, bong_dam = 1.3, than = 0.6, xa_nha = 13.0, vo = 4.4, lay = 0.58},
	"linh_hac": {anh = "linh_hac_vuc", cot = 29, so_hang = 1, chan = 43, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [15, 16, 17, 18, 18, 19], trung = 1, dau = 20,
		nga = [21, 22, 23, 24, 25, 26, 27, 28], mau = 950.0, toc = 2.7, sat = 160.0, tam = 0.4, cao = 3.3, bong = 1.5, bong_dam = 1.2, than = 0.5, xa_nha = 13.0, nem = 8.5, thay = 8.0, di_ban = 4.2, dan = "lao_hac", dan_co = Vector2(2.7, 0.675), vach = true, mau_vo = Color(0.72, 0.5, 1.0)},
	# Tháp Thiết Vệ (tools/quai_thap.py): đứng im như đồ tập, người bước vào vùng mới sáng mắt. Hình nhân nhảy lò cò, xoay người quất tay; giáp trống cả hàng cùng đâm một nhịp (`nhip`);
	# Thiết Vệ Giáp hạ người kéo thương nửa giây rồi vút đi đâm thẳng (`lao_toc`, `lao_lau`, `khung` riêng nên nhanh gần gấp đôi bò), vạch báo trước, còn nửa máu thì đâm liền hai mạch (`hai_mach`).
	"hinh_nhan": {anh = "hinh_nhan", cot = 33, so_hang = 1, chan = 35, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 12, 13], danh = [13, 14, 15, 16, 17, 18, 19], trung = 2, dau = 20,
		nga = [21, 22, 23, 24, 25, 26, 27, 28], gia_cay = [29, 30, 31, 32], mau = 600.0, toc = 2.3, sat = 110.0, tam = 1.8, cao = 3.1, bong = 1.2, than = 0.45, xa_nha = 13.0},
	"giap_trong": {anh = "giap_trong", cot = 33, so_hang = 1, chan = 35, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 12], danh = [13, 14, 15, 16, 17, 18, 19], trung = 1, dau = 20,
		nga = [21, 22, 23, 24, 25, 26, 27, 28], gia_cay = [29, 30, 31, 32], mau = 900.0, toc = 2.5, sat = 170.0, tam = 2.3, cao = 3.1, bong = 1.4, bong_dam = 1.2, than = 0.45, xa_nha = 13.0, nhip = true},
	"thiet_ve": {anh = "thiet_ve", cot = 35, so_hang = 1, chan = 61, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], phi = [16, 17], da = [12, 13, 14, 15], danh = [18, 19, 18, 19, 20, 21], trung = 1, dau = 22,
		nga = [23, 24, 25, 26, 27, 28, 29, 30], gia_cay = [31, 32, 33, 34], mau = 9000.0, toc = 3.6, sat = 280.0, tam = 3.4, cao = 5.6, bong = 3.0, bong_dam = 1.3, than = 0.9, xa_nha = 15.0, nang = true, trum = true, lao = true, lay = 0.55, lao_toc = 21.0, lao_lau = 0.48, khung = 0.55, vach = true, vach_co = Vector2(11.0, 1.9), hai_mach = true, hieu = "res://chien_dau/don_thiet_ve.gd", hoi = 90.0},
	# Đầm Độc (tools/quai_dam_doc.py): cóc bị quỷ nhỏ nhập lè lưỡi quất; Thiềm Vương chồm lên đè cả thân xuống; rắn nước mổ nhanh, máu ít.
	# Chiến Trường Cổ (tools/quai_xuong_quy.py): nằm thành đống xương phủ tuyết, người tới gần thì ráp lại đứng dậy; to, chậm, đánh đau.
	"xuong_quy": {anh = "xuong_quy", cot = 32, so_hang = 1, chan = 56, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [14, 15, 16, 17, 18], trung = 1, dau = 19,
		nga = [20, 21, 22, 23, 24, 25, 26, 27], gia_cay = [28, 29, 30, 31], mau = 1100.0, toc = 2.5, sat = 180.0, tam = 2.2, cao = 4.7, bong = 2.0, than = 0.55, xa_nha = 15.0},
	# Kiếm Trủng: Chân Núi (tools/quai_bong_kiem.py): bóng kiếm vàng hóa điên, quỳ chống kiếm, người tới gần thì đứng dậy; tự sáng trong đêm, thua thì tan thành bụi vàng.
	"bong_kiem": {anh = "bong_kiem", cot = 32, so_hang = 1, chan = 56, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [14, 15, 16, 17, 18], trung = 2, dau = 19,
		nga = [20, 21, 22, 23, 24, 25, 26, 27], gia_cay = [28, 29, 30, 31], mau = 800.0, toc = 3.1, sat = 140.0, tam = 2.3, cao = 4.0, bong = 1.5, than = 0.5, xa_nha = 15.0, sang = 0.6},
	# Đảo Đá Cao Nhất (tools/quai_kiem_trung_dinh.py): bốn người thầy cũ, mỗi người một đảo; hạ đủ bốn thì cái bóng mới xuống sân (doi).
	"thay_gay": {anh = "thay_gay", cot = 33, so_hang = 1, chan = 56, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [14, 15, 16, 17, 18, 19], trung = 2, dau = 20,
		nga = [21, 22, 23, 24, 25, 26, 27, 28], gia_cay = [29, 30, 31, 32], mau = 3000.0, toc = 2.7, sat = 250.0, tam = 2.6, cao = 4.9, bong = 1.9, than = 0.6, xa_nha = 12.0, sang = 0.6, nang = true, hoi = 90.0},
	"thay_manh": {anh = "thay_manh", cot = 33, so_hang = 1, chan = 56, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [14, 15, 16, 17, 18, 19], trung = 2, dau = 20,
		nga = [21, 22, 23, 24, 25, 26, 27, 28], gia_cay = [29, 30, 31, 32], mau = 2600.0, toc = 3.5, sat = 190.0, tam = 3.0, cao = 4.9, bong = 1.9, than = 0.6, xa_nha = 12.0, sang = 0.6, nang = true, hoi = 90.0},
	"thay_song": {anh = "thay_song", cot = 33, so_hang = 1, chan = 56, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [14, 15, 16, 17, 18, 19], trung = 2, dau = 20,
		nga = [21, 22, 23, 24, 25, 26, 27, 28], gia_cay = [29, 30, 31, 32], mau = 2800.0, toc = 3.2, sat = 210.0, tam = 2.7, cao = 4.9, bong = 1.9, than = 0.6, xa_nha = 12.0, sang = 0.6, nang = true, hoi = 90.0},
	"thay_lua": {anh = "thay_lua", cot = 33, so_hang = 1, chan = 56, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [14, 15, 16, 17, 18, 19], trung = 2, dau = 20,
		nga = [21, 22, 23, 24, 25, 26, 27, 28], gia_cay = [29, 30, 31, 32], mau = 2600.0, toc = 3.1, sat = 200.0, tam = 3.1, cao = 4.9, bong = 1.9, than = 0.6, xa_nha = 12.0, sang = 0.6, nang = true, hoi = 90.0},
	"trum_bong": {anh = "trum_bong", cot = 33, so_hang = 1, chan = 82, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [14, 15, 16, 17, 18, 19], trung = 2, dau = 20,
		nga = [21, 22, 23, 24, 25, 26, 27, 28], gia_cay = [29, 30, 31, 32], mau = 9800.0, toc = 3.3, sat = 300.0, tam = 3.6, cao = 6.8, bong = 3.0, than = 0.85, xa_nha = 18.0, thuc = 24.0, sang = 0.5, nang = true, trum = true,
		doi = ["thay_gay", "thay_manh", "thay_song", "thay_lua"], loi_ra = "Bốn người thầy đã buông kiếm. Cái bóng bước xuống sân."},
	"thiem_yeu": {anh = "thiem_yeu", cot = 29, so_hang = 1, chan = 28, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13], danh = [14, 15, 16, 17, 18, 19], trung = 1, dau = 20,
		nga = [21, 22, 23, 24, 25, 26, 27, 28], mau = 900.0, toc = 2.4, sat = 150.0, tam = 2.6, cao = 2.4, bong = 1.8, than = 0.6, xa_nha = 12.0},
	"thiem_vuong": {anh = "thiem_vuong", cot = 29, so_hang = 1, chan = 64, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14, 15, 16, 17], danh = [17, 18, 19], trung = 1, dau = 20,
		nga = [21, 22, 23, 24, 25, 26, 27, 28], mau = 4200.0, toc = 1.5, sat = 340.0, tam = 3.4, cao = 5.6, bong = 4.2, than = 1.4, xa_nha = 9.0, nang = true, lay = 1.1},
	"ran_nuoc": {anh = "ran_nuoc", cot = 29, so_hang = 1, chan = 30, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [15, 16, 17, 18, 19], trung = 0, dau = 20,
		nga = [21, 22, 23, 24, 25, 26, 27, 28], mau = 550.0, toc = 3.6, sat = 110.0, tam = 2.4, cao = 2.2, bong = 2.2, than = 0.5, xa_nha = 12.0},
	# Rừng Trúc Xanh (tools/quai_rung_truc.py): rắn trúc mổ nhanh, máu ít; Hầu Yêu đầu đàn chiếm bãi bia, giơ nắm tay lên rồi đập xuống, đau nhất map.
	"ran_truc": {anh = "ran_truc", cot = 29, so_hang = 1, chan = 30, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [15, 16, 17, 18, 19], trung = 0, dau = 20,
		nga = [21, 22, 23, 24, 25, 26, 27, 28], mau = 480.0, toc = 3.4, sat = 100.0, tam = 2.4, cao = 2.2, bong = 2.2, than = 0.5, xa_nha = 13.0},
	"hau_dau_dan": {anh = "hau_dau_dan", cot = 29, so_hang = 1, chan = 66, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [15, 16, 17, 18, 19], trung = 1, dau = 20,
		nga = [21, 22, 23, 24, 25, 26, 27, 28], mau = 1300.0, toc = 3.0, sat = 170.0, tam = 2.6, cao = 5.3, bong = 2.6, than = 0.7, xa_nha = 15.0},
	# Thiên Niên Lâm (tools/quai_thien_nien.py): hươu trắng hiền, uống nước ở ao, bị đánh mới cúi sừng húc lại;
	# yêu mộc rừng cắm rễ một chỗ, đứng im như cây, người vào tầm thì phóng gai gỗ, áp sát thì giáng tay.
	"huou_trang": {anh = "huou_trang", cot = 43, so_hang = 1, chan = 66, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [12, 13, 14, 15, 16, 17, 18, 19], da = [20, 21, 22], danh = [23, 24, 25, 26, 27], trung = 1, dau = 28,
		nga = [29, 30, 31, 32, 33, 34, 35, 36], luc = [37, 38, 39, 40, 41, 42, 41, 40, 39, 40, 41, 42, 41, 38, 37], mau = 950.0, toc = 3.9, sat = 150.0, tam = 2.7, cao = 5.6, bong = 2.4, than = 0.6, xa_nha = 14.0, hien = true},
	"yeu_moc_rung": {anh = "yeu_moc_rung", cot = 33, so_hang = 1, chan = 63, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [14, 15, 16, 17, 18, 19], trung = 1, dau = 20,
		nga = [21, 22, 23, 24, 25, 26, 27, 28], gia_cay = [29, 30, 31, 32], mau = 1200.0, toc = 2.0, sat = 120.0, tam = 2.6, cao = 5.1, bong = 3.4, than = 0.8, xa_nha = 13.0, nang = true, nem = 8.0, thuc = 7.4},
	# Liên Hoa Trạch (tools/quai_lien_hoa.py): cua đồng thu mình như hòn đất, ếch đồng lè lưỡi quất; yêu ngư là cá bị quỷ nhỏ nhập,
	# nấp một chỗ dưới nước sâu, người tới gần thì trồi nửa thân lên phun nước, người đi xa thì lặn (neo = không rời chỗ).
	"cua_dong": {anh = "cua_dong", cot = 33, so_hang = 1, chan = 31, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [14, 15, 16, 17, 18, 19], trung = 1, dau = 20,
		nga = [21, 22, 23, 24, 25, 26, 27, 28], gia_cay = [29, 30, 31, 32], mau = 600.0, toc = 2.3, sat = 90.0, tam = 1.9, cao = 2.8, bong = 1.9, than = 0.6, xa_nha = 13.0},
	"ech_dong": {anh = "ech_dong", cot = 29, so_hang = 1, chan = 28, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13], danh = [14, 15, 16, 17, 18, 19], trung = 1, dau = 20,
		nga = [21, 22, 23, 24, 25, 26, 27, 28], mau = 550.0, toc = 2.8, sat = 90.0, tam = 2.6, cao = 2.4, bong = 1.8, than = 0.6, xa_nha = 12.0},
	"yeu_ngu": {anh = "yeu_ngu", cot = 29, so_hang = 1, chan = 24, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [15, 16, 17, 18, 19], trung = 1, dau = 20,
		nga = [21, 22, 23, 24, 25, 26, 27, 28], mau = 700.0, toc = 1.0, sat = 110.0, tam = 2.0, cao = 2.7, than = 0.5, nang = true, loi = true, neo = true, nem = 8.0, thuc = 7.4, chim = 2.4, dan = "nuoc_phun", mau_vo = Color(0.55, 0.85, 1.0)},
	# Rừng Ngập Mặn (tools/quai_ngap_man.py): cá sấu nằm phơi trên bãi hoặc chìm dưới rạch rình người tới gần rồi lao lên đớp; cua bùn thu mình như hòn đá rêu;
	# bọn buôn lậu: tên cầm đao đánh thua thì bỏ chạy, tên bắn nỏ giữ khoảng cách, người áp sát thì vừa lùi vừa bắn (di_ban).
	"ca_sau": {anh = "ca_sau", cot = 29, so_hang = 1, chan = 28, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14, 15], danh = [15, 16, 18, 18, 19, 19], trung = 1, dau = 20,
		nga = [21, 22, 23, 24, 25, 26, 27, 28], mau = 1300.0, toc = 3.1, sat = 180.0, tam = 3.0, cao = 2.7, bong = 2.6, than = 0.8, xa_nha = 13.0},
	"ca_sau_nuoc": {anh = "ca_sau", cot = 29, so_hang = 1, chan = 28, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14, 15], danh = [15, 16, 18, 18, 19, 19], trung = 1, dau = 20,
		nga = [21, 22, 23, 24, 25, 26, 27, 28], mau = 1300.0, toc = 3.1, sat = 180.0, tam = 3.0, cao = 2.7, bong = 2.6, than = 0.8, xa_nha = 13.0, loi = true, chim = 2.0},
	"cua_bun": {anh = "cua_bun", cot = 33, so_hang = 1, chan = 31, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [14, 15, 16, 17, 18, 19], trung = 1, dau = 20,
		nga = [21, 22, 23, 24, 25, 26, 27, 28], gia_cay = [29, 30, 31, 32], mau = 850.0, toc = 2.5, sat = 130.0, tam = 1.9, cao = 2.8, bong = 1.9, than = 0.6, xa_nha = 13.0},
	"lau_dao": {anh = "lau_dao", cot = 37, so_hang = 1, chan = 34, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [12, 13, 14, 15, 16, 17, 18, 19], da = [20, 21, 22], danh = [23, 24, 25, 26, 27], trung = 1, dau = 28,
		mau = 750.0, toc = 3.7, sat = 140.0, tam = 1.9, cao = 3.3, xa_nha = 15.0, chay_tron = true},
	"lau_no": {anh = "lau_no", cot = 29, so_hang = 1, chan = 30, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 12, 13], danh = [13, 14, 15, 16, 18, 19], trung = 1, dau = 20,
		nga = [21, 22, 23, 24, 25, 26, 27, 28], mau = 600.0, toc = 2.9, sat = 130.0, tam = 0.4, cao = 3.2, than = 0.5, xa_nha = 13.0, nem = 8.5, thay = 8.0, di_ban = 4.2, dan = "ten_no", mau_vo = Color(0.85, 0.65, 0.4)},
	# Ốc đảo Lục Châu (tools/quai_luc_chau.py): linh cẩu đi bầy ba con ra hồ uống nước; rắn hổ cát nằm ven lau; bọn cướp nước cầm đao giữ lều, giàn nho, máng nước; tay cung đứng trên gò bắn xuống, bị áp sát thì lùi. Không con nào sang bờ bắc (chỗ nghỉ).
	"linh_cau": {anh = "linh_cau", cot = 37, so_hang = 1, chan = 31, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [12, 13, 14, 15, 16, 17, 18, 19], da = [20, 21], danh = [21, 22, 23, 24, 25, 26, 27], trung = 2, dau = 28,
		nga = [29, 30, 31, 32, 33, 34, 35, 36], mau = 780.0, toc = 4.2, sat = 130.0, tam = 1.9, cao = 2.6, bong = 1.8, xa_nha = 15.0, kieng = true},
	"ran_ho": {anh = "ran_ho", cot = 29, so_hang = 1, chan = 30, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [15, 16, 17, 18, 19], trung = 0, dau = 20,
		nga = [21, 22, 23, 24, 25, 26, 27, 28], mau = 620.0, toc = 3.5, sat = 130.0, tam = 2.4, cao = 2.2, bong = 2.2, than = 0.5, xa_nha = 12.0, kieng = true},
	"cuop_nuoc": {anh = "cuop_nuoc", cot = 37, so_hang = 1, chan = 34, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [12, 13, 14, 15, 16, 17, 18, 19], da = [20, 21, 22], danh = [23, 24, 25, 26, 27], trung = 1, dau = 28,
		luc = [29, 30, 31, 32, 33, 34, 35, 36], mau = 780.0, toc = 3.7, sat = 140.0, tam = 1.9, cao = 3.3, xa_nha = 15.0, chay_tron = true, kieng = true},
	"cuop_cung": {anh = "cuop_cung", cot = 29, so_hang = 1, chan = 31, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 12, 12], danh = [13, 14, 15, 16, 18, 19], trung = 1, dau = 20,
		nga = [21, 22, 23, 24, 25, 26, 27, 28], mau = 620.0, toc = 2.9, sat = 130.0, tam = 0.4, cao = 3.2, than = 0.5, xa_nha = 13.0, kieng = true, nem = 8.5, thay = 8.0, di_ban = 4.2, dan = "ten_no", mau_vo = Color(0.85, 0.65, 0.4)},
	# Biển Lửa (tools/quai_bien_lua.py): thằn lằn lửa quanh quẩn bên vệt lửa, đớp gần; bọ cạp đỏ; bọ lửa quay đuôi phun tia nóng như bọ phun nước sôi, bị áp sát thì lùi. Không con nào bước lên tầng cao (chỗ nghỉ).
	"than_lan_lua": {anh = "than_lan_lua", cot = 29, so_hang = 1, chan = 31, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [15, 16, 17, 18, 19], trung = 2, dau = 20,
		nga = [21, 22, 23, 24, 25, 26, 27, 28], mau = 900.0, toc = 3.3, sat = 140.0, tam = 2.1, cao = 2.8, bong = 2.2, than = 0.6, xa_nha = 13.0, kieng = true},
	"bo_cap_do": {anh = "bo_cap_do", cot = 29, so_hang = 1, chan = 33, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [14, 15, 16, 17, 18, 19], trung = 1, dau = 20,
		nga = [21, 22, 23, 24, 25, 26, 27, 28], mau = 850.0, toc = 3.0, sat = 150.0, tam = 2.3, cao = 3.4, bong = 2.4, than = 0.65, xa_nha = 13.0, kieng = true},
	"bo_lua": {anh = "bo_lua", cot = 29, so_hang = 1, chan = 31, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [16, 17, 17, 18, 19, 19], trung = 1, dau = 20,
		nga = [21, 22, 23, 24, 25, 26, 27, 28], mau = 600.0, toc = 2.7, sat = 120.0, tam = 0.4, cao = 2.7, bong = 1.9, than = 0.55, xa_nha = 13.0, kieng = true, nem = 8.0, thay = 7.6, di_ban = 4.0, dan = "tia_nong", mau_vo = Color(1.0, 0.6, 0.25)},
	# Băng Hồ (tools/quai_bang_ho.py): gấu tuyết chậm mà dai, giơ vuốt tát mạnh; tinh linh băng bay lơ lửng ném mảnh băng, bị áp sát thì vừa lùi vừa ném;
	# trùm gấu bị quỷ nhập cào băng lấy đà rồi húc như bò hoang, bò tới gần thì tát (một con giữa hồ, gục rồi lâu mới sống lại).
	"gau_tuyet": {anh = "gau_tuyet", cot = 37, so_hang = 1, chan = 44, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [12, 13, 14, 15, 16, 17, 18, 19], da = [20, 21, 22], danh = [22, 23, 24, 25, 26, 27], trung = 2, dau = 28,
		nga = [29, 30, 31, 32, 33, 34, 35, 36], mau = 1350.0, toc = 3.3, sat = 190.0, tam = 2.4, cao = 3.6, bong = 2.4, than = 0.75, xa_nha = 14.0, kieng = true},
	"tinh_linh_bang": {anh = "tinh_linh_bang", cot = 29, so_hang = 1, chan = 38, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [14, 15, 16, 17, 18, 19], trung = 1, dau = 20,
		nga = [21, 22, 23, 24, 25, 26, 27, 28], mau = 580.0, toc = 2.9, sat = 120.0, tam = 0.4, cao = 3.6, bong = 0.9, than = 0.5, xa_nha = 13.0, kieng = true, nem = 8.5, thay = 8.0, di_ban = 4.2, dan = "manh_bang", mau_vo = Color(0.62, 0.9, 1.0)},
	"trum_gau": {anh = "trum_gau", cot = 37, so_hang = 1, chan = 62, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [12, 13, 14, 15, 16, 17, 18, 19], phi = [12, 13, 14, 15, 16, 17, 18, 19], da = [20, 21, 22, 21, 20, 21, 22, 22], danh = [23, 24, 25, 26, 27, 27, 0, 0], trung = 1, dau = 28,
		nga = [29, 30, 31, 32, 33, 34, 35, 36], mau = 6400.0, toc = 3.0, sat = 300.0, tam = 3.2, cao = 4.9, bong = 3.6, than = 1.0, xa_nha = 15.0, kieng = true, nang = true, trum = true, lao = true, lay = 1.0, hoi = 90.0},
	# Tuyết Lĩnh (tools/quai_tuyet_linh.py): chim ưng đậu yên ở chỗ của nó (trên tuyết, trên tổ hay tảng đá: tran.cho_dau), người vào vùng thì cất cánh, bay lượn cách đất (`bay` mét), tới lượt thì vút cao, sà xuống quắp một cái rồi bay vượt qua đầu người.
	"chim_ung": {anh = "chim_ung", cot = 38, so_hang = 1, chan = 34, hang = 0, dung = [0, 1, 2, 3, 4, 5, 6, 7], di = [0, 1, 2, 3, 4, 5, 6, 7], chay = [0, 1, 2, 3, 4, 5, 6, 7], da = [8, 9], danh = [10, 11, 12, 13, 14, 15], trung = 2, dau = 17,
		nga = [18, 19, 20, 21, 22, 23, 24, 25], mau = 720.0, toc = 4.2, sat = 140.0, tam = 3.4, cao = 3.4, bong = 1.3, than = 0.5, xa_nha = 14.0, kieng = true, thay = 14.0, bay = 0.95, dap = [26, 27, 28, 29, 30, 31, 32, 33], yen = [34, 35, 36, 37]},
	# Người trong nhiệm vụ vùng Kim (tools/nv_doi_thu.gd ghép tạm từ hình người có sẵn), chỉ do nhiệm vụ thả ra.
	# co: thu nhỏ hình; ho: hô tên chiêu trước khi đánh; thua: thua thì nói câu này rồi chạy; li: trúng đòn không khựng.
	"nv_cong_tu": {anh = "nv_cong_tu", cot = 21, so_hang = 1, chan = 41, co = 0.68, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [14, 15, 16, 17, 18, 19], trung = 1, dau = 20,
		mau = 1500.0, toc = 3.0, sat = 90.0, tam = 1.9, cao = 3.5, lay = 1.0, ho = ["Kim Long Xuất Hải!", "Kim Quang Vạn Trượng!", "Kim Tiền Mãn Địa!"], thua = "Ta... ta nhường đấy!", chay_tron = true},
	"nv_thien_cuong": {anh = "nv_thien_cuong", cot = 21, so_hang = 1, chan = 41, co = 0.68, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [14, 15, 16, 17, 18, 19], trung = 1, dau = 20,
		mau = 1800.0, toc = 1.5, sat = 120.0, tam = 3.0, cao = 3.6, lay = 0.7, thua = "Khá lắm. Tôi thua.", chay_tron = true},
	"nv_van_kiem": {anh = "nv_van_kiem", cot = 21, so_hang = 1, chan = 41, co = 0.68, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], phi = [15, 16, 17], da = [12, 13, 14], danh = [15, 16, 17, 18, 19], trung = 1, dau = 20,
		mau = 2200.0, toc = 2.6, sat = 120.0, tam = 2.0, cao = 3.5, lao = true, lay = 0.8, ho = ["Kim Quang Nhất Thiểm!"], thua = "Xin nhận thua!", chay_tron = true},
	"nv_ma_cung": {anh = "nv_ma_cung", cot = 21, so_hang = 1, chan = 41, co = 0.68, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [14, 15, 16, 17, 18, 19], trung = 1, dau = 20,
		mau = 650.0, toc = 3.2, sat = 90.0, tam = 2.4, cao = 3.6},
	"nv_thanh_loan": {anh = "nv_thanh_loan", cot = 21, so_hang = 1, chan = 41, co = 0.68, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [14, 15, 16, 17, 18, 19], trung = 1, dau = 20,
		mau = 9999999.0, toc = 3.4, sat = 60.0, tam = 2.3, cao = 3.6, lay = 0.8},
	"nv_dong_vu": {anh = "nv_dong_vu", cot = 21, so_hang = 1, chan = 41, co = 0.68, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [14, 15, 16, 17, 18, 19], trung = 1, dau = 20,
		mau = 9999999.0, toc = 2.5, sat = 230.0, tam = 2.6, cao = 3.7, lay = 0.8, nang = true, li = true},
	# Vùng Hỏa. quy: thua thì quỳ gối tại chỗ, không tan (việc của nhiệm vụ tự cất đi).
	"nv_dau_si": {anh = "nv_dau_si", cot = 22, so_hang = 1, chan = 41, co = 0.68, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [14, 15, 16, 17, 18, 19], trung = 1, dau = 20,
		mau = 1600.0, toc = 2.9, sat = 100.0, tam = 2.0, cao = 3.5, lay = 0.75, thua = "Thôi, ta nhận thua!", chay_tron = true},
	"nv_de_tu_dao": {anh = "nv_de_tu_dao", cot = 22, so_hang = 1, chan = 41, co = 0.68, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [14, 15, 16, 17, 18, 19], trung = 1, dau = 20,
		mau = 1900.0, toc = 3.0, sat = 120.0, tam = 2.1, cao = 3.4, lay = 0.7, ho = ["Phượng Hoàng Trảm!", "Coi chừng lửa!"], thua = "Đa tạ chỉ giáo!", chay_tron = true},
	"nv_dau_si_gia": {anh = "nv_dau_si_gia", cot = 22, so_hang = 1, chan = 41, co = 0.68, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [14, 15, 16, 17, 18, 19], trung = 1, dau = 20,
		mau = 2300.0, toc = 2.3, sat = 150.0, tam = 2.2, cao = 3.6, lay = 0.8, nang = true, quy = 21},
	"nv_chin_muoi_chin": {anh = "nv_chin_muoi_chin", cot = 22, so_hang = 1, chan = 41, co = 0.68, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [14, 15, 16, 17, 18, 19], trung = 1, dau = 20,
		mau = 9999999.0, toc = 3.6, sat = 420.0, tam = 2.9, cao = 3.7, lay = 0.6, nang = true, li = true},
	# Người trong nhiệm vụ các vùng Hỏa, Mộc, Thủy, Thổ (tools/nv_doi_thu.gd). Bốn người cầm cung, tiêu, trượng, đàn thì đánh từ xa như tay nỏ.
	"nv_tieu": {anh = "nv_tieu", cot = 22, so_hang = 1, chan = 41, co = 0.68, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [14, 15, 16, 17, 18, 19], trung = 1, dau = 20,
		mau = 1500.0, toc = 3.2, sat = 95.0, tam = 0.4, cao = 3.5, lay = 0.7, nem = 9.0, thay = 9.0, di_ban = 4.0, dan = "tieu_bay", mau_vo = Color(1.0, 0.6, 0.3), ho = ["Coi chừng tiêu!"], thua = "Ném hết tiêu rồi. Ta thua!", chay_tron = true},
	"nv_con": {anh = "nv_con", cot = 22, so_hang = 1, chan = 41, co = 0.68, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [14, 15, 16, 17, 18, 19], trung = 1, dau = 20,
		mau = 1600.0, toc = 2.9, sat = 100.0, tam = 2.3, cao = 3.5, lay = 0.7, thua = "Đau quá, ta nhận thua!", chay_tron = true},
	"nv_cung": {anh = "nv_cung", cot = 22, so_hang = 1, chan = 41, co = 0.68, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [14, 15, 16, 17, 18, 19], trung = 1, dau = 20,
		mau = 1400.0, toc = 3.1, sat = 100.0, tam = 0.4, cao = 3.5, lay = 0.8, nem = 9.5, thay = 9.5, di_ban = 4.4, dan = "ten_no", mau_vo = Color(0.7, 0.95, 0.5), ho = ["Trúng này!"], thua = "Bắn không lại rồi. Ta thua!", chay_tron = true},
	"nv_truong": {anh = "nv_truong", cot = 22, so_hang = 1, chan = 41, co = 0.68, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [14, 15, 16, 17, 18, 19], trung = 1, dau = 20,
		mau = 1700.0, toc = 2.6, sat = 105.0, tam = 0.4, cao = 3.6, lay = 0.8, nem = 8.5, thay = 9.0, di_ban = 3.6, dan = "nuoc_phun", mau_vo = Color(0.6, 0.85, 1.0), ho = ["Nước lên!"], thua = "Ta thua tâm phục.", chay_tron = true},
	"nv_quat": {anh = "nv_quat", cot = 22, so_hang = 1, chan = 41, co = 0.68, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [14, 15, 16, 17, 18, 19], trung = 1, dau = 20,
		mau = 1500.0, toc = 3.6, sat = 95.0, tam = 1.9, cao = 3.5, lay = 0.6, ho = ["Gió này!", "Xoay!"], thua = "Hay thật. Ta thua!", chay_tron = true},
	"nv_riu": {anh = "nv_riu", cot = 22, so_hang = 1, chan = 41, co = 0.68, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [14, 15, 16, 17, 18, 19], trung = 1, dau = 20,
		mau = 2100.0, toc = 2.4, sat = 140.0, tam = 2.1, cao = 3.5, lay = 0.85, nang = true, ho = ["Đỡ này!"], thua = "Ngươi khỏe thật. Ta thua!", chay_tron = true},
	"nv_dan": {anh = "nv_dan", cot = 22, so_hang = 1, chan = 41, co = 0.68, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [14, 15, 16, 17, 18, 19], trung = 1, dau = 20,
		mau = 1400.0, toc = 2.7, sat = 95.0, tam = 0.4, cao = 3.6, lay = 0.8, nem = 9.0, thay = 9.0, di_ban = 4.2, dan = "song_dan_nho", mau_vo = Color(1.0, 0.85, 0.5), ho = ["Nghe cho kỹ!"], thua = "Đứt dây rồi. Ta thua!", chay_tron = true},
	"nv_on_hanh": {anh = "nv_on_hanh", cot = 22, so_hang = 1, chan = 41, co = 0.68, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [14, 15, 16, 17, 18, 19], trung = 1, dau = 20,
		mau = 9999999.0, toc = 3.0, sat = 320.0, tam = 2.6, cao = 3.7, lay = 0.75, nang = true, li = true},
	"nv_thuy_ma": {anh = "nv_thuy_ma", cot = 22, so_hang = 1, chan = 41, co = 0.68, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [14, 15, 16, 17, 18, 19], trung = 1, dau = 20,
		mau = 9999999.0, toc = 2.9, sat = 320.0, tam = 2.7, cao = 3.7, lay = 0.8, nang = true, li = true},
	"nv_trinh_khue": {anh = "nv_trinh_khue", cot = 22, so_hang = 1, chan = 41, co = 0.68, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [14, 15, 16, 17, 18, 19], trung = 1, dau = 20,
		mau = 9999999.0, toc = 2.6, sat = 320.0, tam = 2.5, cao = 3.7, lay = 0.85, nang = true, li = true},
	# Vách Dây Leo (tools/quai_vach_day_leo.py): thằn lằn vỏ cây bám vách leo lên, người tới gần thì phóc qua mép vực.
	"moc_tich": {anh = "moc_tich", cot = 29, so_hang = 1, chan = 35, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14, 15], danh = [15, 16, 17, 18, 19], trung = 1, dau = 20,
		nga = [21, 22, 23, 24, 25, 26, 27, 28], mau = 950.0, toc = 3.5, sat = 150.0, tam = 2.3, cao = 3.5, bong = 2.3, than = 0.65, xa_nha = 15.0, chui = true},
}
const CHAY_TRON := 2.6   # cướp thua chạy bấy nhiêu giây rồi khuất trong bụi cát
const THAY := 6.5      # khoảng cách phát hiện
const BO := 11.0       # xa quá thì thôi đuổi
const THAY_VUNG := 9.5 # quái có vùng: người đã vào vùng và cách chừng này thì lao ra
const KHOA_VACH := 0.24 # lính ném lao: bấy nhiêu giây trước lúc ném thì thôi ngắm theo người, bước sang ngang là tránh được
const DAI_VACH := 8.0
const NHIP_DAM := 2.3    # giáp trống: cả hàng cứ bấy nhiêu giây đâm một lần, cùng lúc
const LAY_DA := 0.55   # thời gian giơ tay trước khi đánh
const CUA_NE := 0.35   # chớp đỏ bấy nhiêu giây cuối, lướt lúc này là né hoàn hảo

const LAO_XA := 8.2     # bò hoang: người trong khoảng này thì lấy đà húc
const LAO_TOC := 11.5
const LAO_LAU := 0.88   # lao thẳng bấy nhiêu giây rồi khựng lại

const VO_LAU := 0.40    # hổ: từ lúc rời đất tới lúc đáp xuống người
const VO_CAO := 1.15
const VO_TRUNG := 1.35  # đáp xuống cách người trong khoảng này thì trúng

const SA_LAU := 0.24    # chim ưng: sà từ trên cao xuống tới người mất bấy nhiêu giây
const DAP_LAU := 0.8   # chim đáp xuống gập cánh xong mất bấy nhiêu giây (cất cánh nhanh hơn)
const SA_TOI := 1.7     # quắp tới trong khoảng này

const GAN_CAY := 5.6    # yêu mộc giả cây khô: người tới gần chừng này thì tỉnh dậy
const HIEN := 9.5       # quỷ nhỏ nằm dưới khe nứt, người tới gần chừng này thì nhảy lên

const LOI := 7.0        # kỳ nhông nấp dưới nước, người tới gần chừng này thì trồi lên
const CHIM := 2.6       # lúc nấp thì chìm sâu chừng này

const DON_MOI_LUOT := 2 # áp sát đánh bấy nhiêu đòn thì lùi ra nhường con khác

const VUOT_XA := 6.5     # bị khe nứt, tảng đá... chắn thì nhảy qua được xa nhất chừng này
const VUOT_CHO := 0.35   # bị chắn bấy nhiêu giây thì mới nhảy
const VUOT_LAY := 0.2    # nhún người trước khi nhảy

enum { DAO, DUOI, DANH, DAU, CHET, BAY, VUOT, NAP, NHAY, TINH, NGU }

var loai := "ma"
var tran: Node3D
var nguoi: CharacterBody3D
var so: Dictionary
var mau := 1.0
var trang_thai := DAO
var dong_ho := 0.0
var nhip := 0.0
var nghi := 0.0
var nha := Vector3.ZERO
var vung := PackedFloat32Array()   # vùng của nó (x, z, bán kính x, bán kính z, góc nghiêng độ): người ở trong thì đánh, ra khỏi thì thôi. Để trống = không có vùng, đuổi như cũ
var dang_ve := false    # người vừa ra khỏi vùng: chạy về chỗ cũ, về tới nơi thì hồi đầy máu
var ap := false             # đang tới lượt áp sát đánh; không thì đứng vòng ngoài chờ
var ap_lau := 0.0           # tới lượt bấy lâu rồi mà chưa ra được đòn
var ap_don := 0             # lượt này đã ra mấy đòn
var doi_luot := 0.0         # vừa nhường xong, còn phải chờ bao lâu
var cho_vay := Vector3.INF  # chỗ đứng của riêng nó quanh người; INF = đang có một mình, cứ đi thẳng tới
var cho_vay_r := 0.0        # chỗ ấy cách người bao xa
var cho_lai := 0.0          # bao lâu nữa thì chọn lại chỗ
var dung_yen := false
var het_cho := false        # tới lượt mà quanh người chật quá: đang xếp hàng, con nào đánh xong thì nhường
var dich := Vector3.ZERO
var day := Vector3.ZERO
var van := Vector3.ZERO
var dung := 0.0
var huong_lao := Vector3.RIGHT
var mach_hai := false
var hieu: Node3D                 # hiệu ứng đòn riêng của trùm (loài có `hieu`)
var vach_dat: MeshInstance3D      # vạch báo trước đường lao (lính Hắc Vực)
var hat_sung := -1.0    # bò hoang: đã trúng (hoặc hết đà), đang hất sừng / khựng lại được bao lâu; âm = đang lao
var so_vong := 0.0      # đứng ngoài vòng kiêng được bao lâu
var huong_tron := Vector3.RIGHT
var treo := 0.0       # bị nhốt trong bong bóng nước, lơ lửng ở độ cao cao_treo
var cao_treo := 0.0
var cham := 0.0        # bị làm chậm (lốc băng Thủy quạt)
var troi := 0.0       # bị dây leo trói chân: đứng yên, không đánh được
var moi := Vector3.ZERO    # chỗ mồi nhử (tượng nước chiêu 3 trượng nữ): đuổi và đánh chỗ này thay vì nhân vật
var moi_giay := 0.0
# Hiệu ứng kéo dài (chiêu mới, xem mục "hiệu ứng kéo dài" bên dưới)
const CHAY_TANG := 5       # cháy chồng tối đa mấy tầng
const CHAY_LAU := 5.0      # mỗi lần thêm tầng thì cháy lại từ đầu bấy lâu
const NGAM_NHIP := 0.5     # cháy, độc: bấy lâu mất máu một lần
var chay_tang := 0
var chay_giay := 0.0
var chay_sat := 0.0        # mỗi tầng, mỗi nhịp mất bao nhiêu máu
var doc_giay := 0.0
var doc_sat := 0.0
var ngam_nhip := 0.0
var loang := 0.0           # đang đi loạng choạng: không đuổi, không đánh
var loang_goc := 0.0
var khieu := 0.0           # đang bị khiêu khích: bỏ hết mà lao vào người, đánh nhẹ tay hơn
var lua: Sprite3D          # ngọn lửa trên người lúc đang cháy
var chu_tang: Label3D      # số tầng cháy
var thu := 1.0         # đang bị mang mà bị thu nhỏ lại (hút vào thành ảo ảnh chiêu 3 phi tiêu nữ): 1 = cỡ thường, dưới 0.3 thì khuất hẳn
var mang := 0.0        # đang bị chiêu mang đi (gió cuốn, đứng trên thuyền nước): chỗ đứng do chiêu đặt từng nhịp
var mang_cho := Vector3.ZERO
var mang_cao := 0.0
var mang_goc := 0.0
var mang_dau := true
# Dáng trúng đòn thêm (quai_pu.png, 18 cột): tên -> [cột đầu, số khung]
const DANG := {"cung": [0, 2], "sung": [2, 3], "guc": [5, 5], "lim": [10, 3], "ngu": [13, 5]}
const DAY_LEN := 0.35      # đang nằm mà hết giờ thì gượng dậy bấy lâu
var pu_giay := 0.0         # còn giữ dáng bao lâu: đứng yên, không đánh được
var pu_khung := 0
var pu_dau := 0
var pu_day := false        # hết giờ thì gượng dậy (chiêu thả ra hẳn)
var pu_tinh := false       # trúng đòn là tỉnh ngay (đang ngủ)
var pu_lac := 0.0          # nghiêng ngả sang bên (m)
var anh_thuong: Texture2D
var khoi_thuong: Texture2D
var cao_nhay := 0.0
var cao := 0.0        # đang bị hất cao bao nhiêu
var vy := 0.0
var vo_tu := Vector3.ZERO        # hổ: nhún từ đâu, vồ tới đâu
var vo_toi := Vector3.ZERO
var re_dat: Node3D             # rễ tinh rễ thông vừa cho đâm lên
var do_bay := 0.0     # chim đang lượn cách đất bao nhiêu (loài có `bay`), không tính là bị hất lên
var dau_t := 0.0       # chim đang đậu: 0 là còn bay, DAP_LAU là đã gập cánh đậu yên
var dau_o := 0.0       # chỗ đậu cao hơn mặt đất bao nhiêu (tổ, tảng đá)
var lach := 0.0        # đang lách sang bên tránh đồng bọn đi ngược chiều
var cho_bay := 0.0     # đã thấy người được bao lâu mà chưa cất cánh
var cat_canh := false
var ngoai := 2.0       # còn bao lâu nữa thì ngoái đầu; âm là đang ngoái
var sa_tu := 0.0       # lúc bắt đầu bổ nhào thì đang ở độ cao nào
var huong_sa := Vector3.RIGHT
var toc_sa := 0.0
var co_goc := Vector3.ONE
var da_danh := false
var khe := Vector3.ZERO     # chỗ chui lên (loài có `chui`)
var dap := Vector3.ZERO     # chỗ đáp xuống sau khi nhảy khỏi khe
var ket := 0.0              # bị vật cản chắn đường được bao lâu
var vuot_tu := Vector3.ZERO # cú nhảy qua vật cản: từ đâu, tới đâu, lâu bao nhiêu giây, xong thì làm gì tiếp
var vuot_toi := Vector3.ZERO
var vuot_lau := 0.6
var vuot_xong := DUOI
var lo_nhay := false        # đang bay trên khe (bị đánh văng giữa chừng thì còn trôi về bờ), chưa chạm tường
var tho := 0.0              # đếm bước chân, đi nhanh thì khung chạy nhanh
var hinh: Sprite3D
var vl: ShaderMaterial
var thanh: Sprite3D
var thanh_mau: Sprite3D
var bong: MeshInstance3D


func _ready() -> void:
	so = LOAI[loai]
	mau = so.mau
	nha = position
	dich = position
	nhip = randf() * 5.0
	motion_mode = CharacterBody3D.MOTION_MODE_FLOATING
	collision_layer = 4
	collision_mask = 1 | 4
	add_to_group("quai")
	var vc := CollisionShape3D.new()
	var h := CapsuleShape3D.new()
	h.radius = so.get("than", 0.4)
	h.height = maxf(1.6, h.radius * 2.0 + 0.4)
	vc.shape = h
	vc.position.y = 0.85
	add_child(vc)
	hinh = DUNG_HINH.tao(so.get("anh", "quai"), so.get("cot", 12), so.get("so_hang", 3), true)
	hinh.scale *= float(so.get("co", 1.0))
	hinh.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	add_child(hinh)
	vl = hinh.material_override
	co_goc = hinh.scale
	anh_thuong = hinh.texture
	khoi_thuong = vl.get_shader_parameter("khoi")
	if so.has("sang"):
		vl.set_shader_parameter("phat", so.sang)
	bong = nguoi.get_node("BongChan").duplicate()
	bong.scale.x *= so.get("bong", 1.0)
	if so.has("bong_dam"):      # bóng đậm, rõ mép: chân bám đất, không trông lơ lửng
		bong.material_override = _chat_bong_dam()
		bong.scale.z *= so.bong_dam
		bong.position = Vector3(0, so.get("bong_cao", 0.02), -0.28)      # bong_cao: lội ruộng nước thì bóng nằm trên mặt nước
	add_child(bong)
	if so.has("hieu"):
		hieu = load(so.hieu).new()
		hieu.chu = self
		hieu.tran = tran
		add_child(hieu)
	thanh = _tao_thanh(Color(0.08, 0.05, 0.08), 26, 4, 0)
	thanh_mau = _tao_thanh(Color(0.9, 0.2, 0.2), 24, 2, 1)
	_ve_thanh()
	position.y = MatCao.cao_tai(position.x, position.z)
	do_bay = so.get("bay", 0.0)
	if so.has("dap"):                          # chim: vào map (hay mọc lại) là đang đậu sẵn ở chỗ của nó
		dau_o = tran.cao_cho_dau(position)
		dau_t = DAP_LAU
		do_bay = dau_o
		ngoai = randf_range(0.5, 6.0)
		_nhin(-1.0 if randf() < 0.5 else 1.0)
	hinh.position.y = 0.0975 + int(so.chan if so.has("chan") else 28) * 0.04375 + do_bay
	if so.has("neo"):                          # phần còn dưới mặt nước thì nước che, chỉ thấy nửa thân trên
		vl.set_shader_parameter("cat", Vector4(0, 1, 0, preload("res://canh/mat_bien.gd").muc - 0.05))
		vl.set_shader_parameter("rang", Vector2(0, 0.10))
	if so.has("chui") or so.has("loi"):
		_nap()
	elif so.has("gia_cay"):
		_gia_cay()
		var g := nguoi.position - position
		hinh.visible = g.length() > BO + 2.0 or tran.moi_vao   # mọc lại thì đợi người đi khuất mới hiện
		bong.visible = hinh.visible


## Điểm p cách tâm vùng mấy phần: dưới 1 là còn trong vùng (không có vùng thì luôn là 0).
func _do_vung(p: Vector3) -> float:
	if vung.is_empty():
		return 0.0
	return (Vector2(p.x - vung[0], p.z - vung[1]).rotated(-deg_to_rad(vung[4])) / Vector2(vung[2], vung[3])).length()


## Người đang ở trong vùng của nó.
func _nguoi_trong_vung() -> bool:
	return _do_vung(nguoi.position) <= 1.0


## Nên để ý tới người chưa: phải bước hẳn vào vùng, đứng ngay mép thì chưa.
func _nguoi_vao_vung() -> bool:
	return _do_vung(nguoi.position) < 0.95


## Người đứng hẳn ngoài vùng (quá mép chừng 1,5 bước).
func _nguoi_ngoai_xa() -> bool:
	return not vung.is_empty() and _do_vung(nguoi.position) > 1.0 + 1.5 / minf(vung[2], vung[3])


## Con đang nấp (giả đá, giả cây, dưới nước, dưới cát): người tới gần chừng này thì dậy. Có vùng thì nhạy hơn, vì đã vào vùng tức là muốn đánh.
func _tam_thuc(goc: float) -> float:
	return float(so.get("thuc", goc)) * (1.0 if vung.is_empty() else 1.4)


## Thôi đánh, về chỗ cũ.
func _ve_cho() -> void:
	dich = nha
	dang_ve = not vung.is_empty()
	_doi(DAO)


## Nằm chờ dưới khe nứt: không thấy, không đánh trúng được.
func _nap() -> void:
	khe = position
	trang_thai = NAP
	hinh.visible = false
	bong.visible = false
	collision_layer = 0
	collision_mask = 0


## Đứng im như một cái cây khô: vẫn chắn đường, nhưng chưa phải là quái.
func _gia_cay() -> void:
	trang_thai = NAP
	dong_ho = 0.0
	velocity = Vector3.ZERO
	van = Vector3.ZERO
	hinh.frame = so.gia_cay[0]
	hinh.position.y = 0.0975 + int(so.chan) * 0.04375
	_ve_thanh()


func _cho_gia_cay(delta: float) -> void:
	var g := nguoi.position - position
	g.y = 0.0
	if not hinh.visible:
		hinh.visible = g.length() > BO + 2.0
		bong.visible = hinh.visible
		return
	if g.length() < _tam_thuc(GAN_CAY) and nguoi.mau > 0.0 and _nguoi_vao_vung():
		dong_ho += delta
		if dong_ho > 0.12 + fposmod(nha.x * 0.37 + nha.z * 0.61, 0.5):
			_nhin(g.x)
			_doi(TINH)
			tran.bui(position)


## Tỉnh dậy: hốc mắt mở ra, sáng tím, rút rễ khỏi tro. Ngủ lại thì chạy ngược.
func _tinh_ngu() -> void:
	var ds: Array = so.gia_cay
	var i := int(dong_ho / 0.17)
	if trang_thai == TINH:
		hinh.position.x = 0.05 if int(dong_ho * 40.0) % 2 == 0 else -0.05
		hinh.frame = ds[mini(i, ds.size() - 1)] if i < ds.size() else so.dung[0]
		if dong_ho > 0.95:
			hinh.position.x = 0.0
			tran.hien_so(position + Vector3(0, so.cao - 2.0, 0), "!", Color(0.85, 0.55, 1.0), 1.6)
			tran.rung(0.22 if so.has("nang") else 0.1)
			tran.bui(position)
			_doi(DUOI)
	else:
		hinh.frame = ds[maxi(ds.size() - 1 - i, 0)]
		if i >= ds.size():
			mau = so.mau
			_gia_cay()


func _nhay_len(ra: Vector3) -> void:
	ra.y = 0.0
	for i in 8:                                # chỗ đáp phải còn trong vùng
		dap = tran._cho_trong(khe + ra.normalized().rotated(Vector3.UP, randf_range(-0.9, 0.9) * (1.0 + i * 0.5)) * randf_range(2.2, 3.4))
		if _do_vung(dap) < 0.95:
			break
	dap.y = MatCao.cao_tai(dap.x, dap.z)
	nha = dap
	dich = dap
	hinh.visible = true
	hinh.flip_h = dap.x < khe.x
	vl.set_shader_parameter("lat", -1.0 if hinh.flip_h else 1.0)
	_doi(NHAY)
	_dang_nhay(0.0)                            # đặt sẵn khung hình và độ sâu, không thì khung đầu hiện nhầm hình loài khác chung tờ
	reset_physics_interpolation()
	hinh.reset_physics_interpolation()


## Quãng nhảy khỏi khe: vọt lên từ dưới đất theo đường cong rồi đáp xuống tuyết.
func _dang_nhay(delta: float) -> void:
	dong_ho += delta
	var t := clampf(dong_ho / 0.62, 0.0, 1.0)
	position = khe.lerp(dap, smoothstep(0.15, 1.0, t))
	cao = lerpf(-2.4, 0.0, t) + sin(t * PI) * 2.3
	vl.set_shader_parameter("cat", Vector4(0, 1, 0, 0.02) if t < 0.5 else Vector4.ZERO)
	bong.visible = t > 0.35
	hinh.frame = so.hang * int(so.cot) + int((so.chay if t < 0.8 else so.dung)[int(t * 7.9) % 4])
	hinh.position.y = 0.0975 + int(so.chan) * 0.04375 + cao
	if t >= 1.0:
		cao = 0.0
		collision_layer = 4
		collision_mask = 1 | 4
		tran.bui(position)
		_doi(DAO)


## Trồi lên khỏi mặt nước tại chỗ, hoặc lặn xuống trở lại; mặt nước đục che phần còn chìm.
func _troi_len(delta: float) -> void:
	dong_ho += delta
	var t := clampf(dong_ho / 0.85, 0.0, 1.0)
	var u := t if trang_thai == NHAY else 1.0 - t
	var chim: float = so.get("chim", CHIM)
	position.y = MatCao.cao_tai(position.x, position.z)
	cao = -chim * (1.0 - smoothstep(0.0, 1.0, u))
	hinh.visible = u > 0.02
	bong.visible = false
	hinh.frame = so.hang * int(so.cot) + int(so.di[int(dong_ho * 9.0) % so.di.size()])
	hinh.position.y = 0.0975 + int(so.chan) * 0.04375 + cao
	var truoc := int((dong_ho - delta) / 0.2)
	if int(dong_ho / 0.2) != truoc:
		_toe_nuoc(0.5 + 0.5 * u)
	if t < 1.0:
		return
	if trang_thai == NHAY:
		cao = 0.0
		bong.visible = not so.has("neo")
		collision_layer = 4
		collision_mask = 1 | 4
		tran.hien_so(position + Vector3(0, so.cao - 2.0, 0), "!", Color(1.0, 0.5, 0.45), 1.6)
		_doi(DUOI)
	else:
		mau = so.mau
		position = khe
		cao = 0.0
		_ve_thanh()
		_doi(NAP)
		_nap()


func _toe_nuoc(manh: float) -> void:
	if so.has("vui"):                       # vùi dưới cát thì tung bụi, không phải nước
		tran.bui(position + Vector3(randf_range(-0.9, 0.9), 0, 0.15), Color(0.95, 0.76, 0.49), 0.95)
		return
	var l := tran.get_parent().get_node_or_null("LoiNuoc")
	if l:
		l.nuoc_tai(position, manh)


func _tao_thanh(mau_sac: Color, w: int, h: int, uu_tien: int) -> Sprite3D:
	var s := Sprite3D.new()
	var im := Image.create(w, h, false, Image.FORMAT_RGBA8)
	im.fill(mau_sac)
	s.texture = ImageTexture.create_from_image(im)
	s.pixel_size = 0.0416667
	s.centered = false
	s.offset = Vector2(-w / 2.0, -h / 2.0)
	s.region_enabled = true
	s.region_rect = Rect2(0, 0, w, h)
	s.render_priority = uu_tien
	s.position = Vector3(0, so.cao, 0.02 * uu_tien)
	s.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	add_child(s)
	return s


func _ve_thanh() -> void:
	var hien: bool = mau < so.mau and con_song()
	thanh.visible = hien
	thanh_mau.visible = hien
	thanh_mau.region_rect.size.x = maxf(1.0, roundf(24.0 * mau / so.mau))


func con_song() -> bool:
	return trang_thai != CHET and trang_thai < NAP


var san_cu := 0.0      # mặt sàn đã báo cho hình


func _physics_process(delta: float) -> void:
	if position.y != san_cu:
		san_cu = position.y
		DUNG_HINH.nen(self, san_cu)
	if vach_dat and (trang_thai != DANH or mang > 0.0 or pu_giay > 0.0):      # bị cắt ngang lúc đang ngắm (bị cuốn, trói, loạng choạng): tắt vạch báo
		vach_dat.visible = false
	if chay_giay > 0.0 or doc_giay > 0.0 or loang > 0.0 or khieu > 0.0:
		_hieu_ung_dai(delta)
	if mang > 0.0:
		_bi_mang(delta)
		return
	if lo_nhay and (trang_thai != VUOT or pu_giay > 0.0):
		_ve_bo(delta)
	if pu_giay > 0.0:
		_giu_dang(delta)
		return
	if dung > 0.0:
		dung -= delta
		hinh.position.x = 0.06 if int(dung * 60.0) % 2 == 0 else -0.06
		return
	hinh.position.x = 0.0
	if trang_thai == NAP and so.has("gia_cay"):
		_cho_gia_cay(delta)
		return
	if so.has("loi") and (trang_thai == NHAY or trang_thai == NGU):
		_troi_len(delta)
		return
	if trang_thai == TINH or trang_thai == NGU:
		dong_ho += delta
		_tinh_ngu()
		return
	if trang_thai == NAP:
		var g := nguoi.position - position
		g.y = 0.0
		if g.length() < (_tam_thuc(LOI) if so.has("loi") else HIEN) and nguoi.mau > 0.0 and _nguoi_vao_vung() and get_tree().paused == false:
			dong_ho += delta
			if dong_ho > 0.15 + fposmod(khe.x * 0.37 + khe.z * 0.61, 0.8):   # mỗi con chui lên lệch nhau một chút
				if so.has("loi"):
					_nhin(g.x)
					_doi(NHAY)
				else:
					_nhay_len(g)
		return
	if trang_thai == NHAY:
		_dang_nhay(delta)
		return
	if troi > 0.0 and cao <= 0.0:
		troi -= delta
		if so.has("bay"):                      # chân bị dây leo kéo xuống sát đất
			do_bay = move_toward(do_bay, 0.15, 3.0 * delta)
			hinh.position.y = 0.0975 + int(so.chan) * 0.04375 + do_bay
			thanh.position.y = so.cao + do_bay
			thanh_mau.position.y = so.cao + do_bay
		velocity = Vector3.ZERO
		day = Vector3.ZERO
		return
	var that: float = tran.nhip_quai()  # bị né hoàn hảo thì chậm lại
	if cham > 0.0:
		cham -= delta
		that *= 0.4
		vl.set_shader_parameter("bong", 0.45 if cham > 0.0 else 0.0)
	delta *= that
	if loang > 0.0 and trang_thai in [DAO, DUOI, DANH]:
		_di_loang(delta)
		return
	dong_ho += delta
	nhip += delta
	nghi -= delta
	day = day.move_toward(Vector3.ZERO, 35.0 * delta)
	moi_giay -= delta
	var v := (moi if moi_giay > 0.0 else nguoi.position) - position
	v.y = 0.0
	var xa := v.length()
	var khung: int = so.dung[int(nhip * 5.0) % so.dung.size()]
	tho += delta * maxf(van.length(), 0.4)
	var nhay := 0.0
	velocity = Vector3.ZERO
	match trang_thai:
		VUOT:
			khung = _dang_vuot()
		DAO:
			var toi := dich - position
			toi.y = 0.0
			var thay := _thay_nguoi(xa)
			if dang_ve and (toi.length() <= 0.3 or (toi.length() < 1.6 and _dung_ban(toi)) or dong_ho > 14.0 or so.has("neo")):    # về tới nơi: hồi đầy máu
				dang_ve = false
				dong_ho = 0.0
				mau = so.mau
				_het_hieu_ung()
				_ve_thanh()
			if toi.length() > 0.3 and dong_ho < (14.0 if dang_ve or so.has("gia_cay") or so.has("loi") else 5.0):
				if _dung_ban(toi):
					lach = 0.35
				lach -= delta
				velocity = tran.huong_vong(position, toi).rotated(Vector3.UP, 1.1 if lach > 0.0 else 0.0) * so.toc * (0.9 if dang_ve else 0.5)
				_nhin(toi.x)
				dau_t = 0.0
				if dang_ve and so.has("chay"):
					khung = so.chay[int(tho * 3.4) % so.chay.size()]
				elif so.has("di"):
					khung = so.di[int(tho * 5.4) % so.di.size()]
				else:
					nhay = 0.12
			elif so.has("dap"):
				khung = _dau_yen(delta, thay)
			elif so.has("gia_cay"):                     # về tới chỗ cũ thì đứng im lại
				if dong_ho > 0.8 and (xa > _tam_thuc(GAN_CAY) + 1.0 or not _nguoi_trong_vung()):
					_doi(NGU)
			elif so.has("loi"):                         # về tới lạch thì lặn xuống nấp lại
				if dong_ho > 0.8 and (xa > _tam_thuc(LOI) + 1.0 or not _nguoi_trong_vung()):
					collision_layer = 0
					_doi(NGU)
			elif so.has("luc") and dong_ho < 0.0:        # cúi lục đồ trong lúc rảnh
				var i := int(fposmod(nhip, 2.6) * 6.0)
				if i < so.luc.size():
					khung = so.luc[i]
					_nhin(tran.cho_luc.x - position.x)
			elif dong_ho > 2.0 and not so.has("neo"):
				var goc := randf() * TAU
				dich = nha + Vector3(cos(goc), 0, sin(goc)) * randf_range(0.5, 2.5)
				if _do_vung(dich) > 0.95:
					dich = nha
				dong_ho = randf_range(-2.0, 0.0)
				if so.has("luc"):
					dich = nha + (dich - nha) * 0.4
					dong_ho = -4.6
			if thay and dau_t <= 0.0:
				dang_ve = false
				tran.hien_so(position + Vector3(0, so.cao - 2.0 + do_bay, 0), "!", Color(1.0, 0.85, 0.2), 1.4)
				_doi(DUOI)
		DUOI:
			_nhin(v.x)
			var dong: bool = tran.bon_danh().size() > 1 and not so.has("trum")      # có đồng bọn đánh cùng thì tản ra vây quanh
			if not dong:
				cho_vay = Vector3.INF
			if so.has("kieng") and tran.trong_vong(nguoi.position):      # người đã vào vòng cháy: đứng ngoài gườm một lúc rồi bỏ về
				if tran.trong_vong(position, 1.16):
					van = Vector3.ZERO
					so_vong += delta
				else:
					velocity = v.normalized() * so.toc
					khung = so.chay[int(tho * 3.4) % so.chay.size()]
				if so_vong > 2.2:
					so_vong = 0.0
					tran.hien_so(position + Vector3(0, so.cao - 2.0, 0), "...", Color(0.95, 0.9, 0.8), 1.4)
					_ve_cho()
			elif nguoi.mau <= 0.0 or not _nguoi_trong_vung():      # người ra khỏi vùng thì thôi, không đuổi theo
				_ve_cho()
			elif vung.is_empty() and (xa > BO or (so.has("xa_nha") and position.distance_to(nha) > so.xa_nha)):   # rời ổ quá xa thì bỏ về
				_ve_cho()
			elif khieu > 0.0 and not so.has("neo"):      # bị khiêu khích: không chờ lượt, không giữ khoảng cách, cứ lao vào sát người
				if xa > so.tam * 0.85:
					velocity = v.normalized() * so.toc * 1.4
					khung = so.chay[int(tho * 3.4) % so.chay.size()] if so.has("chay") else khung
				elif nghi <= 0.0 and tran.xin_don(self):
					da_danh = false
					hat_sung = -1.0
					_doi(DANH)
			elif so.has("lao") and xa < LAO_XA:
				if nghi <= 0.0 and tran.xin_don(self):
					da_danh = false
					hat_sung = -1.0
					_doi(DANH)
				elif dong:                                  # cả đàn: tản ra quanh người, lần lượt từng con húc
					khung = _toi_cho(delta, v, xa, [5.0, 6.6], 0.75)
				elif xa > so.tam:                           # vừa húc xong: đi vòng lại gần từ từ
					velocity = v.normalized() * so.toc * 0.6
					khung = so.di[int(tho * 4.6) % so.di.size()]
			elif so.has("di_ban"):                          # bắn nỏ: tới vừa tầm, thấy rõ thì bắn; đang lên dây mà người áp sát thì lùi
				var ro := _thay_ro(v)
				if xa < so.nem and nghi <= 0.0 and ro and tran.xin_don(self):
					da_danh = false
					_doi(DANH)
				elif dong and ro:
					khung = _toi_cho(delta, v, xa, [so.di_ban + 1.0, so.di_ban + 2.4, so.di_ban - 0.6], 0.7)      # khoảng cuối: vùng nhỏ thì đành đứng gần
				elif xa > so.nem * 0.85 or not ro:
					velocity = v.normalized() * so.toc
					khung = so.chay[int(tho * 3.4) % so.chay.size()]
				elif xa < so.di_ban:
					velocity = -v.normalized() * so.toc * 0.62
					khung = so.di[so.di.size() - 1 - int(tho * 4.6) % so.di.size()]
			elif so.has("nem") and xa > so.tam * 0.85:      # cắm rễ (hoặc ở yên dưới nước) một chỗ: không đuổi, thấy rõ người trong tầm thì phóng gai
				if xa < so.nem and nghi <= 0.0 and _thay_ro(v) and tran.xin_don(self):
					da_danh = false
					_doi(DANH)
			elif so.has("vo") and xa < so.vo and xa > 1.2 and nghi <= 0.0 and (not dong or ap) and _thay_ro(v) and tran.xin_don(self):      # vừa tầm vồ: thu mình ngay, không cần áp sát
				da_danh = false
				_doi(DANH)
			elif so.has("nhip"):                            # giữ hàng: chờ đúng nhịp rồi cả hàng cùng đâm, ngoài nhịp thì áp lại gần
				if fposmod(tran.nhip_ham, NHIP_DAM) < 0.1 and xa < so.tam + 1.6:
					da_danh = false
					_doi(DANH)
				elif dong:
					khung = _toi_cho(delta, v, xa, [so.tam * 0.85, so.tam * 0.85 + 1.2, so.tam + 1.8], 0.8)
				elif xa > so.tam * 0.85:
					velocity = v.normalized() * so.toc
					khung = so.di[int(tho * 4.6) % so.di.size()]
			elif dong and not so.has("nem"):
				khung = _vay_quanh(delta, v, xa)
			elif xa > so.tam * 0.85:
				velocity = tran.huong_vong(position, v) * so.toc
				if so.has("chay"):
					khung = so.chay[int(tho * 3.4) % so.chay.size()]
				else:
					nhay = 0.16
			elif nghi <= 0.0 and tran.xin_don(self):
				da_danh = false
				_doi(DANH)
		DANH when so.has("lao"):
			khung = _lao(delta, v, xa)
		DANH when so.has("vo"):
			khung = _vo_moi(delta, v, xa)
		DANH when so.has("bay"):
			khung = _bo_nhao(v, xa)
		DANH:
			var lay: float = so.get("lay", LAY_DA)
			if so.has("vach") and (dong_ho < lay - KHOA_VACH or huong_lao == Vector3.ZERO) and xa > 0.1:      # ngắm theo người, gần lúc ném thì khóa hướng
				huong_lao = v.normalized()
			var i := 0
			if dong_ho >= lay:
				i = 1 + int((dong_ho - lay) / 0.08)
			vl.set_shader_parameter("nhuom", Color(1.8, 0.2, 0.1) if _dang_chop() and int((dong_ho - lay + CUA_NE) * 14.0) % 2 == 0 else Color.BLACK)
			if i == 1 and dong_ho < lay + 0.12 and not so.has("nem"):
				velocity = v.normalized() * 3.0  # chồm tới
			if not da_danh and i >= so.trung:
				da_danh = true
				if not _nguoi_trong_vung():                        # người vừa lùi ra khỏi vùng: đòn này bỏ
					pass
				elif so.has("dam_re"):
					_dam_re()
				elif so.has("nem") and xa >= so.tam:
					_phong_gai(v)
				elif so.has("nhip") and tran.nhip_ham - tran.nhip_trung < 1.0:      # cả hàng đâm một nhịp chỉ tính một đòn
					pass
				elif xa < so.tam + 0.4 and moi_giay <= 0.0:
					if so.has("nhip"):
						tran.nhip_trung = tran.nhip_ham
					nguoi.trung_don(so.sat * randf_range(0.85, 1.15), v.normalized() * 10.0, self)
			if i >= so.danh.size():
				nghi = randf_range(1.5, 2.3) if so.has("nem") else randf_range(0.8, 1.5)
				ap_lau = 0.0
				ap_don += 1
				if ap_don >= DON_MOI_LUOT:
					_nhuong_luot()
				_doi(DUOI)
			elif i == 0 and so.has("da"):
				khung = so.da[mini(int(dong_ho / lay * so.da.size()), so.da.size() - 1)]
			else:
				khung = so.danh[i]
		BAY:
			khung = so.dau
		DAU:
			khung = so.dau
			if dong_ho > 0.32:
				_doi(DUOI)
		CHET when so.has("chay_tron"):                                   # vứt trận mà chạy, khuất dần trong bụi cát
			if v.length() > 0.1 and dong_ho < 0.3:
				huong_tron = -v.normalized()
			velocity = huong_tron * so.toc * 1.9
			_nhin(huong_tron.x)
			khung = so.chay[int(tho * 3.4) % so.chay.size()]
			vl.set_shader_parameter("tan", clampf((dong_ho - CHAY_TRON + 0.7) / 0.7, 0.0, 1.0))
			bong.visible = dong_ho < CHAY_TRON - 0.4
			if int(dong_ho / 0.22) != int((dong_ho - delta) / 0.22):
				tran.bui(position)
			if dong_ho > CHAY_TRON:
				queue_free()
		CHET when so.has("quy"):
			khung = so.dau if dong_ho < 0.25 else so.quy
		CHET:
			khung = so.dau
			var nam := 0.0
			if so.has("nga"):                                                  # thú ngã nằm xuống rồi mới tan
				nam = 1.1
				khung = so.nga[mini(int(dong_ho / 0.07), so.nga.size() - 1)]
			vl.set_shader_parameter("tan", clampf((dong_ho - 0.15 - nam) / 0.5, 0.0, 1.0))
			bong.visible = dong_ho < 0.4 + nam
			if dong_ho > 0.8 + nam:
				queue_free()
	if so.has("vach"):
		_ve_vach()
	if trang_thai != VUOT:
		_roi(delta)
	if so.has("vo") and trang_thai != DANH:      # đang vồ thì bị đánh trúng: rơi xuống đất
		do_bay = move_toward(do_bay, 0.0, 6.0 * delta)
	if so.has("bay"):
		_luon(delta)
		if dau_o > 0.0 and not lo_nhay and con_song() and trang_thai != VUOT:      # quanh chỗ đậu trên cao thì bay qua được tảng đá của nó
			collision_mask = 4 if Vector2(position.x - nha.x, position.z - nha.z).length() < 2.6 else 5
	van = van.move_toward(velocity, 22.0 * delta) if trang_thai < DAU or (trang_thai == CHET and so.has("chay_tron")) else Vector3.ZERO
	velocity = (van + day) * that
	velocity.y = 0.0
	if so.has("neo"):                          # ở nguyên một chỗ dưới nước, không chiêu nào đẩy đi được
		velocity = Vector3.ZERO
	var truoc_di := position
	move_and_slide()
	if not vung.is_empty() and trang_thai <= DANH and _do_vung(position) > 1.0 and _do_vung(truoc_di) <= 1.0:     # tự nó không bước ra khỏi vùng (bị đánh văng ra thì được)
		position.x = truoc_di.x
		position.z = truoc_di.z
		van = Vector3.ZERO
	if so.has("neo"):
		position = Vector3(nha.x, position.y, nha.z)
	if so.has("kieng"):
		position = tran.day_khoi_vong(position)
	if trang_thai == VUOT:
		position.y = lerpf(MatCao.cao_tai(vuot_tu.x, vuot_tu.z), MatCao.cao_tai(vuot_toi.x, vuot_toi.z), clampf((dong_ho - VUOT_LAY) / vuot_lau, 0.0, 1.0))
	else:
		position.y = MatCao.cao_tai(position.x, position.z)
		if (trang_thai == DUOI or trang_thai == DAO) and not so.has("neo"):
			_do_ket(delta, v)
	cao_nhay = lerpf(cao_nhay, nhay, 1.0 - exp(-12.0 * delta))
	# Ô 96x72, chân ở (48, 64)
	hinh.position.y = 0.0975 + int(so.get("chan", 28)) * 0.04375 + absf(sin(nhip * 9.0)) * cao_nhay + cao + do_bay
	thanh.position.y = so.cao + cao + do_bay
	thanh_mau.position.y = so.cao + cao + do_bay
	hinh.frame = so.hang * int(so.get("cot", 12)) + khung


## Bề ngang của nó trong hình (m), để mấy con không đứng che nhau.
func _rong() -> float:
	return clampf(float(so.get("bong", 1.0)) * 1.7, 1.7, 5.0)


## Mấy con cùng loài này được áp sát một lúc: con nhỏ 4, con to 3.
func suat() -> int:
	return 2 if so.has("lao") else 4 if float(so.get("than", 0.4)) < 0.55 and _rong() < 3.2 else 3


## Con đang giữ một suất áp sát (đang bị trói, ngủ, bị cuốn đi thì không tính).
func giu_suat() -> bool:
	return ap and pu_giay <= 0.0 and mang <= 0.0 and troi <= 0.0


func _con_cho_luot() -> bool:
	for q: Node3D in tran.bon_danh():
		if q != self and not q.ap and q.trang_thai == DUOI and (q.doi_luot <= 0.0 or q.het_cho) and not q.so.has("nem"):
			return true
	return false


## Đánh xong lượt mình thì lùi ra, để con đang chờ vào. Không ai chờ thì đánh tiếp.
func _nhuong_luot() -> void:
	ap_don = 0
	ap_lau = 0.0
	if ap and _con_cho_luot():
		ap = false
		doi_luot = randf_range(2.0, 3.0)
		cho_lai = 0.0


## Người đánh trúng con vòng ngoài: nó vào thay con đang áp sát mà ở xa nhất.
func _gianh_luot() -> void:
	var n := 0
	var xa_nhat: Node3D
	for q: Node3D in tran.bon_danh():
		if q == self or not q.giu_suat():
			continue
		n += 1
		if q.trang_thai != DANH and (xa_nhat == null or q.position.distance_to(nguoi.position) > xa_nhat.position.distance_to(nguoi.position)):
			xa_nhat = q
	if n >= suat():
		if xa_nhat == null:
			return
		xa_nhat.ap = false
		xa_nhat.cho_lai = 0.0
	ap = true
	ap_lau = 0.0
	ap_don = 0
	cho_lai = 0.0


## Tới lượt áp sát chưa: còn suất, và trong đám đang chờ nó ở gần người nhất.
func _toi_luot(xa: float) -> bool:
	if doi_luot > 0.0:
		return false
	var n := 0
	for q: Node3D in tran.bon_danh():
		if q == self:
			continue
		if q.giu_suat():
			n += 1
		elif not q.ap and q.trang_thai == DUOI and q.doi_luot <= 0.0 and not q.so.has("nem") and q.position.distance_to(nguoi.position) < xa - 0.3:
			return false
	return n < suat()


## Cả đàn đánh gần: mấy con áp sát từ các phía, còn lại đứng vòng ngoài chờ tới lượt. Trả về khung hình.
func _vay_quanh(delta: float, v: Vector3, xa: float) -> int:
	doi_luot -= delta
	if ap:
		ap_lau += delta
		if ap_lau > 4.0:                       # vướng gì đó mà không vào đánh được thì nhường
			_nhuong_luot()
	elif _toi_luot(xa):
		ap = true
		ap_lau = 0.0
		ap_don = 0
		cho_lai = 0.0
	var toi_noi := not ap or ap_lau > 1.5 or not cho_vay.is_finite() or Vector2(cho_vay.x - position.x, cho_vay.z - position.z).length() < 0.6
	if xa <= so.tam + 0.05 and nghi <= 0.0 and toi_noi and tran.xin_don(self):
		da_danh = false
		_doi(DANH)
		return so.dung[0]
	if ap:
		return _toi_cho(delta, v, xa, [so.vo * 0.8 if so.has("vo") else so.tam * 0.9], 1.0)      # hổ: đứng ở tầm vồ, không chen sát người
	var r := maxf(so.tam + 1.9, 3.6) if not so.has("vo") else float(so.vo)
	return _toi_cho(delta, v, xa, [r, r + 1.7, r + 3.4], 0.6)


## Đi tới chỗ đứng của riêng nó, cách người một trong các khoảng ds_r; tới nơi thì đứng gườm. Đi vòng quanh người chứ không xuyên qua.
func _toi_cho(delta: float, v: Vector3, xa: float, ds_r: Array, cham_lai: float) -> int:
	var tam := position + v
	cho_lai -= delta
	var lech_xa := absf(Vector2(cho_vay.x - tam.x, cho_vay.z - tam.z).length() - cho_vay_r) if cho_vay.is_finite() else INF
	if not cho_vay.is_finite() or cho_lai <= 0.0 or (cho_lai < 0.5 and lech_xa > (0.4 if ap else 1.0)):
		_chon_cho(tam, ds_r)
	var h := cho_vay - position
	h.y = 0.0
	if h.length() < (0.25 if not dung_yen else 0.4 if ap else 0.8):      # chồm lên đánh xong thì lùi về đúng chỗ của nó
		dung_yen = true
		return so.dung[int(nhip * 5.0) % so.dung.size()]
	dung_yen = false
	var goc := atan2(-v.z, -v.x)
	var toi := atan2(cho_vay.z - tam.z, cho_vay.x - tam.x)
	var lech := wrapf(toi - goc, -PI, PI)
	if absf(lech) > 0.7 and xa > 0.3:
		goc += clampf(lech, -0.7, 0.7)
		h = tam + Vector3(cos(goc), 0, sin(goc)) * maxf(cho_vay_r, minf(xa, cho_vay_r + 1.5)) - position
		h.y = 0.0
	var nhanh := ap or h.length() > 3.0
	velocity = h.normalized() * so.toc * (1.0 if nhanh else cham_lai)
	var ds: Array = so.get("chay", so.dung) if nhanh else so.get("di", so.dung)
	return ds[int(tho * (3.4 if nhanh else 4.6)) % ds.size()]


## Chọn chỗ đứng quanh người: còn trong vùng, không vướng cây đá, thấy người, xa mấy con khác, gần chỗ đang đứng.
func _chon_cho(tam: Vector3, ds_r: Array) -> void:
	cho_lai = randf_range(0.6, 0.9)
	var rong := _rong()
	var goc := atan2(position.z - tam.z, position.x - tam.x)
	var ung: Array = []
	for r: float in ds_r:
		for i in 16:
			var g := goc + i * TAU / 16.0
			var p := tam + Vector3(cos(g), 0, sin(g)) * r
			if _do_vung(p) > 0.93 or (so.has("kieng") and tran.trong_vong(p)):
				continue
			var diem := Vector2(p.x - position.x, p.z - position.z).length() * 0.6 + absf(wrapf(i * TAU / 16.0, -PI, PI)) * 0.8 + absf(r - float(ds_r[0])) * 0.9
			if cho_vay.is_finite() and Vector2(p.x - cho_vay.x, p.z - cho_vay.z).length() < 0.8:
				diem -= 0.8
			if ap:
				diem += maxf(sin(g), 0.0) * 1.2      # phía trước mặt máy quay thì che mất nhân vật: hết chỗ mới đứng
			var chen := false
			for q: Node3D in tran.bon_danh():
				if q == self or (ap and not q.ap):
					continue
				var c: Vector3 = q.cho_vay if q.cho_vay.is_finite() and q.trang_thai == DUOI else q.position
				var k := Vector2((p.x - c.x) / (rong * 0.8), (p.z - c.z) / maxf(rong * 0.45, 1.3)).length()
				if k < 1.0:
					diem += (1.0 - k) * 9.0
					chen = chen or (ap and k < 0.6)
			if chen:                                  # chỗ này chen vào con đang áp sát rồi
				continue
			ung.append([diem, p, r])
	ung.sort_custom(func(a: Array, b: Array) -> bool: return a[0] < b[0])
	for i in mini(ung.size(), 14):
		var p: Vector3 = ung[i][1]
		if not _trong(p, 1):
			continue
		var tia := PhysicsRayQueryParameters3D.create(p + Vector3(0, 1.0, 0), Vector3(tam.x, p.y + 1.0, tam.z), 1, tran.mep_nuoc())
		if get_world_3d().direct_space_state.intersect_ray(tia).is_empty():
			cho_vay = p
			cho_vay_r = ung[i][2]
			if ap:
				het_cho = false
			return
	if ap and tran.bon_danh().any(func(q: Node3D) -> bool: return q != self and q.giu_suat()):      # quanh người chật, hết chỗ: đứng chờ
		ap = false
		het_cho = true
		doi_luot = 0.8
	cho_vay = tam if ap else position             # không còn chỗ nào hợp: con tới lượt thì cứ vào, con chờ thì đứng yên
	cho_vay_r = 0.0 if ap else Vector2(position.x - tam.x, position.z - tam.z).length()


## Giữa nó và người không có tường, thân cây hay tảng đá chắn.
func _thay_ro(v: Vector3) -> bool:
	var tu := position + Vector3(0, 1.0, 0)
	return get_world_3d().direct_space_state.intersect_ray(PhysicsRayQueryParameters3D.create(tu, tu + v, 1, tran.mep_nuoc())).is_empty()



static var _bong_dam: StandardMaterial3D

static func _chat_bong_dam() -> StandardMaterial3D:
	if _bong_dam == null:
		var g := Gradient.new()
		g.offsets = PackedFloat32Array([0.0, 0.55, 1.0])
		g.colors = PackedColorArray([Color(0.05, 0.06, 0.02, 0.86), Color(0.05, 0.06, 0.02, 0.72), Color(0.05, 0.06, 0.02, 0.0)])
		var t := GradientTexture2D.new()
		t.gradient = g
		t.fill = GradientTexture2D.FILL_RADIAL
		t.fill_from = Vector2(0.5, 0.5)
		t.fill_to = Vector2(0.98, 0.5)
		_bong_dam = StandardMaterial3D.new()
		_bong_dam.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
		_bong_dam.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
		_bong_dam.albedo_texture = t
	return _bong_dam


## Phóng một cây gai gỗ bay thẳng về chỗ người đang đứng: bước sang bên là tránh được.
func _phong_gai(v: Vector3) -> void:
	var g := preload("res://chien_dau/gai_bay.gd").new()
	g.tran = tran
	g.nguoi = nguoi
	g.chu = self
	g.huong = huong_lao if so.has("vach") else v.normalized()
	g.sat = so.sat
	g.hinh = so.get("dan", g.hinh)
	g.co = so.get("dan_co", g.co)
	g.mau_vo = so.get("mau_vo", g.mau_vo)
	g.position = position + g.huong * 1.1
	tran.add_child(g)
	g.reset_physics_interpolation()


## Vạch báo trước đường lao bay: hiện lúc giơ lao, khóa hướng rồi thì sáng hẳn lên; ném xong, trúng đòn hay gục thì tắt.
func _ve_vach() -> void:
	var lay: float = so.get("lay", LAY_DA)
	var co_: Vector2 = so.get("vach_co", Vector2(DAI_VACH, 0.78))
	var hien: bool = trang_thai == DANH and not da_danh and dong_ho < lay + 0.08 and huong_lao != Vector3.ZERO
	if vach_dat == null:
		if not hien:
			return
		vach_dat = tran.mat_phang("vach_lao", self, Vector3.RIGHT, co_, 0.0)
	vach_dat.visible = hien
	if hien:
		vach_dat.global_basis = Basis(Vector3.UP, atan2(-huong_lao.z, huong_lao.x))
		vach_dat.global_position = global_position + huong_lao * (co_.x * 0.5 + 0.6) + Vector3(0, 0.05, 0)
		vach_dat.material_override.set_shader_parameter("tan", 0.0 if dong_ho > lay - KHOA_VACH else 0.35)


## Tinh rễ thông cắm tay xuống đất: rễ trồi lên đúng chỗ người đang đứng, đất nứt báo trước.
func _dam_re() -> void:
	re_dat = preload("res://chien_dau/re_troi.gd").new()
	re_dat.tran = tran
	re_dat.nguoi = nguoi
	re_dat.chu = self
	re_dat.sat = so.sat
	re_dat.position = nguoi.position
	tran.add_child(re_dat)
	re_dat.reset_physics_interpolation()


## Vừa đụng một con khác đứng chắn ngay hướng đi (ai cũng lách về cùng một bên thì qua được nhau).
func _dung_ban(h: Vector3) -> bool:
	for i in get_slide_collision_count():
		var c := get_slide_collision(i)
		if c.get_collider() is CharacterBody3D and c.get_normal().dot(h.normalized()) < -0.25:
			return true
	return false


## Đang muốn đi mà bị khe nứt, tảng đá... chắn trước mặt một lúc thì tìm chỗ đáp bên kia rồi nhảy qua.
func _do_ket(delta: float, v: Vector3) -> void:
	var h := dich - position
	if trang_thai == DUOI:
		h = cho_vay - position if cho_vay.is_finite() else v
	h.y = 0.0
	var chan := false
	if van.length() > 0.8 and h.length() > 0.8:
		for i in get_slide_collision_count():
			var c := get_slide_collision(i)
			if c.get_collider() is StaticBody3D and c.get_normal().dot(h.normalized()) < -0.25:
				chan = true
	ket = ket + delta if chan else maxf(ket - delta, 0.0)
	if ket < VUOT_CHO or cao > 0.0 or day.length() > 1.0:
		return
	ket = 0.0
	var cho := _cho_dap(h)
	if not cho.is_finite():
		ket = -0.4                             # chưa có chỗ đáp: lát nữa tìm lại
		return
	vuot_tu = position
	vuot_toi = cho
	vuot_lau = 0.34 + (cho - position).length() * 0.06
	vuot_xong = trang_thai
	_nhin(cho.x - position.x)
	_doi(VUOT)


## Chỗ trống gần nhất ở bên kia vật cản, theo hướng h; ưu tiên chỗ thấy thẳng tới đích. Không có thì trả về INF.
func _cho_dap(h: Vector3) -> Vector3:
	var dich_ := position + h
	var du := Vector3.INF
	for goc: float in [0.0, 0.3, -0.3, 0.6, -0.6]:
		var hg := h.normalized().rotated(Vector3.UP, goc)
		var qua := false
		var d := 0.4
		while d <= minf(VUOT_XA, h.length() + 1.2):
			var p := position + hg * d
			d += 0.25
			if not _trong(p, 1):
				qua = true
				continue
			if not qua or not _trong(p, 5):
				continue
			if (so.has("kieng") and tran.trong_vong(p)) or _do_vung(p) > 1.0 or (vung.is_empty() and so.has("xa_nha") and p.distance_to(nha) > so.xa_nha):
				continue
			var tia := PhysicsRayQueryParameters3D.create(p + Vector3(0, 0.9, 0), Vector3(dich_.x, p.y + 0.9, dich_.z), 1)
			if get_world_3d().direct_space_state.intersect_ray(tia).is_empty():
				return p
			if not du.is_finite() and Vector2(dich_.x - p.x, dich_.z - p.z).length() < h.length() - 1.0:
				du = p
	return du


func _trong(p: Vector3, lop: int) -> bool:
	var tv := PhysicsShapeQueryParameters3D.new()
	var hc := SphereShape3D.new()
	hc.radius = float(so.get("than", 0.4)) + 0.12
	tv.shape = hc
	tv.collision_mask = lop
	tv.exclude = [get_rid()]
	tv.transform.origin = Vector3(p.x, MatCao.cao_tai(p.x, p.z) + 0.9, p.z)
	return get_world_3d().direct_space_state.intersect_shape(tv, 1).is_empty()


## Nhún người, vọt lên theo đường cong rồi đáp xuống. Trả về khung hình.
func _dang_vuot() -> int:
	day = Vector3.ZERO
	vy = 0.0
	if dong_ho < VUOT_LAY:
		return int(so.da[0]) if so.has("da") else int(so.dung[0])
	if not lo_nhay:
		lo_nhay = true
		collision_mask = 0
		tran.bui(position)
	var t := clampf((dong_ho - VUOT_LAY) / vuot_lau, 0.0, 1.0)
	var p := vuot_tu.lerp(vuot_toi, t)
	position.x = p.x
	position.z = p.z
	cao = sin(t * PI) * (0.9 + (vuot_toi - vuot_tu).length() * 0.2)
	if t >= 1.0:
		cao = 0.0
		lo_nhay = false
		collision_mask = 1 | 4
		tran.bui(position)
		_doi(vuot_xong)
	var ds: Array = so.get("chay", so.dung)
	return ds[int(t * (ds.size() - 1))]


## Đang nhảy mà bị chiêu hất hay giữ lại ngay trên khe: trôi nốt về bờ, không để kẹt trong vật cản.
func _ve_bo(delta: float) -> void:
	if _trong(position, 1):
		lo_nhay = false
		collision_mask = 1 | 4
		return
	var p := Vector2(position.x, position.z).move_toward(Vector2(vuot_toi.x, vuot_toi.z), 7.0 * delta)
	position.x = p.x
	position.z = p.y


## Bò hoang húc: cào đất lấy đà (ngắm theo người, gần cuối thì khóa hướng), lao thẳng, trúng thì hất sừng, trượt hoặc đâm vào đá thì khựng lại. Trả về khung hình.
func _lao(delta: float, v: Vector3, xa: float) -> int:
	var lay: float = so.lay
	if dong_ho < lay:
		if dong_ho < lay - 0.22 and xa > 0.1:
			huong_lao = v.normalized()
			_nhin(v.x)
		vl.set_shader_parameter("nhuom", Color(1.8, 0.2, 0.1) if _dang_chop() and int((dong_ho - lay + CUA_NE) * 14.0) % 2 == 0 else Color.BLACK)
		if hieu:
			return hieu.lay_da(dong_ho)
		if int(dong_ho / 0.25) != int((dong_ho - delta) / 0.25):
			tran.bui(position + huong_lao * 0.9)
		return so.da[int(dong_ho * 9.0) % so.da.size()]
	vl.set_shader_parameter("nhuom", Color.BLACK)
	if hat_sung < 0.0:
		var truoc := dong_ho - lay
		velocity = huong_lao * so.get("lao_toc", LAO_TOC)
		van = velocity
		if hieu:
			if truoc - delta < 0.0:
				hieu.phong()
			hieu.lao(delta)
		elif int(truoc / 0.1) != int((truoc - delta) / 0.1):
			tran.bui(position - huong_lao * 1.2)
		var ngang: bool = not so.has("vach") or absf(v.cross(huong_lao).y) < so.vach_co.y * 0.5 + 0.1      # đâm thương: đứng ngoài vạch thì không trúng
		if not da_danh and moi_giay <= 0.0 and xa < so.tam and ngang and v.dot(huong_lao) > -0.6 and _nguoi_trong_vung():
			da_danh = true
			hat_sung = 0.0
			tran.rung(0.3)
			if hieu:
				hieu.trung(nguoi.position)
			nguoi.trung_don(so.sat * randf_range(0.85, 1.15), huong_lao * 17.0, self)
		elif truoc > so.get("lao_lau", LAO_LAU) or _do_vung(position + huong_lao * 1.2) > 1.0:      # hết đà, hoặc tới mép vùng thì hãm lại
			da_danh = true
			hat_sung = 0.45
			if hieu:
				hieu.het()
		elif truoc > 0.12 and get_slide_collision_count() > 0 and get_slide_collision(0).get_normal().dot(huong_lao) < -0.55:
			da_danh = true                                     # đâm đầu vào đá: choáng một lúc
			hat_sung = 0.0
			nghi = 2.4
			ket = VUOT_CHO                                      # hết choáng mà vẫn bị chắn thì nhảy qua
			tran.rung(0.35)
			tran.bui(position + huong_lao * 1.4)
		return so.phi[int(truoc * 15.0) % so.phi.size()]
	if so.has("khung") and hat_sung in [0.0, 0.45]:      # lao nhanh thì phải hãm gấp, không trượt lố qua người
		van = huong_lao * 2.0
		hat_sung = 0.0
	hat_sung += delta
	velocity = huong_lao * (4.0 if so.has("khung") else LAO_TOC) * maxf(0.0, 0.45 - hat_sung) * 0.9
	var khung_lai: float = so.get("khung", 0.95)      # khựng lại bao lâu
	if hat_sung > khung_lai:
		nghi = maxf(nghi, randf_range(0.7, 1.2) if so.has("khung") else randf_range(1.3, 2.1) if so.has("trum") or tran.bon_danh().size() < 3 else randf_range(4.5, 6.0))      # cả đàn thì nhường con khác húc
		if so.has("hai_mach"):                                  # còn nửa máu: vừa đâm xong đâm luôn mạch nữa
			mach_hai = not mach_hai and mau < so.mau * 0.5
			if mach_hai:
				nghi = 0.0
		_doi(DUOI)
	return so.danh[mini(int(hat_sung * 8.55 / khung_lai), so.danh.size() - 1)]


## Hổ vồ: thu mình (mắt theo người, gần cuối thì khóa chỗ đáp), bật lên bay một đường cong rồi đáp cả hai chân trước xuống. Trả về khung hình.
func _vo_moi(delta: float, v: Vector3, xa: float) -> int:
	if dong_ho < so.lay:
		if dong_ho < so.lay - 0.16 and xa > 0.1:
			_nhin(v.x)
			vo_tu = position
			vo_toi = position + v.normalized() * clampf(xa - 0.7, 0.3, so.vo)
			for i in 8:                                       # không vồ ra ngoài vùng
				if _do_vung(vo_toi) <= 1.0:
					break
				vo_toi = vo_toi.lerp(position, 0.25)
		vl.set_shader_parameter("nhuom", Color(1.8, 0.2, 0.1) if _dang_chop() and int((dong_ho - so.lay + CUA_NE) * 14.0) % 2 == 0 else Color.BLACK)
		return so.da[mini(int(dong_ho / so.lay * so.da.size()), so.da.size() - 1)]
	vl.set_shader_parameter("nhuom", Color.BLACK)
	var u: float = (dong_ho - so.lay) / VO_LAU
	if u < 1.0:
		if dong_ho - delta < so.lay:
			tran.bui(position)
		velocity = (vo_toi - vo_tu) / VO_LAU
		velocity.y = 0.0
		van = velocity
		do_bay = VO_CAO * 4.0 * u * (1.0 - u)
		return so.phi[mini(int(u * so.phi.size()), so.phi.size() - 1)]
	do_bay = 0.0
	velocity = Vector3.ZERO
	if not da_danh:
		da_danh = true
		tran.bui(position + (vo_toi - vo_tu).normalized() * 0.8)
		if xa < VO_TRUNG and moi_giay <= 0.0 and _nguoi_trong_vung():
			tran.rung(0.2)
			nguoi.trung_don(so.sat * randf_range(0.85, 1.15), (vo_toi - vo_tu).normalized() * 11.0, self)
	var nghi_chan: float = dong_ho - so.lay - VO_LAU
	if nghi_chan > 0.5:                                         # đáp xuống rồi khựng một nhịp: lúc đánh trả
		nghi = randf_range(1.0, 1.7)
		ap_lau = 0.0
		ap_don += 1
		if ap_don >= DON_MOI_LUOT:
			_nhuong_luot()
		_doi(DUOI)
	return so.danh[mini(int(nghi_chan / 0.12), so.danh.size() - 1)]


## Chim đang lượn: cao dần lên độ bay thường ngày, nhấp nhô theo nhịp cánh; trúng đòn thì hụt xuống, gục thì rơi hẳn. Lúc bổ nhào thì _bo_nhao đặt độ cao.
func _luon(delta: float) -> void:
	if trang_thai == DANH:
		return
	var cho := 0.0
	var nhanh := 5.5
	if trang_thai == DAU:
		cho = so.bay * 0.45
	elif trang_thai == DAO and dau_t > 0.0 and not cat_canh:      # đang đáp xuống, đang đậu
		cho = dau_o
		nhanh = 3.2
	elif trang_thai < DAU or trang_thai == VUOT:
		cho = so.bay + sin(nhip * 2.6) * 0.12
		nhanh = 2.4
		if cat_canh or (dang_ve and dau_o > 0.0 and position.distance_to(nha) < 4.0):      # rời tổ, về tổ thì bay cao hơn miệng tổ
			cho = maxf(cho, dau_o + 0.5)
			nhanh = 3.6
	do_bay = move_toward(do_bay, cho, nhanh * delta)


## Để ý tới người chưa: người ở đủ gần, đã bước vào vùng của nó và không đứng trong chỗ nghỉ.
func _thay_nguoi(xa: float) -> bool:
	return xa < maxf(float(so.get("thay", THAY)), 0.0 if vung.is_empty() else THAY_VUNG) and not so.has("hien") and nguoi.mau > 0.0 and _nguoi_vao_vung() and not (so.has("kieng") and tran.trong_vong(nguoi.position)) and (not vung.is_empty() or not so.has("xa_nha") or nguoi.position.distance_to(nha) < so.xa_nha)


## Chim ở đúng chỗ của nó: đáp xuống, gập cánh, đậu yên, lâu lâu ngoái đầu. Thấy người thì cất cánh, mỗi con chậm một chút khác nhau. Trả về khung hình.
func _dau_yen(delta: float, thay: bool) -> int:
	cho_bay = cho_bay + delta if thay else 0.0
	cat_canh = thay and cho_bay > fposmod(nha.x * 0.37 + nha.z * 0.61, 0.6)
	dau_t = clampf(dau_t + (-1.7 * delta if cat_canh else delta), 0.0, DAP_LAU)
	if dau_t < DAP_LAU:
		ngoai = randf_range(1.5, 5.0)
		return so.dap[mini(int(dau_t / DAP_LAU * so.dap.size()), so.dap.size() - 1)]
	if thay:                                   # nghe động: ngẩng lên nhìn về phía người
		_nhin(nguoi.position.x - position.x)
		return so.dap[-1]
	ngoai -= delta
	if ngoai > 0.0:
		return so.dap[-1]
	var i := int(-ngoai / 0.13)
	var giu := 12                              # quay đầu lại nhìn một lúc rồi quay về
	if i < so.yen.size():
		return so.yen[i]
	if i < so.yen.size() + giu:
		return so.yen[-1]
	i -= so.yen.size() + giu
	if i < so.yen.size():
		return so.yen[so.yen.size() - 1 - i]
	ngoai = randf_range(2.5, 7.0)
	if randf() < 0.3:
		_nhin(1.0 if hinh.flip_h else -1.0)
	return so.dap[-1]


## Bị hất hay bị nhấc lên: từ độ cao đang bay mà tính tiếp, rơi thì rơi tới đất.
func _het_luon() -> void:
	cao = maxf(cao, do_bay)
	do_bay = 0.0


## Chim ưng bổ nhào: vút lên giương vuốt (gần cuối thì khóa hướng), sà xuống quắp, rồi bay vượt qua người mà lấy lại độ cao. Bước sang bên là tránh được. Trả về khung hình.
func _bo_nhao(v: Vector3, xa: float) -> int:
	var t := dong_ho - LAY_DA
	if t < 0.0:
		if dong_ho < LAY_DA - 0.12 and xa > 0.1:
			huong_sa = v.normalized()
			toc_sa = clampf(xa + 0.3, 1.2, so.tam + 0.9) / SA_LAU
			_nhin(v.x)
		do_bay = lerpf(sa_tu, so.bay + 0.75, smoothstep(0.0, LAY_DA, dong_ho))
		vl.set_shader_parameter("nhuom", Color(1.8, 0.2, 0.1) if _dang_chop() and int((t + CUA_NE) * 14.0) % 2 == 0 else Color.BLACK)
		return so.da[mini(int(dong_ho / LAY_DA * so.da.size()), so.da.size() - 1)]
	vl.set_shader_parameter("nhuom", Color.BLACK)
	if t < SA_LAU:
		do_bay = lerpf(so.bay + 0.75, 0.08, smoothstep(0.0, 1.0, t / SA_LAU))
		velocity = huong_sa * toc_sa
		van = velocity
	else:
		var u := clampf((t - SA_LAU) / 0.5, 0.0, 1.0)
		do_bay = lerpf(0.08, so.bay, smoothstep(0.0, 1.0, u))
		velocity = huong_sa * so.toc * 1.1 * (1.0 - u * 0.6)
		van = velocity
	if not da_danh and t >= SA_LAU - 0.04:
		da_danh = true
		if xa < SA_TOI and moi_giay <= 0.0 and _nguoi_trong_vung():
			nguoi.trung_don(so.sat * randf_range(0.85, 1.15), huong_sa * 9.0, self)
	var ds: Array = so.danh
	if t >= SA_LAU + 0.5:
		nghi = randf_range(1.1, 1.8)
		ap_lau = 0.0
		ap_don += 1
		if ap_don >= DON_MOI_LUOT:
			_nhuong_luot()
		cho_lai = 0.0
		_doi(DUOI)
		return so.dung[0]
	return ds[mini(int(t / 0.12), ds.size() - 1)]


## Chiêu mang quái đi: đặt chỗ đứng, độ cao (m), độ nghiêng (độ) cho nhịp này; dau_: đang nhăn mặt vì đau. Không gọi nữa thì thả ra, đang cao thì rơi xuống.
func mang_di(cho: Vector3, len_cao: float, goc := 0.0, dau_ := true) -> void:
	if trang_thai >= NAP:      # còn nấp thì chưa đánh trúng được
		return
	mang = 0.15
	mang_cho = nha if so.has("neo") else cho
	mang_cao = 0.0 if so.has("nang") else len_cao      # con to: kéo được chứ không nhấc lên được
	mang_goc = 0.0 if so.has("nang") else goc
	mang_dau = dau_


## Giữ một dáng trúng đòn: ten trong DANG, u 0..1 = chạy tới đâu trong dáng đó (cung, sung, lim thì lặp: u là số khung).
## giay: giữ bao lâu (chiêu gọi lại mỗi nhịp thì để ngắn). day_len: hết giờ thì tự gượng dậy. tinh: trúng đòn là tỉnh.
func dang(ten: String, u: float, giay := 0.1, day_len := false, tinh := false, lac := 0.0) -> void:
	if not con_song():
		return
	var k: Array = DANG[ten]
	pu_dau = k[0]
	pu_khung = k[0] + (posmod(int(u), k[1]) if ten in ["cung", "sung", "lim"] else clampi(int(u * k[1]), 0, k[1] - 1))
	pu_giay = giay
	pu_day = day_len
	pu_tinh = tinh
	pu_lac = lac
	if trang_thai == DANH:
		_doi(DUOI)
	_hien_dang()


func _hien_dang() -> void:
	if so.has("anh"):      # loài có tấm hình riêng, chưa có dáng trong quai_pu: ngã thì dùng khung ngã, còn lại dùng khung đau
		var ds: Array = so.nga if so.has("nga") and pu_dau in [5, 13] else [so.dau]
		var u := (pu_khung - pu_dau) / 4.0
		if pu_day and pu_giay < DAY_LEN:
			u = pu_giay / DAY_LEN
		hinh.frame = so.hang * int(so.cot) + int(ds[clampi(int(u * ds.size()), 0, ds.size() - 1)])
		return
	if hinh.hframes != 18:
		_doi_tam(load("res://chien_dau/quai_pu.png"), load("res://chien_dau/quai_pu_khoi.png"), 18)
	var k := pu_khung
	if pu_day and pu_dau in [5, 13] and pu_giay < DAY_LEN:      # gượng dậy: chạy ngược dáng nằm
		k = pu_dau + clampi(int(5.0 * pu_giay / DAY_LEN), 0, 4)
	hinh.frame = so.hang * 18 + k


func _doi_tam(anh: Texture2D, khoi: Texture2D, cot: int) -> void:
	hinh.frame = 0
	hinh.texture = anh
	hinh.hframes = cot
	vl.set_shader_parameter("anh", anh)
	vl.set_shader_parameter("khoi", khoi)


func _het_dang() -> void:
	pu_giay = 0.0
	pu_lac = 0.0
	if hinh.hframes != int(so.get("cot", 12)):
		_doi_tam(anh_thuong, khoi_thuong, 12)


func _giu_dang(delta: float) -> void:
	dung = maxf(dung - delta, 0.0)
	velocity = Vector3.ZERO
	van = Vector3.ZERO
	day = Vector3.ZERO
	_roi(delta)
	do_bay = move_toward(do_bay, 0.0, 5.0 * delta)
	_hien_dang()
	hinh.position = Vector3(pu_lac + ((0.06 if int(dung * 60.0) % 2 == 0 else -0.06) if dung > 0.0 else 0.0), 0.0975 + int(so.get("chan", 28)) * 0.04375 + cao + do_bay, 0.0)
	thanh.position.y = so.cao + cao + do_bay
	thanh_mau.position.y = so.cao + cao + do_bay
	if trang_thai == CHET:      # gục trong đúng dáng đang giữ
		dong_ho += delta
		vl.set_shader_parameter("tan", clampf((dong_ho - 0.15) / 0.5, 0.0, 1.0))
		bong.visible = dong_ho < 0.4
		if dong_ho > 0.8:
			queue_free()
		return
	pu_giay -= delta
	if pu_giay <= 0.0:
		_het_dang()
		_doi(BAY if cao > 0.0 else DUOI)


## Thả ra ngay: đang cao thì rơi xuống.
func tha_ra() -> void:
	mang = minf(mang, 0.001)


## Đang bị mang (nhốt trong bong bóng) thì buông ra và hất vọt lên ngay từ độ cao đó, rồi mới rơi xuống.
func tung_len(luc: float) -> void:
	mang = 0.0
	collision_mask = 0 if lo_nhay else 1 | 4
	hinh.rotation.z = 0.0
	_het_thu()
	hat_tung(luc)


## Thu nhỏ con quái đang bị mang; gọi lại mỗi nhịp cùng mang_di, thả ra thì tự về cỡ thường.
func _ve_thu() -> void:
	hinh.scale = co_goc * maxf(thu, 0.05)
	hinh.visible = thu >= 0.3
	bong.visible = hinh.visible
	thanh.visible = hinh.visible and mau < so.mau and con_song()
	thanh_mau.visible = thanh.visible


func _het_thu() -> void:
	if thu < 1.0:
		thu = 1.0
		_ve_thu()


func _bi_mang(delta: float) -> void:
	mang -= delta
	nhip += delta
	dung = maxf(dung - delta, 0.0)
	collision_mask = 0 if lo_nhay else 1        # bị mang thì xuyên qua con khác, chỉ tường mới cản
	if lo_nhay and _trong(position, 1):
		lo_nhay = false
	var toi := mang_cho - position
	toi.y = 0.0
	move_and_collide(toi)
	position.y = MatCao.cao_tai(position.x, position.z)
	velocity = Vector3.ZERO
	van = Vector3.ZERO
	day = Vector3.ZERO
	vy = 0.0
	cao = maxf(mang_cao, 0.0)
	do_bay = move_toward(do_bay, 0.0, 5.0 * delta)
	hinh.position = Vector3((0.06 if int(dung * 60.0) % 2 == 0 else -0.06) if dung > 0.0 else 0.0, 0.0975 + int(so.get("chan", 28)) * 0.04375 + cao + do_bay, 0.0)
	hinh.rotation.z = deg_to_rad(mang_goc)
	if pu_giay > 0.0:      # bị mang đi trong dáng riêng
		if trang_thai != CHET:
			pu_giay -= delta
		_hien_dang()
		if pu_giay <= 0.0:
			_het_dang()
	if pu_giay <= 0.0:
		hinh.frame = so.hang * int(so.get("cot", 12)) + int(so.dau if mang_dau or trang_thai == CHET else so.dung[int(nhip * 5.0) % so.dung.size()])
	thanh.position.y = so.cao + cao + do_bay
	thanh_mau.position.y = so.cao + cao + do_bay
	if trang_thai == CHET:
		dong_ho += delta
		vl.set_shader_parameter("tan", clampf((dong_ho - 0.15) / 0.5, 0.0, 1.0))
		bong.visible = dong_ho < 0.4
		if dong_ho > 0.8:
			queue_free()
	if thu < 1.0:
		_ve_thu()
	if mang <= 0.0:
		_het_thu()
		collision_mask = 0 if lo_nhay else 1 | 4
		hinh.rotation.z = 0.0
		if trang_thai != CHET:
			_doi(BAY if cao > 0.0 else DAU)


## Bị hất lên trời thì rơi xuống; bóng vẫn ở mặt đất nên nhìn ra độ cao.
func _roi(delta: float) -> void:
	if treo > 0.0:
		treo -= delta
		vy = 0.0
		cao = move_toward(cao, cao_treo, 3.5 * delta)
		return
	if cao <= 0.0 and vy <= 0.0:
		return
	vy -= 20.0 * delta
	cao += vy * delta
	if cao > 0.0:
		return
	if vy < -12.0:
		if is_instance_valid(nguoi) and "gay" in nguoi and is_instance_valid(nguoi.gay):      # phái Gậy: vòng sóng theo màu vũ khí
			nguoi.gay.ve.vong(position, 1.3, 0.32)
		else:
			tran.song_dat(position, 0.9)
		tran.rung(0.25)
	else:
		tran.bui(position)
	cao = 0.0
	vy = 0.0
	if trang_thai == BAY:
		_doi(DAU)


## Bị nhốt trong bong bóng nước (chiêu K Thủy trượng): nhấc lên lơ lửng bấy nhiêu giây, không đánh được.
func nhot_nuoc(giay: float, len_cao: float) -> void:
	if con_song():
		treo = maxf(treo, giay)
		cao_treo = len_cao
		_het_luon()
		cao = maxf(cao, 0.05)
		if trang_thai != BAY:
			_doi(BAY)


## Bị làm chậm bấy nhiêu giây (chiêu K Thủy quạt), người phủ màu băng; mau_phu: màu khác (vòng cờ lửa đao nữ).
func lam_cham(giay: float, mau_phu := Color(0.35, 0.7, 1.0)) -> void:
	if con_song():
		vl.set_shader_parameter("bong_mau", mau_phu)
		cham = maxf(cham, giay)


## Bị trói chân tại chỗ bấy nhiêu giây (chiêu K Mộc cung).
func troi_chan(giay: float) -> void:
	if con_song():
		troi = maxf(troi, giay)
		if trang_thai == DANH:
			_doi(DUOI)


# ---------------- hiệu ứng kéo dài: cháy, độc, loạng choạng, khiêu khích (dùng chung cho mọi chiêu) ----------------
# Trùm chịu loạng choạng, khiêu khích, choáng ngắn bằng nửa. Mất máu dần thì không khựng, không bị đẩy, không tính bạo kích.

## Thêm `tang` tầng cháy (tối đa 5) và cháy lại từ đầu. sat_tang: mỗi tầng mỗi nửa giây mất bao nhiêu máu.
func bi_chay(tang: int, sat_tang: float) -> void:
	if not con_song():
		return
	chay_tang = mini(chay_tang + tang, CHAY_TANG)
	chay_giay = CHAY_LAU
	chay_sat = maxf(chay_sat, sat_tang) if chay_tang > tang else sat_tang
	if not is_instance_valid(lua):
		lua = DUNG_HINH.tao("kn_dn_chay", 3, 1, false)
		lua.material_override.set_shader_parameter("phat", 1.2)
		add_child(lua)
		DUNG_HINH.nen(lua, position.y)
		chu_tang = Label3D.new()
		chu_tang.font = preload("res://ui/phong_chu/ark_pixel_12.ttf")
		chu_tang.font_size = 36
		chu_tang.outline_size = 12
		chu_tang.pixel_size = 0.0113
		chu_tang.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
		chu_tang.modulate = Color(1.0, 0.62, 0.2)
		chu_tang.billboard = BaseMaterial3D.BILLBOARD_ENABLED
		chu_tang.no_depth_test = true
		add_child(chu_tang)
	_ve_lua()


## Lấy hết tầng cháy trên người ra (để cho nổ), trả về mấy tầng.
func het_chay() -> int:
	var n := chay_tang
	chay_tang = 0
	chay_giay = 0.0
	_ve_lua()
	return n


## Ngấm độc bấy nhiêu giây, mỗi nửa giây mất `sat_nhip` máu. Đang có độc rồi thì lấy cái mạnh hơn, lâu hơn.
func bi_doc(giay: float, sat_nhip: float) -> void:
	if not con_song():
		return
	doc_sat = maxf(doc_sat, sat_nhip) if doc_giay > 0.0 else sat_nhip
	doc_giay = maxf(doc_giay, giay)


## Đi loạng choạng: bước lung tung, không đánh.
func loang_choang(giay: float) -> void:
	if not con_song():
		return
	loang = maxf(loang, giay * (0.5 if so.has("trum") else 1.0))
	if trang_thai == DANH:
		_doi(DUOI)


## Khiêu khích: lao thẳng vào người, kể cả con đang đi dạo, con chuyên đánh xa. Đòn của nó lúc ấy nhẹ hơn (nhan_vat.gd trung_don).
func khieu_khich(giay: float) -> void:
	if not con_song():
		return
	khieu = maxf(khieu, giay * (0.5 if so.has("trum") else 1.0))
	if trang_thai == DAO:
		_doi(DUOI)
	tran.hien_so(position + Vector3(0, so.cao - 2.0 + do_bay, 0), "!", Color(1.0, 0.3, 0.2), 1.7)


## Mất máu lặng lẽ: không khựng, không bị đẩy. Hết máu thì gục như trúng đòn thường.
func hut_mau(luong: float, mau_chu: Color, co := 0.8) -> void:
	if not con_song():
		return
	if mau <= luong:
		if _nguoi_ngoai_xa() or has_meta("chua_nga"):
			luong = maxf(mau - 1.0, 0.0)
		else:
			_so_rieng = [mau_chu, co]
			trung_don(maxf(luong, 1.0), Vector3.ZERO, false, "chuan")
			_so_rieng = []
			return
	mau -= luong
	if luong >= 1.0:
		tran.hien_so(position + Vector3(0, so.cao - 2.2 + cao + do_bay, 0), str(roundi(luong)), mau_chu, co)
	_ve_thanh()


var _so_rieng: Array = []      # nhát hạ gục của hut_mau, trung_nhe: [màu, cỡ] hoặc [kiểu số]


## Một nhát nhỏ trong chuỗi đòn (JJJ phái Giáo): vẫn bị giáp giảm, vẫn chí mạng được như trung_don, nhưng không làm quái khựng, không chớp trắng.
func trung_nhe(luong: float, loai_sat := "") -> void:
	if not con_song():
		return
	if loai_sat == "":
		loai_sat = nguoi.loai_dam()
	var kq := _tinh_don(luong, loai_sat)
	luong = kq[0]
	if mau <= luong:
		if _nguoi_ngoai_xa() or has_meta("chua_nga"):
			luong = maxf(mau - 1.0, 0.0)
		else:
			_so_rieng = [kq[1]]
			trung_don(maxf(luong, 1.0), Vector3.ZERO, false, "chuan")
			_so_rieng = []
			return
	mau -= luong
	if luong >= 1.0:
		SO_DAM.hien(tran, position + Vector3(0, so.cao - 2.2 + cao + do_bay, 0), luong, kq[1], false, true)
	_ve_thanh()


## [sát thương sau khi trừ giáp / kháng và nhân chí mạng, kiểu số (so_sat_thuong.gd)].
func _tinh_don(luong: float, loai_sat: String) -> Array:
	if loai_sat == "chuan":
		return [luong, SO_DAM.CHUAN]
	luong *= 1.0 - float(so.get("thu" if loai_sat == "vat_li" else "khang", 0.0))
	if randf() * 1000.0 < nguoi.bao_kich + nguoi.bao_them:
		return [luong * TV.BAO_NHAN, SO_DAM.CHI]
	return [luong, SO_DAM.THUONG]


func _hieu_ung_dai(delta: float) -> void:
	loang -= delta
	khieu -= delta
	if not con_song():
		_het_hieu_ung()
		return
	if chay_giay > 0.0 or doc_giay > 0.0:
		ngam_nhip += delta
		if ngam_nhip >= NGAM_NHIP:
			ngam_nhip -= NGAM_NHIP
			if doc_giay > 0.0:
				hut_mau(doc_sat * randf_range(0.92, 1.08), Color(0.62, 1.0, 0.35))
			if chay_giay > 0.0:
				hut_mau(chay_sat * chay_tang * randf_range(0.92, 1.08), Color(1.0, 0.6, 0.25))
		if doc_giay > 0.0:
			doc_giay -= delta
			if cham <= 0.0:                      # người ngả xanh lá (đang bị chậm thì giữ màu của cái chậm)
				vl.set_shader_parameter("bong_mau", Color(0.5, 0.95, 0.35))
				vl.set_shader_parameter("bong", 0.35 if doc_giay > 0.0 else 0.0)
		if chay_giay > 0.0:
			chay_giay -= delta
			if chay_giay <= 0.0:
				chay_tang = 0
	_ve_lua()


func _ve_lua() -> void:
	if not is_instance_valid(lua):
		return
	lua.visible = chay_tang > 0 and hinh.visible
	chu_tang.visible = lua.visible
	if not lua.visible:
		return
	lua.frame = int(Time.get_ticks_msec() / 110.0) % 3
	lua.scale = Vector3(0.88, 1.05, 1.0) * (0.42 + 0.1 * chay_tang)
	lua.position = Vector3(0, so.cao * 0.42 + cao + do_bay, 0.1)
	chu_tang.text = str(chay_tang)
	chu_tang.position = Vector3(0.72, so.cao + 0.02 + cao + do_bay, 0.1)


func _het_hieu_ung() -> void:
	chay_tang = 0
	chay_giay = 0.0
	loang = 0.0
	khieu = 0.0
	if doc_giay > 0.0:
		doc_giay = 0.0
		vl.set_shader_parameter("bong", 0.0)
	hinh.rotation.z = 0.0
	_ve_lua()


## Một nhịp đi loạng choạng: cứ một lúc lại đổi hướng, người nghiêng ngả.
func _di_loang(delta: float) -> void:
	nhip += delta
	tho += delta * 1.4
	day = day.move_toward(Vector3.ZERO, 35.0 * delta)
	if int(nhip * 1.7) != int((nhip - delta) * 1.7):
		loang_goc += randf_range(-2.4, 2.4)
	var h := Vector3(cos(loang_goc), 0, sin(loang_goc))
	velocity = Vector3.ZERO if so.has("neo") else h * so.toc * 0.4 + day
	_nhin(h.x)
	var truoc := position
	move_and_slide()
	if not vung.is_empty() and _do_vung(position) > 1.0 and _do_vung(truoc) <= 1.0:
		position = truoc
		loang_goc += PI
	if so.has("kieng"):
		position = tran.day_khoi_vong(position)
	position.y = MatCao.cao_tai(position.x, position.z)
	van = Vector3.ZERO
	_roi(delta)
	if so.has("vo"):      # hổ, yêu thú bị cắt ngang lúc đang vồ: rơi xuống đất
		do_bay = move_toward(do_bay, 0.0, 6.0 * delta)
	if so.has("bay"):
		_luon(delta)
	hinh.rotation.z = sin(nhip * 5.0) * 0.16 if loang > 0.05 else 0.0
	hinh.position.y = 0.0975 + int(so.get("chan", 28)) * 0.04375 + cao + do_bay
	thanh.position.y = so.cao + cao + do_bay
	thanh_mau.position.y = so.cao + cao + do_bay
	hinh.frame = so.hang * int(so.get("cot", 12)) + (so.di[int(tho * 4.0) % so.di.size()] if so.has("di") else so.dung[int(nhip * 5.0) % so.dung.size()])


## Bị mồi nhử ở cho bấy nhiêu giây.
func bi_du(cho: Vector3, giay: float) -> void:
	moi = cho
	moi_giay = giay


## Chính hình con quái hóa thành nước, dâng dần từ chân lên: 0 = hình thường, 1 = cả người là nước (chiêu 5 trượng nữ).
func hoa_nuoc(muc: float) -> void:
	vl.set_shader_parameter("nuoc", -1.0 if muc <= 0.0 else cao + muc * (so.cao * 1.3 + 0.3))


func hat_tung(luc: float) -> void:
	if not con_song():
		return
	if so.has("nang"):                         # cây lớn rễ sâu, hất không lên: chỉ khựng lại
		if not _dang_chop():
			_doi(DAU)
		return
	_doi(BAY)
	_het_luon()
	vy = luc
	cao = maxf(cao, 0.05)


func _dang_chop() -> bool:
	return trang_thai == DANH and not da_danh and dong_ho >= float(so.get("lay", LAY_DA)) - CUA_NE


## Đòn sắp giáng trúng nhân vật: lướt lúc này là né hoàn hảo.
func sap_trung() -> bool:
	var v := nguoi.position - position
	v.y = 0.0
	if so.has("dam_re"):                        # rễ từ dưới đất: lướt lúc đất nứt sắp vỡ
		return is_instance_valid(re_dat) and re_dat.sap_len()
	if so.has("vo"):                            # hổ đang bay tới
		return trang_thai == DANH and not da_danh and moi_giay <= 0.0 and dong_ho >= so.lay and v.length() < so.tam + 1.6
	if so.has("lao"):                           # bò lao tới: lướt lúc nó đã sát bên mới tính
		return trang_thai == DANH and not da_danh and moi_giay <= 0.0 and dong_ho >= so.lay and v.length() < so.tam + 1.9
	return _dang_chop() and moi_giay <= 0.0 and v.length() < so.tam + 1.2


func _nhin(x: float) -> void:
	if absf(x) < 0.15:
		return
	hinh.flip_h = x < 0.0  # hình gốc quay phải
	vl.set_shader_parameter("lat", -1.0 if hinh.flip_h else 1.0)


func _doi(tt: int) -> void:
	trang_thai = tt
	dong_ho = 0.0
	dau_t = 0.0
	cho_bay = 0.0
	cat_canh = false
	sa_tu = do_bay
	if tt == DAO or tt >= NAP:
		ap = false
		het_cho = false
		cho_vay = Vector3.INF
	vl.set_shader_parameter("nhuom", Color.BLACK)
	if tt == DANH and so.has("ho"):
		tran.hien_so(position + Vector3(0, so.cao - 1.4, 0), so.ho.pick_random(), Color(1.0, 0.85, 0.4), 1.1)


## loai: "vat_li" / "phep" (bỏ trống = theo phái của người đánh), "chuan" thì trừ đúng số, không bạo kích, không bị giảm.
func trung_don(luong: float, luc: Vector3, to := false, loai_sat := "") -> bool:
	if not con_song():
		return false
	var don_thuong := loai_sat == ""      # đòn J, K; chiêu 1-5 lúc nào cũng ghi rõ loại
	if don_thuong:
		loai_sat = nguoi.loai_dam()
	var kq := _tinh_don(luong, loai_sat)
	luong = kq[0]
	# Đang lơ lửng thì đau hơn; đòn nhẹ giữ nó trên không, đòn nặng đập xuống đất
	if pu_tinh and pu_giay > 0.0 and mau > luong:
		_het_dang()
	var lo_lung := cao > 0.1 and trang_thai != VUOT
	if lo_lung:
		luong *= 1.25
		vy = -16.0 if to else maxf(vy, 3.4)
	# Đã giơ tay chớp đỏ thì đòn nhẹ không ngắt được, phải né hoặc đánh nặng
	var li := ((_dang_chop() or trang_thai == VUOT) and not to or so.has("li")) and mau > luong      # đang nhảy qua khe cũng vậy
	mau -= luong
	if mau <= 0.0 and (_nguoi_ngoai_xa() or has_meta("chua_nga")):      # chua_nga: luật của nhiệm vụ (luat_dau.gd) chưa cho ngã
		mau = 1.0
	if mau <= 0.0 and _nguoi_ngoai_xa():        # đứng ngoài vùng bắn vào thì không hạ được: nó chạy về chỗ rồi hồi máu
		mau = 1.0
	if tran.has_method("danh_trung"):
		tran.danh_trung(self)
	if not li:
		day = luc * (0.25 if so.has("nang") else 1.0)
	_nhin(-luc.x)
	var cho_so := position + Vector3(0, so.cao - 2.0 + cao + do_bay, 0)
	if _so_rieng.size() == 2:
		tran.hien_so(cho_so, str(roundi(luong)), _so_rieng[0], _so_rieng[1])
	else:
		SO_DAM.hien(tran, cho_so, luong, kq[1] if _so_rieng.is_empty() else _so_rieng[0], to, not _so_rieng.is_empty())
	tran.no(position + Vector3(0, so.cao * 0.4 + cao + do_bay, 0.3) + luc * 0.04, 0.6)
	vl.set_shader_parameter("trang", 1.0)
	create_tween().tween_method(DUNG_HINH.chinh.bind(vl, "trang"), 1.0, 0.0, 0.18)
	dung = 0.07 if to else 0.035
	hinh.scale = co_goc * Vector3(1.22, 0.8, 1.0)
	create_tween().tween_property(hinh, "scale", co_goc, 0.28).set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_ELASTIC)
	if not li:
		_doi(CHET if mau <= 0.0 else BAY if lo_lung else DAU)
	if mau > 0.0 and not ap and not so.has("nem"):      # bị đánh thì tới lượt nó ngay
		_gianh_luot()
	if mau <= 0.0:
		collision_layer = 0
		_het_hieu_ung()
		tran.quai_chet(self)
		nguoi.nhan_kinh_nghiem(TV.kn_quai(so))
	_ve_thanh()
	if don_thuong and is_instance_valid(nguoi.hoi_tho):      # phái Trượng: J, K làm vỡ bọt khí
		nguoi.hoi_tho.dinh_j(self)
	if don_thuong and is_instance_valid(nguoi.mat_xoay):      # phái Quạt: nhát nặng cuốn nó vào xoáy
		nguoi.mat_xoay.dinh_j(self, to)
	if don_thuong and is_instance_valid(nguoi.day_dan):      # phái Đàn: tiếng đàn chạy theo dây sang mấy con cùng chuỗi
		nguoi.day_dan.dinh_j(self, luong)
	if don_thuong and is_instance_valid(nguoi.buff_j):      # chiêu buff đang tiếp sức cho đòn J, K
		nguoi.buff_j.trung_j(self)
	return true
