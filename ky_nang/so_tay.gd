extends RefCounted
## Sổ tay kỹ năng của một nhân vật: cấp, kinh nghiệm, điểm kỹ năng, chiêu đã học (bậc), 5 ô trên thanh, thời gian hồi.
## nhan_vat.gd giữ một sổ cho mỗi nhân vật (đổi F2 vẫn nhớ).

const DL := preload("res://ky_nang/du_lieu.gd")

var ten_nv := ""
var cap := 1
var kinh_nghiem := 0
var diem := DL.DIEM_DAU
var hoc := {}          # tên chiêu -> bậc đã học (1..5)
var thanh: Array[String] = []
var hoi := {}          # tên chiêu -> giây hồi còn lại


func _init(ten: String) -> void:
	ten_nv = ten
	thanh.resize(DL.SO_O)
	thanh.fill("")
	# Class có bộ chiêu khởi đầu (du_lieu.gd KHOI_DAU): học sẵn bậc 1, xếp vào ô 1..5
	var ds: Array = DL.KHOI_DAU.get(ten, [])
	for i in ds.size():
		hoc[ds[i]] = 1
		if i < thanh.size():
			thanh[i] = ds[i]


func co_ky_nang() -> bool:
	return DL.NHAN_VAT.has(ten_nv)


func can_len_cap() -> int:
	return 60 + 40 * cap


## Cộng kinh nghiệm, trả về số cấp vừa lên.
func them_kinh_nghiem(n: int) -> int:
	kinh_nghiem += n
	var so_cap := 0
	while kinh_nghiem >= can_len_cap():
		kinh_nghiem -= can_len_cap()
		cap += 1
		diem += 1
		so_cap += 1
	return so_cap


func bac(id: String) -> int:
	return hoc.get(id, 0)


## Chiêu nằm ở nhánh nào, thứ mấy. Không có thì ["", -1].
func vi_tri(id: String) -> Array:
	var cay := DL.nhanh_cua(ten_nv)
	for k: String in cay:
		var i: int = cay[k].chieu.find(id)
		if i >= 0:
			return [k, i]
	return ["", -1]


## Đủ điều kiện học / nâng chưa: chiêu đầu nhánh và chiêu chung luôn mở, chiêu sau cần chiêu trước đủ bậc.
func mo_khoa(id: String) -> bool:
	var vt := vi_tri(id)
	if vt[1] < 0:
		return false
	if vt[0] == "chung" or vt[1] == 0:
		return true
	var truoc: String = DL.nhanh_cua(ten_nv)[vt[0]].chieu[vt[1] - 1]
	return bac(truoc) >= DL.CAN_BAC_TRUOC


## Lý do không nâng được (rỗng = nâng được).
func ly_do_khong_nang(id: String) -> String:
	if bac(id) >= DL.BAC_TOI_DA:
		return "Đã bậc tối đa"
	if not mo_khoa(id):
		var vt := vi_tri(id)
		var truoc: String = DL.nhanh_cua(ten_nv)[vt[0]].chieu[vt[1] - 1]
		return "Cần %s bậc %d" % [DL.CHIEU[truoc].ten, DL.CAN_BAC_TRUOC]
	if diem <= 0:
		return "Hết điểm kỹ năng"
	return ""


## Tiêu 1 điểm nâng chiêu. Học lần đầu chiêu chủ động thì tự đặt vào ô trống đầu tiên.
func nang(id: String) -> bool:
	if ly_do_khong_nang(id) != "":
		return false
	diem -= 1
	hoc[id] = bac(id) + 1
	if hoc[id] == 1 and la_chu_dong(id) and not id in thanh:
		var o := thanh.find("")
		if o >= 0:
			thanh[o] = id
	return true


static func la_chu_dong(id: String) -> bool:
	return DL.CHIEU.has(id) and DL.CHIEU[id].loai != "noi_tai"


## Đặt chiêu vào ô; chiêu đang ở ô khác thì đổi chỗ hai ô.
func dat_o(id: String, o: int) -> bool:
	if not la_chu_dong(id) or bac(id) <= 0 or o < 0 or o >= thanh.size():
		return false
	var cu := thanh.find(id)
	if cu >= 0:
		thanh[cu] = thanh[o]
	thanh[o] = id
	return true


func go_o(id: String) -> void:
	var o := thanh.find(id)
	if o >= 0:
		thanh[o] = ""


## Các nội tại đã học có loại này: mảng [dữ liệu nội tại, bậc].
func noi_tai(loai: String) -> Array:
	var ds := []
	for id: String in hoc:
		var kn: Dictionary = DL.CHIEU.get(id, {})
		if kn.get("loai", "") == "noi_tai" and kn.noi_tai.loai == loai:
			ds.append([kn.noi_tai, hoc[id]])
	return ds


func dem_gio(delta: float) -> void:
	for id: String in hoi.keys():
		hoi[id] -= delta
		if hoi[id] <= 0.0:
			hoi.erase(id)
